# Review - readiness pass 036

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: readiness
Pass: 036
Reviewer-role: independent-challenger
Fresh-context: yes
Candidate: baselines/handoff/v041
Candidate-hash: sha256:95ece9ccda0bdb992ba6b7f520014e140490991b4b594477e21c6798240db6e8
Inputs: .discovery/I-002/baselines/handoff/v041/MANIFEST.md and artifacts/07-execution-handoff.md in full (536 lines); bundle decision DEC-037 in full, the other decision files by name and hash only. Parent baselines read in part to check traceability: design v020 ADR-003, ADR-011 and ADR-024 in full, and the 04-system-design.md matches for "for the slicer" and SPIKE-010 (lines 1643, 1657); delivery v012 06-delivery-map.md lines 221 to 240, 294 to 298 and 324 to 331 (SLICE-010 record). From .discovery/I-002/MANIFEST.md: line 18, lines 57 and 58, baseline rows 159 and 162 to 164, approval rows 212 to 216, question rows 411 and 412 (Q-191, Q-192), Risks rows 473 to 504, state rows 879 to 891. reviews/design-020.md line 51 (the "no higher" against "below" observation the packet cites). Charter .discovery/_toolkit/roles/independent-challenger.md; CLAUDE.md; .discovery/pex.config (named in the dispatch, not needed beyond the charter); template .discovery/_toolkit/templates/initiative/REVIEW.md; earlier pass reviews/readiness-035.md in full. Not checked, because I have no shell: the aggregate hash itself (I matched it against MANIFEST row 164 and the dispatch only), the bundle file hashes, the clean tree and base SHA in the execution clone, `git diff`, CI run 49035867757, and the execution repository's kept tests (I did not read the repository). The dispatch held no drafts or author reasoning. The packet's preface (lines 10 to 43) explains what v041 changes. It is part of the frozen candidate, and I checked its claims against the packet body and the parents rather than taking them as given.
Verdict: READY WITH ACCEPTED RISKS
Residual-risks: RISK-001, RISK-002, RISK-003, RISK-004, RISK-005, RISK-007, RISK-008, RISK-010, RISK-011, RISK-012, RISK-013, RISK-016, RISK-019, RISK-201, RISK-203, RISK-208, RISK-219, RISK-220, RISK-223, RISK-224

v040 was invalidated when TASK-025 hit stop S9 (MANIFEST rows 879 and 880). komy answered Q-191 and Q-192, design v020 and delivery v012 were approved (rows 215 and 216), and v041 rebuilds the packet on them. It adds TASK-033 before the spike and changes TASK-025, TASK-027 and TASK-029 where v020 requires it. A planner could fill the Goal, scope and criteria of every task, TASK-033 included, without making a business or architecture decision himself. This pass raises no new finding. The residual risks are unchanged from readiness-035. RISK-001 is now carried in its v020 wording, which komy accepted as risk-owner (row 473). This review approves nothing and accepts no risk. The decision on v041 is komy's.

## What was checked and holds

- **Candidate and parents.** MANIFEST row 164 lists handoff/v041 as the candidate with this hash, and line 18 and state row 891 agree. The bundle names requirements v029, design v020 and delivery v012 (bundle MANIFEST lines 7 to 9), with the same hashes as packet lines 69 to 71 and MANIFEST rows 162 and 163, both approved (rows 215, 216). v041 was frozen at 06:39:52Z, after the delivery v012 approval at 06:39:04Z. Lines 125 to 127 cite those approvals with their receipts.
- **TASK-033 matches its sources.** Its scope follows ADR-003 (9), ADR-024 (1a) and (8), and ADR-011 (3a), and delivery v012's SLICE-010 "Includes" (the input step that joins main only with the spike's yes):
  - seven fixed items with low, typical and high ends and a `use` column;
  - its own made-up source and approval records;
  - the loader refusing any other item;
  - build failure and startup refusal for a missing width row, out-of-order heights, or an empty placeholder interval;
  - "no source" stored as "no source", and the table's version among the versions used.

  It has 7 criteria. Each names environment, fixtures, tolerance, method and evidence owner. I worked ADR-011 (7)'s fixture numbers again. At 3 m the bounds are [2.15, 2.85], so the default 1.5 is raised to 2.15. At 9 m they are [2.45, 3.55], so 4.5 is lowered to 3.55. Fixture (iii)'s interval [2.15, 2.05] is empty. These agree with TASK-033 AC4 and TASK-029 AC1. Out-of-scope keeps production's approval enforcement (ADR-003 (5)) with SLICE-015, and the startup refusals cover what ADR-003 (9) adds to (5).
