"""Shared HTTP helpers for the T-013 hosted-sitting scripts.

The base URL is always an argument; the waiting-address secret and the
test-phones password are read from environment variables BY NAME only:

    SPIKE004_SECRET            the waiting address's secret (header value)
    NAKURU_TEST_PHONES_PASSWORD  the test-phones page password

Neither value is ever printed, logged or written to an evidence file. Every
response body is gzip-decoded when the front door compresses it (Caddy
`encode gzip`, F-9). Works against https:// (the hosted copy, through the
agent proxy) and against http://127.0.0.1:PORT (the local dry-run).
"""
import gzip
import http.client
import http.cookiejar
import os
import re
import time
import urllib.error
import urllib.parse
import urllib.request

SECRET_ENV = "SPIKE004_SECRET"
PHONES_PASSWORD_ENV = "NAKURU_TEST_PHONES_PASSWORD"
SECRET_HEADER = "X-Spike004-Key"
WAIT_PATH = "/spike004-wait/"
UNKNOWN_PATH = "/spike004-nope/"
CLIENT_TIMEOUT = 180  # longer than the 120 s worker timeout (T-012 F-2)


def secret():
    value = os.environ.get(SECRET_ENV, "")
    if not value:
        raise SystemExit(f"{SECRET_ENV} is not set (value never printed)")
    return value


def phones_password(required=True):
    value = os.environ.get(PHONES_PASSWORD_ENV, "")
    if required and not value:
        raise SystemExit(f"{PHONES_PASSWORD_ENV} is not set (value never printed)")
    return value


class _NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None  # let urllib raise HTTPError so the status is visible


class Result:
    def __init__(self, method, path, status, raw, elapsed_s, content_encoding,
                 headers, url, error=None):
        self.method = method
        self.path = path
        self.status = status
        self.raw = raw
        self.text = raw.decode("utf-8", "replace")
        self.elapsed_s = round(elapsed_s, 3)
        self.content_encoding = content_encoding or ""
        self.headers = headers
        self.url = url
        self.error = error

    def as_dict(self):
        return {
            "method": self.method,
            "path": self.path,
            "status": self.status,
            "elapsed_s": self.elapsed_s,
            "content_encoding": self.content_encoding,
            "url": self.url,
            "error": self.error,
        }


class Session:
    """Cookie-keeping client with explicit timing and gzip decoding."""

    def __init__(self, base_url, timeout=CLIENT_TIMEOUT, follow_redirects=True):
        self.base = base_url.rstrip("/")
        self.timeout = timeout
        self.follow_redirects = follow_redirects
        self.jar = http.cookiejar.CookieJar()
        handlers = [urllib.request.HTTPCookieProcessor(self.jar)]
        if not follow_redirects:
            handlers.append(_NoRedirect())
        self.opener = urllib.request.build_opener(*handlers)

    def cookie(self, name):
        for cookie in self.jar:
            if cookie.name == name:
                return cookie.value
        return ""

    def request(self, method, path, data=None, headers=None, follow_redirects=None,
                timeout=None):
        follow = self.follow_redirects if follow_redirects is None else follow_redirects
        opener = self.opener
        if follow != self.follow_redirects:
            handlers = [urllib.request.HTTPCookieProcessor(self.jar)]
            if not follow:
                handlers.append(_NoRedirect())
            opener = urllib.request.build_opener(*handlers)
        url = path if path.startswith("http") else self.base + path
        body = None
        hdrs = {"Accept-Encoding": "gzip", "User-Agent": "T-013-tester/1"}
        if data is not None:
            body = urllib.parse.urlencode(data).encode("utf-8")
            hdrs["Content-Type"] = "application/x-www-form-urlencoded"
        if headers:
            hdrs.update(headers)
        req = urllib.request.Request(url, data=body, headers=hdrs, method=method)
        started = time.monotonic()
        try:
            resp = opener.open(req, timeout=timeout or self.timeout)
            raw = resp.read()
            status = resp.status
            resp_headers = resp.headers
        except urllib.error.HTTPError as exc:
            raw = exc.read()
            status = exc.code
            resp_headers = exc.headers
        except (urllib.error.URLError, http.client.HTTPException, OSError) as exc:
            elapsed = time.monotonic() - started
            return Result(method, path, 0, b"", elapsed, "", {}, url,
                          error=f"{type(exc).__name__}: {exc}")
        elapsed = time.monotonic() - started
        encoding = resp_headers.get("Content-Encoding", "") if resp_headers else ""
        if "gzip" in (encoding or "").lower():
            raw = gzip.decompress(raw)
        return Result(method, path, status, raw, elapsed, encoding,
                      dict(resp_headers.items()) if resp_headers else {}, url)


