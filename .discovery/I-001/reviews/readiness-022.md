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
Candidate: baselines/handoff/v024
Candidate-hash: sha256:4c1961c569309f66426476af8e41f3869bd13ec7ced8495bb4f9ccadb6832544
Repository: /home/user/nakuru-poultry-platform (read-only), Base-sha 3d1aca69e4bb0599939902be429436914f1d70e7
Inputs: the frozen candidate .discovery/I-001/baselines/handoff/v024/ (MANIFEST.md and artifacts/07-execution-handoff.md read in full; DEC-005.md listed with the same hash as in v023, 082bb3d0...). Other inputs: the charter .discovery/_toolkit/roles/independent-challenger.md, CLAUDE.md, and these lines of .discovery/I-001/MANIFEST.md: Status, Latest-handoff, Base-sha, Current-handoff, the Baselines rows handoff/v023 and v024, the v021 and v023 approval rows, the Q-093 row, the RISK-102 row, and the gate history rows for the v023 approval, export, rejection, rework and the v024 freeze. I read reviews/readiness-021.md, whose closure table carries passes 001 to 020. To see what changed, I compared the candidate line by line with the frozen previous approved packet, baselines/handoff/v023/artifacts/07-execution-handoff.md. To check the drift I read the building record .agent-pipeline/tasks/T-024.md in full, and in the clone tests/test_log_limits_deploy.py lines 118 to 131 and 410 to 427 plus a listing of every module-level def, import and assignment in that file. To check Base-sha I read the clone's .git/HEAD, refs/heads/main, refs/remotes/origin/main and the HEAD reflog entries for ead8dee and 3d1aca6. To judge the F-052 rule I read evidence/I001-TASK-012/evidence.md lines 156 to 195 (AC4 and the day-0 inventory) and 254 to 383 (deviations, F-044 to F-051 dispositions, the TASK-013 handover). I had no shell, so I did not recompute the hash or run `git diff`, `git status`, pytest or `pex.sh check-drift`. The MANIFEST.md row handoff/v024 (state: candidate) shows the reviewed aggregate hash, and MANIFEST.md "Base-sha" equals the packet's. The dispatch held the task, a summary of the intended changes and how to judge them, and format rules. It held no drafts, author reasoning or discussion summary. I treated the summary as a list to check, not as evidence.
Verdict: READY WITH ACCEPTED RISKS
Residual-risks: RISK-013, RISK-102

## Findings

### F-057 - [medium] The F-052 rule is a fair reading for komy to decide, but its stated reason is incomplete, its approval must be recorded where the TASK-013 planner can find it, and its restart clause asks for something the copy cannot do as built
- Where: TASK-013 Constraints, the rule ("how AC1's sending-address part is judged for this window ... proposed by the slicer, needs komy's approval as data-owner with this packet, not yet decided"); TASK-013 AC1 ("no sending address in any entry dated at or before the cut-off"); TASK-013 AC2 (oldest journal entry 6 days or less each day; store (c) 6 days or less at inspection); S6 and "Day-0 markers and the day-8 rule" (unkeyed "hash prefix", "the building session's or komy's own", "the one machine"). Evidence: evidence.md AC4 table ("sending address | NOT CAPTURED - no address in the caddy output for the window"; "(a) kernel / firewall lines | 0 ... firewall logging off by design"), deviation 6, the handover ("No sender prefix").
- My judgment on the question asked. The rule does not change AC1's wording or its tolerance. It does change what a pass of AC1 covers: one of its three clauses is recorded as not performed. That is a narrowing of SPIKE-003's oracle, so it is a decision, and it belongs to komy as data-owner. The packet routes it that way, marks it undecided, and says it returns to the lead if not approved. That is the right handling. On substance, it is a fair reading for komy to approve, for a reason the rule does not state. Any entry dated at or before the cut-off is more than 8 days old on inspection day. In the journal and in store (c), such an entry would already fail TASK-013 AC2 (oldest entry 6 days or less) and be S3, whatever address it holds. Store (b) is expected empty. So, for the address-bearing stores, the sender clause adds nothing that AC2's age checks do not already catch. The gap that remains is the other /var/log files, which do not receive web or firewall traffic (Q-094).
- Problem: (a) The rule's reason is that "the run-id and documentation-address markers carry the day-8 result". That is not complete. The scripted run included failed secure-connection handshakes and firewall-blocked packets (TASK-012 Delegated-choices; evidence "TLS probe", "blocked ports 21/25/8080"). Lines of those kinds would hold only the sending address and no run id. The day-0 evidence shows none were written (Caddy output held no address, kernel and firewall lines 0), and AC2's age checks would catch any that were. But the rule does not say so. komy would approve a reason that is partly wrong. (b) The packet is frozen saying "not yet decided". The v023 approval was recorded with the roles product-owner and risk-owner only. If komy approves v024 in the same form, the exported packet still says "not yet decided", and the TASK-013 planner cannot tell from the packet whether the rule holds. The planner would have to look for the decision elsewhere or guess. (c) The restart clause says a new scripted run "must" capture the sending address "as AC4 of TASK-012 requires". This window failed to capture it because nothing on the copy records a visitor's address: Caddy has no access log, and firewall logging is off, both by design (ADR-005). The cloud session sends through an outbound proxy, so there may not be one stable "sending address" either. Followed literally, a restart forces the runner to invent a capture method, and some methods (a packet capture, an access log turned on for the run) would be new log stores or break S2. S6 and the day-8 rule still describe an unkeyed hash and "komy's own" machine, which the sitting did not use (carried from F-048 and F-052).
- Why it matters: SPIKE-003's yes or no rests on TASK-013 AC1 and AC2 together. If (a) is fixed, komy decides with an accurate picture. If (b) is not handled, the TASK-013 planner faces an open oracle question, which the charter says the planner must not settle. (c) only matters if the window restarts. This finding does not block the decision on v024, provided komy's approval names the data-owner role and the F-052 rule (or rejects it). Treat it as blocking TASK-013 if the approval record does not show komy's decision on the rule.
- Requested change: (a) State in the rule that the sender clause is covered for the address-bearing stores by TASK-013 AC2's oldest-entry checks, because any entry at or before the cut-off is over 8 days old. State that only the other /var/log files go without a sender check in this window. State that day 0 found no address-only lines (no address in Caddy output, firewall and kernel lines 0). Have the SPIKE-003 one-line result (AC4) note "sending address not captured; covered by the age checks". (b) Have komy's approval of v024 record the data-owner role and the words that accept or reject the rule. If it is accepted, have the next refresh change "not yet decided" to the decision and its receipt. (c) For a restart, replace "must be captured as AC4 requires" with a rule that does not need the address, for example "no internet address outside the documentation ranges in any entry dated at or before the cut-off, in every store". Or name a capture method that adds no log store and does not need S2. Bring S6 and the day-8 rule into line with the keyed hash and the cloud-session sender.

