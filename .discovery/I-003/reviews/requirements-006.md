# Review - requirements pass 006

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: requirements
Pass: 006
Reviewer-role: independent-challenger
Fresh-context: yes
Candidate: baselines/requirements/v008
Candidate-hash: sha256:cecdf368f2512a59c90fccc81b0f3a488960f946b382772482a122eaa8046a78
Inputs: .discovery/I-003/baselines/requirements/v008/ (MANIFEST.md; artifacts/02-requirements.md read in full; artifacts/00-brief.md lines 40 to 179 read and the rest searched; artifacts/01-stakeholders.md glossary rows Lister, Strike, Removed to Hold end state read; artifacts/evidence/SRC-024.md read in full; other evidence files listed only), .discovery/_toolkit/roles/independent-challenger.md, .discovery/_toolkit/templates/initiative/REVIEW.md, CLAUDE.md, .discovery/pex.config, .discovery/I-003/reviews/requirements-005.md (the source of the F-001 to F-031 closure state and of F-032 to F-039; requirements-001.md to requirements-004.md were not re-read). The dispatch context also carried copies of the owner's messages to the coordinator ("Approve all", "No, give a strike", "Approve all, continue") and a memory index about standing approvals for another initiative (I-002). I did not use any of them, and none of them approves this candidate. The drafts/ folder, git history and the initiative-level MANIFEST.md were not read. I had no Bash tool, so I could not recompute the aggregate hash (the value above is the one in the dispatch) and could not run verify-evidence.sh, which SRC-024 also asks the lead to run.
Verdict: PASS
Residual-risks: none

## Findings

### F-040 - [low] The brief still says that after a match the landlord is paid only when both have signed
- Where: artifacts/00-brief.md, Money bullet ("After a match it is paid to the landlord only when both landlord and renter have signed the contract in the app (Q-044, Q-051)"); compare 02-requirements.md rows E17 (b) and E19, rule 14, BR-008 oracle (7), FR-021 oracle (6), and the brief's own later sentence "a renter who does not sign counts as change of mind (Q-054)"
- Problem: F-032 asked for the brief to agree with the table on payment after a match. The requirements now agree with each other: after a match the landlord is paid through E1, through E17 (b) when only the landlord signed, or through E19 when a report the renter made is found false. The brief's opening Money sentence still says "only when both ... have signed". Later in the same bullet the brief describes the E17 (b) outcome correctly, so the bullet contradicts itself.
- Why it matters: komy approves from the brief. This sentence misstates who gets the money in the case F-032 was about, a deal that falls apart at signing. The table governs and the brief points to it, so this does not block the decision.
- Requested change: Make the opening Money sentence name all three after-match payouts (E1, E17 (b), E19), or remove the word "only".

### F-041 - [low] The candidate says no money or strike outcome is left open, but PQ-80 (3) and (5) can decide one
- Where: artifacts/02-requirements.md "Proposed questions" ("No money or strike outcome is left undecided, so no blocking question is proposed"); PQ-80 "Why it matters"; row E1 "Open and design-input notes"; RISK-020 Statement and CON-007 Rationale ("Six review passes (requirements-001 to requirements-005)")
- Problem: PQ-80 itself says that corners (3) and (5) decide "whether a strike is given or which row's money outcome applies". Corner (5) asks what happens to a signed deal if an open report is then found true. The answer is either E1 (fee to the landlord) or E8 (refund and a landlord strike), so it is a money and strike outcome, not only timing. Corner (3) decides between an E9 (b) strike and an E20 refund with no strike. The claim in the summary that nothing is left open does not hold. Separately, RISK-020 and CON-007 count "six" review passes but name only five (001 to 005).
- Why it matters: The route these corners take is sound. CON-007 and VER-056 (7) send any path the outcomes do not settle back to komy before design approval, and komy chose this route in Q-078. But komy would approve this gate after being told that no outcome is open, so the approval rests on a statement that is partly wrong.
- Requested change: In the "Proposed questions" summary, and in the brief's matching sentence if there is one, say plainly that corners (3) and (5) may need a money or strike decision from komy at design approval. Correct the pass count in RISK-020 and CON-007.

