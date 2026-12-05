"""Read-only probe of the hosted test-phones page for the helper phone.

Prints NO message bodies and NO codes: only the number of messages, their
timestamps/direction, and whether each message contains a 6-digit code.
Used to decide whether the timing script's read_code() could pick up a stale
code for a reused account. Secrets are read from the environment by name.
"""
import re
import sys

SCRIPTS = "/home/user/claude30/.agent-pipeline/logs/T-013/tester-1/scripts"
sys.path.insert(0, SCRIPTS)
import hosted_common as C  # noqa: E402

_orig_request = C.Session.request


def _request_with_csrf_origin(self, method, path, data=None, headers=None,
                              follow_redirects=None, timeout=None):
    hdrs = dict(headers or {})
    hdrs.setdefault("Origin", self.base)
    if method.upper() not in ("GET", "HEAD", "OPTIONS"):
        hdrs.setdefault("Referer", path if path.startswith("http") else self.base + path)
    return _orig_request(self, method, path, data=data, headers=hdrs,
                         follow_redirects=follow_redirects, timeout=timeout)


C.Session.request = _request_with_csrf_origin

BASE = "https://139-59-189-18.sslip.io"
PHONE = "+254799200101"
PHONES_PATH = "/test-phones/"


def main():
    session = C.Session(BASE)
    result = session.request("GET", PHONES_PATH)
    page = result.text
    if "Test-phones password" in page:
        token = C._csrf(session, page)
        unlock = session.request(
            "POST", PHONES_PATH,
            data={"password": C.phones_password(), "csrfmiddlewaretoken": token},
            headers={"X-CSRFToken": token}, follow_redirects=True)
        print(f"unlock_status={unlock.status} wrong_password={'not right' in unlock.text.lower()} csrf_failure={'CSRF' in unlock.text}")
        page = session.request("GET", PHONES_PATH).text
    print(f"status={result.status} still_locked={'Test-phones password' in page}")
    numbers = re.findall(r'<details class="phone" id="p([^"]+)"', page)
    print(f"phone_blocks={len(numbers)} numbers={numbers}")
    block = C._phone_block(page, PHONE)
    print(f"block_found={bool(block)}")
    if not block:
        return
    msgs = list(re.finditer(r'<div class="sms([^"]*)">(.*?)</div>', block, re.S))
    print(f"messages={len(msgs)}")
    for i, match in enumerate(msgs):
        classes, body = match.groups()
        small = re.search(r"<small>(.*?)</small>", body, re.S)
        stamp = re.sub(r"\s+", " ", small.group(1)).strip() if small else ""
        has_code = bool(re.search(r"(?<![0-9])([0-9]{6})(?![0-9])", body))
        direction = "out" if "out" in classes else "in"
        print(f"{i}: direction={direction} code={has_code} at={stamp}")


if __name__ == "__main__":
    main()
