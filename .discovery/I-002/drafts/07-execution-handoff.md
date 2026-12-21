# Execution handoff packet

> Author: delivery slicer. Covers the Now slice only. This is a contract, not
> implementation micromanagement: fix outcomes, constraints, interfaces, and
> accepted decisions; never prescribe source files, classes, algorithms, or
> estimates unless an approved ADR makes them contractual. The execution
> planner owns file scope. One task has 1 to 7 acceptance criteria; split a
> larger slice into several trace-linked tasks.
>
> Draft for the next handoff freeze after v046 (2026-12-21): SLICE-012 of
> delivery v017, built on requirements v035 and design v031, from main at
> e9ba68db22d30f3dc37f810c0cd66e1b08e8ebfc. Handoff v046 (SLICE-017) was
> invalidated by the lead's Gate 5 reopen of 2026-12-21T03:01:51Z under
> komy's standing approval of that day, because SLICE-011 and SLICE-017 are
> finished. What this draft does:
> - **Delivered, not redone:** handoff v046's TASK-041 to TASK-046 (pull
>   requests 57 to 62) and handoff v044's TASK-040 (pull request 52).
>   Recorded under "Repository"; not tasks here.
> - **SLICE-012's tasks, new ids:** TASK-047 (SPIKE-012, komy's sitting A),
>   TASK-048 (the picture-company status record, its gate and test seam,
>   the component check and the notice line), TASK-049 (the picture pot),
>   TASK-050 (the picture request and connector), TASK-051 (the picture
>   loop in the worker), TASK-052 (the farmer's step 2 page with the
>   pictures and the picture addresses), TASK-053 (slice proof), TASK-054
>   (SLICE-012's hosted checks, in sitting B).
> - **TASK-032, carried with its id** (delivery v017): SLICE-010's one
>   hosted sitting, its approved criteria (handoff v042) kept, its I-001
>   precondition removed, run in the same sitting B as TASK-054, so
>   SLICE-010 to SLICE-012 and SLICE-017 reach the hosted test copy in one
>   deploy.
> - **komy's own points are listed in one place** ("komy-only points");
>   everything else is lead-approvable under komy's standing approval of
>   2026-12-21.

## Packet
Initiative: I-002
Requirements-baseline: v035 sha256:9b298bf9706d7e735ad5d31a3a38c9ebef3176169df96aaea1d02bff123f86b1
Design-baseline: v031 sha256:8018208178af573cc5e5e951bb6ab6da2699ba7b6a8650ba054d82aa03c75341
Delivery-baseline: v017 sha256:PENDING-copy-from-MANIFEST-after-delivery-v017-freeze
Slice: SLICE-012
Repository: /home/user/solaeg-art/kenya-poultry
Target-branch: main
Base-sha: e9ba68db22d30f3dc37f810c0cd66e1b08e8ebfc
Clean-tree-policy: execution starts from a clean tree with HEAD at Base-sha. Read-only on 2026-12-21: after `git -C /home/user/solaeg-art/kenya-poultry fetch origin main`, `origin/main` is e9ba68db22d30f3dc37f810c0cd66e1b08e8ebfc; the clone's tree is clean but its local `main` branch is behind `origin/main`, so whoever may change the clone fast-forwards it first. The value the lead passed with the request (`e9ba68d22d30f3dc37f810c0cd66e1b08e8ebfc`, 39 characters, no "b" after "e9ba68d") is not a full SHA; the repository's value is used (see "Repository"). Before TASK-048 starts, the planner confirms HEAD equals Base-sha with a clean tree in the clone it works from; the slicer never substitutes a SHA. Tasks run in the order under "Task order". Each building task (TASK-048 to TASK-053) starts from main as the task before it left it, on its own branch, and merges to main once it has passed its independent review, its tester and CI at its own head, approved by komy or by the lead under komy's standing approval of 2026-12-21, recorded in the task's file before it is relied on (S4). No task waits for I-001. **Hosted-copy hold (lead-owned):** nobody updates the hosted test copy from main, or changes its settings, until sitting B (TASK-032 and TASK-054). The lead checks it before every merge of this packet.
Prohibited-paths: everything outside these allowed areas: (a) the planner module `apps/planner/`, with new additive migrations allowed and no existing migration changed or removed; the text check (`check.py`), every reviewed list file under `apps/planner/lists/`, both instruction texts (`AI_INSTRUCTIONS`, `STEP2_INSTRUCTIONS`), the Claude request builder and the money count byte-identical to Base-sha; the wording list (`wording.json`) by added entries only, no existing entry changed; (b) the planner's own page templates under `templates/planner/`, with `_front_link.html`, `_marker.html` and `_tab.html` byte-identical (ADR-015, VER-211); (c) exactly three shared files, by added lines only, as design v031 "Order of edits to shared files" lists them: `apps/core/jobs.py` (one job-list entry, `planner_pictures`, every minute; `planner_sweep` unchanged), `config/settings/base.py` (settings names for the picture key and the picture stand-in switch, with defaults needing no value in the build), `apps/ops/inventory.py` (the exception field and "allowed by exception", DEC-010, ADR-010, and the interim states read from the status record, ADR-021 (6)); (d) new test files and fixtures, and existing test lines only as "Planner tests at the base" allows; (e) new evidence files under `docs/evidence/` for this packet's tasks, every existing evidence file byte-identical. Prohibited in particular: `templates/web/`, every other file under `config/` (URLs included: planner addresses are added inside the planner's own URL module), every other file under `apps/core/` and `apps/ops/`, `apps/ledger/`, `apps/numreader/`, `deploy/` (the example inventory configuration included, ADR-010), every runbook (the restore runbook block is on main since TASK-040 and is rehearsed, never edited), dependency files, CI configuration, and every test file or line not named as changeable.
Agent-toolkit-version: v1.0.2
Agent-toolkit-commit: 2db06e7f2ed25721f86de3aa95561f166d9c67c8
Build-test-constraints: the platform stack as at Base-sha: Django 5.2, PostgreSQL 16 with the planner's second database in the same server on test copies and in CI, gunicorn, the existing worker process. The picture connector uses the standard library's HTTPS client (ADR-022 (1)); no new runtime or test dependency (S5), an image library included (SPIKE-012's fallback "a pinned image library to recompress" needs a new packet that names it). No network in any test: connector tests use a local fake answering on the loopback interface or a replaced transport inside the test process. Both AI stand-ins are on and no AI key exists in any test setting or on any test copy, the hosted test copy included (CON-004, FR-026, VER-205); the only real picture calls in this packet are TASK-047's, on a closed spike copy with komy's spike key. The build's automatic test run keeps the planner switch at its default, off (Q-103 A); the planner's own tests switch it on. The existing no-fee and money-path build checks run unchanged (CON-002, CON-006), and the existing inventory tests (`tests/test_task008_ops.py`) pass unchanged. Base CI: the pull request 52 run at the merged tree passed (6277 passed, 7 skipped, run twice, as the lead recorded in `docs/standing-approval-2026-12-21-to-launch.md`); main's own push run on e9ba68d (check run 156497774966) was still in progress at the slicer's read. The planner records main's run counts before TASK-048 starts; they are the base for every "skips as at Base-sha" tolerance below. A failure, or a different skip count, in main's run is S1.
Handoff-consumption: git-reference

## Repository
Execution repository https://github.com/solaeg-art/kenya-poultry (solaeg-art/kenya-poultry), target branch main. Read on 2026-12-21, read-only, in `/home/user/solaeg-art/kenya-poultry` after `git fetch origin main` (which updated only the remote-tracking reference): `origin/main` is e9ba68db22d30f3dc37f810c0cd66e1b08e8ebfc, "Merge pull request #52 from solaeg-art/t-059-restore-steps", committed 2026-12-21T02:43:04Z.

**The SHA in the request.** The lead's message gave `e9ba68d22d30f3dc37f810c0cd66e1b08e8ebfc`. It has 39 characters; the repository's value has 40 and reads `e9ba68d` then `b22d30f…`. The two agree in every other character, so it is a dropped character, not another commit. This packet uses the repository's value.

**What changed since the previous recorded base, 372a70f (handoff v046).** Seven first-parent merges on main and no direct commit:

| Merge | Pull request | Building record | Packet task | Delivered |
| --- | --- | --- | --- | --- |
| 162f377 | 57 | T-070 | TASK-041 (v046) | one matching rule for every list; figures and numbers in letters; safe phrases on one line |
| c737d0b | 58 | T-071 | TASK-042 (v046) | the reviewed lists as data with approval references; the money mark on slots |
| eea4f49 | 59 | T-072 | TASK-043 (v046) | ordinal timings next to approved time words; the trigger and laying-end list with its gate |
| 59fcd5f | 60 | T-073 | TASK-044 (v046) | the refusal reasons in the fixed order; instructions unchanged |
| b5983b3 | 61 | T-074 | TASK-045 (v046) | the NFR-006 set and VER-003 tests of v035; slice proof |
| 395f40d | 62 | T-075 | TASK-046 (v046) | komy's approved list entries filed (249, per the commit title), pins updated |
| e9ba68d | 52 | T-059 | TASK-040 (v044) | the Claude pot's restore steps and the planner block in the restore runbook (main merged into the branch first, f2cd88c) |

Every changed path (`git diff --name-only 372a70f e9ba68d`, 41 paths) lies under `apps/planner/` (`check.py`, `claude_money.py`, `list_review.py`, `plans.py`, the five reviewed list files, two management commands), `tests/` (planner tests and fixtures, among them `test_planner_task021.py`, `test_planner_task026.py`, `test_planner_t067_safe_phrases.py`, `test_planner_t069_number_traps.py` and `test_planner_nfr006_set_shape.py` as v046 allowed), `docs/evidence/` (TASK-040 to TASK-046) or `docs/runbooks/restore.md` (TASK-040's one block). No other shared file, template, style, URL, deploy, dependency or CI file changed.

**Assessment: packet-only. No approved outcome, constraint or interface is affected.** All seven merges are approved packet tasks (v046 and v044), each merged after its review, tester and CI; TASK-043 to TASK-045 under komy's standing approval of 2026-12-19, TASK-046 and TASK-040 on komy's word and the standing approval of 2026-12-21. SLICE-012 changes nothing they built except the step 2 page and notice, as this packet states. The hosted test copy is unchanged by all of them.

**The hosted test copy against Base-sha.** As last recorded (T-044 sitting, 2026-12-12) it runs 4aedfda with the planner on (v018). From 4aedfda to e9ba68d, the only path outside `apps/planner/`, `templates/planner/`, `tests/` and `docs/evidence/` is `docs/runbooks/restore.md`; the planner migrations added are 0010 to 0015, all additive. Each step between them was assessed at its own Gate 6 (handoffs v042, v044, v046 and this one). Sitting B deploys this packet's final head, reached only through this packet's own merges from Base-sha (S7 otherwise).

Effects carried into this packet:
- every test file at Base-sha is a kept test, except the lines "Planner tests at the base" names;
- the restore runbook block (design "Rollback" steps (1) to (7)) already names the picture pot's parts; this packet rehearses them against the block and never edits the runbook;
- `picture.band_not_your_size` is in the wording list (read by komy on 2026-12-15) and named by no module or template at Base-sha; TASK-052 is the first to show it.

## Blocking questions
none

## Accepted non-blocking uncertainties
- **SPIKE-012's answer is not known yet.** Building tasks use the picture stand-in and do not wait for it. Only TASK-050's merge waits for TASK-047's report, because the report sets the output format, the compression value and the label language (design "Delegated to implementation", Q-167). If the report says a picture cannot be held under 300 KB by size or compression alone, or komy as risk-owner finds the share of pictures with numbers, sizes or regular post rows above their tolerance (RISK-227), the slice stops at S13 and the lead takes it to komy; no fallback is chosen by execution.
- **komy's tolerance for RISK-227 is komy's to state when reading the report.** The design gives no number; RISK-227 is accepted in its pass-022 wording, which already says Ruling B reduces and does not remove it. komy's answer (go on, or back to the risk-owner step) is recorded with its receipt in TASK-047's evidence.
- **The harm pause is SLICE-014's.** ADR-020 (3) and ADR-019 (3) refuse picture admissions during a harm pause and keep set-asides for presses during one; no harm pause exists at Base-sha. This packet builds no harm-pause behaviour: the picture admission's "paused" outcome, the held-result and kept-then-noticed fixtures, the press during a pause and remade step 2 pictures are SLICE-014's (VER-024, VER-208, VER-220 (4)), built in the same lock without moving what this packet builds. VER-037's 7-day fixture is run here with D's Confirm outside any harm pause (TASK-049 AC2), as handoff v044 did for VER-008.
- **The launch time is SLICE-015's.** VER-217 (6) and (7) need production to write the launch time in both databases at the first switch-on and the daily alert while it is missing from the record (ADR-014, ADR-021 (2), (7)); delivery v017 places the launch-time writing in SLICE-015. This packet's gate reads the earliest launch time held in either database or the record when one exists, and its tests set made-up launch times; it writes none. The first real sending time (ADR-021 (8), VER-217 (9)) is written here, since it is written at a picture admission.
- **Plans made before the picture pot (test copies only).** A plan already on a test copy when this release arrives holds no picture ledger entry. As handoff v044 read it for the Claude pot, its Confirm is a confirmation after the release: the one picture room check runs at that press (ADR-019 (4)), which can never let recorded picture cost pass the budget. Production holds no plans.
- **VER-202's picture clauses** (3 pictures running on a delayed picture stand-in, 4 Confirm requests waiting for slow pictures) are run in TASK-053 on a closed local copy with the hosted copy's process layout (2 gunicorn workers with threads, the worker process, 120-second timeout), not on the hosted test copy: VER-202's environment row reads "test copy with made-up data", and running them on the hosted copy would need komy to set and unset a delayed stand-in there. If the lead reads VER-202 as requiring the hosted copy, sitting B gains that step; nothing else changes.
- **VER-213 on the hosted copy.** Sitting B rehearses only part (2), the picture-key setting, which delivery v017 places in SLICE-012. On a test copy the setting must never hold a key (FR-026, VER-205), so the rehearsal clears the setting, sets a made-up placeholder that is not a key (for example `REHEARSAL-NOT-A-KEY`), and clears it again before the end; the gate stays *stand-in* throughout and the end state is checked empty (TASK-054 AC4). Parts (1) and (3) are SLICE-016's production repeat; dropping the hosted planner database would delete visitors' plans (v018).
- **Q-194** (FR-024's Example phrase still says the request holds the sizes; data-owner): under Q-193 Ruling B no house size is sent, which FR-024's "only" allows; VER-216 (5) checks it. The phrase is corrected at the next requirements reopen.
- **Q-187** (risk-owner) stays open until the VER-039 report (SLICE-015).
- **RISK-217 observation** (review design-014): ADR-019 (6) releases a confirmed plan's picture rest that can never pay a retry, so after a later rate drop a retry that could then succeed is lost. The lead mentions it to komy with this packet (information only; RISK-217 is accepted).
- **What this slice does not build:** the harm pause and remakes (SLICE-014), the daily limits (SLICE-013), the production startup checks beyond those VER-217 names (SLICE-015), the launch-time writing (SLICE-015), the production OpenAI key, project usage limit and zero-retention request (SLICE-016, LP-P8), any change to the text check, the lists, the instructions, the money count, the tables, the engine or the drawing.
- **Sensitive workflows** are enabled without the toolkit's live acceptance run. komy accepted this as risk-owner (Q-097). This packet records no acceptance of its own.

## komy-only points
Everything in this packet not listed here may be approved by the lead under komy's standing approval of 2026-12-21 (plans, task specs and merges, each merge only after review, tester and CI pass at the task head). These need komy, each time:

| # | Point | Kind | When | Task |
| --- | --- | --- | --- | --- |
| K1 | Create or open komy's OpenAI organization, add prepaid credit (under USD 3 for the spike) and a spike project with image rights only and a low spend limit | money; paid account | sitting A, before TASK-047's run | TASK-047 |
| K2 | Create the spike key, hand it to the closed spike copy as a hidden setting (never through chat, a file or a log), and delete it in the console after the run; the deletion recorded | console step on the tablet | sitting A | TASK-047 |
| K3 | Read the spike report as risk-owner: the share of pictures showing a number, a size or a regular row of posts or rafters; answer "go on" or "back to the risk-owner step" (RISK-227) | risk judgement (RISK-227 accepted; the tolerance is komy's) | sitting A, after the run | TASK-047 |
| K4 | Judge, or have a Swahili speaker komy trusts judge, whether each Swahili picture's labels are spelled right (Q-167: English labels if more than 1 picture in 5 has a misspelling) | reading | sitting A | TASK-047 |
| K5 | Read SLICE-012's new Swahili wording lines beside their English, once, as one batch (Q-090 and Q-177 practice) | reading, in chat, no console | before TASK-048 merges | TASK-048 to TASK-052 |
| K6 | The one hosted sitting: backup, deploy, migrations, the exchange rate on komy's planner page, TASK-032's readings and TASK-054's checks, the picture-key rehearsal | sitting on the tablet with console steps | sitting B, after TASK-053 merges | TASK-032, TASK-054 |
| K7 | Any failure after the allowed loops, any stop of this packet that the lead routes to komy (S1 to S14), and any new risk acceptance | as the standing approval states | when it happens | any |

No other money is needed: test copies spend nothing (both stand-ins); the KES 10,000 picture budget and KES 20 per plan are komy's decision already (DEC-041). Two items are the lead's to settle, not this packet's: whether the sponsor's allowance for the changed test lines and the three shared files ("Approvals") falls under the standing approval, and whether `pex.sh` accepts the standing-approval receipt at the handoff authorization.

## Approvals and residual-risk acceptance
- requirements/v035 sha256:9b298bf9706d7e735ad5d31a3a38c9ebef3176169df96aaea1d02bff123f86b1: approved by komy (product-owner) on 2026-12-18T12:51:23Z (receipt user-turn:2026-12-18/Approve v035).
- design/v031 sha256:8018208178af573cc5e5e951bb6ab6da2699ba7b6a8650ba054d82aa03c75341: approved by komy as architect on 2026-12-18T13:37:24Z, as risk-owner on 13:46:09Z and as data-owner on 13:46:13Z (receipts user-turn:2026-12-18/Approve v031 + Approve wording + Approve both; user-turn:2026-12-18/Approve in both roles).
- delivery/v017: to be approved as product owner and delivery representative (by komy, or by the lead under the standing approval of 2026-12-21); its hash and receipt are copied here from MANIFEST.md once frozen and approved. This is the packet's Delivery-baseline: SLICE-012 Now, TASK-032 folded into its one hosted sitting, no I-001 condition.
- **Sponsor's allowance (CON-001, ADR-018, ADR-015).** This packet's list under "Planner tests at the base" and the three shared-file edits need the sponsor's allowance, recorded by the lead at this packet's handoff authorization. Whether the standing approval covers it is the lead's call; if not, it is one chat question to komy, no sitting. No listed test line or shared file changes before it is recorded.
- **Standing approval.** komy's standing approval of 2026-12-21 lets the lead approve this packet's task specs and merges, each after its review, tester and CI pass at its head, recorded in the task's file as "approved under komy's standing approval of 2026-12-21" before it is relied on. It does not cover the komy-only points above.

Residual risks accepted by komy as risk-owner for their current wording (MANIFEST.md "Risks") and linked to this slice: RISK-001 and RISK-018 (2026-12-14: the big picture is more tempting to build from than the drawing below it; treated by the band, the illustration-only line and the drawing directly below), RISK-227 (2026-12-14: numbers or bays may still appear; SPIKE-012 measures the share for komy), RISK-221 (no person checks a picture before the farmer sees it), RISK-217 (a rate or price rise can leave the third picture unpaid), RISK-216 (the loop can stall), RISK-020 (a script timing its starts can briefly pause new plans), RISK-017 and RISK-218 (the picture company's keeping, before LP-P8), RISK-009, RISK-201, RISK-203, RISK-206, RISK-207, RISK-208, RISK-209, RISK-211, RISK-222. Execution never accepts a risk.

## Change control
Material requirement or design changes found during execution return to the owning gate through the pre-execution lead (`pex.sh reject` / `pex.sh invalidate`). Execution never absorbs them silently.

### Stop-and-return conditions
Execution stops the affected task and reports to the pre-execution lead, with the evidence, without working around it, when any of these occurs:

- S1 (CON-001, VER-013): any test or build check present at Base-sha fails, or would pass only by changing a file or line that "Planner tests at the base" does not allow, or before the sponsor's allowance is recorded.
- S2 (ADR-017, VER-214): a money count figure, line, label or pinned value changes.
- S3 (FR-003, NFR-006, ADR-004): the text check, a reviewed list, the NFR-006 set or an instruction text would change, or the scored NFR-006 run changes its result. Pictures are not checked (Q-117); nothing in this slice touches the check.
- S4 (merges and approvals): a task would merge before it has passed its own review, tester and CI at its head, or before its approval (komy's word or the standing approval, recorded in its file); or a task that adds a Swahili line would merge before komy's reading (K5) is recorded; or any task other than TASK-032 and TASK-054 would deploy to the hosted test copy or change one of its settings.
- S5: any new runtime or test dependency, new permission, outside service other than OpenAI's images endpoint (production only) or outbound connection is needed, or any change to a prohibited path.
- S6 (CON-004): any step needs real data, or a copy the team builds or tests on is found to hold data that is not made up. Exception: plans visitors enter on the hosted test copy while the planner is on (v018); they are not touched and are not S6.
- S7: before each task starts, `pex.sh check-drift I-002` (or, while it cannot reach a clone, a read of main) shows that main has moved from Base-sha by anything other than this packet's own merges. An I-001 merge, a platform fix or an owner-requested change counts as drift. Reject to readiness rework; the slicer assesses the changed paths. Never substitute a SHA.
- S8 (availability, not a failure): komy, the hosted test copy or komy's OpenAI organization is not available for TASK-047, TASK-032 or TASK-054. Report to the lead; building tasks are not affected.
- S9: the approved design does not say something a criterion needs, and no delegated choice covers it. Ask through the lead; do not guess.
- S10 (FR-024, ADR-022 (2), (6)): a picture request would hold any field beyond ADR-022 (2)'s list, a house length, width or height, a `user` field, or a part name that depends on an answer other than bird type and number; or a farmer's browser would load anything from the picture company.
- S11 (hosted-copy hold): before sitting B, anyone needs to update the hosted test copy from main, or it is found to have been updated or to run something other than 4aedfda. Execution stops and reports to the lead, and komy decides.
- S12 (FR-026, VER-205): any key would sit on a test copy other than TASK-047's closed spike copy, or a key would pass through chat, a file, a log, a commit or an evidence record; or the hosted test copy would make an outbound request to the picture company.
- S13 (SPIKE-012): the report shows a picture over 300 KB that no size or compression value within ADR-022 brings under it, or komy as risk-owner answers "back to the risk-owner step" on RISK-227. The slice stops at that point; the lead takes it to komy. No design fallback is chosen by execution.
- S14 (NFR-007, BR-011): at any step of any test, recorded picture cost plus open picture amounts passes the budget, or a plan shows more than 3 pictures.

### Planner tests at the base (CON-001, ADR-018, VER-219)
Read-only at Base-sha e9ba68d. Each changed test is named in the task's evidence, line by line, with the property it served and the test that now covers it. These changes need the sponsor's allowance (see "Approvals").

- **Kept, byte-identical, must pass at every task head:** every test file and fixture at Base-sha except the lines listed below. That includes in particular every check, list and NFR-006 test (SLICE-017), every money test (SLICE-011, `test_planner_task036.py` to `test_planner_task040.py`), every SLICE-009 and SLICE-010 test except the lines below, the drawing tests, the step 1 "no `<img`" assertions (`test_planner_step1.py` line 416, `test_planner_plan.py` line 81, `test_planner_task023.py` line 322: pictures are step 2 only), the inventory tests `tests/test_task008_ops.py`, and every test outside the planner.
- **Changed, allowed to change only as stated** (searched by the slicer at e9ba68d with `git grep` for `picture`, `/pic/`, `<img` and `img ` in `tests/`):
  - in TASK-048: `tests/test_planner_form.py` lines 411 to 413 (the comment and the assertion that the notice holds no "picture" or "mchoro"): FR-011's notice now names the picture company with its keeping line, so the assertion becomes that the notice holds exactly that line from the status record (ADR-021 (5)) and still no budget band (line 410 unchanged); property: the notice says only what the record allows; now covered by the changed lines and TASK-048 AC5;
  - in TASK-052: `tests/test_planner_task029.py` line 286 (no `<img` on the step 2 page) and `tests/test_planner_task030.py` line 244 (no `<img` on the step 2 page; the step 1 case unchanged): pictures are `<img>` elements from `/planner/pic/<key>/`, so each becomes "every `<img` loads only from `/planner/pic/` and no `<script`, `<link`, `<iframe`, `@import` or outside address"; property: the page loads nothing from outside; now covered by the changed lines and TASK-052 AC5 (VER-036 browser part, VER-218);
  - in TASK-052: `tests/test_planner_task034_band.py` lines 35 to 58 (the band line is on no step 1 or step 2 page, and no module or template names it): the band now shows above picture 1, so these become "the band line is on every step 2 page whose picture 1 is made, in the page's language, and on no step 1 page and no step 2 page whose picture 1 is not made"; lines 1 to 33 (the wording entry, made up and unapproved, komy's English) unchanged; property: the band shows exactly where ADR-020 (5) places it; now covered by the changed lines and TASK-052 AC2.
  Any other change to an existing test line is S1. The search is a text search: a test whose input is assembled at run time can still fail at a task head; that is S1 and the lead returns with the named line for a new allowance.

### Owner's standing rules
- Made-up data only, everywhere this work builds or tests (CON-004). Exception: visitors' plans on the hosted test copy (v018), never read or touched.
- No SMS-provider, payment, credit-bureau or messaging-app integration (CON-002, CON-006).
- Nothing is sent to Anthropic or OpenAI from any test copy, and no key exists on any test copy (VER-205). The one exception is TASK-047's closed spike copy with komy's spike key, removed afterwards.
- Production receives the merged code with the planner switched off (DEC-016). No production host exists yet, so no production deployment is part of this slice.
- komy approves each step that is theirs ("komy-only points"). Plain language to komy, every term explained in one line (CLAUDE.md).

### Slice-wide fixed decisions
- DEC-035 and ADR-022: OpenAI's image API, pinned gpt-image-2, medium quality, `n` = 1, landscape, compressed output, standard-library HTTPS, no `user` field, allowed fields only; Q-193 Ruling B (no house size, no numbers, no regular post or rafter row); per-type feeders, drinkers and birds (DEC-044 Option A). DEC-039: no backup company.
- DEC-032 and ADR-020: the picture loop in the existing worker, leases and generations, the loop thread never makes or waits on a call, the Confirm wait of at most 110 seconds, the big first picture under the bold band (ADR-020 (5), ADR-023 (1)).
- DEC-041 and ADR-019: KES 10,000 a month, KES 20 per plan, under the same month-row lock as the Claude pot (ADR-007), released with it after 7 days unconfirmed, late confirmation judged once.
- DEC-036, DEC-038 and ADR-021: one code-held status record, the deadline 1 calendar month after the start, the gate states, the test seam reachable only inside the test runner.
- DEC-010 and ADR-010: the inventory check's exception field.
- DEC-008 and ADR-005: picture addresses with 128-bit keys stored as hashes, always 200, never a visit; "Show pictures" a POST with the token in the body.
- DEC-014 and ADR-009: pictures go with the plan; delete-now and the 30-day sweep remove them.
- DEC-002, DEC-003, ADR-001, ADR-002: pictures are rows in the planner database; money in the platform database.
- DEC-012: the stand-ins on test copies. DEC-016 and ADR-014: the production switch off by default.
- ADR-015 and ADR-018: shared files by added lines only, as listed; kept tests byte-identical; changed tests named.
- Q-167: labels in the farmer's language, English if SPIKE-012 finds Swahili misspelled in more than 1 picture in 5; the illustration-only line always in the farmer's language. Q-117: pictures are not checked by the text check.

### Task order
1. TASK-047 (sitting A) runs as soon as komy can sit; it blocks no building task except TASK-050's merge.
2. TASK-048 starts from main at Base-sha once the drift check shows no drift. komy's one batch reading of SLICE-012's new Swahili lines (K5) is recorded before TASK-048 merges.
3. TASK-049, then TASK-050, then TASK-051, then TASK-052, then TASK-053 each start from main as the task before left it, after the same drift check, and merge when each has passed (S4). TASK-050 merges only after TASK-047's report is in and komy's K3 answer is "go on".
4. Sitting B, after TASK-053 has merged: TASK-032 first (backup, deploy, exchange rate, SLICE-010's checks), then TASK-054 (SLICE-012's hosted checks), in the one sitting. SLICE-012 is finished when TASK-054 passes.

## TASK-047 - SPIKE-012: real pictures for made-up farms show whether the Ruling B request gives light, correctly labelled pictures without sizes or post rows
Owning-gate: 6
Links: SLICE-012, FR-024, NFR-001, BR-003, RISK-227, RISK-208
Verification: VER-205, VER-216
Problem: the picture settings (output format, compression, label language) and the share of pictures that still show a number, a size or a regular row of posts or rafters under Q-193 Ruling B are unknown until real gpt-image-2 calls are made with the pass-021 instructions (design "Spikes placed", SPIKE-012 and its pass-021 row).
Actor: komy as sponsor (account and credit), operator (key) and risk-owner (the report), on their tablet, guided by a building-team session with no access of its own; the building team running the spike copy.
Outcome: on a closed spike copy with komy's spike key and made-up fixtures only, each picture's size, time and cost are measured, the Swahili labels' spelling is judged, the share of pictures showing a number, a size or a regular post or rafter row is reported to komy, the format, compression and label language are set within ADR-022, and the key is deleted.
Business-value: the picture slice is built on measured settings, and komy decides with real pictures in hand whether Ruling B is enough (RISK-227, Q-167).
Risk-class: sensitive
Risk-class-rationale: it uses komy's paid account and a real key outside Kenya; a key leak or a real-data request would breach VER-205 and the data policy (RISK-208).
Smallest-viable-slice: SPIKE-012's 5 made-up fixtures (each type, a mix, a large flock) in English and Swahili, with the pass-021 instructions and the Ruling B request, on one closed spike copy, in one sitting.
Why-not-smaller: fewer fixtures would not cover each bird type's part names and the large flock; one language would leave Q-167 unanswered.
Blast-radius: a closed spike copy and komy's OpenAI organization only; no repository change, no test copy, no hosted copy, no farmer.
In-scope: the closed spike copy from Base-sha's image or a scratch run script kept outside the repository (as SPIKE-011, `evidence/I002-TASK-035*`); the request built exactly as ADR-022 (2) and (6) state, with the fixed per-type instructions; size, time and the usage field per picture; the label spelling judgement; the tester's marking of each picture for numbers, sizes and regular post or rafter rows; the report to komy; the chosen format, compression and label language written into the evidence for TASK-050; key removal recorded.
Out-of-scope: any repository change (TASK-050 builds the connector); the production key, project and usage limit (SLICE-016); the hosted test copy; any real farmer's answers.
Fixed-decisions: ADR-022 (1), (2), (6); Q-193 Ruling B; Q-167; design "Spikes placed" (SPIKE-012 and its pass-021 row) and "Deployment" Keys (spike key on a spike copy, removed afterwards); DEC-035, DEC-044 Option A.
Delegated-choices: the spike copy's mechanics and the hidden-setting hand-over, within the SPIKE-011 pattern; the five fixtures' made-up values; the output format and compression value within ADR-022 (design "Delegated to implementation"); the report's layout.
Constraints: S8, S12, S13; the key never in chat, a file, a log, a commit or an evidence record; made-up fixtures only (CON-004); spend under USD 3; the pictures and requests kept only as made-up evidence in claude30, never in the execution repository.
Permissions-and-dependencies: komy's OpenAI organization with prepaid credit and a spike project with image rights only (K1, K2); no repository permission or dependency.
Migration: none
Rollout: one sitting A; the report goes to komy in the same sitting.
Rollback: delete the key; nothing else to undo.
Observability: the evidence record: per picture its fixture, language, size, time, usage cost, spelling mark and numbers-or-rows mark.
Documentation: evidence/I002-TASK-047/ in claude30 (guide, key record without the key, requests, report, komy's answers with receipts).
Open-questions: none

### Acceptance criteria
| AC | Criterion | Verification | Environment | Fixtures | Tolerance | Method | Evidence owner |
| --- | --- | --- | --- | --- | --- | --- | --- |
| AC1 | The spike key is created by komy, sits only on the closed spike copy as a hidden setting, and is deleted by komy in the console after the run; the deletion is recorded, dated; no file, log, commit, chat or evidence record holds a string in the form of an OpenAI key; the hosted test copy and every other test copy hold no picture key before, during and after; total spend is under USD 3. | VER-205 | closed spike copy; komy's OpenAI console | the spike key | 0 key strings found; spend < USD 3 | inspection, key-form search of outputs, console record | data-owner; tester records |
| AC2 | Every request sent holds only ADR-022 (2)'s fields (number of houses per type, each bird type and its number, the part names in the plan's language with that type's feeders, drinkers and birds, the county) and the fixed instructions with Ruling B's lines; none holds a house length, width or height, a `user` field, a budget, a link or any other answer; two fixtures with the same types, numbers, county and language send byte-identical requests. | VER-216 | closed spike copy | the 5 made-up fixtures, English and Swahili | 0 extra fields | recorded requests, automated comparison | tester |
| AC3 | For each of the 10 pictures the report gives its byte size at the chosen format and compression, the time from request to bytes, and the cost read from the usage field (or "not given"); the chosen values are those for which every picture is at most 300 KB, or the report says no value within ADR-022 achieves it (S13). | VER-216 | closed spike copy | the 10 pictures | each ≤ 300 KB, or S13 | measurement | tester |
| AC4 | The Swahili labels of each of the 5 Swahili pictures are marked spelled right or misspelled by komy or a Swahili speaker komy trusts; if more than 1 in 5 is misspelled the label language becomes English for every plan, otherwise the farmer's language (Q-167); the decision is written for TASK-050. | VER-216 | evidence record | the 5 Swahili pictures | the Q-167 rule exactly | inspection | product-owner |
| AC5 | Each picture is marked by the tester for a number, a size, or a regular row of evenly spaced posts or rafters; the report gives the share per language and overall, with each marked picture, and komy as risk-owner records "go on" or "back to the risk-owner step" with the receipt (RISK-227). | VER-216 | evidence record | the 10 pictures | none (komy's judgement recorded) | inspection | risk-owner |

## TASK-048 - Pictures start and stop exactly as the picture-company status record allows, the notice names the picture company honestly, and the component check shows the right state
Owning-gate: 6
Links: SLICE-012, BR-012, FR-011, FR-026, CON-003, RISK-017, RISK-206, RISK-218, RISK-222
Verification: VER-217, VER-205, VER-013
Problem: at Base-sha nothing records whether the picture company may receive anything, no gate decides whether a picture may be asked for, the notice says nothing about the picture company, and the Kenya-only component check has no exception path or interim state.
Actor: komy as data-owner and risk-owner; a farmer reading the notice; whoever runs a production release.
Outcome: a code-held status record (ADR-021 (1)) drives one gate, asked at every new step 1 and before every picture admission: off production it gives only *stand-in*; in production *no key*, *not yet allowed*, *allowed* or *stopped* by the record, the earliest launch time held and the deadline rule; the test runner alone can make the gate answer "production" while every picture goes to the stand-in; the notice and "What we keep" name the picture company with the line the record allows; the component check shows "allowed by accepted risk until <deadline>", "allowed by exception", "not sending (no key)" or fails; the alerts fire 7 days before the deadline and when the stop begins.
Business-value: nothing real can reach the picture company before komy's acceptance and the lawyer's view, and pictures stop by themselves 1 month after launch unless the three steps are done (BR-012, FR-026, LP-P8).
Risk-class: sensitive
Risk-class-rationale: it decides whether farmers' details may leave Kenya to a company whose keeping is not yet known (RISK-017, RISK-218), and it edits a shared platform file (`apps/ops/inventory.py`, CON-001).
Smallest-viable-slice: the record, the deadline rule, the gate with its provider and test seam, the notice line, the component check's exception field and interim states, the two alerts and the startup refusals ADR-021 states for the record and the stand-in.
Why-not-smaller: the picture pot (TASK-049) and every picture admission (TASK-051) ask this gate first; a gate without the record or the seam could not be tested in its production states.
Blast-radius: the step 1 form's notice and every plan page's "What we keep" section (one added line); komy's planner page (record fingerprint, first real sending time); startup in production; the inventory report. No change to the check, money count or drawing.
In-scope: the record's fields (ADR-021 (1)) with made-up references on test copies; the deadline (ADR-021 (3)), with startup refusing a rule that could pass 3 months; the gate (ADR-021 (4)) and its provider and seam (ADR-021 (9)): the provider refuses replacement unless the test runner's own marker is set; startup in production refuses the stand-in switch on and any provider but the real one; the first real sending time written once into both databases at the first admission under *allowed* (ADR-021 (8)), and shown on komy's page with the launch time and the record's fingerprint; the notice line (ADR-021 (5), FR-011) in the step 1 notice and "What we keep" (ADR-009), with startup refusing a keeping-terms reference without an approved keeping line; the component check (ADR-010, ADR-021 (6)) by added lines in `apps/ops/inventory.py`, with new tests and the existing ones unchanged; the alerts 7 days before the deadline and when the stop begins (ADR-021 (7), through the existing alert function); the settings names for the picture key and the stand-in switch in `config/settings/base.py`, with defaults needing no value; every new wording entry of SLICE-012 in both languages, made up and unapproved (the notice line here; the illustration-only line, the "use the measured drawing" line, the "being made" notice, the "Show pictures" button and the per-type part names including feeders, drinkers and birds, for TASK-050 and TASK-052), so komy reads them once (K5).
Out-of-scope: writing the launch time and its daily alert (SLICE-015; VER-217 (6), (7)); the picture pot (TASK-049); making pictures (TASK-051); the production inventory configuration's component entries (SLICE-016); the real exception entry for Claude, which waits for the lawyer-checked record (LP-P4).
Fixed-decisions: ADR-021 (1) to (9) except the launch-time writing; ADR-010; DEC-036, DEC-038, DEC-010; FR-011, FR-026; Q-152, Q-153, Q-157, Q-159.
Delegated-choices: the record's file format; how the seam's provider is replaced inside the test runner, as long as nothing outside the test process can select it (design "Delegated to implementation"); module layout; test layout; the made-up references used in tests.
Constraints: S1, S4, S5, S6, S11, S12; `apps/ops/inventory.py` and `config/settings/base.py` by added lines only, each with the sponsor's allowance; the example inventory configuration and `tests/test_task008_ops.py` unchanged; the changed lines of `tests/test_planner_form.py` only as allowed.
Permissions-and-dependencies: none
Migration: additive only, if the first real sending time needs a new column or row in either database; none otherwise.
Rollout: merged to main once it has passed (S4); test copies give *stand-in* only; production receives it with the switch off.
Rollback: revert the merge; an added column stays unused.
Observability: komy's page shows the record's fingerprint, the launch time held and the first real sending time; the two alerts through the existing alert function, counts only.
Documentation: docs/evidence/TASK-048-evidence.md: the gate-state table per case (input, expected, observed), the changed test lines with property and allowance, the shared-file diffs (added lines only).
Open-questions: none

### Acceptance criteria
| AC | Criterion | Verification | Environment | Fixtures | Tolerance | Method | Evidence owner |
| --- | --- | --- | --- | --- | --- | --- | --- |
| AC1 | Through the test seam with made-up records and a moved clock: with the RISK-017 reference and no lawyer's view reference the gate is *not yet allowed*, a new step 1 sets aside nothing for pictures and is marked "no pictures", and the component check fails; with both references it is *allowed* and the check shows "allowed by accepted risk until <deadline>", the deadline being the made-up launch time plus one calendar month (31 January gives the last day of February); at and after the deadline without (i), (ii) and (iii) it is *stopped* and the check fails; with (i), (ii) and (iii) and the finding "adequate" it is *allowed* and the check shows "allowed by exception"; with "not adequate" or none it stays *stopped* (VER-217 (1) to (4), gate part). | VER-217 | test copy, made-up data, test seam | made-up status records and launch times | exact states | automated test, moved clock | tester |
| AC2 | With test settings and no key the gate gives *stand-in*; with production settings through the seam and no OpenAI key it gives *no key*, the component check shows "not sending (no key)" and does not fail; a record whose rule could give a deadline later than 3 months after the start, production settings with the stand-in switch on, and a gate provider other than the real one are each refused at startup with the real provider and production settings; outside the test runner the seam's provider cannot be selected by any environment variable, setting, database value or URL (VER-217 (5), (8), ADR-021 (9)). | VER-217 | test copy and startup tests with production settings | made-up records | exact | automated test | tester |
| AC3 | The first request admitted under *allowed* (through the seam, sent to the stand-in) writes its time once into the platform database and the planner database's launch record; a later request does not change it; komy's planner page shows it with the launch time held and the record's fingerprint (VER-217 (9)). | VER-217 | test copy, made-up data, test seam | made-up records | written once; never overwritten | automated test | tester |
| AC4 | 7 days before a made-up deadline komy's made-up alert fires once; when *stopped* begins it fires once; both through the existing alert function, holding no farmer data (VER-217 (3), alert part). | VER-217 | test copy, made-up data, test seam | made-up record and clock | one alert each | automated test, moved clock | tester |
| AC5 | The step 1 notice and "What we keep" on every plan page name the picture company with "We do not yet know how long it keeps what it receives" in the page's language until (i) is recorded, and the approved keeping line after; a record with a keeping-terms reference but no approved keeping line is refused at startup; the step 1 notice still shows no budget band; `tests/test_planner_form.py` changes only at lines 411 to 413 as allowed (FR-011, ADR-021 (5), ADR-009). | VER-217 | test copy, made-up data | made-up records; both languages | exact text; changed lines only as allowed | automated page tests, diff | tester |
| AC6 | No test copy holds a picture key: with test settings a submit, a Confirm and the gate make no outbound request; `tests/test_task008_ops.py` and the example inventory configuration are byte-identical and pass; `apps/ops/inventory.py` and `config/settings/base.py` show added lines only (VER-205, CON-001). | VER-205 | build | the full suite; `git diff <Base-sha>` | 0 outbound requests; 0 changed or removed lines in the two shared files | automated test, diff | tester |
| AC7 | No regression: the full suite passes (0 failed, skips as at Base-sha); the scored NFR-006 run's result is unchanged; every changed existing test line is listed in the evidence with its property and allowance; komy's K5 reading of every new SLICE-012 Swahili line is recorded before the merge. | VER-013 | build and CI at the task head | the full suite | 0 failed; NFR-006 result unchanged | full suite run, scored run, diff, record check | tester; product-owner for K5 |

## TASK-049 - komy's picture month never passes KES 10,000: KES 20 is kept back per new plan, released after 7 days unconfirmed, and a late confirmer is judged once
Owning-gate: 6
Links: SLICE-012, BR-011, FR-025, NFR-007, CON-006, CON-007, RISK-020, RISK-209, RISK-211, RISK-217
Verification: VER-037, VER-207, VER-220, VER-210, VER-013
Problem: at Base-sha only the Claude pot exists; nothing keeps picture money back for a new plan, so pictures could be asked for beyond a monthly budget.
Actor: komy as sponsor; a farmer starting or confirming a plan.
Outcome: the platform database's month row carries the picture budget and recorded picture cost; under the same month-row lock as the Claude pot, a new step 1 checks recorded picture cost plus every open picture amount plus KES 20 within the budget when the gate says *allowed* or *stand-in*, refuses the start with the shared pause message otherwise, and on success writes a KES 20 set-aside with the plan's Claude release time; under *no key*, *not yet allowed* or *stopped* it checks nothing, writes nothing and marks the plan "no pictures" for good; the picture set-aside follows the Claude one's 7-day release, keep at the first Confirm let through, and other releases in the same transactions; a Confirm after the release makes the one picture room check in the transaction of the Claude late check; komy's page shows the picture pot honestly.
Business-value: komy's worst picture month is KES 10,000, and a farmer who confirms within 7 days gets his pictures even while new plans are paused (BR-011, NFR-007).
Risk-class: sensitive
Risk-class-rationale: money under komy's budget; a wrong order inside the lock could pass the budget or refuse a confirmed farmer his pictures (RISK-209, RISK-211).
Smallest-viable-slice: the pot, its set-aside at a new step 1, its release, keep and late check with the Claude pot, its other releases at deletion and at a start that shows nothing, a money-settings change's effect, and komy's page sections.
Why-not-smaller: the picture set-aside and the Claude set-aside never part (ADR-019 (3)); building one without its release and late check would hold the budget full or refuse late confirmers wrongly.
Blast-radius: the locked step of every new step 1 and every Confirm; the money ledger (new entries marked with their pot); komy's planner page. No change to the Claude pot's amounts, messages or order.
In-scope: ADR-019 (1) to (4), (6) except the release when step 2 is shown with all its pictures and the rest that can never pay a retry (TASK-051), and (8); ADR-007's lock order with the picture check in step (4)'s transaction; the gate read at the start and at the late check (TASK-048); the hourly tidy-up treating picture entries as Claude entries; the restore correction of the picture pot as design "Rollback" and the runbook block on main state it, rehearsed on a test copy (VER-206 restore part); a money-settings change: picture set-asides stay KES 20 and the new most-cost applies at the next admission (VER-210 picture part).
Out-of-scope: picture admissions, holds, settles and retries (TASK-051); the release when step 2 is shown with all its pictures (TASK-051); harm-pause presses, held results and withdrawn Confirms (SLICE-014); the day's overall count (SLICE-013); editing the restore runbook.
Fixed-decisions: ADR-019; ADR-007 (1) to (6) as on main; DEC-041 (KES 10,000, KES 20); FR-025 as approved; design "Money rules"; reading 56 (d) (judged once) and 59 (c) (a press that fails the Claude check makes no picture check).
Delegated-choices: model and field layout; how the pot is marked on ledger entries; test layout.
Constraints: S1, S2, S4, S14; the Claude pot's tests byte-identical and passing; the shared pause message unchanged (it names no end date and never says "until the next month").
Permissions-and-dependencies: none
Migration: additive migrations in the platform database (picture budget and recorded picture cost on the month row, pot marks on entries) and, if needed, the planner database ("no pictures" mark), each additive and run as the existing schema owner; a platform backup before them on any copy that holds data.
Rollout: merged to main once it has passed (S4); test copies use a made-up budget through test settings; production receives it with the switch off.
Rollback: revert the merge; added columns stay unused; no amount is moved by a revert.
Observability: komy's page sections per ADR-019 (8); the existing alert function for warnings.
Documentation: docs/evidence/TASK-049-evidence.md: the fixture tables with every amount at every step, the restore rehearsal record, the migration list.
Open-questions: none

### Acceptance criteria
| AC | Criterion | Verification | Environment | Fixtures | Tolerance | Method | Evidence owner |
| --- | --- | --- | --- | --- | --- | --- | --- |
| AC1 | With a made-up budget and per-plan limit and the gate *stand-in*: plans start until new ones pause; after each request recorded picture cost plus open picture amounts is at most the budget; the pause message is the shared one and never says "until the next month"; a step 1 start that shows nothing releases its picture set-aside at once; delete-now releases it at once; with the gate *stopped* through the seam and the picture budget full, a new plan still starts, sets aside nothing for pictures and is marked "no pictures", while plans started before keep their set-asides (FR-025 oracle). | VER-037 | test copy, made-up data | budget 300, per-plan 30 | every amount exact | automated test, moved clock | tester |
| AC2 | The VER-037 7-day fixture with D's Confirm made on 7 March outside any harm pause (the harm-pause parts are SLICE-014's): budget KES 300, per-plan KES 30, KES 180 recorded on 1 March; A, B, C, D start on 2 March at 10:00 (set aside 120); a fifth start at 11:00 gets the pause message (330); A confirms on 4 March and its pictures are paid from its set-aside (made-up cost KES 24: recorded 204, set aside 90); D confirms on 7 March (recorded 228, set aside 60); B, opened on 5 and 8 March, and C have their set-asides released by 11:00 on 9 March (set aside 0, room 72); F starts on 10 March (set aside 30, room 42); B confirms on 11 March: the room check passes (288), KES 30 is set aside and its pictures are paid from it (recorded 252, set aside 30, room 18); C confirms on 12 March: the check fails (312), C is marked "no pictures" for good and no picture is wanted then or at C's visit on 13 March. At every step recorded cost plus open amounts is at most 300. The picture costs here are written by a test helper standing in for TASK-051's settle. | VER-037 | test copy, made-up data | the fixture, times in EAT | every amount exact | automated test, moved clock | tester |
| AC3 | Release on the entry, not the state, and late confirmation (VER-220 (1) to (3), picture pot): a plan in step 1 opened on days 5 and 6, and one whose Confirm the locked step refused, have both set-asides released no later than 1 hour after the release time; with the sweep stopped, a new start at release time plus 1 minute finds them already released in its own locked step; a day-8 Confirm with Claude and picture room gets a kept Claude set-aside and a kept KES 20 picture set-aside; with Claude room and no picture room, step 2 and "no pictures" for good; with no Claude room, the late-confirmer message, nothing written and no picture check; a plan with no picture entry (made before this release) is checked as a late confirmer; a Confirm as the release time passes is kept or late-checked, never both. | VER-220 | test copy, made-up data | VER-220 (1) to (3) picture parts | at most 1 hour late; 0 presses both kept and late-checked | automated test, moved clock, concurrency test | tester |
| AC4 | With two web processes and the worker against one platform database, a new step 1 and a competing picture admission for the last picture room never take the pot past its budget, and two submits with one token write one set of picture entries (VER-207 (4), (5), picture pot). | VER-207 | test copy, made-up data | lowered budget | 0 overruns | automated concurrency test | tester |
| AC5 | komy's page shows, for the picture pot, the budget, recorded cost, open set-asides split into unconfirmed (each with its release time), kept and confirmed-with-missing, the next release time, late confirmations by outcome (pictures, no room, Claude turned away), and the days in the last 7 on which either pot paused new plans; it warns under KES 1,000 of free room and at 3 or more pause days; each figure equals the ledger at chosen moments of AC2's fixture (VER-220 (5), picture pot; the "held until resume" split is SLICE-014's). | VER-220 | test copy, made-up data | AC2's fixture | exact | automated page test | tester |
| AC6 | A money-settings change of the picture price or size keeps open picture set-asides at KES 20, records the new fingerprint, and applies the new most-cost at the next admission (VER-210 picture part); on a test copy, the restore runbook's picture-pot steps as on main reconcile picture set-asides from the plans' release facts (an entry kept after the restore point kept again, a passed release time released, a missing entry inside its release time re-created) with the correction entered, and after every step neither pot passed its limit (VER-206 restore part); the runbook file is byte-identical to Base-sha. | VER-210 | test copy, made-up data | made-up settings change; a made-up restore | exact; runbook unchanged | automated test; rehearsal record | tester |
| AC7 | No regression: the full suite passes (0 failed, skips as at Base-sha), the Claude pot's tests byte-identical; the migrations are additive only; no money count figure changes (S2). | VER-013 | build and CI at the task head | the full suite | 0 failed | full suite run, migration diff | tester |

## TASK-050 - A picture request holds only the allowed fields, never a house size, and names each bird type's feeders, drinkers and birds
Owning-gate: 6
Links: SLICE-012, FR-024, BR-003, BR-012, CON-003, CON-005, RISK-001, RISK-018, RISK-208, RISK-221, RISK-227
Verification: VER-036, VER-216, VER-205
Problem: no picture request or connector exists at Base-sha; the request must carry only ADR-022 (2)'s fields, no house size (Ruling B), and fixed per-type instructions, and the connector must classify OpenAI's answers without ever running on a test copy.
Actor: the planner on the farmer's behalf; komy as data-owner.
Outcome: a request builder that, from a plan, makes for each of its 3 subjects (ADR-020 (4)) a request holding only the number of houses per type, each bird type and its number, the part names in the label language (each type's fixed list with its feeders, drinkers and birds) and the county, plus the fixed instructions with Ruling B's lines; a connector over the standard library's HTTPS client posting to the configured images endpoint with the pinned model, medium quality, `n` = 1, a landscape size and SPIKE-012's format and compression, no `user` field; a picture stand-in returning the fixed made-up "test picture" on every test copy; answers classified as short, lasting (alerting komy), content refusal or success.
Business-value: only what komy allowed goes to the picture company, and the picture cannot hand a fundi a length to divide (FR-024, BR-003, RISK-227).
Risk-class: sensitive
Risk-class-rationale: it builds the only path by which planner data can leave Kenya to OpenAI (RISK-017, RISK-208); a stray field would breach FR-024.
Smallest-viable-slice: the builder, the fixed instructions per type and subject, the connector with its answer classes, the stand-in, and the label-language setting from TASK-047.
Why-not-smaller: the loop (TASK-051) calls exactly this interface; a connector without the builder's field guard would let other answers through.
Blast-radius: the planner's picture interface only; nothing is sent from any test copy; production makes no call until the gate says *allowed* and a key is set.
In-scope: ADR-022 (1) to (6); the label language per Q-167 and TASK-047 AC4; the format and compression per TASK-047 AC3; part names from the wording list (added in TASK-048, read by komy); the fixed instructions' final wording (delegated, within ADR-022 and CON-005); the answer classes of ADR-022 (4) and their alerts through the existing alert function; logging of class, status and code only.
Out-of-scope: when pictures are asked for, admission, storage and settle (TASK-051); pages (TASK-052); the production key and project (SLICE-016).
Fixed-decisions: ADR-022; DEC-035, DEC-039, DEC-044 Option A; Q-193 Ruling B; Q-167; FR-024 as approved (its "only" is a ceiling; Q-194 non-blocking).
Delegated-choices: the three subjects' and the instructions' final wording within ADR-022 (2) and (6) and CON-005; the output format and compression value within TASK-047's result; module layout; test layout.
Constraints: S5, S10, S12, S13; no network in tests; the request builder never reads the budget, the link, the address, any other answer, any money figure or Claude's text; merges only after TASK-047's report and komy's K3 "go on".
Permissions-and-dependencies: none
Migration: none
Rollout: merged to main once it has passed (S4) and after TASK-047's report; test copies use the stand-in.
Rollback: revert the merge.
Observability: the client logs error class, status and code only; lasting refusals alert komy.
Documentation: docs/evidence/TASK-050-evidence.md: the recorded requests per fixture, the field list check, the fixed instructions per type and subject, the answer-class table.
Open-questions: none

### Acceptance criteria
| AC | Criterion | Verification | Environment | Fixtures | Tolerance | Method | Evidence owner |
| --- | --- | --- | --- | --- | --- | --- | --- |
| AC1 | Every request recorded at the stand-in over the fixture set holds only the fields of ADR-022 (2) and the fixed instructions; none holds a budget, link, address, other answer, money figure, Claude text, house length, width or height, or a `user` field; a made-up plan with KES 150,000, Nakuru, borehole and first time sends "Nakuru" and none of 150,000, borehole or first time (FR-024 Example, read under Ruling B). | VER-036 | test copy, made-up data | VER-002 and VER-005 made-up fixtures, both languages | 0 extra fields | automated test at the stand-in | tester |
| AC2 | Two plans with the same bird types, numbers, county and language but different water ("none" and piped), power ("none" and mains), warmth, ground, flock start, experience, land and budget send byte-identical requests; no request names a water storage tank, a powered or lit part, or a brooder or warmth part; each type's request names its feeders, drinkers and birds (VER-216 (5), design-010 F-058). | VER-216 | test copy, made-up data | paired made-up plans for each type and a mix | byte-identical | automated test | tester |
| AC3 | The fixed instructions for every type and subject hold "no numbers, no measurements, labels are part names only", the timber-only-at-corners, door, eave and ridge line with "no row of evenly spaced posts or rafters", the photo-like view with frame, iron-sheet roof, mesh walls, block dwarf wall, birds, feeders, drinkers and a floor not crowded, exact quoted labels, "no other text", and nothing copied from any reference (ADR-022 (2), (6) B2, CON-005); the label language is the one TASK-047 AC4 set. | VER-216 | build | the instruction texts | every element present | automated test, inspection | tester; reviewer |
| AC4 | Against a local fake endpoint inside the test process: the connector posts the pinned model, medium quality, `n` = 1, a landscape size and TASK-047's format and compression, with no `user` field and no file; 401, 403, 429 without retry advice, billing, quota, usage-limit and unknown statuses are lasting and raise komy's alert once; 429 with retry advice, 500, 502, 503, 504 and no answer are short; a content refusal is its own reason; the log lines hold only class, status and code. | VER-216 | build | made-up answers from the fake | exact classes; 0 request bodies in logs | automated unit test | tester |
| AC5 | With test settings the stand-in answers every request with the fixed made-up "test picture" and nothing leaves the process; with production settings and no key no request is made (gate *no key*, TASK-048); no configured picture service other than OpenAI's images endpoint exists (VER-036 inspection part, VER-205). | VER-205 | build; inspection | test and production settings | 0 outbound requests | automated test, inspection | tester; data-owner |
| AC6 | No regression: the full suite passes (0 failed, skips as at Base-sha); no new dependency; the text check, lists and instructions byte-identical. | VER-013 | build and CI at the task head | the full suite | 0 failed | full suite run, diff | tester |

## TASK-051 - The worker makes up to 3 pictures per confirmed plan within its set-aside, stores them with the plan, and recovers from a stall
Owning-gate: 6
Links: SLICE-012, FR-023, FR-025, NFR-002, BR-004, BR-015, RISK-203, RISK-209, RISK-216, RISK-217, RISK-221
Verification: VER-216, VER-206, VER-035, VER-037, VER-013
Problem: nothing at Base-sha makes, stores or pays for pictures; a picture call takes about 33 seconds and must never hold up the worker's other jobs or step 2.
Actor: the platform's worker on the farmer's behalf; komy as operator.
Outcome: one job-list entry keeps a picture loop alive in the existing worker; at a step 2 admission the plan's 3 pictures are marked wanted (or written failed "stopped" when the gate refuses); the loop admits each picture under the month-row lock against the gate and the set-aside's rest, hands it to one of at most 3 call threads, checks the bytes, stores them with a fresh 128-bit picture key (hash stored) if the plan and attempt are still current, settles the cost and releases the rest when step 2 is shown with all its pictures; a stalled loop is replaced, a stopped attempt is failed after 5 minutes and paid once; counts of requested, made and not made per day and month hold nothing about any farmer.
Business-value: confirmed farmers get their pictures without slowing the website, and komy pays only within the set-aside (FR-023, BR-004, NFR-007).
Risk-class: sensitive
Risk-class-rationale: concurrency across two databases with money settle; a wrong guard pays twice or stores a picture for a deleted plan (RISK-209, RISK-211, RISK-216); it edits a shared file (`apps/core/jobs.py`).
Smallest-viable-slice: the job entry, the loop with leases, generations and call threads, the wanted marking at admission, the per-picture admission, call, byte check, storage and settle, the stopped-attempt rule, the release at show-with-all-pictures and the rest that can never pay a retry, and the counts.
Why-not-smaller: a loop without leases and generations cannot recover from a hang without paying twice; storage without the settle would leave holds open.
Blast-radius: the worker process (a new daemon thread beside the job list's thread), the planner database (picture rows), the money ledger (picture holds and settles); the SMS outbox job's timing must not change.
In-scope: ADR-020 (1) to (4) and (6); ADR-019 (5) and (6) (holds, settle, release at show-with-all-pictures, the rest that can never pay a retry); the "picture loop stalled" alert after 10 minutes without a heartbeat; the "wanted" write order (ADR-020 (2)) and its recovery at the loop's minute check; the job entry `planner_pictures` in `apps/core/jobs.py` by one added line; counts per day and month by outcome and reason.
Out-of-scope: the page, the Confirm wait and "Show pictures" (TASK-052); a missing picture's retry at a counted visit (TASK-052 triggers it; this task admits it); the harm pause's "paused" outcome and remade step 2 pictures (SLICE-014).
Fixed-decisions: ADR-020 (1) to (4), (6); ADR-019 (5), (6); ADR-002 (pictures as planner database rows); ADR-005 (picture keys stored as hashes); DEC-032; design "Failure, retry, idempotency and consistency" rows for pictures.
Delegated-choices: the wake interval (at most 5 seconds) and thread mechanics, as long as the loop thread never makes or waits on a call and writes its heartbeat at every wake (design "Delegated to implementation"); model and migration layout; test layout.
Constraints: S1, S4, S5, S6, S14; `apps/core/jobs.py` by one added line with the sponsor's allowance, `planner_sweep` unchanged; the stand-in timed like SRC-066 in tests.
Permissions-and-dependencies: none
Migration: additive migrations in the planner database (picture rows with key hash, state, reason, times, generation; lease rows in the platform database, ADR-020 (1)), run as the existing schema owner.
Rollout: merged to main once it has passed (S4); on test copies the stand-in answers.
Rollback: revert the merge; dropping the picture table loses pictures only (design "Rollback").
Observability: heartbeat, counts by outcome and reason, the stalled alert; the client's class, status and code only.
Documentation: docs/evidence/TASK-051-evidence.md: each VER-216 case with timings, the kill and hang records, the amounts after each case.
Open-questions: none

### Acceptance criteria
| AC | Criterion | Verification | Environment | Fixtures | Tolerance | Method | Evidence owner |
| --- | --- | --- | --- | --- | --- | --- | --- |
| AC1 | A confirmed plan's 3 pictures are wanted at the step 2 admission and all stored within 60 seconds with a 35-second stand-in; at most 3 picture calls run at once across two confirmed plans; the SMS outbox job still runs each minute meanwhile; a refused admission never marks pictures wanted; a gate other than *allowed* or *stand-in* at the admission writes them failed "stopped" at once (VER-216 (1), (6), ADR-020 (2)). | VER-216 | test copy, made-up data | timed stand-in | ≤ 60 s; ≤ 3 at once | automated test | tester |
| AC2 | The loop thread is killed: the job entry restarts it within a minute and the running picture is failed after 5 minutes, its hold recorded at most-cost and never paid twice; the loop is made to hang (a call that never returns, and separately a hang outside the call): a replacement generation starts within about 3 minutes, the hung attempt is failed after 5 minutes, its lease expires, a late result from the hung loop is neither stored nor paid twice, and the hung loop exits when it wakes; with the replacement also hung, "picture loop stalled" fires after 10 minutes without a heartbeat; a worker restart frees every lease of the earlier start (VER-216 (2)). | VER-216 | test copy, made-up data | timed and hanging stand-ins | exact; 0 double payments | automated test, moved clock | tester |
| AC3 | With a 140-second stand-in the heartbeat is written at every wake throughout the call and no replacement starts; with the loop thread hung while a 60-second call runs on its call thread, the replacement starts, the call's picture, returned before its attempt is stopped, is stored and settled once, and the new generation does not take it again (VER-216 (2), design-011 F-067). | VER-216 | test copy, made-up data | timed stand-ins | exact | automated test | tester |
| AC4 | A raised made-up rate makes the third picture not fit: two stored, the third failed "did not fit", no request made; bytes not in the requested format, or over 2 MB, are discarded and counted; a picture between 300 KB and 2 MB is stored and counted "oversize"; at a counted visit's retry check with no missing picture fitting the rest, the rest is released and those pictures are failed "did not fit" for good (VER-216 (3), (4), ADR-019 (6)). | VER-216 | test copy, made-up data | made-up rates and byte streams | exact | automated test | tester |
| AC5 | The worker is killed during a picture call and, separately, between the reply and the settle: the picture is failed within 5 minutes, its hold recorded at most-cost, never paid twice, and the set-aside's rest is correct; a plan deleted while its picture runs never has the picture stored and its set-aside is released; when step 2 is shown with all its pictures the rest is released (VER-206 picture parts, ADR-019 (6)). | VER-206 | test copy, made-up data | timed stand-in | exact amounts | automated test | tester |
| AC6 | The "wanted" write is made to fail after the step 2 admission commits: the plan keeps its set-aside, the loop's minute check marks its 3 pictures wanted and they are made; counts of requested, made and not made per day and month equal the stand-in's results by reason and hold nothing about any farmer (VER-216 (6), VER-035 counts). | VER-035 | test copy, made-up data | made-up plans | exact | automated test | tester |
| AC7 | No regression: the full suite passes (0 failed, skips as at Base-sha); `apps/core/jobs.py` shows one added line and no other change; the migrations are additive; at every step of every test recorded picture cost plus open amounts is at most the budget (S14). | VER-013 | build and CI at the task head | the full suite | 0 failed | full suite run, diff | tester |

## TASK-052 - The farmer sees picture 1 big above our drawing under the bold band, pictures 2 and 3 below, each from the platform, and step 2 never waits more than 110 seconds for them
Owning-gate: 6
Links: SLICE-012, FR-023, FR-024, BR-015, NFR-001, NFR-002, NFR-004, CON-007, RISK-001, RISK-018, RISK-201, RISK-203
Verification: VER-035, VER-218, VER-216, VER-201, VER-036, VER-013
Problem: step 2 at Base-sha shows our drawing and no picture; the pictures must be shown from the platform, the first big above the drawing under the bold band, with the illustration-only line under each, without ever holding up step 2.
Actor: a farmer who has confirmed his plan, on a phone or in print.
Outcome: the step 2 page shows picture 1, when made, directly above our exact drawing across the full width with the bold band carrying `picture.band_not_your_size` and the illustration-only line beneath; pictures 2 and 3 smaller below the drawing, lazy-loaded; "The pictures could not be made now; use the measured drawing." in place of each failed or stopped picture; "being made" with a "Show pictures" button when the Confirm wait ends with pictures still running; the Confirm request waits at most 110 seconds after the press; each picture is served from `/planner/pic/<picture-key>/`; a missing picture is wanted again once at each counted visit; pictures go with the plan.
Business-value: the farmer sees an appealing picture of his farm and is told plainly to build from the measured drawing below it (FR-023, BR-015, RISK-018).
Risk-class: sensitive
Risk-class-rationale: the big picture is more tempting to build from than the drawing (RISK-001, RISK-018); new public addresses must keep links and keys out of logs (RISK-201).
Smallest-viable-slice: the layout and band, the fixed lines, the Confirm wait and "Show pictures", the picture address with its placeholder, the retry at a counted visit, deletion and sweep with the plan, print, and the weight and timing measures.
Why-not-smaller: showing pictures without the band and the drawing directly below would break ADR-020 (5) and Ruling B (B3); an address without the placeholder and redaction would leak keys to logs.
Blast-radius: step 2's page and print layout, one new GET address and one new POST address under `/planner/`, the plan's last-visit rule for "Show pictures", the sweep and delete-now.
In-scope: ADR-020 (5), (6) (NFR-002's measure); ADR-023 (1) (picture 1 above the drawing); ADR-005's picture address and "Show pictures"; the redaction filter covering picture keys; ADR-009 (delete-now removes pictures); the 30-day sweep removing pictures; FR-023's retry at a counted visit; the illustration-only line, the "use the measured drawing" line and the "being made" notice from the wording list (read by komy, K5); the three changed test files as "Planner tests at the base" allows.
Out-of-scope: making pictures (TASK-051); the harm pause and remakes (SLICE-014); any change to the drawing, its size, its position or its own lines.
Fixed-decisions: ADR-020 (5), (6); ADR-023 (1); ADR-005; ADR-009; ADR-022 (6) B3; DEC-044 Option A; FR-023 as approved; NFR-001 (each picture at most 300 KB, measured separately; the page without pictures within its limit).
Delegated-choices: template and CSS details within ADR-020 (5) (band in high contrast, white bold text on a dark band, at least section-heading size); test layout.
Constraints: S1, S4, S6, S10, S11; no script on planner pages; no outside resource; the drawing block byte-identical in content; shared partials unchanged (VER-211).
Permissions-and-dependencies: none
Migration: none
Rollout: merged to main once it has passed (S4); on test copies picture 1's place shows the stand-in picture.
Rollback: revert the merge; pictures stay stored and unshown.
Observability: NFR-002's picture measure per first showing of step 2 after a Confirm; counts unchanged from TASK-051.
Documentation: docs/evidence/TASK-052-evidence.md: screenshots at 360 px and wide screen and print, both languages, page and picture weights, the Confirm wait timings, the changed test lines with property and allowance.
Open-questions: none

### Acceptance criteria
| AC | Criterion | Verification | Environment | Fixtures | Tolerance | Method | Evidence owner |
| --- | --- | --- | --- | --- | --- | --- | --- |
| AC1 | With a 35-second picture stand-in and a 45-second Claude stand-in, the Confirm page arrives with all 3 pictures without any tap within 120 seconds of the press; with a 150-second picture stand-in it arrives within 110 seconds showing "being made" and "Show pictures", counted as a miss in NFR-002's measure; a "Show pictures" press does not wait and counts as a visit; the wait moves the last visit once (VER-216 (7), ADR-020 (5)). | VER-216 | test copy, made-up data | timed stand-ins | ≤ 120 s; ≤ 110 s | automated test | tester |
| AC2 | When picture 1 is made it is directly above the drawing across the full content width at 360 px and in print, under a band carrying `picture.band_not_your_size` in the page's language, with the illustration-only line beneath; pictures 2 and 3 are below the drawing, smaller, lazy-loaded, each with the line; when picture 1 is not made nothing is above the drawing and the notice or the fixed line is below it; no step 1 page holds the band line; `tests/test_planner_task034_band.py` changes only at lines 35 to 58 as allowed (ADR-020 (5), Ruling B B3). | VER-035 | test copy, made-up data, both languages | made-up plans with 0 to 3 pictures made | exact placement | automated page test, screenshots | tester; product-owner inspects screenshots |
| AC3 | A failing or silent stand-in never delays or withholds step 2; the fixed "use the measured drawing" line shows in place of each missing picture; a missing picture is wanted again only at a later counted visit, once per visit, while the set-aside rest covers it; a "no pictures" plan is never retried; at most 3 pictures are ever shown (VER-035, FR-023). | VER-035 | test copy, made-up data | failing stand-in; made-up visits | exact | automated test | tester |
| AC4 | A picture address answers 200 with the picture, its stored type, `nosniff` and private caching; an unknown, deleted or malformed key answers 200 with the fixed placeholder; a fetch never moves the last visit; delete-now and the 30-day sweep remove a plan's pictures, after which their addresses give the placeholder; 100,000 made-up keys find no picture (VER-218). | VER-218 | test copy, made-up data | made-up plans and keys | exact; 0 found | automated test | tester |
| AC5 | Opening each planner page of each confirmed fixture (step 1, step 2, each picture, the drawing, the printable form) in a browser makes no request outside the platform, and every picture loads from `/planner/pic/`; `tests/test_planner_task029.py` line 286 and `tests/test_planner_task030.py` line 244 change only as allowed (VER-036 browser part). | VER-036 | test copy, made-up data, current browser engine | the confirmed fixtures | 0 outside requests | automated browser test, diff | tester |
| AC6 | Each picture served is measured separately at most 300 KB (or counted "oversize" up to 2 MB); the step 2 page without its pictures stays within its NFR-001 limit; every picture carries its width and height; opening, mistyping and deleting made-up picture addresses, and a forced error on them, leave no picture key, token or answer in the captured Django, gunicorn and front-door output, with the switch on and off (VER-201 automated part). | VER-201 | test copy, made-up data | made-up markers of at least 16 random characters | 0 matches | automated test, log capture | tester |
| AC7 | No regression: the full suite passes (0 failed, skips as at Base-sha); VER-211's switch-off comparison of shared pages is unchanged; every changed existing test line is listed with its property and allowance. | VER-013 | build and CI at the task head | the full suite | 0 failed | full suite run, VER-211 run, diff | tester |

## TASK-053 - The picture slice is proven end to end on a test copy, including the busy website and the money limit
Owning-gate: 6
Links: SLICE-012, FR-023, FR-025, NFR-002, NFR-007, CON-001, RISK-203, RISK-207
Verification: VER-037, VER-202, VER-035, VER-013, VER-219
Problem: each task proves its own part; nothing yet proves the farmer's whole picture journey, the website's responsiveness with pictures running, and NFR-007 across a month change together.
Actor: a farmer from start to step 2 with pictures; komy as sponsor.
Outcome: on a closed local copy with the hosted copy's process layout, made-up farmers start, confirm early, confirm late, never confirm, fail pictures and cross a month change; the budget is never passed, confirmed farmers get their pictures, and the website's other pages answer within 2 seconds while pictures and Confirms wait.
Business-value: komy gets one proof that the slice works as a whole before it reaches the hosted copy (OUTCOME-001, NFR-007).
Risk-class: sensitive
Risk-class-rationale: it is the last check before the hosted deploy of four slices at once.
Smallest-viable-slice: one end-to-end fixture run with the measures of NFR-007 and VER-202's picture clauses, and the slice-wide diff checks.
Why-not-smaller: the parts interact (lock, loop, pages, gate); only a joint run shows they do.
Blast-radius: tests and evidence only; no production code change beyond fixes the run reveals, each named.
In-scope: NFR-007's scenario (many made-up farmers, early, late and never confirming, failing pictures, plans opened again, a month change; harm pause excluded, SLICE-014); VER-202's picture clauses on the closed copy (3 pictures running on a delayed stand-in: sign-in and group-buying pages within 2 seconds, the SMS outbox each minute; 4 Confirms waiting for slow pictures: the same pages within 2 seconds, a fifth planner request gets the busy message, each Confirm answers within 110 seconds); the slice-wide checks of shared files and tests.
Out-of-scope: the hosted copy (TASK-032, TASK-054); the harm pause; production.
Fixed-decisions: as TASK-048 to TASK-052.
Delegated-choices: the run's fixture generator and its size, as long as NFR-007's stimulus is covered; the closed copy's mechanics.
Constraints: S1, S5, S6, S14; made-up data only.
Permissions-and-dependencies: none
Migration: none
Rollout: merged to main once it has passed (S4).
Rollback: revert the merge.
Observability: the run's amount table and timings in the evidence.
Documentation: docs/evidence/TASK-053-evidence.md: the run's amounts at every step, VER-202 timings, the slice-wide diff summary.
Open-questions: none

### Acceptance criteria
| AC | Criterion | Verification | Environment | Fixtures | Tolerance | Method | Evidence owner |
| --- | --- | --- | --- | --- | --- | --- | --- |
| AC1 | NFR-007's scenario on a lowered made-up budget and limit with a moved clock across a month change: recorded picture cost per month never passes the budget, no request starts that could pass it, recorded plus open never passes it at any moment; 0 plans confirmed before their release refused their first pictures for the budget; 100 percent of unconfirmed set-asides released within 1 hour after their 7 days whatever visits fell in them; late confirmers get pictures in 100 percent of passed checks and 0 requests after failed ones; amounts carry into the new month; no plan shows more than 3 pictures. | VER-037 | closed local copy, made-up data | the NFR-007 fixture set | exact; 0 overruns | automated run, moved clock | tester |
| AC2 | VER-202's picture clauses on the closed copy with the hosted process layout: with 3 pictures running on a delayed stand-in, sign-in and group-buying pages answer within 2 seconds and the SMS outbox job runs each minute; with 4 Confirm requests waiting for slow pictures, the same pages answer within 2 seconds, a fifth planner request gets the busy message, and every waiting Confirm answers within 110 seconds of its press. | VER-202 | closed local copy, made-up data | delayed stand-ins | ≤ 2 s; ≤ 110 s | automated timing run | tester |
| AC3 | A made-up farmer's whole journey in English and Swahili: form, step 1, Confirm, step 2 with picture 1 (stand-in) under the band above the drawing, pictures 2 and 3 below, a failed picture retried at the next counted visit, "What we keep" naming the picture company, delete-now removing the plan and its pictures; the counts on komy's page equal the run. | VER-035 | closed local copy, made-up data | two made-up farmers | exact | automated end-to-end test | tester |
| AC4 | Slice-wide: `git diff <Base-sha>` shows the three shared files by added lines only, every other change inside the allowed paths, no runbook, `deploy/`, dependency or CI change, and the only changed existing test lines those "Planner tests at the base" lists, each named in its task's evidence; the full suite passes (0 failed, skips as at Base-sha). | VER-219 | build and CI at the task head | `git diff <Base-sha>` | exact | diff inspection, full suite run | tester; reviewer |

## TASK-032 - komy puts SLICE-010 to SLICE-012 on the hosted test copy in one guided sitting, and judges step 2 and the restyled drawing there
Owning-gate: 6
Links: SLICE-012, FR-005, FR-006, FR-019, FR-022, CON-004, RISK-201, RISK-208
Verification: VER-005, VER-205, VER-201, VER-031, VER-034, VER-006
Problem: the hosted test copy runs 4aedfda with step 1 only. komy wants step 2 and the restyled drawing there, checked with them; from delivery v017 this is done in the one sitting that also puts SLICE-011, SLICE-017 and SLICE-012 on the copy, with no I-001 condition (komy cancelled I-001's 8-day test on 2026-12-21).
Actor: komy as operator, product-owner and data-owner, on their tablet, guided by a building-team session with no access of its own.
Outcome: the copy runs this packet's final head with the planner on; komy has set the exchange rate on their planner page; step 1 plans made before the deploy can be confirmed; nothing can leave the copy for an AI service and the logs hold no link or answer; komy has read step 2 and the restyled drawing, shown and printed, and deleted a made-up plan themselves.
Business-value: komy and testers can use the full plan with the drawing to build from, the money limit and the new check on the internet-reachable copy (OUTCOME-001).
Risk-class: sensitive
Risk-class-rationale: an internet-reachable copy with the planner public, a restart during the deploy, and migrations on both databases.
Smallest-viable-slice: one deploy and the checks only the hosted copy can show; handoff v042's approved criteria with only what the folding changes.
Why-not-smaller: the deploy without the checks would leave the copy unproven; the checks need the deploy.
Blast-radius: the hosted test copy's web and worker processes and both databases (additive migrations only, planner 0010 to 0015 and this packet's own, and the platform database's money tables; visitors' plans are kept and become confirmable as late confirmations).
In-scope: precondition checks; the guided deploy by komy with a platform backup first; the exchange rate set by komy; the post-deploy checks below; the end-state record.
Out-of-scope: any repository change (a defect found is reported under S1 or S9); production; real AI keys; SLICE-012's hosted checks (TASK-054, same sitting).
Fixed-decisions: Q-082 and Q-086 A (komy performs every step, guided); the hosted-copy hold; the v018 decision (planner stays on); DEC-016 (production untouched); DEC-044 Option A (the restyled drawing stays the one to build from); Q-175 as answered on 2026-12-21 (no I-001 wait).
Delegated-choices: the guide's wording and step order within the runbooks at the final head; the made-up fixtures used; how evidence is captured from the tablet without recording addresses, login lines or setting values (TASK-024 lesson); the made-up exchange rate komy enters.
Constraints: S8, S11 (the copy still runs 4aedfda at the start), S7 (`pex.sh check-drift I-002` shows only this packet's merges since Base-sha), S6 (every value submitted is made up; visitors' plans are not touched); log markers of at least 16 random characters; VER-205; the lead never holds the copy's login or any key.
Permissions-and-dependencies: none (komy's existing console access to the copy)
Migration: the release's additive migrations on both databases as the existing schema owner, as the runbooks at the final head describe, after a platform backup proved readable.
Rollout: one guided sitting B; the planner left on at the end (v018).
Rollback: switch the planner off at once (komy, guided); or redeploy 4aedfda, whose code ignores the added columns and tables.
Observability: image ids, plan counts before and after, and komy's page after the sitting, recorded in the evidence.
Documentation: evidence/I002-TASK-032/ in claude30 (guide and sitting record); no repository change.
Open-questions: none

### Acceptance criteria
| AC | Criterion | Verification | Environment | Fixtures | Tolerance | Method | Evidence owner |
| --- | --- | --- | --- | --- | --- | --- | --- |
| AC1 | Before the deploy: check-drift shows only this packet's merges since Base-sha; the copy still runs 4aedfda; a backup is taken and proved readable. After komy's deploy the copy runs the final head; komy sets a made-up exchange rate on their planner page; a made-up step 1 plan recorded before the deploy is confirmed (as a late confirmation) and shows step 2. Every value submitted in the sitting is made up. | VER-005 | hosted test copy | a made-up pre-deploy plan and the guide's fixtures | exact | guided sitting with console and browser | tester; data-owner for the made-up inspection |
| AC2 | komy reads, by name only, the copy's environment: no Claude key and no picture key holds a value, and both stand-ins are on. A made-up Confirm makes no outbound connection to any AI service, as the copy's records show. | VER-205 | hosted test copy | one made-up Confirm | 0 outbound AI connections | inspection and record check | data-owner; tester records |
| AC3 | After made-up submits, Confirms, opens, mistyped links and a delete with markers of at least 16 random characters, a search of the journal, the database log and the front door's output over the sitting finds no marker, token or answer. | VER-201 | hosted test copy | the guide's markers | 0 matches | guided log search | tester |
| AC4 | VER-005, product-owner inspection part. komy confirms the guide's made-up "fits" fixture in English and its mixed fixture in Swahili on their tablet. They record that the money items, profit, payback and restock lines, the comparison, the roadmap and the warnings read as intended, and that the Swahili form's two "none" choices read differently. | VER-005 | hosted test copy, komy's tablet | two made-up fixtures | none (komy's judgement recorded) | inspection | product-owner |
| AC5 | VER-031, product-owner inspection part. komy confirms the guide's made-up far-too-small fixture. They record that the top line comes first on step 2 shown and printed, the money line heads the money section, and the drawing shows the houses running past their land with the drawing line. | VER-031 | hosted test copy, komy's tablet | one made-up fixture | none (komy's judgement recorded) | inspection | product-owner |
| AC6 | VER-034, product-owner inspection part. komy views the restyled step 2 drawing on their tablet and prints it, or saves it as a PDF, in grey. They record that it reads as the drawing to build from, its sizes legible, roof, walls, dwarf wall and ground told apart in grey, and that nothing on it reproduces the reference images, the Ghanaian plan or komy's own example pictures (VER-015, ADR-011 (8i)). | VER-034 | hosted test copy, komy's tablet and printer or PDF | one made-up mixed fixture | none (komy's judgement recorded) | inspection | product-owner |
| AC7 | komy deletes one of the sitting's made-up plans with "Delete my plan now". Its link then gives only the expired page. At the end, komy's planner page shows the sitting's counts, the step 2 monthly count included, and no plan. The planner is left on, checked by opening the form. | VER-006 | hosted test copy | one made-up plan | exact | guided browser check | tester |

## TASK-054 - On the hosted test copy, pictures come only from the stand-in, their addresses leave nothing in the logs, and komy can clear the picture key setting
Owning-gate: 6
Links: SLICE-012, FR-026, FR-023, BR-012, CON-004, RISK-201, RISK-208, RISK-213
Verification: VER-038, VER-201, VER-205, VER-213, VER-035
Problem: the hosted test copy is internet-reachable and strangers may type real answers there (v018); before LP-P8's records exist nothing from it may reach the picture company, and its logs must hold no picture key (SPIKE-005 repeated with picture addresses).
Actor: komy as operator and data-owner, on their tablet, guided by a building-team session with no access of its own, in the same sitting B as TASK-032.
Outcome: after TASK-032's deploy, a visitor-style confirmed plan on the copy makes no request to the picture company and shows the stand-in picture under the band above the drawing; picture addresses leave no key, token or answer in any log; komy has cleared and set the picture key setting from the tablet (a placeholder, never a key) and left it empty; the end state is recorded.
Business-value: the copy shows the picture layout to komy and testers while sending nothing real to OpenAI (FR-026, BR-012), and komy has rehearsed the picture switch-off they would use in production (VER-213, RISK-213).
Risk-class: sensitive
Risk-class-rationale: an internet-reachable copy where strangers may type real answers; any outbound picture request would send them abroad.
Smallest-viable-slice: the outbound check, the log inventory with picture addresses, komy's view of the picture layout, and VER-213's picture part.
Why-not-smaller: each of the four is a hosted-only proof the design places in this slice (SPIKE-005, VER-038, VER-213 (2)).
Blast-radius: the hosted test copy's settings (the picture key setting, cleared at the end) and logs; no repository change.
In-scope: VER-038 on the copy; SPIKE-005's log inventory repeated with picture addresses (VER-201 inspection part); komy's tablet view and print of step 2 with pictures; VER-213 (2) with timing; the end-state record.
Out-of-scope: VER-213 (1) and (3) (SLICE-016's production repeat); real pictures on the copy (a design change, design "Notes for the lead" (1)); VER-202's picture clauses (TASK-053, unless the lead adds them here).
Fixed-decisions: FR-026; ADR-021 (4) (off production the gate gives only *stand-in*); ADR-005 (picture addresses always 200); Q-082 and Q-086 A; v018.
Delegated-choices: the guide's wording; the made-up markers and fixtures; the placeholder value used for the rehearsal, as long as it cannot be mistaken for a key.
Constraints: S8, S11, S12; TASK-032 has passed AC1 and AC2 in this sitting first; the lead never holds the copy's login or any key.
Permissions-and-dependencies: none (komy's existing console access)
Migration: none
Rollout: the same sitting B, after TASK-032.
Rollback: switch the planner off (komy, guided); the setting is left empty.
Observability: the sitting record: outbound check result, log search result, the setting's state at the end, VER-213 (2)'s time taken.
Documentation: evidence/I002-TASK-054/ in claude30 (guide and sitting record); no repository change.
Open-questions: none

### Acceptance criteria
| AC | Criterion | Verification | Environment | Fixtures | Tolerance | Method | Evidence owner |
| --- | --- | --- | --- | --- | --- | --- | --- |
| AC1 | A visitor-style made-up plan confirmed on the copy makes no request to the picture company, as the copy's outbound record or picture stand-in shows; komy reads by name that the picture key setting holds no value and the picture stand-in is on; komy's page shows the gate as *stand-in* (VER-038, VER-205). | VER-038 | hosted test copy | one made-up plan | 0 outbound picture requests | guided inspection and record check | data-owner; tester records |
| AC2 | After opening known, unknown, deleted and malformed made-up picture addresses and "Show pictures" presses, with markers of at least 16 random characters, a search of the journal, the database log and the front door's output over the sitting finds no picture key, token, marker or answer; the inventory of where the copy logs is recorded as SPIKE-005's repeat with picture addresses (VER-201 inspection part). | VER-201 | hosted test copy | the guide's markers | 0 matches | guided log search, inventory record | tester; data-owner inspects |
| AC3 | komy views a made-up confirmed plan's step 2 on their tablet in English and Swahili and prints it, or saves it as a PDF: picture 1's stand-in "test picture" sits big directly above the drawing under the bold band line, with the illustration-only line beneath, pictures 2 and 3 below the drawing; komy records that the band and lines read as intended and that the drawing still reads as the one to build from (VER-035 inspection, RISK-018). | VER-035 | hosted test copy, komy's tablet and printer or PDF | one made-up plan | none (komy's judgement recorded) | inspection | product-owner |
| AC4 | VER-213 (2) on the copy: komy, on the tablet only, clears the picture key setting, sets it to a made-up placeholder that is not a key, and clears it again, with the processes restarted as the runbook says; the gate stays *stand-in* throughout, no outbound picture request is made, and at the end the setting holds no value; the time taken and any step komy could not do are recorded. | VER-213 | hosted test copy, komy's tablet | the placeholder | setting empty at the end; 0 outbound requests | guided rehearsal | komy as operator; the lead records |
| AC5 | At the end, the planner is on (checked by opening the form); komy's planner page shows the sitting's picture counts (requested, made and not made, from the stand-in) and the picture pot, with no plan listed; the sitting record names the deployed head, image ids and the end time. | VER-035 | hosted test copy | the sitting's made-up plans | exact | guided browser check, record | tester |
