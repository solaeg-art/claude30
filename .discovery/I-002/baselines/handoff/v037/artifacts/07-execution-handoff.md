# Execution handoff packet

> Author: delivery slicer. Covers the Now slice only. This is a contract, not
> implementation micromanagement: fix outcomes, constraints, interfaces, and
> accepted decisions; never prescribe source files, classes, algorithms, or
> estimates unless an approved ADR makes them contractual. The execution
> planner owns file scope. One task has 1 to 7 acceptance criteria; split a
> larger slice into several trace-linked tasks.
>
> Draft for the next handoff freeze after v036 (2026-12-11), SLICE-009 of
> delivery v009 (same slices as v007 and v008, citing design v015).
> History:
> - v033 was withdrawn.
> - v034 was reviewed NOT READY (readiness-030).
> - v035 answered that review and was reviewed READY (readiness-031), but
>   komy declined it as written (Q-176). His only change: no waiting for
>   I-001's day-8 sitting. Code joins main as each task passes, SLICE-009
>   goes onto the hosted test copy in one sitting as soon as it is built
>   and checked, I-001's 2026-12-11 run is void, and a new I-001 day 0
>   follows the deploy.
> - v036 carried Q-176 (Clean-tree-policy, S4, S7, Task order, the Rollout
>   lines, TASK-024) and was reviewed NOT READY (readiness-032).
>
> This draft answers readiness-032 with komy's Q-177:
> - F-104: a lead-owned hosted-copy hold. Nobody updates the hosted copy
>   from main until TASK-024. Stop S11.
> - F-105: komy reads each task's new Swahili lines before that task
>   merges (TASK-019 AC7, TASK-020 AC4, TASK-021 AC7, TASK-022 AC7).
> - F-106: the delivery v009 parent and its approval are stated.
> - F-107: the sponsor's allowance and the stay-on decision are cited to
>   the Q-177 receipt.
>
> It also carries the readiness-030 answers:
> - F-097: the one allowed change to `tests/test_planner_link.py`, built on
>   design v015;
> - F-098: a suite and kept-test criterion at every task head;
> - F-099: criteria for the table-gap path and for the form's fixed texts
>   and notice;
> - F-100: CON-006, VER-004 and VER-012 traced, and partial verification
>   citations named as partial;
> - F-101: this preface;
> - F-102: RISK-207 shown as linked but not residual;
> - F-103: the kept tests' answer keys stated as constraints.
>
> To keep each task within 7 criteria, v034's TASK-019 and TASK-020 are
> split, so the slice now has TASK-017 to TASK-024. Handoff v032 (SLICE-002)
> is invalidated. Its tasks, TASK-001 to TASK-016, belong to earlier approved
> packets, are done, and are not listed or run again here (building records
> `.agent-pipeline/tasks/T-012.md` to `T-034.md`).

