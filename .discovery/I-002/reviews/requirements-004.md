# Review - requirements pass 004

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: requirements
Pass: 004
Reviewer-role: independent-challenger
Fresh-context: yes
Candidate: baselines/requirements/v004
Candidate-hash: sha256:5b981555f9759ba42d7d8503be29e1cafa4318391673efc15ba85effe84e7b64
Inputs: .discovery/I-002/baselines/requirements/v004/ (MANIFEST.md; artifacts/02-requirements.md read in full; artifacts/00-brief.md read in full; artifacts/01-stakeholders.md glossary and source register; artifacts/evidence/SRC-035 and SRC-036 read in full); .discovery/_toolkit/roles/independent-challenger.md; .discovery/_toolkit/discovery-flow.md; .discovery/_toolkit/templates/initiative/REVIEW.md; project CLAUDE.md; .discovery/I-002/MANIFEST.md (read only to check question states, answers, receipts, assumptions and the transition log, as the dispatch names it); prior reviews .discovery/I-002/reviews/requirements-001.md, requirements-002.md and requirements-003.md. The drafts/ directory was not opened or used. The dispatch contained no drafts or author reasoning. This reviewer has no shell and did not recompute the aggregate hash; it is taken from the dispatch, MANIFEST.md and the bundle manifest.
Verdict: PASS
Residual-risks: none

## Summary
The rework closes both pass-003 findings.

- F-023: the text now treats Q-060 as answered, and evidence record
  SRC-035 records it. Approval precondition 5 is marked met. The PQ-60
  entries are gone. SRC-031 to SRC-034 are no longer called "proposed",
  and their working-tree caveat is stated in the source register, the
  brief and "Where planner data may sit".
- F-024: komy answered Q-061 with option a (SRC-036). The promise
  "no copy anywhere more than 31 days after the last visit" now includes
  Anthropic's copy. LP-P7 is now a launch condition: the signed terms must
  state Anthropic's keeping period, its start point and any longer keeping
  Anthropic reserves for itself, and komy must record a dated check. The
  candidate also states what happens if no fitting period exists: LP-P7
  is not met, the planner stays closed, and changing the promise or the
  AI service needs a new decision by komy. BR-005, BR-009, FR-006, FR-011,
  RISK-010, VER-019, VER-020 and VER-028 match this.

On a fresh read of the whole candidate, I found no new contradiction,
untestable oracle, missing owner, or decision left to Gate 3 that a
human must make first. Every recorded blocking question is answered. The
open questions (Q-014, Q-018, Q-024 to Q-028, Q-030) are non-blocking,
and each has a stated default or a "should" priority. No finding blocks
komy's decision.

A PASS does not approve anything. komy, as product-owner, decides whether
to approve this exact hash. The observations below are for the lead's
approval brief and are not findings.

## Findings
None new in this pass.

## Observations (not findings)
- **Review pass count.** This is the fourth review pass at Gate 2.
  discovery-flow.md says that when a gate needs a third pass, the lead
  stops and asks the human whether the problem is the framing rather than
  the wording. Nothing in MANIFEST.md shows that this question was asked.
  The trend points to wording, since passes 002 to 004 found fewer and
  narrower problems each time. Still, the lead should make sure komy was
  asked, or ask him now.
- **The planner may never be able to launch.** LP-P7 depends on Anthropic
  offering signed terms whose keeping period ends within 31 days of the
  last visit. That includes any longer keeping Anthropic reserves for its
  own safety review. No evidence record shows that such terms are
  available (SRC-036 says this itself). The candidate handles the failure
  case: the planner stays closed. But this means design and build work
  could be done for a planner that cannot go public. The approval brief's
  consequence summary should say this plainly. The lead may also want
  Gate 3 to check Anthropic's available terms early, with a timeboxed
  spike, before design effort grows.
