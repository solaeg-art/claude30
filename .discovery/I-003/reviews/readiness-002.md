# Review - readiness pass 002

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: readiness
Pass: 002
Reviewer-role: independent-challenger
Fresh-context: yes
Candidate: baselines/handoff/v002
Candidate-hash: sha256:e5e4ecd7fc460de41155d672f9450693a7a2e28a065f8cf30c95fe2426c479a0
Inputs: .discovery/I-003/baselines/handoff/v002 (07-execution-handoff.md, decisions DEC-005, DEC-010, DEC-011, MANIFEST.md); approved parents requirements v015 (RISK-013), design v006 (search for emulator evidence), delivery v001 (06-delivery-map SLICE-001); .discovery/I-003/MANIFEST.md (Profile, Q-124 to Q-132, RISK-013, Latest-handoff); charter .discovery/_toolkit/roles/independent-challenger.md; template REVIEW.md; CLAUDE.md; prior review reviews/readiness-001.md; read-only look at /home/user/kenya-rentals/.git (HEAD, refs/heads/main, packed-refs). Background text that the coordinator session copied into the dispatch was not used. This reviewer has no shell, so it did not recompute the aggregate hash. The hash above is the one in the dispatch, and it matches the MANIFEST.md Latest-handoff entry for handoff v002.
Verdict: READY
Residual-risks: none

Checks that passed: the clone's HEAD is refs/heads/main = 3daa11d6b61ddcdbb0d0b2710a980313233c5462, and refs/remotes/origin/main is the same commit, so it equals the Base-sha. Target branch main is present. The blocking questions list is empty. Every blocking question raised for the rework (Q-126 to Q-132) is answered in MANIFEST.md with komy's receipt. Q-119 gates only TASK-004. Each task has 5 to 7 criteria and traces to SLICE-001, requirements and VER ids. Applicable decisions and ADRs are carried: DEC-010, DEC-011, ADR-004, ADR-006, CON-008, NFR-005, D12, Q-082, Q-115, Q-116 and Q-124 to Q-132. Out-of-scope is explicit. No source files or estimates are prescribed. The linked residual risks (RISK-013, RISK-017, RISK-018, RISK-104, RISK-111, RISK-123) are accepted in MANIFEST.md by komy as risk-owner. The lost-phone exposure is scoped under RISK-013 by komy's Q-131 answer, with stop condition S7. The arithmetic was rechecked: 9.69 m² and +4.2%; 29/30 = 96.7%; 27/30 = 90.0%; 28/30 = 93.3%; 19/20 = 95.0%; k = ceil(0.95 x 20) = 19; 10.50 against 10.00 is +5.00%. The fixture verdicts in TASK-003 AC3 to AC6 follow the counting rules. The new findings below are all low. Each has a stop condition (S5 or S6) or a conservative reading that needs no business decision, so none of them blocks the human decision.

## Findings

### F-010 - [low] All automated criteria assume an Android emulator runs in the cloud Linux session, with no evidence and no named fallback
- Where: 07-execution-handoff.md, Build-test-constraints; Task order; the Environment column of TASK-001 AC1 to AC6, TASK-002 AC1 to AC7 and TASK-003 AC1, AC2 and AC7
- Problem: every automated criterion needs an Android emulator. These include an ARCore-capable image with a virtual room, two emulator instances at once and a controlled clock. Neither the packet nor design v006 shows that such an emulator runs in the building team's cloud Linux sessions. Hardware acceleration may be missing there. S5 (a new outside service, such as a hosted device farm) and S6 cover the case only indirectly.
- Why it matters: if the emulator cannot run, execution may quietly swap the stated Method for plain unit tests at a module boundary, which would weaken the criteria.
- Requested change: record evidence that the emulator setup runs in the session, or say plainly that an emulator which cannot run is a stop-and-return (S5 or S6) and not a reason to change the method.

### F-011 - [low] The SPIKE-003 pass rule is weaker than DEC-011 (1) (b) at its edge, and it does not say whether the rounded distance is the one compared
- Where: "Counting rules for the two reports", SPIKE-003, the last three bullets; DEC-011 (1) (b); TASK-003 AC6
- Problem: DEC-011 needs a distance that "still rejects a phone 500 metres away". The packet passes a phone when D(phone) is below every counted away reading, and counted away readings are 500 m or more. So a D of, say, 505 m against away readings of 510 m or more passes under the packet's rule, but it would accept a phone 500 m away. Separately, the at-the-home distance is "shown rounded up to a whole metre". The pass bullet compares "that distance" with the away readings, and the packet does not say whether the rounded or the unrounded value is compared.
- Why it matters: in practice D will be tens of metres, so this is unlikely to bite. But the report would print PASS in a case where DEC-011's own wording gives fail, and a person cannot tell from the packet which value the comparison uses.
- Requested change: add "and below 500 m" to the pass rule, or record the product-owner's reading that the away readings are the only test. Then say which value, rounded or unrounded, is compared with the away readings.