## Packet
Initiative: I-002
Requirements-baseline: v026 sha256:18ebe37a26c54b3a94bb2d859ed63db6f924f6ca21620acf99e66bd90a15478c
Design-baseline: v015 sha256:cddb973923350431642542fd85db554e47b63685770f1c9f141c3b511b40c9bd
Delivery-baseline: v009 sha256:a572feaae4d6bbab31a3eefd240d19d3bd75464052abf535479721ae3074fa04
Slice: SLICE-009
Repository: /home/user/nakuru-poultry-platform
Target-branch: main
Base-sha: 1756d3c5e3c9eb47913f6513d4eab1c386cfd8ad
Clean-tree-policy: execution starts from a clean tree with HEAD at Base-sha (read-only on 2026-12-11: HEAD, local main and origin/main are 1756d3c, working tree clean). Each task starts from main as left by the previous task's merge, in task order. **Each of TASK-017 to TASK-023 merges to main as soon as it passes its review and tests, with CI green at its own head** (komy, Q-176, which replaces Q-175's "join after day 8"). Before each task merges, komy has read any new Swahili lines it adds (Q-177). **Hosted-copy hold (lead-owned condition, Q-177):** from the start of TASK-017 until TASK-024's guided sitting, nobody updates the hosted test copy from main. That includes I-001's work, platform fixes, repeated sittings and anyone else. The lead holds this condition and checks it before each merge and before TASK-024. TASK-024 starts once TASK-023 has merged and every task's Swahili reading is recorded. There is no I-001 day-8 precondition.
Prohibited-paths: everything outside these allowed areas: (a) the planner module `apps/planner/`, including new migrations (existing migration files stay byte-identical); (b) the planner's own page templates under `templates/planner/`, except `_front_link.html`, `_marker.html` and `_tab.html`, which stay byte-identical (ADR-015, VER-211); (c) planner test files only as "Planner tests at the base" below allows, plus new planner test files and fixtures; (d) new evidence files under `docs/evidence/` for TASK-017 to TASK-024. Prohibited in particular: `templates/web/`, `config/` (settings and URLs included), `apps/core/` (the job list included), `apps/ops/`, `deploy/`, `docs/runbooks/`, dependency files, CI configuration, and every test file or line not named below as removable or changeable.
Agent-toolkit-version: v1.0.2
Agent-toolkit-commit: 2db06e7f2ed25721f86de3aa95561f166d9c67c8
Build-test-constraints: the platform stack as at Base-sha (Django 5.2, PostgreSQL 16 with the planner's second database in the same server on test copies and in CI, gunicorn). No new runtime or test dependency. No network in any test. Both AI stand-ins are on, and no AI key exists in any test setting (VER-205). The build's automatic test run keeps the planner switch at its default, off (Q-103 A); the planner's own tests switch it on. Money uses exact decimals. The existing no-fee and money-path build checks run unchanged over the planner's code and fixed texts (CON-002, CON-006). Base CI: 1211 passed, 5 skipped on the identical tree 2217212 (run 48574077680); the lead confirms main's own run on 1756d3c before freezing.
Handoff-consumption: git-reference

## Blocking questions
none

## Accepted non-blocking uncertainties
- **Q-175 (komy, 2026-12-11, delivery v007 approval).** Slice order as approved, with the drawing sample (SPIKE-010) starting SLICE-010. Its "join after day 8" answer is replaced by Q-176 (next item). Paid test accounts are set up just before they are needed (none is needed for this slice). The restore-guide design addition comes before SLICE-011's packet. The "and not already withdrawn" tidy-up goes into SLICE-014. Nothing in this packet depends on the last two.
- **Q-176 (komy, 2026-12-11, at the handoff v035 approval): "install the planner and dont wait for 8 days".** Gate 5 was reopened at 2026-12-11T18:50:17Z. komy confirmed:
  - the current I-001 8-day test (day 0 2026-12-11, T-025 paused) is stopped, and that run is void;
  - code joins main as each task passes;
  - SLICE-009 goes onto the hosted test copy in ONE guided sitting (TASK-024) as soon as it is built and checked;
  - a new I-001 8-day test, including the new planner, follows that deploy. I-001 is re-planned separately, not in this packet.

  TASK-017 to TASK-023 never touch the hosted test copy. Only TASK-024 does. Because main holds a partly built planner between TASK-019's merge and TASK-023's, komy also decided (Q-177, "No test-copy updates") that nobody updates the hosted copy from main until TASK-024. This is the lead-owned hosted-copy hold in Clean-tree-policy, with its stop S11. TASK-024 records that I-001's 2026-12-11 day-0 run is void and that a new I-001 day 0 follows the deploy.
- **The one changed line in a kept test (readiness-030 F-097, design v015).** komy chose to allow only the single assertion `"<svg" in opened` in `tests/test_planner_link.py` (line 200 at Base-sha) to change. Design v015 records the exception in VER-219's method, RISK-223's treatment, ADR-018 and "Order of edits to shared files".
  - What the assertion checked: that a drawing was shown on the plan page reopened by "Open my plan".
  - What replaces it, in TASK-019: on the same line, the reopened step 1 page still shows the warning and shows no drawing, because step 1 has no drawing (design flow 2 (i)).
  - What covers the drawing: SLICE-010's drawing test under VER-034, which checks the drawing on step 2. SLICE-010's packet names that test.
  - Every other line of that file, and every other kept test file, stays byte-identical.
  - Every kept test file was read at Base-sha for other old-page assumptions. The ones found are constraints under "Planner tests at the base" (F-103).
- **The shared test helper.** The kept tests build their plans through `tests/planner_plan_fixtures.py`. It may be rewritten to the new answer shape, keeping every fixture name and answer key the kept tests use (see the constraints below). This follows VER-219 as written in design v015, which governs test files, not the helper.
- **The hosted test copy stays public after TASK-024.** komy confirmed (Q-177, "Confirm: Yes to both (Recommended)", receipt user-turn:2026-12-11/Half-built: No test-copy updates (Recommended). Swahili: Before each piece joins (Recommended). Confirm: Yes to both (Recommended)) that his v018 decision still holds for the new form, which takes the exact typed budget: the planner is on with no end date, and the made-up-data-only rule does not hold for the planner while it is on. Until TASK-024, the copy keeps running 1756d3c with the old planner on.
- **Wording.** Every new farmer-facing line comes from the wording list. Each is made up and marked unapproved on test copies, in English and Swahili. In each task that adds a new Swahili line, before that task merges, komy (or a Swahili speaker he trusts) reads every new Swahili line of that task and records that it reads naturally and says the same as the English (the Q-090 practice; Q-177 "Before each piece joins"; delivery v009 "reads before merge"). TASK-019 AC7 and TASK-020 AC4 cover the two tasks expected to add lines. TASK-021 AC7 and TASK-022 AC7 cover any lines those tasks add, or record that none were added. TASK-017, TASK-018 and TASK-023 are expected to add none, and a Swahili line in one of them needs the same reading before merge (S11). With the hosted-copy hold, no line reaches a farmer before TASK-024. The formal approval of the whole list (Q-070), the translator's texts and the lawyer's checks (LP-P3, LP-P4, VER-017's pre-launch review) come before launch (SLICE-015, SLICE-016), not here.
- **Tables.** Every table value on test copies is made up, with a made-up source record and a made-up approval, marked unchecked (ADR-003, CON-004). The real published values with komy's records are SLICE-015's. The refusal of a version without komy's record (VER-029's main case) and production startup refusal (VER-204) are SLICE-014 and SLICE-015.
- **Answers built as approved.** The design builds Q-164 (a) (ready-to-lay lag 0 weeks), Q-165 (a) and (b) (dip sentence with the one dipping case named; restock line as a deadline) and Q-166 (the read-through record, not used here). Q-167 (labels inside pictures) does not apply to this slice.
- **Q-025 (open, non-blocking).** NFR-002's 60 seconds is measured and reported (TASK-023 AC7), not used as a stop.
- **What this slice does not build, and must not build ahead of its slice:**
  - Confirm and step 2, the comparison, the roadmap and our drawing (SLICE-010);
  - the Claude pot (SLICE-011);
  - pictures, the status record and the inventory exception (SLICE-012);
  - daily limits and alerts (a) to (c) (SLICE-013);
  - the harm pause and remakes (SLICE-014);
  - production startup checks (SLICE-015).

  Where design flow 2 orders a step that belongs to one of these (the fast turn-aways other than the four-call limit, the locked step, the settle of pot entries), that step is absent here and the remaining steps keep design order. The step 1 page shows no Confirm button yet. The notice keeps its Anthropic sentence; its picture-company line arrives with SLICE-012.
- **Sensitive workflows** are enabled without the toolkit's live acceptance run. komy accepted this as risk-owner (Q-097). This packet records no acceptance of its own.
- **Delivery baseline.** The parent is delivery v009 (sha256:a572feaae4d6bbab31a3eefd240d19d3bd75464052abf535479721ae3074fa04), approved by komy at 2026-12-11T18:53:16Z. It has the same slices as v007 and v008, with SLICE-009's timing as Q-176 sets it.

## Approvals and residual-risk acceptance
- requirements/v026 sha256:18ebe37a26c54b3a94bb2d859ed63db6f924f6ca21620acf99e66bd90a15478c: approved by komy (product-owner) on 2026-12-11T17:28:08Z.
- design/v015 sha256:cddb973923350431642542fd85db554e47b63685770f1c9f141c3b511b40c9bd: approved by komy (architect, risk-owner, data-owner) on 2026-12-11T18:14:50Z (receipt user-turn:2026-12-11/Design v15: Approve and accept (Recommended)), with RISK-223 accepted in its v015 wording. Design v014 (sha256:5c5f139a85cadd4d4fc075a974ec4ef93c844f88c9538d55ae8df5a7559e2923, approved 2026-12-11T17:43:31Z) was invalidated by the one-item reopen.
- delivery/v007 sha256:4e54f359c74b9a30a58cc2912a466a83d756baff9d7b086c8186c2258d271e1d: approved by komy (product-owner, delivery-rep) on 2026-12-11T17:56:10Z (receipt user-turn:2026-12-11/Plan: Approve, doable (Recommended)). Superseded by delivery/v008 sha256:38d7dad6c53f95a78d85bda1e334d66b99005f5c06da4ad41b6076143bb0e8b2, same slices, citing design v015, approved by komy (product-owner, delivery-rep) on 2026-12-11 (receipt user-turn:2026-12-11/Plan v8: Approve, doable (Recommended)), then invalidated by the Q-176 reopen.
- delivery/v009 sha256:a572feaae4d6bbab31a3eefd240d19d3bd75464052abf535479721ae3074fa04: approved by komy (product-owner, delivery-rep) on 2026-12-11T18:53:16Z (receipt user-turn:2026-12-11/Plan v9: Approve, doable (Recommended)). Same slices, Q-176 timing. This is the packet's Delivery-baseline.
- **Sponsor's allowance (CON-001, ADR-018, DEC-025).** komy gave his allowance as sponsor on 2026-12-11. It was first noted in the Q-176 row and re-confirmed as sponsor in Q-177 ("Confirm: Yes to both (Recommended)": "as sponsor komy allows the listed planner test removals and changes including the one svg line"), receipt user-turn:2026-12-11/Half-built: No test-copy updates (Recommended). Swahili: Before each piece joins (Recommended). Confirm: Yes to both (Recommended). It covers the removals and changes listed under "Planner tests at the base", and the single `"<svg" in opened` assertion in `tests/test_planner_link.py`. Any test change beyond that list needs a new allowance.

Residual risks accepted by komy as risk-owner (MANIFEST.md "Risks", 2026-12-11, for their current wording) and linked to this slice: RISK-001, RISK-002, RISK-003, RISK-004, RISK-005, RISK-007, RISK-010, RISK-011, RISK-012, RISK-013, RISK-014, RISK-016, RISK-019, RISK-201, RISK-203, RISK-208, RISK-219, RISK-220, RISK-223, RISK-224. RISK-207 is linked by TASK-023 as a risk the work must keep closed. It has no residual (design "Residual: no") and no acceptance row, and none is claimed. Execution never accepts a risk.

## Change control
Material requirement or design changes found during execution return to the owning gate through the pre-execution lead (`pex.sh reject` / `pex.sh invalidate`). Execution never absorbs them silently.

### Stop-and-return conditions
Execution stops the affected task and reports to the pre-execution lead, with the evidence, without working around it, when any of these occurs:

- S1 (CON-001, VER-013): any test or build check present at Base-sha fails, or would pass only by changing a file or line that "Planner tests at the base" does not allow to change.
- S2 (ADR-017, VER-214, VER-215): a requirements fixture's month-by-month figures, lines or pinned values cannot be reproduced exactly by a count that follows ADR-017 as written; or the approved made-up tables fail the case-order test. No fixture value, expected line or tolerance may be changed to make it pass.
- S3 (FR-003, NFR-006): the rebuilt NFR-006 set shows any bad text shown, or more than 1 good text in 10 withheld, in either language. The lead takes this to komy as risk-owner. No text is removed from the set and no threshold is relaxed.
- S4 (Q-176): a task other than TASK-024 would deploy to the hosted test copy or change one of its settings, or a task would merge to main before it has passed its own review and tests, or out of task order. A task would merge before komy's reading of its new Swahili lines is recorded. TASK-024 would start before TASK-023 has merged and every task's reading is recorded.
- S5: any new runtime or test dependency, new permission, outside service or outbound connection is needed, or any change to a prohibited path (shared templates and styles, URLs, settings, the job list, the ops module, deploy files, runbooks).
- S6 (CON-004): any step needs real data, or a copy the team builds or tests on is found to hold data that is not made up. Exception: plans visitors enter on the hosted test copy while the planner is on (komy's v018 decision). They are not touched and are not S6.
- S7: before any task starts, and before TASK-024's sitting, `pex.sh check-drift I-002` reports that main has moved from Base-sha by anything other than this packet's own merges, made task by task as each passes (Q-176). A merge from I-001 or from outside this packet counts as drift. Reject to readiness rework; the slicer assesses the changed paths. Never substitute a SHA.
- S8 (hosted measurement validity, not a failure): the hosted test copy or komy is not available for TASK-024. Report to the lead; nothing else is affected.
- S9: the approved design does not say something a criterion needs, and no delegated choice covers it. Ask through the lead; do not guess.
- S10 (VER-219, RISK-223): a kept test file can pass only by changing a line other than the one allowed `"<svg" in opened` assertion, or a new count, column, answer key or wording would change what a kept test asserts.
- S11 (Q-177, hosted-copy hold): between the start of TASK-017 and TASK-024's sitting, anyone (I-001, a platform fix, anyone else) needs to update the hosted test copy from main, or it is found to have been updated. Execution stops and reports to the lead, and komy decides, for example by switching the planner off first. The same stop applies if a task other than TASK-019 to TASK-022 adds a Swahili line without a recorded reading.

### Planner tests at the base (CON-001, ADR-018, VER-219)
Read-only at Base-sha 1756d3c. ADR-018 requires each removed or changed planner test to be named, with the property it checked and the test that now covers that property. The packet names the files and properties below. The evidence of the task that makes each change names the covering test, test by test.

- **Kept, byte-identical, must pass at every task head:**
  - `tests/test_planner_link.py` (link, light page, visits, previews, expired page, 100,000 made-up links: this file carries VER-004 and VER-012), with the single exception below;
  - `tests/test_planner_logs.py` (log redaction, malformed paths, error email);
  - `tests/test_planner_cookieless.py` (no cookie, identity never read);
  - `tests/test_planner_job.py` (hourly deletion and stopped attempts);
  - `tests/test_planner_rights.py` (router and database grants);
  - `tests/test_planner_concurrency.py` (four-call limit and outcome counts);
  - `tests/test_planner_threads.py`, `tests/test_planner_switch.py`, `tests/test_planner_db_error_log.py`, `tests/test_planner_migration_check.py` and `tests/test_planner_styles.py`;
  - the three `tests/test_numreader_*.py` files;
  - every test outside the planner.
- **The one allowed change in a kept file (design v015, VER-219):** in `tests/test_planner_link.py`, only the assertion `"<svg" in opened` (line 200 at Base-sha, in `test_open_my_plan_shows_the_plan_and_open_for_help_shows_what_the_farmer_sees`) may change. It checked that a drawing showed on the reopened plan page. It becomes a check that the reopened step 1 page shows no drawing, and the warning check on the same line stays. Its successor for the drawing is SLICE-010's drawing test under VER-034. No other line of the file may change (TASK-019 AC5).
- **Constraints the kept tests put on the new form and helper (F-103), found by reading every kept file at Base-sha:**
  - The helper keeps the fixture name `fr002_example`, used by the link, logs, concurrency, threads, switch, job and rights tests. It yields a valid new-shape answer set that makes a plan.
  - That answer set keeps the answer keys `county` and `layers`. `tests/test_planner_logs.py` reads `VALUES["county"]` and `VALUES["layers"]`. So the form's county field and its layer-number field keep those names.
  - `tests/test_planner_logs.py` posts `"layers": "9999999"` as a refused input. Under FR-009 that number lies outside 20 to 5,000, so it must still be refused with no plan.
  - The wording keys the kept tests read stay, with the same role: `plan_title`, `message_busy`, `warning`, `help_note`, `page_title`, `link_open_button`, `link_help_button`, `plan_link_line`, `expired_text`, `not_available_text`, `komy_title` and `front_link`.
  - The four outcome kinds and their totals that `tests/test_planner_concurrency.py` asserts (requested, withheld, not made, turned away) stay as they are. New counts are kept separately.
  - `tests/test_planner_cookieless.py` posts one inline answer set in the old shape and checks cookies only. It is expected to pass unchanged, as an FR-009 answer.
  - `tests/test_planner_migration_check.py` expects only the plan table and the migration record in the planner database.
- **Removed with the retired behaviour (ADR-016 (5), ADR-018), allowed to go:**
  - `tests/test_planner_refusals.py` (per-answer refusal lines from the separate validator);
  - `tests/test_planner_refusal_wording.py` (refusal wording entries);
  - `tests/test_planner_drift_build.py` (engine against answer-limits copy drift);
  - `tests/test_planner_limits_runtime.py` (limits gate at startup and daily, turned-away count, alerts);
  - `tests/test_planner_limits_migrations.py` (the two limits models' migrations);
  - the helper `tests/planner_limits_helpers.py`.

  Covering obligation: the FR-009 property ("each failing answer named in one line, nothing echoed, no plan, no AI request") is covered by TASK-019 AC2. The others have no successor, because their behaviour is retired; the evidence says so test by test.
- **Changed to the new behaviour, allowed to change:**
  - `tests/test_planner_form.py` (form fields and checks, now FR-001 and FR-009 of v026);
  - `tests/test_planner_plan.py` and `tests/test_planner_rules.py` (the old layers-only engine and tables, now ADR-024 and ADR-003). Every loader, version and fingerprint case at the base keeps an equivalent case.
  - `tests/test_planner_check.py`. Only its old slot lists, phrase lists and old plan numbers may change. Its layout-parsing and number-reading cases keep an equivalent case.
  - `tests/test_planner_client.py`. Only the allowed-field set changes, to v026's FR-007. Its "Anthropic only, no key, retries off" cases keep an equivalent case.
  - `tests/test_planner_counts.py` (komy's counts page, now without the retired counters and with the new ones);
  - `tests/test_planner_nfr006_set_shape.py` and `tests/planner_nfr006_set.json` (rebuilt for v026);
  - the helper `tests/planner_plan_fixtures.py`, rewritten to the new answer shape under the constraints above.

### Owner's standing rules
- Made-up data only, everywhere this work builds or tests (CON-004).
- No SMS-provider, payment, credit-bureau or messaging-app integration (CON-002). No charge to farmers anywhere in the planner's code or texts (CON-006).
- Nothing is sent to Anthropic or OpenAI. No key exists on any test copy (VER-205).
- Production receives the merged code with the planner switched off (DEC-016). No production host exists yet (platform LP-1), so no production deployment is part of this slice.
- komy approves each step. Every hosted step is a guided sitting with komy on his tablet (Q-082, Q-086 A).

### Slice-wide fixed decisions
- DEC-002 and ADR-001: the planner is a module inside the platform. Public planner views never read the user, the session or a role.
- DEC-003 and ADR-002: plans live in the planner database, with no backup. Counts live in the platform database and hold nothing about any farmer.
- DEC-037 and ADR-003: tables are versioned CSV files. Each value has a source record, and each version has an approval naming its fingerprint. Low, typical and high ends. "No source" leads to the no-figure line. Each plan records the versions it used.
- DEC-007 and ADR-004: the fixed check runs before any slot is filled. Numbers outside slots, listed words and listed phrases are refused. Failing text is never shown.
- DEC-008 and ADR-005: the light link page, the token in POST bodies, always-200 answers and the redaction filter, all unchanged.
- DEC-012 and ADR-006: Claude is called in the farmer's request, with the stand-in on test copies, at most 4 calls at once, and a 90-second budget, all unchanged.
- DEC-016 and ADR-014: the production switch is off by default, unchanged.
- ADR-015: shared files are unchanged in this slice.
- DEC-031 and ADR-016: plain form checks, with the 20 to 5,000 range read once from the bird table.
- DEC-022 and ADR-017: one month-by-month count.
- DEC-025 and ADR-018 (design v015): kept, rewritten, added and retired parts, as listed, with the one test exception.
- DEC-033 and ADR-023: the planner lays out every number and fixed line. Claude writes slots only.
- DEC-025 and ADR-024: the engine, the layout and the same-share cut.

### Task order
TASK-017 to TASK-023 are built in this order. Each merges to main as soon as it passes, and after komy has read its new Swahili lines, before the next starts from the new main (Q-176, Q-177, S4). Nobody updates the hosted copy from main meanwhile (Q-177, S11). TASK-024 (the one guided hosted deploy and its checks) runs once TASK-023 has merged and every task's Swahili reading is recorded, and once `pex.sh check-drift I-002` shows only these seven merges. It has no I-001 precondition. I-001's 2026-12-11 run is void, and its new day 0 follows the deploy. SLICE-009 is finished when TASK-024 passes.

## TASK-017 - The engine sizes houses and places for three bird types and mixes from new made-up tables, and decides what fits the land
Owning-gate: 6
Links: SLICE-009, BR-002, BR-003, BR-013, BR-014, FR-015, FR-016, FR-019, CON-005, CON-007, RISK-002, RISK-013, RISK-019
Verification: VER-025, VER-027, VER-031, VER-029, VER-015, VER-013
Problem: the engine at Base-sha plans layers only, from tables in the old format. It cannot size broilers, improved kienyeji or mixes, several houses, or the land side of how-much-fits that v026 requires.
Actor: the planner, on behalf of a farmer typing any land size and one, two or three bird types; komy as product-owner.
Outcome: for any valid answer set, the engine returns, per bird type, the houses (one, or several of the largest size), the other places, the layout on the land, whether the land holds them (case 1, case 2 with one same-share cut, or case 3 for the birds asked), the land's "about X more", and the table versions and fingerprints it used. It reads only new made-up tables in ADR-003's record format.
Business-value: every number a farmer sees about space comes from traceable tables (OUTCOME-001, BR-002, BR-013).
Risk-class: sensitive
Risk-class-rationale: wrong densities or house counts can harm birds or mislead a farmer about space; no page changes yet.
Smallest-viable-slice: the engine and the new tables beside the current planner, reached from no page, proven by fixtures. The money side of the fit is TASK-018.
Why-not-smaller: each bird type, the mix cut and the 20-bird floor are separate ways a plan can be wrong. Leaving one out leaves a case that step 1 cannot show.
Blast-radius: none for farmers; nothing reaches a page until TASK-019. The old engine and tables stay in use until then.
In-scope: ADR-024 (1) to (4), (6) for land only, (7) and (8). New made-up tables for the three types (birds per square metre, house sizes and steps, places, water storage, power-none rows, warmth and ventilation rows, ground placement and drainage note, flock-start rows, bird range 20 to 5,000) in ADR-003 (1) to (3) and (6) format, with made-up source and approval records marked unchecked. Feet converted to metres. Land "about X more" as an area, or as the side needed.
Out-of-scope: money and the money fit (TASK-018), any page or view, the drawing (SLICE-010), walled sections (design "Notes for the lead" (5)), real published values (SLICE-015), refusal of a version without komy's record (SLICE-014, SLICE-015).
Fixed-decisions: DEC-025 and ADR-024 (houses, places, layout rule, cut, extra answers); DEC-037 and ADR-003 (record format, ends, no-source rule, versions on every output); Q-137 (each type in its own house); Q-151 (the safer number for birds per square metre, warmth and air); Q-154 (20 to 5,000, several houses); Q-141 (broilers always day-old).
Delegated-choices: the search method for the largest share (the result must equal the largest share), the layout code within ADR-024 (3), data shapes, table column layout and record file format within ADR-003, test layout, and how the new engine sits beside the old one until TASK-019.
Constraints: CON-004 (made-up values only); CON-005 (no figure or text from the reference images or the Ghanaian plan, VER-015); CON-007 (metres or feet); BR-003 (tables hold no structural value: no beam, post, foundation or roof-strength figure); FR-016 (experience changes no number); RISK-013 (warmth only as the tables name it); S1, S2 and S9 apply.
Permissions-and-dependencies: none
Migration: none (tables are files; no database change)
Rollout: merged to main as soon as it passes, in task order (Q-176); first used by TASK-019.
Rollback: revert the merge; nothing else uses the new engine.
Observability: none at run time. The evidence prints each fixture's engine output.
Documentation: docs/evidence/TASK-017-evidence.md: the fixture outputs worked by hand against the made-up tables, the table summary for komy's VER-015 inspection, the extra-answer summary for his VER-027 inspection, and the test list.
Open-questions: none

### Acceptance criteria
| AC | Criterion | Verification | Environment | Fixtures | Tolerance | Method | Evidence owner |
| --- | --- | --- | --- | --- | --- | --- | --- |
| AC1 | For land-limited fixtures (by area, and by one side too narrow) for layers, broilers, kienyeji and a mix, in metres and in feet, the engine returns bird numbers, houses, places, case 1, 2 or 3 and the land "about X more" equal to the hand-worked table outputs. "About X more" is an area, or "about N m (or ft) wider or longer" with the area after it. In each mix, every type is cut by the same largest fitting share, rounded down. Water "none" adds the storage the table gives; power "none" adds nothing needing power. A made-up 5,000-layer fixture whose largest layer house holds fewer gets several houses, none larger than the largest size, together holding all 5,000, split as evenly as whole birds allow (Q-154). | VER-025 | build, made-up tables | land-limited, water-none, power-none and large-flock fixtures per type and a mix | exact (whole birds, table steps, the farmer's unit) | automated test | tester |
| AC2 | VER-027, automated part. For every offered choice of flock start (layers and kienyeji; broilers day-old only), warmth, ground and experience, including each "not sure" and day-old chicks with power "none", every engine number equals the table rows for that choice and type. Changing only the experience answer changes no number. | VER-027 | build, made-up tables | one fixture per choice per type | exact | automated test | tester |
| AC3 | Land far too small: for each type and a mix, in metres and feet, the engine returns case 3 for the birds asked, with the footprint for the birds asked. A mix whose cut would put a type below its smallest house or below 20 birds is case 3. 25 kienyeji with 60 percent fitting, and 200 layers with 25 kienyeji at 60 percent, are case 3 for the numbers asked. No result holds fewer than 20 birds of a type. | VER-031 | build, made-up tables | the far-too-small and 20-bird-floor fixtures of VER-025 and VER-031 | exact | automated test | tester |
| AC4 | VER-029, versions-on-output part only (its refusal case is SLICE-014 and SLICE-015). Every engine output names each table and version used and its fingerprint (the hash of the file's bytes). Every table file names itself and its version, has one source-record row per value and a made-up approval naming its fingerprint, and holds low, typical and high ends. | VER-029 | build, made-up tables | the table files and the fixture set | exact | automated test | tester |
| AC5 | komy, as product-owner, reads the evidence's table summary and records that no value, label or text comes from the 14 TikTok images, the 7 labelled pictures or the Ghanaian plan, and that no Ghanaian figure is used. | VER-015 | evidence document | the table summary | none (yes or no) | inspection | product-owner |
| AC6 | VER-027, inspection part. komy, as product-owner, reads the evidence's extra-answer summary and records that no foundation or raised-floor design appears and no warmth method appears that the tables do not name. | VER-027 | evidence document | the extra-answer summary | none (yes or no) | inspection | product-owner |
| AC7 | The full CI suite passes at the task head. No test present at Base-sha is changed. | VER-013 | CI | the full suite | 0 failures; skips as at Base-sha | automated run and diff | tester |

## TASK-018 - One 36-month money count gives every money figure, line and label, and the money side of what fits
Owning-gate: 6
Links: SLICE-009, BR-010, BR-013, FR-002, FR-019, FR-020, RISK-016, RISK-019, RISK-219, RISK-220, RISK-224
Verification: VER-214, VER-215, VER-025, VER-032, VER-013
Problem: no money arithmetic exists at Base-sha. v026 requires every money figure, payback, dip, restock and first-year line to come from one month-by-month count, in three cases, through the flock cycle.
Actor: the planner, for any engine result; komy as product-owner and as sponsor of the figures farmers may borrow on.
Outcome: for any engine result, the count gives the bad, typical and good figures, the lines and the labels ADR-017 lists. It gives the money needed and the money fit at the high end, and the combined land-and-money cut. Each figure carries the oldest month among its values and the 6-month flag at view time. All of it is exact against the requirements' fixtures.
Business-value: the first-year figure, the payback line, the restock line and the profit can never disagree (OUTCOME-001, BR-010).
Risk-class: sensitive
Risk-class-rationale: an error moves every money figure at once (RISK-219), and farmers may spend or borrow on them (RISK-016).
Smallest-viable-slice: the count and the money fit as code with fixtures, reached from no page.
Why-not-smaller: the budget check, payback, dip and restock lines all read the same series; any one alone would need the whole count.
Blast-radius: none for farmers until TASK-019.
In-scope: ADR-017 (1) to (14) and (16). ADR-024 (5) and (6) over land and money together. Money "about X more" as one range good to bad ("up to about KES N more" when the good end is 0). Display rounding (ADR-017 (12)). Labels (13). The case-order build test (ADR-017 (10), ADR-003 (4)). The 6-month flag. The no-figure rule for "no source" values. Borrowed kienyeji values marked low with the borrowed-from-layers marker.
Out-of-scope: the comparison of three ways (ADR-017 (15), SLICE-010), step 2 item lists, any page, the runtime out-of-order and table-gap paths on a page (TASK-022), pots and set-asides (SLICE-011).
Fixed-decisions: DEC-022 and ADR-017 (every rule (1) to (16)); Q-148 (three-case rule); Q-149 (high end decides); Q-150 (first-year figure after setup); Q-160 and Q-161 (cycles; kienyeji borrowed); Q-162 and Q-163 (payback months back to stay; restock not in the budget); Q-164 (a); Q-165 (a) and (b) as approved in v026.
Delegated-choices: internal data shapes, how many months are stored with a plan, the decimal implementation, test layout, and the format of the printed month table (ADR-017 (16)).
Constraints: exact decimals, nothing rounded before display (ADR-017 (3)); KES only (CON-007); the requirements' fixture values are used exactly and never changed (S2); the pinned VER-214 lines are held in the build so that a wording template that changes a rule fails it (ADR-023 (6)); CON-004.
Permissions-and-dependencies: none
Migration: none
Rollout: merged to main as soon as it passes, in task order (Q-176); first used by TASK-019.
Rollback: revert the merge.
Observability: the printed month table for every fixture is build evidence (VER-214 (5)).
Documentation: docs/evidence/TASK-018-evidence.md: each fixture's month table, the pinned lines, and the case-order run summary.
Open-questions: none

### Acceptance criteria
| AC | Criterion | Verification | Environment | Fixtures | Tolerance | Method | Evidence owner |
| --- | --- | --- | --- | --- | --- | --- | --- |
| AC1 | The dip fixture, the ready-to-lay gap fixture, the two-dip variant (iv) and the broiler setup-dipped check give, month by month, the requirements' event months, part-month nets and running totals. They also give, exactly as v026 and VER-214 (1) and (2) state: the payback lines (back-to-stay months first); the dip sentence with its case named only when one case dips ("In a good case" for dip, "In a bad case" with the setup-loss line for ready-to-lay gap, none with R 17 for the two-dip variant); the first-year lines; and the restock lines (X 17 and 34, and 12 and 29; the past-36-months label only on the second lines; A from the good case's own values). A made-up typical-only series gives "In a typical case, it may come back around month R". | VER-214 | build, made-up tables | the requirements' fixture values | part-month nets to the nearest KES 1,000 as in the requirements' tables; lines word for word | automated test | tester |
| AC2 | The setup, no-payback, late-payback, loss, mixed and kienyeji fixtures give exactly the lines and labels VER-002 and VER-032 expect, decided on exact values: the loss line, setup-loss line, setup-not-yet-back line and setup-dipped line beside the right cases; the mix total label naming the month from which every type sells; the kienyeji borrowed values marked low; the broiler check run as a rule test of its typical first-year line only. | VER-214 | build, made-up tables | the named fixtures | exact | automated test | tester |
| AC3 | Money needed counts every outflow up to and including each type's first sales, including the day-0 purchase. (a) Ready-to-lay 2,300 / 2,450 / 2,600, budget 2,000: does not fit, about X more 300 to 600. (b) Day-old 1,660.27 / 1,826.30 / 1,992.33, budget 1,900: does not fit, 0 to 92.33. (c) The mix of (a) and (b): 3,960.27 / 4,276.30 / 4,592.33. (d) With the purchase left out, the build asserts "does not fit" and fails. | VER-214 | build, made-up tables | VER-214 (6) values | exact to the cent before display rounding | automated test | tester |
| AC4 | VER-215, build part (1). On every table version in the build, for each bird type and flock start at 20, 50, 100, 300, 1,000 and 5,000 birds and two mixes, the good payback month is no later than the typical and the typical no later than the bad ("none" counting as later than any month). A made-up version that breaks it fails the build. | VER-215 | build, made-up tables | the build's table versions and one breaking version | exact | automated test | tester |
| AC5 | For money-limited fixtures (budget below the low end, between the low and high ends, and above the high end), both-limited fixtures and a mix: the money fits only when the budget covers the bad case's need, so the between-the-ends budget is not enough; the cut is the largest share fitting land and money together; and the money "about X more" is one KES range from the good case to the bad case ("up to about KES N more" when the good end is 0). | VER-025 | build, made-up tables | money-limited and both-limited fixtures | exact before rounding; display to KES 100, range ends rounded outward | automated test | tester |
| AC6 | VER-032, count part. With made-up values checked in different months, a value with "no source" and a moved clock: each figure carries the oldest month among its values; exactly the figures more than 6 whole months old are flagged; each feed price names its bag size; a figure needing a no-source value, and every figure derived from it, gives the no-figure marker and no number; money is shown to KES 100 half up, and two-ended ranges are rounded outward. | VER-032 | build, made-up tables | dated-value and no-source fixtures | exact | automated test with a moved clock | tester |
| AC7 | The full CI suite passes at the task head. No test present at Base-sha is changed. | VER-013 | CI | the full suite | 0 failures; skips as at Base-sha | automated run and diff | tester |

## TASK-019 - A farmer types his answers freely on the new form and gets step 1 from the new engine and count
Owning-gate: 6
Links: SLICE-009, BR-001, BR-002, BR-003, BR-005, BR-010, BR-013, BR-014, FR-001, FR-002, FR-009, FR-011, NFR-001, CON-001, CON-007, RISK-001, RISK-004, RISK-016, RISK-223
Verification: VER-001, VER-009, VER-020, VER-002, VER-219, VER-013, VER-017
Problem: the live form offers budget bands and layers only, and refuses answers komy wants answered honestly. Step 1 shows none of v026's checks or money.
Actor: a farmer with no account, on a phone, on a test copy.
Outcome: the form has exactly FR-001's fields with free entry. Above submit, it shows the coverage statement, the warning, the money warning and the notice. Only FR-009's cases are named back, with no plan and no AI request. Every other answer set gets step 1 from the engine and count: the space check, the budget check with "about X more", the three-case money rows, the payback, dip, restock, loss and setup lines and labels, Claude's slot-only explaining sections (stand-in), the warning, estimate line and structure note, the borrowed-from-layers line on kienyeji plans, and the private link. "Open my plan" shows that step 1, with no drawing. No picture and no Confirm.
Business-value: the farmer gets honest advice instead of a refusal (OUTCOME-001, BR-013).
Risk-class: sensitive
Risk-class-rationale: this is the switch from the old planner to the new one on every farmer-facing page, with money ranges people may act on and the one change in a kept privacy test.
Smallest-viable-slice: the form, its checks and texts, and step 1's core sections, switched over in one step. The top line, county note, dates and flags are finished in TASK-020; the check lists, the request audit and the counts in TASK-021 and TASK-022.
Why-not-smaller: the form and step 1 change together. The new form's answers cannot reach the old engine, and the old form cannot reach the new one.
Blast-radius: every planner page a farmer sees on test copies. Kept privacy behaviour stays (S10). Production unchanged (switch off).
In-scope: ADR-016 (1) to (4) (the old band value named as an off-list choice). The form's fixed texts and notice, with wording entries brought to the new answer set (flow 1). ADR-023 (1), (2), (4) for step 1's core sections. Flows 2 (a), (b), (c), (f), (g), (i) of design v015, with the step order kept and the absent steps left out. The one allowed change in `tests/test_planner_link.py`. Removal or change of the tests named under "Planner tests at the base" as this change requires. The helper rewrite under the kept-test constraints.
Out-of-scope: the top line, county note, print layout, dates and flags on the page (TASK-020); the rebuilt phrase lists, NFR-006 set and allowed-field audit (TASK-021); the gap and out-of-order paths and the counts (TASK-022); deleting the retired modules and models (TASK-023); Confirm and step 2 (SLICE-010); the notice's picture-company line (SLICE-012).
Fixed-decisions: DEC-031 and ADR-016; DEC-033 and ADR-023; DEC-016 and ADR-014 (switch off: every planner address answers the same 200 page); DEC-025 and ADR-018 with design v015's test exception; Q-071 (Swahili first, link to the other language); Q-105 (no cookie, no identity read); Q-154.
Delegated-choices: template structure, slot names and reply markers, and how the step 1 pipeline is wired, all within ADR-023 and NFR-001. Field names other than `county` and `layers`. Back-office labels.
Constraints: CON-001 with S1 and S10 (kept tests byte-identical except the one allowed assertion; the kept-test constraints on fixture names, the `county` and `layers` keys, the refused `9999999` and the wording keys); nothing the farmer typed is echoed in a refusal (TB-1); FR-009 refusals store only one invalid-input count; NFR-001 (form at most 100 KB first load); CON-002 and CON-006 (fixed texts pass the no-fee and money-path checks); CON-004; the prohibited paths, especially the three shared partials.
Permissions-and-dependencies: none
Migration: plan rows gain the new answer shape and the count outputs with table versions, by additive planner-database migrations. Plans in the old shape are deleted in, or before, the first migration that changes the answer shape (ADR-018), proven in TASK-023 AC3.
Rollout: merged to main as soon as it passes, in task order (Q-176). On the hosted copy only through TASK-024. Production with the switch off.
Rollback: forward only once deployed (ADR-018 Reversibility). The switch off hides the planner at once.
Observability: the plan-time histogram unchanged; invalid inputs counted; no input in any log.
Documentation: docs/evidence/TASK-019-evidence.md: each removed or changed test with its property and covering test, the one changed line of `tests/test_planner_link.py` as a diff, the new English and Swahili wording entries for komy's reading, and sample step 1 pages per fixture.
Open-questions: none

### Acceptance criteria
| AC | Criterion | Verification | Environment | Fixtures | Tolerance | Method | Evidence owner |
| --- | --- | --- | --- | --- | --- | --- | --- |
| AC1 | A client with no session opens the form in English and in Swahili and finds exactly FR-001's fields: unit; length; width; budget typed in KES; county (47); layers, broilers and improved kienyeji, each with a typed number; water; power; warmth; ground; experience once with the Q-141 choices; one flock-start question per layer or kienyeji type chosen and none for broilers; no budget band; and the allowed range beside each bird field. These each give a result: lengths and widths of 0.5, 3 and 5,000 in metres and in feet; budgets of KES 1, 150,000 and 50,000,000; 20 and 5,000 birds of each type. | VER-001 | local test copy, switch on | VER-001's values on a valid base answer set | exact | automated test | tester |
| AC2 | FR-009 fixtures (1) to (13), in English and Swahili, each give the approved heading line and exactly one line per failing answer, in fixed order, with no typed number repeated, no plan row, no AI request at the stand-in and one invalid-input count. 19 and 5,001 birds of each type, and the kept logs test's `9999999` layers, are named with 20 to 5,000. An old band value is named as a choice not on its list. A sweep of length, width and budget values above zero (very small, ordinary, and very large up to the storage bound) refuses none for its size. | VER-009 | local test copy, switch on | FR-009 fixtures and the sweep | exact | automated test | tester |
| AC3 | VER-020, automated part (the picture-company line is SLICE-012). A client with no session finds on the form, in English and in Swahili and before the submit button: the statement that it covers layers, broilers and improved kienyeji on deep litter only; the warning; the money warning; and the notice with the Anthropic sentence for the recorded arrangement. Each comes word for word from the wording list. The notice names the new answers (typed land, typed budget, county, bird types and numbers, the other choices) and no budget band. | VER-020 | local test copy, switch on | the form in both languages | exact | automated test | tester |
| AC4 | VER-002, core sections. For every fixture VER-002 lists, with the stand-in replying in slots only, step 1 shows: the space check; the budget check (high end; the between-the-ends budget not enough; money "about X more" as one range); the three-case rows and lines equal to TASK-018's count; the profit labels; the payback, dip and restock lines as VER-002 states; the borrowed-from-layers line on the kienyeji fixture; and the warning, estimate line and structure note word for word. No drawing, picture or Confirm appears. | VER-002 | local test copy, switch on | VER-002's fixture list | exact; lines word for word | automated test | tester |
| AC5 | `git diff` from Base-sha shows exactly one changed line in `tests/test_planner_link.py`: the `"<svg" in opened` assertion at line 200. Its warning check is kept and it now asserts that the reopened step 1 page has no drawing. The evidence names what it checked before (a drawing on the reopened plan page) and its successor for the drawing (SLICE-010's VER-034 test). Every other kept file is byte-identical. | VER-219 | build | the kept test files | exactly 1 changed line in kept files | diff and inspection | tester; architect for the inspection |
| AC6 | The full CI suite passes at the task head. Every kept test passes. The only test files changed or removed are those "Planner tests at the base" allows, each listed in the evidence. | VER-013 | CI | the full suite | 0 failures; skips as at Base-sha | automated run and diff | tester |
| AC7 | VER-017, made-up test-copy reading part only (the Q-090 practice; Q-177). Before this task merges, komy (or a Swahili speaker he trusts) reads every new Swahili wording line this task adds (form, FR-009 lines, notice, step 1 core lines) beside its English line, and records that each reads naturally and says the same. A line marked wrong is fixed and read again before the merge. | VER-017 | evidence document | this task's new wording entries | no line left marked wrong | inspection | product-owner |

## TASK-020 - Step 1 carries the top line, the county note, dated ranges and flags, on screen and printed
Owning-gate: 6
Links: SLICE-009, BR-001, BR-008, BR-010, FR-002, FR-019, FR-020, CON-001, RISK-004, RISK-011, RISK-016, RISK-019, RISK-224
Verification: VER-031, VER-026, VER-032, VER-017, VER-013
Problem: after TASK-019, step 1 lacks the far-too-small top line and its fixed lines, the county note, the print layout, and the months, flags and no-figure line on the page.
Actor: a farmer reading step 1 on a phone or on paper; komy as product-owner.
Outcome: case 3 plans open with the "not enough" top line and its two fixed lines. Every step 1, on screen and printed, carries the county note. Every money figure shows its month, old figures are flagged, unsourced figures show the no-figure line, and the money warning names the oldest month. komy has read every new Swahili line.
Business-value: farmers read the limits and the age of every figure (OUTCOME-001, BR-010, FR-019).
Risk-class: sensitive
Risk-class-rationale: these are the lines that stop a farmer building or borrowing for a plan he cannot hold.
Smallest-viable-slice: these lines and the print layout on the step 1 page of TASK-019.
Why-not-smaller: each line answers a separate requirement on the same page; the print layout must carry all of them.
Blast-radius: step 1 pages on test copies only.
In-scope: ADR-023 (1) for the top line and lines, (5) print; ADR-017 (12) dates on the page; the old-range flag and the no-figure line; the county note; komy's Q-090 reading.
Out-of-scope: the drawing's "not enough" line (SLICE-010); everything TASK-019 lists as out of scope.
Fixed-decisions: DEC-033 and ADR-023; DEC-022 and ADR-017 (12), (13); Q-155 and Q-156 (top line and fixed lines); BR-008 (county note, no siting).
Delegated-choices: print stylesheet details and the page placement of the month and flag, within ADR-023 and NFR-001.
Constraints: S1 and S10; NFR-001 (step 1 at most 100 KB); CON-004; every line from the wording list.
Permissions-and-dependencies: none
Migration: none
Rollout: merged to main as soon as it passes, in task order (Q-176).
Rollback: revert the merge (before any hosted deploy).
Observability: none new.
Documentation: docs/evidence/TASK-020-evidence.md: sample pages on screen and printed for each fixture group, and komy's reading record.
Open-questions: none

### Acceptance criteria
| AC | Criterion | Verification | Environment | Fixtures | Tolerance | Method | Evidence owner |
| --- | --- | --- | --- | --- | --- | --- | --- |
| AC1 | VER-031, step 1 part (the drawing part is SLICE-010). For land-short, money-short and both-short fixtures, for each type and a mix, in metres and feet, the "not enough" top line appears first on step 1, on screen and printed, in the page's language. The two fixed lines follow. X is in the farmer's unit (land) or a KES range (money, judged at the high end), and the money is for the birds asked. | VER-031 | local test copy, switch on | VER-031's fixtures | exact | automated test | tester |
| AC2 | VER-026, county-note part. Every step 1 of the fixture set, on screen and in the printed form, shows the approved county note in English and Swahili word for word, and no siting distance appears in any planner-laid line. | VER-026 | local test copy, switch on | the full fixture set | exact | automated test | tester |
| AC3 | VER-032, page part. With dated made-up values and a moved clock, every money figure on step 1 is a KES range with its month (apart from the typed budget and "up to about KES N more"). Exactly the ranges more than 6 whole months old carry the old-range flag. A figure needing a no-source value shows the no-figure line and no number. The money warning shows the plan's oldest month. | VER-032 | local test copy, switch on | VER-032's dated and no-source fixtures | exact | automated test with a moved clock | tester |
| AC4 | VER-017, made-up test-copy reading part only (the Q-090 practice). The pre-launch translator and lawyer review is SLICE-016. Before this task merges (Q-177), komy (or a Swahili speaker he trusts) reads every new Swahili wording line this task adds (top line, the two fixed lines, county note, old-range flag, no-figure line, money-warning month form), plus any TASK-019 line this task changes, beside its English line. He records that each reads naturally and says the same. A line marked wrong is fixed and read again before the merge. | VER-017 | evidence document | this task's new or changed wording entries | no line left marked wrong | inspection | product-owner |
| AC5 | The full CI suite passes at the task head. Every kept test passes. Kept files are byte-identical to Base-sha except the one allowed assertion. The only test files changed or removed are those "Planner tests at the base" allows. | VER-013 | CI | the full suite | 0 failures; skips as at Base-sha | automated run and diff | tester |

## TASK-021 - The check and the Claude request are safe for the new step 1
Owning-gate: 6
Links: SLICE-009, FR-003, FR-007, NFR-006, CON-001, CON-003, CON-004, RISK-003, RISK-007, RISK-011, RISK-012, RISK-208
Verification: VER-003, VER-026, VER-023, VER-007, VER-205, VER-013, VER-017
Problem: step 1 now carries money, payback, dip and restock figures, which the check's old slot and phrase lists and the old NFR-006 set do not cover. The request must carry only v026's allowed fields.
Actor: komy as risk-owner and data-owner; a farmer whose step 1 text must be safe.
Outcome: the check refuses every number outside slots and every phrase on the new lists, the rebuilt NFR-006 set meets its measure, and each request holds only the allowed fields, the table numbers and the slot list.
Business-value: no wrong number or promise reaches a farmer, and nothing but the allowed answers leaves for Anthropic (OUTCOME-001, FR-003, FR-007).
Risk-class: sensitive
Risk-class-rationale: the safety check on AI text and the boundary of what leaves for Anthropic.
Smallest-viable-slice: the check lists, the set and the request audit on the step 1 page.
Why-not-smaller: each is a separate guard. Without any one of them, step 1 is not safe to put on the hosted copy.
Blast-radius: what a farmer sees when text fails (the busy message). No request leaves a test copy.
In-scope: ADR-004 (1) to (6) with v026's phrase lists. The NFR-006 set rebuilt for v026 (money, payback, dip, restock and cycle texts in both languages). FR-007's allowed fields over the new input set.
Out-of-scope: the short-failure retry and alerts (a) to (c) (SLICE-013); step 2 texts (SLICE-010); counts and failure paths (TASK-022).
Fixed-decisions: DEC-007 and ADR-004; DEC-012 and ADR-006 (client, stand-in, limit, budget unchanged); DEC-033 and ADR-023 (2), (3).
Delegated-choices: the phrase-list wording within ADR-004 (4), and the set's texts within NFR-006's measure.
Constraints: the NFR-006 measure (at least 50 bad and 50 good texts per language; of these, at least 10 bad and 10 good with numbers in words or mixed forms, and at least 10 bad and 10 good with money; 100 percent of bad withheld; at most 10 percent of good withheld) and S3; VER-205 (no key in any test setting, no outbound call); CON-002 (banned terms); CON-004; S1 and S10.
Permissions-and-dependencies: none
Migration: none
Rollout: merged to main as soon as it passes, in task order (Q-176).
Rollback: revert the merge (before any hosted deploy).
Observability: the withheld count; the busy message on refused text.
Documentation: docs/evidence/TASK-021-evidence.md: the NFR-006 run per language with money texts reported separately, the recorded stand-in requests, and the test list.
Open-questions: none

### Acceptance criteria
| AC | Criterion | Verification | Environment | Fixtures | Tolerance | Method | Evidence owner |
| --- | --- | --- | --- | --- | --- | --- | --- |
| AC1 | A stand-in reply that puts any of these outside slots never has its text shown: wrong numbers (figures, English and Swahili words, mixed forms, amount words); a single exact price; a case value on its own; a promise of profit; a payback or "comes back" claim; "your budget covers the new chicks"; "every month" or "for the 3 years" income; a structural detail; a medicine, vaccine product, dose, schedule or diagnosis; a warmth method the tables do not name; a banned payment or messaging term. The farmer sees the busy message and the plan is counted withheld. Slot-only replies with vaccination cost ranges are shown, with the slots filled in the laid-out forms. | VER-003 | local test copy, switch on | VER-003's bad and good replies per language | exact | automated test | tester |
| AC2 | VER-026, siting part. A stand-in reply holding a siting distance is withheld on every fixture. | VER-026 | local test copy, switch on | siting-distance replies in both languages | exact | automated test | tester |
| AC3 | The rebuilt NFR-006 set (sizes as in Constraints, including every bad and good text NFR-006 names for v026) runs in the build on every change to the check, the prompt, the slot list or the tables' kinds of number. It withholds 100 percent of bad texts and at most 10 percent of good texts per language, with money texts reported separately. | VER-023 | CI | the rebuilt set | 100 percent bad withheld; at most 10 percent good withheld per language | automated run | tester |
| AC4 | Every request recorded at the stand-in over the fixture set holds only: length and width with their unit; the exact typed budget; county; bird types and numbers; water; power; flock start; warmth; ground; experience; the table numbers; and the slot list. It never holds a token, link, internet address or account value. komy, as data-owner, inspects that the configured text service is Anthropic's Claude only. | VER-007 | local test copy, switch on | the full fixture set | exact | automated test and inspection | tester; data-owner for the inspection |
| AC5 | With the test settings, a submit makes no outbound connection, and no settings module holds or defaults an AI key value. | VER-205 | local test copy | one fixture per type | 0 outbound connections | automated test and inspection of settings by name | tester; data-owner for the inspection |
| AC6 | The full CI suite passes at the task head. Every kept test passes. Kept files are byte-identical to Base-sha except the one allowed assertion. The only test files changed or removed are those "Planner tests at the base" allows. | VER-013 | CI | the full suite | 0 failures; skips as at Base-sha | automated run and diff | tester |
| AC7 | VER-017, made-up test-copy reading part only (Q-177). Before this task merges, komy (or a Swahili speaker he trusts) reads every new or changed Swahili wording line this task adds beside its English line, and records that each reads naturally and says the same. If the task adds none, the evidence records that, from the wording-list diff. | VER-017 | evidence document | this task's wording-list diff | no line left marked wrong | inspection, or a recorded diff showing no new line | product-owner |

## TASK-022 - A table gap or cases out of order never show a half plan, komy's page counts only, and links still work as before
Owning-gate: 6
Links: SLICE-009, BR-005, BR-010, FR-002, FR-004, FR-013, NFR-004, CON-001, RISK-005, RISK-220
Verification: VER-215, VER-022, VER-004, VER-012, VER-013, VER-017
Problem: a gap in the tables, or cases falling out of order at run time, must give the approved neutral or no-figure result, never a half plan. komy's page must count the new outcomes and nothing else. The link rules must still hold on new plans.
Actor: komy as risk-owner and data-owner; a farmer whose plan hits a table problem; a link holder.
Outcome: a table gap gives the neutral "not planned" message, with no plan row, one table-error count and an alert. Cases out of order give step 1 with the no-figure line, a count and an alert. komy's page shows counts only. Links, visits and expiry behave on the new plans as the kept tests require.
Business-value: table errors are visible to komy and never misleading to a farmer (OUTCOME-001, RISK-220, FR-013).
Risk-class: sensitive
Risk-class-rationale: these are the two guards of RISK-220 and the counts-only rule of FR-013.
Smallest-viable-slice: the two failure paths, the counts page and the link proofs on new plans.
Why-not-smaller: the two paths share the table-error count and alert; the counts page shows them.
Blast-radius: the step 1 result when tables fail, and komy's planner page.
In-scope: design v015 flow 2 (b) and the failure-table row for a gap; ADR-017 (10)'s runtime path; the table-error count and alert through the existing alert function; komy's planner page (flow 8) for the counts this slice has (requested, withheld, not made, turned away, invalid inputs, table errors, by day and month), behind the existing back-office sign-in, second factor and komy check; the kept link tests on new plans.
Out-of-scope: pots on komy's page (SLICE-011); alerts (a) to (c) (SLICE-013).
Fixed-decisions: DEC-022 and ADR-017 (10); DEC-037 and ADR-003 (3); DEC-002 and ADR-001 (counts only, no plan listed); DEC-008 and ADR-005 (link rules unchanged).
Delegated-choices: counter storage (the four kept outcome kinds unchanged, S10); the alert message text; the test-only seams that force a gap or an out-of-order plan, unreachable outside the test runner.
Constraints: nothing the farmer typed in a log or alert; S1 and S10; CON-004.
Permissions-and-dependencies: none
Migration: new count rows in the platform database by additive migration, if the counts need them; nothing about any farmer.
Rollout: merged to main as soon as it passes, in task order (Q-176).
Rollback: revert the merge (before any hosted deploy).
Observability: the table-error count and alert.
Documentation: docs/evidence/TASK-022-evidence.md: the forced-gap and forced-order runs, the counts page, and the kept link-test run.
Open-questions: none

### Acceptance criteria
| AC | Criterion | Verification | Environment | Fixtures | Tolerance | Method | Evidence owner |
| --- | --- | --- | --- | --- | --- | --- | --- |
| AC1 | VER-215, table-gap path (RISK-220; design v015 flow 2 (b) and failure table). A submit whose plan needs a value missing from a made-up table built with a gap shows the approved neutral "not planned" message in the page's language. No plan row exists, no AI request is made, there is one table-error count, and there is one alert to komy holding counts only. | VER-215 | local test copy, switch on | one made-up table with a gap | exact | automated test | tester |
| AC2 | VER-215, runtime part (2). A made-up plan forced out of order through a test-only seam shows step 1 with the approved no-figure line in place of the payback line, no dip sentence and no setup-loss line beside it, and each first-year case's own line unchanged. There is one table-error count and one alert to komy holding counts only. | VER-215 | local test copy, switch on | one forced out-of-order fixture | exact | automated test | tester |
| AC3 | Plans made from signed-in made-up sessions of each role hold no account, party, phone, role or session id. Signed in as made-up komy, the planner page shows the day and month counts of this slice, and no plan is listed or opened on any back-office or admin page. Another role, or a session without the second factor, is refused. | VER-022 | local test copy, switch on | made-up sessions of each role | exact | automated test | tester |
| AC4 | On new-shape plans, the kept link tests pass. A person's "Open my plan" moves the last visit; the help opening and link-preview fetches do not; a deleted plan's link gives the expired page. | VER-004 | local test copy, switch on | new-shape plans from the helper | exact | automated test | tester |
| AC5 | The kept 100,000-made-up-link test finds no plan. komy, as architect, inspects that link making is unchanged since Base-sha (256 random bits, only the hash stored). | VER-012 | local test copy, switch on | 100,000 made-up links | 0 plans found | automated test and inspection | tester; architect for the inspection |
| AC6 | The full CI suite passes at the task head. Every kept test passes. Kept files are byte-identical to Base-sha except the one allowed assertion. The only test files changed or removed are those "Planner tests at the base" allows. | VER-013 | CI | the full suite | 0 failures; skips as at Base-sha | automated run and diff | tester |
| AC7 | VER-017, made-up test-copy reading part only (Q-177). Before this task merges, komy (or a Swahili speaker he trusts) reads every new or changed Swahili wording line this task adds (for example the neutral "not planned" message if reworded) beside its English line, and records that each reads naturally and says the same. If the task adds none, the evidence records that, from the wording-list diff. | VER-017 | evidence document | this task's wording-list diff | no line left marked wrong | inspection, or a recorded diff showing no new line | product-owner |

## TASK-023 - The refusal machinery is gone, old-shape plans are deleted, and the kept privacy parts still hold at the slice's final head
Owning-gate: 6
Links: SLICE-009, BR-005, FR-009, NFR-001, NFR-002, CON-001, CON-002, CON-004, CON-006, RISK-010, RISK-014, RISK-201, RISK-203, RISK-207, RISK-223
Verification: VER-219, VER-013, VER-014, VER-201, VER-211, VER-010, VER-011
Problem: after TASK-019, the retired parts are dead code that still runs at startup and in the sweep: the validator, the answer-limits copy, the drift checks, the limits gate, the refusal composer and wording, and their models and alert kinds. The kept privacy parts must be shown intact at the final head.
Actor: komy as architect and data-owner; the building team.
Outcome: the retired parts are removed, with their models dropped by a migration and the sweep's daily limits check gone. A copy upgraded from Base-sha holds no old-shape plan. Every kept test passes, byte-identical except the one allowed assertion. Logs, shared pages, page weight and result time are measured at the final head.
Business-value: one simple planner with its privacy work unchanged (OUTCOME-001, BR-005, CON-001).
Risk-class: sensitive
Risk-class-rationale: it removes tests and models, and it is the last proof before an internet-reachable copy.
Smallest-viable-slice: the removal plus the final-head proofs.
Why-not-smaller: the removal and the proof that nothing kept broke belong together (VER-219).
Blast-radius: startup, the hourly sweep, the platform database (two models dropped) and the planner database (old plans deleted) on every copy that takes the release. Production unchanged except with the switch off.
In-scope: ADR-016 (5) and ADR-018's retired list. The old engine and old tables are removed if TASK-019 left them. The test removals listed under "Planner tests at the base". Deletion of old-shape plans proven on an upgrade. The final-head reruns. RISK-207 kept closed: no shared file changes.
Out-of-scope: any change to kept behaviour or kept tests; any shared file.
Fixed-decisions: DEC-025 and ADR-018 (design v015); DEC-031 and ADR-016 (5); ADR-015 (shared files unchanged); DEC-008 and ADR-005 (redaction unchanged).
Delegated-choices: migration layout (additive, then drop), and the order of removal inside the task.
Constraints: S1 and S10; no new Swahili line is expected, and any added needs komy's reading before merge (Q-177, S11); VER-219 as in design v015; CON-002 and CON-006 (no-fee and money-path checks pass, no charge anywhere); CON-004; the existing heartbeat and sweep keep running in every switch state.
Permissions-and-dependencies: none
Migration: the two limits models (platform database) and their counters are dropped. Plans of the old shape are deleted in the planner database, if TASK-019 has not already done so. A platform backup comes before running this on any hosted copy (TASK-024).
Rollout: merged last of the seven, as soon as it passes (Q-176).
Rollback: forward only (ADR-018 Reversibility). The switch off hides the planner.
Observability: the sweep's run record no longer names a limits check; the heartbeat unchanged.
Documentation: docs/evidence/TASK-023-evidence.md: the test inventory (removed, changed, kept byte-identical, the one allowed line, with covering tests), `git diff --name-status` from Base-sha, and the reruns' results.
Open-questions: none

### Acceptance criteria
| AC | Criterion | Verification | Environment | Fixtures | Tolerance | Method | Evidence owner |
| --- | --- | --- | --- | --- | --- | --- | --- |
| AC1 | `git diff` from Base-sha and the test inventory show all of the following. The validator, limits gate, drift check, refusal composer and wording, answer-limits copy, budget bands and their two counters are gone. Each removed or changed test is named with its property and covering test. The kept test files are byte-identical and pass, except the one allowed `"<svg" in opened` assertion with its named successor. The daily sweep runs no limits check. komy, as architect, inspects the inventory. | VER-219 | build | the test inventory | exactly 1 changed line in kept files | diff, test run and inspection | tester; architect for the inspection |
| AC2 | The full CI suite and the build checks (the no-fee and money-path checks included) pass at the final head. The only existing tests changed are those "Planner tests at the base" allows. | VER-013 | CI | the full suite | 0 failures; skips as at Base-sha | automated run and diff | tester |
| AC3 | A local copy at Base-sha holding made-up old-shape plans is upgraded to the final head with the release's migrations. Afterwards it holds zero plan rows, each old link answers the 200 "expired" page, the new form makes a new plan, and the planner database holds only the plan table and the migration record. komy, as data-owner, inspects that the fixtures and copy data are made up. | VER-014 | local copy upgraded from Base-sha | made-up old plans | 0 old plans | automated run and inspection | tester; data-owner for the inspection |
| AC4 | At the final head, with the switch on and with it off, none of these leaves a token, answer or request object in the captured logs or any email: opening, mistyping, expiring and deleting made-up links; malformed planner paths (`)`, `.` or `]` after the last slash, an unknown language, an extra segment); a forced error inside a public planner GET and POST with a made-up admin address and an in-memory mail backend. | VER-201 | local test copy | made-up plans and markers of at least 16 random characters | 0 matches | automated test | tester |
| AC5 | With the switch off, the front page and every role's top bar and menu equal a recording at Base-sha, element for element, at the widths VER-211 names. With the switch on, the link and tab checks of VER-211 pass unchanged. | VER-211 | local copy, current browser engine | made-up roles | exact | browser recording and comparison | tester |
| AC6 | The first-load weight of the form and of a step 1 result, for the largest mix fixture and a far-too-small fixture, in both languages, is at most 100 KB each. | VER-010 | local test copy | the named fixtures | at most 100 KB | page-weight measurement | tester |
| AC7 | With the stand-in delayed like the real service (a reply-time distribution set in the evidence from SPIKE-004's and TASK-007's recorded timings), 100 step 1 submits are timed, and the share shown within 60 seconds is reported. | VER-011 | local test copy | 100 made-up submits | reported, not a stop (Q-025) | timed test | tester |

## TASK-024 - komy puts the new planner on the hosted test copy as soon as SLICE-009 is built and checked, in one guided sitting, and it is checked there
Owning-gate: 6
Links: SLICE-009, FR-001, FR-002, FR-013, FR-019, BR-013, CON-004, RISK-201, RISK-208
Verification: VER-014, VER-205, VER-201, VER-002, VER-031, VER-025, VER-022
Problem: the hosted test copy still runs 1756d3c with the old planner public. komy wants the new planner on it without waiting for I-001's day-8 sitting (Q-176), checked there with him in one sitting.
Actor: komy as operator, product-owner and data-owner, on his tablet, guided by a building-team session with no access of its own.
Outcome: the copy runs the merged final head and the old plans are gone. Nothing can leave the copy for an AI service, and the logs hold no link or answer. komy has read sample step 1 pages and judged them. The planner is left on, as his v018 decision says and as he confirmed with Q-176. The evidence records that I-001's 2026-12-11 day-0 run is void and that a new I-001 day 0 follows this deploy.
Business-value: komy and testers can use the honest step 1 on the internet-reachable copy (OUTCOME-001).
Risk-class: sensitive
Risk-class-rationale: an internet-reachable copy with the planner public and a restart during the deploy.
Smallest-viable-slice: one deploy and the checks that only the hosted copy can show.
Why-not-smaller: the deploy without the checks would leave the copy unproven; the checks need the deploy.
Blast-radius: the hosted test copy's web and worker processes and both databases. Visitors' plans on the copy are deleted with the old shape (ADR-018). I-001's running 8-day test is already stopped by komy (Q-176), so the restart ends nothing. Its new day 0 comes after this deploy and is planned in I-001, not here.
In-scope: precondition checks; the guided deploy by komy with a platform backup first; the post-deploy checks below; the end-state record.
Out-of-scope: any repository change (a defect found is reported under S9 or S1); production; real AI keys; SPIKE-005's picture-address inventory (SLICE-012); VER-213 (SLICE-012 and SLICE-016).
Fixed-decisions: Q-082 and Q-086 A (komy performs every step, guided); Q-176 (one sitting, as soon as the slice is built and checked, no I-001 day-8 precondition, planner stays on); the v018 decision on the planner staying on; DEC-016 (production untouched).
Delegated-choices: the guide's wording and step order within the runbooks at Base-sha; the made-up fixtures used in the sitting; how evidence is captured from the tablet.
Constraints: S4 (start only once TASK-023 has merged and every task's Swahili reading is recorded; no I-001 precondition); S11 (the hosted copy has not been updated from main since 1756d3c); S7 (`pex.sh check-drift I-002` before the sitting shows main at TASK-023's merge and nothing else); S6 (every value the sitting submits is made up; visitors' plans are not touched beyond the release's deletion); log markers of at least 16 random characters, never short digit runs (T-035 lesson); VER-205.
Permissions-and-dependencies: none (komy's existing console access to the copy)
Migration: run the release's migrations on both databases as the existing schema owner, as the runbooks at Base-sha describe, after a platform backup.
Rollout: one guided sitting; the planner left on at the end (v018, Q-176). The lead then hands the deploy end time to I-001 for its new day 0.
Rollback: the switch off at once (komy, guided); redeploying 1756d3c is possible but brings back refusals, so the path is forward.
Observability: the deploy end time, image ids, plan count before and after, and komy's page after the sitting, recorded in the evidence.
Documentation: evidence/I002-TASK-024/ in claude30 (guide and sitting record); no repository change.
Open-questions: none

### Acceptance criteria
| AC | Criterion | Verification | Environment | Fixtures | Tolerance | Method | Evidence owner |
| --- | --- | --- | --- | --- | --- | --- | --- |
| AC1 | Before the deploy: check-drift shows main at TASK-023's merge with only this packet's merges since Base-sha; every task's Swahili reading is recorded; and the copy still runs 1756d3c, showing nobody updated it during the hold (Q-177). The sitting record states that I-001's 8-day run with day 0 2026-12-11 is void (Q-176) and that a new I-001 day 0 follows this deploy, and it gives the deploy end time. After komy's deploy: the copy runs that commit; the plan count of the old shape is 0; a made-up old link recorded before the deploy answers the "expired" page; and every value submitted in the sitting is made up. | VER-014 | hosted test copy | made-up old link and fixtures from the guide | exact | guided sitting with console and browser | tester; data-owner for the inspection |
| AC2 | komy reads, by name only, the copy's environment: no Claude key and no picture key holds a value, and the stand-in is on. A made-up submit makes no outbound connection to any AI service, as the copy's records show. | VER-205 | hosted test copy | one made-up submit | 0 outbound AI connections | inspection and record check | data-owner; tester records |
| AC3 | After made-up submits, opens, mistyped and deleted links with markers of at least 16 random characters, a search of the journal, the database log and the front door's output finds no marker, token or answer. | VER-201 | hosted test copy | the guide's markers | 0 matches | guided log search | tester |
| AC4 | VER-002, product-owner inspection part. komy opens the form on his tablet in Swahili and English, submits the guide's made-up "fits" fixture and mixed fixture, and records that the space check, budget check, money rows and lines and the warnings read as intended. | VER-002 | hosted test copy, komy's tablet | two made-up fixtures | none (komy's judgement recorded) | inspection | product-owner |
| AC5 | VER-031, product-owner inspection part. komy submits the guide's made-up far-too-small fixture and records that the "not enough" top line comes first and the two fixed lines read as "do not build or borrow for this". | VER-031 | hosted test copy, komy's tablet | one made-up fixture | none (komy's judgement recorded) | inspection | product-owner |
| AC6 | VER-025, product-owner inspection part. komy submits the guide's made-up money-short fixture and a water-"none" fixture, and records that the "about X more" range and the honest-advice lines read as intended. | VER-025 | hosted test copy, komy's tablet | two made-up fixtures | none (komy's judgement recorded) | inspection | product-owner |
| AC7 | At the end, komy's planner page shows the sitting's counts (requested, invalid inputs and the rest) and no plan. The planner switch is left on (v018, confirmed with Q-176), checked by opening the form. | VER-022 | hosted test copy | the sitting's submits | exact counts | inspection and browser check | tester |
