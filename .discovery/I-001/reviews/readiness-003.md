# Review - readiness pass 003

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: readiness
Pass: 003
Reviewer-role: independent-challenger
Fresh-context: yes
Candidate: baselines/handoff/v003
Candidate-hash: sha256:0f1f9e6387fcdf9b719833b988ec3d1f1565c18e5167ea369a7bc3928bdb5925
Inputs: the frozen candidate .discovery/I-001/baselines/handoff/v003/ (MANIFEST.md, artifacts/07-execution-handoff.md; the DEC-001, DEC-008, DEC-010, DEC-011 and SRC-047 files were listed but not needed for any judgment); the charter .discovery/_toolkit/roles/independent-challenger.md; .discovery/_toolkit/templates/initiative/REVIEW.md; CLAUDE.md; .discovery/pex.config; the earlier reviews reviews/readiness-001.md and reviews/readiness-002.md. Read-only reads of the execution repository /home/user/nakuru-poultry-platform, as in the earlier passes, to check the packet's claims about the base: `.git/HEAD` (`ref: refs/heads/main`), `.git/refs/heads/main` and `.git/refs/remotes/origin/main` (both f0443299d8a8e972d9ce48410899fe5c941e9dba = Base-sha), `.git/refs/heads/t-001-reader-cookie-spike` (c27e43b70499f453e022b2a44be752319aac9ed0), config/urls.py, apps/web/urls.py, apps/content/urls.py, apps/content/views.py, templates/content/reader_layout.html, tests/test_content_reader_cookies.py. No git command was run (no shell): the file-tree equality and the six-path diff that the packet reports were not re-run by this reviewer. The dispatch held no drafts, author reasoning or discussion summary.
Verdict: READY
Residual-risks: none

## Findings

### F-011 - [low] TASK-005 AC3's "no existing test changed" check cannot see a change to TASK-001's test file
- Where: 07-execution-handoff.md, TASK-005 AC3; Prohibited-paths (first item); "Existing tests"; stop condition S3
- Problem: The packet now says every file under `tests/` at Base-sha stays byte-identical, and that this includes TASK-001's `tests/test_content_reader_cookies.py`. But AC3 checks this with `git diff --diff-filter=MDR --name-only caa931d... HEAD -- tests/`. That file did not exist at caa931d. Against caa931d, an edited version of it still shows as "A" (added), and the M/D/R filter drops "A". So the criterion stays empty even if the file were weakened or removed and re-added. AC4 also compares against caa931d, so the reviewer sees the file as new and has no view of whether it changed from Base-sha.
- Why it matters: This file is the recorded evidence that SPIKE-004 / RISK-107 passed. The rule protecting it is clear, so the planner does not have to make any decision, and TASK-004 AC2 and AC3 test every reader address again in all the leftover-session states. The coverage of RISK-107 does not depend on this file. The only gap is that the tester has no criterion that would fail if the rule were broken. This does not block.
- Requested change: At the next packet refresh, or as a note in TASK-005's evidence, also compare `tests/` against Base-sha (f0443299d8a8e972d9ce48410899fe5c941e9dba) with the same M/D/R filter, so that a change to any test that exists at Base-sha, TASK-001's included, shows in the listing.

### F-012 - [low] Carried forward from F-010: reader addresses typed without the final slash are still not named
- Where: 07-execution-handoff.md, TASK-004 In-scope (reader missing-address response, "addresses outside the two roots ... stay exactly as at Base-sha"), TASK-004 AC2
- Problem: Pass 002 asked that the packet say plainly, at the next refresh, that the redirects to the slashed address (for example `/learn/sw` to `/learn/sw/`) are not reader responses and behave as at Base-sha. v003 is that refresh, and it does not say this anywhere (no mention of the final slash or APPEND_SLASH). TASK-001's code does not change the reasoning. Its reader view runs only for the two routes it lists, so a request without the slash never reaches it. The shared code answers instead, with the session refresh or deletion headers that F-010 described.
- Why it matters: As in F-010, the planner can follow the packet without making a business decision. A tester could still ask whether FR-003's "zero cookies" covers a hand-typed address without the slash.
- Requested change: Same as F-010: name the redirects without the slash as outside the reader rules, either in the packet at its next refresh or in TASK-004's evidence. If the data-owner wants them covered, that needs a decision at the right gate (CON-001). No change is needed before handoff approval.

