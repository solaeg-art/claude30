# Review - readiness pass 005

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: readiness
Pass: 005
Reviewer-role: independent-challenger
Fresh-context: yes
Candidate: baselines/handoff/v005
Candidate-hash: sha256:fb435cb011c157d0995d2f392322c249b851e0c08ef9eb9499cb1776d8998512
Inputs: the frozen candidate .discovery/I-001/baselines/handoff/v005/ (MANIFEST.md and artifacts/07-execution-handoff.md read in full; DEC-001, DEC-008, DEC-010, DEC-011 and SRC-047 were listed but not needed for any judgment); the charter .discovery/_toolkit/roles/independent-challenger.md; .discovery/_toolkit/SYSTEM.md; .discovery/_toolkit/templates/initiative/REVIEW.md; CLAUDE.md; the earlier review reviews/readiness-004.md in full, whose closure table carries the status of readiness-001 to 003. Read-only reads of the execution repository /home/user/nakuru-poultry-platform to check the packet's base claims: `.git/HEAD` (`ref: refs/heads/main`), `.git/refs/heads/main` and `.git/refs/remotes/origin/main` (both 80125923323d36d4d089a95349d860e130c9364e = Base-sha), `.git/refs/heads/t-003-approve-withdraw` (1cd68406bb273a36e2bd9878093ed58c8f7945a0), config/urls.py and the INSTALLED_APPS lines of config/settings/base.py, the file listing of apps/content/, templates/content/ and tests/test_content_*, and apps/content/services.py, approval.py, backoffice_urls.py, migrations/0002_approval.py, templates/content/reader_layout.html and the page-weight lines of tests/test_content_approval.py. No shell was available. I did not recompute the aggregate hash. I did not re-run the nine-path diff, the tree-hash equality, `git ls-remote` or the working-tree-clean check. The dispatch held no drafts, author reasoning or discussion summary. I did not read the agent-pipeline task records (T-001.md to T-003.md); I took the "Executed work" section as the packet states it.
Verdict: READY
Residual-risks: none

## Findings

### F-015 - [low] Re-raised from F-013 (and F-010 / F-012 before it): reader addresses typed without the final slash are still not named
- Where: 07-execution-handoff.md, TASK-004 In-scope and AC2
- Problem: v005 is a packet-only refresh. "Repository and base" says plainly that F-013 was left open on purpose. config/urls.py at Base-sha still sends only `learn/...` to the reader code, so `/learn/sw` (no slash) still goes through the shared redirect.
- Why it matters: Same as before. It does not block, because the planner can follow the packet without making a business decision.
- Requested change: Same as F-013. At the next change to TASK-004 wording, add one sentence, or have the lead put the question to the data-owner once. No change is needed before handoff approval.

### F-016 - [low] Re-raised from F-014: the rerun allowance for the known intermittent test is still only a note, while TASK-005 AC3 says "zero failures"
- Where: 07-execution-handoff.md, "Executed work since the first base" > "Every later task (S3)" (two bullets now: T-003's run did not hit it, and T-002's did); TASK-005 AC3 Tolerance; S3
- Problem: Unchanged from F-014. The packet again says it chose not to change it in a packet-only refresh.
- Why it matters: Same as F-014. On the run that gates the release, the tester still decides what "zero failures" means.
- Requested change: Same as F-014. Only if the owner wants it read that way, state the rule once in AC3 or S3. No change is needed before handoff approval.

### F-017 - [low] The obligation to align the approval page-weight figure with the real reader page sits in a "not a criterion" note, cites the wrong check, and does not warn that existing tests pin the function
- Where: 07-execution-handoff.md, "Executed work" > "Execution notes from T-003" > TASK-004 note (b); TASK-003 Delegated-choices ("the figure is the rendered reader page per language, layout included"); TASK-006 AC1 (fixture "at the approval weight limit"); "Existing tests"
- Problem: Three small gaps in one place.
  1. At Base-sha, `page_weights` adds the item's title, its rendered text, and `content/reader_layout.html` rendered with only `lang`. That template is TASK-001's probe page, about 500 bytes. Note (b) says aligning this figure with the real reader item page "is needed". But the packet calls these notes "not new criteria", and no TASK-004 or TASK-006 criterion checks that the approval figure equals the size of the real item page.
  2. The note says the alignment is needed "before TASK-004 AC7 and VER-105 are evidenced". Those measure list pages, which the approval figure never measures. The check that depends on it is TASK-006 AC1 / VER-006, the at-limit article.
  3. Two existing protected tests in tests/test_content_approval.py call `approval.page_weights(item)` and `approval.PAGE_WEIGHT_LIMIT`. They also assert the exact refusal text ("The Swahili page is N bytes", "the English page is N bytes", "the limit is N bytes per language page") and the approval page text ("English page: N bytes", "Swahili page: N bytes"). The "Existing tests" paragraph warns about the migration check and the "approv/withdraw/visib" field test, but not about these. A planner who "replaces" the measure under note (b) and renames the function or changes those messages would hit S3.
