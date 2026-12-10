# Putting the farm planner on the internet test copy — guide for komy

This is the sitting for TASK-010 of the farm-planner work (I-002). You will put
the newest version on the internet test copy (the DigitalOcean server), check
that the planner's own database is empty, switch the planner on, prove that no
plan link or answer appears in any log, prove that the site stays quick while
four plans are being made, and leave the planner **on** (komy's decision: no end
date).

Read it one step at a time. **Do not run several steps at once.** After each
step, paste back only what the step asks for. The lead checks each answer
before giving you the next step.

This guide is written for the copy's console on your Android tablet. You run
every console step. The timed requests in Part E are sent by the building
team's tester from one machine outside the server (the packet's method); there
you watch and paste the server's own answers.

---

## The five rules for the whole sitting

1. **Never show or paste a password, a key or the sending machine's internet
   address.** (The made-up test tokens written into this guide are not
   credentials; they are safe to type, but their log output is still never
   pasted.) The commands below print **setting names**, counts, statuses and
   dates only. They never print `app.env` or `.env` contents. If a command ever
   shows a value, stop and tell the lead — do not copy it.
2. **Made-up data only.** Every plan, helper, number and answer in this sitting
   is made up. If you see anything that looks real, stop and tell the lead.
3. **Only this copy.** Nothing here touches production, another Droplet, the
   repository or your own computer.
4. **A step that is not what the guide says is a stop, not a guess.** Say what
   you see, in words, and wait.
5. **Stopping is safe.** The planner's database is never dropped or renamed.
   Existing `app.env` lines are never edited or removed. The rollback section
   at the end puts the copy back if the lead decides to.

**The console's paste artefact.** This console once inserted `^[[200~` at the
start of a pasted block (2026-12-08) and broke the command. If you see those
characters, an unfinished `>` or `<<'EOF'` prompt, or a command did not run as
written: press Enter once, press `Ctrl-C` once to leave any unfinished block,
clear the line, and paste the block again from its first line. Never run a
half-finished block. Tell the lead, and treat the interrupted step as not done.
Every command that changes `app.env` is written as a single line for this
reason; paste those one line at a time.

**One more rule, for this sitting only:** from the moment the planner is
switched on (step 12), with no end date, anyone on the internet can use the
planner there. You accepted this on 2026-12-08 ("Widened exposure") and widened
it with the v018 approval on 2026-12-09 (no end date; you may switch it off at
any time). The next section says exactly what that means.

---

## Read this before you switch it on

You are accepting, from the switch-on with no end date (you may switch it off
at any time):

- **Data:** a stranger may type real farm answers into the form, so the copy
  could hold farm details that are not made up. Nobody checks each plan during
  that period.
- **Harm:** a visitor gets a plan built from made-up, unchecked rule tables with
  unapproved wording, and a real farmer could act on it.
- **No usage limit:** there is no daily limit and no visitor-address rule in
  this slice, so one sender or a bot can submit without limit, fill the planner
  database and hold the four call slots, so that others get the busy message.
- **Addresses:** each visitor's internet address is kept in the server log for up
  to 5 days, within the notice's 7-day limit.

What reduces it: the form has only fixed choices and numbers, with no name,
phone or exact-location field; every plan text comes from the stand-in and no
AI key is on the copy, so nothing leaves the copy; the "Pilot test copy" banner
and the "approximate" labels show; plans delete themselves 30 days after the
last visit; and this sitting checks the plans at its end.

