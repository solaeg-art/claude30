# Review - readiness pass 006

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: readiness
Pass: 006
Reviewer-role: independent-challenger
Fresh-context: yes
Candidate: baselines/handoff/v006
Candidate-hash: sha256:84c4693d6fe95917fa0dc52e7c2d2c05ca50c6fbf8d7239853e41ceccac8e938
Inputs: the frozen candidate .discovery/I-001/baselines/handoff/v006/ (MANIFEST.md and artifacts/07-execution-handoff.md read in full; DEC-001, DEC-008, DEC-010, DEC-011 and SRC-047 were listed but not needed for any judgment); the charter .discovery/_toolkit/roles/independent-challenger.md; CLAUDE.md; the earlier review reviews/readiness-005.md in full, whose closure table carries the status of passes 001 to 004. I grepped the delivery map baseline v001 once, only to confirm that task detail belongs to the packet. Read-only reads of the execution repository /home/user/nakuru-poultry-platform to check the packet's base claims and TASK-007's feasibility: `.git/HEAD` (`ref: refs/heads/main`), `.git/refs/heads/main` and `.git/refs/remotes/origin/main` (both 9f211cd312c7019c48df58bfc2403fde6a8aa23a = Base-sha), apps/content/approval.py, apps/content/reader.py, the item-page view in apps/content/views.py, and every page-weight line under tests/ (tests/test_content_approval.py lines 30-169 and 379-400; tests/test_content_reader_lists.py line 103). No shell was available. I did not recompute the aggregate hash. I did not re-run the thirteen-path diff, the tree-hash equality, `git ls-remote` or the working-tree-clean check, and I did not read the agent-pipeline task records (T-001.md to T-004.md). I took "Executed work" as the packet states it. The dispatch held no drafts, author reasoning or discussion summary.
Verdict: READY
Residual-risks: none

## Findings

### F-018 - [low] Re-raised from F-016 (and F-014 before it): the rerun allowance for the known intermittent test is still only a note, and it now covers two gating criteria
- Where: 07-execution-handoff.md, "Executed work" > T-003 notes > "Every later task (S3)" (the test_task001_access.py::test_ac2_supplier_scope note); TASK-005 AC3 Tolerance ("zero failures"); TASK-007 AC4 Tolerance ("zero failures"); S3
- Problem: The packet says plainly that this refresh leaves F-016 open. TASK-007 AC4 now adds a second full-suite criterion with "zero failures". The note that a lone failure at that assertion counts as the known intermittent one if it passes on rerun is still under "Executed work", which the packet calls "not new criteria".
- Why it matters: It does not block. The note is clear enough for a tester to follow, and no business or architecture decision is left open. But on two gating runs, the tester still decides how "zero failures" and the note fit together.
- Requested change: Same as F-014 and F-016. If the owner wants the allowance to count, state it once in S3 or in both AC3 and AC4. No change is needed before handoff approval.

