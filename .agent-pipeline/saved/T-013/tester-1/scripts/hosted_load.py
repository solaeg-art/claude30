"""T-013 hosted-sitting AC4 page-load script (same mix and oracle as T-012).

Usage:
    python hosted_load.py --base-url https://... --mode sequential --out seq.json
    python hosted_load.py --base-url https://... --mode concurrent --out conc.json
    python hosted_load.py --base-url https://... --mode compare --compare-with seq.json --out cmp.json

The page mix is T-012's: GET /, GET /signin/, the sign-in phone step, the
sign-in code step with a wrong code, both Learn roots and the blog/academy
lists, and - for signed-in helper clients - the order list, one order's page
and the farmer list. The oracle is the same: each request must return the
status the same request returns one at a time, and there must be zero 5xx.

Secrets are read from environment variables by name only
(NAKURU_TEST_PHONES_PASSWORD); the waiting-address secret is not needed here.
Signals/codes are never written to evidence.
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

CLIENTS = 16
ROUNDS = 24
SLEEP = 0.55
HELPER_CLIENTS = 8


def _plan(client, signed_in, order_path, phone_prefix):
    ops = [
        ("GET", "/", None),
        ("GET", "/signin/", None),
        ("POST", "/signin/", {"phone": f"{phone_prefix}{client:02d}"}),
        ("POST", "/signin/code/", {"role": "helper"}),  # wrong code filled at send time
        ("GET", "/learn/sw/", None),
        ("GET", "/learn/en/", None),
        ("GET", "/learn/sw/blog/", None),
        ("GET", "/learn/en/blog/", None),
        ("GET", "/learn/sw/academy/", None),
        ("GET", "/learn/en/academy/", None),
    ]
    if signed_in and order_path:
        ops += [("GET", "/orders/", None), ("GET", order_path, None), ("GET", "/farmers/", None)]
    else:
        ops += [("GET", "/signin/", None), ("GET", "/", None), ("GET", "/learn/en/", None)]
    return ops


def _wrong_code(client, round_no, op_index):
    return f"{(client * 7919 + round_no * 104729 + op_index * 1299709) % 1_000_000:06d}"


def _send(session, method, path, data, client, round_no, op_index):
    if path == "/signin/code/":
        data = {"code": _wrong_code(client, round_no, op_index), "role": "helper"}
    token = ""
    if method == "POST":
        page = session.request("GET", "/signin/") if path == "/signin/" else \
            session.request("GET", "/signin/code/")
        token = C._csrf(session, page.text)
        data = {**data, "csrfmiddlewaretoken": token}
    result = session.request(method, path, data=data,
                             headers={"X-CSRFToken": token} if token else None,
                             follow_redirects=path != "/signin/code/")
    return result.status


def _prepare_clients(args):
    clients = []
    for i in range(args.clients):
        session = C.Session(args.base_url)
        signed_in = i < args.helper_clients
        if signed_in:
            C.signin_helper(session, args.helper_phone, phones_path=args.phones_path,
                            password=None if args.phones_no_password else C.phones_password())
        clients.append({"client": i, "signed_in": signed_in, "session": session})
    return clients


def _discover_order(args):
    session = C.Session(args.base_url)
    if args.order_path:
        return args.order_path
    if not args.helper_clients:
        return ""
    C.signin_helper(session, args.helper_phone, phones_path=args.phones_path,
                    password=None if args.phones_no_password else C.phones_password())
    listing = session.request("GET", "/orders/")
    return C.first_order_path(listing.text)


def run_load(args):
    order_path = _discover_order(args)
    clients = _prepare_clients(args)
    plans = [_plan(c["client"], c["signed_in"], order_path, args.signin_phone_prefix)
             for c in clients]
    results = {}
    errors = []
    lock = threading.Lock()
    started = time.monotonic()

    def record(key, status, elapsed):
        with lock:
            results[key] = {"status": status, "elapsed_s": round(elapsed, 3)}

    def client_loop(client):
        state = clients[client]
        plan = plans[client]
        for round_no in range(args.rounds):
            for op_index, (method, path, data) in enumerate(plan):
                try:
                    t0 = time.monotonic()
                    status = _send(state["session"], method, path, data,
                                   client, round_no, op_index)
                    elapsed = time.monotonic() - t0
                except Exception as exc:  # noqa: BLE001 - recorded as evidence
                    status = f"ERR:{type(exc).__name__}"
                    elapsed = 0
                    with lock:
                        errors.append({"client": client, "round": round_no,
                                       "op": op_index,
                                       "error": f"{type(exc).__name__}: {exc}"})
                record(f"{client}|{round_no}|{op_index}", status, elapsed)
                if args.sleep:
                    time.sleep(args.sleep)

    if args.mode == "concurrent":
        threads = [threading.Thread(target=client_loop, args=(i,))
                   for i in range(args.clients)]
        for t in threads:
            t.start()
        for t in threads:
            t.join(timeout=C.CLIENT_TIMEOUT + 120)
    else:
        for i in range(args.clients):
            client_loop(i)
    duration = time.monotonic() - started

    status_counts = {}
    for item in results.values():
        key = str(item["status"])
        status_counts[key] = status_counts.get(key, 0) + 1
    payload = {
        "mode": args.mode,
        "base_url": args.base_url,
        "clients": args.clients,
        "helper_clients": args.helper_clients,
        "rounds": args.rounds,
        "sleep_between_requests_s": args.sleep,
        "duration_s": round(duration, 3),
        "request_count": len(results),
        "status_counts": status_counts,
        "http_5xx": sorted(k for k in status_counts if str(k).startswith("5")),
        "errors": errors,
        "results": results,
    }
    payload["pass"] = (not payload["http_5xx"]) and not errors
    return payload


def compare(args):
    with open(args.compare_with, encoding="utf-8") as f:
        base = json.load(f)
    with open(args.current, encoding="utf-8") as f:
        current = json.load(f)
    mismatches = []
    keys = sorted(set(base["results"]) | set(current["results"]))
    for key in keys:
        left = base["results"].get(key, {}).get("status")
        right = current["results"].get(key, {}).get("status")
        if left != right:
            mismatches.append({"key": key, "sequential": left, "concurrent": right})
    checks = {
        "zero_5xx_both": not base["http_5xx"] and not current["http_5xx"],
        "same_status_every_request": not mismatches,
    }
    return {
        "mode": "compare",
        "sequential": args.compare_with,
        "concurrent": args.current,
        "request_count": len(keys),
        "mismatches": mismatches[:50],
        "mismatch_count": len(mismatches),
        "status_counts_sequential": base["status_counts"],
        "status_counts_concurrent": current["status_counts"],
        "checks": checks,
        "pass": all(checks.values()),
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--base-url", required=True)
    parser.add_argument("--mode", required=True, choices=["concurrent", "sequential", "compare"])
    parser.add_argument("--out")
    parser.add_argument("--current", help="concurrent JSON for --mode compare")
    parser.add_argument("--compare-with", help="sequential JSON for --mode compare")
    parser.add_argument("--clients", type=int, default=CLIENTS)
    parser.add_argument("--helper-clients", type=int, default=HELPER_CLIENTS)
    parser.add_argument("--rounds", type=int, default=ROUNDS)
    parser.add_argument("--sleep", type=float, default=SLEEP)
    parser.add_argument("--helper-phone", default="+254799100005")
    parser.add_argument("--signin-phone-prefix", default="+2547993000",
                        help="made-up prefix; each client uses prefix + 2 digits")
    parser.add_argument("--phones-path", default="/test-phones/")
    parser.add_argument("--phones-no-password", action="store_true")
    parser.add_argument("--order-path", default="")
    args = parser.parse_args()

    if args.mode == "compare":
        payload = compare(args)
    else:
        payload = run_load(args)
    text = json.dumps(payload, indent=2)
    if args.out:
        with open(args.out, "w", encoding="utf-8") as f:
            f.write(text)
    print(json.dumps({k: v for k, v in payload.items() if k != "results"}, indent=2)
          if "results" in payload else text)
    return 0 if payload.get("pass", True) else 1


if __name__ == "__main__":
    sys.exit(main())
