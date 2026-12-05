# Review - readiness pass 015

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: readiness
Pass: 015
Reviewer-role: independent-challenger
Fresh-context: yes
Candidate: baselines/handoff/v015
Candidate-hash: sha256:f5785fde0f49282fefcd7dd84debdb3ba6067577e0526c85a094480cf65b4fe1
Inputs: the frozen candidate .discovery/I-001/baselines/handoff/v015/. In artifacts/07-execution-handoff.md I read the Packet, "Repository and base" (the v015 rework note "Rework for requirements v017, design v008 and delivery v004" in full, the v014 rework note, and the older drift records skimmed as unchanged history), Blocking questions, Accepted non-blocking uncertainties, Approvals and residual-risk acceptance, Change control (S1 to S10), Existing tests, Owner's standing rules, Task order, "TASK-006: in progress", and the full bodies and criteria of TASK-006, TASK-009 and TASK-010. I did not reread the bodies of the done tasks (TASK-001 to TASK-005, TASK-007, TASK-008); the v015 note says they are unchanged. The decision and evidence files in the candidate were listed, not opened. Other inputs: the charter .discovery/_toolkit/roles/independent-challenger.md, CLAUDE.md, .discovery/I-001/MANIFEST.md (Status, Repository, Baselines, Approvals, the Q-085 to Q-087 rows, the RISK-101 to RISK-111 rows, and the state log rows for design v008, delivery v004 and handoff v015), and reviews/readiness-014.md, whose closure table carries passes 001 to 013. To check that F-024 is settled and that TASK-009 carries its parents, I made read-only reads of the approved parents: requirements v017 CON-001, NFR-002, VER-005 and VER-007; design v008 ADR-014 and "Delegated to implementation"; delivery v004 SLICE-001 ("Existing pages", "Small-screen-top-bar-and-menu" and the dependency row). The aggregate hash in MANIFEST.md equals the one reviewed. I had no shell: I did not recompute the hash, run git or `pex.sh check-drift`. The dispatch held no drafts, author reasoning or discussion summary.
Verdict: READY WITH ACCEPTED RISKS
Residual-risks: RISK-001, RISK-002, RISK-003, RISK-006, RISK-007, RISK-008, RISK-015, RISK-109, RISK-110, RISK-111, RISK-201

## Findings

### F-025 - [medium] The recorded receipt for accepting RISK-110 and RISK-111 does not show the acceptance words
- Where: baselines/handoff/v015/artifacts/07-execution-handoff.md, "Approvals and residual-risk acceptance" (the paragraph after `Residual-risks:`, which cites receipt user-turn:2026-12-04/"I approve design v008 sha256:e8fba842"); MANIFEST.md Approvals row design/v008 and Risks rows RISK-110 and RISK-111.
- Problem: RISK-110 and RISK-111 are the two new residual risks this packet depends on. RISK-111 is the one with exact figures (51, 30, 0, 0 pixels) behind TASK-009 AC4 and S10. In MANIFEST.md the Wording column for these acceptances reads "I approve design v008 sha256:e8fba842. Accept RISK-101, ... RISK-110, RISK-111". The Receipt column, which points to komy's own turn, reads only "I approve design v008 sha256:e8fba842". The packet cites that shorter receipt. Earlier approvals that accepted risks carry the "Accept RISK-..." words in the receipt too: requirements v011, design v003, design v005 and delivery v002. From the frozen record I cannot tell whether komy's turn said "Accept RISK-110, RISK-111", or whether the lead added those words to the Wording column.
- Why it matters: the charter allows "accepted-risk" only when a human accepted the risk. The packet's verdict basis and S10's line ("RISK-111's acceptance covers only the figures komy accepted") both depend on that acceptance being in komy's own words. The planner is not blocked: TASK-009's criteria and stops are complete either way. The question is whether the human decision at handoff approval starts from a correct risk record.
- Requested change: before or at the handoff approval, the lead checks komy's design v008 approval turn. If it included accepting RISK-110 and RISK-111, the receipt should quote those words. If it did not, the lead asks komy to accept RISK-110 and RISK-111 explicitly, in plain words with the 51/30/0/0 figures, and records that with a receipt that shows the acceptance. The handoff approval turn may carry it. Do not treat the risks as accepted until that is done.

### F-026 - [low] TASK-010's done state is unclear when TASK-009 stops under S10
- Where: baselines/handoff/v015/artifacts/07-execution-handoff.md, "Task order" ("TASK-010 merges after TASK-009, or its AC4 is run again once both are on main"; "If TASK-009 stops under S10 ... TASK-010 can still be built and merged"); TASK-010 AC4 and Rollout.
- Problem: TASK-010 AC4 can pass only on a commit that carries TASK-009's work. If TASK-009 stops under S10, Task order still lets TASK-010 merge. The packet does not say three things. Is TASK-010 then merged with AC4 open? Who reruns AC4, and when? Does an open AC4 block anything other than TASK-006 AC2?
- Why it matters: the building team's tester normally verifies every criterion before merge. Without this rule, the tester either holds TASK-010 for an owner decision that may take a while, or merges with a criterion unmet and no recorded owner. It is a process gap, not a business or architecture decision, so it is low.
- Requested change: state whether TASK-010 may merge with AC4 recorded as "pending TASK-009", say that AC4 is then run (by the tester) on the first main commit that carries both, before TASK-006 AC2's rerun, and say that TASK-010 is not counted as done until then.

