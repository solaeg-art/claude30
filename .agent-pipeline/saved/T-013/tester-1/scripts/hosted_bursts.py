"""T-013 hosted-sitting AC5 (iii)-style sign-in-code bursts (same oracle as
T-012, HTTP-only so it works through the front door).

Usage:
    python hosted_bursts.py --base-url https://... --mode simultaneous \
        --limit-bursts 10 --exact-bursts 10 --phones-file phones.txt --out bursts.json

Each burst uses one fresh, reserved made-up account from --phones-file and a
fresh code requested through the real sign-in page; the code is read from the
test-phones page (password from NAKURU_TEST_PHONES_PASSWORD, by name only) and
is never written to evidence.

Oracles (the T-012 AC5 behaviour, observable over HTTP):
- limit burst: 20 wrong codes; the platform must delete the code row, so the
  right code is then refused (400);
- exact-count burst (4 wrong codes): the right code is accepted (302) on odd
  bursts, or a 5th wrong code deletes the row and the right code is refused
  (400) on even bursts.
"""
import argparse
import json
import os
import secrets
import sys
import threading
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import hosted_common as C  # noqa: E402


def _clone(source, base):
    session = C.Session(base)
    for cookie in source.jar:
        session.jar.set_cookie(cookie)
    return session


def _csrf_for_code(session):
    page = session.request("GET", "/signin/code/")
    return C._csrf(session, page.text)


def _post_code(session, code, role, token):
    result = session.request(
        "POST", "/signin/code/",
        data={"code": code, "role": role, "csrfmiddlewaretoken": token},
        headers={"X-CSRFToken": token}, follow_redirects=False)
    return result.status


def _send_together(base, template, token, values, role):
    """Send every code at the same moment (T-012 configuration (iii))."""
    n = len(values)
    barrier = threading.Barrier(n)
    statuses = [None] * n
    errors = [None] * n

    def worker(i, value):
        try:
            session = _clone(template, base)
            barrier.wait(timeout=60)
            statuses[i] = _post_code(session, value, role, token)
        except Exception as exc:  # noqa: BLE001 - recorded as evidence
            errors[i] = f"{type(exc).__name__}: {exc}"

    threads = [threading.Thread(target=worker, args=(i, v)) for i, v in enumerate(values)]
    for t in threads:
        t.start()
    for t in threads:
        t.join(timeout=C.CLIENT_TIMEOUT + 30)
    for t in threads:
        if t.is_alive():
            errors.append("thread did not finish")
    return statuses, errors


def _send_sequential(session, token, values, role):
    statuses = []
    errors = []
    for value in values:
        try:
            statuses.append(_post_code(session, value, role, token))
        except Exception as exc:  # noqa: BLE001 - recorded as evidence
            statuses.append(None)
            errors.append(f"{type(exc).__name__}: {exc}")
    return statuses, errors


def _wrong_codes(right, n):
    values = set()
    while len(values) < n:
        value = f"{secrets.randbelow(1_000_000):06d}"
        if value != right:
            values.add(value)
    return list(values)


def _counts(statuses):
    out = {}
    for status in statuses:
        out[str(status)] = out.get(str(status), 0) + 1
    return out


