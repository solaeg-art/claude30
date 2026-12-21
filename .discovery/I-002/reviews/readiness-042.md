# Review - readiness pass 042

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: readiness
Pass: 042
Reviewer-role: independent-challenger
Fresh-context: yes
Candidate: baselines/handoff/v049
Candidate-hash: sha256:0898f922ccacd342d60134954769c76a8fa8641dbfad38a0f69fe010de274774
Inputs: I read the whole of .discovery/I-002/baselines/handoff/v049/MANIFEST.md and artifacts/07-execution-handoff.md (526 lines), and artifacts/evidence/SRC-066.md. I checked the bundle's decision files by name and hash only. From .discovery/I-002/MANIFEST.md I read Status, Repository and Baselines (lines 1 to 59). I also read baseline row 206 (handoff/v049 candidate, same hash as the dispatch), the design/v036 risk-approval row 281, and the risk rows for RISK-020, RISK-213, RISK-217 and RISK-228 (rows 599, 605, 607, 618). From the parent design v036 I read the "Keys" paragraph of 04-system-design.md (lines 578 to 589) and searched it for "spike key" and "spike copy". I also read the charter, CLAUDE.md, .discovery/pex.config and reviews/readiness-041.md in full. I have no shell. So I did not recompute the aggregate or file hashes, and I did not check the execution repository, Base-sha e9ba68d, the CI runs, the test-file line numbers or the cloud environment's settings. The dispatch held no drafts or author reasoning. I did not use the session's memory notes.
Verdict: NOT READY
Residual-risks: not applicable while NOT READY. For the next pass: the packet's own list on line 141, plus RISK-213 (see F-131). Every one has an "accepted" row by komy in MANIFEST.

v049 is v048 with the smallest change needed to carry DEC-046. That change covers the gpt-image-2.6-flare alias with `complexity` medium and `model`/`usage` recording, the three new alerts, the sunburst comparison picture (Q-215), the picture-money rules Q-216 to Q-222, komy's new K9 point (the picture hold and the per-plan limit) and VER-216 (3), (8), (9). The money changes are carried consistently through TASK-049, TASK-051, TASK-052 and TASK-053 and through S10 and S14. The arithmetic of the fixtures holds. Every criterion still names its input, output, environment, fixtures, tolerance, method and evidence owner.

One new finding blocks: **F-127 (high)**. v049 records that the spike key now sits as a network secret in the cloud environment. That conflicts with TASK-047 AC1 and S12, which say the key may sit only on the closed spike copy. The packet does not say whether building tasks, which may run alongside TASK-047, use that same environment while the key is live. Only komy, as data-owner, can settle this; a planner cannot decide it. None of readiness-041's five findings was acted on in v049. They are carried forward below with new numbers. F-128 (the old F-122) matters more now because the paid sitting A is next.

This review approves nothing and accepts no risk.

## What was checked and holds
- **Candidate.** MANIFEST row 206 lists handoff/v049 as the candidate with the dispatch's hash. Its parents are requirements v041, design v036 and delivery v018 (bundle MANIFEST lines 7 to 9; packet lines 56 to 58). Each one is approved with a receipt (packet lines 135 to 137). Previous is v048, which T-076's change-control return invalidated, and nothing of it was merged (line 71).
- **Repository.** The packet names the repository, target branch `main` and immutable Base-sha e9ba68d (lines 60 to 62). It says main has not moved since v048 (lines 63 and 71). Clean-tree rule and no-substitution rule are stated.
- **Shape.** There are nine tasks, with 6, 7, 7, 6, 7, 7, 4, 7 and 5 criteria. Each is within 1 to 7. Each criterion's VER appears in its task's Verification line. Blocking questions: none. No estimates are given. The only files named are the shared files and test lines that ADR-015 and ADR-018 make contractual, and that list is word for word v048's (K8 carries, line 132).
- **Money arithmetic.** The placeholder hold is USD 0.043 × 130 = 5.59, so KES 6, and 3 × 6 = 18 ≤ 20. TASK-049 AC2's 7-day fixture is unchanged and still consistent. TASK-053 AC1's heavier-picture fixture adds up (30 − 10 − 4 − 10 − 4 = 2 left, 28 recorded), but only if pictures 1 and 2 settle before picture 3 is admitted (F-133).
- **DEC-046 carried.** The alias, `complexity`, the ban on `safety_identifier` and the version alert are in TASK-050 AC4 and S10. The settle-side alerts ("picture cost above most-cost", "picture usage missing", "picture budget passed") are in TASK-051 AC4. The rate alert and the 3-holds refusal are in TASK-049 AC6. The pause while the budget is passed (Q-216 (A)) is in TASK-049 AC1, TASK-051 AC4, TASK-052 AC3 and TASK-053 AC1. The released-rest retry (Q-222) is in TASK-051 AC4 and TASK-052 AC3. All three ADR-022 (4) alerts have an owning criterion.
- **K9.** The hold rule (highest flare cost + 10 per cent), the limit ≥ 3 holds rule, the about 1,650-token sponsor point and the path to entry (re-sizing step, at the latest TASK-053, or else the first real-sending release) are each stated (lines 103, 130 and 198; TASK-047 AC6; TASK-049 AC6). The sunburst picture is information only and counts in no measure (line 104; TASK-047 AC6).
- **Risks.** RISK-020 (v041 wording), RISK-217 and RISK-228 (v036 wording) have current acceptances by komy (MANIFEST rows 605, 607, 618; design approval row 281). Execution never accepts a risk (line 141).

