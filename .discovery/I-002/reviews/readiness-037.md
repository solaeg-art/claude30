# Review - readiness pass 037

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: readiness
Pass: 037
Reviewer-role: independent-challenger
Fresh-context: yes
Candidate: baselines/handoff/v042
Candidate-hash: sha256:c201196349aaf5655251d5e9dea4bdf3798580149be77f7ea678fcf256bcc017
Inputs: .discovery/I-002/baselines/handoff/v042/MANIFEST.md and artifacts/07-execution-handoff.md in full (269 lines); the bundle's decision files by name and hash only. Parent baselines read in part to check traceability: design v022 artifacts/adr/ADR-011.md in full; delivery v013 06-delivery-map.md lines 269 to 368 (where SLICE-010 stands, the restyle) and 467 to 478 (the SLICE-010 record); requirements v029 02-requirements.md for VER-010, VER-015, VER-017, VER-026 and VER-034 headings. From .discovery/I-002/MANIFEST.md: line 18, baseline rows 163 to 168, approval rows 215 to 223, risk rows 484 to 527 (RISK-001, RISK-018 and RISK-227 accepted 2026-12-14), state rows 900 to 917. Charter .discovery/_toolkit/roles/independent-challenger.md; CLAUDE.md; .discovery/pex.config; earlier pass reviews/readiness-036.md in full. Not checked, because I have no shell: the aggregate hash itself (I matched it against MANIFEST row 168, line 18 and the dispatch only), the bundle file hashes, the clean tree and base SHA b44fb93 in the execution clone, CI run 49287580205, the 153-path drift list, and the kept tests in the execution repository (I did not read the repository). The dispatch held no drafts or author reasoning. The packet's preface (lines 10 to 42) is part of the frozen candidate; I checked its claims against the packet body and the parents rather than taking them as given.
Verdict: READY WITH ACCEPTED RISKS
Residual-risks: RISK-001, RISK-002, RISK-003, RISK-004, RISK-005, RISK-007, RISK-008, RISK-010, RISK-011, RISK-012, RISK-013, RISK-016, RISK-018, RISK-019, RISK-201, RISK-203, RISK-208, RISK-219, RISK-220, RISK-223, RISK-224

v041 was invalidated by komy's Gate 3 reopen of 2026-12-14T15:03:48Z (MANIFEST row 908), only for the drawing's look. Design v022 (DEC-044 Option A) and delivery v013 were approved (rows 222, 223), and v042 rebuilds the packet on them. It records TASK-033 and TASK-025 to TASK-031 as delivered (pull requests 38 to 45), adds TASK-034 (the restyle), carries TASK-032, and moves the base to b44fb93 with a drift assessment. A planner could fill the Goal, scope, constraints, permissions and criteria of both tasks without making a business or architecture decision himself. This pass raises no new finding. The residual-risk list adds RISK-018, which komy accepted as risk-owner on 2026-12-14 (row 514). This review approves nothing and accepts no risk. The decision on v042 is komy's.

## What was checked and holds