**When it ends:** it does not have a planned end. The planner stays **on**
after this sitting with no end date (komy's v018 decision); I-001's new test
does **not** switch it off. You may switch it off at any time. This sitting
does **not** switch it off.

If you are not comfortable with that, stop now and tell the lead; the switch
stays off and the lead takes it from there.

---

## What the lead fills in before the sitting

| Item | Value |
| --- | --- |
| The copy's public address | `https://139-59-189-18.sslip.io` — check this is still the address; if not, use the one you are given |
| The platform folder on the server | `/root/nakuru-poultry-platform` |
| The commit this **second-resume** sitting deploys | `8c5f96020960c0ad9e9f309ce403512e22b3e5a1` (short: `8c5f960`) |
| The copy before the second-resume deploy | `b7fd1c8b9ddc13ce05a63b856a4233b3af5439ae` (the first resume's deploy); rollback versions allowed: `b7fd1c8`, `246c188`, `1edc74c`, `ead8dee`, with the switch off |
| GitHub's `main` before the second-resume sitting | the lead runs `pex.sh check-drift I-002`: main must still be `8c5f960`; if it moved, stop (S7) |
| CI on `8c5f960` | GitHub run 48470134153, `completed` / `success` (tester read it 2026-12-10). If the lead cannot confirm this, stop (S3) |
| CI on `b7fd1c8` (first resume) | GitHub run 48337501715, `completed` / `success`; recorded from the first resume |
| CI on `1edc74c` (paused base) | GitHub run 48205860311, `completed` / `success`; recorded from the paused sitting |
| The made-up run id | `T010-5c1e9a7d2b64` |
| The made-up log-run token | `4f3c2a19b8d7e6054f3c2a19b8d7e6054f3c2a19b8d7e6054f3c2a19b8d7e605` |
| The made-up switch-off-run token | 64 zeros: `0000000000000000000000000000000000000000000000000000000000000000` |
| The made-up forced-error token | `aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa` |
| The made-up final-check token | `9a8b7c6d5e4f30219a8b7c6d5e4f30219a8b7c6d5e4f30219a8b7c6d5e4f3021` |
| The made-up answers | length 10, width 6, metres, Nakuru, KES 200,000 to 500,000, 300 layers, borehole, solar, birds ready to lay, warm, flat and dry, first time |
| The timed pages | `GET /signin/`, the sign-in phone step (`POST /signin/`), `GET /orders/`, `GET /orders/<made-up id>/`, plus `GET /` |
| The timing client | the tester's session, from one machine outside the server (you watch) |
| The 60-second delay | already removed after the timing (steps 15-18) |

The tokens and the run id in this table are **made-up test values**, not
credentials: they are safe to type and they identify this sitting's requests.
They are still never pasted back from a log or a page; the search prints only
their short fingerprints.

The lead has also run `pex.sh check-drift I-002` before the second-resume
sitting (S7) and will run it again at the end (expected: main still `8c5f960`).

The timed order pages are requested **without signing in**, so they answer the
sign-in redirect (`302`). That is deliberate: no password and no sign-in code
is used anywhere in this sitting, and the timing still crosses the real front
door.

This sitting takes about **2 to 3 hours** (schedule 3 hours). It includes a
deploy whose image build takes several minutes on this 1 GB server, and up to
five timing attempts of about 2 minutes each.

**What to expect:** the four containers restart several times — for the deploy
(and its host settings), and again for each settings change below. No data is
lost; the named volumes stay.

---

## Set the copy's address once

Type this at the start of the console work and leave it set; later steps use
`$ADDR`:

```
ADDR=https://139-59-189-18.sslip.io
echo "$ADDR"
```

The copy's own public address is **not** a secret. The "never paste an address"
rule is about the **sending machine's** address and about log lines.

Also set these made-up values once (they are not secrets; they are used by the
paste blocks and by the tester's timing script):

```
RUNID=T010-5c1e9a7d2b64
TOK0=0000000000000000000000000000000000000000000000000000000000000000
TOK1=4f3c2a19b8d7e6054f3c2a19b8d7e6054f3c2a19b8d7e6054f3c2a19b8d7e605
TOK2=9a8b7c6d5e4f30219a8b7c6d5e4f30219a8b7c6d5e4f30219a8b7c6d5e4f3021
TOK3=aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa
```

If the console is reconnected, retype this block before the next step that uses
the names.

---

## Resuming on 2026-12-09 (after the pause at step 13)

The sitting paused at step 13 on 2026-12-09 because the web role had no rights
on `planner_plan`. T-028 fixed that (migration 0005, merged as `b7fd1c8`). The
copy now runs `1edc74c` with the switch off (the `NAKURU_PLANNER_PUBLIC` line was
removed) and the `GUNICORN_CMD_ARGS` line still present. The planner database is
empty (0 plans).

- **Steps 1-5 and 10-11 already passed and are not repeated.** Do not run them
  again. Their pasted results stay as the record.
- **Start at step 6** and run steps 6, 7, 8, 9, 11a, 12, 13, 14, 15, 16, 17,
  18, 19, 20, 21.
- **Set the console variables again** (the console was reconnected): rerun the
  `ADDR`, `RUNID`, `TOK0`-`TOK3` block above before step 6.
- **Set `RUN_WINDOW_START` again just before the resumed switch-on** (step 12),
  not before step 11. Step 19's search covers this new window; the paused
  sitting's step-11 start is not used.

> **The second resume below supersedes this list.** Steps 12-18 were run and
> passed on 2026-12-09; they are not repeated. Use the second-resume boxes only.

---

## Second resume (after TASK-013 and TASK-014) — 2026-12-10

The sitting stopped at step 19 on 2026-12-09: one `/var/log/syslog` line dated
`2026-12-09T10:23:37Z` (tag `0cfb38edafb5[3801]`, length 934, the db container
`nakuru-test-db-1`) held seven made-up form answers. PostgreSQL wrote the failed
planner INSERT from the paused step 13 run. TASK-013 and TASK-014 are merged;
main is `8c5f960`. The db service now starts PostgreSQL with
`log_min_error_statement=panic`, `log_error_verbosity=terse` and
`log_min_messages=log`. The planner stays **ON** throughout (no switch-off).
Steps 1-18 passed and are **not repeated**. Run `6R, 7R, 8R, AC7R, GAPR, 19R,
20R, 21R` in that order. Console variables are lost on reconnect: every box is
self-contained, and values from an earlier box are typed into the later box.

### 6R. Deploy to `8c5f960` (db recreated, volume kept)

1. `cd /root/nakuru-poultry-platform/deploy/server && docker compose ps -q db` — write down the **old db container id**.
2. `date -u +%FT%TZ` — write down the deploy start (UTC).
3. `date +%s` — write down the deploy start (epoch).
4. `cd /root/nakuru-poultry-platform && GIT_SSH_COMMAND="ssh -i /root/.ssh/github_deploy -o StrictHostKeyChecking=accept-new" git pull --ff-only git@github.com:solaeg-art/kenya-poultry.git main && SKIP_PULL=1 bash deploy/server/update.sh`
5. `cd /root/nakuru-poultry-platform/deploy/server && docker compose ps -q db` — write down the **new db container id**.
6. `date -u +%FT%TZ` — write down the deploy end (UTC).
7. `date +%s` — write down the deploy end (epoch).
8. `cd /root/nakuru-poultry-platform/deploy/server && docker compose ps`

**What you should see:** the pull fast-forwards `b7fd1c8..8c5f960`; the build;
`No migrations to apply.` from update.sh's own platform-database migrate (the
second resume adds no migration); the db service recreated with its **data
volume kept** (a restart of a few seconds; requests may fail briefly); web,
worker and caddy recreated; `Updated.`; no planner migration warning line.

**Paste back:** the old and new db ids, both times, the last 5 lines, whether
`Updated.` and `No migrations to apply.` appeared, the four container lines, and
whether any line said `error` or `Traceback`.

**If not:** not a fast-forward, `Permission denied`, a planner migration
warning, an error, a missing volume, or a container not up: **stop**. Do not
pull again or repair by hand.

### 7R. Confirm the version running

1. `cd /root/nakuru-poultry-platform && git rev-parse HEAD`
2. `cd /root/nakuru-poultry-platform/deploy/server && docker compose ps`
3. `cd /root/nakuru-poultry-platform/deploy/server && docker inspect -f '{{.Config.Image}}' "$(docker compose ps -q db)"`
4. `cd /root/nakuru-poultry-platform/deploy/server && docker inspect -f '{{range .Mounts}}{{.Name}} {{end}}' "$(docker compose ps -q db)"`
5. `cd /root/nakuru-poultry-platform/deploy/server && docker compose exec -T db psql -U postgres -d nakuru_planner -tAc "SELECT count(*) FROM planner_plan"` — record the plan count for AC7.

**What you should see:** `8c5f96020960c0ad9e9f309ce403512e22b3e5a1`; four
containers up (`db` also healthy); `postgres:16`; the data volume name
`nakuru-test_dbdata`; the planner plan count (recorded, not compared with zero).
**If not:** stop.

### 8R. The planner migrate on the recreated db

1. `cd /root/nakuru-poultry-platform/deploy/server && docker compose run --rm -T -e NAKURU_PROCESS=owner web python manage.py migrate --database planner --noinput`

**What you should see:** `No migrations to apply.` (TASK-013 and TASK-014 add
no migration; every table, row, role and right is kept). **If not:** stop.

### AC7R. Read the three settings on both databases as the web and worker logins

This is the new AC7. Each box is one command; it uses the running process's own
Django connections, so the web box reads as `nakuru_web` and the worker box as
`nakuru_worker`, each on `default` (platform) and `planner` databases.

1. One command (web):
```
cd /root/nakuru-poultry-platform/deploy/server && docker compose exec -T web python manage.py shell -c "from django.db import connections
for alias in ('default','planner'):
    with connections[alias].cursor() as cur:
        cur.execute(\"SELECT current_setting('log_min_messages'), current_setting('log_min_error_statement'), current_setting('log_error_verbosity'), current_setting('log_statement')\")
        row = cur.fetchone()
        print(alias, 'log_min_messages=', row[0], 'log_min_error_statement=', row[1], 'log_error_verbosity=', row[2], 'log_statement=', row[3])"
```
2. One command (worker), same body:
```
cd /root/nakuru-poultry-platform/deploy/server && docker compose exec -T worker python manage.py shell -c "from django.db import connections
for alias in ('default','planner'):
    with connections[alias].cursor() as cur:
        cur.execute(\"SELECT current_setting('log_min_messages'), current_setting('log_min_error_statement'), current_setting('log_error_verbosity'), current_setting('log_statement')\")
        row = cur.fetchone()
        print(alias, 'log_min_messages=', row[0], 'log_min_error_statement=', row[1], 'log_error_verbosity=', row[2], 'log_statement=', row[3])"
```
3. `date -u +%FT%TZ` — write down the AC7 pass time.
4. `date +%s` — this number is **AC7_EPOCH**, the AC7 pass time and the new window's start.

**What you should see:** four result lines (web default, web planner, worker
default, worker planner), each with `log_min_messages= log`,
`log_min_error_statement= panic`, `log_error_verbosity= terse`,
`log_statement= none`. **If any value differs:** stop and report under S9; the
switch stays as komy's decision has it (on). Do not change a database setting by
hand.

### GAPR. The gap count, @1796858560 to AC7_EPOCH (counts only)

Over the db container's journal, by container name (`nakuru-test-db-1`, which
covers both the old and new container ids), from `@1796858560` to the AC7 epoch
printed by AC7R. Replace `AC7_EPOCH` with that number in each box.

1. `journalctl -q --no-pager --since "@1796858560" --until "@AC7_EPOCH" CONTAINER_NAME=nakuru-test-db-1 | grep -c 'planner_plan'`
2. `journalctl -q --no-pager --since "@1796858560" --until "@AC7_EPOCH" CONTAINER_NAME=nakuru-test-db-1 | grep -E 'STATEMENT|DETAIL' | grep -v 'planner_plan' | wc -l`
3. `journalctl -q --no-pager --since "@1796858560" --until "@AC7_EPOCH" CONTAINER_NAME=nakuru-test-db-1 | python3 -c "import hashlib,sys; base='0000000000000000000000000000000000000000000000000000000000000000,4f3c2a19b8d7e6054f3c2a19b8d7e6054f3c2a19b8d7e6054f3c2a19b8d7e605,9a8b7c6d5e4f30219a8b7c6d5e4f30219a8b7c6d5e4f30219a8b7c6d5e4f3021,aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa,T010-5c1e9a7d2b64,borehole,ready_to_lay,k200k_to_500k,flat_dry,first_time,metres,solar,The house is,Each day the birds need'.split(','); terms=base+[hashlib.sha256(('T010-timing-%d-%d'%(a,i)).encode()).hexdigest() for a in range(1,6) for i in range(5)]; print(sum(1 for l in sys.stdin if any(t in l for t in terms)))"`

**Paste back:** the three counts and the two db container ids (6R/7R). These
are the packet's three figures. A gap line is reported, not a stop (it is
before the new window); any line **inside** the new window is a stop.

### 19R. The step 19 rerun (new window from AC7_EPOCH)

The console proved this route: paste the program as a `cat` block, check it,
run it once with all values inline, then remove it. Do not run the old step 19.

