# Review - readiness pass 002

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: readiness
Pass: 002
Reviewer-role: independent-challenger
Fresh-context: yes
Candidate: baselines/handoff/v002
Candidate-hash: sha256:ba9b1fd432f9f817d54f71108e12a857deddb25a3d7c40786e70ba08617cb4d6
Inputs: the frozen candidate .discovery/I-001/baselines/handoff/v002/ (07-execution-handoff.md, DEC-001, DEC-008, DEC-010, DEC-011, SRC-047, MANIFEST.md); the approved design v003 artifacts it cites (searched only for SPIKE-004 and ADR-001 wording); the charter .discovery/_toolkit/roles/independent-challenger.md; .discovery/_toolkit/discovery-flow.md (readiness steps); .discovery/_toolkit/templates/initiative/REVIEW.md; CLAUDE.md; the earlier review reviews/readiness-001.md; the initiative MANIFEST.md, read only for the Questions rows Q-076..Q-080 and the Risks rows (to confirm which answers and risk acceptances a human recorded); read-only reads of /home/user/nakuru-poultry-platform (`.git/HEAD` is `ref: refs/heads/main`, `refs/heads/main` is caa931d839459d1e98657627053669b0752766c0 = Base-sha; files read: config/settings/base.py, apps/parties/middleware.py, apps/parties/models.py, apps/web/views.py, apps/academy/services.py, apps/core/policy.py header, apps/privacy/retention.py and apps/ledger/replay.py tombstone code, templates/web/landing.html, templates/web/_nav.html, templates/web/base.html). The dispatch held no drafts or author reasoning. The MANIFEST "Latest-handoff" line carries a one-line lead summary ("readiness-001 findings addressed"); it was not used for any judgment.
Verdict: READY
Residual-risks: none

## Findings

### F-010 - [low] Reader addresses typed without the trailing slash are answered by the shared redirect, outside the cookie criteria
- Where: 07-execution-handoff.md, TASK-004 In-scope (reader missing-address response: "addresses outside the two roots ... stay exactly as at Base-sha"), TASK-004 AC2, TASK-001 AC3
- Problem: At Base-sha, `CommonMiddleware` is in the MIDDLEWARE list and `APPEND_SLASH` keeps its default (on). A request to `/learn/sw` or `/learn/en/<item>` without the final slash matches no address, so no reader view runs. The shared code answers with a permanent redirect to the slashed address. On that redirect the existing session handling still runs. A visitor with a half-finished sign-in gets the session cookie refreshed (`SESSION_SAVE_EVERY_REQUEST = True`). A visitor whose session has expired, been revoked or ended gets a header deleting it (`SessionPolicyMiddleware` calls `logout`). The packet's wording ("addresses outside the two roots ... stay exactly as at Base-sha") puts these redirects outside the reader rules by implication, but it does not name them. AC2's "every reader address" list does not include them either.
- Why it matters: It is a small gap. The "Learn" link and the menu tab point at `/learn/sw/` with the slash, and a redirect is not a reader page. The planner can follow the packet as written without making a business decision, so this does not block. A tester might still ask whether a hand-typed address that leaves out the slash is covered by FR-003's "zero cookies".
- Requested change: At the next packet refresh, or as a note in TASK-004's evidence, say plainly that the no-slash redirects are not reader responses and behave as at Base-sha. If the data-owner wants them covered too, that needs a decision at the right gate, because it would touch shared middleware behaviour (CON-001). No change is needed before handoff approval.

## Readiness checks (summary)
- Every criterion names an input, an observable output, an environment, fixtures, a tolerance, a method and an evidence owner. Tasks have 3, 3, 7, 7, 7 and 4 criteria. Each task lists its slice, requirements and VER ids.
- Blocking questions: none. Q-076..Q-080 are recorded in MANIFEST.md as answered by komy, and the packet carries each answer into the task text it changes. The open non-blocking questions (Q-017, Q-018, Q-027, Q-037, Q-050, Q-051) are each tied to a stated behaviour, so none of them leaves a decision to the planner.
- Repository, target branch and Base-sha are present and match the clone. Prohibited paths, the build and test limits, the stop conditions S1 to S9 and the "Existing tests: none may change" rule are explicit. No source file is prescribed and no estimate is given.
- Residual risks linked to the slice (RISK-001, 002, 003, 006, 007, 008, 015, 109) are each recorded as accepted by komy in MANIFEST.md. RISK-107 is not treated as accepted: S1 still applies. Under Q-080 (a), the packet adds no new residual risk. The acceptance owner for anything found during execution is named: komy (risk-owner).
- The platform code supports the packet's claims about the base: the session settings, the logout in the session policy middleware, the session write in the sign-in step, the section bar's 860-pixel rule, the `CONTENT_RULE` text, the Party and RoleAssignment fields, the tombstone emptying the contact name, the policy module header quoted in S2, and every role having an entry in `_nav.html`.

