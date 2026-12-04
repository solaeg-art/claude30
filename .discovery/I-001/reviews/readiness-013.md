# Review - readiness pass 013

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: readiness
Pass: 013
Reviewer-role: independent-challenger
Fresh-context: yes
Candidate: baselines/handoff/v013
Candidate-hash: sha256:150dc20337abd8a671e192c77e44625c748126937c4dccab9d3813dac8cfb60a
Inputs: the frozen candidate .discovery/I-001/baselines/handoff/v013/. I read MANIFEST.md in full. In artifacts/07-execution-handoff.md I read the Packet, "Repository and base" (the v013 rework note and every drift record), Blocking questions, Accepted uncertainties, Approvals and residual-risk acceptance, Change control (S1 to S9), Existing tests, Owner's standing rules, Task order, the "TASK-005: done", "TASK-008: done" and "TASK-006: in progress" records, and the TASK-006 body with its four criteria. I did not reread the bodies of the done tasks (TASK-001 to TASK-005, TASK-007, TASK-008). The v013 note says they are unchanged. The decision and evidence files in the candidate were listed but not opened. Other inputs: the charter .discovery/_toolkit/roles/independent-challenger.md, CLAUDE.md, the review template, and reviews/readiness-012.md, whose closure table carries passes 001 to 011. To check that the reworked AC2 follows its approved parents, I made read-only reads of the approved baselines named in the packet: requirements v013 (NFR-002 and VER-007 nodes, the rework table rows), design v005 (the "Publishing check in a normal web browser" rollout paragraph and the related grep matches) and delivery v003 (grep for VER-007, "tablet" and RISK-201). To check risk acceptance, as the charter requires, I read the RISK rows and the handoff/v013 row of .discovery/I-001/MANIFEST.md. The MANIFEST row gives the same aggregate hash as this pass reviewed. In the execution repository, `.git/HEAD` is `ref: refs/heads/main` and `.git/refs/heads/main` is 0fcc222af75387d04d05afa60416f5526815fe63, equal to Base-sha. I had no shell. I did not recompute the hash, run git or `pex.sh check-drift`, or check whether the working tree or the remote is clean. A grep result in requirements v013 evidence quoted text about drafts/; I did not open any drafts. The dispatch held no drafts, author reasoning or discussion summary.
Verdict: READY WITH ACCEPTED RISKS
Residual-risks: RISK-001, RISK-002, RISK-003, RISK-006, RISK-007, RISK-008, RISK-015, RISK-109, RISK-201

## Findings

None new.

## Residual risks named (explanation of the Residual-risks line)
- These are the same nine slice-linked residual risks as in pass 012. MANIFEST.md "Risks" shows each one as accepted by komy (risk-owner), with a receipt. RISK-109 is now receipted under the design v005 approval. RISK-201 is still defined in delivery v003.
- The packet names no new residual risk. Any residual found during execution goes to komy as risk-owner, through the lead.
- The challenger accepts none of these risks. It only names them.

## Readiness checks (summary)
- **What changed from v012:** requirements v013, design v005 and delivery v003 replace the tablet publishing promise with a promise that publishing works in a normal web browser. That promise is checked by the tester's automated run at 320, 768 and 1280 pixels, with no hand check by komy (Q-083, Q-084, SRC-049, DEC-012 Option A). In the packet, only TASK-006 AC2, its framing fields and the notes that refer to it change. AC1, AC3 and AC4 are unchanged word for word, so their recorded T-008 evidence stands. Base-sha 0fcc222 is unchanged. Nothing else in scope, the prohibited paths, S1 to S9 or the other tasks changes.
- **Trace to parents:** AC2's widths, method, "standard web browser", "no app, plug-in, installation or particular device", "no hand run" and evidence owner (tester) match NFR-002's Measure and VER-007's Method and Evidence-owner in requirements v013. They also match the design v005 rollout paragraph, which describes sign-in through the existing SMS stand-in plus the made-up komy's test authenticator. VER-007's picture, video, tip and count steps are explicitly out of scope and named against their later slices. The browser tool and where the run lives are delegated as design v005 delegates them, with the S5 limit (nothing added to the runtime image, no repository dependency). Delivery v003 records the same VER-007 wording for SLICE-001.
- **Plannable without invention (TASK-006 AC2):** the criterion names the exact steps, the three widths, the fixture (one made-up article with an outside link under example.org), the pass rule (every control used is visible and lies within the viewport width; downward scrolling is allowed, sideways scrolling is not), the per-width evidence (a screenshot per step, or the first failing step with its details), the environment, the method and the owner. It also sets the failure route. A failing step is reported, not fixed. A fix inside the slice's own back-office pages becomes a new trace-linked task in a packet revision. A fix to an existing page, the menu or shared styles is an S4 stop, and also S3 where a protected test pins it. Q-080 (a) is restated correctly: a copy with no internet address does not wait for SLICE-002, and an internet-reachable copy still does.
- **Observation for the owner (not a finding):** the 768-pixel signed-in step is in the menu band that T-006 review F-3 flagged (top tabs show from 760 pixels, and the reviewer estimated the row was already wider than that band at Base-sha). The 320-pixel bottom-bar placement of komy's six entries has not been checked in a browser either. So AC2 could fail on the "Learn" tab step at one of these widths. The packet already handles this: the "TASK-006: in progress" note points to it, a failure is recorded and goes to the lead, and any fix is an owner decision under S4/S3. A failure would hold back SLICE-001's close until komy decides. That is a scheduling consequence, not a gap a planner would have to fill.
- **Criterion counts:** TASK-001 to TASK-008 have 3, 3, 7, 7, 7, 4, 4 and 7 criteria, all within 1 to 7.
- **Blocking questions:** none. The accepted uncertainties are non-blocking. Q-077 and Q-080 are reworded for the automated run without changing komy's answers.
- **Approvals:** requirements v013, design v005 and delivery v003 are each listed with hash, role and time.
- **Base:** Repository, Target-branch (main) and the immutable Base-sha are present. The clone's HEAD is on main at Base-sha as read in this pass. The lead's `pex.sh check-drift` is the control for drift and a clean tree (S8).
- **No prescription:** nothing prescribes source files beyond the allowed-boundary statements and recorded history. There are no estimates.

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
| F-006 | 001 | fixed | Closed in pass 002. Since v013, the Q-080 (a) wait no longer applies to AC2 on a copy with no internet address. |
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
