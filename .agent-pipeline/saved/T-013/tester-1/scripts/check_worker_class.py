"""T-013 local rehearsal item 1: the running configuration selects the spike
worker and there are exactly 2 worker pids.

Reads the *running* server's pid from server-switch.json for the pid count,
and resolves the same start configuration with a throwaway dummy secret (never
the real one) using `gunicorn --print-config`, printing only the worker_class
line (the full output can contain the dummy raw_env value, so it is withheld).
"""
import json
import os
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import rehearsal_ctl as C  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
REHEARSAL = os.path.join(os.path.dirname(HERE), "rehearsal")


def main():
    with open(os.path.join(REHEARSAL, "server-switch.json"), encoding="utf-8") as f:
        meta = json.load(f)
    master = meta["master_pid"]
    workers = [w["pid"] for w in C._children(master)]

    env = C._base_env()
    # Dummy secret only to let the config load; not the rehearsal secret.
    dummy = "0" * 32
    env["GUNICORN_CMD_ARGS"] = (
        "--threads 8 --timeout 120 "
        f"--config {C.SWITCH_CFG} --env SPIKE004_SECRET={dummy}"
    )
    result = subprocess.run(
        [C.GUNICORN, "--print-config", "config.wsgi"],
        cwd=C.PLATFORM, env=env, capture_output=True, text=True, timeout=30,
    )
    worker_class_line = ""
    for line in result.stdout.splitlines():
        if line.strip().startswith("worker_class"):
            worker_class_line = line.strip()
            break
    checks = {
        "print_config_exit_0": result.returncode == 0,
        "worker_class_is_spike": "spike004.worker.Spike004ThreadWorker" in worker_class_line,
        "two_worker_pids": len(workers) == 2,
        "health_ok": meta["health"].get("status") == 200,
    }
    payload = {
        "item": "rehearsal item 1: switch line starts, health ok, spike worker, 2 workers",
        "bind": meta["bind"],
        "master_pid": master,
        "worker_pids": workers,
        "worker_class_line": worker_class_line,
        "health": meta["health"],
        "print_config_exit": result.returncode,
        "print_config_stderr_tail": (result.stderr or "").strip().splitlines()[-3:],
        "checks": checks,
        "pass": all(checks.values()),
    }
    out = os.path.join(REHEARSAL, "item1_start.json")
    with open(out, "w", encoding="utf-8") as f:
        json.dump(payload, f, indent=2)
    print(json.dumps(payload, indent=2))
    return 0 if payload["pass"] else 1


if __name__ == "__main__":
    sys.exit(main())
