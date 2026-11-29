# Review - readiness pass 001

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: readiness
Pass: 001
Reviewer-role: independent-challenger
Fresh-context: yes
Candidate: baselines/handoff/v001
Candidate-hash: sha256:2d165513ee0141ad50c2c3e4c001ab7db5bbb7dce8fe7f1ec3e79ad870bfe7d1
Inputs: the frozen candidate .discovery/I-001/baselines/handoff/v001/ (07-execution-handoff.md, DEC-001, DEC-008, DEC-010, DEC-011, SRC-047, MANIFEST.md); the approved baselines it cites (requirements v011, design v003, delivery v001); the charter .discovery/_toolkit/roles/independent-challenger.md; .discovery/_toolkit/discovery-flow.md (readiness steps); .discovery/_toolkit/templates/initiative/REVIEW.md; CLAUDE.md; the initiative MANIFEST.md "Risks" rows (only to confirm which risks a human accepted); read-only reads of the execution repository /home/user/nakuru-poultry-platform at caa931d (local main and origin/main both point there). No earlier readiness review exists. The dispatch held no drafts, author reasoning or discussion summary.
Verdict: NOT READY
Residual-risks: none

## Findings

### F-001 - [high] Reader responses to visitors who are not signed in but still send a session cookie are not covered, and the existing code sets a cookie for them
- Where: 07-execution-handoff.md, TASK-001 (Outcome, In-scope, AC1, AC2), stop condition S1; TASK-004 AC2 and AC3
- Problem: Every cookie criterion tests only two cases: a request with no cookie at all, and a fully signed-in party. A third, common case is missing: a visitor who is not signed in but whose browser still sends a session cookie. At the base SHA this case sets a cookie. `config/settings/base.py` has `SESSION_SAVE_EVERY_REQUEST = True`. `apps/web/views.py` `signin` writes `signin_phone` and `signin_roles` into the session for anyone who types a phone number on the front page, before any sign-in. `apps/parties/middleware.py` calls `logout(request)` when a party's 12-hour idle limit, komy's 12-hour limit, a revocation or an ended party applies (SRC-047 claim 3 records this). So a visitor who started sign-in and stopped, or a helper whose session expired, gets a `Set-Cookie` header on every reader response: the session cookie is refreshed or deleted, and a session row is saved or deleted. FR-003 and NFR-003 require zero cookies "of any kind" for visitors who are not signed in. RISK-107 is marked `Residual: no`, so nobody has accepted a leak.
- Why it matters: The spike that is supposed to settle the slice's riskiest assumption (SPIKE-004) would pass without ever trying this case, so stop condition S1 would never fire. Fixing it means either changing shared session or middleware behaviour on the reader paths, which is a CON-001 and architecture question, or deciding that a cookie-deletion header or a refresh for a partial session does not count as "setting a cookie", which is a data-owner reading of FR-003. Either way the planner would have to make that call alone.
- Requested change: Add this case (a pending sign-in session, an expired or revoked party session, and a session cookie the server no longer knows) to TASK-001's cases and to TASK-004 AC2 and AC3, with the expected result stated. If any of these can only reach zero `Set-Cookie` headers by changing shared session or middleware behaviour, or if a deletion header is to be allowed, get the decision from the owning gate (data-owner and architect) and record it in the packet. Do not leave it to execution.

### F-002 - [high] The front page's section bar is hidden on phones and narrow tablets, so the "Learn" link the packet adds is not visible to most readers
- Where: 07-execution-handoff.md, TASK-005 (Outcome, In-scope, AC1), stop condition S4, Prohibited-paths ("every existing template ... other than ... the public front page's section bar")
- Problem: In `templates/web/landing.html` at the base SHA, the section bar (`<nav aria-label="Sections">` inside `.lp-top`) has `.lp-top nav{display:none}` and is shown only from 860 CSS pixels up (`@media (min-width:860px)`). Phones, and an Android tablet held upright (usually under 860 pixels), never show it. TASK-005 AC1 checks only that the link is in the HTML, so it passes while the link stays invisible to a reader on a phone. BR-001 and VER-013 ask that a visitor who is not signed in "can follow" the link. The menu tab reaches signed-in roles only, so for readers the front-page link is the only way in.
- Why it matters: The planner has two options and both are guesses. Either ship a link most Kenyan phone readers cannot see, which meets the criterion but misses the outcome, or change the bar's narrow-screen display rule. That second option also shows the four existing section links on phones, which changes the existing front page beyond "a Learn link" and may trigger S4. Which way to go is a product-owner decision about how far the CON-001 / Q-053 exception reaches.
- Requested change: Decide, at the right gate, whether the "Learn" link must be visible at phone and upright-tablet widths, and if so what change to the front page is allowed (for example, whether making the section bar or only the link visible on narrow screens falls within the exception). Then add a criterion with an exact screen width, or widths, at which the link must be visible and work.

