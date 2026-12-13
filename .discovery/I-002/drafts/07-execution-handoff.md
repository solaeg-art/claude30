# Execution handoff packet

> Author: delivery slicer. Covers the Now slice only. This is a contract, not
> implementation micromanagement: fix outcomes, constraints, interfaces, and
> accepted decisions; never prescribe source files, classes, algorithms, or
> estimates unless an approved ADR makes them contractual. The execution
> planner owns file scope. One task has 1 to 7 acceptance criteria; split a
> larger slice into several trace-linked tasks.
>
> Draft for the next handoff freeze after v040 (2026-12-13): SLICE-010 of
> delivery v012, built on requirements v029 and design v020. Handoff v040
> (approved 2026-12-12T23:43:51Z) was invalidated when TASK-025 hit stop
> S9: the house view needs part heights and door and footbath sizes that
> no table or stored output held at 4aedfda. komy answered Q-191 ("Add
> them to the tables properly") and Q-192 ("Draw it, mark it not to
> scale"), and design v020 builds them in. This draft changes only what
> v020 forces:
> - **New TASK-033, run first, before TASK-025:** the made-up house-parts
>   table with its build and load refusals, and the engine's stored house
>   part sizes (ADR-003 (9), ADR-024 (1a), (8)). Why a separate task
>   before the spike rather than inside it: ADR-011 (1) lets the drawing
>   read only stored engine outputs, so the sample needs them, and Q-191
>   rules out example sizes; the table, its refusals and the stored
>   outputs need 7 criteria of their own, which TASK-025 (7 already)
>   cannot hold; and TASK-033 is held with the spike, merging only after
>   komy's yes on TASK-025, so the spike gate is unchanged: nothing of
>   SLICE-010 joins main before that yes (S12). The id TASK-033 is new so
>   that TASK-025 to TASK-032 keep their ids and building records (T-045
>   for TASK-025, still a draft spec).
> - TASK-025 draws stored values, uses all seven labels on the smallest
>   house plus one dashed not-to-scale part, and reads the new wording
>   entry `drawing.part_not_to_scale`.
> - TASK-027's materials figures use the stored part values, and one that
>   needs a no-source part shows the no-figure line. TASK-029 draws the
>   no-source rule (ADR-011 (3a)) with fixtures (i) to (iii), and tests
>   the materials list and the drawing together on a no-source part.
> - TASK-033 carries a made-up case refusing a fully sourced version
>   whose stored heights are out of order, a door as high as the eave
>   included (design-020 observations).
> - One more test file, `tests/test_planner_fit_tables.py`, may change to
>   list the new table; that needs the sponsor's allowance (see
>   "Approvals").
>
> Draft for the handoff freeze after v037 (2026-12-12), kept for the
> record: SLICE-010 of delivery v011, built on requirements v029 and
> design v017. Handoff v037
> (SLICE-009, TASK-017 to TASK-024) is finished and invalidated. Its tasks
> are done and are not listed or run again here (building records
> `.agent-pipeline/tasks/T-036.md` to `T-043.md`). This packet's tasks are
> TASK-025 to TASK-032. TASK-025 is SPIKE-010, the drawing sample komy
> judges. Its yes or no gates every other task.
>
> This draft answers readiness-034 (NOT READY on v038), with komy's choice
> "Add them to SLICE-010":
> - F-108: TASK-028 carries FR-016's step 2 part, VER-027 (AC4) and
>   RISK-013, and the warmth-method word list is a refused kind (AC3). To
>   keep 7 criteria, the county-note check over the finished step 2 page
>   moves from TASK-028 to TASK-030 (AC5); siting-distance replies stay in
>   TASK-028 AC3. Delivery v011's SLICE-010 now links FR-016 and RISK-013
>   (Gate 5 reopen).
> - F-109: TASK-025 has a VER-017 reading criterion (AC7) and a reading
>   table.
> - O-8 to O-11 are taken as wording: TASK-028 AC3's list is complete,
>   TASK-026 AC1 says "any number", the standing approval is recorded in
>   each task file first, and TASK-025's missing stored heights are S9.

## Packet
Initiative: I-002
Requirements-baseline: v029 sha256:8eea7fa145243e8878a57036c83ae48b3603c72113fb0eb796d5694b79ce664f
Design-baseline: v020 sha256:5110a5113a91032a0477c9e2078e376bd4cb6e2a4561075369d09871a1e71331
Delivery-baseline: v012 sha256:70770f846f8030196c7858b9673f33e18e6d7a2f876514e32f7b6663cbd4b317
Slice: SLICE-010
Repository: /home/user/nakuru-poultry-platform
Target-branch: main
Base-sha: 4aedfda162c7060d8fceaf153cb6adaf61380595
Clean-tree-policy: execution starts from a clean tree with HEAD at Base-sha. Read-only on 2026-12-12: HEAD, local main and origin/main are 4aedfda and the working tree is clean (see "Repository"). Tasks run in the order under "Task order". Each starts from main as left by the previous task's merge, except that TASK-025 starts from TASK-033's reviewed and tested head. **TASK-033 and TASK-025 merge only after komy's recorded yes on TASK-025, TASK-033 first, each having passed its review, its tests and CI at its own head. Each of TASK-026 to TASK-031 merges to main as soon as it passes its review, its tests and CI at its own head** (komy, Q-178). Swahili lines are read before each merge, as "Accepted non-blocking uncertainties" says. **Hosted-copy hold (lead-owned):** from the start of TASK-033 until TASK-032's guided sitting, nobody updates the hosted test copy from main. That covers this packet, I-001, platform fixes and owner-requested changes like T-044. The copy changes only in TASK-032's guided sitting, and never during I-001's 8-day test, whose new day 0 falls after 2026-12-12T23:14:36Z. The lead holds this condition and checks it before each merge and before TASK-032.
Prohibited-paths: everything outside these allowed areas: (a) the planner module `apps/planner/`, including new migrations (existing migration files stay byte-identical); (b) the planner's own page templates under `templates/planner/`, except `_front_link.html`, `_marker.html` and `_tab.html`, which stay byte-identical (ADR-015, VER-211); (c) planner test files only as "Planner tests at the base" allows, plus new planner test files and fixtures; (d) new evidence files under `docs/evidence/` for TASK-025 to TASK-031 and TASK-033. Prohibited in particular: `templates/web/`, `config/` (settings and URLs included), `apps/core/` (the job list included), `apps/ops/`, `deploy/`, `docs/runbooks/`, dependency files, CI configuration, and every test file or line not named below as changeable.
Agent-toolkit-version: v1.0.2
Agent-toolkit-commit: 2db06e7f2ed25721f86de3aa95561f166d9c67c8
Build-test-constraints: the platform stack as at Base-sha: Django 5.2, PostgreSQL 16 with the planner's second database in the same server on test copies and in CI, gunicorn. No new runtime or test dependency. No network in any test. Both AI stand-ins are on, and no AI key exists in any test setting (VER-205). The build's automatic test run keeps the planner switch at its default, off (Q-103 A); the planner's own tests switch it on. Money uses exact decimals. The existing no-fee and money-path build checks run unchanged over the planner's code and fixed texts (CON-002, CON-006). The drawing is inline SVG with no outside resource or font (ADR-011 (5)). Browser checks (label overlap at 360 pixels, VER-211) use a current browser engine already available to the test environment, with no new dependency. Base CI: main's own run on 4aedfda, run 49035867757 (check, push, success), "1935 passed, 6 skipped in 684.25s". That run is the base for every "skips as at Base-sha" tolerance below: 6 skipped at Base-sha.
Handoff-consumption: git-reference

## Repository
Execution repository solaeg-art/kenya-poultry, read-only clone `/home/user/nakuru-poultry-platform`. Read on 2026-12-12: HEAD, local `main` and `origin/main` are 4aedfda162c7060d8fceaf153cb6adaf61380595, equal to MANIFEST.md "Base-sha", and the working tree is clean.

**What changed since delivery v012's base, 5407f99.** Exactly one merge: pull request 37 (4aedfda, branch `t-044-planner-colours`, commits 2613373 and 55a9450), building-team task T-044. komy approved it directly on 2026-12-12 to give the planner pages the website's green colours. It was done outside the I-002 packet chain, after SLICE-009 had finished. `git diff --name-only 5407f99 4aedfda` lists only `templates/planner/form.html`, `link.html`, `page.html` and `plan.html`, with 66 lines added and none removed. Every added line is CSS inside each page's existing `<style>` block: colour variables, background, link, heading, button, box and border rules, and an `@media print` block that keeps print black on white. No markup, wording, template logic, Python, migration, test, shared partial (`_front_link.html`, `_marker.html`, `_tab.html`) or shared style file changed. The hosted test copy took 4aedfda in a guided sitting with komy that ended at 2026-12-12T23:14:36Z (`evidence/T-044-colours/sitting.md`). No migration ran and no setting changed. The planner is left on, and I-001's 8-day test day 0 moved to after that time.

**Assessment: packet-only.** Nothing in the change touches an approved outcome, constraint or interface:
- the pages' contents, order, fixed lines and addresses are unchanged (FR-001, FR-002, ADR-005, ADR-023 (1));
- no shared page or style changed (ADR-015, VER-211);
- no test changed (CON-001, VER-013).

Three effects carry into this packet:
- each planner page is about 1 KB heavier. The form, step 1, step 2 and drawing weights (NFR-001, VER-010) are measured at this base and at the final head, never against an older recording;
- the print rules added for the existing pages must keep the drawing's own print layout and the fixed lines legible on paper (ADR-011 (5), ADR-023 (5)). TASK-029 checks the printed drawing on this base;
- step 2's new page parts follow the same colour rules. That is a delegated style choice, within ADR-011 and NFR-001.

So the base moves from 5407f99 to 4aedfda with no change to any approved id. The T-044 merge would have been drift under handoff v037's stop S7 had SLICE-009 still been running. It was not, so v037 needs nothing.

## Blocking questions
none

