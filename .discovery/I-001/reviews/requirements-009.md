# Review - requirements pass 009

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: requirements
Pass: 009
Reviewer-role: independent-challenger
Fresh-context: yes
Candidate: baselines/requirements/v009
Candidate-hash: sha256:7b0d0f94f6bc41520618d89eeebe5db2e5e4ae4d4aadc97b46c266a14ef810f9
Inputs: .discovery/I-001/baselines/requirements/v009/ (MANIFEST.md, artifacts/00-brief.md, 01-stakeholders.md, 02-requirements.md, artifacts/evidence/SRC-040, SRC-041); .discovery/_toolkit/roles/independent-challenger.md; .discovery/_toolkit/templates/initiative/REVIEW.md; CLAUDE.md; .discovery/pex.config; reviews/requirements-001.md to requirements-008.md. F-001 to F-047 are closed here based on pass 008's closure table. They were re-checked only where v009 changed the text. The aggregate hash is the one given in the dispatch. The reviewer has no shell and could not recompute it; the per-file hashes are in the bundle MANIFEST.md. Drafts, the live initiative MANIFEST.md and the author's reasoning were not read. The dispatch contained no drafts or author reasoning.
Verdict: CHANGES_REQUESTED
Residual-risks: none

## Findings

### F-052 - [medium] Risk acceptances are written into the requirements as already made, which contradicts RISK-019's own Treatment and the empty Risks table
- Where: 02-requirements.md FR-017 Acceptance-oracle ("komy knowingly accepts that a practice on a test copy is not an end-to-end test ... (Q-064)"); RISK-019 Statement ("so that part is untested, which komy knowingly accepts (Q-064)") and Treatment ("for komy as risk-owner to accept or refuse at the Gate 2 approval"); VER-017 Method ("the real-server part stays untested, which komy knowingly accepts"); status note ("Every RISK `Treatment` ... are the analyst's proposals; komy decides them at that approval"); artifacts/evidence/SRC-041.md Analysis ("Part (b) reads as a risk acceptance now. Neither appears in the MANIFEST Risks table, which is empty") and Conflicts ("A risk acceptance stated inside a question answer, while the Risks table stays empty").
- Problem: the same risk is described as already accepted in three places and as still to be accepted or refused in RISK-019's Treatment. The acceptance rests on a "Q-064 suggestions" receipt. That is the lead's suggested wording, and the researcher rates it medium because it cannot be seen. The charter allows a risk to count as accepted only when a human accepts it in MANIFEST.md, and SRC-041 records that the Risks table is empty. FR-017's acceptance oracle also now includes a statement about what komy accepts. That is not an observable result a tester can check against the guide.
- Why it matters: at the Gate 2 approval komy may treat the untested production step as already settled and not weigh it as a decision. At Gate 6, a planner reading FR-017 could treat "komy knowingly accepts" as a recorded acceptance and leave it out of the residual risks that need a named human acceptance.
- Requested change: present the Q-064 part (b) acceptance everywhere as proposed, for komy as risk-owner to accept or refuse at approval, matching RISK-019's Treatment. Take the acceptance statements out of FR-017's acceptance oracle so that it only states checkable facts about the guide and the practice record. Leave the actual acceptance to the human record in MANIFEST.md.

### F-053 - [low] The deferred "missed practice is recorded as a risk komy accepts at launch" has no recorder, place or trigger, and assumes the answer
- Where: 02-requirements.md FR-017 Acceptance-oracle, RISK-019 Statement, VER-017 Method and the "The platform is not yet launched" exception row ("if it is not done by launch, the missed practice is recorded as a risk komy accepts at launch (Q-064)"); BR-001 (launch depends on LP-1 to LP-11, not on I-001); SRC-041 Analysis ("Part (a) defers a risk acceptance to launch").
- Problem: launch comes after the planning gates and after the building team hands over. The text does not say who notices that the practice is missing, where the risk is recorded (this initiative's MANIFEST.md, the platform's launch checklist, or somewhere else), or what happens if komy refuses it at that point. The wording "a risk komy accepts" also presumes the acceptance, when it should be a choice.
- Why it matters: without a recorder and a place, the missed practice can pass at launch with no record. That leaves RISK-019 treated on paper only, which F-045 and F-049 set out to prevent. The planner and tester also cannot tell whether recording it is part of the packet's work.
- Requested change: name who records the missed-practice risk, where, and what prompts it at launch. Say what follows if the risk-owner refuses it then, for example that the practice is done before the pages go public, or that launch goes ahead with RISK-019 untreated. Alternatively, raise it now as a named residual risk for the risk-owner to decide at approval.

