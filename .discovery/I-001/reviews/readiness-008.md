# Review - readiness pass 008

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: readiness
Pass: 008
Reviewer-role: independent-challenger
Fresh-context: yes
Candidate: baselines/handoff/v008
Candidate-hash: sha256:0dc961a5a92f2940a14078d105ce40e159db0fda079c881f763642a85f24b8fa
Inputs: the frozen candidate .discovery/I-001/baselines/handoff/v008/ (MANIFEST.md and artifacts/07-execution-handoff.md read in full; DEC-001, DEC-008, DEC-010, DEC-011 and SRC-047 were listed, but I did not need them for any judgment); the charter .discovery/_toolkit/roles/independent-challenger.md; CLAUDE.md; a search of .discovery/_toolkit/SYSTEM.md for the readiness step; reviews/readiness-007.md in full, whose closure table carries the status of passes 001 to 006. I also made read-only reads of the execution repository /home/user/nakuru-poultry-platform: `.git/HEAD` (`ref: refs/heads/main`); `.git/refs/heads/main` and `.git/refs/remotes/origin/main` (both ddabe5b0389b0a77844d4b4b212eaee31743705d = Base-sha); `.git/refs/heads/t-006-learn-link` (9d4480b10ef63a2ad40f9e37d6848bf42cdc0c1b, as the packet states); the list of refs; the list of tests/test_content_*.py (ten files, as stated); templates/web/_nav.html (four "Learn" entries); and templates/web/landing.html, the top bar's style rules (lines 24 to 35) and markup (lines 134 to 138). I had no shell. I did not recompute the aggregate hash. I did not re-run the three-path diff, the tree-hash equality, `git ls-remote`, the working-tree-clean check or `pex.sh check-drift`. I did not open a browser. I did not read the agent-pipeline task records (T-001.md to T-006.md), and I took "Executed work" as the packet states it. The dispatch held no drafts, author reasoning or discussion summary.
Verdict: READY WITH ACCEPTED RISKS
Residual-risks: F-019, a likely sideways-scroll regression of the public front page on 320-pixel screens caused by TASK-005's "Learn" link. A human (komy, as risk-owner, through the lead) must accept it, or get it fixed in a later packet. It does not block planning of TASK-006, the only task left.

## Findings

### F-019 (medium): known 320-pixel sideways scroll on the front page is not compared with the pre-slice platform and is not named as a residual risk
- **Where:** artifacts/07-execution-handoff.md, "Executed work since the first base" > "TASK-005: done" > "Owner's decisions in T-006", the S4 bullet ("The lead's trial found that a 320-pixel screen still scrolls sideways; 320 pixels is not one of AC7's widths, and no change is asked"). Also "Approvals and residual-risk acceptance" ("No new residual risk is introduced by this packet"), and CON-001 / S4.
- **Problem:** the packet records that the front page scrolls sideways at 320 CSS pixels with the "Learn" link and both new rules in place. It does not say whether the pre-slice platform (caa931d) did the same. My estimate from the built rules says it probably did not:
  - At 360 pixels with the link and the original 2rem gaps, the page measured 390 pixels wide (the packet's own figure).
  - Before this slice, the section bar was `display:none` below 860 pixels. That means it took no space and added no flex gap: no link (about 40 pixels at .92rem bold) and one fewer 32-pixel gap. That puts the pre-slice top bar at roughly 318 pixels, which fits a 320-pixel screen.
  - With the slice, the 420-pixel rule saves about 40 pixels (two gaps from 32 to 12 pixels), which gives roughly 350 pixels at 320. That overflows by about 30 pixels. The packet's 360-pixel result (the "Sign in" button's right edge at 350) agrees with this.
  - So the slice has most likely changed how an existing page behaves on the narrowest phones. The sideways scroll and part of the "Sign in" button off-screen are the same failure that AC7 was written to catch at 360 pixels. Q-078 (a) promises the link "at every screen size", and CON-001 says existing pages otherwise behave as at Base-sha.
  - This is an estimate, not a measurement. I had no browser.
- **Why it matters:** the "Sign in" button on the front page is how helpers, suppliers, pickup agrovets and komy reach the platform. Small, low-cost phones are a realistic device for that audience. The packet says no change is asked and that no new residual risk exists. But a known, slice-caused change to an existing page that nobody fixes is exactly the kind of residual part that must be named with its acceptance owner ("Acceptance owner of any residual part found during execution: komy (risk-owner), through the lead; execution never accepts a risk"). As written, it rests on a sentence inside the task notes, not on a recorded risk acceptance. MANIFEST.md records none.
- **Requested change:** state the pre-slice behaviour at 320 pixels, measured on caa931d, or say plainly that it is unknown. If the scroll is new, take one of two routes:
  - name it as a residual risk for komy (risk-owner) to accept through the lead, with the affected widths; or
  - plan a fix in a later packet. That needs an S4 owner decision, and it needs a packet that allows changing TASK-005's protected test, which pins the rules' exact text.
  
  Either way, correct "No new residual risk is introduced by this packet" to match. TASK-006 needs no change for this. Its 800-pixel case is not affected.

