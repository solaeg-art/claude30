"""T-035 (I-001 TASK-014R) day-0 log inventory. Read-only; counts only.

Usage:
  python3 /root/t035-inventory.py DEPLOY_EPOCH RUN_END CUTOFF RUNID DOCS

DEPLOY_EPOCH is 1796888072 (2026-12-10T07:34:32Z, the deploy whose db
container is unchanged; AC3 counts this container's lines from there). RUN_END
and CUTOFF are the server clock readings in seconds. DOCS is four made-up
documentation addresses, comma-separated. The script prints counts, file names,
dates and short sha256/HMAC prefixes only: never a log line, a value, a key, a
token or an address. It only reads; the key file is read but never printed.
"""
import bz2
import calendar
import glob
import gzip
import hashlib
import hmac
import ipaddress
import lzma
import os
import re
import subprocess
import sys
import threading
import time

KEY = "/root/.nakuru-mark-hmac"
PROJECT = "nakuru-test"
LOGS = ("syslog", "kern.log", "ufw.log", "messages")
KNOWN_TS = "2026-12-09T10:23:37"
KNOWN_TAG = "0cfb38edafb5[3801]"
KINDS = ("LOG", "FATAL", "PANIC", "ERROR", "WARNING", "STATEMENT", "DETAIL")
READ_DEADLINE = 600
CAND = re.compile(
    r"(?<![\d.])(?:\d{1,3}\.){3}\d{1,3}(?![\d.])"
    r"|[0-9A-Fa-f]*:[0-9A-Fa-f:]+")
TS = re.compile(r"^(\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d)")
SYS = re.compile(r"^\s*([A-Z][a-z]{2})\s+(\d{1,2})\s+(\d\d:\d\d:\d\d)\b")
KIND = re.compile(r"\b(LOG|FATAL|PANIC|ERROR|WARNING|STATEMENT|DETAIL):\s")
MONTHS = {"Jan": 1, "Feb": 2, "Mar": 3, "Apr": 4, "May": 5, "Jun": 6,
          "Jul": 7, "Aug": 8, "Sep": 9, "Oct": 10, "Nov": 11, "Dec": 12}
RUNID = ""
DOCS = []
DOCSET = set()
KEYB = b""
SENDER = set()


def out(*parts):
    print(*parts)


def iso(epoch):
    try:
        return time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(epoch))
    except (ValueError, OSError, TypeError):
        return "?"