## Readiness checks (summary)
- **What changed from v005:** Base-sha moved from 8012592 to 9f211cd, which merges TASK-004 (pull request 5). The packet updates Clean-tree-policy, Prohibited-paths (TASK-004's three test files are now protected) and "Repository and base", and adds the fourth drift assessment (thirteen paths, all inside the content module or new test files). "Existing tests" now says 360 tests and adds the warning about the pinned `page_weights` interface. Task order now includes TASK-007. "Executed work" adds TASK-004. TASK-007 is new, with 4 criteria. TASK-001 to TASK-004 are kept as built. I found no TASK-005 or TASK-006 criterion weakened. TASK-006 Rollout now names TASK-007. Criterion counts are 3, 3, 7, 7, 7, 4 and 4, all within 1 to 7.
- **Base claims checked against the clone:** HEAD points to main, and local main and origin/main are both 9f211cd.
- **TASK-007 is something the builders can do and check without guessing:**
  - Interface: `page_weights(item)` currently adds the title, the rendered text and `reader_layout.html` rendered with `lang` only. That template is now the reader root page, as the Problem says.
  - Tool to match: reader.py has one function, `item_page(item, lang)`. It does not depend on the request or the visitor. Its only date is `created_at`, which approval does not change. The item view returns exactly that HTML through `_respond`. So AC1 ("figure computed while still a draft equals the served body after approval, also for a signed-in helper") can be met exactly.
  - Refusal text: approval.py writes "The Swahili page is {sw} bytes and the English page is {en} bytes; the limit is {PAGE_WEIGHT_LIMIT} bytes per language page." with no thousands separator. AC2's expected strings ("100001", "100000") match it.
  - Existing tests: the protected weight tests use items of about 114,000 bytes (expected to be refused) and short items (expected to be approved). Neither sits close enough to the limit to flip when the figure grows by a few kilobytes of layout. The figure is not used anywhere else under tests/. So the "Existing tests" warning is enough, and S3 is not expected.
  - Scope: AC4 confines the diff to apps/content/, templates/content/ and new test files. Out-of-scope keeps the reader pages, `item_state` and T-003 F-1 out of the task.
- **TASK-007's authority:** The owner chose this task (F-017 option (a), T-004 record), and it stays inside TASK-003's delegated "how page weight is computed" and its stated figure (F-008). It traces to SLICE-001, FR-001, FR-002, NFR-001, CON-001, CON-004 and ADR-010, and to VER-102 and VER-005. The delivery map leaves task detail to the packet, so no requirement, design or delivery baseline changes.
- **Blast radius:** The packet says correctly that published items stay published, because published is derived only from the fingerprint and withdrawal (`services.published_item`, ADR-011). The weight is checked only inside `approve`.
- **Order and release:** TASK-005 and TASK-007 are independent. TASK-005 AC4 (compared against caa931d) is not affected by TASK-007, which changes only slice-own files. TASK-006 runs on the release that carries both. The Q-080 (a) release rule still holds.
- **Blocking questions:** none. The accepted uncertainties are each tied to a stated behaviour. The residual risks linked to the slice (RISK-001, 002, 003, 006, 007, 008, 015, 109) are unchanged. RISK-107 is not treated as accepted, and no new residual risk is added. The acceptance owner is komy (risk-owner), through the lead. Beyond what approved ADRs, executed facts and the owner's F-017 decision make contractual (`page_weights`, `PAGE_WEIGHT_LIMIT`, the message texts), the packet prescribes no source file and gives no estimate.
- **Observation, not a finding:** the `page_weights` docstring at Base-sha still says "TASK-004's builder keeps using this, or replaces it ... before TASK-004's AC7 and VER-105". That is stale, and TASK-007 rewrites the function anyway.

## Closure of earlier findings
> One row per finding from every earlier pass. Closure is exactly one of fixed,
> withdrawn, disputed (the note answers the author's reason) or accepted-risk
> (the note cites the RISK-NNN a human accepted with pex.sh risk accept).

| Finding | Pass | Closure | Note |
| --- | --- | --- | --- |
| F-001 | 001 | fixed | Closed in pass 002; TASK-001 done, result "yes"; S1 unchanged. |
| F-002 | 001 | fixed | Closed in pass 002; TASK-005 In-scope, AC7 and S4 unchanged. |
| F-003 | 001 | fixed | Closed in pass 002; the reader half was evidenced by TASK-004 AC1 in T-004. |
| F-004 | 001 | fixed | Closed in pass 002; approval.py imports `CONTENT_RULE` (re-read this pass). |
| F-005 | 001 | fixed | Closed in pass 002; `supplier_names()` implements Q-079 (a) as stated (re-read this pass). |
| F-006 | 001 | fixed | Closed in pass 002; the Q-080 (a) rule is still in TASK-004 Rollout, Task order and TASK-006, and in the PR description per "Executed work". |
| F-007 | 001 | fixed | Closed in pass 002; TASK-004 built as stated. |
| F-008 | 001 | fixed | Closed in pass 002; the follow-on implementation gap (F-017) is now closed by TASK-007. |
| F-009 | 001 | fixed | Closed in pass 002; the repository table matches the clone's refs as read in this pass. |
| F-010 | 002 | withdrawn | Withdrawn in pass 003, re-raised as F-012. |
| F-011 | 003 | fixed | Closed in pass 004. |
| F-012 | 003 | withdrawn | Withdrawn in pass 004, re-raised as F-013. |
| F-013 | 004 | withdrawn | Withdrawn in pass 005, re-raised as F-015. |
| F-014 | 004 | withdrawn | Withdrawn in pass 005, re-raised as F-016. |
| F-015 | 005 | fixed | The owner settled it in T-004: only the bare roots answer a 301 from the reader code, with no cookie, and every other address without a slash answers the language's 404 page. It was built and is pinned by TASK-004's protected tests. The packet records it in "Executed work" and in the drift assessment, and gives TASK-005 note (c) for the link target. |
| F-016 | 005 | withdrawn | Not addressed in v006 (the packet says it left it open). Withdrawn only so it can be re-raised against this candidate, with TASK-007 AC4 added, as F-018. Low; does not block. |
| F-017 | 005 | fixed | All three parts are done. (1) The alignment is now TASK-007, with exact equality criteria (AC1 to AC3). (2) The cross-reference in TASK-004 note (b) under T-003 is corrected to TASK-006 AC1 / VER-006. (3) "Existing tests" now names the pinned `page_weights` call, its two-key result, `PAGE_WEIGHT_LIMIT` and the weight texts, and I checked these against tests/test_content_approval.py. |
