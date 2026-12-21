# Review - readiness pass 041

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: readiness
Pass: 041
Reviewer-role: independent-challenger
Fresh-context: yes
Candidate: baselines/handoff/v048
Candidate-hash: sha256:fbaccbc1f3e79deeb39c8e578cba1c765950162bb116c96d0fa7fda66e31769b
Inputs: I read .discovery/I-002/baselines/handoff/v048/MANIFEST.md and artifacts/07-execution-handoff.md in full (499 lines). I checked the bundle's decision files and SRC-066 by name and hash only. From the parent design v031 I read ADR-005, ADR-021 and ADR-022 in full, plus the "Spikes placed" rows for SPIKE-012 and the "Delegated to implementation" list in 04-system-design.md (lines 1528 to 1567). I searched it for the front door and `/planner/pic/`. From .discovery/I-002/MANIFEST.md I read Status and Repository (lines 1 to 50), baseline rows 192 and 193, state row 1050, and the risk rows for every risk the packet links. I also read the charter .discovery/_toolkit/roles/independent-challenger.md, .claude/agents/pex-independent-challenger.md, CLAUDE.md, .discovery/_toolkit/SYSTEM.md, docs/standing-approval-2026-12-21-to-launch.md, and the earlier pass reviews/readiness-040.md in full. I have no shell, so I did not check the aggregate hash itself (I matched it against MANIFEST line 18, row 193 and the dispatch only), the bundle file hashes, the execution repository, Base-sha e9ba68d, CI run 156497774966, or the test-file line numbers the packet cites. The dispatch held no drafts or author reasoning. I did not use the session's memory notes.
Verdict: READY WITH ACCEPTED RISKS
Residual-risks: RISK-001, RISK-018, RISK-227, RISK-221, RISK-217, RISK-216, RISK-020, RISK-017, RISK-218, RISK-009, RISK-201, RISK-203, RISK-206, RISK-207, RISK-208, RISK-209, RISK-211, RISK-222, RISK-213

v048 is a new packet for a new slice. It covers SLICE-012 of delivery v017 (the AI pictures), with TASK-032's hosted sitting carried in. It starts from main at e9ba68d, after handoff v046's TASK-041 to TASK-046 and v044's TASK-040 were merged. v047 was withdrawn without a readiness review. The packet is detailed, and in almost every place a planner can fill it without inventing a decision. The gate, the money rules, the loop, the pages and the hosted checks each trace to an ADR, and the stop conditions cover what the ADRs leave open.

This pass raises five findings. None is critical or high. F-122 (medium) should be settled before komy's paid sitting A, because a mismatch between the spike and TASK-050 could cost a second paid sitting. F-123 to F-126 are low.

Every residual risk listed above is recorded as accepted by komy in MANIFEST. This review approves nothing and accepts no risk. The decision on v048 is komy's, or the lead's if the standing approval of 2026-12-21 covers it. That is a human question and not mine to settle.

## What was checked and holds
- **Candidate.** MANIFEST line 18 and row 193 list handoff/v048 as the candidate with this hash, and state row 1050 agrees. The parents in the bundle MANIFEST (lines 7 to 9) and on packet lines 37 to 39 are requirements v035, design v031 and delivery v017, with the same hashes. Previous is v047, which MANIFEST row 192 records as withdrawn.
- **Repository.** The packet names the repository, target branch `main` and an immutable Base-sha, e9ba68db22d30f3dc37f810c0cd66e1b08e8ebfc, on lines 41 to 44. Lines 54 to 70 assess the seven merges since 372a70f as packet-only. The clean-tree rule is stated, and no SHA may be substituted. See F-126 for the MANIFEST Repository block.
- **Shape.** There are nine tasks, with 5, 7, 7, 6, 7, 7, 4, 7 and 5 criteria. Each is within 1 to 7. Each criterion names its input, output, environment, fixtures, tolerance, method and evidence owner. Blocking questions: none. No estimates are given, and no source file is prescribed except the shared files and test lines that the approved ADR-015 and ADR-018 make contractual.
- **Traceability.** Every task links SLICE-012, its requirements and its VER items. Every criterion names a VER that the task's Verification line lists.
- **Arithmetic.** TASK-049 AC2's fixture is consistent at every step: 180+120=300; 330 refused; 204/90; 228/60; release to 0, room 72; F 30, room 42; B passes at 288, giving 252/30/18; C fails at 312.
- **Gate behaviour.** TASK-048 AC1 and AC2 match ADR-021 (3), (4), (6) and (9), including the calendar-month rule (31 January gives the last day of February) and the provider that cannot be selected outside the test runner. Writing the launch time is correctly left to SLICE-015.
- **Logs.** The `/planner/pic/` redaction is the planner's own filter (ADR-005, last sentence of Decision), so no prohibited shared file is needed. Caddy and gunicorn access logs are SPIKE-005's to inventory, and TASK-054 AC2 does this.
- **Human points.** K1 to K8 separate komy's money, console, risk, reading and sitting steps from what the lead may approve. This matches the standing-approval record items 2 and 3. K8 (the sponsor's allowance) is kept open and is guarded by S1.
- **Out of scope.** The harm pause, daily limits, launch-time writing and production key are each named with the slice that owns them.
- **Risks.** Every risk the packet lists, and RISK-213 (see F-125), has an "accepted" row by komy in MANIFEST (rows 544 to 588). The sensitive-workflow acceptance (Q-097) is restated on line 92.

