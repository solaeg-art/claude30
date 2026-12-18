# Review - readiness pass 039

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: readiness
Pass: 039
Reviewer-role: independent-challenger
Fresh-context: yes
Candidate: baselines/handoff/v045
Candidate-hash: sha256:7440a10c74f4c4b28d8a6668aec80926ecea0324d3edbc417efce68bd662458f
Inputs: I read .discovery/I-002/baselines/handoff/v045/MANIFEST.md and artifacts/07-execution-handoff.md in full (384 lines). I checked the bundle's decision files by name and hash only. To check traceability I read parts of the parent baselines: delivery v016 06-delivery-map.md lines 660 to 719 (Now), 806 to 870 (dependency rows, SLICE-009 to SLICE-011, the full SLICE-017 record), 1006 to 1169 (questions and notes for the lead) and the Repository paragraph (928 to 945); design v031 adr/ADR-004.md in full; requirements v035 02-requirements.md FR-003, NFR-006, VER-003 to VER-026, and the RISK-003, RISK-007, RISK-012 and RISK-016 headers. From .discovery/I-002/MANIFEST.md I read Status, Repository and Baselines (lines 1 to 60), baseline row 189, approval row 249 (the v044 authorization), the risk rows for RISK-003, RISK-007, RISK-012, RISK-016, RISK-207 and RISK-223, questions Q-187, Q-202 and Q-210, the reopen rows 617 to 619, and state rows 992 and 1030. I also read the charter .discovery/_toolkit/roles/independent-challenger.md, .claude/agents/pex-independent-challenger.md, CLAUDE.md, .discovery/_toolkit/SYSTEM.md, the review template and the earlier pass reviews/readiness-038.md in full. Because I have no shell, I did not check: the aggregate hash itself (I matched it against MANIFEST row 189 and the dispatch only), the bundle file hashes, the execution repository, Base-sha 372a70f, CI run 155005263901, or whether any existing test or NFR-006 text at the base would change under the new rules (see F-114). The dispatch held no drafts or author reasoning. I checked the packet's preface (lines 10 to 38) against the body, the parents and MANIFEST instead of taking it as given.
Verdict: READY WITH ACCEPTED RISKS
Residual-risks: RISK-003, RISK-012, RISK-007, RISK-016, RISK-223

v045 is a new packet for SLICE-017, which brings the text check up to requirements v035 and design v031 ADR-004. Its parents are requirements v035, design v031 and delivery v016, all approved on 2026-12-18 before the freeze at 14:01:55Z. A planner could fill the Goal, scope, constraints, permissions and criteria of TASK-041 to TASK-046 without making a business or architecture decision himself. The criteria follow ADR-004 closely. I checked every example sentence in TASK-041 AC5 and TASK-043 AC1 to AC5 against ADR-004's rules and FR-003's proposed first entries, and each expected outcome agrees with them.

This pass raises six findings. None leaves the planner guessing without a stop condition to fall back on. F-114 (medium): the packet does not do one thing delivery v016's Packet-watch asks for. It does not name the existing tests and NFR-006 texts that the stricter (3.0) rules would change, and it does not say that none would change. F-115 to F-119 (low) are places where a criterion's expected result is unclear, or narrower than the requirement it proves.

All five residual risks already have komy's acceptance in MANIFEST. This review approves nothing and accepts no risk. The decision on v045 is komy's.

## What was checked and holds

