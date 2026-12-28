# Review - requirements pass 013

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: requirements
Pass: 013
Reviewer-role: independent-challenger
Fresh-context: yes
Candidate: baselines/requirements/v016
Candidate-hash: sha256:2bb1c31d6eb7186aab5df12a550e1c67056eb6d18bde986b66c0a3ec58210192
Inputs: .discovery/I-003/baselines/requirements/v016/. I compared its MANIFEST.md with the v015 MANIFEST.md. Every evidence file has the same hash. Only artifacts/00-brief.md, artifacts/01-stakeholders.md and artifacts/02-requirements.md changed, and evidence/SRC-041.md is new. I read SRC-041 in full. In 02-requirements.md I read the header notes (lines 1 to 145), country applicability, feature coverage, the target process, the exceptions table, rule 3 (lines 455 to 476), the readings tables (lines 704 to 796), BR-001, BR-002, BR-010, FR-004 to FR-008, FR-013, NFR-005, RISK-002, RISK-011, RISK-015, RISK-017, VER-007, VER-012, VER-039 and the closing PQ section (lines 2560 to 2603). I compared BR-010, FR-013, NFR-005 and RISK-017 with the same nodes in v015. I also searched the whole candidate for measuring, camera, tape, "by hand", SPIKE, 5%, Q-146, Q-116, Q-082, Q-083, Q-124 and DEC-010. In 00-brief.md I read lines 20 to 70, the measurements, features and OUTCOME-001 passages and the question status table. In 01-stakeholders.md I read the landlord row and the glossary rows on measuring and mismatch. I also used .discovery/_toolkit/roles/independent-challenger.md, .discovery/_toolkit/templates/initiative/REVIEW.md, CLAUDE.md and .discovery/I-003/MANIFEST.md, which was named as guidance. From the MANIFEST I used the Q-146 row, the Q-050, Q-082, Q-116 and Q-124 rows, the approval of requirements v015 and the 2026-12-28 invalidation row. Of the earlier reviews I used reviews/requirements-012.md, which records how F-001 to F-053 were closed and raises F-054. The dispatch context contained a memory index about standing approvals for another initiative (I-002) and a note that an earlier exchange was not shown. I did not use either of them, and neither approves this candidate. I did not read drafts/, git history or any design file. I have no Bash tool, so I could not recompute the aggregate hash (the value above is the one the dispatch gave) or run verify-evidence.sh. This pass checks the Q-146 change and every node that mentions measuring, sizes or the 5% rule. The unchanged hold rules were judged in earlier passes.
Verdict: CHANGES_REQUESTED
Residual-risks: none

## Findings

### F-055 - [medium] With every size typed in by the lister, RISK-017 is marked closed with no residual risk, and the inflated-size risk is not carried anywhere
- Where: artifacts/02-requirements.md, RISK-017 (Statement, Treatment, "Residual: no"), BR-010 Assumptions, FR-013 Consequence-of-omission, NFR-005 Verification-method, VER-007. Also 00-brief.md ("The camera measuring risk is closed (RISK-017)").
- Problem: In v015, FR-013 named the risk of dropping camera measuring itself: "Sizes would be typed in by listers with no label and could be inflated." v016 makes typed-in sizes the method for every home, and that sentence is gone. RISK-017's Treatment admits that "hand-measured sizes may still be wrong or inflated". It says that NFR-005, the renter's match check, the tape-photo alert and strikes deal with this "as before", but the node is still marked "Residual: no". Before, those controls only covered the few areas the camera could not measure. Now they are the only control on every floor area. No other risk holds this. RISK-011 covers mismatches reaching the first renter in general, but not that size is now an unchecked number the lister types in. BR-010 says "Assumptions: none". But NFR-005's target ("0 confirmed listings outside 5%") now depends on two things nobody has stated: listers measure honestly and correctly, and a renter brings a tape measure to the viewing, because nobody can see a 5% gap by eye. Since SPIKE-001 is gone, NFR-005 has no check before launch. After launch it has only "sample re-measurement", with no sample size, frequency or person named beyond "product-owner".
- Why it matters: Q-011 is komy's only guardrail: a home never looks better in the listing than in reality. Size is the part of that promise this change weakens most. Under the profile ("sensitive"), the risk-owner must accept residual risk knowingly. RISK-017's wording has changed, so komy's earlier "Accept all 20" no longer matches its text and komy will be asked about it again. If the node says "closed, residual: no", komy is asked to accept a framing that leaves the real remaining risk out.
- Requested change: Keep the remaining risk visible and owned. Either reopen RISK-017 with the hand-measurement risk stated (sizes typed in by the lister, could be wrong or inflated, only found when a renter measures with a tape) and "Residual: yes", or add a risk node for it. Name the two assumptions above wherever NFR-005 and BR-010 rely on them. Either say how many listings the after-launch sample re-measures, how often and who does it, or mark that as open for komy. Whether to add any control (for example, asking renters to bring a tape) is komy's choice and is not requested here.

