# I-001 TASK-014 re-run (T-035) — sitting record

Relayed by the lead, 2026-12-11 (Nairobi). komy runs the console and browser boxes; the lead sends the scripted visits from the cloud
session. Guide: evidence/I001-TASK-014R/guide.md (program day0-inventory.py sha256 e11f4d0f5e81…, 544 lines).

## Before you start (lead)

- 2026-12-11T02:25Z: pex check-drift I-001 clean (HEAD matches Base-sha 1756d3c); GitHub main 1756d3c5e3c9eb47913f6513d4eab1c386cfd8ad.
- komy: "ok, ready".

## Part A — before-checks (AC1)

- Step 1: 2026-12-11T02:26:07Z (1796955967); Time zone Etc/UTC (UTC, +0000).
- Step 2: HEAD 1756d3c5e3c9eb47913f6513d4eab1c386cfd8ad; branch main; clean; newest reflog move 2026-12-10 16:01:41 +0000 (pull
  --ff-only, fast-forward to 1756d3c), previous 07:33:37 (8c5f960); nothing after 16:07:41Z.
- Step 3a: worker 2026-12-10 16:01:54 Up 10 h; web 16:01:54 Up 10 h; db 2026-12-10 07:33:46 Up 19 h (healthy); caddy 2026-12-08
  14:55:35 Up 2 days; container lines 4.
- Step 3b: worker id db11fba12bea, nakuru-platform:local sha256:dfa4fa5c1911, created 2026-12-10T16:01:54.676Z; web id 5b84371a9500,
  sha256:dfa4fa5c1911, created 16:01:54.543Z; db id cf9011434b0b, postgres:16 sha256:3950ad7c3148, created 2026-12-10T07:33:46.154Z;
  caddy id 9bbdfb8a3ded, caddy:2 sha256:4851e54a46b2, created 2026-12-08T14:55:35.949Z.
- Step 3c: sha256:3950ad7c3148 created 2026-11-18T21:30:43Z; sha256:4851e54a46b2 2026-11-05T19:37:08Z; sha256:dfa4fa5c1911 (new app
  image, baseline for day 8) 2026-12-10T16:01:46Z. Old app image 990c99d1f359 no longer in use. All as expected.
- Step 4: switch on: True.
- Step 5: .env 7 names each 1; app.env 23 names each 1 (as T-031 incl. GUNICORN_CMD_ARGS and NAKURU_PLANNER_PUBLIC); .env 8 lines,
  app.env 25 lines; .env sha256 a3d5c3b5a7a0…ffe1, app.env 49d8a9a529a8…7606 (identical to TASK-016); GUNICORN_CMD_ARGS 1;
  NAKURU_PLANNER_PUBLIC 1. No value shown.
- Step 6: journal oldest 2 days 11 h; text logs oldest 2 days 9 h; daily run last ran 0 days 1 h ago; log driver journald for db, web,
  worker, caddy; firewall logging off; daily job rows 12-11 04:00 (oldest 2 d 9 h, timer 2026-12-11T00:30:09Z, no alert), 12-10,
  12-09, 12-08 all finished, no alert; 4 containers Up (db healthy); MaxRetentionSec=5day, MaxFileSec=1day.
- Step 6b: journal oldest 2026-12-08T14:54:27Z; syslog 2026-12-11T00:00:11; syslog.1 2026-12-10T00:00:10; syslog.2.gz
  2026-12-09T00:00:06; syslog.3.gz 2026-12-08T17:14:44; kern.log no dated line; kern.log.1 2026-12-10T06:19:37; kern.log.2.gz
  2026-12-09T06:23:47. All 6 days or less (≥ 2026-12-05). No ufw.log or messages file listed.
- Step 7: enabled, active, success; last 2026-12-11 00:30:09 UTC (1h59m ago), next 2026-12-12 00:30:00 UTC.
- Step 8 (day-8 alert baseline): count 1: 2026-12-08T17:22:27.430357+00:00 | log_age. No heartbeat alert.
- AC1 before-checks: all pass (lead).

## Part B — scripted visits (sent by the lead from the cloud session's machine, never from komy's tablet)

