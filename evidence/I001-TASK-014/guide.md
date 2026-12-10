# A new day 0 on the internet test copy — guide for komy

This is the new **day 0** for the log-privacy test (SPIKE-003), on the internet
test copy (the DigitalOcean server). The planner is now live on that copy, so
this run includes the planner's public pages. Today is **2026-12-10**. The run
sets day 0; the day-8 check is then due on **2026-12-18 or later** (Nairobi
dates).

Nothing on the server is deployed, rebuilt, restarted, cleaned up or changed.
The only changes are the made-up log lines from the scripted visits the lead
sends, and the key-file swap in Part C (the 2026-12-08 key is deleted and a new
root-only one is made). No planner plan is submitted, opened, counted or read.

Read one step at a time. **Do not run several steps at once.** After each step,
paste back only what the step asks for. The lead checks each answer before
giving the next step.

**Time:** about **90 to 105 minutes** in total, including a 10-minute wait with
nothing to do. Start by about **17:00Z**. The whole sitting, including the run
and its 10-minute cut-off, **must finish before 21:00Z on 2026-12-10**. If the
clock is 19:30Z or later when Part B starts, or a cut-off would fall at or after
21:00Z, **stop**: there is not enough time, and no day 0 is set. Tell the lead.

| Part | What | Estimate |
| --- | --- | --- |
| Before you start | the lead's checks | 5 min |
| A — before-checks (AC1) | steps 1 to 9 | 25 to 30 min |
| B — the pause and the scripted visits | the pause, the visits and the 10-minute cut-off | 20 to 25 min |
| C — the day-0 inventory (AC2) | steps 10 to 14 | 20 to 30 min |
| D — the database counts and the known earlier line (AC3) | step 15 | 5 min |
| E — snapshots and backups (AC4) | steps 16 and 17 | 10 min |

---

## Before you start (the lead does this, not you)

| Check | Expected |
| --- | --- |
| The drift check for I-001 (S7) | clean |
| This guide and the inventory program | given to you and reviewed |
| The copy | already runs the right code; nothing is deployed today |
| The date and time | 2026-12-10; finish before 21:00Z |
| The old key file `/root/.nakuru-mark-hmac` | present (it is deleted in Part C) |

If the lead has not confirmed these, do not start.

## The five rules for the whole sitting

1. **Never paste a password, a key, a token, a log line, a setting value, or
   the sending machine's internet address into the chat.** The commands below
   print counts, dates, file names and short hash prefixes only. If a command
   ever shows a value or an address, stop and tell the lead — do not copy it.
2. **Made-up data only, except visitors' planner plans.** The planner is public,
   so the copy may hold real visitors' plans. Those are not an I-001 stop: this
   sitting never opens, counts or reads them. Do not look at a plan. Everything
   this sitting sends is made-up.
3. **Only this copy.** Nothing here touches production (which does not exist
   yet), another Droplet, the repository, or your own computer.
4. **A step that is not what the guide says is a stop, not a guess.** Say what
   you see, in words, and wait.
5. **Stopping is safe.** No database, volume, snapshot or backup is changed. The
   only change in the sitting is the key-file swap in Part C, and the log lines
   the lead's visits add.

**Screenshots:** send a screenshot only when a step asks. Do **not** keep or
send a screenshot that shows the console's sign-in address (the `ssh …` line at
the top of the terminal). Scroll it off or crop it first. On the DigitalOcean
web pages, crop the account email and any address if you can; the Backups and
Snapshots lists are what the lead needs.

## The markers for this run

These are made-up values, safe to keep and to type. The four addresses are from
the documentation ranges, not real addresses.

| Marker | Value | sha256-12 (reference only) |
| --- | --- | --- |
| Run id | `DAY0-6b1e4f9a2c7d8350` | `cac8e9e862d0` |
| DOC1 | `192.0.2.147` | `4a794abd7350` |
| DOC2 | `198.51.100.73` | `50f76f5175d0` |
| DOC3 | `203.0.113.219` | `fb92761e1264` |
| DOC4 | `2001:db8::5e7a:9c31` | `a52ae7085db1` |

