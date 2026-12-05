# Review - readiness pass 009

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: readiness
Pass: 009
Reviewer-role: independent-challenger
Fresh-context: yes
Candidate: baselines/handoff/v009
Candidate-hash: sha256:f218af34495cf9039691c559e62a8d12e35a4c0f54606eea1fb23096b95991c5
Inputs: the frozen candidate .discovery/I-001/baselines/handoff/v009/ (MANIFEST.md read in full; artifacts/07-execution-handoff.md read in full, all 549 lines; DEC-001, DEC-008, DEC-010, DEC-011 and SRC-047 were listed, but I did not need them for any judgment); the charter .discovery/_toolkit/roles/independent-challenger.md; the review template; CLAUDE.md; .discovery/_toolkit/SYSTEM.md; reviews/readiness-008.md in full, whose closure table carries the status of passes 001 to 007. I also made read-only reads of the execution repository /home/user/nakuru-poultry-platform: `.git/HEAD` (`ref: refs/heads/main`), `.git/refs/heads/main` (ddabe5b0389b0a77844d4b4b212eaee31743705d = Base-sha), and a search of templates/web/landing.html for the top bar's style rules and markup (lines 25 to 35 and 134 to 137). I had no shell and no browser. I did not recompute the aggregate hash, run `git status`, `git ls-remote` or `pex.sh check-drift`, or repeat the lead's width measurements. I did not read the agent-pipeline task records or the F-019 screenshot. The dispatch held no drafts, author reasoning or discussion summary.
Verdict: NOT READY
Residual-risks: none

## Findings

### F-020 - [medium] TASK-008 does not say whether the brand and its tagline may be shrunk, cut or hidden on small phones, and it contradicts itself on this point
- Where: artifacts/07-execution-handoff.md, TASK-008 Delegated-choices ("which spacing, sizes or top-bar elements change"), In-scope, Blast-radius, AC1 to AC5; and S4 as widened for TASK-008 ("every existing link keeps its label, address and order").
- Problem: the front page's top bar holds three things: the brand, the section bar and the "Sign in" button. The brand is itself a link (`<a class="brand" href="/">`), and its visible text is "Kenya group buying" plus the tagline "Feed and inputs, bought together", next to the bird mark (landing.html line 135). It is the widest item in the bar. So the obvious ways to win back the missing 30 pixels are to hide or shrink the tagline, shrink the brand text or mark, or tighten spacing and the button's padding.
  - The Delegated-choices let the planner choose "which ... sizes or top-bar elements change".
  - S4 says "every existing link keeps its label", and AC5 says "changes no wording, link label".
  - So it is unclear whether hiding the tagline on phones changes the brand link's label (not allowed) or just changes an element's size or display (allowed). The packet gives no answer.
  - No criterion checks the brand at all. AC1 checks scroll width and "Sign in", and AC2 checks "Learn". The Blast-radius itself names "hide or clip ... the brand" as a possible mistake, but nothing in the criteria would catch it.
- Why it matters: how the platform's name and tagline appear on the public front page is a product decision for the owner. It is not an implementation detail. Under CON-001 the approved exception covers adding the "Learn" link. Pass 008 accepted extra spacing as part of making room for that link. Removing or shrinking existing brand text goes further. As written, the planner has to guess which reading applies, or stop under S9 at planning time over a question that could be settled now. A building-team reviewer could also pass a fix that hides the tagline, and no criterion would fail.
- Requested change: record the owner's answer to one question. On screens below a stated width, may the brand mark, the brand name or the tagline be shrunk, cut short or hidden, and may the "Sign in" button's size or padding change? Then make TASK-008's Delegated-choices, S4 and AC5 agree with that answer. Add an observable check in AC1 at the AC1 widths: the brand is on screen and not clipped or covered, and anything the owner did not allow to be hidden is still visible. If the answer is "spacing only", say that plainly.

