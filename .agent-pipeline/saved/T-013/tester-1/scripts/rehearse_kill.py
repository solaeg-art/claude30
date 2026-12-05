"""T-013 local rehearsal item 4: a killed worker's slots are reclaimed (F-1).

LOCAL ONLY (127.0.0.1:18011). Puts 4 holds in place, kills ONE worker pid
(never the master), waits for gunicorn to replace it, lets the old holds end,
then shows that 4 new holds can again be in place and the fifth is busy.
Records the gunicorn log lines the kill/restart produces verbatim.

If the F-1 fix were absent, the killed worker's two slots would stay taken and
the new set could never reach 4.
"""
import json
import os
import signal
import sys
import threading
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import rehearsal_ctl as C  # noqa: E402
import rehearsal_http as H  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
REHEARSAL = os.path.join(os.path.dirname(HERE), "rehearsal")
PORT = 18011
STAGGER_S = 0.12


def _start_holds(secret, results, starts, errors, daemon=False):
    def worker(i):
        time.sleep(i * STAGGER_S)
        starts[i] = time.monotonic()
        try:
            results[i] = H.hold(PORT, secret)
        except Exception as exc:  # noqa: BLE001 - recorded as evidence
            errors[i] = f"{type(exc).__name__}: {exc}"

    threads = [threading.Thread(target=worker, args=(i,), daemon=daemon)
               for i in range(4)]
    for t in threads:
        t.start()
    return threads


def _wait_count(target, timeout):
    seen = []
    deadline = time.monotonic() + timeout
    while time.monotonic() < deadline:
        value = H.read_count()
        seen.append(value)
        if value == target:
            return True, seen
        time.sleep(0.05)
    return False, seen


def main():
    with open(os.path.join(REHEARSAL, "server-switch.json"), encoding="utf-8") as f:
        meta = json.load(f)
    master = meta["master_pid"]
    secret = H.read_secret()
    err_offset = H.log_size(meta["logs"]["error"])
    acc_offset = H.log_size(meta["logs"]["access"])

    # Round 1: 4 holds in place.
    r1 = [None] * 4
    s1 = [None] * 4
    e1 = [None] * 4
    t1 = _start_holds(secret, r1, s1, e1)
    reached1, count1_seen = _wait_count(4, 10)

    workers_before = [w["pid"] for w in C._children(master)]
    killed = None
    if reached1 and len(workers_before) >= 2:
        killed = sorted(workers_before)[0]  # never the master
        os.kill(killed, signal.SIGKILL)
        kill_time = time.strftime("%Y-%m-%dT%H:%M:%S%z")

    # Wait for the arbiter to replace the killed worker.
    replacement = None
    deadline = time.monotonic() + 20
    replacement_wait = []
    while time.monotonic() < deadline:
        now = [w["pid"] for w in C._children(master)]
        replacement_wait.append({"t": round(time.monotonic() - deadline + 20, 2),
                                 "workers": now})
        new = [p for p in now if p not in workers_before]
        if killed and killed not in now and len(now) >= 2 and new:
            replacement = new[0]
            break
        time.sleep(0.5)

    # Let the old holds finish (surviving worker's two run their 60 s).
    for t in t1:
        t.join(timeout=130)
    old_alive = [t.is_alive() for t in t1]

    # Wait for all old slots to be free.
    freed, count_free_seen = _wait_count(0, 15)

    # Round 2: 4 new holds must again reach 4 and the fifth must be busy.
    r2 = [None] * 4
    s2 = [None] * 4
    e2 = [None] * 4
    _start_holds(secret, r2, s2, e2, daemon=True)
    reached2, count2_seen = _wait_count(4, 12)
    fifth = None
    if reached2:
        fifth = H.request(PORT, "GET", H.WAIT_PATH,
                          headers={H.SECRET_HEADER: secret}, timeout=10)

    err_lines = H.access_log_lines(meta["logs"]["error"], err_offset)
    acc_lines = H.access_log_lines(meta["logs"]["access"], acc_offset)

    checks = {
        "old_holds_reached_4": reached1,
        "killed_one_worker": killed is not None,
        "worker_replaced": replacement is not None,
        "old_slots_freed": freed,
        "new_holds_reached_4": reached2,
        "fifth_503_busy": bool(fifth and fifth["status"] == 503
                               and "SPIKE-004 BUSY" in fifth["text"]),
        "fifth_under_2s": bool(fifth and fifth["elapsed_s"] < 2.0),
    }
    payload = {
        "item": "rehearsal item 4: killed worker reclaim (F-1)",
        "master_pid": master,
        "workers_before": workers_before,
        "killed_worker_pid": killed,
        "kill_time": kill_time if killed else None,
        "replacement_worker_pid": replacement,
        "replacement_wait": replacement_wait,
        "old_holds_reached_4": reached1,
        "old_count_seen": count1_seen,
        "old_held": [
            {"index": i,
             "status": (r1[i] or {}).get("status"),
             "body": (r1[i] or {}).get("text", "").strip(),
             "error": e1[i],
             "elapsed_s": (round(time.monotonic() - s1[i], 3) if s1[i] and r1[i] else None)}
            for i in range(4)],
        "old_threads_alive_after_join": sum(old_alive),
        "count_after_old_holds": count_free_seen,
        "new_holds_reached_4": reached2,
        "new_count_seen": count2_seen,
        "fifth": None if fifth is None else {
            "status": fifth["status"], "body": fifth["text"].strip(),
            "elapsed_s": fifth["elapsed_s"]},
        "error_log_lines": err_lines,
        "access_log_lines": acc_lines,
        "checks": checks,
        "pass": all(checks.values()),
    }
    out = os.path.join(REHEARSAL, "item4_kill.json")
    with open(out, "w", encoding="utf-8") as f:
        json.dump(payload, f, indent=2)
    print(json.dumps(payload, indent=2))
    return 0 if payload["pass"] else 1


if __name__ == "__main__":
    sys.exit(main())