The hash prefix is a reference, **not** a search key. The lead's scripted
visits carry the run id in every request's path, query and user-agent, and the
four made-up addresses in paths and headers a log might record. The real public
address of the one sending machine (the cloud session's machine) is a marker
too, but it is **never typed or printed**: it is recorded only as a keyed hash
prefix, and only if a log entry that also carries this run id recorded it. If no
such entry exists, the evidence says **"not applicable: not captured"**.

---

# Part A — the before-checks (AC1), about 25 to 30 minutes

Every box below starts with its own `cd` and contains its values. A reconnect
loses the folder and any variables, so do not rely on an earlier box.

## Step 1. Open the console, check the server clock and time zone

On the DigitalOcean page for the **test** Droplet, click **Access**, then
**Launch Droplet Console**. A terminal opens in the browser, already logged in
as `root`. Paste:

```
date -u +%FT%TZ; date +%s; timedatectl | grep -E 'Time zone|Local time|Universal time'
```

**What you should see:** the UTC date and time, the server clock as a number of
seconds, and `Time zone: Etc/UTC` (or `UTC`).

**Paste back:** the UTC date and time, the seconds number, and the time-zone
lines.

**Stop (AC1/S8):** if the time zone is not `Etc/UTC`, stop and tell the lead.
If the UTC time is 19:30Z or later, stop: there is not enough time before
21:00Z. Do not start the run later than the lead's schedule.

## Step 2. Confirm the version and that nothing moved since the deploy

```
cd /root/nakuru-poultry-platform && git rev-parse HEAD && git branch --show-current && git status --porcelain && git reflog --date=iso -n 20
```

**What you should see:**
- `8c5f96020960c0ad9e9f309ce403512e22b3e5a1` (short `8c5f960`);
- `main`, or a blank line (detached at the same commit);
- nothing after `git status --porcelain` ("clean");
- the reflog's newest moves dated **2026-12-10 07:33 to 07:34** (the deploy
  that ended at `2026-12-10T07:34:32Z`). Nothing dated after 07:34:32Z.

**Paste back:** the commit, the branch, "clean" or the file names, and the
reflog lines.

**Stop (AC1):** if the commit is not `8c5f960…`, the folder is not clean, or the
reflog shows a move after `2026-12-10T07:34:32Z`, **stop**. A later deployment,
rebuild or host-step change voids the run before it starts; the lead decides.
Do not pull, checkout or repair anything.

## Step 3. Record every container's creation time and the image ids

This is the day-8 baseline (F-060): it lets the day-8 check tell a planner
switch recreation (same commit, same app image) from a rebuild. It prints short
image-id prefixes only, never a secret.

```
cd /root/nakuru-poultry-platform && docker ps -a --filter label=com.docker.compose.project=nakuru-test --format '{{.Names}} | {{.CreatedAt}} | {{.Status}}' && for c in $(docker ps -aq --filter label=com.docker.compose.project=nakuru-test); do docker inspect -f '{{.Name}} | image {{.Config.Image}} | {{.Image}} | created {{.Created}}' "$c"; done | sed -E 's/(sha256:.{12})[0-9a-f]+/\1/g' && for i in $(docker ps -aq --filter label=com.docker.compose.project=nakuru-test | xargs -r docker inspect -f '{{.Image}}' | sort -u); do docker image inspect -f '{{.Id}} | created {{.Created}}' "$i"; done | sed -E 's/(sha256:.{12})[0-9a-f]+/\1/g'
```

**What you should see:**
- four containers (`db`, `web`, `worker`, `caddy`), all `Up` (db `healthy`);
- every container's creation time **at or before `2026-12-10T07:34:32Z`**. The
  db container was recreated by that deploy (its id begins `cf9011434b0b`); web
  and worker were recreated then; caddy is older (from 2026-12-08);
- three image prefixes with creation times: the app image used by web and
  worker (the same id), the `postgres:16` image, and the caddy image.

**Paste back:** the four container lines, the image lines (prefixes and created
times), and the db container's short id.

**Stop (AC1):** if any container was created **after** `07:34:32Z`, say its
name and time and **stop**. A later recreation is listed with its cause; a
recorded planner switch (same commit, same app image) is not a deployment, but
the lead decides. If you cannot tell the cause, stop. If a container is not up,
stop.

## Step 4. Confirm the planner switch is on

```
cd /root/nakuru-poultry-platform/deploy/server && docker compose exec -T web python manage.py shell -c "from apps.planner.views import public_on; print('switch on:', public_on())"
```

**What you should see:** `switch on: True`.

**Paste back:** that line.

**Stop (AC1/S9):** if it is `False`, stop and tell the lead. Do not switch it on
or change any setting.

## Step 5. Record the settings entry names only (never a value)

These print **names only**. A line that shows `=value` is a stop — do not copy
it.