## Closure of earlier findings
> One row per finding from every earlier pass. Closure is exactly one of fixed,
> withdrawn, disputed (the note answers the author's reason) or accepted-risk
> (the note cites the RISK-NNN a human accepted with pex.sh risk accept).

| Finding | Pass | Closure | Note |
| --- | --- | --- | --- |
| F-001 | 001 | fixed | TASK-001 now has AC3 covering six states for a visitor who is not signed in but still sends a session cookie: a half-finished sign-in, an idle helper, komy past the limit, a revoked session, an ended party and an unknown cookie. A cookie-deletion or refresh header fails the criterion. The same states are carried into TASK-004 AC2 and AC3. The packet takes the strict reading of FR-003, so no data-owner relaxation is needed. The approach is limited to the new reader code, with the MIDDLEWARE list, SESSION_/CSRF_ settings, apps/parties/ and the existing views prohibited. If that approach fails, S1 stops the work and returns it to Gate 4 with three options already named for komy. At Base-sha nothing listens for the logout signal (no `user_logged_out` receiver in apps/), so AC3's "no new log rows" is consistent with the existing logout in cases (b) to (e). |
| F-002 | 001 | fixed | Q-078 (a) is answered by komy in MANIFEST.md. TASK-005 In-scope, Outcome and AC7 require the "Learn" link to be visible and tappable at 360, 600, 800 and 1280 CSS pixels. The four existing links must stay hidden below 860 pixels and unchanged above it. S4 states how far the exception reaches. komy repeats the 800-pixel case on the tablet. |
| F-003 | 001 | fixed | TASK-003 AC6 now tries the approval page, the approve action and the withdraw action with no session, as each other role (with the refusal access-logged), and as komy before the second factor. In every case nothing is approved, withdrawn or published. In-scope lists komy-only access to all three. |
| F-004 | 001 | fixed | TASK-003 AC7 compares the approval page's rule text character for character with the quoted `CONTENT_RULE`, which matches apps/academy/services.py at Base-sha. It also requires both limit statements and both language previews. Delegated-choices says the two limit wordings are back-office labels and states what each must contain. |
| F-005 | 001 | fixed | Q-079 (a) is answered in MANIFEST.md. TASK-003 Fixed-decisions defines who counts as a supplier: kind "supplier" or any supplier role assignment, active or not. Ended parties are not checked. Suspended parties are checked. Tombstoned parties are checked by organisation name. Empty names are skipped. AC3 has a fixture for each case. The fields named exist in apps/parties/models.py, and the retention code does empty the contact name when it tombstones a party. |
| F-006 | 001 | fixed | Q-080 (a) is answered in MANIFEST.md. TASK-004 Rollout, Task order and TASK-006 now say that no internet-reachable copy, production or hosted staging, runs this release before SLICE-002's 7-day deletion is working on that same copy. komy's tablet run waits for such a copy. The release notes must name the copies. "No new residual risk" is now consistent with the packet. |
| F-007 | 001 | fixed | TASK-004 In-scope and AC1 define one reader-layout 404 per language, byte-identical for every non-published address under each root, whether or not its shape matches. It carries the privacy-note, language-switch (to the other root) and group-buying links. Addresses outside the roots stay as at Base-sha, and no site-wide not-found page is added. |
| F-008 | 001 | fixed | TASK-004 In-scope says the reader layout makes the browser fetch nothing else on first load, including no automatic icon request. TASK-003 Delegated-choices ties the approval figure to the page plus anything it fetches, which in this slice is the page alone. TASK-006 AC1 fails any page that causes a second request, and its delegated measure counts an icon request. |
| F-009 | 001 | fixed | (a) komy, before and after the second factor, is in TASK-001 AC2. (b) TASK-004 AC3 compares session contents decoded before and after, and scans the decoded contents. (c) The repository table now matches the clone: HEAD is `ref: refs/heads/main` at caa931d, and the session branch is at 315ec4d, not checked out. |
