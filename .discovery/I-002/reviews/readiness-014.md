# Review - readiness pass 014

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: readiness
Pass: 014
Reviewer-role: independent-challenger
Fresh-context: yes
Candidate: baselines/handoff/v016
Candidate-hash: sha256:8e5e19950e2bae1f86287feac1ff695a0b69188862f6678f94a98bbf4b449718
Inputs: .discovery/I-002/baselines/handoff/v016/artifacts/07-execution-handoff.md. I read lines 1 to 529 (header to the start of TASK-004) and lines 723 to 793 (TASK-011 and TASK-010) in full. TASK-004 to TASK-009 (lines 503 to 722) were not re-read beyond TASK-004's heading. I compared it with .discovery/I-002/baselines/handoff/v015/artifacts/07-execution-handoff.md lines 296 to 414 (copy facts, "Blocking questions" to "Task order") and lines 635 to 705 (TASK-011 and TASK-010), side by side. I did not re-read v015's header or its "Repository and base" before line 296; for those I used v016's own history paragraph. Charter .discovery/_toolkit/roles/independent-challenger.md; CLAUDE.md; earlier pass reviews/readiness-013.md. To check what the packet cites, I used these. .discovery/I-002/MANIFEST.md: the handoff/v015 approval row (line 125), the export and rejection receipts (lines 332 to 334) and the transition rows 451 to 457. .agent-pipeline/tasks/T-026.md: lines 1 to 135, covering status, constraints, scope and the decisions log; the review sections were searched only. .discovery/I-001/MANIFEST.md: searched for every 2026-12-08 and 2026-12-09 row. The execution clone /home/user/nakuru-poultry-platform was read with file reads only: .git/HEAD (refs/heads/main), refs/heads/main and refs/remotes/origin/main (both 1edc74c2abb34be9d22b55c2ecaf6cc3997e04ff), refs/heads/t-026-i002-task011 (4907d5ef5e51df0447bf1826c72b3cf77b0606ac), apps/planner/apps.py, a search of apps/planner/models.py, the list of apps/planner/migrations/ (0001 to 0004 only), deploy/server/update.sh, a search of deploy/server/compose.yaml, docs/evidence/TASK-011-evidence.md in full, and whether tests/test_planner_migration_check.py exists. Not checked, because I have no shell: the aggregate hash (it matches the dispatch and MANIFEST line 101), `git ls-remote`, `git diff 3d1aca6 1edc74c`, whether the merge's tree equals 4907d5e, CI logs (run 48205860311 included), the working-tree state, and the hosted copy itself. For the git diff I relied on the evidence file's section 8 and the packet's own table. I-001 v024's restart rule is taken from readiness-013 and was not read again. The dispatch summarised the changes. I used that summary only as a list of things to check, not as evidence. It held no drafts or author reasoning.
Verdict: READY WITH ACCEPTED RISKS
Residual-risks: RISK-001, RISK-002, RISK-003, RISK-004, RISK-005, RISK-007, RISK-008, RISK-010, RISK-011, RISK-012, RISK-013, RISK-014, RISK-201, RISK-203, RISK-206, RISK-208

Also named, outside the Residual-risks field because it has no RISK id: the widened exposure of TASK-010. komy accepted it as risk-owner and data-owner in the MANIFEST "Approvals" row for handoff/v015 (2026-12-08T21:07:13Z, receipt user-turn:2026-12-08-approve-i002-v015). RISK-214 is named in prose (Q-097), as before.

## Residual risks named for the human decision

- The MANIFEST "Risks" entries linked to SLICE-002 are the same as in v015. Each has an "accepted" row by komy. This verdict accepts none of them.
- The widened exposure is now accepted by komy, in the words the packet quotes (see below). It has no RISK id. If the lead and komy want it in the "Risks" table, that is a `pex.sh risk accept` step. Its end depends on a reading that komy has not confirmed (F-033).
- RISK-214 (Q-097, owner komy), in prose. The lead still has to tell komy that MANIFEST "Profile-rationale" shows the old fail-closed wording.

## What v016 changed, checked