- **Analyst readings for komy to confirm at approval.** Four points rest
  on the analyst's reading, not on an answer from komy:
  - the vet checks the equipment counts (from Q-002; F-020);
  - the translator writes the Swahili county note (from Q-015);
  - the lawyer states whether ODPC registration and a DPIA are needed
    (from Q-016, LP-P4);
  - komy performs the LP-P7 keeping-period check (SRC-036).

  The candidate's "Notes for the lead" already lists them. They should
  appear in the approval brief as explicit points.
- **LP-P6 is only partly backed by evidence.** SRC-034 quotes only LP-1,
  LP-4, LP-5, LP-6a, LP-6b and LP-11. The candidate says correctly that a
  record quoting the other items is needed before VER-028 can pass, but
  not before approval.
- **Minor stale wording in 00-brief.md.** "Questions raised at Gate 1"
  still says "Open: Q-014 to Q-018". Later in the same paragraph it says
  Q-015, Q-016 and Q-017 are answered. This does not change any
  requirement.
- **Lead actions still open from earlier passes:**
  - MANIFEST "Specialist consultations" is still empty (pex.sh specialist
    require, required by launch, for LP-P1 to LP-P5);
  - the Profile, Framing and Policy receipts quote what look like I-001
    question numbers;
  - the receipts on Q-033, Q-034, Q-039, Q-040, Q-045, Q-046 and Q-050
    quote turns that include another initiative's approvals.

