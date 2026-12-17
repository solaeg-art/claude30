# I-001 TASK-012 evidence — hosted log limits and SPIKE-003 day 0

Task: `.agent-pipeline/tasks/T-022.md` (I-001 TASK-012, SLICE-002).
Packet: I-001 handoff v021, `.discovery/I-001/baselines/handoff/v021/artifacts/07-execution-handoff.md`,
TASK-012. Prepared by the tester (pass 4) from the relay record
`.agent-pipeline/logs/T-022/sitting.md`, the guide
`.agent-pipeline/logs/T-022/tester-1/guide.md`, T-023 and readiness-020.

**Where this evidence lives.** Packet v020/v021 decided that this evidence stays
in the claude30 logs so `main` does not move before TASK-013 (readiness-020
F-050). This file therefore **replaces** the planned
`docs/evidence/I001-TASK-012-evidence.md`; nothing in the platform repository
was added or changed for it. The raw relay record and the screenshots are in
`.agent-pipeline/logs/T-022/`; the guide and scripts in
`.agent-pipeline/logs/T-022/tester-1/`.

**Redaction.** No password, key, token, real internet address, console login
line or log content is reproduced here. The console's login banner was not
recorded. The copy is referred to as "the hosted test copy", not by address.
The made-up markers (documentation-range values, not real addresses) are
named in the TASK-013 handover and are in the relay record; the AC4 summary
records the run-id hash prefix, and the sending address is **NOT CAPTURED**.
Entry values are never recorded: only names and sha256 fingerprints.

## Environment and versions

| Item | Value |
| --- | --- |
| Copy before the sitting | HEAD `3d70a84c1dfb80278ca5a67ac576834a3b9ff460` (merge of PR 11), detached, clean; rollback version `3d70a84` |
| First deploy in the sitting | `5f8cca0712258096e496c0046a69db7067c165e4` (TASK-011 merged), "Updated.", no error |
| Copy at the end (packet v021 Base-sha) | `ead8dee2399bec3b2f54e8ddb97a2b842336e3f1` (T-023 fix merged), four containers up |
| Server time zone (recorded at step 18) | `Etc/UTC` (+0000) |
| Sitting | 2026-12-08, about 14:27–18:07 UTC, with a pause after step 10d and a resume at R1 |

## Sitting timeline (including the pause and the T-023 resume, F-044)