## Accepted non-blocking uncertainties
- **Q-178 (komy, 2026-12-12, "Yes, as each task passes").** SLICE-010's tasks join main as each passes, while I-001's new 8-day test runs. Main merges do not change the hosted copy. I-001's own plan handles any refresh its day-8 check needs from a moved main.
- **Hosted copy and I-001.** The hosted test copy runs 4aedfda with the planner on (v018) and is not changed after the T-044 sitting while I-001's 8-day test runs. That test's new day 0 is after 2026-12-12T23:14:36Z. TASK-032, the one guided hosted sitting of this slice, starts only once the I-001 lead has recorded that the 8-day test has ended (its day-8 check done), or once komy records in writing a different window. Main holds a partly built step 2 between TASK-027's merge and TASK-031's. The hosted-copy hold (Clean-tree-policy, stop S11) keeps that off the copy.
- **Q-179 (komy, 2026-12-12, "Change the Swahili wording").** At the TASK-024 sitting komy mixed up the water and power lists' "Hakuna" choices. Only the Swahili wording entries of those two choices change, so each names what is absent. The form's fields, order, values and checks stay as built (ADR-016). TASK-026 carries it.
- **Q-180 to Q-186 (written into requirements v029) and Q-188, Q-189 (design v017).** The number rule follows DEC-033. Ordinals are refused in Claude's text in any sense, and "mara moja" stays allowed. VER-039 measures real replies before launch, in SLICE-015, not here. The kienyeji label is month 6. Step 1's top-line money range carries no month or flag, while step 2's carries "Last checked in [month]" and the flag. NFR-002 timing includes cut-plan submits. Labels count week 1 as days 1 to 7 and month 1 alike. TASK-026 brings the step 1 that SLICE-009 built under v026 to these rules where its code at Base-sha differs. Step 2's own parts are built to them from the start.
- **Q-190 (komy, 2026-12-12, "Confirm all three").** Requirements v029 readings 66 (a), (c) and (d) are confirmed. Printed step 1 keeps step 1's rule. NFR-006 holds at least one text of each kind per language within its existing counts. On step 1 the "not enough" range carries neither month nor flag, and both show in the budget check. Reading 66 (e) binds SLICE-015 only.
- **The allow-list review (design v017 ADR-004 (3a)).** Whether "once" and "at once" state an amount, and so are refused, or join the allow-list is decided in the allow-list review in TASK-026. The independent reviewer reviews the list, and komy records yes to its entries as risk-owner. The NFR-006 set then holds the matching English case beside the Swahili "mara moja".
- **Swahili reading (VER-017, made-up test-copy part only).** The Q-090 practice applies: before a task merges, komy, or a Swahili speaker he trusts, reads every new or changed Swahili wording line it adds beside its English line, and records that each reads naturally and says the same. His standing approval of 2026-12-12 moved this reading to one sitting, but it covered TASK-020 to TASK-023 only. If komy gives a new written standing approval for SLICE-010 that moves the reading to one sitting before TASK-032, the lead records it in each task file before any task relies on it, and the readings then happen before TASK-032 instead of before each merge. Until it is recorded in a task's file, that task merges only after its reading. At the handoff v040 approval komy gave that standing approval for TASK-026 to TASK-031, with one reading before TASK-032 ("Same as step 1"). v040 is invalidated; komy's answer that it carries over is given at this packet's handoff authorisation, where the lead records it. TASK-033 and TASK-025 are outside it: TASK-025's new lines, `drawing.part_not_to_scale` among them, are read before it merges (TASK-025 AC7). Either way no line reaches the hosted copy before it is read. The formal approval of the whole wording list (Q-070), the translator's texts and the lawyer's checks (LP-P3, LP-P4) come before launch, in SLICE-015 and SLICE-016.
- **Q-025 (open, non-blocking).** NFR-002's 60 seconds is measured and reported (TASK-031 AC4), not used as a stop.
- **VER-202 is verified in part here.** The automated part runs with 4 Confirm requests held on a delayed text stand-in (TASK-031 AC5). The hosted part with 4 Confirm requests waiting for slow stand-in pictures needs the picture loop, so it belongs to SLICE-012. Holding requests on the hosted copy would also need a setting change there, which this packet does not make.
- **Tables and wording on test copies.** Every table value is made up, with a made-up source record and a made-up approval, marked unchecked (ADR-003, CON-004). Every new farmer-facing line is a made-up wording entry marked unapproved, in English and Swahili. The rent of a ready-built house may have no made-up source, to exercise the no-figure path (FR-021).
- **What this slice does not build, and must not build ahead of its slice:**
  - the Claude pot, set-asides, their release on step 2 or deletion, the late-confirmer check and the shared pause message (SLICE-011);
  - pictures, the picture blocks, "Show pictures", picture addresses, the picture-company line in the notice and in "What we keep", and the Confirm wait for pictures (SLICE-012);
  - daily limits, the short-failure retry and alerts (a) to (c) (SLICE-013);
  - the harm pause, Confirm during a pause, remakes and notices (SLICE-014);
  - production startup checks and VER-039 (SLICE-015).

  Where design flow 4 orders a step that belongs to one of these (the locked step, keeping set-asides, the picture marks and the wait), that step is absent here and the remaining steps keep design order: plan-row lock, then the running-attempt check, then Claude, the check, the layout and the count.
- **Sensitive workflows** are enabled without the toolkit's live acceptance run. komy accepted this as risk-owner (Q-097). This packet records no acceptance of its own.

## Approvals and residual-risk acceptance
- requirements/v029 sha256:8eea7fa145243e8878a57036c83ae48b3603c72113fb0eb796d5694b79ce664f: approved by komy (product-owner) on 2026-12-12T18:49:09Z (receipt user-turn:2026-12-12/Approve version 29).
- design/v020 sha256:5110a5113a91032a0477c9e2078e376bd4cb6e2a4561075369d09871a1e71331: approved by komy (architect, risk-owner, data-owner) on 2026-12-13T03:53:12Z (receipt user-turn:2026-12-13/Design v20: Approve and accept): stored house part sizes, the drawing reading only stored outputs, the dashed not-to-scale rule for no-source parts and the build refusal of out-of-order tables become fixed for SLICE-010. RISK-001 was accepted in its v020 wording at that approval. It replaces design/v017 (approved 2026-12-12T23:04:21Z, with RISK-208 accepted in its v017 wording, which stands).
- delivery/v012 sha256:70770f846f8030196c7858b9673f33e18e6d7a2f876514e32f7b6663cbd4b317: approved by komy (product-owner, delivery-rep) on 2026-12-13T06:39:04Z (receipt user-turn:2026-12-13/Approve version 12). This is the packet's Delivery-baseline: slice order as v011, with SLICE-010 adding the house-parts table and stored part sizes step and the dashed not-to-scale rule; estimates stay with the building team.
- **Sponsor's allowance (CON-001, ADR-018).** At the handoff v040 approval (2026-12-12T23:43:51Z, receipt user-turn:2026-12-12/Authorise version 40) komy as sponsor allowed the test changes then listed under "Planner tests at the base", nothing beyond them. v040 is invalidated; komy's answer, covering the v040 list unchanged plus the one addition marked "(v020)" below, is given at this packet's handoff authorisation, where the lead records it. No listed test changes before that allowance is recorded, and any change beyond the list needs a new one.

