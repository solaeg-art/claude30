# Review - readiness pass 044

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: readiness
Pass: 044
Reviewer-role: independent-challenger
Fresh-context: yes
Candidate: baselines/handoff/v051
Candidate-hash: sha256:063d2fc0d941086006637a02358861a32e3fce37378b92ebc0c81a490d450aa5
Inputs: I read all of .discovery/I-002/baselines/handoff/v051/MANIFEST.md and artifacts/07-execution-handoff.md (530 lines). I checked the decision files and SRC-066 by name and hash only. From .discovery/I-002/MANIFEST.md I read these rows: line 13 (Status), line 37 (Base-sha), rows 207 and 208 (v050 withdrawn, v051 the candidate with the dispatch's hash), row 511 (Q-223, komy's answer as data-owner with its receipt), the risk rows for RISK-020, RISK-213, RISK-217, RISK-221, RISK-227 and RISK-228, and the workflow rows from 1107 to 1124. I also read the charter, CLAUDE.md, .discovery/pex.config and reviews/readiness-043.md in full, and searched the earlier readiness passes for how they wrote their verdict lines. I have no shell, so I did not recompute any hash. I did not check the execution repository, CI, the test-file line numbers, or which sessions have run in the cloud environment. The dispatch held no drafts or author reasoning. The session's memory index names standing approvals; I did not use them, because they do not bear on a readiness review.
Verdict: READY WITH ACCEPTED RISKS
Residual-risks: RISK-001, RISK-018, RISK-227, RISK-221, RISK-217, RISK-228, RISK-216, RISK-020, RISK-017, RISK-218, RISK-009, RISK-201, RISK-203, RISK-206, RISK-207, RISK-208, RISK-209, RISK-211, RISK-222, RISK-213

The Residual-risks entries are the packet's own list (line 145). Each one has an "accepted" row by komy as risk-owner in MANIFEST, and the reworded ones (RISK-020 for v041, RISK-217 and RISK-228 for v036) are accepted against their current wording. This review accepts none of them.

v051 fixes both findings from readiness-043. Its wording now matches komy's Q-223 answer, and it says which pictures each TASK-047 criterion judges. Apart from the parts marked "(v051)", the text is the same as v050. No finding blocks. One new low finding (F-136) and a few observations are listed below for the lead and the tester.

This review approves nothing and accepts no risk. The decision is komy's, or the lead's where komy's standing approval covers it.

## What was checked and holds
- **Candidate and parents.** The bundle's parents are requirements v041, design v036 and delivery v018, and Previous is v050 (bundle MANIFEST lines 7 to 10). Each parent is approved with a receipt (packet lines 139 to 141). MANIFEST row 208 lists v051 as the candidate with the dispatch's hash. Row 207 marks v050 as withdrawn.
- **Repository.** The repository, target branch `main` and Base-sha e9ba68d are present (lines 64 to 66). MANIFEST line 37 holds the same Base-sha.
- **Shape.** There are nine tasks, with 6, 7, 7, 6, 7, 7, 4, 7 and 5 criteria, all within 1 to 7. Each criterion's VER appears in its task's Verification line. The blocking questions list is empty, and Q-223 is answered (MANIFEST row 511). The packet gives no estimates. The only files it names are the shared files and test lines that ADR-015 and ADR-018 make contractual.
- **F-134 / Q-223.** komy's answer (a) says that no building starts until the trial is done, komy has removed the key from the cloud settings, and the key is deleted in OpenAI. v051 now says the same thing in five places: TASK-047 AC1, S12, Task order step 1, the owner's standing rule and the intro note. Building tasks TASK-048 to TASK-053, and any other copy that could send to OpenAI, are excluded until the removal and deletion are recorded. Planning, review and lead sessions that send nothing to OpenAI are named and allowed. The lead's one free GET /v1/models check is named as their only request. AC1's tolerance and method no longer count sessions. Instead they compare each building task's start time with the removal time in `key-record.md`, and compare komy's usage page with the spike's request log and the lead's check. A tester can mark AC1 from facts that can be recorded, and the sessions that have already run no longer fail it.
- **F-135.** TASK-047 In-scope now says:
  - AC4 and AC5 judge the chosen round's 10 criteria pictures. Supplementary and sunburst pictures are marked the same way but reported separately.
  - AC6's cost, token and billed-failure figures, and the highest-cost basis of the K9 hold, cover every recorded flare picture from every round plus the supplementary pictures. The sunburst picture is kept separate.
  - If the USD 2.60 stop leaves a supplementary subject unmade, the report names it, komy is told at sitting A, and S15 stops TASK-050 for that text until komy agrees to a rerun. TASK-050 AC3, which requires a recorded sha256 for every text, gives the same result, so the two do not conflict.
