"""T-027 (I-002 TASK-010) log search. Read-only; prints counts only.

Usage (on the hosted copy, from /root/nakuru-poultry-platform):

    python3 search.py START_EPOCH END_EPOCH "TERM1,TERM2,..." [ATTEMPTS]

The guide's term list is: the four made-up tokens, the run id, the distinctive
submitted values (borehole, ready_to_lay, k200k_to_500k, flat_dry, first_time,
metres, solar) and the stand-in answer's opening phrases ("The house is",
"Each day the birds need"). `Nakuru` and `300` are left out as too common.

START_EPOCH/END_EPOCH bound the journal search. ATTEMPTS (0 to 5) adds the
deterministic timing tokens sha256("T010-timing-<attempt>-<i>") for i 0..4.

It searches the host journal (all, then per container), the four address-bearing
text logs and their rotations, and every other file under /var/log. It prints a
store name, a short sha256 prefix for each term that matched, and a count. It
never prints a log line, a token, a value or an internet address.
"""
import glob
import gzip
import hashlib
import os
import subprocess
import sys

start = int(sys.argv[1])
end = int(sys.argv[2])
terms = [t for t in sys.argv[3].split(",") if t]
attempts = int(sys.argv[4]) if len(sys.argv) > 4 else 0
for a in range(1, attempts + 1):
    for i in range(5):
        terms.append(hashlib.sha256(("T010-timing-%d-%d" % (a, i)).encode()).hexdigest())
terms = list(dict.fromkeys(terms))
label = {t: hashlib.sha256(t.encode()).hexdigest()[:12] for t in terms}
logs = ("syslog", "kern.log", "ufw.log", "messages")


def scan(lines):
    counts = {t: 0 for t in terms}
    for line in lines:
        for t in terms:
            if t in line:
                counts[t] += 1
    return counts


def journal(*extra):
    cmd = ["journalctl", "-q", "--no-pager", "-o", "cat",
           "--since", "@%d" % start, "--until", "@%d" % end] + list(extra)
    try:
        p = subprocess.run(cmd, capture_output=True, text=True,
                           errors="replace", timeout=900)
        return p.stdout.splitlines()
    except Exception:
        return []


def lines_of(path):
    opener = gzip.open if path.endswith(".gz") else open
    try:
        with opener(path, "rt", errors="replace") as f:
            for line in f:
                yield line
    except Exception:
        return


def show(name, counts):
    hits = {label[t]: c for t, c in counts.items() if c}
    if hits:
        print("MATCH", name, hits)
        return True
    print("ok", name, "0 matches")
    return False


print("window @%d .. @%d" % (start, end))
print("terms: %d (sha256-12): %s" % (
    len(terms), " ".join(sorted(label[t] for t in terms))))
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
    text_files.extend(p for p in glob.glob(pattern) if os.path.isfile(p))
for path in sorted(set(text_files)):
    bad |= show(path, scan(lines_of(path)))

others = []
for base, dirs, files in os.walk("/var/log"):
    if base == "/var/log/journal" or base.startswith("/var/log/journal/"):
        dirs[:] = []
        continue
    for name in files:
        if any(name == log or name.startswith(log + ".") for log in logs):
            continue
        others.append(os.path.join(base, name))
other_bad = 0
for path in sorted(others):
    if show("other " + path, scan(lines_of(path))):
        other_bad += 1
print("other /var/log files searched: %d" % len(others))
print("RESULT:", "MATCHES FOUND - STOP" if (bad or other_bad) else "ZERO MATCHES")
