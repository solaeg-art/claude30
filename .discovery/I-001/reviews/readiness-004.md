# Review - readiness pass 004

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: readiness
Pass: 004
Reviewer-role: independent-challenger
Fresh-context: yes
Candidate: baselines/handoff/v004
Candidate-hash: sha256:1a90204bf71eca0a9cda3611ec6dbe5db1f92b4e675f44d91cf2abcde0be6c0b
Inputs: the frozen candidate .discovery/I-001/baselines/handoff/v004/ (MANIFEST.md, artifacts/07-execution-handoff.md; DEC-001, DEC-008, DEC-010, DEC-011 and SRC-047 were listed but not needed for any judgment); the charter .discovery/_toolkit/roles/independent-challenger.md; .discovery/_toolkit/SYSTEM.md; .discovery/_toolkit/templates/initiative/REVIEW.md; CLAUDE.md; the earlier reviews reviews/readiness-001.md (header and F-001 only; the other F-001..F-009 texts as summarized in passes 002 and 003), readiness-002.md and readiness-003.md. Read-only reads of the execution repository /home/user/nakuru-poultry-platform to check the packet's base claims: `.git/HEAD` (`ref: refs/heads/main`), `.git/refs/heads/main` and `.git/refs/remotes/origin/main` (both 3dfa2acd7b642578d8f39ea7d7cf8d4eec757bf0 = Base-sha), `.git/refs/heads/t-002-content-module` (3d34ae6f38388a11f378f0c1b5cb99b7afe51825), config/urls.py, the INSTALLED_APPS lines of config/settings/base.py, and the file listing of apps/content/, templates/content/ and tests/test_content_*. No shell was available: the thirteen-path diff, the tree-hash equality, `git ls-remote` and the working-tree-clean claim were not re-run by this reviewer. The dispatch held no drafts, author reasoning or discussion summary. I did not read the agent-pipeline task records the packet cites (T-001.md, T-002.md); the "Executed work" section is taken as the packet states it.
Verdict: READY
Residual-risks: none

## Findings

### F-013 - [low] Carried forward from F-010 / F-012: reader addresses typed without the final slash are still not named
- Where: 07-execution-handoff.md, TASK-004 In-scope ("addresses outside the two roots ... stay exactly as at Base-sha"), TASK-004 AC2
- Problem: This is the third refresh in a row that leaves this out. v004 still never mentions the final slash, APPEND_SLASH or the shared redirect. config/urls.py at Base-sha still sends only `learn/...` to the reader code. A request like `/learn/sw` (no slash) therefore gets the shared redirect, and with it the session refresh or deletion headers described in F-010.
- Why it matters: Same as before. The planner can follow the packet without making a business decision, so this does not block. But a tester could still ask whether FR-003's "zero cookies" covers a hand-typed address with no final slash. Raising the same point a fourth time adds nothing.
- Requested change: Either add one sentence to TASK-004 (or its evidence) saying the no-slash redirects are not reader responses and behave as at Base-sha, or have the lead put the question to the data-owner once and record the answer. If the answer is "cover them", that needs the owning gate, because it touches shared middleware (CON-001). No change is needed before handoff approval.

### F-014 - [low] The rerun rule for the known intermittent test sits in a "not a criterion" note, while TASK-005 AC3 says "zero failures"
- Where: 07-execution-handoff.md, "Executed work since the first base" > "Every later task (S3)"; TASK-005 AC3 (Tolerance "zero failures; empty listing"); stop condition S3
- Problem: The note says `tests/test_task001_access.py::test_ac2_supplier_scope` can fail by chance, and that S3 "applies as written". It then says the record reports such a failure as the known intermittent one "when it is the only failure, at that assertion, and passes on rerun". This is in effect a rerun allowance. But the packet calls these notes "not new criteria". TASK-005 AC3's tolerance is a flat "zero failures", and S3 says stop when any test that passes at Base-sha fails. The packet does not say whether a final run that hits this failure once and then passes on rerun meets AC3, or whether it triggers S3. The packet also does not record a human decision on this allowance.
- Why it matters: It is minor and the intent is easy to read. Still, the tester ends up deciding what "zero failures" means on the run that gates the release, and the allowance touches CON-001's "every existing test passes". The test itself must stay unchanged, which is correct.
- Requested change: At the next refresh, state the rule once, either in TASK-005 AC3's tolerance or in S3. For example, name the single test and assertion, the rerun allowed, and that the evidence keeps both runs. Do this only if it is how the owner wants it read; otherwise say plainly that any failure counts. No change is needed before handoff approval.

