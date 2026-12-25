# Review - readiness pass 046

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: readiness
Pass: 046
Reviewer-role: independent-challenger
Fresh-context: yes
Candidate: baselines/handoff/v053
Candidate-hash: sha256:353bc80cda80dba0b7ae35caee8c6382952e200288f5bbab52d6c919f1bb3f5e
Inputs: I read all of .discovery/I-002/baselines/handoff/v053/MANIFEST.md. In artifacts/07-execution-handoff.md (651 lines) I read lines 1 to 300 and 545 to 651: the header notes, Packet, Repository, the uncertainties, the komy-only points, Approvals, Change control, Planner tests, Task order, TASK-047's head, TASK-055, TASK-032 and TASK-054. I listed the decision files and SRC-066 but did not open them. From .discovery/I-002/MANIFEST.md I read: Status (lines 9 to 19); the Repository block (lines 35 to 40, Base-sha 139123d); rows 211 and 212 (v052 withdrawn; v053 the candidate, with the dispatch's hash); Q-223 to Q-225 (rows 519 to 521); the whole Risks table (rows 583 to 631); and workflow row 1149. I read the charter, CLAUDE.md, .discovery/pex.config and reviews/readiness-045.md in full. I have no shell, so I did not recompute any hash, diff v053 against v052, or check the execution repository or CI. That means I could not check the green rerun at 139123d that the packet cites. The dispatch held no drafts or author reasoning. The session's memory index lists standing approvals. I used none of them.
Verdict: READY WITH ACCEPTED RISKS
Residual-risks: RISK-001, RISK-018, RISK-227, RISK-221, RISK-217, RISK-228, RISK-216, RISK-020, RISK-017, RISK-218, RISK-009, RISK-201, RISK-203, RISK-206, RISK-207, RISK-208, RISK-209, RISK-211, RISK-222, RISK-213

Notes on the residual risks:
- RISK-201 is listed in its pass-038 wording.
- The packet also names one more residual, the deploy stretch. komy accepted it as risk-owner, and MANIFEST records that as answered question Q-225 (receipt user-turn:2026-12-25/Accept the gap). It has no RISK-NNN id yet, so it cannot appear in the list above. The lead still has to record it (O-53).
- The acceptance owner of each listed risk is komy as risk-owner, as MANIFEST's Risks table records. This review accepts none of them.

v053 is v052 with the three readiness-045 changes and, by its own note (line 44 to 53), nothing else. Each one checks out against MANIFEST. No finding blocks. One new low finding (F-140) is about how the stretch's time limits are taken. It errs toward failing, so it does not block, but the guide should settle it before sitting B.

This review approves nothing and accepts no risk.

## What was checked and holds
- **Candidate.** MANIFEST row 212 marks handoff v053 as the candidate with the dispatch's hash, and row 211 marks v052 withdrawn. The bundle's parents are unchanged from v052: requirements v041, design v037 and delivery v019, with Previous v052.
- **F-137 (deploy stretch).** komy answered Q-225 as risk-owner: "Accept the gap", receipt user-turn:2026-12-25/Accept the gap (MANIFEST row 521). The packet carries the answer in five places: uncertainty line 173; Approvals line 213, items (1) to (5); the residual list (line 220); TASK-032 Observability (line 602) and AC3 (line 611); and TASK-054 AC2 (line 647). Each of readiness-045's option (a) requests is met:
  - Named residual and owner: yes.
  - What happens to the lines: they are left to age out in 5 days.
  - How AC3 and AC2 treat stretch lines: counted, not failed. Every match outside the stretch, or in any other log, still fails, and with no recorded times nothing is excused.
  - How the tester tells real links from markers: two count-only searches inside the stretch, recorded as numbers only.
  - Reporting: the lead reports to komy after the sitting.

  TASK-054 AC2 also says its own stopped-web moment comes after TASK-032 AC1 has shown the new Caddyfile running, so it is never excused, and stretch lines are not counted twice. Q-225's wording ("counted and reported to komy after the sitting") matches what the packet does.
- **F-138 (CI rules).** Build-test-constraints (line 116) now has one start rule: main's run at 139123d is green, and its id, attempt and counts are recorded before TASK-055 starts. It also has one flake rule: one unchanged rerun, only when the sole failure is the named `test_planner_task027.py` test, with both attempts recorded and AC5 judged on the rerun. A second failure, or any other failure, is S1. The packet says "Explained" is not a start condition. TASK-055 Constraints (line 562) and Task order 3a (line 283) point to the same rules, and AC5's "main's green run at Base-sha" now has a reference.
- **F-139 (Base-sha).** MANIFEST line 37 reads Base-sha 139123d16b7a89650120e90c98e5e99a7d9d861d, the packet's Base-sha (line 111), and S7 (line 234) says so.
- **Unchanged and still sound since readiness-045:**
  - TASK-055's 5 criteria and its scope (Prohibited-paths (1) to (4), S16).
  - The K10 allowance, which matches Q-224 (row 520).
  - Blocking questions: none.
  - TASK-047 to TASK-053, marked done.
  - The RISK-201 acceptance (row 598).
  - Every RISK id in the residual list has an `accepted` row in MANIFEST's Risks table.

