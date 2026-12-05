"""Dry-run the hosted-sitting scripts against the local copy (127.0.0.1).

LOCAL ONLY. Starts the switch-on rehearsal copy on 18011, puts the gzip
stand-in in front on 18012 (so the clients must decode gzip as they will
through Caddy), sets the throwaway secret in SPIKE004_SECRET, then runs:

  1. hosted_timing.py baseline   (AC1 mechanics)
  2. hosted_timing.py hold       (AC2/AC3 mechanics, one 60 s hold window)
  3. hosted_load.py sequential + concurrent + compare (AC4 mechanics)
  4. hosted_bursts.py limit + exact (AC5 (iii) mechanics)

It then restarts the copy with DEBUG=False (staging settings, demo database)
and runs hosted_timing.py secret-check, which is the only check that needs
the hosted 404 shape.

Everything is stopped and the throwaway secret / state directory are removed
at the end. Results are written under ../evidence/dryrun/.
"""
import json
import os
import subprocess
import sys
import threading
import time

HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.dirname(HERE)
EVIDENCE = os.path.join(BASE, "evidence", "dryrun")
os.makedirs(EVIDENCE, exist_ok=True)
sys.path.insert(0, HERE)

import gzip_proxy  # noqa: E402
import hosted_common as C  # noqa: E402
import rehearsal_ctl as R  # noqa: E402

BASE_URL = "http://127.0.0.1:18012"
LOCAL = ["--phones-path", "/demo/phones/", "--phones-no-password",
         "--helper-phone", "+254799100005"]


def _run(name, script, args, timeout=300):
    cmd = [sys.executable, os.path.join(HERE, script), *args]
    started = time.monotonic()
    result = subprocess.run(cmd, env=os.environ, capture_output=True, text=True,
                            timeout=timeout)
    elapsed = round(time.monotonic() - started, 3)
    out_path = os.path.join(EVIDENCE, f"{name}.out.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(f"$ {' '.join([script, *args])}\n\nSTDOUT:\n{result.stdout}\n\nSTDERR:\n{result.stderr}")
    payload = None
    try:
        payload = json.loads(result.stdout)
    except Exception:  # noqa: BLE001 - summary only
        pass
    return {"name": name, "script": script, "exit": result.returncode,
            "elapsed_s": elapsed, "summary": payload,
            "stderr_tail": (result.stderr or "").strip().splitlines()[-5:]}


def _set_secret():
    with open(R.SECRET_FILE) as f:
        os.environ["SPIKE004_SECRET"] = f.read().strip()


def _wait_proxy():
    deadline = time.monotonic() + 10
    while time.monotonic() < deadline:
        result = C.Session(BASE_URL, timeout=2).request("GET", "/health/")
        if result.status == 200:
            return result
        time.sleep(0.2)
    return None


def main():
    summary = {"base_url": BASE_URL, "runs": []}
    threading.Thread(target=gzip_proxy.serve, daemon=True).start()
    summary["proxy_ready"] = False
    summary["gzip_proof"] = None

    try:
        # Phase A: demo settings (the /demo/phones/ page stands in for phones).
        rc = R.start("switch")
        _set_secret()
        summary["phase_a_start"] = rc
        proxy_health = _wait_proxy()
        summary["proxy_ready"] = bool(proxy_health and proxy_health.status == 200)

        gzip_check = C.Session(BASE_URL).request("GET", "/health/")
        summary["gzip_proof"] = {
            "content_encoding": gzip_check.content_encoding,
            "decoded_body_prefix": gzip_check.text[:40],
            "decoded_ok": gzip_check.content_encoding == "gzip" and gzip_check.status == 200,
        }

        summary["runs"].append(_run(
            "timing_baseline", "hosted_timing.py",
            ["--base-url", BASE_URL, "--mode", "baseline", "--rounds", "2",
             "--signin-phone", "+254799300001", *LOCAL,
             "--out", os.path.join(EVIDENCE, "timing_baseline.json")], timeout=180))

        summary["runs"].append(_run(
            "timing_hold", "hosted_timing.py",
            ["--base-url", BASE_URL, "--mode", "hold", "--hold-rounds", "1",
             "--hold-grace", "2", "--signin-phone", "+254799300001", *LOCAL,
             "--out", os.path.join(EVIDENCE, "timing_hold.json")], timeout=200))

        seq = os.path.join(EVIDENCE, "load_sequential.json")
        conc = os.path.join(EVIDENCE, "load_concurrent.json")
        cmp_out = os.path.join(EVIDENCE, "load_compare.json")
        common_load = ["--base-url", BASE_URL, "--clients", "4",
                       "--helper-clients", "2", "--rounds", "2", "--sleep", "0.02", *LOCAL]
        summary["runs"].append(_run(
            "load_sequential", "hosted_load.py",
            ["--mode", "sequential", *common_load, "--out", seq], timeout=300))
        summary["runs"].append(_run(
            "load_concurrent", "hosted_load.py",
            ["--mode", "concurrent", *common_load, "--out", conc], timeout=300))
        summary["runs"].append(_run(
            "load_compare", "hosted_load.py",
            ["--mode", "compare", "--base-url", BASE_URL,
             "--compare-with", seq, "--current", conc, "--out", cmp_out], timeout=60))

        summary["runs"].append(_run(
            "bursts", "hosted_bursts.py",
            ["--base-url", BASE_URL, "--mode", "simultaneous",
             "--limit-bursts", "1", "--exact-bursts", "2", *LOCAL,
             "--out", os.path.join(EVIDENCE, "bursts.json")], timeout=300))

        R.stop()

        # Phase B: DEBUG=False (staging settings, demo database) for the
        # secret-check, which needs the hosted 404 shape.
        rc = R.start("switch-nodebug", settings_module="config.settings.staging",
                     label="switch-nodebug")
        _set_secret()
        summary["phase_b_start"] = rc
        summary["runs"].append(_run(
            "timing_secret_check", "hosted_timing.py",
            ["--base-url", BASE_URL, "--mode", "secret-check",
             "--out", os.path.join(EVIDENCE, "timing_secret_check.json")], timeout=60))
    finally:
        R.stop()
        R.cleanup()

    summary["all_passed"] = all(r["exit"] == 0 for r in summary["runs"]) \
        and summary["proxy_ready"] and bool(summary["gzip_proof"] and summary["gzip_proof"]["decoded_ok"])
    with open(os.path.join(EVIDENCE, "summary.json"), "w", encoding="utf-8") as f:
        json.dump(summary, f, indent=2)
    print(json.dumps(summary, indent=2))
    return 0 if summary["all_passed"] else 1


if __name__ == "__main__":
    sys.exit(main())
