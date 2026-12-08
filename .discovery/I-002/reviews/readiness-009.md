# Review - readiness pass 009

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: readiness
Pass: 009
Reviewer-role: independent-challenger
Fresh-context: yes
Candidate: baselines/handoff/v009
Candidate-hash: sha256:91b9d16c42c7915baa61de6d9efdc55dec03f308321e29b0b3a5ce38fbd6b45d
Inputs: .discovery/I-002/baselines/handoff/v009/ (MANIFEST.md; artifacts/07-execution-handoff.md read in full; the DEC files were listed but not read). Charter .discovery/_toolkit/roles/independent-challenger.md; template .discovery/_toolkit/templates/initiative/REVIEW.md; CLAUDE.md. Earlier pass reviews/readiness-008.md read in full; it carries F-001 to F-021 and raised F-022. For comparison only, I read the TASK-004 section and the "eleventh-hour" carried item of the previous frozen packet, baselines/handoff/v008. In the initiative MANIFEST.md I read only the Q-104 to Q-106 question rows, the Latest-handoff line and the v008 rejection and v009 transition rows. The execution clone /home/user/nakuru-poultry-platform was read with file reads only (no shell): apps/numreader/reader.py in full; apps/numreader/sentence_set/en.json around en-nf-009; and searches of en.json and sw.json for bare number words, Swahili tens words and scale-word remainders. Not checked here: the aggregate hash (I have no shell; it matches the dispatch and the initiative MANIFEST.md Latest-handoff line), `git ls-remote`, and the CI logs. The dispatch contained no drafts or author reasoning, and none were used.
Verdict: READY WITH ACCEPTED RISKS
Residual-risks: RISK-001, RISK-002, RISK-003, RISK-004, RISK-005, RISK-007, RISK-008, RISK-010, RISK-011, RISK-012, RISK-013, RISK-014, RISK-201, RISK-203, RISK-206, RISK-208

## Residual risks named for the human decision

- The ids in the `Residual-risks:` header are the MANIFEST "Risks" entries that the packet links to SLICE-002. None of them changed from v008.
- RISK-214 is named only in prose: `sensitive_workflows=enabled` was set without the toolkit's live acceptance run. komy accepted it as Q-097. It has no MANIFEST "Risks" entry, so it appears here and not in the header.
- The TASK-010 exposure is also named only in prose. During the sitting the planner is switched on on the internet-reachable hosted test copy, so a stranger could type real answers. It has no RISK entry. If komy wants one, the lead records it before approval.
- komy (risk-owner, and data-owner for the TASK-010 exposure) is the acceptance owner for every item above. This verdict only names them; a human accepts them.
- The lead still has to tell komy that MANIFEST "Profile-rationale" shows the fail-closed wording, as the packet header says.

## What v009 changed, checked against the repository

