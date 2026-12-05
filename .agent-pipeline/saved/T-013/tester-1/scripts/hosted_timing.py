"""T-013 hosted-sitting timing client (AC1, AC2, AC3).

Usage examples (base URL is always an argument):
    python hosted_timing.py --base-url https://... --mode baseline --out baseline.json
    python hosted_timing.py --base-url https://... --mode hold --hold-rounds 3 --out holds.json
    python hosted_timing.py --base-url https://... --mode wait --out wait.json
    python hosted_timing.py --base-url https://... --mode secret-check --out secret.json

Secrets: the waiting-address secret is read from SPIKE004_SECRET; the
test-phones password from NAKURU_TEST_PHONES_PASSWORD. Values are never
printed or written to the output.

Every body is gzip-decoded when the front door compresses it (Caddy
`encode gzip`, F-9), so the SPIKE-004 markers are checked on the decoded
bytes. Timed requests are sent one at a time (F-004); a request's time is
from sending to the last byte received.

The local dry-run uses:
    --phones-path /demo/phones/ --phones-no-password --helper-phone +254799100005
"""
import argparse
import json
import os
import statistics
import sys
import threading
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import hosted_common as C  # noqa: E402

HOLD_COUNT = 4
STAGGER_S = 0.12


def _timed_set(session_main, signin_phone, session_helper, order_path):
    """One AC1/AC2 timed set, one request at a time. Returns list of Results."""
    items = []
    page = session_main.request("GET", "/signin/")
    items.append(page)
    token = C._csrf(session_main, page.text)
    post = session_main.request(
        "POST", "/signin/",
        data={"phone": signin_phone, "csrfmiddlewaretoken": token},
        headers={"X-CSRFToken": token}, follow_redirects=True)
    items.append(post)
    orders = session_helper.request("GET", "/orders/")
    items.append(orders)
    if order_path:
        items.append(session_helper.request("GET", order_path))
    return items


def baseline(args):
    main_session = C.Session(args.base_url)
    helper_session = C.Session(args.base_url)
    signin_info = None
    order_path = args.order_path
    if args.helper_phone:
        try:
            result = C.signin_helper(
                helper_session, args.helper_phone,
                phones_path=args.phones_path,
                password=None if args.phones_no_password else C.phones_password())
            signin_info = {"status": result.status, "path": result.path}
        except Exception as exc:  # noqa: BLE001 - recorded as evidence
            signin_info = {"error": f"{type(exc).__name__}: {exc}"}
    if not order_path:
        listing = helper_session.request("GET", "/orders/")
        order_path = C.first_order_path(listing.text)
    sets = []
    for _ in range(args.rounds):
        results = _timed_set(main_session, args.signin_phone, helper_session, order_path)
        sets.append([r.as_dict() for r in results])
    all_items = [item for group in sets for item in group]
    times = [item["elapsed_s"] for item in all_items]
    checks = {
        "all_statuses_normal": all(200 <= item["status"] < 400 for item in all_items),
        "every_time_under_2s": all(t <= 2.0 for t in times),
        "order_page_timed": bool(order_path),
        "helper_signed_in": bool(signin_info and signin_info.get("status") in (200, 302)),
    }
    payload = {
        "mode": "baseline",
        "base_url": args.base_url,
        "signin_phone": args.signin_phone,
        "helper_phone": args.helper_phone,
        "helper_signin": signin_info,
        "order_path": order_path,
        "rounds": args.rounds,
        "sets": sets,
        "summary": {
            "requests": len(all_items),
            "max_s": max(times) if times else None,
            "median_s": round(statistics.median(times), 3) if times else None,
        },
        "checks": checks,
        "pass": all(checks.values()),
    }
    return payload


def _hold_one(session, secret, out, index):
    time.sleep(index * STAGGER_S)
    out[index] = session.request(
        "GET", C.WAIT_PATH, headers={C.SECRET_HEADER: secret})