## Readiness checks (summary)
- What changed from v002: Base-sha moved from caa931d to f044329, the merge of TASK-001's work. "Repository and base", Clean-tree-policy, Prohibited-paths, "Existing tests", Task order and the new section "Executed work since the first base" were updated. No criterion of TASK-002 to TASK-006 was weakened. TASK-001's text is kept as the contract it was built against.
- The repository claims match the clone: HEAD is `ref: refs/heads/main`, and local main and origin/main are both f044329. The spike branch is at c27e43b. The files under apps/content/, templates/content/ and tests/ that the packet names are all present. config/urls.py has exactly one routing line added (`path("learn/", include("apps.content.urls"))`), placed before `path("", include("apps.web.urls"))`. Small wording point, not a finding: the packet calls that second entry "the existing catch-all", but it is not one, because apps/web/urls.py has no wildcard route. So an address under /learn/ that matches nothing still gets the platform's default 404 until TASK-004 adds its own reader missing-address response, which TASK-004's In-scope already requires.
- Moving the base keeps the approved meaning. The CON-001 comparisons (TASK-005 AC3 and AC4, S4) still use caa931d by full SHA. apps/content/ and templates/content/ stay open to the later tasks. config/urls.py stays limited to the routing entries the module needs. Only the MIDDLEWARE list and the SESSION_ and CSRF_ settings stay prohibited, so adding the app to INSTALLED_APPS in TASK-002 is allowed.
- TASK-001's test file, which is now kept unchanged, does not block anything the later tasks must do. It asserts 200 at both roots, zero Set-Cookie headers for visitors who are not signed in, only the session cookie for signed-in visitors, no form, input, token or `<script`, no new log rows, and no session-row change in states (a) and (f). TASK-004's criteria and ADR-001 already require all of these. The root must keep returning 200, which TASK-005 AC1 and the "kept" answer also require. If a later design of the root broke this, S3 applies.
- The reviewer notes the packet carries forward (F-2, F-5, F-6, F-8, F-11) are presented as notes for the planner, not new criteria. None of them leaves the planner a business or architecture decision. F-2 (the stand-in session object is not a mapping) matters only if reader code writes to the session, which ADR-001 forbids.
- Every criterion still names an input, an observable output, an environment, fixtures, a tolerance, a method and an evidence owner. The tasks have 3, 3, 7, 7, 7 and 4 criteria. Blocking questions: none. The open non-blocking questions are each tied to a stated behaviour. The residual risks linked to this slice are the ones pass 002 found accepted by komy. RISK-107 is not treated as accepted. No new residual risk is added, and the acceptance owner for anything found during execution is komy (risk-owner). No source file is prescribed and no estimate is given.

## Closure of earlier findings
> One row per finding from every earlier pass. Closure is exactly one of fixed,
> withdrawn, disputed (the note answers the author's reason) or accepted-risk
> (the note cites the RISK-NNN a human accepted with pex.sh risk accept).

| Finding | Pass | Closure | Note |
| --- | --- | --- | --- |
| F-001 | 001 | fixed | Closed as fixed in pass 002. v003 keeps TASK-001 AC3, TASK-004 AC2 and AC3, and S1 unchanged. TASK-001 is done with result "yes": zero Set-Cookie headers in all six leftover-session states, using code in the new module only. In the clone, the view drops cookie headers and freezes the session only for visitors who are not signed in. |
| F-002 | 001 | fixed | Closed as fixed in pass 002. TASK-005 In-scope, AC7 and S4 are unchanged in v003. |
| F-003 | 001 | fixed | Closed as fixed in pass 002. TASK-003 AC6 is unchanged in v003. |
| F-004 | 001 | fixed | Closed as fixed in pass 002. TASK-003 AC7 is unchanged. The packet says the content rule text reads the same at caa931d and at Base-sha, because apps/academy/ is not among the six changed paths. |
| F-005 | 001 | fixed | Closed as fixed in pass 002. TASK-003 Fixed-decisions and AC3 are unchanged in v003. |
| F-006 | 001 | fixed | Closed as fixed in pass 002. The Q-080 (a) release rule is still in TASK-004 Rollout, Task order and TASK-006. |
| F-007 | 001 | fixed | Closed as fixed in pass 002. TASK-004 In-scope and AC1 are unchanged in v003. |
| F-008 | 001 | fixed | Closed as fixed in pass 002. TASK-004 In-scope, TASK-003 Delegated-choices and TASK-006 AC1 are unchanged. The probe layout in the clone loads no further file. |
| F-009 | 001 | fixed | Closed as fixed in pass 002. For (c), the repository table now describes the moved base, and it matches the clone's refs as read in this pass. |
| F-010 | 002 | withdrawn | Not addressed in v003. Withdrawn here only so it can be re-raised unchanged as F-012 against this candidate, where it stays open at low severity and does not block. |
