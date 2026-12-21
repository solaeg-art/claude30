# Review - readiness pass 043

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: readiness
Pass: 043
Reviewer-role: independent-challenger
Fresh-context: yes
Candidate: baselines/handoff/v050
Candidate-hash: sha256:e145bffe403db33dc05d4086ef81bd29187ad8ab5f24e4bfa7ef19e6c71b8117
Inputs: I read the whole of .discovery/I-002/baselines/handoff/v050/MANIFEST.md, artifacts/07-execution-handoff.md (528 lines) and artifacts/evidence/SRC-066.md. I checked the decision files by name and hash only. From .discovery/I-002/MANIFEST.md I read these rows: line 18 (Status), line 37 (Repository Base-sha), row 207 (handoff/v050 candidate, same hash as the dispatch), row 510 (Q-223, answered by komy as data-owner with its receipt), row 601 (RISK-213 accepted) and row 1121. I also read the charter, the REVIEW template, CLAUDE.md, .discovery/pex.config and reviews/readiness-042.md in full. A search matched .discovery/I-002/drafts/07-execution-handoff.md by file name only. I did not open it or use it. I have no shell, so I did not recompute any hash. I also did not check the execution repository, Base-sha e9ba68d, CI, the test-file line numbers, or which sessions have run in the cloud environment. The dispatch held no drafts or author reasoning. I did not use the session's memory notes.
Verdict: NOT READY
Residual-risks: not applicable while NOT READY. For the next pass, use the packet's own list (line 143). It now includes RISK-213, and each risk on it has an "accepted" row by komy in MANIFEST.

v050 deals with all seven findings from readiness-042. F-127 is settled by komy's own answer to Q-223 (a), recorded with its receipt in MANIFEST row 510. F-128 to F-131 and F-133 are fixed in the packet text. F-132 is fixed in MANIFEST line 37, which now reads e9ba68d. The rest of the packet is v049's apart from the parts marked "(v050)". I re-checked the arithmetic of the changed fixtures, and it holds.

One new finding blocks: **F-134 (medium)**. TASK-047 AC1 and S12 extend komy's Q-223 rule from "no building task" to "no other session" in this cloud environment while the key exists. Taken literally, that criterion has already failed. The pre-execution sessions that wrote v050 and that run this review are in that environment while the key is live. This review is one of them, if the packet's "this cloud environment" means the environment these sessions run in. A tester cannot mark AC1 without deciding whether those sessions count. One more finding, F-135 (low), does not block.

This review approves nothing and accepts no risk.

## What was checked and holds
- **Candidate and parents.** The bundle's parents are requirements v041, design v036 and delivery v018, and Previous is v049 (bundle MANIFEST lines 7 to 10). Each parent is approved with a receipt (packet lines 137 to 139). MANIFEST row 207 lists v050 as the candidate with the dispatch's hash.
- **Repository.** The repository, target branch `main` and Base-sha e9ba68d are present (lines 62 to 64). MANIFEST line 37 now holds the same Base-sha, so S7's drift check compares against the right base.
- **Shape.** There are nine tasks, with 6, 7, 7, 6, 7, 7, 4, 7 and 5 criteria, all within 1 to 7. Each criterion's VER appears in its task's Verification line. The blocking questions list is empty, and Q-223 is answered in MANIFEST. The packet gives no estimates. The only files it names are the shared files and test lines that ADR-015 and ADR-018 make contractual.
- **F-127 / Q-223.** K2, the TASK-047 Actor line, AC1, S12, Task order step 1 and the owner's standing rules all say the same three things: this environment is the closed spike copy; building waits until the run is done; and the secret's removal and the key's deletion are both recorded in `evidence/I002-TASK-047/key-record.md`. The Actor line no longer says the guiding session has "no access of its own".
- **F-128.** The packet now names the spike's subjects. The 10 criteria pictures are all subject 1. Up to 12 supplementary pictures cover subjects 2 and 3. TASK-050's texts and part names are bound byte for byte to TASK-047's recorded sha256 values (TASK-050 Delegated-choices and AC3). S15 stops the work, and sends it to a SPIKE-012 rerun, if they differ.
- **F-129.** The compression ladder (jpeg 80, 60, 40, 20, then webp 40) is set out, along with how the chosen value is picked, when S13 may be reported, and how the USD 2.60 self-stop is reported.
- **F-130.** TASK-051 AC1 now uses separate fixtures: one plan in 60 s or less, and two plans in 85 s or less. Two plans means 6 pictures through 3 slots, so 2 × 35 s + 15 s = 85 s.
- **F-131.** RISK-213 is in the residual list (line 143). MANIFEST row 601 records komy's acceptance.
- **F-133.** TASK-053 AC1 runs the heavier-picture fixture with call slots set to 1: 30 − 10 − 4 − 10 − 4 = 2 left, 28 recorded, and the remaining 2 released because they cannot cover a hold of 10. This matches TASK-051 AC4.