1. Paste this block as one block (the first and last lines are the heredoc):
```
cat > /root/t027-search.py <<'PY'
"""T-027 (I-002 TASK-010) second-resume log search. Read-only; counts only.

Usage (on the hosted copy):

    python3 /root/t027-search.py NEW_START END GAP_START DB_NAME OLD_DB NEW_DB TERMS

NEW_START is the AC7 pass epoch (the new window's start); END is now; GAP_START
is 1796858560; DB_NAME is nakuru-test-db-1; OLD_DB and NEW_DB are the db
container ids before and after the second-resume deploy; TERMS is the
comma-separated term list (the five timing attempts' tokens are added here).

It prints counts and short sha256 prefixes only: never a log line, a token, a
value, an address or a timestamp's message content. A match dated inside the
new window, or an undated match, is a stop. Known and other pre-window text-log
lines are reported by timestamp, tag, length and term fingerprints.
"""
import datetime
import glob
import gzip
import hashlib
import os
import re
import subprocess
import sys

new_start = int(sys.argv[1])
end = int(sys.argv[2])
gap_start = int(sys.argv[3])
db_name = sys.argv[4]
old_db = sys.argv[5]
new_db = sys.argv[6]
terms = [t for t in sys.argv[7].split(",") if t]
for attempt in range(1, 6):
    for index in range(5):
        terms.append(hashlib.sha256(
            ("T010-timing-%d-%d" % (attempt, index)).encode()).hexdigest())
terms = list(dict.fromkeys(terms))
label = {t: hashlib.sha256(t.encode()).hexdigest()[:12] for t in terms}
logs = ("syslog", "kern.log", "ufw.log", "messages")
known_ts = "2026-12-09T10:23:37"
known_tag = "0cfb38edafb5[3801]"


def iso(epoch):
    return datetime.datetime.fromtimestamp(
        epoch, datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def scan(lines):
    counts = {t: 0 for t in terms}
    for line in lines:
        for term in terms:
            if term in line:
                counts[term] += 1
    return counts


def journal(start, stop, *extra):
    cmd = ["journalctl", "-q", "--no-pager", "-o", "cat",
           "--since", "@%d" % start, "--until", "@%d" % stop] + list(extra)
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


def show(name, counts):
    hits = {label[t]: c for t, c in counts.items() if c}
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


def tag_of(line):
    match = re.search(r"([0-9a-f]{12}\[\d+\])", line)
    return match.group(1) if match else "?"


def hits_of(line):
    return sorted(label[t] for t in terms if t in line)


print("window @%d (%s) .. @%d (%s)" % (
    new_start, iso(new_start), end, iso(end)))
print("gap @%d (%s) .. @%d (%s)" % (
    gap_start, iso(gap_start), new_start, iso(new_start)))
print("db=%s ids=%s,%s" % (db_name, old_db, new_db))

gap_lines = journal(gap_start, new_start, "CONTAINER_NAME=" + db_name)
print("gap planner_plan lines: %d" % sum(
    1 for line in gap_lines if "planner_plan" in line))
print("gap other STATEMENT/DETAIL lines: %d" % sum(
    1 for line in gap_lines
    if ("STATEMENT" in line or "DETAIL" in line) and "planner_plan" not in line))
print("gap search-term lines: %d" % sum(
    1 for line in gap_lines if any(term in line for term in terms)))

db_new = journal(new_start, end, "CONTAINER_NAME=" + db_name)
for kind in ("ERROR", "WARNING", "STATEMENT", "DETAIL"):
    print("db new-window %s lines: %d" % (
        kind, sum(1 for line in db_new if kind in line)))

bad = show("journal (all)", scan(journal(new_start, end)))
try:
    names = subprocess.run(
        ["docker", "ps", "-a", "--filter",
         "label=com.docker.compose.project=nakuru-test",
         "--format", "{{.Names}}"],
        capture_output=True, text=True, timeout=30).stdout.split()
except Exception:
    names = []
for name in names:
    bad |= show("journal " + name,
                scan(journal(new_start, end, "CONTAINER_NAME=" + name)))

text_files = []
for pattern in ("/var/log/syslog*", "/var/log/kern.log*",
                "/var/log/ufw.log*", "/var/log/messages*"):
    text_files.extend(p for p in glob.glob(pattern) if os.path.isfile(p))
others = []
for base, dirs, files in os.walk("/var/log"):
    if base == "/var/log/journal" or base.startswith("/var/log/journal/"):
        dirs[:] = []
        continue
    for name in files:
        if any(name == log or name.startswith(log + ".") for log in logs):
            continue
        others.append(os.path.join(base, name))

known = before = inside = undated = 0
for path in sorted(set(text_files) | set(others)):
    for line in lines_of(path):
        if not any(term in line for term in terms):
            continue
        moment = ts_of(line)
        length = len(line.rstrip("\n"))
        fingerprints = hits_of(line)
        if moment is None:
            undated += 1
            print("UNDATED MATCH", path, "length", length,
                  "terms", fingerprints)
        elif iso(moment).startswith(known_ts) and known_tag in line:
            known += 1
            print("KNOWN", path, "timestamp", iso(moment),
                  "tag", tag_of(line), "length", length,
                  "terms", fingerprints)
        elif moment >= new_start:
            inside += 1
            print("MATCH INSIDE NEW WINDOW", path, "timestamp", iso(moment),
                  "tag", tag_of(line), "length", length,
                  "terms", fingerprints)
        else:
            before += 1
            print("BEFORE NEW WINDOW", path, "timestamp", iso(moment),
                  "tag", tag_of(line), "length", length,
                  "terms", fingerprints)

print("known lines: %d" % known)
print("before-new-window lines: %d" % before)
print("inside-new-window lines: %d" % inside)
print("undated lines: %d" % undated)
print("RESULT:", "STOP" if (bad or inside or undated)
      else "ZERO MATCHES IN NEW WINDOW; PRE-WINDOW LINES REPORTED")
PY
```
2. `sha256sum /root/t027-search.py; wc -l /root/t027-search.py`
   **What you should see:** the full sha256 `b916508ebfc65045311ddfbf4fd3e1f06e7f02a5cbe2984c5993165116bc3713` (first 12: `b916508ebfc6`) and `189 /root/t027-search.py`. If either differs, **stop**; do not run the program.
3. One line, all values inline (replace `AC7_EPOCH`, `OLD_DB`, `NEW_DB` with the values from AC7R, 6R and 7R; keep the quoted term list):
   `python3 /root/t027-search.py AC7_EPOCH "$(date +%s)" 1796858560 nakuru-test-db-1 OLD_DB NEW_DB "0000000000000000000000000000000000000000000000000000000000000000,4f3c2a19b8d7e6054f3c2a19b8d7e6054f3c2a19b8d7e6054f3c2a19b8d7e605,9a8b7c6d5e4f30219a8b7c6d5e4f30219a8b7c6d5e4f30219a8b7c6d5e4f3021,aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa,T010-5c1e9a7d2b64,borehole,ready_to_lay,k200k_to_500k,flat_dry,first_time,metres,solar,The house is,Each day the birds need"`
4. `rm /root/t027-search.py`

**What you should see:** the gap figures (they should match GAPR), `db
new-window ERROR/WARNING/STATEMENT/DETAIL` counts (expected `0`), `ok … 0
matches` for the journal and each container, and the text-log part with:
- one `KNOWN` line: `/var/log/syslog`, timestamp `2026-12-09T10:23:37Z`, tag
  `0cfb38edafb5[3801]`, length `934`, seven term fingerprints (the seven
  submitted values; no token, run id, timing token or stand-in phrase);
- any `BEFORE NEW WINDOW` line dated before the AC7 epoch, reported with its
  timestamp/tag/length/fingerprints (not a stop);
- `inside-new-window lines: 0`, `undated lines: 0`, and `RESULT: ZERO MATCHES
  IN NEW WINDOW; PRE-WINDOW LINES REPORTED`.
No line content is printed.

**Paste back:** the whole output (counts, timestamps, tags, length and
fingerprints only).

**If not:** any `MATCH` in the journal, any `MATCH INSIDE NEW WINDOW`, any
`UNDATED MATCH`, or an `inside-new-window lines` count above 0 is a **stop**:
do not delete anything; tell the lead with the store, timestamp, tag, length and
fingerprints. A `BEFORE NEW WINDOW` line is reported, not a stop. Any `db
new-window` count above 0 is recorded and told to the lead; do not delete.

### 20R. End state, AC6 plans, and the go-live time

1. `cd /root/nakuru-poultry-platform/deploy/server && docker compose exec -T db psql -U postgres -d nakuru_planner -tAc "SELECT count(*) FROM planner_plan"`
2. `cd /root/nakuru-poultry-platform/deploy/server && docker compose exec -T db psql -U postgres -d nakuru_planner -c "SELECT id, created_at AT TIME ZONE 'UTC' AS created_utc FROM planner_plan ORDER BY created_at"`
3. Compare the count and times with the scripted runs (step 13, the timing attempts, step 18) and with any visitor plans made while the planner was on during the pause. Under AC6 and komy's "Keep the rule": plans not made by the tester are counted and deleted at the end; with the lead's go-ahead delete only those exact ids:
   `cd /root/nakuru-poultry-platform/deploy/server && docker compose exec -T db psql -U postgres -d nakuru_planner -c "DELETE FROM planner_plan WHERE id = 'THE_ID'"`
   Record the number deleted and report it under S6. Never delete a tester row.
4. `cd /root/nakuru-poultry-platform/deploy/server && docker compose exec -T web python manage.py shell -c "from apps.planner.views import public_on; print('switch on:', public_on())"`
5. `curl -s -o /dev/null -w 'form %{http_code}\n' --max-time 15 "https://139-59-189-18.sslip.io/planner/en/"`
6. `cd /root/nakuru-poultry-platform && git rev-parse HEAD`
7. `date -u +%FT%TZ`
8. `date +%s`
9. `timedatectl | grep -E 'Time zone|Local time|Universal time'`

