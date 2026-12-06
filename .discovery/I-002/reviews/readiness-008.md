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
Candidate-hash: sha256:b3ed08b57dc90a2fe35415d094603e6f17ff22d3415296d28d4c81b98464f5c0
Inputs: .discovery/I-002/baselines/handoff/v008/ (MANIFEST.md; artifacts/07-execution-handoff.md read in full; the DEC files listed only). Charter .discovery/_toolkit/roles/independent-challenger.md; template .discovery/_toolkit/templates/initiative/REVIEW.md; CLAUDE.md; .discovery/pex.config. Earlier pass reviews/readiness-007.md read in full. Its closure table carries F-001 to F-018, and it raised F-019 to F-021. In the initiative MANIFEST.md I read only the question rows Q-103, Q-104 and Q-105 and the transition rows, to confirm the receipts the packet cites. The execution clone /home/user/nakuru-poultry-platform was read with file reads only (no shell): templates/web/landing.html lines 130-141; config/settings/base.py (MIDDLEWARE, session settings, LOGGING, DEBUG); the EMAIL_/DEBUG/ADMINS lines of every config/settings module; apps/parties/middleware.py; apps/content/views.py (_FrozenSession, _respond, the cookieless response classes); apps/web/context.py; tests/test_content_reader_cookies.py (visitor states); deploy/server/compose.yaml (web command, env_file). Not checked here: the aggregate hash (no shell; it matches the dispatch and MANIFEST.md line 18), `git ls-remote`, and the CI run logs. The dispatch contained no drafts or author reasoning, and none were used.
Verdict: READY WITH ACCEPTED RISKS
Residual-risks: RISK-001, RISK-002, RISK-003, RISK-004, RISK-005, RISK-007, RISK-008, RISK-010, RISK-011, RISK-012, RISK-013, RISK-014, RISK-201, RISK-203, RISK-206, RISK-208

## Residual risks named for the human decision

- The ids in the `Residual-risks:` header are the MANIFEST "Risks" entries the packet links to SLICE-002.
- RISK-214 is named only in prose in the packet. `sensitive_workflows=enabled` was set without the toolkit's live acceptance run. komy accepted it as Q-097. It has no MANIFEST "Risks" entry, so it is listed here rather than in the header.
- The TASK-010 exposure is also named only in prose and has no RISK entry. During the sitting, the planner is switched on on the internet-reachable hosted test copy, so a stranger could enter real answers. If komy wants it recorded as a risk entry, the lead records it before approval.
- komy (risk-owner, and data-owner for the TASK-010 exposure) is the acceptance owner for every item above. This verdict only names them; a human accepts them.
- The lead also tells komy that MANIFEST "Profile-rationale" still shows the fail-closed wording, as the packet header says.

## What v008 changed, checked against the repository

- F-019 (line 136). The clone shows landing.html line 136 as the packet describes it: `<nav aria-label="Sections">`, four section links, I-001's `lp-learn` link and `</nav>`, all on one line. komy's answer to Q-104 has a receipt (user-turn:2026-12-06/Edit the line, keep Learn intact (Recommended)). Prohibited-paths (1), S4, TASK-009 Out-of-scope and AC1 now all state the same rule: one insertion just before `</nav>`, no line break, and Base-sha's line 136 comes back byte for byte when the inserted text is deleted. The check is mechanical. _nav.html stays added-lines-only.
  - Feasibility: the link must appear only when the switch is on. The landing view and base.py's TEMPLATES may not change, so the switch has to reach the template through the planner's own template tags, loaded inside the insertion. That fits "how the switch is read" and "how the link, rule and tab lines are written", which are delegated. No decision is left to invent.
- F-020 (cookies). komy's answer to Q-105 has a receipt. TASK-005 AC4 now expects zero Set-Cookie headers for every visitor state and no read of `request.user` or the session's contents. The packet records the consequence (no session refresh on a planner visit) as accepted with the answer.
  - Feasibility: the existing SessionPolicyMiddleware writes `SESSION_LAST_SEEN` for signed-in visitors and logs out expired ones before any view runs. On "/" this produces session and CSRF cookies (HOME_BASELINE). A planner view can still emit none without looking at identity. It can apply, unconditionally, the platform's existing pattern in apps/content/views.py (a frozen session stand-in plus a response class that writes no cookie). No new middleware is needed, so base.py's MIDDLEWARE stays untouched, as Prohibited-paths requires.
- F-021 (email). TASK-008 AC5 now names Django's file-based backend. It allows one new local-only settings module whose content is fixed. Its invalid-run guard is that at least one collected file must be the forced error's report.
  - Feasibility: base.py's LOGGING keeps `disable_existing_loggers: False` and does not override the `django` logger, so Django's default admin-email handler stays active when DEBUG is off and ADMINS is set. staging.py already sets DEBUG off and the file backend. The compose web service takes its settings from app.env, not from its command. The oracle can be met with the compose web command unchanged.

## Other checks that still hold