### F-003 - [medium] No criterion checks access control on the approve action, and withdrawal is not checked for komy before the second factor
- Where: TASK-003 (AC1 to AC6); TASK-002 AC1; VER-003
- Problem: VER-003 requires that "writing, approving and withdrawing are possible only for komy's account after its second factor, and that every other role is refused". TASK-002 AC1 covers "every content back-office address", but it belongs to the task that runs before the approval and withdrawal addresses exist (Task order: TASK-002 then TASK-003). TASK-003 AC6 tests withdrawal by other roles and with no session, but not by komy before the authenticator step. No criterion tests the approval page or the approve POST with no session, as another role, or as komy before the authenticator step.
- Why it matters: The action that publishes to the public (RISK-015) has no tested access rule in this packet, and the tester has no criterion that would fail if it were open.
- Requested change: Give TASK-003 a criterion, or extend AC6, so that the approval page, the approve action and the withdraw action are each tried with no session, as each other role (with the refusal access-logged), and as komy before the second factor, with nothing approved, withdrawn or published.

### F-004 - [medium] No criterion checks that the approval page shows the content rule and the two limits in full
- Where: TASK-003 In-scope ("the tip content rule shown in full, word for word as the existing SMS tips approval shows it, together with the no-building-measurements limit and the no-group-buying-supplier limit"); AC1 to AC6; FR-005; RISK-001, RISK-002
- Problem: FR-005's statement, and the treatment of RISK-001 and RISK-002 that komy accepted, rest on komy seeing the rule and both limits at approval. The packet puts this in scope, but no criterion checks it. AC1 checks only the four confirmations, and AC3 checks only the supplier names.
- Why it matters: An approval page that leaves out the rule or a limit would pass every criterion, and the accepted risk treatment would be missing without anyone noticing.
- Requested change: Add a criterion with an observable output: the approval page, in both languages' previews, contains the existing content rule text exactly (the source is stated so the tester can compare it) and a no-building-measurements statement and a no-group-buying-supplier statement. Say whether the wording of the two limits is a delegated back-office label or a fixed wording komy approves.

### F-005 - [medium] "Supplier party that has not ended" is not defined well enough to build the supplier check without a business choice
- Where: TASK-003 Fixed-decisions (supplier check), AC3; FR-016 ("suppliers registered in group buying"); design v003 "Approval and publication"
- Problem: At the base SHA, `apps/parties/models.py` lets a party be of kind `supplier` and also hold role assignments (`supplier` among them) that can be inactive. It also has `suspended_at`, `ended_at` and `tombstoned_at`. The packet does not say whether "supplier" means the party kind, an active supplier role assignment, or either. It does not say whether a suspended supplier is checked. It does not say what happens to tombstoned parties or empty names (an empty contact name matched by substring would refuse every item).
- Why it matters: Who counts as "registered in group buying" is a product-owner rule (FR-016, BR-006). A planner choosing between the kind and the role could leave out a real supplier or refuse valid content. AC3 does not tell the choices apart.
- Requested change: State which parties the check reads (kind, role and its active flag, suspended, tombstoned) and that empty names are ignored. Add AC3 examples for each case that matters, such as a suspended supplier, a party with only an inactive supplier role, and one with an empty contact name.