```
cd /root/nakuru-poultry-platform/deploy/server && grep -oE '^[A-Za-z_][A-Za-z0-9_]*' .env | sort | uniq -c && echo '--- app.env ---' && grep -oE '^[A-Za-z_][A-Za-z0-9_]*' app.env | sort | uniq -c && wc -l .env app.env && sha256sum .env && head -n 22 app.env | sha256sum && grep -c '^GUNICORN_CMD_ARGS=' app.env && grep -c '^NAKURU_PLANNER_PUBLIC=' app.env
```

**What you should see:**

- `.env`, 7 names, each count 1: `NAKURU_DB_OWNER_PASSWORD`,
  `NAKURU_DB_WEB_PASSWORD`, `NAKURU_DB_WORKER_PASSWORD`,
  `NAKURU_LEDGER_APP_PASSWORD`, `NAKURU_LEDGER_OWNER_PASSWORD`,
  `POSTGRES_PASSWORD`, `SITE_ADDRESS`.
- `app.env`, 23 names, each count 1: the 21 names recorded on 2026-12-08 plus
  only `GUNICORN_CMD_ARGS` and `NAKURU_PLANNER_PUBLIC`:
  `DJANGO_SETTINGS_MODULE`, `GUNICORN_CMD_ARGS`, `NAKURU_ALLOWED_HOSTS`,
  `NAKURU_DB_HOST`, `NAKURU_DB_NAME`, `NAKURU_DB_OWNER_PASSWORD`,
  `NAKURU_DB_OWNER_USER`, `NAKURU_DB_PORT`, `NAKURU_DB_WEB_PASSWORD`,
  `NAKURU_DB_WEB_USER`, `NAKURU_DB_WORKER_PASSWORD`, `NAKURU_DB_WORKER_USER`,
  `NAKURU_ENV_FILE`, `NAKURU_LEDGER_APP_PASSWORD`, `NAKURU_LEDGER_APP_USER`,
  `NAKURU_LEDGER_OWNER_PASSWORD`, `NAKURU_LEDGER_OWNER_USER`,
  `NAKURU_PHONE_LOOKUP_KEY`, `NAKURU_PLANNER_PUBLIC`, `NAKURU_SECRET_KEY`,
  `NAKURU_SMS_WEBHOOK_TOKEN`, `NAKURU_TEST_PHONES_PASSWORD`,
  `NAKURU_UPTIME_TOKEN`.
- `app.env` **25 lines** (23 entries, one comment line and one blank line);
  `.env` 7 entries.
- `.env` sha256 **`a3d5c3b5a7a0828f03d794174fd88b203e8df5a865ee1d4e8349f21e4f62ffe1`**;
  `app.env` first 22 lines sha256
  **`8ce4e836ae2c43b09bb9880bc5c8d54e064a4dad796d562f8d93eea669303d5e`**;
  `GUNICORN_CMD_ARGS` count **1**; `NAKURU_PLANNER_PUBLIC` count **1**.

**Paste back:** the two name lists, the line counts, the two sha256 values, and
the two counts.

**Stop (AC1/S9):** if a name is missing, an extra name appears, any count is not
1, either sha256 differs, or a line shows a value, **stop**. Do not open a
value, do not compare values, and do not edit either file.

## Step 6. Run the one-command check, and read the journal limit

```
cd /root/nakuru-poultry-platform && bash deploy/server/host/check-logs.sh && cd deploy/server && docker compose ps && grep -E '^(MaxRetentionSec|MaxFileSec)=' /etc/systemd/journald.conf.d/nakuru-logs.conf
```

**What you should see (the ages will differ; the facts must not):**
- `Journal: the oldest entry is … old.` — **6 days or less**;
- `Text logs: the oldest entry is … old.` — **6 days or less**;
- `Daily run: last ran … ago.` — **less than 1 day 2 hours**;
- `Log driver of each container:` — **journald** for `db`, `web`, `worker`,
  `caddy`;
- `Firewall logging: off`;
- the four containers `Up` (db `healthy`);
- the last daily-job row shows an oldest age and a timer time (that is the
  worker reading the status file; if it says the status file is missing or
  unreadable, stop);
- `MaxRetentionSec=5day` and `MaxFileSec=1day`.

**Paste back:** the whole check output (it has no secret and no address), the
container lines, and the two limit lines.

**Stop (AC1/S2):** if the check differs from the facts above, stop: a setting
changed, and the run does not start. Do not change a setting to get past it. Do
not start the timer or service to catch up.

## Step 6b. The oldest line in the journal and in each text log

This prints only file names and timestamps, never a log line.