## Readiness checks (summary)
- What changed from v003: Base-sha moved from f044329 to 3dfa2ac, which merges TASK-002's work. "Repository and base", Clean-tree-policy, Prohibited-paths, "Existing tests", Task order and "Executed work since the first base" were updated, and a second drift assessment was added. The TASK-001 and TASK-002 texts are kept as the contracts they were built against. TASK-003 to TASK-006 criteria are unchanged: I found no criterion weakened, and the tasks still have 3, 3, 7, 7, 7 and 4 criteria.
- The repository claims match the clone as far as files can show. HEAD is `ref: refs/heads/main`. Local main and origin/main are both 3dfa2ac. t-002-content-module is at 3d34ae6. config/urls.py has exactly the learn/ and komy/content/ lines before `path("", ...)`. `"apps.content"` comes just before `"apps.web"` in INSTALLED_APPS. The eleven added files the packet lists under apps/content/, templates/content/ and tests/ are all present.
- Moving the base keeps the approved meaning. The CON-001 comparisons still use caa931d by full SHA. apps/content/ and templates/content/ stay open to later tasks. Only MIDDLEWARE and the SESSION_ and CSRF_ settings stay prohibited in config/settings/. TASK-002's two test files are now protected. Their checks restate TASK-002's criteria and ADR-010 / ADR-011, so they constrain nothing new. The note that an existing test runs the migration check, so TASK-003 must bring its own new migration, agrees with TASK-003's "additive" migration line. A small wording point, not a finding: "every existing migration of every existing app" now literally covers apps/content/migrations/0001_initial.py, even though apps/content/ is otherwise open. That is harmless, because TASK-003 adds a migration and does not need to edit 0001.
- The execution notes carried forward (TASK-003 (a) to (e), TASK-004 (a) to (c), TASK-005 (a) to (c), TASK-006) are facts about choices already made within delegated scope. None of them leaves the planner a business or architecture decision. TASK-003 note (e) correctly keeps the supplier-name read under S2 and the komy check rather than the name-based farmer-read build check, and that build-check module stays prohibited.
- TASK-002's record says a third execution review pass ran past the building team's two-loop cap and that the owner accepted the result. That is an execution-team process matter. It creates no residual risk under this packet, and nothing in MANIFEST.md is claimed for it.
- Blocking questions: none. The accepted non-blocking uncertainties are each tied to a stated behaviour. The residual risks linked to the slice (RISK-001, 002, 003, 006, 007, 008, 015, 109) are unchanged from the earlier passes, which found them accepted by komy. RISK-107 is not treated as accepted. No new residual risk is added. The owner for accepting anything found during execution is komy (risk-owner), through the lead. No source file is prescribed and no estimate is given.

## Closure of earlier findings
> One row per finding from every earlier pass. Closure is exactly one of fixed,
> withdrawn, disputed (the note answers the author's reason) or accepted-risk
> (the note cites the RISK-NNN a human accepted with pex.sh risk accept).

| Finding | Pass | Closure | Note |
| --- | --- | --- | --- |
| F-001 | 001 | fixed | Closed as fixed in pass 002. TASK-001 is done with result "yes" and S1 was not reached. TASK-004 AC2 and AC3 and S1 are unchanged in v004. |
| F-002 | 001 | fixed | Closed as fixed in pass 002. TASK-005 In-scope, AC7 and S4 are unchanged in v004. |
| F-003 | 001 | fixed | Closed as fixed in pass 002. TASK-003 AC6 is unchanged in v004. |
| F-004 | 001 | fixed | Closed as fixed in pass 002. TASK-003 AC7 is unchanged. apps/academy/ is not among the thirteen changed paths, so the `CONTENT_RULE` reading holds at 3dfa2ac. |
| F-005 | 001 | fixed | Closed as fixed in pass 002. TASK-003 Fixed-decisions and AC3 are unchanged. apps/parties/ is not among the changed paths. |
| F-006 | 001 | fixed | Closed as fixed in pass 002. The Q-080 (a) release rule is still in TASK-004 Rollout, Task order and TASK-006. |
| F-007 | 001 | fixed | Closed as fixed in pass 002. TASK-004 In-scope and AC1 are unchanged. |
| F-008 | 001 | fixed | Closed as fixed in pass 002. TASK-004 In-scope, TASK-003 Delegated-choices and TASK-006 AC1 are unchanged. |
| F-009 | 001 | fixed | Closed as fixed in pass 002. The repository table again matches the clone's refs as read in this pass. |
| F-010 | 002 | withdrawn | Withdrawn in pass 003 and re-raised as F-012. |
| F-011 | 003 | fixed | The "Executed work" TASK-005 note (c) now names the Base-sha listing `git diff --diff-filter=MDR --name-only 3dfa2ac... HEAD -- tests/`, expected empty, as AC3's evidence that the three slice test files stayed byte-identical. F-011 allowed this as "a note in TASK-005's evidence". AC3's own listing still runs against caa931d only. Moving the Base-sha listing into AC3 itself at a later refresh would make it a hard criterion. |
| F-012 | 003 | withdrawn | Not addressed in v004. Withdrawn only so it can be re-raised as F-013 against this candidate, where it stays open at low severity and does not block. |