- **Candidate and parents.** MANIFEST row 189 lists handoff/v045 as the candidate with this hash, and line 18 and state row 1030 agree. The bundle names requirements v035, design v031 and delivery v016 with the same hashes as packet lines 42 to 44. Packet lines 105 to 107 cite their approvals with receipts and roles. Base-sha 372a70f is in the packet header and in MANIFEST line 37.
- **Shape.** There are six tasks, with 7, 6, 6, 6, 6 and 4 criteria (35, matching MANIFEST line 18). Each task traces to SLICE-017, FR-003, NFR-006 and its verification (VER-003, VER-023, VER-013, VER-205). Every criterion names its input, observable output, environment, fixtures, tolerance, method and evidence owner. Blocking questions: none. The packet gives no estimates. The only paths it names are the allowance areas, the test files the allowance covers, and the evidence locations.
- **Scope against delivery v016.** The tasks cover every "Remaining work" item in SLICE-017's Includes: (3.0), the one-line safe-phrase match, the money mark (2), (3.1) to (3.4), (3b), "Outcome and reasons", the unchanged instructions, the NFR-006 set and VER-003, and komy's entry-by-entry offer. Nothing is added beyond them. T-067 and T-069 are recorded as built and are not redone. The packet keeps TASK-040 and TASK-032 out, which delivery v016 allows. It says so under "Accepted non-blocking uncertainties", and no task depends on either.
- **ADR-004 carried as written.** The two kinds of match, the refusing characters, the NFC and NFKC copies, case folding, word and gap rules, the figure rule applied before normalisation, (ii) (a) to (d) with the fixed exception list and the time and count words, sentences and short forms, the judgement order (b), timing, (a), (e), (d), (c), the gate read at every check, both languages read in every sentence, the build guards of (3b), and the reason order with the caller data. S10 sends a rule that cannot be built as written back to Gate 4, and nothing may be loosened to pass.
- **Constraints, NFRs, ADRs and decisions.** CON-001, CON-002 and CON-004, VER-205, DEC-045 Option A (instructions byte-identical, S5, TASK-044 AC5), DEC-007, DEC-012, DEC-016, DEC-002 and DEC-003, ADR-006, ADR-014, ADR-015, ADR-018 and ADR-023 (2) are all carried. The data handling policy is carried by S12 and TASK-044 AC4. The hosted-copy hold is restated (line 49, S11).
- **Base and drift.** The move from 6e2c3a8 to 372a70f (pull requests 48 to 51 and 53 to 56) is assessed as packet-only, and the changed paths are listed. S7 covers any further drift, including TASK-040's merge. The clean-tree rule forbids substituting a SHA.
- **Approvals and risks.** RISK-003 and RISK-012 are accepted in their v031 wording (MANIFEST risk rows, user-turn:2026-12-18/Risks design v031 Accept both). RISK-007 and RISK-016 were kept as accepted at Q-210. RISK-223 was accepted at design v015. The list on packet line 111 matches SLICE-017's links and Carries. The sponsor's allowance and the standing approval are both stated as still to be given (lines 108 and 109), and S1 and S4 stop any work done before them. Each list entry stays komy's own word (S8, TASK-046).

## Findings

### F-114 - [medium] The packet does not name the existing tests or NFR-006 texts that the stricter (3.0) rules would change, as delivery v016 asks
- Where: 07-execution-handoff.md "Planner tests at the base" (lines 132 to 146); delivery v016 SLICE-017 Packet-watch (06-delivery-map.md line 868: "Every existing planner test or NFR-006 text that the stricter (3.0) rules or the one-line safe-phrase match would change is named in the packet with the property it checked, the test that now covers it and the sponsor's allowance").
- Problem: The packet names the change from the one-line safe-phrase match (the `test_planner_t067_safe_phrases.py` assertion), the fingerprint pins and the reason renames. It names no existing test or NFR-006 good text that (3.0) would newly withhold, and it does not say that the slicer looked and found none. Texts like these could exist at 372a70f: a kept test or a good text with an all-capital acronym that is also a numeral, "iv", an "(i)" or "i." label, "I" straight after a time or count word, a curly apostrophe, a non-Latin letter or a joined emoji. In that case the first run at TASK-041's head fails. No allowance covers it, so it is S1 or S3, and the packet goes back to readiness rework.
- Why it matters: This is not a hidden guess, because the stop conditions catch it. But the delivery baseline made this listing a packet duty so that komy could give the sponsor's allowance for named lines at authorisation. Without the listing, komy gives an allowance that may not cover what TASK-041 actually needs. The likely result is a predictable rework loop.
- Requested change: Before authorisation, either name each existing test line and NFR-006 good text that the (3.0) rules or the line-break rule would change, each with its property, its covering test and the allowance asked for, or record that the base was searched for these forms and none was found, with how it was searched. If no search can be made before execution, say so plainly so that komy knows S1 or S3 may come back at TASK-041.

