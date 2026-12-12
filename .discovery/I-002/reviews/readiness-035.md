# Review - readiness pass 035

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: readiness
Pass: 035
Reviewer-role: independent-challenger
Fresh-context: yes
Candidate: baselines/handoff/v040
Candidate-hash: sha256:a74dad69a5f8e4195738bdd658c982c73f842ad55d7250aa1ff1f95553de88e4
Inputs: .discovery/I-002/baselines/handoff/v040/MANIFEST.md and artifacts/07-execution-handoff.md in full (463 lines); the bundle's decision files by name and hash only. Parent baselines read in part to check traceability: delivery v011 06-delivery-map.md lines 123 to 124 and 299 to 310 (SLICE-010 record: Links, Includes, Packet-watch, Dependencies) and the matching-line listing for SLICE-010; requirements v029 02-requirements.md FR-016 (lines 2289 to 2303) and VER-027 (lines 2988 to 2992); design v017 ADR-024 in full. From .discovery/I-002/MANIFEST.md: line 18, baseline rows 157 to 159, approval row 208, Risks row 480 (RISK-013), state rows 861 to 863. Charter .discovery/_toolkit/roles/independent-challenger.md; CLAUDE.md; .discovery/pex.config (named in the dispatch, not needed beyond the charter); template .discovery/_toolkit/templates/initiative/REVIEW.md; earlier pass reviews/readiness-034.md in full, and the Verdict lines of readiness-001 to 033. Not checked, because I have no shell: the aggregate hash itself (I matched it against MANIFEST row 159 only), the clean tree and base SHA in the execution clone, `git diff`, and CI run 49035867757; readiness-034 recorded the same limits and what it could check of the base. Handoff v039 is withdrawn (MANIFEST row 158) and was not reviewed. The dispatch held no drafts or author reasoning. The packet's own preface (lines 18 to 30) explains how it answers readiness-034. It is part of the frozen candidate, and I checked its claims against the packet body rather than taking them as given.
Verdict: READY WITH ACCEPTED RISKS
Residual-risks: RISK-001, RISK-002, RISK-003, RISK-004, RISK-005, RISK-007, RISK-008, RISK-010, RISK-011, RISK-012, RISK-013, RISK-016, RISK-019, RISK-201, RISK-203, RISK-208, RISK-219, RISK-220, RISK-223, RISK-224. Packet line 95 lists them, and they match delivery v011's SLICE-010 Links (line 303). The MANIFEST "Risks" table names komy as risk-owner (RISK-013: row 480, accepted against requirements v022's wording; RISK-208 in its v017 wording). Q-187 (RISK-012's likelihood) stays open with the risk-owner and does not block. This review names these risks. It does not accept them.

v040 differs from v038 only where readiness-034 asked, and its parent changed to match: delivery v011 now links FR-016, VER-027's step 2 part and RISK-013 to SLICE-010. komy approved that (MANIFEST row 208, 23:38:19Z), and the packet cites it at lines 36 and 92. A planner could now fill the roadmap task's Goal, scope and criteria without deciding for himself how the four extra answers shape step 2. This pass raises no new finding. Everything readiness-034 found sound I spot-checked again: base and drift, the hosted-copy hold, the spike gate, the test lists, the stops and the approvals. Nothing I checked has changed. This review approves nothing and accepts no risk. The decision on v040 is komy's.

## What was checked and holds

- **Candidate and parents.** MANIFEST row 159 lists handoff/v040 as the candidate with this hash. The bundle names its parents as requirements v029, design v017 and delivery v011 (bundle MANIFEST lines 7 to 9), the same as packet lines 34 to 36. The delivery v011 hash matches MANIFEST row 157 (approved) and approval row 208. State rows 861 to 863 show the order: delivery v011 frozen, then approved, then v040 frozen at 23:39:14Z, one minute after that approval.
- **F-108 carried.** TASK-028 now:
  - links FR-016 and RISK-013 and verifies VER-027 (Links, Verification);
  - puts FR-016's step 2 part in scope, citing ADR-024 (7): experience changes only the roadmap's wording and learning steps; brooding, warmth method and warmth duration come only from the tables' rows;
  - adds the warmth-method word list to AC3's refused kinds;
  - adds AC4 over every experience choice, each flock-start, warmth and ground choice including "not sure", and day-old chicks with power "none" per type. AC4 checks that every number equals the tables, that experience changes wording and learning steps but no number, that every brooding and warmth value equals the tables' row, and that no unnamed warmth method or foundation design appears. It also has komy's product-owner inspection, as VER-027's Method requires.

  This matches FR-016's Acceptance-oracle and VER-027's Method. The Constraints add an S9 route for a roadmap value missing from the made-up tables, so no value gets written in. Residual-risk line 95 now includes RISK-013. To stay at 7 criteria, the county-note check moved to TASK-030 AC5, which now has VER-026 in its Verification list. Running that check once every step 2 part exists is sound.
- **F-109 carried.** TASK-025 has VER-017 in Verification, AC7 naming the part labels and any fallback callout wording, and the reading table in its Documentation.
- **Observations O-8 to O-11 taken up.** TASK-028 AC3 now lists the "every month" or "for the 3 years" statements, the first-reach month given as payback, profit per month dated too early, and hens laying beyond the tables' period. TASK-026 AC1 says "any number, wrong or equal to the tables". Line 75 has the lead record the standing approval in each task file first. The TASK-025 Constraints send missing stored heights to S9.
- **Shape.** 8 tasks with 7 criteria each (56). Each criterion names an environment, fixtures, a tolerance, a method and an evidence owner. Each task traces to SLICE-010, its requirements and its verification. Blocking questions: none. The packet names no source files and gives no estimates. Out-of-scope behaviour is explicit (lines 79 to 86 and each task's Out-of-scope).
- **Unchanged since v038, spot-checked.**
  - Base-sha 4aedfda and the T-044 drift assessment, "packet-only" (lines 49 to 63). Delivery v011 still names 5407f99 as its base and asks for the drift to be assessed before approval (line 309). The packet does that.
  - The hosted-copy hold and S11, and TASK-032 waiting for the end of I-001's test. This is stricter than delivery v011's "open I-001 window" (line 310).
  - The spike gate and S12.
  - The test lists and the sponsor's allowance still to be recorded (line 93, S1).

## Findings

None new.

### Observations (builder or lead settles; not findings)
- O-12. FR-016 and ADR-024 (7) also have the ground answer give a drainage note for sloping or wet ground. TASK-028 AC4 checks numbers, warmth and "no foundation or raised-floor design", but not where the drainage note shows on step 2. FR-016's Acceptance-oracle and VER-027 do not ask for this either, so it is not a readiness gap. If step 2 is meant to repeat the note, the builder should show it from the engine output, and the TASK-028 evidence summary for komy's inspection should mention it.
- O-13. TASK-028 In-scope says a step 2 reply with a siting distance is withheld (VER-026), as part of AC3. AC3's verification column is VER-003, and VER-026 is not in TASK-028's Verification list. The behaviour is checked either way: AC3 here, and TASK-030 AC5 over the finished page. Only the cross-reference is loose.
- O-8 to O-11 (readiness-034) were taken up in v040, as noted above. They lapse.

## Closure of earlier findings
> One row per finding from every earlier pass. Closure is exactly one of fixed,
> withdrawn, disputed (the note answers the author's reason) or accepted-risk
> (the note cites the RISK-NNN a human accepted with pex.sh risk accept).
> Closures for F-001 to F-107 stand as readiness-034 recorded them. Nothing in
> v040 changes the parts of the packet they rest on.

| Finding | Pass | Closure | Note |
| --- | --- | --- | --- |
| F-001 | 001 | fixed | As readiness-034 recorded. |
| F-002 | 001 | fixed | As readiness-034 recorded. Prohibited-paths restated (line 42). |
| F-003 | 001 | fixed | As readiness-034 recorded. |
| F-004 | 001 | fixed | As readiness-034 recorded. |
| F-005 | 001 | fixed | As readiness-034 recorded. |
| F-006 | 001 | fixed | As readiness-034 recorded. |
| F-007 | 001 | fixed | As readiness-034 recorded. |
| F-008 | 001 | fixed | As readiness-034 recorded. TASK-032 Rollback (line 448). |
| F-009 | 001 | fixed | As readiness-034 recorded. |
| F-010 | 002 | fixed | S10 carried (line 112). |
| F-011 | 003 | fixed | As readiness-034 recorded. |
| F-012 | 003 | fixed | As readiness-034 recorded. |
| F-013 | 004 | fixed | As readiness-034 recorded. |
| F-014 | 004 | fixed | As readiness-034 recorded. Q-097 in prose (line 87). |
| F-015 | 005 | withdrawn | As readiness-006 recorded. |
| F-016 | 005 | withdrawn | Superseded by F-017. |
| F-017 | 006 | fixed | As readiness-034 recorded. |
| F-018 | 006 | fixed | As readiness-034 recorded. |
| F-019 | 007 | fixed | As readiness-034 recorded. |
| F-020 | 007 | fixed | As readiness-034 recorded. |
| F-021 | 007 | fixed | As readiness-034 recorded. |
| F-022 | 008 | withdrawn | As readiness-009 recorded. |
| F-023 | 009 | withdrawn | As readiness-010 recorded. |
| F-024 | 010 | withdrawn | As readiness-011 recorded. |
| F-025 | 010 | fixed | As readiness-034 recorded. |
| F-026 | 011 | fixed | As readiness-034 recorded. |
| F-027 | 012 | fixed | As readiness-034 recorded. |
| F-028 | 012 | fixed | As readiness-034 recorded. |
| F-029 | 013 | fixed | As readiness-034 recorded. |
| F-030 | 013 | fixed | Planner stays on under v018 (TASK-032 Rollout, AC7). |
| F-031 | 013 | fixed | As readiness-034 recorded. |
| F-032 | 013 | fixed | TASK-032 AC7 checks one end state, "on". |
| F-033 | 014 | fixed | As readiness-034 recorded. |
| F-034 | 014 | fixed | As readiness-034 recorded. |
| F-035 | 014 | fixed | As readiness-034 recorded. |
| F-036 | 015 | fixed | As readiness-034 recorded. |
| F-037 | 015 | fixed | As readiness-034 recorded. |
| F-038 | 015 | fixed | As readiness-034 recorded. |
| F-039 | 016 | withdrawn | As readiness-017 recorded. |
| F-040 | 016 | withdrawn | Superseded by F-047. |
| F-041 | 017 | fixed | As readiness-034 recorded. |
| F-042 | 017 | fixed | As readiness-034 recorded. |
| F-043 | 017 | fixed | As readiness-034 recorded. |
| F-044 | 017 | fixed | As readiness-034 recorded. |
| F-045 | 017 | fixed | As readiness-034 recorded. |
| F-046 | 017 | fixed | As readiness-034 recorded. S5 carried (line 107). |
| F-047 | 017 | fixed | TASK-032 runs only after I-001's 8-day test has ended (lines 70, 164; S11; TASK-032 AC1). |
| F-048 | 017 | fixed | As readiness-034 recorded. |
| F-049 | 018 | fixed | As readiness-034 recorded. |
| F-050 | 018 | withdrawn | Superseded by F-056. |
| F-051 | 018 | withdrawn | Superseded by F-057. |
| F-052 | 018 | withdrawn | Superseded by F-058. |
| F-053 | 018 | withdrawn | Superseded by F-059. |
| F-054 | 019 | fixed | As readiness-034 recorded; no RISK id, so not accepted-risk. |
| F-055 | 019 | fixed | As readiness-034 recorded. |
| F-056 | 019 | fixed | As readiness-034 recorded. |
| F-057 | 019 | fixed | As readiness-034 recorded. |
| F-058 | 019 | fixed | As readiness-034 recorded. |
| F-059 | 019 | fixed | As readiness-034 recorded. |
| F-060 | 020 | fixed | As readiness-034 recorded. |
| F-061 | 020 | fixed | As readiness-034 recorded. |
| F-062 | 020 | fixed | As readiness-034 recorded. |
| F-063 | 020 | fixed | As readiness-034 recorded. |
| F-064 | 020 | fixed | As readiness-034 recorded. |
| F-065 | 020 | fixed | As readiness-034 recorded. |
| F-066 | 021 | fixed | As readiness-034 recorded; no RISK id, so not accepted-risk. |
| F-067 | 021 | fixed | As readiness-034 recorded. |
| F-068 | 021 | fixed | As readiness-034 recorded. |
| F-069 | 022 | withdrawn | As readiness-029 recorded. |
| F-070 | 022 | withdrawn | As readiness-029 recorded. |
| F-071 | 023 | withdrawn | As readiness-029 recorded. |
| F-072 | 023 | fixed | As readiness-034 recorded. |
| F-073 | 023 | fixed | As readiness-034 recorded. |
| F-074 | 023 | fixed | As readiness-034 recorded. |
| F-075 | 023 | fixed | As readiness-034 recorded. |
| F-076 | 023 | fixed | The reading before each merge now covers every task that adds lines, TASK-025 included (line 75; AC7 of TASK-025 to TASK-030; S4). |
| F-077 | 023 | fixed | As readiness-034 recorded. |
| F-078 | 024 | fixed | As readiness-034 recorded. |
| F-079 | 024 | fixed | As readiness-034 recorded. |
| F-080 | 024 | fixed | As readiness-034 recorded. |
| F-081 | 024 | fixed | As readiness-034 recorded. |
| F-082 | 025 | fixed | As readiness-034 recorded. |
| F-083 | 025 | fixed | As readiness-034 recorded. |
| F-084 | 025 | fixed | As readiness-034 recorded. |
| F-085 | 025 | fixed | As readiness-034 recorded. |
| F-086 | 026 | fixed | As readiness-034 recorded. |
| F-087 | 026 | fixed | As readiness-034 recorded. |
| F-088 | 026 | fixed | As readiness-034 recorded. |
| F-089 | 027 | fixed | As readiness-034 recorded. |
| F-090 | 027 | fixed | As readiness-034 recorded. |
| F-091 | 027 | fixed | As readiness-034 recorded. |
| F-092 | 028 | withdrawn | As readiness-029 recorded. |
| F-093 | 028 | withdrawn | As readiness-029 recorded. |
| F-094 | 029 | withdrawn | As readiness-030 recorded. |
| F-095 | 029 | withdrawn | As readiness-030 recorded. |
| F-096 | 029 | withdrawn | As readiness-030 recorded. |
| F-097 | 030 | fixed | As readiness-034 recorded. SLICE-010's test changes need a new allowance (line 93). |
| F-098 | 030 | fixed | As readiness-034 recorded. |
| F-099 | 030 | fixed | As readiness-034 recorded. |
| F-100 | 030 | fixed | As readiness-034 recorded. |
| F-101 | 030 | fixed | The preface (lines 10 to 17) names v037 as finished and invalidated, and the slice, parents and tasks of this packet. |
| F-102 | 030 | fixed | RISK-207 is not linked to SLICE-010. The packet's list (line 95) matches delivery v011's links (line 303). |
| F-103 | 030 | fixed | As readiness-034 recorded. |
| F-104 | 032 | fixed | Hosted-copy hold restated (line 41), S11 (line 113), TASK-032 AC1. |
| F-105 | 032 | fixed | Reading before each merge carried (line 75; S4; AC7 in TASK-025 to TASK-030). |
| F-106 | 032 | fixed | The Delivery-baseline now cites delivery v011 with its hash and komy's 23:38:19Z approval (lines 36, 92; MANIFEST rows 157, 208). |
| F-107 | 032 | fixed | A new sponsor allowance is needed before any listed test change (line 93, S1). |
| F-108 | 034 | fixed | Option (a) taken. TASK-028 links FR-016 and RISK-013 and verifies VER-027. In-scope carries FR-016's step 2 part per ADR-024 (7). AC3 refuses the warmth-method word list. AC4 covers every experience, flock-start, warmth and ground choice, "not sure" and day-old chicks with power "none", with komy's inspection. Line 95 lists RISK-013. Delivery v011 SLICE-010 agrees (lines 124, 303, 307), approved by komy (MANIFEST row 208). RISK-013 was accepted by komy as risk-owner (MANIFEST row 480). |
| F-109 | 034 | fixed | TASK-025 has VER-017 in Verification, AC7 (reading of the part labels and any fallback callout wording) and the reading table in its Documentation. |

Verdict: READY WITH ACCEPTED RISKS
