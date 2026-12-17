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
- K11 (komy's box 9): deploy end 2026-12-10T16:07:41Z (1796918861) — the time read after komy's paste; handed to I-001 as the deploy
  end. (Update itself printed 'Updated.' a little earlier; web/worker created ~16:01-16:02.)
- K9 (box 10): HEAD 1756d3c5e3c9eb47913f6513d4eab1c386cfd8ad.
- K10 (box 11): caddy Up 2 days; db Up 9 hours (healthy), not recreated; web and worker created 6 minutes ago, Up.
- K12 (box 12): planner database: Applying farmers.0006_notice_platform_wording... OK; Applying planner.0006_limits_check_and_counts...
  OK (recorded only); staticfiles.W004 only.
- K13 (box 13): nakuru_planner tables: django_migrations, planner_plan (2 rows); owner nakuru_owner.
- K14 (box 14): db container cf9011434b0b… same as K6.

## Part 3 — first drift-check pass

- Lead, 16:09:04Z, from the cloud session: GET /planner/en/ 200 with one hidden form_token (the form, not the busy message, so a pass
  record exists); budget option values k200k_to_500k and over_500k only, no under_200k.
- K15 (komy): "Limits list check: pass; checked 2026-12-10 19:02 EAT; age 0 h 7 min; release unknown; fingerprint cd6f068ec536."
  Pass at 16:02 UTC, within 6 minutes of the worker start (~16:01-16:02Z). (A first try with a typo, "exec -T docker web", only
  printed 'service "docker" is not running'; nothing ran.)

## Part 4 — AC2 (lead, cloud session)

- L2: program sha256 e18fea476ff9… (matches), run with python3 -I from the scratchpad copy of evidence/I002-TASK-016/i002_t016_lead.py.
- L3 output (exit 0): form en 200; budget values en k200k_to_500k,over_500k; labels "KES 200,000 to 500,000 | Over KES 500,000";
  length/width step any; form sw 200; values sw k200k_to_500k,over_500k; labels "KES 200,000 hadi 500,000 | Zaidi ya KES 500,000";
  length/width step any; front 200, "For helpers, suppliers, pickup agrovets and the platform team." True, "Contact the platform" True,
  "Contact komy" False; signin 200, For helpers True, Contact komy False. AC2 PASS. (Lines print per language, form status first.)

## Part 5 — before the scripted run (komy)

- K18: plan count 23.
- K19: 23 rows; 22 from 2026-12-09 (16:04:03 .. 23:19:44 UTC, as carried) plus one new row 2026-12-10 16:05:33.713052 UTC, prefix
  3a56d9b6278b — made after the first pass (16:02Z) and before the run: a visitor's plan (or komy's own), recorded separately, not
  touched, not part of the run.
