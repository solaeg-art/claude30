# Delivery map

> Author: delivery slicer. Slices are vertical: each delivers an actor outcome
> or tests a critical assumption end to end, and carries its own data,
> security, observability, migration, rollout, and verification work. Task
> detail exists only for the Now slice, and only in the execution handoff.
> The number of `Horizon: now` slices may not exceed the project WIP limit.
> The product owner orders slices; the delivery representative confirms
> feasibility. This team does not dictate estimates.
>
> Inputs: approved requirements v012
> (sha256:e4247b602d1fe8c577638dadef2d96931ffaf100fb3d6664a5b322f2f6305ef9),
> approved design v002
> (sha256:7a77129f5231f24893b3b7e5516188bb4cfa756c9897a419f9ed73c8c5348c5f),
> decided DEC-002, DEC-003, DEC-006, DEC-007, DEC-008, DEC-010, DEC-011,
> DEC-012, DEC-014, DEC-015, DEC-016 and DEC-017 (DEC-001, DEC-004, DEC-005,
> DEC-009 and DEC-013 are superseded and not used), review design-002 (PASS,
> low findings F-015, F-016, F-017 and F-018, each carried below in the slice
> where it belongs). WIP limit: 1 Now slice (`pex.config`
> `wip_active_slices=1`). Execution repository base:
> caa931d839459d1e98657627053669b0752766c0 (MANIFEST.md); see "Repository
> drift" at the end.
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
> Sensitive profile: `sensitive_workflows=fail-closed`. This map can be
> planned and frozen, but no packet built from it can be authorized for
> handoff to the building team until the project enables sensitive work
> (Design "Rollout", MANIFEST Profile).

## Now
**SLICE-001 - Before any planner is built, the two riskiest assumptions get
a yes or no: the website stays quick for everyone while plans wait for
Claude, and a rule-based reader finds every number in Swahili and English
plan text.**

Why first: komy decided (Q-072 a) that SPIKE-004 and SPIKE-002 are the
building team's first job, with stop-and-return to planning if either fails.
Each one governs a decision the rest of the map rests on: SPIKE-004 governs
DEC-012 (Claude is called inside the farmer's own request, in the existing
web process with threads; ADR-006, VER-202) and SPIKE-002 governs DEC-007
(the fixed rule-based check that reads every number; ADR-004, NFR-006). If
either fails, the fallback (DEC-012 Option B, a new service, which would
change the deploy-files test Q-063 excluded; or DEC-007 Option B, a second
review) needs a new owner decision and changes most later slices. Making
the two tests their own small slice means nothing else is built until both
answers are in, and the first packet stays short enough for komy to read on
the tablet. No planner page, route, link, tab or database reaches any copy
in this slice, apart from the one temporary, test-only waiting address on
the hosted test copy that Q-089 A allows for SPIKE-004.

## Next
Ordered at outcome level. The order is a proposal for komy (product owner)
to confirm; komy as delivery representative confirms feasibility.

