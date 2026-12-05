"""Pass 8 AC6: after put-back, the waiting address with the real secret must
answer exactly like an unknown address (read-only GETs, value never printed)."""
import os
import sys

SCRIPTS = "/home/user/claude30/.agent-pipeline/logs/T-013/tester-1/scripts"
sys.path.insert(0, SCRIPTS)
import hosted_common as C  # noqa: E402

BASE = "https://139-59-189-18.sslip.io"


def main():
    secret = os.environ.get(C.SECRET_ENV, "")
    session = C.Session(BASE)
    unknown = session.request("GET", C.UNKNOWN_PATH)
    with_secret = session.request("GET", C.WAIT_PATH,
                                  headers={C.SECRET_HEADER: secret})
    print(f"unknown_status={unknown.status} with_secret_status={with_secret.status}")
    print(f"same_status={unknown.status == with_secret.status}")
    print(f"same_body={unknown.raw == with_secret.raw}")
    print(f"no_spike_marker={'SPIKE-004' not in with_secret.text}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
