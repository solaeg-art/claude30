# Review - readiness pass 049

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: readiness
Pass: 049
Reviewer-role: independent-challenger
Fresh-context: yes
Candidate: baselines/handoff/v056
Candidate-hash: sha256:83561fe1b1e848d3bea63e9d2d63a23e92b8522a311288dae66d5e5b350d3610
Inputs: I read all of .discovery/I-002/baselines/handoff/v056/MANIFEST.md, artifacts/07-execution-handoff.md (465 lines) and artifacts/decisions/DEC-042.md. I checked that DEC-011, DEC-012, DEC-015, DEC-016 and DEC-037 are listed, but did not read them. From .discovery/I-002/MANIFEST.md I read: Latest-handoff (line 18), Base-sha (line 37), baseline rows 219 to 221, approval rows 296 to 310, Q-232 and Q-233 (rows 546 and 547), the Risks rows for every RISK id the packet lists, and workflow rows 1203 to 1208. From delivery v022 (06-delivery-map.md) I read the SLICE-015 "Now" text (lines 1380 to 1444), the "SLICE-014 carry-overs" table (lines 1087 to 1124) and "Questions for komy" (lines 2361 to 2459). I also read the charter, CLAUDE.md, SYSTEM.md and readiness-048 in full. I have no shell, so I recomputed no hash and did not check the execution repository, CI or the hosted copy. The dispatch included background from the coordinator session: owner answers, including one about a re-run on pull request 81, whose author is not established. I did not use it as evidence. The session's memory index lists standing approvals. I used none of them. Every fact I rely on comes from MANIFEST.md or the frozen baselines.
Verdict: READY WITH ACCEPTED RISKS
Residual-risks: RISK-002, RISK-003, RISK-008, RISK-009, RISK-012, RISK-015, RISK-017, RISK-203, RISK-204, RISK-205, RISK-206, RISK-207, RISK-208, RISK-210, RISK-220, RISK-222, RISK-224, RISK-229, RISK-230

Notes on the residual risks:
- These are the packet's own list (line 116). Each one has an `accepted` row with komy as risk-owner in MANIFEST's Risks table:
  - RISK-002, RISK-008, RISK-009 and RISK-015: rows 613, 617, 620 and 623, 2026-12-11.
  - RISK-003 and RISK-012: rows 614 and 628, 2026-12-18.
  - RISK-017, RISK-203 to RISK-206, RISK-210, RISK-220, RISK-222 and RISK-224: rows 625 to 653, 2026-12-11, design v014.
  - RISK-207: row 656, 2026-12-15.
  - RISK-208: row 634, 2026-12-12.
  - RISK-229 and RISK-230: rows 658 and 659, 2026-12-30.
- Sensitive workflows running without the live acceptance run (Q-097) are also carried, as komy's earlier acceptance, not as a RISK id.
- This review accepts none of them.

v056 is a new packet for SLICE-015: TASK-069 to TASK-076, from main at ec2f71a. The base, the parents, komy's answers to Q-232 and Q-233, and the risk list all match MANIFEST. Every task has 4 to 7 criteria. Each criterion names an input, an output, an environment, fixtures, a tolerance, a method and an owner, and its VER id is in its task's Verification line. No finding blocks.

There is one medium finding, F-148. The packet lets TASK-072 decide *whether* the picture refusals that are already built follow ADR-014. But TASK-072 AC1 requires that they do. Two low findings follow.

This review approves nothing and accepts no risk.