Residual risks accepted by komy as risk-owner for their current wording (MANIFEST.md "Risks"; RISK-208 for its v017 wording; RISK-001 for its v020 wording, which adds that a farmer or fundi may read a size off a dashed, not-to-scale part) and linked to this slice: RISK-001, RISK-002, RISK-003, RISK-004, RISK-005, RISK-007, RISK-008, RISK-010, RISK-011, RISK-012, RISK-013 (carried by TASK-028 for step 2's roadmap, readiness-034 F-108), RISK-016, RISK-019, RISK-201, RISK-203, RISK-208, RISK-219, RISK-220, RISK-223, RISK-224. Q-187, whether RISK-012's likelihood still holds, stays open with the risk-owner until the VER-039 report (SLICE-015). Execution never accepts a risk.

## Change control
Material requirement or design changes found during execution return to the owning gate through the pre-execution lead (`pex.sh reject` / `pex.sh invalidate`). Execution never absorbs them silently.

### Stop-and-return conditions
Execution stops the affected task and reports to the pre-execution lead, with the evidence, without working around it, when any of these occurs:

- S1 (CON-001, VER-013): any test or build check present at Base-sha fails, or would pass only by changing a file or line that "Planner tests at the base" does not allow, or before the sponsor's allowance is recorded.
- S2 (ADR-017, VER-214): a requirements fixture's figures, lines, labels or pinned values cannot be reproduced exactly by a count that follows ADR-017 as written. That includes the v029 label months and weeks (ADR-017 (13)). No fixture value, expected line or tolerance may be changed to make it pass.
- S3 (FR-003, NFR-006): the NFR-006 set shows any bad text shown, or more than 1 good text in 10 withheld, in either language. The lead takes this to komy as risk-owner. No text is removed from the set and no threshold is relaxed.
- S4 (Q-178): a task other than TASK-032 would deploy to the hosted test copy or change one of its settings. Or a task would merge before it has passed its own review, tests and CI, or out of task order, or before its Swahili reading is recorded where the Q-090 practice applies (that is, unless komy's standing approval for SLICE-010 is already recorded in that task's file). Or TASK-032 would start before TASK-031 has merged and every reading is recorded.
- S5: any new runtime or test dependency, new permission, outside service or outbound connection is needed, or any change to a prohibited path: shared templates and styles, URLs, settings, the job list, the ops module, deploy files, runbooks.
- S6 (CON-004): any step needs real data, or a copy the team builds or tests on is found to hold data that is not made up. Exception: plans visitors enter on the hosted test copy while the planner is on (komy's v018 decision). They are not touched and are not S6.
- S7: before any task starts, and before TASK-032's sitting, `pex.sh check-drift I-002` shows that main has moved from Base-sha by anything other than this packet's own merges, made task by task. A merge from I-001, a platform fix or an owner-requested change like T-044 counts as drift. Reject to readiness rework; the slicer assesses the changed paths. Never substitute a SHA.
- S8 (hosted measurement validity, not a failure): the hosted test copy or komy is not available for TASK-032. Report to the lead; nothing else is affected.
- S9: the approved design does not say something a criterion needs, and no delegated choice covers it. Ask through the lead; do not guess.
- S10 (CON-001, ADR-018, RISK-223): a kept test file can pass only by changing one of its lines. Or a new count, column, table, answer key or wording would change what a kept test asserts. That includes a new table in the planner database, which `tests/test_planner_migration_check.py` refuses.
- S11 (hosted-copy hold): between the start of TASK-033 and TASK-032's sitting, anyone needs to update the hosted test copy from main, or it is found to have been updated, or TASK-032 would run during I-001's 8-day test. Execution stops and reports to the lead, and komy decides.
- S12 (SPIKE-010, DEC-024): komy says no to the drawing sample and then no to the fallback. Everything stops: neither TASK-033 nor TASK-025 merges, no other SLICE-010 task starts, and the lead returns the drawing to Gate 3 (DEC-024) through `pex.sh reject`.

### Planner tests at the base (CON-001, ADR-018, VER-219)
Read-only at Base-sha 4aedfda. Each changed or removed planner test is named in the evidence of the task that changes it, test by test, with the property it checked and the test that now covers that property. These changes need the sponsor's allowance (see "Approvals").

- **Kept, byte-identical, must pass at every task head:**
  - `tests/test_planner_link.py`, all of it. Its lines 183 and 200 assert that a step 1 page shows no drawing. They stay true, because step 1 never shows a drawing (FR-002); the drawing shows on step 2 only;
  - `tests/test_planner_logs.py`, `tests/test_planner_cookieless.py`, `tests/test_planner_job.py`, `tests/test_planner_rights.py`, `tests/test_planner_concurrency.py`, `tests/test_planner_threads.py`, `tests/test_planner_switch.py`, `tests/test_planner_db_error_log.py`, `tests/test_planner_migration_check.py` and `tests/test_planner_styles.py`;
  - the three `tests/test_numreader_*.py` files;
  - SLICE-009's engine, table, money and failure-path tests: `tests/test_planner_fit_engine.py`, `test_planner_money_count.py`, `test_planner_money_fit.py`, `test_planner_money_order.py`, `test_planner_table_errors.py` and `test_planner_fr009.py`;
  - every test outside the planner.
- **Constraints the kept tests put on this slice:**
  - the planner database holds only the plan table and the migration record, so step 2's outputs and the plan's state live on the plan row;
  - the four outcome kinds and totals `tests/test_planner_concurrency.py` asserts stay as they are. The step 2 monthly count is kept separately;
  - the fixture name `fr002_example` and the answer keys the kept tests read (`county`, `layers` and the others) stay. So do the wording keys they read, among them `plan_title`, `message_busy`, `warning`, `help_note`, `page_title`, `link_open_button`, `link_help_button`, `plan_link_line`, `expired_text`, `not_available_text`, `komy_title` and `front_link`.
- **Changed, allowed to change only as stated:**
  - `tests/test_planner_check.py`, `tests/test_planner_task021.py`, `tests/planner_nfr006_set.json` and `tests/test_planner_nfr006_set_shape.py`: only to v029's ordinal rule, the allow-list, the refusal reason, the step 2 slot lists and texts, and the rebuilt NFR-006 set. Every other case keeps an equivalent case;
  - `tests/test_planner_money_dates.py`, `test_planner_money_rules.py`, `test_planner_money_evidence.py`, `test_planner_step1.py`, `test_planner_step1_lines.py`, `test_planner_step1_evidence.py` and the helpers `tests/planner_money_evidence.py` and `tests/planner_step1_evidence.py`: only assertions about (i) label months and weeks (ADR-017 (13)), (ii) the step 1 top-line and budget-check month and flag placement (FR-020, ADR-023 (1)), (iii) the two Swahili "none" labels (Q-179), and (iv) the Confirm button and the rights section that step 1 now shows (design flow 2 (i), ADR-009);
  - `tests/test_planner_form.py`: only the two Swahili "none" labels (Q-179);
  - `tests/test_planner_counts.py`: only to add the step 2 monthly count to komy's page;
  - `tests/test_planner_plan.py`, `tests/test_planner_rules.py` and `tests/test_planner_task023.py`: only the cases that test the old drawing code (`sketch`, its sizes rule and its wording keys) may be removed or changed. Their successor is TASK-029's drawing tests under VER-034;
  - the helper `tests/planner_plan_fixtures.py`: it may gain confirmed and step 2 fixtures. Every existing fixture name and answer key stays;
  - (v020) `tests/test_planner_fit_tables.py`: only to add the house-parts table (ADR-003 (9)) to its expected table list and expected file listing, if the table sits with the other fit tables. Every other assertion stays, and the new table must pass the file's existing per-table checks (name, version, made-up and unchecked marks, source and approval files). Every assertion of `tests/test_planner_fit_engine.py` stays, so the engine's new stored part sizes are added beside its existing outputs, never in place of them.

### Owner's standing rules
- Made-up data only, everywhere this work builds or tests (CON-004).
- No SMS-provider, payment, credit-bureau or messaging-app integration (CON-002). No charge to farmers anywhere in the planner's code or texts (CON-006).
- Nothing is sent to Anthropic or OpenAI. No key exists on any test copy (VER-205).
- Production receives the merged code with the planner switched off (DEC-016). No production host exists yet (platform LP-1), so no production deployment is part of this slice.
- komy approves each step. Every hosted step is a guided sitting with komy on his tablet (Q-082, Q-086 A). The lead never holds the hosted copy's login.

### Slice-wide fixed decisions
- DEC-002 and ADR-001: the planner is a module inside the platform. Public planner views never read the user, the session or a role.
- DEC-003 and ADR-002: plans live in the planner database, with no backup. Counts live in the platform database and hold nothing about any farmer.
- DEC-037 and ADR-003: versioned tables with a source record per value and an approval per version; "no source" leads to the no-figure line. ADR-003 (9) (design v020, Q-191): the house-parts table with its fixed item list, its build failures and its refusal at load.
- DEC-007 and ADR-004 (design v017): the check runs before any slot is filled. It refuses any number or ordinal outside a slot, unlisted slots and listed terms and phrases, lets through only the reviewed allow-list, and returns its refusal reason.
- DEC-008 and ADR-005: the light link page, buttons that post the token in the body, always-200 answers, the switch-off page, the catch-all route, the error wrapper and the redaction filter. Confirm and delete are new buttons under these same rules.
- DEC-012 and ADR-006: Claude is called in the farmer's request, with the stand-in on test copies, at most 4 calls at once, and a 90-second budget, all unchanged.
- DEC-014 and ADR-009: "What we keep" and "Delete my plan now" on the plan page.
- DEC-024 and ADR-011: our drawing is a scaled site plan and a 3D-style view per house design, as inline SVG from the plan's stored engine outputs only (ADR-011 (1)); a part stored as "no source" follows the fixed dashed not-to-scale rule (ADR-011 (3a), design v020, Q-192).
- DEC-016 and ADR-014: the production switch is off by default, unchanged.
- ADR-015: shared files are unchanged in this slice.
- DEC-031 and ADR-016: the form and its checks are unchanged, apart from the two Swahili wording entries (Q-179).
- DEC-022 and ADR-017: one month-by-month count, with v017's label rule (13).
- DEC-025 and ADR-018: kept parts stay byte-identical; changed tests are named.
- DEC-033 and ADR-023: the planner lays out every number and fixed line in step 1 and step 2. Claude writes explaining sections with slots only.
- DEC-025 and ADR-024: the engine, the layout and the same-share cut, unchanged, except that the engine now also stores each house design's part sizes and the house-parts table's version (ADR-024 (1a), (8), design v020, Q-191), and materials quantities that depend on them use those stored values.

### Task order
1. TASK-033 (the house-parts table and stored part sizes, SPIKE-010's input step) runs first, then TASK-025 (SPIKE-010) from TASK-033's reviewed and tested head. Neither merges, and nothing else starts, until komy's yes on TASK-025 is recorded (S12). After the yes, TASK-033 merges, then TASK-025.
2. Then TASK-026, TASK-027, TASK-028, TASK-029, TASK-030 and TASK-031 are built in that order. Each merges to main as soon as it passes, with its Swahili reading recorded as the reading rule says, before the next starts from the new main (Q-178, S4). Nobody updates the hosted copy meanwhile (S11).
3. TASK-032, the one guided hosted sitting, runs once TASK-031 has merged, every reading is recorded, `pex.sh check-drift I-002` shows only this packet's merges, and I-001's 8-day test has ended.

SLICE-010 is finished when TASK-032 passes.

## TASK-033 - The house parts the drawing names come from a made-up house-parts table and are stored with each plan's house design (SPIKE-010's input step)
Owning-gate: 6
Links: SLICE-010, FR-022, BR-002, BR-003, CON-004, RISK-001, RISK-008
Verification: VER-029, VER-034, VER-013
Problem: at Base-sha 4aedfda the made-up house table and the plan row hold only each type's width, smallest and largest length and step. The eave, ridge and dwarf-wall heights and the door and footbath sizes that the house view draws are in no table and no stored output, so TASK-025 stopped at S9. komy chose to add them to the tables properly (Q-191), and design v020 sets how.
Actor: the planner, sizing each house design; komy as product-owner and architect; TASK-025, which draws only stored values.
Outcome: a made-up house-parts table, linked to the house table and keyed by bird type and house width, holds the seven overall part sizes with their records. Its versions are refused at build and at load when incomplete, out of order or leaving no room for a placeholder. The engine stores each house design's overall size and part sizes, a "no source" part as "no source", with the table's version.
Business-value: every size on the farmer's build-from drawing traces to a dated source and komy's approval (OUTCOME-001, BR-002, FR-022).
Risk-class: sensitive
Risk-class-rationale: house sizes people may build from (RISK-001), and a new table the materials list also reads (RISK-008).
Smallest-viable-slice: the table with its records and refusals, and the stored part sizes, reached from no page. Drawing them is TASK-025 and TASK-029.
Why-not-smaller: ADR-011 (1) lets the drawing read only stored engine outputs, so the table without the stored outputs gives the drawing nothing. The refusals are what keep the builder from ever choosing a size for a broken version (ADR-011 (3a)).
Blast-radius: none for farmers: step 1 shows no house parts, and nothing draws them until TASK-025 and TASK-029. Plan rows made after the merge carry the stored part sizes. Every copy that loads the tables runs the new refusals.
In-scope: ADR-003 (9): the made-up house-parts table, keyed by type and house width, one standard house design per type and width, items exactly eave height, ridge height, dwarf-wall height, door width, door height, footbath length and footbath width, each with low, typical and high ends and a `use` column, its own made-up source record (one row per value) and made-up approval naming its fingerprint, marked made up and unchecked (CON-004); the loader refusing any other item; the build failing, and loading refusing the version at startup, when any width the house table can give for a type lacks a row for any item, when a version's stored heights are out of the strict order dwarf wall < door top < eave < ridge (D < H < E < R) at the end each row's `use` column names, or when any no-source height's placeholder interval [L + m, U - m] of ADR-011 (3a) is empty. ADR-024 (1a) and (8): each house design stored in the engine's outputs with its overall length and width and the seven part sizes at the end the `use` column names, a "no source" value stored as "no source", never a number, and the house-parts table's version and fingerprint among the versions used. The made-up refusal cases named in the criteria, as test-only versions.
Out-of-scope: drawing anything (TASK-025, TASK-029); materials figures (TASK-027); production's refusal of a version without komy's approval or with a value lacking its source row (ADR-003 (5), with the other tables in SLICE-015); real published part sizes (SLICE-015); the picture request and the house-details fingerprint, which never carry part sizes (ADR-024 (1a)).
Fixed-decisions: DEC-037 and ADR-003 (9) (design v020); DEC-025 and ADR-024 (1a), (8); DEC-024 and ADR-011 (3a)'s height order and placeholder bounds; Q-191 ("Add them to the tables properly"); Q-192; Q-122 (overall sizes only).
Delegated-choices: the table's file and column layout within ADR-003 (design "Delegated to implementation"); where the table sits beside the other fit tables; how the stored part sizes sit on the plan row, within the kept-test constraints; the made-up values, chosen so the order and room checks pass for every type and width; the wording of the refusal message, which names table, version and reason.
Constraints: CON-004 (made-up values, marked unchecked); BR-003 and Q-122 (no beam or post size, post spacing, foundation depth or roof strength in any table or output); the planner database keeps only the plan table and the migration record (S10); every assertion of `tests/test_planner_fit_engine.py` stays; `tests/test_planner_fit_tables.py` changes only as "Planner tests at the base" (v020) allows; step 1's figures and pages are unchanged; S1, S5, S9 and S10. Adds no farmer-facing wording.
Permissions-and-dependencies: none
Migration: none expected (tables are files; the stored part sizes ride in the plan row's existing engine outputs). If a column is needed, an additive migration on the planner database's plan table only.
Rollout: merged to main only after komy's yes on TASK-025, just before TASK-025's merge, and after its own review, tests and CI pass (Q-178, S12). TASK-025 starts from its reviewed and tested head.
Rollback: revert the merge; nothing draws the stored sizes until TASK-025 merges.
Observability: none at run time beyond the refusal message at load.
Documentation: docs/evidence/TASK-033-evidence.md: the house-parts table summary for komy's inspection, the stored outputs for one fixture per type and width, the refusal runs, and the changed test named with its property.
Open-questions: none

### Acceptance criteria
| AC | Criterion | Verification | Environment | Fixtures | Tolerance | Method | Evidence owner |
| --- | --- | --- | --- | --- | --- | --- | --- |
| AC1 | The made-up house-parts table names itself and its version, is keyed by bird type and house width, and holds exactly the seven items, each with low, typical and high ends and a `use` column. It has one made-up source row per value and a made-up approval naming its fingerprint (the hash of its bytes), and is marked made up and unchecked. Every engine output names the house-parts table, its version and its fingerprint among the versions used. | VER-029 | build, made-up tables | the house-parts table files and the requirements' engine fixtures | exact | automated test | tester |
| AC2 | For each type and each width the house table can give, the engine stores the house design's overall length and width and the seven part sizes, each equal to the house-parts table's value at the end its `use` column names. A value recorded "no source" is stored as "no source", never as a number. No other part item is stored. Changing one table value changes that stored value and nothing else. | VER-034 | build, made-up tables | one fixture per type and width; a test-only version with one "no source" value | exact | automated test | tester |
| AC3 | Each of these test-only made-up versions fails the build with a named reason, and loading it at startup refuses it, naming table, version and reason, with no plan made from it: a version missing one item's row for one width the house table can give; a version holding an item outside the seven (for example a post spacing). | VER-029 | build and local test copy startup | the two test-only versions | exact | automated test | tester |
| AC4 | Each of these test-only made-up versions fails the build with a named reason, and loading it at startup refuses it in the same way. A fully sourced version whose stored door top is above its eave. A fully sourced version whose stored door top equals its eave, since the order is strict (design-020 observation). A fully sourced version whose ridge is below its eave. ADR-011 (7)'s fixture (iii): layers at 3 m width with the eave "no source", dwarf wall 0.5, door 2.0 and ridge 2.2, where the room is less than twice m. The check uses the end each row's `use` column names. ADR-011 (7)'s fixture (ii) versions (3 m and 9 m with the eave "no source") pass. | VER-034 | build and local test copy startup | the four refused versions and the two fixture (ii) versions | exact | automated test | tester |
| AC5 | komy, as product-owner, reads the evidence's house-parts summary. He records that its items are only the seven overall sizes, that no beam or post size, post spacing, foundation depth or roof strength appears, and that every value is made up and marked unchecked. | VER-034 | evidence document | the house-parts summary | none (yes or no) | inspection | product-owner |
| AC6 | The step 1 page of every requirements fixture, in both languages, shows the same figures and lines as at Base-sha. No page shows a part size. | VER-013 | local test copy, switch on | the requirements' step 1 fixtures | exact | automated comparison with a Base-sha recording | tester |
| AC7 | The full CI suite and build checks pass at the task head. Every kept test passes byte-identical, `tests/test_planner_fit_engine.py` included. The only test file changed is `tests/test_planner_fit_tables.py`, as "Planner tests at the base" (v020) allows, named with its property and covering test. | VER-013 | CI | the full suite | 0 failures; skips as at Base-sha | automated run and diff | tester |

## TASK-025 - SPIKE-010: komy judges a sample of our labelled 3D-style house drawing, and says yes or no
Owning-gate: 6
Links: SLICE-010, FR-022, BR-003, BR-015, NFR-001, CON-005, CON-007, RISK-001
Verification: VER-034, VER-010, VER-015, VER-013, VER-017
Problem: DEC-024 and ADR-011 hold only if the planner can draw a legible labelled 3D-style house view from overall sizes, light enough for phone data, that komy finds appealing enough to be the drawing farmers build from. Nobody has seen one yet.
Actor: komy as product-owner, judging the sample; the planner, drawing it.
Outcome: sample drawings of the smallest and the largest house design in the made-up tables, in English and Swahili, in metres and feet. Each is under 300 KB with no overlapping label at 360 pixels, and komy has recorded yes or no. If the answer is no, the design's fallback has been tried and his second answer is recorded.
Business-value: the farmer's build-from drawing is proven before step 2 is built around it (OUTCOME-001, FR-022, BR-015).
Risk-class: standard
Risk-class-rationale: no farmer-facing change. The drawing code is reached from no page, but a no answer stops the slice.
Smallest-viable-slice: the 3D-style view for two house designs, drawn from the made-up part sizes TASK-033 stores, plus one view with a dashed not-to-scale part, and the evidence komy reads. The site plan, the step 2 page and the fixed texts are TASK-029.
Why-not-smaller: the spike's question (design "Spikes placed") is about the smallest and the largest house in both languages, with all seven size labels on the smallest house and one dashed not-to-scale part (design v020 note for the slicer). Less would not answer it.
Blast-radius: none for farmers. Main gains drawing code reached from no page, and only after komy's yes.
In-scope: ADR-011 (1), (3), (3a) and (6) for the house view: inputs only from the plan's stored engine outputs as TASK-033 stores them (each house design's overall length and width, eave and ridge heights, dwarf-wall height, door width and height, footbath length and width), never from a table; one isometric view per house design; a part stored as "no source" drawn by ADR-011 (3a)'s fixed rule: a plain dashed outline with no fill, every edge depending on it dashed, no dimension line and no number, labelled with its part name and the new wording entry `drawing.part_not_to_scale` (proposed English "No reliable published figure was found. Not to scale."), its extent the fixed placeholder of (3a); named parts (roof, ridge, frame, mesh walls, dwarf wall, mesh door, footbath), each with a leader line and its overall size; labels from the wording list in the page's language and the farmer's unit (feet with one decimal); inline SVG with no outside resource or font. The design's fallback if komy says no: fewer labels on the view and a callout list of the parts beside it.
Out-of-scope: the house-parts table, its refusals and the stored part sizes (TASK-033); the site plan and land outline, the step 2 page, the drawing's fixed texts and print page (TASK-029); ADR-011 (7)'s fixtures (ii) and (iii) and the materials figures (TASK-029, TASK-033); removing the old drawing code (TASK-029); AI pictures (SLICE-012).
Fixed-decisions: DEC-024 and ADR-011 (design v020); Q-191 (stored sizes, no example sizes); Q-192 (a no-source part drawn, marked not to scale); Q-122 (overall sizes only, never a beam or post size, post spacing, foundation depth or roof strength); Q-137 and Q-154 (house per type, several houses of at most the largest size, shown later in TASK-029).
Delegated-choices: SVG style and label placement within ADR-011 and NFR-001 (design "Delegated to implementation"); which made-up house rows count as the smallest and largest design, stated in the evidence; how the samples are shown to komy (screenshots at 360 pixels and a printed page or a PDF).
Constraints: CON-005 (copy nothing from the 14 TikTok images, the 7 labelled pictures or the Ghanaian plan, VER-015); CON-007 (metres or feet); BR-003 (no structural figure); CON-004 (made-up sizes); S1, S5, S9 and S12 apply. New Swahili lines, `drawing.part_not_to_scale` among them, are read before merge (AC7). The drawing code reads no table and has no input for a beam or post size, post spacing, foundation depth or roof strength (ADR-011 (1)). A placeholder is never stored, labelled or shown as a number. If a size the view needs is not among TASK-033's stored outputs, that is S9, not a value written in.
Permissions-and-dependencies: none
Migration: none
Rollout: starts from TASK-033's reviewed and tested head. Merged to main only after komy's yes, right after TASK-033 merges, and after its own review, tests and CI pass (Q-178). Reached from no page until TASK-029.
Rollback: revert the merge; nothing uses the code yet.
Observability: none at run time. The evidence keeps the sample SVGs, their sizes and the overlap report.
Documentation: docs/evidence/TASK-025-evidence.md: the samples (English and Swahili, metres and feet), their weights, the 360-pixel overlap report with screenshots, komy's answers with dates, if used the fallback samples, and the reading table of the new Swahili part labels and `drawing.part_not_to_scale`.
Open-questions: none

### Acceptance criteria
| AC | Criterion | Verification | Environment | Fixtures | Tolerance | Method | Evidence owner |
| --- | --- | --- | --- | --- | --- | --- | --- |
| AC1 | For the smallest and the largest house design in the made-up tables, in English and Swahili and in metres and feet, the code draws one isometric view per design from the stored engine outputs only. The view names the roof, ridge, frame, mesh walls, dwarf wall, mesh door and footbath, each with a leader line. On the smallest house all seven size labels show: eave height, ridge height, dwarf-wall height, door width, door height, footbath length and footbath width. Every size label and drawn height equals the stored value, which equals the house-parts table's value, in the farmer's unit (feet with one decimal). No beam or post size, post spacing, foundation depth or roof strength appears. With ADR-011 (7)'s fixture (i) (a test-only made-up house-parts version with the layers ridge height "no source"), the ridge and the roof are drawn dashed with no fill, no dimension line and no number, labelled with the part name and `drawing.part_not_to_scale` in the page's language, with the ridge's drawn height equal to (3a)'s placeholder, while every other part keeps its stored labels. | VER-034 | build, made-up tables | two house designs, two languages, two units; fixture (i) in both languages | exact (display rounding per ADR-017 (12)) | automated test reading every label and drawn height | tester |
| AC2 | Each sample SVG is at most 300 KB and loads no outside resource or font. | VER-010 | build | the 8 samples of AC1 and the 2 fixture (i) samples | at most 300 KB each | file-size measurement and resource scan | tester |
| AC3 | Rendered 360 pixels wide in a current browser engine, no two text labels overlap and no label is clipped, including the smallest house with all seven size labels and the fixture (i) view with its not-to-scale label. The test compares the bounding boxes of every text element and leader-line end, and keeps a screenshot of each sample. | VER-034 | local browser engine | the 8 samples of AC1 and the 2 fixture (i) samples | 0 overlaps, 0 clipped labels | browser rendering and bounding-box check | tester |
| AC4 | komy, as product-owner, sees the samples at 360 pixels and printed, in both languages, the dashed not-to-scale view among them. He records yes or no to "appealing enough to be the drawing to build from" (ADR-011 (6)). If no, the fallback (fewer labels on the view, a callout list of parts beside it) is drawn, AC1 to AC3 pass on it, and komy records a second yes or no. A second no is stop S12: nothing merges and the lead returns to Gate 3 (DEC-024). | VER-034 | evidence document, komy's tablet | the samples, or the fallback samples | none (komy's yes or no recorded with its date) | inspection | product-owner |
| AC5 | komy, as product-owner, records that nothing on the samples reproduces the 14 TikTok images, the 7 labelled pictures or the Ghanaian plan. | VER-015 | evidence document | the samples | none (yes or no) | inspection | product-owner |
| AC6 | The full CI suite passes at the task head. No test present at Base-sha is changed beyond what TASK-033 changed. The new drawing code is reached from no page or address. | VER-013 | CI | the full suite | 0 failures; skips as at Base-sha | automated run, diff and route listing | tester |
| AC7 | VER-017, made-up test-copy reading part only. Before this task merges, every new or changed Swahili wording line it adds is read beside its English line and recorded in the evidence's reading table as natural and the same: the part names roof, ridge, frame, mesh walls, dwarf wall, mesh door and footbath, the size labels, `drawing.part_not_to_scale`, and any fallback callout wording. | VER-017 | evidence document | this task's wording-list diff | no line left marked wrong | inspection | product-owner |

## TASK-026 - The step 1 built under v026 meets requirements v029 and design v017, and the Swahili form's two "Hakuna" choices can no longer be mixed up
Owning-gate: 6
Links: SLICE-010, FR-001, FR-003, FR-019, FR-020, NFR-006, BR-002, BR-010, CON-001, RISK-003, RISK-007, RISK-011, RISK-012, RISK-016, RISK-223
Verification: VER-003, VER-023, VER-214, VER-032, VER-001, VER-013, VER-017
Problem: SLICE-009 built step 1 and its check under requirements v026 and design v015. Since then, v029 and v017 refuse ordinals in Claude's text in any sense, allow a reviewed list of fixed expressions, and need the check's refusal reason and a rebuilt NFR-006 set. They also count label months and weeks from the arrival (Q-181, Q-188, Q-189) and move step 1's money month and flag into the budget check (Q-182, Q-183). And komy picked the wrong "Hakuna" on the Swahili form (Q-179). Step 2 builds on the same check, labels and wording list.
Actor: komy as risk-owner and product-owner; a farmer reading step 1 or the Swahili form.
Outcome: the check, its NFR-006 set, the AI instructions, step 1's labels and its flag placement meet v029 and v017. The Swahili form's water and power "none" choices read differently. Every other step 1 behaviour is unchanged.
Business-value: no ordinal or stray number reaches a farmer, labels say when sales really start, and the form is harder to fill wrongly (OUTCOME-001, FR-003, FR-020).
Risk-class: sensitive
Risk-class-rationale: it changes the safety check on AI text and live step 1 figures and lines.
Smallest-viable-slice: only what differs between the code at Base-sha and v029 and v017 for step 1, with the two Swahili entries.
Why-not-smaller: step 2's texts and labels in TASK-027 and TASK-028 must use the same check and label rule. Leaving step 1 behind would give one plan two rules.
Blast-radius: what step 1 shows and withholds, and the Swahili form's two labels. No page is added; no data changes.
In-scope: ADR-004 (1) to (6) as in design v017, including the ordinal rule, the allow-list (3a) and the refusal reason with its fixed order; ADR-023 (2), so the AI instructions ask for no number outside a slot and no ordinal in any sense; the NFR-006 set rebuilt for v029; ADR-017 (13) and VER-214 (7) label months and weeks on step 1; ADR-023 (1) and (5) for the step 1 top-line and budget-check month and flag, shown and printed (readings 66 (a), (d)); the two Swahili "none" wording entries (Q-179). The planner compares the code at Base-sha with each point and changes only what differs, recording in the evidence which points were already met.
Out-of-scope: step 2 texts and pages (TASK-027, TASK-028); VER-039 and the closed copy (SLICE-015); the short-failure retry and alerts (SLICE-013); any change to the form's fields, order, values or checks.
Fixed-decisions: DEC-007 and ADR-004 (design v017); DEC-033 and ADR-023 (1), (2), (5); DEC-022 and ADR-017 (13); Q-179, Q-181, Q-182, Q-183, Q-184, Q-185, Q-188, Q-189, Q-190; DEC-031 and ADR-016 (form unchanged).
Delegated-choices: the ordinal word lists' wording within ADR-004 (3); the allow-list's entries, through its review; the set's texts within NFR-006's measure; the two Swahili wordings, read by komy; slot names, reply markers and instruction wording (design "Delegated to implementation").
Constraints: the NFR-006 measure as v029 and ADR-004 set it, per language: at least 50 bad and 50 good texts. The bad texts include at least 10 with numbers in words or mixed forms, among them one wrong ordinal, one ordinal equal to the tables and one ordinal stating no amount or timing, and the five borderline texts ADR-004 names. The good texts are slot-only, with at least 10 holding words that look like number words but state no amount, "mara moja" among them. At least 10 bad and 10 good texts carry money. The set must withhold 100 percent of bad texts and at most 10 percent of good. S3 applies. The allow-list holds no ordinal and changes only as a reviewed file with a new fingerprint, rerunning the set. The live planner keeps only the FR-012 counts, never the refusal reason. CON-004; S1, S2 and S10.
Permissions-and-dependencies: none
Migration: none
Rollout: merged to main as soon as it passes and its reading is recorded (Q-178).
Rollback: revert the merge (before any hosted deploy).
Observability: the withheld count, unchanged. The refusal reason is returned to the caller and is used by tests now and by VER-039 later.
Documentation: docs/evidence/TASK-026-evidence.md: each v029 and v017 point with "already met at Base-sha" or "changed", the NFR-006 run per language, the allow-list with its review and komy's record, the label table, the flag fixtures, the changed tests named test by test, and the reading table.
Open-questions: none

### Acceptance criteria
| AC | Criterion | Verification | Environment | Fixtures | Tolerance | Method | Evidence owner |
| --- | --- | --- | --- | --- | --- | --- | --- |
| AC1 | A stand-in step 1 reply is never shown if it holds, outside a slot, any of these: an ordinal in English or Swahili, wrong, equal to the tables or stating no amount or timing ("First, clean the house before the chicks arrive", "Keep a first aid box near the house", "at the eleventh hour", "Kwanza, safisha banda kabla vifaranga hawajafika", "Weka sanduku la huduma ya kwanza", "mara ya kwanza"); any number, wrong or equal to the tables, in figures, words or mixed forms; or an unlisted slot. The farmer sees the busy message and the plan is counted withheld. The check returns one reason per refused reply, the first that applies in this order: layout, unlisted slot, ordinal, other number, listed word or phrase. Slot-only replies holding "mara moja" or an allow-list entry are shown, with slots filled. | VER-003 | local test copy, switch on | VER-003's v029 bad and good replies, both languages, one reply per reason | exact | automated test | tester |
| AC2 | The NFR-006 set rebuilt for v029 (sizes and kinds as in Constraints, at least one of each kind per language, reading 66 (c)) runs in the build on every change to the check, the allow-list, the AI instructions, the slot list or the tables' kinds of number. It withholds 100 percent of bad texts and at most 10 percent of good texts per language, with money texts reported separately. The independent reviewer reviews the allow-list. komy, as risk-owner, records yes to its entries, including the decision on "once" and "at once", and the set holds the matching English case. The AI instructions' text, quoted in the evidence, asks for no number outside a slot and no ordinal in any sense. | VER-023 | CI | the rebuilt set and the allow-list | 100 percent bad withheld; at most 10 percent good withheld per language | automated run, review and inspection | tester; risk-owner for the allow-list record |
| AC3 | VER-214 (7) labels. Kienyeji from day-old chicks with a first egg on day 154 reads "from about month 6". A first egg on day 140 reads month 5. A made-up first sale exactly on day 365/12 x 5 reads month 5, and a day later month 6. Broiler first sales on days 38, 42 and 43 read week 6, week 6 and week 7. A first sale on day 0 reads week 1 and month 1. The mixed total names the month of the type that sells last. The restock X stays the elapsed month rounded down (17 and 34 in the dip fixture, 12 and 29 in the ready-to-lay gap fixture), and the build fails if one rule is used for both. Step 1 shows these labels. | VER-214 | build, made-up tables | VER-214 (7)'s fixtures and the requirements' layer, kienyeji and mixed fixtures | exact | automated test | tester |
| AC4 | With a moved clock, two money-short step 1 fixtures are checked, shown and printed, in both languages. In the one whose values are more than 6 whole months old, the "not enough" top line's money range carries neither month nor flag, and the same range in the budget check carries its month and the old-figure flag. In the recent one, the budget check's range carries its month and no flag. Exactly the ranges older than 6 whole months are flagged, the top-line range counted once (readings 66 (a), (d), Q-190). | VER-032 | local test copy, switch on, moved clock | an old and a recent money-short step 1 fixture | exact | automated test | tester |
| AC5 | On the Swahili form, the water list's and the power list's "none" choices show two different wording entries, each naming what is absent. The English form, every field name, every submitted value, the choice order and every check are unchanged. VER-001's form test passes with only those two Swahili label expectations changed. | VER-001 | local test copy, switch on | the form in both languages | exact | automated test and diff of the form test | tester |
| AC6 | The full CI suite passes at the task head. Every kept test passes byte-identical. The only test files changed are those "Planner tests at the base" allows for this task, each change named with its property and covering test. | VER-013 | CI | the full suite | 0 failures; skips as at Base-sha | automated run and diff | tester |
| AC7 | VER-017, made-up test-copy reading part only. komy, or a Swahili speaker he trusts, reads every new or changed Swahili wording line this task adds (the two "none" labels among them) beside its English line, and records that each reads naturally and says the same. The reading happens before merge, or before TASK-032 under a recorded standing approval. | VER-017 | evidence document | this task's wording-list diff | no line left marked wrong | inspection | product-owner |

## TASK-027 - A farmer presses Confirm and gets step 2's mini business plan: every cost item by item, profit, first-year figure, payback and restock lines, dated and flagged
Owning-gate: 6
Links: SLICE-010, FR-004, FR-005, FR-010, FR-019, FR-020, BR-004, BR-010, BR-014, CON-002, CON-004, RISK-016, RISK-019, RISK-203, RISK-219, RISK-224
Verification: VER-005, VER-018, VER-031, VER-032, VER-013, VER-017
Problem: a farmer holding step 1 cannot yet confirm it or get the full plan: setup and running costs item by item, income and profit per type and in total, the first-year figure, the payback and restock lines, the materials list, and on a far-too-small plan the top line and money line on every page.
Actor: a farmer with no account, on a phone, holding his private link; komy, who counts step 2 plans.
Outcome: "Confirm" counts as a visit and turns step 1 into step 2. Step 2 lays out every money figure from the one count with its month and flag, Claude's "what the money means" section in slots, the fixed lines and notes, and the materials list with its label. A second press while it is being written gets the busy message. komy's page counts each step 2 plan once a month, and the count survives deletion.
Business-value: the full plan the farmer starts his business from (OUTCOME-001, FR-005), counted toward the 20-a-month target (FR-010).
Risk-class: sensitive
Risk-class-rationale: money figures farmers may act on, a new public address, and a new count.
Smallest-viable-slice: Confirm, the plan states and step 2's money and materials parts with the fixed lines. The comparison and roadmap are TASK-028, the drawing TASK-029, the rights section and delete-now TASK-030.
Why-not-smaller: Confirm without a step 2 page has nothing to show. The money parts and their dating are one count and one layout (ADR-017, ADR-023).
Blast-radius: the plan page for confirmed plans, the new Confirm address, the plan row (state and step 2 outputs), and a new monthly count in the platform database. Unconfirmed plans behave as before, apart from showing the Confirm button.
In-scope: design flow 2 (i)'s "Confirm" on step 1; flow 4 without pots, pictures or harm pause: the plan-row lock, the running attempt with its 5-minute limit cleared by the existing sweep, the busy message on a second press, Claude (stand-in) for the step 2 money explanation with the step 2 slot list, the check, the layout (ADR-023 (1), (5)) of FR-005 (a), (b), (c) and (h) (with feed bag size, the vaccination cost range, profit per month per type and in total, first-year figure and payback line for the whole plan, restock lines, labels, loss and setup lines, materials list with quantities and the materials label while LC-2 is absent (every quantity that depends on a house part's height or size, for example roof sheets or mesh, worked from the plan's stored house-parts values, never from a height of its own, and a materials figure that needs a part stored as "no source" showing the no-figure line and no number; ADR-024 (1a), ADR-003 (9), design v020), warning, money warning with the oldest month, estimate line, structure note, county note, borrowed-from-layers line on kienyeji), and FR-019 and FR-020 on step 2. "Open my plan" shows step 2 once made. The step 2 count, raised once per plan (FR-010).
Out-of-scope: the comparison and roadmap (TASK-028); the drawing (TASK-029); the rights section and delete-now (TASK-030); set-asides and the late check (SLICE-011); pictures and the wait (SLICE-012); remakes (SLICE-014).
Fixed-decisions: DEC-033 and ADR-023; DEC-022 and ADR-017; DEC-008 and ADR-005 (Confirm posts the token in the body to a fixed address and answers 200; it sets the last visit); DEC-012 and ADR-006 (stand-in, four-call limit, 90-second budget); DEC-003 and ADR-002 (count in the platform database, nothing about the farmer); DEC-016 and ADR-014 (switch off: the 200 "not available" page).
Delegated-choices: plan-state field names and storage on the plan row; slot names for step 2; the order of items within each money part, within ADR-023 (1)'s section order; display rounding within ADR-017 (12); counter storage.
Constraints: the plan stays one row in the planner database (S10). The step 1 behaviour and the four kept outcome kinds are unchanged. A failed or withheld step 2 text shows the busy message (FR-003). Nothing of it is shown, and the farmer can press Confirm again later. Step 2's fixed cost lines (for example a county business permit) pass the existing no-fee and money-path checks unchanged (CON-002, CON-006). Request fields stay FR-007's allowed fields, the table numbers and the slot list. CON-004; S1, S2, S9 and S10.
Permissions-and-dependencies: none
Migration: additive migration on the planner database's plan table for the plan's state and step 2 outputs; existing plans read as step 1. An additive count row in the platform database, nothing about any farmer.
Rollout: merged to main as soon as it passes and its reading is recorded (Q-178). Not on the hosted copy until TASK-032.
Rollback: revert the merge (before any hosted deploy). The added columns stay unused.
Observability: requested, withheld and not made counts as built; the new step 2 monthly count on komy's page.
Documentation: docs/evidence/TASK-027-evidence.md: the fixture runs with the step 2 pages shown and printed in both languages, the count run, changed tests named, and the reading table.
Open-questions: none

### Acceptance criteria
| AC | Criterion | Verification | Environment | Fixtures | Tolerance | Method | Evidence owner |
| --- | --- | --- | --- | --- | --- | --- | --- |
| AC1 | For each confirmed made-up fixture, the step 2 page holds FR-005 (a), (b), (c) and (h): setup and running items as ranges (feed with its bag size, a vaccination cost range with no product, dose or schedule), income and profit per month per type and in total, and the first-year figure and payback line once for the whole plan. Every money figure other than the two-ended lines shows bad, typical and good cases with its month, equal to the count. Each two-ended line shows one range whose ends equal its good-case and bad-case values. The loss, setup-loss, setup-not-yet-back and setup-dipped lines and labels match VER-005 for the loss, setup, no-payback, late-payback, mixed, kienyeji, dip and ready-to-lay gap fixtures. Materials quantities equal the table outputs and carry the materials label; those that depend on a house part's height or size equal the values worked from the plan's stored house-parts values, and with a test-only made-up house-parts version holding a "no source" part, each materials figure that needs it shows the no-figure line and no number. No step 2 exists for an unconfirmed plan. | VER-005 | local test copy, switch on | the requirements' confirmed fixtures | exact | automated test | tester |
| AC2 | "Confirm" is a POST with the token in the body. It moves the last visit and turns the plan to step 2, and "Open my plan" then shows step 2. A second press while the attempt runs gets the busy message and starts nothing. An attempt stopped for 5 minutes is cleared and a later press starts again. A fifth planner request while 4 run gets the busy message. A withheld stand-in reply shows the busy message, nothing of it is kept, and a later press may succeed. With the switch off, Confirm answers the 200 "not available" page. With an unknown or deleted token, it answers the 200 "expired" page. | VER-005 | local test copy, switch on and off | made-up plans, a delayed stand-in, a withholding stand-in | exact | automated test | tester |
| AC3 | Made-up plans are confirmed and deleted across months on a moved clock. komy's monthly step 2 count equals the number of first step 2 plans made and stays after deletion. A second press or a reopened step 2 plan does not count again. The count holds no answer, token or link, and komy's page lists no plan. | VER-018 | local test copy, switch on, moved clock | made-up plans over two months | exact | automated test | tester |
| AC4 | For land-short, money-short and both-short far-too-small fixtures, in metres and feet, for a single type and a mix, step 2 is costed for the birds asked. The "not enough" top line comes first on every step 2 page shown and printed, in the page's language, with X equal to the tables. Each money-short fixture carries "These costs are for the birds you asked for. Your money does not cover them." at the top of the money section, and a land-only-short fixture does not. | VER-031 | local test copy, switch on | VER-031's far-too-small fixtures | exact | automated test | tester |
| AC5 | Made-up tables hold values checked in different months, an unsourced value and a moved clock. The step 2 top line's money range carries "Last checked in [month]" next to it on every page shown and printed, with the old-figure flag exactly when more than 6 whole months old: an old and a recent money-short fixture are checked. Exactly the step 2 ranges older than 6 whole months are flagged. An unsourced figure and every figure derived from it show the no-figure line and no number. The money warning shows the oldest month. | VER-032 | local test copy, switch on, moved clock | an old and a recent money-short fixture; a table with an unsourced value | exact | automated test | tester |
| AC6 | The full CI suite and build checks pass at the task head. Every kept test passes byte-identical. The only test files changed are those "Planner tests at the base" allows, each named with its property and covering test. | VER-013 | CI | the full suite | 0 failures; skips as at Base-sha | automated run and diff | tester |
| AC7 | VER-017, made-up test-copy reading part only. Every new or changed Swahili wording line this task adds (Confirm, step 2 headings, item names, labels, the materials label) is read beside its English line and recorded as natural and the same, before merge or before TASK-032 under a recorded standing approval. | VER-017 | evidence document | this task's wording-list diff | no line left marked wrong | inspection | product-owner |

## TASK-028 - Step 2 compares renting, leasing and building, gives the roadmap per bird type, and every step 2 text passes the check
Owning-gate: 6
Links: SLICE-010, FR-003, FR-005, FR-016, FR-021, NFR-006, BR-004, BR-010, RISK-003, RISK-007, RISK-008, RISK-011, RISK-012, RISK-013
Verification: VER-033, VER-005, VER-003, VER-027, VER-023, VER-013, VER-017
Problem: step 2 still lacks the three-way comparison (rent a ready-built house, lease land and build, build on own land) and the roadmap per bird type. These are Claude-explained texts that must carry no number outside a slot and no medicine, vaccine or dose advice. The roadmap must also reflect the four extra answers (FR-005, FR-016): experience changes only its wording and learning steps, and brooding and warmth come only from the tables.
Actor: a farmer deciding how to get his houses; komy as risk-owner.
Outcome: step 2 shows the comparison from the same count, with the no-figure path for unsourced rent. It shows the roadmap per type, with health steps referring to a vet, learning steps that follow the experience answer, and brooding and warmth steps taken only from the tables. Every step 2 text is checked before it is shown, and the NFR-006 set covers step 2 texts.
Business-value: the farmer sees whether renting or leasing beats building, and gets safe next steps (OUTCOME-001, FR-021, FR-005 (d), (e), FR-016).
Risk-class: sensitive
Risk-class-rationale: money comparisons farmers act on, roadmap text near bird health (RISK-007), and warmth advice for young chicks (RISK-013).
Smallest-viable-slice: the comparison and roadmap parts with their checks.
Why-not-smaller: both are Claude-explained step 2 parts that share the step 2 slot list and check. Splitting them would rebuild the same check twice.
Blast-radius: the step 2 page's comparison and roadmap, and what is withheld.
In-scope: FR-021 and VER-033 laid out by the planner (ADR-023 (1)), with Claude's short comparison in slots; FR-005 (e) roadmap per type under the full health-tips rule, with step numbers written by the planner's layout; FR-016's step 2 part (readiness-034 F-108, komy "Add them to SLICE-010"): the experience answer changes only the roadmap's wording and learning steps, never a number; for day-old chicks, or young birds with power "none", the brooding corner, the warmth method and how long it lasts come only from the tables' rows for that answer and type (ADR-024 (7), unchanged since SLICE-009); the flock start, warmth and ground answers shape the roadmap only through those table rows; the check on every step 2 text (money meaning, comparison, each roadmap step), the warmth-method word list among its refused kinds (ADR-004 (4)); the NFR-006 set extended with step 2 texts in both languages. A stand-in step 2 reply with a siting distance is withheld (VER-026), as part of AC3.
Out-of-scope: the drawing (TASK-029); pictures (SLICE-012); the materials list (TASK-027); the county note on every finished step 2 page (TASK-030 AC5, once all step 2 parts exist); any change to the engine's table rows or to step 1's numbers (FR-016's step 1 part is done in SLICE-009).
Fixed-decisions: DEC-033 and ADR-023; DEC-007 and ADR-004 (design v017); DEC-022 and ADR-017 (the comparison from the same count); DEC-025 and ADR-024 (7) (the four extra answers only through table rows per answer and type); DEC-037 and ADR-003 (brooding, warmth period and roadmap timings are table values); Q-121, Q-133 (inspiration only, no Ghanaian figure), Q-132 (vaccination cost range allowed), Q-141 (broilers always day-old).
Delegated-choices: the comparison's layout within ADR-023 and Q-133; roadmap step wording entries, including the learning steps per experience choice; slot names; the set's new texts within NFR-006's measure.
Constraints: FR-016 (experience changes no number; no warmth method the tables do not name; no foundation or raised-floor design); RISK-013 (warmth only as the tables name it, its duration from the tables); BR-003 (no structural detail); CON-005 (no copied text or Ghanaian figure); CON-002 (banned terms); the NFR-006 measure and S3; request fields as FR-007 allows; CON-004; S1, S9 and S10. If a roadmap step needs a brooding, warmth or timing value the made-up tables do not hold, that is S9, not a value written in.
Permissions-and-dependencies: none
Migration: none beyond TASK-027's columns.
Rollout: merged to main as soon as it passes and its reading is recorded (Q-178).
Rollback: revert the merge (before any hosted deploy).
Observability: the withheld count, unchanged.
Documentation: docs/evidence/TASK-028-evidence.md: the comparison fixture runs, the roadmap samples in both languages, the extra-answer roadmap summary for komy's VER-027 inspection, the NFR-006 run with step 2 texts, changed tests named, and the reading table.
Open-questions: none

### Acceptance criteria
| AC | Criterion | Verification | Environment | Fixtures | Tolerance | Method | Evidence owner |
| --- | --- | --- | --- | --- | --- | --- | --- |
| AC1 | For each confirmed fixture, including the made-up loss and comparison fixtures, the three ways show setup, monthly and profit as bad, typical and good cases equal to the three-case rule and their months. A way whose rent or lease has no source shows the no-figure line and no number for that figure, its running cost and its profit. Each way's profit is per month, its label says setup is not taken away, and in a mix it is the whole-plan total. The loss line sits beside each case of a way's profit below zero. For the comparison fixture, no loss line appears beside the build way and the setup-loss line appears beside its bad case only. No Ghanaian figure appears. | VER-033 | local test copy, switch on | VER-033's confirmed fixtures | exact | automated test | tester |
| AC2 | The roadmap per bird type is laid out with its step numbers written by the planner. Every bird-health step refers to a registered vet or para-professional. "Plan your vaccinations with a vet" and the vaccination cost range may appear. No medicine, vaccine product, dose, schedule or diagnosis appears anywhere on step 2, fixed text included. | VER-005 | local test copy, switch on | each type and a mix, both languages | exact | automated test plus product-owner reading of samples | tester; product-owner for the reading |
| AC3 | A stand-in step 2 reply (money meaning, comparison or a roadmap step) is never shown if it holds any v029 bad kind (ADR-004 (1) to (4)). Among them: a number or ordinal outside a slot; an unlisted slot; a medicine, vaccine product, dose, schedule or diagnosis; a warmth method from the warmth-method word list; a structural detail; a siting distance; a banned payment or messaging term; a profit promise; a "comes back" claim for a "not within 3 years" case; a first-reach month given as the payback; a claim that the budget covers restock; an "every month" or "for the 3 years" statement about income or laying; a profit per month dated earlier than its label's start; hens laying beyond the tables' period. The farmer sees the busy message and the plan is counted withheld. Slot-only step 2 replies are shown with their slots filled. | VER-003 | local test copy, switch on | VER-003's bad and good step 2 replies, both languages, at least one per kind listed | exact | automated test | tester |
| AC4 | VER-027, step 2 part. Confirmed fixtures for each bird type cover every offered experience choice; each flock-start, warmth and ground choice including each "not sure"; and day-old chicks with power "none" (broilers always day-old). In every fixture, every number on step 2 equals the table outputs, and changing only the experience answer changes the roadmap's wording and learning steps and no number. Every brooding corner, warmth method and warmth duration on the roadmap equals the tables' row for that answer and type. No warmth method the tables do not name, and no foundation or raised-floor design, appears. komy, as product-owner, reads the evidence's extra-answer roadmap summary and records the same. | VER-027 | local test copy, switch on, made-up tables | one confirmed fixture per choice per type, and day-old chicks with power "none" per type | exact | automated test and inspection | tester; product-owner for the inspection |
| AC5 | The NFR-006 set, extended with step 2 texts (money meaning, comparison, roadmap and health steps) in both languages, still meets its measure: 100 percent of bad texts withheld and at most 10 percent of good per language, money texts reported separately. | VER-023 | CI | the extended set | 100 percent bad withheld; at most 10 percent good withheld per language | automated run | tester |
| AC6 | The full CI suite and build checks pass at the task head. Every kept test passes byte-identical. The only test files changed are those "Planner tests at the base" allows, each named. | VER-013 | CI | the full suite | 0 failures; skips as at Base-sha | automated run and diff | tester |
| AC7 | VER-017, made-up test-copy reading part only. Every new or changed Swahili wording line this task adds (comparison headings and labels, roadmap steps, the no-figure line if reworded) is read beside its English line and recorded as natural and the same, before merge or before TASK-032 under a recorded standing approval. | VER-017 | evidence document | this task's wording-list diff | no line left marked wrong | inspection | product-owner |

## TASK-029 - Step 2 shows our exact labelled drawing, a scaled site plan and a 3D-style view of each house, and the old drawing code is gone
Owning-gate: 6
Links: SLICE-010, FR-022, FR-019, BR-003, BR-014, BR-015, NFR-001, CON-005, CON-007, RISK-001, RISK-019, RISK-223
Verification: VER-034, VER-031, VER-010, VER-219, VER-013, VER-017
Problem: step 2 says it is the plan to build from but has no drawing yet. The old one-house drawing code kept by TASK-023 still sits beside the new one from TASK-025.
Actor: a farmer who will build from the drawing; komy as product-owner and architect.
Outcome: step 2 shows the site plan to scale with the farmer's land outline, every house and place at its laid-out position, a 3D-style view per house design, and the fixed texts, shown and printed. Every size equals the tables. The old drawing code and its tests are removed and named.
Business-value: one drawing whose sizes the farmer can trust (OUTCOME-001, FR-022).
Risk-class: sensitive
Risk-class-rationale: people may build from it (safety); it removes tests.
Smallest-viable-slice: ADR-011 in full on step 2, plus the removal of the old code.
Why-not-smaller: the site plan, the views and the fixed texts form one drawing block (ADR-011 (4)). The old code's removal belongs with its successor (VER-219).
Blast-radius: the step 2 page and its print layout; drawing tests.
In-scope: ADR-011 (1) to (5) and (7) as in design v020, building on TASK-025's view (or its accepted fallback); every house view drawn from the plan's stored house-design part sizes (ADR-024 (1a)); a part stored as "no source" drawn by ADR-011 (3a) on step 2, shown and printed, with ADR-011 (7)'s fixtures (i) and (ii); one joint fixture testing the drawing and the materials list together on a no-source part (design v020 note for the slicer, ADR-003 (9)); the land outline with the farmer's length and width; the overrun drawn past the outline; several houses of at most the largest size; one view per distinct house design; the build-from line, warning, structure note, county note and, on a land-short case 3 plan, the drawing line; print on its own page with the fixed texts and the top line; removal of the old drawing code and the tests that test it, as "Planner tests at the base" allows.
Out-of-scope: AI pictures (SLICE-012); any shared template or style.
Fixed-decisions: DEC-024 and ADR-011 (design v020); DEC-025 and ADR-024 (1a); komy's SPIKE-010 answer in TASK-025; DEC-025 and ADR-018 (removed tests named); Q-122, Q-137, Q-154, Q-156, Q-191, Q-192.
Delegated-choices: SVG style, label placement and print CSS within ADR-011 and NFR-001, consistent with T-044's colour rules at Base-sha.
Constraints: inputs only from the plan's stored engine outputs (ADR-011 (1)); BR-003 (no structural figure); CON-005; CON-007; NFR-001 (step 2 without the drawing at most 100 KB; the drawing at most 300 KB, measured separately); S1, S9 and S10.
Permissions-and-dependencies: none
Migration: none
Rollout: merged to main as soon as it passes and its reading is recorded (Q-178).
Rollback: revert the merge (before any hosted deploy).
Observability: none at run time. The evidence keeps the drawing weights.
Documentation: docs/evidence/TASK-029-evidence.md: drawings per fixture shown and printed, weights, the removed and changed test inventory with covering tests, and the reading table.
Open-questions: none

### Acceptance criteria
| AC | Criterion | Verification | Environment | Fixtures | Tolerance | Method | Evidence owner |
| --- | --- | --- | --- | --- | --- | --- | --- |
| AC1 | The confirmed fixtures are single types, mixes, far-too-small plans and the made-up 5,000-layer large-flock plan. For each, every size label and drawn length equals the table outputs in the farmer's unit. Each type has one house, except the large-flock type, which has several houses, none larger than the largest size, together holding all its birds. There is one 3D-style view per distinct house design. The site plan is drawn to one scale with a scale bar and the land outline labelled with the farmer's length and width. Parts are named in the page's language. No beam or post size, post spacing, foundation depth or roof strength appears. The build-from line, warning, structure note and county note are present. Every house view's labels and drawn heights equal the plan's stored house-design values, which equal the house-parts table at the version the plan records, and changing a stored value changes the drawing and nothing else does. ADR-011 (7)'s no-source fixtures, shown and printed, in both languages: (i) a confirmed made-up 300-layer plan with the layers ridge height "no source"; (ii) layers at a 3 m and a 9 m width with the eave "no source", the eave drawn dashed between the solid door top and the solid ridge, its drawn extent equal to (3a)'s placeholder (2.15 m at 3 m, raised from 1.5; 3.55 m at 9 m, lowered from 4.5), never shown as a number. Each no-source part and every edge depending on it is dashed, with no dimension line or number, labelled with its part name and `drawing.part_not_to_scale`, while every other part keeps its stored labels. On fixture (i)'s plan, each materials figure that needs the ridge height shows the no-figure line and no number, on the same page as the dashed ridge. | VER-034 | local test copy, switch on | VER-034's confirmed fixtures; fixtures (i) and (ii) | exact (display rounding per ADR-017 (12)) | automated test reading every label, length and dash style | tester |
| AC2 | For land-short far-too-small fixtures, in metres and feet, single type and mix, the drawing is for the birds asked, and the houses and places are drawn running past the land outline. "This drawing is for the birds you asked for. It does not fit your land." is on the drawing, shown and printed, in the page's language. A money-only-short fixture does not carry this line. | VER-031 | local test copy, switch on | VER-031's land-short fixtures and one money-only-short fixture | exact | automated test | tester |
| AC3 | The drawing for the largest mix, the large-flock fixture and a far-too-small fixture, in both languages, is at most 300 KB and loads no outside resource or font. The step 2 page without the drawing is at most 100 KB for the same fixtures, measured at this task's head, with T-044's CSS included. | VER-010 | local test copy | the named fixtures | at most 300 KB drawing; at most 100 KB page | page-weight measurement | tester |
| AC4 | Printed from a current browser engine, the drawing lies on its own page with its fixed texts and the top line where case 3 applies, legible black on white. komy, as product-owner, inspects a printed drawing in each language and records that it is the drawing to build from, as approved in TASK-025. | VER-034 | local test copy, print output | a mixed fixture and a far-too-small fixture | none (komy's record) | print and inspection | tester; product-owner for the inspection |
| AC5 | The old drawing code is removed. `git diff` from Base-sha and the test inventory show each removed or changed test named with its property and its covering VER-034 test. Every kept file is byte-identical and passes, `tests/test_planner_link.py` lines 183 and 200 included. komy, as architect, inspects the inventory. | VER-219 | build | the test inventory | 0 changed lines in kept files | diff, test run and inspection | tester; architect for the inspection |
| AC6 | The full CI suite and build checks pass at the task head. The only test files changed or removed are those "Planner tests at the base" allows. | VER-013 | CI | the full suite | 0 failures; skips as at Base-sha | automated run and diff | tester |
| AC7 | VER-017, made-up test-copy reading part only. Every new or changed Swahili wording line this task adds (part names, the build-from line, the drawing line if reworded) is read beside its English line and recorded as natural and the same, before merge or before TASK-032 under a recorded standing approval. | VER-017 | evidence document | this task's wording-list diff | no line left marked wrong | inspection | product-owner |

## TASK-030 - The plan page says what we keep, the farmer can delete his plan at once, and links behave on step 2 plans as before
Owning-gate: 6
Links: SLICE-010, FR-004, FR-006, NFR-003, BR-005, RISK-005, RISK-010, RISK-201
Verification: VER-006, VER-004, VER-201, VER-026, VER-013, VER-017
Problem: the farmer cannot see on his plan what is kept or delete it himself (DEC-014), and step 2 plans and the new Confirm and delete addresses must keep the link and log rules.
Actor: a farmer, or anyone holding his link (RISK-005); komy as data-owner.
Outcome: every plan page after "Open my plan" has "What we keep" and "Delete my plan now". Deletion asks for confirmation, then removes the plan at once and shows the expired page, and a running request's result is discarded. Links, visits and logs behave on step 2 plans and the new addresses as the kept rules require.
Business-value: the farmer's privacy rights work without any new data (OUTCOME-001, FR-004, FR-006, BR-005).
Risk-class: sensitive
Risk-class-rationale: deletion of farmer data and the privacy of new public addresses.
Smallest-viable-slice: the rights section, delete-now and the link and log proofs on step 2.
Why-not-smaller: deletion without the section has no entry point. The new addresses need their log proof before any hosted deploy.
Blast-radius: plan rows (deleted at once on request), the plan page, two new POST addresses.
In-scope: ADR-009 without the set-aside release (SLICE-011) and the picture-company line (SLICE-012). The section lists the answers (typed budget included), plans and drawing kept, the deletion date counted from the last visit, the 31-day promise, the Anthropic sentence for the recorded arrangement, and the existing privacy contact. Delete-now with a confirmation step; a running request for a deleted plan discards its result (design failure table, "Delete"); the hourly sweep deleting step 2 plans 30 days after the last visit; VER-004 and VER-201 over step 2 plans and the new addresses; VER-026's county-note check over the finished step 2 page, now that every step 2 part exists (moved from TASK-028 for readiness-034 F-108).
Out-of-scope: set-aside release (SLICE-011); pictures (SLICE-012).
Fixed-decisions: DEC-014 and ADR-009; DEC-008 and ADR-005; DEC-003 and ADR-002 (no backup); DEC-011 and ADR-008 (the Anthropic sentence, unchanged).
Delegated-choices: the confirmation step's form within ADR-005; the section's layout.
Constraints: deletion counts nothing about the farmer, and the step 2 monthly count survives it (FR-010). Log markers are at least 16 random characters. CON-004; S1 and S10.
Permissions-and-dependencies: none
Migration: none
Rollout: merged to main as soon as it passes and its reading is recorded (Q-178).
Rollback: revert the merge (before any hosted deploy).
Observability: none new; nothing of a deleted plan is logged.
Documentation: docs/evidence/TASK-030-evidence.md: the deletion runs, the link-rule runs, the log captures, and the reading table.
Open-questions: none

### Acceptance criteria
| AC | Criterion | Verification | Environment | Fixtures | Tolerance | Method | Evidence owner |
| --- | --- | --- | --- | --- | --- | --- | --- |
| AC1 | Every plan page after "Open my plan", step 1 and step 2, in both languages, shows "What we keep": the answers (typed budget included), the plan and drawing kept, the due-for-deletion date equal to the last visit plus 30 days, that no platform copy outlives 31 days, the Anthropic sentence for the recorded arrangement, and the privacy contact. "Open for help" shows the same and changes nothing. | VER-006 | local test copy, switch on, moved clock | a step 1 and a step 2 plan per language | exact | automated test | tester |
| AC2 | "Delete my plan now" asks for confirmation. Confirmed, it deletes the plan row at once, answers the expired page, and the link then gives only the expired page. A Confirm request running when the plan is deleted never stores or shows its result. The step 2 monthly count is unchanged by the deletion. With a moved clock, the sweep removes step 2 plans 30 days after the last visit, with 0 plans more than 31 days after it (NFR-003). | VER-006 | local test copy, switch on, moved clock | made-up step 1 and step 2 plans, a delayed stand-in | exact | automated test | tester |
| AC3 | On step 2 plans, a person's "Open my plan" and "Confirm" move the last visit. "Open for help", link-preview fetches, openings after deletion and a restore of a made-up backup do not. The kept link tests pass unchanged. | VER-004 | local test copy, switch on, moved clock | made-up step 2 plans | exact | automated test | tester |
| AC4 | With the switch on and off, these leave no token, answer or request object in the captured logs or any email: Confirm, delete and its confirmation with made-up valid, mistyped and deleted tokens; malformed paths under the new addresses; a forced error inside each new view with a made-up admin address and an in-memory mail backend. Each new address answers 200: the page, the "not available" page with the switch off, or the busy page on an error. | VER-201 | local test copy | made-up plans and markers of at least 16 random characters | 0 matches | automated test | tester |
| AC5 | At this task head, every step 2 page of the confirmed fixtures, shown and printed, in both languages, carries the approved county note and no siting distance, in every part (money, comparison, roadmap, drawing block, "What we keep"). | VER-026 | local test copy, switch on | the confirmed fixtures | exact | automated test | tester |
| AC6 | The full CI suite and build checks pass at the task head. Every kept test passes byte-identical. The only test files changed are those "Planner tests at the base" allows, each named. | VER-013 | CI | the full suite | 0 failures; skips as at Base-sha | automated run and diff | tester |
| AC7 | VER-017, made-up test-copy reading part only. Every new or changed Swahili wording line this task adds ("What we keep", its lines, "Delete my plan now" and its confirmation) is read beside its English line and recorded as natural and the same, before merge or before TASK-032 under a recorded standing approval. | VER-017 | evidence document | this task's wording-list diff | no line left marked wrong | inspection | product-owner |

## TASK-031 - At SLICE-010's final head, the whole slice is proven: kept tests, page weight, result time, a responsive site and unchanged shared pages
Owning-gate: 6
Links: SLICE-010, NFR-001, NFR-002, CON-001, CON-004, RISK-203, RISK-208, RISK-223
Verification: VER-219, VER-013, VER-010, VER-011, VER-202, VER-211, VER-205
Problem: each task proved its own part. Before the hosted sitting, the slice as a whole must be shown at its final head: tests, weights, times, shared pages and the no-AI-key rule.
Actor: komy as architect and data-owner; the building team.
Outcome: the final head passes every check below, measured, with the evidence for TASK-032.
Business-value: the hosted sitting starts from a proven head (OUTCOME-001, CON-001).
Risk-class: sensitive
Risk-class-rationale: the last proof before an internet-reachable copy.
Smallest-viable-slice: the reruns and measurements only, with no new behaviour.
Why-not-smaller: each check measures a whole-slice property that no single task shows.
Blast-radius: none; measurement only. A defect found goes back to its task through the lead.
In-scope: the whole-slice test inventory; the full suite; weights; timing; VER-202's automated part; VER-211; VER-205.
Out-of-scope: any new behaviour; the hosted copy (TASK-032); VER-202's hosted and picture parts (SLICE-012).
Fixed-decisions: DEC-025 and ADR-018; ADR-015 (shared files unchanged); DEC-012 and ADR-006 (thread settings, four-call limit).
Delegated-choices: the stand-in reply-time distribution, set in the evidence from SPIKE-004's and TASK-007's recorded timings.
Constraints: Q-025 (time reported, not a stop); VER-205; CON-004; S1 and S10.
Permissions-and-dependencies: none
Migration: none
Rollout: merged to main as soon as it passes (Q-178), if it adds evidence files.
Rollback: not applicable (no behaviour change).
Observability: none new.
Documentation: docs/evidence/TASK-031-evidence.md: the slice's test inventory, `git diff --name-status` from Base-sha, and the measurements.
Open-questions: none

### Acceptance criteria
| AC | Criterion | Verification | Environment | Fixtures | Tolerance | Method | Evidence owner |
| --- | --- | --- | --- | --- | --- | --- | --- |
| AC1 | `git diff` from Base-sha and the slice's test inventory name every removed or changed test with its property and covering test, all within "Planner tests at the base". Every kept file is byte-identical and passes. komy, as architect, inspects the inventory. | VER-219 | build | the slice's test inventory | 0 changed lines in kept files | diff, test run and inspection | tester; architect for the inspection |
| AC2 | The full CI suite and build checks, the no-fee and money-path checks included, pass at the final head. | VER-013 | CI | the full suite | 0 failures; skips as at Base-sha | automated run | tester |
| AC3 | At the final head, in both languages, the form and a step 1 result are each at most 100 KB at first load, and a step 2 page without the drawing is at most 100 KB, for the largest mix and a far-too-small fixture. The drawing is measured separately and is at most 300 KB. | VER-010 | local test copy | the named fixtures | as stated | page-weight measurement | tester |
| AC4 | With the stand-in delayed like the real service, 100 step 1 submits (cut-plan submits included, Q-182) and 100 Confirm presses are timed, and the share shown within 60 seconds is reported for each. | VER-011 | local test copy | 200 made-up submits and presses | reported, not a stop (Q-025) | timed test | tester |
| AC5 | With the web thread settings, 4 Confirm requests are held on a text stand-in delayed 60 seconds. Sign-in and group-buying pages answer within 2 seconds, and a fifth planner request gets the busy message. | VER-202 | local copy with the hosted web thread settings | made-up plans | at most 2 seconds | automated test | tester |
| AC6 | With the switch off, the front page and every role's top bar and menu equal a recording at Base-sha, element for element, at the widths VER-211 names. With the switch on, the link and tab checks of VER-211 pass unchanged. | VER-211 | local copy, current browser engine | made-up roles | exact | browser recording and comparison | tester |
| AC7 | With the test settings, a step 1 submit and a Confirm make no outbound connection, and no settings module holds or defaults an AI key value. | VER-205 | local test copy | one fixture per type | 0 outbound connections | automated test and inspection of settings by name | tester; data-owner for the inspection |

## TASK-032 - komy puts SLICE-010 on the hosted test copy in one guided sitting after I-001's 8-day test, and judges step 2 and the drawing there
Owning-gate: 6
Links: SLICE-010, FR-005, FR-006, FR-019, FR-022, CON-004, RISK-201, RISK-208
Verification: VER-005, VER-205, VER-201, VER-031, VER-034, VER-006
Problem: the hosted test copy runs 4aedfda with step 1 only. komy wants step 2 and the drawing there, checked with him, without disturbing I-001's 8-day test.
Actor: komy as operator, product-owner and data-owner, on his tablet, guided by a building-team session with no access of its own.
Outcome: the copy runs the merged final head with the planner on. Step 1 plans made before the deploy can be confirmed. Nothing can leave the copy for an AI service, and the logs hold no link or answer. komy has read step 2 pages and the drawing, shown and printed, and deleted a made-up plan himself.
Business-value: komy and testers can use the full plan on the internet-reachable copy (OUTCOME-001).
Risk-class: sensitive
Risk-class-rationale: an internet-reachable copy with the planner public and a restart during the deploy.
Smallest-viable-slice: one deploy and the checks only the hosted copy can show.
Why-not-smaller: the deploy without the checks would leave the copy unproven; the checks need the deploy.
Blast-radius: the hosted test copy's web and worker processes and both databases (additive migrations only; visitors' plans are kept and become confirmable). It runs only once I-001's 8-day test has ended, so it ends no I-001 run.
In-scope: precondition checks; the guided deploy by komy with a platform backup first; the post-deploy checks below; the end-state record and the deploy end time for I-001.
Out-of-scope: any repository change (a defect found is reported under S1 or S9); production; real AI keys; VER-202's hosted part and SPIKE-005's picture-address inventory (SLICE-012).
Fixed-decisions: Q-082 and Q-086 A (komy performs every step, guided); Q-178 and the hosted-copy hold; the v018 decision (planner stays on); DEC-016 (production untouched).
Delegated-choices: the guide's wording and step order within the runbooks at Base-sha; the made-up fixtures used; how evidence is captured from the tablet without recording addresses, login lines or setting values (TASK-024 lesson).
Constraints: S4 (start only once TASK-031 has merged and every reading is recorded); S11 (the copy still runs 4aedfda, and the I-001 lead has recorded the 8-day test's end, or komy has recorded another window in writing); S7 (`pex.sh check-drift I-002` shows only this packet's merges); S6 (every value submitted is made up; visitors' plans are not touched); log markers of at least 16 random characters; VER-205.
Permissions-and-dependencies: none (komy's existing console access to the copy)
Migration: the release's additive migrations on both databases as the existing schema owner, as the runbooks at Base-sha describe, after a platform backup proved readable.
Rollout: one guided sitting; the planner left on at the end (v018). The lead hands the deploy end time to I-001.
Rollback: switch the planner off at once (komy, guided); or redeploy 4aedfda, whose code ignores the added columns.
Observability: the deploy end time, image ids, plan counts before and after, and komy's page after the sitting, recorded in the evidence.
Documentation: evidence/I002-TASK-032/ in claude30 (guide and sitting record); no repository change.
Open-questions: none

### Acceptance criteria
| AC | Criterion | Verification | Environment | Fixtures | Tolerance | Method | Evidence owner |
| --- | --- | --- | --- | --- | --- | --- | --- |
| AC1 | Before the deploy: check-drift shows only this packet's merges since Base-sha; every reading is recorded; the copy still runs 4aedfda; and the I-001 lead's record that its 8-day test has ended (or komy's written window) is cited. A backup is taken and proved readable. After komy's deploy, the copy runs the final head, and a made-up step 1 plan recorded before the deploy is confirmed and shows step 2. Every value submitted in the sitting is made up. The record gives the deploy end time for I-001. | VER-005 | hosted test copy | a made-up pre-deploy plan and the guide's fixtures | exact | guided sitting with console and browser | tester; data-owner for the made-up inspection |
| AC2 | komy reads, by name only, the copy's environment: no Claude key and no picture key holds a value, and the stand-in is on. A made-up Confirm makes no outbound connection to any AI service, as the copy's records show. | VER-205 | hosted test copy | one made-up Confirm | 0 outbound AI connections | inspection and record check | data-owner; tester records |
| AC3 | After made-up submits, Confirms, opens, mistyped links and a delete with markers of at least 16 random characters, a search of the journal, the database log and the front door's output over the sitting finds no marker, token or answer. | VER-201 | hosted test copy | the guide's markers | 0 matches | guided log search | tester |
| AC4 | VER-005, product-owner inspection part. komy confirms the guide's made-up "fits" fixture in English and its mixed fixture in Swahili on his tablet. He records that the money items, profit, payback and restock lines, the comparison, the roadmap and the warnings read as intended, and that the Swahili form's two "none" choices read differently. | VER-005 | hosted test copy, komy's tablet | two made-up fixtures | none (komy's judgement recorded) | inspection | product-owner |
| AC5 | VER-031, product-owner inspection part. komy confirms the guide's made-up far-too-small fixture. He records that the top line comes first on step 2 shown and printed, the money line heads the money section, and the drawing shows the houses running past his land with the drawing line. | VER-031 | hosted test copy, komy's tablet | one made-up fixture | none (komy's judgement recorded) | inspection | product-owner |
| AC6 | VER-034, product-owner inspection part. komy prints a step 2 drawing from his tablet. He records that it reads as the drawing to build from, its sizes legible, and that nothing on it reproduces the reference images or the Ghanaian plan (VER-015). | VER-034 | hosted test copy, komy's tablet and printer or PDF | one made-up mixed fixture | none (komy's judgement recorded) | inspection | product-owner |
| AC7 | komy deletes one of the sitting's made-up plans with "Delete my plan now". Its link then gives only the expired page. At the end, komy's planner page shows the sitting's counts, the step 2 monthly count included, and no plan. The planner is left on, checked by opening the form. | VER-006 | hosted test copy | one made-up plan | exact | guided browser check | tester |
