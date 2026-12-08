# Review - readiness pass 020

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: readiness
Pass: 020
Reviewer-role: independent-challenger
Fresh-context: yes
Candidate: baselines/handoff/v021
Candidate-hash: sha256:7a2ab5feceb754bb8170b697b458da2ca091220118baf83ef6abe76bc43f9a57
Repository: /home/user/nakuru-poultry-platform (read-only), Base-sha ead8dee2399bec3b2f54e8ddb97a2b842336e3f1
Inputs: the frozen candidate .discovery/I-001/baselines/handoff/v021/ (MANIFEST.md and artifacts/07-execution-handoff.md read in full; DEC-005.md listed with its hash, unchanged from v020 by role). Other inputs: the charter .discovery/_toolkit/roles/independent-challenger.md, CLAUDE.md, and these parts of .discovery/I-001/MANIFEST.md: Status, Base-sha, the Baselines rows handoff/v020 and v021, the Risks rows RISK-013 and RISK-102, and the gate history rows for the v020 export and rejection. I read reviews/readiness-019.md, whose closure table carries passes 001 to 018. To see what changed, I compared the candidate line by line with the frozen previous packet, baselines/handoff/v020/artifacts/07-execution-handoff.md. To check the drift and status claims I read the building records .agent-pipeline/tasks/T-022.md (in full) and T-023.md (header, criteria, scope, decisions log), .agent-pipeline/logs/T-022/sitting.md, the T-022 guide steps 8 to 10 (.agent-pipeline/logs/T-022/tester-1/guide.md), .agent-pipeline/logs/T-023/senior-dev-3.patch and .agent-pipeline/logs/T-023/tester-2-run.md sections 2 to 5. In the clone I read .git/HEAD, refs/heads/main and refs/remotes/origin/main (all ead8dee2399bec3b2f54e8ddb97a2b842336e3f1, HEAD on main) and tests/test_log_limits_deploy.py at the working tree. I had no shell, so I did not recompute the hash, run `git diff`, `git log` or `pex.sh check-drift`. The changed-path list and the "105 added, 0 removed" count rest on the tester's recorded `git diff --name-status/--stat 5f8cca0 HEAD` and on the reviewed patch, whose added lines I counted (8 + 1 + 96 = 105, no removed line). The MANIFEST.md row handoff/v021 (state: candidate) shows the reviewed aggregate hash, and MANIFEST.md "Base-sha" equals the packet's. The dispatch held the task, the slicer's flag on tests/test_log_limits_deploy.py, and format rules. It held no drafts, author reasoning or discussion summary. I treated the slicer's flag as a question to answer, not as evidence.
Verdict: READY WITH ACCEPTED RISKS
Residual-risks: RISK-013, RISK-102

## Findings

### F-044 - [medium] The resume order lets the redeploy perform the first working forced rotation before the AC3 "just before" listing and before the finding-1 "before" ownership listing
- Where: TASK-012 Status ("The sitting resumes with a redeploy of main at ead8dee, so the containers restart again, then repeats the deploy check (step 9) and the host step with its 'just before' and 'just after' listings (step 10) ... At the repeated host step the tester also observes ... finding 1, owner and mode of the four logs before and after a forced rotation"); TASK-012 AC3; TASK-011 Status ("update.sh now applies the host settings before the build and the clean-up after the services start (SKIP_HOST=1 skips both)").
- Problem: The redeploy route the sitting uses (guide step 8: `git pull ... && SKIP_PULL=1 bash deploy/server/update.sh`) runs `apply-host.sh settings` and `apply-host.sh cleanup` itself. Until ead8dee the clean-up's forced rotation was refused on this host, so no real forced rotation has happened there yet. After the fix, the first one that works may now happen inside the redeploy, before step 10a. Then: (1) AC3's "just before / just after" comparison of the other /var/log files covers only a later run, not the first run that actually rotated. That is the run whose side effects AC3 (readiness-017 F-037) exists to catch, for example through the shared postrotate HUP or the new `su root syslog` line. (2) T-023's finding 1 needs owner and mode of the four logs "before and after a forced rotation". If the first rotation happens in the redeploy, the "before" is lost, because step 4's listing may not hold owner and group. The packet says step 4 "stays the before-any-change record" but does not say AC3 compares against it. Readiness-019 noted the general pattern as an observation. It is now concrete, because the fix changes what the redeploy's clean-up does.
- Why it matters: AC3 could pass on a run that proves nothing about the first rotation, and finding 1 could not be judged. It does not block. The building team can fix the order without a business or architecture decision, and S4 and the stop rules still catch a missing or rotated file.
- Requested change: Make the resume note fix the order. Either redeploy with SKIP_HOST=1 so the explicit host step at step 10 is the first run with the fix, or take the 10a listing and the finding-1 ownership listing before the redeploy. Alternatively, state that AC3's "before" for the resumed sitting is step 4's listing, with growth allowed.

