"""Tester pass 7: request a fresh sign-in code for each reserved burst account
before running hosted_bursts.py.

Why: the delivered script calls read_code() immediately after requesting a
code, and hosted SMS delivery takes about a minute. On a reused account that
means read_code() picks the previous (already used/deleted) message. This
preparation only *requests* codes (no code value is read, printed or stored);
after a wait the newest message for each phone is the fresh, unused one.
"""
import sys
import time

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
PHONES_FILE = "/home/user/claude30/.agent-pipeline/logs/T-013/burst-phones-5.txt"


def main():
    with open(PHONES_FILE, encoding="utf-8") as f:
        phones = [line.strip() for line in f if line.strip() and not line.startswith("#")]
    print(f"utc_start={time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())}")
    for index, phone in enumerate(phones):
        session = C.Session(BASE)
        page = session.request("GET", "/signin/")
        token = C._csrf(session, page.text)
        post = session.request(
            "POST", "/signin/",
            data={"phone": phone, "csrfmiddlewaretoken": token},
            headers={"X-CSRFToken": token}, follow_redirects=True)
        print(f"phone_index={index} request_status={post.status} "
              f"code_requested={post.status in (200, 302)}")
    print(f"utc_end={time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