## Findings

### F-122 - [medium] The picture instructions TASK-050 ships may differ from the ones SPIKE-012 measured, and the packet does not say which subjects the spike covers
- Where: 07-execution-handoff.md TASK-047 Outcome, In-scope and Smallest-viable-slice (lines 181, 185, 188); TASK-050 In-scope and Delegated-choices (lines 297, 300) and AC3 (line 315); design v031 ADR-022 (2) ("they are fixed per bird type and subject and change only by a release that reruns SPIKE-012's checks"); design "Delegated to implementation" ("The three picture subjects and the fixed picture instructions' final wording").
- Problem: TASK-047 runs "the pass-021 instructions" on 10 pictures, which is 5 fixtures in 2 languages. TASK-050 then decides "the three subjects' and the instructions' final wording". Nothing says that TASK-050's texts must be the ones TASK-047 sent. Nothing says which of the three subjects (ADR-020 (4)) the 10 spike pictures use. If TASK-050 rewords the texts or adds the two subjects that were not spiked, ADR-022 (2) requires SPIKE-012's checks to run again. Those checks are the 300 KB size, the label spelling and the RISK-227 share. Running them again means another paid sitting with komy (K1 to K4). If the texts are not rerun, komy's RISK-227 answer (K3) rests on pictures made from different texts than farmers will get.
- Why it matters: komy's "go on" for RISK-227 and the Q-167 label decision are only valid for the texts measured. A planner has to choose between reusing the spike's texts and allowing new wording, and the choice decides whether a second paid sitting is needed.
- Requested change: Before sitting A, settle two things. First, say whether TASK-047 writes the final per-type texts for every subject, and which subject or subjects each spike picture uses. Second, state that TASK-050 uses TASK-047's recorded texts byte for byte, with a check in TASK-050 AC3 against TASK-047's evidence. Any change to those texts would be a stop that sends the work back to a SPIKE-012 rerun as a komy-only point.

### F-123 - [low] How the spike searches for a compression value, and when it may declare S13, is not stated
- Where: TASK-047 AC3 (line 206: "the chosen values are those for which every picture is at most 300 KB, or the report says no value within ADR-022 achieves it"); S13 (line 136); Constraints (line 192: "spend under USD 3"); ADR-022 (1) (no range is given for compression).
- Problem: ADR-022 does not bound the compression value. No image library may be added to recompress pictures locally (line 48). So the only way to try another value is to call the API again. The packet does not say whether over-size pictures may be requested again at other values, how many values must be tried, or which value counts as the limit before S13 is declared. All of this has to fit inside USD 3, at about USD 0.041 a picture (SRC-066 as ADR-022 cites it).
- Why it matters: S13 stops the slice and goes to komy. A tester who tries one value could stop the slice for nothing. A tester who tries many could pass the spending limit.
- Requested change: State the allowed procedure: the starting format and compression value, whether pictures over 300 KB may be re-requested at lower values within the USD 3 limit, and which value must have been tried before the report may say "no value achieves it".