- Why it matters: It does not block. VER-006 measures compressed transferred bytes, so an approval figure that undercounts by a few kilobytes of real layout will not push a page over 100,000 bytes on the wire. Without a check, though, the TASK-003 contract ("layout included") can drift without anyone noticing. TASK-006 AC1's at-limit fixture would then sit at a limit that no longer matches the reader page. Separately, the S3 trap costs a stop-and-return that a one-line warning would avoid. No business or architecture decision is left to the planner: "keep or replace" is a technical choice already delegated.
- Requested change: At the next refresh, either name the alignment in a TASK-004 or TASK-006 criterion's method or evidence (for example, the approval figure for one fixture item equals the byte size of its rendered reader item page in each language), or say plainly that it is optional. Correct the cross-reference from TASK-004 AC7 / VER-105 to TASK-006 AC1 / VER-006. In "Existing tests", add that `page_weights`, `PAGE_WEIGHT_LIMIT` and the weight messages are pinned by existing tests. No change is needed before handoff approval.

## Readiness checks (summary)
- What changed from v004: Base-sha moved from 3dfa2ac to 8012592, which merges TASK-003 (pull request 4). Clean-tree-policy, Prohibited-paths (TASK-003's two test files are now protected), "Repository and base", the third drift assessment, "Existing tests" (342 tests; migrations 0001 and 0002; the hidden-reverse-relation note), Task order and "Executed work" were updated. The TASK-001 to TASK-003 texts are kept as built. I found no TASK-004 to TASK-006 criterion weakened. Criterion counts are still 3, 3, 7, 7, 7 and 4.
- Base claims checked against the clone: HEAD points to main. Local main and origin/main are 8012592. t-003-approve-withdraw is at 1cd6840. config/urls.py has exactly the learn/ and komy/content/ lines before the catch-all. `"apps.content"` comes just before `"apps.web"`. The files the drift assessment lists as added are present. backoffice_urls.py has the two new addresses as stated. 0002_approval.py creates two new tables only, with `related_name='+'`, and changes no existing table. services.py defines "published" once, as ADR-011 states, and an edit clears the approval in the same transaction. approval.py reads `CONTENT_RULE` from apps.academy.services rather than copying it, and implements Q-079 (a) as the packet describes.
- The owner's five T-003 answers are within TASK-003's delegated choices or its stated out-of-scope ("bringing a withdrawn item back"). TASK-006 AC2's sequence (approve, edit, re-approve, withdraw) works under "withdrawal is final", and the packet's TASK-006 note covers repeat runs.
- TASK-003 AC5(b) and AC6 were verified in T-003 through the published-only query only. That reader half is properly covered by TASK-004 AC1 as written (404 and a byte-identical body for draft, withdrawn and edited-not-reapproved items; lists show exactly the published items). Note (a) asks TASK-004 to read through `published_items` / `published_item`. It is a note, but AC1 tests the behaviour either way.
- Note (d): `supplier_names()` has no komy check of its own. Both of its current callers check first. The planner may add a check (delegated). It leaves no decision open, and CON-004 is held by the callers today.
- Blocking questions: none. The accepted uncertainties are each tied to a stated behaviour. Residual risks linked to the slice (RISK-001, 002, 003, 006, 007, 008, 015, 109) are unchanged from earlier passes. RISK-107 is not treated as accepted. No new residual risk is added. The acceptance owner is komy (risk-owner), through the lead. No source file is prescribed beyond what approved ADRs and the executed facts make contractual, and no estimate is given.

## Closure of earlier findings
> One row per finding from every earlier pass. Closure is exactly one of fixed,
> withdrawn, disputed (the note answers the author's reason) or accepted-risk
> (the note cites the RISK-NNN a human accepted with pex.sh risk accept).

| Finding | Pass | Closure | Note |
| --- | --- | --- | --- |
| F-001 | 001 | fixed | Closed in pass 002. TASK-001 is done with result "yes". TASK-004 AC2 and AC3 and S1 are unchanged in v005. |
| F-002 | 001 | fixed | Closed in pass 002. TASK-005 In-scope, AC7 and S4 are unchanged. |
| F-003 | 001 | fixed | Closed in pass 002. TASK-003 AC6 is unchanged and was met in T-003; the reader half is carried to TASK-004 AC1. |
| F-004 | 001 | fixed | Closed in pass 002. TASK-003 AC7 was met. approval.py imports `CONTENT_RULE` and does not copy it. apps/academy/ is not among the nine changed paths. |
| F-005 | 001 | fixed | Closed in pass 002. Q-079 (a) is implemented as stated (supplier_names). apps/parties/ is unchanged. |
| F-006 | 001 | fixed | Closed in pass 002. The Q-080 (a) rule is still in TASK-004 Rollout, Task order and TASK-006. |
| F-007 | 001 | fixed | Closed in pass 002. TASK-004 In-scope and AC1 are unchanged. |
| F-008 | 001 | fixed | Closed in pass 002. The criteria are unchanged. The follow-on gap about the measure's implementation is raised separately as F-017. |
| F-009 | 001 | fixed | Closed in pass 002. The repository table matches the clone's refs as read in this pass. |
| F-010 | 002 | withdrawn | Withdrawn in pass 003, re-raised as F-012. |
| F-011 | 003 | fixed | Closed in pass 004. The TASK-005 note (b) under T-003 now names the 8012592 listing. |
| F-012 | 003 | withdrawn | Withdrawn in pass 004, re-raised as F-013. |
| F-013 | 004 | withdrawn | Not addressed in v005 (the packet says it left it open on purpose). Withdrawn only so it can be re-raised against this candidate as F-015. Low; does not block. |
| F-014 | 004 | withdrawn | Not addressed in v005 (the packet says it left it open on purpose). Withdrawn only so it can be re-raised against this candidate as F-016. Low; does not block. |
