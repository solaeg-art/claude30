"""Summarise the pass-6/7 evidence JSON files (numbers only; no codes/secrets)."""
import json
import os

BASE = "/home/user/claude30/.agent-pipeline/logs/T-013/tester-6"


def load(name):
    with open(os.path.join(BASE, name), encoding="utf-8") as f:
        return json.load(f)


def main():
    base = load("baseline_run2.json")
    print("BASELINE_RUN2", json.dumps({
        "rounds": base["rounds"],
        "requests": base["summary"]["requests"],
        "max_s": base["summary"]["max_s"],
        "median_s": base["summary"]["median_s"],
        "helper_signin": base["helper_signin"],
        "order_path": base["order_path"],
        "checks": base["checks"],
        "pass": base["pass"],
    }))

    bad = load("baseline.json")
    print("BASELINE_RUN1", json.dumps({
        "requests": bad["summary"]["requests"],
        "max_s": bad["summary"]["max_s"],
        "helper_signin": bad["helper_signin"],
        "order_path": bad["order_path"],
        "checks": bad["checks"],
        "pass": bad["pass"],
    }))

    holds = load("holds.json")
    rounds = []
    for r in holds["rounds"]:
        held = [h["elapsed_s"] for h in r["held"]]
        timed = [t["elapsed_s"] for t in r["timed"]]
        rounds.append({
            "round": r["round"],
            "fifth_status": r["fifth"]["status"],
            "fifth_body": r["fifth"]["body"],
            "fifth_s": r["fifth"]["elapsed_s"],
            "fifth_offset_s": r["fifth_at_offset_s"],
            "held_min_s": min(held),
            "held_max_s": max(held),
            "held_done": all(h["done"] for h in r["held"]),
            "timed_n": len(r["timed"]),
            "timed_max_s": max(timed),
            "timed_statuses": sorted({t["status"] for t in r["timed"]}),
            "timed_finished_offset_s": r["timed_finished_offset_s"],
            "checks": r["checks"],
            "pass": r["pass"],
        })
    print("HOLDS", json.dumps({
        "helper_signin": holds["helper_signin"],
        "order_path": holds["order_path"],
        "hold_grace_s": holds["hold_grace_s"],
        "rounds": rounds,
        "pass": holds["pass"],
    }))

    for name in ("load_concurrent", "load_sequential"):
        p = load(name + ".json")
        print(name.upper(), json.dumps({
            "clients": p["clients"], "helper_clients": p["helper_clients"],
            "rounds": p["rounds"], "sleep": p["sleep_between_requests_s"],
            "duration_s": p["duration_s"], "request_count": p["request_count"],
            "status_counts": p["status_counts"], "http_5xx": p["http_5xx"],
            "errors": len(p["errors"]), "pass": p["pass"],
        }))
    cmp_ = load("load_compare.json")
    print("LOAD_COMPARE", json.dumps({
        "request_count": cmp_["request_count"],
        "mismatch_count": cmp_["mismatch_count"],
        "checks": cmp_["checks"], "pass": cmp_["pass"],
    }))

    bursts = load("bursts_pass7.json")
    print("BURSTS", json.dumps({
        "mode": bursts["mode"], "phones_reserved": bursts["phones_reserved"],
        "all_oracles_pass": bursts["all_oracles_pass"],
        "oracle_failures": bursts["oracle_failures"],
        "bursts": [{
            "n": i + 1, "kind": b["kind"], "exact_index": b["exact_index"],
            "phone": b["phone"],
            "wrong_sends": b.get("wrong_sends"),
            "wrong_status_counts": b.get("wrong_status_counts"),
            "fifth_wrong_status": b.get("fifth_wrong_status"),
            "right_code_answer": b.get("right_code_answer"),
            "right_code_status": b.get("right_code_status"),
            "oracle": b.get("oracle"),
            "isolation": b.get("isolation"),
        } for i, b in enumerate(bursts["bursts"])],
    }))

    secrets = load("secret_check.json")
    print("SECRET_CHECK", json.dumps({
        "statuses": [secrets["unknown"]["status"], secrets["no_secret"]["status"],
                     secrets["wrong_secret"]["status"]],
        "checks": secrets["checks"], "pass": secrets["pass"],
    }))
    wait = load("real_secret_wait.json")
    print("REAL_SECRET_WAIT", json.dumps(wait))


if __name__ == "__main__":
    main()
