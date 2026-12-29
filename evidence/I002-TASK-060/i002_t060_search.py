"""I-002 TASK-060 log search (AC2, AC4), adapted from sitting B. Read-only.

On the hosted copy:  python3 /root/i002-t060-search.py
The window starts at the second written in /root/i002-t060-start and ends now.
Prints counts and container names only: never a log line, a file path, a
submitted value or an address.
"""
import glob
import gzip
import os
import re
import subprocess
import sys
import time

START_FILE = "/root/i002-t060-start"
PROJECT = "label=com.docker.compose.project=nakuru-test"
FORGED = ("192.0.2.11 198.51.100.23 203.0.113.37 192.0.2.41 198.51.100.53 "
          "203.0.113.67 192.0.2.71 198.51.100.83 203.0.113.97 192.0.2.101 "
          "198.51.100.113 203.0.113.127").split()
TERMS = {"ai-company-host": "api.anthropic.com", "picture-company-host": "api.openai.com",
         "made-up-marker": "t060q7xk2mvd9rhw4pzs", "made-up-budget": "483271.649137"}
PATTERNS = {
    "forged-address": re.compile(r"(?<![\d.])(?:%s)(?![\d.])" % "|".join(map(re.escape, FORGED))),
    "plan-link-address": re.compile(r"/planner/(?:en|sw)/p/(?!\[REDACTED\])[^/\s\"']+"),
    "picture-address": re.compile(r"/planner/pic/(?!\[REDACTED\])[^/\s\"']+"),
}


def run(cmd):
    try:
        done = subprocess.run(cmd, capture_output=True, text=True, errors="replace", timeout=900)
    except Exception:  # noqa: BLE001
        done = None
    if done is None or done.returncode != 0:
        print("STOP could not run", cmd[0], cmd[1])
        sys.exit(1)
    return done.stdout.splitlines()


def journal(*extra):
    # journalctl -q ends with status 1 when nothing matches: that is not a failure.
    done = subprocess.run(["journalctl", "-q", "--no-pager", "-o", "cat", "--since", "@%d" % START,
                           "--until", "@%d" % END] + list(extra),
                          capture_output=True, text=True, errors="replace", timeout=900)
    return done.stdout.splitlines()


total = {}


def report(store, lines):
    lines = list(lines)
    counts = {}
    for line in lines:
        hits = [name for name, term in TERMS.items() if term in line]
        hits += [name for name, pattern in PATTERNS.items() if pattern.search(line)]
        for name in hits:
            counts[name] = counts.get(name, 0) + 1
            total[name] = total.get(name, 0) + 1
    if counts:
        print("MATCH", store, counts)
    else:
        print("ok", store, "0 matches in %d lines" % len(lines))


def read(path):
    global unread
    opener = gzip.open if path.endswith(".gz") else open
    try:
        with opener(path, "rt", errors="replace") as handle:
            return handle.readlines()
    except Exception:  # noqa: BLE001
        unread += 1
        return []


def main():
    global START, END, unread
    unread = 0
    with open(START_FILE) as handle:
        START = int(handle.read().split()[0])
    control = "I002CONTROL%d" % int(time.time())
    subprocess.run(["systemd-cat", "-t", "i002-search", "echo", control], check=True)
    time.sleep(3)
    END = int(time.time()) + 1
    print("window: %d minutes" % ((END - START) // 60))
    seen = any(control in line for line in journal())
    print("self-test, the journal is read:", "yes" if seen else "NO")

    report("journal (all)", journal())
    names = sorted(run(["docker", "ps", "-a", "--filter", PROJECT, "--format", "{{.Names}}"]))
    web_lines = 0
    for name in names:
        lines = journal("CONTAINER_NAME=" + name)
        if name.endswith("-web-1"):
            web_lines = len(lines)
        report("journal " + name, lines)

    host_files = [path for path in glob.glob("/var/log/**", recursive=True)
                  if os.path.isfile(path) and not path.startswith("/var/log/journal/")]
    print("host log files searched:", len(host_files))
    report("host log files", (line for path in host_files for line in read(path)))
    # Files the containers wrote themselves (docker diff), and caddy's two volumes.
    for name in sorted(run(["docker", "ps", "--filter", PROJECT, "--format", "{{.Names}}"])):
        paths = [line[2:] for line in run(["docker", "diff", name]) if line[:2] in ("A ", "C ")]
        if "-caddy-" in name:
            paths += run(["docker", "exec", name, "find", "/data", "/config", "-type", "f"])
        files, lines = 0, []
        for path in paths:
            text = run(["docker", "exec", "-u", "0", name, "sh", "-c",
                        'if [ -f "$1" ]; then echo FILE; head -c 20000000 "$1"; fi', "sh", path])
            if text[:1] == ["FILE"]:
                files += 1
                lines += text[1:]
        print("files written inside %s: %d" % (name, files))
        report("files inside " + name, lines)

    print("log files that could not be read:", unread)
    print("--- totals:", total if total else "nothing found")
    if not seen or not web_lines or len(names) < 4:
        print("RESULT: STOP, a self-test failed")
    elif total:
        print("RESULT: MATCHES FOUND")
    else:
        print("RESULT: ZERO MATCHES")


if __name__ == "__main__":
    try:
        main()
    except SystemExit:
        raise
    except Exception as error:  # noqa: BLE001 - an error text can hold a path or a name
        print("STOP the search failed (%s)" % type(error).__name__)