## Findings

### F-127 - [high] The spike key is recorded as a cloud-environment network secret, which conflicts with TASK-047 AC1 and S12, and building tasks may run in that environment while the key is live
- Where: 07-execution-handoff.md K2 (line 124: "created and saved as the cloud environment's network secret for `api.openai.com`, per T-076"); TASK-047 Actor (line 206: "guided by a building-team session with no access of its own") and AC1 (line 230: "sits only on the closed spike copy as a hidden setting ... every other test copy hold[s] no picture key before, during and after"); S12 (line 160); Task order 1 to 3 (lines 196 to 198: TASK-047 "blocks no building task", TASK-048 onward start without waiting); design v036 04-system-design.md lines 583 to 585 ("a spike key on a spike copy, removed afterwards"). SRC-066 line 4 shows what a network secret does: the session's proxy adds the key to every request to that host.
- Problem: A network secret for `api.openai.com` is not a hidden setting on one closed copy. It gives every process in every session of that cloud environment the ability to make paid calls to OpenAI. That includes the guiding building-team session, which AC1 and the Actor line describe as having "no access of its own". The packet does not say three things:
  - whether that cloud environment *is* the closed spike copy;
  - whether TASK-048 to TASK-053's building sessions, and any test copy they start, use the same environment while the secret exists (the task order lets them run alongside TASK-047);
  - how a tester checks AC1's "sits only on the closed spike copy" and "every other test copy hold[s] no picture key".

  Today a connector or startup test that reaches the real host by mistake would make a real paid call from a building session, and no test would show it. The criterion that should catch that is TASK-048 AC6 / TASK-050 AC5 (0 outbound requests). It measures requests leaving the process, but the key would be added outside the process.
- Why it matters: VER-205 and S12 are the packet's guards on keys, and the profile is sensitive. Spend is capped by the project limit (under USD 3, image rights only) and the fixtures are made up, so the harm is bounded. But the packet as written cannot be checked: AC1's evidence owner cannot mark it pass or fail without first deciding something that is komy's to decide as data-owner. The key exists now (K2 says "created"), so this is live, not hypothetical.
- Requested change: komy, as data-owner, decides, and the packet records, one of these:
  - (a) The environment holding the secret is the closed spike copy for TASK-047. No building task, test copy or other session runs in it while the secret exists. AC1 is checked by listing which sessions and copies used that environment between the key's creation and its deletion.
  - (b) The key moves to a hidden setting on a separate closed copy, as AC1 already says, and the network secret is removed before any building task starts.

  Either way, S12 or the task order states the rule, and the Actor line stops saying the guiding session has no access if it does.

### F-128 - [medium] (carries F-122) The picture instructions TASK-050 ships may still differ from the ones SPIKE-012 measures, and which subjects the spike covers is still unstated
- Where: TASK-047 Outcome, In-scope and Smallest-viable-slice (lines 207, 211, 214); TASK-050 Delegated-choices (line 327: "the three subjects' and the instructions' final wording") and AC3 (line 342); ADR-022 (2) (texts "change only by a release that reruns SPIKE-012's checks").
- Problem: The problem is unchanged from readiness-041 F-122. v049 rewrote TASK-047 and TASK-050 but added no tie between them. The spike's 10 flare pictures (plus 1 sunburst) still do not say which of ADR-020 (4)'s three subjects they use. TASK-050 may still choose final wording that the spike never measured. The sunburst comparison and komy's K9 hold also now rest on those spike texts.
- Why it matters: komy's K3 "go on" on RISK-227, the Q-167 label decision, and now the K9 hold (taken from the highest measured cost) are valid only for the texts and subjects measured. If TASK-050's texts differ, ADR-022 (2) forces another paid sitting, or else K3 and K9 rest on pictures farmers never get. Sitting A is the next step, so this has to be settled before it.
- Requested change: As before. Say which subject or subjects each spike picture uses, and whether TASK-047 fixes the final per-type, per-subject texts. Bind TASK-050 to TASK-047's recorded texts byte for byte, checked in TASK-050 AC3 against TASK-047's evidence. Any change to those texts is a stop that sends the work back to a SPIKE-012 rerun as a komy-only point.

