# A new day 0 on the internet test copy — guide for komy (repeat run)

This is the new **day 0** for the log-privacy test (SPIKE-003), on the internet
test copy (the DigitalOcean server), repeated after the 2026-12-10 deploy. The
planner is live on that copy, so this run includes the planner's public pages.
The sitting is on **2026-12-11** (Nairobi). The run sets day 0; the day-8 check
is then due on **2026-12-19 or later** (Nairobi dates).

The copy already runs the right code (Base-sha `1756d3c`), deployed on
2026-12-10; the last deploy ended at `2026-12-10T16:07:41Z` (epoch
1796918861). Nothing on the
server is deployed, rebuilt, restarted, cleaned up or changed. The only changes
are the made-up log lines from the scripted visits the lead sends, and the
key-file swap in Part C (the previous run's key, made `2026-12-10T11:08:10Z`, is
deleted and a new root-only one is made). No planner plan is submitted, opened,
counted or read.

Read one step at a time. **Do not run several steps at once.** After each step,
paste back only what the step asks for. The lead checks each answer before
giving the next step.

**Time:** about **90 to 105 minutes** in total, including a 10-minute wait with
nothing to do. The run must **start at or after `2026-12-10T21:00:00Z`**
(00:00 on 2026-12-11 Nairobi) and the whole sitting, including the run and its
10-minute cut-off, **must finish before `2026-12-11T21:00:00Z`** (00:00 on
2026-12-12 Nairobi). If the clock is before the gate when Part B starts, wait.
If a cut-off would reach `2026-12-11T21:00:00Z`, **stop**: day 0 would be
2026-12-12, and no day 0 is set. Tell the lead.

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
| The copy | already runs Base-sha `1756d3c`; the last deploy ended `2026-12-10T16:07:41Z`; nothing is deployed today |
| The date and time | 2026-12-11 Nairobi; the run starts at or after `2026-12-10T21:00:00Z`, and the cut-off is before `2026-12-11T21:00:00Z` |
| The old key file `/root/.nakuru-mark-hmac` | present (it is the previous run's, made `2026-12-10T11:08:10Z`; deleted in Part C) |

If the lead has not confirmed these, do not start.

## The rules for the whole sitting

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
6. **If a paste goes wrong, clear it before anything else.** The browser console
   sometimes inserts `^[[200~` at the start of a pasted block or leaves an
   unfinished `>` prompt. If you see either, press **Ctrl-C once**, clear the
   line, and paste the block again from its first line. Never run a
   half-finished block.

**Screenshots:** send a screenshot only when a step asks. Do **not** keep or
send a screenshot that shows the console's sign-in address (the `ssh …` line at
the top of the terminal). Scroll it off or crop it first. On the DigitalOcean
web pages, crop the account email and any address if you can; the Backups and
Snapshots lists are what the lead needs.

## The markers for this run

These are made-up values, safe to keep and to type, made fresh for this run and
never used before. The four addresses are from the documentation ranges, not
real addresses.

| Marker | Value | sha256-12 (reference only) |
| --- | --- | --- |
| Run id | `DAY0-4d7a91c3e6b28f05` | `912c34c97547` |
| DOC1 | `192.0.2.88` | `6e851d36c122` |
| DOC2 | `198.51.100.41` | `ccdc78c0e45f` |
| DOC3 | `203.0.113.166` | `25f6746fa9d1` |
| DOC4 | `2001:db8::3f4c:8a21` | `c0922a9f6092` |

The hash prefix is a reference, **not** a search key. The lead's scripted
visits carry the run id in the path or query of every request and in every
user-agent. The three documentation IPv4 addresses are put in the **same path**
as the run id in three requests, so Django's own log record holds both and the
planner filter's redaction is visible. The IPv6 address is in a request header
only, so it may appear in no store; the inventory records that as 0. The real
public address of the one sending machine (the cloud session's machine) is a
marker too, but it is **never typed or printed**: it is recorded only as a keyed
hash prefix, and only if a log entry that also carries this run id recorded it.
If no such entry exists, the evidence says **"not applicable: not captured"**.

**Rare strings only.** The run id and the documentation addresses above are
long enough to be rare (the run id is at least 16 characters). Never use a
short digit run as a marker: strings like `4471` or `2.4001` matched old
system records by chance in I-002 TASK-016.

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
The before-checks in Part A may be done before the gate; only the scripted
visits in Part B wait for `2026-12-10T21:00:00Z` (1796936400). If the UTC time
is **`2026-12-11T21:00:00Z` or later**, stop: the cut-off would set day 0 to
2026-12-12. Do not start the run later than the lead's schedule.

## Step 2. Confirm the version and that nothing moved since the deploy

```
cd /root/nakuru-poultry-platform && git rev-parse HEAD && git branch --show-current && git status --porcelain && git reflog --date=iso -n 20
```

**What you should see:**
- `1756d3c5e3c9eb47913f6513d4eab1c386cfd8ad` (short `1756d3c`);
- `main`, or a blank line (detached at the same commit);
- nothing after `git status --porcelain` ("clean");
- the reflog's newest moves dated **2026-12-10 16:01 to 16:07** (the deploy
  that ended at `2026-12-10T16:07:41Z`, epoch 1796918861). Nothing dated after
  16:07:41Z.

