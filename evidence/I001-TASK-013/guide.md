# Checking the internet test copy after 8 days — guide for komy

This is the day-8 sitting for the log-privacy work (TASK-013, the result of
SPIKE-003). You will look at the internet test copy (the DigitalOcean server),
eight days after the made-up visits of 2026-12-08, and check that those visits
left no trace in any log we control, that the daily deletion ran every day,
that nothing redeployed the copy, and that the Droplet has no snapshot or
backup that could hold the markers.

**Nothing on the server changes in this sitting, with one exception:** the
key file `/root/.nakuru-mark-hmac` is deleted at the very end, as the owner
approved, after every check is recorded. Until then every command only reads.
Do not delete, edit or restart anything else.

Read it one step at a time. **Do not run several steps at once.** After each
step, paste back only what the step asks for. The lead checks each answer
before giving you the next step.

This sitting takes about **45 to 60 minutes** (schedule 1 hour 30 minutes).
Most of it is reading and one long read-only command.

---

## Before you start (the lead does this, not you)

| Check | Expected |
| --- | --- |
| The packet's drift check for I-001 (S7) | clean |
| The key file `/root/.nakuru-mark-hmac` on the copy | present |
| The day-0 run record on the copy | present |
| The date and time | 2026-12-15T21:00:00Z or later (00:00 on 2026-12-16 Nairobi) |
| This guide and the day-8 inventory block | given to you by the lead |

If the lead has not confirmed the first four, do not start.

## The five rules for the whole sitting

1. **Never paste a password, a key, a token, a log line, or the sending
   machine's internet address into the chat.** The commands below are written
   so that they cannot print one. If a command ever shows one, stop and tell
   the lead — do not copy it.
2. **Made-up data only.** The copy holds made-up test data. If you see
   anything that looks real, stop and tell the lead before going on.
3. **Only this copy.** Nothing here touches production (which does not exist
   yet), another Droplet, the repository, or your own computer.
4. **A step that is not what the guide says is a stop, not a guess.** Say what
   you see, in words, and wait.
5. **Stopping is safe.** Nothing is deleted from the database, the Docker
   volumes or a backup. The only change in the sitting is the key-file
   deletion at the end, and the lead tells you when.

## What the lead fills in before the sitting

| Item | Value |
| --- | --- |
| The copy's public address | **not needed in this sitting** (no website page is opened) |
| The platform folder on the server | `/root/nakuru-poultry-platform` |
| The commit the copy must still run | `ead8dee2399bec3b2f54e8ddb97a2b842336e3f1` (short: `ead8dee`) |
| Day 0 (the scripted run) | 2026-12-08; run window 2026-12-08T17:25:10Z to the cut-off 17:36:31Z |
| The day-0 run id | `DAY0-04be8429a937a83c` (searched; its sha256-12 is `1783cce8e3ef`) |
| The four made-up documentation addresses | `192.0.2.109`, `198.51.100.192`, `203.0.113.136`, `2001:db8::6a6b:97f5` |
| The sending address of the day-0 run | **not captured** (F-052 rule: the sender-address search is recorded as "not applicable: not captured at day 0") |
| DigitalOcean's documented retention for its own logs | the lead records it with its source, or "not found" (AC4; no pass or fail) |

The made-up markers are safe to type: they are documentation-range values,
not real addresses.

---

# Part A — the clock and the deployment history

## Step 1. Open the server console, check the server's clock and time zone

On the DigitalOcean page for the **test** Droplet, click **Access**, then
**Launch Droplet Console**. A terminal opens in the browser, already logged in
as `root`. Paste:

```
date -u +%FT%TZ
date +%s
timedatectl | grep -E 'Time zone|Local time|Universal time'
```

**What you should see:** the UTC time and date, the server's clock as a number
of seconds, and `Time zone: Etc/UTC` (or `UTC`).

**Paste back:** the UTC date and time, the seconds number, and the time-zone
lines.

**Stop rule (S1):** if the UTC date is **before 2026-12-15T21:00:00Z**, the
8 days are not complete. Stop and tell the lead; do not continue. If the time
zone is not `Etc/UTC`, stop and tell the lead (the year rule for the text logs
and the entry dates depend on it).

## Step 2. Confirm the marker set we are looking for

