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
Candidate-hash: sha256:ee5cb4d960b0ac548525eb591682cd8a577a90e1120050567ca3ee517a906e10
Inputs: .discovery/I-002/baselines/handoff/v004/ (artifacts/07-execution-handoff.md, artifacts/decisions/DEC-007.md, artifacts/decisions/DEC-012.md, MANIFEST.md); .discovery/I-002/MANIFEST.md (only to check Latest-handoff, Q-093 to Q-096, the risk acceptances and the 2026-12-04T18:36:23Z transition row); charter .discovery/_toolkit/roles/independent-challenger.md; .discovery/_toolkit/SYSTEM.md; .discovery/pex.config; template .discovery/_toolkit/templates/initiative/REVIEW.md; CLAUDE.md; earlier passes reviews/readiness-001.md, readiness-002.md, readiness-003.md; platform repository /home/user/nakuru-poultry-platform read-only (.git/HEAD, refs/heads/main and refs/remotes/origin/main all read 3d70a84c1dfb80278ca5a67ac576834a3b9ff460; apps/core/codes.py; apps/parties/auth.py; the file list under tests/). The aggregate hash could not be recomputed here (no shell); it matches the dispatch and MANIFEST.md Latest-handoff. No drafts or author reasoning were used; the dispatch contained none.
Verdict: READY WITH ACCEPTED RISKS
Residual-risks: RISK-003, RISK-012, RISK-203, RISK-208; and, not yet registered, the authorization of this sensitive initiative without the live sensitive acceptance run (F-014), which the lead must register and komy must accept with a receipt before `approve handoff`

Checks that hold: header, repository, target branch and Base-sha 3d70a84 are present, and the clone reads 3d70a84 on HEAD (refs/heads/main), local main and origin/main; both drift sections (caa931d8 -> 8888047 -> 3d70a84) are assessed packet-only with reasons, and the changed paths are carried into Prohibited-paths and the existing suite; the Q-093 A precondition is shown met at Base-sha, and apps/core/codes.py at 3d70a84 does run `check()` in one transaction with `select_for_update()`, with MAX_ATTEMPTS = 5 and `issue` unchanged, as the packet says; tests/ holds 50 files, as stated; the blocking-questions list is empty; every task has 5 to 7 criteria, each with exact inputs, an observable output, environment, fixtures, tolerance, method and evidence owner, tracing to SLICE-001, its requirements and VER ids; no source file or estimate is prescribed; the T-011 review notes are carried as notes, with reasons why none changes a criterion, and those reasons hold against the code I read; linked residual risks RISK-003, RISK-012, RISK-203 and RISK-208 are accepted by komy as risk-owner in MANIFEST.md "Risks". F-011 and F-012 are fixed. The two new findings below do not force the planner to invent a decision. They are recording gaps, and a human should settle them before `approve handoff`.

## Findings

### F-013 - [medium] Q-096 is filed as non-blocking, but whatever komy answers, it decides how TASK-001 AC1 is judged, and a "yes" after approval would need a new packet version
- Where: .discovery/I-002/baselines/handoff/v004/artifacts/07-execution-handoff.md, TASK-001 Open-questions, AC1 tolerance; S1 second clause; S3; TASK-002 AC6 (result rule); .discovery/I-002/MANIFEST.md Q-096 (non-blocking, open, needed "before the building team plans TASK-001")
- Problem: The packet names two existing tests known to fail now and then (tests/test_task001_access.py::test_ac2_supplier_scope and tests/test_task008_ops.py::test_ac1_alert_payloads_and_health_page_carry_no_personal_data). AC1 allows zero failures and no re-run. Under S1, a Base-sha test that fails in run 2 is a SPIKE-004 "no", and under TASK-002 AC6 the written result is "no" unless TASK-001 AC1 holds. So as frozen, a known random failure of one of these tests writes SPIKE-004 "no" and points the work back to planning for DEC-012 Option B and a new sponsor answer. This is the same kind of problem as F-004 and F-010: chance, not the platform, deciding DEC-012. Q-096 asks whether to allow one re-run. But it is due after authorization ("before the building team plans TASK-001"), and a "yes" changes AC1, S1 and S3. Under Change control, execution cannot take in that change silently. It would need a new packet version, a new readiness pass and a new authorization.
- Why it matters: The question is not really non-blocking. Either it is answered "yes" later and the approved packet has to be redone, or it stays open and komy approves a stop-or-go criterion that a known random failure can trip. He should make that choice knowingly at approval, not find it out from a "no".
- Requested change: The lead puts Q-096 to komy (architect) before `approve handoff`, and explains this consequence. If he answers yes, re-freeze with the re-run rule in AC1, S1 and S3, and record both runs. If he answers no, or leaves it open, record that a lone failure of either test in run 2 is a SPIKE-004 "no" as the packet now says. Or state that such a failure goes to the lead as neither yes nor no until komy decides, the way S10 does, which would also need a re-freeze.

