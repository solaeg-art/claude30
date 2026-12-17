# TASK-024 sitting record (T-043)

komy at the DigitalOcean console and tablet; the lead in the cloud session checks each paste-back.
Guide: `guide.md` (sha256 46f3c4b41d3ff41e31bd6f94b32e6ab23d610d6f59037343f6cd7debb160b253).
Made-up data only. No password, key, token value, env value or address is recorded here.

## Part 1 — before

- **L1 (lead), 2026-12-12T16:04Z:** origin/main = `5407f99`; since `1756d3c` exactly 7 merges (PR #30 to #36, TASK-017 to TASK-023) and 0 direct commits; every changed path under apps/planner/, templates/planner/, tests/, docs/evidence/ (S7 met). Reading status: komy's end-of-step reading complete, all 14 lines fine, end list confirmed (S4 met).
- **L2 (lead):** (1) komy confirmed 2026-12-12 in the lead conversation: "yes, the one line stands" (step 1 shows one fixed costs line; the land line waits for the drawing, SLICE-010). (2) Retired keys `layers_only` and `field_budget_band` are absent at 5407f99 (TASK-023); any page showing a refusal-band line is reported (S9).
- **K1:** commit `1756d3c5e3c9eb47913f6513d4eab1c386cfd8ad`, tree clean (nothing listed). The copy was not updated during the hold (S11 met). Note: komy's screenshot also showed the console's last-login line with a sending address; it is not recorded here and komy was asked to delete that screenshot and crop below the login lines from now on.
- **K2 (names only):** `.env` (7): NAKURU_DB_OWNER_PASSWORD, NAKURU_DB_WEB_PASSWORD, NAKURU_DB_WORKER_PASSWORD, NAKURU_LEDGER_APP_PASSWORD, NAKURU_LEDGER_OWNER_PASSWORD, POSTGRES_PASSWORD, SITE_ADDRESS. `app.env` (23): DJANGO_SETTINGS_MODULE, GUNICORN_CMD_ARGS, NAKURU_ALLOWED_HOSTS, NAKURU_DB_HOST, NAKURU_DB_NAME, NAKURU_DB_OWNER_PASSWORD, NAKURU_DB_OWNER_USER, NAKURU_DB_PORT, NAKURU_DB_WEB_PASSWORD, NAKURU_DB_WEB_USER, NAKURU_DB_WORKER_PASSWORD, NAKURU_DB_WORKER_USER, NAKURU_ENV_FILE, NAKURU_LEDGER_APP_PASSWORD, NAKURU_LEDGER_APP_USER, NAKURU_LEDGER_OWNER_PASSWORD, NAKURU_LEDGER_OWNER_USER, NAKURU_PHONE_LOOKUP_KEY, NAKURU_PLANNER_PUBLIC, NAKURU_SECRET_KEY, NAKURU_SMS_WEBHOOK_TOKEN, NAKURU_TEST_PHONES_PASSWORD, NAKURU_UPTIME_TOKEN. No AI-service name. (The screenshot again showed the last-login line; not recorded; komy asked to clear the screen first.)
- **K3:** app.env 25 lines; sha256 `.env` a3d5c3b5a7a0828f03d794174fd88b203e8df5a865ee1d4e8349f21e4f62ffe1, `app.env` 49d8a9a529a819d8b52fe0d1d06c431a91974b46e6a766fe17b674e3d9707606 (must match at K36).
- **K4:** "no AI or picture key name".
- **K5:** switch on: True; client LIVE: False (stand-in); ai credential set: False; admins: 0 (plus the shell's "69 objects imported automatically" banner).
- **K6:** db container id cf9011434b0bb507166a8c6a48deb2c434618d57b27e35558d456232d2ad3777 (must be the same at K21).
- **K7 (before):** caddy:2 4851e54a46b2; postgres:16 3950ad7c3148; nakuru-platform:local dfa4fa5c1911 (web and worker, created 2 days ago).
- **K8 (sitting start):** 2026-12-12T16:18:24Z, epoch 1797092304.
- **L3 (lead):** lead program sha256 238e61b08f1e28181233a9e101a28a04563325e73d2f479122cc5e46000ce53e, 253 lines (matches).
- **L4 (lead):** `old form en 200 budget_band field: True` / `old plan submit 200 plan shown=True token-hash12 44ed27f9874d` / `old link page 200 alive=True` / `BEFORE PASS`.
- **K9:** 28 plans of the old shape on the planner database (the lead's made-up old plan included).
- **K10:** planner_limitscheckstatus, planner_limitscount present; no planner_tableerrorcount.
- **K11:** /root/backups/nakuru-before-task024.dump, 2854304 bytes, 2026-12-12 16:19; sha256 b1d0cc73e322b6d6e765ffcb3b14c0bc90c491e09b5f3ef42084ff61aea37412; free disk 17G.
- **K12:** 73 tables in the safety copy; 2 planner_limits tables in it. Safety copy exists and is readable (recorded before the deploy).
- **K13 (deploy):** komy reports: `Updated.` appeared; all three `Applying planner.0007/0008/0009 … OK` lines appeared; no `error` or `Traceback` line; no planner model-changes warning. (Last 5 lines not pasted; komy's yes/no answers recorded.)
- **K14:** commit 5407f9989900c8fe609aaf5b4e06338b7452b819.
- **K15 (planner database):** `Applying planner.0007_delete_old_shape_plans... OK`, `…0008_table_error_count... OK`, `…0009_drop_limits_models... OK` (the screenshot shows the migrate's own output; komy then also pasted the expected lines into the shell by mistake, giving three harmless "Applying: command not found" lines; nothing ran). staticfiles.W004 warning seen (harmless, as the guide says).
- **K16:** planner database tables: django_migrations, planner_plan (2 rows), owner nakuru_owner.
- **K17:** 0 plans (all 28 old-shape plans deleted by 0007).
- **K18:** platform database: only planner_tableerrorcount (the two limits tables dropped). (The screenshot included the browser's console page address bar; not recorded; komy asked to crop to the terminal only.)
- **K19:** both databases list 0009_drop_limits_models, 0008_table_error_count, 0007_delete_old_shape_plans, 0006_limits_check_and_counts.
- **K20:** caddy Up 4 days; db Up 2 days (healthy); web Up 3 minutes; worker Up 3 minutes. Images after: caddy:2 4851e54a46b2, postgres:16 3950ad7c3148 (both unchanged), nakuru-platform:local d13a34b5ff25 for web and worker (was dfa4fa5c1911; rebuilt).
- **K21:** db container id cf9011434b0bb507166a8c6a48deb2c434618d57b27e35558d456232d2ad3777, same as K6 (data volume kept).
- **K22:** 0 tracebacks in web and worker since the K8 epoch 1797092304.
- **K23 (deploy end, for I-001):** 2026-12-12T16:26:51Z, epoch 1797092811 (from the screenshot of the K23 command; komy also typed a later reading, 16:31:10Z / 1797093070). I-001's 2026-12-11 day-0 run is void; I-001's new day 0 falls after 16:26:51Z.

## Part 4 — new state

- **L5 (lead):** `old link en 200 expired page=True token-hash12 44ed27f9874d` / `old link sw 200 expired page=True token-hash12 44ed27f9874d` / `form en 200 hidden token=True new fields=True old band field=False` / `form sw 200 hidden token=True new fields=True old band field=False` / `AFTER PASS`.
- **B2:** komy: "English form reads as intended, Swahili form reads as intended" (no budget band list).
- **B1 (baseline, EAT):** 2026-12-12 row: Asked for 4, Withheld 0, Not made 0, Turned away 0, Refused as not fitting 3, Table errors 0. Month 2026-12: 31, 0, 0, 5, 33, 0. No limits-list-check line (expected).

## Part 5 — AC2 after

- **K24:** "no AI or picture key name".
- **K25:** switch on: True; client LIVE: False; ai credential set: False; admins: 0 (shell banner "68 objects imported automatically").

## Part 6 — komy's made-up submits

- **B3 (F1 English):** komy left "How the layers start" on its first choice, Day-old chicks (the fixture says Birds ready to lay). Page: no "not enough" box; space check "Your land holds the houses and the other places for the 100 birds you asked for."; budget check "Your budget of KES 400,000 covers the money needed, even at its high end."; setup 165,100 / 159,000 / 152,900; running 18,800 / 18,900 / 18,900; profit 5,200 / 7,800 / 9,800; first year -162,700 / -131,100 / -105,900 with the guide's lines; payback 27 to 30 months, around month 19; new birds by about month 17 and 34. The lead reproduced these figures exactly on a local copy at 5407f99 with day-old chicks (and the guide's figures with ready to lay), so the page is correct for the answers given. komy: "B3 reads as intended, stand-in plan: yes". The title is "Your preliminary plan (draft)".
- **B4 (F1 Swahili, ready to lay):** figures exactly as the guide's reference: setup 153,200 / 147,300 / 141,400; running 19,900 / 19,900 / 19,800; profit 6,400 / 8,900 / 10,800; first year -59,900 / -24,700 / -1,800; payback 20 to 23 months, around month 13; new birds by about month 12 and 29. Space and budget checks in Swahili as the guide says; row names Hali mbaya / Hali ya kawaida / Hali nzuri; the money count's own lines in English (expected, end list). Title "Mpango wako wa awali (rasimu)".
- **B4 reading:** komy: "B4 Swahili reads naturally".
- **B5 (F2 English):** Broilers was not ticked, so the submit was layers 300 only on 20 x 12 m, KES 1,000,000. Page: space check "Your land does not hold … the 300 birds you asked for." / "To hold the 300 birds you asked for, your land would need to be about 5 m longer (about 60 m² more)." / "The figures below are for 240 of the 300 birds you asked for, the most that your land and your budget hold." / "Layers: 240 of 300 birds"; budget covers KES 1,000,000; setup 271,200 / 262,200 / 253,200; running 47,700 / 47,700 / 47,600; profit 15,300 / 21,400 / 25,800; first year -47,300 / 31,900 / 81,900; payback about 11 to 24 months, around month 12. This is a cut plan (240 of 300), so the second money count ran (carry-over (c) met). The lead reproduced setup 271,200 locally at 5407f99 for layers-only (and 371,000 for the guide's mixed fixture). komy: "B5 reads as intended". The mixed (two-type) cut plan is shown in B6.
- **B6 (F2 Swahili, the mixed cut plan):** exactly the guide's reference: land would need about 85 m² more; figures for 480 of 600; "Tabaka: ndege 240 kati ya 300", "Broileri: ndege 240 kati ya 300"; budget covers KES 1,000,000; setup 371,000 / 356,200 / 341,400; running 86,500 / 85,300 / 82,100; profit rows Tabaka 15,300 / 21,400 / 25,800, Broileri 12,000 / 15,600 / 32,300, whole plan 27,300 / 37,100 / 58,200; first year -26,400 / 125,400 / 202,200; payback about 9 to 22 months; county note in its new Swahili wording. Money count lines in English (expected).
- **B6 reading:** komy: "B6 reads as intended, Swahili natural".
- **B7 (F3 Swahili, page):** boxed note first on the page, above the language link and heading: "Eneo lako na pesa zako havitoshi; ungehitaji takriban 166 m² zaidi na takriban KES 519,600 hadi 552,400 zaidi." / "Gharama hizi ni za ndege uliowaomba. Pesa zako hazitoshi kuzigharamia." Space check: land does not hold 300; needs about 166 m² more; "Eneo lako au bajeti yako haitoshi hata mpango mdogo zaidi, hivyo takwimu zilizo hapa chini ni za ndege 300 uliowaomba." Budget check: KES 10,000 does not cover; about KES 519,600 to 552,400 more; "Ilikaguliwa mwisho mwezi Desemba 2026." Setup 322,400 / 312,000 / 301,700; running 59,700 / 59,700 / 59,500; profit 19,100 / 26,800 / 32,300; first year -42,500 / 55,700 / 117,200; payback about 10 to 24 months. All as the guide's reference for the top lines.
- **B7 reading (AC5):** komy: "B7 box comes first, reads clearly as don't build". (komy was also shown that the figures lower down are for the full 300 birds, with typical and good first-year figures positive, and judged the page clear.)
- **B8 (F4 English, page):** top box "Your money is not enough; you would need about KES 197,400 to 213,200 more." / "These costs are for the birds you asked for. Your money does not cover them." first on the page; space check holds the 100 birds, then "Your land or your budget does not hold even the smallest plan, so the figures below are for the 100 birds you asked for."; budget check "Your budget of KES 20,000 does not cover the money needed at its high end. For the 100 birds you asked for you would need about KES 197,400 to 213,200 more." As the guide's reference.
- **B8 reading (AC6):** komy: "B8 reads as intended".
- **B9 (F4 Swahili):** top box "Pesa zako hazitoshi; ungehitaji takriban KES 197,400 hadi 213,200 zaidi." / "Gharama hizi ni za ndege uliowaomba. Pesa zako hazitoshi kuzigharamia." first; budget check "Bajeti yako ya KES 20,000 haitoshi … takriban KES 197,400 hadi 213,200 zaidi." with "Ilikaguliwa mwisho mwezi Desemba 2026." As the guide's reference. komy: "B9 Swahili natural".
- **B10 (F5 Swahili, water "none"):** attempt 1 used the B4 answers (water Bomi): setup 153,200; attempt 2 had Umeme (power) set to Hakuna instead of Chanzo cha maji (water): setup 153,200 (the lead reproduced both locally at 5407f99: power none 153,200, water none 156,900). Attempt 3 with water Hakuna, power Solar: setup 156,900 / 150,800 / 144,700; first year -63,600 / -28,200 / -5,100, each with its honest-advice line; payback 20 to 23 months. As the guide's reference. komy: "B10 done, setup 156,900, reads as intended". Usability note for komy's list: on the Swahili form two lists in a row (water, then power) both offer "Hakuna", which is easy to mix up.
- **Submit count:** komy made 10 plans (B3 to B9 one each, B10 three), not the guide's 8. Expected rise at B11: Asked for +11 (10 komy + 1 lead), Refused +3.

## Part 7 — AC3 markers (lead)

- **L6:** window 2026-12-12T17:18:17Z (1797095897) to 17:18:24Z (1797095904). Marker fingerprints M1 02b7cdc68748, M2 62c73ec6af28, M3 4d6249239487, M4 120aca652a57, M5 1c33eb91c818, M6 daf9c9d85fc1, M7 a308d371d22c, M8 efba6674ab5b, M9 e77f27b4bb87, old link 44ed27f9874d, valid-en e0762038db91. All 14 checks 200 PASS: refuse-1 en (2 lines), refuse-2 sw (2), refuse-3 en (3), mistyped link en and sw, unmatched path, open and help with a non-plan token, deleted old link en and sw, valid en (plan shown), valid link page, open, help. `summary refused=3 valid=1 passed=all`. RUN_WINDOW_END=1797095904.

## Part 8 — log search

- **K26:** the one-block paste did not arrive (the file did not exist at K27); the lead split the same program into four paste parts (k26-part1..4.txt, together byte-identical to i002_t024_search.py) and komy pasted them in order.
- **K27:** sha256 12c50a3039412397bc44ad2e47764da1ac2f1e220866307020dcec76fd0327a0, 144 lines (matches).
- **K28 (AC2, term "anthropic"):** window @1797092304 (16:18:24Z) .. @1797095904 (17:18:24Z), db=nakuru-test-db-1; db new-window ERROR/WARNING/STATEMENT/DETAIL lines: 0/0/0/0; journal (all), worker, web, db, caddy: 0 matches each; before-window 0, inside-window 0, undated 0; `RESULT: ZERO MATCHES IN WINDOW; OTHER LINES REPORTED`.
- **K29 (AC3, 9 markers, 2 made-up tokens, 3 answers):** same window; db new-window 0/0/0/0; journal (all), worker, web, db, caddy 0 matches each; before 0, inside 0, undated 0; `RESULT: ZERO MATCHES IN WINDOW; OTHER LINES REPORTED`. No UNDATED MATCH, so K29b was not needed. (Screenshot showed the console page address bar again; not recorded.)
- **K30:** search program removed (komy ran it; no output expected; to be confirmed with `ls`).
- **K31:** default and planner both: user= nakuru_web, log_min_messages= log, log_min_error_statement= panic, log_error_verbosity= terse.

## Part 9 — end state

- **K32:** the screenshot shows **12** plans (komy's message said 11). Expected 11 (komy 10 + lead 1); the one extra is checked against the planner page counts at B11 (a visitor or one more submit).
- **K30 check:** `ls: cannot access '/root/t024-search.py': No such file or directory` (removed).
- **B11 (AC7, from the screenshot; komy's message said 16 and 6):** 2026-12-12 row now Asked for 14, Withheld 0, Not made 0, Turned away 0, Refused as not fitting 7, Table errors 0 (month 41, 0, 0, 5, 37, 0). Rise from B1: Asked for +10, Refused +4, Withheld/Not made/Turned away/Table errors +0. Counts only; no plan, link or answer listed. Reading: "Asked for" counts each new plan claim (views.py `limits.count(REQUESTED)`), "Refused" each FR-009 refusal. The lead's run gave +1 asked and +3 refused, so komy's submits gave +9 asked and +1 refused: one of komy's ten form submits was refused for a missing or unreadable answer (expected by the guide, not a failure). K32's 12 plan rows against +10 asked since B1 mean two plans were made after K17 (0 rows) and before B1, so they sit in B1's baseline: visitor activity or a submit during B2; recorded separately, not a failure. Withheld, Not made, Turned away and Table errors stayed 0 (AC7 met).
- **K33:** switch on: True.
- **B12:** komy: "the form opens"; console `form 200`.
- **K34:** commit 5407f9989900c8fe609aaf5b4e06338b7452b819.
- **K35 (end of checks):** 2026-12-12T17:27:24Z, epoch 1797096444.
- **K36:** 30 setting names (as K2); app.env 25 lines; sha256 `.env` a3d5c3b5…62ffe1 and `app.env` 49d8a9a5…707606, both identical to K3. No setting changed.
- **B13 (data-owner):** komy: "every value I typed was made up".
- **End drift check (lead):** origin/main still 5407f99; 7 packet merges since 1756d3c, nothing else.

## Result

The hosted test copy moved from 1756d3c to 5407f99 (TASK-023's merge) in one guided sitting, 16:18:24Z to 17:27:24Z on 2026-12-12, komy at the console and tablet, the lead never connected to the droplet. Safety copy taken and proved readable before the deploy. All 28 old-shape plans deleted; the two retired limits tables dropped; the planner left ON. No AI-service name and none of the made-up markers, tokens or answers in any log over the whole sitting; no AI key; the stand-in answered every plan. komy read the step 1 pages in English and Swahili (fits, mixed cut plan, far too small, money short, water none) and judged them as intended, the "not enough" box first and reading as "don't build". Deviations, all recorded above and none a defect: B3 used day-old chicks; B5 left Broilers unticked (B6 showed the mixed cut plan); B10 needed three tries (two look-alike "Hakuna" lists); one komy submit was refused; two plans were made between K17 and B1 (in the baseline); K26 was pasted in four parts.

**I-001:** the 2026-12-11 day-0 run is void. The deploy ended at **2026-12-12T16:26:51Z (epoch 1797092811)**; I-001's new day 0 falls after this. The copy is not to be changed after this sitting.

## Clarifications after the tester's check (lead, 2026-12-12)

- B10 attempt 2 did show a plan page (setup 153,200 in komy's screenshot), so it is not the refused submit. The one refused komy submit (Refused +1 beyond the lead's 3) is not tied to a box: komy did not report a refusal page, so it was most likely a form sent with an answer missing and corrected before a later box. It is counted and accepted as the guide expects; it is not a failure.
- K32 reconciled: komy's ten form submits gave 9 plans and 1 refusal; plus the lead's 1 valid plan = 10 new plans, matching Asked for +10; plus 2 plans made after K17 and before B1 = 12 rows.
- The mixed (two-type) fixture was read in Swahili only (B6); in English, B5 was layers only, a single-type cut plan. Both cut plans were judged as intended.
- B11's numbers come from komy's screenshot (14 and 7); komy's typed "16 and 6" was a misreading.
- K16's "(2 rows)" is the table listing's footer (two tables), not plans.
- K20: caddy showed "Up 4 days", so update.sh left caddy running rather than recreating it (no effect on any AC).