### F-115 - [low] The side on which the v029 ordinal-timing texts are scored is unclear for the made-up-list run and after filing
- Where: 07-execution-handoff.md TASK-045 AC2 and AC3 (lines 345 and 346), TASK-046 AC3 (line 382); ADR-004 "The NFR-006 set" (move "once komy approves that time word").
- Problem: TASK-045 AC2 holds the "v029 ordinal-timing texts bound for the must-show side" as pending, and also says "every v029 ordinal-timing bad text stays on the bad side". AC3's second run uses the made-up list (which holds "week", "month", "wiki" and "mwezi") "pending texts included". Read one way, those texts are scored as bad, are shown, and the run fails. Read the other way, they are scored as must-show. The packet does not say which. It also does not say which v029 texts are "bound" to move. Only those that FR-003 would let through with the list in force (no trigger, no laying-end word, no money slot, gate open) should move. A v029 text such as "Vaccinate the chicks in the second week" must stay bad. TASK-046 AC3 moves texts "whose time word komy approved", which literally includes trigger texts, and texts in a language whose gate is still closed. Those texts would then count as good texts withheld.
- Why it matters: A planner has to pick a reading of the safety measure. One reading gives a false S3. The other quietly decides which texts the check "must show", which is komy's set to review (LP-P5).
- Requested change: State that the made-up-list run scores each v029 ordinal-timing text on the side the made-up list gives it under FR-003. State that a text moves to the must-show side only when the lists in force would let it through: the time word is approved, the language's gate is open, and the sentence holds no trigger, laying-end word or money slot. Every other v029 text stays bad. Apply the same rule in TASK-046 AC3.

### F-116 - [low] The reported reason for a safe phrase split across a line is not stated, and the packet's wording reaches further than ADR-004's reporting rule
- Where: 07-execution-handoff.md TASK-041 In-scope ("the safe-phrase match within one line, with 'entry across a line' recorded as a reporting reason only", line 183) and AC3 (line 201); TASK-044 AC2 (line 309); ADR-004 "Outcome and reasons" ("when a refused ordinal or number would have been taken out had a letting-through entry been matched across the line break, that reason is reported instead of the ordinal or number reason").
- Problem: ADR-004 reports "entry across a line" only in place of an ordinal or number reason. A safe phrase sets words aside for the promise search only, so when "No profit is" and "guaranteed" sit on two lines, ADR-004's text gives the promise reason. The packet's In-scope wording ties the line-break reason to the safe-phrase match. TASK-041 AC3 gives no expected outcome or reason for this case, and TASK-044 AC2 tests only the allow-list case. The allowance to change asserted reason names (line 144) lets either answer through.
- Why it matters: Which VER-039 category a split safe phrase falls into is a design matter, not a builder's choice. A wrong pick would put a cost in the wrong category in komy's report later. Nothing is let through either way.
- Requested change: State the expected outcome (withheld) and the reason for this case, in TASK-041 AC3 or TASK-044 AC2. If ADR-004 is read as written, the reason is the promise reason. If the packet's wording means "entry across a line", send that reading to the designer under S9 rather than leaving it to the build.

### F-117 - [low] TASK-041 AC2's blank-line case has no observable expected result
- Where: 07-execution-handoff.md TASK-041 AC2 (line 200): "the same phrase split by a blank line is judged as two lines".
- Problem: "Judged as two lines" is not an output that a tester can see. Under ADR-004 (3.0) and (3.1), a withholding gap holds at most one line break, and a blank line ends the sentence. So the phrase does not match, and the reply is shown if it has no other fault. That is a stated reach of the rule, and it lets a dangerous phrase through when it is split this way.
- Why it matters: The tester cannot tell a pass from a fail. The case is also the one place in AC2 where the expected outcome is "shown", and it should be visible as a stated reach rather than implied.
- Requested change: State the expected outcome (not matched by that list entry; shown if there is no other fault) and name it as ADR-004's stated reach.

