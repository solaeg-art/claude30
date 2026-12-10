# I-002 TASK-016 (T-034) — sitting record

Relayed by the lead, 2026-12-10. komy ran the console boxes; screenshots are cropped to terminal output (the browser bar shows only the
DigitalOcean page path, no console login address).

## Part 1 — before-state

- K1: HEAD 8c5f96020960c0ad9e9f309ce403512e22b3e5a1; tree clean.
- K2: .env 7 names (NAKURU_DB_OWNER/WEB/WORKER_PASSWORD, NAKURU_LEDGER_APP/OWNER_PASSWORD, POSTGRES_PASSWORD, SITE_ADDRESS); app.env
  23 names (the same 23 as the T-031 day-0 sitting, incl. GUNICORN_CMD_ARGS and NAKURU_PLANNER_PUBLIC). Names only, no value shown.
- K3: app.env 25 lines; .env sha256 a3d5c3b5a7a0828f03d794174fd88b203e8df5a865ee1d4e8349f21e4f62ffe1 (as carried);
  app.env sha256 49d8a9a529a819d8b52fe0d1d06c431a91974b46e6a766fe17b674e3d9707606 (whole-file value, first recorded here).
- K4: no AI key name.
- K5: switch on: True; client LIVE: False; ai credential set: False; admins: 0.
- K6: db container cf9011434b0b… (the same container as since the TASK-010 second resume deploy).
- K7: deploy start 2026-12-10T16:01:29Z (1796918489).

## Part 2 — deploy

- K8: fast-forward 8c5f960..1756d3c, 40 files changed (3475+, 127-), incl. farmers 0006, planner 0006, answer_limits.csv, driftcheck.py,
  limitsgate.py, refusals.py, validator.py, refusal_wording.json. Log settings installed. WARN buildx (harmless); build finished; web
  Built. db Healthy/Running (not recreated). staticfiles.W004 only. Applying farmers.0006_notice_platform_wording... OK; Applying
  planner.0006_limits_check_and_counts... OK. No planner model-change warning. db Healthy, worker Started, web Started, caddy Running.
  Clean-up removed 0/0, vacuum 0B. 'Updated.' No error, Traceback, Permission denied or Stopped line. Screenshots S8a-c.
