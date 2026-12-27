# TASK-032 sitting record (T-083)

komy at the DigitalOcean console and tablet; the lead in the cloud session checks
each paste-back. Guide: `guide.md` (sha256: 3514790286b6d001cc821b720a60c7f358823ac9997018e42db1806a3f1ae10a). Made-up data only. No password,
key, token value, env value, link or address is recorded here.

## Part 1: before (AC1)

- L1 drift (date, main, merges since 139123d): 2026-12-26, main 973f784, only PR 69 since 139123d (details in the K1 line).
- L2 lead reachability: CHECK PASS (details in the K1 line).
- Big-flock question (T-084 question 1): answered 2026-12-25, "Yes, move it" (see T-084 Decisions log).
- K1 commit and tree: `4aedfda162c7060d8fceaf153cb6adaf61380595`, clean (komy, 2026-12-26). S11 met. L1 (lead, 2026-12-26): main 973f784; since 139123d only PR 69 (29aa20b, merge 973f784); S7 met. L2: lead program sha256 2be43471…c9ae, 226 lines (matches); `form en 200 PASS`, `form sw 200 PASS`, `CHECK PASS`.
- K2 setting names (.env / app.env, names only): `.env` (7): NAKURU_DB_OWNER_PASSWORD, NAKURU_DB_WEB_PASSWORD, NAKURU_DB_WORKER_PASSWORD, NAKURU_LEDGER_APP_PASSWORD, NAKURU_LEDGER_OWNER_PASSWORD, POSTGRES_PASSWORD, SITE_ADDRESS. `app.env` (23): DJANGO_SETTINGS_MODULE, GUNICORN_CMD_ARGS, NAKURU_ALLOWED_HOSTS, NAKURU_DB_HOST, NAKURU_DB_NAME, NAKURU_DB_OWNER_PASSWORD, NAKURU_DB_OWNER_USER, NAKURU_DB_PORT, NAKURU_DB_WEB_PASSWORD, NAKURU_DB_WEB_USER, NAKURU_DB_WORKER_PASSWORD, NAKURU_DB_WORKER_USER, NAKURU_ENV_FILE, NAKURU_LEDGER_APP_PASSWORD, NAKURU_LEDGER_APP_USER, NAKURU_LEDGER_OWNER_PASSWORD, NAKURU_LEDGER_OWNER_USER, NAKURU_PHONE_LOOKUP_KEY, NAKURU_PLANNER_PUBLIC, NAKURU_SECRET_KEY, NAKURU_SMS_WEBHOOK_TOKEN, NAKURU_TEST_PHONES_PASSWORD, NAKURU_UPTIME_TOKEN. Same 7 + 23 as TASK-024; no AI or picture name.
- K3 app.env line count; sha256 .env; sha256 app.env: 25; `a3d5c3b5a7a0828f03d794174fd88b203e8df5a865ee1d4e8349f21e4f62ffe1`; `49d8a9a529a819d8b52fe0d1d06c431a91974b46e6a766fe17b674e3d9707606` (same as TASK-024 K3; komy ran the box twice, read-only, identical output).
- K4 key names: `no AI or picture key name`.
- K5 switch / AI client / key / admins: `switch on: True`, `AI client LIVE: False`, `AI key set: False`, `admins: 0`.
- K6 thread setting count: `1` (komy ran the box twice, read-only; 1 both times).
- K7 front door extra setting (empty / holds a value; holds the word log): `CADDY_GLOBAL: empty` (O-51 met).
- K8 image ids before: caddy caddy:2 `4851e54a46b2` (4 weeks); db postgres:16 `3950ad7c3148` (4 weeks); web nakuru-platform:local `fb5755aef385` (13 days); worker nakuru-platform:local `fb5755aef385` (13 days).
- K9 sitting start (UTC, epoch): 2026-12-26T06:57:57Z, 1798268277.
- K10 plan count before: 13.
- B1 komy page before (date; six numbers): 2026-12-26 (EAT): no row for today, so 0 0 0 0 0 0. Month 2026-12: 42 asked, 0 withheld, 0 not made, 5 turned away, 39 refused as not fitting, 0 table errors. Latest day row 2026-12-16.
- B2 pre-deploy plan made: F1 made at 4aedfda; shown: 'Your preliminary plan (draft)', 'Your land holds the houses and the other places for the 100 birds you asked for.', setup KES 153,200 / 147,300 / 141,400, running 19,900 / 19,900 / 19,800, profit 6,400 / 8,900 / 10,800. **No Confirm button** (komy): guide error, 4aedfda has none (`apps/planner/views.py:492` at 4aedfda: 'no drawing, no picture and no Confirm'); lead ruled not a stop, recorded for the tester. komy's screenshot showed the private link line with the copy's address; not recorded here; komy asked to delete it and crop above that line. Tab P kept (komy). (Correction after the tester: this B2 plan was not deleted; B17 deleted the F1 plan made at B6, as the guide says.)
- K11 safety copy (file, size, sha256, free space): /root/backups/nakuru-before-task032.dump, 4593905 bytes, sha256 `69862c466681109566233185d96644aaaf66a3b957338af112b483d455a289f5e`, Avail 17G (30% used). komy ran the box twice (07:17 and 07:18); the second run replaced the first file (first: 4593834 bytes, 2dbea92c…bbfe4a); the copy kept is the second.
- K12 safety copy readable (two numbers): 72 tables, 5 planner_ tables.
- Break A (from / to): the sitting ran over two days: 2026-12-26 (K1 to B2, K11 to K20, and at least up to B4, whose Confirm B18 counts on 2026-12-26 East Africa Time) and 2026-12-27 (the rest; corrected after the tester); about 9 hours passed between K19 and K20, and an overnight pause after K20.

