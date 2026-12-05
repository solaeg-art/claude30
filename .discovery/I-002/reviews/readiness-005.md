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
Candidate-hash: sha256:711b3642b9da6ca35305648fea93cb3eb24964483324e9c1fda7f7176919d81a
Inputs: .discovery/I-002/baselines/handoff/v005/ (artifacts/07-execution-handoff.md, artifacts/decisions/DEC-007.md and DEC-012.md listed in MANIFEST.md, MANIFEST.md); .discovery/I-002/MANIFEST.md (only to check Latest-handoff, Profile, Q-096, Q-097 and the 2026-12-04T18:36:23Z to 2026-12-05T04:44:23Z transition rows); charter .discovery/_toolkit/roles/independent-challenger.md; .discovery/_toolkit/SYSTEM.md; .discovery/pex.config; CLAUDE.md; earlier passes reviews/readiness-001.md to readiness-004.md (readiness-004 read in full; its closure table carries F-001 to F-012). The aggregate hash could not be recomputed here (no shell); it matches the dispatch and MANIFEST.md Latest-handoff. The platform repository was not re-read in this pass: v005 changes no Base-sha, drift assessment or code fact relative to v004, which readiness-004 checked against the clone. No drafts or author reasoning were used; the dispatch contained none.
Verdict: READY WITH ACCEPTED RISKS
Residual-risks: RISK-003, RISK-012, RISK-203, RISK-208 (accepted by komy as risk-owner, MANIFEST.md "Risks"); RISK-214 (sensitive_workflows=enabled without the live sensitive acceptance run; kept in packet prose, accepted by komy as risk-owner through MANIFEST.md Q-097, receipt user-turn:2026-12-05/Yes, I accept this risk)

Checks that hold: header, repository, target branch and Base-sha 3d70a84 are unchanged from v004 and still present; the blocking-questions list is empty; every task keeps 5 to 7 criteria, each with exact inputs, an observable output, environment, fixtures, tolerance, method and evidence owner, tracing to SLICE-001, its requirements and VER ids; no source file or estimate is prescribed; out-of-scope behaviour is explicit per task and in Prohibited-paths. The Q-096 one-re-run rule is written the same way in TASK-001 AC1 (tolerance and method), S1 and S3: only a lone failure of one of the two named tests at its one assertion, nothing else failing, one full `--create-db` re-run on the same commit and values, both runs recorded, and the zero tolerance otherwise; the tests themselves never change. TASK-002 AC6 (SPIKE-004 result rule) refers to TASK-001 AC1 as a whole, so it inherits the rule without a separate wording. Q-096 is recorded answered by komy as architect with a user-turn receipt, and the packet cites it rather than recording it. RISK-214 is named in "Approvals and residual-risk acceptance" with statement, effect, reduction, likelihood, impact, treatment and komy (risk-owner) as acceptance owner; the acceptance rests on MANIFEST.md Q-097 (blocking, answered "Yes, I accept this risk", receipt user-turn:2026-12-05), which is the direct-human receipt readiness-004 F-014 asked for, and the packet states it records no acceptance itself. The lead's choice to keep RISK-214 out of `pex.sh risk accept` is stated with a reason and does not let an agent accept a risk. F-013 and F-014 are fixed. The two new findings below are low; neither forces the planner to invent a business or architecture decision, and neither blocks the human decision.

## Findings

### F-015 - [low] A failure in run 1 (Base-sha, no values) that is not covered by the re-run rule has no stated route
- Where: 07-execution-handoff.md, TASK-001 AC1 (criterion and tolerance), S1 second clause, S3, S10
- Problem: The re-run rule now applies to run 1 as well as run 2. If run 1 at Base-sha shows any other failure, or a named test fails again on its re-run, the packet says "the zero tolerance above applies as written (S1, S3)". But S1's clause is about failures "with the values present" (run 2), and S3 is about a test "that passes at Base-sha". A test that fails at Base-sha in the tester's environment is neither. If it also fails in run 2, the tolerance "zero failures among the Base-sha test ids in run 2" would read as a SPIKE-004 "no", although the values did not cause it. That is the same kind of result S10 exists for (an existing defect, not a thread result). Main CI passed on 3d70a84, so this is unlikely.
- Why it matters: In that case the tester would have to guess whether to write "no" (S1), stop as an existing defect (S10 style), or treat it as a measurement-validity problem (S8). A wrong "no" sends DEC-012 back to Option B.
- Requested change: State what a run-1 failure outside the re-run rule means, for example that it goes to the lead as neither yes nor no, like S10. Do this at the next re-freeze, if there is one. Otherwise the lead tells komy about the gap when he approves.

