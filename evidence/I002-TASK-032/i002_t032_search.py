"""I-002 sitting B log search (TASK-032 AC3, TASK-054 AC2). Read-only.

On the hosted copy:  python3 /root/i002-t032-search.py START
START is the epoch second of the sitting start; the window ends now.
Prints counts, names and store names only: never a log line, a token, a
picture key, a submitted value or an address.
"""
import datetime
import glob
import gzip
import hashlib
import os
import re
import subprocess
import sys
import time

START = int(sys.argv[1])
END = int(time.time()) + 1
PROJECT = "label=com.docker.compose.project=nakuru-test"
# The made-up terms of the sitting, by the names printed.
NAMES = ("M1 M2 M3 M4 M5 M6 M7 M8 M9 M10 M11 M12 M13 M14").split()
TERMS = dict(zip(NAMES, (
    "k5w5jubcttgp2b8x0r6e rjgzz3a9to08oc5x25fn wwk8lld2kuiof9fggyav "
    "bkm9pywz4py75xg9opb7 vaheaqat6l4diexmpbts vjuu85ntle53mmh9g91g "
    "o4gzn78p2z7l8sp7iyox l57zb7gsdvmjfieqvlko o9vwgsgcw2iy3dq2utd6 "
    "llzxwf0j2m34s8jtd4x9 g98n7l7ta9i5yvy3www3 wuojv7u7o32chg8ebs46 "
    "yfijf4a90kclhy1exhah gv6qtx2jdcyrixp44hlb").split()))
TERMS["unknown-picture"] = "d09d1d34e00e8a89b6c26f4eae9aa6f1"
TERMS["made-up-token"] = hashlib.sha256(b"I002-T032-valid").hexdigest()
TERMS["answer-length"] = "10.739162"
TERMS["answer-width"] = "6.418257"
TERMS["answer-budget"] = "483271.649"
TERMS["key-placeholder"] = "REHEARSAL-NOT-A-KEY"
TERMS["picture-company-host"] = "api.openai.com"
TERMS["ai-company-host"] = "api.anthropic.com"
PATHS = {"plan-link-address": re.compile(r"/planner/(?:en|sw)/p/(?!\[REDACTED\])[^/\s\"']+"),
         "picture-address": re.compile(r"/planner/pic/(?!\[REDACTED\])[^/\s\"']+")}
HEX64 = re.compile(r"(?<![0-9a-f])[0-9a-f]{64}(?![0-9a-f])")
HEX32 = re.compile(r"(?<![0-9a-f])[0-9a-f]{32}(?![0-9a-f])")


def run(cmd, timeout=900):
    try:
        done = subprocess.run(cmd, capture_output=True, text=True, errors="replace",
                              timeout=timeout)
    except Exception:
        print("STOP could not run", cmd[0], cmd[1])
        sys.exit(1)
    return done.stdout.splitlines()


def digest(text):
    return hashlib.sha256(text.encode()).hexdigest()


def sql(query):
    ids = run(["docker", "ps", "-q", "--filter", PROJECT,
               "--filter", "label=com.docker.compose.service=db"])
    return run(["docker", "exec", ids[0], "psql", "-U", "postgres", "-d", "nakuru_planner",
                "-tAc", query])


def journal(*extra):
    return run(["journalctl", "-q", "--no-pager", "-o", "cat",
                "--since", "@%d" % START, "--until", "@%d" % END] + list(extra))


def found(line):
    """The names of what one line holds."""
    hits = [name for name, term in TERMS.items() if term in line]
    hits += [name for name, pattern in PATHS.items() if pattern.search(line)]
    if any(digest(h) in TOKEN_HASHES for h in HEX64.findall(line)):
        hits.append("REAL-plan-token")
    if any(digest(h) in KEY_HASHES for h in HEX32.findall(line)):
        hits.append("REAL-picture-key")
    return hits


total = {}


def report(store, lines):
    counts = {}
    for line in lines:
        for name in found(line):
            counts[name] = counts.get(name, 0) + 1
            total[name] = total.get(name, 0) + 1
    if counts:
        print("MATCH", store, counts)
    else:
        print("ok", store, "0 matches")