### F-129 - [low] (carries F-123) How the spike searches for a compression value, and when it may declare S13, is still not stated
- Where: TASK-047 AC3 (line 232); Constraints (line 218: "spend under USD 3, the run stopping itself at USD 2.60"); S13 (line 161); Build-test-constraints (line 67: no image library).
- Problem: Unchanged from F-123. v049 adds the stop at USD 2.60 and one more picture, but still does not say the starting format and compression, whether over-size pictures may be re-requested at other values, or which value must have been tried before the report may say "no value achieves it".
- Why it matters: Either outcome is bad. S13 could stop the slice for nothing, or the self-stop at USD 2.60 could end the run before a valid value is found.
- Requested change: As in F-123.

### F-130 - [low] (carries F-124) TASK-051 AC1's 60-second bound is still unclear when two plans run together
- Where: TASK-051 AC1 (line 376).
- Problem: Unchanged. Six pictures, at most 3 at once and 35 seconds each come to about 70 seconds. That cannot meet "all stored within 60 seconds" if both clauses run in one fixture.
- Requested change: As in F-124.

### F-131 - [low] (carries F-125) RISK-213 is still missing from the residual-risk list
- Where: TASK-054 Links (line 494) and AC4; residual list (line 141); MANIFEST row 599 (accepted by komy, design v014).
- Requested change: Add RISK-213 to line 141.

### F-132 - [low] (carries F-126) MANIFEST's Repository block still records Base-sha 372a70f
- Where: .discovery/I-002/MANIFEST.md line 37; packet line 62, S7 (line 155), TASK-032 AC1 (line 484).
- Problem: Unchanged. If `pex.sh check-drift I-002` compares main with MANIFEST's base, it reports the seven v046/v044 merges as drift at every task start.
- Requested change: As in F-126. Either the lead confirms that authorization or export sets the base to e9ba68d, or S7 says it compares main with the packet's Base-sha.

### F-133 - [low] TASK-053 AC1's heavier-picture amounts are reached only if pictures settle one at a time, which the criterion does not state
- Where: TASK-053 AC1 (line 450: "set-aside 30, hold 10, pictures 1 and 2 costing 14 each: 28 recorded, rest 2 released at once, picture 3 requested at the next counted visit from free room"); compare TASK-051 AC4 (line 379), which sets "call slots set to 1" for the same case.
- Problem: The stated amounts come out only if picture 1 is admitted and settled, then picture 2, before picture 3 is admitted: 30 − 10 − 4 − 10 − 4 = 2, too little for a third hold of 10. With the loop's normal 3 call slots, all three holds (30) are taken at once and the rest is 0. Each excess of 4 then comes from free room, and "rest 2 released" never happens. A correct loop would fail an "exact" criterion.
- Why it matters: TASK-053 is the slice proof, and its tester has to guess the setup.
- Requested change: Say that this fixture runs with call slots set to 1 (as TASK-051 AC4 does), or give the amounts expected with 3 slots.

### Observations (builder or lead settles; not findings)
- O-30. Line 10 and line 29 still call the packet a "Draft for the next handoff freeze". This is harmless, but the frozen text could say "v049".
- O-31. TASK-051 AC4 now holds about a dozen separate behaviours. It stays within the 7-criteria limit, but a tester may want to record each clause on its own row in the evidence.
- O-32. readiness-041 O-29 still applies. Whether komy's standing approval of 2026-12-21 covers the Gate 6 handoff authorization itself is a human question (line 132's last sentence). It is not a readiness finding.

## Closure of earlier findings
> Closures for F-001 to F-121 stand as readiness-041 recorded them; v049
> changes nothing they rest on.