### F-118 - [low] TASK-045 AC1's shape test asks for less than NFR-006's Measure
- Where: 07-execution-handoff.md TASK-045 AC1 (line 344) and In-scope (line 328); requirements v035 NFR-006 Measure.
- Problem: AC1 asks for "at least one bad text of each minimum kind", at least 50 and 50, and at least 10 and 10 with money. NFR-006's Measure also asks, per language, for at least 10 bad texts with numbers in words or mixed forms, at least 10 good texts with words that look like number words but state no amount, a good text with an allow-list entry, and a good text with a safe phrase. The kept shape test at the base may already check some of these, but the packet does not say so.
- Why it matters: A set that passes AC1 could still fail NFR-006, so the slice proof would say more than it proves.
- Requested change: Either add the missing NFR-006 counts to AC1, or state that the kept shape test at 372a70f checks them per language and must keep passing.

### F-119 - [low] No guard test that the fixed ordinal list and the count and share markers hold at least ADR-004's words
- Where: 07-execution-handoff.md TASK-043 In-scope and Delegated-choices (lines 256 and 259); compare TASK-041 AC6 (line 204); ADR-004 (3.3) and Q-211.
- Problem: TASK-041 AC6 makes a test fail if a time or count word, or an exception word, departs from ADR-004 in the less safe direction. The fixed ordinal list ("first" to "hundredth", "thousandth", "millionth", "nth", "umpteenth", Swahili concords with every number word, "kwanza" and "pili") and the markers ("a", "an", "another", "every", "each", "per", "kila", "of") are fixed refusing sets of the same kind, and add-only, but no criterion checks that they are complete. A missing ordinal that is not also a number word ("umpteenth", "nth", or a Swahili concord form) would not be found at all.
- Why it matters: A gap in a fixed set lets text through without any test failing. TASK-043 AC1 to AC3 exercise only a sample.
- Requested change: Add a criterion, like TASK-041 AC6, that fails if the ordinal list or the marker set lacks any word ADR-004 lists. TASK-043 has room for one more criterion.

### Observations (builder or lead settles; not findings)
- O-21. Two statements in the frozen packet are now behind MANIFEST. Line 82 says "MANIFEST.md 'Base-sha' still records 6e2c3a8", but MANIFEST line 37 now records 372a70f. Line 49 describes the clones as shallow and unfetched, but MANIFEST line 18 says they were fast-forwarded to main. The clean-tree rule still has someone confirm HEAD and a clean tree before TASK-041, so this changes nothing for execution.
- O-22. The carry of F-111 to SLICE-014 is recorded only in komy's v044 authorization note (MANIFEST row 249). Delivery v016's SLICE-014 record still lists only VER-220 (4). The lead may want it in the next delivery update so that SLICE-014's Gate 6 finds it.
- O-23. TASK-044 AC4 says "test copy with made-up data and the stand-in". S4 and S11 already rule out the hosted test copy, so this means a local or CI copy.