### F-012 - [low] On the lister phone the 24-hour clock has no defined start, and what happens to an expired home is not stated
- Where: TASK-002 Outcome, In-scope and AC5; Q-129
- Problem: Q-129 deletes a reference "24 hours after the home's last reading". The lister phone records the reference but may take no readings, and with no network it cannot know when the other phones' last readings were taken. The packet does not say when the lister's clock starts. It also does not say whether a home whose reference has expired can still be finished, or whether its distance readings are simply never exported.
- Why it matters: a planner will probably pick a safe start, such as the later of the reference time and the phone's own last reading. That only ever means earlier deletion, so no data rule is broken. But the field instructions and AC5 need one stated rule, and a home that is lost to expiry costs field data with no warning to the person.
- Requested change: say that the clock runs on each phone from its own last reading on that home, or from when the reference was recorded if it took none. Then say whether an expired home can still be finished and exported, or is reported as left out.

### F-013 - [low] The one-phone check's single-phone branch has no observable output
- Where: TASK-004 AC2 ("or, with one phone only, records the reading flow as far as it goes")
- Problem: "as far as it goes" gives the tester no exact step or output to check. It is also unclear whether the lister phone may take the inside reading against its own reference in that case.
- Why it matters: the tester cannot tell whether a one-phone check passed, and the check exists to protect the field days.
- Requested change: state the exact steps and expected records when only one phone is available, or require two phones for the check.

## Closure of earlier findings
> One row per finding from every earlier pass. Closure is exactly one of fixed,
> withdrawn, disputed (the note answers the author's reason) or accepted-risk
> (the note cites the RISK-NNN a human accepted with pex.sh risk accept).

| Finding | Pass | Closure | Note |
| --- | --- | --- | --- |
| F-001 | 001 | fixed | Recorded AR sessions are removed. TASK-001 now uses the emulator's virtual room and made-up plane and position input, with no camera video, under komy's data-owner answer Q-126. Build-test-constraints and Task order match, and TASK-001 needs no phone or person. |
| F-002 | 001 | fixed | TASK-001 AC2 now has a tolerance of plus or minus 0.01 m² against the known 12.00 m² and says it checks display and recording only. "Cannot measure" is its own criterion (AC3). Accuracy is judged in the field (Q-126). |
| F-003 | 001 | fixed | The delegated choice is gone. One lister phone records each reference and the others check in against it (Q-127, product-owner). TASK-004 requires the same lister phone for every home. |
| F-004 | 001 | fixed | The inclusion rules are stated in the Counting rules under Q-128: fake-flagged readings left out, poor-accuracy readings kept, away readings under 500 m left out and redone, each phone judged on its own, lister readings not counted, and D defined as the k-th smallest. C-PASS away readings are now 520 to 620 m, and the C-RULES fixture tests the rules. |
| F-005 | 001 | fixed | The Q-129 deletion rules are in force: a reading's position is deleted once its distance is worked out (also on a mid-reading stop, AC3), the reference is deleted at "finish home" or after 24 hours (also after a crash or restart, AC5), and exports leave out unfinished homes (TASK-003 AC2). The "not a new risk" claim is removed. komy scoped the remaining exposure under the already-accepted RISK-013 (Q-131), with S7. The lister-clock detail is raised as F-012. |
| F-006 | 001 | fixed | Five AR support states are shown and recorded, each with its step (TASK-001 AC1). The Google account is limited to the two installs with no project data (Q-130), and S5 names it as the only account allowed. |
| F-007 | 001 | fixed | Exactly 5.0% counts as within (Q-128). Exactly 10.0% is not worse than 10% (Q-132). Unrounded values are compared, and 19 of 20 means at least 95% (Q-128). Boundary fixtures M-EDGE-95, M-EDGE-PASS and M-EDGE-FAIL are added in TASK-003 AC5. |
| F-008 | 001 | fixed | Clean-tree-policy cites Q-125 with its receipt, and MANIFEST.md records Q-125 as answered by komy. |
| F-009 | 001 | fixed | The History row now says the clone is shallow, with Base-sha as its boundary, and that the full remote history was not confirmed. Base-sha rests on the refs. |
