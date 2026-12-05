"""Run the tester-1 secret-check once and record exact UTC start/end.

The script is the pre-existing tester-1 client, run unchanged. Secrets stay in
the environment; the output holds only the public 404 bodies and statuses.
"""
import datetime
import json
import os
import subprocess
import sys

BASE = "https://139-59-189-18.sslip.io"
SCRIPT = "/home/user/claude30/.agent-pipeline/logs/T-013/tester-1/scripts/hosted_timing.py"
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "secret_check_run.json")
META = os.path.join(HERE, "secret_check_run.meta.json")


def utcnow():
    return datetime.datetime.now(datetime.timezone.utc)


def main():
    start = utcnow()
    proc = subprocess.run(
        [sys.executable, SCRIPT, "--base-url", BASE, "--mode", "secret-check", "--out", OUT],
        capture_output=True, text=True, env=os.environ.copy())
    end = utcnow()
    meta = {
        "run": "secret-check",
        "start_utc": start.isoformat(),
        "end_utc": end.isoformat(),
        "returncode": proc.returncode,
        "stdout": proc.stdout,
        "stderr": proc.stderr,
    }
    with open(META, "w", encoding="utf-8") as f:
        json.dump(meta, f, indent=2)
    print(json.dumps({k: meta[k] for k in ("run", "start_utc", "end_utc", "returncode")}, indent=2))


if __name__ == "__main__":
    main()