### F-124 - [low] TASK-051 AC1's 60-second bound is unclear when two plans run together
- Where: TASK-051 AC1 (line 349: "all stored within 60 seconds with a 35-second stand-in; at most 3 picture calls run at once across two confirmed plans").
- Problem: Two confirmed plans need 6 pictures. With at most 3 calls at once and 35 seconds a call, the second batch finishes at about 70 seconds. If the two clauses run in one fixture, AC1 cannot pass. If the loop interleaves the two plans, neither plan meets 60 seconds. The criterion does not say whether the 60-second bound is for one plan alone, or what bound applies to the second plan.
- Why it matters: The tester has to choose the fixture split. One reading makes a correct loop fail.
- Requested change: Say that the 60-second bound applies to a single confirmed plan, and give the bound or ordering expected when two plans are confirmed together (for example, "the 6 pictures stored within about 2 calls' time, never more than 3 at once").

### F-125 - [low] RISK-213 is linked by TASK-054 but missing from the packet's residual-risk list
- Where: TASK-054 Links (line 467: "RISK-213") and Business-value (line 472); the residual-risk list (line 116).
- Problem: TASK-054 AC4 rehearses VER-213 (2) to treat RISK-213, but the packet's list of accepted residual risks leaves RISK-213 out. MANIFEST row 570 shows it accepted by komy on 2026-12-11 (design v014).
- Why it matters: The charter asks that every applicable risk be carried into the packet with its acceptance owner. Without it, the person approving sees an incomplete list.
- Requested change: Add RISK-213 to the residual-risk list on line 116.

### F-126 - [low] MANIFEST's Repository block still records Base-sha 372a70f, while S7 and TASK-032 AC1 rely on `pex.sh check-drift I-002` against e9ba68d
- Where: .discovery/I-002/MANIFEST.md line 37 (`Base-sha: 372a70f…`); packet lines 43, 44, 130 (S7) and 457 (TASK-032 AC1).
- Problem: If `check-drift` compares main with MANIFEST's recorded base, it will report the seven merges since 372a70f. None of them is "this packet's own merges". That would trigger S7 at every task start, or teach people to ignore it. readiness-040 found the packet and MANIFEST in agreement. This pass does not.
- Why it matters: S7 is the packet's only guard against drift, and TASK-032 AC1 uses it as a precondition in komy's sitting.
- Requested change: The lead makes sure, through `pex.sh` at authorization or export, that the base `check-drift` uses is e9ba68d before TASK-048 starts. Or the packet says that S7 compares main with the packet's Base-sha, not MANIFEST's. No packet text change is needed if `pex.sh` already updates the block at export.

### Observations (builder or lead settles; not findings)
- O-27. F-120 (readiness-040) asked that the "stay bad" rule be settled before TASK-046. TASK-046 was delivered (pull request 62), and nothing in v048 shows which option was chosen. The lead may want to confirm that TASK-046's evidence records the choice. v048 changes no list or NFR-006 text (S3), so this packet cannot affect it.
- O-28. TASK-052 AC1 bounds the page at "within 120 seconds of the press" while the Confirm wait is at most 110 seconds. The tighter bound governs. A tester should not read 120 as permission to pass 110.
- O-29. Line 107 leaves open whether the standing approval of 2026-12-21 covers the Gate 6 handoff approval itself, or only "plans, task specs and merges". The record in docs/standing-approval-2026-12-21-to-launch.md does not name handoff authorization. This is a human question for komy and the lead. It is not a readiness finding.