## What was checked and holds
- **Candidate and parents.** The bundle's parents are requirements v041, design v040 and delivery v022, with Previous v055. MANIFEST marks delivery v022 approved (row 220), v055 invalidated (row 219) and v056 as the candidate with the dispatch's hash (row 221). The approval receipts the packet quotes (lines 109 to 111) match rows 305 to 307 and 310.
- **Repository.** The packet gives the repository, target branch `main` and Base-sha ec2f71a34e60d6b53f329cad3441b1d515cdcd55 (lines 48 to 51). MANIFEST's Repository block already reads ec2f71a (line 37), so S7 compares against the right base. The move from c95909a is v055's own eight merges (line 61).
- **Blocking questions.** None. komy answered Q-232 (a) and Q-233 (a) (MANIFEST rows 546 and 547):
  - Q-232 (a) becomes TASK-069 and K2.
  - Q-233 (a) becomes TASK-076, in the same sitting as TASK-075.

  Delivery v022 question 6 (a) asked komy as product owner and also as sponsor, and it said "You allow the changed test lines" (lines 2367 to 2377). So K2's receipt has a real basis.
- **Shape and trace.** Criteria per task:
  - TASK-069: 6
  - TASK-070: 4
  - TASK-071: 7
  - TASK-072: 5
  - TASK-073: 6
  - TASK-074: 6
  - TASK-075: 6
  - TASK-076: 4

  Every VER id that delivery v022 lists for SLICE-015 is used: VER-013, VER-016, VER-020, VER-023, VER-029, VER-039, VER-202, VER-204, VER-205, VER-219 and VER-221. No estimates are given. Every file the packet names is a limit, a kept test, an allowed test line, or an evidence or guide location. None of them tells the builder which file to change.
- **Delivery v022 carried.** The packet carries:
  - every SLICE-014 carry-over placed in the small fixes task (packet lines 150 to 155 against delivery lines 1109 to 1121);
  - the two named re-run rules, which end when TASK-069 merges (line 55);
  - the named limits (line 81);
  - the lead's items (lines 101 to 106);
  - the komy-only points (K1 to K8 against delivery lines 1405 to 1420).

  Dropping the 2027-01-12 rerun rule is correct, because TASK-061 has merged (delivery line 1090).
