# Review - design pass 003

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: design
Pass: 003
Reviewer-role: architecture-reviewer
Fresh-context: yes
Candidate: baselines/design/v003
Candidate-hash: sha256:c6721db0fd8e611e0c793a7316ad628867661e84e8b9474141ebe8bdc52fa59b
Inputs: .discovery/I-002/baselines/design/v003/ (MANIFEST.md; 04-system-design.md in full; adr/ADR-015.md in full; 05-data-and-risk.md RISK-207, VER-210, VER-211 and searches; the rest searched only); .discovery/I-002/baselines/requirements/v012/artifacts/02-requirements.md (CON-001, NFR-001, searches); .discovery/_toolkit/roles/architecture-reviewer.md; .discovery/_toolkit/templates/initiative/REVIEW.md; .discovery/_toolkit/discovery-flow.md (searched for the design verdict step); CLAUDE.md; .discovery/pex.config; .discovery/I-002/reviews/design-001.md and design-002.md. Not read: I-001's records, the T-020 task record and screenshots, the platform repository and the live MANIFEST. These are outside this charter's inputs. So I could not check the width figures (378 pixels and so on), the files at 7d076b3, komy's 2026-12-07 allowance, or Q-103, Q-104 and Q-095 against their sources.
Verdict: CHANGES_REQUESTED
Residual-risks: none

## Summary for the lead

v003 is v002 plus a limited rework of ADR-015, made after the building
team stopped TASK-009 (stop condition S4): with the "Farm planner" link
and the planner tab added, the front page and the wide-screen menu no
longer fit. The rework adds two small style blocks that apply only while
the planner shows. One makes the menu tabs tighter on wide screens. The
other makes the front-page brand name and links slightly smaller on phones
(Q-107 (a)). It also adds a strong proof, VER-211: with the switch off,
every shared page must look exactly as it does at the Base-sha. I checked
the rest of 04 against pass 002, and nothing else has changed.

The rework is careful and well bounded. Two medium findings block approval:
- F-019: with the switch on, the rework changes how existing pages look
  for everyone (every role's tabs; the front-page brand and links on
  phones). CON-001 says "nothing else on those pages changes". The design
  relies on komy's 2026-12-07 allowance for the tab part, but that
  allowance is not recorded anywhere in the candidate, and the CON-001
  trace row does not mention the change.
- F-020: both style blocks depend on the browser feature `:has()`. ADR-015
  says that a browser without it affects "no existing page". That is not
  true for the public front page, which would then need sideways scrolling
  on narrow phones once the switch is on. No check covers such browsers,
  and komy chose Q-107 (a) without being told about this.

Two low findings: undefined references (Q-104's "line-136 insertion",
Q-103 A) and stale text.

Pass 002's four low findings (F-015 to F-018) were not taken up in v003.
The design says "Nothing else changes", and it does not answer them. They
stay open (see the closure table).

Open human matters, which are not design defects: PQ-82 is still blocking
for design approval, or komy accepts RISK-213 with the gap stated. PQ-83
is due before approval. The residual risks are for komy as risk-owner, and
this review accepts none of them.

## Findings

