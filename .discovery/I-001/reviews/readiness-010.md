# Review - readiness pass 010

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: readiness
Pass: 010
Reviewer-role: independent-challenger
Fresh-context: yes
Candidate: baselines/handoff/v010
Candidate-hash: sha256:c40e9afd43eb21841f2abe0273a15b7903b70dda328191dddb390c124308fd03
Inputs: the frozen candidate .discovery/I-001/baselines/handoff/v010/ (MANIFEST.md read in full; artifacts/07-execution-handoff.md read in full except the bodies of the done tasks TASK-001 to TASK-005, which are kept unchanged as built contracts; DEC-001, DEC-008, DEC-010, DEC-011 and SRC-047 listed, not needed for any judgment); the charter .discovery/_toolkit/roles/independent-challenger.md; the review template; CLAUDE.md; reviews/readiness-009.md in full, whose closure table carries passes 001 to 008. I also made read-only reads of the execution repository /home/user/nakuru-poultry-platform: `.git/HEAD` (`ref: refs/heads/main`), `.git/refs/heads/main` (ddabe5b0389b0a77844d4b4b212eaee31743705d = Base-sha), and searches of templates/web/landing.html (top bar markup and style rules, lines 25 to 35 and 134 to 137, footer brand line 244) and templates/web/_styles.html (the `.brand` rules, lines 18 to 20, and the 520-pixel rule, line 111). I had no shell and no browser. I did not recompute the aggregate hash, run `git status`, `git ls-remote` or `pex.sh check-drift`, or repeat any width measurement. The dispatch held no drafts, author reasoning or discussion summary. I did not read SYSTEM.md in this pass.
Verdict: READY
Residual-risks: none

## Findings

### F-022 - [low] "A slightly smaller Sign in button" has no bound in any criterion
- Where: artifacts/07-execution-handoff.md, TASK-008 In-scope, Delegated-choices, Blast-radius, AC5; S4 as widened by the owner's answer to readiness-009 F-020.
- Problem: the owner allowed the "Sign in" button or its text to be made "slightly" smaller. AC5 checks only that a landing.html hunk affects "the 'Sign in' button's size or text size". It sets no limit, so any reduction passes. This includes the button's height. At Base-sha the top bar sets the button to `min-height:40px`, already below the shared `.btn` 44 pixels. A smaller height or text makes the button harder to tap on exactly the low-cost phones this task serves. The packet's only control is that the reduction is "recorded in the evidence and the pull request description, for the reviewer and the owner to see". No criterion requires anyone to compare the reduction with "slightly".
- Why it matters: this does not block planning. The amount is a delegated choice, it will be visible, and the owner merges the pull request. Still, a reviewer could pass a large reduction because no criterion fails, and the owner would then have to notice it in the pull request text.
- Requested change (optional, at the lead's discretion): either bound the reduction in the packet (for example, horizontal padding and text size only, with the button's height unchanged), or make it explicit that the recorded before-and-after button size goes to the owner before merge. A spec-level owner answer in the building team's T-task would also do.

## Readiness checks (summary)
- **What changed from v009:** Base-sha is unchanged at ddabe5b. The clone is on main at ddabe5b, as read in this pass. Only TASK-008, S4 and the related notes changed. Requirements v011, design v003 and delivery v001 are unchanged. Criterion counts: TASK-001 to TASK-008 have 3, 3, 7, 7, 7, 4, 4 and 7, all within 1 to 7.
- **F-020:** the owner's answer is recorded verbatim with the question asked ("Spacing and sizes only (Recommended)"). It is carried consistently into S4, TASK-008's Outcome, In-scope, Out-of-scope, Fixed-decisions, Delegated-choices, Constraints, Blast-radius and AC5. A new AC7 checks the brand at every swept width: the logo and name are shown, not clipped or covered, and their sizes equal ddabe5b's within 0.5 pixels; the tagline is shown wherever Base-sha shows it unclipped, and is never shown clipped. The packet reads the owner's answer slightly more strictly than its wording: the logo and name keep their size, not only their visibility. That is safe, because a fit that needs more goes to the owner as an S4 stop. The 520-pixel tagline rule in _styles.html is confirmed at line 111 and stays out of scope. Fixed.
- **F-021:** AC1 is now a 1-pixel sweep of every width from 320 to 859, plus 860, 861 and 1280, with the same pass condition at every width. Any breakpoint the planner adds below 860 therefore falls inside the sweep. The existing breakpoints at 420 and 860 are named one pixel either side. A comparison sweep on ddabe5b is required. Fractional widths in the 859.98 to 860 band are explicitly out of scope (TASK-005 note (c)). Fixed.
- **Plannable without invention:** the file boundary is stated (landing.html, the one protected test file, new test files). The protected test's change is bounded by AC4, including a run that shows the updated check fails when the new rule is removed. The ≥860-pixel invariance is checked by screenshot comparison, and the menu by a git command. Pre-slice tests are checked by AC6's listing against caa931d. If the bar cannot fit by the allowed means, the packet says to stop (S4) and route to the owner. Nothing prescribes source files beyond the allowed boundary, and there is no estimate.
- **A note for the building team's reviewer (not a finding):** landing.html's footer uses the same `brand` class as the top bar (line 244). A spacing rule that is not scoped to `.lp-top` would also change the footer. AC5 ("every landing.html hunk is inside the front page's top bar") already makes that a failure, and reviewer inspection of the diff is that criterion's method.
- **Blocking questions:** none. The accepted uncertainties are unchanged and each is tied to stated behaviour. The rerun allowance for the two intermittent tests is correctly a non-blocking spec question, with zero failures as the default.
- **Residual risks:** the slice-linked residual risks (RISK-001, 002, 003, 006, 007, 008, 015, 109) are unchanged, with komy (risk-owner) as acceptance owner through the lead. F-019 is stated as an open slice-caused defect, not an accepted risk, and is being fixed by TASK-008. If TASK-008 cannot fit the bar, the route to komy is named. No new residual risk needs acceptance for this verdict.
- **Base:** Repository, Target-branch (main) and the immutable Base-sha are present. The local main ref and HEAD match Base-sha. I did not check the remote or working-tree cleanliness myself. The lead's `pex.sh` drift check is the control for that.

## Closure of earlier findings
> One row per finding from every earlier pass. Closure is exactly one of fixed,
> withdrawn, disputed (the note answers the author's reason) or accepted-risk
> (the note cites the RISK-NNN a human accepted with pex.sh risk accept).

| Finding | Pass | Closure | Note |
| --- | --- | --- | --- |
| F-001 | 001 | fixed | Closed in pass 002. TASK-001 is done. S1 is unchanged. |
| F-002 | 001 | fixed | Closed in pass 002. The 320-pixel gap was raised separately as F-019. |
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
| F-017 | 005 | fixed | Closed in pass 006. |
| F-018 | 006 | withdrawn | Withdrawn in pass 007. |
| F-019 | 008 | fixed | Closed in pass 009. The fix is TASK-008. |
| F-020 | 009 | fixed | The owner's "spacing and sizes only" answer is recorded and carried into S4 and TASK-008. AC7 checks the logo, the name and the tagline at every swept width against ddabe5b. |
| F-021 | 009 | fixed | AC1 is now a 1-pixel sweep from 320 to 859 plus 860, 861 and 1280, with breakpoints named one pixel either side and a comparison sweep on ddabe5b. |