def hold(args):
    secret = C.secret()
    main_session = C.Session(args.base_url)
    helper_session = C.Session(args.base_url)
    signin_info = None
    if args.helper_phone:
        try:
            result = C.signin_helper(
                helper_session, args.helper_phone,
                phones_path=args.phones_path,
                password=None if args.phones_no_password else C.phones_password())
            signin_info = {"status": result.status}
        except Exception as exc:  # noqa: BLE001 - recorded as evidence
            signin_info = {"error": f"{type(exc).__name__}: {exc}"}
    order_path = args.order_path
    if not order_path:
        listing = helper_session.request("GET", "/orders/")
        order_path = C.first_order_path(listing.text)

    rounds = []
    for round_no in range(args.hold_rounds):
        hold_results = [None] * HOLD_COUNT
        threads = [threading.Thread(target=_hold_one,
                                    args=(C.Session(args.base_url), secret,
                                          hold_results, i))
                   for i in range(HOLD_COUNT)]
        first_started = time.monotonic()
        for t in threads:
            t.start()
        # On the hosted copy komy reads `limit.count` during this pause; the
        # fifth is sent only after the 4 have had time to take their slots.
        time.sleep(args.hold_grace)
        fifth = C.Session(args.base_url).request(
            "GET", C.WAIT_PATH, headers={C.SECRET_HEADER: secret}, timeout=10)
        fifth_at = time.monotonic()
        # The hold window opens with the fifth's busy answer (F-004).
        timed = _timed_set(main_session, args.signin_phone, helper_session, order_path)
        timed_finished = time.monotonic()
        for t in threads:
            t.join(timeout=130)
        hold_ended = time.monotonic()
        window_close = first_started + 50.0
        records = []
        for i, result in enumerate(hold_results):
            if result is None:
                records.append({"index": i, "error": "no answer"})
            else:
                records.append({
                    "index": i,
                    "status": result.status,
                    "elapsed_s": result.elapsed_s,
                    "done": "SPIKE-004 DONE" in result.text,
                    "content_encoding": result.content_encoding,
                })
        timed_records = [r.as_dict() for r in timed]
        checks = {
            "fifth_503_busy": (fifth.status == 503
                               and "SPIKE-004 BUSY" in fifth.text),
            "fifth_under_2s": fifth.elapsed_s < 2.0,
            "four_held_done": all(r.get("status") == 200 and r.get("done")
                                  for r in records),
            "held_in_58_65": all(r.get("elapsed_s") is not None
                                 and 58 <= r["elapsed_s"] <= 65 for r in records),
            "timed_inside_window": timed_finished <= window_close,
            "timed_under_2s": all(r["elapsed_s"] <= 2.0 for r in timed_records),
            "timed_statuses_normal": all(200 <= r["status"] < 400
                                         for r in timed_records),
        }
        rounds.append({
            "round": round_no + 1,
            "first_hold_started_monotonic": round(first_started, 3),
            "fifth_at_offset_s": round(fifth_at - first_started, 3),
            "timed_finished_offset_s": round(timed_finished - first_started, 3),
            "window_close_offset_s": 50.0,
            "holds_ended_offset_s": round(hold_ended - first_started, 3),
            "fifth": {"status": fifth.status, "body": fifth.text.strip(),
                      "elapsed_s": fifth.elapsed_s,
                      "content_encoding": fifth.content_encoding},
            "held": records,
            "timed": timed_records,
            "checks": checks,
            "pass": all(checks.values()),
        })
    payload = {
        "mode": "hold",
        "base_url": args.base_url,
        "signin_phone": args.signin_phone,
        "helper_phone": args.helper_phone,
        "helper_signin": signin_info,
        "order_path": order_path,
        "hold_grace_s": args.hold_grace,
        "rounds": rounds,
        "pass": all(r["pass"] for r in rounds),
    }
    return payload


def wait(args):
    secret = C.secret()
    result = C.Session(args.base_url).request(
        "GET", C.WAIT_PATH, headers={C.SECRET_HEADER: secret})
    payload = {
        "mode": "wait",
        "status": result.status,
        "elapsed_s": result.elapsed_s,
        "done": "SPIKE-004 DONE" in result.text,
        "content_encoding": result.content_encoding,
        "pass": (result.status == 200 and "SPIKE-004 DONE" in result.text
                 and 58 <= result.elapsed_s <= 65),
    }
    return payload


def secret_check(args):
    session = C.Session(args.base_url)
    unknown = session.request("GET", C.UNKNOWN_PATH)
    no_secret = session.request("GET", C.WAIT_PATH)
    wrong = session.request("GET", C.WAIT_PATH,
                            headers={C.SECRET_HEADER: "wrong-secret-not-the-key"})
    checks = {
        "no_secret_matches_unknown": C.compare_answers(no_secret, unknown),
        "wrong_secret_matches_unknown": C.compare_answers(wrong, unknown),
    }
    return {
        "mode": "secret-check",
        "unknown": {"status": unknown.status, "body": unknown.text.strip()},
        "no_secret": {"status": no_secret.status, "body": no_secret.text.strip()},
        "wrong_secret": {"status": wrong.status, "body": wrong.text.strip()},
        "checks": checks,
        "pass": all(checks.values()),
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--base-url", required=True)
    parser.add_argument("--mode", required=True,
                        choices=["baseline", "hold", "wait", "secret-check"])
    parser.add_argument("--out")
    parser.add_argument("--rounds", type=int, default=10,
                        help="baseline rounds (default 10)")
    parser.add_argument("--hold-rounds", type=int, default=1)
    parser.add_argument("--hold-grace", type=float, default=3.0,
                        help="seconds between the 4 holds and the fifth request")
    parser.add_argument("--signin-phone", default="+254799300001",
                        help="made-up number for the timed phone step")
    parser.add_argument("--helper-phone", default="+254799100005",
                        help="made-up signed-in helper (demo seed default)")
    parser.add_argument("--phones-path", default="/test-phones/")
    parser.add_argument("--phones-no-password", action="store_true",
                        help="local demo phones page needs no password")
    parser.add_argument("--order-path", default="")
    args = parser.parse_args()

    if args.mode == "baseline":
        payload = baseline(args)
    elif args.mode == "hold":
        payload = hold(args)
    elif args.mode == "wait":
        payload = wait(args)
    else:
        payload = secret_check(args)

    text = json.dumps(payload, indent=2)
    if args.out:
        with open(args.out, "w", encoding="utf-8") as f:
            f.write(text)
    print(text)
    return 0 if payload.get("pass", True) else 1


if __name__ == "__main__":
    sys.exit(main())