### F-056 - [low] "The 5% rule applies to the stated sizes" is a reading of Q-050, not something komy said in Q-146, and it is not among the points sent to komy to confirm
- Where: artifacts/02-requirements.md header note ("The 5% rule ... unchanged"), exceptions row "Camera measuring", BR-010, FR-013, NFR-005 and the closing PQ note (lines 2595 to 2602). Also 00-brief.md ("No money or strike outcome changes"), against evidence/SRC-041.md ("What it does not show").
- Problem: SRC-041 says komy "did not address" whether the 5% rule still applies to hand-typed sizes. Q-050 does say "the 5% rule applies to stated sizes", but only for one case: if the design-stage test showed phones could not reach 5%. That test never ran, because komy removed it. Carrying Q-050 over to this case is reasonable, but it is a reading, and the candidate states it as settled. The closing note asks komy to confirm two points: the item-11 reading and the RISK-017 closure. This point is not one of them.
- Why it matters: The 5% rule decides whether a size difference counts as a mismatch. A mismatch ends the hold in E10, with a refund and strikes. So "no money or strike outcome changes" holds only if komy agrees with the reading.
- Requested change: Call it a reading of Q-050 carried into Q-146, and add it to the non-blocking points the lead puts to komy. This does not block komy's decision, because the rule is stated plainly in BR-010 and NFR-005.

### F-057 - [low] Earlier owner answers about the measuring test are not marked as replaced by Q-146
- Where: 00-brief.md question status table (row Q-081 to Q-085 etc. still lists "phone-measuring test pass line and who runs it" as answered, with no note). artifacts/02-requirements.md has no mention of Q-116. evidence/SRC-041.md cites SRC-040, which is not in this bundle.
- Problem: Q-082 (pass line), Q-083 (who runs the test), Q-124 (how the pass line counts) and Q-116 (decide the hand-measurement fallback "in a new decision record when SPIKE-001 reports, so the pass mark is never quietly relaxed") all assume a measuring test that no longer exists. SRC-041 raises the Q-116 conflict itself and leaves it "for the lead and owner". The requirements do not say whether Q-146 is that decision or whether a decision record is still needed. SRC-041 also cites SRC-040, which no one reading this bundle can open.
- Why it matters: A designer reading the brief could think a test pass line still applies, or that a decision record must come before hand measurement can be used. That could reopen what komy has already decided.
- Requested change: In the brief and in the RISK-017 or VER-039 notes, say that Q-146 replaces Q-082, Q-083 and Q-124 as far as measuring goes. Record how Q-116 is handled (answered by Q-146, or a decision record still due at Gate 3). Either include SRC-040 in the bundle or remove the reference to it. None of this blocks the requirements content.

## Notes (not findings)
- The Q-146 change is applied consistently in the feature coverage table, the target process step 5, the exceptions table, R-08, R-15, BR-010, FR-004, FR-008, FR-013, NFR-005, VER-007, VER-012, VER-039, the brief and the glossary. I found no node that still makes a camera measurement a requirement. The in-app camera for filming tours (FR-005) is correctly left as it was.
- Reading "the other 15 features" as dropping Q-018 item 11 while keeping the added measurement of each area fits komy's second words, "Keep sizes by hand". The candidate lists it for komy to confirm. VER-039 now checks a design property, not a spike. That is consistent, and the architect owns it.
- FR-013 asks for sizes "measured by tape", but the app can only record that a size was typed in. The oracles test only what is typed in and the label, so they stay checkable. Whether a tape was really used belongs under F-055.
- R-15 (who measures when an agent or caretaker lists) stays open in Q-055 as non-blocking, which is right, because no money or strike outcome depends on it.
- PASS on a later pass would mean only that no finding blocks komy's decision. komy must still approve the requirements, and this review does not approve anything.

