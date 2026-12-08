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
  says that on a browser without it "no existing page is affected". That
  is not true for the public front page, which would then need sideways
  scrolling on narrow phones once the switch is on. No check covers such
  browsers, and komy chose Q-107 (a) without being told about this.

Two low findings: undefined references (Q-104's "line-136 insertion",
Q-103 A) and stale text.

Pass 002's four low findings (F-015 to F-018) were not taken up in v003.
The design says "Nothing else changes", and it does not answer them. The
template has no closure for a finding that is still open, so I re-raise
them here as F-023 to F-026, with the same severity and text, and close
the old numbers as withdrawn with a pointer to the new ones. Each is low
and none blocks approval by itself, as in pass 002.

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
- Why it matters: The lead and komy read these sections to decide the next step. Because those findings were not answered, they are re-raised below as F-023 to F-026.
- Requested change:
  - Update the readiness and rollout text.
  - Answer F-023 to F-026 by number: fix them, or dispute or defer each one with a reason.

### F-023 - [low] Some malformed plan-link addresses and the error-email path can still carry a token outside the always-200 rule
Re-raised from F-015; v003 did not answer it.
- Where: 04-system-design.md "Integrations and public contracts" (Planner addresses), "Deployment" (Logs), "Failure, retry..." row "Plan link"; ADR-005 Decision; 05 RISK-201, VER-201; evidence SRC-057 (analysis: `mail_admins` attached at ERROR when DEBUG is off)
- Problem: The rule that every planner response is 200 covers these cases:
  - a GET of the plan-link pattern `/planner/<lang>/p/<token>/`, for known, unknown and deleted tokens;
  - every planner address while the switch is off.

  It does not say what happens, with the switch on, to a path that starts like a plan link but does not match the pattern. Examples are a link with characters added after the final slash (chat apps often attach a closing bracket or other punctuation to a link) and an unknown language segment. Such a path would get Django's 404, and `django.request` would log "Not Found: <path>" with the full token. The redaction filter is the only remaining protection, and the design does not say that it matches a token inside a path that is not a plan-link path.

  SRC-057 also records that Django attaches `mail_admins` at ERROR when DEBUG is off. An unhandled 5xx error on a planner POST could then email the request, including its body (the token and the farmer's answers), if the platform configures any admin address. Redacting the message text does not touch the request object attached to the log record. The design does not mention this path.
- Why it matters: BR-005 and FR-006 say logs never keep the link (RISK-201). Email is a copy that the 5-day journal limit does not govern, so the 31-day promise could fail.
- Requested change:
  - State that every path under the planner prefixes, including malformed plan-link paths, answers the same 200 page, or that the redaction filter covers any token-shaped value in any planner path.
  - State how unhandled planner errors are kept out of error emails. Options include excluding the request body from error reports for planner views, or confirming that no admin email address is set.
  - Add both cases to VER-201 and to SPIKE-005's log inventory.

### F-024 - [low] The resume treats a changed word list like a changed rule table, which goes beyond FR-014's wording without saying so
Re-raised from F-016; v003 did not answer it.
- Where: 04-system-design.md flow 9 steps 1 to 3 ("the set of loaded table and word-list versions"); ADR-012 Decision; 05 "Data concepts and ownership" (Plan: "every table and word list it used"); VER-208
- Problem: FR-014 (v012) says a held result is shown with no new AI request if none of "the version of each checked rule and table it used" was replaced during the pause. The design records word-list versions in the resume set and compares against them, so a change to the medicine or structural word list during a pause deletes every held result and forces a remake. No rule table needs to have changed for this to happen. FR-014's oracle (6) expects the held result to be shown without a request in that case. The candidate does not flag this reading to the lead the way it flags its other readings.
- Why it matters: The behaviour is on the safe side, but it adds AI requests and cost that the approved requirements do not call for. It is also a requirement reading made inside the design (charter: no human decision quietly made).
- Requested change: Either limit the resume comparison to the checked rule tables that FR-014 and FR-017 name, or keep word lists in the comparison and send that reading to the lead for the risk-owner. A third option is to re-run the text check on a held result against the new word lists, without an AI request. Whichever is chosen, state it in flow 9 and ADR-012 and cover it in VER-208.

### F-025 - [low] Where the money-settings fingerprint is checked is not stated, so old processes may keep starting requests after a re-size
Re-raised from F-017; v003 did not answer it.
- Where: 04-system-design.md "Deployment" (Money settings at release), flow 17, "Money rules" (the one locked step), "Failure, retry..." row "Money settings"; ADR-007 Decision; VER-210 (4)
- Problem: The re-sizing step runs, and records the new fingerprint, "before the new web process starts". The old web processes still serve requests at that point. "Production refuses to serve planner requests if the fingerprint differs" can be read two ways:
  - as a check made at process start, which is how VER-210 (4) tests it;
  - as a check made at every admission.

  If the check is made only at process start, the old processes keep starting preliminary plans after the re-size, with set-asides at the old, smaller final-design most-cost. The step has already run, so nothing re-sizes those set-asides.
- Why it matters: NFR-005 requires that no waiting plan's first final-design attempt is refused because of the cap. The only exception it allows is komy's rate change. Set-asides that are too small break that measure in exactly the case flow 17 was added to prevent (F-005).
- Requested change: Make the one locked step compare the running process's money-settings fingerprint with the recorded one, and refuse when they differ, and say that it does so. Add to VER-210 a case where an old process tries to start a request after the step has run.

### F-026 - [low] The gap between storing a shown final design and releasing its set-aside is not covered by any repair
Re-raised from F-018; v003 did not answer it.
- Where: 04-system-design.md flow 4 ("stores the final ... shows it ... releases what is left of the set-aside"), flow 12 (a held final design "then releases what is left of its set-aside" at the opening after the resume), "Money rules" Release and Tidy-up, "Consistency model"
- Problem: Showing a final design changes the plan in the planner database and releases the set-aside in the platform database. These are two separate steps, and the design does not say which comes first. The "Consistency model" paragraph lists the possible inconsistencies, and this one is not among them:
  - If the plan is written first and the process stops before the release, the plan is "final" and still holds its set-aside reference. The tidy-up releases only set-asides whose reference no live plan holds, so the money stays kept back until the plan is deleted. Every visit pushes that deletion back.
  - If the release comes first, a stop before the write leaves a plan whose next confirm no longer has its set-aside.

  The same gap applies when a held final design is shown after a resume.
- Why it matters: FR-008 says a set-aside is released when the final design is shown. A set-aside left open by mistake makes new preliminary plans pause earlier. This is on the safe side for the cap, but nothing ever repairs it.
- Requested change: State the order. Then either release in the same settle transaction that decides "shown", or have the hourly tidy-up release open set-asides whose plan is in a state with its final design shown. Add the case to VER-206.

## Closure of earlier findings
> One row per finding from every earlier pass. Closure is exactly one of fixed,
> withdrawn, disputed (the note answers the author's reason) or accepted-risk
> (the note cites the RISK-NNN a human accepted with pex.sh risk accept).
>
> Reviewer note: F-015 to F-018 are still open in v003. I closed them as
> "withdrawn" only to move them to new numbers, because the template has no
> closure for a finding that is still open. That does not mean the problems
> are resolved. They are re-raised unchanged as F-023 to F-026.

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
| F-015 | 002 | withdrawn | Re-raised as F-023 (still open, unchanged in v003). |
| F-016 | 002 | withdrawn | Re-raised as F-024 (still open, unchanged in v003). |
| F-017 | 002 | withdrawn | Re-raised as F-025 (still open, unchanged in v003). |
| F-018 | 002 | withdrawn | Re-raised as F-026 (still open, unchanged in v003). |