- B2 (komy's planner page, 19:13 EAT approx): status line "pass; checked 2026-12-10 19:02 EAT; age 0 h 11 min; release unknown;
  fingerprint cd6f068ec536". Day 2026-12-10: asked for 7, withheld 0, not made 0, turned away (four running) 1, refused as not fitting
  11, turned away (limits list check failed) 0, validator and engine disagree 0. Month 2026-12: 24 / 0 / 0 / 5 / 18 / 0 / 0.

## Part 6 — AC3/AC4 scripted submits (lead, cloud session)

- L4 output (exit 0): window start 2026-12-10T16:14:40Z (1796919280); f1/f9/f14/f18 en+sw 200 PASS lines=2; f17 en+sw 200 PASS lines=3;
  marker prefixes ebfd6f98f3ca, 68fad9ee1e78, 2f0ecf196741, 344ab5da931d, 6e32ebfe670d, a4172803611e, 741419515a44, 98b90ed79b65,
  6622e19bc3fc, 2bcc9b6cc8c6 (all as the guide's table); valid-en f0a7a46cb8b1: 200 PASS plan shown=True; window end
  2026-12-10T16:14:45Z (1796919285); summary refusals=10 passed=all valid=1. Every refusal page: exact heading + lines, no plan link,
  no echoed marker.

## Part 7 — after the scripted run (komy)

- K20: plan count 24 (23 + the run's one plan; no other new plan).
- K21: 24 rows = K19's 23 + 2026-12-10 16:14:45.887367 UTC, prefix f0a7a46cb8b1 (inside the run window 16:14:40-16:14:45Z).
  No refusal created a plan.
- B3 (planner page, status "pass; checked 19:02 EAT; age 0 h 15 min; release unknown; fingerprint cd6f068ec536"): day 2026-12-10
  asked for 8 (+1), withheld 0, not made 0, turned away four running 1 (+0), refused as not fitting 21 (+10), limits list check
  failed 0 (+0), disagree 0 (+0). Month 2026-12: 25 / 0 / 0 / 5 / 28 / 0 / 0. Exactly the expected differences; no visitor activity
  in the run window.
- K22: not in the screenshots; asked again (since deploy start 1796918489).
- K22 (from deploy start 1796918489): alerts since deploy start: 0; kinds: [].

## Part 8 — AC5 log search

- K23/K24: program pasted (heredoc echo shows a garbled tail line, normal for this console); sha256 12c50a3039412397bc44ad2e47764da1ac2f1e220866307020dcec76fd0327a0, 144 lines (matches).
- K25 (window @1796918489 2026-12-10T16:01:29Z .. @1796919285 16:14:45Z): db new-window ERROR 0, WARNING 0, STATEMENT 0, DETAIL 0;
  journal (all) 0 matches; journal worker/web/db/caddy 0 matches each. Text logs: before-window lines 237, inside-window lines 0,
  undated lines 119 → RESULT: STOP (by the guide's rule: any undated match).
  Term fingerprints (lead computed): 2.6001 409d37fa0d24; 443.57 a9eeee09bb47; 4471 067ea1716caf; 2.4001 a0dfc134767e;
  444.53 73cfb2310fba; under_200k e7f207f0a6fd. Every visible line is 067ea1716caf (4471) or a0dfc134767e (2.4001): digit strings
  that occur by chance in older auth/syslog/ufw lines (dated 2026-11-29 .. 2026-12-10T09:50Z, all before the deploy) and in sysstat
  binary day files sar05, sar06, sar09 (undated by the program; the file names are days 5, 6, 9 — before today; no sar10 line seen).
  komy missed the middle of the output (too long), so the remaining undated lines are not seen. The tester had flagged 4471 as a
  non-distinctive marker. The made-up markers 2.6001, 443.57, 444.53 and under_200k were not seen anywhere.
- K26: rm done (a second "rm" was typed at the prompt but not entered).
- Lead: S9 by the guide's letter; follow-up = read-only per-file count with file modification times (no content), to show whether any
  file with a match was written after the deploy start.
- Follow-up (komy, read-only, run twice, same counts; first paste lost to the ^[[200~ console artefact, nothing ran): files under
  /var/log (journal excluded) with any term, count + last-written time (UTC), no content:
  auth.log.2.gz 7 (11-28T23:59Z); syslog.3.gz 14 (12-08T17:14Z); ufw.log.1 8 (12-08T14:54Z); syslog.1 123 (12-10T00:00:10Z);
  sysstat/sar09 1 (12-10T00:07Z); sysstat/sar05 1 (12-06T00:07Z); sysstat/sar06 4 (12-07T00:07Z); dmesg.1.gz 51 (12-01T06:52Z);
  syslog.2.gz 22 (12-09T00:00Z); dmesg.0 62 (12-03T06:32Z); auth.log.1 15 (12-05T23:59Z); kern.log.2.gz 10 (12-08T16:40Z);
  syslog 30 (12-10T18:54Z then 18:56Z); auth.log 8 (12-10T18:53Z then 18:55Z).
  Reading: the 119 undated lines = sar05 1 + sar06 4 + sar09 1 + dmesg.1.gz 51 + dmesg.0 62 (= 119 exactly); every one of those files
  was last written before the deploy start (16:01:29Z), so none of their lines can come from the run. The only files written after
  the deploy start are syslog and auth.log, whose lines are timestamped; the program put all their matches before the window
  (inside-window 0), and their counts did not change between the two follow-up runs. Conclusion: no made-up value from the run is in
  any log; the STOP came from chance matches of the non-distinctive markers 4471 and 2.4001 in older system records. To be shown
  to komy for acceptance at the close.
- K27 (box 28): default user= nakuru_web log_min_messages= log log_min_error_statement= panic log_error_verbosity= terse; planner the same.

## Part 9 — AC6 end state

- K30 (box 29): HEAD 1756d3c5e3c9eb47913f6513d4eab1c386cfd8ad.
- K32 (box 30): the same 7 .env + 23 app.env names as K2.
- K33 (box 31): app.env 25 lines; .env a3d5c3b5a7a0…ffe1; app.env 49d8a9a529a8…7606 — identical to K3.
- K34 (box 32): no AI key name.
- K35 (box 33): switch on: True; client LIVE: False; ai credential set: False; admins: 0.
- K31 (box 34): end of checks 2026-12-10T19:19:54Z (1796930394).
- Lead: form 200 at the end (cloud session); GitHub main still 1756d3c5e3c9eb47913f6513d4eab1c386cfd8ad (git ls-remote; the pex
  check-drift call was refused by the tool guard in this session, so the same fact was read directly).
- Planner stays on with no end date. Deploy end for I-001's new day 0: 2026-12-10T16:07:41Z (1796918861).
