"""T-013 local rehearsal item 2: 4 real 60 s holds across 2 workers.

LOCAL ONLY (127.0.0.1:18011). Sends 4 secret-carrying requests concurrently
(with a small stagger so both workers take some), checks `limit.count` reads
4, sends the fifth request (must be 503 + SPIKE-004 BUSY in <2 s), and times
ordinary pages (/signin/, /health/) while the holds are in place. Then waits
for the holds and records each 200 + SPIKE-004 DONE in 58-65 s.

Writes a JSON evidence file and prints a pass/fail summary. Never prints the
secret.
"""
import json
import os
import sys
import threading
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import rehearsal_http as H  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
REHEARSAL = os.path.join(os.path.dirname(HERE), "rehearsal")
PORT = 18011
STAGGER_S = 0.12


def main():
    with open(os.path.join(REHEARSAL, "server-switch.json"), encoding="utf-8") as f:
        meta = json.load(f)
    access_log = meta["logs"]["access"]
    offset = H.log_size(access_log)
    secret = H.read_secret()

    results = [None] * 4
    starts = [None] * 4
    errors = [None] * 4

    def worker(i):
        time.sleep(i * STAGGER_S)
        starts[i] = time.monotonic()
        try:
            results[i] = H.hold(PORT, secret)
        except Exception as exc:  # noqa: BLE001 - recorded as evidence
            errors[i] = f"{type(exc).__name__}: {exc}"

    threads = [threading.Thread(target=worker, args=(i,)) for i in range(4)]
    for t in threads:
        t.start()

    # Wait for the shared count to read 4 (fifth must only go after it, F-8).
    counts = []
    count_values = []
    deadline = time.monotonic() + 10
    while time.monotonic() < deadline:
        value = H.read_count()
        counts.append(value)
        if value == 4:
            break
        time.sleep(0.05)
    # Record a few stable reads of the read-out while held.
    for _ in range(3):
        count_values.append(H.read_count())
        time.sleep(0.1)

    fifth = None
    pages = {}
    if count_values and count_values[-1] == 4:
        fifth = H.request(PORT, "GET", H.WAIT_PATH,
                          headers={H.SECRET_HEADER: secret}, timeout=10)
        pages["signin"] = H.request(PORT, "GET", "/signin/", timeout=10)
        pages["health"] = H.request(PORT, "GET", "/health/", timeout=10)
    else:
        pages["signin"] = H.request(PORT, "GET", "/signin/", timeout=10)
        pages["health"] = H.request(PORT, "GET", "/health/", timeout=10)

    for t in threads:
        t.join(timeout=130)
    held_alive = [t.is_alive() for t in threads]

    durations = []
    for i, res in enumerate(results):
        if res is None:
            durations.append(None)
            continue
        durations.append(round(time.monotonic() - starts[i], 3) if starts[i] else None)

    lines = H.access_log_lines(access_log, offset)
    records = H.wait_path_records(lines)
    held_pids = H.wait_path_pids(lines, status=200)

    held = []
    for i, res in enumerate(results):
        item = {"index": i, "elapsed_s": durations[i], "error": errors[i]}
        if res is not None:
            item.update({"status": res["status"],
                         "body": res["text"].strip(),
                         "marker_done": "SPIKE-004 DONE" in res["text"]})
        held.append(item)

    checks = {
        "count_read_4": any(v == 4 for v in counts),
        "count_stable_4": bool(count_values) and count_values[-1] == 4,
        "held_all_4": all(r is not None and r["status"] == 200
                          and "SPIKE-004 DONE" in r["text"] for r in results),
        "held_in_58_65": all(d is not None and 58 <= d <= 65 for d in durations),
        "fifth_503": bool(fifth and fifth["status"] == 503
                          and "SPIKE-004 BUSY" in fifth["text"]),
        "fifth_under_2s": bool(fifth and fifth["elapsed_s"] < 2.0),
        "pages_normal": all(p["status"] == 200 for p in pages.values()),
        "both_workers_served": len(set(held_pids)) >= 2,
    }
    payload = {
        "item": "rehearsal item 2: 4 real 60 s holds, fifth busy, pages quick",
        "port": PORT,
        "count_samples": counts,
        "count_while_held": count_values,
        "fifth": None if fifth is None else {
            "status": fifth["status"], "body": fifth["text"].strip(),
            "elapsed_s": fifth["elapsed_s"]},
        "pages": {k: {"status": v["status"], "elapsed_s": v["elapsed_s"]}
                  for k, v in pages.items()},
        "held": held,
        "held_threads_alive_after_join": sum(held_alive),
        "wait_access_lines": lines,
        "wait_records": records,
        "wait_served_pids": held_pids,
        "checks": checks,
        "pass": all(checks.values()),
    }
    out = os.path.join(REHEARSAL, "item2_holds.json")
    with open(out, "w", encoding="utf-8") as f:
        json.dump(payload, f, indent=2)
    print(json.dumps(payload, indent=2))
    return 0 if payload["pass"] else 1


if __name__ == "__main__":
    sys.exit(main())