```
printf 'journal oldest: '; date -u -d @$(journalctl -q --no-pager -o short-unix | sed -n '1p' | cut -d' ' -f1) +%FT%TZ; for f in /var/log/syslog* /var/log/kern.log* /var/log/ufw.log* /var/log/messages*; do [ -f "$f" ] || continue; printf '%s | ' "$f"; zcat -f "$f" 2>/dev/null | grep -m1 -oE '^[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2}|^[A-Z][a-z]{2} +[0-9]+ [0-9]{2}:[0-9]{2}:[0-9]{2}' || echo 'no dated line'; done
```

**What you should see:** the journal's oldest date, then each existing
`syslog`, `kern.log`, `ufw.log` and `messages` file (and any rotated or
compressed copy) with its oldest timestamp. Every date must be **2026-12-04 or
later** (6 days or less before 2026-12-10). A syslog-style date without a year
takes the file's year (the year rule, F-039). `messages` may not exist.

**Paste back:** the journal line and the file lines.

**Stop (AC1/S3):** if the journal or any file is older than 2026-12-04, **stop**
and tell the lead: the daily deletion is not keeping the limit, and the run does
not start.

## Step 7. Check the timer

```
systemctl is-enabled nakuru-log-age.timer; systemctl is-active nakuru-log-age.timer; systemctl show -p Result --value nakuru-log-age.service; systemctl list-timers nakuru-log-age.timer --no-pager
```

**What you should see:** `enabled`, `active`, `success`, and one timer line with
a last run less than 1 day 2 hours ago (00:30 UTC each day) and the next at
00:30 UTC.

**Paste back:** the four values and the timer line (last and next only).

**Stop (AC1/S3):** if the timer is not enabled/active, `Result` is not
`success`, or the last run is 1 day 2 hours or more ago, stop and tell the lead:
the daily run was missed. Do not start it to catch up.

## Step 8. Record the alerts as the day-8 baseline (F-060, F-064)

This prints kinds and times only, never a message or an address.

```
cd /root/nakuru-poultry-platform/deploy/server && docker compose exec -T worker python manage.py shell -c "from apps.core.models import Alert; q = Alert.objects.filter(kind__in=['log_age','heartbeat']); print('count', q.count()); [print(a.at.isoformat(), '|', a.kind) for a in q.order_by('at')]"
```

**What you should see:** `count 1`, and one `log_age` alert at
`2026-12-08T17:22:27Z` (the day-0 test alert from 2026-12-08). This is **the new
baseline**: day 8 compares with what you record now, not with 2026-12-08.

**Paste back:** the count and every alert's time and kind. If an alert appears
that is newer than the last daily run and says something in its kind or time
that the lead cannot explain, say so; do not open its message.

**Stop:** an alert alone is not an AC1 stop (the planner switch and I-002's work
recreated containers). Record all of them. If a message would show an address,
do not paste it.

## Step 9. Tell the lead the before-checks are done

Send one short message: "AC1 done", with the commit, the time zone, the four
container times, the image prefixes, the entry counts and hashes, the check
result, the timer result and the alert baseline. **Do not start the run.** The
lead decides whether the before-checks pass.

**Stop (S7):** the lead runs `pex.sh check-drift I-001` before the sitting. If
it is not clean, the lead does not start; you do not run anything.

---

# Part B — the pause and the scripted visits, about 20 to 25 minutes

**Stop here. Nothing is run on the server during this part.**

1. Tell the lead: **"Ready for the visits."**
2. The **lead** sends the scripted visits from the cloud session's machine. You
   do not send them, and you do not use your tablet or browser for them.
3. The visits use exactly the marker set in the table above, made fresh for this
   run and never used before or after:
   - the run id, a random string of at least 16 characters, in every request's
     path, query and user-agent;
   - the four made-up documentation-range addresses, in paths and headers a log
     might record;
   - the real public address of the sending machine only as a keyed hash
     prefix, and only on an entry that also carries the run id. No store,
     setting or capture is added to record it.

   On day 8 the rule is: a run-id or documentation-range address counts
   wherever and whenever it occurs; the sending address counts only in an entry
   dated at or before the cut-off; and an occurrence whose date cannot be read
   counts as found.
4. The visits include the planner's **public pages by GET only**: the form page
   and the public planner pages. **Nothing is submitted** (no form post), and no
   plan is opened, counted or read. A page that submits nothing is the whole
   planner part.
5. Failed secure-connection handshakes and requests the firewall blocks may be
   included, as in the 2026-12-08 run, so Caddy, gunicorn, Django, kernel and
   firewall lines are each exercised. They are optional; the lead decides.

**When the lead says the last visit is sent**, paste this box at once to record
the run's end by the server's clock:

```
date -u +%FT%TZ; date +%s
```

**Paste back:** the UTC time and the seconds number. That is the **run end**.
The **cut-off** is exactly 10 minutes later: the seconds number plus 600.

Then **wait 10 minutes and send nothing** — the lead sends nothing from the
sending machine, and you run nothing that opens the website or sends a request.
The cut-off is the end of the wait. Tell the lead when the cut-off is reached.

**Stop (S6):** if anything you see looks like a real person's data or a real
address, stop and tell the lead. Do not copy it.

**Stop (S8):** if the lead cannot send the visits, the run does not start. Tell
the lead; the date is asked again. Do not send them from your own connection.

## For the lead only — the visit set (komy does not run this)

The lead sets the copy's address in `ADDR` from its own record; the address is
never stored in the evidence. One paste, statuses only, no submission:

```
ADDR='https://…'; RUNID='DAY0-6b1e4f9a2c7d8350'; D0='192.0.2.147'; D1='198.51.100.73'; D2='203.0.113.219'; D3='2001:db8::5e7a:9c31'; UA="T031 $RUNID"; for p in "/?m=$RUNID&d=$D0" "/learn/sw/?m=$RUNID" "/learn/en/?m=$RUNID" "/signin/?m=$RUNID" "/test-phones/" "/planner/en/" "/planner/sw/" "/x/$D0" "/x/$D1" "/x/$D2" "/planner/en/p/${RUNID}]/" "/x/[$RUNID]/"; do printf '%s ' "$p"; curl -g -s -o /dev/null -w '%{http_code}\n' --max-time 20 -A "$UA" -H "X-Mark: $D3" "$ADDR$p"; done
```

`curl -g` is required for every path with `]`; plain `curl` treats the brackets
as a glob. Record the last request's UTC time. Do not post to
`/planner/en/submit/`, and do not open or read a plan. Then tell komy "sent".

---

# Part C — the day-0 inventory (AC2), about 20 to 30 minutes

Do this only after the 10-minute cut-off has passed. Nothing is sent from the
sending machine in between.

## Step 10. Remove the 2026-12-08 key file and make a new root-only one

This is the only file change in the sitting. It prints metadata only; the key's
contents are never printed.

```
rm -f /root/.nakuru-mark-hmac; test -e /root/.nakuru-mark-hmac && echo "still there" || echo "old key gone"
```

**What you should see:** `old key gone`.

Then make the new key:

```
umask 077; head -c 32 /dev/urandom | od -An -tx1 | tr -d ' \n' > /root/.nakuru-mark-hmac; chmod 600 /root/.nakuru-mark-hmac; stat -c '%n | %s bytes | mode %a | owner %U | changed %y' /root/.nakuru-mark-hmac
```

**What you should see:** `/root/.nakuru-mark-hmac | 64 bytes | mode 600 |
owner root | changed …` (the time is now, 2026-12-10).

**Paste back:** `old key gone` and the `stat` line. **Never** run `cat` on the
key and never paste its contents.

**Stop (S9):** if the old-key line says `still there`, or the new file is not
64 bytes / mode 600 / owner root, stop and tell the lead. Do not retry with
another flag.

## Step 11. Record the run end and the cut-off

If you recorded the run end in Part B, use those two numbers. Otherwise paste
the same box again **only if the lead confirms the run has just ended**:

```
date -u +%FT%TZ; date +%s
```

Write down: **run end** = the seconds number; **cut-off** = that number + 600
(10 minutes). The lead will send the exact inventory line with both numbers
filled in. If you fill it yourself, use the run end for `RUN_END` and the
cut-off for `CUTOFF`.

**Paste back:** the UTC time and the two numbers (run end and cut-off).

## Step 12. Paste the inventory program

This program only reads. It prints counts, file names, dates and short
sha256/HMAC prefixes — never a log line, a value, a key, a token or an address.
It reads the whole journal, every container's output (both channels), the text
logs and every other `/var/log` file, compressed copies included, and it counts
the db container's lines by kind. It may take a few minutes.

**Box 12a.** Paste this whole block, from `cat` to the final `PY`:

```
cat > /root/t031-inventory.py <<'PY'
"""T-031 (I-001 TASK-014) day-0 log inventory. Read-only; counts only.

Usage:
  python3 /root/t031-inventory.py DEPLOY_EPOCH RUN_END CUTOFF RUNID DOCS

DEPLOY_EPOCH is 1796888072 (2026-12-10T07:34:32Z). RUN_END and CUTOFF are
the server clock readings in seconds. DOCS is four made-up documentation
addresses, comma-separated. The script prints counts, file names, dates and
short sha256/HMAC prefixes only: never a log line, a value, a key, a token or
an address. It only reads; the key file is read but never printed.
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
import time

KEY = "/root/.nakuru-mark-hmac"
PROJECT = "nakuru-test"
LOGS = ("syslog", "kern.log", "ufw.log", "messages")
KNOWN_TS = "2026-12-09T10:23:37"
KNOWN_TAG = "0cfb38edafb5[3801]"
KINDS = ("LOG", "FATAL", "PANIC", "ERROR", "WARNING", "STATEMENT", "DETAIL")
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
    try:
        for line in proc.stdout:
            yield line
    finally:
        try:
            proc.stdout.close()
        except Exception:
            pass
        proc.wait()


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
            if address not in DOCS:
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
        read_cmd(["docker", "logs", "-t", name], merge=True))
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
                    % (path, KNOWN_TS, KNOWN_TAG, len(line.rstrip())))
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
    for line in read_cmd(journal_cmd(start, stop,
                                     ["CONTAINER_NAME=" + db_name()])):
        total += 1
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
    out("other: %d | lines holding a day-0 marker: %d" % (other, marker))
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
        for line in read_cmd(["docker", "logs", "-t", name], merge=True):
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
    global RUNID, DOCS, KEYB
    if len(sys.argv) < 6:
        out("usage: python3 /root/t031-inventory.py DEPLOY_EPOCH RUN_END "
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
    if len(RUNID) < 16 or len(DOCS) < 4:
        out("STOP AND ASK: the run id or the four addresses are missing")
        return 2
    KEYB = load_key()
    if KEYB is None:
        return 2
    out("T-031 day-0 store inventory (read-only)")
    out("run end: @%d (%s)" % (end, iso(end)))
    out("cut-off: @%d (%s)" % (cutoff, iso(cutoff)))
    out("deploy end (db counts start): @%d (%s)" % (deploy, iso(deploy)))
    out("day 0: %s | time zone: %s"
        % (iso(end)[:10],
           " ".join(run(["timedatectl", "show", "-p", "Timezone",
                         "--value"])).strip()))
    out("markers (sha256-12): run-id %s; docs %s"
        % (sha12(RUNID), ",".join(sha12(d) for d in DOCS)))
    out("now: %s" % iso(int(time.time())))

    count, rid, doc, red, fw, fwrid, fwdoc, oldest = journal_scan()
    out("== (a) journal ==")
    out("entries searched: %d | run id occurrences: %d | "
        "documentation-address occurrences: %d | [REDACTED] lines with "
        "run id: %d" % (count, rid, doc, red))
    out("journal total (AUTHORITATIVE): run id %d | docs %d" % (rid, doc))
    out("journal oldest entry: %s (%s old)" % (iso(oldest), ago(oldest)))
    if oldest is not None and int(time.time()) - oldest > 6 * 86400:
        out("STOP AND ASK (S3): the journal oldest entry is older than 6 days")

    krid, kdoc, _kred, kcount = scan(
        read_cmd(["journalctl", "-q", "-k", "--no-pager", "-o",
                  "short-unix"]))
    out("kernel lines: %d | run id %d | docs %d" % (kcount, krid, kdoc))
    out("firewall lines in the journal: %d | run id %d | docs %d"
        % (fw, fwrid, fwdoc))

    out("per container (both output channels):")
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
            out("  STOP AND ASK (S3): this file is older than 6 days")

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
PY
```

**Box 12b.** Check that the program arrived whole. Paste this line:

```
sha256sum /root/t031-inventory.py; wc -l /root/t031-inventory.py
```

**What you should see:** the full sha256
`57b1c5bff0ff87714b57897b36fba513a99c4634a729c5653b827c6493806524`
(first 12: `57b1c5bff0ff`) and `494 /root/t031-inventory.py`.

**Stop:** if either value differs, **do not run the program**. Remove it with
`rm /root/t031-inventory.py` and tell the lead.

**Box 12c.** Run it once. The lead sends this line with `RUN_END` and `CUTOFF`
replaced by the two numbers from step 11 (run end, and run end + 600); all other
values are already inside the line. Do not paste it with the words `RUN_END` or
`CUTOFF` still in it.

```
python3 /root/t031-inventory.py 1796888072 RUN_END CUTOFF DAY0-6b1e4f9a2c7d8350 192.0.2.147,198.51.100.73,203.0.113.219,2001:db8::5e7a:9c31
```

If nothing has appeared for 10 minutes, press Ctrl-C and tell the lead; the
program also stops a stalled read itself and prints `STOP AND ASK`.