- Repository, Target-branch and Base-sha 7d076b3 are present. The blocking-questions list is empty. Every task has 6 or 7 criteria, traces to SLICE-002, its requirement, risk and ADR ids, and its VER ids, and names environment, fixtures, tolerance, method and evidence owner.
- No source file or estimate is prescribed beyond what ADR-015 and komy's Q-104 reading make contractual.
- Out-of-scope work is explicit per task and slice-wide. TASK-010 is fenced behind a refresh and re-authorization (S7).
- Q-103 still holds. The switch cannot be a new base.py setting, because Prohibited-paths limits base.py edits. It can only be read by the planner itself, for example from the environment, and is off when absent. So CI runs with it off and tests/test_content_learn_links.py runs unchanged. TASK-009 AC3 checks the same off state under production settings.
- The F-015 carry (redaction on Django's request and security loggers) cannot use base.py's LOGGING either. It is reachable from the planner app's own start-up code, and "how" is delegated. TASK-008 AC5 and TASK-010 AC2 test the outcome, not the mechanism. This is noted for the planner and is not a finding.

## Findings

### F-022 - [low] TASK-005 AC4's "no read of request.user or the session" test does not say that existing shared middleware is outside what it instruments
- Where: 07-execution-handoff.md TASK-005 AC4 (criterion "the planner's handling of these requests reads neither `request.user` nor the session's contents"; method "automated test that fails on any read of `request.user` or the session's contents during planner handling (for example by instrumenting both for the test)"; tolerance "zero reads ... by planner code"). Repository apps/parties/middleware.py `SessionPolicyMiddleware.__call__`, which reads `request.user.is_authenticated` and the session on every request and may call `logout()`.
- Problem: The existing middleware, which this packet keeps byte-identical, reads both objects on every planner request for the signed-in, expired, revoked and ended-party states. A test that instruments `request.user` or the session for the whole request would therefore always fail, through code the builder may not touch. The tolerance's "by planner code" resolves this, but the criterion and method say "during planner handling". The same question arises for anything the planner calls indirectly, such as context processors run by rendering with the request (apps/web/context.py hands over `request.actor`, which that middleware derives from the session).
- Why it matters: A tester who instruments at request level gets a failure he cannot fix. He may report it as S3 or S9, or narrow the test on his own. That is a small, local choice, not a business or architecture decision, so this finding does not block.
- Requested change: In a later packet version, or as a note when the lead hands this packet over, state that the read check covers the planner's views and everything they call, including template rendering and context processors, and excludes the shared middleware that runs before the view, which is unchanged existing code.

## Closure of earlier findings
> One row per finding from every earlier pass. Closure is exactly one of fixed,
> withdrawn, disputed (the note answers the author's reason) or accepted-risk
> (the note cites the RISK-NNN a human accepted with pex.sh risk accept).

| Finding | Pass | Closure | Note |
| --- | --- | --- | --- |
| F-001 | 001 | fixed | Fixed in earlier versions. SLICE-001 matter, recorded in handoff v006, not carried. |
| F-002 | 001 | fixed | Fixed earlier. Thread values come back through the environment only (TASK-009 AC6, TASK-010 AC5). The compose command is unchanged, and app.env gets new entries only. |
| F-003 | 001 | fixed | Fixed earlier. The reader gaps are closed by TASK-004 forms (1) to (5). What is left stays within RISK-003. |
| F-004 | 001 | fixed | Fixed earlier. TASK-010 keeps the client-side timing, the hold window and the attempt rule, and the 2.0-second limit is never relaxed. |
| F-005 | 001 | fixed | Fixed earlier. The waiting address does not come back. The TASK-010 exposure is named in prose with komy as owner. |
| F-006 | 001 | fixed | Fixed earlier. TASK-009 AC5 compares the 462 Base-sha test ids across two runs. |
| F-007 | 001 | fixed | Fixed earlier. SLICE-001 matter, not carried. |
| F-008 | 001 | fixed | Fixed earlier. The put-back discipline stays in TASK-010 AC1 and AC6. |
| F-009 | 001 | fixed | Fixed earlier. TASK-004 AC6 keeps confirmation before the re-score, never by the builder. |
| F-010 | 002 | fixed | Fixed earlier. S10 still routes a threaded-run failure to komy. |
| F-011 | 003 | fixed | Fixed earlier. SLICE-001 matter, not carried. |
| F-012 | 003 | fixed | Fixed earlier. SLICE-001 matter, not carried. |
| F-013 | 004 | fixed | Fixed earlier. S3 states that no re-run rule applies, with the reason (pull request 13). |
| F-014 | 004 | fixed | RISK-214 is still named in prose with komy as acceptance owner and cites Q-097. |
| F-015 | 005 | withdrawn | Moot, as readiness-006 recorded. Unchanged. |
| F-016 | 005 | withdrawn | Superseded by F-017, as readiness-006 recorded. |
| F-017 | 006 | fixed | The header still cites the 2026-12-04T18:36:23Z transition row and the Profile-rationale wording. |
| F-018 | 006 | fixed | Only TASK-004 to TASK-010 are to be planned and run. |
| F-019 | 007 | fixed | komy's Q-104 architect reading, with a receipt, is applied consistently in Prohibited-paths (1), S4 and TASK-009 Out-of-scope, Fixed-decisions, Documentation and AC1. Line 136 at Base-sha matches the packet's description, and the byte check is mechanical. |
| F-020 | 007 | fixed | komy's Q-105 answer, with a receipt, removes the Learn parity. TASK-005 AC4 now expects zero cookies and no identity read. That can be reached with the platform's existing cookieless pattern applied unconditionally. The residual test-scope wording is F-022 (low). |
| F-021 | 007 | fixed | The file-based backend and the new local-only settings module are named, the module's content is fixed, and an invalid-run guard requires the forced error's email. base.py's LOGGING keeps Django's admin-email handler, so the oracle can be met. |
