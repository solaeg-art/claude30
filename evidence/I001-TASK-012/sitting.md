# T-022 guided sitting — lead's relay record (2026-12-08)

Relayed by the lead from komy's pasted screenshots. No password, key, token or sending address is recorded here.
(The console's login banner showed a "last login from" address: not recorded.)

| Step | Time (server, UTC) | Result |
| --- | --- | --- |
| 1 | 14:27 | Address `https://139-59-189-18.sslip.io` confirmed. HEAD `3d70a84c1dfb80278ca5a67ac576834a3b9ff460` (= merge of PR 11, I-001 SLICE-001 done plus T-011 sign-in race; ancestor of main, 37 commits behind 5f8cca0). Branch: blank (detached HEAD). `git status --porcelain`: clean. Rollback version = 3d70a84. The copy moved off caa931d after 2026-12-05 (Q-091). |
| 2 | 14:3x | Q-093 answered by the server: **updated by hand**. Timers and services: only standard Ubuntu/DigitalOcean ones (apt-daily, unattended-upgrades = OS security updates; droplet-agent-update and cron.daily/do-agent = DigitalOcean's own agent updater, matched by the grep, not our code). No nakuru timer, service or cron file; root crontab 0 lines; no pull/update process running (0). Containers: nakuru-test-web-1 and worker-1 up 2 days, caddy-1 and db-1 up 2 weeks (db healthy), all restart policy unless-stopped. FETCH_HEAD 2026-12-06 11:21:43 UTC (a manual fetch, matching web/worker restarted 2 days ago). No pause needed: step 4g is skipped. |
| 3 | 14:40 | Entry names only. .env (7): NAKURU_DB_OWNER_PASSWORD, NAKURU_DB_WEB_PASSWORD, NAKURU_DB_WORKER_PASSWORD, NAKURU_LEDGER_APP_PASSWORD, NAKURU_LEDGER_OWNER_PASSWORD, POSTGRES_PASSWORD, SITE_ADDRESS. app.env (21): DJANGO_SETTINGS_MODULE, NAKURU_ALLOWED_HOSTS, NAKURU_DB_HOST, NAKURU_DB_NAME, NAKURU_DB_OWNER_PASSWORD, NAKURU_DB_OWNER_USER, NAKURU_DB_PORT, NAKURU_DB_WEB_PASSWORD, NAKURU_DB_WEB_USER, NAKURU_DB_WORKER_PASSWORD, NAKURU_DB_WORKER_USER, NAKURU_ENV_FILE, NAKURU_LEDGER_APP_PASSWORD, NAKURU_LEDGER_APP_USER, NAKURU_LEDGER_OWNER_PASSWORD, NAKURU_LEDGER_OWNER_USER, NAKURU_PHONE_LOOKUP_KEY, NAKURU_SECRET_KEY, NAKURU_SMS_WEBHOOK_TOKEN, NAKURU_TEST_PHONES_PASSWORD, NAKURU_UPTIME_TOKEN. sha256 .env a3d5c3b5a7a0828f03d794174fd88b203e8df5a865ee1d4e8349f21e4f62ffe1; app.env 8ce4e836ae2c43b09bb9880bc5c8d54e064a4dad796d562f8d93eea669303d5e (same as T-013's before/after value). No NAKURU_PLANNER_PUBLIC entry, so the planner switch is off. No NAKURU_DB_PLANNER_* entry: the planner database would default to nakuru_planner. Note: update.sh migrates only the default database; main's hourly planner job needs the planner database (see step 4e / step 6). |
| 4 | 14:41-14:45 | Before-state (screenshots 16-21.png kept beside this file). 4a: other /var/log files listed (dpkg, auth.log and rotated copies, wtmp, btmp, sysstat, apt, unattended-upgrades, cloud-init, dmesg, droplet-agent.update.log, lastlog, landscape, apport, alternatives). 4b: syslog (mtime 12-08 14:43, 3.5 MB), syslog.1 (12-06 00:00, 9.4 MB), syslog.2.gz (11-29, 1.1 MB, first stamp Oct 23 13:21:10), kern.log, kern.log.1, kern.log.2.gz (11-28, first stamp Oct 23), ufw.log, ufw.log.1, ufw.log.2.gz (11-28); the active files' first-stamp is blank (their lines use the ISO date format the short pattern does not match). 4c: journal oldest entry 2026-11-21T15:32:20Z; /run/log/journal and /var/log/journal; 97.7M. 4d: volume list failed (paste artefact "^[[200~": docker volume ls not run; rerun asked); containers web, worker running up 2 days; caddy, db running up 2 weeks (db healthy). 4e: databases nakuru, nakuru_ledger, nakuru_ledger_copy — no nakuru_planner (Q5: planner database absent). 4f: /etc/logrotate.d/rsyslog and /etc/logrotate.d/ufw. 4g skipped (no self-update). |

## Resume R1 (before listings, ahead of the redeploy) — 2026-12-08 about 16:37 UTC
Screenshots R1-29..32.png.
- 1a other /var/log files listed (dpkg, auth.log(+.1, .2.gz), wtmp, btmp(+.1), sysstat sa/sar, droplet-agent.update.log, apt, unattended-upgrades, cloud-init, dmesg(.0, .1.gz), landscape, lastlog, alternatives).
- 1b only syslog (8383485 B, mtime 16:36), kern.log (3154754, 14:57), ufw.log (3135037, 14:54); no rotated copies (removed by step 8's clean-up under 5f8cca0, F-045); no messages. first-stamp blank for all three: the "Mon dd hh:mm:ss" pattern does not match (likely ISO timestamps); first line date asked separately.
- 1c journal oldest 2026-12-04T19:41:53Z; /run/log/journal and /var/log/journal; 64.0M.
- 1d /var/log drwxrwxr-x root syslog; kern.log, syslog, ufw.log -rw-r----- syslog adm; messages absent.
- 1e first lines (ISO stamps): syslog 2026-12-06T00:00:12, kern.log 2026-12-06T00:00:24, ufw.log 2026-12-06T00:00:24 (about 2.7 days old; within 6). Screenshot R1e-33.png.

## Resume R2 (redeploy to ead8dee with SKIP_HOST=1)
Screenshot R2-34.png. Build ok; db healthy; "No migrations to apply"; worker and web Started, caddy Running; "Updated."; no error or Traceback. Warnings: staticfiles.W004 (/app/static missing, pre-existing) and "Your models in app(s): 'planner' have changes that are not yet reflected in a migration". Lead check at ead8dee: makemigrations --check --dry-run would create apps/planner/migrations/0005 (Delete model Plan, Alter field id on arrangement): an I-002 code defect on main (planner switch is off; no effect on this sitting); routed to I-002 before TASK-010.

## Resume R3 (step 9 at ead8dee)
Screenshot R3-35.png. HEAD ead8dee2399bec3b2f54e8ddb97a2b842336e3f1; caddy Up 2 h, db Up 2 h (healthy), web and worker Up 20 min. komy: no Farm planner link.

## Resume R4a (host step, first run with the fix)
Screenshot R4a-36.png. Log settings installed; services already on journald (db Healthy, others Running, none recreated); removed 0 rotated copies, 0 exited containers; vacuum freed 0B in /run/log/journal and /var/log/journal; "Clean-up done."; no Rewrote, Rotated or Stopped line; no error.

## Resume R4b (just-after listing, AC3)
Screenshots R4b-37..41.png. 1a: same file set as R1; none smaller (grew: droplet-agent.update.log 176279->176710, sysstat/sa08 269132->277172, btmp 2592768->2594304, auth.log 1421852->1425284); no file missing, none new, none replaced by a rotated copy. 1b: syslog 9942589 (grew), kern.log 3160734 (grew), ufw.log 3135037 (same); no rotated copies. 1c: journal oldest 2026-12-04T19:41:53Z (about 3.9 days), 70.3M. 1d: /var/log root:syslog drwxrwxr-x; three logs syslog:adm -rw-r----- (unchanged). 1e: first lines 2026-12-06T00:00 (about 2.7 days). AC3 R4 good result.

## Resume R5 (step 10d with the fix)
Screenshot R5-42.png. 5a only /etc/logrotate.d/nakuru-logs names the four logs. 5b line 10 "su root syslog". 5c considering log syslog, kern.log, ufw.log, messages; only "log /var/log/messages does not exist -- skipping"; no insecure, error, unknown group or duplicate (whole output grep, T-023 review findings 2 and 10). 5d full logrotate.conf: 0 matches for error|duplicate|insecure|unknown group. The T-022 10d defect is fixed on the real host.

## Resume R6 (forced rotation, T-023 findings 1, 4, 8)
Screenshot R6-43.png. logrotate --force /etc/logrotate.d/nakuru-logs: exit=0, no error. apply-host.sh cleanup: removed 0 copies, 0 containers, vacuum 0B, Clean-up done, exit=0. After: syslog.1 10230445 (Dec 8 17:14), kern.log.1 3160734, ufw.log.1 3135037 (copies keep syslog adm -rw-r-----); fresh /var/log/syslog 17791 bytes syslog adm -rw-r----- (rsyslog recreated it, same owner and mode as before); fresh kern.log and ufw.log not yet present (rsyslog creates them on the next kernel or firewall line). Finding 1: ownership unchanged. Finding 8: forced rotation exits 0. Finding 2: su root syslog accepted on the real host.

## Steps 11-13
Screenshots S11-13-44..46.png. 11: enabled, active, success; NEXT Wed 2026-12-09 00:30 UTC, LAST -. 12: Journal 3 d 21 h; Text logs 2 d 17 h; Daily run 0 d 0 h; journald for db, web, worker, caddy; Firewall logging off; last runs: 2026-12-08 17:55 (Nairobi time) finished, oldest 3 d 19 h, timer ran 2026-12-08T14:55:47Z, no alert (one shell banner line "67 objects imported automatically", harmless); four containers Up, db healthy. 13: MaxRetentionSec=5day, MaxFileSec=1day (own file and effective config); worker status oldest_entry_age_seconds=336882 (3.9 days), run_at=2026-12-08T17:16:35Z.

## Steps 14-16
Screenshots S14-16-47..49.png. 14: signin/ learn/sw/ learn/en/ test-phones/ all 200; password field count 1 (no password typed). 15 (at 2026-12-08 17:19:50 UTC): syslog starts 2026-12-08T17:14:44, syslog.1 2026-12-06T00:00:12, kern.log.1 and ufw.log.1 2026-12-06T00:00:24 (2.7 days); journal oldest 2026-12-04T19:41:53Z (3.9 days); worker, web, caddy, db running journald; json logs 0; local-logs 0. 16: nakuru-test_caddyconfig, caddydata, dbdata (same as step 4d).

## Step 17 (AC5 alert)
Screenshots S17-50..53.png. 17a count 0. 17b status moved aside; run_now -> oldest missing, timer missing, alerted True. 17c count 1; 2026-12-08T17:22:27Z "Log age check: the status file is missing or unreadable. See the log-limits steps in docs/runbooks/hosted-staging.md." (no address). 17d status put back; run_now -> oldest 336882, timer_run_at 2026-12-08T17:16:35Z, alerted False; count 1 (unchanged).

## Step 18 prep (lead)
Markers (made-up): run id DAY0-04be8429a937a83c; DOC1 192.0.2.109; DOC2 198.51.100.192; DOC3 203.0.113.136; DOC4 2001:db8::6a6b:97f5. Lead connectivity check from the cloud session before the run start: one GET /learn/en/ -> 200 (no marker; before the window).

## Step 18
Screenshot S18-54.png. 2026-12-08T17:25:10Z; run start 1796750710; time zone Etc/UTC (+0000).

## Step 19 (lead sends visits)
started_utc 2026-12-08T17:25:38Z
run_id_sha256_12 1783cce8e3ef
requests:
home (with marker query)                       200
learn-sw (with marker query)                   200
learn-en                                       200
signin                                         200
test-phones (no password)                      200
health                                         200
root 404 carrying DOC1 (Django record)         404
signin 404 carrying DOC2 (Django record)       404
terms 404 carrying DOC3 (Django record)        404
root 404 run id only (Django record)           404
learn missing page (404, no Django record)     404
tls_probe: plain HTTP to port 443 (the front door logs a handshake error with the sender's address)
tls_probe_exit 0
blocked_ports:
port_21_exit 7
port_25_exit 7
port_8080_exit 7
finished_utc 2026-12-08T17:25:45Z
DONE
lead: sent at 17:25:45Z (last request)

## Step 20
Screenshot S20-55.png. Run end 2026-12-08T17:26:31Z = 1796750791; cut-off 1796751391 = 2026-12-08T17:36:31Z.

## Step 21 (AC6)
Screenshot S21-56.png (komy, about 17:37 UTC). Backups: Off (page offers "Setup Automated Backups"). Snapshots: one, ubuntu-s-1vcpu-1gb-lon1-1796751340566, 6.93 GB, LON1, created "1 minute ago" (name suffix = 2026-12-08T17:35:40Z, inside the run-end-to-cut-off window, so it holds the day-0 state of every on-disk store). Not in the step-4 before-state; lead asked komy.
- komy (owner decision "Delete it now (Recommended)"): snapshot deleted, list empty. AC6 result: Backups Off, Snapshots none.

## Step 22 (AC4 day-0 inventory)
Screenshot S22-57.png. Window @1796750710 (17:25:10Z) .. @1796751391 (17:36:31Z); run id sha256-12 1783cce8e3ef; key file created (never printed).
- sender-address: NOT CAPTURED (no address in caddy output for the window); sender mode none. Recorded per guide (not a stop); AC4 notes the copy recorded no sending address.
- (a) journal: 2128 entries; run id 5; documentation-address 0; [REDACTED] lines with run id 3; sender 0. Planner filter works: doc IPv4s replaced before the journal.
- per container (docker logs, timestamped, windowed): all four 0 for every count, below the web lower bounds (run id >=4) while the journal total is 5: per-container read likely failed (docker logs with the journald driver or the window filter); journal total is authoritative (guide rule). Lead told.
- kernel lines 0; firewall lines 0; /var/log/journal and /run/log/journal present; journal 87.8M.
- (b) four containers running journald; json-file/local files 0.
- (c) text logs: kern.log.1, syslog.1, ufw.log.1 run id 0 docs 0 sender 0; /var/log/syslog (first stamp 2026-12-08T17:14:44, 1292971 B): run id 5, docs 0, sender 0. Deviation from the guide's expected 0: rsyslog copies journal entries (container output via journald) into /var/log/syslog. syslog is a listed address-bearing store (CON-006 store list) under the daily 5-copy rotation, so not S4; day 8 expects these lines gone (rotated out by day 6). Recorded for the evidence and TASK-013.
- other /var/log files: 0 of 48 hold a marker.
Day 0 = 2026-12-08 (UTC); run end 17:26:31Z; cut-off 17:36:31Z; time zone Etc/UTC.

## Step 23 (after-state)
Screenshot S23-58.png. HEAD ead8dee2399bec3b2f54e8ddb97a2b842336e3f1; names identical to step 3 (.env 7, app.env 21); sha256 .env a3d5c3b5...ffe1, app.env 8ce4e836...3d5e, both identical to step 3. Sitting done 2026-12-08 about 18:07 UTC.

## Lead correction (2026-12-08, after the sitting)
Step 4d rerun: komy re-ran the volume list before step 5 (before any change) and pasted it with the step-5 message ("Banner says made-up data only; no Farm planner link"); the names were nakuru-test_caddyconfig, nakuru-test_caddydata, nakuru-test_dbdata. That paste was relayed in the conversation but not added to this file at the time; recorded here from the lead conversation. No screenshot of it was kept.