## Findings

### F-140 - [low, non-blocking] The deploy stretch's start and end times have no named clock and no margin, yet they decide which front-door lines are excused
- Where: 07-execution-handoff.md TASK-032 In-scope (line 593), AC1 (line 609), AC3 (line 611); Approvals (v053, F-137) item (1) (line 213).
- Problem: AC3 excuses front-door lines "whose time falls inside the deploy stretch recorded in AC1 (from its recorded start to its recorded end)". Nothing says where those times come from: Docker's own stop and start times for the web and caddy containers, the journal's timestamps, or komy's reading of the tablet clock. Nothing says whether a margin applies either. Caddy's lines carry the host's own timestamps. A hand-noted time that is a few seconds off would put a foreseen, accepted line "outside the recorded stretch" and fail AC3. It could also make the count-only search inside the stretch miss lines.
- Why it matters: The tester or guide writer would choose a time source and a margin alone. The error runs toward failing, so nothing is silently excused. A false fail still stops the sitting and puts a known, accepted outcome back to the lead and komy.
- Requested change: Name the time source for the stretch. It should be one that uses the same clock as the front-door journal, for example the host's container stop, start and recreate times. Also say whether any margin applies at either end, or that none does. Neither change alters what komy accepted in Q-225.

### Observations (builder or lead settles; not findings)
- O-50. (carries O-44) Line 10 still calls the text a "Draft for the next handoff freeze". The frozen text is v053.
- O-51. (carries O-45) The Caddyfile's global block holds `{$CADDY_GLOBAL}`. If the hosted copy's value holds a `log` option, the added `log default` block could clash with it. The guide may ask komy to confirm by name only, before the deploy, that it holds none.
- O-52. Line 116 says main's run at 139123d is green, citing "the lead's rerun, reported 2026-12-25 with the readiness-045 dispatch". It gives no run id or attempt, and I could not check it. The planner's record of the id, attempt and counts before TASK-055 starts is the proof. If no green run exists, TASK-055 does not start (S1).
- O-53. The deploy-stretch residual has no RISK id and no row in MANIFEST's Risks table. Its acceptance is recorded as answered question Q-225. If `pex.sh` reads residual risks only from the Risks table at authorization, the lead decides how to record it. Execution needs nothing more.
- O-54. Outside the stretch, AC3 and AC2 search for "marker, token or answer". As in v042, the packet does not say whether real tokens outside the stretch are also searched by pattern. With the new Caddyfile running, none should be logged. The count-only pattern search defined for inside the stretch could also be run over the whole sitting at no extra risk.
- O-55. (carries O-48 and O-49) The other Caddy loggers, and the full test file run at TASK-055's head, still decide by search and by test run, as readiness-045 noted.

## Closure of earlier findings
> Closures for F-001 to F-136 stand as readiness-045 recorded them. v053
> changes nothing they rest on.