- **The rules about test changes are explicit.** The five changeable items each name their lines and the property they keep. Item 2 keeps lines 250 to 266 of the no-outbound test, `blocked_network == []` included, as delivery line 1119 requires. TASK-069 runs first, and the re-run rules cover both main's run at Base-sha and TASK-069's own head.
- **Key step (TASK-075).** It matches DEC-042 Option A as komy decided it (Record 2). That option's Cons already say that the key sits, for the length of a run, in an environment where building-team sessions work. S22 stops the task if either the lead or komy reads the rule more strictly.
- **Shared file.** The one `config/settings/base.py` line waits for K4. Its place (the file's new last line) and S18 are precise.
- **Out of scope is explicit** in each task. The komy-only points are separated from what the standing approval covers, and every answer except K2 is left empty.

## Findings

### F-148 - [medium, non-blocking] TASK-072 is told it may choose *whether* the built picture refusals follow ADR-014, but its AC1 requires that they do
- Where: 07-execution-handoff.md:
  - "Accepted non-blocking uncertainties", fifth bullet (line 75): "Whether the built picture refusals are brought to ADR-014's behaviour in TASK-072 is delegated to TASK-072".
  - TASK-072 Delegated-choices (line 305): "whether and how the built picture refusals move from stopping the copy to keeping the switch off".
  - TASK-072 AC1 (line 318). Its cases include "the picture stand-in on" and "a gate provider other than the real one", each with "a platform page answering as usual".
  - TASK-072 Problem (line 293): "at Base-sha only the picture record's checks are built". Line 75 lists four built refusals: the picture record, the picture stand-in in production, the gate provider, and the picture money settings.
- Problem: ADR-014 is approved design (slice-wide fixed decision, line 166). It says a failed check keeps the switch off "while the rest of the platform starts as usual". AC1 turns this into a pass condition for the stand-in and gate-provider cases. A refusal that still stops the copy cannot give "a platform page answering as usual". So the "whether" is not a real choice. If the builder chooses to keep the current behaviour, AC1 fails. The Problem line also counts the built refusals differently from line 75.
- Why it matters: The packet is not supposed to give execution the option of not following an approved ADR. As written, the planner must guess whether AC1's platform-page clause covers the built cases, or whether the delegation overrides it. Either guess produces a stop or a dispute at review.
- Requested change: State that the built picture refusals must follow ADR-014, as AC1 requires. Delegate only *how* they do, with S9 kept for the case where a protected path or kept test line would have to change. Make the Problem line's count of built refusals match line 75.

### F-149 - [low] TASK-069 AC5 requires every TASK-062 to TASK-068 test to pass "unchanged", but TASK-069 itself changes two of those files
- Where: TASK-069 AC5 (line 215): "every test of TASK-062 to TASK-068 passes unchanged". It conflicts with "Planner tests at the base" items 3 and 5 (lines 153 and 155), which change `tests/test_planner_task067.py` (the `reconciled` helper) and add lines to `tests/test_planner_task068.py`, both in TASK-069.
- Problem: Read literally, AC5 cannot hold once items 3 and 5 are made. This is the same kind of wording gap as readiness-048 F-146. The lead's ruling on F-146 (MANIFEST row 1203: measure against Base-sha plus the allowed lines) is not restated for this packet.
- Why it matters: It is small. The likely result is a false S1 or a tester's query that the lead then clears.
- Requested change: Say that "unchanged" in AC5 means apart from the lines items 3 and 5 allow. Also say once that, from TASK-070 on, diffs against Base-sha count TASK-069's allowed lines as allowed.

### F-150 - [low] Nothing says the VER-039 key and its hidden setting must be removed before TASK-076's guided deploy starts in the same sitting
- Where: Task order item 4 (line 179): "the closed copy and the run first, then the hosted deploy". TASK-075 AC5 (line 429) and Rollout (line 416), which allows "a rerun in full with a fresh key". TASK-076 Constraints (line 449) and AC3 (line 463).
- Problem: The key lives as a hidden setting of the building team's cloud environment (line 71). TASK-076 is guided by a building-team session in the same sitting. The packet orders the run before the deploy, but it does not require that komy's deletion of the key and removal of the setting (TASK-075 AC5) are recorded before TASK-076's guiding session starts. It also does not say what happens to TASK-076 if TASK-075 AC4 calls for a full rerun with a fresh key.
- Why it matters: The key cannot reach the hosted copy this way. But a session started in that environment while the setting still holds the key would have the key present. That extends the window DEC-042 Option A accepted and that RISK-208 covers, and S12's "any copy other than the closed copy" does not clearly cover a guiding session.
- Requested change: Make TASK-075 AC5's two recorded removals a precondition of TASK-076. Say whether TASK-076 waits for a rerun or goes ahead on the measured head.

### Observations (builder or lead settles; not findings)
- O-68. Line 65 says MANIFEST's Repository block "still records Base-sha c95909a". MANIFEST line 37 already reads ec2f71a, so the step the line asks for has been done and the sentence is out of date.
- O-69. TASK-070 AC2 cites RISK-201, but RISK-201 is not in TASK-070's Links or in the packet's residual-risk list. komy accepted it (MANIFEST row 624, 2026-12-25). The lead may want to name it with the others.
- O-70. K2's receipt comes from Q-232, whose MANIFEST row names the product-owner only. The sponsor capacity appears in delivery v022 question 6's text, not in the row. The exact line list (for example `tests/test_planner_task059.py` line 79) was drafted after komy's answer. The lead may want to read the five items back to komy when reporting TASK-069, as SYSTEM.md's "reflect each answer back" asks.
- O-71. TASK-073 AC1 and TASK-074 AC5 name the product-owner (komy) as the evidence owner of an inspection. Neither inspection is in the komy-only list. They most naturally fit inside K5 (a) and K1 or K6. The lead should ask for them there, not as separate steps.
- O-72. In this packet the picture loop module is byte-identical (line 52), where v055 allowed it to change for the harm pause. TASK-072 AC3 needs stopped picture attempts cleared while the switch is off. If that clearing is not already built outside the loop module, the need is S5 and returns to planning. It will not go wrong silently.
- O-73. TASK-075's closed copy is a test copy (line 73), so TASK-070's production-only refusals do not apply to it. The run kit sets `LIVE` in memory only. Both points are consistent with VER-205 and DEC-042 as the packet reads them.

## Closure of earlier findings
> Closures for F-001 to F-144 stand as readiness-048 recorded them. v056 is a
> new packet, and it changes nothing they rest on.

| Finding | Pass | Closure | Note |
| --- | --- | --- | --- |
| F-001 | 001 | fixed | As readiness-048 recorded. |
| F-002 | 001 | fixed | As readiness-048 recorded. |
| F-003 | 001 | fixed | As readiness-048 recorded. |
| F-004 | 001 | fixed | As readiness-048 recorded. |
| F-005 | 001 | fixed | As readiness-048 recorded. |
| F-006 | 001 | fixed | As readiness-048 recorded. |
| F-007 | 001 | fixed | As readiness-048 recorded. |
| F-008 | 001 | fixed | As readiness-048 recorded. |
| F-009 | 001 | fixed | As readiness-048 recorded. |
| F-010 | 002 | fixed | As readiness-048 recorded. |
| F-011 | 003 | fixed | As readiness-048 recorded. |
| F-012 | 003 | fixed | As readiness-048 recorded. |
| F-013 | 004 | fixed | As readiness-048 recorded. |
| F-014 | 004 | fixed | As readiness-048 recorded. |
| F-015 | 005 | withdrawn | As readiness-048 recorded. |
| F-016 | 005 | withdrawn | As readiness-048 recorded. |
| F-017 | 006 | fixed | As readiness-048 recorded. |
| F-018 | 006 | fixed | As readiness-048 recorded. |
| F-019 | 007 | fixed | As readiness-048 recorded. |
| F-020 | 007 | fixed | As readiness-048 recorded. |
| F-021 | 007 | fixed | As readiness-048 recorded. |
| F-022 | 008 | withdrawn | As readiness-048 recorded. |
| F-023 | 009 | withdrawn | As readiness-048 recorded. |
| F-024 | 010 | withdrawn | As readiness-048 recorded. |
| F-025 | 010 | fixed | As readiness-048 recorded. |
| F-026 | 011 | fixed | As readiness-048 recorded. |
| F-027 | 012 | fixed | As readiness-048 recorded. |
| F-028 | 012 | fixed | As readiness-048 recorded. |
| F-029 | 013 | fixed | As readiness-048 recorded. |
| F-030 | 013 | fixed | As readiness-048 recorded. |
| F-031 | 013 | fixed | As readiness-048 recorded. |
| F-032 | 013 | fixed | As readiness-048 recorded. |
| F-033 | 014 | fixed | As readiness-048 recorded. |
| F-034 | 014 | fixed | As readiness-048 recorded. |
| F-035 | 014 | fixed | As readiness-048 recorded. |
| F-036 | 015 | fixed | As readiness-048 recorded. |
| F-037 | 015 | fixed | As readiness-048 recorded. |
| F-038 | 015 | fixed | As readiness-048 recorded. |
| F-039 | 016 | withdrawn | As readiness-048 recorded. |
| F-040 | 016 | withdrawn | As readiness-048 recorded. |
| F-041 | 017 | fixed | As readiness-048 recorded. |
| F-042 | 017 | fixed | As readiness-048 recorded. |
| F-043 | 017 | fixed | As readiness-048 recorded. |
| F-044 | 017 | fixed | As readiness-048 recorded. |
| F-045 | 017 | fixed | As readiness-048 recorded. |
| F-046 | 017 | fixed | As readiness-048 recorded. |
| F-047 | 017 | fixed | As readiness-048 recorded. |
| F-048 | 017 | fixed | As readiness-048 recorded. |
| F-049 | 018 | fixed | As readiness-048 recorded. |
| F-050 | 018 | withdrawn | As readiness-048 recorded. |
| F-051 | 018 | withdrawn | As readiness-048 recorded. |
| F-052 | 018 | withdrawn | As readiness-048 recorded. |
| F-053 | 018 | withdrawn | As readiness-048 recorded. |
| F-054 | 019 | fixed | As readiness-048 recorded. |
| F-055 | 019 | fixed | As readiness-048 recorded. |
| F-056 | 019 | fixed | As readiness-048 recorded. |
| F-057 | 019 | fixed | As readiness-048 recorded. |
| F-058 | 019 | fixed | As readiness-048 recorded. |
| F-059 | 019 | fixed | As readiness-048 recorded. |
| F-060 | 020 | fixed | As readiness-048 recorded. |
| F-061 | 020 | fixed | As readiness-048 recorded. |
| F-062 | 020 | fixed | As readiness-048 recorded. |
| F-063 | 020 | fixed | As readiness-048 recorded. |
| F-064 | 020 | fixed | As readiness-048 recorded. |
| F-065 | 020 | fixed | As readiness-048 recorded. |
| F-066 | 021 | fixed | As readiness-048 recorded. |
| F-067 | 021 | fixed | As readiness-048 recorded. |
| F-068 | 021 | fixed | As readiness-048 recorded. |
| F-069 | 022 | withdrawn | As readiness-048 recorded. |
| F-070 | 022 | withdrawn | As readiness-048 recorded. |
| F-071 | 023 | withdrawn | As readiness-048 recorded. |
| F-072 | 023 | fixed | As readiness-048 recorded. |
| F-073 | 023 | fixed | As readiness-048 recorded. |
| F-074 | 023 | fixed | As readiness-048 recorded. |
| F-075 | 023 | fixed | As readiness-048 recorded. |
| F-076 | 023 | fixed | As readiness-048 recorded. |
| F-077 | 023 | fixed | As readiness-048 recorded. |
| F-078 | 024 | fixed | As readiness-048 recorded. |
| F-079 | 024 | fixed | As readiness-048 recorded. |
| F-080 | 024 | fixed | As readiness-048 recorded. |
| F-081 | 024 | fixed | As readiness-048 recorded. |
| F-082 | 025 | fixed | As readiness-048 recorded. |
| F-083 | 025 | fixed | As readiness-048 recorded. |
| F-084 | 025 | fixed | As readiness-048 recorded. |
| F-085 | 025 | fixed | As readiness-048 recorded. |
| F-086 | 026 | fixed | As readiness-048 recorded. |
| F-087 | 026 | fixed | As readiness-048 recorded. |
| F-088 | 026 | fixed | As readiness-048 recorded. |
| F-089 | 027 | fixed | As readiness-048 recorded. |
| F-090 | 027 | fixed | As readiness-048 recorded. |
| F-091 | 027 | fixed | As readiness-048 recorded. |
| F-092 | 028 | withdrawn | As readiness-048 recorded. |
| F-093 | 028 | withdrawn | As readiness-048 recorded. |
| F-094 | 029 | withdrawn | As readiness-048 recorded. |
| F-095 | 029 | withdrawn | As readiness-048 recorded. |
| F-096 | 029 | withdrawn | As readiness-048 recorded. |
| F-097 | 030 | fixed | As readiness-048 recorded. |
| F-098 | 030 | fixed | As readiness-048 recorded. |
| F-099 | 030 | fixed | As readiness-048 recorded. |
| F-100 | 030 | fixed | As readiness-048 recorded. |
| F-101 | 030 | fixed | As readiness-048 recorded. |
| F-102 | 030 | fixed | As readiness-048 recorded. |
| F-103 | 030 | fixed | As readiness-048 recorded. |
| F-104 | 032 | fixed | As readiness-048 recorded. The hosted-copy hold is restated for this packet (line 51), with S11 (line 134). |
| F-105 | 032 | fixed | As readiness-048 recorded. |
| F-106 | 032 | fixed | As readiness-048 recorded. |
| F-107 | 032 | fixed | As readiness-048 recorded. |
| F-108 | 034 | fixed | As readiness-048 recorded. |
| F-109 | 034 | fixed | As readiness-048 recorded. |
| F-110 | 038 | accepted-risk | As readiness-048 recorded. RISK-207, which komy accepted (MANIFEST Risks row 656), is listed in this packet for the one `config/settings/base.py` line. |
| F-111 | 038 | fixed | As readiness-048 recorded. |
| F-112 | 038 | fixed | As readiness-048 recorded. |
| F-113 | 038 | fixed | As readiness-048 recorded. |
| F-114 | 039 | fixed | As readiness-048 recorded. |
| F-115 | 039 | fixed | As readiness-048 recorded. |
| F-116 | 039 | fixed | As readiness-048 recorded. |
| F-117 | 039 | fixed | As readiness-048 recorded. |
| F-118 | 039 | fixed | As readiness-048 recorded. |
| F-119 | 039 | fixed | As readiness-048 recorded. |
| F-120 | 040 | withdrawn | As readiness-048 recorded. |
| F-121 | 040 | withdrawn | As readiness-048 recorded. |
| F-122 | 041 | withdrawn | As readiness-048 recorded. |
| F-123 | 041 | withdrawn | As readiness-048 recorded. |
| F-124 | 041 | withdrawn | As readiness-048 recorded. |
| F-125 | 041 | withdrawn | As readiness-048 recorded. |
| F-126 | 041 | withdrawn | As readiness-048 recorded. |
| F-127 | 042 | fixed | As readiness-048 recorded. |
| F-128 | 042 | fixed | As readiness-048 recorded. |
| F-129 | 042 | fixed | As readiness-048 recorded. |
| F-130 | 042 | fixed | As readiness-048 recorded. |
| F-131 | 042 | fixed | As readiness-048 recorded. |
| F-132 | 042 | fixed | As readiness-048 recorded. MANIFEST's Base-sha matches this packet: ec2f71a (MANIFEST line 37; packet line 50). |
| F-133 | 042 | fixed | As readiness-048 recorded. |
| F-134 | 043 | fixed | As readiness-048 recorded. |
| F-135 | 043 | fixed | As readiness-048 recorded. |
| F-136 | 044 | withdrawn | As readiness-048 recorded. |
| F-137 | 045 | fixed | As readiness-048 recorded. |
| F-138 | 045 | fixed | As readiness-048 recorded. v056 carries the same start rule and flake rule for its own base, ec2f71a (line 55). |
| F-139 | 045 | fixed | As readiness-048 recorded. MANIFEST's Base-sha reads ec2f71a (line 37), and S7 says so (line 130). |
| F-140 | 046 | withdrawn | As readiness-048 recorded. |
| F-141 | 047 | fixed | As readiness-048 recorded. |
| F-142 | 047 | fixed | As readiness-048 recorded. |
| F-143 | 047 | withdrawn | As readiness-048 recorded. |
| F-144 | 047 | withdrawn | As readiness-048 recorded. |
| F-145 | 048 | withdrawn | It was about v055's TASK-067, where the restore reconcile had to honour the kept, held and withdrawn states. MANIFEST row 1203 records the lead's ruling that TASK-067 extends the reconcile, with its own criterion. TASK-067 merged as pull request 80 (packet line 14), and v055 is invalidated (row 219). v056 has no such task. I did not check the merged code. |
| F-146 | 048 | withdrawn | It was about v055's diffs against Base-sha after TASK-061. v055 is invalidated, and the lead's ruling is in row 1203. The same kind of gap recurs in v056 as F-149. |
| F-147 | 048 | withdrawn | It was about whether TASK-061 must merge before TASK-068. Both merged (pull requests 74 and 81), and row 1203 records the ruling. v056 puts TASK-069 first explicitly (Task order item 1). |

Verdict: READY WITH ACCEPTED RISKS
