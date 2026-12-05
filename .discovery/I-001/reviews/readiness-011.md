# Review - readiness pass 011

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: readiness
Pass: 011
Reviewer-role: independent-challenger
Fresh-context: yes
Candidate: baselines/handoff/v011
Candidate-hash: sha256:e93b6306962b11c9dc73514b993764e39f9ee0e76bf049c4fd5cc7d448e112c5
Inputs: the frozen candidate .discovery/I-001/baselines/handoff/v011/. I read MANIFEST.md in full. I read artifacts/07-execution-handoff.md in full for the Packet, Repository and base, Blocking questions, Accepted uncertainties, Approvals and residual risk, Change control, S1 to S9, Existing tests, Task order, the "Executed work" records, TASK-006, TASK-007 and TASK-008. I did not reread the bodies of done tasks TASK-001 to TASK-005: they are kept unchanged as built contracts. DEC-001, DEC-008, DEC-010, DEC-011 and SRC-047 were listed but not needed for any judgment. I also read the charter .discovery/_toolkit/roles/independent-challenger.md, CLAUDE.md, and SYSTEM.md (searched for the residual-risk and risk-accept steps only). From earlier passes I read reviews/readiness-010.md in full; its closure table carries passes 001 to 009. To check how residual risks were accepted (the charter points to MANIFEST.md for this), I made read-only searches of the initiative's .discovery/I-001/MANIFEST.md: the Risks table (lines 208 to 234) and the transition log (lines 334 to 343). I made read-only reads of the execution repository /home/user/nakuru-poultry-platform: `.git/HEAD` is `ref: refs/heads/main`, and `.git/refs/heads/main` is 0fcc222af75387d04d05afa60416f5526815fe63, which equals Base-sha. In templates/web/landing.html I searched the top-bar rules: line 30 is the `.lp-top .btn` rule with `min-height:40px`, and line 35 is the 420-pixel rule, which matches the packet's text exactly. In tests/test_content_learn_links.py I searched the `PHONE_BAR_RULE` pin (lines 65 to 67 and 163 to 171), which also matches the packet. I had no shell and no browser. I did not recompute the aggregate hash, run `git status`, `git ls-remote` or `pex.sh check-drift`, or repeat any width measurement. The dispatch held no drafts, author reasoning or discussion summary.
Verdict: READY WITH ACCEPTED RISKS
Residual-risks: the two-line "Sign in" button at 421 to 427 and 860 to 870 CSS pixels on the signed-out front page at Base-sha 0fcc222. It is a cosmetic change against CON-001 caused by the slice: the pre-slice platform caa931d wrapped at 320 to 354 instead. The packet records komy (risk-owner and product-owner) as owner, with the answer "Accept it for now (Recommended)" on 2026-12-04. It is not in MANIFEST.md's Risks table (see F-023). The other slice-linked residual risks (RISK-001, 002, 003, 006, 007, 008, 015, 109) are already accepted by komy in MANIFEST.md "Risks" and are unchanged.

## Findings