## Readiness checks (summary)
- **What changed from v007:** Base-sha moved from 8c0c05b to ddabe5b, the merge of TASK-005 (pull request 7). Clean-tree-policy, Prohibited-paths (TASK-005's test file and the two templates are now protected, and no remaining task touches the section bar or the menu), "Repository and base" (a sixth drift assessment: three paths), S4 (widened by the owner's one 420-pixel rule, and now closed to any further change), "Existing tests" (370 tests, ten protected slice files, the second known intermittent test) and Task order are updated. "Executed work" adds TASK-005 and its notes (a) to (h) for TASK-006. TASK-001 to TASK-005 and TASK-007 are kept unchanged as built. TASK-006's AC2 now names the two "Learn" steps that TASK-005 AC7 and AC2 already assigned to it. That restates an existing assignment and does not weaken anything. Criterion counts are 3, 3, 7, 7, 7, 4 and 4, all within 1 to 7.
- **Base claims checked against the clone:** HEAD points to main. Local main and origin/main are both ddabe5b. The t-006-learn-link ref matches. landing.html carries exactly the link and the two new rules the drift assessment quotes, with the Base-sha rules unchanged. _nav.html carries one "Learn" entry per role block, four in all. The test counts add up: 364 + 6 = 370.
- **The owner's S4 widening (the 420-pixel rule):** the packet asks the challenger to say whether this rule sits outside CON-001's exception. My reading: it does not need to go back to Gate 2. Making room for the one approved link in the same bar, on the narrowest screens only, is part of adding it. The four existing links behave as at Base-sha. The owner who holds the product-owner capacity made the call knowingly. Recording it in requirements at the next requirements-touching revision would be tidy, but it does not block. The open question is not the rule itself. It is what the rule leaves unfixed (F-019).
- **TASK-006 can be planned without guessing:**
  - AC1's at-limit fixture is defined (the approval figure equals the served page, uncompressed), and so are its request-count check and the compression note.
  - AC2's steps are concrete. Notes (a) and (b) say what to record if the tablet's width is not 800 pixels, and if the menu's top-tabs row overflows between 760 and 860 pixels. Any fix goes back through the lead (S4 or S3), not into TASK-006.
  - AC3 and AC4 are unchanged.
  - Note (e) correctly says that the rerun allowance for the two intermittent tests applies only if the owner gives it in TASK-006's spec.
- **Observation, not a finding:** under Q-080 (a), AC2 (komy's tablet run) needs a copy the tablet can open. The owner works only from a tablet and cloud sessions. In practice, any such copy is reachable from the internet, so AC2 most likely waits for SLICE-002's 7-day deletion, a Next slice. Note (g) already lets AC1 and AC3 run first and leaves the choice of copy to the planner and the lead with the owner. The owner should hear plainly that SLICE-001 will probably not be fully closed until SLICE-002 is built. The planner should also not treat a password-protected or tunnelled copy as "not reachable from the internet" without the owner's say.
- **Blocking questions:** none. The accepted uncertainties are each tied to stated behaviour. The residual risks linked to the slice (RISK-001, 002, 003, 006, 007, 008, 015, 109) are unchanged. RISK-107 is not treated as accepted. The acceptance owner is komy (risk-owner), through the lead. F-019 is the one unnamed residual part. Beyond what approved ADRs, executed facts and owner decisions make contractual, the packet prescribes no source file and gives no estimate.
- **Observation carried from pass 007:** the clone's remote-tracking refs hold only origin/main, origin/HEAD and origin/t-003-approve-withdraw. The packet's "on the remote" claims for the other branches rest on `git ls-remote`, which I could not run. None of them bears on the base.

## Closure of earlier findings
> One row per finding from every earlier pass. Closure is exactly one of fixed,
> withdrawn, disputed (the note answers the author's reason) or accepted-risk
> (the note cites the RISK-NNN a human accepted with pex.sh risk accept).

| Finding | Pass | Closure | Note |
| --- | --- | --- | --- |
| F-001 | 001 | fixed | Closed in pass 002. TASK-001 done, result "yes". S1 unchanged. |
| F-002 | 001 | fixed | Closed in pass 002. TASK-005 is now built: link, display rule and AC7 browser check recorded. The remaining 320-pixel gap is raised separately as F-019. |
| F-003 | 001 | fixed | Closed in pass 002. The reader half was evidenced by TASK-004 AC1. |
| F-004 | 001 | fixed | Closed in pass 002. |
| F-005 | 001 | fixed | Closed in pass 002. |
| F-006 | 001 | fixed | Closed in pass 002. The Q-080 (a) rule is still in TASK-004 Rollout, Task order, TASK-006 and note (g). |
| F-007 | 001 | fixed | Closed in pass 002. |
| F-008 | 001 | fixed | Closed in pass 002. TASK-007 made the figure the served page. |
| F-009 | 001 | fixed | Closed in pass 002. The repository table matches the clone's refs as read in this pass. |
| F-010 | 002 | withdrawn | Withdrawn in pass 003, re-raised as F-012. |
| F-011 | 003 | fixed | Closed in pass 004. |
| F-012 | 003 | withdrawn | Withdrawn in pass 004, re-raised as F-013. |
| F-013 | 004 | withdrawn | Withdrawn in pass 005, re-raised as F-015. |
| F-014 | 004 | withdrawn | Withdrawn in pass 005, re-raised as F-016. |
| F-015 | 005 | fixed | Closed in pass 006. |
| F-016 | 005 | withdrawn | Withdrawn in pass 006, re-raised as F-018. |
| F-017 | 005 | fixed | Closed in pass 006. TASK-007 built and merged. |
| F-018 | 006 | withdrawn | Withdrawn in pass 007. TASK-005 AC3 was met with zero failures, so the allowance was not used. TASK-006 has no full-suite criterion (note (e)). |
