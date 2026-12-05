"""T-013 local rehearsal item 6: switch absent = no change.

LOCAL ONLY (127.0.0.1:18012, started with no GUNICORN_CMD_ARGS). The waiting
path, with or without a secret header, must answer exactly as an unknown
address, and /health/ must be ok.
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import rehearsal_http as H  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
REHEARSAL = os.path.join(os.path.dirname(HERE), "rehearsal")
PORT = 18012


def main():
    unknown = H.request(PORT, "GET", H.UNKNOWN_PATH)
    no_secret = H.request(PORT, "GET", H.WAIT_PATH)
    with_secret = H.request(PORT, "GET", H.WAIT_PATH,
                            headers={H.SECRET_HEADER: "any-secret-at-all"})
    health = H.request(PORT, "GET", "/health/")
    checks = {
        "no_secret_matches_unknown": H.same_answer(no_secret, unknown),
        "with_secret_matches_unknown": H.same_answer(with_secret, unknown),
        "health_ok": health["status"] == 200,
    }
    payload = {
        "item": "rehearsal item 6: switch absent = no change",
        "port": PORT,
        "unknown": {"status": unknown["status"], "body": unknown["text"].strip()},
        "no_secret": {"status": no_secret["status"], "body": no_secret["text"].strip()},
        "with_secret": {"status": with_secret["status"], "body": with_secret["text"].strip()},
        "health": {"status": health["status"], "elapsed_s": health["elapsed_s"]},
        "checks": checks,
        "pass": all(checks.values()),
    }
    out = os.path.join(REHEARSAL, "item6_noswitch.json")
    with open(out, "w", encoding="utf-8") as f:
        json.dump(payload, f, indent=2)
    print(json.dumps(payload, indent=2))
    return 0 if payload["pass"] else 1


if __name__ == "__main__":
    sys.exit(main())
