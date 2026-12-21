# Review - readiness pass 016

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: readiness
Pass: 016
Reviewer-role: independent-challenger
Fresh-context: yes
Candidate: baselines/handoff/v019
Candidate-hash: sha256:7f1936adf76dcf2a9832bbe589104685c66a17eb9f0b26fbd946844f318269ea
Inputs: .discovery/I-002/baselines/handoff/v019/artifacts/07-execution-handoff.md. I read lines 1 to 276 (header, Packet, the start of "Repository and base") and lines 380 to 691 (end of the 3d1aca6 to 1edc74c drift, the new "Drift assessment 1edc74c to b7fd1c8", "Planner database rights defect", copy facts, "Blocking questions" to "Task order") and lines 938 to 1017 (TASK-011's criteria, TASK-012 and TASK-010) in full. Lines 277 to 379 (earlier drift history) and TASK-004 to TASK-010's headings between lines 692 and 937 were located by heading only. I compared v019 with .discovery/I-002/baselines/handoff/v018/artifacts/07-execution-handoff.md lines 859 to 929 (TASK-012 and TASK-010) side by side: TASK-012's fields and AC1 to AC6 are identical except the done marker in the heading; TASK-010's AC1 to AC6 rows are identical word for word; TASK-010's changed fields are Outcome, Risk-class-rationale, Blast-radius, In-scope, Fixed-decisions, Constraints, Migration, Rollout, Rollback and Documentation. For TASK-004 to TASK-011 I checked only that both versions hold 57 criterion rows and that every task heading sits at the same line offset (+88), not row content. The v018 header and sections before line 859 were located by heading, not re-read. Charter .discovery/_toolkit/roles/independent-challenger.md; CLAUDE.md; earlier pass reviews/readiness-015.md. To check what the packet cites, I used these. .discovery/I-002/MANIFEST.md: lines 18, 37, 59, 103 to 104 (candidate rows), 125 to 130 (approval rows, v018's at line 130), 338 to 343 (export and rejection receipts) and a search for v018, v019, b7fd1c8 and 48337501715 (transition rows 471 to 476). evidence/I002-TASK-010/sitting.md in full. .discovery/I-001/MANIFEST.md: searched for 2026-12-08, 2026-12-09, planner, stop and restart; read lines 505 to 510. .discovery/I-001/baselines/handoff/v024/artifacts/07-execution-handoff.md: searched for planner, switch and day-8; read TASK-013 (lines 244 to 277). The execution clone /home/user/nakuru-poultry-platform was read with file reads only: .git/HEAD (refs/heads/main) and refs/heads/main (b7fd1c8b9ddc13ce05a63b856a4233b3af5439ae); the list of apps/planner/migrations/; 0004 and 0005_planner_database_rights.py, apps/planner/routers.py and docs/evidence/TASK-012-evidence.md in full; tests/test_planner_rights.py located only. Not checked, because I have no shell: the aggregate hash (it matches the dispatch and MANIFEST line 104), `git ls-remote`, `git diff 1edc74c b7fd1c8`, the working-tree state, CI run 48337501715 or any CI log, a live PostgreSQL run, and the hosted copy. That no existing file changed between 1edc74c and b7fd1c8 rests on the packet's drift table, the evidence's section 1 and section 4 file list, and the migrations directory listing, not on a diff I ran. The dispatch summarised the changes. I used that summary only as a list of things to check, not as evidence. It held no drafts or author reasoning.
Verdict: READY WITH ACCEPTED RISKS
Residual-risks: RISK-001, RISK-002, RISK-003, RISK-004, RISK-005, RISK-007, RISK-008, RISK-010, RISK-011, RISK-012, RISK-013, RISK-014, RISK-201, RISK-203, RISK-206, RISK-208

Also named, outside the Residual-risks field because it has no RISK id: the widened exposure of TASK-010, accepted by komy as risk-owner and data-owner with the v015 approval (MANIFEST line 128) and, with the v018 approval (line 130, receipt user-turn:2026-12-09-approve-i002-v018), made open-ended: after a successful TASK-010 the planner stays on with no end date, and the made-up-data-only rule no longer holds for the planner while it is on. RISK-214 is named in prose (Q-097), as before.

## Residual risks named for the human decision

- The MANIFEST "Risks" entries linked to SLICE-002 are the same as in v018 (packet line 618). Each has an "accepted" row by komy. This verdict accepts none of them.
- The widened exposure, now with no end date. The packet quotes komy's v018 decision faithfully (see below). It is a standing exposure with no usage limit, recorded in an approval row but not as a RISK entry; the packet says so (line 634). Whether to record it with `pex.sh risk accept` stays the lead's and komy's step.
- RISK-214 (Q-097, owner komy), in prose. The lead still has to tell komy that MANIFEST "Profile-rationale" shows the old fail-closed wording.

