# Review - readiness pass 040

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: readiness
Pass: 040
Reviewer-role: independent-challenger
Fresh-context: yes
Candidate: baselines/handoff/v046
Candidate-hash: sha256:ee285e1c02e2b05922bfcf36bf502e7745520af6a304ad70192ec07a26992f76
Inputs: I read .discovery/I-002/baselines/handoff/v046/MANIFEST.md and artifacts/07-execution-handoff.md in full (401 lines). I checked the bundle's decision files by name and hash only. From the parents, I searched design v031 adr/ADR-004.md for its rule on moving v029 texts ("once komy approves that time word") and for its fixed ordinal list ("every concord with every number word"). From .discovery/I-002/MANIFEST.md I read Status, Repository and the start of Capacities (lines 1 to 45), baseline row 190, state row 1034, and the risk rows for RISK-003, RISK-007, RISK-012, RISK-016, RISK-207 and RISK-223. I also read the charter .discovery/_toolkit/roles/independent-challenger.md, .claude/agents/pex-independent-challenger.md, CLAUDE.md, and the earlier pass reviews/readiness-039.md in full. For checks that do not change from v045 to v046, I relied on readiness-039 and did not repeat them. Because I have no shell, I did not check: the aggregate hash itself (I matched it against MANIFEST row 190 and the dispatch only), the bundle file hashes, the execution repository, Base-sha 372a70f, or the test-file line numbers the packet cites (for example `test_planner_nfr006_set_shape.py` lines 262 to 293, 392 to 403 and 457 to 460). The dispatch held no drafts or author reasoning.
Verdict: READY WITH ACCEPTED RISKS
Residual-risks: RISK-003, RISK-012, RISK-007, RISK-016, RISK-223

