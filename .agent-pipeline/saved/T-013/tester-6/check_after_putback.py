"""Pass 8: AC6 after-put-back page-status check (the allowed read-only check).

Public GETs: /health/, /signin/, /spike004-wait/, /spike004-nope/.
Helper AC1 pages: sign the made-up helper in (request a code, wait for the
hosted SMS, read it from /test-phones/), then GET /orders/ and the known order
page. No code value is printed or written. One sign-in POST pair is the only
write-like request; it is the prerequisite the task allows ("the AC1 pages as
the helper").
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
HELPER = "+254799200101"
ORDER_PATH = "/orders/c9545131-5895-4893-911f-99f82479e5b6/"
SMS_WAIT_S = 75


def main():
    print(f"utc_start={time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())}")
    session = C.Session(BASE)
    for path in ("/health/", "/signin/", "/spike004-wait/", "/spike004-nope/"):
        r = session.request("GET", path)
        body_ok = "SPIKE-004" not in r.text
        print(f"public path={path} status={r.status} elapsed_s={r.elapsed_s} "
              f"no_spike_marker={body_ok}")

    helper = C.Session(BASE)
    page = helper.request("GET", "/signin/")
    token = C._csrf(helper, page.text)
    helper.request("POST", "/signin/",
                   data={"phone": HELPER, "csrfmiddlewaretoken": token},
                   headers={"X-CSRFToken": token}, follow_redirects=True)
    print(f"helper_code_requested=yes; waiting {SMS_WAIT_S}s for the hosted SMS")
    time.sleep(SMS_WAIT_S)
    code = C.read_code(helper, HELPER, phones_path="/test-phones/",
                       password=C.phones_password(), attempts=30)
    code_page = helper.request("GET", "/signin/code/")
    token = C._csrf(helper, code_page.text)
    signin = helper.request(
        "POST", "/signin/code/",
        data={"code": code, "role": "helper", "csrfmiddlewaretoken": token},
        headers={"X-CSRFToken": token}, follow_redirects=False)
    print(f"helper_signin_status={signin.status}")

    listing = helper.request("GET", "/orders/")
    order = helper.request("GET", ORDER_PATH)
    print(f"helper path=/orders/ status={listing.status} elapsed_s={listing.elapsed_s}")
    print(f"helper path={ORDER_PATH} status={order.status} elapsed_s={order.elapsed_s}")
    print(f"utc_end={time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
