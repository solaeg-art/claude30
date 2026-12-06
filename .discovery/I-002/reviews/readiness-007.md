# Review - readiness pass 007

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: readiness
Pass: 007
Reviewer-role: independent-challenger
Fresh-context: yes
Candidate: baselines/handoff/v007
Candidate-hash: sha256:8354db9c124b61ea31cc50de944b1484dc3c189ba0817c225fbc0a2221d64a26
Inputs: .discovery/I-002/baselines/handoff/v007/ (MANIFEST.md; artifacts/07-execution-handoff.md read in full; artifacts/decisions/DEC-002.md and DEC-008.md read; the other DEC files listed only). Charter .discovery/_toolkit/roles/independent-challenger.md; template .discovery/_toolkit/templates/initiative/REVIEW.md; CLAUDE.md; .discovery/pex.config. Earlier passes reviews/readiness-005.md and readiness-006.md read in full (readiness-006's closure table carries F-001 to F-016, and it raised F-017 and F-018). One parent-baseline file the packet cites as a fixed decision was read to check the packet against it: .discovery/I-002/baselines/design/v002/artifacts/adr/ADR-015.md. The execution clone /home/user/nakuru-poultry-platform was read with file reads only (no shell): .git/HEAD is refs/heads/main; refs/heads/main and refs/remotes/origin/main are both 7d076b3f88de15704e8e3352cf4dde0948ad658b; 52 files under tests/; the frozen set has 169 ids per language (113 + 56); tests/test_numreader_score.py, tests/test_content_learn_links.py, tests/test_content_reader_cookies.py, templates/web/landing.html, templates/web/_nav.html, apps/content/views.py, apps/parties/middleware.py, apps/core/jobs.py, config/settings/base.py and the config/ URL files read. Not checked here: the aggregate hash (no shell; it matches the dispatch), `git ls-remote`, `git diff 92c84b4 7d076b3`, and the CI run logs. No drafts or author reasoning were used. The dispatch contained none.
Verdict: NOT READY
Residual-risks: none (verdict is NOT READY). For the later human decision, the packet names RISK-001, -002, -003, -004, -005, -007, -008, -010, -011, -012, -013, -014, -201, -203, -206, -208, the TASK-010 exposure in prose, and RISK-214 (Q-097). komy (risk-owner) is the acceptance owner for all of them.

This packet is new: it replaces SLICE-001's tasks with SLICE-002 (TASK-004 to TASK-010).

Checks that hold:
- Repository, Target-branch and Base-sha 7d076b3 are present. The clone's HEAD, local main and origin/main all equal Base-sha.
- The tests/ count (52) and the frozen-set counts (113 + 56 per language) match the clone.
- config/urls_hosted_staging.py and urls_demo.py include config.urls, so the planner routes reach the hosted copy without touching those files.
- base.py builds DATABASES in database_settings(), which every other settings module calls. So the planner alias can be added in base.py alone, as Prohibited-paths (1) says.
- The heartbeat rule in apps/core/jobs.py (interval plus 2 hours) gives TASK-008 AC3's 3 hours for an hourly job.
- The blocking-questions list is empty. Q-103, Q-102, Q-101 and Q-100 are each cited with a user-turn receipt.
- Every task has 6 or 7 criteria and traces to SLICE-002, its FR/NFR/RISK/ADR ids and VER ids. Every criterion names its environment, fixtures, tolerance, method and evidence owner.
- No source file or estimate is prescribed beyond what ADR-015 makes contractual. Out-of-scope work is explicit per task and slice-wide.
- TASK-010 is fenced behind a refresh and re-authorization (S7).
- F-017 and F-018 are fixed.

Two of the findings below make the contract unsatisfiable or self-contradictory at Base-sha. A planner would hit a stop condition on the first attempt, or would have to choose between a fixed decision and a criterion. That is the invention Gate 6 exists to prevent.

## Findings

### F-019 - [high] The "Farm planner" link cannot be added to the section bar with added lines only: the whole bar, I-001's Learn link included, is one physical line
- Where: 07-execution-handoff.md TASK-009 AC1 ("`git diff <Base-sha>` of templates/web/landing.html and templates/web/_nav.html shows added lines only"; tolerance "zero removed or changed lines in the two templates"), TASK-009 Fixed-decisions (ADR-015 "own lines only"), S4 ("the link or tab cannot be added without editing an I-001 line"), Prohibited-paths (1); repository templates/web/landing.html line 136 at Base-sha: `<nav aria-label="Sections"><a href="#how">How it works</a>...<a class="lp-learn" href="/learn/sw/">Learn</a></nav>`.
- Problem: The four section links, I-001's Learn link and the closing `</nav>` all sit on line 136. AC1 requires "Farm planner" inside the section bar, after "Learn". Any anchor or `{% if %}` placed there changes line 136, which is an I-001 line, and git diff reports it as one line removed and one added. So AC1's tolerance cannot be met, and S4 fires on the first attempt. The only alternative is a link placed outside `<nav aria-label="Sections">`, which is then not "in the section bar" as ADR-015 and AC1 require. The packet read landing.html at Base-sha (Q-095 facts) but did not record this. _nav.html is fine: each entry has its own line, so lines can be inserted.
- Why it matters: TASK-009 is certain to stop and return to planning, or the builder must decide on his own what "own lines" means for a shared physical line, or where the link goes. Either way he reinterprets ADR-015, an architecture decision komy approved.
- Requested change: Before re-freeze, get a human decision on the reading of ADR-015 for line 136 (komy as architect, through the lead, with a receipt). Options include: splitting or extending the line while I-001's characters stay byte-identical, with the AC1 diff check restated to match; or a placement the ADR allows. Then make TASK-009 AC1, S4 and Prohibited-paths (1) say exactly what diff is acceptable for landing.html.

### F-020 - [medium] TASK-005 AC4's cookie oracle cannot be met without reading the session or request.user, which the packet's fixed decision forbids
- Where: 07-execution-handoff.md TASK-005 AC4 ("the same Set-Cookie result that GET /learn/sw/ gives for that state at Base-sha", including half-finished sign-in and signed-in parties); "Slice-wide fixed decisions" DEC-002 and ADR-001 ("public planner views never read `request.user`, the session or the account"); repository apps/content/views.py `_respond` (`if request.user.is_authenticated: ... request.session = _FrozenSession(request.session)`) and tests/test_content_reader_cookies.py HOME_BASELINE (half-finished sign-in carries a live, non-empty session).
- Problem: The Learn root reaches its result by reading `request.user.is_authenticated` and replacing the session for visitors who are not signed in. Signed-in parties get the session refresh cookie. A half-finished sign-in gets none, although its session is also non-empty and SESSION_SAVE_EVERY_REQUEST is on. A planner view that never looks at request.user or the session cannot tell these two states apart. It either emits a cookie for the half-finished sign-in or suppresses the refresh for signed-in parties, and both fail "exact equality per state".
- Why it matters: The builder must choose between breaking a carried fixed decision (copy Learn's check) and failing AC4. Or he decides himself that a cookie-handling check "is not reading request.user". That is an architecture call, not a delegated choice.
- Requested change: State which wins. For example: record (as a human decision, or by citing ADR-001's exact wording if it already allows it) that response-phase cookie handling may test only whether the visitor is signed in, as Learn does, with no other read. Or restate AC4's expected result for signed-in parties and the half-finished sign-in.

### F-021 - [low] TASK-008 AC5 names the local-memory email backend for a run against a separately running gunicorn process, where no outside script can read that outbox
- Where: 07-execution-handoff.md TASK-008 AC5 ("ADMINS set to a made-up address and the local-memory email backend ... every captured email ... searched"; environment "local copy started from the unchanged compose web command").
- Problem: Django's local-memory backend keeps emails only in the memory of the worker that sent them. A scripted run outside that process has no way to capture them. Setting ADMINS on that copy also needs a settings module, and every existing one except base.py is byte-identical. A new local-only module would do. That route is delegated, but the packet does not say so.
- Why it matters: The tester must change the method (backend or place) to get any evidence, and "zero matches in every email" could be reported over an outbox that was never read.
- Requested change: Name a backend whose output the run can capture (console, which lands in the searched log, or file), or split the email case into an in-process test under test settings. Say that a new local-only settings file is allowed for ADMINS.

## Closure of earlier findings
> One row per finding from every earlier pass. Closure is exactly one of fixed,
> withdrawn, disputed (the note answers the author's reason) or accepted-risk
> (the note cites the RISK-NNN a human accepted with pex.sh risk accept).

| Finding | Pass | Closure | Note |
| --- | --- | --- | --- |
| F-001 | 001 | fixed | Fixed in earlier versions. TASK-001 belongs to SLICE-001, which is recorded done. v007 does not carry it; v006 keeps the record. |
| F-002 | 001 | fixed | Fixed earlier. SLICE-001 matter, not carried. The thread values return in TASK-009 AC6 and TASK-010 through the environment only, compose unchanged, and app.env gets new entries only. |
| F-003 | 001 | fixed | Fixed earlier. The remaining reader gap is now closed by TASK-004 forms (1) to (5), with what is left under RISK-003. |
| F-004 | 001 | fixed | Fixed earlier. TASK-010 carries the same client-side timing, hold window and attempt rule, and never relaxes the 2.0-second limit. |
| F-005 | 001 | fixed | Fixed earlier. The SLICE-001 waiting address does not come back (Q-089). The new TASK-010 exposure is named in prose with komy as owner. |
| F-006 | 001 | fixed | Fixed earlier. TASK-009 AC5 compares the 462 Base-sha test ids across two runs, with nothing skipped or deselected. |
| F-007 | 001 | fixed | Fixed earlier. SLICE-001 matter, not carried. |
| F-008 | 001 | fixed | Fixed earlier. The same put-back discipline is in TASK-010 AC1 and AC6. |
| F-009 | 001 | fixed | Fixed earlier. Carried into TASK-004 AC6: confirmation before the re-score, never by the builder. |
| F-010 | 002 | fixed | Fixed earlier. S10 still routes a threaded-run failure to komy. |
| F-011 | 003 | fixed | Fixed earlier. SLICE-001 matter, not carried. |
| F-012 | 003 | fixed | Fixed earlier. SLICE-001 matter, not carried. |
| F-013 | 004 | fixed | Fixed earlier. Under v007 the Q-096 re-run is explicitly not carried. S3 states that no re-run rule applies, with the reason (pull request 13 removed the cause). |
| F-014 | 004 | fixed | Still holds. RISK-214 is named in prose with komy as acceptance owner and cites Q-097. |
| F-015 | 005 | withdrawn | Moot, as readiness-006 recorded. Unchanged. |
| F-016 | 005 | withdrawn | Superseded by F-017, as readiness-006 recorded. |
| F-017 | 006 | fixed | The header now cites the 2026-12-04T18:36:23Z transition row. It also states that Profile-rationale still shows the fail-closed wording and that the lead tells komy so at approval. |
| F-018 | 006 | fixed | The header says only the tasks of this packet are to be planned and run. Task order no longer mentions TASK-001 to TASK-003. |