No command. The lead has given you the run id and the four made-up
documentation addresses in the table above. This sitting searches every log we
control for them. There is **no sending address to search for**: the day-0 run
recorded none, and the F-052 rule (approved by komy as data-owner) says that
part is recorded as "not applicable: not captured at day 0". The run-id and
documentation-address markers carry the day-8 result.

**Paste back:** one line, for example: "Markers received; no sending address
expected."

**Stop rule:** if a marker the lead gives you differs from the table above (the
task record), stop and say which one; do not search for a different value.

## Step 3. The version and every deployment since day 0 (AC3)

```
cd /root/nakuru-poultry-platform
git rev-parse HEAD
git branch --show-current
git status --porcelain
git reflog --date=iso -n 30
docker ps -a --format '{{.Names}} | {{.CreatedAt}} | {{.Status}}'
for c in $(docker ps -aq); do docker inspect -f '{{.Name}} | created {{.Created}}' "$c"; done
stat -c '%y' /root/nakuru-poultry-platform/.git/FETCH_HEAD 2>/dev/null
```

**What you should see:**

- `git rev-parse HEAD`: exactly
  `ead8dee2399bec3b2f54e8ddb97a2b842336e3f1`;
- the branch `main`, or a blank line (detached at that same commit);
- nothing after `git status --porcelain` ("clean");
- the reflog: the newest moves are the day-0 deploy (the checkout of `main`
  and the update to `5f8cca0`, then to `ead8dee`), all dated **2026-12-08**.
  Nothing dated after 2026-12-08T17:36:31Z;
- every container's creation time **at or before 2026-12-08T17:25:10Z** (the
  four service containers were recreated by the day-0 deploy before the run).
  An exited one-off container from day 0 may also appear; its creation time is
  old too;
- `FETCH_HEAD`: about 2026-12-08 (the day-0 deploy), not later.

**Paste back:** the commit, the branch, "clean" or the file names, the reflog
lines, the container lines, and the `FETCH_HEAD` date. Also say in one line
whether you or anyone deployed the copy after 2026-12-08 (the lead records the
answer).

**Stop rule (AC3):** if the commit is not `ead8dee`, or the reflog shows a move
after 2026-12-08T17:36:31Z, or any container was created after
2026-12-08T17:25:10Z, **stop**. A redeploy or rebuild in the 8-day window
voids the window and restarts it from a new scripted run. Record what you see
and let the lead decide; do not classify or repair it.

**If not:** if `git status --porcelain` prints file names, stop — the folder is
not in its normal state.

---

# Part B — the settings still match day 0

## Step 4. The one-command check and the containers (AC3)

```
cd /root/nakuru-poultry-platform && bash deploy/server/host/check-logs.sh
cd /root/nakuru-poultry-platform/deploy/server && docker compose ps
```

This is the same read-only check as day 0. **What you should see (about 12
lines plus the container list):**

- `Journal: the oldest entry is ... old.` — **6 days or less**;
- `Text logs: the oldest entry is ... old.` — **6 days or less**;
- `Daily run: last ran ... ago.` — today's or yesterday's run (**less than
  1 day 2 hours**); the per-run timer freshness is checked in step 7;
- `Log driver of each container:` — **journald** for `db`, `web`, `worker`,
  `caddy`;
- `Firewall logging: off`;
- `Last 10 runs of the daily log-age job:` — a list of the app's own daily
  records (we read it in step 7);
- the four containers `Up` (`db` also `healthy`).

**Paste back:** the whole output of the check (it has no secret and no
address) and the four container lines.

**Stop rule (AC3):** if the check differs from day 0 in any of the four
things AC3 compares (the journal and text-log ages, the log drivers, the
timer or the firewall logging), **stop**: the 8-day window is void and
restarts. The journal's configured limit is checked separately in step 5. Do
not change a setting to get past it.

**Stop rule (S3):** if `Journal` or `Text logs` is **older than 6 days**, or
`Daily run` is **1 day 2 hours or more**, stop and tell the lead at once (the
daily deletion did not keep the limit, or the daily run was missed). Do not
delete or rotate anything by hand.

## Step 5. The journal limit (AC2)

```
grep -E '^(MaxRetentionSec|MaxFileSec)=' /etc/systemd/journald.conf.d/nakuru-logs.conf
systemd-analyze cat-config systemd/journald.conf | grep -E '^(MaxRetentionSec|MaxFileSec)='
```