### F-016 - [low] The header's citation for enabling sensitive work points to a record that no longer holds it, and the initiative's Profile-rationale still says fail-closed
- Where: 07-execution-handoff.md header paragraph "Sensitive profile" ("komy, commit 2aa7731, recorded in MANIFEST.md \"Latest-handoff\""); .discovery/I-002/MANIFEST.md Latest-handoff and Profile-rationale
- Problem: MANIFEST.md Latest-handoff now describes v005 and does not mention commit 2aa7731. The commit is recorded in the 2026-12-04T18:36:23Z transition row. Profile-rationale still reads "sensitive_workflows=fail-closed: handoff authorization is refused until the project enables sensitive work". So anyone reading the initiative record at approval sees a statement that contradicts the packet.
- Why it matters: This is a recording gap, not a decision gap. RISK-214 and Q-097 carry the real acceptance. But komy should not find an initiative record that says authorization is refused when he is asked to approve.
- Requested change: At the next re-freeze, the packet cites the transition row, not Latest-handoff. The lead tells komy that Profile-rationale reflects the setting on 2026-11-27 and has been superseded by the pex.config change and Q-097, or records a profile note through pex.sh if the script supports one. The candidate does not need to be re-frozen just for this.

## Closure of earlier findings
> One row per finding from every earlier pass. Closure is exactly one of fixed,
> withdrawn, disputed (the note answers the author's reason) or accepted-risk
> (the note cites the RISK-NNN a human accepted with pex.sh risk accept).

| Finding | Pass | Closure | Note |
| --- | --- | --- | --- |
| F-001 | 001 | fixed | Unchanged in v005. TASK-001 Constraints and Why-not-smaller still say AC1 is not a thread-safety check, and that AC4 and AC5 are. |
| F-002 | 001 | fixed | Unchanged. Route (c) only, new files only, new app.env entries only, gunicorn.conf.py note, Q-092 A under S8. |
| F-003 | 001 | fixed | Unchanged. TASK-003 AC1 (2) carries every kind of number in both languages, and the remaining gap is under RISK-003 and NFR-006. |
| F-004 | 001 | fixed | Unchanged. Client-side timing, hold window, attempt rule, 2.0-second limit never relaxed. |
| F-005 | 001 | fixed | Unchanged. The waiting-address exposure is named with komy as owner, under Q-091 B. |
| F-006 | 001 | fixed | Unchanged. AC1 compares the test ids at Base-sha (441), with new tests listed separately. |
| F-007 | 001 | fixed | Unchanged. 503 with `SPIKE-004 BUSY` and 200 with `SPIKE-004 DONE`. |
| F-008 | 001 | fixed | Unchanged. TASK-002 AC6 put-back with entry names and fingerprint equal to before. |
| F-009 | 001 | fixed | Unchanged. TASK-003 AC7 confirmation before re-score, never by the reader's builder. |
| F-010 | 002 | fixed | Unchanged. The Q-093 A precondition is met at Base-sha 3d70a84, and S10 still routes a failure in (i) or (ii) to komy. |
| F-011 | 003 | fixed | Unchanged. The AC5 exact-count bursts and the stored-count oracle remain. |
| F-012 | 003 | fixed | Unchanged. AC4 and AC5 account isolation, with invalid bursts replaced and recorded. |
| F-013 | 004 | fixed | komy (architect) answered Q-096 yes, with a user-turn receipt, before approval. The re-run rule is frozen consistently into TASK-001 AC1, S1 and S3, and both runs are recorded. The packet no longer depends on a post-approval answer. |
| F-014 | 004 | fixed | RISK-214 is named in the packet's residual-risk section with komy (risk-owner) as acceptance owner. The acceptance cites MANIFEST.md Q-097 with a direct user-turn receipt, and the packet records no acceptance itself. This is the option readiness-004 allowed ("cite that receipt"). |