- **Spike gate unchanged.** TASK-033 and TASK-025 are held together until komy's yes. TASK-033 merges first, then TASK-025 (Clean-tree-policy line 76, Task order line 198, TASK-033 Rollout, TASK-025 Rollout). S12 (line 149) now stops both from merging. So nothing of SLICE-010 joins main before the yes, as delivery v012 requires (line 295).
- **TASK-025 follows design v020.** Inputs come only from TASK-033's stored outputs. All seven size labels show on the smallest house. Fixture (i) is drawn dashed with the `drawing.part_not_to_scale` label, and its drawn ridge height equals the placeholder (AC1). AC2 and AC3 add the fixture (i) samples. AC4 shows komy the dashed view. AC7 covers reading the new wording entry. A size missing from the stored outputs is S9, not a value written in (Constraints). This carries the "for the slicer" note (design v020 04-system-design line 1657).
- **TASK-027 and TASK-029.** Materials figures use the stored house-parts values, and a no-source part gives the no-figure line (TASK-027 In-scope, AC1; ADR-024 (1a)). TASK-029 AC1 covers stored values, fixtures (i) and (ii) shown and printed in both languages, and the joint drawing and materials check on fixture (i)'s plan (ADR-003 (9) note for the slicer).
- **Test allowance.** The one new changeable file, `tests/test_planner_fit_tables.py` (line 171), is limited to adding the new table, and the file's per-table checks must still pass. `tests/test_planner_fit_engine.py` stays kept. The sponsor's allowance for the v040 list plus this addition is to be recorded at the handoff authorisation (line 128). S1 stops any listed change made before that.
- **Hold and reading.** The hosted-copy hold and S11 now start at TASK-033 (lines 76, 148). The standing reading approval for TASK-026 to TASK-031 is to be recorded again by the lead at this packet's authorisation, because v040 is invalidated. TASK-033 and TASK-025 are outside it (line 110). TASK-033 adds no farmer-facing wording.
- **Shape.** 9 tasks with 7 criteria each (63). Each task traces to SLICE-010, its requirements and its verification. Blocking questions: none (line 101). The packet names no source files and gives no estimates. Out-of-scope behaviour is explicit (lines 114 to 121 and each task's Out-of-scope). The residual-risk list (line 130) equals delivery v012's SLICE-010 risk links (line 326).
- **Unchanged since v040, spot-checked.** Base-sha 4aedfda and the T-044 drift assessment "packet-only" (lines 75, 83 to 98). Delivery v012 still names 5407f99 as its base (line 404), and the packet handles that as v040 did. The TASK-032 preconditions and S7. TASK-026, TASK-028, TASK-030 to TASK-032 are as readiness-035 found them, except for the references that changed from v017 to v020.

## Findings

None new.

### Observations (builder or lead settles; not findings)
- O-14. The preface (lines 34 to 35) says TASK-029 draws "fixtures (i) to (iii)". The body is right: fixture (iii) is a build refusal, tested in TASK-033 AC4, and TASK-029 In-scope names (i) and (ii). Only the preface wording is loose.
- O-15. ADR-011 (3a) says "door top no higher than the eave" (at or below) but writes the order strictly (D < H < E < R). TASK-033 AC4 takes the strict form, so a door as high as the eave is refused. It cites the design-020 observation (reviews/design-020.md line 51), which says the strict form governs. Delivery v012 carries the same case (line 330). This is a reading of approved wording, not a new decision. If komy meant to allow a door as high as the eave, he should say so at authorisation.
- O-16. Whether `tests/test_planner_fit_engine.py` and the other kept tests still pass when the engine output gains part sizes and a new table version depends on how those tests assert at 4aedfda, which I could not read. The packet routes any break to S10 and S1 rather than letting a test change, which is the right handling.
- O-12 and O-13 (readiness-035) stand unchanged in v041. TASK-028's In-scope, AC4 and Verification list are as before. They stay for the builder.

## Closure of earlier findings
> One row per finding from every earlier pass. Closure is exactly one of fixed,
> withdrawn, disputed (the note answers the author's reason) or accepted-risk
> (the note cites the RISK-NNN a human accepted with pex.sh risk accept).
> Closures for F-001 to F-109 stand as readiness-035 recorded them. v041 changes
> only the parts of the packet that design v020 requires, and none of those parts
> reopens an earlier finding. Line references below are to v041.

| Finding | Pass | Closure | Note |
| --- | --- | --- | --- |
| F-001 | 001 | fixed | As readiness-035 recorded. |
| F-002 | 001 | fixed | As readiness-035 recorded. Prohibited-paths restated (line 77), with TASK-033 evidence added. |
| F-003 | 001 | fixed | As readiness-035 recorded. |
| F-004 | 001 | fixed | As readiness-035 recorded. |
| F-005 | 001 | fixed | As readiness-035 recorded. |
| F-006 | 001 | fixed | As readiness-035 recorded. |
| F-007 | 001 | fixed | As readiness-035 recorded. |
| F-008 | 001 | fixed | As readiness-035 recorded. TASK-032 Rollback (line 521). |
| F-009 | 001 | fixed | As readiness-035 recorded. |
| F-010 | 002 | fixed | S10 carried (line 147). |
| F-011 | 003 | fixed | As readiness-035 recorded. |
| F-012 | 003 | fixed | As readiness-035 recorded. |
| F-013 | 004 | fixed | As readiness-035 recorded. |
| F-014 | 004 | fixed | As readiness-035 recorded. Q-097 in prose (line 122). |
| F-015 | 005 | withdrawn | As readiness-006 recorded. |
| F-016 | 005 | withdrawn | Superseded by F-017. |
| F-017 | 006 | fixed | As readiness-035 recorded. |
| F-018 | 006 | fixed | As readiness-035 recorded. |
| F-019 | 007 | fixed | As readiness-035 recorded. |
| F-020 | 007 | fixed | As readiness-035 recorded. |
| F-021 | 007 | fixed | As readiness-035 recorded. |
| F-022 | 008 | withdrawn | As readiness-009 recorded. |
| F-023 | 009 | withdrawn | As readiness-010 recorded. |
| F-024 | 010 | withdrawn | As readiness-011 recorded. |
| F-025 | 010 | fixed | As readiness-035 recorded. |
| F-026 | 011 | fixed | As readiness-035 recorded. |
| F-027 | 012 | fixed | As readiness-035 recorded. |
| F-028 | 012 | fixed | As readiness-035 recorded. |
| F-029 | 013 | fixed | As readiness-035 recorded. |
| F-030 | 013 | fixed | Planner stays on under v018 (TASK-032 Rollout line 520, AC7 line 535). |
| F-031 | 013 | fixed | As readiness-035 recorded. |
| F-032 | 013 | fixed | TASK-032 AC7 checks one end state, "on". |
| F-033 | 014 | fixed | As readiness-035 recorded. |
| F-034 | 014 | fixed | As readiness-035 recorded. |
| F-035 | 014 | fixed | As readiness-035 recorded. |
| F-036 | 015 | fixed | As readiness-035 recorded. |
| F-037 | 015 | fixed | As readiness-035 recorded. |
| F-038 | 015 | fixed | As readiness-035 recorded. |
| F-039 | 016 | withdrawn | As readiness-017 recorded. |
| F-040 | 016 | withdrawn | Superseded by F-047. |
| F-041 | 017 | fixed | As readiness-035 recorded. |
| F-042 | 017 | fixed | As readiness-035 recorded. |
| F-043 | 017 | fixed | As readiness-035 recorded. |
| F-044 | 017 | fixed | As readiness-035 recorded. |
| F-045 | 017 | fixed | As readiness-035 recorded. |
| F-046 | 017 | fixed | As readiness-035 recorded. S5 carried (line 142). |
| F-047 | 017 | fixed | TASK-032 runs only after I-001's 8-day test has ended (lines 105, 200; S11 line 148; TASK-032 AC1 line 529). |
| F-048 | 017 | fixed | As readiness-035 recorded. |
| F-049 | 018 | fixed | As readiness-035 recorded. |
| F-050 | 018 | withdrawn | Superseded by F-056. |
| F-051 | 018 | withdrawn | Superseded by F-057. |
| F-052 | 018 | withdrawn | Superseded by F-058. |
| F-053 | 018 | withdrawn | Superseded by F-059. |
| F-054 | 019 | fixed | As readiness-035 recorded; no RISK id, so not accepted-risk. |
| F-055 | 019 | fixed | As readiness-035 recorded. |
| F-056 | 019 | fixed | As readiness-035 recorded. |
| F-057 | 019 | fixed | As readiness-035 recorded. |
| F-058 | 019 | fixed | As readiness-035 recorded. |
| F-059 | 019 | fixed | As readiness-035 recorded. |
| F-060 | 020 | fixed | As readiness-035 recorded. |
| F-061 | 020 | fixed | As readiness-035 recorded. |
| F-062 | 020 | fixed | As readiness-035 recorded. |
| F-063 | 020 | fixed | As readiness-035 recorded. |
| F-064 | 020 | fixed | As readiness-035 recorded. |
| F-065 | 020 | fixed | As readiness-035 recorded. |
| F-066 | 021 | fixed | As readiness-035 recorded; no RISK id, so not accepted-risk. |
| F-067 | 021 | fixed | As readiness-035 recorded. |
| F-068 | 021 | fixed | As readiness-035 recorded. |
| F-069 | 022 | withdrawn | As readiness-029 recorded. |
| F-070 | 022 | withdrawn | As readiness-029 recorded. |
| F-071 | 023 | withdrawn | As readiness-029 recorded. |
| F-072 | 023 | fixed | As readiness-035 recorded. |
| F-073 | 023 | fixed | As readiness-035 recorded. |
| F-074 | 023 | fixed | As readiness-035 recorded. |
| F-075 | 023 | fixed | As readiness-035 recorded. |
| F-076 | 023 | fixed | Reading before each merge covers every task that adds lines, TASK-025 included (line 110; S4 line 141; AC7 of TASK-025 to TASK-030). TASK-033 adds no farmer-facing wording. |
| F-077 | 023 | fixed | As readiness-035 recorded. |
| F-078 | 024 | fixed | As readiness-035 recorded. |
| F-079 | 024 | fixed | As readiness-035 recorded. |
| F-080 | 024 | fixed | As readiness-035 recorded. |
| F-081 | 024 | fixed | As readiness-035 recorded. |
| F-082 | 025 | fixed | As readiness-035 recorded. |
| F-083 | 025 | fixed | As readiness-035 recorded. |
| F-084 | 025 | fixed | As readiness-035 recorded. |
| F-085 | 025 | fixed | As readiness-035 recorded. |
| F-086 | 026 | fixed | As readiness-035 recorded. |
| F-087 | 026 | fixed | As readiness-035 recorded. |
| F-088 | 026 | fixed | As readiness-035 recorded. |
| F-089 | 027 | fixed | As readiness-035 recorded. |
| F-090 | 027 | fixed | As readiness-035 recorded. |
| F-091 | 027 | fixed | As readiness-035 recorded. |
| F-092 | 028 | withdrawn | As readiness-029 recorded. |
| F-093 | 028 | withdrawn | As readiness-029 recorded. |
| F-094 | 029 | withdrawn | As readiness-030 recorded. |
| F-095 | 029 | withdrawn | As readiness-030 recorded. |
| F-096 | 029 | withdrawn | As readiness-030 recorded. |
| F-097 | 030 | fixed | As readiness-035 recorded. SLICE-010's test changes need a new allowance (line 128). |
| F-098 | 030 | fixed | As readiness-035 recorded. |
| F-099 | 030 | fixed | As readiness-035 recorded. |
| F-100 | 030 | fixed | As readiness-035 recorded. |
| F-101 | 030 | fixed | The preface (lines 10 to 43) names v040 as invalidated and why, the slice, the parents and the tasks of this packet, and keeps the v037 note for the record. |
| F-102 | 030 | fixed | RISK-207 is not linked to SLICE-010. The packet's list (line 130) matches delivery v012's links (line 326). |
| F-103 | 030 | fixed | As readiness-035 recorded. |
| F-104 | 032 | fixed | Hosted-copy hold restated, now from the start of TASK-033 (line 76), S11 (line 148), TASK-032 AC1. |
| F-105 | 032 | fixed | Reading before each merge carried (line 110; S4; AC7 in TASK-025 to TASK-030). |
| F-106 | 032 | fixed | The Delivery-baseline cites delivery v012 with its hash and komy's 06:39:04Z approval (lines 71, 127; MANIFEST rows 163, 216). |
| F-107 | 032 | fixed | A new sponsor allowance is needed before any listed test change, including the v020 addition (line 128, S1). |
| F-108 | 034 | fixed | Carried unchanged in v041. TASK-028 links FR-016 and RISK-013, verifies VER-027 (AC4), and refuses the warmth-method word list (AC3). Line 130 lists RISK-013. Delivery v012 SLICE-010 links FR-016 and RISK-013 (line 326). RISK-013 was accepted by komy (MANIFEST row 490). |
| F-109 | 034 | fixed | TASK-025 has VER-017 in Verification (line 244), AC7 now also naming `drawing.part_not_to_scale` (line 276), and the reading table in its Documentation (line 264). |

Verdict: READY WITH ACCEPTED RISKS