## Residual risks named (explanation of the Residual-risks line)
- Acceptance owner: komy, risk-owner; see F-025 for RISK-110 and RISK-111.

## Observations (not findings)
- F-024 is settled by route (a). Requirements v017 CON-001 now has the fourth exception, bounded by (a) to (f). Design v008's "Delegated to implementation" and ADR-014 name the shared base layout and styles. Delivery v004 SLICE-001 "Existing pages" names the shared top bar and menu. TASK-009 has no "waits for that" condition left. The Prohibited-paths exception, S4 as widened for TASK-009, S10 and "Existing tests" match ADR-014.
- TASK-009 carries all four acceptance outcomes of delivery v004 "Small-screen-top-bar-and-menu": (1) as AC3, (2) as AC2 (a), (3) as AC6, and (4) as AC4 with the exact overhang rule. CON-001 (c) and VER-005's 1280-pixel comparison are AC5 (a). CON-001 (d) is AC1 (c) and AC5 (b). CON-001 (e) is AC5 (c), AC5 (d) and AC7. TASK-009 has 7 criteria and TASK-010 has 4. Each criterion names its environment, fixtures, tolerance, method and evidence owner.
- Readiness-014's observation about other roles' home pages is answered: AC2 (d) compares them with caa931d, as CON-001 (f) does, and holds only komy's pages to an exact fit.
- TASK-009 AC2 (d) asks for a comparison of komy's content back office list with "the same page at caa931d", but that page does not exist at caa931d. The stricter condition in the same clause, scroll width equal to the viewport width on komy's pages, decides it, so the planner does not need to guess. AC2 also holds komy's pages to an exact fit at every width from 320 to 1280, which is stricter than NFR-002's three widths. A body overflow at an in-between width would be an S4 stop, not a planner choice. T-008 Run 3 found no body overflow on those pages at 320 or 768.
- TASK-009 AC4's 51-pixel figure for komy came from a style injected in a browser on a demo copy (ADR-014, SRC-056), and the packet now allows no tolerance. An S10 (d) stop on a small fraction of a pixel is therefore plausible. If one happens, it goes to the product-owner as designed and is not left to the planner.
- Base: Repository, Target-branch (main) and Base-sha 0fcc222 are unchanged from v013 and v014. There is no estimate. File scope is limited to an allowed boundary, which the charter allows. Blocking questions: none. Q-085, Q-086, Q-088 and Q-089 are answered and carried into the parents.

## Closure of earlier findings
> One row per finding from every earlier pass. Closure is exactly one of fixed,
> withdrawn, disputed (the note answers the author's reason) or accepted-risk
> (the note cites the RISK-NNN a human accepted with pex.sh risk accept).

| Finding | Pass | Closure | Note |
| --- | --- | --- | --- |
| F-001 | 001 | fixed | Closed in pass 002. TASK-001 is done; S1 was not reached. |
| F-002 | 001 | fixed | Closed in pass 002. |
| F-003 | 001 | fixed | Closed in pass 002. |
| F-004 | 001 | fixed | Closed in pass 002. |
| F-005 | 001 | fixed | Closed in pass 002. |
| F-006 | 001 | fixed | Closed in pass 002. |
| F-007 | 001 | fixed | Closed in pass 002. |
| F-008 | 001 | fixed | Closed in pass 002. |
| F-009 | 001 | fixed | Closed in pass 002. |
| F-010 | 002 | withdrawn | Withdrawn in pass 003, re-raised as F-012. |
| F-011 | 003 | fixed | Closed in pass 004. |
| F-012 | 003 | withdrawn | Withdrawn in pass 004, re-raised as F-013. |
| F-013 | 004 | withdrawn | Withdrawn in pass 005, re-raised as F-015. |
| F-014 | 004 | withdrawn | Withdrawn in pass 005, re-raised as F-016. |
| F-015 | 005 | fixed | Closed in pass 006. |
| F-016 | 005 | withdrawn | Withdrawn in pass 006, re-raised as F-018. |
| F-017 | 005 | fixed | Closed in pass 006. TASK-007 is done. |
| F-018 | 006 | withdrawn | Withdrawn in pass 007. |
| F-019 | 008 | fixed | Closed in pass 009. TASK-008 is merged at Base-sha. |
| F-020 | 009 | fixed | Closed in pass 010. |
| F-021 | 009 | fixed | Closed in pass 010. |
| F-022 | 010 | fixed | Closed in pass 011 by the owner's T-007 decisions. |
| F-023 | 011 | fixed | Closed in pass 012. RISK-201 is defined, linked from SLICE-001, and accepted in MANIFEST.md. |
| F-024 | 014 | fixed | Route (a): Gate 2 was reopened. Requirements v017 CON-001 has the fourth exception, (a) to (f). Design v008 has ADR-014 and a reworded delegation line. Delivery v004 SLICE-001 "Existing pages" names the shared top bar and menu. TASK-009 is unconditional, and the Q-086 cards are now TASK-010. |