**What you should see:** `MaxRetentionSec=5day` and `MaxFileSec=1day`, in the
first file and in the effective configuration.

**Paste back:** the configuration lines.

**Stop rule (AC3):** if either line is missing or different, **stop** — the
settings changed in the window.

## Step 6. The daily timer (AC2)

```
systemctl is-enabled nakuru-log-age.timer
systemctl is-active nakuru-log-age.timer
systemctl list-timers nakuru-log-age.timer --no-pager
systemctl show -p Result --value nakuru-log-age.service
```

**What you should see:** `enabled`, `active`, `success`, and one timer line.
`LAST` should be the most recent daily run (00:30 UTC each day; today's, or
yesterday's if you are looking before 00:30 UTC). `NEXT` should be the next
00:30 UTC.

**Paste back:** the four words/values and the timer line (NEXT and LAST only;
the unit name is fine).

**Stop rule (S3):** if `Result` is not `success`, or `LAST` is older than
**1 day 2 hours**, the daily run was missed. Stop, record it, and tell the
lead at once. Do not start the service to catch up.

## Step 7. The app's daily records and the alerts (AC2)

**(7a) The run records.** From the step-4 output, find the block
`Last 10 runs of the daily log-age job:` and check it. It should show **one
row for each date from 2026-12-08 (Nairobi time) up to the most recent
completed run** (today's row appears after about 04:00 Nairobi; a missing row
for today before then is not a missed day). Each row should say the run
finished, the oldest-entry age it read (**6 days or less**), the timer time it
read (**less than 1 day 2 hours before the row**), and no alert. If the list
does not reach 2026-12-08, stop and ask the lead for the full run record (one
read-only command); do not guess.

**(7b) The alerts.** Count the job's alerts and show their dates and kinds:

```
cd /root/nakuru-poultry-platform/deploy/server
docker compose exec -T worker python manage.py shell -c "from apps.core.models import Alert; q = Alert.objects.filter(kind__in=['log_age','heartbeat']); print('count', q.count()); [print(a.at.isoformat(), '|', a.kind, '|', a.message) for a in q.order_by('-at')[:10]]"
```

**What you should see:** `count 1`, and the only alert is the one you caused on
day 0 as a test, dated **2026-12-08T17:22:27Z**, with the fixed message about
a missing status file. Nothing newer. (On this test copy the alert email and
SMS do not reach you; the database record is the evidence.) If the count is 0,
say so and ask the lead: the day-0 test record is missing. If it is more than
1, note every date; any alert after the day-0 test one is a step 7 stop.

**Paste back:** the "Last 10 runs" block, and the alert count with each
alert's date and kind. If a message ever contains something that looks like an
internet address, do not paste it — say so and stop.

**Stop rule (S3):** if a date from 2026-12-08 up to the most recent completed
run has **no row**, or a row did not finish, or an oldest-entry age is **over
6 days**, or a timer time is **1 day 2 hours or more** before its row, or an
alert was raised **after** the day-0 test alert (and the lead cannot explain
it), stop and tell the lead at once. Record the row or date; do not fix
anything.

---

# Part C — the day-8 search of every store (AC1 and AC2)

## Step 8. The day-8 inventory (the long read-only command)

The lead gives you the block `day8-inventory.txt`. It is one command: the
first line, then the whole Python block, then the line `PY` on its own. Paste
it once, from the first line to the final `PY`. It only reads. Unlike the
day-0 script, it does **not** create the key file; it only reports whether it
is present.

The first line is exactly (the values are the recorded day-0 window, run id
and four made-up addresses; keep them):

```
python3 - 1796750710 1796751391 DAY0-04be8429a937a83c 192.0.2.109,198.51.100.192,203.0.113.136,2001:db8::6a6b:97f5 <<'PY'
```

Then the whole block, then:

```
PY
```

It may take a few minutes: it reads the whole current journal, every
container's output, the four text logs and every other `/var/log` file,
compressed copies included. Do not interrupt it and do not run anything else
while it works. The journal normally holds only the last 5 days, so a day-0
marker can appear there only if the limit failed; the text logs and their
rotated copies are searched in full. The command prints nothing while it
reads. If nothing has appeared for **10 minutes** after the header, press
Ctrl-C and tell the lead; the script also stops a stalled read itself after
10 minutes and prints `STOP AND ASK`.

**How to read the output** (about 50 to 70 short lines). It prints **counts,
file names, entry dates, account-file dates and short hash prefixes only** —
never a log line, never a user name and never an internet address:

- the header: the day-0 window, `sending-address search: not applicable: not
  captured at day 0 (F-052)`, the marker fingerprints (the run id's
  sha256-12 is `1783cce8e3ef`), the account-file note, the read deadline,
  `key file: present`, and `now:`;
- `== (a) journal ==`: `run id occurrences: 0`, `documentation-address
  occurrences: 0`, `[REDACTED] lines with run id: 0`; the journal total line
  says **AUTHORITATIVE: run id 0 | docs 0**; the journal's oldest entry is
  **6 days old or less**;
- `per container (both output channels)`: each of the four containers shows
  `run id 0 | docs 0`, and each `0` is followed by a **cross-check** line
  that states the journal total (the number when it is above 0, or "and 0 in
  the journal total" when it is 0). That is expected: a per-container 0 is
  accepted only beside the journal total, and the `AUTHORITATIVE` line in the
  journal block is the total that counts (on day 0 the per-container read
  gave 0 because it missed the error channel; this script reads both
  channels);
- `kernel lines: ... | run id 0 | docs 0`;
- `firewall lines in the journal: ... | run id 0 | docs 0` (firewall logging
  is off by design);
- `== (b) container log files ==`: four containers on `journald`;
  `json-file/local log files with content: 0`;
- `== (c) text logs ==`: for every file that exists (syslog, kern.log,
  ufw.log and any rotated or compressed copies; `messages` may not exist),
  the `oldest dated line ... (X old)` is **6 days or less**, and
  `run id 0 | docs 0`;
- `== other /var/log files ==`: `0 of N files hold a run-id or
  documentation-address marker`. It also prints one line for each of `wtmp`,
  `btmp` and `lastlog`: the date source (`last -F -f`, `lastb -F -f`,
  `lastlog`), the number of distinct dates, and the oldest and newest date.
  **Only counts and dates are printed — never a user name and never an
  address.** A raw marker in one of these three files is shown as `undated`
  (which counts as found), with the dates on the records that carry it, or
  the file's dates when the tool's output does not show the marker;
- `== result ==`: the sender line, the authoritative totals, the marker
  fingerprints, and `done.`

The script applies the **year rule (F-039)** for text-log lines that have no
year: it takes the year from the file's modification time, and if that would
put the line after the file, it uses the previous year. You do not calculate
anything.

**Paste back:** the whole output. It has no address, no user name and no log
line. Do not paste anything else from the screen.

**Stop rules:**

- any line starting `STOP AND ASK`, any `HITS` line, any marker count that is
  not 0, or a hit dated `undated` (an undated occurrence counts as found):
  **stop** and tell the lead at once (S3; or S4 if the hit is in an
  "other `/var/log` file"). Delete nothing;
- a marker in `wtmp`, `btmp` or `lastlog` (S4): stop; the script shows dates
  only (the marker records' dates when the tool output shows them, otherwise
  the file's dates) and never a user name or address;
- a store whose **oldest dated line** is **older than 6 days**: stop (S3);
- a container not on `journald`, or `json-file/local log files with content`
  not 0: stop and record it (do not delete the file);
- `key file: ABSENT`: stop and tell the lead (it must exist until the last
  step);
- no `syslog`/`kern.log`/`ufw.log` file at all: stop and tell the lead.

A per-container `0` on its own is **not** a stop when the cross-check line
says the journal total is also 0. If the journal total is above 0, that is a
marker: stop.

---

# Part D — the DigitalOcean side and the result (AC3 and AC4)

## Step 9. Snapshots and backups on inspection day (AC3)

In `https://cloud.digitalocean.com`, open the **test** Droplet, then:

1. the **Backups** tab: is it **On** or **Off**?
2. the **Snapshots** tab: the list of snapshots and their dates.

Do not touch anything else. Do not delete, restore or change a snapshot or
backup here.

**What you should see (day 0 ended like this):** Backups **Off**, Snapshots
**none**.

**Paste back (words, numbers and dates only — no account details):**
"Backups: On/Off. Snapshots: none / N, with each created date. Any made in the
window (at or after 2026-12-08T17:25:10Z): yes/no. Any older than 7 days:
yes/no."

**Stop rule (S4):** if Backups are On, or any snapshot exists that was made in
the 8-day window, or any snapshot is kept longer than 7 days, **stop** and
tell the lead. Do not delete or reclassify anything; the lead decides.

## Step 10. DigitalOcean's documented retention (AC4)

This is not a console step. The lead records DigitalOcean's documented
retention for its own logs of the Droplet, with its source, or "not found",
without pass or fail. You do not look it up and nothing is judged here.

**Paste back:** nothing. When the lead sends the line, read it in step 11.

**Stop rule:** none here — the field is recorded without pass or fail; if no
source can be found, the record says "not found".

## Step 11. Read the SPIKE-003 result (AC4)

When every step above is recorded, the lead sends you **one line** beginning
`SPIKE-003:`. It is the answer to "does the 7-day privacy promise hold on a
real server": **yes** or **no**. A yes line also says
`sending address not captured; covered by the age checks`, and names
DigitalOcean's documented retention (or "not found").

Read it and check it against what you saw: no marker in any store, the oldest
entries within 6 days, one daily record for every day, the settings unchanged,
no snapshot or backup. If it does not match what you saw, say so.

**Paste back:** one line, for example: "I read the SPIKE-003 line; it matches
what I saw."

**Stop rule:** if any earlier step stopped on a marker, a missed daily run or
a snapshot, you will not get this step until the lead has decided. Do not
delete the key file in that case.

---

# Part E — the one change, last

## Step 12. Delete the key file (the final recorded step)

Do this **only** when the lead says "delete it now", after the result in step
11 is recorded and every paste-back is in. This is the only change in the
whole sitting; it is the owner's approved final step.

First record what is there (metadata only; the file's contents are never
printed):

```
stat -c '%n | %s bytes | mode %a | owner %U' /root/.nakuru-mark-hmac
```

Then delete it, and confirm:

```
rm -f /root/.nakuru-mark-hmac
test -e /root/.nakuru-mark-hmac && echo "still there" || echo "gone"
```

**What you should see:** one `stat` line, then `gone`.

**Paste back:** the `stat` line and `gone`.

**Stop rule:** if the `stat` command printed an error because the file is
already missing, or `rm` prints an error, or the last line is `still there`,
stop and tell the lead before doing anything else. Do not retry with another
flag and do not delete anything else. If any earlier step stopped on a marker,
a missed run or a snapshot, do **not** delete the key; the lead decides.

After `gone`, tell the lead "Sitting done; key file gone." Nothing else is
run.

---

# The one-page reminder

| Always paste back | Never paste |
| --- | --- |
| commit identifiers | a password, key or token |
| the journal-limit configuration lines | setting values or file contents |
| counts, dates, ages, status words | a log line, a user name or a page body |
| file names and the marker hash prefixes | the **sending** machine's address |
| the inventory's whole output | a snapshot's contents or account details |

If a command's output does not look like the "what you should see" text, stop
and say what you see in words. Stopping is always safe.

## The stop rules, in one place

| Rule | When | What you do |
| --- | --- | --- |
| S1 | the server clock is before 2026-12-15T21:00:00Z | stop; the 8 days are not complete |
| S3 | any day-0 marker is found, an oldest entry is over 6 days, or a daily run is missed | record the yes/no result and tell the lead at once; change nothing |
| S4 | a marker is in an "other `/var/log` file", or a snapshot is over 7 days or was made in the window | record it and tell the lead; delete or reclassify nothing |
| S5 | a step would need a new tool, permission or outside service | stop; this sitting allows none |
| S6 | anything looks like a real address, personal data or real content | stop; hashes and made-up values only |
| S7 | the drift check for I-001 before the sitting is not clean | do not start; the lead returns it to readiness |
| S8 | the approved design does not say something a step needs | ask the lead; do not guess |
| S9 | a step would show a secret, change a settings entry, or need access you do not hold | stop that step and tell the lead |
| AC3 | the commit moved, a container was created after the run started, or the check differs | stop and let the lead decide whether the window restarts |
