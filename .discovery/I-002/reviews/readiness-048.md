# Review - readiness pass 048

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: readiness
Pass: 048
Reviewer-role: independent-challenger
Fresh-context: yes
Candidate: baselines/handoff/v055
Candidate-hash: sha256:c81a53f7128477d33d8b30cdcf63f71b9b33dfed6bbd21a4dc5ea4403d2d3bc1
Inputs: I read all of .discovery/I-002/baselines/handoff/v055/: MANIFEST.md and artifacts/07-execution-handoff.md (453 lines). I only checked that DEC-015, DEC-016 and DEC-037 are listed. From .discovery/I-002/MANIFEST.md I read: the Base-sha (line 37), the baseline rows for design v040, delivery v021, handoff v054 (invalidated) and v055 (candidate, with the dispatch's hash, row 219), approval rows 296 to 306, Q-227 to Q-231 (rows 537 to 541), the Risks rows for every RISK id the packet lists, and workflow rows 1187 to 1193. From delivery v021 (06-delivery-map.md) I read the SLICE-014 "Now" text (lines 1260 to 1337), the SLICE-014 record (lines 1870 to 1880), the SLICE-013 carry-over rows (lines 1000 to 1007) and the dependency rows (lines 1784 to 1786). From design v040 I read 04-system-design.md "Rollback" (lines 1753 to 1792) and the ADR-007 text near "restore". From requirements v041 I read the headings of VER-021 and VER-030. I also read the charter, CLAUDE.md, the REVIEW template and readiness-047 in full. I have no shell, so I did not recompute any hash and did not check the execution repository, CI or the hosted copy. The dispatch included background from the coordinator session: owner answers whose author is not established. I did not use it as evidence. Every fact I rely on comes from MANIFEST.md or the frozen baselines. The session's memory index lists standing approvals. I used none of them.
Verdict: READY WITH ACCEPTED RISKS
Residual-risks: RISK-002, RISK-003, RISK-008, RISK-201, RISK-205, RISK-210, RISK-212, RISK-213, RISK-220, RISK-224, RISK-226, RISK-229, RISK-230

Notes on the residual risks:
- These are the packet's own list (line 108). Each has an `accepted` row by komy as risk-owner in MANIFEST's Risks table: RISK-002 and RISK-008 (rows 607 and 611, 2026-12-11), RISK-003 (row 608, design v031 wording, 2026-12-18), RISK-201 (row 618, 2026-12-25), RISK-205, RISK-210, RISK-212, RISK-213, RISK-220, RISK-224 and RISK-226 (rows 627 to 648, design v014, 2026-12-11), and RISK-229 and RISK-230 (rows 652 and 653, 2026-12-30). The packet's dates match those rows.
- Sensitive workflows running without the live acceptance run (Q-097) are also carried, as komy's earlier acceptance, not as a RISK id.
- This review accepts none of them.

v055 is a new packet for SLICE-014, the harm pause: TASK-061 to TASK-068 from main c95909a. The base, the parents, komy's four answers (Q-227 to Q-230) and the risk list all check out against MANIFEST. Every task has 3 to 7 criteria. Each criterion names an input, an output, an environment, fixtures, a tolerance, a method and an owner, and its VER id is in its task's Verification line. No finding blocks. One medium finding, F-145, is a real contradiction. TASK-067's restore rehearsal needs the pots reconciled with the new kept and held states, but the packet says the reconcile stays "as built", and no task is given the job of extending it. If nothing changes, the planner stops at TASK-067 under S9 or S1. Nothing goes wrong silently. Two low findings follow.

This review approves nothing and accepts no risk.

## What was checked and holds
- **Candidate and parents.** The bundle's parents are requirements v041, design v040 and delivery v021, with Previous v054. MANIFEST rows 217 and 218 mark design v040 and delivery v021 approved, row 214 marks v054 invalidated, and row 219 marks v055 as the candidate with the dispatch's hash. The approval receipts the packet quotes (lines 100 to 102) match rows 303 to 306.
- **Repository.** The packet gives the repository, target branch `main` and Base-sha c95909a534d5fa3d8cbb4cff21cab62c41db4977 (lines 41 to 44). MANIFEST's Repository block reads the same value (line 37), so S7's drift check compares against the right base. The move from 973f784 is v054's own four merges (line 54).
- **Blocking questions.** None. Q-227 to Q-230 are answered by komy (MANIFEST rows 537 to 540). The packet places each one:
  - Q-227 (a) becomes TASK-061.
  - Q-228 (a) is SLICE-015's.
  - Q-229 (a) keeps the runbooks byte-identical.
  - Q-230 (b) means no sitting and the hosted-copy hold (S11).
  Q-231 belongs before SLICE-016 and does not touch this packet.
- **Shape and trace.** Criteria per task:
  - TASK-061: 5
  - TASK-062: 7
  - TASK-063: 6
  - TASK-064: 6
  - TASK-065: 7
  - TASK-066: 7
  - TASK-067: 3
  - TASK-068: 4

  Each task links to SLICE-014 and its FR, ADR and RISK ids. No estimates are given. Every file the packet names is a limit (a prohibited or byte-identical file), a kept test, or an evidence path. None of them tells the builder which file to change.
- **Delivery v021 carried in full.** The packet carries everything delivery v021 lists:
  - the restore count way (TASK-067);
  - the whole fast-check order, with an invalid form at 60 and during a pause (TASK-062 AC4);
  - the small fixes (TASK-061);
  - the finding-step scope with farmer R's variant (S21, TASK-064 AC4);
  - no alert sent inside a farmer's request (S20);
  - no shared file changed (S18);
  - the 2027-01-12 rerun rule.

  The packet cites VER-021 instead of delivery's "VER-030 (alert (c) forms)" (line 75). That is right: in requirements v041, VER-021 is FR-012's alert verification and VER-030 covers the daily limits. VER-030 is used correctly for TASK-062 AC4.
- **Kept-test allowance.** K2 lists exactly the lines, the property each line serves and the test that now covers it (lines 139 to 144). Until K2 is recorded, any test failure is S1. The task order says what happens if K2 is late (line 166).
- **Uncertainties are labelled as such, each with its stop.** These are:
  - VER-029's automated part (S9);
  - the pause message;
  - a Confirm on a noticed step 1 during a pause;
  - a held start counting toward the 5;
  - the word-list fixture (S3);
  - rollback while a pause is in force;
  - the interim state between TASK-062 and TASK-063;
  - the kept tests the slice touches (S1).
- **Out of scope is explicit** in each task. komy-only points K1 to K3 are kept apart from what the standing approval covers, and each answer is left empty.

## Findings

### F-145 - [medium, non-blocking] TASK-067's restore rehearsal needs the reconcile to restore kept and held states, but the packet says the reconcile stays "as built" and no task extends it
- Where: 07-execution-handoff.md, in these places:
  - TASK-067 Fixed-decisions: "ADR-007 (2) and ADR-019 (3) (the reconcile as built)" (line 403).
  - TASK-067 Out-of-scope: "other restore steps' commands, which exist on main and stay as built" (line 402).
  - TASK-067 AC2: plans "kept, held and inside their release times", then "both pots' set-asides match the plans' release facts" (line 418).
  - TASK-063 In-scope, which names only "the tidy-up copying a lost kept time back" (line 255).
  - Repository facts: "no harm pause ... exists in the planner code" at c95909a (line 56).
  - Design v040 "Rollback" step (2) (04-system-design.md lines 1772 to 1778) and ADR-007 (6).
- Problem: Design step (2) says the reconcile works "from the release facts each plan row holds (first start, kept time, held mark and its date)". It re-creates the entry of a plan that is kept or held, and it "give[s] a restored entry the plan's kept or held state if the restore point lost it". ADR-007 (6) says the plan row keeps the held mark and its date for exactly this step. But the "held until resume" mark, its date, the kept-during-a-pause time and the withdrawal by a finding are all new in this packet (TASK-063 and TASK-064). The reconcile on main at c95909a cannot know them. Even so, TASK-067 fixes the reconcile "as built", and no other task is given the job of teaching it the new states. Re-recording the finding in step (5) cannot make up for this either. The finding step's scope leaves out plans "already withdrawn by a finding" (S21), and the planner database still says those plans are withdrawn. So a restored platform entry that has lost its held mark is never marked again. The same gap applies to "clear every running text and picture attempt" once remake attempts exist (TASK-066).
- Why it matters: As written, TASK-067 AC2 cannot pass for held and withdrawn plans unless the reconcile changes, and the packet forbids that. A planner who follows the packet stops at TASK-067 under S1 or S9, after six tasks are built. A planner who quietly extends the reconcile breaks the packet's Out-of-scope line. The design already decides what the reconcile must do, so the gap is in assigning the work, not in a decision.
- Requested change: Name the task that extends the restore reconcile, inside `apps/planner/`, to honour the kept, held and withdrawn states and the remake attempts. TASK-063 and TASK-066 are natural places, or TASK-067 itself, with its Out-of-scope line narrowed. Then add a criterion that a platform entry which lost its kept or held state at the restore point gets it back.

### F-146 - [low] "Byte-identical" and "no existing test line changes" are measured against Base-sha, which once TASK-061 merges no longer holds for the K2 lines
- Where: these lines all measure against Base-sha:
  - TASK-062 Constraints ("kept TASK-056 and TASK-057 tests byte-identical", line 222) and AC4 (line 237);
  - the "no existing test line changes" and `git diff <Base-sha>` criteria of TASK-062 to TASK-067 (for example lines 240, 276 and 419).
  The rule they conflict with is "Planner tests at the base" (line 137).
- Problem: Once TASK-061 merges, `git diff <Base-sha>` at any later task head shows TASK-061's allowed test-line changes in `tests/test_planner_task056.py`, `tests/test_planner_task057.py` and `tests/test_planner_task059.py`. Read literally, the later criteria fail. The intended reading is clear from line 137 ("except as below"), but a tester checking the diff has to supply it.
- Why it matters: It is small. The likely result is a false S1 that the lead then clears.
- Requested change: Say that from TASK-062 on, "byte-identical" and "no existing test line changes" mean nothing beyond the lines TASK-061 changed under K2.

### F-147 - [low] Nothing says whether TASK-068 needs TASK-061 merged first, and what happens if K2 never comes
- Where: these places:
  - Task order items 1 and 3 (lines 166 and 168), which let TASK-061 run "between two later tasks as soon as K2 is recorded" and finish the slice "when TASK-068 has merged";
  - TASK-068 AC4 (line 453), which expects "the only changed existing test lines those TASK-061 lists, each with komy's K2 receipt", and cites only the flake rule;
  - S8.
- Problem: If K2 is late, nothing places TASK-061 before TASK-068. TASK-068's AC4 then reads as if TASK-061 had merged. Its full-suite run also leaves out the 2027-01-12 rerun rule, which still applies while TASK-061 is unmerged. And TASK-068's closed-copy run uses `tests/planner_closed_copy.py`, whose sibling test TASK-061 fixes. Until that fix lands, an unrelated worker log line there is S1 (line 48).
- Why it matters: It does not block, because S8 makes the task wait. But the last task's pass condition depends on an order the packet does not state.
- Requested change: Say that TASK-061 must merge before TASK-068 starts, with S8 holding TASK-068 if K2 is not recorded. Or else give TASK-068's AC4 the 2027-01-12 rule and drop its K2 clause when TASK-061 has not merged.

### Observations (builder or lead settles; not findings)
- O-62. (carries O-56) Line 10 calls the text a "Draft for the next handoff freeze after v054". The frozen text is v055.
- O-63. (carries O-57) Delivery v021 and design v040 were approved by komy directly (rows 303 to 306), not under the standing approval, so O-57's question does not arise for this packet's parents. Whether the standing approval also covers the Gate 6 authorization of this packet is for a human to say.
- O-64. K1 (line 86) covers "any other new farmer-facing line or new line with a Swahili version". Delivery v021 also names "any new line on komy's page" (line 1316). ADR-023 leaves back-office labels to the building team, so the narrower reading is defensible. The lead may still want to say so to komy when K1 is asked.
- O-65. TASK-063 AC3's "6th submit from that address after the resume" depends on the per-address map, which is kept in memory per web process and forgotten at the end of each Kenyan day (DEC-015, RISK-204). The fixture should resume on the same EAT day, on the same process, with no restart in between. This is the same point as F-143.
- O-66. MANIFEST row 305 records the data-owner answer as "Approve (Recommended)" with the receipt "user-turn:2026-12-30/Data Approve (Recommended)". The packet copies the receipt exactly (line 101). The label difference is MANIFEST's own convention, not a packet issue.
- O-67. In TASK-067, a re-recorded harm report opens the pause at the time it is re-recorded, not at the original time. komy's page will show that later date (TASK-062 Observability). The lead may want to mention this in a restore.

## Closure of earlier findings
> Closures for F-001 to F-140 stand as readiness-047 recorded them. v055 is a
> new packet, and it changes nothing they rest on.

| Finding | Pass | Closure | Note |
| --- | --- | --- | --- |
| F-001 | 001 | fixed | As readiness-047 recorded. |
| F-002 | 001 | fixed | As readiness-047 recorded. |
| F-003 | 001 | fixed | As readiness-047 recorded. |
| F-004 | 001 | fixed | As readiness-047 recorded. |
| F-005 | 001 | fixed | As readiness-047 recorded. |
| F-006 | 001 | fixed | As readiness-047 recorded. |
| F-007 | 001 | fixed | As readiness-047 recorded. |
| F-008 | 001 | fixed | As readiness-047 recorded. |
| F-009 | 001 | fixed | As readiness-047 recorded. |
| F-010 | 002 | fixed | As readiness-047 recorded. |
| F-011 | 003 | fixed | As readiness-047 recorded. |
| F-012 | 003 | fixed | As readiness-047 recorded. |
| F-013 | 004 | fixed | As readiness-047 recorded. |
| F-014 | 004 | fixed | As readiness-047 recorded. |
| F-015 | 005 | withdrawn | As readiness-047 recorded. |
| F-016 | 005 | withdrawn | As readiness-047 recorded. |
| F-017 | 006 | fixed | As readiness-047 recorded. |
| F-018 | 006 | fixed | As readiness-047 recorded. |
| F-019 | 007 | fixed | As readiness-047 recorded. |
| F-020 | 007 | fixed | As readiness-047 recorded. |
| F-021 | 007 | fixed | As readiness-047 recorded. |
| F-022 | 008 | withdrawn | As readiness-047 recorded. |
| F-023 | 009 | withdrawn | As readiness-047 recorded. |
| F-024 | 010 | withdrawn | As readiness-047 recorded. |
| F-025 | 010 | fixed | As readiness-047 recorded. |
| F-026 | 011 | fixed | As readiness-047 recorded. |
| F-027 | 012 | fixed | As readiness-047 recorded. |
| F-028 | 012 | fixed | As readiness-047 recorded. |
| F-029 | 013 | fixed | As readiness-047 recorded. |
| F-030 | 013 | fixed | As readiness-047 recorded. |
| F-031 | 013 | fixed | As readiness-047 recorded. |
| F-032 | 013 | fixed | As readiness-047 recorded. |
| F-033 | 014 | fixed | As readiness-047 recorded. |
| F-034 | 014 | fixed | As readiness-047 recorded. |
| F-035 | 014 | fixed | As readiness-047 recorded. |
| F-036 | 015 | fixed | As readiness-047 recorded. |
| F-037 | 015 | fixed | As readiness-047 recorded. |
| F-038 | 015 | fixed | As readiness-047 recorded. |
| F-039 | 016 | withdrawn | As readiness-047 recorded. |
| F-040 | 016 | withdrawn | As readiness-047 recorded. |
| F-041 | 017 | fixed | As readiness-047 recorded. |
| F-042 | 017 | fixed | As readiness-047 recorded. |
| F-043 | 017 | fixed | As readiness-047 recorded. |
| F-044 | 017 | fixed | As readiness-047 recorded. |
| F-045 | 017 | fixed | As readiness-047 recorded. |
| F-046 | 017 | fixed | As readiness-047 recorded. |
| F-047 | 017 | fixed | As readiness-047 recorded. |
| F-048 | 017 | fixed | As readiness-047 recorded. |
| F-049 | 018 | fixed | As readiness-047 recorded. |
| F-050 | 018 | withdrawn | As readiness-047 recorded. |
| F-051 | 018 | withdrawn | As readiness-047 recorded. |
| F-052 | 018 | withdrawn | As readiness-047 recorded. |
| F-053 | 018 | withdrawn | As readiness-047 recorded. |
| F-054 | 019 | fixed | As readiness-047 recorded. |
| F-055 | 019 | fixed | As readiness-047 recorded. |
| F-056 | 019 | fixed | As readiness-047 recorded. |
| F-057 | 019 | fixed | As readiness-047 recorded. |
| F-058 | 019 | fixed | As readiness-047 recorded. |
| F-059 | 019 | fixed | As readiness-047 recorded. |
| F-060 | 020 | fixed | As readiness-047 recorded. |
| F-061 | 020 | fixed | As readiness-047 recorded. |
| F-062 | 020 | fixed | As readiness-047 recorded. |
| F-063 | 020 | fixed | As readiness-047 recorded. |
| F-064 | 020 | fixed | As readiness-047 recorded. |
| F-065 | 020 | fixed | As readiness-047 recorded. |
| F-066 | 021 | fixed | As readiness-047 recorded. |
| F-067 | 021 | fixed | As readiness-047 recorded. |
| F-068 | 021 | fixed | As readiness-047 recorded. |
| F-069 | 022 | withdrawn | As readiness-047 recorded. |
| F-070 | 022 | withdrawn | As readiness-047 recorded. |
| F-071 | 023 | withdrawn | As readiness-047 recorded. |
| F-072 | 023 | fixed | As readiness-047 recorded. |
| F-073 | 023 | fixed | As readiness-047 recorded. |
| F-074 | 023 | fixed | As readiness-047 recorded. |
| F-075 | 023 | fixed | As readiness-047 recorded. |
| F-076 | 023 | fixed | As readiness-047 recorded. |
| F-077 | 023 | fixed | As readiness-047 recorded. |
| F-078 | 024 | fixed | As readiness-047 recorded. |
| F-079 | 024 | fixed | As readiness-047 recorded. |
| F-080 | 024 | fixed | As readiness-047 recorded. |
| F-081 | 024 | fixed | As readiness-047 recorded. |
| F-082 | 025 | fixed | As readiness-047 recorded. |
| F-083 | 025 | fixed | As readiness-047 recorded. |
| F-084 | 025 | fixed | As readiness-047 recorded. |
| F-085 | 025 | fixed | As readiness-047 recorded. |
| F-086 | 026 | fixed | As readiness-047 recorded. |
| F-087 | 026 | fixed | As readiness-047 recorded. |
| F-088 | 026 | fixed | As readiness-047 recorded. |
| F-089 | 027 | fixed | As readiness-047 recorded. |
| F-090 | 027 | fixed | As readiness-047 recorded. |
| F-091 | 027 | fixed | As readiness-047 recorded. |
| F-092 | 028 | withdrawn | As readiness-047 recorded. |
| F-093 | 028 | withdrawn | As readiness-047 recorded. |
| F-094 | 029 | withdrawn | As readiness-047 recorded. |
| F-095 | 029 | withdrawn | As readiness-047 recorded. |
| F-096 | 029 | withdrawn | As readiness-047 recorded. |
| F-097 | 030 | fixed | As readiness-047 recorded. |
| F-098 | 030 | fixed | As readiness-047 recorded. |
| F-099 | 030 | fixed | As readiness-047 recorded. |
| F-100 | 030 | fixed | As readiness-047 recorded. |
| F-101 | 030 | fixed | As readiness-047 recorded. |
| F-102 | 030 | fixed | As readiness-047 recorded. |
| F-103 | 030 | fixed | As readiness-047 recorded. |
| F-104 | 032 | fixed | The hosted-copy hold is restated for this packet (line 44), with S11 (line 126). |
| F-105 | 032 | fixed | As readiness-047 recorded. |
| F-106 | 032 | fixed | Delivery v021 is cited with its hash and approval (lines 39 and 102), and MANIFEST row 306 holds it. |
| F-107 | 032 | fixed | As readiness-047 recorded. |
| F-108 | 034 | fixed | As readiness-047 recorded. |
| F-109 | 034 | fixed | As readiness-047 recorded. |
| F-110 | 038 | accepted-risk | It was about RISK-207, which komy accepted (MANIFEST Risks row 635). Delivery v021 marks RISK-207 not applicable to SLICE-014 (no shared file is edited), and S18 stops any shared-file change. |
| F-111 | 038 | fixed | As readiness-047 recorded. |
| F-112 | 038 | fixed | As readiness-047 recorded. |
| F-113 | 038 | fixed | As readiness-047 recorded. |
| F-114 | 039 | fixed | As readiness-047 recorded. |
| F-115 | 039 | fixed | As readiness-047 recorded. |
| F-116 | 039 | fixed | As readiness-047 recorded. |
| F-117 | 039 | fixed | As readiness-047 recorded. |
| F-118 | 039 | fixed | As readiness-047 recorded. |
| F-119 | 039 | fixed | As readiness-047 recorded. |
| F-120 | 040 | withdrawn | As readiness-047 recorded. |
| F-121 | 040 | withdrawn | As readiness-047 recorded. |
| F-122 | 041 | withdrawn | As readiness-047 recorded. |
| F-123 | 041 | withdrawn | As readiness-047 recorded. |
| F-124 | 041 | withdrawn | As readiness-047 recorded. |
| F-125 | 041 | withdrawn | As readiness-047 recorded. |
| F-126 | 041 | withdrawn | As readiness-047 recorded. |
| F-127 | 042 | fixed | As readiness-047 recorded. |
| F-128 | 042 | fixed | As readiness-047 recorded. |
| F-129 | 042 | fixed | As readiness-047 recorded. |
| F-130 | 042 | fixed | As readiness-047 recorded. |
| F-131 | 042 | fixed | As readiness-047 recorded. |
| F-132 | 042 | fixed | MANIFEST's Base-sha again matches the packet: c95909a (MANIFEST line 37; packet lines 43, 44 and 58). |
| F-133 | 042 | fixed | As readiness-047 recorded. |
| F-134 | 043 | fixed | As readiness-047 recorded. |
| F-135 | 043 | fixed | As readiness-047 recorded. |
| F-136 | 044 | withdrawn | As readiness-047 recorded. |
| F-137 | 045 | fixed | As readiness-047 recorded. |
| F-138 | 045 | fixed | v055 carries the same start rule and flake rule for its own base, c95909a (line 48). |
| F-139 | 045 | fixed | MANIFEST's Base-sha reads c95909a (line 37), and S7 says so (line 122). |
| F-140 | 046 | withdrawn | As readiness-047 recorded. |
| F-141 | 047 | fixed | v055's Prohibited-paths (a) now names the protected picture modules one by one: the picture request builder, client, provider, stand-in and status record modules and `picture_record.json` (line 45). It also says the picture loop and pot may change only for the harm pause and ADR-019's remake rule, and `money_count.py` stays byte-identical, so the Claude pot is no longer caught by the list. The v054 subject (TASK-056, TASK-058) was merged under the lead's ruling (MANIFEST row 302). |
| F-142 | 047 | fixed | TASK-061 fixes it as komy chose (Q-227 (a)). The key separates forms by raw status, type, code and `retry-after` presence and holds no free text (Outcome and In-scope, lines 176 and 183), and AC1 tests this (line 199). Message-only variants stay one form, and RISK-205's reading is kept. |
| F-143 | 047 | withdrawn | It was about TASK-059 AC1's restart ordering. TASK-059 is merged (pull request 73) and v054 is invalidated (row 214). v055 has no such criterion, and the same point is noted for TASK-063 AC3 as O-65. |
| F-144 | 047 | withdrawn | It was about TASK-056's day-row delegation. TASK-056 is merged (pull request 70) under the lead's ruling (row 302). v055 fixes the count as the `starts` column of TASK-056's day table (delivery v021 SLICE-014 Includes), and TASK-067 sets that one value. |

Verdict: READY WITH ACCEPTED RISKS
