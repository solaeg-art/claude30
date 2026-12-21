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
Candidate: baselines/handoff/v023
Candidate-hash: sha256:27cb336b7e10fb17bdf4ae1cd068e46fe6e7479a4e452c71b2ac74001e3e6b12
Repository: /home/user/nakuru-poultry-platform (read-only), Base-sha ead8dee2399bec3b2f54e8ddb97a2b842336e3f1
Inputs: the frozen candidate .discovery/I-001/baselines/handoff/v023/ (MANIFEST.md and artifacts/07-execution-handoff.md read in full; DEC-005.md listed with the same hash as in v022, 082bb3d0...). Other inputs: the charter .discovery/_toolkit/roles/independent-challenger.md, CLAUDE.md, and these lines of .discovery/I-001/MANIFEST.md: Status, Latest-handoff, Base-sha, Current-handoff, the Baselines rows handoff/v021 to v023, the v021 approval row, and the gate history rows for the v021 approval, export, rejection and the v023 freeze. I read reviews/readiness-020.md, whose closure table carries passes 001 to 019. To see what changed, I compared the candidate line by line with the frozen previous approved packet, baselines/handoff/v021/artifacts/07-execution-handoff.md. I read the v022 MANIFEST.md only (that candidate is "withdrawn", failed the format check; I did not review it). To check the TASK-012 facts I read the building record .agent-pipeline/tasks/T-022.md in full and evidence/I001-TASK-012/evidence.md in full. To check the TASK-013 note I read .agent-pipeline/logs/T-022/tester-1/scripts/host_inventory.py lines 110 to 184. To judge the exception I read tests/test_log_limits_deploy.py lines 110 to 259 in the clone and searched deploy/server/host/ for the strings the shadowed test asserts. I had no shell, so I did not recompute the hash or run `git diff`, `git log`, pytest or `pex.sh check-drift`. The MANIFEST.md row handoff/v023 (state: candidate) shows the reviewed aggregate hash, and MANIFEST.md "Base-sha" equals the packet's. The dispatch held the task, a summary of the four intended changes and format rules. It held no drafts, author reasoning or discussion summary. I treated the summary of changes as a list to check, not as evidence.
Verdict: READY WITH ACCEPTED RISKS
Residual-risks: RISK-013, RISK-102

## Findings

### F-052 - [medium] TASK-012 is recorded as done, but its AC4 sending-address record is missing ("NOT CAPTURED"), and TASK-013 AC1's sending-address clause cannot be judged as written
- Where: TASK-012 Status ("Status: done. ... evidence in `evidence/I001-TASK-012/evidence.md`"); TASK-012 AC4 ("the evidence records the run id's and the sending address's hash prefixes"); TASK-013 AC1 ("no sending address in any entry dated at or before the cut-off"); "Day-0 markers and the day-8 rule"; S6 ("only as a hash prefix"). Evidence: evidence.md AC4 table row "sending address | NOT CAPTURED", deviation 6, and the handover ("no sender prefix exists ... record NOT CAPTURED").
- Problem: The sitting never learned the sending address, so no prefix exists. T-022 ticks AC4 as "met with notes (sender not captured; journal total authoritative)". The packet says only "done" and does not mention this gap. TASK-013 AC1 is unchanged and still asks for a search for the sending address in entries dated at or before the cut-off. The evidence's handover tells the day-8 tester to "record NOT CAPTURED". That is the tester's own disposition, not a rule the packet sets or komy decided. A TASK-013 planner would have to choose how that clause passes: not applicable, vacuously met, or replaced by a broader search. That is a decision about the SPIKE-003 oracle, which the charter says the planner must not invent. S6 and the day-8 rule still describe an unkeyed hash prefix and "komy's own" machine (F-048 folded in here). The building team used a keyed hash and the cloud session instead.
- Why it matters: SPIKE-003's yes or no rests on TASK-013 AC1. If the sender clause is quietly treated as passed, the day-8 "yes" covers less than the packet says, and nobody decided that. It does not block the decision on v023. The F-047 follow-up's merge will fire S7 before TASK-013 (TASK-011 Status), so the next refresh can fix it before TASK-013 starts. If komy wants TASK-013 to run on v023 itself, treat this finding as blocking.
- Requested change: Record in TASK-012 Status that AC4 was met with this note (sending address not captured), and who ticked it. Give TASK-013 AC1 a rule for the sender clause that does not need the unknown address. For example, in the address-bearing stores, no internet address outside the documentation ranges in any entry dated at or before the cut-off. Such an entry would break the 6-day limit anyway. Or record komy's decision, as data-owner through the lead, that the clause does not apply to this window. Bring S6 and the day-8 rule into line with what was used (cloud-session sender, keyed hash with the key deleted after day 8) for any restart of the window.