| Finding | Pass | Closure | Note |
| --- | --- | --- | --- |
| F-001 | 001 | fixed | As readiness-045 recorded. |
| F-002 | 001 | fixed | As readiness-045 recorded. |
| F-003 | 001 | fixed | As readiness-045 recorded. |
| F-004 | 001 | fixed | As readiness-045 recorded. |
| F-005 | 001 | fixed | As readiness-045 recorded. |
| F-006 | 001 | fixed | As readiness-045 recorded. |
| F-007 | 001 | fixed | As readiness-045 recorded. |
| F-008 | 001 | fixed | As readiness-045 recorded. |
| F-009 | 001 | fixed | As readiness-045 recorded. |
| F-010 | 002 | fixed | As readiness-045 recorded. |
| F-011 | 003 | fixed | As readiness-045 recorded. |
| F-012 | 003 | fixed | As readiness-045 recorded. |
| F-013 | 004 | fixed | As readiness-045 recorded. |
| F-014 | 004 | fixed | As readiness-045 recorded. |
| F-015 | 005 | withdrawn | As readiness-045 recorded. |
| F-016 | 005 | withdrawn | As readiness-045 recorded. |
| F-017 | 006 | fixed | As readiness-045 recorded. |
| F-018 | 006 | fixed | As readiness-045 recorded. |
| F-019 | 007 | fixed | As readiness-045 recorded. |
| F-020 | 007 | fixed | As readiness-045 recorded. |
| F-021 | 007 | fixed | As readiness-045 recorded. |
| F-022 | 008 | withdrawn | As readiness-045 recorded. |
| F-023 | 009 | withdrawn | As readiness-045 recorded. |
| F-024 | 010 | withdrawn | As readiness-045 recorded. |
| F-025 | 010 | fixed | As readiness-045 recorded. |
| F-026 | 011 | fixed | As readiness-045 recorded. |
| F-027 | 012 | fixed | As readiness-045 recorded. |
| F-028 | 012 | fixed | As readiness-045 recorded. |
| F-029 | 013 | fixed | As readiness-045 recorded. |
| F-030 | 013 | fixed | As readiness-045 recorded. |
| F-031 | 013 | fixed | As readiness-045 recorded. |
| F-032 | 013 | fixed | As readiness-045 recorded. |
| F-033 | 014 | fixed | As readiness-045 recorded. |
| F-034 | 014 | fixed | As readiness-045 recorded. |
| F-035 | 014 | fixed | As readiness-045 recorded. |
| F-036 | 015 | fixed | As readiness-045 recorded. |
| F-037 | 015 | fixed | As readiness-045 recorded. |
| F-038 | 015 | fixed | As readiness-045 recorded. |
| F-039 | 016 | withdrawn | As readiness-045 recorded. |
| F-040 | 016 | withdrawn | As readiness-045 recorded. |
| F-041 | 017 | fixed | As readiness-045 recorded. |
| F-042 | 017 | fixed | As readiness-045 recorded. |
| F-043 | 017 | fixed | As readiness-045 recorded. |
| F-044 | 017 | fixed | As readiness-045 recorded. |
| F-045 | 017 | fixed | As readiness-045 recorded. |
| F-046 | 017 | fixed | As readiness-045 recorded. |
| F-047 | 017 | fixed | As readiness-045 recorded. |
| F-048 | 017 | fixed | As readiness-045 recorded. |
| F-049 | 018 | fixed | As readiness-045 recorded. |
| F-050 | 018 | withdrawn | As readiness-045 recorded. |
| F-051 | 018 | withdrawn | As readiness-045 recorded. |
| F-052 | 018 | withdrawn | As readiness-045 recorded. |
| F-053 | 018 | withdrawn | As readiness-045 recorded. |
| F-054 | 019 | fixed | As readiness-045 recorded. |
| F-055 | 019 | fixed | As readiness-045 recorded. |
| F-056 | 019 | fixed | As readiness-045 recorded. |
| F-057 | 019 | fixed | As readiness-045 recorded. |
| F-058 | 019 | fixed | As readiness-045 recorded. |
| F-059 | 019 | fixed | As readiness-045 recorded. |
| F-060 | 020 | fixed | As readiness-045 recorded. |
| F-061 | 020 | fixed | As readiness-045 recorded. |
| F-062 | 020 | fixed | As readiness-045 recorded. |
| F-063 | 020 | fixed | As readiness-045 recorded. |
| F-064 | 020 | fixed | As readiness-045 recorded. |
| F-065 | 020 | fixed | As readiness-045 recorded. |
| F-066 | 021 | fixed | As readiness-045 recorded. |
| F-067 | 021 | fixed | As readiness-045 recorded. |
| F-068 | 021 | fixed | As readiness-045 recorded. |
| F-069 | 022 | withdrawn | As readiness-045 recorded. |
| F-070 | 022 | withdrawn | As readiness-045 recorded. |
| F-071 | 023 | withdrawn | As readiness-045 recorded. |
| F-072 | 023 | fixed | As readiness-045 recorded. |
| F-073 | 023 | fixed | As readiness-045 recorded. |
| F-074 | 023 | fixed | As readiness-045 recorded. |
| F-075 | 023 | fixed | As readiness-045 recorded. |
| F-076 | 023 | fixed | As readiness-045 recorded. |
| F-077 | 023 | fixed | As readiness-045 recorded. |
| F-078 | 024 | fixed | As readiness-045 recorded. |
| F-079 | 024 | fixed | As readiness-045 recorded. |
| F-080 | 024 | fixed | As readiness-045 recorded. |
| F-081 | 024 | fixed | As readiness-045 recorded. |
| F-082 | 025 | fixed | As readiness-045 recorded. |
| F-083 | 025 | fixed | As readiness-045 recorded. |
| F-084 | 025 | fixed | As readiness-045 recorded. |
| F-085 | 025 | fixed | As readiness-045 recorded. |
| F-086 | 026 | fixed | As readiness-045 recorded. |
| F-087 | 026 | fixed | As readiness-045 recorded. |
| F-088 | 026 | fixed | As readiness-045 recorded. |
| F-089 | 027 | fixed | As readiness-045 recorded. |
| F-090 | 027 | fixed | As readiness-045 recorded. |
| F-091 | 027 | fixed | As readiness-045 recorded. |
| F-092 | 028 | withdrawn | As readiness-045 recorded. |
| F-093 | 028 | withdrawn | As readiness-045 recorded. |
| F-094 | 029 | withdrawn | As readiness-045 recorded. |
| F-095 | 029 | withdrawn | As readiness-045 recorded. |
| F-096 | 029 | withdrawn | As readiness-045 recorded. |
| F-097 | 030 | fixed | As readiness-045 recorded; K8 carried (line 207). |
| F-098 | 030 | fixed | As readiness-045 recorded; K8 carried (line 207). |
| F-099 | 030 | fixed | As readiness-045 recorded; K8 carried (line 207). |
| F-100 | 030 | fixed | As readiness-045 recorded; K8 carried (line 207). |
| F-101 | 030 | fixed | As readiness-045 recorded; K8 carried (line 207). |
| F-102 | 030 | fixed | As readiness-045 recorded; K8 carried (line 207). |
| F-103 | 030 | fixed | As readiness-045 recorded; K8 carried (line 207). |
| F-104 | 032 | fixed | The hosted-copy hold is restated (line 112), and S11 is unchanged. |
| F-105 | 032 | fixed | As readiness-045 recorded. |
| F-106 | 032 | fixed | Delivery v019 is cited with its hash and approval (lines 107, 211). |
| F-107 | 032 | fixed | As readiness-045 recorded. |
| F-108 | 034 | fixed | As readiness-045 recorded. |
| F-109 | 034 | fixed | As readiness-045 recorded. |
| F-110 | 038 | accepted-risk | RISK-207 is still listed (line 220) and accepted in MANIFEST (Risks row for RISK-207). |
| F-111 | 038 | fixed | As readiness-045 recorded. |
| F-112 | 038 | fixed | As readiness-045 recorded. |
| F-113 | 038 | fixed | As readiness-045 recorded. |
| F-114 | 039 | fixed | As readiness-045 recorded. |
| F-115 | 039 | fixed | As readiness-045 recorded. |
| F-116 | 039 | fixed | As readiness-045 recorded. |
| F-117 | 039 | fixed | As readiness-045 recorded. |
| F-118 | 039 | fixed | As readiness-045 recorded. |
| F-119 | 039 | fixed | As readiness-045 recorded. |
| F-120 | 040 | withdrawn | As readiness-045 recorded. |
| F-121 | 040 | withdrawn | As readiness-045 recorded. |
| F-122 | 041 | withdrawn | As readiness-045 recorded. |
| F-123 | 041 | withdrawn | As readiness-045 recorded. |
| F-124 | 041 | withdrawn | As readiness-045 recorded. |
| F-125 | 041 | withdrawn | As readiness-045 recorded. |
| F-126 | 041 | withdrawn | As readiness-045 recorded. |
| F-127 | 042 | fixed | As readiness-045 recorded. |
| F-128 | 042 | fixed | As readiness-045 recorded. |
| F-129 | 042 | fixed | As readiness-045 recorded. |
| F-130 | 042 | fixed | As readiness-045 recorded. |
| F-131 | 042 | fixed | As readiness-045 recorded. |
| F-132 | 042 | fixed | Its later return, F-139, is fixed in this pass (MANIFEST line 37 is 139123d). |
| F-133 | 042 | fixed | As readiness-045 recorded. |
| F-134 | 043 | fixed | As readiness-045 recorded; TASK-047's text is unchanged. |
| F-135 | 043 | fixed | As readiness-045 recorded; TASK-047's text is unchanged. |
| F-136 | 044 | withdrawn | As readiness-045 recorded. |
| F-137 | 045 | fixed | The finding was that the packet did not say what happens to stretch lines, and that no human had decided. The packet now carries komy's decision (lines 173, 213, 220, 602, 611, 647). komy took that decision as risk-owner, and MANIFEST records it as answered question Q-225 (row 521, receipt user-turn:2026-12-25/Accept the gap). It is not closed as accepted-risk because no RISK-NNN for this residual has an accepted row in MANIFEST's Risks table. Readiness-045 asked for "a RISK id or a RISK-201 rewording, and an acceptance row". The acceptance exists, but the RISK id part is still missing. Registering it is the lead's record step (O-53). Execution needs nothing more. The way the stretch's times are taken is raised as F-140. |
| F-138 | 045 | fixed | One start rule (a green run at 139123d, recorded before the start) and one flake rule (one unchanged rerun, both attempts recorded, otherwise S1) are stated at line 116. Lines 283 and 562 point to them, and AC5's reference is now defined. |
| F-139 | 045 | fixed | MANIFEST's Repository block records Base-sha 139123d (line 37), and S7 says so (line 234). |

Verdict: READY WITH ACCEPTED RISKS