| Time (UTC) | Step | What was recorded |
| --- | --- | --- |
| 14:27 | 1 | Copy at `3d70a84` (merge of PR 11), detached HEAD, clean. Rollback version `3d70a84`. |
| ~14:30 | 2 | Q-093 survey: only standard Ubuntu/DigitalOcean units; no nakuru timer, service or cron; root crontab 0 lines; no pull/update process. FETCH_HEAD 2026-12-06 11:21:43 UTC. No self-update, so step 4g was skipped. |
| 14:40 | 3 | Entry names only; sha256 of `.env` and `app.env` (below). No `NAKURU_PLANNER_PUBLIC`, no `NAKURU_DB_PLANNER_*`. |
| 14:41–14:45 | 4 | Before-state: other `/var/log` listing; the **three text logs that exist** (syslog, kern.log, ufw.log; `messages` absent) and their copied/rotated files; journal oldest 2026-11-21T15:32:20Z; `/var/log/journal` and `/run/log/journal`; 97.7M; volumes: the first paste failed, and komy re-ran `docker volume ls` before step 5 and pasted the three names with the step-5 message (Lead correction at the end of `sitting.md`; relayed, no screenshot); databases `nakuru`, `nakuru_ledger`, `nakuru_ledger_copy` — **no `nakuru_planner`**; logrotate files `rsyslog` and `ufw`; step 4g skipped. |
| after 14:45 | 5–8 | Banner made-up data only; no Farm planner link; deploy to `5f8cca0` "Updated." with no errors; the planner database created empty at komy's choice and migrated; four containers up. |
| ~14:55 | 10b | Host step clean: "removed 0 rotated copies, 0 exited containers"; clean-up done. The step-8 update's own clean-up output is **not** in the relay record (readiness-020 F-045). |
| after 14:55 | 10d | **Paused.** `logrotate --debug /etc/logrotate.d/nakuru-logs` reported "parent directory has insecure permissions … Set su directive" for syslog, kern.log, ufw.log and messages; the full `/etc/logrotate.conf` read had 0 errors. 10c (just-after) was not taken. Nothing was deleted after this stop. komy: "Pause and fix first". |
| 2026-12-08 | T-023 | Fix task T-023 (`su root syslog`, install-time group guard, tests) reviewed and merged as `ead8dee`; packet v021 approved and exported (`39d5287`); S7 check-drift clean before resume. |
| ~16:37 | R1 | Before listings re-taken **ahead of the redeploy** (F-044): other `/var/log`; only syslog, kern.log, ufw.log active (no rotated copies); journal oldest 2026-12-04T19:41:53Z; permissions `/var/log` root:syslog `drwxrwxr-x`, three logs syslog:adm `-rw-r-----`; first lines 2026-12-06T00:00. |
| — | R2 | Redeploy `ead8dee` with `SKIP_HOST=1`: build ok, db healthy, "No migrations to apply", web/worker Started, caddy Running, "Updated."; warnings: staticfiles.W004 (pre-existing) and the planner models-without-migration warning (deviation 4). |
| — | R3 | Step 9 at `ead8dee`: four containers up; no Farm planner link. |
| — | R4a/R4b | Explicit host step clean (removed 0 copies, 0 containers, vacuum 0B); just-after listing: same file set as R1, none smaller, no missing/new/replaced; journal oldest 2026-12-04T19:41:53Z (3.9 days), 70.3M; owners/modes unchanged. AC3 good. |
| ~17:14 | R5 | 10d with the fix: only `/etc/logrotate.d/nakuru-logs` names the four (messages absent); line `su root syslog`; our file's read considers syslog, kern.log, ufw.log and messages (messages missing — skipping); no insecure/error/unknown group/duplicate; full config 0 matches for error/duplicate/insecure/unknown-group, but it does not record the four as considered. |
| ~17:14 | R6 | `logrotate --force /etc/logrotate.d/nakuru-logs` exit 0; `apply-host.sh cleanup` exit 0; after: syslog.1 10230445 (Dec 8 17:14), kern.log.1 3160734, ufw.log.1 3135037; fresh syslog 17791 bytes; ownership syslog:adm `-rw-r-----` unchanged. T-023 findings 1, 2, 8 confirmed; finding 4 partly (our file only; the nightly timer rotation itself is first seen at day 8). |
| 17:16 | 11–13 | Timer enabled/active/success (NEXT 2026-12-09 00:30 UTC, LAST -); check: Journal 3 d 21 h, Text logs 2 d 17 h, Daily run 0 d 0 h, journald ×4, firewall off, no alert; status file 336882 s (3.9 days), run_at 2026-12-08T17:16:35Z. |
| 17:19:50 | 14–16 | Four pages 200; password field 1; oldest text line 2026-12-06, journal 2026-12-04; json/local logs 0; three volumes (same as the relayed before list; no screenshot). |
| 17:22:27 | 17 | Alert 0 → 1 (missing status, fixed text, no address) → 1 after restore (no new alert). |
| 17:25:10 / 17:25:38–45 | 18–19 | Run start `1796750710` = 2026-12-08T17:25:10Z; scripted visits sent; all expected 200/404; TLS probe exit 0; blocked ports 21/25/8080 exit 7. |
| 17:26:31 / 17:36:31 | 20 | Run end `1796750791` = 2026-12-08T17:26:31Z; cut-off `1796751391` = 2026-12-08T17:36:31Z. Last request was 17:25:45Z. |
| ~17:37 | 21 | Backups Off; one snapshot created 2026-12-08T17:35:40Z inside the window (not by the guide), 6.93 GB; komy: "Delete it now"; deleted, list empty. |
| — | 22 | Day-0 inventory (below). |
| — | 23 | HEAD `ead8dee`; names identical to step 3 (.env 7, app.env 21); both fingerprints identical. |
| ~18:07 | done | Sitting finished. |

## Q-093 — does the copy update itself?