### F-045 - [low] "Nothing was deleted" is not supported by the record and is very likely wrong for the step-8 clean-up
- Where: TASK-012 Status ("It paused at step 10d (forced rotation refused; the 'just after' listing of 10c was not taken; nothing was deleted)").
- Problem: T-022's decisions log says the deploy to 5f8cca0 printed "Updated." and that host step 10b ran clean ("removed 0 copies, 0 containers"). Both the step-8 deploy (update.sh) and 10b ran the clean-up. By "Stores in scope (CON-006)" the clean-up vacuums the journal to 5 days and deletes rotated copies that hold lines older than 5 days. Step 4 recorded the journal's oldest entry as 2026-11-21 and syslog.2.gz and kern.log.2.gz with lines from October. The step-8 deploy's clean-up output is not in the relay record (sitting.md stops at step 4). 10b's "removed 0 copies" fits the step-8 run having already removed them. The T-022 line "nothing deleted" reads as "nothing was deleted after the stop". The packet copies it in a way that says the sitting deleted nothing.
- Why it matters: The record decides what TASK-012's evidence must show (Documentation: "commit before and after", the inventory) and what AC3's "0 entries older than 6 days" is measured against. A reader may believe that the over-age content is still present and is removed only at the resumed step. Low, because the deletion is the approved one.
- Requested change: State what step 8's clean-up printed, or say that it is not recorded, and limit "nothing was deleted" to what happened after the 10d stop. Ask the tester to add the step-8 and 10b clean-up outputs to the relay record.

