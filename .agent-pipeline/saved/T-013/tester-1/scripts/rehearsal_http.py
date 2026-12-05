"""HTTP helpers for the T-013 local rehearsal (127.0.0.1 only).

Reads the throwaway secret from /tmp/spike004-rehearsal-secret by NAME only,
never prints it, and decodes gzip response bodies (the hosted front door
compresses; the rehearsal proves the client can read the markers either way).
"""
import gzip
import http.client
import json
import os
import re
import time

SECRET_FILE = "/tmp/spike004-rehearsal-secret"
COUNT_FILE = "/tmp/spike004-state/limit.count"
WAIT_PATH = "/spike004-wait/"
UNKNOWN_PATH = "/spike004-nope/"
SECRET_HEADER = "X-Spike004-Key"


def read_secret():
    with open(SECRET_FILE) as f:
        return f.read().strip()


def decode_body(resp, raw):
    encoding = (resp.getheader("Content-Encoding") or "").lower()
    if "gzip" in encoding:
        return gzip.decompress(raw)
    return raw


def request(port, method, path, headers=None, body=None, timeout=180.0):
    """One request to 127.0.0.1:port. Returns status, body bytes, elapsed."""
    hdrs = {"Accept-Encoding": "gzip", "Connection": "close"}
    if headers:
        hdrs.update(headers)
    if body is not None:
        hdrs["Content-Type"] = "application/x-www-form-urlencoded"
    started = time.monotonic()
    conn = http.client.HTTPConnection("127.0.0.1", port, timeout=timeout)
    try:
        conn.request(method, path, body=body, headers=hdrs)
        resp = conn.getresponse()
        raw = resp.read()
        payload = decode_body(resp, raw)
        return {
            "status": resp.status,
            "body": payload,
            "text": payload.decode("utf-8", "replace"),
            "elapsed_s": round(time.monotonic() - started, 3),
            "content_encoding": resp.getheader("Content-Encoding") or "",
        }
    finally:
        conn.close()


def hold(port, secret, timeout=180.0):
    return request(port, "GET", WAIT_PATH, headers={SECRET_HEADER: secret},
                   timeout=timeout)


def read_count(retries=20, delay=0.05):
    """Read the guide's read-out; tolerate the brief empty truncate window (F-14)."""
    for _ in range(retries):
        try:
            with open(COUNT_FILE) as f:
                text = f.read().strip()
            if text != "":
                return int(text)
        except (OSError, ValueError):
            pass
        time.sleep(delay)
    return None


def access_log_lines(path, since_offset=0):
    try:
        with open(path, "r", encoding="utf-8", errors="replace") as f:
            f.seek(since_offset)
            return f.read().splitlines()
    except OSError:
        return []


def log_size(path):
    try:
        return os.path.getsize(path)
    except OSError:
        return 0


def _line_pid(line):
    first = line.split(" ", 1)[0].strip("<>")
    return int(first) if first.isdigit() else None


def wait_path_records(lines):
    """Parse access-log lines for the waiting path. gunicorn 27 prints the
    pid with angle brackets (`%(p)s` -> `<123>`)."""
    records = []
    for line in lines:
        if WAIT_PATH not in line:
            continue
        match = re.search(r'" (\d{3}) (\d+) ([0-9.]+)$', line)
        records.append({
            "pid": _line_pid(line),
            "status": int(match.group(1)) if match else None,
            "bytes": int(match.group(2)) if match else None,
            "elapsed_s": float(match.group(3)) if match else None,
            "line": line,
        })
    return records


def wait_path_pids(lines, status=None):
    """Pids that served /spike004-wait/, optionally only one status."""
    return [r["pid"] for r in wait_path_records(lines)
            if r["pid"] is not None and (status is None or r["status"] == status)]


def same_answer(a, b):
    return a["status"] == b["status"] and a["body"] == b["body"]


if __name__ == "__main__":
    # Tiny self-check: gzip decoding of the fixed markers.
    class _R:
        @staticmethod
        def getheader(name):
            return "gzip" if name == "Content-Encoding" else None

    raw = gzip.compress(b"SPIKE-004 BUSY\n")
    assert decode_body(_R(), raw) == b"SPIKE-004 BUSY\n"
    print(json.dumps({"gzip_decode_selftest": "pass"}))
