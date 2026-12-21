# Review - readiness pass 022

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: readiness
Pass: 022
Reviewer-role: independent-challenger
Fresh-context: yes
Candidate: baselines/handoff/v025
Candidate-hash: sha256:a32a8b254935963ff9b8ff08013f7742a697fff624f5e7b3f1cc6246ed4cec4c
Inputs: .discovery/I-002/baselines/handoff/v025/artifacts/07-execution-handoff.md. Read in full: lines 1 to 1076 (header with the v025 refresh note at 307 to 332, Progress, Packet, Prohibited-paths, Build-test-constraints, Repository and base with every drift assessment including the new "246c188 to 8c5f960" at 635 to 655, both defect subsections, Blocking questions, Accepted non-blocking uncertainties, Approvals with the new PANIC paragraph at 984, Change control S1 to S10, Existing tests, Finished tasks at the final head, Owner's standing rules, Slice-wide decisions, Task order, TASK-004) and 1368 to 1439 (all of TASK-014 and TASK-010). Compared with .discovery/I-002/baselines/handoff/v024/artifacts/07-execution-handoff.md lines 1299 to 1370 (TASK-014 and TASK-010) by reading both side by side, field by field; no shell, no `diff`. Searched v025 for `last line`, `could be deleted`, `within RISK-201`, `already accepted`, `would be seen`, `refreshed Base-sha` and `the new Base-sha`. Charter .discovery/_toolkit/roles/independent-challenger.md; CLAUDE.md; earlier pass reviews/readiness-021.md in full. To check what the packet cites: .discovery/I-002/MANIFEST.md rows 18, 109 and 110 (row 110 holds this hash as the v025 candidate), 140 (the handoff/v024 approval: "Approve (Recommended), and for the PANIC-with-statement risk on the corrected basis: Yes, accept (Recommended)", receipt user-turn:2026-12-10-approve-i002-v024, with the risk-owner consequence the packet quotes), 359 to 361, 509 and 514 to 518; evidence/I002-TASK-010/sitting.md in full (50 lines; lines 46 to 49 are the 2026-12-10 entries). Building record .agent-pipeline/tasks/T-030.md (header, decisions log, review verdicts, the empty "Test results" template, open question at lines 168 and 169) and .agent-pipeline/logs/T-030/tester-1.out and tester-1-run.md (searched). The build clone /home/user/nakuru-poultry-platform (read-only), file reads only: .git/HEAD (refs/heads/main), .git/refs/heads/main (8c5f96020960c0ad9e9f309ce403512e22b3e5a1), deploy/server/compose.yaml (db comment block and `command` line), docs/evidence/TASK-014-evidence.md lines 236 to 295 and a search of the rest. Not checked, because I have no shell: the aggregate hash, `git diff`, `git ls-remote`, CI runs (48470134153 included) and any Docker or PostgreSQL run. The dispatch included the lead's statement that main CI run 48470134153 on 8c5f960 completed with success. I did not use it as a source; the packet itself says "in progress when read; the lead confirms it ended in success before freezing", and MANIFEST row 518 says "success". I could not verify either.
Verdict: READY WITH ACCEPTED RISKS
Residual-risks: RISK-001, RISK-002, RISK-003, RISK-004, RISK-005, RISK-007, RISK-008, RISK-010, RISK-011, RISK-012, RISK-013, RISK-014, RISK-201, RISK-203, RISK-206, RISK-208

Also named here, outside the Residual-risks field because none has a RISK id that a human accepted for it with pex. These are not accepted by this review:
- The widened exposure with no end date (komy's v018 approval), unchanged.
- Until the second resume's deploy puts TASK-013 and TASK-014 on the copy, the planner is public there and the copy runs PostgreSQL's default error logging. Any failing planner database statement writes a visitor's answers into the db container log. Unchanged ("Named exposure", line 968).
- **The PANIC-with-statement residual.** It is now recorded honestly. komy accepted it on the corrected basis at the v024 approval: MANIFEST row 140, receipt user-turn:2026-12-10-approve-i002-v024, relay record line 48. The packet says that acceptance, not RISK-201's 2026-12-01 pex acceptance, is what covers it. It still has no RISK id, so it cannot go in the Residual-risks field.
- RISK-214 (Q-097), in prose, as before.

READY WITH ACCEPTED RISKS. v025 is a sound packet-only drift refresh. Main and the clone's HEAD are at 8c5f960. The only merge since 246c188 is this packet's own TASK-014. As the packet reports it, that merge changes only what TASK-014's allowance permitted. The merged compose line holds exactly the three settings. TASK-010's criteria AC1 to AC7 are word for word as in v024. Its second resume names 8c5f960 consistently: deploy, commit after, rollback to b7fd1c8, and no migration expected. All three readiness-021 findings are fixed. A planner can fill Goal, criteria, constraints, permissions and scope for TASK-010 without inventing a business or architecture decision. Two low findings remain, both about the record of the finished TASK-014. Neither blocks planning TASK-010. This review approves nothing and accepts no risk.

## What v025 changed, checked

- **Drift, 246c188 to 8c5f960.**
  - The clone's HEAD is refs/heads/main, and main is 8c5f96020960c0ad9e9f309ce403512e22b3e5a1, the packet's Base-sha.
  - The drift table (lines 638 to 653) names one first-parent merge, pull request 27. Its second parent is 427ba71, the merge diff against it is empty, and it changes three paths: compose.yaml, the compose test and the new evidence file.
  - I read deploy/server/compose.yaml at HEAD. Line 31 is `command: ["postgres", "-c", "log_min_error_statement=panic", "-c", "log_error_verbosity=terse", "-c", "log_min_messages=log"]`. The comment block above it is reworded and names the three settings. The web command (line 54) is unchanged.
  - I could not check `git diff`, so "no other file changed" rests on the packet and on the tester's record ("diff/status exactly the 3 allowed paths", tester-1.out).
  - The verdict "packet-only" holds: nothing touches an approved outcome, constraint or interface, and there is no migration, role or right.
  - The packet still says CI on 8c5f960 was "in progress when read; the lead confirms it ended in success before freezing" (lines 643 and 1006). This follows the b7fd1c8 precedent, and MANIFEST row 518 records success. Not a finding, but the frozen text and the lead's claim are the only evidence.
- **Restated fields for 8c5f960.** These are consistent:
  - Clean-tree-policy: pull requests 15 to 27.
  - Prohibited-paths: TASK-010 keeps compose.yaml and tests/test_planner_db_error_log.py as merged, and TASK-014's allowance is kept as its record.
  - S3 and S5 (exception marked "both done"), and S7: pull requests 15 to 27 are inside Base-sha.
  - "Existing tests": 990 passed and 5 skipped on 427ba71, with the same test ids.
  - "Finished tasks at the final head", which now covers TASK-004 to TASK-014.
  - Task order and Progress.
- **TASK-010 against 8c5f960.** I compared the fields side by side with v024. AC1 to AC7 are identical. What changed, and only this:
  - In-scope: the second resume names 8c5f960. The F-068 wording is in figure (ii).
  - Fixed-decisions: relay record line 46 instead of "last line".
  - Constraints: the TASK-014 precondition is now true at 8c5f960, and the commit after the deploy is "8c5f960 expected".
  - Rollout: "main at Base-sha 8c5f960".
  The second resume is consistent with the merge:
  - update.sh at 8c5f960 recreates the db service with all three settings. The copy runs b7fd1c8, whose compose file had no db command, so the definition differs.
  - `migrate` is expected to print "No migrations to apply". 0001 to 0005 are unchanged since b7fd1c8.
  - AC7 reads the values recorded in both evidence files.
  - The new window starts at AC7's pass.
  - The rollback goes to b7fd1c8, which restores default error logging, as stated.
- **TASK-014 marked done.** Title, Progress and "Finished tasks" record pull request 27 and 8c5f960. Its criteria are not to be re-run. See F-069 and F-070 for the record.
- **Relay record citations (F-067).** Every citation in v025 is checked against sitting.md:
  - Line 43: "Fix it, planner stays on". Cited at 968 and in TASK-010.
  - Line 44: route and "Keep the rule". Cited at 777 and in TASK-010.
  - Line 46: "Not acceptable" and "Merge, then close gap". Cited in the header at 260, in TASK-014 and in TASK-010.
  - Line 47: "Gentler: keep notes" and "Accept it". Cited at 288, 822, 839 and in TASK-014.
  - Line 48: the corrected basis and "Yes, accept". Cited at 328, 845, 928, 984 and in TASK-014.
  - Line 49: the TASK-014 merge, "Yes, merge". Cited at 316 and 641.
  No "last line" pointer remains. One small leftover is noted in the F-067 row of the closure table.
- **The PANIC acceptance (F-066).** "Database error log defect" (lines 834 to 858) now says these things:
  - komy first accepted on a basis that was not true.
  - The lead corrected it, and komy accepted again at the v024 approval with "Yes, accept (Recommended)".
  - The packet cites relay line 48 and MANIFEST row 140 with its receipt, and quotes the risk-owner consequence as the row holds it.
  - The path is filed under RISK-201's statement, but "the acceptance of this residual is that v024 approval, not the 2026-12-01 acceptance of RISK-201".
  - The remedy "could be deleted" is replaced by "ages out; nobody deletes it within TASK-010".
  "Approvals and residual-risk acceptance" now has its own paragraph (line 984) with the owner and the receipt. The header (lines 294 to 299), "Accepted non-blocking uncertainties" (line 928) and TASK-014's Outcome, Fixed-decisions, Documentation and AC3 say the same. The only remaining "could be deleted" (line 840) is in the sentence saying that basis was not true.
- **Gap-count figure (ii) (F-068).** It now says a planner not-null or check failure's DETAIL line holds the row's values and falls in (ii), and that the failure's STATEMENT line is counted in (i). The "never carry" wording is gone.

## Findings

### F-069 - [low] The header says TASK-014's criteria are word for word as in v024, but its AC3 was reworded after the merge, and the merged evidence does not match the new wording
- Where:
  - v025 header lines 330 to 332: "TASK-004 to TASK-014's criteria ... are word for word as in v024".
  - TASK-014 AC3 (line 1399): "recorded as the residual komy accepted at the v024 approval on the corrected basis ('Yes, accept (Recommended)', relay record line 48 ...)".
  - Against: v024 TASK-014 AC3 (v024 line 1330): "recorded as the residual komy already accepted within RISK-201 ('Accept it (Recommended)', 2026-12-10)".
  - Against: docs/evidence/TASK-014-evidence.md lines 250 to 259 at 8c5f960, which record the residual as accepted "in a direct user turn on 2026-12-10 ('Accept it (Recommended)')", and then "Gap flagged, not fixed: the packet still files this residual 'within RISK-201'".
  - Against: T-030 open question, lines 168 and 169, resolved by the lead with reference to the v024 approval.
- Problem:
  - TASK-014 was built and tested against v024's AC3 (T-030 decisions log line 121: "criteria copied one for one from the approved handoff v024"). v025 rewrites that criterion for a task that is done and will not be re-run, and the header still claims the criterion is unchanged.
  - The merged evidence satisfies the substance F-066 asked for. It records the true basis, says the residual is not the 2026-12-01 pex acceptance, and says no line was deleted. But it cites the first turn ("Accept it", relay line 47), not the v024 approval's "Yes, accept" (line 48). So the done task's evidence does not literally meet its criterion as v025 now states it.
  - Also, TASK-014's Outcome now gives the same parenthetical citation twice ("corrected acceptance at the v024 approval, 'Yes, accept (Recommended)', relay record line 48").
- Why it matters: "Finished tasks at the final head" and S3 rely on done tasks' criteria holding as recorded. A later reader comparing TASK-014's merged evidence with v025's AC3 finds a mismatch, and the header tells them there is none. The underlying acceptance record is correct elsewhere in the packet, so this is about trace, not safety.
- Requested change, in the next packet version:
  - Either keep TASK-014 AC3 as v024 had it, as the criterion the task was built against, and leave the correction in the record sections (which already carry it);
  - or keep the new wording and say plainly that AC3 was reworded after the merge for readiness-021 F-066. If so, also say that the merged evidence (section 6) records the residual on the true basis citing the relay line 47 turn, and that the acceptance record is the v024 approval (T-030 open-question resolution).
  - Either way, correct the header's "word for word" claim, and remove the duplicate parenthetical in TASK-014's Outcome.

### F-070 - [low] The packet does not say which TASK-014 criteria the tester re-ran and which rest only on the builder's evidence
- Where: drift assessment "246c188 to 8c5f960" (lines 635 to 655); "Finished tasks at the final head" (line 1009); "Accepted non-blocking uncertainties" line 928, which gives TASK-013's reviewer and tester results but none for TASK-014. Against: T-030 header line 20 and .agent-pipeline/logs/T-030/tester-1-run.md lines 83 to 100:
  - The tester gave PASS "on build-verifiable scope".
  - AC1's fresh and upgrade deploy paths and AC4's live web and worker run were "not re-run" and rest on the builder's evidence.
  - AC3 is "partial": the class table and the PANIC residual are evidence-only.
  - T-030's own "Test results" section is still the empty template.
- Problem: For TASK-012, the packet recorded the same kind of limit ("AC3 and AC4 ... shown by the implementer's recorded evidence and the reviewer's and tester's static checks, not by an independent tester rerun; TASK-010's step 8 output ... the first run of that path on the hosted copy"). For TASK-014 it says only "the full suite passed". The gap is covered in practice:
  - TASK-010 AC7 reads all three settings on the copy for both logins and both databases, which is the first independent proof of AC1's effect.
  - TASK-010's new-window rule makes any db ERROR, WARNING, STATEMENT or DETAIL line S9, which covers AC4's outcome on the copy.
  So nothing here changes what TASK-010's planner must do.
- Why it matters: komy approves the packet as data-owner on the claim that error lines are now stopped. He should know that, outside CI's pin test, this rests on one builder's local runs plus the tester's partial repeat, until TASK-010 AC7 runs.
- Requested change: Add one sentence, as for TASK-012, naming the TASK-014 criteria the tester did not re-run (AC1's deploy and upgrade paths, AC4's live run, AC3's class table). Name TASK-010 AC7 and the new-window rule as their first independent check on the copy. Separately, and outside this packet, the lead may fill T-030's "Test results" from tester-1-run.md so the building record matches its own status.

## Closure of earlier findings
> One row per finding from every earlier pass. Closure is exactly one of fixed,
> withdrawn, disputed (the note answers the author's reason) or accepted-risk
> (the note cites the RISK-NNN a human accepted with pex.sh risk accept).

| Finding | Pass | Closure | Note |
| --- | --- | --- | --- |
| F-001 | 001 | fixed | SLICE-001 matter, recorded in handoff v006, not carried. |
| F-002 | 001 | fixed | Thread values come only through the environment. The compose web command at 8c5f960 is unchanged (line 54, read). |
| F-003 | 001 | fixed | Closed by TASK-004 (merged). The rest stays within RISK-003. |
| F-004 | 001 | fixed | TASK-010 keeps the timing, hold window and attempt rule. Its attempts are done and not repeated. |
| F-005 | 001 | fixed | The waiting address does not come back. |
| F-006 | 001 | fixed | TASK-009 AC5 (done). |
| F-007 | 001 | fixed | SLICE-001 matter, not carried. |
| F-008 | 001 | fixed | Put-back discipline in TASK-010 AC1 and AC6. Rollback names b7fd1c8, 1edc74c or ead8dee. |
| F-009 | 001 | fixed | TASK-004 AC6, re-checked under "Finished tasks at the final head". |
| F-010 | 002 | fixed | S10 unchanged. |
| F-011 | 003 | fixed | SLICE-001 matter, not carried. |
| F-012 | 003 | fixed | SLICE-001 matter, not carried. |
| F-013 | 004 | fixed | S3 still says no re-run rule applies. |
| F-014 | 004 | fixed | RISK-214 named in prose, citing Q-097. |
| F-015 | 005 | withdrawn | Moot, as readiness-006 recorded. |
| F-016 | 005 | withdrawn | Superseded by F-017, as readiness-006 recorded. |
| F-017 | 006 | fixed | Header still cites the 2026-12-04T18:36:23Z transition row. |
| F-018 | 006 | fixed | Only TASK-010 runs. It resumes from its deploy step with all three settings. |
| F-019 | 007 | fixed | Unchanged. |
| F-020 | 007 | fixed | Unchanged. |
| F-021 | 007 | fixed | TASK-008 AC5's re-run trigger is carried in "Finished tasks at the final head". |
| F-022 | 008 | withdrawn | As readiness-009 recorded. |
| F-023 | 009 | withdrawn | As readiness-010 recorded. |
| F-024 | 010 | withdrawn | As readiness-011 recorded. |
| F-025 | 010 | fixed | "Finished tasks at the final head" now covers TASK-004 to TASK-014 at TASK-010's final head against 8c5f960. |
| F-026 | 011 | fixed | The inspection criteria are still listed with their triggers. |
| F-027 | 012 | fixed | As readiness-013 recorded; unchanged. |
| F-028 | 012 | fixed | As readiness-013 recorded; unchanged. |
| F-029 | 013 | fixed | As readiness-014 recorded. |
| F-030 | 013 | fixed | As readiness-016 recorded; no switch-off is planned. |
| F-031 | 013 | fixed | "What komy accepted, in full" unchanged. |
| F-032 | 013 | fixed | TASK-010 names one end state; unchanged. |
| F-033 | 014 | fixed | As readiness-015 recorded. Its I-001 part was carried in F-047. |
| F-034 | 014 | fixed | As readiness-015 recorded. The same "lead confirms CI success before freezing" pattern is used for 8c5f960 (not verified here; noted above). |
| F-035 | 014 | fixed | As readiness-015 recorded; unchanged. |
| F-036 | 015 | fixed | As readiness-016 recorded. Its I-001 part was carried in F-047. |
| F-037 | 015 | fixed | Closed for TASK-012. It recurred for TASK-013 as F-041. |
| F-038 | 015 | fixed | As readiness-016 recorded; unchanged. |
| F-039 | 016 | withdrawn | As readiness-017 recorded. |
| F-040 | 016 | withdrawn | Superseded by F-047. |
| F-041 | 017 | fixed | As readiness-018 recorded. TASK-014 used the same local environment (done). |
| F-042 | 017 | fixed | As readiness-018 recorded. |
| F-043 | 017 | fixed | The new window still starts at AC7's pass, with all three settings. |
| F-044 | 017 | fixed | The known line is still identified by its D19 facts. |
| F-045 | 017 | fixed | As readiness-018 recorded; unchanged. |
| F-046 | 017 | fixed | As readiness-018 recorded. TASK-014's merge added `log_min_messages=log` only (compose line 31, read). |
| F-047 | 017 | fixed | The I-001 hand-off note names the second-resume deploy to 8c5f960 and the db log's content. |
| F-048 | 017 | fixed | As readiness-018 recorded. The 2026-12-10 decisions are cited by relay record line number. The v024 PANIC acceptance has its own receipt. |
| F-049 | 018 | fixed | As readiness-019 recorded. |
| F-050 | 018 | withdrawn | Superseded by F-056, as readiness-019 recorded. |
| F-051 | 018 | withdrawn | Superseded by F-057, as readiness-019 recorded. |
| F-052 | 018 | withdrawn | Superseded by F-058, as readiness-019 recorded. |
| F-053 | 018 | withdrawn | Superseded by F-059, as readiness-019 recorded. |
| F-054 | 019 | fixed | As readiness-020 recorded; carried unchanged. komy's acceptance has no RISK id, so this is not closed as accepted-risk. |
| F-055 | 019 | fixed | As readiness-020 recorded; carried unchanged. |
| F-056 | 019 | fixed | As readiness-020 recorded; carried unchanged. |
| F-057 | 019 | fixed | As readiness-020 recorded; carried unchanged. |
| F-058 | 019 | fixed | As readiness-020 recorded; carried unchanged. |
| F-059 | 019 | fixed | As readiness-020 recorded. The exclusion was lifted for `log_min_messages` only, and the merge used only that. |
| F-060 | 020 | fixed | As readiness-021 recorded. The merged value is `log` (compose line 31). |
| F-061 | 020 | fixed | As readiness-021 recorded. The record of the acceptance was F-066, now fixed. |
| F-062 | 020 | fixed | As readiness-021 recorded. The merge changed the test within the pin allowance (packet line 650; tester-1.out). |
| F-063 | 020 | fixed | As readiness-021 recorded. The TASK-014 evidence and tester record the forced FATAL line in each capture. |
| F-064 | 020 | fixed | As readiness-021 recorded; unchanged. |
| F-065 | 020 | fixed | As readiness-021 recorded. The wording gap in figure (ii) was F-068, now fixed. |
| F-066 | 021 | fixed | komy re-accepted on the corrected basis at the v024 approval: MANIFEST row 140 ("Yes, accept (Recommended)", receipt user-turn:2026-12-10-approve-i002-v024, risk-owner consequence quoted), relay record line 48. The packet says that acceptance, not the 2026-12-01 RISK-201 acceptance, covers the residual. It is listed under "Approvals and residual-risk acceptance" (line 984). "Could be deleted" is replaced by the ageing-out limit. It has no RISK id, so this is not closed as accepted-risk. The trace for the done TASK-014 AC3 is F-069. |
| F-067 | 021 | fixed | Every relay citation is now by line number (43, 44, 46, 47, 48, 49), each checked against sitting.md. Small leftover, not a finding: for TASK-013's merge, the header (lines 258 to 262) cites line 46 and the MANIFEST rejection row for "Yes, merge (Recommended)". Neither holds those words, though the merge itself is not in doubt. |
| F-068 | 021 | fixed | Figure (ii) now says a planner failure's DETAIL line falls there, with its STATEMENT line in (i). |

Verdict: READY WITH ACCEPTED RISKS