## Closure of earlier findings
> One row per finding from every earlier pass. Closure is exactly one of fixed,
> withdrawn, disputed (the note answers the author's reason) or accepted-risk
> (the note cites the RISK-NNN a human accepted with pex.sh risk accept).
> Closures for F-001 to F-119 stand as readiness-040 recorded them. v048 is a
> new slice's packet and changes nothing those closures rest on.

| Finding | Pass | Closure | Note |
| --- | --- | --- | --- |
| F-001 | 001 | fixed | As readiness-040 recorded. |
| F-002 | 001 | fixed | Prohibited-paths restated for e9ba68d (line 45). |
| F-003 | 001 | fixed | As readiness-040 recorded. |
| F-004 | 001 | fixed | As readiness-040 recorded. |
| F-005 | 001 | fixed | As readiness-040 recorded. |
| F-006 | 001 | fixed | As readiness-040 recorded. |
| F-007 | 001 | fixed | As readiness-040 recorded. |
| F-008 | 001 | fixed | Each v048 task has a Rollback. |
| F-009 | 001 | fixed | As readiness-040 recorded. |
| F-010 | 002 | fixed | As readiness-040 recorded. |
| F-011 | 003 | fixed | As readiness-040 recorded. |
| F-012 | 003 | fixed | As readiness-040 recorded. |
| F-013 | 004 | fixed | As readiness-040 recorded. |
| F-014 | 004 | fixed | Q-097 in prose (line 92). |
| F-015 | 005 | withdrawn | As readiness-006 recorded. |
| F-016 | 005 | withdrawn | Superseded by F-017. |
| F-017 | 006 | fixed | As readiness-040 recorded. |
| F-018 | 006 | fixed | As readiness-040 recorded. |
| F-019 | 007 | fixed | As readiness-040 recorded. |
| F-020 | 007 | fixed | As readiness-040 recorded. |
| F-021 | 007 | fixed | As readiness-040 recorded. |
| F-022 | 008 | withdrawn | As readiness-009 recorded. |
| F-023 | 009 | withdrawn | As readiness-010 recorded. |
| F-024 | 010 | withdrawn | As readiness-011 recorded. |
| F-025 | 010 | fixed | As readiness-040 recorded. |
| F-026 | 011 | fixed | As readiness-040 recorded. |
| F-027 | 012 | fixed | As readiness-040 recorded. |
| F-028 | 012 | fixed | As readiness-040 recorded. |
| F-029 | 013 | fixed | As readiness-040 recorded. |
| F-030 | 013 | fixed | As readiness-040 recorded; TASK-032 carried with its v042 criteria (lines 454 to 463). |
| F-031 | 013 | fixed | As readiness-040 recorded. |
| F-032 | 013 | fixed | As readiness-040 recorded; TASK-032 carried with its v042 criteria. |
| F-033 | 014 | fixed | As readiness-040 recorded. |
| F-034 | 014 | fixed | As readiness-040 recorded. |
| F-035 | 014 | fixed | As readiness-040 recorded. |
| F-036 | 015 | fixed | As readiness-040 recorded. |
| F-037 | 015 | fixed | As readiness-040 recorded. |
| F-038 | 015 | fixed | As readiness-040 recorded. |
| F-039 | 016 | withdrawn | As readiness-017 recorded. |
| F-040 | 016 | withdrawn | Superseded by F-047. |
| F-041 | 017 | fixed | As readiness-040 recorded. |
| F-042 | 017 | fixed | As readiness-040 recorded. |
| F-043 | 017 | fixed | As readiness-040 recorded. |
| F-044 | 017 | fixed | As readiness-040 recorded. |
| F-045 | 017 | fixed | As readiness-040 recorded. |
| F-046 | 017 | fixed | S5 carried (line 128). |
| F-047 | 017 | fixed | The I-001 wait was removed by komy's cancellation of 2026-12-21 (Q-175 answered again; standing-approval record item 1); TASK-032 now runs in sitting B (line 173). |
| F-048 | 017 | fixed | As readiness-040 recorded. |
| F-049 | 018 | fixed | As readiness-040 recorded. |
| F-050 | 018 | withdrawn | Superseded by F-056. |
| F-051 | 018 | withdrawn | Superseded by F-057. |
| F-052 | 018 | withdrawn | Superseded by F-058. |
| F-053 | 018 | withdrawn | Superseded by F-059. |
| F-054 | 019 | fixed | As readiness-040 recorded. |
| F-055 | 019 | fixed | As readiness-040 recorded. |
| F-056 | 019 | fixed | As readiness-040 recorded. |
| F-057 | 019 | fixed | As readiness-040 recorded. |
| F-058 | 019 | fixed | As readiness-040 recorded. |
| F-059 | 019 | fixed | As readiness-040 recorded. |
| F-060 | 020 | fixed | As readiness-040 recorded. |
| F-061 | 020 | fixed | As readiness-040 recorded. |
| F-062 | 020 | fixed | As readiness-040 recorded. |
| F-063 | 020 | fixed | As readiness-040 recorded. |
| F-064 | 020 | fixed | As readiness-040 recorded. |
| F-065 | 020 | fixed | As readiness-040 recorded. |
| F-066 | 021 | fixed | As readiness-040 recorded. |
| F-067 | 021 | fixed | As readiness-040 recorded. |
| F-068 | 021 | fixed | As readiness-040 recorded. |
| F-069 | 022 | withdrawn | As readiness-029 recorded. |
| F-070 | 022 | withdrawn | As readiness-029 recorded. |
| F-071 | 023 | withdrawn | As readiness-029 recorded. |
| F-072 | 023 | fixed | As readiness-040 recorded. |
| F-073 | 023 | fixed | As readiness-040 recorded. |
| F-074 | 023 | fixed | As readiness-040 recorded. |
| F-075 | 023 | fixed | As readiness-040 recorded. |
| F-076 | 023 | fixed | As readiness-040 recorded; the wording list by added entries only, none changed (line 45 (a)). |
| F-077 | 023 | fixed | As readiness-040 recorded. |
| F-078 | 024 | fixed | As readiness-040 recorded. |
| F-079 | 024 | fixed | As readiness-040 recorded. |
| F-080 | 024 | fixed | As readiness-040 recorded. |
| F-081 | 024 | fixed | As readiness-040 recorded. |
| F-082 | 025 | fixed | As readiness-040 recorded. |
| F-083 | 025 | fixed | As readiness-040 recorded. |
| F-084 | 025 | fixed | As readiness-040 recorded. |
| F-085 | 025 | fixed | As readiness-040 recorded. |
| F-086 | 026 | fixed | As readiness-040 recorded. |
| F-087 | 026 | fixed | As readiness-040 recorded. |
| F-088 | 026 | fixed | As readiness-040 recorded. |
| F-089 | 027 | fixed | As readiness-040 recorded. |
| F-090 | 027 | fixed | As readiness-040 recorded. |
| F-091 | 027 | fixed | As readiness-040 recorded. |
| F-092 | 028 | withdrawn | As readiness-029 recorded. |
| F-093 | 028 | withdrawn | As readiness-029 recorded. |
| F-094 | 029 | withdrawn | As readiness-030 recorded. |
| F-095 | 029 | withdrawn | As readiness-030 recorded. |
| F-096 | 029 | withdrawn | As readiness-030 recorded. |
| F-097 | 030 | fixed | This packet's test and shared-file changes need a new sponsor allowance (lines 107, 113; K8; S1). |
| F-098 | 030 | fixed | As readiness-040 recorded. |
| F-099 | 030 | fixed | As readiness-040 recorded. |
| F-100 | 030 | fixed | As readiness-040 recorded. |
| F-101 | 030 | fixed | As readiness-040 recorded. |
| F-102 | 030 | fixed | The risk list (line 116) carries the slice's linked risks except RISK-213, raised as F-125. |
| F-103 | 030 | fixed | As readiness-040 recorded. |
| F-104 | 032 | fixed | Hosted-copy hold restated (line 44), S11. |
| F-105 | 032 | fixed | As readiness-040 recorded. |
| F-106 | 032 | fixed | Delivery-baseline cites delivery v017 with its hash and approvals (lines 39 and 112). |
| F-107 | 032 | fixed | A new sponsor allowance is needed before any listed test or shared-file change (lines 113, 124). |
| F-108 | 034 | fixed | TASK-028 delivered under v041; not reopened. |
| F-109 | 034 | fixed | TASK-025 delivered under v041; not reopened. |
| F-110 | 038 | accepted-risk | komy accepted RISK-207 as risk-owner on 2026-12-15 (MANIFEST row 588, user-turn:2026-12-15/RISK-207: Accept (Recommended)). v048 lists RISK-207 among its accepted risks. |
| F-111 | 038 | fixed | As readiness-040 recorded. |
| F-112 | 038 | fixed | As readiness-040 recorded. |
| F-113 | 038 | fixed | As readiness-040 recorded. |
| F-114 | 039 | fixed | As readiness-040 recorded; v048 repeats the base search for its own changed lines (line 143). |
| F-115 | 039 | fixed | As readiness-040 recorded. |
| F-116 | 039 | fixed | As readiness-040 recorded. |
| F-117 | 039 | fixed | As readiness-040 recorded. |
| F-118 | 039 | fixed | As readiness-040 recorded. |
| F-119 | 039 | fixed | As readiness-040 recorded. |
| F-120 | 040 | withdrawn | TASK-045 and TASK-046 were delivered under v046 (pull requests 61 and 62, lines 62 and 63) and are not part of this packet, which changes no list or NFR-006 text (S3). Whether the choice was recorded in delivery is not visible here; see O-27. |
| F-121 | 040 | withdrawn | TASK-043 was delivered under v046 (pull request 59, line 60) and is not part of this packet; v048 keeps the check and lists byte-identical. |

Verdict: READY WITH ACCEPTED RISKS