- **Candidate and parents.** MANIFEST row 168 lists handoff/v042 as the candidate with this hash; line 18 and state row 917 agree. The bundle names requirements v029, design v022 and delivery v013 (bundle MANIFEST lines 7 to 9), with the same hashes as packet lines 46 to 48 and MANIFEST rows 166 and 167, both approved (rows 222 at 17:46:32Z and 223 at 17:53:28Z). v042 was frozen at 18:03:30Z, after both. Packet lines 119 to 121 cite these approvals with their receipts and roles.
- **TASK-034 matches ADR-011 (design v022).** In-scope carries (8a) to (8j), including the fill rule word for word in substance (face fill only from the face style; fill none only on (3a)'s dashed parts and on dimension, extension and leader lines). The seven criteria map onto (7) (iv) to (xiv) and (6):
  - AC1: (iv), (v), (vi), (vii), (x), (xiii);
  - AC2: (viii) with SPIKE-013's `.ol{fill:none}` fault as a control run that must fail, (xi), (xii);
  - AC3 and AC4: (6)'s must-pass 360-pixel and grey-print conditions, (ix) and (xiv) on screen and at A4;
  - AC5: (8j) and NFR-001 per drawing and per page;
  - AC6: VER-017 reading of the three new lines, with the band line shown on no page;
  - AC7: VER-013 suite, byte-identical kept tests, no new skip.

  Each criterion names environment, fixtures, tolerance, method and evidence owner. The fixture set (AC3) is at least what delivery v013 requires (SPIKE-013's mixed plan, fixtures (i) and (ii), smallest and largest house of each type) plus every TASK-029, T-053 and house-view fixture, in both languages, with a fail if any drawing fixture goes unmeasured.
- **Must-pass honoured.** design v022's approval turned (6)'s measured conditions into must-pass conditions of the building task (row 222). The packet makes AC1 to AC5 must-pass, forbids loosening, sampling or waiving (Constraints; S12), sends an unmeetable check back to Gate 3 through `pex.sh reject` (S12, as ADR-011 (6) says), and requires the tester's fresh run at the task head for the browser measurements (S13; AC3, AC4, AC7). The grey-value formula is delegated but must be stated in the evidence, which ADR-011 leaves open.
- **No invented decision.** Delegated choices (colours, shading, patterns, label placement within (7) (xiv), print CSS within (5) and (8h), the Swahili of the three lines, the grey formula, where the browser measurements live) are all ones design v022 delegates. Constraints keep ADR-011 (1) (no new input), Q-122, CON-005 and (8i), CON-007. S10 stops the task if the restyle would need a new input, stored value, migration, table or changed wording key.
- **Changed tests.** The list under "Planner tests at the base" (lines 160 to 164) names each changeable assertion and the property it must keep. The sponsor's allowance for this new list is to be recorded at this packet's authorisation (line 122); S1 stops any listed change made before that. Kept constraints from TASK-029, TASK-031 and T-053 (print page, `a.screen` the only `display:none`, the 118-row reading table, the 300 KB and 100 KB limits) are restated (lines 154 to 159).
- **TASK-032 carried.** Its preconditions (TASK-034 merged and read, drift only from TASK-034, copy still on 4aedfda, I-001's 8-day test end recorded) are in S4, S7, S11, the Task order and AC1. AC6 now has komy judge the restyled drawing in grey and against the reference images and komy's own examples. Planner left on (Rollout, AC7). Rollback unchanged.
- **Base and drift.** Base-sha b44fb93 in the packet header and the Repository section. The drift assessment lists the nine merges, names the seven existing test files changed (each within v041's allowance), confirms no prohibited path changed, and carries the effects (7 skips in base CI, `tests/test_planner_task053.py` kept, the `fill:none` fault at b44fb93 fixed under (8a)). This answers delivery v013's Packet-watch (line 476), which asks Gate 6 to assess this drift and record the new base.
- **Shape.** 2 tasks with 7 criteria each (14). Both trace to SLICE-010, their requirements and their verification. Blocking questions: none (line 97). The packet names no source files to create and gives no estimates; the test and evidence paths it names are the allowance list and evidence locations, not a file plan. Out-of-scope behaviour is explicit (lines 110 to 115 and each task's Out-of-scope). The residual-risk list (line 125) equals delivery v013's SLICE-010 risk links (line 469), and RISK-227 is correctly left to SLICE-012 (delivery line 478, Not-applicable).
- **Non-blocking uncertainties really are non-blocking.** The SLICE-011 versus carried-sitting question (line 102) is left to komy at a Gate 5 return and fenced by S7, so it cannot change TASK-034's contract. Q-194 concerns SLICE-012. Q-187 stays with the risk-owner until SLICE-015.

## Findings

None new.

### Observations (builder or lead settles; not findings)
- O-17. VER-015 (no reproduction of reference material) is not in TASK-034's Verification list. CON-005 and ADR-011 (8i) are carried as constraints, and the product-owner inspection that VER-015 calls for happens at TASK-032 AC6 on the hosted copy, which is the test copy VER-015 names. So the restyle can merge to main before komy formally records it copies nothing. komy does see the restyled drawing before the merge (AC6 has the lines read in place, and S12 lets komy reject the look then). Main reaches no farmer (no production host; the switch is off), and rollback is a revert. If komy wants the copy check before the merge, they can say so at authorisation; it is not a gap a planner must fill by guessing.
- O-18. The packet says the TASK-031 reading table and its 118 rows stay as shipped, with the three new keys "added beside them" (line 158). T-053 had to update that table and its generator when it changed one line (line 81), so `tests/test_planner_task031.py` ties the table to the wording list in some way. Whether adding keys leaves it passing unchanged depends on how it asserts, which I could not read. If it does not, S10 stops the task rather than letting the kept test change. That is the right handling, as with O-16.
- O-12 to O-16 (readiness-035 and 036) concerned TASK-025 to TASK-029 and the v041 preface. Those tasks are delivered and not in this packet, so the observations no longer apply to v042.

## Closure of earlier findings
> One row per finding from every earlier pass. Closure is exactly one of fixed,
> withdrawn, disputed (the note answers the author's reason) or accepted-risk
> (the note cites the RISK-NNN a human accepted with pex.sh risk accept).
> Closures for F-001 to F-109 stand as readiness-036 recorded them. Where a
> finding concerned TASK-025 to TASK-031 or TASK-033, those tasks were built
> under v041 and are recorded as delivered (lines 63 to 77); v042 reopens none
> of them. Line references below are to v042.

| Finding | Pass | Closure | Note |
| --- | --- | --- | --- |
| F-001 | 001 | fixed | As readiness-036 recorded. |
| F-002 | 001 | fixed | As readiness-036 recorded. Prohibited-paths restated for b44fb93 (line 54). |
| F-003 | 001 | fixed | As readiness-036 recorded. |
| F-004 | 001 | fixed | As readiness-036 recorded. |
| F-005 | 001 | fixed | As readiness-036 recorded. |
| F-006 | 001 | fixed | As readiness-036 recorded. |
| F-007 | 001 | fixed | As readiness-036 recorded. |
| F-008 | 001 | fixed | TASK-032 Rollback (line 254). |
| F-009 | 001 | fixed | As readiness-036 recorded. |
| F-010 | 002 | fixed | S10 carried (line 142). |
| F-011 | 003 | fixed | As readiness-036 recorded. |
| F-012 | 003 | fixed | As readiness-036 recorded. |
| F-013 | 004 | fixed | As readiness-036 recorded. |
| F-014 | 004 | fixed | Q-097 in prose (line 116). |
| F-015 | 005 | withdrawn | As readiness-006 recorded. |
| F-016 | 005 | withdrawn | Superseded by F-017. |
| F-017 | 006 | fixed | As readiness-036 recorded. |
| F-018 | 006 | fixed | As readiness-036 recorded. |
| F-019 | 007 | fixed | As readiness-036 recorded. |
| F-020 | 007 | fixed | As readiness-036 recorded. |
| F-021 | 007 | fixed | As readiness-036 recorded. |
| F-022 | 008 | withdrawn | As readiness-009 recorded. |
| F-023 | 009 | withdrawn | As readiness-010 recorded. |
| F-024 | 010 | withdrawn | As readiness-011 recorded. |
| F-025 | 010 | fixed | As readiness-036 recorded. |
| F-026 | 011 | fixed | As readiness-036 recorded. |
| F-027 | 012 | fixed | As readiness-036 recorded. |
| F-028 | 012 | fixed | As readiness-036 recorded. |
| F-029 | 013 | fixed | As readiness-036 recorded. |
| F-030 | 013 | fixed | Planner stays on under v018 (TASK-032 Rollout line 253, AC7 line 268). |
| F-031 | 013 | fixed | As readiness-036 recorded. |
| F-032 | 013 | fixed | TASK-032 AC7 checks one end state, "on". |
| F-033 | 014 | fixed | As readiness-036 recorded. |
| F-034 | 014 | fixed | As readiness-036 recorded. |
| F-035 | 014 | fixed | As readiness-036 recorded. |
| F-036 | 015 | fixed | As readiness-036 recorded. |
| F-037 | 015 | fixed | As readiness-036 recorded. |
| F-038 | 015 | fixed | As readiness-036 recorded. |
| F-039 | 016 | withdrawn | As readiness-017 recorded. |
| F-040 | 016 | withdrawn | Superseded by F-047. |
| F-041 | 017 | fixed | As readiness-036 recorded. |
| F-042 | 017 | fixed | As readiness-036 recorded. |
| F-043 | 017 | fixed | As readiness-036 recorded. |
| F-044 | 017 | fixed | As readiness-036 recorded. |
| F-045 | 017 | fixed | As readiness-036 recorded. |
| F-046 | 017 | fixed | S5 carried (line 137). |
| F-047 | 017 | fixed | TASK-032 runs only after I-001's 8-day test has ended and that end is recorded (lines 101, 192; S11 line 143; TASK-032 AC1 line 262). |
| F-048 | 017 | fixed | As readiness-036 recorded. |
| F-049 | 018 | fixed | As readiness-036 recorded. |
| F-050 | 018 | withdrawn | Superseded by F-056. |
| F-051 | 018 | withdrawn | Superseded by F-057. |
| F-052 | 018 | withdrawn | Superseded by F-058. |
| F-053 | 018 | withdrawn | Superseded by F-059. |
| F-054 | 019 | fixed | As readiness-036 recorded; no RISK id, so not accepted-risk. |
| F-055 | 019 | fixed | As readiness-036 recorded. |
| F-056 | 019 | fixed | As readiness-036 recorded. |
| F-057 | 019 | fixed | As readiness-036 recorded. |
| F-058 | 019 | fixed | As readiness-036 recorded. |
| F-059 | 019 | fixed | As readiness-036 recorded. |
| F-060 | 020 | fixed | As readiness-036 recorded. |
| F-061 | 020 | fixed | As readiness-036 recorded. |
| F-062 | 020 | fixed | As readiness-036 recorded. |
| F-063 | 020 | fixed | As readiness-036 recorded. |
| F-064 | 020 | fixed | As readiness-036 recorded. |
| F-065 | 020 | fixed | As readiness-036 recorded. |
| F-066 | 021 | fixed | As readiness-036 recorded; no RISK id, so not accepted-risk. |
| F-067 | 021 | fixed | As readiness-036 recorded. |
| F-068 | 021 | fixed | As readiness-036 recorded. |
| F-069 | 022 | withdrawn | As readiness-029 recorded. |
| F-070 | 022 | withdrawn | As readiness-029 recorded. |
| F-071 | 023 | withdrawn | As readiness-029 recorded. |
| F-072 | 023 | fixed | As readiness-036 recorded. |
| F-073 | 023 | fixed | As readiness-036 recorded. |
| F-074 | 023 | fixed | As readiness-036 recorded. |
| F-075 | 023 | fixed | As readiness-036 recorded. |
| F-076 | 023 | fixed | Reading before merge covers TASK-034's three new lines (line 104; S4 line 136; TASK-034 AC6, Rollout). Earlier tasks' readings are recorded (line 103). |
| F-077 | 023 | fixed | As readiness-036 recorded. |
| F-078 | 024 | fixed | As readiness-036 recorded. |
| F-079 | 024 | fixed | As readiness-036 recorded. |
| F-080 | 024 | fixed | As readiness-036 recorded. |
| F-081 | 024 | fixed | As readiness-036 recorded. |
| F-082 | 025 | fixed | As readiness-036 recorded. |
| F-083 | 025 | fixed | As readiness-036 recorded. |
| F-084 | 025 | fixed | As readiness-036 recorded. |
| F-085 | 025 | fixed | As readiness-036 recorded. |
| F-086 | 026 | fixed | As readiness-036 recorded. |
| F-087 | 026 | fixed | As readiness-036 recorded. |
| F-088 | 026 | fixed | As readiness-036 recorded. |
| F-089 | 027 | fixed | As readiness-036 recorded. |
| F-090 | 027 | fixed | As readiness-036 recorded. |
| F-091 | 027 | fixed | As readiness-036 recorded. |
| F-092 | 028 | withdrawn | As readiness-029 recorded. |
| F-093 | 028 | withdrawn | As readiness-029 recorded. |
| F-094 | 029 | withdrawn | As readiness-030 recorded. |
| F-095 | 029 | withdrawn | As readiness-030 recorded. |
| F-096 | 029 | withdrawn | As readiness-030 recorded. |
| F-097 | 030 | fixed | TASK-034's test changes need a new sponsor allowance (line 122). |
| F-098 | 030 | fixed | As readiness-036 recorded. |
| F-099 | 030 | fixed | As readiness-036 recorded. |
| F-100 | 030 | fixed | As readiness-036 recorded. |
| F-101 | 030 | fixed | The preface (lines 10 to 42) names v041 as invalidated and why, the slice, the parents, what is delivered and what this packet adds, and keeps v040 and v041 for the record. |
| F-102 | 030 | fixed | The packet's risk list (line 125) matches delivery v013's SLICE-010 links (line 469); RISK-207 and RISK-227 are not linked to SLICE-010. |
| F-103 | 030 | fixed | As readiness-036 recorded. |
| F-104 | 032 | fixed | Hosted-copy hold restated (line 53), S11 (line 143), TASK-032 AC1. |
| F-105 | 032 | fixed | Reading before merge carried (line 104; S4; TASK-034 AC6). |
| F-106 | 032 | fixed | The Delivery-baseline cites delivery v013 with its hash and komy's 17:53:28Z approval (lines 48, 121; MANIFEST rows 167, 223). |
| F-107 | 032 | fixed | A new sponsor allowance is needed before any listed test change (line 122, S1). |
| F-108 | 034 | fixed | TASK-028 delivered under v041 (pull request 42, line 71); not reopened. |
| F-109 | 034 | fixed | TASK-025 delivered under v041 (pull request 39, line 68); not reopened. |

Verdict: READY WITH ACCEPTED RISKS