| Finding | Pass | Closure | Note |
| --- | --- | --- | --- |
| F-001 | 001 | fixed | As readiness-041 recorded. |
| F-002 | 001 | fixed | As readiness-041 recorded. |
| F-003 | 001 | fixed | As readiness-041 recorded. |
| F-004 | 001 | fixed | As readiness-041 recorded. |
| F-005 | 001 | fixed | As readiness-041 recorded. |
| F-006 | 001 | fixed | As readiness-041 recorded. |
| F-007 | 001 | fixed | As readiness-041 recorded. |
| F-008 | 001 | fixed | As readiness-041 recorded. |
| F-009 | 001 | fixed | As readiness-041 recorded. |
| F-010 | 002 | fixed | As readiness-041 recorded. |
| F-011 | 003 | fixed | As readiness-041 recorded. |
| F-012 | 003 | fixed | As readiness-041 recorded. |
| F-013 | 004 | fixed | As readiness-041 recorded. |
| F-014 | 004 | fixed | Q-097 in prose (line 116). |
| F-015 | 005 | withdrawn | As readiness-041 recorded. |
| F-016 | 005 | withdrawn | As readiness-041 recorded. |
| F-017 | 006 | fixed | As readiness-041 recorded. |
| F-018 | 006 | fixed | As readiness-041 recorded. |
| F-019 | 007 | fixed | As readiness-041 recorded. |
| F-020 | 007 | fixed | As readiness-041 recorded. |
| F-021 | 007 | fixed | As readiness-041 recorded. |
| F-022 | 008 | withdrawn | As readiness-041 recorded. |
| F-023 | 009 | withdrawn | As readiness-041 recorded. |
| F-024 | 010 | withdrawn | As readiness-041 recorded. |
| F-025 | 010 | fixed | As readiness-041 recorded. |
| F-026 | 011 | fixed | As readiness-041 recorded. |
| F-027 | 012 | fixed | As readiness-041 recorded. |
| F-028 | 012 | fixed | As readiness-041 recorded. |
| F-029 | 013 | fixed | As readiness-041 recorded. |
| F-030 | 013 | fixed | As readiness-041 recorded. |
| F-031 | 013 | fixed | As readiness-041 recorded. |
| F-032 | 013 | fixed | As readiness-041 recorded. |
| F-033 | 014 | fixed | As readiness-041 recorded. |
| F-034 | 014 | fixed | As readiness-041 recorded. |
| F-035 | 014 | fixed | As readiness-041 recorded. |
| F-036 | 015 | fixed | As readiness-041 recorded. |
| F-037 | 015 | fixed | As readiness-041 recorded. |
| F-038 | 015 | fixed | As readiness-041 recorded. |
| F-039 | 016 | withdrawn | As readiness-041 recorded. |
| F-040 | 016 | withdrawn | As readiness-041 recorded. |
| F-041 | 017 | fixed | As readiness-041 recorded. |
| F-042 | 017 | fixed | As readiness-041 recorded. |
| F-043 | 017 | fixed | As readiness-041 recorded. |
| F-044 | 017 | fixed | As readiness-041 recorded. |
| F-045 | 017 | fixed | As readiness-041 recorded. |
| F-046 | 017 | fixed | S5 carried (line 153). |
| F-047 | 017 | fixed | As readiness-041 recorded. |
| F-048 | 017 | fixed | As readiness-041 recorded. |
| F-049 | 018 | fixed | As readiness-041 recorded. |
| F-050 | 018 | withdrawn | As readiness-041 recorded. |
| F-051 | 018 | withdrawn | As readiness-041 recorded. |
| F-052 | 018 | withdrawn | As readiness-041 recorded. |
| F-053 | 018 | withdrawn | As readiness-041 recorded. |
| F-054 | 019 | fixed | As readiness-041 recorded. |
| F-055 | 019 | fixed | As readiness-041 recorded. |
| F-056 | 019 | fixed | As readiness-041 recorded. |
| F-057 | 019 | fixed | As readiness-041 recorded. |
| F-058 | 019 | fixed | As readiness-041 recorded. |
| F-059 | 019 | fixed | As readiness-041 recorded. |
| F-060 | 020 | fixed | As readiness-041 recorded. |
| F-061 | 020 | fixed | As readiness-041 recorded. |
| F-062 | 020 | fixed | As readiness-041 recorded. |
| F-063 | 020 | fixed | As readiness-041 recorded. |
| F-064 | 020 | fixed | As readiness-041 recorded. |
| F-065 | 020 | fixed | As readiness-041 recorded. |
| F-066 | 021 | fixed | As readiness-041 recorded. |
| F-067 | 021 | fixed | As readiness-041 recorded. |
| F-068 | 021 | fixed | As readiness-041 recorded. |
| F-069 | 022 | withdrawn | As readiness-041 recorded. |
| F-070 | 022 | withdrawn | As readiness-041 recorded. |
| F-071 | 023 | withdrawn | As readiness-041 recorded. |
| F-072 | 023 | fixed | As readiness-041 recorded. |
| F-073 | 023 | fixed | As readiness-041 recorded. |
| F-074 | 023 | fixed | As readiness-041 recorded. |
| F-075 | 023 | fixed | As readiness-041 recorded. |
| F-076 | 023 | fixed | As readiness-041 recorded. |
| F-077 | 023 | fixed | As readiness-041 recorded. |
| F-078 | 024 | fixed | As readiness-041 recorded. |
| F-079 | 024 | fixed | As readiness-041 recorded. |
| F-080 | 024 | fixed | As readiness-041 recorded. |
| F-081 | 024 | fixed | As readiness-041 recorded. |
| F-082 | 025 | fixed | As readiness-041 recorded. |
| F-083 | 025 | fixed | As readiness-041 recorded. |
| F-084 | 025 | fixed | As readiness-041 recorded. |
| F-085 | 025 | fixed | As readiness-041 recorded. |
| F-086 | 026 | fixed | As readiness-041 recorded. |
| F-087 | 026 | fixed | As readiness-041 recorded. |
| F-088 | 026 | fixed | As readiness-041 recorded. |
| F-089 | 027 | fixed | As readiness-041 recorded. |
| F-090 | 027 | fixed | As readiness-041 recorded. |
| F-091 | 027 | fixed | As readiness-041 recorded. |
| F-092 | 028 | withdrawn | As readiness-041 recorded. |
| F-093 | 028 | withdrawn | As readiness-041 recorded. |
| F-094 | 029 | withdrawn | As readiness-041 recorded. |
| F-095 | 029 | withdrawn | As readiness-041 recorded. |
| F-096 | 029 | withdrawn | As readiness-041 recorded. |
| F-097 | 030 | fixed | K8 answered by komy for exactly this packet's lists (lines 132, 138); S1 guards any other change. |
| F-098 | 030 | fixed | As readiness-041 recorded. |
| F-099 | 030 | fixed | As readiness-041 recorded. |
| F-100 | 030 | fixed | As readiness-041 recorded. |
| F-101 | 030 | fixed | As readiness-041 recorded. |
| F-102 | 030 | fixed | As readiness-041 recorded; the RISK-213 gap is carried as F-131. |
| F-103 | 030 | fixed | As readiness-041 recorded. |
| F-104 | 032 | fixed | Hosted-copy hold restated (line 63), S11. |
| F-105 | 032 | fixed | As readiness-041 recorded. |
| F-106 | 032 | fixed | Delivery-baseline cites delivery v018 with its hash and approval (lines 58, 137). |
| F-107 | 032 | fixed | Allowance answered (K8, line 138). |
| F-108 | 034 | fixed | As readiness-041 recorded. |
| F-109 | 034 | fixed | As readiness-041 recorded. |
| F-110 | 038 | accepted-risk | As readiness-041 recorded; RISK-207 still listed (line 141). |
| F-111 | 038 | fixed | As readiness-041 recorded. |
| F-112 | 038 | fixed | As readiness-041 recorded. |
| F-113 | 038 | fixed | As readiness-041 recorded. |
| F-114 | 039 | fixed | As readiness-041 recorded. |
| F-115 | 039 | fixed | As readiness-041 recorded. |
| F-116 | 039 | fixed | As readiness-041 recorded. |
| F-117 | 039 | fixed | As readiness-041 recorded. |
| F-118 | 039 | fixed | As readiness-041 recorded. |
| F-119 | 039 | fixed | As readiness-041 recorded. |
| F-120 | 040 | withdrawn | As readiness-041 recorded. |
| F-121 | 040 | withdrawn | As readiness-041 recorded. |
| F-122 | 041 | withdrawn | Not addressed in v049; superseded by F-128. |
| F-123 | 041 | withdrawn | Not addressed in v049; superseded by F-129. |
| F-124 | 041 | withdrawn | Not addressed in v049 (TASK-051 AC1 unchanged); superseded by F-130. |
| F-125 | 041 | withdrawn | Not addressed in v049 (line 141 still omits RISK-213); superseded by F-131. |
| F-126 | 041 | withdrawn | MANIFEST line 37 still 372a70f; superseded by F-132. |

Verdict: NOT READY