- Gate open: server clock 1796955967 (02:26:07Z) ≥ 1796936400. Marker set as in the guide (run id DAY0-4d7a91c3e6b28f05, DOC1-4).
- Run start 2026-12-11T02:31:09Z (1796956269). Statuses: / 200; /learn/sw/ 200; /learn/en/ 200; /signin/ 200; /test-phones/ 200;
  /planner/en/ 200; /planner/sw/ 200; /x/DOC1-run 404; /x/DOC2-run 404; /x/DOC3-run 404; /x/[run]/ 404. tls_probe_exit 0 (the
  plain-HTTP request to 443 went through the cloud session's outbound proxy; recorded as a fact); port_21/25/8080 exit 7 (blocked).
  Run end (lead's clock) 2026-12-11T02:31:16Z (1796956276). One extra GET of /test-phones/ with the run id at ~02:31:17Z confirmed the
  password form is present (1 password field, no password typed). Nothing submitted; no plan opened.
- komy's end box (server clock): run end 2026-12-11T02:32:07Z (1796956327); cut-off 2026-12-11T02:42:07Z (1796956927); "cut-off is on
  2026-12-11 (Nairobi)". Day 0 = 2026-12-11. Nothing sent by the lead after 02:31:17Z.

## Part C — key swap and inventory (AC2)

- Step 10 (after the cut-off 02:42:07Z): "old key gone"; new key /root/.nakuru-mark-hmac | 64 bytes | mode 600 | owner root | changed
  2026-12-11 02:47:08.326862565 +0000. Key never printed.
- Step 12: program pasted; 12b sha256 e11f4d0f5e81ee0e6a8fb72273b4a6ee60394265aecd7d07ae3da33c9a6dfcfd, 544 lines (match).
- Step 12c output (now 2026-12-11T02:49:47Z): key file present (mode 600, 64 bytes; never printed); run end @1796956327
  (02:32:07Z); cut-off @1796956927 (02:42:07Z); deploy end @1796888072 (07:34:32Z); day 0 (Africa/Nairobi date of the cut-off)
  2026-12-11; time zone Etc/UTC; markers run-id 912c34c97547, docs 6e851d36c122, ccdc78c0e45f, 25f6746fa9d1, c0922a9f6092.
  (a) journal: entries 465849; run id occurrences 4; documentation-address occurrences 0; [REDACTED] lines with run id 3 (≥ 3: the
  planner filter's redaction observed); journal total (AUTHORITATIVE) run id 4, docs 0; oldest entry 2026-12-08T14:54:27Z (2 d 11 h).
  Kernel lines 889, run id 0, docs 0. Firewall lines in the journal 0.
  Per container: worker run id 0 | docs 0 | red 0; web run id 4 | docs 0 | [REDACTED]+run id 3; db 0/0/0; caddy 0/0/0 (cross-check:
  journal total 4 authoritative).
  (b) worker, web, db, caddy all running on journald; json-file/local log files with content 0.
  (c) kern.log none, size 0, 0/0; kern.log.1 oldest 2026-12-10T06:19:37Z, 0/0; kern.log.2.gz 2026-12-09T06:23:47Z, 0/0; syslog
  2026-12-11T00:00:11Z, size 66491, run id 4, docs 0; syslog.1 2026-12-10T00:00:10Z, 0/0; syslog.2.gz 2026-12-09T00:00:06Z, 0/0;
  syslog.3.gz 2026-12-08T17:14:44Z, 0/0. All under 6 days.
  Other /var/log files: 0 of 48 hold a run-id or documentation-address marker.
  db container journal (07:34:32Z to cut-off): lines 458 | LOG 458 | FATAL 0 | PANIC 0 | ERROR 0 | WARNING 0 | STATEMENT 0 | DETAIL 0;
  db window first entry 2026-12-10T07:38:47Z, last 2026-12-11T02:39:18Z; other 0; lines holding a day-0 marker 0.
  Known pre-fix line: /var/log/syslog.2.gz | date 2026-12-09T10:23:37 | tag 0cfb38edafb5[3801] | length 162 (known earlier content).
  Result: sending-address not applicable: not captured; lines holding only the sending address: not applicable; journal totals run id
  4, docs 0; done. 12d: program removed.
- No STOP line. AC2 and AC3 expectations met (lead).

## Part E — snapshots and backups (AC4)

- komy (DigitalOcean web page, test Droplet): "Backups Off, no snapshots". No snapshot in the run-to-cut-off window, none older than 7 days.

## Result

- Day 0 = 2026-12-11 (Nairobi date of the cut-off 2026-12-11T02:42:07Z). Earliest day 8 (TASK-013, T-025) = 2026-12-19 (Nairobi).
- Visits sent by the lead from the cloud session's machine, not komy's tablet. Sending address: not applicable: not captured.
- New key file present, root-only, made 02:47:08Z, kept until TASK-013 ends. Planner stays on. The copy must not change during the 8 days.
- Day-8 baselines: commit 1756d3c; app image sha256:dfa4fa5c1911 (created 2026-12-10T16:01:46Z); containers worker db11fba12bea,
  web 5b84371a9500 (16:01:54Z), db cf9011434b0b (07:33:46Z), caddy 9bbdfb8a3ded (2026-12-08T14:55:35Z); alert baseline 1 (log_age
  2026-12-08T17:22:27Z); run id DAY0-4d7a91c3e6b28f05 and DOC1-4 as in the guide.