## What v019 changed, checked

- **The drift is packet-only.**
  - The clone's HEAD is refs/heads/main at b7fd1c8b9ddc13ce05a63b856a4233b3af5439ae, which equals Base-sha (line 196).
  - The migrations directory holds 0001 to 0005, and 0005_planner_database_rights.py is the only new one. It has no model and one `RunSQL` with the three statements the packet quotes (lines 410 to 419): the grant on planner_plan by name, and the two `ALTER DEFAULT PRIVILEGES` for tables and sequences. The reverse is the matching revokes. Nothing drops, alters or creates a role. There is no PUBLIC grant, no grant option, no schema grant, nothing for nakuru_retention, and nothing on django_migrations. This is inside TASK-012's ceiling and no broader than nakuru_app's platform rights.
  - PlannerRouter.allow_migrate sends a planner migration with no model name to the planner database only (`db == "planner"`). So update.sh's default-database migrate records 0005 there and runs nothing, as the packet and the evidence (`-- (no-op)`) state. The GRANT cannot run where planner_plan does not exist.
  - The evidence lists only three new files and no existing file modified. Its section 4 shows the same, with the tester repeating the diff on the committed head. Packet lines 405 to 408 agree. I could not run the diff myself (see Inputs).
  - Main CI on b7fd1c8 (run 48337501715): the packet still says "in progress when read; the lead confirms it ended in success before freezing" (lines 395 and 656). MANIFEST line 18 and transition row 476 record "success". I cannot read CI. This is the same situation as readiness-014 F-034; no new finding.
- **komy's v018 decision is quoted faithfully.** Packet line 624 quotes the choice text ("Approve v018 (Recommended). Switch-off: never go off. Confirmed: Yes, keep it on with no end date, knowing ..."), the risk-owner consequence and the data-owner consequence word for word against MANIFEST line 130, with the right timestamp, roles and receipt. The v015 quote (line 622) matches line 128. The v016 bound is summarised, not quoted, and the summary agrees with line 129.
  - The day-8 switch-off is removed everywhere I read it: "The switch-off" (line 634), "Task order" (line 690), and TASK-010's Outcome, Risk-class-rationale, Blast-radius, In-scope, Fixed-decisions, Constraints and Rollout. No v018 sentence about a switch-off at I-001's day-8 check survives in the sections I read.
  - The data-owner exception is carried consistently and narrowly. "Owner's standing rules" (line 674) and S6 (line 649) apply it only after a successful TASK-010, only to the planner on the hosted copy, and only while it is on. Within the sitting, AC6 and S6 apply as written. This matches the row's "after a successful TASK-010".