**Paste back:** the commit, the branch, "clean" or the file names, and the
reflog lines.

**Stop (AC1):** if the commit is not `1756d3c…`, the folder is not clean, or the
reflog shows a move after `2026-12-10T16:07:41Z`, **stop**. A later deployment,
rebuild or host-step change voids the run before it starts; the lead decides.
Do not pull, checkout or repair anything.

## Step 3. Record every container's creation time and the image ids

This is the day-8 baseline (F-060, F-065): it lets the day-8 check tell a
planner switch recreation (same commit, same app image) from a rebuild. Each box
is separate and starts with its own `cd`; it prints short container-id and
image-id prefixes only, never a secret.

**Box 3a. The containers, with a line count.**

```
cd /root/nakuru-poultry-platform && docker ps -a --filter label=com.docker.compose.project=nakuru-test --format '{{.Names}} | {{.CreatedAt}} | {{.Status}}' | awk '{print} END {print "container lines:", NR}'
```

**What you should see:** four service containers (`db`, `web`, `worker`,
`caddy`), all `Up` (db `healthy`), and `container lines: 4`. An exited one-off
container from an earlier `migrate` run may also appear: record it, and the
count may be 5. It is not a stop unless it was created after `16:07:41Z` or a
service container is not up.

Expected creation times: `web` and `worker` were recreated at the
2026-12-10 **16:01 to 16:02Z** deploy; `db` is the same container since the
`07:34:32Z` deploy (created `2026-12-10 07:33:46`); `caddy` is older
(`2026-12-08 14:55:35`).

**Box 3b. Each container's image id.**

```
cd /root/nakuru-poultry-platform && for c in $(docker ps -aq --filter label=com.docker.compose.project=nakuru-test); do docker inspect -f '{{.Name}} | id {{.Id}} | image {{.Config.Image}} | {{.Image}} | created {{.Created}}' "$c"; done | sed -E 's/(sha256:.{12})[0-9a-f]+/\1/g; s/\b([0-9a-f]{12})[0-9a-f]{52}\b/\1/g'
```

**What you should see:** one line per container, its container-id prefix (12
hex), its image name, the image-id prefix and the container's creation time.
Every container's creation time must be **at or before `2026-12-10T16:07:41Z`**.
Record every container's 12-hex id prefix.

- `web` and `worker`: the app image `nakuru-platform:local`, a **new** image id
  (12-hex prefix) created at about **2026-12-10T16:01 to 16:02Z**; their
  container ids are new and recorded as 12-hex prefixes. T-031's app image
  `sha256:990c99d1f359` is **no longer** the baseline. If the app image is still
  `sha256:990c99d1f359`, or its creation time is not about 16:01 to 16:02Z, say
  so and stop.
- `db`: the same container as since the `07:34:32Z` deploy (its id begins
  `cf9011434b0b`), image `postgres:16` `sha256:3950ad7c3148`.
- `caddy`: image `caddy:2` `sha256:4851e54a46b2`, created `2026-12-08T14:55:35`;
  its container id is recorded as a 12-hex prefix.

The line count equals Box 3a's container count.

**Box 3c. The image ids with their creation times.**

```
cd /root/nakuru-poultry-platform && for i in $(docker ps -aq --filter label=com.docker.compose.project=nakuru-test | xargs -r docker inspect -f '{{.Image}}' | sort -u); do docker image inspect -f '{{.Id}} | created {{.Created}}' "$i"; done | sed -E 's/(sha256:.{12})[0-9a-f]+/\1/g'
```