Not raised as findings: the brief does not mention the SMS-outage risk or the recovery guide. The brief is a Gate 1 artifact, and the risk is fully carried in RISK-019, RISK-006, FR-017 and VER-017. Whether the guide itself, as opposed to the practice, must exist before the pages go public is covered by FR-017 being a "must" deliverable of I-001, delivered with the pages. "I-002 all suggestions" in the SRC-040 and SRC-041 receipts is outside this initiative.

## Closure of earlier findings
> One row per finding from every earlier pass. Closure is exactly one of fixed,
> withdrawn, disputed (the note answers the author's reason) or accepted-risk
> (the note cites the RISK-NNN a human accepted with pex.sh risk accept).

| Finding | Pass | Closure | Note |
| --- | --- | --- | --- |
| F-001 | 001 | fixed | Closed in pass 002; still holds. |
| F-002 | 001 | fixed | Closed in pass 002; still holds. |
| F-003 | 001 | fixed | Closed in pass 002; still holds. |
| F-004 | 001 | fixed | Closed in pass 002. |
| F-005 | 001 | fixed | Closed in pass 002. |
| F-006 | 001 | fixed | Closed in pass 002; FR-009 unchanged. |
| F-007 | 001 | fixed | Closed in pass 002. |
| F-008 | 001 | fixed | Closed in pass 002. |
| F-009 | 001 | fixed | Closed in pass 002. |
| F-010 | 001 | fixed | Closed in pass 002. |
| F-011 | 001 | fixed | Closed in pass 002; the provenance note is unchanged. |
| F-012 | 001 | fixed | Closed in pass 002. |
| F-013 | 001 | fixed | Closed in pass 002. |
| F-014 | 002 | fixed | Closed in pass 003. |
| F-015 | 002 | fixed | Closed in pass 003. |
| F-016 | 002 | fixed | Closed in pass 003. |
| F-017 | 002 | fixed | Closed in pass 003. |
| F-018 | 002 | fixed | Closed in pass 003. |
| F-019 | 002 | fixed | Closed in pass 003. |
| F-020 | 002 | fixed | Closed in pass 003. |
| F-021 | 002 | fixed | Closed in pass 003. |
| F-022 | 002 | fixed | Closed in pass 003. |
| F-023 | 002 | fixed | Closed in pass 003. |
| F-024 | 003 | fixed | Closed in pass 004. |
| F-025 | 003 | fixed | Closed in pass 004. |
| F-026 | 003 | fixed | Closed in pass 004. |
| F-027 | 003 | fixed | Closed in pass 004. |
| F-028 | 003 | fixed | Closed in pass 004. |
| F-029 | 003 | fixed | Closed in pass 004. The status note and the F-029 rework row now list Q-060 to Q-064. |
| F-030 | 004 | fixed | Closed in pass 005. |
| F-031 | 004 | fixed | Closed in pass 005; still marked as superseded by Q-058 option a. |
| F-032 | 004 | fixed | Closed in pass 005. |
| F-033 | 004 | fixed | Closed in pass 005. |
| F-034 | 004 | fixed | Closed in pass 005. |
| F-035 | 004 | fixed | Closed in pass 005. |
| F-036 | 005 | fixed | Closed in pass 006. |
| F-037 | 005 | fixed | Closed in pass 006. |
| F-038 | 005 | fixed | Closed in pass 006. |
| F-039 | 005 | fixed | Closed in pass 006. |
| F-040 | 005 | fixed | Closed in pass 006. |
| F-041 | 006 | fixed | Closed in pass 007. |
| F-042 | 006 | fixed | Closed in pass 007. |
| F-043 | 006 | fixed | Closed in pass 007. |
| F-044 | 006 | fixed | Closed in pass 007. |
| F-045 | 007 | fixed | Closed in pass 008. |
| F-046 | 007 | fixed | Closed in pass 008. |
| F-047 | 007 | fixed | Closed in pass 008. |
| F-048 | 008 | fixed | The SRC-040 and SRC-041 register rows match their records (medium, record exists). Rows SRC-001 to SRC-041 were spot-checked against the newest records and no lag was found. The rework row records the check as the last step. |
| F-049 | 008 | fixed | (a) Launch does not wait for the practice (Q-064, SRC-041). This is stated in FR-017, RISK-019, VER-017 and the "not yet launched" row. VER-017 now says "done once", matching Q-063. (b) RISK-019 and VER-017 state for the risk-owner that the test-copy drill does not reach the production host's console and that part is untested. How the acceptance is worded and recorded is raised as F-052 and F-053. |
| F-050 | 008 | fixed | RISK-019 now links FR-017 and is verified by VER-017. RISK-006 does the same. FR-017 is proposed as "must", with a rationale that follows the FR-005 rule. |
| F-051 | 008 | fixed | FR-014's statement now says "It always says" for the 7-day, no-cookies and YouTube clauses. Only the host-period sentence carries the Q-061 alternative. |
