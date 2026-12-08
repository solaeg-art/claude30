# Review - readiness pass 019

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: readiness
Pass: 019
Reviewer-role: independent-challenger
Fresh-context: yes
Candidate: baselines/handoff/v020
Candidate-hash: sha256:aa142bd19d386f02665cc6523dabeef3627a0031111901974a229aeba559cb0d
Inputs: the frozen candidate .discovery/I-001/baselines/handoff/v020/ (MANIFEST.md, artifacts/07-execution-handoff.md and artifacts/decisions/DEC-005.md, each read in full). Other inputs: the charter .discovery/_toolkit/roles/independent-challenger.md, the review template .discovery/_toolkit/templates/initiative/REVIEW.md, CLAUDE.md, .discovery/pex.config, and these parts of .discovery/I-001/MANIFEST.md: Status, Base-sha, the Baselines rows handoff/v019 and v020, Questions Q-093 and Q-094, the Risks rows, and the gate history rows for the v019 export and rejection. I read reviews/readiness-018.md, whose closure table carries passes 001 to 017. To see what changed, I compared the candidate with the frozen previous packet, baselines/handoff/v019/artifacts/07-execution-handoff.md. The MANIFEST.md row handoff/v020 (state: candidate) shows the same aggregate hash as the one reviewed, and MANIFEST.md "Base-sha" is 5f8cca0712258096e496c0046a69db7067c165e4, which matches the packet. I had no shell, so I did not recompute the hash, run git or `pex.sh check-drift`, or open the execution repository or the building record T-021. The dispatch held only the task and format rules. It held no drafts, author reasoning or discussion summary.
Verdict: READY WITH ACCEPTED RISKS
Residual-risks: RISK-013, RISK-102

## Findings

### F-040 - [low] A plain hash prefix of the sending address does not keep that address out of the evidence (F-038 raised again, unchanged in v020)
- Where: baselines/handoff/v020/artifacts/07-execution-handoff.md: S6; "Day-0 markers and the day-8 rule" ("recorded only as a hash prefix"); TASK-012 Constraints, Documentation and AC4; TASK-013 AC1 and Documentation.
- Problem: The v020 text is the same as the v019 text that F-038 raised. A plain (unkeyed) hash prefix of an IPv4 address can be reversed by hashing all of the roughly 4 billion possible addresses. The packet still treats "hash prefix" as enough and still does not say how the hash is made. The v020 drift assessment now shows where task evidence ends up: TASK-011's evidence was committed as docs/evidence/I001-TASK-011-evidence.md and merged to main of the GitHub repository. If TASK-012 follows that example and komy's own machine sends the run (S6 allows that), his home address would reach GitHub in a form anyone could recover. That is personal data under pex.config `prohibited_content` and CON-004.
- Why it matters: TASK-012 is the next step, so the planner will hit this point straight away. It still does not block. The address belongs to the data-owner, CON-004 binds the building team, and a careful planner can pick a safe method without making a business decision.
- Requested change: As in F-038, do one of these: hash with a secret key (salt) that never enters evidence, a chat or the repository and is deleted after day 8; or require the sending machine to be the building session's cloud machine and not a person's; or limit the prefix so it cannot identify one address. Whichever you choose must still let the tester match the address on day 8.

### F-041 - [low] Taking the year from the file's modification time gives the wrong date for December lines read in January (F-039 raised again, unchanged in v020)
- Where: "Day-0 markers and the day-8 rule", store (c) ("with the year taken from the file's modification time"); TASK-013 AC1.
- Problem: The text is unchanged from v019. Traditional syslog lines carry no year. If day 0 is in late December and the file was last written in January, December lines get the next year's date. That puts them after the cut-off, so a leftover sending-address entry would wrongly count as not found. TASK-012 has not run yet. If it runs from mid-December, the 8-day window crosses the new year, so this case is now more likely than it was at pass 018.
- Why it matters: This error can only produce a false "yes", and only if deletion has already failed. The case is narrow, so it does not block.
- Requested change: As in F-039, add a rule for the new-year case. For example, if the derived date is later than the file's modification time, use the previous year. Or treat any line whose year is uncertain as undated, so it counts as found.

### F-042 - [low] Where TASK-012 and TASK-013 evidence goes is not stated, and the TASK-011 example would set off S7 again before TASK-013
- Where: "Drift assessment (5c2df1c to 5f8cca0)" (lists docs/evidence/I001-TASK-011-evidence.md and says "Every path is inside TASK-011's allowed paths"); Packet "Prohibited-paths" / "Allowed" list (docs/runbooks/ only, no docs/evidence/); S7 ("TASK-012 and TASK-013 change no code and merge nothing, so a check before TASK-013 should find main still at 5f8cca0"); TASK-012 and TASK-013 Documentation ("task evidence: ...").
- Problem: (1) docs/evidence/ is not in the allowed paths, so the drift assessment's statement that every changed path is allowed is not quite right. The path is harmless and not prohibited, but the statement is inaccurate. (2) The packet does not say where the TASK-012 and TASK-013 evidence is stored. The only example, TASK-011, committed its evidence to docs/evidence/ and merged it to main. If TASK-012's evidence is merged to main the same way, main moves off 5f8cca0. S7 then fires before TASK-013, and the packet goes back to readiness rework during the 8-day window. That is the same kind of loop that rejected v019. If the copy updates itself (Q-093), the merge also redeploys it during the window.
- Why it matters: The failure is safe, because S7 stops the work and nothing wrong ships. It does cost another freeze, review, approval and export loop, and it makes the window harder to keep clean. The planner should not have to guess where evidence goes.
- Requested change: Say where TASK-012 and TASK-013 evidence lives. Either it stays out of main until SLICE-002 is done (for example in the building record), or it goes under docs/evidence/ and S7 treats an evidence-only commit as expected drift. Add docs/evidence/ to the allowed paths if it is used, and correct the drift assessment's sentence.