### F-053 - [low] The Prohibited-paths (1) exception is narrow and safe in intent, but leaves three edges open
- Where: Prohibited-paths (1), the exception ("rename a test function when two functions in that file share a name, and may add new test functions to those files; no existing assertion may be weakened or removed, and every other existing test in them stays unchanged"); TASK-011 Status, planned follow-up; S1.
- Problem: The exception covers only TASK-011's own three test files and only renames of duplicate names, and it keeps every assertion. I judge it narrow and safe. Three edges remain. (a) It allows "new test functions", but not module-level additions that such tests can need: an import, a helper or a fixture. T-023 needed `import pytest`. Read literally, the next follow-up of that kind breaches (1) again. (b) It does not say that the renamed function's body stays byte-identical. "Every other existing test ... stays unchanged" leaves the renamed one open to edits that are not "weakening", for example "correcting" an assertion. (c) It does not say what happens if the revived test fails. It never ran at Base-sha, so S1 ("passes at Base-sha fails") does not literally apply. My reading of the clone suggests it will pass: log-age.sh has `journalctl --rotate` (line 16) before `journalctl --vacuum-time=5d` (line 17) before the status line (line 30), and only one `--vacuum`. The service has the ExecStart line, and the timer has `OnCalendar=*-*-* 00:30:00 UTC` and `WantedBy=timers.target`. I could not run it, though.
- Why it matters: Small. But each edge is a place where a builder either stops on a legitimate change or decides alone.
- Requested change: Allow imports, helpers and fixtures used only by added tests. State that the renamed function changes its name only. State that if the revived test fails, the builder stops and reports to the lead as a TASK-011 defect, as at step 10d, and neither edits the assertion nor changes deploy/server/ on its own.

### F-054 - [low] The TASK-013 note states an unconfirmed cause as fact, allows a read whose 0 cannot be told from a pass, and leaves out other day-8 items from the evidence
- Where: TASK-013 Status note ("The cause: the script read only each container's standard output ..."); evidence.md deviations 1, 2 and 3 and the handover; TASK-013 AC1 and its In-scope.
- Problem: (a) The evidence says the cause "was not confirmed on the copy". The packet states it as the cause. The code supports the packet's reading: host_inventory.py `run_code` returns only `proc.stdout` (line 123), and `container_lines` returns an empty list without the journal fallback when `docker logs -t` prints nothing on stdout (lines 174 to 175). It should still be labelled as a reading of the script. (b) Day 8 expects 0 in every container. A per-container read that silently fails also gives 0, so the first option ("read both channels") can pass without proving anything unless something checks that the read works. (c) Two items in the evidence matter for day 8 and are not in the packet. First, a snapshot of unknown origin was created at 17:35:40Z inside the run-to-cut-off window and was then deleted (deviation 3). No TASK-013 criterion lists snapshots again on inspection day, and a snapshot taken during the 8 days would keep the day-0 markers. Second, the run id sits in the active /var/log/syslog and is expected to rotate out (deviation 2).
- Why it matters: Low. The script always computes the journal total, the evidence handover carries (b) and (c), and S4 covers a snapshot kept longer than 7 days. But the packet is the contract TASK-013's planner reads first.
- Requested change: Call the cause "the likely cause, from the script". Require the journal total on day 8 in every case, with the per-container split as extra, or require a control line known to be in each container. Add that the inspection-day evidence lists the Droplet's snapshots and backups, and that any snapshot made in the window is S4.