print("window %d .. %d (%d minutes)" % (START, END, (END - START) // 60))
TOKEN_HASHES = set(sql("SELECT token_hash FROM planner_plan"))
KEY_HASHES = set(sql("SELECT key_hash FROM planner_picture WHERE key_hash <> ''"))
print("stored plan tokens: %d, stored picture keys: %d" % (len(TOKEN_HASHES), len(KEY_HASHES)))

# Self-test: a real picture key of a stored picture must be recognised.
web = run(["docker", "ps", "-q", "--filter", PROJECT,
           "--filter", "label=com.docker.compose.service=web"])[0]
code = ("from apps.core import policy\n"
        "from apps.planner import pictures\n"
        "from apps.planner.models import Picture\n"
        "with policy.system_scope('planner: log search self-test'):\n"
        "    p = Picture.objects.filter(state=Picture.MADE).values_list('pk', 'attempt').first()\n"
        "print('KEY=' + pictures.key_for(*p))\n")
keys = [line[4:] for line in run(["docker", "exec", web, "python", "manage.py", "shell", "-c", code])
        if line.startswith("KEY=")]
self_test = bool(keys) and "REAL-picture-key" in found("x /planner/pic/%s/ x" % keys[0])
print("self-test, a real picture key is found:", "yes" if self_test else "NO")

control = "I002CONTROL%d" % END
subprocess.run(["systemd-cat", "-t", "i002-search", "echo", control])
time.sleep(2)
END = int(time.time()) + 1
seen = any(control in line for line in journal())
print("self-test, the journal is read:", "yes" if seen else "NO")

db_lines = []
report("journal (all)", journal())
names = run(["docker", "ps", "-a", "--filter", PROJECT, "--format", "{{.Names}}"])
for name in sorted(names):
    lines = journal("CONTAINER_NAME=" + name)
    if "-db-" in name:
        db_lines = lines
    report("journal " + name, lines)
bad = 0
for kind in ("ERROR:", "WARNING:", "STATEMENT:", "DETAIL:"):
    count = sum(1 for line in db_lines if kind in line)
    bad += count
    print("database log %s lines: %d" % (kind, count))

print("--- inventory: where the copy logs")
for line in sorted(run(["docker", "inspect", "-f", "{{.Name}} {{.HostConfig.LogConfig.Type}}"]
                       + names)):
    print("log driver", line.lstrip("/"))
for line in sql("SELECT name || '=' || setting FROM pg_settings WHERE name IN "
                "('logging_collector','log_destination') ORDER BY 1"):
    print("database", line)
host_files = [path for path in glob.glob("/var/log/**", recursive=True)
              if os.path.isfile(path) and not path.startswith("/var/log/journal/")]
changed = [path for path in host_files if os.path.getmtime(path) >= START]
print("host /var/log files: %d, changed in the window: %d" % (len(host_files), len(changed)))
for path in sorted(changed):
    print("  changed", path)


def read(path):
    opener = gzip.open if path.endswith(".gz") else open
    try:
        with opener(path, "rt", errors="replace") as handle:
            return handle.readlines()
    except Exception:
        print("could not read", path)
        return []


report("host /var/log (all files)", (line for path in host_files for line in read(path)))
# Files the containers wrote themselves (docker diff), and caddy's two volumes.
for name in sorted(run(["docker", "ps", "--filter", PROJECT, "--format", "{{.Names}}"])):
    paths = [line[2:] for line in run(["docker", "diff", name]) if line[:2] in ("A ", "C ")]
    if "-caddy-" in name:
        paths += run(["docker", "exec", name, "find", "/data", "/config", "-type", "f"])
    files, lines = [], []
    for path in paths:
        text = run(["docker", "exec", "-u", "0", name, "sh", "-c",
                    'if [ -f "$1" ]; then echo FILE; head -c 20000000 "$1"; fi', "sh", path])
        if text[:1] == ["FILE"]:
            files.append(path)
            lines += text[1:]
    print("files written inside %s: %d" % (name, len(files)))
    for path in sorted(files)[:12]:
        print("  file", path)
    report("files inside " + name, lines)

print("--- totals:", total if total else "nothing found")
if not (self_test and seen):
    print("RESULT: STOP, a self-test failed")
elif total or bad:
    print("RESULT: MATCHES FOUND")
else:
    print("RESULT: ZERO MATCHES")