## Closure of earlier findings
> One row per finding from every earlier pass. Closure is exactly one of fixed,
> withdrawn, disputed (the note answers the author's reason) or accepted-risk
> (the note cites the RISK-NNN a human accepted with pex.sh risk accept).

| Finding | Pass | Closure | Note |
| --- | --- | --- | --- |
| F-001 | 001 | fixed | Closed in passes 002 and 003, and not reopened. In v004, BR-007 and FR-011 still carry the notice before submit, the lawful basis, the platform's privacy contact (Q-037) and the lawyer-checked exception for Claude (Q-036). BR-009, LP-P6 and LP-P7 still cover the launch timing (F-016). |
| F-002 | 001 | fixed | Closed in passes 002 and 003, and not reopened. "Where planner data may sit" names every place with its decided limit. The AI provider row now applies the 31-day limit through LP-P7 (F-024). |
| F-003 | 001 | fixed | Closed in passes 002 and 003, and not reopened. FR-002 and FR-005 still state the Q-039 contents, with deep litter only and cages as a non-goal. |
| F-004 | 001 | fixed | Closed in passes 002 and 003, and not reopened. "Kinds of number in a plan" still lists every kind with its checker, including ventilation, timings, the budget table and equipment counts. |
| F-005 | 001 | fixed | Closed in passes 002 and 003, and not reopened. NFR-006 still sets the measured test set (Q-041). FR-012 still counts withheld plans and alerts above 1 in 4 a day. |
| F-006 | 001 | fixed | Closed in passes 002 and 003, and not reopened. Q-015 and Q-042 are still reflected in BR-001, LP-P3, LP-P4 and VER-017. |
| F-007 | 001 | fixed | Closed in passes 002 and 003, and not reopened. BR-008, RISK-011 and VER-026 still carry Q-043 (county note, no siting distances). |
| F-008 | 001 | fixed | Closed in passes 002 and 003, and not reopened. The read-back is recorded as Q-051 to Q-054. In v004, approval preconditions 1 to 6 are all marked met, and that matches MANIFEST.md. |
| F-009 | 001 | fixed | Closed in passes 002 and 003, and not reopened. The units (Q-045), the ranges from the checked rules and the FR-015 conflict behaviour (Q-046) are unchanged. |
| F-010 | 001 | fixed | Closed in passes 002 and 003, and not reopened. The OUTCOME-001 harm and quality guardrails (FR-012, FR-014) remain. A-001 and A-002 are recorded in MANIFEST.md. |
| F-011 | 001 | fixed | Closed in passes 002 and 003, and not reopened. FR-013 and VER-022 remain. A-003 is validated. FR-013 now cites Q-060 for komy's help opening. |
| F-012 | 001 | fixed | Closed in passes 002 and 003, and not reopened. BR-006, FR-008 and NFR-005 still carry the KES 25,000 cap, the "cannot pass the cap" rule, the exchange rate komy sets by hand and East Africa Time. |
| F-013 | 001 | fixed | Closed in passes 002 and 003, and not reopened. The "Deletion and backup limits, stated once" section defines the two senses of 30 and 31 days, and the BR-005 oracle, FR-006 and NFR-003 agree with it. |
| F-014 | 001 | fixed | Closed in passes 002 and 003, and not reopened. LP-P1 to LP-P5 name the specialists, and CON-002's coverage is stated correctly. Recording the specialists in MANIFEST.md is still a lead action (see observations). |
| F-015 | 002 | fixed | Closed in pass 003 and not reopened. The Q-058 b limit, no copy anywhere more than 31 days after the last visit, is stated once and used throughout. In v004 it explicitly includes Anthropic's copy (Q-061). |
| F-016 | 002 | fixed | Closed in pass 003 and not reopened. BR-009, LP-P6, LP-P7 and VER-028 remain. LP-P7 now also carries the keeping-period condition. |
| F-017 | 002 | fixed | Closed in pass 003 and not reopened. Q-059 a still applies: every expert check is done before launch, and "approximate" labels appear on test copies only. BR-002, BR-009, FR-005, VER-016 and VER-028 agree. |
| F-018 | 002 | fixed | Closed in pass 003 and not reopened. "Last visit, stated once" is now confirmed by komy (Q-060 a, SRC-035). FR-004, BR-005, FR-006, NFR-003, VER-004 and the glossary carry it. |
| F-019 | 002 | fixed | Closed in pass 003 and not reopened. FR-003, NFR-006 and VER-003 still cover numbers written in words, in mixed forms and as amount words, in both languages. |
| F-020 | 002 | fixed | Closed in pass 003 and not reopened. Equipment counts remain a listed kind of number, with the vet as checker (LP-P1, FR-005). That this rests on the analyst's reading of Q-002 is flagged for the approval brief (see observations). |
| F-021 | 002 | fixed | Closed in pass 003 and not reopened. The BR-005 example still matches the oracle and NFR-003. It now also includes Anthropic's copy and a link-preview case. |
| F-022 | 002 | fixed | Closed in pass 003 and not reopened. SRC-032 to SRC-034 are cited as evidence records. In v004 their working-tree caveat is stated in the source register, in brief conflict 15 and in "Where planner data may sit". |
| F-023 | 003 | fixed | komy's Q-060 answer is recorded as SRC-035 and cited in the status note, "Last visit, stated once", BR-005, FR-004 (Source), FR-006, FR-011, FR-013, RISK-005 and the glossary. Approval precondition 5 is marked met. No PQ-60 open-question entry remains (BR-005, FR-006 and FR-011 say "none"; FR-004 lists only Q-026). The status note, the brief and the requirements all say no blocking question is open. SRC-031 to SRC-034 are no longer called "proposed", and their retrieval caveat is stated. |
| F-024 | 003 | fixed | komy answered Q-061 with option a (SRC-036): the 31-day promise includes Anthropic's copy. The new "Anthropic's copy, stated once" section and LP-P7 make it a launch condition. The signed terms must state the keeping period, its start point and any longer keeping Anthropic reserves, with komy's dated check that the period ends within 31 days of the last visit for every request and that production uses the setting the terms name. The candidate states the failure case (LP-P7 not met, planner stays closed, any change needs a new decision by komy) and the request-versus-last-visit timing point. BR-005 (statement, example and oracle), BR-009, FR-006, FR-011 (the notice states the period in the terms), RISK-009, RISK-010, VER-019, VER-020 and VER-028 are aligned. |