**Answer: updated by hand; nothing on the server pulls from GitHub or redeploys
on its own.** The step-2 survey listed every timer and running/enabled service:
only standard Ubuntu and DigitalOcean units (apt-daily, unattended-upgrades =
OS security updates; DigitalOcean's own agent updater = not our code). No
nakuru timer, service or cron file; root crontab 0 lines; no pull/update
process. `FETCH_HEAD` 2026-12-06 11:21:43 UTC, with web/worker up 2 days and
caddy/db up 2 weeks: a hand update on 2026-12-06. The owner's Q2 pause branch
was therefore not used (step 4g skipped).

## AC verdicts

### AC1 — met

- **Before:** commit `3d70a84c1dfb80278ca5a67ac576834a3b9ff460`, detached,
  clean. **After:** `ead8dee2399bec3b2f54e8ddb97a2b842336e3f1`. (Two deploys:
  `5f8cca0`, then the T-023 fix `ead8dee`; the commit change is the approved
  fix, not a settings change.)
- **Q-093:** updated by hand; every timer/service/cron listed; no self-update
  (above). Every scheduled job and timer is recorded in the relay record.
- **Entry names before = after.** `.env` (7): NAKURU_DB_OWNER_PASSWORD,
  NAKURU_DB_WEB_PASSWORD, NAKURU_DB_WORKER_PASSWORD,
  NAKURU_LEDGER_APP_PASSWORD, NAKURU_LEDGER_OWNER_PASSWORD,
  POSTGRES_PASSWORD, SITE_ADDRESS. `app.env` (21): DJANGO_SETTINGS_MODULE,
  NAKURU_ALLOWED_HOSTS, NAKURU_DB_HOST, NAKURU_DB_NAME,
  NAKURU_DB_OWNER_PASSWORD, NAKURU_DB_OWNER_USER, NAKURU_DB_PORT,
  NAKURU_DB_WEB_PASSWORD, NAKURU_DB_WEB_USER, NAKURU_DB_WORKER_PASSWORD,
  NAKURU_DB_WORKER_USER, NAKURU_ENV_FILE, NAKURU_LEDGER_APP_PASSWORD,
  NAKURU_LEDGER_APP_USER, NAKURU_LEDGER_OWNER_PASSWORD,
  NAKURU_LEDGER_OWNER_USER, NAKURU_PHONE_LOOKUP_KEY, NAKURU_SECRET_KEY,
  NAKURU_SMS_WEBHOOK_TOKEN, NAKURU_TEST_PHONES_PASSWORD,
  NAKURU_UPTIME_TOKEN. No value is recorded.
- **Fingerprints before = after:** `.env`
  `a3d5c3b5a7a0828f03d794174fd88b203e8df5a865ee1d4e8349f21e4f62ffe1`;
  `app.env`
  `8ce4e836ae2c43b09bb9880bc5c8d54e064a4dad796d562f8d93eea669303d5e`.
  Zero changed entries.
- Note: no `NAKURU_PLANNER_PUBLIC` and no `NAKURU_DB_PLANNER_*` name; the
  planner switch is off. The planner database was created empty during the
  sitting at komy's choice (deviation 5).

### AC2 — met with notes

- Deploy to `5f8cca0` "Updated." with no errors; after the T-023 fix, redeploy
  to `ead8dee` "Updated." with no errors. Four containers up, db healthy.
- Timer: enabled, active; the service run `Result=success`; NEXT
  2026-12-09 00:30 UTC; LAST `-` (the timer itself had not fired; the
  completed run is the service run + fresh status file).
- One-command check: `Journal: 3 d 21 h`; `Text logs: 2 d 17 h`;
  `Daily run: 0 d 0 h`; journald for db, web, worker, caddy; firewall logging
  off; last job row 2026-12-08 17:55 (Nairobi time), finished, oldest 3 d
  19 h, timer ran 2026-12-08T14:55:47Z, no alert.
- Journal limit: `MaxRetentionSec=5day`, `MaxFileSec=1day` (own drop-in and
  effective config).
- Status file readable in the worker: `oldest_entry_age_seconds=336882`
  (3.9 days), `run_at=2026-12-08T17:16:35Z`.
- Pages: `/signin/`, `/learn/sw/`, `/learn/en/`, `/test-phones/` all 200;
  `/test-phones/` password-form field count 1, no password typed.
- Notes: the check's `Journal` line is 3 d 21 h (within 6), and the configured
  5-day limit is the drop-in; the timer's LAST is `-` while the service run
  succeeded; the job row at 14:55:47Z is the app's previous run, not the
  17:16 service run.

### AC3 — met with notes

- **Just-before (R1, ahead of the redeploy, F-044):** other `/var/log` listing;
  only syslog, kern.log, ufw.log active (no rotated copies); journal oldest
  2026-12-04T19:41:53Z; `/var/log` root:syslog `drwxrwxr-x`; the three logs
  syslog:adm `-rw-r-----`; first lines 2026-12-06T00:00 (~2.7 days).
- **Just-after (R4b, after the explicit host step):** the same file set; no
  file missing, new or replaced by a rotated copy; none smaller (droplet-agent,
  sysstat, btmp and auth.log grew; syslog 9942589, kern.log 3160734, ufw.log
  unchanged 3135037); journal oldest 2026-12-04T19:41:53Z (3.9 days), 70.3M;
  owners/modes unchanged.
- **Final store check (step 15, after R6):** oldest text line 2026-12-06;
  journal oldest 2026-12-04T19:41:53Z; json-file/local log files 0; three
  volumes, same as the relayed before list (Lead correction; no screenshot).
- The **three text logs that exist on this host** (syslog, kern.log, ufw.log)
  had first lines 2026-12-06T00:00 at R1/R4b; `messages` **does not exist** on
  this copy. AC3's store-(c) list is the four names; the absent `messages` is
  recorded and the criterion is met on the files that exist. After R6 the fresh
  syslog starts 2026-12-08T17:14:44 and the rotated syslog.1 is 2026-12-06.
  0 address-bearing stores older than 6 days; 0 other files removed, truncated
  or rotated by the step. Met.
- Notes: the first working forced rotation happened at R6, **after** the R4b
  just-after listing; it rotates store (c) only, so the other-files comparison
  is unaffected, and the final store (c) state is within 6 days. The step-8
  clean-up's own output is not recorded, and the old October/November rotated
  copies seen at step 4 are gone by R1 — the approved clean-up removed them
  (readiness-020 F-045); "nothing was deleted" is true only after the 10d
  stop.

### AC4 — met with notes

- Marker set made fresh: one made-up run id (21 characters; at least 16, as the
  packet requires) and four made-up
  documentation-range addresses. Run-id hash prefix recorded:
  **`1783cce8e3ef`** (sha256-12). The raw made-up markers are given to
  TASK-013 in the handover below and are in `sitting.md` step 18; this AC4
  summary keeps the hash prefix as the reference value.
- Run window: start `1796750710` = 2026-12-08T17:25:10Z; last request
  17:25:45Z; run end `1796750791` = 2026-12-08T17:26:31Z; cut-off
  `1796751391` = 2026-12-08T17:36:31Z; server time zone `Etc/UTC`.
  The recorded run end is 46 s after the last request, so the cut-off is
  conservative (10 m 46 s after the last request). Nothing was sent from the
  cloud session after 17:25:45Z; the snapshot at 17:35:40Z is a DigitalOcean
  console action, not a request.
- **Day-0 inventory** (window 17:25:10–17:36:31Z; store by store):

| Store | What it held on day 0 | Marker counts | Limit / note |
| --- | --- | --- | --- |
| (a) journal, `/var/log/journal` + `/run/log/journal` | 2128 entries, 87.8M | run id 5; documentation addresses 0; `[REDACTED]` + run id 3; sender 0 | configured 5 days; oldest 2026-12-04T19:41:53Z (3.9 days) |
| (a) per container (web, worker, caddy, db) | all four showed 0 in every column | 0/0/0/0 | **read failed**: per-container read 0 while the journal total was 5; journal total authoritative (deviation 1) |
| (a) kernel / firewall lines | 0 kernel lines; 0 firewall lines | 0 | firewall logging off by design |
| (b) container log files | four containers on journald; json-file/local files 0 | 0 | clean-up removed no container/log file; 0 remains |
| (c) syslog.1, kern.log.1, ufw.log.1 | rotated copies, first lines 2026-12-06 | 0/0/0 | under the daily 5-copy rotation |
| (c) `/var/log/syslog` (active) | first line 2026-12-08T17:14:44, 1292971 B | run id 5; docs 0; sender 0 | rsyslog copies journal entries into syslog; listed store, not S4 (deviation 2) |
| every other `/var/log` file | 0 of 48 held a marker | 0 | no S4 store found |
| sending address | **NOT CAPTURED** — no address in the caddy output for the window | — | recorded, not a stop; no keyed prefix exists (deviation 6 / F-048) |

- Planner filter: the three `[REDACTED]` lines with the run id show the
  documentation IPv4 addresses removed before the journal; raw documentation
  addresses in the journal are 0. The filter worked.
- Notes: all stores are listed and every other file is clear; the per-container
  split failed (below); the sending-address prefix is not recorded because the
  copy captured no sending address. The run-id and documentation markers are
  complete; the day-8 sender search has no keyed prefix (AC4 notes it).

### AC5 — met

- 17a: count 0.
- 17b: status moved aside; `run_now('log_age')` returned oldest missing, timer
  missing, `alerted: True`.
- 17c: count 1; the record at 2026-12-08T17:22:27Z carries the fixed
  missing-status text and **no address**.
- 17d: status restored; next run returned the normal age and `alerted: False`;
  count 1 (unchanged).
- Exactly one, then zero; met. On the hosted copy the alert email is a file in
  the web container and the SMS goes to the test-phones stand-in inbox; neither
  reaches komy; the database record is the evidence and its absence is expected.

### AC6 — met with notes

- Backups: **Off** (the page offers to set up automated backups).
- Snapshots: one existed at step 21, created 2026-12-08T17:35:40Z, 6.93 GB,
  inside the run-end-to-cut-off window; it was not in the step-4 before-state
  and was not made by the guide. komy chose "Delete it now"; it was deleted and
  the list is empty.
- Final state: backups not used, snapshots none — 7 days or less / not used.
  Met. Note: the snapshot could have captured the day-0 on-disk state; it was
  deleted at komy's decision, so no snapshot remains and its contents were not
  inspected (deviation 3).

## T-023 real-server checks (R5/R6) and T-021 carry-overs

- **T-023 finding 2 (su accepted):** `/etc/logrotate.d/nakuru-logs` line 10 is
  `su root syslog`; `logrotate --debug` on it considers syslog, kern.log,
  ufw.log and messages and reports only "messages does not exist — skipping";
  no insecure permissions, error, unknown group or duplicate. The full
  `/etc/logrotate.conf` read has 0 matches for error/duplicate/insecure/
  unknown-group.
- **T-023 finding 4 (four logs considered):** **partly confirmed.** In our
  own file's read, `/etc/logrotate.d/nakuru-logs` considers syslog, kern.log,
  ufw.log and messages; `messages` is absent, the only skip. The full
  `/etc/logrotate.conf` read recorded only 0 matches for error/duplicate/
  insecure/unknown-group — it did **not** record the four as considered there.
  The nightly timer rotation itself is first seen at day 8.
- **T-023 finding 8 (forced rotation and cleanup exit 0):** forced rotation
  exit 0; `apply-host.sh cleanup` exit 0; no Python traceback.
- **T-023 finding 1 (ownership):** the three existing logs (syslog, kern.log,
  ufw.log; `messages` absent) keep `syslog:adm`, `-rw-r-----`; after the forced
  rotation the fresh syslog is 17791 bytes with the same owner and mode;
  syslog.1/kern.log.1/ufw.log.1 keep the same owner.
- **T-021 9(a) (volumes):** the before list is the rerun relayed in the **Lead
  correction** at the end of `sitting.md` (komy re-ran `docker volume ls`
  before step 5 and pasted it with the step-5 message; no screenshot kept):
  `nakuru-test_caddyconfig`, `nakuru-test_caddydata`, `nakuru-test_dbdata`.
  The step-16 after list is the same three. The before/after comparison is
  therefore observed from a relayed list, not a screenshot; the clean-up
  reported "removed 0 exited containers", and `docker rm` without a volume
  flag cannot remove a named volume.
- **T-021 9(b) (forced rotation works):** R5/R6 above; the 10d failure is fixed
  on the real host.
- **T-021 9(c) (partial rewrite):** no `Stopped:` and no partial-rewrite
  message in either host step; after the step only `nakuru-logs` names the
  four logs. The other host logrotate files' entries for the four logs were
  rewritten as designed; the rotation settings of logs outside store (c) were
  not separately diffed in the sitting (limit recorded for readiness-020
  F-051 / Q-094).

## Deviations, named plainly

1. **The per-container inventory read gave 0 while the journal total was 5.**
   All four `docker logs`/window rows read 0 for every count, below the web
   lower bound, while the bounded journal total held the 5 run-id occurrences.
   The per-container read failed; the exact cause (Docker's journald output or
   the script's timestamp window) was not confirmed on the copy. The journal
   total is authoritative. The day-8 inventory must either read the journal per
   container by `CONTAINER_NAME` or treat the bounded journal total as
   authoritative (and record that the per-container split was not available).
2. **`/var/log/syslog` holds the run id (5) because rsyslog copies the
   journal.** The container output reaches journald and rsyslog also copies it
   into the active syslog. syslog is a listed address-bearing store (CON-006
   store list) under the daily 5-copy rotation; this is **not S4**. Day 8
   expects those lines rotated out by day 6; if they remain, that is the
   day-8/S3 finding.
3. **A snapshot was made during the window and deleted at komy's decision.**
   It was created 2026-12-08T17:35:40Z (inside the run-end-to-cut-off window),
   6.93 GB, not in the step-4 before-state and not by the guide. komy chose
   "Delete it now"; it was deleted; the snapshot list is empty. It could have
   held the day-0 on-disk stores; no snapshot was retained.
4. **The planner models-without-migration warning at the redeploy.** R2 printed
   "Your models in app(s): 'planner' have changes that are not yet reflected in
   a migration". The lead's check at `ead8dee` would create
   `apps/planner/migrations/0005` (delete `Plan`, alter `id` on `Arrangement`).
   This is an I-002 code defect on main; the planner switch is off and it has
   no effect on this sitting; routed to I-002 before TASK-010.
5. **The planner database was created empty at komy's choice.** The copy had no
   `nakuru_planner` database (Q5). After the deploy, komy chose "Yes, create it
   empty"; `create_planner_database` and the planner database migration ran;
   the planner switch stays off. This overlaps I-002 TASK-010's in-scope item
   and is recorded for I-002.
6. **The sending address is NOT CAPTURED.** No address appeared in the caddy
   output for the window, so no keyed prefix exists. This is recorded, not a
   stop; it is the F-038 cloud-sender alternative (no person's address), and
   AC4 notes that the evidence cannot record the sending-address prefix. The
   key file is still on the copy for the day-8 match.
7. **Order after the pause (F-044).** The first working forced rotation after
   the T-023 fix was in R6, after the explicit host step and the R4b just-after
   listing; the R1 before listing was taken ahead of the redeploy, and the
   redeploy used `SKIP_HOST=1`, so the explicit host step was the first host
   step. The R4b just-after listing is the AC3 comparison; the R6 rotation
   touches store (c) only.
8. **The step-8 clean-up output is not recorded (F-045).** The first sitting's
   step-8 update ran the clean-up; its output is not in the relay record. Step 4
   recorded three rotated copies (`syslog.2.gz`, `kern.log.2.gz`,
   `ufw.log.2.gz`, with October/November lines); the next recorded clean-up,
   step 10b, says "removed 0 rotated copies, 0 exited containers". The exact
   step-8 removed count is therefore not recorded; R1 shows the three old
   copies gone and the journal oldest moved from 2026-11-21 to 2026-12-04,
   consistent with the approved clean-up. "Nothing was deleted" applies after
   the 10d stop, not to the step-8 clean-up.
9. **The guide's step 9 expected `5f8cca0`; the resume deployed `ead8dee`.**
   Packet v021's Base-sha is the T-023 fix; the resume check was at `ead8dee`,
   and the AC1 after-commit is `ead8dee`. The first deploy to `5f8cca0`
   succeeded before the pause.
10. **The timer's LAST is `-`.** The timer is enabled and active and the
    service run succeeded; the timer had not itself fired (NEXT 2026-12-09
    00:30 UTC). The completed run is the service run and the fresh status file.

## Readiness-020 F-044 to F-051 — disposition for this evidence

- **F-044 (resume order):** addressed by R1/R2: before listings ahead of the
  redeploy, `SKIP_HOST=1`, explicit host step, R4b just-after, first working
  forced rotation R6. See deviation 7.
- **F-045 ("nothing deleted"):** the step-8 clean-up output is not recorded;
  the approved clean-up removed the old rotated copies (R1); the phrase is
  limited to after the 10d stop. See deviation 8.
- **F-046 / F-047 (T-023 test edit under v020; duplicate test name):** T-023
  edited `tests/test_log_limits_deploy.py` under v020; v021 assesses it
  packet-only. The duplicate function (`test_the_daily_run_rotates_then_vacuums_then_writes_the_status`)
  shadows a TASK-011 static test. Both are follow-ups before TASK-013; the
  timer is covered by this sitting's AC2 step 11 and TASK-013 AC2. Not
  re-decided here.
- **F-048 (plain hash):** no plain hash is used; the sender is NOT CAPTURED;
  the keyed key is on the copy; the F-038 cloud-sender owner answer holds.
- **F-049 (year rule):** the F-039 year rule is stated in the TASK-013 handover
  below (and in the guide); day 0 is 2026-12-08 and day 8 is about 2026-12-16,
  so the December/January case does not arise unless the window restarts after
  about 2026-12-23.
- **F-050 (evidence location):** this file is the evidence in the claude30
  logs; `main` did not move for it; it replaces the planned
  `docs/evidence/I001-TASK-012-evidence.md`.
- **F-051 (T-021 9(a)/9(c), Q-094 boundary):** 9(a) the before/after volume
  lists are the same three names, the before list relayed in the Lead
  correction (no screenshot); 9(c) no partial rewrite; the host files' entries
  for the four logs were rewritten as designed, and the other logs' rotation
  settings were not separately diffed (limit). The Q-094 boundary remains a
  packet item.

## What TASK-013 receives

- **Day 0 = 2026-12-08 (UTC).** Day 8 is 2026-12-16 (Africa/Nairobi) or later.
- **The copy at `ead8dee`.** Do not change it during the 8 days: no code, no
  `deploy/server/` or host-step change, no rebuild. Any redeployment, manual
  or automatic, must be recorded with its commit. A redeploy that changes
  `deploy/server/` or the host step, a rebuild (including an I-002 planner
  fix), or a one-command check that differs from AC2 restarts the 8 days from
  a new scripted run. I-002 TASK-010 may use the copy; record its work.
- **The key file** is on the copy at `/root/.nakuru-mark-hmac` (root-only,
  never printed). It stays until the day-8 match, then is deleted. It keys the
  sender prefix, but no sender prefix was captured on day 0.
- **The made-up markers to search for** (all in `sitting.md` step 18; these are
  made-up documentation-range values, safe to keep in the evidence folder; the
  sha256-12 value is a reference, not a search key):
  run id **`DAY0-04be8429a937a83c`**;
  DOC1 **`192.0.2.109`**; DOC2 **`198.51.100.192`**;
  DOC3 **`203.0.113.136`**; DOC4 **`2001:db8::6a6b:97f5`**.
  Run-id sha256-12: **`1783cce8e3ef`**.
- **The window to search:** start `1796750710` = 2026-12-08T17:25:10Z; last
  request 17:25:45Z; run end `1796750791` = 2026-12-08T17:26:31Z; cut-off
  `1796751391` = 2026-12-08T17:36:31Z. The run id and documentation addresses
  count anywhere; the sending address would count only at or before the
  cut-off, but **no sender prefix exists** (below).
- **No sender prefix:** the copy recorded NO sending address (NOT CAPTURED),
  so there is no keyed prefix to compare on day 8. The day-8 runner records that
  the day-0 sender marker was NOT CAPTURED; the key file cannot supply a prefix
  that was never derived. The run-id and documentation markers are the markers
  to search.
- **The expected day-8 results:** no run-id or documentation-address marker in
  any store (journal, `/var/log/syslog` and its copies, every other file); the
  oldest journal/text entry never over 6 days; the daily job ran every day with
  no unexplained alert; compressed copies included; the day-8 rule for the
  sending address (no captured prefix; record NOT CAPTURED).
- **The year rule (F-039) for syslog-style lines:** for a syslog-style line
  with no year, take the year from the file's modification time; if that would
  place the line after the file's modification time, use the previous year.
- **The syslog copy:** the run id is in the active `/var/log/syslog` (5
  occurrences) on day 0. By day 8 it must be rotated out under the 5-copy
  daily rotation; if it remains, that is a day-8/S3 finding.
- **The per-container read:** the day-0 `docker logs`/timestamp read gave 0 on
  all four while the journal total held 5. On day 8, the inventory must either
  read the journal per container by `CONTAINER_NAME` or treat the bounded
  journal total as authoritative (and record that the per-container split was
  not available); the exact cause of the day-0 failure was not confirmed.
- **The deployment list:** `3d70a84` (before), `5f8cca0` (first deploy),
  `ead8dee` (T-023 fix; final). The first sitting paused at 10d and resumed
  after T-023; the copy has been rebuilt twice (the two deploys), and the
  day-0 run is after the second.
- **The check on inspection day** must match AC2 (drivers, journal limit,
  timer, firewall off); any difference restarts the window.
- **The alert:** the day-8 tester should not expect a real email/SMS on the
  test copy; the database alert record is the evidence.
- **The T-023 follow-up:** T-023 findings 1, 2 and 8 were checked at R5/R6;
  finding 4 is partly confirmed (our own file's read considers the four names,
  `messages` absent; the full-config read only has no error/duplicate/insecure/
  unknown-group match, and the nightly timer rotation itself is first seen at
  day 8). F-046/F-047 (test file/duplicate name) are follow-ups before
  TASK-013.

## Unverified or limited

- The sending-address prefix is **not** in the evidence (NOT CAPTURED); the
  day-8 sender check has no keyed prefix to compare. AC4 is met with this note.
- The per-container inventory split failed (all 0 vs journal 5; the exact cause
  is not confirmed on the copy); the day-8 inventory must read the journal per
  container by `CONTAINER_NAME` or treat the bounded journal total as
  authoritative.
- The T-023 finding 4 (full-config consideration) is only partly confirmed:
  our file's read considers the four names (`messages` absent); the full
  `/etc/logrotate.conf` read has no error/duplicate/insecure/unknown-group
  match, and the nightly timer rotation itself is first seen at day 8.
- The step-8 clean-up's output is not recorded (F-045); the three old rotated
  copies (syslog.2.gz, kern.log.2.gz, ufw.log.2.gz) were already gone by R1.
- The first working forced rotation is R6, after the R4b just-after listing;
  it touches store (c) only. The other logs' rotation settings were not
  separately diffed (F-051/Q-094 limit).
- The snapshot made during the window was deleted; its contents were not
  inspected; no snapshot/backup remains.
- The planner warning and the empty planner database are I-002 matters; the
  planner switch is off; a planner fix/redeploy during the window is a rebuild
  and restarts the 8 days.
- The day-8 results are pending; no result is claimed here.
- No secret, key, token, real address, console login line or log content is
  recorded in this file; the copy's address is not repeated.

## Evidence pointers

- Relay record with every step, times, screenshots and redacted paste-backs:
  `.agent-pipeline/logs/T-022/sitting.md` (screenshots kept beside it).
- Guide and helper scripts: `.agent-pipeline/logs/T-022/tester-1/` (`guide.md`,
  `scripts/visits.sh`, `scripts/host_inventory.py`, `scripts/README.md`).
- Packet: `.discovery/I-001/baselines/handoff/v021/artifacts/07-execution-handoff.md`
  (TASK-012; Base-sha `ead8dee`).
- T-023: `.agent-pipeline/tasks/T-023.md`; real-server checks in
  `.agent-pipeline/logs/T-023/tester-2-run.md` section 4.
- Readiness-020: `.discovery/I-001/reviews/readiness-020.md` (F-044 to F-051).

Tester pass 4, 2026-12-08. This file records; the lead records the outcome and
ticks the criteria.