### F-019 - [medium] The look change to existing pages goes beyond CON-001's wording and rests on an allowance that no record holds
- Where: adr/ADR-015.md Context ("komy allowed one small, limited change ... (user-turn 2026-12-07, invalidation of design v002)") and Consequences ("every role's top tabs are slightly tighter from 1152 pixels ... the front-page brand name and section links are slightly smaller"); 04-system-design.md "Requirement trace" row CON-001, "Order of edits to shared files", "Notes for the lead" (first bullet: "The lead may record these as evidence ... No DEC is proposed"); 05 RISK-207; requirements v012 CON-001
- Problem: CON-001 allows I-002 a front-page link and a planner tab, and then says "nothing else on those pages changes ... unless a later packet explicitly allows a change". With the switch on, ADR-015 also changes:
  - the spacing and label size of every existing tab (I-001's "Learn" tab included) for every role from 1152 pixels, including the supplier and pickup agrovet, whose menus already fit;
  - the size of the existing brand name and section links on the front page up to 420 pixels.

  The design states this openly in ADR-015's Consequences, but it does not connect it to CON-001:
  - The CON-001 trace row still reads "Only the listed existing files change ... each initiative changes only its own lines", which is a statement about lines in files, not about how the pages look.
  - Q-107 (a) is recorded as an answer. The wide-screen tab allowance is cited only as an unnumbered "user-turn 2026-12-07".
  - No SRC records the allowance or the T-020 facts the rework rests on (the measured widths and the S4 stop). The evidence list ends at SRC-057, which is unchanged since v002.
  - The design leaves it to "the slicer" to make the packet allow the change.
- Why it matters: An approved sponsor constraint is being widened. The charter requires that no human decision is made inside the design without a record. Here the human did decide, but nothing in the candidate lets a reader check it. RISK-207 is marked `Residual: no` partly on this basis.
- Requested change:
  - Have the lead record komy's tab allowance (as a Q answer or an SRC, with its receipt) and the T-020 facts the design relies on, and cite them by id in ADR-015 and 04.
  - Update the CON-001 trace row to say that, with the switch on, the look of existing tabs and of the front-page top bar changes within ADR-015's limits, under that recorded allowance and Q-107 (a), through CON-001's "later packet explicitly allows" clause.
  - State that the packet must name this allowance explicitly.

### F-020 - [medium] Without `:has()`, the public front page would need sideways scrolling on narrow phones once the switch is on, and ADR-015 says no existing page is affected
- Where: adr/ADR-015.md Consequences ("a browser without it ignores them and shows the Base-sha spacing, so the planner tab or link may then need sideways scrolling on that browser while the switch is on; no existing page is affected"); ADR-015 Context (front page 378 pixels wide at 360 and 320 with the planner link); 05 VER-211 Environment ("a current browser engine"); 04 "Questions for komy" Q-107
- Problem: Both fit blocks match only through `:has(`. ADR-015's own measurement says that with the "Farm planner" link and no fit block, the front page is 378 pixels wide on a 320 or 360 pixel phone. On a phone browser that does not support `:has()`, the existing public front page would therefore need sideways scrolling for every visitor once the switch is on. The page is not limited to planner users. The statement "no existing page is affected" is wrong for this page. VER-211 runs only on "a current browser engine", so it cannot catch this. The design also does not say which browsers the platform supports, or how common browsers without `:has()` are among the farmers it serves, who are mostly on phones. The Q-107 answer as recorded does not show that komy was told about this behaviour. The design says the shared style file already uses `:has()` at the Base-sha. That may limit the new exposure on signed-in pages, but it says nothing about `landing.html`.
- Why it matters: The front page is the externally visible entry point that CON-001 protects, and it is how farmers reach the planner. A tradeoff the owner chose (Q-107 (a)) should come with its real consequence.
- Requested change:
  - Correct the consequence statement.
  - Then do one of the following: keep the narrow-phone fit working without `:has()` (for example through rules on I-002's own link element, within added lines only and ADR-015's floors); or state the affected browsers and their likely share and put the tradeoff to komy through the lead (re-asking Q-107 with it stated, or naming it as a residual risk for the risk-owner).
  - Either way, add a VER-211 case or a documented manual check that covers it.

### F-021 - [low] The proof allows an undescribed "Q-104 line-136 insertion" in `landing.html`, and other references are undefined
- Where: adr/ADR-015.md Decision (i) ("added lines plus Q-104's line-136 insertion") and Consequences ("the automatic test run under Q-103 A"); 05 VER-211 (1); 04 "Order of edits to shared files" ("AC7 width check (360, 600, 800 and 1280 CSS pixels)") compared with ADR-015 (iv) and VER-211 (4) (320 and 420 added)
- Problem:
  - Q-104 and Q-103 appear nowhere else in the candidate.
  - The "line-136 insertion" is the one exception to "added lines only" in the diff proof for a shared file. The design does not say what is inserted, by whose authority, or whether it changes an existing line (an insertion within an existing line would be an edit). A line number also depends on the base.
  - 04's ordering text lists fewer AC7 widths than ADR-015 and VER-211 do.
- Why it matters: VER-211 (1) is the mechanical guard for CON-001 and RISK-207. An unbounded exception weakens it.
- Requested change:
  - Describe the Q-104 insertion: its content and placement, whether it is an added line or a change to an existing line, and the record that allows it.
  - Cite Q-103 and Q-104 to recorded answers.
  - Make 04's width list match ADR-015.

### F-022 - [low] Stale text, and no answer to pass 002's findings
- Where: 04-system-design.md header ("Design pass 004 ... pass 003 (the rework after design review pass 001 ...)"), "Readiness for design review" ("Ready to freeze for design review pass 002"), "Rollout" ("Under `sensitive_workflows=fail-closed` none of this can be handed ..."), "Notes for the lead" (closure table covers F-001 to F-014 only)
- Problem:
  - The readiness section still describes the pass 002 freeze.
  - The rollout text cites a `fail-closed` setting, but `.discovery/pex.config` now has `sensitive_workflows=enabled` (with an owner-accepted risk note).
  - The notes give no answer to F-015 to F-018. They do not say fixed, disputed, deferred or left for the risk-owner.
- Why it matters: The lead and komy read these sections to decide the next step. The missing answer means pass 002's findings cannot be closed (see below).
- Requested change:
  - Update the readiness and rollout text.
  - Answer F-015 to F-018 by number: fix them, or dispute or defer each one with a reason, so that a later pass can close them.

## Closure of earlier findings
> One row per finding from every earlier pass. Closure is exactly one of fixed,
> withdrawn, disputed (the note answers the author's reason) or accepted-risk
> (the note cites the RISK-NNN a human accepted with pex.sh risk accept).
>
> Reviewer note: F-015 to F-018 do not meet any of the four closures. v003
> leaves them unchanged and does not answer them, and no human has accepted
> a risk for them. I record them as "not closed" instead of forcing a
> closure. They keep their numbers and stay open for the next pass. As in
> pass 002, each is low and none blocks approval by itself.

| Finding | Pass | Closure | Note |
| --- | --- | --- | --- |
| F-001 | 001 | fixed | Closed in pass 002. Flow 16, Settle and Release, and the failure-table rows are unchanged in v003. |
| F-002 | 001 | fixed | Closed in pass 002. "The one locked step" is unchanged in v003. |
| F-003 | 001 | fixed | Closed in pass 002. Flow 9's three-step resume is unchanged in v003. |
| F-004 | 001 | fixed | Closed in pass 002. The 200 "not available" page and the jobs in every switch state are unchanged in v003. |
| F-005 | 001 | fixed | Closed in pass 002. Flow 17 is unchanged in v003. |
| F-006 | 001 | fixed | Closed in pass 002. "Rollback" restore steps 1 to 6 are unchanged in v003. |
| F-007 | 001 | fixed | Closed in pass 002. Flow 2b's unique token claim is unchanged in v003. |
| F-008 | 001 | fixed | Closed in pass 002. The visitor-address rule and SPIKE-006 are unchanged in v003. |
| F-009 | 001 | fixed | Closed in pass 002. TB-1 and TB-4 are unchanged in v003. |
| F-010 | 001 | fixed | Closed in pass 002. Flow 12 "Counting" is unchanged in v003. |
| F-011 | 001 | fixed | Closed in pass 002. Retention and PQ-83 are unchanged in v003. |
| F-012 | 001 | fixed | Closed in pass 002. "Delegated to implementation" still limits the conversion to arithmetic. |
| F-013 | 001 | fixed | Closed in pass 002. ADR-015 has since been reworked. It still edits no I-001 line, and its file list and ordering rule remain contractual. The new look change is raised as F-019 to F-021. |
| F-014 | 001 | fixed | Closed in pass 002. The "Operational ownership" table and PQ-82 are unchanged in v003. RISK-213 is still for the risk-owner. |
| F-015 | 002 | not closed | Unchanged in v003. Nothing covers malformed plan-link paths or the `mail_admins` error-email path. No answer from the author. |
| F-016 | 002 | not closed | Unchanged in v003. Flow 9 step 1 still records "table and word-list versions" and does not flag that reading to the lead. No answer from the author. |
| F-017 | 002 | not closed | Unchanged in v003. "Deployment" still does not say whether the fingerprint is checked at each admission. VER-210 (4) still tests only at process start. No answer from the author. |
| F-018 | 002 | not closed | Unchanged in v003. Flow 4 still gives no order for storing the final design and releasing its set-aside, and no repair. No answer from the author. |
