# Review - readiness pass 047

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: readiness
Pass: 047
Reviewer-role: independent-challenger
Fresh-context: yes
Candidate: baselines/handoff/v054
Candidate-hash: sha256:a667d5610e9479a484a5eb9de3eecfaf7ba87652731d31368c3cb46de2510bf7
Inputs: I read all of .discovery/I-002/baselines/handoff/v054/: MANIFEST.md, artifacts/07-execution-handoff.md (340 lines), DEC-015, DEC-016, SRC-042 and SRC-054. From .discovery/I-002/MANIFEST.md I read: Status and Repository (lines 9 to 59, Base-sha 973f784); the baseline rows for requirements v041, design v037, delivery v020, handoff v053 (invalidated) and v054 (candidate, with the dispatch's hash); approval rows 293 to 296; Q-073 and Q-219 to Q-226; the Risks rows for every RISK id the packet lists; and workflow row 1163. I read the charter, the Claude Code adapter, CLAUDE.md, .discovery/pex.config, the REVIEW template, readiness-046 in full and readiness-045's findings. I ran one text search in handoff v053 for how it named the picture modules (F-141). A search result listed the path of a drafts file. I did not open it or use it. I have no shell, so I did not recompute any hash or check the execution repository, CI or the hosted copy. The dispatch held no drafts or author reasoning. The session's memory index lists standing approvals. I used none of them.
Verdict: READY WITH ACCEPTED RISKS
Residual-risks: RISK-006, RISK-012, RISK-201, RISK-203, RISK-204, RISK-205, RISK-207, RISK-208

Notes on the residual risks:
- These are the packet's own list (line 107). Each has an `accepted` row by komy as risk-owner in MANIFEST's Risks table: RISK-006 (row 606, requirements v025 wording), RISK-012 (row 607, design v031 wording), RISK-201 (row 603, pass-038 wording), RISK-203, RISK-204 and RISK-205 (rows 610 to 612, design v014), RISK-207 (row 635) and RISK-208 (row 613).
- Sensitive workflows running without the live acceptance run (Q-097) are also carried, as komy's earlier acceptance, not as a RISK id.
- This review accepts none of them.

v054 is a new packet for SLICE-013: TASK-056 to TASK-060 from main 973f784. The base, the parents, the answered sitting question (Q-226) and the risk list all check out against MANIFEST. Every task has 4 to 7 criteria, and each criterion names an input, an output, an environment, a tolerance, a method and an owner. No finding blocks. Two medium findings (F-141 and F-142) each leave the planner to interpret one rule. Each has only one reading that lets the task be built, and a wrong reading ends in a stop (S5 or S9), not in silent harm. Two low findings follow.

This review approves nothing and accepts no risk.

## What was checked and holds
- **Candidate and parents.** The bundle's parents are requirements v041, design v037 and delivery v020, with Previous v053. MANIFEST rows 200, 209 and 213 mark them approved, row 212 marks v053 invalidated, and row 214 marks v054 as the candidate with the dispatch's hash.
- **Repository.** The packet gives the repository, target branch `main` and Base-sha 973f7843eff082a80e30431ab41e93c6dcf072bf (lines 42 to 45). MANIFEST's Repository block now reads the same value (line 37), so S7's drift check compares against the right base. Since 139123d the only change is v053's own TASK-055 (lines 55 to 57).
- **Blocking questions.** None. Q-226 is answered by komy as product-owner (MANIFEST row 526, receipt user-turn:2026-12-28/Own short sitting (Recommended)). The packet carries it as TASK-060, placed last (lines 27 to 31, 103 and 161), and as K3.
- **Shape and trace.** Criteria per task: TASK-056 has 6, TASK-057 has 7, TASK-058 has 6, TASK-059 has 4 and TASK-060 has 6. Each task links to SLICE-013 and its FR, BR, ADR and RISK ids, and each criterion's VER id is in its task's Verification line. No estimates are given. The files named are limits (prohibited or byte-identical files) or evidence paths, not prescriptions.
- **The fixed decisions match the decision records.** DEC-015 Option A (memory only, forgotten at the end of each Kenyan day, shared addresses count together) and Q-073 ("about 10" per address) are reflected in the "at least 5 and at most 10" tolerances. DEC-016 (production switch off) is reflected in each Rollout line.
- **FR-012's forms match SRC-042.** The short list (429 with `retry-after`, 500 `api_error`, 504 `timeout_error`, 529 or 503 `overloaded_error`, no answer) and the lasting forms are those of SRC-042's analysis item 5. Because "every other form" counts as lasting, the forms whose status Anthropic does not publish (disabled organization, `organization_on_hold`, empty credit) still class correctly whatever made-up status the test gives them.
- **Uncertainties are labelled as such.** These readings are stated with their stop (S9 or S18), so the planner does not have to guess:
  - when alerts (a) and (b) are judged;
  - where a missing forwarded address counts;
  - how the trusted front-door address is configured;
  - the caddy container being recreated with a new address;
  - ADR-006's unplaced retry;
  - the kept tests the limits touch.
- **Kept tests.** The six-simultaneous-submits test is named as kept and byte-identical. The packet says what happens if the per-address check would turn one of its submits away (S19). K2 limits test changes to added `conftest.py` lines and client addresses only.
- **Out of scope is explicit** in each task. Approvals list komy-only points K1 to K4 separately from what the standing approval covers.

## Findings

### F-141 - [medium, non-blocking] The byte-identical module list can be read to cover the code that TASK-056 and TASK-058 must change
- Where: 07-execution-handoff.md Packet, Prohibited-paths (a) (line 46): "every picture request, connector, loop, money and status module and `picture_record.json`". Also TASK-056 In-scope and AC3 (lines 176 and 194), and TASK-058 Blast-radius and In-scope (lines 248 and 249).
- Problem: The phrase can be read two ways:
  - "picture" qualifies all five words (the picture request, connector, loop, money and status modules SLICE-012 built);
  - or it means every connector, money and status module of the planner.

  Under the second reading, the Claude pot's locked step, where TASK-056 must add the check for the 60 "before both pots in the same transaction", would be a prohibited money module. The Claude client, whose failure path TASK-058 classes, would be a prohibited connector. In v053 the same modules were named "the picture connector" and so on, and no task touched the planner's money path, so the question did not come up.
- Why it matters: Only the first reading lets the slice be built. A planner who takes the second stops TASK-056 at once under S5. A planner who takes the first must still decide for each file in the Claude pot and Claude client whether it is "a money module". The direction of error is a stop, not a silent change, so this does not block.
- Requested change: Say that the list means the picture modules only, or name the Claude-pot locked step and the Claude client's failure path as changeable, inside `apps/planner/`, with `money_count.py` still byte-identical.

### F-142 - [medium, non-blocking] Alert (c)'s "one per form" de-duplication has no stated key, and several listed lasting forms share status, type and code
- Where: TASK-058 Outcome and In-scope (lines 242 and 249), Delegated-choices (line 252), AC1 (line 265). Slice-wide fixed decisions, FR-012 (line 153). SRC-042: "Its wording can change, so don't match on it".
- Problem: AC1 needs each lasting form to raise alert (c) once, "one per form", and a repeat of "the same form" inside the window to raise none. The packet says classes are decided by status, type and code, and that alert texts hold only those three. But three of AC1's forms are HTTP 400 `invalid_request_error` with no code, told apart only by their message:
  - the spend limit;
  - used-up credit as 400;
  - SRC-042's disabled organization.

  Two more are HTTP 402 `billing_error`: the billing failure and used-up credit as 402. If the de-duplication key is status, type and code, those forms are one form. A second one inside the window then raises nothing, which contradicts "each raises alert (c) ... one per form" unless each is tested in its own window. If the key includes the message, it matches on text that Anthropic says can change.
- Why it matters: The planner and tester must decide what "form" means for de-duplication. That decides whether komy gets a second alert when a different lasting cause follows the first inside the window. The practical harm is small, because the alerts would look identical and komy is already alerted. But AC1 as written cannot be judged the same way by two testers.
- Requested change: Say what identifies a form for de-duplication. Status, type, code and `retry-after` presence fits RISK-205 and the alert text. Then say that message-only variants are one form, tested as separate fixtures or windows. Or, if komy wants each cause alerted, say that message prefixes may be used for that purpose only.

### F-143 - [low] TASK-059 AC1 puts a web-process restart in the same day as a per-address bound of at most 10, which a restart can legitimately exceed
- Where: TASK-059 AC1 (line 301), Tolerance "per address 5 to 10". Accepted uncertainty RISK-204 (line 65).
- Problem: Each of the two web processes allows 5 per address. A restart empties one process's map, so before the restart an address can reach up to 10 shown starts, and after a restart it can go above 10, as RISK-204's "with two web processes and restarts" foresees. AC1 measures the limited address and restarts one web process "mid-day" in the same run. It does not say whether the restart comes before or after that address is turned away, or whether that address's count is taken with no restart between.
- Why it matters: If the generated day puts the restart before the limited address's turn-away, accepted behaviour fails AC1. The fixture generator is delegated, so the tester can order it safely, but nothing tells them to.
- Requested change: Say that the per-address bound is measured with no web restart between that address's first start and its turn-away, or that the restart comes after it. Keep "overall exactly 60 across the restart".

### F-144 - [low] TASK-056's delegated choice "its own day row" can be read against the fixed "column of the day's counter row"
- Where: Slice-wide fixed decisions, DEC-015 and ADR-013 (line 150): "the overall 60 is a column of the day's counter row in the platform database". TASK-056 Outcome (line 169) and Delegated-choices (line 179): "whether the count is a new column of an existing day row or its own day row".
- Problem: The fixed decision names one place, a column of the existing day counter row. The delegation allows "its own day row", which could mean a new table. The difference matters for ADR-007 (1), because the check and the raise must happen inside the one locked step, under the same lock as the pots.
- Why it matters: It is small. A new table is still additive, and AC2 and AC3 test the lock. But the planner may read the delegation as wider than the design allows.
- Requested change: Make the delegation match the fixed decision, or say that any choice must be read and raised under the same lock as the existing day counter row.

### Observations (builder or lead settles; not findings)
- O-56. (carries O-50) Line 10 calls the text a "Draft for the next handoff freeze after v053". The frozen text is v054.
- O-57. (carries O-47) Delivery v020 was recorded by the lead under the standing approval of 2026-12-21 (MANIFEST row 296). Whether that covers a Gate 5 baseline, a delivery-rep confirmation and the Gate 6 authorization under `receipt_sources=user-turn` is for a human to say. It is not a readiness finding.
- O-58. S8 names "two different internet connections for komy", while TASK-060 AC4 uses "a third connection" from the copy's console. The guide should say that the console's own connection is the third one. It should also say that it must differ from the two connections in AC3, and that it is not the front door's address.
- O-59. TASK-059's Constraints list S1, S5, S6, S14 and S17. S4, S7, S18 and S19 apply anyway by their own wording (every merge, every task start, any fix the run reveals). The planner should read them as applying.
- O-60. In TASK-060, AC1's made-up plan from komy's first connection counts toward that connection's 5 in AC3. If the sitting crosses 00:00 EAT, both limits reset mid-check. The guide may want to note both.
- O-61. Under F-137 and F-140's lesson, TASK-060's deploy restarts the web process while Caddy keeps running the Caddyfile already in place (line 57), so v053's deploy-stretch case does not come back.

## Closure of earlier findings
> Closures for F-001 to F-139 stand as readiness-046 recorded them. v054 is a
> new packet, and it changes nothing they rest on.

| Finding | Pass | Closure | Note |
| --- | --- | --- | --- |
| F-001 | 001 | fixed | As readiness-046 recorded. |
| F-002 | 001 | fixed | As readiness-046 recorded. |
| F-003 | 001 | fixed | As readiness-046 recorded. |
| F-004 | 001 | fixed | As readiness-046 recorded. |
| F-005 | 001 | fixed | As readiness-046 recorded. |
| F-006 | 001 | fixed | As readiness-046 recorded. |
| F-007 | 001 | fixed | As readiness-046 recorded. |
| F-008 | 001 | fixed | As readiness-046 recorded. |
| F-009 | 001 | fixed | As readiness-046 recorded. |
| F-010 | 002 | fixed | As readiness-046 recorded. |
| F-011 | 003 | fixed | As readiness-046 recorded. |
| F-012 | 003 | fixed | As readiness-046 recorded. |
| F-013 | 004 | fixed | As readiness-046 recorded. |
| F-014 | 004 | fixed | As readiness-046 recorded. |
| F-015 | 005 | withdrawn | As readiness-046 recorded. |
| F-016 | 005 | withdrawn | As readiness-046 recorded. |
| F-017 | 006 | fixed | As readiness-046 recorded. |
| F-018 | 006 | fixed | As readiness-046 recorded. |
| F-019 | 007 | fixed | As readiness-046 recorded. |
| F-020 | 007 | fixed | As readiness-046 recorded. |
| F-021 | 007 | fixed | As readiness-046 recorded. |
| F-022 | 008 | withdrawn | As readiness-046 recorded. |
| F-023 | 009 | withdrawn | As readiness-046 recorded. |
| F-024 | 010 | withdrawn | As readiness-046 recorded. |
| F-025 | 010 | fixed | As readiness-046 recorded. |
| F-026 | 011 | fixed | As readiness-046 recorded. |
| F-027 | 012 | fixed | As readiness-046 recorded. |
| F-028 | 012 | fixed | As readiness-046 recorded. |
| F-029 | 013 | fixed | As readiness-046 recorded. |
| F-030 | 013 | fixed | As readiness-046 recorded. |
| F-031 | 013 | fixed | As readiness-046 recorded. |
| F-032 | 013 | fixed | As readiness-046 recorded. |
| F-033 | 014 | fixed | As readiness-046 recorded. |
| F-034 | 014 | fixed | As readiness-046 recorded. |
| F-035 | 014 | fixed | As readiness-046 recorded. |
| F-036 | 015 | fixed | As readiness-046 recorded. |
| F-037 | 015 | fixed | As readiness-046 recorded. |
| F-038 | 015 | fixed | As readiness-046 recorded. |
| F-039 | 016 | withdrawn | As readiness-046 recorded. |
| F-040 | 016 | withdrawn | As readiness-046 recorded. |
| F-041 | 017 | fixed | As readiness-046 recorded. |
| F-042 | 017 | fixed | As readiness-046 recorded. |
| F-043 | 017 | fixed | As readiness-046 recorded. |
| F-044 | 017 | fixed | As readiness-046 recorded. |
| F-045 | 017 | fixed | As readiness-046 recorded. |
| F-046 | 017 | fixed | As readiness-046 recorded. |
| F-047 | 017 | fixed | As readiness-046 recorded. |
| F-048 | 017 | fixed | As readiness-046 recorded. |
| F-049 | 018 | fixed | As readiness-046 recorded. |
| F-050 | 018 | withdrawn | As readiness-046 recorded. |
| F-051 | 018 | withdrawn | As readiness-046 recorded. |
| F-052 | 018 | withdrawn | As readiness-046 recorded. |
| F-053 | 018 | withdrawn | As readiness-046 recorded. |
| F-054 | 019 | fixed | As readiness-046 recorded. |
| F-055 | 019 | fixed | As readiness-046 recorded. |
| F-056 | 019 | fixed | As readiness-046 recorded. |
| F-057 | 019 | fixed | As readiness-046 recorded. |
| F-058 | 019 | fixed | As readiness-046 recorded. |
| F-059 | 019 | fixed | As readiness-046 recorded. |
| F-060 | 020 | fixed | As readiness-046 recorded. |
| F-061 | 020 | fixed | As readiness-046 recorded. |
| F-062 | 020 | fixed | As readiness-046 recorded. |
| F-063 | 020 | fixed | As readiness-046 recorded. |
| F-064 | 020 | fixed | As readiness-046 recorded. |
| F-065 | 020 | fixed | As readiness-046 recorded. |
| F-066 | 021 | fixed | As readiness-046 recorded. |
| F-067 | 021 | fixed | As readiness-046 recorded. |
| F-068 | 021 | fixed | As readiness-046 recorded. |
| F-069 | 022 | withdrawn | As readiness-046 recorded. |
| F-070 | 022 | withdrawn | As readiness-046 recorded. |
| F-071 | 023 | withdrawn | As readiness-046 recorded. |
| F-072 | 023 | fixed | As readiness-046 recorded. |
| F-073 | 023 | fixed | As readiness-046 recorded. |
| F-074 | 023 | fixed | As readiness-046 recorded. |
| F-075 | 023 | fixed | As readiness-046 recorded. |
| F-076 | 023 | fixed | As readiness-046 recorded. |
| F-077 | 023 | fixed | As readiness-046 recorded. |
| F-078 | 024 | fixed | As readiness-046 recorded. |
| F-079 | 024 | fixed | As readiness-046 recorded. |
| F-080 | 024 | fixed | As readiness-046 recorded. |
| F-081 | 024 | fixed | As readiness-046 recorded. |
| F-082 | 025 | fixed | As readiness-046 recorded. |
| F-083 | 025 | fixed | As readiness-046 recorded. |
| F-084 | 025 | fixed | As readiness-046 recorded. |
| F-085 | 025 | fixed | As readiness-046 recorded. |
| F-086 | 026 | fixed | As readiness-046 recorded. |
| F-087 | 026 | fixed | As readiness-046 recorded. |
| F-088 | 026 | fixed | As readiness-046 recorded. |
| F-089 | 027 | fixed | As readiness-046 recorded. |
| F-090 | 027 | fixed | As readiness-046 recorded. |
| F-091 | 027 | fixed | As readiness-046 recorded. |
| F-092 | 028 | withdrawn | As readiness-046 recorded. |
| F-093 | 028 | withdrawn | As readiness-046 recorded. |
| F-094 | 029 | withdrawn | As readiness-046 recorded. |
| F-095 | 029 | withdrawn | As readiness-046 recorded. |
| F-096 | 029 | withdrawn | As readiness-046 recorded. |
| F-097 | 030 | fixed | As readiness-046 recorded. |
| F-098 | 030 | fixed | As readiness-046 recorded. |
| F-099 | 030 | fixed | As readiness-046 recorded. |
| F-100 | 030 | fixed | As readiness-046 recorded. |
| F-101 | 030 | fixed | As readiness-046 recorded. |
| F-102 | 030 | fixed | As readiness-046 recorded. |
| F-103 | 030 | fixed | As readiness-046 recorded. |
| F-104 | 032 | fixed | The hosted-copy hold is restated for this packet (line 45), with S11 (line 125). |
| F-105 | 032 | fixed | As readiness-046 recorded. |
| F-106 | 032 | fixed | Delivery v020 is cited with its hash and approval (lines 40 and 102), and MANIFEST row 296 holds it. |
| F-107 | 032 | fixed | As readiness-046 recorded. |
| F-108 | 034 | fixed | As readiness-046 recorded. |
| F-109 | 034 | fixed | As readiness-046 recorded. |
| F-110 | 038 | accepted-risk | RISK-207 is still listed (line 107) and accepted by komy in MANIFEST (Risks row 635). |
| F-111 | 038 | fixed | As readiness-046 recorded. |
| F-112 | 038 | fixed | As readiness-046 recorded. |
| F-113 | 038 | fixed | As readiness-046 recorded. |
| F-114 | 039 | fixed | As readiness-046 recorded. |
| F-115 | 039 | fixed | As readiness-046 recorded. |
| F-116 | 039 | fixed | As readiness-046 recorded. |
| F-117 | 039 | fixed | As readiness-046 recorded. |
| F-118 | 039 | fixed | As readiness-046 recorded. |
| F-119 | 039 | fixed | As readiness-046 recorded. |
| F-120 | 040 | withdrawn | As readiness-046 recorded. |
| F-121 | 040 | withdrawn | As readiness-046 recorded. |
| F-122 | 041 | withdrawn | As readiness-046 recorded. |
| F-123 | 041 | withdrawn | As readiness-046 recorded. |
| F-124 | 041 | withdrawn | As readiness-046 recorded. |
| F-125 | 041 | withdrawn | As readiness-046 recorded. |
| F-126 | 041 | withdrawn | As readiness-046 recorded. |
| F-127 | 042 | fixed | As readiness-046 recorded. |
| F-128 | 042 | fixed | As readiness-046 recorded. |
| F-129 | 042 | fixed | As readiness-046 recorded. |
| F-130 | 042 | fixed | As readiness-046 recorded. |
| F-131 | 042 | fixed | As readiness-046 recorded. |
| F-132 | 042 | fixed | MANIFEST's Base-sha again matches the packet: 973f784 (MANIFEST line 37; packet lines 44 and 59). |
| F-133 | 042 | fixed | As readiness-046 recorded. |
| F-134 | 043 | fixed | As readiness-046 recorded. |
| F-135 | 043 | fixed | As readiness-046 recorded. |
| F-136 | 044 | withdrawn | As readiness-046 recorded. |
| F-137 | 045 | fixed | As readiness-046 recorded. Its subject, sitting B's deploy stretch, is finished (SLICE-012 done, MANIFEST row 296), and it is not part of v054 (O-61). |
| F-138 | 045 | fixed | As readiness-046 recorded. v054 carries the same start rule and flake rule for its own base, 973f784 (line 49). |
| F-139 | 045 | fixed | MANIFEST's Base-sha reads 973f784 (line 37), and S7 says so (line 121). |
| F-140 | 046 | withdrawn | It was about TASK-032's deploy-stretch time source in v053's sitting B. That sitting is finished (MANIFEST row 296: sitting B PASS 2026-12-27), and v053 is invalidated (row 212). v054 has no deploy stretch and no excused-line criterion, so the finding no longer has a subject. MANIFEST row 295 records that it was carried to the sitting B guide. |

Verdict: READY WITH ACCEPTED RISKS
