# Delivery map

> Author: delivery slicer. Slices are vertical: each delivers an actor outcome
> or tests a critical assumption end to end, and carries its own data,
> security, observability, migration, rollout, and verification work. Task
> detail exists only for the Now slice, and only in the execution handoff.
> The number of `Horizon: now` slices may not exceed the project WIP limit.
> The product owner orders slices; the delivery representative confirms
> feasibility. This team does not dictate estimates.
>
> Candidate v003 (2026-12-06). Gate 5 was reopened by komy (sponsor) on
> 2026-12-06 (MANIFEST.md "Invalidations", impact SLICE-001, SLICE-002;
> receipt user-turn:2026-12-06/Yes, reopen it (Recommended)) because
> SLICE-001 is complete. Delivery v002
> (sha256:53f084194fca5a9c2f6d69aa05edfe3073753af087beabf0ca097b67cb3a2ced)
> and handoff v006
> (sha256:9a9b6ad78b1ebe5715e7a7d4ac0f7ddd4e37a0b8f6a0bac4f29078c0f3fbb002)
> are invalidated; their approvals and originals are kept. Changes from v002,
> and only these: SLICE-001 moves to "Done" with its results; SLICE-002
> becomes the Now slice and gains what the results require (the reader's
> known limits, the thread values coming back, the reader's way to main, the
> hosted-copy state, pull request 13 and readiness-006's packet lessons);
> the header's sensitive-profile note, the dependency rows, "Repository
> drift", "Questions for komy" and "Readiness" are brought up to date. SLICE-003 to SLICE-008 and their order
> are unchanged: the results confirm DEC-012 and DEC-007, on which they rest,
> and add nothing they must carry (see "Done").
>
> Inputs: approved requirements v012
> (sha256:e4247b602d1fe8c577638dadef2d96931ffaf100fb3d6664a5b322f2f6305ef9),
> approved design v002
> (sha256:7a77129f5231f24893b3b7e5516188bb4cfa756c9897a419f9ed73c8c5348c5f),
> decided DEC-002, DEC-003, DEC-006, DEC-007, DEC-008, DEC-010, DEC-011,
> DEC-012, DEC-014, DEC-015, DEC-016 and DEC-017 (DEC-001, DEC-004, DEC-005,
> DEC-009 and DEC-013 are superseded and not used), review design-002 (PASS,
> low findings F-015, F-016, F-017 and F-018, each carried below in the slice
> where it belongs; these review-design-002 numbers are not the
> readiness-006 findings of the same numbers, which are named
> "readiness-006 F-017" and "readiness-006 F-018" below). WIP limit: 1 Now
> slice (`pex.config` `wip_active_slices=1`). Execution repository base in
> MANIFEST.md: caa931d839459d1e98657627053669b0752766c0; platform main is now
> 92c84b474287759a276fac1188cbcce53afbb25f; see "Repository drift" at the
> end.
>
> Standing rules that bind every slice: made-up data only on every copy we
> build or test, and test copies never reach Anthropic (CON-004, RISK-208,
> VER-205); no SMS-provider, payment, credit-bureau or messaging-app
> integration (CON-002; komy's alerts use the platform's existing alert
> function, which is not a new integration); existing tests, I-001's tests
> once merged, and build checks unchanged unless the execution packet
> explicitly allows a test change (CON-001, VER-013, RISK-207); shared files
> are edited only as ADR-015 states. Nothing in this map reopens a
> requirement, decision or design choice; where a slice depends on something
> the design does not yet state, it says so and names the stop condition.
>
> Outside the build: the launch preconditions LP-P1 to LP-P7 (the vet or
> livestock officer, the fundi or quantity surveyor, the translator and the
> lawyer; Anthropic's terms and the LP-P7 (b) record; the platform's own
> launch steps LP-1 to LP-11) are human work. Slices 1 to 7 build and verify
> on test copies with made-up data, with made-up rule tables, word lists and
> wordings marked unchecked on test copies; production receives each release
> with the planner switched off (DEC-016). Only SLICE-008 (Later) depends on
> the launch preconditions.
>
> Sensitive profile: komy set `sensitive_workflows=enabled` in
> `.discovery/pex.config` (commit 2aa7731), recorded in the MANIFEST.md
> transition row of 2026-12-04T18:36:23Z, and accepted the risk of doing so
> without the toolkit's live acceptance run (Q-097; RISK-214, kept in prose
> in the packet). So a packet built from this map can be authorized once
> komy approves it. MANIFEST.md "Profile-rationale" still shows the
> 2026-11-27 wording (fail-closed); readiness-006 F-017 asks the lead to say
> so when komy approves.

## Done
Done slices keep their id and order number so earlier packets and building
records still trace to them. The toolkit's slice horizons are only now, next
and later, so a done slice is recorded here in prose and no longer carries a
slice record of its own; every requirement, constraint, risk and ADR it
linked is also linked by SLICE-002, so nothing loses its slice.

### SLICE-001 (order 1) - Before any planner is built, the two riskiest assumptions get a yes or no: done 2026-12-06
Built under handoff v005 and its drift refresh v006 (both approved by komy
as product-owner and risk-owner). Building-team records, all status done
with a PASS review: `.agent-pipeline/tasks/T-012.md` (TASK-001),
`T-013.md` (TASK-002), `T-014.md` (TASK-003).