### F-021 - [medium] TASK-008 AC1 checks four widths, but the outcome promises every width from 320 pixels up, and the likely way to fix the bar adds a new width breakpoint that those four widths do not test
- Where: artifacts/07-execution-handoff.md, TASK-008 Outcome ("fits at every width from 320 pixels up") and AC1 (320, 340, 360 and 800 pixels; tolerance "exact at all four widths"). AC2 adds 600 and 1280, but it checks only that "Learn" is visible, not the scroll width.
- Problem: the planner may keep, change or replace the 420-pixel rule (Delegated-choices), and may add rules "below which width" it chooses. Base-sha without the 420-pixel rule needed about 390 pixels (the lead's first T-006 check). So a fix that moves or narrows that breakpoint, for example to 360 pixels, could leave widths from about 361 to 390 scrolling sideways while still passing all four AC1 widths. Widths between 360 and 800, and 600 in particular, are never checked for scroll width or for "Sign in" being on screen.
- Why it matters: this is the same kind of gap that let F-019 through. AC7 of TASK-005 checked fixed widths, and the failure sat between them. The evidence would say "fits", while some phones still scroll and cut off "Sign in".
- Requested change: make AC1's oracle cover the outcome. Two ways would do it:
  - a recorded sweep from 320 to 859 pixels at a stated step, plus one pixel either side of every max-width breakpoint in the top bar's final rules; or
  - a fixed set of widths that includes 600 and one pixel either side of each breakpoint the task leaves in place.

  Either way, apply the same pass condition: scroll width equals viewport width, and "Sign in" (and the brand, per F-020) fully on screen.

## Readiness checks (summary)
- **What changed from v008:** Base-sha is unchanged at ddabe5b, and the clone's HEAD is on main at ddabe5b, as read in this pass. The changes:
  - New: TASK-008 (six criteria), ordered before TASK-006.
  - S4 is widened for TASK-008 only. S3, Prohibited-paths and "Existing tests" now allow one protected file to change: tests/test_content_learn_links.py, by TASK-008 only, with the checks that must stay listed by name.
  - The residual-risk paragraph now names F-019 as an open defect caused by the slice, not an accepted risk, with the route to komy (risk-owner) if TASK-008 cannot finish.
  - TASK-006's Rollout, the Task order and notes (i) and (j) are updated. The readiness-008 observation on Q-080 (a) and closing SLICE-001 is now written for the owner.
  - Requirements v011, design v003 and delivery v001 are unchanged.
  - Criterion counts: TASK-001 to TASK-008 have 3, 3, 7, 7, 7, 4, 4 and 6, all within 1 to 7.
- **F-019 closure:** the lead measured the pre-slice platform. It fitted at 320, 340 and 360 pixels, while Base-sha is 350 pixels wide at 320 and 340. The packet now calls the overflow a slice-caused regression, corrects "no new residual risk", and plans a fix with an owner decision. That is the second route F-019 asked for. Fixed.
- **TASK-008 within CON-001 / Q-053:** a change to the top bar's spacing, made only to restore the pre-slice fit that the "Learn" link broke, reads as part of adding the link, in line with my pass-008 reading of the 420-pixel rule. It does not need to go back to Gate 2. That reading holds only while the brand and "Sign in" keep their content. Hiding or shortening existing brand text is the point F-020 asks the owner to settle.
- **TASK-008 otherwise plannable:**
  - The file boundary is stated: landing.html, the one test file, and new test files.
  - The protected test's change is bounded by AC4, including a check that the updated pin fails when the new rule is removed.
  - The ≥860-pixel invariance is checked by screenshot comparison (AC3 (b)), the menu by a git command (AC3 (c)), and the pre-slice tests by AC6's listing against caa931d.
  - The rerun allowance is correctly left as a non-blocking spec question, with zero failures as the default.
  - The rollback is clear, and the residual-risk owner is named.
  - Nothing prescribes an implementation, and there is no estimate.
- **Blocking questions:** none listed. The accepted uncertainties are unchanged and each is tied to stated behaviour. The residual risks linked to the slice (RISK-001, 002, 003, 006, 007, 008, 015, 109) are unchanged, and their acceptance owner is komy (risk-owner), through the lead.
- **What would make this READY:** an owner answer to F-020's one question, carried into TASK-008, and AC1 widened as F-021 asks. Both are packet-only edits to TASK-008 and touch no other task.

## Closure of earlier findings
> One row per finding from every earlier pass. Closure is exactly one of fixed,
> withdrawn, disputed (the note answers the author's reason) or accepted-risk
> (the note cites the RISK-NNN a human accepted with pex.sh risk accept).

| Finding | Pass | Closure | Note |
| --- | --- | --- | --- |
| F-001 | 001 | fixed | Closed in pass 002. TASK-001 is done (result yes). S1 is unchanged. |
| F-002 | 001 | fixed | Closed in pass 002. TASK-005 is built. The 320-pixel gap was raised separately as F-019. |
| F-003 | 001 | fixed | Closed in pass 002. |
| F-004 | 001 | fixed | Closed in pass 002. |
| F-005 | 001 | fixed | Closed in pass 002. |
| F-006 | 001 | fixed | Closed in pass 002. The Q-080 (a) rule is still in place, and its effect on closing SLICE-001 is now written for the owner (note (i)). |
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
| F-019 | 008 | fixed | The pre-slice behaviour was measured on caa931d, the regression is stated, "no new residual risk" is corrected, and the fix is planned as TASK-008 by the owner's decision, with a route back to komy (risk-owner) if it cannot be met. How well TASK-008 is specified is raised separately as F-020 and F-021. |