## Findings

### F-134 - [medium] TASK-047 AC1 and S12 forbid "any other session" in the key's environment, which the pre-execution sessions already break, so AC1 cannot be marked as written
- Where: 07-execution-handoff.md TASK-047 AC1 (line 233: "only TASK-047's run and its guiding session use the environment between the key's creation and its removal, and no building task, test copy or other session runs in it then"; tolerance "0 other sessions or copies in the environment while the key lived"; method "the list of sessions ... from creation to removal (lead's record, T-076 onward)"); S12 (line 162: "any building task ..., test copy or other session than TASK-047's run and its guide"); Task order step 1 (line 199: "no test copy or other session runs in this environment"); owner's standing rules (line 180: "nothing else runs in it"). Compare MANIFEST row 510: komy's answer (a) restricts only building ("no building starts until it is done").
- Problem: The key was created during T-076 (K2). Since then, the pre-execution sessions have run in "this cloud environment". These include the rework that produced v049 and v050, the Q-223 question itself, readiness-042, and this review. The Gate 6 authorization and the export will also run there before the key is removed. The packet's own words ("this cloud environment") identify the environment by where it was written. Under the literal AC1 and S12, each of those sessions is an "other session", so the tolerance "0 other sessions" has already failed before execution starts. The other reading is that pre-execution sessions do not count, but the packet does not say so. The tester must choose a reading, and so must the lead when keeping the record the method relies on. The extra strictness also goes beyond komy's recorded answer, which covers building tasks only.
- Why it matters: AC1 is the key guard on a sensitive task (VER-205). As written it either fails on facts that already hold, which would trigger S12 and stop the slice for no real exposure, or it is quietly read more narrowly than it says. Either way, the evidence owner cannot mark it pass or fail from the criterion alone. I cannot see the environment myself. If the pre-execution sessions in fact ran in a different cloud environment, the lead can show that and this finding is withdrawn.
- Requested change: State exactly which sessions may use the environment while the key is live, consistent with komy's Q-223 answer. For example: TASK-047's run, its guide, and the named pre-execution lead and reviewer sessions, none of which sends a request to `api.openai.com`. Make AC1's tolerance and method check that list, not "0 other sessions". Align S12, Task order step 1 and the owner's standing rule with it. If the lead reads komy's answer as forbidding the pre-execution sessions too, that is komy's to confirm as data-owner. The packet should not assume it.