- **The drift 3d1aca6 to 1edc74c is packet-only. I agree.** In the clone, local main and origin/main both point to 1edc74c, and HEAD is refs/heads/main. The branch t-026-i002-task011 is at 4907d5e, the merge's second parent the packet names. The evidence's `git diff --name-status 3d1aca6` lists 4 paths: apps/planner/apps.py and apps/planner/models.py modified; docs/evidence/TASK-011-evidence.md and tests/test_planner_migration_check.py added. All four are I-002's own files or new files. This matches the packet's table. apps/planner/migrations/ still holds only 0001 to 0004. models.py shows `Arrangement.id ... editable=False` (line 84), and Plan is still in `PLANNER_MODELS` (lines 38 and 72). update.sh and the compose web and worker commands are as v015 described. No approved outcome, constraint or interface is touched. I could not run the diff myself (see Inputs).
- **Main CI on 1edc74c.** The frozen packet says run 48205860311 was "in progress when read; the lead confirms it ended in success before freezing". The success is recorded only in the MANIFEST transition note of 01:39:12Z. The same tree passed CI on 4907d5e (980 passed, 5 skipped). See F-034.
- **TASK-011's record matches T-026.** komy's decision (a) is in T-026 decision row 115: the hook, `editable=False`, no new migration, and options (b) to (d) rejected. The forward-path proof is in evidence section 6. komy's re-inspection for TASK-008 AC4 ("Content, no concerns") is in row 126. The upgrade figures are right: 6 plans, identical md5, 1 warning line at the base and 0 at the head, "No migrations to apply". The 981 and 980 counts are explained. TASK-011's AC1 to AC5 are word for word as in v015. Its Delegated-choices still offers the state-only example, but the task is done and that route was excluded by T-026's Constraints. This is a record only. One point about how the hook is described is in F-035.
- **TASK-010's criteria are unchanged and now have one reading.** AC1 to AC6 are byte-for-byte the v015 rows. The Outcome now says the "widened exposure accepted" branch of AC6 applies. Risk-class-rationale, Blast-radius, In-scope, Fixed-decisions, Rollout and Rollback name a single end state: the switch left on. That closes the two readings of F-032. Of S1 to S10, only S3 and S7 changed, restated for 1edc74c. The other conditions are unchanged.
- **The decision is quoted faithfully.** The packet quotes komy's words exactly as MANIFEST line 125 records them: "Widened exposure: Accept, until the new day-8 check (Recommended), knowing a visitor gets a plan from unchecked made-up rules, there is no usage limit, and visitor addresses stay in the server log up to 5 days". The packet's "recorded consequences" follow the risk-owner and data-owner clauses of that row almost word for word. The "What komy accepted, in full" list states the four F-031 facts. One sentence goes further than the record: the end moving with a restarted count (F-033).
- **TASK-010 can be carried out on the copy as written.**
  - update.sh pulls, runs `apply-host.sh settings`, builds, runs `migrate --noinput` on the default database, starts web, worker and caddy, then runs `apply-host.sh cleanup`. `SKIP_HOST=1` skips both host steps. This is as In-scope states.
  - `command_name` in apps.py treats `migrate` as the command in that call, so the hook is on during the deploy's `migrate`. That is consistent with the expected absence of the warning.
  - The web process (`gunicorn config.wsgi ...`) and the worker (`python manage.py worker`) do not turn the hook on.
  - The copy's planner database already holds 0001 to 0004, and no migration was added in any app between ead8dee and 1edc74c. So "No migrations to apply" on `migrate --database planner` is the right expectation. The Migration field routes any warning to S9 before the switch goes on.
  - The listing-before-switch note, the AC6 starting count of zero and the Rollback to ead8dee all still hold.
  - The copy facts on 2026-12-09 ("still ead8dee, switch off, planner database empty") are relayed by the lead with no record. TASK-010 records the before commit itself, so this is not a gap.
- **Readiness checks.** There are no blocking questions. TASK-010 has 6 criteria and traces to SLICE-002, its requirements and VER-201, VER-202, VER-205 and VER-014. Repository, branch, Base-sha and the clean-tree policy are present. No estimates are given and no source files are prescribed for TASK-010.

## Findings

### F-033 - [medium] The exposure's end has been read more widely than komy's words, and the switch-off sits in an I-001 update that does not exist yet
- Where: 07-execution-handoff.md, "The switch-off (readiness-013 F-030)" ("if I-001's count restarts ... the switch stays on until the restarted count's day-8 check"), TASK-010 Rollout and Constraints ("Ordering"), the copy-facts paragraph ("I-001 ... records it on its side"). Against: I-002 MANIFEST line 125 and transition row 453; I-001 MANIFEST, whose last row is 2026-12-08T19:27:47Z (v024 approved, Base-sha 3d1aca6).
- Problem:
  1. komy accepted "until the new day-8 check". The packet adds that the end moves to the day-8 check of any restarted count. That is the longer of two possible readings, and nothing in the record shows komy chose it. Under I-001's restart rules (a rebuild, a host-step change, an S3 or S4 finding), that reading has no limit.
  2. The switch-off step and its evidence are now assigned to "I-001's own packet update after TASK-010". Row 453 confirms komy agreed to the "coming I-001 update". But I-001's records still show TASK-013 counting from day 0 on 2026-12-08, with no stop and no new day 0. They do not say whether I-001's scripted run makes planner plans, although the switch-off's deletion rule depends on that. I-001's own Base-sha (3d1aca6) is also behind main now. Between the end of TASK-010's sitting and that update, no approved packet holds the switch-off.
- Why it matters: This does not block TASK-010. Its sitting and AC6 do not depend on it. But a risk-owner decision is being applied in the less safe reading, and the step that ends the exposure exists only as a promise in another initiative.
- Requested change:
  - Ask komy which reading he meant: the first new day-8 check, or any restarted one. Record his answer. Until then, use the narrower reading: a restart means komy is asked again.
  - Before TASK-010's sitting ends, or at the latest when it ends, record on I-001's side the stop of the old count and when the new day 0 starts. Also record whether its scripted run makes planner plans, so that the switch-off's deletion rule can be applied.