**Box 12d.** Remove the program:

```
rm /root/t031-inventory.py
```

**Paste back:** the whole output of Box 12c. It has no address, no key, no
value and no log line. Do not paste anything else from the screen.

## Step 13. Read the inventory output

The output is about 60 to 90 short lines. Read it with the lead. It contains:

- the header: the run end, the cut-off, the deploy end (the db counts start),
  `day 0: 2026-12-10`, the server's time zone, the marker sha256-12 values, and
  `key file: present (mode 600, 64 bytes)`;
- `== (a) journal ==`: entries searched, **run id occurrences**, documentation-
  address occurrences, `[REDACTED] lines with run id` (the planner filter's
  removals), the **journal total (AUTHORITATIVE)**, and the journal's oldest
  entry (6 days or less);
- `per container (both output channels)`: for each of the four containers,
  `run id ... | docs ... | [REDACTED]+run id ...`, and a cross-check line. A
  per-container `0` is accepted only beside the journal total; if the journal
  total is above 0, the journal total is the one that counts.
- `kernel lines ... | run id ... | docs ...` and `firewall lines in the
  journal ...` (firewall logging is off by design, so 0 is expected);
- `== (b) container log files ==`: four containers on **journald**;
  `json-file/local log files with content: 0`;
- `== (c) text logs ==`: for every file that exists (`syslog`, `kern.log`,
  `ufw.log`, and any rotated or compressed copies; `messages` may not exist),
  the oldest dated line (6 days or less), size, run id and docs counts;
- `== other /var/log files ==`: `0 of N files hold a run-id or
  documentation-address marker`;
- `== db container journal (deploy end to cut-off) ==` and the known pre-fix
  line (Part D);
- `== result ==`: the sending-address result, the journal totals and `done.`

**Paste back:** the whole output.

**Stop rules (at this step):**

- **S4:** any `MARKER in …` line for an “other `/var/log` file”, any `STOP AND
  ASK (S4)`, or `json-file/local log files with content` not 0: **stop**. Record
  the store and counts; delete nothing.
- **S4:** a marker in `wtmp`, `btmp` or `lastlog` (shown as an “other file”
  marker): stop; only counts and dates are recorded, never a name or address.
- **AC1/S3:** the journal's or a text log's oldest entry is older than 6 days
  (the output prints `STOP AND ASK (S3)`): stop; the daily deletion is not
  keeping the limit.
- **S8:** a container is not on journald, or a store cannot be read: stop and
  tell the lead. Do not delete or repair anything.
- A per-container `0` on its own is **not** a stop when the cross-check line
  says the journal total is also 0. If the journal total is above 0, that is a
  marker and is recorded; it is expected on day 0 in the stores we control.

## Step 14. Record the run window, cut-off and day 0

From steps 11 and 13, write down for the lead: **run end** (UTC and seconds),
**cut-off** (UTC and seconds), the server's time zone, and **day 0 =
2026-12-10**. The earliest day-8 date is **2026-12-18** (Africa/Nairobi).

**Paste back:** those four facts.

**Stop:** if the cut-off is at or after `2026-12-10T21:00:00Z`, tell the lead:
the run cannot set day 0 today, and no result is claimed. Do not delete the key
file; the lead decides.

---

# Part D — the database counts and the known earlier line (AC3), about 5 minutes

This is the last two blocks of the Box 12c output. No new command is needed. If
the output stopped before these blocks, do not rerun; tell the lead.

## Step 15. Read the db counts and the known pre-fix line

**What you should see:**

- `== db container journal (deploy end to cut-off) ==`
  `lines: … | LOG … | FATAL … | PANIC … | ERROR 0 | WARNING 0 | STATEMENT 0 |
  DETAIL 0`
  `other: … | lines holding a day-0 marker: 0`
  The expected counts for `ERROR`, `WARNING`, `STATEMENT` and `DETAIL` are **0**.
  `LOG`, `FATAL`, `PANIC` and `other` are recorded as they are (routine
  start-up, checkpoint and recovery lines are LOG).
- the known pre-fix line, by file, date, tag and length only, or:
  `known pre-fix line: gone (not found in the text logs)`.
  On 2026-12-10 it was in `/var/log/syslog.1`, dated `2026-12-09T10:23:37`,
  tag `0cfb38edafb5[3801]`, length **934**. It is **known earlier content, not
  a day-0 marker**.

**Paste back:** the db block and the known-line line.