## Closure of earlier findings
> One row per finding from every earlier pass. Closure is exactly one of fixed,
> withdrawn, disputed (the note answers the author's reason) or accepted-risk
> (the note cites the RISK-NNN a human accepted with pex.sh risk accept).

| Finding | Pass | Closure | Note |
| --- | --- | --- | --- |
| F-001 | 001 | fixed | Closed in pass 002. Not reopened. |
| F-002 | 001 | fixed | Closed in pass 002. Not reopened. |
| F-003 | 001 | fixed | Closed in pass 002. Not reopened. |
| F-004 | 001 | fixed | Closed in pass 002. Not reopened. |
| F-005 | 001 | fixed | Closed in pass 002. Not reopened. |
| F-006 | 001 | fixed | Closed in pass 002. Not reopened. |
| F-007 | 001 | fixed | Closed in pass 002. Not reopened. |
| F-008 | 001 | fixed | Closed in pass 002. Not reopened. |
| F-009 | 001 | fixed | Closed in pass 002. Not reopened. |
| F-010 | 001 | fixed | Closed in pass 002. Not reopened. |
| F-011 | 001 | fixed | Closed in pass 002. Not reopened. |
| F-012 | 001 | fixed | Closed in pass 002. Not reopened. |
| F-013 | 002 | fixed | Closed in pass 003. Not reopened. |
| F-014 | 002 | fixed | Closed in pass 003. Not reopened. |
| F-015 | 002 | fixed | Closed in pass 003. Not reopened. |
| F-016 | 002 | fixed | Closed in pass 003. Not reopened. |
| F-017 | 002 | fixed | Closed in pass 003. Not reopened. |
| F-018 | 002 | fixed | Closed in pass 003. Not reopened. |
| F-019 | 002 | fixed | Closed in pass 003. Not reopened. |
| F-020 | 003 | fixed | Closed in pass 004. Not reopened. |
| F-021 | 003 | fixed | Closed in pass 004. Not reopened. |
| F-022 | 003 | fixed | Closed in pass 004. Not reopened. |
| F-023 | 003 | fixed | Closed in pass 004. Not reopened. |
| F-024 | 003 | fixed | Closed in pass 004. Not reopened. |
| F-025 | 003 | fixed | Closed in pass 004. Not reopened. |
| F-026 | 004 | fixed | Closed in pass 005. Not reopened. |
| F-027 | 004 | fixed | Closed in pass 005. Not reopened. |
| F-028 | 004 | fixed | Closed in pass 005. Not reopened. |
| F-029 | 004 | fixed | Closed in pass 005. Not reopened. |
| F-030 | 004 | fixed | Closed in pass 005. Not reopened. |
| F-031 | 004 | fixed | Closed in pass 005. Not reopened. |
| F-032 | 005 | fixed | Closed in pass 006. Not reopened. |
| F-033 | 005 | fixed | Closed in pass 006. Not reopened. |
| F-034 | 005 | fixed | Closed in pass 006. Not reopened. |
| F-035 | 005 | fixed | Closed in pass 006. Not reopened. |
| F-036 | 005 | fixed | Closed in pass 006. Not reopened. |
| F-037 | 005 | fixed | Closed in pass 006. Not reopened. |
| F-038 | 005 | fixed | Closed in pass 006. Not reopened. |
| F-039 | 005 | fixed | Closed in pass 006. Not reopened. |
| F-040 | 006 | withdrawn | Withdrawn in pass 007 because F-042 carried it. Not reopened. |
| F-041 | 006 | fixed | Closed in pass 007. Not reopened. |
| F-042 | 007 | fixed | Closed in pass 008. Not reopened. |
| F-043 | 007 | fixed | Closed in pass 008. Not reopened. |
| F-044 | 007 | fixed | Closed in pass 008. Not reopened. |
| F-045 | 007 | fixed | Closed in pass 008. Not reopened. |
| F-046 | 007 | fixed | Closed in pass 008. Not reopened. |
| F-047 | 007 | fixed | Closed in pass 008. Not reopened. |
| F-048 | 008 | fixed | Closed in pass 009. Not reopened. |
| F-049 | 008 | fixed | Closed in pass 009. Not reopened. |
| F-050 | 009 | fixed | Closed in pass 010. Not reopened. |
| F-051 | 011 | fixed | Closed in pass 012. Not reopened. |
| F-052 | 011 | fixed | Closed in pass 012. Not reopened. |
| F-053 | 011 | fixed | Closed in pass 012. Not reopened. |
| F-054 | 012 | withdrawn | Rule 3 still uses the same wording, but komy's recorded approval of requirements v015 (MANIFEST.md Approvals, 2026-12-24T18:23:09Z) names "the reading that the 3-hour rule never shortens a hold". The "normal hold end stands when later" clause is now approved by komy, so the sourcing gap no longer matters. |