- **TASK-010 is executable on the copy and its criteria are unchanged.**
  - AC1 to AC6 equal v018's word for word. AC6's "widened exposure accepted" branch has one reading: the switch is left on.
  - The resume point is coherent with the relay record. The copy runs 1edc74c with the switch off since about 10:39 UTC. app.env holds the 21 recorded names plus GUNICORN_CMD_ARGS. The planner database holds planner_plan and django_migrations with 0 rows. Guide step 6 is the deploy, and step 8 is `migrate --database planner` (relay steps 6 and 7 to 9).
  - The expected output is right. The only migration between 1edc74c and b7fd1c8 is 0005, and the paused sitting showed "No migrations to apply" for both databases at 1edc74c. So both the deploy's default migrate and the planner migrate should print "Applying planner.0005_planner_database_rights... OK". The evidence's AC3 upgrade run printed exactly that on each, with no planner migration warning. Any other migration or an error stops the sitting under S9 with the switch off.
  - The grant can be applied on the copy. planner_plan there is owned by nakuru_owner (relay D.4), and the migrate runs as the owner (`NAKURU_PROCESS=owner`). So the GRANT and the owner's own default privileges are valid.
  - The rights check before the switch adds `has_schema_privilege` USAGE for nakuru_web. This answers T-028 review finding 1 (the grants rely on PUBLIC's default USAGE on schema public). The relay record's D.3 shows it true today. See F-039 for the wording of the pass condition.
  - Rollback names 1edc74c or ead8dee and keeps the rights and 0005's record. That is harmless: Django ignores an applied record whose file is absent.
- **TASK-012 is recorded as done with its findings.** The packet records how F-037 (local equivalent defined in T-028 and listed in evidence section 3, owner login never used for an acting step) and F-038 (only the migration route used; the table named; no right on django_migrations) were handled. The evidence agrees. It states plainly that AC3 and AC4 rest on the implementer's run plus static checks, with no independent rerun, and that TASK-010's step 8 is the first hosted run of the path. The five carried review findings are listed with severity. None changes a criterion or a limit.
- **I-001 consistency is stated.** Lines 564 to 566 and 582 state that I-001's old 8-day check (day 0 on 2026-12-08, check on 2026-12-16) was stopped by komy and that I-001 starts a new count after TASK-010. Lines 582, 634 and 690, and TASK-010's Constraints, state that the new count no longer ends the planner. I-001's approved v024 TASK-013 is a read-only inspection that never touches the planner switch, so nothing on I-001's side would switch it off. I-001 has recorded nothing since 2026-12-08T19:27:47Z (F-040).
- **Readiness checks.** There are no blocking questions. TASK-010 has 6 criteria and traces to SLICE-002 and VER-201, VER-202, VER-205 and VER-014. Repository, branch and Base-sha b7fd1c8 are present and equal the clone's HEAD. Prohibited-paths now name 0001 to 0005 as merged and byte-identical. No source file is prescribed and no estimate is given.

## Findings

### F-039 - [low] TASK-010's rights-check pass condition can be read two ways, and the schema line covers only the web login
- Where: 07-execution-handoff.md, TASK-010 In-scope (line 996): "a read-only rights check showing nakuru_web and nakuru_worker hold SELECT, INSERT, UPDATE and DELETE on planner_plan (`has_table_privilege`; at the least nakuru_web's SELECT and INSERT, which were false at the paused sitting, now true) and nakuru_web holds USAGE on schema public". Also Migration (line 1002) and Documentation (line 1006, "rights check (with the schema line)").
- Problem:
  1. The parenthesis "at the least nakuru_web's SELECT and INSERT" can be read as a smaller pass condition, so that two rights would be enough. The main clause asks for all four rights for both logins.
  2. The schema USAGE line names only nakuru_web. The worker's sweep reaches the same table as nakuru_worker and needs the same schema right. Today PUBLIC's default USAGE covers both, which is the very dependency T-028 review finding 1 flagged.
- Why it matters: It is small, because 0005 grants all four rights in one statement, so a partial result is unlikely. But the guide written from this text could check less than the main clause asks. And a planner database whose PUBLIC USAGE had been taken away would pass for the web login and leave the hourly 30-day deletion failing without notice.
- Requested change: At the next refresh, state that the pass condition is all four table rights for both logins, and schema USAGE for both logins. Until then, the lead tells the building planner to read the parenthesis as the minimum to report first, not as the pass condition. Neither changes a criterion.

### F-040 - [low] I-001 has still recorded neither the stop of its old count nor the planner's open-ended exposure on the copy it inspects
- Where: .discovery/I-001/MANIFEST.md (last row 2026-12-08T19:27:47Z, v024 approved; no row on 2026-12-09). I-001 handoff v024 TASK-013 (Constraints "CON-004 and S6"; Risk-class-rationale "read-only inspection of a test copy with made-up data"; AC3 "the window is void and restarts from a new scripted run"). Against: I-002 v019 lines 566, 582, 627 and 674, and MANIFEST line 130's data-owner consequence.
- Problem:
  1. This is readiness-015 F-036's third part, still open. I-001 has not recorded that its 2026-12-08 window is stopped (it is already void by its own AC3, since the copy was redeployed to 1edc74c). It has not recorded the new day 0.
  2. komy's v018 data-owner exception is recorded only in I-002. I-001's restarted window will run on the same copy while the planner is on with no end date. Under its own CON-004 and S6, any non-made-up planner data found there would stop I-001's task.
- Why it matters: It does not block TASK-010. I-002's packet states its side correctly and leaves the count to I-001 (TASK-010 Out-of-scope). But the two initiatives' approved packets now disagree about what may be on the copy. I-001's next packet would otherwise have to settle that itself.
- Requested change: When I-001 records the stop and its new day 0 (no later than the end of TASK-010's resumed sitting, as F-036 asked), its refreshed packet cites komy's v018 data-owner decision. It should scope its S6 so that planner plans made by visitors after TASK-010 are not an I-001 stop.

## Closure of earlier findings
> One row per finding from every earlier pass. Closure is exactly one of fixed,
> withdrawn, disputed (the note answers the author's reason) or accepted-risk
> (the note cites the RISK-NNN a human accepted with pex.sh risk accept).

| Finding | Pass | Closure | Note |
| --- | --- | --- | --- |
| F-001 | 001 | fixed | SLICE-001 matter, recorded in handoff v006, not carried. |
| F-002 | 001 | fixed | Thread values come only through the environment (TASK-010 AC5; GUNICORN_CMD_ARGS kept as a named new app.env entry; the compose web command is unchanged). |
| F-003 | 001 | fixed | Reader gaps were closed by TASK-004 (merged). The rest stays within RISK-003. |
| F-004 | 001 | fixed | TASK-010 keeps the client-side timing, the hold window and the attempt rule. The 2.0-second limit is never relaxed. |
| F-005 | 001 | fixed | The waiting address does not come back. The exposure is named and accepted by komy (MANIFEST lines 128 to 130). |
| F-006 | 001 | fixed | TASK-009 AC5 (done) compared the 462 original-base test ids. |
| F-007 | 001 | fixed | SLICE-001 matter, not carried. |
| F-008 | 001 | fixed | The put-back discipline stays in TASK-010 AC1 and AC6. Rollback names 1edc74c or ead8dee. |
| F-009 | 001 | fixed | TASK-004 AC6 keeps confirmation by someone other than the builder, re-checked under "Finished tasks at the final head". |
| F-010 | 002 | fixed | S10 still routes a threaded-run failure to komy. |
| F-011 | 003 | fixed | SLICE-001 matter, not carried. |
| F-012 | 003 | fixed | SLICE-001 matter, not carried. |
| F-013 | 004 | fixed | S3 still states that no re-run rule applies, with the reason. |
| F-014 | 004 | fixed | RISK-214 is named in prose with komy as acceptance owner, citing Q-097. |
| F-015 | 005 | withdrawn | Moot, as readiness-006 recorded. |
| F-016 | 005 | withdrawn | Superseded by F-017, as readiness-006 recorded. |
| F-017 | 006 | fixed | The header still cites the 2026-12-04T18:36:23Z transition row and the Profile-rationale wording. |
| F-018 | 006 | fixed | Only TASK-010 is to be planned and run, resuming from its deploy step. |
| F-019 | 007 | fixed | TASK-009 merged with the line-136 insertion checked (AC1). |
| F-020 | 007 | fixed | Q-105 is unchanged. TASK-005 is merged. |
| F-021 | 007 | fixed | The TASK-008 AC5 oracle is unchanged. Its re-run trigger stands for TASK-010's head. |
| F-022 | 008 | withdrawn | Superseded by F-023, as readiness-009 recorded. |
| F-023 | 009 | withdrawn | As readiness-010 recorded. |
| F-024 | 010 | withdrawn | As readiness-011 recorded. |
| F-025 | 010 | fixed | "Finished tasks at the final head" binds TASK-010's tester against b7fd1c8, with TASK-011's and TASK-012's criteria added. TASK-012 showed it in its evidence section 4. |
| F-026 | 011 | fixed | The three inspection criteria are still listed, with their triggers. |
| F-027 | 012 | fixed | As readiness-013 recorded; unchanged. |
| F-028 | 012 | fixed | As readiness-013 recorded; unchanged. |
| F-029 | 013 | fixed | As readiness-014 recorded. TASK-012's Fixed-decisions kept decision (a) as merged. |
| F-030 | 013 | fixed | As readiness-014 recorded. The checked switch-off step is now removed by komy's v018 decision (line 634). |
| F-031 | 013 | fixed | "What komy accepted, in full" is restated with the v018 end (no end date) and the data-owner exception (line 627). |
| F-032 | 013 | fixed | TASK-010 still names one end state (switch left on), and AC6 has one reading. |
| F-033 | 014 | fixed | As readiness-015 recorded. Its I-001 part is carried in F-040. |
| F-034 | 014 | fixed | As readiness-015 recorded. The same pattern recurs for run 48337501715: the packet says "in progress", MANIFEST rows 18 and 476 record success. |
| F-035 | 014 | fixed | As readiness-015 recorded; unchanged. |
| F-036 | 015 | fixed | komy's v018 approval (MANIFEST line 130) replaced both earlier ends with no end date. The packet quotes it word for word in "Widened exposure", "The switch-off" and TASK-010, and no restart sentence remains. No go-live date is needed to count from. The I-001 records it also asked for are carried in F-040. |
| F-037 | 015 | fixed | TASK-012 is done. T-028's Constraints defined the local equivalent, and evidence section 3 records it with every deviation from the compose file. The owner login was not used for any acting step. The packet states that AC3 and AC4 had no independent tester rerun and that TASK-010's step 8 is the first hosted run. |
| F-038 | 015 | fixed | Only the planner migration route was used (0005 by `migrate --database planner`). The table is named in the grant. django_migrations gets no right for nakuru_app, by deliberate statement, shown in the evidence's AC5 listing (packet line 580). |

Verdict: READY WITH ACCEPTED RISKS