- Why v009 exists: execution rejected v008 on 2026-12-06T18:59:51Z (building-team T-015, planner pass 1). v008's TASK-004 AC4 required "The eleventh-hour repair saved the roof." to return 11. That sentence is frozen-set number-free sentence en-nf-009, and AC3 requires it to pass unchanged and stay byte-identical. So the two criteria could not both hold. Readiness-008 missed this contradiction. Because of that miss, this pass checked each of TASK-004's criteria against what the frozen set actually contains (below).
- Q-106 was answered by komy with a receipt (user-turn:2026-12-06/No number: it's an expression (Recommended)). In the repository, en.json line 2200 is en-nf-009, the "eleventh-hour" sentence, marked as a trap. The reader at Base-sha has no ordinals above "tenth", so it returns nothing for that sentence today. v009 applies the answer in every place it matters:
  - the slice-wide carried item;
  - TASK-004 In-scope, Fixed-decisions and Delegated-choices (telling the idiom from a real ordinal is delegated, provided AC3 and AC4 hold);
  - AC1 form (2), which now asks for ordinals "used as ordinals, not inside an idiom";
  - AC4, where en-nf-009 now returns no number, while "eleventh day" returns 11 and "twelfth week" returns 12;
  - TASK-007 AC3, where the "eleventh-hour" good text is expected to be shown.
  
  AC3 and AC4 are now consistent. The new rule only makes a non-quantity idiom silent, so a wrong plan number cannot get past the check through it.
- Other criteria checked against the frozen set, so that no second AC3 conflict is hidden:
  - Form (5), Swahili tens with no scale word: every Swahili tens word in sw.json (lines 1373, 1447, 1465, 1733, 1831) sits under elfu or mia. So the "kumi na mbili" = 12 rule cannot change any frozen-set expected value.
  - Form (1), remainder under laki, elfu or milioni: the only frozen-set "scale ... na ..." expression is "elfu arobaini na tano" (45000). It is tens-headed, and the reader at Base-sha already treats that case separately from a unit-headed remainder. No conflict.
  - Form (4), bare English number words: every frozen-set English number word appears either with a scale word or in a fixed phrase ("One third", "Three quarters"). Two with-number sentences use "one" as a pronoun: en.json line 1877 ("half in the small one") and line 1928 ("the third one is vaccination"). Under AC3 the changed reader must keep these silent. This is feasible, and the pronoun rule is already delegated. If it cannot be done, that is S1, not a guess. This is a note for the planner, not a finding.
- Nothing else in the packet differs from v008 in a way that affects readiness. F-022's subject, TASK-005 AC4, is word for word as in v008.

## Other checks that still hold

- Repository, Target-branch and Base-sha 7d076b3f88de15704e8e3352cf4dde0948ad658b are present. The blocking-questions list is empty. Q-106 sits among the answered items, with its receipt.
- Every task has 6 or 7 criteria. Each traces to SLICE-002, its FR, NFR, RISK and ADR ids, and its VER ids, and names environment, fixtures, tolerance, method and evidence owner.
- Out-of-scope work is explicit for each task and for the slice as a whole. No source file or estimate is prescribed beyond what ADR-015 and komy's Q-104 reading make contractual.
- The readiness-008 feasibility notes for Q-103, Q-104, Q-105 and the TASK-008 AC5 email oracle are unaffected by v009.

## Findings

### F-023 - [low] TASK-005 AC4's no-read test still does not say that the unchanged shared middleware is outside what it instruments (F-022 carried)
- Where: 07-execution-handoff.md TASK-005 AC4. The criterion says "the planner's handling of these requests reads neither `request.user` nor the session's contents". The method says "fails on any read ... during planner handling". The tolerance says "by planner code". Repository: apps/parties/middleware.py SessionPolicyMiddleware, which is kept byte-identical.
- Problem: v009 leaves this wording exactly as in v008. The existing middleware reads both objects before any view runs, for the signed-in, expired, revoked and ended-party states. A test that instruments the whole request would fail through code the builder may not touch.
- Why it matters: A tester could report this as S3 or S9, or narrow the test on his own. That is a small local choice, not a business or architecture decision, so the finding does not block.
- Requested change: In a later packet version, or as a note when the lead hands this packet over, state that the read check covers the planner's views and everything they call (template rendering and context processors included). It excludes the existing shared middleware that runs before the view.

## Closure of earlier findings
> One row per finding from every earlier pass. Closure is exactly one of fixed,
> withdrawn, disputed (the note answers the author's reason) or accepted-risk
> (the note cites the RISK-NNN a human accepted with pex.sh risk accept).

| Finding | Pass | Closure | Note |
| --- | --- | --- | --- |
| F-001 | 001 | fixed | Fixed in earlier versions. SLICE-001 matter, recorded in handoff v006, not carried. |
| F-002 | 001 | fixed | Fixed earlier. Thread values come back only through the environment (TASK-009 AC6, TASK-010 AC5), and app.env gets new entries only. |
| F-003 | 001 | fixed | Fixed earlier. Reader gaps are closed by TASK-004 forms (1) to (5). What is left stays within RISK-003. |
| F-004 | 001 | fixed | Fixed earlier. TASK-010 keeps the client-side timing, the hold window and the attempt rule. The 2.0-second limit is never relaxed. |
| F-005 | 001 | fixed | Fixed earlier. The waiting address does not come back. The TASK-010 exposure is named in prose with komy as owner. |
| F-006 | 001 | fixed | Fixed earlier. TASK-009 AC5 compares the 462 Base-sha test ids across two runs. |
| F-007 | 001 | fixed | Fixed earlier. SLICE-001 matter, not carried. |
| F-008 | 001 | fixed | Fixed earlier. The put-back discipline stays in TASK-010 AC1 and AC6. |
| F-009 | 001 | fixed | Fixed earlier. TASK-004 AC6 keeps confirmation before the re-score, never by the builder. |
| F-010 | 002 | fixed | Fixed earlier. S10 still routes a threaded-run failure to komy. |
| F-011 | 003 | fixed | Fixed earlier. SLICE-001 matter, not carried. |
| F-012 | 003 | fixed | Fixed earlier. SLICE-001 matter, not carried. |
| F-013 | 004 | fixed | Fixed earlier. S3 states that no re-run rule applies, with the reason. |
| F-014 | 004 | fixed | RISK-214 is still named in prose with komy as acceptance owner and cites Q-097. |
| F-015 | 005 | withdrawn | Moot, as readiness-006 recorded. Unchanged. |
| F-016 | 005 | withdrawn | Superseded by F-017, as readiness-006 recorded. |
| F-017 | 006 | fixed | The header still cites the 2026-12-04T18:36:23Z transition row and the Profile-rationale wording. |
| F-018 | 006 | fixed | Only TASK-004 to TASK-010 are to be planned and run. |
| F-019 | 007 | fixed | The Q-104 line-136 insertion rule is unchanged in v009 and still consistent across Prohibited-paths (1), S4 and TASK-009. |
| F-020 | 007 | fixed | Q-105 is unchanged. TASK-005 AC4 still expects zero cookies and no identity read. |
| F-021 | 007 | fixed | The TASK-008 AC5 email oracle is unchanged in v009. |
| F-022 | 008 | withdrawn | Not addressed in v009 and still valid. It is superseded by F-023, which carries the same low-severity matter against v009's text so it stays tracked. |