### F-055 - [low] Q-093 is still listed as open while TASK-012 Status says it is answered
- Where: "Accepted non-blocking uncertainties", Q-093 ("open, non-blocking, data-owner, 'check at the next guided server sitting'"); TASK-012 Status ("Q-093 answered 'updated by hand'"); T-022 decisions log, lead closure ("(4) Q-093 recorded in pex after komy confirms the wording").
- Problem: The packet contradicts itself. The answer matches T-022 and the evidence: updated by hand, nothing pulls from GitHub, FETCH_HEAD 2026-12-06. But the uncertainty entry still reads as open, and MANIFEST.md does not yet record the answer.
- Why it matters: Low. A reader of the uncertainties list sees an open data-owner question that has been answered.
- Requested change: Mark Q-093 answered in the uncertainties list, with the source, once komy confirms the wording and pex records it.

### F-056 - [low] Rules still kept only in building records (remainder of F-049, F-050 and F-051)
- Where: "Day-0 markers and the day-8 rule", store (c) (year from the file's modification time); "Drift assessment (5c2df1c to 5f8cca0)" ("Every path is inside TASK-011's allowed paths", including docs/evidence/I001-TASK-011-evidence.md, while the Allowed list has no docs/evidence/); TASK-013 Documentation; TASK-011 Status (T-021 finding 9).
- Problem: (1) The year rule is unchanged in the packet. The evidence handover now states it in full, and day 8 (2026-12-16) avoids the new-year case unless the window restarts after about 2026-12-23. (2) The packet now says where TASK-012's evidence lives (in this planning repository), which removes the S7 concern in F-050. It still does not say where TASK-013's evidence goes, and the drift sentence about docs/evidence/ is still inaccurate. (3) T-021 9(a) and 9(c) are now observed at the sitting (evidence.md "T-021 carry-overs"). The Q-094 boundary sentence asked for in F-051 is still missing, and the evidence records that "the rotation settings of logs outside store (c) were not separately diffed".
- Why it matters: Each part is non-blocking. The building records carry (1) and (2), and S2 and S4 route any scope change in (3) back. They are listed so the next refresh can close them in one go.
- Requested change: Write the year rule into store (c). State TASK-013's evidence location and correct the drift sentence. Add the Q-094 sentence: the rewrite may only remove the four logs' names from other logrotate files and leaves every other log's rotation settings unchanged. Consider having day 8 diff those settings against the step-4 copy, if one exists.

## Residual risks named (explanation of the Residual-risks line)
- RISK-013 (logs keep reader addresses longer than 7 days; the hosting company's own logs are accepted with honest disclosure). Acceptance owner: komy, as risk-owner. MANIFEST.md Risks row: receipt user-turn:2026-11-29 ("Accept RISK-001, ..., RISK-013, ...").
- RISK-102 (a log store we control keeps reader addresses beyond 7 days because the timer or settings stop working, or a production host cannot provide time-limited deletion). Acceptance owner: komy, as risk-owner. Packet text unchanged: Wording "Accept RISK-102", Receipt user-turn:2026-12-08/Accept RISK-102, digest sha256:4e5b40e8... unchanged. The v021 approval row repeats "RISK-013 and RISK-102 stay accepted as before".
- This review names these risks. It accepts none and approves nothing, including the exception in Prohibited-paths (1) and the "met with notes" tick of TASK-012 AC4 (F-052). The handoff decision remains komy's.

## Observations (not findings)
- What changed from v021: exactly the four items in the dispatch, nothing else. (1) Prohibited-paths (1) gains the exception. (2) TASK-011 Status gains the planned follow-up paragraph. (3) TASK-012 Status starts with "done" and the record, and the v021 resume text follows unchanged, "kept as it was written". (4) TASK-013 gains a Status line (v021 had none) with the per-container note. Every other line is word for word the same as v021: header, Base-sha, Clean-tree-policy, Repository table, both drift assessments, uncertainties, approvals, S1 to S9, the Day-0 rule, the stores section, the tests section, the Task order, and every acceptance criterion: TASK-011 AC1 to AC7, TASK-012 AC1 to AC6, TASK-013 AC1 to AC4. Base-sha is unchanged (ead8dee), so this is packet-only with no new drift to assess.
- Exception against S1, CON-001 and TASK-011 AC6: a rename of a shadowed duplicate changes no test that passes at Base-sha. The second function keeps its name, and the first was never collected. AC6 compares against 5c2df1c, where the file did not exist. So the exception does not loosen CON-001's purpose. It is limited to three named files, to duplicate names and to additions, and it forbids weakening or removing assertions. I judge it narrow. The open edges are in F-053.
- TASK-012 facts against T-022 and the evidence. They match: T-022 status done, owner "—", lead closure 2026-12-08. The evidence is at evidence/I001-TASK-012/evidence.md and exists. Day 0 is 2026-12-08: run end 2026-12-08T17:26:31Z, which is 20:26 the same day in Nairobi. Day 8 is 2026-12-16 (Africa/Nairobi) or later. Q-093 is "updated by hand": no nakuru timer, service or cron, root crontab empty, FETCH_HEAD 2026-12-06. T-022's AC ledger shows AC1 and AC5 met, and AC2, AC3, AC4 and AC6 met with notes. The evidence review closed on reviewer-5's findings, and the lead fixed finding 10. The packet's "done" does not carry the notes (see F-052 for the one that matters to TASK-013). The evidence says it was written against packet v021, which is the TASK-012 contract v023 keeps unchanged.
- The kept v021 resume text describes a plan ("resumes with a redeploy ... then repeats ... step 10"). The sitting actually followed F-044's order: R1 listings before the redeploy, R2 with SKIP_HOST=1, the first working forced rotation at R6 (T-022 decisions log; evidence deviation 7). The kept text also still says "nothing was deleted" without the scope that evidence deviation 8 now gives. It is labelled historical, so I do not raise it again. A one-line pointer to deviations 7 and 8 would stop a reader taking it as what happened.
- Evidence notes, for the lead's own reading. The evidence also records an I-002 defect (planner models changed without a migration, deviation 4) and an empty planner database created at komy's choice (deviation 5). Both are routed to I-002. A planner fix deployed to the copy during the 8 days rebuilds the containers. The evidence handover and TASK-013 AC3 treat that as a reason to restart the window.
- The F-047 follow-up's merge to main changes only tests/ and does not have to reach the copy. If it is deployed to the copy in the window, TASK-013 AC3 lists it. It does not change deploy/server/, so by itself it does not restart the 8 days.
- Shape: 3 tasks with 7, 6 and 4 criteria. Each criterion has verification, environment, fixtures, tolerance, method and evidence owner. Blocking questions: none. There are no estimates. Repository, Target-branch and Base-sha are present. The lead should run `pex.sh check-drift I-001` before export and again before the follow-up's planning.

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
| F-044 | 020 | withdrawn | Overtaken by execution. The sitting took the before listings at R1, ahead of the redeploy, redeployed with SKIP_HOST=1, and the first working forced rotation came at R6, after the AC3 "just after" listing (T-022 decisions log; evidence deviation 7). The packet's resume text was not changed but is now labelled historical (see Observations). |
| F-045 | 020 | withdrawn | Addressed in the evidence, not the packet. Deviation 8 states that step 8's clean-up output is not recorded, names the three old copies gone by R1, and limits "nothing was deleted" to after the 10d stop, which is the change requested. The packet keeps the old phrase only in its historical block. |
| F-046 | 020 | fixed | Prohibited-paths (1) now carries an explicit exception for TASK-011 follow-ups, where a builder looks, limited to TASK-011's three test files. Remaining edges are raised as F-053. The record that T-023's edit was a deviation under v020 is not in the packet. The evidence's F-046 disposition records it, and I do not raise it again. |
| F-047 | 020 | fixed | TASK-011 Status records the shadowed test as a known gap, says which part of AC2 rests on TASK-012 AC2 and TASK-013 AC2 until fixed, and records komy's choice to fix it before TASK-013 under the new exception (T-022 decisions log, owner answers 2026-12-08). |
| F-048 | 020 | withdrawn | Packet text unchanged. The sitting used a keyed hash and the cloud session, and the sender was not captured. Folded into F-052, which covers the sender clause as a whole. |
| F-049 | 020 | withdrawn | Packet text unchanged. The evidence handover states the year rule. Raised again as part (1) of F-056. |
| F-050 | 020 | withdrawn | Mostly addressed: TASK-012's evidence location is now stated, outside main, so it no longer sets off S7. TASK-013's evidence location and the drift sentence are raised again as part (2) of F-056. |
| F-051 | 020 | withdrawn | T-021 9(a) and 9(c) were observed at the sitting (evidence "T-021 carry-overs"). The Q-094 boundary sentence is still missing and is raised again as part (3) of F-056. |

VERDICT: READY WITH ACCEPTED RISKS
