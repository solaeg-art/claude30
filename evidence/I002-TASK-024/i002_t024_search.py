"""I-002 TASK-016 (T-034) log search. Read-only; counts and short hashes only.

Usage on the hosted copy:

    python3 /root/t016-search.py START END "TERM,TERM,..." [DB_NAME]

START and END are epoch seconds: START is the deploy start, END is the end
of AC4. DB_NAME defaults to nakuru-test-db-1. It prints counts and
sha256-12 prefixes only: never a log line, a submitted value, a token, a
sending address or a timestamp's message content.
"""
import datetime
import glob
import gzip
import hashlib
import os
import re
import subprocess
import sys

start = int(sys.argv[1])
end = int(sys.argv[2])
terms = [term for term in sys.argv[3].split(",") if term]
db_name = sys.argv[4] if len(sys.argv) > 4 else "nakuru-test-db-1"
label = {term: hashlib.sha256(term.encode()).hexdigest()[:12] for term in terms}
logs = ("syslog", "kern.log", "ufw.log", "messages")


def iso(epoch):
    return datetime.datetime.fromtimestamp(
        epoch, datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def journal(*extra):
    cmd = ["journalctl", "-q", "--no-pager", "-o", "cat",
           "--since", "@%d" % start, "--until", "@%d" % end] + list(extra)
    try:
        proc = subprocess.run(cmd, capture_output=True, text=True,
                              errors="replace", timeout=900)
        return proc.stdout.splitlines()
    except Exception:
        return []


def lines_of(path):
    opener = gzip.open if path.endswith(".gz") else open
    try:
        with opener(path, "rt", errors="replace") as handle:
            for line in handle:
                yield line
    except Exception:
        return


def scan(lines):
    counts = {term: 0 for term in terms}
    for line in lines:
        for term in terms:
            if term in line:
                counts[term] += 1
    return counts


def show(name, counts):
    hits = {label[term]: count for term, count in counts.items() if count}
    if hits:
        print("MATCH", name, hits)
        return True
    print("ok", name, "0 matches")
    return False


def ts_of(line):
    match = re.match(r"^(\d{4}-\d\d-\d\d[T ]\d\d:\d\d:\d\d)", line)
    if not match:
        return None
    try:
        moment = datetime.datetime.strptime(
            match.group(1).replace(" ", "T"), "%Y-%m-%dT%H:%M:%S")
        return int(moment.replace(tzinfo=datetime.timezone.utc).timestamp())
    except ValueError:
        return None


def hits_of(line):
    return sorted(label[term] for term in terms if term in line)


print("window @%d (%s) .. @%d (%s)" % (start, iso(start), end, iso(end)))
print("db=%s" % db_name)
db_lines = journal("CONTAINER_NAME=" + db_name)
db_bad = 0
for kind in ("ERROR", "WARNING", "STATEMENT", "DETAIL"):
    count = sum(1 for line in db_lines if kind in line)
    db_bad += count
    print("db new-window %s lines: %d" % (kind, count))
bad = show("journal (all)", scan(journal()))
try:
    names = subprocess.run(
        ["docker", "ps", "-a", "--filter",
         "label=com.docker.compose.project=nakuru-test",
         "--format", "{{.Names}}"],
        capture_output=True, text=True, timeout=30).stdout.split()
except Exception:
    names = []
for name in names:
    bad |= show("journal " + name, scan(journal("CONTAINER_NAME=" + name)))
text_files = []
for pattern in ("/var/log/syslog*", "/var/log/kern.log*",
                "/var/log/ufw.log*", "/var/log/messages*"):
    text_files.extend(path for path in glob.glob(pattern) if os.path.isfile(path))
others = []
for base, dirs, files in os.walk("/var/log"):
    if base == "/var/log/journal" or base.startswith("/var/log/journal/"):
        dirs[:] = []
        continue
    for name in files:
        if any(name == log or name.startswith(log + ".") for log in logs):
            continue
        others.append(os.path.join(base, name))
before = inside = undated = 0
for path in sorted(set(text_files) | set(others)):
    for line in lines_of(path):
        if not any(term in line for term in terms):
            continue
        moment = ts_of(line)
        fingerprints = hits_of(line)
        if moment is None:
            undated += 1
            print("UNDATED MATCH", path, "length", len(line.rstrip("\n")),
                  "terms", fingerprints)
        elif start <= moment <= end:
            inside += 1
            print("MATCH INSIDE WINDOW", path, "timestamp", iso(moment),
                  "terms", fingerprints)
        else:
            before += 1
            print("BEFORE WINDOW", path, "timestamp", iso(moment),
                  "terms", fingerprints)
print("before-window lines: %d" % before)
print("inside-window lines: %d" % inside)
print("undated lines: %d" % undated)
print("RESULT:", "STOP" if (bad or inside or undated or db_bad)
      else "ZERO MATCHES IN WINDOW; OTHER LINES REPORTED")
