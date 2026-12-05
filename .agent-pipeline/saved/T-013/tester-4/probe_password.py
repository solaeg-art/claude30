"""Diagnose the test-phones unlock without printing the password.

Tries the environment value as-is, with trailing CR/LF removed, and stripped,
in separate sessions. Prints only lengths/whitespace flags and status/error
booleans, never any part of the value.
"""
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
PATH = "/test-phones/"


def describe(label, value):
    print(f"{label}: len={len(value)} len_strip={len(value.strip())} "
          f"leading_ws={value != value.lstrip()} trailing_ws={value != value.rstrip()} "
          f"leading_quote={value[:1] in ('\"', chr(39))} trailing_quote={value[-1:] in ('\"', chr(39))}")
    session = C.Session(BASE)
    page = session.request("GET", PATH).text
    token = C._csrf(session, page)
    result = session.request("POST", PATH,
                             data={"password": value, "csrfmiddlewaretoken": token},
                             headers={"X-CSRFToken": token}, follow_redirects=True)
    wrong = "not right" in result.text.lower()
    after = session.request("GET", PATH).text
    print(f"{label}: status={result.status} wrong_password={wrong} "
          f"still_locked={'Test-phones password' in after}")


def main():
    raw = C.phones_password()
    describe("raw", raw)
    stripped = raw.rstrip("\r\n")
    if stripped != raw:
        describe("rstrip_crlf", stripped)
    plain = raw.strip()
    if plain != stripped:
        describe("strip", plain)


if __name__ == "__main__":
    main()