**What you should see:** the plan count and times; `switch on: True`; `form
200`; `8c5f960…`; the **go-live time** (UTC and epoch) and the server's time
zone. The planner stays on **with no end date** (komy's v018 decision); this
sitting does not switch it off. Record the go-live time and the plan count for
I-001.

**If not:** a plan not made by the tester is deleted and reported under S6; a
switch not on, a form not 200, or a setting entry left behind is a stop.

### 21R. Tell the lead the sitting is done

Send one short message: "Sitting done."; the commit before the second-resume
deploy (`b7fd1c8…`) and after (`8c5f960…`); the go-live time in UTC (both
formats) and the time zone; the switch state (`on`) and that it has no end date;
the plan count, times and any deleted rows; AC7's values and `AC7_EPOCH`; the
gap's three counts; the search result with the known line and any pre-window
lines; the timing result; and **the planner stays on with no end date; do not
switch it off.**

The lead records the result and copies the go-live facts to I-001 for its new
day 0 (after this deploy). **Do not change the copy after this sitting.**

---

# Part A — record the before-state (nothing is changed)

> Steps 1-5 passed on 2026-12-09 and are not repeated on the resume. They are
> kept below as the record; do not run them again.

## Step 1. Open the server console and record the version

On the DigitalOcean page for the **test** Droplet (`ubuntu-s-1vcpu-1gb-lon1`),
click **Access**, then **Launch Droplet Console**. A terminal opens in the
browser, already logged in as `root`. Paste:

```
cd /root/nakuru-poultry-platform
git rev-parse HEAD
git branch --show-current
git status --porcelain
```

**What you should see:** `ead8dee2399bec3b2f54e8ddb97a2b842336e3f1`; a blank
branch line (the copy was left on a fixed commit) or `main`; nothing after
`git status --porcelain`.

**Paste back:** the full commit, the branch line (or "blank"), and "clean" or
the file names you see.

**If not:** if the commit is not `ead8dee…`, or files are listed, **stop** —
the copy is not in the state the packet recorded. Do not pull or repair it.

## Step 2. Record the settings entry names and the "before" fingerprint

These print **names only**, never values.

```
cd /root/nakuru-poultry-platform/deploy/server
grep -oE '^[A-Za-z_][A-Za-z0-9_]*' .env app.env | sort
BEFORE_N=$(wc -l < app.env)
echo "app.env lines: $BEFORE_N"
sha256sum .env app.env
head -n "$BEFORE_N" app.env | sha256sum
```

**What you should see:** a list of setting names, each with its file (`.env:`
or `app.env:`); a line count of `22` on the 2026-12-08 copy (21 entries plus
setup's comment line — the "21" in the earlier sitting record is the entry
count); two `sha256` fingerprints for the files, and one more for the first
`$BEFORE_N` lines of `app.env`.

The last fingerprint is the one that proves, at the end, that every line that
exists now is unchanged. It does not reveal a value.

**Paste back:** the name list, the line count and the three fingerprints.

**If not:** if a line contains `=value`, do not paste it; say "a line showed a
value" and stop.

Also check, by name only, that no AI key is present:

```
grep -Eo '^[A-Za-z_][A-Za-z0-9_]*' .env app.env | grep -Ei 'anthropic|claude|openai|api_key' || echo 'no AI key name'
```

**What you should see:** `no AI key name`.

**Paste back:** that word. **If a name is listed:** stop; do not open it.

Also check the names you are about to add are **not already there**:

```
grep -Eo '^[A-Za-z_][A-Za-z0-9_]*' .env app.env | sed 's/.*://' | grep -E '^(GUNICORN_CMD_ARGS|NAKURU_PLANNER_PUBLIC|NAKURU_PLANNER_STANDIN_DELAY|NAKURU_DB_PLANNER_NAME)$' || echo 'none of the new names is present'
```

**What you should see:** `none of the new names is present`. If one is present,
**stop**: this guide appends new entries and must not create a duplicate or edit
an existing line.

## Step 3. Record that the planner client is the stand-in (AC1)

```
cd /root/nakuru-poultry-platform/deploy/server
docker compose exec -T web python manage.py shell -c "from django.conf import settings; from apps.planner import client; print('ai credential set:', bool(getattr(settings, 'PLANNER_AI_CREDENTIAL', None))); print('client LIVE:', client.LIVE); print('admins:', len(settings.ADMINS))"
```

**What you should see:** `ai credential set: False`, `client LIVE: False`,
`admins: 0`. The stand-in is the only client in this slice; `LIVE = False` is
set in the code, not by a setting.

**Paste back:** the three lines (the words/numbers only).

**If not:** if the credential is set, `LIVE` is True, or `admins` is not 0,
**stop** and tell the lead — the copy is not in the recorded state.

## Step 4. List the planner database's tables and confirm zero plans

This is read-only. It must happen **before the switch goes on**.

```
cd /root/nakuru-poultry-platform/deploy/server
docker compose exec -T db psql -U postgres -d nakuru_planner -c '\dt'
docker compose exec -T db psql -U postgres -d nakuru_planner -tAc "SELECT count(*) FROM planner_plan"
docker compose exec -T db psql -U postgres -d nakuru_planner -tAc "SELECT count(*) FROM django_migrations"
```

**What you should see:** a table list with the planner's `planner_plan` table
and Django's `django_migrations` record; then `0` plans; then a migration count
(not zero, that is normal — every app's migrations were recorded there on
2026-12-08).

If another app's table appears, **record its name** and tell the lead: the
table is left alone (it is empty and never read), and the lead records a router
finding. If **any** unexpected table holds a row, that is S6: **stop**, leave
the switch off, and report the table name and count.

**Paste back:** the table list, the plan count, the migration count, and "no
other table" or the extra table's name and row count.

**If not:** if `planner_plan` does not exist, or the plan count is not `0`,
**stop**. Any plan row before the switch is S6; the switch stays off.

## Step 5. Confirm the copy holds made-up data only, and the planner is off

On the tablet:

1. Open `https://139-59-189-18.sslip.io/` in the tablet's browser. The banner
   should say this is a pilot test copy with made-up data only.
2. Look for a **"Farm planner"** link or tab. There should be **none**: the
   switch is off. Do not open any planner form, and do not sign in.

**Paste back:** one sentence, for example: "Banner says made-up data only; no
Farm planner link; nothing looked real."

**If not:** if the banner says something else, anything looks real, or a Farm
planner link is already visible, **stop** before the deploy.

---

# Part B — deploy `main` at `b7fd1c8` (AC1, resumed start state)

## Step 6. Deploy by the browser-console route, host step as normal

This is the runbook's own line, unchanged, with the read-only deploy key. On the
resume it fast-forwards the copy from `1edc74c` to `b7fd1c8`, applies the host
log settings, rebuilds, updates the database and restarts. It takes several
minutes and ends with `Updated.` (one command, one line):

```
cd /root/nakuru-poultry-platform && GIT_SSH_COMMAND="ssh -i /root/.ssh/github_deploy -o StrictHostKeyChecking=accept-new" git pull --ff-only git@github.com:solaeg-art/kenya-poultry.git main && SKIP_PULL=1 bash deploy/server/update.sh
```

**What it does, in order:** downloads `main`; applies the host log settings;
rebuilds the web image; starts the database; runs the platform database changes
in a one-off owner container; recreates the web process, the worker and the
front door; runs the log clean-up. The host step is the one I-001 added and
you chose to run it as normal (no `SKIP_HOST`).

**What you should see:** build output, the database changes, and finally
`Updated.` The deploy's own migrate runs on the **platform** database and prints
`Applying planner.0005_planner_database_rights... OK` (recorded only there; it
runs no statement on the platform database). Record that line; the real planner
migration is step 8.

**Paste back:** the last 5 lines; whether `Updated.` appeared and whether the
`Applying planner.0005_planner_database_rights... OK` line appeared; whether any line
contained `error` or `Traceback` (say "one line said error"; do not paste a
line that looks like a secret). Also say whether you saw this exact line:

```
Your models in app(s): 'planner' have changes that are not yet reflected in a migration
```

**Stop at the first of these:**

- **The planner warning line above appears:** **stop** and report under S9
  before the switch goes on. The deploy at `b7fd1c8` must not print it.
- **`Permission denied (publickey)`:** the deploy key is missing. Stop; do not
  try a password or another key.
- **`Not possible to fast-forward` / `refusing to merge`:** stop; do not force.
- **A `Stopped:` line from the host step:** stop; paste it and any `Rewrote`
  lines; do not repair it.
- **A database change fails:** stop; paste the last 5 lines (redacted).
- **Anything else:** stop at the error; paste the last 5 lines, redacted.

Do not run any later step until the lead has read this paste-back.

## Step 7. Confirm the new version is running

Run these **one line at a time**:

1. `cd /root/nakuru-poultry-platform`
2. `git rev-parse HEAD`
3. `cd deploy/server`
4. `docker compose ps`

**What you should see:** `b7fd1c8b9ddc13ce05a63b856a4233b3af5439ae`, and four
containers `Up` (`db` also `healthy`).

**Paste back:** the commit and the four container lines (names and states).

**If not:** if the commit is not `b7fd1c8`, or a container is not up, **stop**.
Do not pull again or restart anything on your own.

## Step 8. Let the planner database exist and apply migration 0005

The planner database was created empty on 2026-12-08; migrations 0001 to 0004
were applied there. TASK-012's `0005_planner_database_rights` is the only new
planner migration (grant statements only, no table change). Run these **one line
at a time**:

1. `cd /root/nakuru-poultry-platform/deploy/server`
2. `docker compose run --rm -T -e NAKURU_PROCESS=owner web python manage.py create_planner_database`
3. `docker compose run --rm -T -e NAKURU_PROCESS=owner web python manage.py migrate --database planner --noinput`

**What you should see:** `planner database nakuru_planner already exists`, then
`Applying planner.0005_planner_database_rights... OK`.

**Paste back:** both result lines.

**If not:** if the command says it **created** the database, or the migration
line is not `Applying planner.0005_planner_database_rights... OK`, **stop** and
report. Do not continue to the switch.

## Step 9. The planner database, again, after the deploy

Read-only, before the switch goes on. Run these **one line at a time**:

1. `cd /root/nakuru-poultry-platform/deploy/server`
2. `docker compose exec -T db psql -U postgres -d nakuru_planner -c '\dt'`
3. `docker compose exec -T db psql -U postgres -d nakuru_planner -tAc "SELECT count(*) FROM planner_plan"`

**What you should see:** the same table list as step 4 and `0` plans.

**Paste back:** the list and the `0`.

**If not:** any plan row, or any unexpected table with a row, is **S6**: stop,
leave the switch off, and report.

---

# Part C — the log places, the switch-off run, then switch on

## Step 10. Record every place the copy keeps logs (AC2, SPIKE-005 inventory; passed 2026-12-09, not repeated)

This is the inventory of places and periods. Nothing here changes anything.

**(10a) Every container's log driver, and the journal's configured limit:**

```
cd /root/nakuru-poultry-platform/deploy/server
for c in $(docker ps -aq --filter label=com.docker.compose.project=nakuru-test); do docker inspect -f '{{.Name}} {{.HostConfig.LogConfig.Type}}' "$c"; done
grep -E '^(MaxRetentionSec|MaxFileSec)=' /etc/systemd/journald.conf.d/nakuru-logs.conf
journalctl --disk-usage
date -u -d @$(journalctl -q --no-pager -o short-unix | head -n 1 | cut -d. -f1) +%FT%TZ
CADDY=$(docker compose ps --format '{{.Name}}' caddy)
journalctl -q --no-pager --since '-1 day' CONTAINER_NAME="$CADDY" | wc -l
journalctl -q --no-pager --since '-1 day' CONTAINER_NAME="$CADDY" | grep -c 'http.log.access' || true
```

**What you should see:** four containers, each `journald`; `MaxRetentionSec=5day`
and `MaxFileSec=1day`; a disk-usage line; the journal's oldest entry as a UTC
date (it must be no more than 7 days old; the configured limit is 5); the
Caddy container's last-day journal line count and the number of its
access-log lines (expected `0` — the Caddy file configures no access log). This
is the observation the inventory needs: if the access-log count is above 0,
the request paths (and any token in them) are kept there; **stop and tell the
lead** before step 12 rather than declaring the inventory clean.

**(10b) The text logs' rotation and their oldest dates:**

```
grep -E '^(/var/log|daily|rotate|compress|delaycompress)' /etc/logrotate.d/nakuru-logs
for f in /var/log/syslog* /var/log/kern.log* /var/log/ufw.log* /var/log/messages*; do [ -f "$f" ] && printf '%s | mtime %s | size %s | first %s\n' "$f" "$(stat -c %y "$f" | cut -d. -f1)" "$(stat -c %s "$f")" "$(zcat -f "$f" 2>/dev/null | grep -m1 -aoE '[0-9]{4}-[0-9]{2}-[0-9]{2}[T ][0-9]{2}:[0-9]{2}:[0-9]{2}' || true)"; done
```

**What you should see:** the four logs, `daily`, `rotate 5`; file names with
sizes, modification times and the first timestamp found (blank for a compressed
or binary file; the modification time is then what is used). The oldest
timestamp must be no more than 7 days old.

**(10c) No leftover container log files, the app's logging, and the platform
database's log tables:**

```
find /var/lib/docker/containers -name '*-json.log' -size +0c 2>/dev/null | wc -l
find /var/lib/docker/containers -path '*local-logs*' -type f 2>/dev/null | wc -l
docker compose exec -T web python manage.py shell -c "from django.conf import settings; print('handlers:', sorted(settings.LOGGING['handlers']))"
docker compose exec -T db psql -U postgres -d nakuru -tAc "SELECT tablename FROM pg_tables WHERE schemaname='public' AND tablename IN ('core_eventlog','core_accesslog','core_jobrun','core_alert') ORDER BY 1"
```

**What you should see:** `0` and `0`; `handlers: ['console']` (the app writes to
the journal; it has no log file of its own); the four table names
`core_accesslog`, `core_alert`, `core_eventlog`, `core_jobrun` (the access log
is on the audit connection; the other three on the platform database).

**Paste back:** (10a) the four driver lines, the two limit lines, the disk line,
the oldest date, the Caddy line counts; (10b) the config lines and file list;
(10c) the two numbers, the handlers line and the four table names.

**If not:** a driver is not `journald`, a limit is missing, a log-file count is
not 0, or a table name is missing: **stop**. Do not delete anything.

What the lead records as the inventory: the host journal (all four containers
and kernel, at most 5 days); Caddy (journald, 5 days; observed access-log lines
as pasted in 10a — expected 0); gunicorn and Django (journald, 5 days; no access
log, so no form values); the four text logs (daily, 5 copies, about 5 days); no
Docker JSON log files; no app file log; the platform database's
`core_eventlog` and `core_accesslog` (audit connection) hold actor ids, actions
and outcomes with `retain_until` three years after the event, and no name, phone
or address; `core_jobrun` and `core_alert` hold job names/counts and alert
kinds/messages, no address; the planner's own counter tables hold a day and
numbers only. No planner request writes any of these log tables (the planner
views call no policy event or refusal). No admin address is set (`ADMINS` is
empty), so Django sends no error email; the copy's mail backend is the
file-based one writing to `/app/var/mail` inside the web container (lost on
restart). Visitor addresses are in the journal and the syslog copies only, both
not over 5 days — the 7-day rule holds.

## Step 11. The run with the switch off (passed 2026-12-09; not repeated)

The switch is still off. Every planner address must answer the same fixed
"not available" page. These requests carry made-up tokens in their paths; they
do not create a plan.

First record the search window's start (used again in step 19):

```
date -u +%FT%TZ
RUN_WINDOW_START=$(date +%s)
echo "window starts @$RUN_WINDOW_START"
```

Then the run:

1. `for p in "/planner/en/submit/" "/planner/en/p/$TOK0/" "/planner/en/p/${TOK0})/" "/planner/en/p/${TOK0}./" "/planner/en/p/${TOK0}]/" "/planner/xx/$RUNID/" "/planner/en/p/$TOK0/extra/"; do printf '%s ' "$p"; curl -g -s -o /dev/null -w '%{http_code}\n' --max-time 15 "$ADDR$p"; done`
2. `curl -s --max-time 15 -X POST --data "form_token=$TOK0&length=10&width=6&unit=metres&county=Nakuru&budget_band=k200k_to_500k&layers=300&water_source=borehole&power=solar&flock_start=ready_to_lay&warmth=warm&ground=flat_dry&experience=first_time" -o /dev/null -w 'POST submit %{http_code}\n' "$ADDR/planner/en/submit/"`
3. `curl -s --max-time 15 "$ADDR/planner/en/" | grep -c 'The farm planner is not available right now' | sed 's/^/not-available page: /'`

The `-g` on the loop's `curl` stops curl treating `]` as a glob; it is required
for the `]` path (the paused sitting's defect).

**What you should see:** `200` on every line, and `not-available page: 1` (this
string appears once; the page's title also says "not available", so do not grep
for the shorter phrase).

**Paste back:** the status lines and the last number.

**If not:** any status is not `200`, or the page text is not found, **stop** —
the switch is not off, or the copy is not the version this guide expects.

## Step 11a. The planner database rights before the switch (new on resume)

This is the check readiness-016 F-039 asks for: **all four** table rights for
**both** logins and schema `USAGE` for **both**. Run these **one line at a
time**:

1. `cd /root/nakuru-poultry-platform/deploy/server`
2. `docker compose exec -T db psql -U postgres -d nakuru_planner -tAc "SELECT 'web', has_table_privilege('nakuru_web','planner_plan','SELECT'), has_table_privilege('nakuru_web','planner_plan','INSERT'), has_table_privilege('nakuru_web','planner_plan','UPDATE'), has_table_privilege('nakuru_web','planner_plan','DELETE'), has_schema_privilege('nakuru_web','public','USAGE')"`
3. `docker compose exec -T db psql -U postgres -d nakuru_planner -tAc "SELECT 'worker', has_table_privilege('nakuru_worker','planner_plan','SELECT'), has_table_privilege('nakuru_worker','planner_plan','INSERT'), has_table_privilege('nakuru_worker','planner_plan','UPDATE'), has_table_privilege('nakuru_worker','planner_plan','DELETE'), has_schema_privilege('nakuru_worker','public','USAGE')"`

**What you should see:** `web|t|t|t|t|t` and `worker|t|t|t|t|t` (the labels may
print with spaces). Every value must be `t`; the order is SELECT, INSERT, UPDATE,
DELETE, schema USAGE.

**Paste back:** both lines.

**If not:** any `f` is a stop before the switch; report it and do not continue.

## Step 12. Switch the planner on (the thread values are already set)

The `GUNICORN_CMD_ARGS` line is already in `app.env` from the paused sitting and
must **not** be added again. This step checks it is there exactly once, checks
the switch name is absent, and adds only `NAKURU_PLANNER_PUBLIC=on`. Run these
**one line at a time**:

1. `date -u +%FT%TZ`
2. `RUN_WINDOW_START=$(date +%s); echo "window starts @$RUN_WINDOW_START"`
3. `cd /root/nakuru-poultry-platform/deploy/server`
4. `grep -c '^GUNICORN_CMD_ARGS=' app.env`
5. `grep -c '^NAKURU_PLANNER_PUBLIC=' app.env`
6. `printf 'NAKURU_PLANNER_PUBLIC=on\n' >> app.env`
7. `grep -oE '^(GUNICORN_CMD_ARGS|NAKURU_PLANNER_PUBLIC)' app.env | sort -u`
8. `docker compose up -d --wait --force-recreate web worker`
9. `docker compose ps`

**What you should see:** `1` from item 4 (the thread values are there once), `0`
from item 5 (the switch is off), then the two names; the web and worker
recreated; both `Up`. The thread value stays unquoted
(`GUNICORN_CMD_ARGS=--threads 8 --timeout 120`), so every Compose version passes
it through unchanged.

**Paste back:** the window start (both formats), the two counts, the two names,
and the two container lines.

**If not:** if item 4 is not `1` or item 5 is not `0`, **stop**; do not add a
duplicate or edit an existing line. If either container is not `Up`, stop.

Then check the switch and the process (AC5). Run these **one line at a time**:

1. `docker compose exec -T web python manage.py shell -c "from apps.planner.views import public_on; print('switch on:', public_on())"`
2. `docker compose exec -T web sh -c 'tr "\0" "\n" < /proc/1/cmdline; echo; echo "children:"; cat /proc/1/task/1/children 2>/dev/null | wc -w; tr "\0" "\n" < /proc/1/environ | grep "^GUNICORN_CMD_ARGS="'`
3. `WEB=$(docker compose ps --format '{{.Name}}' web); CID=$(docker compose ps -q web); STARTED=$(date -d "$(docker inspect -f '{{.State.StartedAt}}' "$CID")" +%s); journalctl -q --no-pager --since "@$STARTED" CONTAINER_NAME="$WEB" | grep -E 'Using worker|Booting worker' | tail -5`
4. `WEB=$(docker compose ps --format '{{.Name}}' web); CID=$(docker compose ps -q web); STARTED=$(date -d "$(docker inspect -f '{{.State.StartedAt}}' "$CID")" +%s); journalctl -q --no-pager --since "@$STARTED" CONTAINER_NAME="$WEB" | grep -c 'Booting worker'`
5. `curl -s -o /dev/null -w 'form %{http_code}\n' --max-time 15 "$ADDR/planner/en/"`

**What you should see:** `switch on: True`; the gunicorn command line
(`gunicorn config.wsgi --bind 0.0.0.0:8000 --workers 2` — gunicorn parses the
environment values separately, so they do not appear in this command line);
`children: 2`; `GUNICORN_CMD_ARGS=--threads 8 --timeout 120`; a
`Using worker: gthread` line; two `Booting worker` lines; `2` from the last
count; `form 200`.

The worker count uses `/proc/1/task/1/children` (a procfs file), not `pgrep`:
`python:3.12-slim` carries no `procps`, so `pgrep`/`ps` cannot be relied on
inside this container. The `Booting worker` count is the second, independent
check. If the children file is not exposed in the container and prints `0`, the
two `Booting worker` lines and the `2` from the count are the authoritative
worker count; do not stop on a missing children file, but do stop if the
`Booting worker` count is not 2.

**Paste back:** the switch line, the command line, the `children:` line, the
`GUNICORN_CMD_ARGS` line, the gunicorn lines, the count, and the form status.

**If not:** if the switch is False, the form is not 200, the worker type is not
`gthread`, or the children/Booting-worker count is not 2, **stop**. Do not
continue to the log run.

The value printed for `GUNICORN_CMD_ARGS` is **ours**, not a secret; never print
any other environment line.

From now until the end, **do not use the planner in the tablet's browser** —
the plans must all come from the scripted runs below.

---

# Part D — the switch-on log run (AC2)

## Step 13. The scripted run with the switch on

This sends one real made-up plan and every planner path the packet lists, then
prints statuses only. The token is the made-up value set at the start; the plan
page shows its private link with that token.

Run these **one line at a time**:

1. `printf 'submit '; curl -s --max-time 90 -o /dev/null -w '%{http_code}\n' -X POST --data "form_token=$TOK1&length=10&width=6&unit=metres&county=Nakuru&budget_band=k200k_to_500k&layers=300&water_source=borehole&power=solar&flock_start=ready_to_lay&warmth=warm&ground=flat_dry&experience=first_time" "$ADDR/planner/en/submit/"`
2. `for p in "/planner/en/p/$TOK1/" "/planner/en/p/${TOK1}x/" "/planner/en/p/${TOK1})/" "/planner/en/p/${TOK1}./" "/planner/en/p/${TOK1}]/" "/planner/en/p/$TOK1/)" "/planner/en/p/$TOK1/./" "/planner/en/p/$TOK1/]/" "/planner/xx/$RUNID/" "/planner/en/p/$TOK1/extra/"; do printf '%s ' "$p"; curl -g -s -o /dev/null -w '%{http_code}\n' --max-time 15 "$ADDR$p"; done`
3. `printf 'open '; curl -s -o /dev/null -w '%{http_code}\n' --max-time 15 -X POST --data "form_token=$TOK1" "$ADDR/planner/en/open/"`
4. `printf 'help '; curl -s -o /dev/null -w '%{http_code}\n' --max-time 15 -X POST --data "form_token=$TOK1" "$ADDR/planner/en/help/"`
5. `curl -s --max-time 15 -X POST --data "form_token=$TOK1" "$ADDR/planner/en/open/" | grep -c 'Your preliminary plan' | sed 's/^/plan shown: /'`

The `-g` on the loop's `curl` is required for the two paths containing `]`. Do
not send a `]` path with plain `curl`; it treats the brackets as a glob.

**What you should see:** `submit 200`; `200` for the link, the mistyped link
(one extra `x`), the punctuation variants (inside the token and after its last
slash), the unknown language, and the extra segment; `open 200`; `help 200`;
`plan shown: 1`.

**Paste back:** all the status lines and the last number.

**If not:** if any line is not `200`, or the plan is not shown, **stop** and
report. Do not "fix" a path or repeat the submit with the same token and hope
for a different answer.

Then record the plan's creation time (no ids, no tokens). Run these **one line
at a time**:

1. `cd /root/nakuru-poultry-platform/deploy/server`
2. `docker compose exec -T db psql -U postgres -d nakuru_planner -c "SELECT created_at AT TIME ZONE 'UTC' AS created_utc FROM planner_plan ORDER BY created_at"`

**Paste back:** the timestamps. **Good result:** exactly one row, just now.

## Step 14. Force an unhandled error on a planner GET and POST (still AC2)

This is the one test-copy-only way the packet allows: a new entry points the
planner at a database name that does not exist, so a public GET and POST fail
inside the planner. It is added only for this run and removed at once after it.
It cannot be on under production settings.

First prove, read-only, that the target database name does not exist — otherwise
the "error" would be a real planner database:

1. `cd /root/nakuru-poultry-platform/deploy/server`
2. `docker compose exec -T db psql -U postgres -tAc "SELECT count(*) FROM pg_database WHERE datname='nakuru_planner_error'"`

**What you should see:** `0`. **If not:** stop; do not use this route.

Then add the entry and run the two failing requests. Run these **one line at a
time**:

1. `cd /root/nakuru-poultry-platform/deploy/server`
2. `printf 'NAKURU_DB_PLANNER_NAME=nakuru_planner_error\n' >> app.env`
3. `docker compose up -d --wait --force-recreate web worker`
4. `printf 'GET '; curl -s -o /dev/null -w '%{http_code}\n' --max-time 20 "$ADDR/planner/en/p/$TOK1/"`
5. `printf 'POST '; curl -s -o /dev/null -w '%{http_code}\n' --max-time 20 -X POST --data "form_token=$TOK3&length=10&width=6&unit=metres&county=Nakuru&budget_band=k200k_to_500k&layers=300&water_source=borehole&power=solar&flock_start=ready_to_lay&warmth=warm&ground=flat_dry&experience=first_time" "$ADDR/planner/en/submit/"`
6. `docker compose exec -T web python manage.py shell -c "from django.conf import settings; print('admins:', len(settings.ADMINS)); print('mail backend:', settings.EMAIL_BACKEND)"`

**What you should see:** `GET 500` and `POST 500`; `admins: 0`; a mail-backend
name. With no admin address set, Django sends no error email; the mail backend
name is recorded, and no email file should be created.

**Expected, and not a fault:** while the entry is set, the worker's next hourly
`planner_sweep` run cannot reach the planner database, so the worker journal
gains one failed run's traceback for that hour and the platform database gains
a `core_jobrun` row with `ok=False` (if that hour's slot was already claimed by
a successful run, no new failure appears). This is outside the AC4 timing
window and stops as soon as the line is removed and the worker is restarted.
Do not try to "fix" it while the line is set.

Check the error email place (file-based staging backend), names only:

1. `docker compose exec -T web sh -c 'ls -1 /app/var/mail 2>/dev/null | wc -l'`

**What you should see:** `0`.

**Paste back:** the database-count `0` from before the entry, the two statuses,
the admins and mail-backend lines, and the last number.

**If not:** if either request is not `500`, the forced error did not happen.
**Before reporting, remove the entry and restart** (the copy must never be left
pointing at the missing database), then verify the form and switch, then
**stop** and report. Do not invent an error another way. If `admins` is not 0,
likewise remove and restart first, then stop: the copy differs from the
recorded state.

On the success path, run this removal block now (and use the same block on
every failure path):

1. `cd /root/nakuru-poultry-platform/deploy/server`
2. `sed -i '/^NAKURU_DB_PLANNER_NAME=nakuru_planner_error$/d' app.env`
3. `grep -c '^NAKURU_DB_PLANNER_NAME=' app.env`
4. `docker compose up -d --wait --force-recreate web worker`
5. `curl -s -o /dev/null -w 'form %{http_code}\n' --max-time 15 "$ADDR/planner/en/"`
6. `docker compose exec -T web python manage.py shell -c "from apps.planner.views import public_on; print('switch on:', public_on())"`

**What you should see:** `0` from the count (the line is gone), `form 200` and
`switch on: True`.

**Paste back:** the count and both lines.

**If not:** if the count is not `0` or the form is not 200, **stop**; the entry
must be removed before any other step. Do not continue to the timing.

---

# Part E — the timing (AC3, AC4, AC5)

The timed requests are sent by the building team's tester from **one machine
outside the server** (the packet's method). You watch, and run the server-side
checks after each attempt. The tester runs `timing.py` (the same file kept in
`evidence/I002-TASK-010/timing.py`).

## Step 15. Set the 60-second stand-in delay

1. `cd /root/nakuru-poultry-platform/deploy/server`
2. `printf 'NAKURU_PLANNER_STANDIN_DELAY=60\n' >> app.env`
3. `docker compose up -d --wait --force-recreate web worker`

**What you should see:** the two containers recreated and `Up`. No need to open
the planner; the delay only affects plan submits.

**Paste back:** "delay set", and the two container lines.

**If not:** if either container is not `Up`, **stop**; do not start the timing.

## Step 16. One timing attempt (the tester sends; you watch and check)

Before the attempt, record its start:

1. `date -u +%FT%TZ`
2. `START=$(date +%s); FIRST_ATTEMPT_START=${FIRST_ATTEMPT_START:-$START}; echo "attempt starts @$START (first attempt @$FIRST_ATTEMPT_START)"`

The lead tells you the tester is sending. The tester runs, from one machine
outside the server, `python3 timing.py --address 139-59-189-18.sslip.io
--attempt N`. The script uses the deterministic made-up tokens
`T010-timing-<attempt>-<0..4>`. During the run it sends:

- a baseline of 10 requests for each timed page with nothing waiting;
- four real planner submits at once (each held about 60 seconds);
- one more planner submit, which must get the busy message;
- 10 timed requests for each page while the four are held.

The script's last line prints `baseline_ok`, `counted_ok`, `pages_ok`,
`fifth_ok` and `held_ok` per page facts; the lead applies the rule in step 17.

**During the attempt (AC4):** when the lead says the four holds are in, run the
planner's hourly job once, while the plans wait. It runs in the worker and does
not touch the four call slots:

1. `cd /root/nakuru-poultry-platform/deploy/server`
2. `docker compose exec -T worker python manage.py shell -c "from apps.core import jobs; print('body:', jobs.run_now('planner_sweep')); print('slot:', jobs.run_due(only=['planner_sweep']))"`
3. `docker compose exec -T worker python manage.py shell -c "from apps.core.models import JobRun; r = JobRun.objects.filter(job='planner_sweep').order_by('-started_at').first(); print(r.started_at, r.finished_at, r.ok, r.counts)"`

When the lead says the attempt has finished, record the end and check the
server:

Run these **one line at a time**:

1. `date -u +%FT%TZ`
2. `END=$(date +%s); echo "attempt ends @$END"`
3. `cd /root/nakuru-poultry-platform/deploy/server`
4. `WEB=$(docker compose ps --format '{{.Name}}' web); WORKER=$(docker compose ps --format '{{.Name}}' worker)`
5. `journalctl -q --no-pager --since "@$START" --until "@$END" CONTAINER_NAME="$WEB" | grep -cE 'Traceback|ERROR|Worker timeout|Booting worker|Shutting down' | sed 's/^/web bad lines: /'`
6. `journalctl -q --no-pager --since "@$START" --until "@$END" CONTAINER_NAME="$WORKER" | grep -cE 'Traceback|ERROR|Worker timeout|Booting worker|Shutting down' | sed 's/^/worker bad lines: /'`
7. `docker compose ps`
8. `docker inspect -f '{{.State.Status}} restarts={{.RestartCount}}' "$WORKER"`

**What you should see:** `web bad lines: 0` and `worker bad lines: 0` for the
attempt window; the four containers up; `running restarts=0`.

**What you should see for the job:** `body:` with the sweep's counts
(probably `{'deleted': 0, 'cleared': 0}`) — this is the job body running inside
the attempt window. `slot:` is `{'planner_sweep': True}` or `{}`; `{}` is normal
and expected, because the worker's own loop may already have claimed this
hour's slot (the unique `(job, scheduled_for)` row). It is **not** a stop. The
JobRun line must exist; if its `started_at` is inside the attempt window, `ok`
must be `True`; if the latest row is from before the window (the worker's own
run), record it and rely on the `body:` line for the in-window run.

**Paste back:** the attempt start/end times (both formats), the two bad-line
counts, the container lines, the restarts line, and the job result and run
line.

**If not:** any bad line above 0 is **S10**: stop and tell the lead; do not
retry. The `body:` line failing or showing no counts, or no JobRun row at all,
is a stop. A `{}` slot is not.

## Step 17. The attempt rule

The tester's run prints the facts; the **lead** applies the packet's attempt
rule. You do not decide it. In short:

- an attempt is **invalid** if any baseline request took over 2.0 seconds, a
  baseline status was abnormal, a sign-in limit was reached, the four holds
  could not be set up, or fewer than 10 requests per page were counted inside
  the hold windows;
- it **passes** if at least 10 counted requests per page each returned the
  baseline status within 2.0 seconds, the fifth planner submit got the busy
  message within 2.0 seconds, and each of the four held submits ended between
  58 and 65 seconds after it was sent with its plan shown;
- a status difference, a bad log line, or a fifth not turned away **fails at
  once**;
- a failure **only by time** gets two more valid attempts, both of which must
  pass; up to five attempts in all, otherwise S8. The 2.0-second limit is never
  relaxed.

If the lead asks for another attempt, repeat step 16 (the delay stays set).

## Step 18. The whole timing window, then remove the delay

Before removing the delay, check the whole window from the first attempt to the
end of the last hold (this is AC4's window; the forced-error lines from step 14
are earlier and are not part of it):

Run these **one line at a time**:

1. `FIRST_ATTEMPT_START=${FIRST_ATTEMPT_START:-FIRST_ATTEMPT_EPOCH}; END_ALL=$(date +%s); echo "timing window @$FIRST_ATTEMPT_START .. @$END_ALL"` (replace `FIRST_ATTEMPT_EPOCH` if the console was reconnected)
2. `cd /root/nakuru-poultry-platform/deploy/server`
3. `WEB=$(docker compose ps --format '{{.Name}}' web); WORKER=$(docker compose ps --format '{{.Name}}' worker)`
4. `journalctl -q --no-pager --since "@$FIRST_ATTEMPT_START" --until "@$END_ALL" CONTAINER_NAME="$WEB" | grep -cE 'Traceback|ERROR|Worker timeout|Booting worker|Shutting down' | sed 's/^/whole-window web bad lines: /'`
5. `journalctl -q --no-pager --since "@$FIRST_ATTEMPT_START" --until "@$END_ALL" CONTAINER_NAME="$WORKER" | grep -cE 'Traceback|ERROR|Worker timeout|Booting worker|Shutting down' | sed 's/^/whole-window worker bad lines: /'`
6. `docker inspect -f '{{.State.Status}} restarts={{.RestartCount}}' "$WORKER"`

**What you should see:** `0` and `0`, and `running restarts=0`. Any other
number is **S10**: stop.

Then remove the delay and confirm the planner is fast again:

1. `cd /root/nakuru-poultry-platform/deploy/server`
2. `sed -i '/^NAKURU_PLANNER_STANDIN_DELAY=60$/d' app.env`
3. `grep -c '^NAKURU_PLANNER_STANDIN_DELAY=' app.env`
4. `docker compose up -d --wait --force-recreate web worker`

**What you should see:** `0` from the count before the restart. **If not:**
stop; the delay line is still there.

Then one final made-up plan, with a fresh made-up token (this is also AC6's
"the form and a made-up plan answer normally"):

1. `printf 'final submit '; curl -s -o /dev/null -w '%{http_code}\n' --max-time 30 -X POST --data "form_token=$TOK2&length=10&width=6&unit=metres&county=Nakuru&budget_band=k200k_to_500k&layers=300&water_source=borehole&power=solar&flock_start=ready_to_lay&warmth=warm&ground=flat_dry&experience=first_time" "$ADDR/planner/en/submit/"`
2. `curl -s --max-time 30 -X POST --data "form_token=$TOK2" "$ADDR/planner/en/open/" | grep -c 'Your preliminary plan' | sed 's/^/plan shown: /'`

**What you should see:** `final submit 200` within a second or two (not 60),
and `plan shown: 1`.

**Paste back:** the two lines.

**If not:** if the submit still takes about a minute, the delay entry was not
removed — **stop** and re-check the names; do not continue.

---

# Part F — close the sitting

## Step 19. The log inventory search (AC2) — **STOPPED 2026-12-09; DO NOT RUN**

> This first-resume step stopped on the known syslog line. The operative rerun
> is **19R** in the second-resume section above; its inline program is the one
> that runs. The text below is kept as the record of what stopped.

This is a read-only search of every place the copy keeps logs. It prints counts
and short fingerprints only; it never prints a log line or a token.

The block below is the **stopped** first-resume program; do not run it. The
operative program is the inline block in **19R** above. (The terms cover the
four made-up tokens, the run id, every distinctive submitted value and the
stand-in answer's two opening phrases; `Nakuru` and `300` are not separate terms
because they are common enough to appear for other reasons.)

Set the window: the start is `$RUN_WINDOW_START` (recorded in **step 12**, just
before the resumed switch-on; it covers every resumed run); the end is now.
`$ATTEMPTS` is the number of timing attempts actually run (1 to 5; the search
generates their tokens itself). If the console was reconnected, set the start
from the recorded number and set the attempt count by hand. Run the setup **one
line at a time**:

1. `ATTEMPTS=ATTEMPTS_RUN` (replace `ATTEMPTS_RUN` with the number run, 1 to 5)
2. `SEARCH_START=${RUN_WINDOW_START:-RESUME_START_EPOCH}` (replace `RESUME_START_EPOCH` if reconnected)
3. `SEARCH_END=$(date +%s); echo "window @$SEARCH_START .. @$SEARCH_END"`

Then paste this block as one block; its first line is the command and the rest
is the program (the one non-command block; use the paste rule above):
```
python3 - "$SEARCH_START" "$SEARCH_END" "$TOK0,$TOK1,$TOK2,$TOK3,$RUNID,borehole,ready_to_lay,k200k_to_500k,flat_dry,first_time,metres,solar,The house is,Each day the birds need" "$ATTEMPTS" <<'PY'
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
print("terms: %d (sha256-12): %s" % (len(terms), " ".join(sorted(label[t] for t in terms))))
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
PY
```

**What you should see:** `ok … 0 matches` for the journal, each container, each
text log and every other file; then `RESULT: ZERO MATCHES`.

**Paste back:** the whole output (counts and fingerprints only; it has no token,
log line or address).

**If not:** any `MATCH` line is a finding: **stop**, do not delete anything,
and tell the lead with the store name and fingerprint. Do not repeat the run to
"clean" it.

## Step 20. The end state and the go-live record (AC1, AC6) — first-resume record; use 20R

**(20a) Settings: names, the unchanged-lines fingerprint, no key:**

Run these **one line at a time**:

1. `cd /root/nakuru-poultry-platform/deploy/server`
2. `BEFORE_N=${BEFORE_N:-BEFORE_LINES}` (replace `BEFORE_LINES` with step 2's count, 22, if reconnected)
3. `grep -oE '^[A-Za-z_][A-Za-z0-9_]*' .env app.env | sort`
4. `wc -l < app.env`
5. `head -n "$BEFORE_N" app.env | sha256sum`
6. `sha256sum .env app.env`
7. `grep -Eo '^[A-Za-z_][A-Za-z0-9_]*' .env app.env | grep -Ei 'anthropic|claude|openai|api_key' || echo 'no AI key name'`
8. `docker compose exec -T web python manage.py shell -c "from django.conf import settings; from apps.planner import client; print('ai credential set:', bool(getattr(settings, 'PLANNER_AI_CREDENTIAL', None))); print('client LIVE:', client.LIVE); print('admins:', len(settings.ADMINS))"`

**Good result:** the before-names are all still there; the only new names are
`GUNICORN_CMD_ARGS` and `NAKURU_PLANNER_PUBLIC` (the delay and error names are
gone); `head -n "$BEFORE_N"` gives **exactly** the step-2 fingerprint;
`no AI key name`; `False`, `False`, `admins: 0`.

**(20b) Plans: count and creation times, no rows from anyone else:**

Run these **one line at a time**:

1. `docker compose exec -T db psql -U postgres -d nakuru_planner -c '\dt'`
2. `docker compose exec -T db psql -U postgres -d nakuru_planner -tAc "SELECT count(*) FROM planner_plan"`
3. `docker compose exec -T db psql -U postgres -d nakuru_planner -c "SELECT created_at AT TIME ZONE 'UTC' AS created_utc FROM planner_plan ORDER BY created_at"`

**Good result:** the table list is the same as step 4; the count is the number
of plans this sitting made (one from step 13, four for each timing attempt that
held, one from step 18); every creation time is one of the runs.

**If the count is higher:** the extra rows are not this sitting's work. Tell
the lead the count and times. Under S6 the extra rows are deleted and reported;
with the lead's go-ahead, list them and delete only those exact rows:

1. `docker compose exec -T db psql -U postgres -d nakuru_planner -c "SELECT id, created_at AT TIME ZONE 'UTC' AS created_utc FROM planner_plan ORDER BY created_at"`
2. `docker compose exec -T db psql -U postgres -d nakuru_planner -c "DELETE FROM planner_plan WHERE id = 'THE_ID'"`

Never delete a row whose creation time matches one of this sitting's runs, and
never empty the table with a bare `DELETE`.

**(20c) Switch state and the final check:**

Run these **one line at a time**:

1. `docker compose exec -T web python manage.py shell -c "from apps.planner.views import public_on; print('switch on:', public_on())"`
2. `curl -s -o /dev/null -w 'form %{http_code}\n' --max-time 15 "$ADDR/planner/en/"`
3. `docker compose ps`
4. `docker compose exec -T web sh -c 'tr "\0" "\n" < /proc/1/cmdline; echo; echo "children:"; cat /proc/1/task/1/children 2>/dev/null | wc -w; tr "\0" "\n" < /proc/1/environ | grep "^GUNICORN_CMD_ARGS="'`
5. `WEB=$(docker compose ps --format '{{.Name}}' web); CID=$(docker compose ps -q web); STARTED=$(date -d "$(docker inspect -f '{{.State.StartedAt}}' "$CID")" +%s); journalctl -q --no-pager --since "@$STARTED" CONTAINER_NAME="$WEB" | grep -c 'Booting worker'`

**Good result:** `switch on: True`; `form 200`; four containers up;
`--workers 2`; `children: 2` (or `0` if the children file is not exposed; then
the two boot lines are authoritative); two `Booting worker` lines in the count;
`GUNICORN_CMD_ARGS=--threads 8 --timeout 120`.

**(20d) The go-live time and the commits:**

1. `cd /root/nakuru-poultry-platform`
2. `git rev-parse HEAD`
3. `date -u +%FT%TZ`
4. `date +%s`
5. `timedatectl | grep -E 'Time zone|Local time|Universal time'`

**What you should see:** `b7fd1c8…`; one UTC time; its second-number; the
server's time zone (probably `Etc/UTC`).

**Paste back:** (20a) the names, line count and fingerprints, and the key lines;
(20b) the table list, count and timestamps; (20c) the switch, form, container,
process and thread lines; (20d) the commit, UTC time, seconds and time zone.

**If not:** if the unchanged-lines fingerprint differs, a name other than the
two new ones appears, a key is found, the switch is not on, or the plan count
is not the sitting's own, **stop** and tell the lead. Do not delete a plan
before the lead says so. Any plan not made by this sitting is reported under
S6; the lead then says whether to delete exactly those rows (by their creation
times/ids) — this is the only deletion allowed in this sitting.

## Step 21. Tell the lead the sitting is done — first-resume record; use 21R

Send one short message:

- "Sitting done."
- the commit before the resumed deploy (`1edc74c…`) and after (`b7fd1c8…`);
- the go-live time in UTC (both formats) and the server's time zone;
- the switch state (`on`) and the thread values seen;
- the plan count and creation times;
- the log search result (`ZERO MATCHES`), or the match and where;
- the timing result the lead recorded (attempts and outcome);
- the standing note: **the planner stays on with no end date; do not switch it
  off.**

The lead records the result and copies the go-live facts to I-001 for its new
day 0. **Do not change the copy after this sitting.** If anything must be
redeployed later, its commit is recorded, and the planner stays on with no end
date until komy chooses to switch it off.

---

# If we have to roll back

Do this only if the lead says so, or if a stop needs the old copy back. **Do
not drop or rename the planner database.**

1. **Switch the planner off at once** (this is safe at any time; no data is
   lost), and remove **every** temporary entry this guide can have added, each
   by the exact line it wrote. If you only need the switch off, run the first
   `sed` and the restart, then stop here.

1. `cd /root/nakuru-poultry-platform/deploy/server`
2. `sed -i '/^NAKURU_PLANNER_PUBLIC=on$/d' app.env`
3. `sed -i '/^GUNICORN_CMD_ARGS=--threads 8 --timeout 120$/d' app.env`
4. `sed -i '/^NAKURU_PLANNER_STANDIN_DELAY=60$/d' app.env`
5. `sed -i '/^NAKURU_DB_PLANNER_NAME=nakuru_planner_error$/d' app.env`
6. `grep -cE '^(NAKURU_PLANNER_PUBLIC|GUNICORN_CMD_ARGS|NAKURU_PLANNER_STANDIN_DELAY|NAKURU_DB_PLANNER_NAME)=' app.env`
7. `docker compose up -d --wait --force-recreate web worker`
8. `curl -s "$ADDR/planner/en/" | grep -c 'The farm planner is not available right now'`

**What you should see:** `0` from the count (no temporary name is left) and `1`
from the not-available page. **If not:** stop and tell the lead; do not proceed
with a temporary entry still present. Restarting here makes the switch off and
removes every entry this task added (the pre-task settings are restored).

2. **Put the code back to the commit before the resumed deploy** (the packet
   allows `1edc74c` or `ead8dee`; use the full identifier recorded before the
   resumed deploy, expected `1edc74c…`). Run these **one line at a time**:

1. `cd /root/nakuru-poultry-platform`
2. `git checkout BEFORE_COMMIT` (replace with the full identifier recorded before the resumed deploy, expected `1edc74c…`)
3. `git rev-parse HEAD`
4. `SKIP_PULL=1 SKIP_HOST=1 bash deploy/server/update.sh`

`SKIP_HOST=1` avoids re-running the host log step (it was already applied by
this sitting's deploy). If `git checkout` refuses, **stop**; never use
`--force`.

3. **Check it:** the site's usual pages answer, `docker compose ps` shows the
   four containers up, and
   `curl -s "$ADDR/planner/en/" | grep -c 'The farm planner is not available right now'`
   shows `1`.

**What rollback does not undo:** the plans already made in this sitting stay on
the copy (made-up; they delete themselves 30 days after the last visit), and the
platform database changes already applied by `update.sh` stay. TASK-011 and
TASK-012 change no table, so the planner database needs nothing; the rights
0005 gave and its migration record may stay.

Record what was rolled back and why. If the whole deployment is abandoned, the
lead decides what else to note; do not delete anything else by hand.

---

# The one-page reminder

| Always paste back | Never paste |
| --- | --- |
| commit identifiers | a password, key or token |
| setting entry **names** | setting values or file contents |
| the `sha256` fingerprints | a line with `=value` |
| counts, status codes, words (`gthread`, `on`, `0`) | a log line or a page body |
| file names and dates | the sending machine's address |
| the switch state | a raw `app.env` or `.env` line |

The copy's own public address (the one typed once at the start) is **not** a
secret. Everything else in the "never paste" column is.
