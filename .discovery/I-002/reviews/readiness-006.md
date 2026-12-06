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
Candidate-hash: sha256:9a9b6ad78b1ebe5715e7a7d4ac0f7ddd4e37a0b8f6a0bac4f29078c0f3fbb002
Inputs: .discovery/I-002/baselines/handoff/v006/ (MANIFEST.md, artifacts/07-execution-handoff.md read in full, artifacts/decisions/DEC-007.md and DEC-012.md listed but not re-read in substance); .discovery/I-002/MANIFEST.md (read only for Latest-handoff, Profile, Q-096 to Q-099 and the transition rows 2026-12-02 to 2026-12-06); charter .discovery/_toolkit/roles/independent-challenger.md; template .discovery/_toolkit/templates/initiative/REVIEW.md; CLAUDE.md; earlier passes reviews/readiness-001.md to readiness-005.md (readiness-005 read in full; its closure table carries F-001 to F-014). Execution clone /home/user/nakuru-poultry-platform read with file reads only (no shell): .git/HEAD is refs/heads/main; refs/heads/main and packed refs/remotes/origin/main are both 92c84b474287759a276fac1188cbcce53afbb25f; 50 files under tests/; docs/runbooks/droplet-deploy.md names /root/.ssh/github_deploy and the browser-console route using SKIP_PULL with deploy/server/update.sh; apps/core/buildchecks.py scans apps/**/*.py, templates/**/*.html and requirements.txt only. Three things could not be checked here: the aggregate hash, `git ls-remote`, and `git diff` between 3d70a84 and 92c84b4. The hash matches the dispatch and MANIFEST.md Latest-handoff. The drift diff claims are taken from the packet and agree with every file I read. The T-012 and T-013 execution records are not among my inputs and were not read. No drafts or author reasoning were used. The dispatch contained none.
Verdict: READY WITH ACCEPTED RISKS
Residual-risks: RISK-003, RISK-012, RISK-203, RISK-208
Also named for the human decision (packet prose, not a node): RISK-214 (sensitive_workflows=enabled without the live sensitive acceptance run). komy accepted it as risk-owner in MANIFEST.md Q-097, receipt user-turn:2026-12-05/Yes, I accept this risk. That acceptance is about how the project is run, not about a particular packet hash, so it still covers v006.

Checks that hold:
- The Repository, Target-branch and Base-sha 92c84b4 fields are present. The clone's HEAD, local main and origin/main all equal Base-sha.
- The drift 3d70a84 to 92c84b4 is assessed path by path. Both changed paths are documentation under docs/runbooks/. No file that a criterion, oracle, stop condition or build check reads is touched. The build-check claim agrees with buildchecks.py.
- The new secret, the deploy key's private half, is added to the redaction list.
- Pull request 13 is held under Q-098, and S7 covers an early merge.
- The status of TASK-001 and TASK-002 is settled by Q-099 (blocking, answered by komy with a user-turn receipt): they stand as done at 3d70a84 and are not re-run. The packet states which commit "Base-sha" means in each task's criteria and why TASK-001 AC2 and TASK-002 AC7 would read differently against 92c84b4.
- TASK-003 is the only task left to run. It is unchanged in substance from v005: 7 criteria, each with exact input, observable output, environment, fixtures, tolerance, method and evidence owner. It traces to SLICE-001, FR-003, NFR-006, the RISK ids and VER-003/VER-013. Its stop condition is S2. The Q-090 reading and the AC7 confirmation rule are kept.
- The blocking-questions list is empty. No source file or estimate is prescribed. Out-of-scope work is stated explicitly.
- The residual risks and their owner (komy, risk-owner) are named.

The two new findings below are low. Neither forces the planner to invent a business or architecture decision, and neither blocks the human decision.

## Findings

### F-017 - [low] The header still cites MANIFEST.md "Latest-handoff" for enabling sensitive work, and Profile-rationale still says fail-closed (restates F-016, not fixed in v006)
- Where: 07-execution-handoff.md header paragraph "Sensitive profile" ("komy, commit 2aa7731, recorded in MANIFEST.md \"Latest-handoff\""); .discovery/I-002/MANIFEST.md Latest-handoff (now describes v006, with no mention of 2aa7731) and Profile-rationale ("sensitive_workflows=fail-closed: handoff authorization is refused until the project enables sensitive work").
- Problem: This is the same gap readiness-005 raised as F-016. v006 did not change it, and its header says the content changes were limited to the drift. The commit is actually recorded in the transition row 2026-12-04T18:36:23Z.
- Why it matters: This is a recording gap, not a decision gap. At approval, komy would see an initiative record that says authorization is refused, next to a packet that cites a record which no longer holds the citation. Q-097 and RISK-214 carry the real acceptance.
- Requested change: Same as F-016. At the next re-freeze, the packet cites the 2026-12-04T18:36:23Z transition row. When komy is asked to approve, the lead tells him that Profile-rationale shows the setting as of 2026-11-27, which the pex.config change and Q-097 have since replaced, or records a profile note through pex.sh if the script supports one. v006 does not need to be re-frozen for this alone.

