#!/usr/bin/env python3
"""T-027 (I-002 TASK-010) timed run, from one client outside the server.

Usage:

    python3 timing.py --address 139-59-189-18.sslip.io --attempt 1

One attempt: a baseline of 10 timed requests per page with nothing waiting,
then four real planner submits at once (the stand-in is delayed 60 seconds),
then a fifth planner submit that must get the busy message, then 10 timed
requests per page while the four are held. It prints statuses, seconds and
booleans only; the lead applies the packet's attempt rule.

The planner tokens are deterministic made-up values, so the server-side log
search can look for them: sha256("T010-timing-<attempt>-<0..4>").
"""
import argparse
import datetime
import hashlib
import http.client
import re
import ssl
import threading
import time
from urllib.parse import urlencode

VALUES = {
    "length": "10", "width": "6", "unit": "metres", "county": "Nakuru",
    "budget_band": "k200k_to_500k", "layers": "300", "water_source": "borehole",
    "power": "solar", "flock_start": "ready_to_lay", "warmth": "warm",
    "ground": "flat_dry", "experience": "first_time",
}
PAGES = [
    ("signin_get", "GET", "/signin/", None, 200),
    ("signin_phone", "POST", "/signin/", {"phone": "0700000000"}, 302),
    ("order_list", "GET", "/orders/", None, 302),
    ("order_page", "GET", "/orders/00000000-0000-4000-8000-000000000000/", None, 302),
    ("home", "GET", "/", None, 200),
]
BASELINE_COUNT = 10
HOLD_PAGE_COUNT = 10
ORDER_LIMIT_SECONDS = 2.0


def now_utc():
    return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def https(host, method, path, body=None, timeout=150):
    ctx = ssl.create_default_context()
    conn = http.client.HTTPSConnection(host, 443, timeout=timeout, context=ctx)
    headers = {}
    payload = None
    if body is not None:
        headers["Content-Type"] = "application/x-www-form-urlencoded"
        payload = urlencode(body)
    started = time.perf_counter()
    try:
        conn.request(method, path, body=payload, headers=headers)
        resp = conn.getresponse()
        data = resp.read()
        status = resp.status
        text = data.decode("utf-8", "replace")
    finally:
        conn.close()
    return status, text, time.perf_counter() - started


def safe(host, method, path, body=None, timeout=150):
    try:
        return https(host, method, path, body, timeout) + (None,)
    except Exception as exc:  # noqa: BLE001 - record it, never crash the attempt
        return None, "", 999.0, str(exc)


def signin_phone(host, phone, timeout=20):
    """Time only the POST /signin/ phone step.

    The GET /signin/ is preparation and is not counted: it supplies the
    csrftoken cookie (Set-Cookie) and the form's csrfmiddlewaretoken. The POST
    then carries that cookie, the form token and the HTTPS Referer Django
    requires. 0700000000 normalises to +254700000000; for an unknown number
    apps.parties.auth.start_signin returns None and queues no code or SMS (a
    known account would queue one only to the copy's test-phones stand-in).
    The view still writes the visitor's session phone (a made-up value) and
    returns the 302 to the code page.
    """
    ctx = ssl.create_default_context()
    try:
        conn = http.client.HTTPSConnection(host, 443, timeout=timeout, context=ctx)
        try:
            conn.request("GET", "/signin/")
            resp = conn.getresponse()
            html = resp.read().decode("utf-8", "replace")
            set_cookies = [value for name, value in resp.getheaders()
                           if name.lower() == "set-cookie"]
        finally:
            conn.close()
    except Exception as exc:  # noqa: BLE001 - record it, never crash the attempt
        return None, "", 999.0, "csrf GET: %s" % exc

    cookie = ""
    for item in set_cookies:
        first = item.split(";", 1)[0].strip()
        if first.startswith("csrftoken="):
            cookie = first[len("csrftoken="):]
    match = re.search(r'name="csrfmiddlewaretoken" value="([^"]+)"', html)
    token = match.group(1) if match else ""
    if not cookie or not token:
        return None, "", 999.0, "csrf token not found"

    body = urlencode({"phone": phone, "csrfmiddlewaretoken": token})
    headers = {
        "Content-Type": "application/x-www-form-urlencoded",
        "Cookie": "csrftoken=" + cookie,
        "Referer": "https://%s/signin/" % host,
    }
    ctx = ssl.create_default_context()
    started = time.perf_counter()
    try:
        conn = http.client.HTTPSConnection(host, 443, timeout=timeout, context=ctx)
        try:
            conn.request("POST", "/signin/", body=body, headers=headers)
            resp = conn.getresponse()
            data = resp.read()
            status = resp.status
            text = data.decode("utf-8", "replace")
        finally:
            conn.close()
    except Exception as exc:  # noqa: BLE001
        return None, "", 999.0, str(exc)
    return status, text, time.perf_counter() - started, None


def page_request(name, host, method, path, body, timeout=20):
    """One timed page request; the phone step prepares CSRF then times POST."""
    if name == "signin_phone":
        return signin_phone(host, body["phone"], timeout)
    return safe(host, method, path, body, timeout)