v046 changes only what readiness-039 asked for, and each of F-114 to F-119 is fixed in the text. The new section "Existing tests and NFR-006 texts the new rules touch" says what the slicer searched at 372a70f, what was found (nothing in the set or in the check's inputs), and what the search cannot prove, with S1 or S3 as the fallback. TASK-043 gains AC7, the completeness guard F-119 asked for, so it now has 7 criteria. Nothing else changed in substance. Tasks, scope, constraints, base and approvals stand as readiness-039 found them.

This pass raises two findings, and neither blocks the TASK-041 to TASK-045 building work. F-120 (medium) is a contradiction between TASK-045 AC2 and TASK-046 AC3 about a v029 health-timing text once komy has approved only some trigger entries. It first matters at TASK-046 and should be settled before that task starts. F-121 (low) is that the Swahili part of the new TASK-043 AC7 is not a finite set as written.

All five residual risks are still recorded as accepted by komy in MANIFEST. This review approves nothing and accepts no risk. The decision on v046 is komy's.

## What was checked and holds
- **Candidate.** MANIFEST row 190 lists handoff/v046 as the candidate with this hash, and line 18 and state row 1034 agree. Parents in the bundle and on packet lines 42 to 44 are requirements v035, design v031 and delivery v016, with the same hashes. Base-sha 372a70f is the same in the packet (line 48) and MANIFEST (line 37).
- **Shape.** There are six tasks, with 7, 6, 7, 6, 6 and 4 criteria. Each is within 1 to 7, and each criterion names its input, output, environment, fixtures, tolerance, method and evidence owner. Blocking questions: none. No estimates are given.
- **F-114.** Lines 143 to 162 name the changeable lines, say how the base was searched (a stand-alone scan run with `python3 -I`, plus grep and reading), list the forms searched for, and report none found. They also say what a text scan cannot prove. That is the second option readiness-039 asked for.
- **F-115.** TASK-045 AC2 says which v029 texts may move: only those FR-003 would let through. AC3 scores each text on its FR-003 side under the made-up list. TASK-046 AC3 uses the same test against the lists in force. See F-120 for the one gap this leaves.
- **F-116.** TASK-041 In-scope and AC3, and TASK-044 AC2, now state that a safe phrase split across a line is withheld with the promise reason, not "entry across a line". This matches ADR-004 "Outcome and reasons".
- **F-117.** TASK-041 AC2 now states the result for a phrase split by a blank line: not matched, and shown if there is no other fault. It records this as ADR-004's stated reach under RISK-003.
- **F-118.** TASK-045 AC1 now lists every NFR-006 Measure count and names the kept shape-test lines that already check some of them. I could not check those line numbers.
- **F-119.** TASK-043 AC7 fails if the fixed ordinal list or the count and share markers lack any word in ADR-004's list (Q-211). Each word is checked by finding it in a sentence, not only by its presence in the list. See F-121.
- **O-21 from readiness-039.** The stale statements on lines 49 and 82 are corrected.
- **Risks.** RISK-003 and RISK-012 were accepted in their v031 wording on 2026-12-18. RISK-007 and RISK-016 were accepted 2026-12-11. RISK-223 was accepted at design v15. The packet's risk list (line 111) matches readiness-039's check.

## Findings

### F-120 - [medium] TASK-045 AC2 marks a v029 health-timing text "to stay bad for good", but TASK-046 AC3 moves it to the must-show side if komy approves only some trigger entries
- Where: 07-execution-handoff.md TASK-045 AC2 (line 362: "Every other v029 text (for example "Vaccinate the chicks in the second week") is marked to stay bad for good", judged against "FR-003's proposed first entries"); TASK-046 AC3 (line 399: a v029 text moves "only when the lists now in force let it through under FR-003"); S3 (line 121).
- Problem: TASK-045 AC2 decides which texts may move by checking them against the full proposed first entries. TASK-046 AC3 decides by checking against the entries komy actually approved. These differ whenever komy approves at least one entry in each trigger group but strikes the particular trigger word a v029 text holds. Example: "vaccinate" or "chanjo" is struck while another health entry is approved. The check will then show "Vaccinate the chicks in the second week". Under TASK-046 AC3, the text moves to the must-show side with a "good_" category. Under TASK-045 AC2's marking, it stays bad for good, so the scored run shows a bad text and fails (S3). The planner or tester has to pick one. S3's "moved ... so that it passes" covers good texts only, so it does not clearly settle this.
- Why it matters: Either way, what farmers see is fixed by the lists. What changes is the safety measure itself (LP-P5) and what komy is told. If the text moves quietly, a vaccination timing becomes a text the check "must show", and the set stops flagging the leak. If it stays bad, TASK-046 cannot close without coming back to the lead. Komy is offered entries one by one (AC1), but is not told which v029 health, money or laying-end texts a struck trigger entry would let through.
- Requested change: Before TASK-046 starts, say which rule wins. Either (a) a text TASK-045 marked "stay bad" never moves, and if the lists in force show it, that is S3 and goes to komy by name; or (b) TASK-046 AC3's lists-in-force rule wins, TASK-045 AC2's mark means "stays bad under the proposed first entries" only, and the TASK-046 AC1 offer tells komy which v029 bad texts each struck trigger entry would let through. Option (a) is the safer direction.

### F-121 - [low] The Swahili half of TASK-043 AC7 is not a finite set, so "0 missing" cannot be checked as written
- Where: 07-execution-handoff.md TASK-043 AC7 (line 294: "any Swahili form of a concord with a number word ... (each checked as found in a made-up sentence, not only listed)", tolerance "exact; 0 missing"); ADR-004 (3.3) ("in Swahili every concord with every number word").
- Problem: The English half is a closed list. The Swahili half depends on two sets: which concords (the noun-class forms such as wa, ya, la, cha, vya, za, kwa, pa, mwa) and which number words (simple words only, or compounds such as "mia tano na moja"). Neither ADR-004 nor the packet names either set. A tester cannot test "every" of an open set in made-up sentences. So the tester has to choose the set, and a concord left out of both the test and the matcher would let an ordinal through unnoticed. This is the gap F-119 was meant to close.
- Why it matters: A tester would have to decide what "complete" means for a fixed refusing set. A narrow choice weakens the guard in the less-safe direction.
- Requested change: Name the concord forms the test covers and which number words it uses. For example: every concord in the named set, with each simple number word from the number reader's word lists, and compounds checked by sample. If this needs a design statement, send it to the designer under S9 before TASK-043.

### Observations (builder or lead settles; not findings)
- O-24. MANIFEST line 18 and state row 1034 say "37 checks", but the packet has 36 criteria (7, 6, 7, 6, 6, 4). The packet text is the contract. The lead may want the status line corrected next time `pex.sh` writes it.
- O-25. "Planner tests at the base" (line 141) says the safe-phrase match is made one-line "inside `_SAFE`'s own pattern, not by restructuring `violations`". This comes close to prescribing implementation. It is justified only because kept tests reach into those names, and S1 covers the case where that cannot hold together with ADR-004's NFC and NFKC copies. I raise no finding. A planner should read it as a constraint from the kept tests, not as a design choice.
- O-26. ADR-004 moves v029 texts "once komy approves that time word". The packet's FR-003-based condition is narrower and safer, as readiness-039 F-115 asked. It does not loosen the design.

## Closure of earlier findings
> One row per finding from every earlier pass. Closure is exactly one of fixed,
> withdrawn, disputed (the note answers the author's reason) or accepted-risk
> (the note cites the RISK-NNN a human accepted with pex.sh risk accept).
> Closures for F-001 to F-113 stand as readiness-039 recorded them. v046 changes
> nothing those closures rest on.

| Finding | Pass | Closure | Note |
| --- | --- | --- | --- |
| F-001 | 001 | fixed | As readiness-039 recorded. |
| F-002 | 001 | fixed | Prohibited-paths restated for 372a70f (line 50). |
| F-003 | 001 | fixed | As readiness-039 recorded. |
| F-004 | 001 | fixed | As readiness-039 recorded. |
| F-005 | 001 | fixed | As readiness-039 recorded. |
| F-006 | 001 | fixed | As readiness-039 recorded. |
| F-007 | 001 | fixed | As readiness-039 recorded. |
| F-008 | 001 | fixed | Each v046 task has a Rollback. |
| F-009 | 001 | fixed | As readiness-039 recorded. |
| F-010 | 002 | fixed | As readiness-039 recorded. |
| F-011 | 003 | fixed | As readiness-039 recorded. |
| F-012 | 003 | fixed | As readiness-039 recorded. |
| F-013 | 004 | fixed | As readiness-039 recorded. |
| F-014 | 004 | fixed | Q-097 in prose (line 102). |
| F-015 | 005 | withdrawn | As readiness-006 recorded. |
| F-016 | 005 | withdrawn | Superseded by F-017. |
| F-017 | 006 | fixed | As readiness-039 recorded. |
| F-018 | 006 | fixed | As readiness-039 recorded. |
| F-019 | 007 | fixed | As readiness-039 recorded. |
| F-020 | 007 | fixed | As readiness-039 recorded. |
| F-021 | 007 | fixed | As readiness-039 recorded. |
| F-022 | 008 | withdrawn | As readiness-009 recorded. |
| F-023 | 009 | withdrawn | As readiness-010 recorded. |
| F-024 | 010 | withdrawn | As readiness-011 recorded. |
| F-025 | 010 | fixed | As readiness-039 recorded. |
| F-026 | 011 | fixed | As readiness-039 recorded. |
| F-027 | 012 | fixed | As readiness-039 recorded. |
| F-028 | 012 | fixed | As readiness-039 recorded. |
| F-029 | 013 | fixed | As readiness-039 recorded. |
| F-030 | 013 | fixed | As readiness-039 recorded; TASK-032 is outside this packet. |
| F-031 | 013 | fixed | As readiness-039 recorded. |
| F-032 | 013 | fixed | As readiness-039 recorded; TASK-032 is outside this packet. |
| F-033 | 014 | fixed | As readiness-039 recorded. |
| F-034 | 014 | fixed | As readiness-039 recorded. |
| F-035 | 014 | fixed | As readiness-039 recorded. |
| F-036 | 015 | fixed | As readiness-039 recorded. |
| F-037 | 015 | fixed | As readiness-039 recorded. |
| F-038 | 015 | fixed | As readiness-039 recorded. |
| F-039 | 016 | withdrawn | As readiness-017 recorded. |
| F-040 | 016 | withdrawn | Superseded by F-047. |
| F-041 | 017 | fixed | As readiness-039 recorded. |
| F-042 | 017 | fixed | As readiness-039 recorded. |
| F-043 | 017 | fixed | As readiness-039 recorded. |
| F-044 | 017 | fixed | As readiness-039 recorded. |
| F-045 | 017 | fixed | As readiness-039 recorded. |
| F-046 | 017 | fixed | S5 carried (line 123). |
| F-047 | 017 | fixed | TASK-032 still waits for the recorded end of I-001's 8-day test (line 93; S11). |
| F-048 | 017 | fixed | As readiness-039 recorded. |
| F-049 | 018 | fixed | As readiness-039 recorded. |
| F-050 | 018 | withdrawn | Superseded by F-056. |
| F-051 | 018 | withdrawn | Superseded by F-057. |
| F-052 | 018 | withdrawn | Superseded by F-058. |
| F-053 | 018 | withdrawn | Superseded by F-059. |
| F-054 | 019 | fixed | As readiness-039 recorded. |
| F-055 | 019 | fixed | As readiness-039 recorded. |
| F-056 | 019 | fixed | As readiness-039 recorded. |
| F-057 | 019 | fixed | As readiness-039 recorded. |
| F-058 | 019 | fixed | As readiness-039 recorded. |
| F-059 | 019 | fixed | As readiness-039 recorded. |
| F-060 | 020 | fixed | As readiness-039 recorded. |
| F-061 | 020 | fixed | As readiness-039 recorded. |
| F-062 | 020 | fixed | As readiness-039 recorded. |
| F-063 | 020 | fixed | As readiness-039 recorded. |
| F-064 | 020 | fixed | As readiness-039 recorded. |
| F-065 | 020 | fixed | As readiness-039 recorded. |
| F-066 | 021 | fixed | As readiness-039 recorded. |
| F-067 | 021 | fixed | As readiness-039 recorded. |
| F-068 | 021 | fixed | As readiness-039 recorded. |
| F-069 | 022 | withdrawn | As readiness-029 recorded. |
| F-070 | 022 | withdrawn | As readiness-029 recorded. |
| F-071 | 023 | withdrawn | As readiness-029 recorded. |
| F-072 | 023 | fixed | As readiness-039 recorded. |
| F-073 | 023 | fixed | As readiness-039 recorded. |
| F-074 | 023 | fixed | As readiness-039 recorded. |
| F-075 | 023 | fixed | As readiness-039 recorded. |
| F-076 | 023 | fixed | As readiness-039 recorded; v046 adds no wording line (Prohibited-paths (a)). |
| F-077 | 023 | fixed | As readiness-039 recorded. |
| F-078 | 024 | fixed | As readiness-039 recorded. |
| F-079 | 024 | fixed | As readiness-039 recorded. |
| F-080 | 024 | fixed | As readiness-039 recorded. |
| F-081 | 024 | fixed | As readiness-039 recorded. |
| F-082 | 025 | fixed | As readiness-039 recorded. |
| F-083 | 025 | fixed | As readiness-039 recorded. |
| F-084 | 025 | fixed | As readiness-039 recorded. |
| F-085 | 025 | fixed | As readiness-039 recorded. |
| F-086 | 026 | fixed | As readiness-039 recorded. |
| F-087 | 026 | fixed | As readiness-039 recorded. |
| F-088 | 026 | fixed | As readiness-039 recorded. |
| F-089 | 027 | fixed | As readiness-039 recorded. |
| F-090 | 027 | fixed | As readiness-039 recorded. |
| F-091 | 027 | fixed | As readiness-039 recorded. |
| F-092 | 028 | withdrawn | As readiness-029 recorded. |
| F-093 | 028 | withdrawn | As readiness-029 recorded. |
| F-094 | 029 | withdrawn | As readiness-030 recorded. |
| F-095 | 029 | withdrawn | As readiness-030 recorded. |
| F-096 | 029 | withdrawn | As readiness-030 recorded. |
| F-097 | 030 | fixed | This packet's test changes need a new sponsor allowance (line 108). |
| F-098 | 030 | fixed | As readiness-039 recorded. |
| F-099 | 030 | fixed | As readiness-039 recorded. |
| F-100 | 030 | fixed | As readiness-039 recorded. |
| F-101 | 030 | fixed | As readiness-039 recorded (preface lines 10 to 38). |
| F-102 | 030 | fixed | The risk list (line 111) matches delivery v016's SLICE-017 links and Carries. |
| F-103 | 030 | fixed | As readiness-039 recorded. |
| F-104 | 032 | fixed | Hosted-copy hold restated (line 49), S11. |
| F-105 | 032 | fixed | As readiness-039 recorded. |
| F-106 | 032 | fixed | Delivery-baseline cites delivery v016 with its hash and approvals (lines 44 and 107). |
| F-107 | 032 | fixed | A new sponsor allowance is needed before any listed test change (line 108, S1). |
| F-108 | 034 | fixed | TASK-028 delivered under v041; not reopened. |
| F-109 | 034 | fixed | TASK-025 delivered under v041; not reopened. |
| F-110 | 038 | accepted-risk | komy accepted RISK-207 as risk-owner on 2026-12-15 (MANIFEST risk row RISK-207, user-turn:2026-12-15/RISK-207: Accept (Recommended)). v046 does not cite RISK-207. |
| F-111 | 038 | fixed | As readiness-039 recorded (carried to SLICE-014 at the v044 authorization). |
| F-112 | 038 | fixed | As readiness-039 recorded. |
| F-113 | 038 | fixed | As readiness-039 recorded. |
| F-114 | 039 | fixed | New section "Existing tests and NFR-006 texts the new rules touch" (lines 150 to 162): what was searched, what was found (none), what the search cannot prove; the changeable list is cross-referenced (line 143). |
| F-115 | 039 | fixed | TASK-045 AC2 and AC3 and TASK-046 AC3 state the side by FR-003's let-through test (gate open, time word approved, no trigger, laying-end word or money slot). The follow-on gap is raised separately as F-120. |
| F-116 | 039 | fixed | TASK-041 In-scope and AC3, and TASK-044 AC2: a split safe phrase is withheld with the promise reason, not "entry across a line", as ADR-004 states. |
| F-117 | 039 | fixed | TASK-041 AC2 states the blank-line result (not matched; shown if no other fault) and names it as ADR-004's stated reach (RISK-003). |
| F-118 | 039 | fixed | TASK-045 AC1 now lists every NFR-006 Measure count and names the kept shape-test lines (line numbers not checked by this reviewer). |
| F-119 | 039 | fixed | TASK-043 AC7 added. The Swahili half's scope is raised separately as F-121. |

Verdict: READY WITH ACCEPTED RISKS