### F-135 - [low] The ladder's rounds leave unstated which round's pictures AC4, AC5 and AC6 judge, and when the supplementary pictures run relative to the USD 2.60 stop
- Where: TASK-047 In-scope (line 217: "each round all 10 criteria pictures again, at most 5 rounds"; "up to 12 supplementary pictures ... at the chosen round's setting"); AC3 to AC6 (lines 235 to 238: "the 10 pictures", "each of the 5 Swahili pictures"); Constraints (line 221: the self-stop at USD 2.60); S15 (line 165).
- Problem: Each ladder round makes 10 new pictures, so a run that goes past round 1 has up to 50 criteria pictures. AC4 (spelling), AC5 (the RISK-227 share komy judges at K3) and AC6 (tokens, cost and the highest-cost basis of the K9 hold) each refer to "the 10 pictures" without saying which round's ten. The candidates are the chosen round's ten or all rounds. Separately, the supplementary pictures run only after the ladder ends ("the chosen round's setting"). Consider a run that goes deep into the ladder. At around the USD 0.043 to 0.05 a picture implied by the placeholder hold and the 1,650-token line, five rounds cost about USD 2.15 to 2.50. That leaves too little under the USD 2.60 stop for all 12 supplementary pictures. Any subject 2 or 3 text that never gets recorded then makes S15 stop TASK-050, which is predictable but unstated.
- Why it matters: komy's K3 and K9 answers depend on which pictures are counted. The tester has to guess, and the K9 hold could be taken from a different set of pictures than komy assumes. The budget interaction is unlikely, since round 1 probably fits, and it ends in a stop rather than a guess, so it does not block.
- Requested change: Say which round's pictures AC4 to AC6 measure, or that they cover every round with the chosen round shown separately. Say what happens when the self-stop leaves supplementary subjects unmeasured. The options are: run them before further rungs, accept S15 at TASK-050, or treat it as a K-point for komy.

### Observations (builder or lead settles; not findings)
- O-33. (carries O-30) Lines 10 and 31 still call the packet a "Draft for the next handoff freeze". The frozen text is v050.
- O-34. (carries O-31) TASK-051 AC4 still holds about a dozen separate behaviours. The tester may want to record each clause on its own row in the evidence.
- O-35. (carries O-32) Whether komy's standing approval of 2026-12-21 covers the Gate 6 authorization itself is a human question (line 134's last sentence). It is not a readiness finding.
- O-36. Under Q-167, if Swahili labels fail and pictures switch to English, the Swahili part-name wording entries that S15 binds to TASK-047's labels become unused. Nothing breaks. The lead may just want to tell komy before the K5 reading.

## Closure of earlier findings
> Closures for F-001 to F-126 stand as readiness-042 recorded them; v050
> changes nothing they rest on.