### F-043 - [medium] Items that T-021 passed on to TASK-012 are named but not stated, and no TASK-012 criterion checks them
- Where: TASK-011 Status ("T-021 carries review finding 9 (real-host behaviours) and the partial-rewrite note on logrotate files to TASK-012's guided sitting, for its tester"); TASK-012 In-scope and AC2 to AC4.
- Problem: The packet says TASK-011's building record passes two open items to TASK-012's tester, but it does not say what they are. TASK-012's criteria do not mention them. A "partial-rewrite note on logrotate files" may affect Q-094's scope. On a stock Ubuntu host, syslog and kern.log share a logrotate file with auth.log and other logs that Q-094 leaves on the server's own settings. If the host step rewrites that shared file, those other logs' rotation settings may change. TASK-012 AC3 only checks that the step did not remove, shrink or rotate those files at that moment. No criterion in TASK-012 or TASK-013 checks that their rotation settings are unchanged afterwards. I could not read T-021, so I do not know what the note says. That is the point: the packet's reader cannot know either.
- Why it matters: The charter requires each task to trace to its verification and every applicable risk to be carried into the packet. As written, the TASK-012 planner must open an outside record and decide alone how to check these items and what result passes. If the note describes a change to settings outside store (c), it touches a decision komy made as architect (Q-094). That decision should not be left to the guided sitting. This does not block, for three reasons. The items are pointed to by an exact record. S2, S4 and S8 already send any mechanism or scope change back through the lead. Any later rotation of auth.log affects files that hold no reader addresses.
- Requested change: Briefly state the two carried items in the packet. Then either attach each to an existing TASK-012 criterion with a pass result, or add a check that the rotation settings of /var/log files outside store (c) are the same before and after the host step. If an item changes anything outside store (c), say so and route it to komy as architect before export.

## Residual risks named (explanation of the Residual-risks line)
- RISK-013 (logs keep reader addresses longer than 7 days; the hosting company's own logs are accepted with honest disclosure). Acceptance owner: komy, as risk-owner. The MANIFEST.md Risks row shows the 2026-11-29 receipt in his own words ("Accept RISK-001, ..., RISK-013, ...").
- RISK-102 (a log store we control keeps reader addresses beyond 7 days because the timer or settings stop working, or a production host cannot provide time-limited deletion). Acceptance owner: komy, as risk-owner. The MANIFEST.md Risks row shows Wording "Accept RISK-102" and Receipt user-turn:2026-12-08/Accept RISK-102, with risk digest sha256:4e5b40e8... unchanged.
- This review names these risks. It accepts none and approves nothing. The handoff decision remains komy's.

## Observations (not findings)
- What changed from v019: the packet is a packet-only refresh after this packet's own TASK-011 merge (pull request 21) set off S7 (MANIFEST.md gate history, 2026-12-08T14:22:26Z). Base-sha moved from 5c2df1c to 5f8cca0. A drift assessment lists 22 paths, and I counted 22 in the list. TASK-011 is marked done, with its criteria kept as the contract and still comparing against 5c2df1c. S7 now treats this packet's own merges as expected drift. Packet-watch items (4) and (5) are updated. TASK-012 and TASK-013 are word for word the same as in v019.
- Shape: there are 3 tasks with 7, 6 and 4 criteria. Each criterion has verification, environment, fixtures, tolerance, method and evidence owner. Blocking questions: none. Q-094 is answered. Q-093 and Q-051 stay non-blocking for the reasons the packet gives. There are no estimates. Repository, Target-branch (main) and Base-sha are present, and Base-sha equals MANIFEST.md "Base-sha". The lead should still run `pex.sh check-drift I-001` before export.
- update.sh now runs the host settings and the clean-up on every deployment unless SKIP_HOST=1. If the copy updates itself (Q-093), the step and its clean-up may already have run before TASK-012 AC1. In that case, AC3's before-and-after listing only proves that a second run changed nothing. The guiding session should record this rather than treat AC3 as having tested the first run. Clean-up runs during the 8 days repeat the timer's work. TASK-013 AC2 reads the timer's own run time, so they do not hide a timer failure.
- Observations from pass 018 that still apply: sending-address entries made before the scripted run count, which is consistent with the rule. The host's own nightly logrotate run may rotate auth.log during the step, and the cause should be recorded rather than the criterion reinterpreted.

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
| F-038 | 018 | withdrawn | Not fixed: the v020 text is unchanged and no risk was accepted for it. Withdrawn in this pass and raised again as F-040 against the new candidate, with the docs/evidence example added. |
| F-039 | 018 | withdrawn | Not fixed: the v020 text is unchanged and no risk was accepted for it. Withdrawn in this pass and raised again as F-041 against the new candidate. |
