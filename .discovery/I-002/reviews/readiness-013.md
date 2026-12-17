# Review - readiness pass 013

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: readiness
Pass: 013
Reviewer-role: independent-challenger
Fresh-context: yes
Candidate: baselines/handoff/v015
Candidate-hash: sha256:4252cf198ec878c12feaae246ed0d243854f6438137d7451ea5ae140bbabe3f3
Inputs: .discovery/I-002/baselines/handoff/v015/ (MANIFEST.md; artifacts/07-execution-handoff.md read in full, lines 1 to 705, except TASK-006 to TASK-008, lines 497 to 597, which were not re-read; the DEC files were listed but not read). Compared with .discovery/I-002/baselines/handoff/v014/artifacts/07-execution-handoff.md: the header, "Blocking questions" to "Task order" (lines 216 to 314), TASK-009 and TASK-010 in full. TASK-004 to TASK-008 criteria were compared by count only (46 criterion rows in v014, 51 in v015, the 5 new ones being TASK-011's) plus a reading of TASK-004 and TASK-005 in v015. Charter .discovery/_toolkit/roles/independent-challenger.md; CLAUDE.md; earlier pass reviews/readiness-012.md. To check what the packet cites: .discovery/I-002/MANIFEST.md (by search: the 2026-12-08 rows); .agent-pipeline/tasks/T-022.md (decision rows 126 to 132 and the open-questions list); evidence/I001-TASK-012/evidence.md (lines 95 to 104, 272 to 289, 416 to 429); I-001's approved handoff .discovery/I-001/baselines/handoff/v024/artifacts/07-execution-handoff.md ("Task order and timing", TASK-013) and .discovery/I-001/MANIFEST.md (rows 500 to 509 and a search). I also read lines 56 to 85 of .discovery/I-001/drafts/07-execution-handoff.md for the list of pull request 21's paths. That file is a draft. I used it only to locate the same statement in approved v024, which I confirmed by search, and nothing in this review rests on the draft. The execution clone /home/user/nakuru-poultry-platform was read with file reads only: .git/HEAD (refs/heads/main), refs/heads/main and refs/remotes/origin/main (both 3d1aca69e4bb0599939902be429436914f1d70e7), apps/planner/models.py, apps/planner/routers.py, apps/planner/migrations/0002_plan.py, apps/core/jobs.py, and a search of docs/evidence/TASK-009-evidence.md. Not checked: the aggregate hash (no shell; it matches the dispatch), `git ls-remote`, `git diff`, CI logs, the working-tree state, and whether `makemigrations` really prints what the packet quotes. The dispatch summarised the changes to judge. I treated that summary as a list of things to check, not as evidence. It held no drafts or author reasoning.
Verdict: READY WITH ACCEPTED RISKS
Residual-risks: RISK-001, RISK-002, RISK-003, RISK-004, RISK-005, RISK-007, RISK-008, RISK-010, RISK-011, RISK-012, RISK-013, RISK-014, RISK-201, RISK-203, RISK-206, RISK-208

Also named, outside the Residual-risks field because it has no RISK id yet: widened exposure of TASK-010 (no RISK id yet, decision empty, komy as risk-owner and data-owner).

## Residual risks named for the human decision

- The MANIFEST "Risks" entries the packet links to SLICE-002 are unchanged from v014. Each has an "accepted" row by komy. They are listed so that komy, as risk-owner, has the full set in front of him. This verdict accepts none of them.
- Named in prose only, as before: RISK-214 (Q-097, owner komy). The lead still has to tell komy that MANIFEST "Profile-rationale" shows the old fail-closed wording.
- **New and not yet accepted: the widened exposure.** The planner stays public on the internet-reachable hosted copy from the end of TASK-010's sitting until it is switched off after I-001's new 8-day test. The packet leaves the decision empty for komy. My view: komy should not decide on the v015 text alone. The lead should show him F-030 and F-031 first. If komy declines, or wants to decide later, TASK-010 keeps v014's end state and nothing else in the packet changes. TASK-010 cannot start before another refresh in any case (S7), so the decision can also be taken then.

## What v015 changed, checked

- **Drift 6e967f8 to 3d1aca6 is packet-only. I agree.** In the clone, main and origin/main both point to 3d1aca6. apps/core/jobs.py holds `planner_sweep` with I-001's new `log_age` line beside it, so ADR-015's rule that whichever merges second keeps the other's lines holds. The planner router is unchanged in intent. I-001's approved v024 records that pull request 21 changed no existing file under tests/, so tests/test_server_deploy_files.py stays byte-identical as Prohibited-paths says. The compose web command is unchanged, so ADR-006 and TASK-009 AC6 still hold. TASK-010 AC5's new wording reflects I-001's logging and mount change, which is correct. One small gap: the drift table's row for 5f8cca0 does not list docs/evidence/I001-TASK-011-evidence.md, although Prohibited-paths does. No finding.
- **The migration defect is real and stated correctly.** In models.py, Plan sits in its own registry (`PLANNER_MODELS = Apps()`, `Meta.apps`). Migration 0002 creates Plan in Django's migration state. routers.py sends every planner operation whose model is not one of the four platform models to the planner database. So a generated `DeleteModel Plan`, once migrated, would drop the plan table there. The models.py docstring already admits that "makemigrations never sees this model". TASK-011's criteria fit its problem (see F-029 for one gap). Prohibited-paths keeps 0001 to 0004 byte-identical. S3 now protects I-001's tests explicitly. The "Finished tasks" rules name what TASK-011 would have to re-check.
- **Copy facts match the records.** T-022's decision rows 128 and 131 and the TASK-012 evidence (deviations 4 and 5, lines 101 to 103) say the same as the packet: the copy runs ead8dee, the switch is off, and the planner database was created empty at komy's choice. The evidence also states (line 424) that a planner fix or redeploy during I-001's window counts as a rebuild and restarts the 8 days. That agrees with I-001 v024's "Task order and timing".
- **Criteria wording.** TASK-009 is word for word as in v014 except its heading, which now marks it done. TASK-010 AC1 to AC4 are unchanged. AC5 and AC6 changed as intended. The criterion count matches. Accepted uncertainty F-024's bullet, Q-107 and the S1, S2, S4, S6, S8, S9 and S10 conditions are unchanged. S3 and S7 were restated for the new base.
- **Readiness checks.** There are no blocking questions. TASK-011 has 5 criteria and TASK-010 has 6. Both trace to SLICE-002, their requirements and VER items. Repository, branch and base SHA are present. No estimates are given.

## Findings

### F-029 - [medium] TASK-011's suggested method fights its own guard test and decides how every later plan-table change must be written
- Where: 07-execution-handoff.md, TASK-011 Delegated-choices ("for example a migration that changes only Django's migration state and runs no database statement"), AC1 (the new test "is shown to fail on a scratch copy where the plan model gains a made-up field without a migration"). Clone: apps/planner/models.py, routers.py, migrations/0002_plan.py.
- Problem: Django's own `makemigrations` reads only the platform-wide model registry, and Plan is not in it. That leaves three ways to meet AC1, and each has a cost the packet does not limit:
  (a) The suggested route is a state-only migration that removes Plan from Django's state. It makes the check clean, but afterwards no Django check can see Plan at all. A stock-check test would then never fail when Plan gains a field, so the scratch part of AC1 fails. Every later change to the plan table would also have to be written without Django's normal field operations, because Plan would no longer exist in the migration state. Later slices will extend Plan (confirm, final design, delete-now).
  (b) Registering Plan in the platform-wide registry would make the existing tests that list every model or database read the planner database. This is the very reason T-016 gave for the separate registry, and it ends in S3.
  (c) Writing the planner's own check, or replacing the `makemigrations` command through a new planner file, is not excluded by Prohibited-paths. A replacement command would also change how tests/test_content_backoffice.py's `makemigrations content --check` runs, while leaving that test byte-identical.
  The packet hands this choice to the builder. No criterion checks that a later plan-table change can still be written and applied.
- Why it matters: This is not blocking. S9 is named, and AC3 and AC4 protect today's rows and columns. But the delegated example leads into an AC1 failure. The choice the builder makes fixes how all later slices change the plan table, which is close to an architecture decision. A route such as (c) could pass every criterion while quietly changing a platform-wide command.
- Requested change: Remove the state-only example, or qualify it with what it means for later migrations. Add one forward-path criterion: on a scratch copy, a made-up added Plan field with its migration is detected, written, applied on a planner database built by `migrate --database planner`, and the check is then clean. Either rule out replacing a platform-wide management command, or name it as a choice komy takes as architect. If the builder cannot meet the forward path within the limits, that is S9.

### F-030 - [medium] The widened exposure has no fixed end, and I-001's records do not yet carry the stop and restart it depends on
- Where: 07-execution-handoff.md, "Widened exposure", TASK-010 Constraints ("Ordering"), Rollout, "Accepted non-blocking uncertainties" (TASK-010 ordering), the "Repository and base" copy facts. Against: I-001 approved handoff v024 "Task order and timing" and TASK-013; I-001 MANIFEST.md rows up to 2026-12-08T19:27:47Z; I-002 MANIFEST.md row 2026-12-08T20:52:14Z.
- Problem:
  1. The planner is switched off "at the end of I-001's new 8-day test (or earlier at komy's choice)". There is no latest date. I-001 v024 restarts the 8 days after any rebuild, any change to the host step, or any S3 or S4 finding, so the end can keep moving.
  2. The switch-off comes "after TASK-010 has passed and does not keep it open". It is no criterion of any task in either packet. Only "the lead records" it.
  3. I-001's approved v024 still plans TASK-013 from day 0, 2026-12-08, with no record that komy stopped it. It says nothing about a "new scripted run that includes the planner". It also has no plans made by "I-001's scripted run", which TASK-010's Rollout counts as allowed plans. The packet says I-001 "records it on its side", and that has not happened yet.
  4. komy's two relayed answers ("make the planner go live ... now", "Stay on through the 8 days") have no receipt in either MANIFEST. I-002's own rejection row of 20:52:14Z records the opposite ordering ("TASK-010 to run after I-001 TASK-013"). The packet is open about needing komy's confirmation at approval.
- Why it matters: komy is asked to accept an exposure whose length nobody controls and whose ending no checked step guarantees. The cross-initiative claim is also not yet true in I-001's records.
- Requested change:
  - Give the exposure a hard limit that holds whatever happens to I-001: a date, or a number of days after the sitting.
  - Make the switch-off a recorded step with an owner and evidence: the plan count, the creation times, and the not-available page checked by HTTP. It can sit in I-001 TASK-013 or in an I-002 follow-up.
  - Before TASK-010 starts (at its required refresh), have I-001's packet record the stop of the old count, the new day 0, and whether its scripted run makes planner plans.
  - Record receipts for komy's two answers, and point out to him that the ordering reverses the 20:52:14Z rejection row.

### F-031 - [medium] The exposure text leaves out the harm side, the missing rate limits and the logged address
- Where: 07-execution-handoff.md, "Approvals and residual-risk acceptance", "Widened exposure"; "Slice-wide fixed decisions and carried items" ("Not built in this slice": daily limits and the visitor-address rule, DEC-015 and ADR-013); TASK-006 (made-up, unchecked rule tables on test copies).
- Problem: The text states the data side honestly: a stranger could enter real farm details, against CON-004, and nobody checks the plans during the period. It does not tell komy four things:
  - The stranger gets back a plan built from made-up, unchecked rule tables, with unapproved wording. A real farmer could act on it. This is the reason I-002 is a sensitive initiative. The banner and the "approximate" labels reduce this, but the text lists them only against data.
  - This slice has no daily limit and no visitor-address rule. A stranger or a bot can submit without limit, fill the planner database, and hold the 4 call slots, so others get the busy message. That traffic would fall inside I-001's new 8-day test.
  - The visitor's internet address is kept in the host journal for up to 5 days, which is within the notice's 7-day promise.
  - The proposal to record this "under RISK-201" (the log promise) does not fit the risk.
- Why it matters: komy decides as both risk-owner and data-owner. The safety side is the one his earlier answers treat most strictly, and it is missing from the text he is asked to accept.
- Requested change: Before komy decides, add these points to the "Widened exposure" text, or have the lead show them to him: what a stranger receives and could do with it, that nothing limits how many plans one sender makes, and the address in the logs. Propose recording the decision as its own risk entry with `pex.sh risk accept`, not under RISK-201.

### F-032 - [low] TASK-010's end state hangs on an empty field in a frozen packet
- Where: "Widened exposure" ("Decision: [empty, komy's to record at approval]"), TASK-010 Outcome, Risk-class-rationale, Blast-radius, Fixed-decisions and AC6, each saying "subject to" the decision.
- Problem: The approved text will keep saying "[empty]" for good. TASK-010's planner must look in MANIFEST to know which end state AC6 checks. TASK-011 does not depend on it.
- Why it matters: This is small, because TASK-010 needs a packet-only refresh after TASK-011's merge in any case (S7). Until that refresh, two readings of AC6 exist.
- Requested change: At that refresh, replace the conditional wording with the recorded decision and its risk id, then keep only one end state in TASK-010.

## Closure of earlier findings
> One row per finding from every earlier pass. Closure is exactly one of fixed,
> withdrawn, disputed (the note answers the author's reason) or accepted-risk
> (the note cites the RISK-NNN a human accepted with pex.sh risk accept).

| Finding | Pass | Closure | Note |
| --- | --- | --- | --- |
| F-001 | 001 | fixed | SLICE-001 matter, recorded in handoff v006, not carried. |
| F-002 | 001 | fixed | Thread values come only through the environment (TASK-009 AC6, TASK-010 AC5). app.env gets new entries only. |
| F-003 | 001 | fixed | Reader gaps were closed by TASK-004 (merged). The rest stays within RISK-003. |
| F-004 | 001 | fixed | TASK-010 keeps the client-side timing, the hold window and the attempt rule. The 2.0-second limit is never relaxed. |
| F-005 | 001 | fixed | The waiting address does not come back. The exposure is named with komy as owner; its widening is F-030 and F-031. |
| F-006 | 001 | fixed | TASK-009 AC5 (done) compared the 462 original-base test ids. |
| F-007 | 001 | fixed | SLICE-001 matter, not carried. |
| F-008 | 001 | fixed | The put-back discipline stays in TASK-010 AC1 and AC6, and Rollback names the commit to return to. |
| F-009 | 001 | fixed | TASK-004 AC6 keeps confirmation by someone other than the builder, with its re-check in "Finished tasks at the final head". |
| F-010 | 002 | fixed | S10 still routes a threaded-run failure to komy. |
| F-011 | 003 | fixed | SLICE-001 matter, not carried. |
| F-012 | 003 | fixed | SLICE-001 matter, not carried. |
| F-013 | 004 | fixed | S3 still states that no re-run rule applies, with the reason. |
| F-014 | 004 | fixed | RISK-214 is named in prose with komy as acceptance owner, citing Q-097. |
| F-015 | 005 | withdrawn | Moot, as readiness-006 recorded. |
| F-016 | 005 | withdrawn | Superseded by F-017, as readiness-006 recorded. |
| F-017 | 006 | fixed | The header still cites the 2026-12-04T18:36:23Z transition row and the Profile-rationale wording. |
| F-018 | 006 | fixed | Only TASK-011 and then TASK-010 are to be planned and run. |
| F-019 | 007 | fixed | TASK-009 merged with the line-136 insertion checked (AC1). |
| F-020 | 007 | fixed | Q-105 is unchanged. TASK-005 is merged. |
| F-021 | 007 | fixed | The TASK-008 AC5 oracle is unchanged. Its re-run rule for TASK-011's head is stated. |
| F-022 | 008 | withdrawn | Superseded by F-023, as readiness-009 recorded. |
| F-023 | 009 | withdrawn | As readiness-010 recorded. |
| F-024 | 010 | withdrawn | As readiness-011 recorded. |
| F-025 | 010 | fixed | "Finished tasks at the final head" is restated for TASK-011's head, with triggers and owners. |
| F-026 | 011 | fixed | The three inspection criteria are still listed with their files, triggers and owners. |
| F-027 | 012 | fixed | The overflow range now has a recorded source: docs/evidence/TASK-009-evidence.md, line 134, "472 px wide at 421-471 px windows", which matches the packet. Design v006's "421 to 479" is the outlier, and the bound covers both. |
| F-028 | 012 | fixed | TASK-009 passed AC2 at 17c5a6e. The evidence (lines 119 to 134) records the fit at 421 to 479 with values at the .8rem floor: page 421 wide at 421 and 479 wide at 479, "Sign in" inside the window. |

Verdict: READY WITH ACCEPTED RISKS