- **SPIKE-004: yes** (lead's written answer in T-013, 2026-12-05), at
  platform commit 3d70a84 (Q-099: TASK-001 and TASK-002 stand as done there).
  TASK-001 (T-012): the thread and timeout values reach the web process
  through its environment only (gunicorn's `GUNICORN_CMD_ARGS`; 2 workers,
  8 threads each, 120-second timeout, as ADR-006), with the compose file
  and the deploy-files test unchanged; the existing suite passed 441 of 441
  with and without the values; 4,992 requests from 16 clients at once gave
  the same answers as one at a time, with no server error; all 60 sign-in
  code bursts met their limit. TASK-002 (T-013), on the hosted test copy:
  while 4 waiting requests held slots for about 60 seconds, timed sign-in
  and group-buying pages answered in at most 0.974 seconds (limit 2),
  every fifth request got the busy answer at once, and no server error,
  worker timeout or restart appeared. The copy was put back exactly: it
  runs caa931d8 again, its settings file has the same fingerprint as
  before, the thread values are off and the waiting address is gone.
  Limits the record states: the hosted sign-in bursts were 5, not 20
  (komy's choice in the sitting), and judged by page answers only; worker
  continuity on the hosted copy is shown by count; T-012's local copy used
  the owner database role, which T-013 repeated under the web and worker
  roles. DEC-012 Option A stands; stop condition S1 did not apply.
- **SPIKE-002: yes, scoped to the frozen sentence set** (T-014,
  2026-12-06, from 92c84b4). On set commit f869375 the reader found every
  number with its right value in 113 English and 113 Swahili sentences and
  found none in 56 plus 56 number-free sentences; komy read 20 Swahili
  sentences first and found them "all natural" (Q-090); no expected value
  was corrected; CI passed (441 tests at 92c84b4, 462 with the reader). The
  reader and the set are on the **unmerged** branch `t-014-spike002` of
  solaeg-art/kenya-poultry: f869375 (set), 2e95fd0 (reader), 99b901f
  (evidence `docs/evidence/SPIKE-002-evidence.md`). DEC-007 Option A
  stands; stop condition S2 did not apply.
- **Known limits outside the frozen set** (T-014 review pass 1, findings 1
  to 3, recorded as "Known limits" in the evidence): (1) a Swahili
  remainder under laki, elfu or milioni is read wrong ("laki moja na tano"
  gives 100005, not 105000); (2) ordinals above "tenth" are not read; (3) a
  decimal figure under a scale word is cut short ("elfu 1.5" gives 1000,
  not 1500). Each can let a wrong number pass the check or stop a good
  plan, so they fall under RISK-003 and RISK-012 and the NFR-006 test set.
  They are carried into SLICE-002. The builder's non-blocking question on
  the idiom "eleventh-hour" (read as no number today) goes with them.
- **What the results change in this map:** SLICE-002 becomes Now and
  carries the known limits, the thread values coming back, the reader's way
  to main (question 6), the hosted copy's state (question 7), pull request
  13 (Q-100) and readiness-006 F-017 and F-018. Nothing else changes:
  SLICE-003 to SLICE-008 do not use the reader's limits or the thread
  values beyond what SLICE-002 settles, and the order stays as komy
  approved it (Q-084 A).

## Now
**SLICE-002 - A farmer on a test copy fills the planner form in Swahili or
English, reads the notice before submitting, gets a checked preliminary
plan and comes back to it by private link; plans delete themselves 30 days
after the last visit; komy sees counts only.**

Why now: SLICE-001 answered both riskiest assumptions "yes", so DEC-012
(Claude called inside the farmer's own request, with threads) and DEC-007
(the fixed rule-based number check) hold, and the first planner outcome can
be built on them. It is next in the order komy approved (Q-084 A); every
later slice extends what it builds. It is still built and checked on test
copies with made-up data only, and production receives it with the planner
switched off (DEC-016).

## Next
Ordered at outcome level. The order is the one komy approved (Q-084 A);
komy as delivery representative confirms feasibility.

3. SLICE-003 - A farmer confirms his plan and gets the final design with
   the full roadmap and a printable drawing, can read what is kept, and can
   delete his plan himself.
4. SLICE-004 - komy's month never passes KES 25,000, and every farmer who
   holds a preliminary plan can still get his final design.
5. SLICE-005 - Misuse is limited (60 new plans a day, 5 from one address)
   and komy is told at once when Claude refuses or too many plans are
   withheld or not made.
6. SLICE-006 - When a rule may have harmed someone, komy pauses the
   planner, records what the checker found, and only re-checked rules
   reach farmers after the resume.
7. SLICE-007 - Production refuses to open the planner while any launch
   condition the code can see is broken, and everything the launch records
   need is ready to be filled in.

## Later
8. SLICE-008 - Launch: farmers in Kenya use the planner on the live
   website. Outcome: after LP-P1 to LP-P7 are recorded (VER-028), the
   specialists' signed rule tables, word lists and texts, the lawyer's
   checks, Anthropic's terms and the keeping record are in place, the
   production planner database is checked on the chosen host (SPIKE-006),
   and komy turns the production switch on. Hypotheses it tests:
   OUTCOME-001's target of 20 final designs a month within 3 months is
   reachable (A-002), and farmers can reach and use a web page on a phone
   (A-001). This slice cannot be scheduled until the production host
   (platform LP-1) and the specialists are known.

## Dependencies and decoupling
| Dependent slice | Depends on | Why | How to decouple |
| --- | --- | --- | --- |
| SLICE-002 to SLICE-008 | SLICE-001 result | DEC-012 and DEC-007 hold only if SPIKE-004 and SPIKE-002 pass | Satisfied 2026-12-06: both "yes" (see "Done"). Nothing to decouple any more |
| SLICE-002 number reader | The reader and its tests on the unmerged branch `t-014-spike002` (f869375, 2e95fd0, 99b901f), cut from 92c84b4 | The check reads numbers with the reader SPIKE-002 proved; the reader is on no main commit | Question 6 settles how it reaches main. Either way the three known limits are closed inside SLICE-002, before any farmer-facing check relies on the reader |
| SLICE-002 packet base | Pull request 13 merged to main (Q-100, komy: "Merge #13 first") | It changes two existing tests (tests/test_task001_access.py, tests/test_task008_ops.py) that every packet treats as unchangeable (CON-001, VER-013) | None needed: komy chose to merge it first, so the packet is cut on a main that already contains it, and those two files are existing tests at that base |
| SLICE-002 hosted parts (SPIKE-005's log inventory and VER-201 on the hosted copy, VER-202 with real planner pages) | The hosted test copy running SLICE-002's code; that code sits on a main that holds I-001's Learn pages, while the copy runs caa931d8 (T-013 put-back) without them; I-001's Q-080 (a) lets I-001's pages onto an internet-reachable copy only together with I-001's SLICE-002 (log deletion), which is not merged; komy's guided sitting (Q-086 A) | The hosted proofs need the real copy behind the unchanged front door | The local parts of SLICE-002 do not wait. The hosted parts wait for I-001's SLICE-002 on that copy (question 7, option A, as this map is written), or move to SLICE-005's hosted sitting (option B, a map change). Running them from a commit without I-001's pages is not possible, because SLICE-002 is cut on a main that holds them |
| SLICE-002 shared-file edits | I-001's SLICE-001 (exported, not merged at caa931d8) and SLICE-002 (log-age job in the job list) | ADR-015: I-002 adds only its own lines, on top of every I-001 change merged when the packet is cut | ADR-015's ordering rule already decouples: if I-001's change is not merged, I-002 adds its lines to the file as at caa931d8 and whichever merges second keeps the other's lines. The width check with both links is the one stop-and-return |
| SLICE-002 log proof on the hosted copy (SPIKE-005) | I-001's ADR-005 log settings on that copy (5-day journal, no access log) | The design relies on I-001's log rules for "logs never keep the link" | SPIKE-005 inventories the logs as they are. Updated in v003: because SLICE-002's code can reach the copy only with I-001's pages (row "SLICE-002 hosted parts"), under question 7 A the inventory runs once I-001's SLICE-002 is on the copy, so its log settings are there too; VER-019's log-keeping part on the production host stays in SLICE-008 |
| SLICE-003 | SLICE-002 | Confirm, final design and rights extend the plan page and plan states SLICE-002 builds | None needed |
| SLICE-004 | SLICE-002, SLICE-003 | Holds and set-asides wrap the preliminary and final-design requests | Could start after SLICE-002 alone if the final-design set-aside release is added when SLICE-003 lands; kept in order to avoid re-work |
| SLICE-004 money settings | SPIKE-003 (real cost and time per request; needs komy's Anthropic organization and a spike key; question 4, answered Q-087 A: any time before SLICE-007) | Most-costs, the backstop value and the time budget | Build and verify with made-up prices and the design's estimated most-costs; real figures enter later through flow 17's re-sizing step, at the latest in SLICE-007 |
| SLICE-004 restore runbook | Question 5 (ADR-015 file list) | The design adds planner steps to `docs/runbooks/restore.md`, which ADR-015's list does not name and I-001 also changes | Answered Q-088 A: a small Gate 4 reopen of ADR-015 adds the runbook under the same ordering rule before the SLICE-004 packet; that reopen will reopen this map again |
| SLICE-005 | SLICE-004 | The overall daily count of 60 is checked inside the one locked step | The per-address limit and the alerts do not need the locked step and could ship first if the order changes |
| SLICE-006 | SLICE-003, SLICE-004 | Held final designs, set-asides during a pause, and the harm-pause re-check inside the locked step | None: the harm pause is defined over money and final designs |
| SLICE-006 resume reading | Answer to question 2 (F-016) | The approved design compares word-list versions at the resume; FR-014 names only rules and tables | Answered Q-085 A: the approved design stands (a changed word list during a pause also means "make it again") |
| SLICE-007 | SLICE-002 to SLICE-006 | Startup checks cover every rule table, word list, wording list, arrangement and money setting the earlier slices introduce | A check can ship with the slice that introduces its item; SLICE-007 then only completes the set |
| SLICE-008 | SLICE-001 (done) to SLICE-007; LP-P1 to LP-P7; production host (LP-1); SPIKE-006; enabling sensitive work (done 2026-12-04, see header) | VER-028 needs every record; VER-019 and VER-203 need the real host | None: launch is the integration point by definition |

## SLICE-002 - A farmer on a test copy gets a checked preliminary plan and returns by private link
Owning-gate: 5
Links: OUTCOME-001, BR-001, BR-002, BR-003, BR-005, BR-008, FR-001, FR-002, FR-003, FR-004, FR-006, FR-007, FR-009, FR-011, FR-013, FR-015, FR-016, NFR-001, NFR-002, NFR-003, NFR-004, NFR-006, CON-001, CON-002, CON-003, CON-004, CON-005, CON-006, RISK-001, RISK-002, RISK-003, RISK-004, RISK-005, RISK-007, RISK-008, RISK-010, RISK-011, RISK-012, RISK-013, RISK-014, RISK-201, RISK-203, RISK-206, RISK-207, RISK-208, ADR-001, ADR-002, ADR-003, ADR-004, ADR-005, ADR-006, ADR-008, ADR-014, ADR-015
Horizon: now
Order: 2
Actor-outcome: a farmer with no account, on a phone, opens the "Farm planner" link on a test copy's front page (signed-in roles from the new tab), lands on the Swahili form with a link to English, fills the twelve fixed-choice fields with no free text, reads the notice block above the submit button, submits, and gets a preliminary plan whose every number comes from the rule tables, with Claude's words (the AI stand-in on test copies) checked before he sees them, the warning in both languages, the structure note and the county note; inputs that do not fit get a plain message and no plan; a plan that fails the check is never shown; he keeps a private link, and opening it shows a light page with "Open my plan" and "Open for help"; only "Open my plan" moves the last-visit clock; an unknown or deleted link shows the same "expired" page; 30 days after the last visit the plan is gone; komy sees daily and monthly counts only, never a plan.
Includes: Data: new planner module; the separate planner database (on test copies a second database in the existing database container, created by a planner command as the existing schema owner, so the compose file, the database-roles script and both deploy-files tests stay unchanged; ADR-002); platform-database counter rows by additive migrations; plans hold only allowed inputs, rule outputs, result text with the table versions used, the token hash and the clock; no identity read (ADR-001, TB-3). Rules: rule-table loader with versioned, fingerprinted made-up tables marked unchecked, shown with the "approximate" label on test copies only (ADR-003, VER-016 test-copy part); FR-015 and FR-016 choices including each "not sure". The check: reply layout with number slots, the number reader SPIKE-002 proved (branch `t-014-spike002`; how it reaches main is question 6) with its three known limits closed before the check relies on it (see "Carries"), made-up word lists (medicine, vaccine product, dose, diagnosis, structural, siting-distance, warmth-method) and the money-path pattern by reference; the NFR-006 test set in the build at a starting size, failing the build when it fails (ADR-004, VER-023 automated part). Claude client: one client, Anthropic only, allowed fields only, stand-in on every test copy, no key on any test copy, client retries off, concurrency limit of 4 with the busy message, 90-second time budget; the thread and timeout values come back with the planner code, through the web process's environment only, by the route SPIKE-004 showed (2 workers, 8 threads, 120 seconds within ADR-006; compose file and deploy-files test unchanged), having been taken off every copy at SLICE-001's put-back (ADR-006, VER-007, VER-205, VER-011). Form token claimed once by a unique insert before any call (flow 2b; F-007). Privacy and security: no cookie set on planner pages; form protection switched off only on the public planner POST addresses; the token only in POST bodies, never in an address after the link page; 256-bit token, hash only stored (NFR-004, VER-012); the log redaction filter; SPIKE-005's log inventory on the hosted test copy (ADR-005, VER-201). Notice: the form's notice block from the wording list, with the Anthropic sentence chosen by the recorded arrangement setting (ADR-008; the production refusal of a mismatch is SLICE-007). Deletion: hourly worker job deletes plans whose last visit is over 30 days old, runs whatever the production switch state, records its run, and the existing heartbeat alerts after 3 hours (FR-006, NFR-003, VER-006). Counts: requested, withheld, not made, invalid inputs (FR-012's counts; its alerts are SLICE-005). komy's planner page: counts only, behind the existing back-office sign-in, second factor and komy check (FR-013, VER-022). Front page and menu: the "Farm planner" link and one tab per role, written as ADR-015 states, with I-001's AC7 width check repeated at 360, 600, 800 and 1280 CSS pixels with both links present. Production switch (DEC-016, ADR-014): off by default; while off, every planner address, GET or POST, answers the one 200 "not available" page and no link or tab is shown; the jobs and heartbeat run in every switch state (VER-204 switch part). Wordings: made-up two-language wording list entries for this slice's messages, unapproved on test copies. Observability: plan time as a duration histogram with no plan id; warnings never hold an input, token or address. Verification: VER-001, VER-002, VER-003, VER-004, VER-006, VER-007, VER-009, VER-010 (form and plan page), VER-011, VER-012, VER-013, VER-014, VER-020 (automated part), VER-022, VER-023 (automated part), VER-025, VER-026 (preliminary plans), VER-027, VER-201, VER-202 (with real planner pages), VER-204 (switch-off part), VER-205. Rollout: same image on every copy; test copies run with the switch on; production receives this release with the switch off and cannot open the planner, because the startup checks that allow the switch on arrive in SLICE-007 (fail closed). Rollback: redeploy the previous image; new tables stay unused; dropping the test copies' planner database loses only made-up plans.
Carries: F-015 (review design-002, low): with the switch on, a path that starts like a plan link but does not match it (characters added after the final slash, an unknown language segment) must not put the token in any log line, and an unhandled error on a planner address must not send the token or the farmer's answers in any error email. The packet chooses how (one fixed 200 page for every path under the planner prefixes, or a redaction filter that removes any token-shaped value from any planner path; for email, excluding planner request bodies from error reports, or relying on no admin email address being configured in any settings file, recorded in task evidence; a read-only search of `config/` at caa931d8 finds no `ADMINS` setting, and that fact must be re-checked at the packet's base). Either way VER-201 and SPIKE-005's inventory gain both cases: malformed plan-link paths and a forced server error on a planner POST, each searched for the made-up token and answers. SPIKE-002's known limits (T-014 review pass 1, findings 1 to 3; RISK-003, RISK-012, NFR-006): before any farmer-facing check relies on the reader, it reads with their right values (1) a Swahili remainder under laki, elfu or milioni ("laki moja na tano" = 105000), (2) ordinals above "tenth", and (3) a decimal figure under a scale word ("elfu 1.5" = 1500), and the reader's own tests and the NFR-006 test set carry, per language, sentences in each of these forms, the bad texts among them with a wrong number written that way. SPIKE-002's frozen set f869375 and its result stay as SLICE-001's record. The builder's open question on the idiom "eleventh-hour" (T-014) is settled in the packet: under ADR-004 a number the reader finds that matches no rule output, step number or answer withholds the plan, so the packet states which reading it builds and counts its effect on good texts within NFR-006's at most 1 in 10.
Packet-watch: existing tests that assert the exact front page or menu (for example `tests/test_front_page.py`) must pass unchanged; if the link or tab cannot be added without changing one, the packet must say explicitly whether that test may change (CON-001), or the slice stops. If the width check with both links fails, building stops and returns to planning (ADR-015). I-001's 420-pixel landing rule and its `_styles.html` change (signed-in tabs from 1152 pixels) are not in ADR-015's record of I-001's edits; they change no I-002 decision but bear on the link, the tab and the width check, so the packet reads them at its own base (Q-095, open). Pull request 13 is merged before the packet is frozen (Q-100); its two changed tests are existing tests at the packet's base, and the packet re-reads whether the Q-096 one-re-run rule for them is still needed. The hosted test copy runs caa931d8 after SLICE-001's put-back; the hosted parts (SPIKE-005's inventory, VER-201's hosted cases, VER-202 with real planner pages) follow question 7. From the sign-in fix's review notes (T-011, carried in handoff v006): while sign-in codes are checked under a row lock with the normal password hasher, a burst of codes for one account can hold several request slots for a few seconds; VER-202 with real planner pages keeps sign-in in its timed set with 4 plans waiting; and any planner code that touches sign-in or the send queue keeps the existing lock order (send-queue row, then code row). The packet does not repeat readiness-006 F-017 (it cites the 2026-12-04T18:36:23Z transition row for sensitive work, not "Latest-handoff") or readiness-006 F-018 (its task order names only the tasks still to run).
Dependencies: SLICE-001 (done 2026-12-06: SPIKE-004 yes, SPIKE-002 yes); the reader's way to main (question 6); I-001's SLICE-002 on the hosted test copy for the hosted parts (question 7)
Not-applicable: RISK-009 - the inventory exception, the lawyer's position and the LP-P7 record are SLICE-007 and SLICE-008, and no real answer leaves a test copy; RISK-015 - test copies send nothing to Anthropic, and the sentence shown is checked for production in SLICE-007; RISK-202 - the production host is not chosen, SPIKE-006 and VER-019's host part are SLICE-008, and test copies hold made-up plans only; RISK-211 - no money record exists before SLICE-004, and this slice's counter rows are per day with no plan reference (FR-013, VER-022); RISK-213 - the planner stays closed in production until SLICE-008, so no production repair step can be needed for it, and the repair runbook steps arrive in SLICE-004 and SLICE-006; ADR-007 - money is SLICE-004; ADR-009 - the rights section is SLICE-003; ADR-010 - the inventory exception is SLICE-007; ADR-011 - the drawing is SLICE-003; ADR-012 - the harm pause is SLICE-006; ADR-013 - daily limits are SLICE-005; RISK-205 - refusal classes and alert (c) are SLICE-005; RISK-210 - harm pauses and corrected-table releases are SLICE-006; RISK-212 - remakes are SLICE-006

## SLICE-003 - A farmer confirms and gets his final design and drawing, and can delete his plan himself
Owning-gate: 5
Links: OUTCOME-001, BR-001, BR-002, BR-003, BR-004, BR-005, BR-008, FR-004, FR-005, FR-006, FR-010, NFR-001, NFR-002, CON-001, CON-004, CON-005, RISK-001, RISK-002, RISK-003, RISK-004, RISK-005, RISK-007, RISK-008, RISK-011, RISK-201, RISK-208, ADR-001, ADR-002, ADR-003, ADR-004, ADR-005, ADR-006, ADR-009, ADR-011, ADR-012, ADR-014
Horizon: next
Order: 3
Actor-outcome: a farmer holding a preliminary plan presses "Confirm this plan" and gets the final design with the full roadmap, the materials list and a printable layout drawing with sizes from the rule numbers only, each carrying the warning, structure note and county note in both languages and no prices; a second press while it is being written shows the busy message; the plan page carries "What we keep" (what is kept, until when, no platform copy after 31 days, the Anthropic sentence for the recorded arrangement) and "Delete my plan now" with a confirm step, which removes the plan at once; komy's count of final designs counts each plan's first final design once and survives deletion.
Includes: Data: plan states preliminary, confirming and final; the confirm choice; the "first final design counted" flag set in the same write that stores it, counter raised right after (flow 12 counting rule, F-010). Drawing: inline SVG drawn by planner code from rule numbers, no image assets from reference images (ADR-011, CON-005, VER-015), measured separately for page weight (NFR-001). The check runs on every final design, including the medicine and dose lists (VER-005 roadmap rule). Privacy: delete-now removes the plan row at once; a request still running for a deleted plan finds no plan and discards its result (flow 6). Running attempt with its 5-minute limit for "confirming", cleared by the next press or the hourly sweep (flow 16, the parts that need no money). Verification: VER-005, VER-010 (final design page and drawing), VER-015, VER-018, VER-026 (final designs, on screen and printable), VER-004 (confirm counts as a visit), VER-006 (delete-now). Rollout and rollback: as SLICE-002; made-up plans only.
Dependencies: SLICE-002
Not-applicable: CON-002 - no integration and no payment path is added, the no-fee check from SLICE-002 keeps scanning planner code; NFR-003 - the hourly deletion and its heartbeat are SLICE-002, delete-now only removes a plan earlier; NFR-004 - links are made as in SLICE-002, unchanged; RISK-009 - no answer leaves a test copy, and the rights section's Anthropic sentence comes from the same arrangement setting as SLICE-002's notice, checked for production in SLICE-007; RISK-010 - delete-now only shortens how long a plan lives, the stores and logs are settled in SLICE-002; RISK-014 - no new store, delete-now uses the planner database of SLICE-002; RISK-202 - the production host is SLICE-008; RISK-203 - final-design requests share SLICE-002's concurrency limit and time budget, and VER-202 is unchanged; RISK-207 - this slice edits no shared file, the routes and tab were placed in SLICE-002; RISK-211 - set-asides arrive with SLICE-004; ADR-007 - the set-aside release at confirm arrives with SLICE-004; ADR-010 - the inventory exception is SLICE-007; ADR-013 - confirms and final designs are not limited daily, and the limits are SLICE-005; ADR-015 - no shared file is edited in this slice; RISK-210 - harm pauses and corrected-table releases are SLICE-006; RISK-212 - remakes are SLICE-006

## SLICE-004 - komy's month never passes KES 25,000, and every waiting farmer's final design stays paid for
Owning-gate: 5
Links: OUTCOME-001, BR-006, FR-006, FR-008, NFR-003, NFR-005, CON-001, CON-004, CON-006, RISK-006, RISK-014, RISK-207, RISK-208, RISK-209, RISK-211, RISK-213, ADR-002, ADR-006, ADR-007, ADR-014, ADR-015
Horizon: next
Order: 4
Actor-outcome: komy sets the exchange rate on his planner page and sees the month's recorded cost and the open holds and set-asides in KES; before Claude is asked for a preliminary plan, the planner keeps back the most that request and its final design could cost, so recorded cost plus everything kept back never passes the KES 25,000 cap; new preliminary plans pause when the next one would not fit and start again next month; a farmer with a preliminary plan can always get his first final design; a stopped or failed request gives back what it should; a rate change re-values every open amount at once; a release that changes the model, price or limits re-sizes untouched set-asides or waits; after a restore of the main database the planner stays closed until the corrective steps are done.
Includes: Data: the one money ledger in the platform database under random references that say nothing about the farmer, month rows, cost entries with the rate used, the rate and its history, the money-settings fingerprint (DEC-017); released ledger entries deleted within about an hour; the planner's platform-database records kept 3 years and then deleted by the daily job (Q-083 a). The one locked step over recorded cost, holds and set-asides (DEC-017, ADR-007); hold, settle, release, carry-over at the month change; recovery of stopped attempts with money (flow 16); hourly money tidy-up; the re-sizing step of flow 17 run as the schema owner beside the migration step; the monthly summary on the 1st with the reminder to check the bill (Q-049); the daily alert while no rate is set. Restore: the planner steps 1 to 6 of design "Rollback" written into the restore runbook and run on a test copy (VER-206 (7)). Prices and most-costs: made-up figures, or the design's estimates until SPIKE-003. Verification: VER-008, VER-206 (all cases, including the restore runbook), VER-207 (4), VER-210, VER-018 (unchanged by money), VER-013. Rollout and rollback: as SLICE-002; reversing the migrations drops counts, ledger and cost records, so a platform backup comes first.
Carries: F-017 (review design-002, low): the refusal while the running process's money-settings fingerprint differs from the recorded one must hold at every admission, not only when a process starts, so an old web process still running after the re-sizing step cannot start a request with set-asides at the old most-cost; VER-210 gains a case where an old process tries to start a request after the step has run and gets the busy message with komy alerted. This takes the stricter of the two readings of the approved design's "production refuses to serve planner requests" and changes no approved behaviour. F-018 (review design-002, low): a process that stops between storing a shown final design and releasing what is left of its set-aside must not leave that money kept back until the plan is deleted; the packet states the order of the two steps and how the left-over set-aside is released by the repairs the design already has (for example, the hourly tidy-up), and VER-206 gains this case, observed as the set-aside released within the tidy-up period. The same case for a held final design shown after a resume is carried into SLICE-006.
Packet-watch: the design's "Rollback" adds planner steps to `docs/runbooks/restore.md`, and I-001's approved design v003 also changes the restore procedure (its reader hold and re-application step), but ADR-015's list of existing files I-002 may change does not name that runbook. Before this slice's packet is cut, the lead settles with komy as architect whether ADR-015 is reopened to add the runbook under the same ordering rule (question 5); the packet must not apply the ordering rule to that file by its own reading. No test at caa931d8 reads the runbooks.
Dependencies: SLICE-002, SLICE-003
Not-applicable: CON-002 - no payment path or payment integration exists, and the no-fee check keeps scanning planner code; RISK-010 - the ledger holds no plan-linked data beyond a random reference, and RISK-211 covers its lifetime; RISK-201 - money records and alerts carry a random reference and amounts only, and SLICE-002's log rules apply unchanged; RISK-202 - the production host is SLICE-008; RISK-203 - no new waiting request is added; RISK-204 - the per-address limit is SLICE-005; RISK-212 - remakes are SLICE-006; ADR-001 - the money step reads no visitor identity, and the module boundary set in SLICE-002 is unchanged; ADR-005 - no new public address and no new token handling; ADR-010 - the inventory exception is SLICE-007; ADR-012 - the harm-pause re-check inside the locked step arrives with SLICE-006; ADR-013 - the overall daily count inside the locked step is SLICE-005

## SLICE-005 - Misuse is limited, and komy is told at once when Claude refuses or too many plans fail
Owning-gate: 5
Links: OUTCOME-001, BR-006, FR-012, FR-018, CON-001, CON-002, CON-003, RISK-006, RISK-012, RISK-204, RISK-205, ADR-001, ADR-004, ADR-006, ADR-007, ADR-013
Horizon: next
Order: 5
Actor-outcome: a farmer who starts a 6th new plan from the same internet address in an EAT day, or the 61st new plan of the day across Kenya, sees the polite daily-limit message and no request is made, while confirms, final designs and earlier plans keep working; komy gets the existing alert at once on the first of each lasting refusal from Claude, and when withheld or not-made plans pass 1 in 4 of a day.
Includes: Limits: the overall 60 checked and counted inside the one locked step (exact); the per-address 5 in web-process memory, keyed by the rightmost `X-Forwarded-For` entry only from the configured trusted front-door address, otherwise the connection's address, never stored or logged (DEC-015, ADR-013); only shown starts count toward 5, failed starts count toward 60 only; a missing forwarded address logs a warning with no address and alerts komy once a day; the Caddy file unchanged. Refusal classes: FR-012's short-failure list exactly, at most one retry within the time budget; every other refusal lasting, never retried, alert (c) on the first of each form, repeated at most once in 6 hours per form (ADR-006). Alerts (a) and (b) by daily share, at most once a day each, through the existing alert function with counts only. Verification: VER-021, VER-030, VER-203 (automated part and the hosted-test-copy part with two real client addresses and a forged header), VER-207 (1) and (5), VER-013. Rollout and rollback: as SLICE-002. The production front-door re-check of VER-203 is SLICE-008 (SPIKE-006).
Dependencies: SLICE-004
Not-applicable: CON-004 - the stand-in produces every refusal form, nothing reaches Anthropic, and the limits store no address; CON-006 - limits and alerts add no payment path, and the no-fee check from SLICE-002 covers planner code; RISK-203 - the concurrency limit and its count were built in SLICE-002; RISK-207 - no shared file is expected to change, and any change outside ADR-015's list stops the slice; RISK-209 - the recorded cost and the bill comparison are SLICE-004; RISK-212 - remakes are SLICE-006; ADR-002 - no new store, the per-address counts stay in memory; ADR-008 - the arrangement and its sentence are unchanged by refusal handling; ADR-010 - the inventory exception is SLICE-007; ADR-012 - the turn-away by harm pause is counted in SLICE-006; ADR-014 - with the switch off nothing is counted, as built in SLICE-002; ADR-015 - no shared file is expected to change; ADR-005 - no new public address and no token handling, the per-address count is keyed by the visitor address only

## SLICE-006 - When a rule may have harmed someone, komy pauses the planner and only re-checked rules reach farmers after the resume
Owning-gate: 5
Links: OUTCOME-001, BR-002, BR-004, FR-010, FR-014, FR-017, CON-001, CON-002, RISK-002, RISK-003, RISK-008, RISK-013, RISK-210, RISK-212, RISK-213, ADR-002, ADR-003, ADR-004, ADR-005, ADR-006, ADR-007, ADR-012, ADR-013, ADR-014
Horizon: next
Order: 6
Actor-outcome: komy records wrong-plan reports and harm reports as counts; from a harm report, no request starts for a new plan, a final design or a remake, while farmers can still open their plans; a request already running ends normally and its passing result is held back; komy records what the checker found; if a table was found wrong, komy cannot resume until a corrected version signed by the right checker and approved by komy is released; on "Resume", every held result that must never be shown is removed before the pause ends; afterwards held results whose versions did not change are shown, shown plans that used a wrong version carry the "used a rule since corrected" notice and are remade at the farmer's next "Open my plan", at most 3 a day per plan; a rule or table version without the right checker's re-check and komy's approval is never used.
Includes: Data: harm-pause records and findings in the platform database (kept 3 years, Q-083 a); held results and their versions, remake-due and notice flags in the planner database. Versions and sign-off: every rule table and word list carries a version and fingerprint, each sign-off record names table, version, fingerprint, checker capacity, check date, written check reference and komy's approval date; a version signed by the wrong checker, or unsigned, is never used (made-up sign-offs on test copies; FR-017, ADR-003). The harm pause re-checked inside the one locked step; the three-step resume with "Finish resume" and the hourly retry (flow 9); held results (flow 12), notices (flow 13), remakes (flow 14) with their running attempt and 5-minute limit; FR-010's once-per-plan count for held final designs. komy's actions keep the platform's form protection and komy check (TB-4). Alerts: pause opened, resume refused, resume not finished. Wordings: the pause, confirm-during-pause and both notice messages from the wording list. Verification: VER-024, VER-029 (automated part), VER-207 (2) and (3), VER-208, VER-209, VER-013. Rollout and rollback: as SLICE-002; a corrected table during a pause is an ordinary release (design "Deployment").
Carries: F-016 (review design-002, low): the approved design compares word-list versions as well as rule-table versions at the resume, so a word-list change during a pause also deletes held results and forces remakes, which FR-014 does not name. This slice keeps the approved design unless komy answers question 2 otherwise; the packet states which reading it builds, and VER-208 covers a word-list-only change during a pause. F-018's held-final-design case (from SLICE-004): a held final design shown after the resume must not leave its set-aside kept back if the process stops between showing and releasing, covered in VER-206 or VER-208.
Dependencies: SLICE-003, SLICE-004
Not-applicable: CON-004 - made-up reports, findings and sign-offs only, nothing reaches Anthropic; RISK-203 - remakes share the 4-call limit built in SLICE-002; RISK-207 - no shared file is edited, komy's planner page and its route exist from SLICE-002; ADR-001 - no identity is read, the module boundary is unchanged; ADR-010 - the inventory exception is SLICE-007; ADR-011 - a remade final design uses SLICE-003's drawing unchanged; ADR-015 - no shared file is edited

## SLICE-007 - Production refuses to open the planner while any launch condition the code can see is broken
Owning-gate: 5
Links: OUTCOME-001, BR-007, BR-009, FR-011, CON-001, CON-003, RISK-009, RISK-015, RISK-206, RISK-207, RISK-208, ADR-002, ADR-003, ADR-006, ADR-008, ADR-009, ADR-010, ADR-014, ADR-015
Horizon: next
Order: 7
Actor-outcome: komy, or whoever runs a production release, sees production refuse to run the planner (and refuse the switch on) when any rule table or word list lacks a matching sign-off by the right checker, the wording list lacks komy's approval, the recorded Anthropic arrangement is not one of the two allowed or its sentence is not approved, a Covered Model is configured, or the planner database reports its recovery archive on; the inventory check accepts Claude outside Kenya only by a recorded exception id, shown as "allowed by exception"; when the arrangement changes, the sentence and the setting change in one release.
Includes: Startup checks with production settings (ADR-003, ADR-008, ADR-014, VER-204 full); the inventory exception path in the ops module and its listing (ADR-010, Q-063: the deploy-files test is not changed); the arrangement setting and the two approved sentence slots (flow 15); the money-settings and wording-list fingerprints refused on mismatch; the NFR-006 set grown to the agreed size and run per language (VER-023), ready for the vet's and komy's review. Verification: VER-204, VER-020 (automated part re-run against both arrangement sentences), VER-023, VER-013, VER-014. Rollout: production with the switch off; the switch can turn on only after SLICE-008's records. Rollback: as SLICE-002; reverting the inventory exception makes the Claude row a problem line again, so the switch must be off first.
Packet-watch: `tests/test_task008_ops.py` at caa931d8 asserts that `deploy/inventory.example.json` passes the Kenya check; the exception path must keep every existing inventory test passing unchanged (CON-001, Q-063).
Dependencies: SLICE-002 to SLICE-006
Not-applicable: CON-004 - no real record or answer is used; CON-002 - no integration is added, and the inventory exception names Claude only (CON-003); RISK-203 - no new waiting request is added; ADR-001 - no identity is read, the module boundary is unchanged; ADR-013 - the production front-door re-check is SLICE-008

## SLICE-008 - Launch: farmers in Kenya use the planner on the live website
Owning-gate: 5
Links: OUTCOME-001, BR-001, BR-002, BR-005, BR-007, BR-008, BR-009, FR-011, FR-017, NFR-002, NFR-006, CON-001, CON-002, CON-003, CON-004, RISK-001, RISK-002, RISK-003, RISK-004, RISK-008, RISK-009, RISK-010, RISK-011, RISK-014, RISK-015, RISK-201, RISK-202, RISK-203, RISK-206, RISK-208, RISK-210, ADR-002, ADR-003, ADR-004, ADR-005, ADR-006, ADR-008, ADR-009, ADR-010, ADR-012, ADR-013, ADR-014, RISK-207, RISK-213, ADR-007
Horizon: later
Order: 8
Actor-outcome: on the day komy turns the production switch on, farmers in Kenya reach the planner from the live front page and get plans built only from the specialists' signed tables and word lists, in the translator's and lawyer's approved words, under Anthropic terms komy accepted, from a planner database on a Kenyan host with no backup, archive or snapshot; komy can judge the target of 20 final designs a month over the first 3 months.
Includes: Outcome and hypotheses only (see "Later"). Records: LP-P1 to LP-P7 (VER-016, VER-017, VER-020 inspection part, VER-028, VER-029 inspection part); SPIKE-003 if not run earlier; SPIKE-006 on the chosen host and VER-019 for every place planner data may sit, including logs and the production front door re-check of VER-203. Not schedulable until the production host is chosen (platform LP-1) and sensitive work is enabled.
Dependencies: SLICE-001 to SLICE-007
Not-applicable: RISK-005 - link handling is unchanged since SLICE-002 and its residual is already accepted; RISK-211 - set-aside lifetimes are verified in SLICE-004; RISK-212 - the remake bound is verified in SLICE-006; ADR-001 - the module boundary is unchanged since SLICE-002; ADR-011 - the drawing is unchanged since SLICE-003, and its fixed texts come from the approved catalogue; ADR-015 - launch changes only the production switch setting, no shared file

## Repository drift
Read-only, at the time of writing (2026-12-06), in the clone
`/home/user/nakuru-poultry-platform` (origin
`https://github.com/solaeg-art/kenya-poultry`, the address MANIFEST.md
records):

- `git ls-remote origin`: remote `main` and `HEAD` are
  92c84b474287759a276fac1188cbcce53afbb25f, the Base-sha of handoff v006;
  local `main` and `origin/main` are the same commit. Since delivery v002
  (written at caa931d8) main gained I-001's SLICE-001 (8888047), the
  sign-in fix (3d70a84, Q-093 A) and two runbook documents (92c84b4); each
  move was assessed packet-only in handoff v006 and touches no outcome,
  constraint or interface in this map.
- The clone's checked-out branch is `t-014-spike002` at
  99b901f48e86c32e3459c080c78f845bc9851cba (working tree clean), not
  `main`; 92c84b4 is its ancestor and `git diff --name-status 92c84b4
  t-014-spike002` lists seven added paths only (the reader under
  `apps/numreader/`, its two sentence files, two new tests and the
  evidence file). For the toolkit's drift check, the clone must have HEAD
  at the packet's Base-sha when the SLICE-002 packet is frozen and
  exported.
- Open, not merged: pull request 13 (`claude/eager-allen-80yv41`,
  f1ca0669d0e26a735c2213808e0f9b3c93c7b325), which komy chose to merge
  before the SLICE-002 packet is frozen (Q-100); its merge moves main, and
  the packet is cut after it. `t-013-spike004` (ca0a38f, SPIKE-004's spike
  build) stays unmerged by design (Q-089 A). `ccr-647dda21-ltic1h`
  (315ec4d, runbook text only) stays outside main's history, as assessed
  before.
- MANIFEST.md "Repository" still records Base-sha caa931d8; the packets
  record their own base. SLICE-002's packet records which I-001 commits its
  base contains (ADR-015's ordering rule).

## Questions for komy
Plain-language questions. Questions 1 to 5 were answered at delivery v001
and are kept here for the record. Question 7 should be answered when komy
approves this map, because option B would change it; question 6 and Q-095
before the SLICE-002 packet.

Answered:
1. Order and first hand-over: Q-084 A (the two tests on their own first, as
   SLICE-001; done).
2. A changed word list during a harm pause: Q-085 A (keep the design; held
   plans are made again).
3. Who works on the internet test server: Q-086 A (komy himself, guided).
4. When the Anthropic account will exist: Q-087 A (any time before
   SLICE-007; estimates until then).
5. The restore instructions: Q-088 A (small ADR-015 reopen before the
   SLICE-004 packet).

New, from SLICE-001's results:

6. **How the number reader reaches the main code** (product owner; before
   the SLICE-002 packet). The reader that passed the Swahili and English
   number test sits on a side branch (`t-014-spike002`), not in the main
   code. It also has three known gaps the planner must close (for example
   it reads "laki moja na tano" as 100,005 instead of 105,000). (A) Keep
   the branch apart; the SLICE-002 work starts from it, closes the three
   gaps and brings the reader into the main code with the first planner
   work (recommended: the reader joins the main code only once its known
   gaps are closed; and the rule "existing tests never change" does not
   lock in a reader we already know needs fixing). (B) Merge the branch
   into the main code now, together with pull request 13 (one move of the
   main code before the packet); the SLICE-002 packet then has to allow
   changes to the reader and its tests explicitly.
7. **The checks on the internet test server** (product owner; when you
   approve this map). Three SLICE-002 checks run on the internet test
   server: the search of its logs for private plan links, the log tests
   with real planner pages, and the "site stays quick" test with real
   planner pages. That server still runs the older code without the blog
   and academy pages. The new code includes them, and you decided for the
   blog and academy work (I-001 Q-080 a) that those pages go on an
   internet server only together with its 7-day log deletion (I-001's
   SLICE-002), which is not built yet. (A) SLICE-002's work on the test
   copies on the team's own machines goes ahead now; the three server
   checks wait until I-001's log deletion is on that server, and SLICE-002
   is finished only when they pass (recommended: no promise is bent, and
   the checks stay in the slice that builds what they check; this map is
   written this way). (B) SLICE-002 finishes on those local checks; the
   three server checks move to SLICE-005's server sitting, which needs the
   server anyway (one sitting less for you, but the map changes again and
   SLICE-003 and SLICE-004 would be built before the server checks).
- **Q-095 (open, architect; before the SLICE-002 packet):** record I-001's
  420-pixel landing rule and its `_styles.html` change as a note for the
  slice that adds the planner link and tab. This map already carries it
  that way in SLICE-002's packet-watch; a "no" changes nothing here.

## Readiness
Ready to freeze for delivery review once `verify-handoff.sh --delivery`
passes. Gate 5 also needs komy's confirmation as delivery representative
(`delivery_feasibility=required`) and as product owner (the order, unchanged
from Q-084 A, and question 7). The Gate 6 packet for SLICE-002 is not
drafted yet. It needs question 6 and Q-095 answered and pull request 13
merged first (Q-100). Then it is cut on the main code at that time, as one
packet with several trace-linked tasks (no task has more than 7 criteria).
It does not repeat readiness-006 F-017 and F-018. Sensitive work is enabled
(header), so once komy approves the packet it can be authorized.