**What you should see:** three image lines (the app image used by web and
worker, the `postgres:16` image, and the caddy image), each with a 12-hex prefix
and a created time. The app image's created time is about 2026-12-10T16:01 to
16:02Z; `postgres:16` was created `2026-11-18T21:30:43Z` and `caddy:2`
`2026-11-05T19:37:08Z`.

**Paste back:** the three boxes' output. Say the three line counts (4 or 5
container lines, the same number of container-id/image-id lines, 3 image lines)
and the container-id prefixes from Box 3b.

**Stop (AC1):** if any container was created **after** `2026-12-10T16:07:41Z`,
say its name and time and **stop**. Also **stop and tell the lead** if the `db`
container's id does not begin `cf9011434b0b`, or if `db` or `caddy` was created
after `2026-12-10T07:34:32Z` (both are expected unchanged since that deploy). A
later recreation is listed with its cause;
a recorded planner switch (same commit, same app image) is not a deployment, but
the lead decides. If you cannot tell the cause, stop. If a **service** container
is not up, stop. A truncated paste shows fewer lines than the counts: press
Ctrl-C once, clear the line and paste that box again.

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
cd /root/nakuru-poultry-platform/deploy/server && grep -oE '^[A-Za-z_][A-Za-z0-9_]*' .env | sort | uniq -c && echo '--- app.env ---' && grep -oE '^[A-Za-z_][A-Za-z0-9_]*' app.env | sort | uniq -c && wc -l .env app.env && sha256sum .env app.env && grep -c '^GUNICORN_CMD_ARGS=' app.env && grep -c '^NAKURU_PLANNER_PUBLIC=' app.env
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
- `.env` **8 lines** (7 entries and a blank line); `app.env` **25 lines**
  (23 entries, one comment line and one blank line).
- `.env` sha256 **`a3d5c3b5a7a0828f03d794174fd88b203e8df5a865ee1d4e8349f21e4f62ffe1`**;
  `app.env` whole-file sha256
  **`49d8a9a529a819d8b52fe0d1d06c431a91974b46e6a766fe17b674e3d9707606`**;
  `GUNICORN_CMD_ARGS` count **1**; `NAKURU_PLANNER_PUBLIC` count **1**.