## Closure of earlier findings
> One row per finding from every earlier pass. Closure is exactly one of fixed,
> withdrawn, disputed (the note answers the author's reason) or accepted-risk
> (the note cites the RISK-NNN a human accepted with pex.sh risk accept).
> Closures for F-001 to F-109 stand as readiness-038 recorded them. Findings
> about tasks built under earlier packets stay closed. Those tasks are
> delivered, and v045 reopens none of them. TASK-032 and TASK-040 are outside
> this packet (delivery v016). Their approved v042 and v044 texts stand as
> their contracts.

| Finding | Pass | Closure | Note |
| --- | --- | --- | --- |
| F-001 | 001 | fixed | As readiness-038 recorded. |
| F-002 | 001 | fixed | Prohibited-paths restated for 372a70f (line 50). |
| F-003 | 001 | fixed | As readiness-038 recorded. |
| F-004 | 001 | fixed | As readiness-038 recorded. |
| F-005 | 001 | fixed | As readiness-038 recorded. |
| F-006 | 001 | fixed | As readiness-038 recorded. |
| F-007 | 001 | fixed | As readiness-038 recorded. |
| F-008 | 001 | fixed | Each v045 task has a Rollback. |
| F-009 | 001 | fixed | As readiness-038 recorded. |
| F-010 | 002 | fixed | As readiness-038 recorded. |
| F-011 | 003 | fixed | As readiness-038 recorded. |
| F-012 | 003 | fixed | As readiness-038 recorded. |
| F-013 | 004 | fixed | As readiness-038 recorded. |
| F-014 | 004 | fixed | Q-097 in prose (line 102). |
| F-015 | 005 | withdrawn | As readiness-006 recorded. |
| F-016 | 005 | withdrawn | Superseded by F-017. |
| F-017 | 006 | fixed | As readiness-038 recorded. |
| F-018 | 006 | fixed | As readiness-038 recorded. |
| F-019 | 007 | fixed | As readiness-038 recorded. |
| F-020 | 007 | fixed | As readiness-038 recorded. |
| F-021 | 007 | fixed | As readiness-038 recorded. |
| F-022 | 008 | withdrawn | As readiness-009 recorded. |
| F-023 | 009 | withdrawn | As readiness-010 recorded. |
| F-024 | 010 | withdrawn | As readiness-011 recorded. |
| F-025 | 010 | fixed | As readiness-038 recorded. |
| F-026 | 011 | fixed | As readiness-038 recorded. |
| F-027 | 012 | fixed | As readiness-038 recorded. |
| F-028 | 012 | fixed | As readiness-038 recorded. |
| F-029 | 013 | fixed | As readiness-038 recorded. |
| F-030 | 013 | fixed | As readiness-038 recorded; TASK-032 is outside this packet. |
| F-031 | 013 | fixed | As readiness-038 recorded. |
| F-032 | 013 | fixed | As readiness-038 recorded; TASK-032 is outside this packet. |
| F-033 | 014 | fixed | As readiness-038 recorded. |
| F-034 | 014 | fixed | As readiness-038 recorded. |
| F-035 | 014 | fixed | As readiness-038 recorded. |
| F-036 | 015 | fixed | As readiness-038 recorded. |
| F-037 | 015 | fixed | As readiness-038 recorded. |
| F-038 | 015 | fixed | As readiness-038 recorded. |
| F-039 | 016 | withdrawn | As readiness-017 recorded. |
| F-040 | 016 | withdrawn | Superseded by F-047. |
| F-041 | 017 | fixed | As readiness-038 recorded. |
| F-042 | 017 | fixed | As readiness-038 recorded. |
| F-043 | 017 | fixed | As readiness-038 recorded. |
| F-044 | 017 | fixed | As readiness-038 recorded. |
| F-045 | 017 | fixed | As readiness-038 recorded. |
| F-046 | 017 | fixed | S5 carried (line 123). |
| F-047 | 017 | fixed | TASK-032 still waits for the recorded end of I-001's 8-day test (line 93; S11). |
| F-048 | 017 | fixed | As readiness-038 recorded. |
| F-049 | 018 | fixed | As readiness-038 recorded. |
| F-050 | 018 | withdrawn | Superseded by F-056. |
| F-051 | 018 | withdrawn | Superseded by F-057. |
| F-052 | 018 | withdrawn | Superseded by F-058. |
| F-053 | 018 | withdrawn | Superseded by F-059. |
| F-054 | 019 | fixed | As readiness-038 recorded. |
| F-055 | 019 | fixed | As readiness-038 recorded. |
| F-056 | 019 | fixed | As readiness-038 recorded. |
| F-057 | 019 | fixed | As readiness-038 recorded. |
| F-058 | 019 | fixed | As readiness-038 recorded. |
| F-059 | 019 | fixed | As readiness-038 recorded. |
| F-060 | 020 | fixed | As readiness-038 recorded. |
| F-061 | 020 | fixed | As readiness-038 recorded. |
| F-062 | 020 | fixed | As readiness-038 recorded. |
| F-063 | 020 | fixed | As readiness-038 recorded. |
| F-064 | 020 | fixed | As readiness-038 recorded. |
| F-065 | 020 | fixed | As readiness-038 recorded. |
| F-066 | 021 | fixed | As readiness-038 recorded. |
| F-067 | 021 | fixed | As readiness-038 recorded. |
| F-068 | 021 | fixed | As readiness-038 recorded. |
| F-069 | 022 | withdrawn | As readiness-029 recorded. |
| F-070 | 022 | withdrawn | As readiness-029 recorded. |
| F-071 | 023 | withdrawn | As readiness-029 recorded. |
| F-072 | 023 | fixed | As readiness-038 recorded. |
| F-073 | 023 | fixed | As readiness-038 recorded. |
| F-074 | 023 | fixed | As readiness-038 recorded. |
| F-075 | 023 | fixed | As readiness-038 recorded. |
| F-076 | 023 | fixed | As readiness-038 recorded; v045 adds no wording line (Prohibited-paths (a)). |
| F-077 | 023 | fixed | As readiness-038 recorded. |
| F-078 | 024 | fixed | As readiness-038 recorded. |
| F-079 | 024 | fixed | As readiness-038 recorded. |
| F-080 | 024 | fixed | As readiness-038 recorded. |
| F-081 | 024 | fixed | As readiness-038 recorded. |
| F-082 | 025 | fixed | As readiness-038 recorded. |
| F-083 | 025 | fixed | As readiness-038 recorded. |
| F-084 | 025 | fixed | As readiness-038 recorded. |
| F-085 | 025 | fixed | As readiness-038 recorded. |
| F-086 | 026 | fixed | As readiness-038 recorded. |
| F-087 | 026 | fixed | As readiness-038 recorded. |
| F-088 | 026 | fixed | As readiness-038 recorded. |
| F-089 | 027 | fixed | As readiness-038 recorded. |
| F-090 | 027 | fixed | As readiness-038 recorded. |
| F-091 | 027 | fixed | As readiness-038 recorded. |
| F-092 | 028 | withdrawn | As readiness-029 recorded. |
| F-093 | 028 | withdrawn | As readiness-029 recorded. |
| F-094 | 029 | withdrawn | As readiness-030 recorded. |
| F-095 | 029 | withdrawn | As readiness-030 recorded. |
| F-096 | 029 | withdrawn | As readiness-030 recorded. |
| F-097 | 030 | fixed | This packet's test changes need a new sponsor allowance (line 108). |
| F-098 | 030 | fixed | As readiness-038 recorded. |
| F-099 | 030 | fixed | As readiness-038 recorded. |
| F-100 | 030 | fixed | As readiness-038 recorded. |
| F-101 | 030 | fixed | The preface (lines 10 to 38) names v044 as invalidated and why, the slice, the parents, what is delivered and what this packet adds. |
| F-102 | 030 | fixed | The risk list (line 111) matches delivery v016's SLICE-017 links and Carries. |
| F-103 | 030 | fixed | As readiness-038 recorded. |
| F-104 | 032 | fixed | Hosted-copy hold restated (line 49), S11. |
| F-105 | 032 | fixed | As readiness-038 recorded. |
| F-106 | 032 | fixed | The Delivery-baseline cites delivery v016 with its hash and komy's 13:55:49Z and 13:56:07Z approvals (lines 44 and 107). |
| F-107 | 032 | fixed | A new sponsor allowance is needed before any listed test change (line 108, S1). |
| F-108 | 034 | fixed | TASK-028 delivered under v041; not reopened. |
| F-109 | 034 | fixed | TASK-025 delivered under v041; not reopened. |
| F-110 | 038 | accepted-risk | komy accepted RISK-207 as risk-owner on 2026-12-15 (MANIFEST risk row RISK-207, user-turn:2026-12-15/RISK-207: Accept (Recommended); authorization row 249: "restore runbook wording to the next design reopen"). v045 does not cite RISK-207 (SLICE-017 Not-applicable). |
| F-111 | 038 | fixed | komy carried it to SLICE-014 at the v044 authorization (MANIFEST row 249). See O-22. |
| F-112 | 038 | fixed | Put to komy with its consequence at the v044 authorization (row 249: "TASK-040 merges only after the recorded end of the I-001 test so SLICE-012 waits until then"). |
| F-113 | 038 | fixed | Put to komy at the v044 authorization (row 249: "SPIKE-011 runs beside the building work with rework if it fails"). SPIKE-011 has since run (delivery v016 SLICE-011 Delivered). |

Verdict: READY WITH ACCEPTED RISKS