- **Arithmetic.** None of the changed lines carries a figure. The figures readiness-043 checked (TASK-051 AC1 at 85 s, TASK-053 AC1's heavier-picture fixture, TASK-049 AC2's fixture) are unchanged.

## Findings

### F-136 - [low] TASK-047 AC1 counts every OpenAI request, but its method can only see requests that cost money
- Where: 07-execution-handoff.md TASK-047 AC1 (line 235). The tolerance reads "every OpenAI request other than the spike's own and the lead's one free check recorded (expected 0)". The method reads "komy's OpenAI usage page for the spike project from creation to deletion compared with the spike's own request log and the lead's check". S12 (line 164) has the matching clause "any request reaches `api.openai.com` from it other than ...".
- Problem: The usage page shows usage that is billed. Free requests do not appear there. The lead's own GET /v1/models check is one example, and a refused or failed call can be another. So a second free or refused request from another session in the environment would not show up by this method. The tolerance promises that every request is recorded, but the method can only show the billed ones.
- Why it matters: The tester can still mark AC1, but they would be confirming "0 unexpected billed requests", which is narrower than the criterion says. The risk to data is small. A picture request carrying farm details is billed, so it would show up, and only made-up fixtures exist in this environment. That is why this does not block.
- Requested change: Do one of two things. Either name a record that also shows requests that cost nothing (for example, a request log for the spike project if OpenAI's console offers one, or the session proxy's own record if it keeps one), or narrow the tolerance and S12's clause to the requests the usage page can show, and state that limit in AC1.

### Observations (builder or lead settles; not findings)
- O-37. (carries O-33) Lines 10 and 33 still call the packet a "Draft for the next handoff freeze". The frozen text is v051.
- O-38. (carries O-34) TASK-051 AC4 still holds about a dozen separate behaviours. The tester may want to record each one on its own row in the evidence.
- O-39. (carries O-35) Whether komy's standing approval of 2026-12-21 covers the Gate 6 authorization itself is a question for a human (line 136, last sentence). It is not a readiness finding.
- O-40. (carries O-36) If the Swahili labels fail Q-167 and pictures switch to English, the Swahili part-name entries that S15 binds to TASK-047's labels go unused. The lead may want to tell komy this before the K5 reading.
- O-41. TASK-047 AC6's own row still says "for each of the 10 pictures", and its Fixtures column still says "the 10 flare pictures". The (v051) In-scope text widens the cost and hold basis to every recorded flare picture. The two do not contradict each other, because In-scope adds to AC6 and takes nothing away. Still, the tester should read AC6 together with In-scope.
- O-42. S12 excludes any "copy or session that could send to OpenAI". Every session in this environment technically could, because the proxy adds the key to its requests. The named exception for planning, review and lead sessions that send nothing settles this. The test that matters is what a session actually sends, not what it could send.
- O-43. If the USD 2.60 stop ends the ladder before any rung passes, there is no "chosen round" for AC4 and AC5 to judge. The packet already says no further paid request is made without komy (In-scope), so this would become a K7 stop routed to komy rather than a guess. F-129's fix covers it, so this is recorded only for the tester.

## Closure of earlier findings
> Closures for F-001 to F-133 stand as readiness-043 recorded them; v051
> changes nothing they rest on.