The two sha256 values, the name counts and the 25-line `app.env` are **carried
from the 2026-12-10 I-002 TASK-016 check** (K3), not re-derived here. Compare
the values the box prints with them; both must be identical. The whole-file
`app.env` hash proves every line is unchanged without showing a value.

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
printf 'journal oldest: '; date -u -d @$(journalctl -q --no-pager -o short-unix | head -n 1 | cut -d. -f1) +%FT%TZ; for f in /var/log/syslog* /var/log/kern.log* /var/log/ufw.log* /var/log/messages*; do [ -f "$f" ] || continue; printf '%s | ' "$f"; zcat -f "$f" 2>/dev/null | grep -m1 -oE '^[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2}|^[A-Z][a-z]{2} +[0-9]+ [0-9]{2}:[0-9]{2}:[0-9]{2}' || echo 'no dated line'; done
```

**What you should see:** the journal's oldest date, then each existing
`syslog`, `kern.log`, `ufw.log` and `messages` file (and any rotated or
compressed copy) with its oldest timestamp. Every date must be **6 days old or
less** at the check; the one-command check prints the age. At the sitting on
2026-12-11 UTC that is **2026-12-05 or later** (if the server clock still reads
2026-12-10 UTC, **2026-12-04 or later**). A syslog-style date without a year
takes the file's year (the year rule, F-039). `messages` may not exist.

**Paste back:** the journal line and the file lines.

**Stop (AC1):** if the journal or any file is older than 6 days, **stop** and
tell the lead: the daily deletion is not keeping the limit, and the run does not
start. If a date is exactly at the 6-day boundary, record it and tell the lead;
that is the exact boundary, not a missed deletion, and the lead decides. Do not
delete or rotate anything.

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

**What you should see:** `count 1 or more`. At least the `log_age` alert at
`2026-12-08T17:22:27Z` (the day-0 test alert) should be there; there may be
more, because the copy has been recreated since. No new `log_age` or
`heartbeat` alert was expected after the 2026-12-10T16:07:41Z deploy (I-002
TASK-016 saw 0 alerts since the deploy start). This is **the new baseline**:
day 8 compares with what you record now, not with 2026-12-08.

**Paste back:** the count and every alert's time and kind. If an alert appears
that is newer than the last daily run and says something in its kind or time
that the lead cannot explain, say so; do not open its message.

**Stop:** an alert alone is not an AC1 stop (the planner switch and I-002's work
recreated containers). Record all of them. If a message would show an address,
do not paste it.

## Step 9. Tell the lead the before-checks are done

Send one short message: "AC1 done", with the commit, the time zone, the
container lines and their counts, the image prefixes, the entry counts and
hashes, the check result, the timer result and the alert baseline. **Do not
start the run.** The lead decides whether the before-checks pass.

**Stop (S7):** the lead runs `pex.sh check-drift I-001` before the sitting. If
it is not clean, the lead does not start; you do not run anything.

---

# Part B — the pause and the scripted visits, about 20 to 25 minutes

**First, check the clock.** Paste:

```
date -u +%FT%TZ; date +%s
```

**Stop (time):** the run starts only at or after **`2026-12-10T21:00:00Z`**
(epoch **1796936400**). If the seconds number is **less than 1796936400**, the
gate is not open: **stop and wait**, then check again; tell the lead. If the
seconds number is **1797022800 or later** (`2026-12-11T21:00:00Z`), **stop**:
day 0 would be 2026-12-12. Do not send the visits.

**Stop here. Nothing is run on the server during this part.**

1. Tell the lead: **"Ready for the visits."**
2. The **lead** sends the scripted visits from the cloud session's machine. You
   do not send them, and you do not use your tablet or browser for them.
3. The visits use exactly the marker set in the table above, made fresh for this
   run and never used before or after:
   - the run id, a random string of at least 16 characters, in the **path or
     query of every request** and in every user-agent;
   - the three documentation IPv4 addresses in the **same path** as the run id
     in three requests, so Django's own record holds both; the IPv6 address in
     a request header a log might record (it may appear in no store);
   - the real public address of the sending machine only as a keyed hash
     prefix, and only on an entry that also carries the run id. No store,
     setting or capture is added to record it.

   On day 8 the rule is: a run-id or documentation-range address counts
   wherever and whenever it occurs; the sending address counts only in an entry
   dated at or before the cut-off; and an occurrence whose date cannot be read
   counts as found.
4. The visits include the four TASK-012 pages: **`/signin/`, `/learn/sw/`,
   `/learn/en/`, and `/test-phones/`** (without the password). `/test-phones/`
   must answer **200 with its password form**; anything else is S9: stop and
   ask. They also include the planner's **public pages by GET only**:
   `/planner/en/` and `/planner/sw/`. **Nothing is submitted** (no form post),
   and no plan is opened, counted or read. A page that submits nothing is the
   whole planner part.
5. The lead's box also sends **one plain-HTTP request to port 443** (so Caddy
   logs a handshake error) and **connection attempts to ports 21, 25 and 8080**
   (so the firewall and kernel lines are exercised), as on 2026-12-08. These are
   plain requests and connection attempts: they submit no form and open no plan.

**When the lead says the last visit is sent**, paste this box at once. It prints
the run end and the cut-off by the server's clock and checks both ends of the
day-0 gate:

```
END=$(date +%s); CUT=$((END+600)); echo "run end: $(date -u -d @$END +%FT%TZ) ($END)"; echo "cut-off: $(date -u -d @$CUT +%FT%TZ) ($CUT)"; if [ "$CUT" -lt 1796936400 ]; then echo "STOP: the cut-off is before 2026-12-10T21:00:00Z (day 0 would be 2026-12-10)"; elif [ "$CUT" -ge 1797022800 ]; then echo "STOP: the cut-off is at or after 2026-12-11T21:00:00Z (day 0 would be 2026-12-12)"; else echo "cut-off is on 2026-12-11 (Nairobi)"; fi
```

**Paste back:** the run end, the cut-off and the last line.

**Stop (time):** if the last line is `STOP: …`, **stop before the key swap**.
The run cannot set day 0 to 2026-12-11; tell the lead; no day 0 is set and no
result is claimed. Do not delete or create the key file.

If the last line says the cut-off is on 2026-12-11, **wait 10 minutes and send
nothing** — the lead sends nothing from the sending machine, and you run nothing
that opens the website or sends a request. The cut-off is the end of the wait.
Tell the lead when the cut-off is reached.

**Stop (S6):** if anything you see looks like a real person's data or a real
address, stop and tell the lead. Do not copy it.

**Stop (S8):** if the lead cannot send the visits, the run does not start. Tell
the lead; the date is asked again. Do not send them from your own connection.

## For the lead only — the visit set (komy does not run this)

The lead sets the copy's address in `ADDR` from its own record; the address is
never stored in the evidence. One paste; it prints the run start, the status of
each request, the probe exits and the run end. It submits nothing and opens no
plan:

```
ADDR='https://…'; RUNID='DAY0-4d7a91c3e6b28f05'; D0='192.0.2.88'; D1='198.51.100.41'; D2='203.0.113.166'; D3='2001:db8::3f4c:8a21'; UA="T035 $RUNID"; HOST=${ADDR#https://}; HOST=${HOST%%/*}; echo "run start:"; date -u +%FT%TZ; date +%s; for p in "/?m=$RUNID&d=$D0" "/learn/sw/?m=$RUNID" "/learn/en/?m=$RUNID" "/signin/?m=$RUNID" "/test-phones/?m=$RUNID" "/planner/en/?m=$RUNID" "/planner/sw/?m=$RUNID" "/x/$D0-$RUNID" "/x/$D1-$RUNID" "/x/$D2-$RUNID" "/x/[$RUNID]/"; do printf '%s ' "$p"; curl -g -s -o /dev/null -w '%{http_code}\n' --max-time 20 -A "$UA" -H "X-Mark: $D3" "$ADDR$p"; done; echo "tls_probe:"; curl -s -o /dev/null --max-time 15 "http://$HOST:443/"; echo "tls_probe_exit $?"; for port in 21 25 8080; do curl -s -o /dev/null --max-time 5 "telnet://$HOST:$port" </dev/null; echo "port_${port}_exit $?"; done; echo "run end:"; date -u +%FT%TZ; date +%s
```

`curl -g` is required for every path with `]`; plain `curl` treats the brackets
as a glob. Record the run start (the two lines after `run start:`) and the run
end (the two lines after `run end:`).

**Expected statuses:** `/`, `/learn/sw/`, `/learn/en/`, `/signin/` and
`/planner/en/` **200**; `/test-phones/` **200 with its password form** (no
password typed); `/planner/sw/` 200 if present, otherwise 404 (record it); the
three `/x/<documentation-address>-<run id>` paths **404**; the `/x/[...]` path
may answer 404 (or 400; record it). **Any `000` or any `5xx` is a stop**: the
visit did not reach the copy. **`/test-phones/` answering anything other than
200 with its password form is S9: stop and ask.**

**Expected probe exits:** the `tls_probe_exit` and the three `port_*_exit`
values are recorded as facts, not pass/fail. The three blocked ports normally
exit non-zero (7 or 28); a connected port exits 0. If any blocked port
connects, stop and tell the lead. The probes submit nothing and open no plan.
Then tell komy "sent".

---

# Part C — the day-0 inventory (AC2), about 20 to 30 minutes

Do this only after the 10-minute cut-off has passed. Nothing is sent from the
sending machine in between.

## Step 10. Remove the previous run's key file and make a new root-only one

**Do not run any part of this step before the cut-off.** The old key is the one
made at the first sitting on **2026-12-10T11:08:10Z** (T-031). On that first
sitting the key was removed early by mistake (about 10:58Z, before the 11:04:54Z
cut-off); it was safe because no request reached the copy, but the lead had to
have 10.1 and 10.2 run again after the cut-off. **Do not repeat that mistake.**
If the old key is removed early, stop, tell the lead, and complete the swap
after the cut-off; do not run the inventory until the new key exists.

Before this step, write down the **run end** and **cut-off** from Part B (run
end + 600). The lead sends the two boxes below with `CUTOFF` replaced by the
cut-off number. **Do not paste them with the word `CUTOFF` still in them**
(they refuse to run in that case). **Each box checks the gate itself** and
refuses to run before the cut-off.

This is the only file change in the sitting. It prints metadata only; the key's
contents are never printed.

```
CUT=CUTOFF; NOW=$(date +%s); case "$CUT" in ''|*[!0-9]*) echo "STOP: CUTOFF has not been replaced with the cut-off number; do not remove the key";; *) if [ "$NOW" -lt "$CUT" ]; then echo "STOP: the cut-off ($CUT) has not passed (now $NOW); do not remove the key"; else rm -f /root/.nakuru-mark-hmac; test -e /root/.nakuru-mark-hmac && echo "still there" || echo "old key gone"; fi;; esac
```

**What you should see:** `old key gone` (the previous run's key is gone). If
the box prints `STOP: …`, **do not remove or create anything**: wait, tell the
lead, and run the box again only after the cut-off (or after the lead replaces
`CUTOFF`).

Then make the new key (run this only after the box above printed `old key gone`):

```
CUT=CUTOFF; NOW=$(date +%s); case "$CUT" in ''|*[!0-9]*) echo "STOP: CUTOFF has not been replaced with the cut-off number; do not make the new key";; *) if [ "$NOW" -lt "$CUT" ]; then echo "STOP: the cut-off ($CUT) has not passed (now $NOW); do not make the new key"; elif [ -e /root/.nakuru-mark-hmac ]; then echo "STOP: the old key is still there; do not make a new one"; else umask 077; head -c 32 /dev/urandom | od -An -tx1 | tr -d ' \n' > /root/.nakuru-mark-hmac; chmod 600 /root/.nakuru-mark-hmac; stat -c '%n | %s bytes | mode %a | owner %U | changed %y' /root/.nakuru-mark-hmac; fi;; esac
```

**What you should see:** `/root/.nakuru-mark-hmac | 64 bytes | mode 600 |
owner root | changed …` (the time is now, on 2026-12-11 Nairobi / late
2026-12-10 or 2026-12-11 UTC). If the box prints `STOP`, do not run it again
until the lead says so.

**Paste back:** `old key gone` and the `stat` line. **Never** run `cat` on the
key and never paste its contents.

**Stop (S9):** if the old-key line says `still there`, the new-key box prints
`STOP`, or the new file is not 64 bytes / mode 600 / owner root, stop and tell
the lead. Do not retry with another flag.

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
It reads the whole journal, then each container's output from the journal by
its container name (both output channels are in the journal), the text logs and
every other `/var/log` file, compressed copies included, and it counts the db
container's lines by kind. It may take a few minutes.

**Box 12a.** Paste this whole block, from `cat` to the final `PY`:

```
cat > /root/t035-inventory.py <<'PY'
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
PY
```

**If the paste breaks:** if the console shows an unfinished `>` prompt or
`^[[200~`, press **Ctrl-C once**, clear the line, and paste the block again
from its first line before running Box 12b. Never run a half-written file.

**Box 12b.** Check that the program arrived whole. Paste this line:

```
sha256sum /root/t035-inventory.py; wc -l /root/t035-inventory.py
```

**What you should see:** the full sha256
`e11f4d0f5e81ee0e6a8fb72273b4a6ee60394265aecd7d07ae3da33c9a6dfcfd`
(first 12: `e11f4d0f5e81`) and `544 /root/t035-inventory.py`.

**Stop:** if either value differs, **do not run the program**. Remove it with
`rm /root/t035-inventory.py` and tell the lead.

**Box 12c.** Run it once. The lead sends this line with `RUN_END` and `CUTOFF`
replaced by the two numbers from step 11 (run end, and run end + 600); all other
values are already inside the line. Do not paste it with the words `RUN_END` or
`CUTOFF` still in it.

```
python3 /root/t035-inventory.py 1796888072 RUN_END CUTOFF DAY0-4d7a91c3e6b28f05 192.0.2.88,198.51.100.41,203.0.113.166,2001:db8::3f4c:8a21
```

If no new line has appeared for 10 minutes after the header, press Ctrl-C and
tell the lead; the program also stops a stalled read itself after 10 minutes and
prints `STOP AND ASK`.

**Box 12d.** Remove the program:

```
rm /root/t035-inventory.py
```

**Paste back:** the whole output of Box 12c. It has no address, no key, no
value and no log line. Do not paste anything else from the screen.

## Step 13. Read the inventory output

The output is about 60 to 90 short lines. Read it with the lead. It contains:

- the header: the run end, the cut-off, the deploy end (the db counts start),
  `day 0 (Africa/Nairobi date of the cut-off): 2026-12-11`, the server's time
  zone, the marker sha256-12 values, and
  `key file: present (mode 600, 64 bytes; never printed)`;
- `== (a) journal ==`: entries searched, **run id occurrences**, documentation-
  address occurrences, `[REDACTED] lines with run id` (the planner filter's
  removals), the **journal total (AUTHORITATIVE)**, and the journal's oldest
  entry (6 days or less). Because three paths carry a documentation IPv4
  address **and** the run id, `[REDACTED] lines with run id` should be **at
  least 3**; if it is less than 3, stop and tell the lead (the filter's
  redaction was not observed). The plain documentation-address count may be 0
  in the journal because the filter removed them — that is the point.
- `per container (journal read by container name)`: for each listed container,
  `run id ... | docs ... | [REDACTED]+run id ...`, read from the journal by
  `CONTAINER_NAME`. This is the container's own output; a per-container `0` is
  accepted only beside the journal total. If the journal total is above 0, the
  journal total is the one that counts.
- `kernel lines ... | run id ... | docs ...` and `firewall lines in the
  journal ...` (firewall logging is off by design, so 0 is expected);
- `== (b) container log files ==`: every listed container on **journald**;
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
- **Read failure:** any `STOP AND ASK` line about a read deadline (`a read did
  not finish within 600 seconds`), `the journal returned 0 entries`, or `the
  journal oldest entry cannot be read`: **stop**. A failed read is not a zero
  result. Do not run the program again without the lead.
- **AC1/S3:** a `REPORT TO LEAD (S3)` line (an oldest entry is over 6 days in
  the inventory) is recorded and told to the lead; the Step 6b before-check is
  the gate. Do not delete or rotate anything; the lead decides.
- **S8:** a container is not on journald, or a store cannot be read: stop and
  tell the lead. Do not delete or repair anything.
- A per-container `0` on its own is **not** a stop when the cross-check line
  says the journal total is also 0. If the journal total is above 0, that is a
  marker and is recorded; it is expected on day 0 in the stores we control.

## Step 14. Record the run window, cut-off and day 0

From steps 11 and 13, and the lead's `run start` lines, write down for the lead:
**run start** (UTC and seconds), **run end** (UTC and seconds), **cut-off** (UTC
and seconds), the server's time zone, and **day 0 = 2026-12-11** (the
Africa/Nairobi date of the cut-off). The earliest day-8 date is **2026-12-19**
(Africa/Nairobi).

**Paste back:** those five facts.

**Stop:** if the cut-off is at or after `2026-12-11T21:00:00Z`, tell the lead:
the run cannot set day 0 to 2026-12-11, and no result is claimed. Do not delete
the key file; the lead decides. This should already have stopped the sitting at
the Part B run-end box, before the key swap.

---

# Part D — the database counts and the known earlier line (AC3), about 5 minutes

This is the last two blocks of the Box 12c output. No new command is needed. If
the output stopped before these blocks, do not rerun; tell the lead.

## Step 15. Read the db counts and the known pre-fix line

**What you should see:**

- `== db container journal (deploy end to cut-off) ==`
  `lines: … | LOG … | FATAL … | PANIC … | ERROR 0 | WARNING 0 | STATEMENT 0 |
  DETAIL 0`
  `db window: first entry … | last entry … (timestamps only)`
  `other: … | lines holding a day-0 marker: 0`
  The window starts at the end of the **2026-12-10T07:34:32Z** deploy (the db
  container was not recreated since then) and ends at the cut-off. The expected
  counts for `ERROR`, `WARNING`, `STATEMENT` and `DETAIL` are **0**. `LOG`,
  `FATAL`, `PANIC` and `other` are recorded as they are (routine start-up,
  checkpoint and recovery lines are LOG). The **first and last entry** timestamps
  are the entry date for the S6 note; they are timestamps only, no line content.
- the known pre-fix line, by file, date, tag and length only, or:
  `known pre-fix line: gone (not found in the text logs)`.
  The file is **the file the program names**; the known content is dated
  `2026-12-09T10:23:37`, tag `0cfb38edafb5[3801]` (expected `/var/log/syslog.1`
  or a rotated copy (for example `syslog.2.gz`), whichever the program names).
  The length is **the length the program reports** (on 2026-12-10 it reported
  162, the shorter ERROR companion of the same failed insert; the 934-character
  STATEMENT line sits beside it). A
  different file or length is recorded, not a mismatch. It is **known earlier
  content, not a day-0 marker**, and ages out with rotation.

**Paste back:** the db block and the known-line line.

**Stop / report:**
- If the db block says `lines: 0`, `STOP AND ASK: the db journal window
  returned 0 lines`, or any other `STOP AND ASK` line from the db read,
  **stop**: a failed or partial read is not a zero result. Tell the lead; do not
  rerun.
- Expected 0 ERROR, WARNING, STATEMENT and DETAIL lines. **Any other count is
  recorded and reported to the lead for I-002 the same day**; do not delete it.
- **S6 trigger:** any STATEMENT or PANIC line of the db container in the window,
  and the known pre-fix line, are recorded by store, date and count only. Use the
  `db window` first/last entry timestamps as the entry date for a db line. The
  lead tells I-002's lead. Do not read the line.
- **Stop:** if `lines holding a day-0 marker` is not 0 (the program prints
  `STOP AND ASK`), stop and tell the lead. It is an I-001 stop only in that
  case; otherwise the count is a finding for I-002.
- If the known line is gone, record “gone”; that is not a stop.
- **Sending-address prefix:** the program prints `sending-address keyed
  prefixes (HMAC-SHA256-12): N …` or `not applicable: not captured`. If it
  prints prefixes, record them. **The reviewed TASK-013 day-8 script as it
  stands cannot use them**: it hardcodes "not applicable: not captured at day
  0" and ignores a fifth argument. The lead must update that script before
  2026-12-19 if a prefix appears. The likely result on this copy is "not
  captured" (no access log; firewall logging off; the Caddy error line carries
  no run id), in which case nothing is needed.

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

The day-0 run started at the **run start** the lead's box printed (recorded in
step 14), and the cut-off is the time recorded in step 11.

**Stop (S4):** if Backups are **On**, or any snapshot was made **in the
run-to-cut-off window**, or any snapshot is **older than 7 days at the sitting**
(late on 2026-12-10 UTC that is created before 2026-12-03; after midnight UTC on
2026-12-11, before 2026-12-04; report the created dates and the lead decides),
**stop** and tell the lead. Do not delete or reclassify anything. If the lead
says to delete a snapshot made in the window (as the owner decided on
2026-12-08), use the Delete button and record the deletion; otherwise stop.

## Step 17. Tell the lead the sitting is done

Send one short message with: the before-check facts; that the lead sent the
scripted visits from the cloud session's machine, not from komy's tablet; the
run start, run end, cut-off and time zone; the inventory's key counts; the db
counts and the known line; the snapshots/backups; and **day 0 = 2026-12-11;
earliest day 8 = 2026-12-19**. If the inventory printed sending-address
prefixes, say so and note that the TASK-013 script needs updating before
2026-12-19. Say that the new
key file is present, root-only, and stays until TASK-013 ends; the planner stays
**on**; and the copy must not be changed during the 8 days.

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
| AC1/S7 | the lead's drift check is not clean, or the clock is before the gate when Part B starts | do not start; tell the lead |
| AC1 | the commit is not `1756d3c…`, the folder is not clean, the reflog moved after `2026-12-10T16:07:41Z`, a container was created after it without a recorded cause, the app image is still `990c99d1f359`, the entry names/hashes differ, the planner switch is off, or the one-command check differs | stop; do not start the run; the lead decides |
| AC1 | the journal or a text log's oldest entry is over 6 days at the before-check | stop; the run does not start |
| Read failure | a read deadline, 0 journal entries, an unreadable journal oldest, or 0 db lines | stop; a failed read is not a zero result |
| S2 | a step needs a different log mechanism or setting change | stop; return to the lead |
| S3 | the daily timer missed a run; in the inventory an oldest entry is over 6 days (a `REPORT TO LEAD (S3)` line) | stop/report; the Step 6b gate decides; a day-0 marker in an expected store is not a stop on day 0 |
| S4 | a marker is in an “other `/var/log` file”, a container log file outside the journal exists, a store outside the list holds an address, or a snapshot is over 7 days or made in the window | stop; record; delete or reclassify nothing |
| S5 | a step needs a new tool, permission or outside service | stop; this sitting allows none |
| S6 | anything looks like a real person's data or a real address; or a db STATEMENT/PANIC line or the known pre-fix line | stop (or record only store/date/count for the db line); tell the lead |
| S8 | the design does not say something a step needs | ask the lead; do not guess |
| S9 | a step would show a secret or value, change an existing entry, or need access you do not hold | stop that step; nothing is forced |
| AC4 | Backups are On, a snapshot is over 7 days old, or one was made in the run-to-cut-off window | stop and tell the lead; delete only if the lead says so |