def parse_csrf(html):
    match = re.search(r'name="csrfmiddlewaretoken"\s+value="([^"]+)"', html)
    return match.group(1) if match else ""


def _csrf(session, html):
    token = parse_csrf(html) or session.cookie("csrftoken")
    return token


def post_form(session, path, data, html_for_token=None, token_path=None,
              follow_redirects=None):
    token = ""
    if html_for_token is not None:
        token = _csrf(session, html_for_token)
    elif token_path:
        got = session.request("GET", token_path)
        token = _csrf(session, got.text)
    if token:
        data = {**data, "csrfmiddlewaretoken": token}
    headers = {"X-CSRFToken": token} if token else None
    return session.request("POST", path, data=data, headers=headers,
                           follow_redirects=follow_redirects)


def _phone_block(html, phone):
    digits = phone.lstrip("+")
    marker = re.search(r'id="p' + re.escape(digits) + r'"', html)
    if not marker:
        return ""
    start = html.rfind("<details", 0, marker.start())
    if start < 0:
        start = marker.start()
    end = html.find("</details>", marker.end())
    return html[start:end] if end > 0 else html[start:]


def parse_code_from_phones(html, phone):
    """The newest 6-digit sign-in code for `phone` on a phones page.

    Only the message bodies are read (the reply form's example `123456`
    placeholder is not a message). Messages are newest first; a received
    ("in") message wins over a reply ("out") one.
    """
    block = _phone_block(html, phone)
    if not block:
        return ""
    fallback = ""
    for match in re.finditer(r'<div class="sms([^"]*)">(.*?)</div>', block, re.S):
        classes, body = match.group(1), match.group(2)
        found = re.search(r"(?<![0-9])([0-9]{6})(?![0-9])", body)
        if not found:
            continue
        if "out" in classes:
            if not fallback:
                fallback = found.group(1)
            continue
        return found.group(1)
    return fallback


def read_code(session, phone, phones_path="/test-phones/", password=None,
              attempts=120, delay=1.0, html=None):
    """Unlock the phones page if needed and read the newest code for `phone`."""
    page = None if html is None else html
    if page is None:
        result = session.request("GET", phones_path)
        page = result.text
    if password is not None and "Test-phones password" in page:
        token = _csrf(session, page)
        session.request("POST", phones_path,
                        data={"password": password, "csrfmiddlewaretoken": token},
                        headers={"X-CSRFToken": token}, follow_redirects=True)
        page = session.request("GET", phones_path).text
    for _ in range(attempts):
        code = parse_code_from_phones(page, phone)
        if code:
            return code
        time.sleep(delay)
        page = session.request("GET", phones_path).text
    return ""


def signin_phone(session, phone):
    """The timed sign-in phone step (GET /signin/ then POST the phone)."""
    page = session.request("GET", "/signin/")
    token = _csrf(session, page.text)
    post = session.request(
        "POST", "/signin/",
        data={"phone": phone, "csrfmiddlewaretoken": token},
        headers={"X-CSRFToken": token}, follow_redirects=True)
    return page, post


def signin_helper(session, phone, phones_path="/test-phones/", password=None,
                  role="helper"):
    """Sign a made-up helper in through the real pages, reading its code from
    the phones page (hosted: test-phones; local dry-run: /demo/phones/)."""
    page, _post = signin_phone(session, phone)
    code = read_code(session, phone, phones_path=phones_path, password=password)
    if not code:
        raise RuntimeError(f"no sign-in code appeared for {phone}")
    code_page = session.request("GET", "/signin/code/")
    token = _csrf(session, code_page.text)
    result = session.request(
        "POST", "/signin/code/",
        data={"code": code, "role": role, "csrfmiddlewaretoken": token},
        headers={"X-CSRFToken": token}, follow_redirects=False)
    return result


def first_order_path(html):
    for path in re.findall(r'href="(/orders/[^"]+/)"', html):
        if path not in ("/orders/new/", "/orders/"):
            return path
    return ""


def compare_answers(a, b):
    return a.status == b.status and a.raw == b.raw