**Stop / report:**
- Expected 0 ERROR, WARNING, STATEMENT and DETAIL lines. **Any other count is
  recorded and reported to the lead for I-002 the same day**; do not delete it.
- **S6 trigger:** any STATEMENT or PANIC line of the db container in the window,
  and the known pre-fix line, are recorded by store, date and count only. The
  lead tells I-002's lead. Do not read the line.
- **Stop:** if `lines holding a day-0 marker` is not 0 (the program prints
  `STOP AND ASK`), stop and tell the lead. It is an I-001 stop only in that
  case; otherwise the count is a finding for I-002.
- If the known line is gone, record “gone”; that is not a stop.

---

# Part E — snapshots and backups (AC4), about 10 minutes

## Step 16. Look at the Droplet's backups and snapshots

In `https://cloud.digitalocean.com`, open the **test** Droplet, then:

1. the **Backups** tab: is it **On** or **Off**?
2. the **Snapshots** tab: the list of snapshots, with each created date/time
   and size.

Do not touch anything else. Do not delete, restore or change a snapshot or
backup here unless the lead tells you to.

**What to screenshot:** the **Backups** tab (On/Off) and the **Snapshots** tab
(the list and dates). Crop the account email or any address if you can. Do not
keep a screenshot that shows the console's sign-in address.

**Paste back (words, numbers and dates only — no account details):**
“Backups: On/Off. Snapshots: none / N, with each created date and size. Any made
in the run-to-cut-off window: yes/no. Any older than 7 days: yes/no.”

The day-0 run started when the lead sent the first visit (the lead gives you
that time), and the cut-off is the time recorded in step 11.

**Stop (S4):** if Backups are **On**, or any snapshot was made **in the
run-to-cut-off window**, or any snapshot is **older than 7 days** (created
before 2026-12-03), **stop** and tell the lead. Do not delete or reclassify
anything. If the lead says to delete a snapshot made in the window (as the owner
decided on 2026-12-08), use the Delete button and record the deletion; otherwise
stop.

## Step 17. Tell the lead the sitting is done

Send one short message with: the before-check facts; the run end, cut-off and
time zone; the inventory's key counts; the db counts and the known line; the
snapshots/backups; and **day 0 = 2026-12-10; earliest day 8 = 2026-12-18**. Say
that the new key file is present, root-only, and stays until TASK-013 ends; the
planner stays **on**; and the copy must not be changed during the 8 days.

Nothing else is run. Do not delete the key file (that is TASK-013's last step).

---

# The one-page reminder

| Always paste back | Never paste |
| --- | --- |
| commit identifiers | a password, key or token |
| the journal-limit configuration lines | a setting value or file contents |
| counts, dates, ages, status words | a log line or a page body |
| file names and the marker hash prefixes | the **sending** machine's address |
| the inventory's whole output | a snapshot's contents or account details |

If a command's output does not look like the “what you should see” text, stop
and say what you see in words. Stopping is always safe.

## The stop rules, in one place

| Rule | When | What you do |
| --- | --- | --- |
| S1 | a build or test check that passed at Base-sha fails (this sitting runs no tests; the lead's pre-checks might) | stop; the owner decides through the lead |
| AC1/S7 | the lead's drift check is not clean, or the clock is 19:30Z or later at Part B | do not start; tell the lead |
| AC1 | the commit is not `8c5f960…`, the folder is not clean, the reflog moved after `2026-12-10T07:34:32Z`, a container was created after it without a recorded cause, the entry names/hashes differ, the planner switch is off, or the one-command check differs | stop; do not start the run; the lead decides |
| AC1 | the journal or a text log's oldest entry is over 6 days | stop; the run does not start |
| S2 | a step needs a different log mechanism or setting change | stop; return to the lead |
| S3 | the daily timer missed a run, or (after day 0) a day-0 marker is found | stop; record; tell the lead |
| S4 | a marker is in an “other `/var/log` file”, a container log file outside the journal exists, a store outside the list holds an address, or a snapshot is over 7 days or made in the window | stop; record; delete or reclassify nothing |
| S5 | a step needs a new tool, permission or outside service | stop; this sitting allows none |
| S6 | anything looks like a real person's data or a real address; or a db STATEMENT/PANIC line or the known pre-fix line | stop (or record only store/date/count for the db line); tell the lead |
| S8 | the design does not say something a step needs | ask the lead; do not guess |
| S9 | a step would show a secret or value, change an existing entry, or need access you do not hold | stop that step; nothing is forced |
| AC4 | Backups are On, a snapshot is over 7 days old, or one was made in the run-to-cut-off window | stop and tell the lead; delete only if the lead says so |