### F-018 - [low] "Task order" still says TASK-001 can start and TASK-002 follows it, which conflicts with "not re-run"
- Where: 07-execution-handoff.md, "Task order" (third and fourth sentences: "Then TASK-001 and TASK-003 can start at once and run in either order ... TASK-002 starts only after TASK-001 passes").
- Problem: The paragraph's opening sentences say TASK-001 and TASK-002 are done at 3d70a84 and are not re-run (Q-099). The following sentences are still the v005 instruction to start TASK-001 alongside TASK-003. The full packet still contains TASK-001 and TASK-002 with their criteria, so a planner who reads only Task order, or the exported task list, could schedule them again.
- Why it matters: Re-running TASK-002 would mean deploying a spike build to the internet-reachable hosted copy and adding a temporary address there again, without need. A literal re-run of TASK-001 AC2 or TASK-002 AC7 against 92c84b4 would list the two runbook files as modified. That is a false failure, and the packet itself explains why it would happen. "Tasks already executed at 3d70a84" and Q-099 already settle the question, so the planner can resolve it without inventing anything. That is why this finding is low.
- Requested change: At the next re-freeze, make "Task order" say plainly that only TASK-003 is to be planned and run from 92c84b4. When the lead hands the packet over, he says the same to the building team's planner.

## Closure of earlier findings
> One row per finding from every earlier pass. Closure is exactly one of fixed,
> withdrawn, disputed (the note answers the author's reason) or accepted-risk
> (the note cites the RISK-NNN a human accepted with pex.sh risk accept).

| Finding | Pass | Closure | Note |
| --- | --- | --- | --- |
| F-001 | 001 | fixed | Unchanged in v006. TASK-001 Constraints and Why-not-smaller still say AC1 is not a thread-safety check, and that AC4 and AC5 are. |
| F-002 | 001 | fixed | Unchanged. Route (c) only, new files only, new app.env entries only, the gunicorn.conf.py note, and Q-092 A under S8. |
| F-003 | 001 | fixed | Unchanged. TASK-003 AC1 (2) covers every kind of number in both languages. The remaining gap is under RISK-003 and NFR-006. |
| F-004 | 001 | fixed | Unchanged. Client-side timing, hold window and attempt rule are kept, and the 2.0-second limit is never relaxed. |
| F-005 | 001 | fixed | Unchanged. The waiting-address exposure is named with komy as owner, under Q-091 B. TASK-002 is done and its put-back is recorded. |
| F-006 | 001 | fixed | Unchanged. AC1 compares the test ids at the base (441 at 3d70a84). tests/ is stated byte-identical at 92c84b4, and the clone shows 50 files. |
| F-007 | 001 | fixed | Unchanged. 503 with `SPIKE-004 BUSY` and 200 with `SPIKE-004 DONE`. |
| F-008 | 001 | fixed | Unchanged. TASK-002 AC6 put-back, with entry names and fingerprint equal to before. |
| F-009 | 001 | fixed | Unchanged. TASK-003 AC7 requires confirmation before the re-score, never by the reader's builder. |
| F-010 | 002 | fixed | Unchanged. The Q-093 A precondition is met: 3d70a84 is the first parent of Base-sha, and S10 is kept. |
| F-011 | 003 | fixed | Unchanged. The AC5 exact-count bursts and the stored-count oracle remain. |
| F-012 | 003 | fixed | Unchanged. AC4 and AC5 account isolation remains. |
| F-013 | 004 | fixed | Unchanged. The Q-096 one-re-run rule is consistent in TASK-001 AC1, S1 and S3. |
| F-014 | 004 | fixed | Unchanged. RISK-214 is named with komy as acceptance owner and cites Q-097. |
| F-015 | 005 | withdrawn | Moot. The gap concerned run 1 of TASK-001 AC1. Under Q-099, TASK-001 was executed at 3d70a84 and is not re-run, so that situation can no longer arise in this slice. TASK-003's CI run falls under S3, which carries the Q-096 exception in general terms. |
| F-016 | 005 | withdrawn | Not fixed in v006. Superseded by F-017, which restates the same gap against v006, so it stays open under the new number rather than being dropped. |