### F-034 - [low] The frozen packet records main's CI on Base-sha only as "in progress"
- Where: "Drift assessment 3d1aca6 to 1edc74c" (CI table row for run 48205860311), "Existing tests (CON-001)".
- Problem: The approved text will say the run was in progress, and that the lead "confirms" success. The success is recorded only in a MANIFEST transition note, not with a result line such as "N passed".
- Why it matters: It is small. The identical tree passed on 4907d5e, and `git diff 4907d5e 1edc74c` is reported empty. But TASK-010's S3 baseline is "every test present at 1edc74c passes", and the packet's own evidence for that is the branch run.
- Requested change: TASK-010's planner reads run 48205860311's result read-only, records it in the task evidence, and stops under S3 if it is not a success. At the next refresh, the packet states the result.

### F-035 - [low] The description of decision (a) leaves out that it replaces a Django method for whole migration processes
- Where: "Accepted non-blocking uncertainties", first bullet; "Drift assessment 3d1aca6 to 1edc74c" ("no platform-wide management command is replaced"). Clone: apps/planner/apps.py lines 32 to 67 and 98 to 101.
- Problem: The hook replaces Django's `ProjectState.from_apps` for the whole process in every `makemigrations` and `migrate` run, for every app. That includes the hosted copy's deploy in TASK-010, and a production deploy later. It is not a command override, so the packet's sentence is literally true. But the implementer's S9 note (T-026 row 114) listed "patching Django's ProjectState.from_apps" among the routes that were forbidden or a platform-wide override. komy's recorded decision describes the hook only as adding Plan "only while migration commands run". komy's re-inspection covered models.py, not apps.py.
- Why it matters: It does not affect TASK-010's criteria. The deploy is expected to work, and the evidence shows clean `migrate` runs. But the platform's migrations now depend on a private Django method (Django is pinned at 5.2). komy decided as architect without that being stated in his record.
- Requested change: At the next refresh, describe the hook as what it is. The lead tells komy, as architect, that decision (a) replaces a Django method during migration commands, and records his acknowledgement or a follow-up. No change to TASK-010.

## Closure of earlier findings
> One row per finding from every earlier pass. Closure is exactly one of fixed,
> withdrawn, disputed (the note answers the author's reason) or accepted-risk
> (the note cites the RISK-NNN a human accepted with pex.sh risk accept).

| Finding | Pass | Closure | Note |
| --- | --- | --- | --- |
| F-001 | 001 | fixed | SLICE-001 matter, recorded in handoff v006, not carried. |
| F-002 | 001 | fixed | Thread values come only through the environment (TASK-010 AC5, compose web command unchanged). app.env gets new entries only. |
| F-003 | 001 | fixed | Reader gaps were closed by TASK-004 (merged). The rest stays within RISK-003. |
| F-004 | 001 | fixed | TASK-010 keeps the client-side timing, the hold window and the attempt rule. The 2.0-second limit is never relaxed. |
| F-005 | 001 | fixed | The waiting address does not come back. The exposure is named, and its widening was accepted by komy (MANIFEST line 125). |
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
| F-018 | 006 | fixed | Only TASK-010 is to be planned and run. |
| F-019 | 007 | fixed | TASK-009 merged with the line-136 insertion checked (AC1). |
| F-020 | 007 | fixed | Q-105 is unchanged. TASK-005 is merged. |
| F-021 | 007 | fixed | The TASK-008 AC5 oracle is unchanged. TASK-011's head did not trigger its re-run (evidence section 8). |
| F-022 | 008 | withdrawn | Superseded by F-023, as readiness-009 recorded. |
| F-023 | 009 | withdrawn | As readiness-010 recorded. |
| F-024 | 010 | withdrawn | As readiness-011 recorded. |
| F-025 | 010 | fixed | "Finished tasks at the final head" was shown at TASK-011's head (evidence section 8) and is restated for TASK-010 against 1edc74c. |
| F-026 | 011 | fixed | The three inspection criteria are still listed. TASK-008 AC4's re-inspection by komy is recorded (T-026 row 126). |
| F-027 | 012 | fixed | As readiness-013 recorded; unchanged. |
| F-028 | 012 | fixed | As readiness-013 recorded; unchanged. |
| F-029 | 013 | fixed | komy as architect chose route (a) (T-026 row 115). The state-only route and the command override were excluded in T-026's Constraints. The forward path was shown (evidence section 6). The description of the hook is F-035. |
| F-030 | 013 | fixed | The end was set by komy ("until the new day-8 check"). The switch-off is defined with an owner and evidence (plan count, creation times, HTTP check). The receipts are recorded (MANIFEST lines 125 and 453), and the ordering reversal is stated. The restart reading and I-001's missing records are carried as F-033. |
| F-031 | 013 | fixed | The harm, usage-limit and address facts are in the packet and in komy's recorded wording. Row 453 records that komy saw them before deciding. The packet answers the RISK-id proposal: the approval row carries the acceptance, and a `pex.sh risk accept` entry stays optional. |
| F-032 | 013 | fixed | The decision is filled in. TASK-010's Outcome fixes AC6 to the "accepted" branch, and the other text fields name one end state. |

Verdict: READY WITH ACCEPTED RISKS