def ago(epoch):
    if epoch is None:
        return "?"
    delta = int(time.time()) - int(epoch)
    return "%d d %d h" % (delta // 86400, (delta % 86400) // 3600)


def sha12(text):
    return hashlib.sha256(text.encode("utf-8", "replace")).hexdigest()[:12]


def addresses(text):
    found = set()
    for token in CAND.findall(text):
        candidates = [token]
        if ":" in token:
            head, _, tail = token.rpartition(":")
            if tail.isdigit() and len(tail) <= 5:
                candidates.append(head)
            pieces = token.split(":")
            for index in range(len(pieces) - 1, 0, -1):
                candidates.append(":".join(pieces[:index]))
        for candidate in candidates:
            try:
                found.add(str(ipaddress.ip_address(candidate)))
            except ValueError:
                continue
    return found


def is_doc_prefix(address):
    return any(doc == address or doc.startswith(address)
               for doc in DOCSET)


def tag(address):
    return hmac.new(KEYB, address.encode("utf-8", "replace"),
                    hashlib.sha256).hexdigest()[:12]


def mtime(path):
    try:
        return os.path.getmtime(path)
    except OSError:
        return time.time()


def entry_epoch(line, when):
    match = TS.match(line)
    if match:
        try:
            return calendar.timegm(time.strptime(
                match.group(1), "%Y-%m-%dT%H:%M:%S"))
        except ValueError:
            return None
    match = SYS.match(line)
    if match and when is not None:
        month = MONTHS.get(match.group(1))
        if month is None:
            return None
        hh, mm, ss = match.group(3).split(":")
        year = time.gmtime(when).tm_year
        values = []
        for candidate in (year, year - 1):
            try:
                values.append(calendar.timegm((
                    candidate, month, int(match.group(2)),
                    int(hh), int(mm), int(ss), 0, 0, 0)))
            except (ValueError, OverflowError):
                continue
        if not values:
            return None
        if len(values) > 1 and values[0] > when:
            return values[1]
        return values[0]
    return None


def open_lines(path):
    opener = open
    if path.endswith(".gz"):
        opener = gzip.open
    elif path.endswith(".bz2"):
        opener = bz2.open
    elif path.endswith(".xz"):
        opener = lzma.open
    try:
        with opener(path, "rt", errors="replace") as handle:
            for line in handle:
                yield line
    except Exception:
        return


def read_cmd(cmd, merge=False):
    try:
        proc = subprocess.Popen(
            cmd, stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT if merge else subprocess.DEVNULL,
            text=True, errors="replace")
    except Exception:
        return
    state = {"timed_out": False}

    def killer():
        state["timed_out"] = True
        try:
            proc.kill()
        except Exception:
            pass

    timer = threading.Timer(READ_DEADLINE, killer)
    timer.daemon = True
    timer.start()
    try:
        for line in proc.stdout:
            yield line
    finally:
        timer.cancel()
        try:
            proc.stdout.close()
        except Exception:
            pass
        proc.wait()
    if state["timed_out"]:
        out("STOP AND ASK: a read did not finish within %d seconds"
            % READ_DEADLINE)


def run(cmd):
    try:
        proc = subprocess.run(cmd, capture_output=True, text=True,
                              errors="replace", timeout=60)
        return proc.stdout.splitlines()
    except Exception:
        return []


def scan_line(line):
    rid = doc = red = 0
    if RUNID and RUNID in line:
        rid = line.count(RUNID)
        if "[REDACTED]" in line:
            red = 1
        for address in addresses(line):
            if not is_doc_prefix(address):
                SENDER.add(address)
    for address in DOCS:
        doc += line.count(address)
    return rid, doc, red


def scan(lines):
    rid = doc = red = 0
    count = 0
    for line in lines:
        count += 1
        r, d, x = scan_line(line)
        rid += r
        doc += d
        red += x
    return rid, doc, red, count


def journal_cmd(start=None, stop=None, extra=None):
    cmd = ["journalctl", "-q", "--no-pager", "-o", "short-unix"]
    if start is not None:
        cmd += ["--since", "@%d" % start]
    if stop is not None:
        cmd += ["--until", "@%d" % stop]
    if extra:
        cmd += extra
    return cmd


def journal_scan():
    rid = doc = red = fw = fwrid = fwdoc = 0
    count = 0
    oldest = None
    for line in read_cmd(journal_cmd()):
        count += 1
        if oldest is None:
            match = re.match(r"^(\d{9,11})(?:\.\d+)?\s", line)
            if match:
                oldest = int(match.group(1))
        r, d, x = scan_line(line)
        rid += r
        doc += d
        red += x
        if "UFW" in line or "ufw" in line:
            fw += 1
            fwrid += r
            fwdoc += d
    if count == 0:
        out("STOP AND ASK: the journal returned 0 entries")
    if oldest is None:
        out("STOP AND ASK: the journal oldest entry cannot be read")
    return count, rid, doc, red, fw, fwrid, fwdoc, oldest


def containers():
    rows = []
    for line in read_cmd(["docker", "ps", "-a", "--filter",
                          "label=com.docker.compose.project=" + PROJECT,
                          "--format", "{{.Names}}\t{{.State}}"]):
        name, state = (line.rstrip().split("\t") + ["?"])[:2]
        rows.append((name, state))
    return rows


def container_scan(name):
    rid, doc, red, count = scan(
        read_cmd(journal_cmd(None, None, ["CONTAINER_NAME=" + name])))
    return rid, doc, red, count


def store_files():
    found = []
    for name in LOGS:
        found.extend(p for p in glob.glob("/var/log/" + name + "*")
                     if os.path.isfile(p))
    return sorted(set(found))


def oldest(path):
    when = mtime(path)
    best = None
    for line in open_lines(path):
        epoch = entry_epoch(line, when)
        if epoch is not None and (best is None or epoch < best):
            best = epoch
    return best


def other_files():
    found = []
    for base, dirs, files in os.walk("/var/log"):
        if base == "/var/log/journal" or base.startswith("/var/log/journal/"):
            dirs[:] = []
            continue
        for name in files:
            if any(name == log or name.startswith(log + ".") for log in LOGS):
                continue
            found.append(os.path.join(base, name))
    return sorted(found)


def leftover():
    found = []
    for base, _dirs, files in os.walk("/var/lib/docker/containers"):
        for name in files:
            if "local-logs" in base or name.endswith("-json.log"):
                path = os.path.join(base, name)
                try:
                    if os.path.getsize(path) > 0:
                        found.append(path)
                except OSError:
                    pass
    return found


def known_line():
    for path in store_files():
        for line in open_lines(path):
            if KNOWN_TS in line and KNOWN_TAG in line:
                out("known pre-fix line: %s | date %s | tag %s | length %d "
                    "(known earlier content, not a day-0 marker)"
                    % (path, KNOWN_TS, KNOWN_TAG, len(line.rstrip("\n"))))
                return
    out("known pre-fix line: gone (not found in the text logs)")


def db_name():
    for name, _state in containers():
        if name.endswith("-db-1"):
            return name
    return PROJECT + "-db-1"


def db_counts(start, stop):
    counts = {kind: 0 for kind in KINDS}
    other = total = marker = 0
    first = last = None
    for line in read_cmd(journal_cmd(start, stop,
                                     ["CONTAINER_NAME=" + db_name()])):
        total += 1
        stamp = re.match(r"^(\d{9,11})(?:\.\d+)?\s", line)
        if stamp:
            when = int(stamp.group(1))
            if first is None:
                first = when
            last = when
        match = KIND.search(line)
        if match:
            counts[match.group(1)] += 1
        else:
            other += 1
        if (RUNID and RUNID in line) or any(d in line for d in DOCS):
            marker += 1
    out("== db container journal (deploy end to cut-off) ==")
    out("lines: %d | %s" % (
        total, " | ".join("%s %d" % (kind, counts[kind]) for kind in KINDS)))
    out("db window: first entry %s | last entry %s"
        % (iso(first) if first is not None else "none",
           iso(last) if last is not None else "none"))
    out("other: %d | lines holding a day-0 marker: %d" % (other, marker))
    if total == 0:
        out("STOP AND ASK: the db journal window returned 0 lines")
    if marker:
        out("STOP AND ASK: a db line in the window holds a day-0 marker")


def sender_report():
    if not SENDER:
        out("sending-address: not applicable: not captured")
        out("lines holding only the sending address: not applicable")
        return
    prefixes = sorted({tag(address) for address in SENDER})
    out("sending-address keyed prefixes (HMAC-SHA256-12): %d %s"
        % (len(prefixes), ",".join(prefixes)))
    only = 0
    for line in read_cmd(journal_cmd()):
        if RUNID and RUNID in line:
            continue
        if any(address in line for address in SENDER):
            only += 1
    for name, _state in containers():
        for line in read_cmd(journal_cmd(None, None,
                                         ["CONTAINER_NAME=" + name])):
            if RUNID and RUNID in line:
                continue
            if any(address in line for address in SENDER):
                only += 1
    for path in store_files():
        for line in open_lines(path):
            if RUNID and RUNID in line:
                continue
            if any(address in line for address in SENDER):
                only += 1
    out("lines holding only the sending address (no run id): %d" % only)


def load_key():
    try:
        stat = os.stat(KEY)
        data = open(KEY, "rb").read().strip()
    except OSError:
        out("key file: ABSENT -- STOP AND ASK")
        return None
    out("key file: present (mode %o, %d bytes; never printed)"
        % (stat.st_mode & 0o777, stat.st_size))
    if not data or (stat.st_mode & 0o777) != 0o600:
        out("STOP AND ASK: the key file is empty or not root-only (mode 600)")
        return None
    return data


def main():
    global RUNID, DOCS, DOCSET, KEYB
    if len(sys.argv) < 6:
        out("usage: python3 /root/t035-inventory.py DEPLOY_EPOCH RUN_END "
            "CUTOFF RUNID DOCS")
        return 2
    try:
        deploy = int(sys.argv[1])
        end = int(sys.argv[2])
        cutoff = int(sys.argv[3])
    except ValueError:
        out("STOP AND ASK: the three times must be whole seconds")
        return 2
    RUNID = sys.argv[4].strip()
    DOCS = [d.strip() for d in sys.argv[5].split(",") if d.strip()]
    DOCSET.clear()
    for address in DOCS:
        DOCSET.add(address)
        try:
            DOCSET.add(str(ipaddress.ip_address(address)))
        except ValueError:
            pass
    if len(RUNID) < 16 or len(DOCS) < 4:
        out("STOP AND ASK: the run id or the four addresses are missing")
        return 2
    KEYB = load_key()
    if KEYB is None:
        return 2
    out("T-035 day-0 store inventory (read-only)")
    out("run end: @%d (%s)" % (end, iso(end)))
    out("cut-off: @%d (%s)" % (cutoff, iso(cutoff)))
    out("deploy end (db counts start): @%d (%s)" % (deploy, iso(deploy)))
    day0 = time.strftime("%Y-%m-%d", time.gmtime(cutoff + 3 * 3600))
    out("day 0 (Africa/Nairobi date of the cut-off): %s | time zone: %s"
        % (day0,
           " ".join(run(["timedatectl", "show", "-p", "Timezone",
                         "--value"])).strip()))
    out("markers (sha256-12): run-id %s; docs %s"
        % (sha12(RUNID), ",".join(sha12(d) for d in DOCS)))
    out("now: %s" % iso(int(time.time())))

    count, rid, doc, red, fw, fwrid, fwdoc, joldest = journal_scan()
    out("== (a) journal ==")
    out("entries searched: %d | run id occurrences: %d | "
        "documentation-address occurrences: %d | [REDACTED] lines with "
        "run id: %d" % (count, rid, doc, red))
    out("journal total (AUTHORITATIVE): run id %d | docs %d" % (rid, doc))
    out("journal oldest entry: %s (%s old)" % (iso(joldest), ago(joldest)))
    if joldest is not None and int(time.time()) - joldest > 6 * 86400:
        out("REPORT TO LEAD (S3): the journal oldest entry is older than 6 days")

    krid, kdoc, _kred, kcount = scan(
        read_cmd(["journalctl", "-q", "-k", "--no-pager", "-o",
                  "short-unix"]))
    out("kernel lines: %d | run id %d | docs %d" % (kcount, krid, kdoc))
    out("firewall lines in the journal: %d | run id %d | docs %d"
        % (fw, fwrid, fwdoc))

    out("per container (journal read by container name):")
    for name, state in containers():
        crid, cdoc, cred, ccount = container_scan(name)
        out("  %s [%s]: run id %d | docs %d | [REDACTED]+run id %d"
            % (name, state, crid, cdoc, cred))
        if crid == 0:
            if rid:
                out("    cross-check: 0 here; journal total %d is "
                    "AUTHORITATIVE" % rid)
            else:
                out("    cross-check: 0 here and 0 in the journal total")

    out("== (b) container log files ==")
    for name, state in containers():
        driver = "".join(run(["docker", "inspect", "-f",
                              "{{.HostConfig.LogConfig.Type}}", name])).strip()
        out("  %s | %s | %s" % (name, state, driver or "unknown"))
        if driver != "journald":
            out("  STOP AND ASK: a container is not on journald")
    left = leftover()
    out("json-file/local log files with content: %d" % len(left))
    for path in left:
        out("  %s" % path)
    if left:
        out("STOP AND ASK: a container log file outside the journal exists")

    out("== (c) text logs ==")
    files = store_files()
    if not files:
        out("STOP AND ASK: no syslog / kern.log / ufw.log / messages file")
    for path in files:
        crid, cdoc, _cred, _ccount = scan(open_lines(path))
        old = oldest(path)
        out("  %s | oldest dated line %s (%s old) | size %d | run id %d | "
            "docs %d" % (path, iso(old) if old is not None else "none",
                         ago(old) if old is not None else "?",
                         os.path.getsize(path), crid, cdoc))
        if old is not None and int(time.time()) - old > 6 * 86400:
            out("  REPORT TO LEAD (S3): this file is older than 6 days")

    out("== other /var/log files ==")
    others = other_files()
    bad = []
    for path in others:
        orid, odoc, _ored, _ocount = scan(open_lines(path))
        if orid or odoc:
            bad.append((path, orid, odoc))
    if bad:
        for path, orid, odoc in bad:
            out("  MARKER in %s: run id %d | docs %d" % (path, orid, odoc))
        out("STOP AND ASK (S4): a marker is in an out-of-scope store; "
            "delete nothing")
    else:
        out("  0 of %d other /var/log files hold a run-id or "
            "documentation-address marker" % len(others))

    db_counts(deploy, cutoff)
    known_line()
    out("== result ==")
    sender_report()
    out("journal totals (AUTHORITATIVE): run id %d | docs %d" % (rid, doc))
    out("expected: every store listed; a marker in an out-of-scope store is "
        "S4; a per-container 0 is accepted only with the journal total.")
    out("done.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