## Notes (not findings)
- Q-078 and Q-079 rest on one bundled "Approve all, continue" of wording the lead recommended (SRC-024 Analysis and Conflicts). The candidate does not present R-30 and R-31 as decided. It sends them for confirmation at requirements approval (PQ-81). That puts them in front of komy at the decision, which is the right place.
- Under R-30, a landlord who had not signed when the renter refused after a match can still sign within the 5 days and then receive the fee (E17 (b)). PQ-81 states this consequence in part ("a renter who refuses before the landlord signs, where the landlord then never signs, is refunded"). komy should read it with the opposite case in mind: the landlord signs after the renter has refused.
- The split between binding outcomes and design inputs is a legitimate owner decision (Q-078). It does not pre-empt Gate 3. Instead it gives Gate 3 a duty (CON-007) and a check (VER-056). NFR-001 and BR-008 oracle (2) now measure against a state flow that does not yet exist. That is acceptable because VER-056 sets what the flow must contain and when it is reviewed and tested.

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
| F-019 | 002 | fixed | Closed in pass 003. The check of SRC-016 Source B against commit 6b6403c still needs a shell and was not done in this pass. |
| F-020 | 003 | fixed | Closed in pass 004. Not reopened. |
| F-021 | 003 | fixed | Closed in pass 004. Not reopened. |
| F-022 | 003 | fixed | Closed in pass 004. Not reopened. |
| F-023 | 003 | fixed | Closed in pass 004. Not reopened. |
| F-024 | 003 | fixed | Closed in pass 004. Not reopened. |
| F-025 | 003 | fixed | Closed in pass 004. Not reopened. |
| F-026 | 004 | fixed | Closed in pass 005. How extensions combine is now a design input (rule 3, PQ-80 (6)). |
| F-027 | 004 | fixed | Closed in pass 005. How "first" is timed is now a design input (R-27 (a), (c), PQ-80 (7)). The outcome stays binding (rule 6). |
| F-028 | 004 | fixed | Closed in pass 005. Not reopened. |
| F-029 | 004 | fixed | Closed in pass 005. Not reopened. |
| F-030 | 004 | fixed | Closed in pass 005. Not reopened. |
| F-031 | 004 | fixed | Closed in pass 005. Not reopened. |
| F-032 | 005 | fixed | Q-079 limits E2 and E3 to before a match (rows E2 and E3, rule 14, R-30). BR-008 oracle (7), FR-021 oracle (6), VER-020 (5) and (7), and the brief's "In short" sentence now agree with the table. R-30 goes to komy in PQ-81. The brief's opening Money sentence still disagrees; that remainder is raised as F-040. |
| F-033 | 005 | fixed | komy decided in Q-078 that the timing of a viewing at or near the hold end is settled in the design's state flow, bound by the outcomes. Rule 9, rows E5, E7, E13 and E14 (a) and FR-029 Assumptions mark it as a design input. It is tracked as PQ-80 (1) and (2), with CON-007, RISK-020 and VER-056 (3) requiring an answer before design approval. |
| F-034 | 005 | fixed | Q-079: E19 applies only to reports the renter made. Rule 13 and R-31 set the outcome for a support-team report found false (no cost to the renter, no strike, the hold carries on). VER-054 (5), FR-031 oracle (2), RISK-019 and the Strike glossary are updated. R-31 goes to komy in PQ-81. The hold end after such a report is PQ-80 (9). |
| F-035 | 005 | fixed | Moved to design by Q-078 as PQ-80 (3). It is named in rule 10 and rows E9 (b) and E20, and RISK-019's treatment no longer assumes the 48 hours fit. The strike-or-no-strike consequence is raised in F-041. |
| F-036 | 005 | fixed | FR-029 oracle (5) now gives "ask again" only before the mark, says that asking after it leads to E12 (d) with a change-of-mind notice first (CON-003), and leaves the screens to design (PQ-80 (4)). Oracle (4) and VER-044 (4) agree. |
| F-037 | 005 | fixed | Moved to design by Q-078. R-27 (d) and the E1 rank are both marked as design inputs, and the conflict is named in the E1 row and PQ-80 (5). That this corner can decide a money outcome is raised in F-041. |
| F-038 | 005 | fixed | Q-079 names caretakers. Rule 10, rows E8, E9 (b) and E18, FR-031 and its oracle (2), VER-054 (2) and the brief now name the caretaker, citing Q-079. |
| F-039 | 005 | fixed | The brief's strike sentences now attach each strike to the right case: E9 (b) with the agent or caretaker, E9 (c) with the landlord only, and E9 (d) with no strike. The Strike glossary row covers E9 (b), E9 (c), E9 (d), E18 and the support-team false report, and cites SRC-023 and SRC-024. |
