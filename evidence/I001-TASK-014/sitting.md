# I-001 TASK-014 (T-031) — day-0 sitting relay record, 2026-12-10

- Step 1: 2026-12-10T10:39:48Z (1796899188); Time zone Etc/UTC (+0000).
- Step 2: HEAD 8c5f96020960c0ad9e9f309ce403512e22b3e5a1, branch main, clean; reflog newest 2026-12-10 07:33:37 +0000 pull fast-forward (8c5f960), previous b7fd1c8 (2026-12-09 15:53:15), 1edc74c, ead8dee, 5f8cca0; nothing after 07:34:32Z.
- Step 3a: worker and web created 2026-12-10 07:33:57, db 07:33:46 (healthy), caddy 2026-12-08 14:55:35; container lines 4 (no one-off).
- Step 3b (day-8 baseline, F-060): worker and web image nakuru-platform:local sha256:990c99d1f359 (created 07:33:57); db postgres:16 sha256:3950ad7c3148 (07:33:46); caddy caddy:2 sha256:4851e54a46b2 (2026-12-08T14:55:35). All at or before 07:34:32Z.
- Step 3c: images sha256:3950ad7c3148 created 2026-11-18T21:30:43Z; sha256:4851e54a46b2 2026-11-05T19:37:08Z; sha256:990c99d1f359 2026-12-10T07:33:42Z.
Screenshots D0-1-3a.png, D0-3b.png.
- Step 4: switch on: True.
- Step 5: .env 7 names each 1 (NAKURU_DB_OWNER/WEB/WORKER_PASSWORD, NAKURU_LEDGER_APP/OWNER_PASSWORD, POSTGRES_PASSWORD, SITE_ADDRESS), 8 lines; app.env 23 names each 1 (the 21 of 2026-12-08 plus GUNICORN_CMD_ARGS and NAKURU_PLANNER_PUBLIC), 25 lines; .env sha256 a3d5c3b5a7a0828f03d794174fd88b203e8df5a865ee1d4e8349f21e4f62ffe1; app.env first 22 lines 8ce4e836ae2c43b09bb9880bc5c8d54e064a4dad796d562f8d93eea669303d5e (both as carried); GUNICORN_CMD_ARGS 1; NAKURU_PLANNER_PUBLIC 1. No value shown.
- Step 6: check-logs: journal oldest 1 day 19 h; text logs oldest 4 days 10 h; daily run 0 days 3 h ago; journald for db, web, worker, caddy; firewall logging off; last runs 2026-12-10 04:00 finished (oldest 1 day 9 h, timer 00:30:02, no alert), 2026-12-09 04:00, 2026-12-08 17:55; containers Up (db healthy); MaxRetentionSec=5day, MaxFileSec=1day.
- Step 6b: journal oldest 2026-12-08T14:54:27Z; syslog 2026-12-10T00:00:10; syslog.1 2026-12-09T00:00:06; syslog.2.gz 2026-12-08T17:14:44; syslog.3.gz 2026-12-06T00:00:12; kern.log 2026-12-10T06:19:37; kern.log.1 2026-12-09T06:23:47; kern.log.2.gz 2026-12-06T00:00:24; ufw.log.1 2026-12-06T00:00:24. All 2026-12-04 or later.
- Step 7: enabled, active, success; last 2026-12-10 00:30:02 UTC (10 h ago), next 2026-12-11 00:30:00 UTC.
- Step 8 (alert baseline for day 8): count 1: 2026-12-08T17:22:27.430357+00:00 log_age (the day-0 test alert). AC1 PASS (lead); lead's check-drift I-001 clean (HEAD = Base-sha 8c5f960).
Screenshots D0-4-5.png, D0-5-6.png, D0-6b-8.png.