### F-046 - [low] Prohibited-paths (1) was breached literally under v020, and v021 explains it in the drift text instead of fixing the rule for the follow-ups S7 now invites
- Where: Packet "Prohibited-paths" (1) ("every file under tests/ at Base-sha ... (new test files may be added; no existing test may change)"); "Drift assessment (5f8cca0 to ead8dee)", last paragraph ("tests/test_log_limits_deploy.py existed at 5f8cca0, but it is TASK-011's own new test file ..."); Clean-tree-policy ("TASK-011's criteria, and those of its follow-up T-023, compared against 5c2df1c"); S7 ("Further fixes of that kind ... made as TASK-011 follow-ups inside TASK-011's allowed paths, are the expected drift").
- Problem (answering the slicer's own flag): T-023 was built under v020. Its Constraints say "Stay inside TASK-011's allowed paths and the packet's Prohibited-paths". v020's Base-sha was 5f8cca0, and tests/test_log_limits_deploy.py existed there. Read literally, (1) made that file a prohibited path, and T-023 changed it. v020's Clean-tree-policy said only that "TASK-011's criteria" are compared against 5c2df1c. Prohibited-paths (1) is a packet-level rule tied to "Base-sha", not a TASK-011 criterion, and v020 did not mention follow-ups at all. So against v020 as written this was a deviation. v021 now justifies it in hindsight. Against the base TASK-011 was built on (5c2df1c), there is no breach. The file did not exist there, and TASK-011 AC6 ("no file under tests/ that exists at Base-sha", Base-sha meaning 5c2df1c) still holds. The second clause, "no existing test may change", also holds. The patch only appends tests and adds `import pytest`, there are 0 removed lines, and every function from 5f8cca0 is intact in the clone. CON-001's purpose, that tests passing at the base still pass unchanged, is therefore met. komy approved T-023's spec, whose "Files in scope" named this file. That is a human decision recorded in the building record, though it was not routed through the lead as a packet exception. My judgment: this is a literal breach without substance, not a CON-001 breach. The rule still needs fixing. In v021, (1) is tied to Base-sha ead8dee, so the next follow-up that S7 explicitly expects would breach it again if it touches tests/test_log_limits_deploy.py, tests/test_log_cleanup.py or tests/test_log_age_job.py. The drift text's rule ("compared against 5c2df1c") is not in Prohibited-paths, where a builder looks.
- Why it matters: A builder reading (1) as written would either stop (S1) on a legitimate follow-up or breach the rule again silently. Change control says execution never absorbs such changes silently.
- Requested change: Add an explicit exception to Prohibited-paths (1) for TASK-011 follow-ups. TASK-011's three own test files may gain new tests. Test functions that existed in them at 5f8cca0 stay unchanged unless komy decides otherwise through the lead. Every other file under tests/ is judged against 5c2df1c for follow-ups and against Base-sha for TASK-012 and TASK-013. Record that T-023's edit was a deviation under v020, accepted by the owner's spec approval.

### F-047 - [low] A TASK-011 static test is silently shadowed, so part of AC2 is not run (found while checking F-046; not caused by T-023)
- Where: clone tests/test_log_limits_deploy.py at ead8dee, line 123 `def test_the_daily_run_rotates_then_vacuums_then_writes_the_status():` and line 237 `def test_the_daily_run_rotates_then_vacuums_then_writes_the_status(tmp_path):`. Both come from TASK-011 (T-023 appended only after line 320). Packet TASK-011 Status ("tester AC1 to AC7 met") and AC2.
- Problem: Two module-level functions share one name, so Python keeps only the second, and pytest collects only the run-based test. The static checks in the first never run: one vacuum only, the service `ExecStart`, and the timer's daily `OnCalendar ... UTC` and `WantedBy=timers.target`. AC2's "a daily timer" is then covered only by the hosted-copy checks in TASK-012 AC2 and TASK-013 AC2, not by a build test.
- Why it matters: Small, because the run-based test covers rotate-before-vacuum and TASK-012 and TASK-013 check the timer on the real host. But the "AC2 met" claim is partly unsupported. Fixing it means renaming an existing test function, which Prohibited-paths (1) forbids under any reading. That links this finding to F-046.
- Requested change: Record it as a known TASK-011 gap. Say whether a follow-up may rename the first function, which would be an owner decision under the F-046 exception, or leave it, with the timer covered by TASK-012 AC2.

### F-048 - [low] A plain hash prefix of the sending address does not keep that address out of the evidence (F-040 raised again, unchanged in v021)
- Where: S6; "Day-0 markers and the day-8 rule" ("recorded only as a hash prefix"); TASK-012 Constraints and AC4; TASK-013 AC1.
- Problem: The text is the same as v020. The building team has handled it on its own. komy chose (T-022 Q3) that the visits are sent from the cloud AI session, and T-022's Constraints add a keyed hash as the fallback. S6 still names "komy's own" machine as a possible sender, and the packet still treats an unkeyed prefix as enough. If T-022 is replanned, for example after a restart of the 8 days, the packet is again the only rule.
- Why it matters: As in F-040. Non-blocking.
- Requested change: As in F-040. Write the building team's choice into the packet (cloud-session sender, or keyed hash with the key deleted after day 8).

### F-049 - [low] Taking the year from the file's modification time gives the wrong date for December lines read in January (F-041 raised again, unchanged in v021)
- Where: "Day-0 markers and the day-8 rule", store (c); TASK-013 AC1.
- Problem: The text is unchanged. T-022 carries the year rule as a constraint, but the packet does not. If the sitting resumes now, day 8 falls around 2026-12-16 or later, so the new-year case arises only if the window restarts after about 2026-12-23. Any later restart under Task order makes it more likely.
- Why it matters: As in F-041. Non-blocking.
- Requested change: As in F-041. Write the year rule that T-022 already uses into the packet.

### F-050 - [low] Where TASK-012 and TASK-013 evidence goes is still not stated, and the drift sentence about docs/evidence is still inaccurate (F-042 raised again, partly addressed)
- Where: "Drift assessment (5c2df1c to 5f8cca0)" ("Every path is inside TASK-011's allowed paths"; the list includes docs/evidence/I001-TASK-011-evidence.md); Prohibited-paths "Allowed" list (no docs/evidence/); S7; TASK-012 and TASK-013 Documentation.
- Problem: v021's S7 now treats TASK-011 follow-ups as expected drift. That covers the T-023 kind of change, but not an evidence-only merge. The building records disagree with each other. T-022's latest handoff says "evidence stays in claude30 logs so main does not move", while T-022's "Files in scope" still lists docs/evidence/I001-TASK-012-evidence.md "added by the lead's route (pull request)". The packet settles neither. The v020 drift sentence about docs/evidence/ is unchanged.
- Why it matters: As in F-042. An evidence pull request merged during the 8 days would set off S7 before TASK-013, and it is not covered by the new follow-up wording. Non-blocking, because S7 fails safe.
- Requested change: As in F-042. State where TASK-012 and TASK-013 evidence lives, and if it is docs/evidence/ on main, cover that in S7 and in the allowed paths. Correct the drift sentence.

### F-051 - [low] Items carried from T-021 are still only named; the T-023 items are now stated (F-043 raised again, narrowed)
- Where: TASK-011 Status ("T-021 carries review finding 9 (real-host behaviours) and the partial-rewrite note on logrotate files to TASK-012's guided sitting"); TASK-012 Status.
- Problem: v021 now states T-023's real-server checks (findings 1, 2, 4 and 8, with their pass results) and routes a bad result to the lead as a TASK-011 defect. That answers most of F-043. T-021 finding 9's other parts are still only named in the packet: (a) removing exited containers removes no volume, and (c) the partial-rewrite case. Their pass results live only in T-022's Constraints and the guide. The packet also still does not say whether the rewrite of the host's own logrotate files (for example "Rewrote the entries for the four logs in /etc/logrotate.d/rsyslog") may change rotation settings of logs outside store (c). That is a Q-094 boundary.
- Why it matters: Reduced from medium to low. The building record and the guide now carry these items with stop rules, and S2, S4 and S8 route a scope change back. The packet still depends on outside records for a Q-094 boundary.
- Requested change: List 9(a) and 9(c) next to the T-023 items, with their pass results. Add one sentence: the rewrite may only remove the four logs' names from other logrotate files and must leave every other log's rotation settings unchanged, or else S2 or S4 applies.

## Residual risks named (explanation of the Residual-risks line)
- RISK-013 (logs keep reader addresses longer than 7 days; the hosting company's own logs are accepted with honest disclosure). Acceptance owner: komy, as risk-owner. MANIFEST.md Risks row: receipt user-turn:2026-11-29 ("Accept RISK-001, ..., RISK-013, ..."), digest sha256:ba84c64a....
- RISK-102 (a log store we control keeps reader addresses beyond 7 days because the timer or settings stop working, or a production host cannot provide time-limited deletion). Acceptance owner: komy, as risk-owner. MANIFEST.md Risks row: Wording "Accept RISK-102", Receipt user-turn:2026-12-08/Accept RISK-102, digest sha256:4e5b40e8... unchanged.
- This review names these risks. It accepts none and approves nothing, including T-023's deviation in F-046. The handoff decision remains komy's.

## Observations (not findings)
- Packet-only drift: confirmed as far as I could check without a shell. The changed paths are exactly the three T-023 files: deploy/server/host/nakuru-logs.logrotate (+1, `su root syslog`), deploy/server/host/apply-host.sh (+8, the getent-guarded stripped install) and tests/test_log_limits_deploy.py (+96). There are 105 added lines and none removed, which matches the packet. clean_logs.py, reverse-host.sh, log-age.sh, compose.yaml, setup.sh, update.sh, the runbooks and every prohibited path except the F-046 point are untouched. The `su` line keeps ADR-005's mechanism (daily rotation keeping 5, the same four logs, rotation before vacuum, no other store). It changes who logrotate rotates as, and possibly the owner and mode of recreated logs. T-023's finding 1 covers that at the sitting. No approved outcome, constraint or interface is touched. HEAD, local main and origin/main are ead8dee, which equals the packet and MANIFEST.md "Base-sha". The lead should still run `pex.sh check-drift I-001` before export and before the sitting resumes.
- What changed from v020: Base-sha, Clean-tree-policy, the Repository table (a new row for 5f8cca0), a new drift assessment, Packet-watch (5), S7 (follow-ups as expected drift), TASK-011 Status (T-023 follow-up) and a new TASK-012 Status. Everything else is word for word the same, including Prohibited-paths, Build-test-constraints, S1 to S6 and S8 to S9, the Day-0 rule, the stores section, the Task order and every acceptance criterion of TASK-011 (AC1 to AC7), TASK-012 (AC1 to AC6) and TASK-013 (AC1 to AC4).
- TASK-012 status against T-022: it matches on the before-state (3d70a84 as the rollback, entry names and fingerprints, step-4 listings), Q-093 (updated by hand, no pause), the empty planner database at komy's choice, the deploy of 5f8cca0, the pause at 10d with 10c not taken, and komy's "Pause and fix first". T-022's own Status field reads "testing", owned by the lead, blocked since 2026-12-08. "In progress, paused" is a fair plain reading. The relay record sitting.md holds steps 1 to 4 only. Steps 5 to 10 exist only as T-022 decisions-log lines (see F-045). T-022's Goal and criteria still cite handoff v019. The guide's step 9 expects 5f8cca0, and both need updating to v021 and ead8dee before the sitting resumes. That is the building team's work, but the lead should check it.
- T-023 ran a third review round past its two-loop cap. komy accepted it ("Accept it, go to testing (Recommended)"), and the packet records that. This is a building-process matter and not a packet defect.
- Shape: 3 tasks with 7, 6 and 4 criteria. Each criterion has verification, environment, fixtures, tolerance, method and evidence owner. Blocking questions: none. There are no estimates. Repository, Target-branch and Base-sha are present.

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
| F-040 | 019 | withdrawn | Not fixed in the packet: the v021 text is unchanged and no risk was accepted for it. The building team settled it in T-022 (cloud-session sender, keyed-hash fallback). Withdrawn and raised again as F-048. |
| F-041 | 019 | withdrawn | Not fixed in the packet: the v021 text is unchanged and no risk was accepted for it. T-022 carries the year rule. Withdrawn and raised again as F-049. |
| F-042 | 019 | withdrawn | Partly addressed: S7 now covers TASK-011 follow-ups, but not evidence-only merges. The evidence location and the drift sentence are unchanged, and T-022 contradicts itself on it. Withdrawn and raised again as F-050. |
| F-043 | 019 | withdrawn | Mostly addressed: TASK-012 Status now states the T-023 real-server checks with pass results and routes failures to the lead. T-021 9(a), 9(c) and the Q-094 boundary of the rewrite are still only named. Withdrawn and raised again, narrowed to low, as F-051. |