## Part 2: front door and deploy (AC1)

- K13 last line of the fetch (commit): `Updating 4aedfda..973f784`, Fast-forward, `973f7843eff082a80e30431ab41e93c6dcf072bf`.
- K14 front door restarted: one container, `nakuru-test-caddy-1 Started` (1.7s), `Running 1/1`; no web, worker or db line. (The final screen showed only `Started`, no separate `Recreated` line; K15 proves the recreate.) komy's screenshot showed the browser address bar; not recorded; komy asked to crop it.
- K15 Caddyfile sha256 the front door reads: `257fa5ddcd299c2833c6e324b3d72502d5e4b608cf4a500e32d6ddbf4bfb0220` (matches).
- K15 default log leaves out http.log.error / http.handlers (True/False): True / True.
- K15 web running since / front door running since; form status: web since 2026-12-12T23:13:02.541818052Z (before the sitting; never stopped); caddy since 2026-12-26T07:24:28.496622423Z (just now); `form 200`. Lead records **no stretch**: the front door ran the new file (07:24:28Z) before web was first stopped (web unstopped since 2026-12-12).
- Deploy stretch: "no stretch" (front door on the final head's file before the website was first stopped, K15), or start and end:
- K16 `Updated.`; ten OK lines; errors: `Updated.` yes; planner.0010 to 0019 all `OK`; staticfiles.W004 only; db Healthy, worker Started, web Started, caddy `Running` (not recreated again); log clean-up removed 0 / 0, vacuumed 0B; no `error` or `Traceback` on the visible screen (K44 counts them). Browser address bar visible again in the screenshot; not recorded.
- K17 planner database migrate; time finished (epoch): planner.0010 to 0019 all `OK` on the planner database; finished 1798271202.
- K18 planner tables: django_migrations, planner_picture, planner_picturelaunch, planner_plan (4 rows, owner nakuru_owner).
- K19 main planner table count; last migration: 25; 0019_pictures.
- K20 services; image ids after; caddy version; front door running since (same as K15): caddy Up 9 hours, db Up 2 weeks (healthy), web Up 9 hours, worker Up 9 hours. Images: caddy `4851e54a46b2` and db `3950ad7c3148` unchanged; web and worker `bd4a7a69b53d` (new; was `fb5755aef385`). `v2.11.9 h1:bhZtcRKQOq0fuLvEgCdPYvUxXyGn9kzjG4lh2332DTE=` (same as T-085's local image). Caddy since 2026-12-26T07:24:28.496622423Z, same as K15 (not restarted by the deploy). Note: K20 was run about 9 hours after K16 (komy paused between K19 and K20; the guide asks to go straight on to B3 because new plans cannot start until the rate is set).

## Part 3: rate, no outbound AI connection (AC1, AC2)

- B3 rate set (made-up 130); lines shown: "The exchange rate is saved; …" and "Exchange rate now: 130.0000 …" (komy, typed).
- K21 key names: `no AI or picture key name`.
- K22 eight lines: switch on: True; AI client LIVE: False; AI key set: False; picture key setting holds a value: no; picture stand-in on: True; picture sender: standin; picture gate: stand-in; admins: 0 (all as expected).
- K23 picture loop: `picture loop running: True`.
- B4 pre-deploy plan confirmed, step 2 shown: yes. komy had closed tab P and found it again in the browser history (not recorded). After Confirm: "Your full plan (draft)", setup KES 153,200 / 147,300 / 141,400 (same as B2); black band "Picture only…", grey "test picture", the drawing (screenshot cropped above the private link).
- K24 picture settings match: `picture settings match: True`. (The lead first sent a box not in the guide: a read-only import of `apps.picture_money` with a fallback to the guide's command; the first part failed silently and the fallback printed True. komy then ran the guide's own box: True. Both read-only.)
- B5 late confirmation lines: "Late confirmations this month: 1 passed, 0 turned away"; "Late picture confirmations this month: 1 given pictures, 0 with no room, 0 turned away for Claude."; "Picture company: gate says stand-in." Break point B reached.
- Break B: reached after B5; no long pause recorded.

## Part 4: readings (AC4, AC5, AC6), komy's words

- B6 F1 English (money items, profit, payback, restock, comparison, roadmap, warnings): komy: "Reads as intended" (data-owner judgement). Figures confirmed by komy: setup 153,200 / 147,300 / 141,400; profit 6,400 / 8,900 / 10,800. Tab F1 kept and bookmarked.
- B7 Swahili water and power "none" read differently: yes; "Hakuna chanzo cha maji" (water), "Hakuna umeme" (power).
- B8 F2 mixed Swahili: shown (komy screenshots, cropped): "Mpango wako kamili (rasimu)"; "Eneo lako halitoshi mabanda na sehemu nyingine kwa ndege 600 uliowaomba"; "Tabaka: ndege 240 kati ya 300", "Broileri: ndege 240 kati ya 300"; "Bajeti yako ya KES 1,000,000 inatosha …"; setup KES 371,000 / 356,200 / 341,400 (all as expected). English seen: feed-bag lines, the notes under the profit rows, the payback sentences, the restock sentences (all expected per guide); also English not in the guide's list: the first-year figure's "Below zero because your setup money has not yet come back in the first year. See when it comes back below." and the note "first year: income less running costs and less the setup cost" (lead observation; part of the money count's own lines, reported for the tester). komy's judgement: "Reads as intended; English bits are fine."
- B9 drawing printed or PDF in grey: (a) build-from (b) sizes legible (c) roof/walls/dwarf wall/ground (d) copies nothing: saved as PDF, black and white (F2, Swahili); komy: (a) yes (b) yes (c) yes (d) no. PDF not sent.
- B10 F3 shown (top line first; money line heads money; houses past land with drawing line): komy: "not enough" line first, yes; drawing runs past the land, yes; money line heads the money part, yes (komy, with B11).
- B11 F3 printed: saved as PDF; "not enough" line first on page 1, yes; money line first in the money part, yes. PDF not sent. Break point C reached.
- English seen on Swahili pages other than the expected lines: B8 (F2): two lines under the first-year figure ("Below zero because…", "first year: income less…"); komy: "English bits are fine". B7: none reported.
- Break C: reached after B11; no long pause recorded.

## Delete (AC7)

- B17 delete and link shows only expired page: F1 (B6) deleted; the bookmark shows only the expired page (komy).

## Stopped moment and log search (AC3)

- L3 lead run (output; start and end; marker hashes): K23 again first: `picture loop running: True`. Lead program sha256 2be43471…c9ae, 226 lines (matches). Window 2026-12-27T18:16:15Z (1798395375) to 18:16:35Z (1798395395). Marker hash12: M1 49792eeb4bf9, M2 b46e3ebfbb54, M3 dc20538a29e2, M4 790e03573d67, M5 a6dbb233d419, M6 e7fee9ea8144, M7 de541b9cd9ba, M8 3530ad3b6486, M9 1d8da41e3295, M10 58ee27efb6ad, M11 636defca5a0b, M14 6ff7ed6f4404, valid-token f3c159d0906b. 30 lines all `200 PASS` (refused forms 3, mistyped links 2, unmatched path, open/help/show pictures/delete with no plan, unknown and malformed picture addresses placeholder=True, made-up submit, link page, open, help view, confirm, three pictures count=3, show pictures press, known picture addresses, delete asked/confirmed, deleted links en/sw, open deleted, show pictures of deleted, 3 deleted picture addresses placeholder=True); `summary passed=all`. Output holds no address.
- K35 stopped from / to (epoch); two statuses; form after; front door lines since the stop; request or error lines; whole-journal lines: web Stopped; `plan link 502`, `picture 502` (M12, M13); web Started; stopped from 1798395955 to 1798395957 (2 s); `form 200`; front door lines since the stop 0; **request or error lines 0** (S16 met); front door lines in the whole journal 72 (journal readable).
- K36 to K40: the five parts pasted (komy: "part 1 done" … "part 5 done").
- K41 program sha256 and lines: `2e67c2c0d0448da1327b403f4b7df41a796ec79f9641aaadd416a824c02c3253`, 184 (match).
- K42 search output (self-tests, stores, totals, RESULT): run with START 1798268277; window 1798268277 .. 1798396436 (2135 minutes); stored plan tokens 20, stored picture keys 21; self-test real picture key found: yes; self-test journal read: yes; ok 0 matches: journal (all), journal caddy-1, db-1, web-1, worker-1; database log ERROR/WARNING/STATEMENT/DETAIL lines 0/0/0/0; inventory: log driver journald for caddy-1, db-1, web-1, worker-1; database log_destination=stderr, logging_collector=off; host /var/log files 59, changed in the window 14 (auth.log, auth.log.1, btmp, droplet-agent.update.log, kern.log, kern.log.1, lastlog, syslog, syslog.1, sysstat sa26 sa27 sar26, unattended-upgrades.log, wtmp); ok host /var/log (all files) 0 matches; files written inside caddy-1: 8 (caddy autosave.json, the ACME account json and key, the site certificate crt/json/key, instance.uuid, last_clean.json; the certificate paths hold the copy's host name and are not recorded); ok files inside caddy-1 0 matches; files inside db-1: 1 (/run/postgresql/.s.PGSQL.5432.lock), 0 matches; files inside web-1: 0, 0 matches; files inside worker-1: 0, 0 matches; `--- totals: nothing found`; **`RESULT: ZERO MATCHES`**. Lead note for the tester: the stopped moment (K35) is inside the window; no deploy stretch (K15), so nothing excused.
- K43 database log settings: default user= nakuru_web log_min_messages= log log_min_error_statement= panic log_error_verbosity= terse; planner user= nakuru_web log_min_messages= log log_min_error_statement= panic log_error_verbosity= terse (as expected).
- K44 traceback counts (since K17; whole sitting): since the plan database was updated: 0 (gate met); in the whole sitting: 580. Lead note: the guide guessed "40 or so"; 580 is higher. All 580 fall before K17 (the first count is 0), i.e. in the K16-K17 gap when the new program looked for tables not yet made (finding 9, foreseen). Not a stop under the guide; flagged for the tester. Extra count-only check asked (see next line).
- K44b extra (lead, count only): window START..K17 (1798268277..1798271202), web and worker: crash (traceback) lines 580; missing-table lines (UndefinedTable or "does not exist") 233 (from komy's screenshot; komy first typed "580 and 580", corrected by the screenshot). 233 < 580, so these counts alone do not show every crash was the missing-table kind (a chained traceback may print "Traceback" more than once). Further count by error-type name asked (next line).
- K44c extra (lead, error-type names and counts only): same window, web and worker, final error-type names: 116 psycopg.errors.UndefinedTable, 116 django.db.utils.ProgrammingError, nothing else. Each failure is one UndefinedTable chained to one ProgrammingError (116 failures; 580 "traceback" lines = 5 per failure; 233 missing-table lines ≈ 2 per failure). Conclusion: every crash before K17 was the foreseen missing-table kind (finding 9); no other error type.
- K45 program removed: "No such file or directory" (removed).
- Count-only searches: none when K15 records "no stretch" (nothing is excused, nothing to count):
- Lead reading of AC3 (0 matches yes/no; which store, which term): yes, 0 matches in every store and term; both self-tests yes; database log ERROR/WARNING/STATEMENT/DETAIL 0; stopped moment (K35) inside the window, 0 request or error lines.

## End state (AC7)

- K46 plan count after; expected K10 + 6; visitors apart: 20 (expected 19 = 13 + 6). One extra plan: a visitor or an extra form sent during the sitting (guide: extra numbers come from visitors); cross-checked at B18. Matches K42's "stored plan tokens: 20".
- B18 komy page (day row, difference from B1, step 2 count of the month, pictures line, no plan listed): day rows (EAT): 2026-12-27 asked 16, withheld 0, not made 0, turned away 0, refused 4, table errors 0, step 2 plans 8; 2026-12-26 asked 2, 0, 0, 0, refused 0, 0, step 2 plans 1 (B2, after B1). Month 2026-12: asked 60, withheld 0, not made 0, turned away 5, refused 43, table errors 0, step 2 plans 9. Difference from B1 (month): asked +18, refused +4, withheld/not made/turned away/table errors no change, step 2 plans 9. Lead reading: the guide expected asked +16, refused +3, step 2 +8; actual is one more full plan (asked +2, step 2 +1, matching K46 20 vs 19) and one more refused form (a visitor, or a form sent with a mistake; guide: extra numbers come from visitors, a mistyped form adds 1 refused). Not a stop. komy: "Asked for up by 16, step 2 up by 8" (for 2026-12-27). Picture lines (screenshot): "Picture budget this month: KES 10000. Picture cost recorded: KES 124.254. Picture set-asides open: KES 0. Free picture room: KES 9875.746."; picture hold KES 6 a picture, KES 20 per new plan; awaiting Confirm 0, confirmed step 2 not shown 0, pictures missing 0 (all KES 0); picture pot next release: none waiting; late picture confirmations this month: 1 given pictures, 0 with no room, 0 turned away for Claude; days either pot paused: 0; "Pictures in 2026-12: 27 requested, 27 made, 0 not made; 0 costs estimated. Step 2 pages after Confirm: 9 with all pictures within 120 seconds, 0 missed."; "Pictures on 2026-12-27: 24 requested, 24 made, 0 not made; … 8 with all pictures within 120 seconds, 0 missed." (as expected); 2026-12-26: 3/3/0, 1 within 120 s. Also: open holds KES 0; next release nothing waiting; late confirmations 1 passed, 0 turned away; paused days 0; set-aside releases last 7 days: 9 once step 2 shown, 9 kept, none late. Gate block at end: "Picture company: gate says stand-in."; record fingerprint fe8ed04a f963bd66 62a8aca0 f3a87240 4ac6163f 40fa6cef 9acc3888 ab052248 (same as B12); launch time held: not set; first real sending time held: not set. No list of plans on the page (komy).
- B19 / K47 form open: B19 form opens in the browser (komy); K47 `form 200`.
- K48 commit and image ids: 973f7843eff082a80e30431ab41e93c6dcf072bf; caddy 4851e54a46b2, db 3950ad7c3148, web bd4a7a69b53d, worker bd4a7a69b53d (same as K20).
- K49 settings unchanged: names 7 + 23, the same as K2; app.env 25 lines; .env a3d5c3b5…62ffe1, app.env 49d8a9a5…707606, the same as K3. Same.
- K50 end time (UTC, epoch): 2026-12-27T19:02:10Z, 1798398130.
- B20 data-owner statement: komy: "Every value came from the fixtures table; no real data seen."

## Stop events and deviations

- 2026-12-26, B2: guide expected a Confirm button at 4aedfda; that version has none (views.py:492). Guide error; lead ruled not a stop.
- 2026-12-26, B2 and later: some komy screenshots showed a private link, the copy's address or the console address bar. Not recorded; komy asked to crop or delete.
- 2026-12-26, K24: the lead first sent a box that was not in the guide (read-only). Recorded; then the guide box was run.
- 2026-12-27, B8: two English lines under the first-year figure not in the guide's list ("Below zero because…", "first year: income less…"). komy: "English bits are fine". For the tester.
- 2026-12-27, K44: whole-sitting traceback count 580 vs the guide's guess of "40 or so". Gate count (since K17) 0. Extra count-only boxes K44b/K44c (not in the guide, read-only): 116 failures, each UndefinedTable chained to ProgrammingError, all before K17 (finding 9). komy first typed "580 and 580" for K44b; the screenshot showed 233; record corrected. Not a stop.
- 2026-12-27, K46/B18: one extra full plan and one extra refused form vs the guide (20 plans vs 19; asked +18 vs +16; refused +4 vs +3; step 2 +9 vs +8 counting B2 on 2026-12-26). Guide allows visitors or a mistyped form. Not a stop.
- 2026-12-27, K42: the front door's certificate file names hold the copy's host name; not recorded.
- No stop (S1 to S16) was hit.

## Result

- Every guide box K1 to K51, B1 to B20, L1 to L3 was done and its paste-back recorded (Part 5 and 6 answers in ../I002-TASK-054/sitting.md). Lead reading: all checks matched or were explained above. To be checked by the tester.
- Tester pass 1 (2026-12-27): PASS, 7/7 ACs.
- K51: komy "Sitting done", 2026-12-27; planner left on.