| Finding | Pass | Closure | Note |
| --- | --- | --- | --- |
| F-001 | 001 | fixed | As readiness-043 recorded. |
| F-002 | 001 | fixed | As readiness-043 recorded. |
| F-003 | 001 | fixed | As readiness-043 recorded. |
| F-004 | 001 | fixed | As readiness-043 recorded. |
| F-005 | 001 | fixed | As readiness-043 recorded. |
| F-006 | 001 | fixed | As readiness-043 recorded. |
| F-007 | 001 | fixed | As readiness-043 recorded. |
| F-008 | 001 | fixed | As readiness-043 recorded. |
| F-009 | 001 | fixed | As readiness-043 recorded. |
| F-010 | 002 | fixed | As readiness-043 recorded. |
| F-011 | 003 | fixed | As readiness-043 recorded. |
| F-012 | 003 | fixed | As readiness-043 recorded. |
| F-013 | 004 | fixed | As readiness-043 recorded. |
| F-014 | 004 | fixed | Q-097 in prose (line 120). |
| F-015 | 005 | withdrawn | As readiness-043 recorded. |
| F-016 | 005 | withdrawn | As readiness-043 recorded. |
| F-017 | 006 | fixed | As readiness-043 recorded. |
| F-018 | 006 | fixed | As readiness-043 recorded. |
| F-019 | 007 | fixed | As readiness-043 recorded. |
| F-020 | 007 | fixed | As readiness-043 recorded. |
| F-021 | 007 | fixed | As readiness-043 recorded. |
| F-022 | 008 | withdrawn | As readiness-043 recorded. |
| F-023 | 009 | withdrawn | As readiness-043 recorded. |
| F-024 | 010 | withdrawn | As readiness-043 recorded. |
| F-025 | 010 | fixed | As readiness-043 recorded. |
| F-026 | 011 | fixed | As readiness-043 recorded. |
| F-027 | 012 | fixed | As readiness-043 recorded. |
| F-028 | 012 | fixed | As readiness-043 recorded. |
| F-029 | 013 | fixed | As readiness-043 recorded. |
| F-030 | 013 | fixed | As readiness-043 recorded. |
| F-031 | 013 | fixed | As readiness-043 recorded. |
| F-032 | 013 | fixed | As readiness-043 recorded. |
| F-033 | 014 | fixed | As readiness-043 recorded. |
| F-034 | 014 | fixed | As readiness-043 recorded. |
| F-035 | 014 | fixed | As readiness-043 recorded. |
| F-036 | 015 | fixed | As readiness-043 recorded. |
| F-037 | 015 | fixed | As readiness-043 recorded. |
| F-038 | 015 | fixed | As readiness-043 recorded. |
| F-039 | 016 | withdrawn | As readiness-043 recorded. |
| F-040 | 016 | withdrawn | As readiness-043 recorded. |
| F-041 | 017 | fixed | As readiness-043 recorded. |
| F-042 | 017 | fixed | As readiness-043 recorded. |
| F-043 | 017 | fixed | As readiness-043 recorded. |
| F-044 | 017 | fixed | As readiness-043 recorded. |
| F-045 | 017 | fixed | As readiness-043 recorded. |
| F-046 | 017 | fixed | S5 carried (line 157). |
| F-047 | 017 | fixed | As readiness-043 recorded. |
| F-048 | 017 | fixed | As readiness-043 recorded. |
| F-049 | 018 | fixed | As readiness-043 recorded. |
| F-050 | 018 | withdrawn | As readiness-043 recorded. |
| F-051 | 018 | withdrawn | As readiness-043 recorded. |
| F-052 | 018 | withdrawn | As readiness-043 recorded. |
| F-053 | 018 | withdrawn | As readiness-043 recorded. |
| F-054 | 019 | fixed | As readiness-043 recorded. |
| F-055 | 019 | fixed | As readiness-043 recorded. |
| F-056 | 019 | fixed | As readiness-043 recorded. |
| F-057 | 019 | fixed | As readiness-043 recorded. |
| F-058 | 019 | fixed | As readiness-043 recorded. |
| F-059 | 019 | fixed | As readiness-043 recorded. |
| F-060 | 020 | fixed | As readiness-043 recorded. |
| F-061 | 020 | fixed | As readiness-043 recorded. |
| F-062 | 020 | fixed | As readiness-043 recorded. |
| F-063 | 020 | fixed | As readiness-043 recorded. |
| F-064 | 020 | fixed | As readiness-043 recorded. |
| F-065 | 020 | fixed | As readiness-043 recorded. |
| F-066 | 021 | fixed | As readiness-043 recorded. |
| F-067 | 021 | fixed | As readiness-043 recorded. |
| F-068 | 021 | fixed | As readiness-043 recorded. |
| F-069 | 022 | withdrawn | As readiness-043 recorded. |
| F-070 | 022 | withdrawn | As readiness-043 recorded. |
| F-071 | 023 | withdrawn | As readiness-043 recorded. |
| F-072 | 023 | fixed | As readiness-043 recorded. |
| F-073 | 023 | fixed | As readiness-043 recorded. |
| F-074 | 023 | fixed | As readiness-043 recorded. |
| F-075 | 023 | fixed | As readiness-043 recorded. |
| F-076 | 023 | fixed | As readiness-043 recorded. |
| F-077 | 023 | fixed | As readiness-043 recorded. |
| F-078 | 024 | fixed | As readiness-043 recorded. |
| F-079 | 024 | fixed | As readiness-043 recorded. |
| F-080 | 024 | fixed | As readiness-043 recorded. |
| F-081 | 024 | fixed | As readiness-043 recorded. |
| F-082 | 025 | fixed | As readiness-043 recorded. |
| F-083 | 025 | fixed | As readiness-043 recorded. |
| F-084 | 025 | fixed | As readiness-043 recorded. |
| F-085 | 025 | fixed | As readiness-043 recorded. |
| F-086 | 026 | fixed | As readiness-043 recorded. |
| F-087 | 026 | fixed | As readiness-043 recorded. |
| F-088 | 026 | fixed | As readiness-043 recorded. |
| F-089 | 027 | fixed | As readiness-043 recorded. |
| F-090 | 027 | fixed | As readiness-043 recorded. |
| F-091 | 027 | fixed | As readiness-043 recorded. |
| F-092 | 028 | withdrawn | As readiness-043 recorded. |
| F-093 | 028 | withdrawn | As readiness-043 recorded. |
| F-094 | 029 | withdrawn | As readiness-043 recorded. |
| F-095 | 029 | withdrawn | As readiness-043 recorded. |
| F-096 | 029 | withdrawn | As readiness-043 recorded. |
| F-097 | 030 | fixed | K8 answered for exactly this packet's lists (lines 136, 142). |
| F-098 | 030 | fixed | As readiness-043 recorded. |
| F-099 | 030 | fixed | As readiness-043 recorded. |
| F-100 | 030 | fixed | As readiness-043 recorded. |
| F-101 | 030 | fixed | As readiness-043 recorded. |
| F-102 | 030 | fixed | As readiness-043 recorded. |
| F-103 | 030 | fixed | As readiness-043 recorded. |
| F-104 | 032 | fixed | Hosted-copy hold restated (line 67), S11. |
| F-105 | 032 | fixed | As readiness-043 recorded. |
| F-106 | 032 | fixed | Delivery v018 cited with hash and approval (lines 62, 141). |
| F-107 | 032 | fixed | Allowance answered (K8, line 142). |
| F-108 | 034 | fixed | As readiness-043 recorded. |
| F-109 | 034 | fixed | As readiness-043 recorded. |
| F-110 | 038 | accepted-risk | As readiness-043 recorded; RISK-207 still listed (line 145) and accepted in MANIFEST. |
| F-111 | 038 | fixed | As readiness-043 recorded. |
| F-112 | 038 | fixed | As readiness-043 recorded. |
| F-113 | 038 | fixed | As readiness-043 recorded. |
| F-114 | 039 | fixed | As readiness-043 recorded. |
| F-115 | 039 | fixed | As readiness-043 recorded. |
| F-116 | 039 | fixed | As readiness-043 recorded. |
| F-117 | 039 | fixed | As readiness-043 recorded. |
| F-118 | 039 | fixed | As readiness-043 recorded. |
| F-119 | 039 | fixed | As readiness-043 recorded. |
| F-120 | 040 | withdrawn | As readiness-043 recorded. |
| F-121 | 040 | withdrawn | As readiness-043 recorded. |
| F-122 | 041 | withdrawn | As readiness-043 recorded. |
| F-123 | 041 | withdrawn | As readiness-043 recorded. |
| F-124 | 041 | withdrawn | As readiness-043 recorded. |
| F-125 | 041 | withdrawn | As readiness-043 recorded. |
| F-126 | 041 | withdrawn | As readiness-043 recorded. |
| F-127 | 042 | fixed | komy's Q-223 (a) (MANIFEST row 511). The widening that readiness-043 flagged is undone by F-134's fix. |
| F-128 | 042 | fixed | As readiness-043 recorded. |
| F-129 | 042 | fixed | As readiness-043 recorded (see O-43). |
| F-130 | 042 | fixed | As readiness-043 recorded. |
| F-131 | 042 | fixed | As readiness-043 recorded. |
| F-132 | 042 | fixed | As readiness-043 recorded; MANIFEST line 37 is e9ba68d. |
| F-133 | 042 | fixed | As readiness-043 recorded. |
| F-134 | 043 | fixed | AC1, S12, Task order step 1 and the standing rule now follow Q-223 (a). Building tasks and copies that could send to OpenAI wait. Planning, review and lead sessions that send nothing are allowed by name. AC1 checks building start times against the recorded removal, and unexpected requests against the usage page. The remaining detection limit is raised separately as F-136. |
| F-135 | 043 | fixed | TASK-047 In-scope (v051) names which pictures AC4 to AC6 and the K9 hold use. It also says what happens when the USD 2.60 stop leaves supplementary subjects unmade: they are reported, komy is told, and S15 stops TASK-050 for that text until a rerun. |

Verdict: READY WITH ACCEPTED RISKS