def token(attempt, index):
    return hashlib.sha256(("T010-timing-%d-%d" % (attempt, index)).encode()).hexdigest()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--address", required=True, help="host name only, e.g. 139-59-189-18.sslip.io")
    parser.add_argument("--attempt", type=int, required=True, choices=range(1, 6))
    args = parser.parse_args()
    host = args.address.replace("https://", "").rstrip("/")

    print("ATTEMPT", args.attempt, "start", now_utc(), "host", host)
    toks = [token(args.attempt, i) for i in range(5)]
    print("tokens sha256-12:", " ".join(
        hashlib.sha256(t.encode()).hexdigest()[:12] for t in toks))

    # 1. Baseline, one at a time, nothing waiting.
    baseline = {}
    baseline_ok = True
    for name, method, path, body, expected in PAGES:
        rows = []
        for _ in range(BASELINE_COUNT):
            status, _text, secs, error = page_request(
                name, host, method, path, body, timeout=20)
            rows.append((status, secs, error))
        worst = max(secs for _s, secs, _e in rows)
        statuses = sorted({s for s, _secs, _e in rows},
                          key=lambda value: (value is None, value))
        good = statuses == [expected] and worst <= ORDER_LIMIT_SECONDS
        baseline[name] = statuses[0] if statuses else None
        baseline_ok = baseline_ok and good
        print("BASELINE %-12s statuses %s max %.3f %s" % (
            name, statuses, worst, "ok" if good else "BAD"))

    # 2. Four real planner submits at once.
    results = [None] * 4
    barrier = threading.Barrier(4)

    def hold(index):
        try:
            barrier.wait(timeout=30)
        except Exception as exc:  # noqa: BLE001
            results[index] = {"status": None, "secs": 999.0, "shown": False,
                              "error": "barrier: %s" % exc}
            return
        status, text, secs, error = safe(
            host, "POST", "/planner/en/submit/",
            {**VALUES, "form_token": toks[index]}, timeout=150)
        results[index] = {"status": status, "secs": secs,
                          "shown": "Your preliminary plan" in text,
                          "error": error}

    threads = [threading.Thread(target=hold, args=(i,), daemon=True) for i in range(4)]
    sent_at = time.monotonic()
    for thread in threads:
        thread.start()
    time.sleep(2.0)

    # 3. The fifth submit, while the four are held.
    fifth_status, fifth_text, fifth_secs, fifth_error = safe(
        host, "POST", "/planner/en/submit/",
        {**VALUES, "form_token": toks[4]}, timeout=150)
    fifth_busy = "planner is busy" in fifth_text.lower()
    fifth_ok = (fifth_status == 200 and fifth_busy
                and fifth_secs <= ORDER_LIMIT_SECONDS)
    print("FIFTH status %s seconds %.3f busy %s%s" % (
        fifth_status, fifth_secs, fifth_busy,
        "" if not fifth_error else " error " + fifth_error))

    # 4. The timed pages while the four are held (counted only if inside the
    #    window: after the fifth and before 50 seconds after the first send).
    hold_rows = []
    for name, method, path, body, _expected in PAGES:
        for _ in range(HOLD_PAGE_COUNT):
            status, _text, secs, error = page_request(
                name, host, method, path, body, timeout=20)
            offset = time.monotonic() - sent_at
            inside = offset < 50.0
            hold_rows.append((name, status, secs, offset, inside, error))
    window_last = max(row[3] for row in hold_rows) if hold_rows else 0.0
    print("HOLD window last request at %.3f seconds after the first send" % window_last)
    counted_ok = True
    pages_ok = True
    for name, _method, _path, _body, _expected in PAGES:
        rows = [row for row in hold_rows if row[0] == name]
        inside = [row for row in rows if row[4]]
        good = [row for row in inside
                if row[1] == baseline[name] and row[2] <= ORDER_LIMIT_SECONDS]
        enough = len(inside) >= HOLD_PAGE_COUNT
        counted_ok = counted_ok and enough
        pages_ok = pages_ok and enough and len(good) == len(inside)
        print("HOLD PAGE %-12s counted %d/%d ok %d %s" % (
            name, len(inside), len(rows), len(good),
            "ok" if (enough and len(good) == len(inside)) else "BAD"))

    for thread in threads:
        thread.join(timeout=150)

    # 5. Report.
    for row in hold_rows:
        name, status, secs, offset, inside, error = row
        bad = (inside and (status != baseline[name] or secs > ORDER_LIMIT_SECONDS))
        if bad:
            print("HOLD %-12s status %s seconds %.3f at %.1fs %s" % (
                name, status, secs, offset,
                "STATUS_DIFF" if status != baseline[name] else "OVER_2S"))

    held_ok = True
    for index, result in enumerate(results):
        if result is None:
            held_ok = False
            print("HELD %d missing" % (index + 1))
            continue
        good = (result["status"] == 200 and result["shown"]
                and 58.0 <= result["secs"] <= 65.0)
        held_ok = held_ok and good
        print("HELD %d status %s seconds %.3f shown %s %s" % (
            index + 1, result["status"], result["secs"], result["shown"],
            "ok" if good else "BAD" + ("" if not result.get("error")
                                       else " error " + result["error"])))

    print("ATTEMPT", args.attempt, "end", now_utc())
    print("ATTEMPT", args.attempt, "SUMMARY baseline_ok", baseline_ok,
          "counted_ok", counted_ok, "pages_ok", pages_ok,
          "fifth_ok", fifth_ok, "held_ok", held_ok)


if __name__ == "__main__":
    main()