### F-006 - [medium] The privacy note promises 7-day log deletion on public pages from a release that does not yet deliver it
- Where: TASK-004 AC4; Rollout ("public on every copy, production included, from the release that carries this task"); delivery v001 SLICE-001 Not-applicable (CON-006 "this slice writes no client address on purpose"); RISK-102, RISK-013
- Problem: TASK-004 AC4 requires the note to state that "our own logs may keep internet addresses for up to 7 days". Under DEC-011 the pages are public on every copy, production included, from this release. The time limit on logs (ADR-005) only arrives with SLICE-002. At the base SHA the settings say application logs are "Kept 14 days by the host", and RISK-102 records that Caddy and gunicorn error output can carry client addresses even with no access log. So the public note would state something that is not yet true on any copy running this release. The packet names no residual risk and no owner for this gap.
- Why it matters: A false privacy statement on public pages is a data-owner matter. The packet says "No new residual risk is introduced by this packet", which this case contradicts.
- Requested change: Either require that this release reaches no internet-reachable copy before SLICE-002's retention is in place on it, or record the gap as a named residual risk with the data-owner as acceptance owner (verdict then READY WITH ACCEPTED RISKS once a human accepts it), or have the owning gate change what the note says until SLICE-002. The packet must say which.

### F-007 - [low] "Answers like a missing address" has no stated reference response, and it is unclear whether that response is a reader page
- Where: TASK-004 In-scope ("the missing-address response ... in the reader layout"), AC1, AC2, AC4, AC6; TASK-003 AC5(b), AC6
- Problem: The base SHA has no `404.html` and no `handler404`, so an unknown address anywhere on the site gets Django's default "Not Found" body. The packet also puts a missing-address response "in the reader layout" in scope. AC2 lists that response among the reader addresses, and AC4 and AC6 say "every reader page" must carry the privacy-note link and exactly one group-buying link. If the reader layout is used for unpublished items but an unmatched address under `/learn/` falls through to Django's default, the two responses differ and AC1's "same status and same body" cannot hold for both. If the default page is the reference, AC4 and AC6 fail for it.
- Why it matters: The tester and the builder can read AC1, AC4 and AC6 differently. This is small, but it is in the publish/withdraw oracle.
- Requested change: Name the reference response: for example, every address under `/learn/sw/` and `/learn/en/` that is not a published page, whether matched or not, returns one reader-layout 404. Say whether it carries the privacy-note, language-switch and group-buying links.

### F-008 - [low] Weight at approval and weight at first load are not tied together, but TASK-006 AC1 uses an article at the approval limit
- Where: TASK-003 Delegated-choices ("how page weight is computed (rendered reader page per language, layout included)"), AC4; TASK-006 AC1 ("all subresources included", fixture "one article at the approval weight limit"); VER-102 ("HTML plus pictures, per language")
- Problem: Approval measures the rendered page. TASK-006 measures first-load transferred bytes with every subresource included (for example a stylesheet file, if the reader layout uses one, or the browser's automatic favicon request). TASK-006 also uses an article at exactly the approval limit. If the reader layout loads any subresource, that article fails TASK-006 AC1 by construction. The packet does not say whether the reader layout may load subresources or whether the approval figure must include them.
- Why it matters: It could produce a failure that is no defect, or tempt someone to loosen one of the two measures.
- Requested change: State that the approval figure includes every subresource the reader layout loads (or that the reader layout loads none), and how a favicon request is treated in TASK-006's measure.

### F-009 - [low] Smaller consistency points
- Where: TASK-001 In-scope vs AC2; TASK-004 AC3; "Repository and base" and Clean-tree-policy
- Problem: (a) TASK-001 In-scope captures headers for komy, but AC2 lists only helper, supplier and pickup agrovet. (b) TASK-004 AC3's scan of every text column cannot see values inside Django's encoded `session_data`, so a value written into a session would pass the scan. The criterion's "no row changed except the last-seen update" needs the session contents compared after decoding. (c) The packet says the clone's local `main` is the stale d2baaef and that the clone's HEAD is on branch ccr-647dda21-ltic1h. At review time `.git/HEAD` is `ref: refs/heads/main` and `refs/heads/main` is caa931d (equal to Base-sha), so the table and the "must not be used" sentence no longer describe the clone. Base-sha itself is unaffected.
- Why it matters: (a) and (b) leave gaps in what the tester checks. (c) could mislead a reader of the packet about the base, although the SHA is correct.
- Requested change: Add komy to TASK-001 AC2. Make TASK-004 AC3 compare decoded session contents. Bring the repository table in line with the clone's current refs when the packet is re-frozen.

## Closure of earlier findings
> One row per finding from every earlier pass. Closure is exactly one of fixed,
> withdrawn, disputed (the note answers the author's reason) or accepted-risk
> (the note cites the RISK-NNN a human accepted with pex.sh risk accept).

| Finding | Pass | Closure | Note |
| --- | --- | --- | --- |
