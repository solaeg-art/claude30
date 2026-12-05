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
Candidate-hash: sha256:284dc06bfb8d4ce4c8df796e72fa1ff2dfd3b6515c0fe14fbadd8b178ee68fd4
Inputs: the frozen candidate .discovery/I-001/baselines/handoff/v007/ (MANIFEST.md and artifacts/07-execution-handoff.md read in full; DEC-001, DEC-008, DEC-010, DEC-011 and SRC-047 were listed but I did not need them for any judgment); the charter .discovery/_toolkit/roles/independent-challenger.md; CLAUDE.md; the earlier review reviews/readiness-006.md in full, whose closure table carries the status of passes 001 to 005. I also made read-only reads of the execution repository /home/user/nakuru-poultry-platform to check the base claims and the remaining tasks: `.git/HEAD` (`ref: refs/heads/main`), `.git/refs/heads/main` and `.git/refs/remotes/origin/main` (both 8c0c05b2fd2f3e143e419839ac9aea4262b636f1 = Base-sha), `.git/refs/heads/t-005-approval-weight` (1658679eb86ffd45b9106ea6645f4fc63eb7ce69, as stated), `.git/packed-refs`, apps/content/approval.py, the list of tests/test_content_*.py (nine files, as stated), the test functions in tests/test_content_approval_weight.py (four, as stated), the outside-address test in tests/test_content_reader_pages.py, and a grep of templates/ for include/extends and the section-bar rule. I had no shell. I did not recompute the aggregate hash. I did not re-run the two-path diff, the tree-hash equality, `git ls-remote`, the working-tree-clean check or `pex.sh check-drift`, and I did not read the agent-pipeline task records (T-001.md to T-006.md). I took "Executed work" as the packet states it. The dispatch held no drafts, author reasoning or discussion summary.
Verdict: READY
Residual-risks: none

## Findings

No new findings in this pass.

## Readiness checks (summary)
- **What changed from v006:** Base-sha moved from 9f211cd to 8c0c05b, the merge of TASK-007 (pull request 6). Clean-tree-policy, Prohibited-paths (TASK-007's test file is now protected), "Repository and base" (a fifth drift assessment: two paths), "Existing tests" (364 tests, nine protected slice files, TASK-007's pinned equality) and Task order are updated. "Executed work" adds TASK-007 and its notes for TASK-005 and TASK-006. TASK-001 to TASK-004 and TASK-007 are kept unchanged as built. TASK-005 and TASK-006 are unchanged; I found no criterion weakened. Criterion counts are 3, 3, 7, 7, 7, 4 and 4, all within 1 to 7.
- **Base claims checked against the clone:** HEAD points to main, and local main and origin/main are both 8c0c05b. The TASK-007 branch ref matches. The test counts add up: 282 + 8 + 13 + 15 + 18 + 6 + 12 + 3 + 3 + 4 = 364.
- **TASK-007 is done as the packet says:** `page_weights(item)` now returns the UTF-8 length of `reader.item_page(item, lang)` for "en" and "sw". `PAGE_WEIGHT_LIMIT` is 100000, and the refusal text is unchanged. `item_state`, the supplier check, approve and withdraw are as described. The stale docstring I noted in pass 006 is gone.
- **TASK-005 can be planned without guessing:** the front page's section-bar rule (`.lp-top nav{display:none}` with `@media (min-width:860px)`) is in templates/web/landing.html, as In-scope says. The main menu is templates/web/_nav.html, which web/base.html includes for signed-in actors.
  - The reader layout is standalone and does not include the menu. So adding the tab cannot move TASK-007's figure or break its protected equality tests.
  - The content back-office templates extend web/base.html and will show the new tab. These are the slice's own pages, so nothing breaks.
  - The protected outside-address test checks only for privacy-note links. A "Learn" link to /learn/sw/ does not affect it.
  - Note (c) under T-005 gives the right AC3 listing against 8c0c05b. Note (d) tells the planner how the T-006 spec's stale base and count map to this packet.
- **TASK-006:** its dependency on TASK-007 is now met. AC1's at-limit fixture is well defined: the approval figure equals the served page, uncompressed. Note (a) says correctly that the transferred bytes will be smaller because of compression. The Q-080 (a) release rule is still in TASK-004 Rollout, Task order and TASK-006.
- **Blocking questions:** none. The accepted uncertainties are each tied to stated behaviour. The residual risks linked to the slice (RISK-001, 002, 003, 006, 007, 008, 015, 109) are unchanged. RISK-107 is not treated as accepted, and no new residual risk is added. The acceptance owner is komy (risk-owner), through the lead. Beyond what approved ADRs, executed facts and owner decisions make contractual, the packet prescribes no source file and gives no estimate.
- **Observation, not a finding:** for the remote-only branches, the clone's remote-tracking refs hold only origin/main and origin/t-003-approve-withdraw. The packet's "on the remote" claims rest on `git ls-remote`, which I could not run. None of them bears on the base.

## Closure of earlier findings
> One row per finding from every earlier pass. Closure is exactly one of fixed,
> withdrawn, disputed (the note answers the author's reason) or accepted-risk
> (the note cites the RISK-NNN a human accepted with pex.sh risk accept).

| Finding | Pass | Closure | Note |
| --- | --- | --- | --- |
| F-001 | 001 | fixed | Closed in pass 002; TASK-001 done, result "yes"; S1 unchanged. |
| F-002 | 001 | fixed | Closed in pass 002; TASK-005 In-scope, AC7 and S4 unchanged. |
| F-003 | 001 | fixed | Closed in pass 002; the reader half was evidenced by TASK-004 AC1. |
| F-004 | 001 | fixed | Closed in pass 002; approval.py still imports `CONTENT_RULE` (re-read this pass). |
| F-005 | 001 | fixed | Closed in pass 002; `supplier_names()` still implements Q-079 (a) (re-read this pass). |
| F-006 | 001 | fixed | Closed in pass 002; the Q-080 (a) rule is still in TASK-004 Rollout, Task order and TASK-006. |
| F-007 | 001 | fixed | Closed in pass 002; TASK-004 built as stated. |
| F-008 | 001 | fixed | Closed in pass 002; TASK-007 now makes the figure the served page itself (verified in approval.py). |
| F-009 | 001 | fixed | Closed in pass 002; the repository table matches the clone's refs as read in this pass. |
| F-010 | 002 | withdrawn | Withdrawn in pass 003, re-raised as F-012. |
| F-011 | 003 | fixed | Closed in pass 004. |
| F-012 | 003 | withdrawn | Withdrawn in pass 004, re-raised as F-013. |
| F-013 | 004 | withdrawn | Withdrawn in pass 005, re-raised as F-015. |
| F-014 | 004 | withdrawn | Withdrawn in pass 005, re-raised as F-016. |
| F-015 | 005 | fixed | Closed in pass 006. |
| F-016 | 005 | withdrawn | Withdrawn in pass 006, re-raised as F-018. |
| F-017 | 005 | fixed | Closed in pass 006; TASK-007 has now been built and merged as specified. |
| F-018 | 006 | withdrawn | Not re-raised. My concern was that the tester would have to decide alone how "zero failures" fits with the rerun note. The owner has now settled that. For TASK-007 AC4 (T-005), the owner gave the allowance and it was not needed. For TASK-005 AC3, the only full-suite gate left, the owner gave the same allowance in the approved T-006 spec ("as T-005"). This packet records it under TASK-005 note (e). With the owner's answer in hand, no judgment is left to the tester. Moving the allowance into S3 or AC3's tolerance would only be editorial. If the lead prefers, it can still be done at the next requirements-touching revision. |