### F-014 - [medium] The packet says it can be authorized because sensitive work is enabled, but nobody has recorded accepting the risk of enabling it without the live acceptance run
- Where: 07-execution-handoff.md, header paragraph "Sensitive profile"; "Approvals and residual-risk acceptance"; .discovery/pex.config `sensitive_workflows=enabled` and its comment "Enabled by komy on 2026-12-04 without the live acceptance run; risk accepted by the owner"; .discovery/I-002/MANIFEST.md (Profile-rationale still says fail-closed; transition row 2026-12-04T18:36:23Z)
- Problem: SYSTEM.md non-negotiable 11 refuses handoff authorization for sensitive work "until the live sensitive acceptance run passes and the project enables it". The project enabled it without the run. The packet relies on that setting to say it can be authorized. The only record that the risk was accepted is a comment in pex.config, and SYSTEM.md says artifact text is never a receipt. The MANIFEST.md transition row quotes komy's words about sending v003 back, not about accepting this risk. MANIFEST.md "Risks" has no entry for it. The packet's residual-risk section does not name it, its effect (the execution team's permission limits are still UNVERIFIED for a sensitive initiative: SYSTEM.md "Honest limits"), or its owner.
- Why it matters: The charter requires every residual risk to be named with its human acceptance owner. This one bears directly on whether authorizing this sensitive handoff is legitimate. Without a receipt, the approval would rest on agent-written text.
- Requested change: Name this residual risk in the packet's residual-risk section, with komy as acceptance owner, or have the lead register it so a human can accept it with `pex.sh risk accept` and a direct receipt before `approve handoff`. If komy's own words accepting it already exist in a human-controlled record, cite that receipt. If neither can be done, the authorization should not go ahead on this basis.

## Closure of earlier findings
> One row per finding from every earlier pass. Closure is exactly one of fixed,
> withdrawn, disputed (the note answers the author's reason) or accepted-risk
> (the note cites the RISK-NNN a human accepted with pex.sh risk accept).

| Finding | Pass | Closure | Note |
| --- | --- | --- | --- |
| F-001 | 001 | fixed | Still fixed in v004. TASK-001 Constraints and Why-not-smaller say AC1 runs in the test process and is not a thread-safety check, and correctly note that the only existing test that starts threads (tests/test_codes_concurrency.py) calls codes.check directly. AC4 and AC5 run platform pages in threaded gunicorn. |
| F-002 | 001 | fixed | Still fixed. Route (c) only, new files only on the spike branch, new app.env entries only, DJANGO_SETTINGS_MODULE unchanged, the gunicorn.conf.py note kept, and Q-092 A under S8. Prohibited-paths, TASK-002 Out-of-scope, AC6 and AC7 agree. |
| F-003 | 001 | fixed | Still fixed. TASK-003 AC1 (2) carries every kind in requirements v012 "Kinds of number in a plan" in both languages. The remaining gap is filed under RISK-003 and NFR-006. |
| F-004 | 001 | fixed | Still fixed. Client-side timing, the hold window, repeated holds and the attempt rule are unchanged, and the 2.0-second limit is kept. |
| F-005 | 001 | fixed | Still fixed. The waiting-address exposure is named with komy as owner, and Q-091 B is cited. |
| F-006 | 001 | fixed | Still fixed. AC1 compares only the test ids at Base-sha (441 at 3d70a84) and lists new tests separately. |
| F-007 | 001 | fixed | Still fixed. 503 with `SPIKE-004 BUSY` and 200 with `SPIKE-004 DONE`, checked in TASK-002 AC3. |
| F-008 | 001 | fixed | Still fixed. The copy is put back with no thread values left, checked by TASK-002 AC6. |
| F-009 | 001 | fixed | Still fixed. TASK-003 AC7 requires a confirmation before the re-score, never by the reader's builder. |
| F-010 | 002 | fixed | The Q-093 A precondition is now met at Base-sha. The fix (T-011, pull request 11, merge 3d70a84) is in the code I read, with a row lock inside one transaction. S10 still routes a failure in (i) or (ii) to komy instead of a "no". |
| F-011 | 003 | fixed | AC5 adds 10 exact-count bursts per configuration: 4 simultaneous wrong codes, then the stored count read from the database read-only must equal 4 with the code present. Then either the right code is accepted, or a fifth wrong code deletes the code and the right code is refused. That shows a lost update directly. The S1 and S10 combination rule is unchanged, and S1 names both oracles. |
| F-012 | 003 | fixed | AC4 now keeps its sign-in steps away from AC5 accounts. AC5's isolation rule gives each burst a fresh, reserved account, with no other request naming it from issue to burst end, no waiting send at the start, and an end within the code's life. A breach makes the burst invalid and it is replaced, not counted as a failure. Isolation is recorded per burst (Documentation, Delegated-choices). |
