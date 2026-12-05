"""T-013 local rehearsal item 3: no secret and a wrong secret on the waiting
path must get exactly the unknown-address answer.

LOCAL ONLY (127.0.0.1:18011). Compares status and body bytes.
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import rehearsal_http as H  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
REHEARSAL = os.path.join(os.path.dirname(HERE), "rehearsal")
PORT = 18011


def main():
    label = sys.argv[1] if len(sys.argv) > 1 else "demo"
    unknown = H.request(PORT, "GET", H.UNKNOWN_PATH)
    no_secret = H.request(PORT, "GET", H.WAIT_PATH)
    wrong_secret = H.request(PORT, "GET", H.WAIT_PATH,
                             headers={H.SECRET_HEADER: "wrong-secret-not-the-key"})

    def without_echoed_path(body):
        # The demo's DEBUG=True technical 404 echoes the requested path; the
        # hosted copy (DEBUG=False) returns one identical body for every
        # unknown path. Normalising lets the demo run still show that only the
        # DEBUG echo differs.
        return (body.replace(b"spike004-wait/", b"UNKNOWN/")
                    .replace(b"spike004-nope/", b"UNKNOWN/"))

    checks = {
        "no_secret_matches_unknown": H.same_answer(no_secret, unknown),
        "wrong_secret_matches_unknown": H.same_answer(wrong_secret, unknown),
        "no_secret_same_body_bytes": no_secret["body"] == unknown["body"],
        "wrong_secret_same_body_bytes": wrong_secret["body"] == unknown["body"],
        "status_identical": (no_secret["status"] == unknown["status"]
                             and wrong_secret["status"] == unknown["status"]),
        "demo_debug_echo_only_difference": (
            without_echoed_path(no_secret["body"])
            == without_echoed_path(unknown["body"])
            and without_echoed_path(wrong_secret["body"])
            == without_echoed_path(unknown["body"])),
    }
    # The literal identity checks only apply where DEBUG is off (hosted).
    literal = (checks["no_secret_same_body_bytes"]
               and checks["wrong_secret_same_body_bytes"])
    payload = {
        "item": "rehearsal item 3: no secret / wrong secret = unknown address",
        "label": label,
        "port": PORT,
        "unknown": {"status": unknown["status"], "body": unknown["text"].strip()},
        "no_secret": {"status": no_secret["status"], "body": no_secret["text"].strip()},
        "wrong_secret": {"status": wrong_secret["status"], "body": wrong_secret["text"].strip()},
        "checks": checks,
        "literal_body_identical": literal,
        "pass": literal,
    }
    out = os.path.join(REHEARSAL, f"item3_secret_{label}.json")
    with open(out, "w", encoding="utf-8") as f:
        json.dump(payload, f, indent=2)
    print(json.dumps(payload, indent=2))
    return 0 if payload["pass"] else 1


if __name__ == "__main__":
    sys.exit(main())