### F-023 - [low] The new cosmetic residual is accepted in the packet text and the log line only, not through the toolkit's risk acceptance
- Where: artifacts/07-execution-handoff.md, "Approvals and residual-risk acceptance" ("Accepted cosmetic residual ..."), and TASK-008 execution note (b) for TASK-006. Also .discovery/I-001/MANIFEST.md, Risks table (no matching row) and transition log line 343.
- Problem: the packet says komy accepted a slice-caused deviation from CON-001: "Sign in" shows on two lines at 421 to 427 and 860 to 870 pixels. It quotes the question asked and the answer. MANIFEST.md records the acceptance only as narrative in the readiness-rework transition line. The Risks table has no row with a receipt, which is where the charter looks for a human's risk acceptance ("accepted-risk (only when a human accepted that risk in `MANIFEST.md`)"). The deviation also has no RISK id. The packet itself says "no other new residual risk is accepted in this packet", so this is the one exception, and it is not traceable the way RISK-001 to RISK-109 are.
- Why it matters: this does not block planning. TASK-006 changes nothing on the front page, the deviation is measured and bounded, and the packet asks a later front-page packet to fix it against caa931d. But CON-001 is an approved Gate 2 constraint. Without a receipt in the risk record, a later reader cannot tell that the product-owner approved a known deviation and that nobody absorbed it silently. The "Pointer for a later packet" may also be lost, because the Risks table is where later slices look.
- Requested change (at the lead's discretion, no packet change needed): record the acceptance through the toolkit's risk-acceptance step, with komy's words as the receipt and an id the later front-page packet can cite. Or have komy accept it explicitly when approving this handoff, naming this verdict's Residual-risks line. The challenger does not accept it.

## Readiness checks (summary)
- **What changed from v010:** this is a packet-only drift refresh after TASK-008 merged. Base-sha moved from ddabe5b to 0fcc222, whose parents are ddabe5b and the TASK-008 branch 9f7a07a. The drift is two paths, both in TASK-008's allowed boundary: templates/web/landing.html (one top-bar rule replaced) and tests/test_content_learn_links.py (that rule's pin). Both match what I read in the repository. Requirements v011, design v003 and delivery v001 are unchanged. No outcome, criterion, ADR or interface changed. TASK-006 is unchanged except for its Rollout text and execution notes. The one-time allowances are recorded as used up, consistently in Prohibited-paths, S3, S4, "Existing tests" and the TASK-008 record: S4's front-page widening and the learn-links test exception.
- **Plannable without invention (TASK-006):** Goal, actor, outcome, four criteria, constraints, permissions (none), migration (none) and scope are all stated. Each criterion names its input, observable output, environment, fixtures, tolerance, method and evidence owner. AC1 has a precise fixture (an article whose approval figure is 100,000 bytes, which TASK-007 makes equal to the served page) and a clear failure condition. AC2 is a manual run by komy with step-by-step pass conditions. AC4 has an explicit outcome for when production does not run yet. The delegated choices (test copy, measurement tool) are bounded. The execution notes (a) to (j) for TASK-005 and (a) to (g) for TASK-008 are notes, not criteria, and they settle the likely planner questions: the tablet width, the two-line band, the 6-pixel edge, the intermittent-test allowance and committed listings. TASK-006 changes no file under the front page, so S4 and S3 bound it cleanly.
- **Criterion counts:** TASK-001 to TASK-008 have 3, 3, 7, 7, 7, 4, 4 and 7 criteria, all within 1 to 7. TASK-006 traces to SLICE-001, BR-001, NFR-001, NFR-002, CON-004, RISK-109, ADR-013 and VER-002, 006, 007 and 110.
- **Blocking questions:** none. The accepted uncertainties are unchanged in substance. Q-080 (a) still means komy's tablet run (AC2), and with it the close of SLICE-001, probably waits for SLICE-002, because a tablet-reachable copy is likely internet-reachable. The packet states this plainly for the owner (note (i)) and lets AC1 and AC3 run earlier. That is a scheduling consequence of an owner decision, not a gap that forces the planner to guess.
- **Two-line "Sign in" and TASK-006 AC2:** at komy's upright 800-pixel case the button is on one line (TASK-008 note (a)), so AC2's "Sign in button is visible" condition is unaffected. If the tablet reports a width in either band, note (b) says the result is recorded as seen and no fix is made, which is consistent with S4.
- **Residual risks:** named with an acceptance owner (komy, through the lead). The one new item is listed under Residual-risks above. It is low and cosmetic, and it is recorded outside the Risks table (F-023).
- **Base:** Repository, Target-branch (main) and the immutable Base-sha are present. The clone's HEAD is on main and the local main ref equals Base-sha, as read in this pass. I did not check the remote or working-tree cleanliness. The lead's `pex.sh check-drift` is the control for that.
- **No prescription:** apart from the allowed-boundary statements and the built facts recorded as history, nothing prescribes source files. There are no estimates.

## Closure of earlier findings
> One row per finding from every earlier pass. Closure is exactly one of fixed,
> withdrawn, disputed (the note answers the author's reason) or accepted-risk
> (the note cites the RISK-NNN a human accepted with pex.sh risk accept).

| Finding | Pass | Closure | Note |
| --- | --- | --- | --- |
| F-001 | 001 | fixed | Closed in pass 002. TASK-001 is done. S1 was not reached. |
| F-002 | 001 | fixed | Closed in pass 002. |
| F-003 | 001 | fixed | Closed in pass 002. |
| F-004 | 001 | fixed | Closed in pass 002. |
| F-005 | 001 | fixed | Closed in pass 002. |
| F-006 | 001 | fixed | Closed in pass 002. The Q-080 (a) effect on closing SLICE-001 stays written for the owner (note (i)). |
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
| F-019 | 008 | fixed | Closed in pass 009. TASK-008 is merged at Base-sha. The packet records the lead's 543-width sweep showing a fit from 320 pixels up. |
| F-020 | 009 | fixed | Closed in pass 010. Carried into the built TASK-008 (AC7 met per the record). |
| F-021 | 009 | fixed | Closed in pass 010. |
| F-022 | 010 | fixed | The owner gave a spec-level answer in T-007 (Q3, "No firm limit"), with the before-and-after size record shown before merge. Before merge, the owner also gave "Keep as built" on the 15.2 to 12.8 pixel text with the 40-pixel height kept. I confirmed in landing.html that the `min-height:40px` rule is unchanged. This is the second of the two routes pass 010 offered. |