| Finding | Pass | Closure | Note |
| --- | --- | --- | --- |
| F-001 | 001 | fixed | As readiness-042 recorded. |
| F-002 | 001 | fixed | As readiness-042 recorded. |
| F-003 | 001 | fixed | As readiness-042 recorded. |
| F-004 | 001 | fixed | As readiness-042 recorded. |
| F-005 | 001 | fixed | As readiness-042 recorded. |
| F-006 | 001 | fixed | As readiness-042 recorded. |
| F-007 | 001 | fixed | As readiness-042 recorded. |
| F-008 | 001 | fixed | As readiness-042 recorded. |
| F-009 | 001 | fixed | As readiness-042 recorded. |
| F-010 | 002 | fixed | As readiness-042 recorded. |
| F-011 | 003 | fixed | As readiness-042 recorded. |
| F-012 | 003 | fixed | As readiness-042 recorded. |
| F-013 | 004 | fixed | As readiness-042 recorded. |
| F-014 | 004 | fixed | Q-097 in prose (line 118). |
| F-015 | 005 | withdrawn | As readiness-042 recorded. |
| F-016 | 005 | withdrawn | As readiness-042 recorded. |
| F-017 | 006 | fixed | As readiness-042 recorded. |
| F-018 | 006 | fixed | As readiness-042 recorded. |
| F-019 | 007 | fixed | As readiness-042 recorded. |
| F-020 | 007 | fixed | As readiness-042 recorded. |
| F-021 | 007 | fixed | As readiness-042 recorded. |
| F-022 | 008 | withdrawn | As readiness-042 recorded. |
| F-023 | 009 | withdrawn | As readiness-042 recorded. |
| F-024 | 010 | withdrawn | As readiness-042 recorded. |
| F-025 | 010 | fixed | As readiness-042 recorded. |
| F-026 | 011 | fixed | As readiness-042 recorded. |
| F-027 | 012 | fixed | As readiness-042 recorded. |
| F-028 | 012 | fixed | As readiness-042 recorded. |
| F-029 | 013 | fixed | As readiness-042 recorded. |
| F-030 | 013 | fixed | As readiness-042 recorded. |
| F-031 | 013 | fixed | As readiness-042 recorded. |
| F-032 | 013 | fixed | As readiness-042 recorded. |
| F-033 | 014 | fixed | As readiness-042 recorded. |
| F-034 | 014 | fixed | As readiness-042 recorded. |
| F-035 | 014 | fixed | As readiness-042 recorded. |
| F-036 | 015 | fixed | As readiness-042 recorded. |
| F-037 | 015 | fixed | As readiness-042 recorded. |
| F-038 | 015 | fixed | As readiness-042 recorded. |
| F-039 | 016 | withdrawn | As readiness-042 recorded. |
| F-040 | 016 | withdrawn | As readiness-042 recorded. |
| F-041 | 017 | fixed | As readiness-042 recorded. |
| F-042 | 017 | fixed | As readiness-042 recorded. |
| F-043 | 017 | fixed | As readiness-042 recorded. |
| F-044 | 017 | fixed | As readiness-042 recorded. |
| F-045 | 017 | fixed | As readiness-042 recorded. |
| F-046 | 017 | fixed | S5 carried (line 155). |
| F-047 | 017 | fixed | As readiness-042 recorded. |
| F-048 | 017 | fixed | As readiness-042 recorded. |
| F-049 | 018 | fixed | As readiness-042 recorded. |
| F-050 | 018 | withdrawn | As readiness-042 recorded. |
| F-051 | 018 | withdrawn | As readiness-042 recorded. |
| F-052 | 018 | withdrawn | As readiness-042 recorded. |
| F-053 | 018 | withdrawn | As readiness-042 recorded. |
| F-054 | 019 | fixed | As readiness-042 recorded. |
| F-055 | 019 | fixed | As readiness-042 recorded. |
| F-056 | 019 | fixed | As readiness-042 recorded. |
| F-057 | 019 | fixed | As readiness-042 recorded. |
| F-058 | 019 | fixed | As readiness-042 recorded. |
| F-059 | 019 | fixed | As readiness-042 recorded. |
| F-060 | 020 | fixed | As readiness-042 recorded. |
| F-061 | 020 | fixed | As readiness-042 recorded. |
| F-062 | 020 | fixed | As readiness-042 recorded. |
| F-063 | 020 | fixed | As readiness-042 recorded. |
| F-064 | 020 | fixed | As readiness-042 recorded. |
| F-065 | 020 | fixed | As readiness-042 recorded. |
| F-066 | 021 | fixed | As readiness-042 recorded. |
| F-067 | 021 | fixed | As readiness-042 recorded. |
| F-068 | 021 | fixed | As readiness-042 recorded. |
| F-069 | 022 | withdrawn | As readiness-042 recorded. |
| F-070 | 022 | withdrawn | As readiness-042 recorded. |
| F-071 | 023 | withdrawn | As readiness-042 recorded. |
| F-072 | 023 | fixed | As readiness-042 recorded. |
| F-073 | 023 | fixed | As readiness-042 recorded. |
| F-074 | 023 | fixed | As readiness-042 recorded. |
| F-075 | 023 | fixed | As readiness-042 recorded. |
| F-076 | 023 | fixed | As readiness-042 recorded. |
| F-077 | 023 | fixed | As readiness-042 recorded. |
| F-078 | 024 | fixed | As readiness-042 recorded. |
| F-079 | 024 | fixed | As readiness-042 recorded. |
| F-080 | 024 | fixed | As readiness-042 recorded. |
| F-081 | 024 | fixed | As readiness-042 recorded. |
| F-082 | 025 | fixed | As readiness-042 recorded. |
| F-083 | 025 | fixed | As readiness-042 recorded. |
| F-084 | 025 | fixed | As readiness-042 recorded. |
| F-085 | 025 | fixed | As readiness-042 recorded. |
| F-086 | 026 | fixed | As readiness-042 recorded. |
| F-087 | 026 | fixed | As readiness-042 recorded. |
| F-088 | 026 | fixed | As readiness-042 recorded. |
| F-089 | 027 | fixed | As readiness-042 recorded. |
| F-090 | 027 | fixed | As readiness-042 recorded. |
| F-091 | 027 | fixed | As readiness-042 recorded. |
| F-092 | 028 | withdrawn | As readiness-042 recorded. |
| F-093 | 028 | withdrawn | As readiness-042 recorded. |
| F-094 | 029 | withdrawn | As readiness-042 recorded. |
| F-095 | 029 | withdrawn | As readiness-042 recorded. |
| F-096 | 029 | withdrawn | As readiness-042 recorded. |
| F-097 | 030 | fixed | K8 answered for exactly this packet's lists (lines 134, 140). |
| F-098 | 030 | fixed | As readiness-042 recorded. |
| F-099 | 030 | fixed | As readiness-042 recorded. |
| F-100 | 030 | fixed | As readiness-042 recorded. |
| F-101 | 030 | fixed | As readiness-042 recorded. |
| F-102 | 030 | fixed | As readiness-042 recorded; the RISK-213 gap is now closed (F-131). |
| F-103 | 030 | fixed | As readiness-042 recorded. |
| F-104 | 032 | fixed | Hosted-copy hold restated (line 65), S11. |
| F-105 | 032 | fixed | As readiness-042 recorded. |
| F-106 | 032 | fixed | Delivery v018 cited with hash and approval (lines 60, 139). |
| F-107 | 032 | fixed | Allowance answered (K8, line 140). |
| F-108 | 034 | fixed | As readiness-042 recorded. |
| F-109 | 034 | fixed | As readiness-042 recorded. |
| F-110 | 038 | accepted-risk | As readiness-042 recorded; RISK-207 still listed (line 143). |
| F-111 | 038 | fixed | As readiness-042 recorded. |
| F-112 | 038 | fixed | As readiness-042 recorded. |
| F-113 | 038 | fixed | As readiness-042 recorded. |
| F-114 | 039 | fixed | As readiness-042 recorded. |
| F-115 | 039 | fixed | As readiness-042 recorded. |
| F-116 | 039 | fixed | As readiness-042 recorded. |
| F-117 | 039 | fixed | As readiness-042 recorded. |
| F-118 | 039 | fixed | As readiness-042 recorded. |
| F-119 | 039 | fixed | As readiness-042 recorded. |
| F-120 | 040 | withdrawn | As readiness-042 recorded. |
| F-121 | 040 | withdrawn | As readiness-042 recorded. |
| F-122 | 041 | withdrawn | As readiness-042 recorded (superseded by F-128, now fixed). |
| F-123 | 041 | withdrawn | As readiness-042 recorded (superseded by F-129, now fixed). |
| F-124 | 041 | withdrawn | As readiness-042 recorded (superseded by F-130, now fixed). |
| F-125 | 041 | withdrawn | As readiness-042 recorded (superseded by F-131, now fixed). |
| F-126 | 041 | withdrawn | As readiness-042 recorded (superseded by F-132, now fixed). |
| F-127 | 042 | fixed | komy chose Q-223 (a) as data-owner (MANIFEST row 510, receipt user-turn:2026-12-21/Trial first, then remove (Recommended)). The packet carries it in K2, the TASK-047 Actor line and AC1, S12, Task order 1 and the standing rules. The wording has been widened beyond komy's answer, which F-134 raises. |
| F-128 | 042 | fixed | Subjects named (TASK-047 In-scope); TASK-050 bound byte for byte via sha256 (Delegated-choices, AC3); S15 added. |
| F-129 | 042 | fixed | Ladder, choice rule, S13 condition and USD 2.60 reporting stated (In-scope, AC3). |
| F-130 | 042 | fixed | Separate fixtures, ≤ 60 s and ≤ 85 s (TASK-051 AC1). |
| F-131 | 042 | fixed | RISK-213 in the residual list (line 143); MANIFEST row 601 accepted. |
| F-132 | 042 | fixed | MANIFEST line 37 now e9ba68d. |
| F-133 | 042 | fixed | Call slots set to 1 in TASK-053 AC1; amounts check. |

Verdict: NOT READY