### F-058 - [low] The Prohibited-paths (1) exception text still leaves three edges open (F-053 carried; T-024 kept inside all three)
- Where: Prohibited-paths (1), the exception (unchanged from v023); TASK-011 Status, second follow-up; S7 ("Further fixes of that kind ... are the expected drift").
- Problem: The exception text is word for word as in v023. T-024 kept inside all three edges F-053 named: (a) it added no import, helper or fixture (`ast` and `Path` were already imported, lines 8 and 13); (b) the renamed function's body is byte-identical (clone lines 124 to 129 match the ead8dee body quoted in T-024's review record, and T-024 AC1 made "body unchanged, byte for byte" a criterion); (c) T-024 AC2 said that if the revived test failed, the builder stops and changes neither test nor product, and it passed. But those limits came from T-024's own plan, not from the packet. S7 still expects more TASK-011 follow-ups during TASK-013, under the same exception.
- Why it matters: Small. The next follow-up's planner reads the packet, not T-024.
- Requested change: As in F-053. Allow imports, helpers and fixtures used only by added tests. State that a rename changes the name only. State that a revived test that fails is reported to the lead as a TASK-011 defect and is not edited. Optionally note that the T-024 guard now fails the build on any new duplicate name.

### F-059 - [low] Rules still kept only in building records (F-056 carried, unchanged)
- Where: "Day-0 markers and the day-8 rule", store (c) (year from the file's modification time); "Drift assessment (5c2df1c to 5f8cca0)" ("Every path is inside TASK-011's allowed paths", including docs/evidence/I001-TASK-011-evidence.md); TASK-013 Documentation; "Stores in scope (CON-006)".
- Problem: All three parts of F-056 are unchanged in v024. (1) The year rule lacks the previous-year clause the evidence handover states. Day 8 is 2026-12-16, so it matters only if the window restarts after about 2026-12-23. (2) TASK-013's evidence location is not stated, and the drift sentence about docs/evidence/ is still inaccurate. (3) The Q-094 boundary sentence is still missing, and the evidence says the other logs' rotation settings were "not separately diffed".
- Why it matters: Each part is non-blocking for the same reasons as in F-056.
- Requested change: As in F-056.

## Residual risks named (explanation of the Residual-risks line)
- RISK-013 (logs keep reader addresses longer than 7 days; the hosting company's own logs are accepted with honest disclosure). Acceptance owner: komy, as risk-owner. MANIFEST.md Risks row: receipt user-turn:2026-11-29 ("Accept RISK-001, ..., RISK-013, ...").
- RISK-102 (a log store we control keeps reader addresses beyond 7 days because the timer or settings stop working, or a production host cannot provide time-limited deletion). Acceptance owner: komy, as risk-owner. MANIFEST.md Risks row unchanged: Wording "Accept RISK-102", Receipt user-turn:2026-12-08/Accept RISK-102, digest sha256:4e5b40e8.... The v023 approval row repeats "RISK-013 and RISK-102 stay accepted as before".
- This review names these risks. It accepts none and approves nothing, including the F-052 rule in TASK-013 Constraints, which is komy's decision as data-owner (F-057). The handoff decision remains komy's.

## Observations (not findings)
- What changed from v023, and nothing else. (1) Base-sha, Clean-tree-policy and the Repository table move to 3d1aca6, with ead8dee as previous base. (2) A new section "Drift assessment (ead8dee to 3d1aca6)". (3) Q-093 in the uncertainties list is now answered, with its receipt (F-055). (4) Packet-watch (5) and S7 name the third S7 firing. (5) TASK-011 Status replaces "Planned follow-up" with T-024's record. (6) TASK-012 Status gains the AC4 "met with notes" sentence. (7) TASK-013 Status says "likely cause ... (not confirmed on the copy)", requires the journal total with any per-container count of 0, and adds the snapshot re-check; In-scope adds the snapshot list (F-054). (8) TASK-013 Constraints gains the F-052 rule. Every other line is word for word the same as v023: header, Prohibited-paths, Build-test-constraints, both earlier drift assessments, the other uncertainties, approvals, S1 to S6, S8, S9, the Day-0 rule, the stores section, the tests section, the Task order, and every acceptance criterion: TASK-011 AC1 to AC7, TASK-012 AC1 to AC6, TASK-013 AC1 to AC4.
- Base-sha against the clone. HEAD is `ref: refs/heads/main`. refs/heads/main and refs/remotes/origin/main both hold 3d1aca69e4bb0599939902be429436914f1d70e7 (the packed-refs origin/main entry is older and is overridden by the loose ref). The HEAD reflog shows ead8dee, the t-024-duplicate-test branch and commit fc9e1b7, then a fast-forward pull of main from ead8dee to 3d1aca6. I could not run `git status`, so a clean working tree is the lead's `pex.sh check-drift` to confirm.
- T-024 against the v023 exception. Inside it. One file, a TASK-011 test file. One rename of a duplicate name: the first function, now `test_the_daily_job_files_order_rotate_then_vacuum_then_status_and_the_timer_is_daily` (line 123), body unchanged. The second keeps the old name (line 237). One added test function, `test_no_test_name_is_used_twice_in_the_same_log_test_file` (lines 419 to 426). No import, helper or fixture was added. No assertion weakened or removed. T-024 records review PASS, 969 passed and 4 skipped, and CI green on fc9e1b7. The packet's drift assessment agrees with all of this. T-024's reviewer quotes the new name slightly wrong in one line of its AC1 note. The clone and the packet agree with each other. T-024 carries a low reviewer finding: the guard uses `ast.walk`, so a nested `test_` helper could give a false alarm. That is a false alarm, not a miss, and does not matter for the packet. Packet-only is the right verdict, and the change does not restart TASK-013's window by itself.
- The F-054 journal-total rule: the journal search could also fail silently and give 0. TASK-013 AC2's oldest-entry readings and the one-command check show the journal is readable on inspection day, which is enough for a low-risk read-only step. The kept historical TASK-012 text still says "nothing was deleted" (see readiness-021 Observations); not raised again.
- Shape: 3 tasks with 7, 6 and 4 criteria. Each criterion has verification, environment, fixtures, tolerance, method and evidence owner. Blocking questions: none. The F-052 rule is listed as an undecided proposal in Constraints, not as an open question; F-057 (b) covers that. There are no estimates. Repository, Target-branch and Base-sha are present. The lead should run `pex.sh check-drift I-001` before export and before TASK-013's planning.

## Closure of earlier findings
> One row per finding from every earlier pass. Closure is exactly one of fixed,
> withdrawn, disputed (the note answers the author's reason) or accepted-risk
> (the note cites the RISK-NNN a human accepted with pex.sh risk accept).

| Finding | Pass | Closure | Note |
| --- | --- | --- | --- |
| F-001 | 001 | fixed | Closed in pass 002. |
| F-002 | 001 | fixed | Closed in pass 002. |
| F-003 | 001 | fixed | Closed in pass 002. |
| F-004 | 001 | fixed | Closed in pass 002. |
| F-005 | 001 | fixed | Closed in pass 002. |
| F-006 | 001 | fixed | Closed in pass 002. |
| F-007 | 001 | fixed | Closed in pass 002. |
| F-008 | 001 | fixed | Closed in pass 002. |
| F-009 | 001 | fixed | Closed in pass 002. |
| F-010 | 002 | withdrawn | Withdrawn in pass 003, re-raised as F-012. |
| F-011 | 003 | fixed | Closed in pass 004. |
| F-012 | 003 | withdrawn | Withdrawn in pass 004, re-raised as F-013. |
| F-013 | 004 | withdrawn | Withdrawn in pass 005, re-raised as F-015. |
| F-014 | 004 | withdrawn | Withdrawn in pass 005, re-raised as F-016. |
| F-015 | 005 | fixed | Closed in pass 006. |
| F-016 | 005 | withdrawn | Withdrawn in pass 006, re-raised as F-018. |
| F-017 | 005 | fixed | Closed in pass 006. |
| F-018 | 006 | withdrawn | Withdrawn in pass 007. |
| F-019 | 008 | fixed | Closed in pass 009. |
| F-020 | 009 | fixed | Closed in pass 010. |
| F-021 | 009 | fixed | Closed in pass 010. |
| F-022 | 010 | fixed | Closed in pass 011. |
| F-023 | 011 | fixed | Closed in pass 012. |
| F-024 | 014 | fixed | Closed in pass 015. |
| F-025 | 015 | fixed | Closed in pass 016. |
| F-026 | 015 | withdrawn | Withdrawn in pass 016. |
| F-027 | 016 | fixed | Closed in pass 017. |
| F-028 | 016 | fixed | Closed in pass 017. |
| F-029 | 016 | fixed | Closed in pass 017. |
| F-030 | 016 | fixed | Closed in pass 017. |
| F-031 | 016 | withdrawn | Withdrawn in pass 017, re-raised as F-036. |
| F-032 | 016 | fixed | Closed in pass 017. |
| F-033 | 016 | fixed | Closed in pass 017. |
| F-034 | 017 | fixed | Closed in pass 018. |
| F-035 | 017 | fixed | Closed in pass 018. |
| F-036 | 017 | fixed | Closed in pass 018. |
| F-037 | 017 | fixed | Closed in pass 018. |
| F-038 | 018 | withdrawn | Withdrawn in pass 019, re-raised as F-040. |
| F-039 | 018 | withdrawn | Withdrawn in pass 019, re-raised as F-041. |
| F-040 | 019 | withdrawn | Withdrawn in pass 020, re-raised as F-048. |
| F-041 | 019 | withdrawn | Withdrawn in pass 020, re-raised as F-049. |
| F-042 | 019 | withdrawn | Withdrawn in pass 020, re-raised as F-050. |
| F-043 | 019 | withdrawn | Withdrawn in pass 020, re-raised as F-051. |
| F-044 | 020 | withdrawn | Closed in pass 021 (overtaken by execution). |
| F-045 | 020 | withdrawn | Closed in pass 021 (addressed in the evidence). |
| F-046 | 020 | fixed | Closed in pass 021. |
| F-047 | 020 | fixed | Closed in pass 021. Now carried out: T-024, merged as 3d1aca6, revived the shadowed test, and it passes (see Observations). |
| F-048 | 020 | withdrawn | Closed in pass 021, folded into F-052. |
| F-049 | 020 | withdrawn | Closed in pass 021, re-raised as part (1) of F-056. |
| F-050 | 020 | withdrawn | Closed in pass 021, part re-raised as part (2) of F-056. |
| F-051 | 020 | withdrawn | Closed in pass 021, re-raised as part (3) of F-056. |
| F-052 | 021 | withdrawn | Mostly addressed. TASK-012 Status now records AC4 as "met with notes" with the reason, and TASK-013 Constraints gives a rule for the sender clause, routed to komy as data-owner with a fallback to the lead. The rest is re-raised as F-057: the rule's incomplete reason, how komy's decision is recorded, the restart clause, and S6 and the day-8 rule. |
| F-053 | 021 | withdrawn | Packet text unchanged. T-024 kept inside all three edges by its own plan. Re-raised as F-058 for future follow-ups. |
| F-054 | 021 | fixed | (a) The cause is now "likely ... (not confirmed on the copy)". (b) A per-container 0 counts only together with the journal total, which is always taken and recorded. (c) The inspection-day snapshot and backup list is in Status and In-scope, and a snapshot made in the window is S4. The syslog rotation note (deviation 2) is in the evidence handover, and the requested change did not ask for it. |
| F-055 | 021 | fixed | Q-093 is marked answered in the uncertainties list ("Yes, updated by hand (Recommended)", user-turn:2026-12-08-q093). The MANIFEST.md Q-093 row is "answered" with the same words and receipt. |
| F-056 | 021 | withdrawn | Packet text unchanged in all three parts. Re-raised as F-059. |

VERDICT: READY WITH ACCEPTED RISKS