2. SLICE-002 - A farmer on a test copy fills the planner form in Swahili or
   English, reads the notice before submitting, gets a checked preliminary
   plan and comes back to it by private link; plans delete themselves 30
   days after the last visit; komy sees counts only.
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
| SLICE-002 to SLICE-008 | SLICE-001 result | DEC-012 and DEC-007 hold only if SPIKE-004 and SPIKE-002 pass | None by design: a "no" is a stop-and-return to planning (Q-072 a). Only the parts that use neither threads nor the number reader (deletion job, link page, komy's counts page) could start, and only after a new owner decision |
| SLICE-001 hosted part | A hosted test copy with made-up data, and someone with access to set the web process's environment there (see question 3) | SPIKE-004 measures sign-in and group-buying pages on the hosted test copy behind the unchanged Caddy file | Run the full-suite part locally at once; the hosted measurement waits only for access. If I-001's SLICE-001 is already merged when the hosted copy is updated, I-001's Q-080 (a) applies to that copy (its reader pages go onto an internet-reachable copy only with I-001's SLICE-002 log deletion); the spike can instead run from a commit without I-001's pages |
| SLICE-002 shared-file edits | I-001's SLICE-001 (exported, not merged at caa931d8) and SLICE-002 (log-age job in the job list) | ADR-015: I-002 adds only its own lines, on top of every I-001 change merged when the packet is cut | ADR-015's ordering rule already decouples: if I-001's change is not merged, I-002 adds its lines to the file as at caa931d8 and whichever merges second keeps the other's lines. The width check with both links is the one stop-and-return |
| SLICE-002 log proof on the hosted copy (SPIKE-005) | I-001's ADR-005 log settings on that copy (5-day journal, no access log) | The design relies on I-001's log rules for "logs never keep the link" | SPIKE-005 inventories the logs as they are; if I-001's SLICE-002 is not yet on the copy, the inventory records that and VER-019's log-keeping part moves with I-001's SLICE-002, at the latest to SLICE-008 |
| SLICE-003 | SLICE-002 | Confirm, final design and rights extend the plan page and plan states SLICE-002 builds | None needed |
| SLICE-004 | SLICE-002, SLICE-003 | Holds and set-asides wrap the preliminary and final-design requests | Could start after SLICE-002 alone if the final-design set-aside release is added when SLICE-003 lands; kept in order to avoid re-work |
| SLICE-004 money settings | SPIKE-003 (real cost and time per request; needs komy's Anthropic organization and a spike key, question 4) | Most-costs, the backstop value and the time budget | Build and verify with made-up prices and the design's estimated most-costs; real figures enter later through flow 17's re-sizing step, at the latest in SLICE-007 |
| SLICE-004 restore runbook | Question 5 (ADR-015 file list) | The design adds planner steps to `docs/runbooks/restore.md`, which ADR-015's list does not name and I-001 also changes | Keep the planner's restore steps in a runbook of their own that the restore runbook does not need to mention: possible, but komy following the restore runbook could miss them, so the recommended way is the small ADR-015 reopen |
| SLICE-005 | SLICE-004 | The overall daily count of 60 is checked inside the one locked step | The per-address limit and the alerts do not need the locked step and could ship first if the order changes |
| SLICE-006 | SLICE-003, SLICE-004 | Held final designs, set-asides during a pause, and the harm-pause re-check inside the locked step | None: the harm pause is defined over money and final designs |
| SLICE-006 resume reading | Answer to question 2 (F-016) | The approved design compares word-list versions at the resume; FR-014 names only rules and tables | komy's answer picks among options; until then the approved design stands |
| SLICE-007 | SLICE-002 to SLICE-006 | Startup checks cover every rule table, word list, wording list, arrangement and money setting the earlier slices introduce | A check can ship with the slice that introduces its item; SLICE-007 then only completes the set |
| SLICE-008 | SLICE-001 to SLICE-007; LP-P1 to LP-P7; production host (LP-1); SPIKE-006; enabling sensitive work | VER-028 needs every record; VER-019 and VER-203 need the real host | None: launch is the integration point by definition |

## SLICE-001 - Before any planner is built, the two riskiest assumptions get a yes or no
Owning-gate: 5
Links: OUTCOME-001, FR-003, NFR-002, NFR-006, CON-001, CON-004, RISK-003, RISK-012, RISK-203, RISK-208, ADR-004, ADR-006
Horizon: now
Order: 1
Actor-outcome: komy (as architect) and the building team know, from recorded evidence, (1) SPIKE-004: with the web process given threads and a longer timeout through environment settings only (compose file and deploy-files tests unchanged), the full existing test suite passes unchanged, and on the hosted test copy sign-in and group-buying pages answer within 2 seconds while 4 made-up planner requests wait on a stand-in that delays 60 seconds and a fifth gets the busy message; (2) SPIKE-002: over at least 100 made-up plan sentences per language with numbers in figures, words, mixed forms and amount words ("mia tatu na hamsini", "5 hundred", "mia 5", "half", "nusu"), a rule-based reader finds and values every number, and finds no number in at least 50 number-free sentences. Each spike ends with a written yes or no.
Includes: Verification: VER-202 (both parts), VER-013 (full existing suite and build checks under the thread settings, compared with caa931d8), SPIKE-002's sentence set and result (the feasibility part of NFR-006 and VER-003's number forms). Data: made-up sentences, made-up requests and a stand-in AI only; nothing is sent to Anthropic and no key exists on any copy (CON-004, VER-205's rule). Security and privacy: no planner page, route, link, tab or database on any copy, except one temporary, test-only waiting address for SPIKE-004's hosted measurement (VER-202), allowed by Q-089 A: on the hosted test copy only, switched on by a setting there, keeping no data, contacting nothing outside, linked from nowhere, never merged to main, and removed when the copy is put back; no change to Caddy, the compose file, the database-roles script or any existing setting other than the web process's thread and timeout values in its environment. Observability: the spike results, timings and suite comparison recorded as evidence. Rollout: thread settings only on the copies used for the spike; whether they stay is decided with SLICE-002. Rollback: remove the environment values. Stop-and-return (Q-072 a): if SPIKE-004 fails, building stops and the work returns to planning for DEC-012's fallback, which needs a new sponsor answer (Q-063 excluded deploy-file changes); if SPIKE-002 fails, building stops and returns to planning for DEC-007 Option B (a second review). A failed spike is not worked around inside the slice.
Packet-watch: the gunicorn command in `deploy/server/compose.yaml` at caa931d8 fixes `--workers 2` and no threads; SPIKE-004 must reach the thread and timeout values without changing that file or `tests/test_server_deploy_files.py` (design "Deployment"). If it cannot, that is a SPIKE-004 "no".
Dependencies: none
Not-applicable: CON-002 - the spike adds no integration of any kind; RISK-007 - the medicine, vaccine and dose word lists are built in SLICE-002, this spike reads numbers only; RISK-205 - refusal classes and their alerts are SLICE-005; RISK-207 - the spike edits none of the files I-001 also changes; ADR-001 - no planner module exists yet; ADR-002 - no planner database exists yet; ADR-010 - the inventory exception is SLICE-007; ADR-013 - daily limits are SLICE-005; ADR-014 - no planner address exists yet, so there is nothing to switch; ADR-015 - no shared file is edited, the thread values live in the process environment

## SLICE-002 - A farmer on a test copy gets a checked preliminary plan and returns by private link
Owning-gate: 5
Links: OUTCOME-001, BR-001, BR-002, BR-003, BR-005, BR-008, FR-001, FR-002, FR-003, FR-004, FR-006, FR-007, FR-009, FR-011, FR-013, FR-015, FR-016, NFR-001, NFR-002, NFR-003, NFR-004, NFR-006, CON-001, CON-002, CON-003, CON-004, CON-005, CON-006, RISK-001, RISK-002, RISK-003, RISK-004, RISK-005, RISK-007, RISK-008, RISK-010, RISK-011, RISK-012, RISK-013, RISK-014, RISK-201, RISK-203, RISK-206, RISK-207, RISK-208, ADR-001, ADR-002, ADR-003, ADR-004, ADR-005, ADR-006, ADR-008, ADR-014, ADR-015
Horizon: next
Order: 2
Actor-outcome: a farmer with no account, on a phone, opens the "Farm planner" link on a test copy's front page (signed-in roles from the new tab), lands on the Swahili form with a link to English, fills the twelve fixed-choice fields with no free text, reads the notice block above the submit button, submits, and gets a preliminary plan whose every number comes from the rule tables, with Claude's words (the AI stand-in on test copies) checked before he sees them, the warning in both languages, the structure note and the county note; inputs that do not fit get a plain message and no plan; a plan that fails the check is never shown; he keeps a private link, and opening it shows a light page with "Open my plan" and "Open for help"; only "Open my plan" moves the last-visit clock; an unknown or deleted link shows the same "expired" page; 30 days after the last visit the plan is gone; komy sees daily and monthly counts only, never a plan.
Includes: Data: new planner module; the separate planner database (on test copies a second database in the existing database container, created by a planner command as the existing schema owner, so the compose file, the database-roles script and both deploy-files tests stay unchanged; ADR-002); platform-database counter rows by additive migrations; plans hold only allowed inputs, rule outputs, result text with the table versions used, the token hash and the clock; no identity read (ADR-001, TB-3). Rules: rule-table loader with versioned, fingerprinted made-up tables marked unchecked, shown with the "approximate" label on test copies only (ADR-003, VER-016 test-copy part); FR-015 and FR-016 choices including each "not sure". The check: reply layout with number slots, the number reader from SLICE-001, made-up word lists (medicine, vaccine product, dose, diagnosis, structural, siting-distance, warmth-method) and the money-path pattern by reference; the NFR-006 test set in the build at a starting size, failing the build when it fails (ADR-004, VER-023 automated part). Claude client: one client, Anthropic only, allowed fields only, stand-in on every test copy, no key on any test copy, client retries off, concurrency limit of 4 with the busy message, 90-second time budget, thread settings from SLICE-001 (ADR-006, VER-007, VER-205, VER-011). Form token claimed once by a unique insert before any call (flow 2b; F-007). Privacy and security: no cookie set on planner pages; form protection switched off only on the public planner POST addresses; the token only in POST bodies, never in an address after the link page; 256-bit token, hash only stored (NFR-004, VER-012); the log redaction filter; SPIKE-005's log inventory on the hosted test copy (ADR-005, VER-201). Notice: the form's notice block from the wording list, with the Anthropic sentence chosen by the recorded arrangement setting (ADR-008; the production refusal of a mismatch is SLICE-007). Deletion: hourly worker job deletes plans whose last visit is over 30 days old, runs whatever the production switch state, records its run, and the existing heartbeat alerts after 3 hours (FR-006, NFR-003, VER-006). Counts: requested, withheld, not made, invalid inputs (FR-012's counts; its alerts are SLICE-005). komy's planner page: counts only, behind the existing back-office sign-in, second factor and komy check (FR-013, VER-022). Front page and menu: the "Farm planner" link and one tab per role, written as ADR-015 states, with I-001's AC7 width check repeated at 360, 600, 800 and 1280 CSS pixels with both links present. Production switch (DEC-016, ADR-014): off by default; while off, every planner address, GET or POST, answers the one 200 "not available" page and no link or tab is shown; the jobs and heartbeat run in every switch state (VER-204 switch part). Wordings: made-up two-language wording list entries for this slice's messages, unapproved on test copies. Observability: plan time as a duration histogram with no plan id; warnings never hold an input, token or address. Verification: VER-001, VER-002, VER-003, VER-004, VER-006, VER-007, VER-009, VER-010 (form and plan page), VER-011, VER-012, VER-013, VER-014, VER-020 (automated part), VER-022, VER-023 (automated part), VER-025, VER-026 (preliminary plans), VER-027, VER-201, VER-202 (with real planner pages), VER-204 (switch-off part), VER-205. Rollout: same image on every copy; test copies run with the switch on; production receives this release with the switch off and cannot open the planner, because the startup checks that allow the switch on arrive in SLICE-007 (fail closed). Rollback: redeploy the previous image; new tables stay unused; dropping the test copies' planner database loses only made-up plans.
Carries: F-015 (review design-002, low): with the switch on, a path that starts like a plan link but does not match it (characters added after the final slash, an unknown language segment) must not put the token in any log line, and an unhandled error on a planner address must not send the token or the farmer's answers in any error email. The packet chooses how (one fixed 200 page for every path under the planner prefixes, or a redaction filter that removes any token-shaped value from any planner path; for email, excluding planner request bodies from error reports, or relying on no admin email address being configured in any settings file, recorded in task evidence; a read-only search of `config/` at caa931d8 finds no `ADMINS` setting, and that fact must be re-checked at the packet's base). Either way VER-201 and SPIKE-005's inventory gain both cases: malformed plan-link paths and a forced server error on a planner POST, each searched for the made-up token and answers.
Packet-watch: existing tests that assert the exact front page or menu (for example `tests/test_front_page.py`) must pass unchanged; if the link or tab cannot be added without changing one, the packet must say explicitly whether that test may change (CON-001), or the slice stops. If the width check with both links fails, building stops and returns to planning (ADR-015).
Dependencies: SLICE-001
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
Read-only, at the time of writing (2026-12-01):

- `git -C /home/user/nakuru-poultry-platform rev-parse HEAD` =
  caa931d839459d1e98657627053669b0752766c0, on `main`, working tree clean;
  `origin/main` is the same commit. `git diff --name-only caa931d8 HEAD` is
  empty: no drift against the base.
- Branch `ccr-647dda21-ltic1h` (local and remote) is one commit after the
  base (315ec4d183cbc7462bb1879853dd63a9d5f98ce9, "Runbooks: the repository
  is now solaeg-art/kenya-poultry"). It is not the base, was assessed
  packet-only for I-001 at its Gate 5, and touches nothing in this map.
- The clone's `origin` still points at
  `solaeg-art/nakuru-poultry-platform`, while MANIFEST.md records
  `https://github.com/solaeg-art/kenya-poultry` (the branch commit above
  says the repository was renamed). Packet-only: Gate 6 records the
  address it uses and why, as I-001's packet did.
- I-001's SLICE-001 packet is exported but not merged; HEAD holds none of
  I-001's edits to the shared files. ADR-015's ordering rule covers either
  order; SLICE-002's packet records which I-001 commits its base contains.

## Questions for komy
Plain-language questions found while slicing. None blocks freezing this
map; each names the slice it must be answered before.

1. **Order and first hand-over** (product owner; before the SLICE-001
   packet). The building team's first job is the two tests you chose in
   Q-072. (A) Hand them over on their own first, as a small job with a yes
   or no answer, then the rest in the order above (recommended: nothing is
   built that a "no" would throw away, and the first packet is short).
   (B) Put the two tests at the start of the first planner slice (fewer
   hand-overs, but a bigger first packet, and a "no" stops it half-way).
2. **A changed word list during a harm pause** (risk-owner; before the
   SLICE-006 packet; review finding F-016). While the planner is paused,
   the lists the automatic check uses (for example medicine names) might
   be updated. The approved design then throws away every held-back plan
   and makes it again with a new AI request, although your requirement
   only says this when a rule table changed. (A) Keep it as designed: a
   changed list also means "make it again" (recommended: safest, a rare
   case, about KES 8 per plan made again, and no change to the design).
   (B) Only a changed rule table means "make it again", as the requirement
   says; a held plan is shown even if it was checked against the old list.
   (C) Re-run the automatic check on the held plan with the new lists, with
   no new AI request (needs a small design change, back to the design
   step).
3. **Who can put the test on your internet test server** (sponsor; before
   the SLICE-001 packet). Part of the first test, and later tests in
   SLICE-002 and SLICE-005, must run on the hosted test copy (the test
   server on the internet), including a change to its settings file. (A)
   You yourself, with an AI building session guiding you step by step from
   the tablet (recommended, the same way you answered Q-082 for the live
   server). (B) A helper you name. (C) Nobody yet: the team runs the
   local part now and the hosted part waits.
4. **When your Anthropic account will exist** (sponsor; before SLICE-007).
   SPIKE-003 measures the real cost and time of a plan with made-up answers
   and a short-lived test key on your Anthropic account. (A) Any time
   before SLICE-007; until then the money slice uses the design's estimated
   costs, and the real figures are put in later by the safe re-sizing step
   (recommended). (B) Before SLICE-004, so the money slice starts with real
   figures (needs the account and terms earlier).

5. **The restore instructions are shared with the blog and academy work**
   (architect; before the SLICE-004 packet). The design adds planner steps
   to the platform's "restore from backup" instructions, and the blog and
   academy work also changes those instructions, but the approved rule on
   shared files (ADR-015) does not list that document. (A) Reopen that
   rule briefly to add the document, with the same "each adds only its own
   lines" order (recommended: small, and nothing is left to guesswork).
   (B) Keep the planner's restore steps in a separate document (no reopen,
   but you might miss them on a stressful restore day).

## Readiness
Ready to freeze for delivery review once `verify-handoff.sh --delivery`
passes. Gate 5 also needs komy's confirmation as delivery representative
(`delivery_feasibility=required`) and his ordering as product owner
(question 1). Under `sensitive_workflows=fail-closed`, the Gate 6 packet for
SLICE-001 can be written and reviewed, but not authorized for handoff until
the project enables sensitive work.
