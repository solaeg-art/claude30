# Review - readiness pass 021

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: readiness
Pass: 021
Reviewer-role: independent-challenger
Fresh-context: yes
Candidate: baselines/handoff/v024
Candidate-hash: sha256:7a0e777fe41f58d3f3265444b96f60b3ac7d0195991ea47951fdbf1330e9b917
Inputs: .discovery/I-002/baselines/handoff/v024/artifacts/07-execution-handoff.md. Read in full: lines 1 to 345 (header with the v023 rework note at 285 to 303, Progress, Packet, Prohibited-paths, Build-test-constraints), 580 to 973 (drift assessment b7fd1c8 to 246c188, both defect subsections, Blocking questions, Accepted non-blocking uncertainties, Approvals, Named and Widened exposure, Change control with S1 to S10, Existing tests, Finished tasks at the final head, Owner's standing rules, Slice-wide decisions, Task order) and 1264 to 1370 (all of TASK-013, TASK-014 and TASK-010). Searched across the whole file for `fatal`, `only FATAL`, `FATAL and PANIC lines` and `below FATAL` to find any leftover of the `fatal` value (none: every hit is in a sentence that also keeps LOG lines, or is the server-log order). I did not compare v024 with v023 line by line (no shell, no `diff`); "TASK-004 to TASK-013's criteria unchanged" is taken from the header. Charter .discovery/_toolkit/roles/independent-challenger.md; CLAUDE.md; earlier pass reviews/readiness-020.md in full; the Verdict, Residual-risks and "Also named" lines of readiness-019. To check what the packet cites: .discovery/I-002/MANIFEST.md searched (row 109 holds this hash as the v024 candidate; row 297 is RISK-201's acceptance, komy, 2026-12-01, receipt user-turn:2026-12-01/Accept RISK-005, ..., RISK-201, ...; row 509 is v024's freeze); RISK-201's node in .discovery/I-002/baselines/design/v006/artifacts/05-data-and-risk.md lines 334 to 343 and the RISK-010 row at line 327; evidence/I002-TASK-010/sitting.md lines 40 to 48 (its last line is now line 47, komy's readiness-020 decisions); scripts/pex/pex.sh lines 260 to 280 (closure check) and 329 to 351 and 696 to 727 (`risk accept`: a RISK id must be defined in a frozen candidate or approved baseline, and the accepted wording's digest is taken from that node). The build clone /home/user/nakuru-poultry-platform (read-only), file reads only: .git/HEAD (refs/heads/main), .git/refs/heads/main (246c1887560a5656281835a14601549517626b4c), tests/test_planner_db_error_log.py in full (read against the new test allowance). The PostgreSQL behaviour I rely on (the `log_min_messages` and `log_min_error_statement` level rules, which messages carry a STATEMENT line, `terse` dropping DETAIL lines) is from PostgreSQL 16's documented behaviour and its elog.c logic as I know it (`is_log_level_output`); I ran no server. journald's behaviour (no deletion of a single entry; only whole journal files by rotation and vacuum) is from systemd's documented behaviour as I know it. Not checked, because I have no shell: the aggregate hash, `git diff`, CI runs, the remote ref, and any Docker or PostgreSQL run. The dispatch included the lead's summary of komy's two decisions (including the words "if it ever happens it would be seen in the log and the line could be deleted"). I did not use that summary as a source; I used the packet and the relay record, and I note below that the relay record's written copy does not hold those words.
Verdict: READY WITH ACCEPTED RISKS
Residual-risks: RISK-001, RISK-002, RISK-003, RISK-004, RISK-005, RISK-007, RISK-008, RISK-010, RISK-011, RISK-012, RISK-013, RISK-014, RISK-201, RISK-203, RISK-206, RISK-208

Also named here, outside the Residual-risks field because none has a RISK id that a human accepted for it with pex. These are not accepted by this review:
- The widened exposure with no end date (komy's v018 approval), unchanged.
- Until TASK-013 and TASK-014 are on the copy, the planner is public and the copy runs PostgreSQL's default error logging, so any failing planner database statement writes a visitor's answers into the db container log. Unchanged from readiness-020; "Named exposure" now says so correctly.
- **The PANIC-with-statement residual** (a PANIC during a planner save writes that statement with its answers). komy accepted it in a direct user turn on 2026-12-10 ("Accept it (Recommended)"), relayed by the lead; it has no receipt yet and no pex acceptance of its own. RISK-201's recorded acceptance of 2026-12-01 does not cover it in the sense the packet claims (F-066). The lead should put it to komy with the v024 approval on the corrected basis F-066 gives, and record it.
- RISK-214 (Q-097), in prose, as before.

READY WITH ACCEPTED RISKS. All six findings of readiness-020 are fixed. The one value komy chose, `log_min_messages = log`, is now in every field: Outcome, Delegated-choices, Observability, AC1 to AC5, the compose allowance, the test pins, "Database error log defect" and TASK-010. The technical statements around it are correct. A planner can fill Goal, criteria, constraints, permissions and scope for TASK-014 and TASK-010 without inventing a business or architecture decision. One medium finding (F-066) is about how komy's PANIC acceptance is recorded. That is a matter for the human decision and its record. It does not block planning. Two low findings follow. This review approves nothing and accepts no risk.

## What v024 changed, checked

- **F-060, the value.** Every field now says `log_min_messages = log`: Prohibited-paths (the allowance and the test pins), the header, "Database error log defect" (lines 766 to 780), "Accepted non-blocking uncertainties" (line 861), TASK-013's narrowing sentence, TASK-014 (Actor, Outcome, Risk-class-rationale, Blast-radius, Fixed-decisions, Delegated-choices, Observability, Documentation, AC1 to AC5), TASK-010 (In-scope (3), the I-001 hand-off note, AC7, Rollout). Delegated-choices no longer allows "any other value". A `pg_settings` result that differs from the stated rank or context is S9, not a choice. The contradiction is gone.
- **The technical claims, re-checked for `log`.**
  - With `log_min_messages = log`, PostgreSQL writes LOG, FATAL and PANIC and drops ERROR, WARNING and below. For a non-LOG message the server's rule is "write only if FATAL or above" when the setting is `log`. Correct as stated (lines 772 to 774, Outcome).
  - `log_min_error_statement = panic` attaches no statement to a LOG or FATAL message. For a LOG message the rule is "only if the setting is `log` or at or below `error`", and `panic` is neither. For FATAL, FATAL is below PANIC. Correct.
  - A crashed backend's "Failed process was running" text is a DETAIL line, and `terse` drops it. Correct.
  - Under the image defaults, `log_statement`, `log_min_duration_statement`, `log_duration`, `log_lock_waits` and `log_connections` are off, so no LOG line carries a statement or a value. Correct. The PG16 defaults that are on (`log_checkpoints`, autovacuum logging at 10 minutes) name tables and timings, not values. AC1 reads `log_statement` at `none`, and Documentation records the rest. Good.
  - The PANIC path is now described correctly (lines 781 to 784, Outcome). AC3's old "expected: never a form answer" is gone (F-061).
- **F-062, the test pin.** Read against tests/test_planner_db_error_log.py at 246c188. The allowance now names the db `command` line, allows the comment block, and replaces line 53's whole-file assertion with "once on the command line, nowhere else except the db comment block". It allows the module docstring (lines 1 to 8), the "only the two" test's name and its comment (lines 47 to 49), and `CHOSEN` (line 18) to change. "No setting given twice", "no other `-c`", "no ALTER SYSTEM", `command:` count 3 and the other pins stay. AC5 says the same. Fixed.
- **F-063, the capture check.** AC2 now forces a wrong-password FATAL line inside the same capture window and reads it the same way. If it is missing, the run is invalid. Documentation records it. Fixed. (Practical note, not a finding: the wrong-password login must go over TCP. The image trusts local socket logins, so a socket login writes no FATAL line. The worst case is an invalid run, never a false pass.)
- **F-064, stale wording.** TASK-010 In-scope now says "all three settings". "Named exposure" says "until TASK-013 and TASK-014 are on the copy". The I-001 hand-off note now says what the db container's log holds after the deploy. "Accepted by komy with the v021 and v022 approvals (no RISK id)" appears at lines 861 and 1316. Fixed.
- **F-065, the gap count.** It is now three separate figures: lines naming `planner_plan`, other STATEMENT or DETAIL lines, and search-term matches. Figure (i) goes to komy and the others to the lead. Each is a count only. Fixed. A wording gap remains in figure (ii) (F-068).
- **Drift.** The clone's HEAD is still refs/heads/main at 246c188, the packet's Base-sha. Nothing moved.
- **The PANIC acceptance and RISK-201.** See F-066.

## Findings

### F-066 - [medium] The PANIC residual is recorded as accepted "within RISK-201" on a basis the record does not support, and with a remedy the packet itself forbids
- Where: "Database error log defect" lines 784 to 789 ("komy accepted this rare case as a known risk ... if it ever happens it would be seen in the log and the line could be deleted. It falls within RISK-201 ..., which komy accepted as risk-owner; no new RISK id"); header lines 293 to 298; "Accepted non-blocking uncertainties" line 861; TASK-014 Outcome, Fixed-decisions, Documentation and AC3 ("recorded as the residual komy already accepted within RISK-201 ..., not as a new exposure"); "Approvals and residual-risk acceptance" (lines 899 to 917, which do not mention this residual). Against: MANIFEST row 297 (RISK-201 accepted 2026-12-01 against design v006's wording, digest sha256:f68958df...); RISK-201's node (design v006 05-data-and-risk.md lines 334 to 343); the packet's own line 744 to 746 ("RISK-201's treatment ... did not cover the database server's own log"); relay record line 47; TASK-010 Out-of-scope ("deleting or editing ... any other log line") and its stop rule (line 735); pex.sh `risk accept`, which hashes the RISK node's own wording.
- Problem:
  1. **What RISK-201's acceptance covers.** RISK-201's Statement ("an error line ... writes ... an answer into a log") is broad enough to include this path, so filing the path under RISK-201 is fair. But komy accepted RISK-201 on 2026-12-01 against a Treatment that relies on planner-side controls: the redaction filter, error class only, and SPIKE-005's search. That was before anyone knew the database server's own log was a path, and the packet says that treatment did not cover it. The recorded digest is of that wording. So the pex acceptance does not show that komy accepted *this* residual, a known path that no treatment can close. The only evidence that he did is his 2026-12-10 user turn. It is relayed by the lead, its written copy holds only the option name, and it has no receipt. "Which komy accepted as risk-owner; no new RISK id", together with AC3's "already accepted ... not as a new exposure", reads as if the 2026-12-01 acceptance settled it. It does not. This is the same situation readiness-019 and 020 named as "outside the Residual-risks field" for the other relayed acceptances, and here the packet does not say so.
  2. **The basis komy accepted on is partly not true, and the packet forbids part of it.** The option, as the packet records it, said "it would be seen in the log and the line could be deleted".
     - Seen: nothing reads the db container's log. I-001's host checks read no db lines (readiness-020, checked). After TASK-010, no task searches it.
     - Deleted: on the copy the line would sit in the host journal, and journald cannot delete a single entry. The only way is rotating and vacuuming whole journal files. That deletes every unit's older entries and moves the oldest-entry date that I-001's log-age check reads. The syslog copy can be edited by hand, but it also sits in rotated and compressed files.
     - The packet forbids it: TASK-010's stop rule and Out-of-scope forbid deleting or editing any log line during the sitting.
     - The real limit is that the line ages out: 5 days in the journal and about 5 to 6 days through the syslog rotations. That is RISK-201's own "logs are kept 5 days" bound.
     - The relay record's written copy (line 47) does not hold the "seen ... deleted" words at all. So the packet quotes a basis that its cited source does not contain.
  3. It is rare, and komy would probably accept it again on the true basis. But this is a data-owner acceptance of farmers' answers sitting in a server log. It should rest on a true description and an honest record, as F-061 required for the claim it corrected.
- Why it matters: readiness requires residual risks named with their human acceptance owner. A later reader of this packet, or of a closure note, would take "within RISK-201, which komy accepted" to mean a pex acceptance covers this known path. It does not. komy also accepted on a remedy that is not practical on the copy and is forbidden during the sitting.
- Requested change: Put the residual to komy at the v024 approval on the true basis. It is rare. Nobody watches the db log. A single journal line cannot be removed without wiping older journal files. The line ages out in about 5 to 6 days. The approval receipt should quote his words, as the v015 and v018 approvals did. In the next packet version, record it honestly. Preferred: define a RISK node for this path in the packet (statement, the PANIC-with-statement mechanism, residual, acceptance owner risk-owner and data-owner) so komy can accept it with `pex.sh risk accept` and a receipt. Minimum: keep it filed under RISK-201's statement, but say plainly that the acceptance of this residual is komy's 2026-12-10 user turn (and its approval receipt), not the 2026-12-01 pex acceptance. List it under "Approvals and residual-risk acceptance" beside the other named exposures. Replace "the line could be deleted" with the ageing-out limit, or with who would delete it, how, and when, outside TASK-010.

### F-067 - [low] "Relay record, last line" now points at two different lines
- Where: header line 258 to 259 and TASK-014 Fixed-decisions (komy's merge decisions of 2026-12-10, "written copy: the relay record ..., its last line"); TASK-010 Fixed-decisions ("relay record, last line" for "Merge, then close gap"); and, for the readiness-020 decisions, header line 287, line 769, line 786 and TASK-014 Fixed-decisions ("relay record, last line"). Against: evidence/I002-TASK-010/sitting.md, where the merge decisions are on line 46 and the readiness-020 decisions on line 47, now its last line.
- Problem: "Last line" is a moving pointer. Since line 47 was added, every "last line" citation of the merge decisions points at the wrong entry. The next relay entry will move all of them again.
- Requested change: Cite by line number (46 for the merge decisions, 47 for the readiness-020 decisions), as the 2026-12-09 decisions are cited (lines 43 and 44). Quote only what the written copy holds (see F-066 point 2).

### F-068 - [low] Gap-count figure (ii) is described as "never carrying a visitor's answer", but planner DETAIL lines land in it
- Where: TASK-010 In-scope (3), figure (ii) ("all other lines containing `STATEMENT` or `DETAIL` (for example the worker's `one_run_per_slot` job-slot lines, which never carry a visitor's answer)").
- Problem: Under the copy's default logging, a planner not-null or check violation writes three lines. The ERROR line names `planner_plan`. The DETAIL line ("Failing row contains (...)") holds the row's values, including the answers, and does not name the table. The STATEMENT line names it. So that DETAIL line is counted in (ii), which goes only to the lead. Each planner failure still appears in (i) through its STATEMENT line, so komy is not left uninformed. But (i) counts lines, not failures, and the "never carry" wording is wrong for some of (ii).
- Requested change: Drop "which never carry a visitor's answer" from (ii), or say that a planner failure's DETAIL line falls in (ii) and that (i) counts its STATEMENT line. Optionally have (i) count planner STATEMENT lines, which gives about one per failed planner statement.

## Closure of earlier findings
> One row per finding from every earlier pass. Closure is exactly one of fixed,
> withdrawn, disputed (the note answers the author's reason) or accepted-risk
> (the note cites the RISK-NNN a human accepted with pex.sh risk accept).

| Finding | Pass | Closure | Note |
| --- | --- | --- | --- |
| F-001 | 001 | fixed | SLICE-001 matter, recorded in handoff v006, not carried. |
| F-002 | 001 | fixed | Thread values come only through the environment. TASK-014's allowance keeps the compose web command byte-identical. |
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
| F-018 | 006 | fixed | Only TASK-014 and then TASK-010 run. TASK-010 resumes from its deploy step. |
| F-019 | 007 | fixed | Unchanged. |
| F-020 | 007 | fixed | Unchanged. |
| F-021 | 007 | fixed | TASK-008 AC5's re-run trigger is carried to TASK-014's head. |
| F-022 | 008 | withdrawn | As readiness-009 recorded. |
| F-023 | 009 | withdrawn | As readiness-010 recorded. |
| F-024 | 010 | withdrawn | As readiness-011 recorded. |
| F-025 | 010 | fixed | "Finished tasks at the final head" binds TASK-014's tester against 246c188. |
| F-026 | 011 | fixed | The inspection criteria are still listed with their triggers. |
| F-027 | 012 | fixed | As readiness-013 recorded; unchanged. |
| F-028 | 012 | fixed | As readiness-013 recorded; unchanged. |
| F-029 | 013 | fixed | As readiness-014 recorded. |
| F-030 | 013 | fixed | As readiness-016 recorded; no switch-off is planned. |
| F-031 | 013 | fixed | "What komy accepted, in full" unchanged. |
| F-032 | 013 | fixed | TASK-010 names one end state; unchanged. |
| F-033 | 014 | fixed | As readiness-015 recorded. Its I-001 part was carried in F-047. |
| F-034 | 014 | fixed | As readiness-015 recorded; not re-checked. |
| F-035 | 014 | fixed | As readiness-015 recorded; unchanged. |
| F-036 | 015 | fixed | As readiness-016 recorded. Its I-001 part was carried in F-047. |
| F-037 | 015 | fixed | Closed for TASK-012. It recurred for TASK-013 as F-041. |
| F-038 | 015 | fixed | As readiness-016 recorded; unchanged. |
| F-039 | 016 | withdrawn | As readiness-017 recorded. |
| F-040 | 016 | withdrawn | Superseded by F-047. |
| F-041 | 017 | fixed | As readiness-018 recorded. TASK-014 uses the same local environment. |
| F-042 | 017 | fixed | As readiness-018 recorded. TASK-013's remaining exposure went to komy at the merge, as designed. |
| F-043 | 017 | fixed | The new window still starts at AC7's pass, with all three settings. |
| F-044 | 017 | fixed | The known line is still identified by its D19 facts. |
| F-045 | 017 | fixed | As readiness-018 recorded; unchanged. |
| F-046 | 017 | fixed | As readiness-018 recorded. TASK-014's allowance is narrower still: `log_min_messages=log` only. |
| F-047 | 017 | fixed | The I-001 hand-off note names the second-resume deploy and now the db log's content (F-064). |
| F-048 | 017 | fixed | As readiness-018 recorded. The readiness-020 decisions follow the same pattern (relay record line 47, no receipt yet); the pointer is F-067. |
| F-049 | 018 | fixed | As readiness-019 recorded. |
| F-050 | 018 | withdrawn | Superseded by F-056, as readiness-019 recorded. |
| F-051 | 018 | withdrawn | Superseded by F-057, as readiness-019 recorded. |
| F-052 | 018 | withdrawn | Superseded by F-058, as readiness-019 recorded. |
| F-053 | 018 | withdrawn | Superseded by F-059, as readiness-019 recorded. |
| F-054 | 019 | fixed | As readiness-020 recorded; TASK-014's Constraints carry it unchanged. komy's acceptance has no RISK id, so this is not closed as accepted-risk. |
| F-055 | 019 | fixed | As readiness-020 recorded; carried unchanged. |
| F-056 | 019 | fixed | As readiness-020 recorded; carried unchanged. |
| F-057 | 019 | fixed | As readiness-020 recorded; carried unchanged. |
| F-058 | 019 | fixed | As readiness-020 recorded; carried unchanged. |
| F-059 | 019 | fixed | As readiness-020 recorded. The exclusion is lifted for `log_min_messages` only. |
| F-060 | 020 | fixed | komy chose `log` ("Gentler: keep notes (Recommended)", relay record line 47). Every field now names `log`; Delegated-choices allows no other value, and a differing `pg_settings` result is S9. TASK-010's new-window rule allows LOG and FATAL lines and makes ERROR, WARNING, STATEMENT and DETAIL lines S9. AC3 lists the LOG, FATAL and PANIC classes with whether each can carry a value. |
| F-061 | 020 | fixed | The false claim is gone. AC3's stated expectation is removed. The PANIC-with-statement path is named before the approval, and komy answered it (relay record line 47). How that acceptance is recorded is a new matter, F-066. This is not closed as accepted-risk. |
| F-062 | 020 | fixed | The pin names the db `command` line and allows the comment block, module docstring, test name and test comment, read against the merged test file. |
| F-063 | 020 | fixed | Each AC2 run at the final head forces a FATAL line in the same capture, read by the same method. If it is missing, the run is invalid. |
| F-064 | 020 | fixed | All four places corrected (In-scope "all three settings", "Named exposure", I-001 hand-off note, "no RISK id" wording). |
| F-065 | 020 | fixed | Three separate count figures; the planner-table figure goes to komy. The wording gap in figure (ii) is F-068. |

Verdict: READY WITH ACCEPTED RISKS