def run_burst(args, phone, kind, exact_index):
    session = C.Session(args.base_url)
    page = session.request("GET", "/signin/")
    token = C._csrf(session, page.text)
    session.request("POST", "/signin/",
                    data={"phone": phone, "csrfmiddlewaretoken": token},
                    headers={"X-CSRFToken": token}, follow_redirects=True)
    right = C.read_code(session, phone, phones_path=args.phones_path,
                        password=None if args.phones_no_password else C.phones_password())
    if not right:
        return {"kind": kind, "exact_index": exact_index, "error": "no code appeared",
                "phone": phone, "oracle": "fail"}
    token = _csrf_for_code(session)

    result = {"kind": kind, "exact_index": exact_index, "phone": phone,
              "fresh_code_requested": True}
    if kind == "limit":
        wrong = _wrong_codes(right, args.limit_wrong)
        if args.mode == "simultaneous":
            statuses, errors = _send_together(args.base_url, session, token, wrong, args.role)
        else:
            statuses, errors = _send_sequential(session, token, wrong, args.role)
        right_status = _post_code(session, right, args.role, token)
        result.update({
            "wrong_sends": len(wrong),
            "wrong_status_counts": _counts(statuses),
            "wrong_errors": [e for e in errors if e],
            "right_code_answer": "refused" if right_status == 400 else str(right_status),
            "right_code_status": right_status,
            "oracle": "pass" if right_status == 400 else "fail",
        })
    else:
        wrong4 = _wrong_codes(right, 4)
        if args.mode == "simultaneous":
            statuses, errors = _send_together(args.base_url, session, token, wrong4, args.role)
        else:
            statuses, errors = _send_sequential(session, token, wrong4, args.role)
        if exact_index % 2 == 1:
            right_status = _post_code(session, right, args.role, token)
            oracle = right_status == 302
            result.update({
                "wrong_sends": 4, "wrong_status_counts": _counts(statuses),
                "wrong_errors": [e for e in errors if e],
                "fifth_wrong_status": None,
                "right_code_answer": "accepted" if right_status == 302 else str(right_status),
                "right_code_status": right_status,
                "oracle": "pass" if oracle else "fail",
            })
        else:
            fifth = _wrong_codes(right, 1)[0]
            fifth_status = _post_code(session, fifth, args.role, token)
            right_status = _post_code(session, right, args.role, token)
            result.update({
                "wrong_sends": 4, "wrong_status_counts": _counts(statuses),
                "wrong_errors": [e for e in errors if e],
                "fifth_wrong_status": fifth_status,
                "right_code_answer": "refused" if right_status == 400 else str(right_status),
                "right_code_status": right_status,
                "oracle": "pass" if (fifth_status == 400 and right_status == 400) else "fail",
            })
    result["isolation"] = {
        "reserved_phone": True,
        "fresh_code_requested": True,
        "code_value_written_to_evidence": False,
    }
    return result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--base-url", required=True)
    parser.add_argument("--mode", required=True, choices=["sequential", "simultaneous"])
    parser.add_argument("--out")
    parser.add_argument("--limit-bursts", type=int, default=10)
    parser.add_argument("--exact-bursts", type=int, default=10)
    parser.add_argument("--limit-wrong", type=int, default=20)
    parser.add_argument("--phones-file", help="one made-up phone per line (reserved)")
    parser.add_argument("--helper-phone", default="+254799100005")
    parser.add_argument("--role", default="helper")
    parser.add_argument("--phones-path", default="/test-phones/")
    parser.add_argument("--phones-no-password", action="store_true")
    args = parser.parse_args()

    phones = []
    if args.phones_file:
        with open(args.phones_file, encoding="utf-8") as f:
            phones = [line.strip() for line in f if line.strip() and not line.startswith("#")]
    if not phones:
        phones = [args.helper_phone]

    bursts = []
    index = 0
    for _ in range(args.limit_bursts):
        bursts.append(("limit", None, phones[index % len(phones)]))
        index += 1
    for exact_index in range(1, args.exact_bursts + 1):
        bursts.append(("exact", exact_index, phones[index % len(phones)]))
        index += 1

    results = []
    for kind, exact_index, phone in bursts:
        result = run_burst(args, phone, kind, exact_index)
        results.append(result)
        print(f"burst {len(results):02d} {kind:5s} phone#{phones.index(phone)} "
              f"oracle={result.get('oracle')}", flush=True)

    payload = {
        "mode": args.mode,
        "base_url": args.base_url,
        "limit_bursts": args.limit_bursts,
        "exact_bursts": args.exact_bursts,
        "phones_reserved": len(set(phones)),
        "bursts": results,
        "all_oracles_pass": all(r.get("oracle") == "pass" for r in results),
        "oracle_failures": [i for i, r in enumerate(results)
                            if r.get("oracle") != "pass"],
    }
    text = json.dumps(payload, indent=2)
    if args.out:
        with open(args.out, "w", encoding="utf-8") as f:
            f.write(text)
    print(json.dumps({k: payload[k] for k in (
        "mode", "phones_reserved", "all_oracles_pass", "oracle_failures")}, indent=2))
    return 0 if payload["all_oracles_pass"] else 1


if __name__ == "__main__":
    sys.exit(main())
