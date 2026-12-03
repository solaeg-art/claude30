# Review - requirements pass 003

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: requirements
Pass: 003
Reviewer-role: independent-challenger
Fresh-context: yes
Candidate: baselines/requirements/v003
Candidate-hash: sha256:29c31ace7a6738ac194eea0cf33820ddaaaedc407dd093de0388d9128dc96ae6
Inputs: .discovery/I-002/baselines/requirements/v003/ (MANIFEST.md; artifacts/02-requirements.md read in full; artifacts/00-brief.md conflicts, non-goals, questions and assumptions sections; artifacts/01-stakeholders.md glossary and source-register rows by search; artifacts/evidence/SRC-031, SRC-032, SRC-033 and SRC-034 read in full); .discovery/_toolkit/roles/independent-challenger.md; .discovery/_toolkit/discovery-flow.md (Gate 2); .discovery/_toolkit/templates/initiative/REVIEW.md; project CLAUDE.md; .discovery/I-002/MANIFEST.md (read only to check question states, answers, receipts and assumptions, as named in the dispatch); prior reviews .discovery/I-002/reviews/requirements-001.md (through pass 002's closure table) and requirements-002.md. The drafts/ directory was not opened or used. The dispatch contained no drafts or author reasoning. The aggregate hash is taken from the dispatch and MANIFEST.md; this reviewer has no shell and did not recompute it.
Verdict: CHANGES_REQUESTED
Residual-risks: none

## Summary
The rework closes all eight pass-002 findings in substance. Q-058, Q-017
and Q-059 are answered, and the text now agrees with those answers. The
"last visit" definition is written out, and it matches word for word
the answer komy later recorded for Q-060 (option a). Numbers written as
words, equipment counts, the BR-005 example and the evidence records for
platform facts are all handled.

Two things still stop a PASS:

- F-023: the frozen text was written before Q-060 was answered. It still
  says its own approval precondition 5 is "Not met", and it lists PQ-60 as
  an open blocking question on four must-priority requirements. So komy
  would approve a hash that says it is not ready for approval. The fix is
  mechanical: no requirement content changes.
- F-024: the promise "no copy of a plan exists anywhere more than 31 days
  after the last visit" (BR-005, FR-011 notice) is not squared with the AI
  provider's own copy, whose keeping period is left to Gate 3. Only komy,
  as data-owner, can decide this. Design work cannot settle it.

## Findings

### F-023 - [medium] The frozen text treats Q-060 as unanswered and declares its own approval precondition unmet; its evidence status is stale
- Where: 02-requirements.md status note ("The analyst proposes one new blocking question, PQ-60"), "Last visit, stated once" ("analyst proposal for komy to confirm, PQ-60"), "Approval preconditions" item 5 ("**Not met.**"), BR-005 / FR-004 / FR-006 / FR-011 `Open-questions: PQ-60`, FR-004 Source ("analyst proposal ... (PQ-60)"), "Open questions" table row PQ-60, "Answered since review pass 002" (SRC-031 "proposed"), "Where planner data may sit" lead-in ("Until those records exist, the facts rest on the analyst's read-only inspection"), "Notes for the lead" (PQ-60, evidence records to write); 00-brief.md conflicts item 15 and "Questions raised at Gate 1" (PQ-60 "newly proposed"; SRC-032 and SRC-034 "proposed"); 01-stakeholders.md source register rows SRC-031 to SRC-034 ("Proposed; the researcher writes the record"); MANIFEST Q-060 (answered a, receipt "Q-060 a, push"), Latest-handoff ("Q-058..Q-060 answered")
- Problem: MANIFEST records Q-060 as answered with option a. The answer's content is identical to the candidate's "Last visit, stated once" definition. The frozen text, however, still:
  - presents the definition as an analyst proposal awaiting confirmation;
  - lists PQ-60 as an open blocking question on four must-priority requirements;
  - marks approval precondition 5 "Not met". The section is introduced with "These must be true before the lead asks komy to approve the requirements";
  - has no evidence record for komy's Q-060 answer. SRC-031's own text says "Q-060 ... is still open".
  The candidate also still calls SRC-031 to SRC-034 "proposed" records that do not exist yet. In fact all four are in the frozen bundle.
- Why it matters: Under discovery-flow.md Gate 2 step 6, komy approves this exact hash. That hash would say approval may not yet be asked, and it would carry a blocking question on must-priority requirements into Gate 6. Gate 6 requires an empty blocking-question list, and the planner traces to the approved baseline. Pass 002 (F-015) asked for this same thing: answer the question before the freeze, so the approved hash is not stale. On a sensitive, fail-closed initiative, the approved record should match the decisions it rests on.
- Requested change:
  - Record komy's Q-060 answer as an evidence record. Cite it where the definition is used (status note, FR-004 Source, BR-005, FR-006, FR-011, FR-013, RISK-005, glossary).
  - Mark approval precondition 5 met and drop the PQ-60 open-question entries.
  - Bring the SRC-031 to SRC-034 status in the brief, the source register and the requirements in line with the records as frozen. That includes the retrieval caveat they carry: read from the working tree, uncommitted changes not ruled out.
  - Then freeze a new candidate. No requirement content needs to change for this finding.

### F-024 - [medium] "No copy anywhere after 31 days" is not squared with the AI provider's own copy, whose period is deferred to Gate 3
- Where: 02-requirements.md BR-005 Statement and Acceptance-oracle; FR-011 Statement and Acceptance-oracle; "Deletion and backup limits, stated once"; target process step 9; "Where planner data may sit" (AI provider row: "the provider's actual period is not yet in any evidence record and is confirmed at Gate 3"); FR-006; RISK-010 Treatment ("the remaining exposure is the AI provider's own keeping period, confirmed at Gate 3"); LP-P7; MANIFEST Q-038, Q-058
- Problem: Q-058 b and BR-005 promise that no copy of a plan exists "anywhere" more than 31 days after the last visit. The FR-011 notice tells the farmer the same. The farmer's answers go to Anthropic, and the plan text comes back from Anthropic, so the provider holds a copy of the plan. That copy is governed only by "Claude is used with its shortest keeping setting". Nothing records how long that setting is. Nothing says whether the provider may keep some requests longer, for example for its own safety review. Nothing makes the 31-day limit a condition of the LP-P7 processing terms. The BR-005 oracle and VER-019 test backups, logs and the planner's records, but not the provider's copy. So the candidate does not say what happens if the provider's period is longer than 31 days. Either the must-priority promise and the notice become untrue, or the planner cannot launch. Neither outcome is stated.
- Why it matters: This is the core privacy promise shown to farmers on a sensitive initiative. Whether "anywhere" covers the overseas processor is a data-owner decision. If it is left to Gate 3, the designer would have to either weaken a must-priority promise or invent a launch block. The rule against pre-empting decisions runs both ways: Gate 3 should not settle a business promise either.
- Requested change: Have the data-owner state whether the 31-day "anywhere" promise covers the AI provider's copy.
  - If it does: make a provider keeping period that fits inside it a stated launch condition. One way is through the LP-P7 terms, with an oracle and an owner. Note that a provider period counted from the request ends no later than a period counted from the last visit. Then say what happens if no such setting is available.
  - If it does not: narrow BR-005, FR-011 and the status note so that the promise excludes the provider's copy, and state the provider's period separately in the notice.
  - Either way, align RISK-010 and VER-019 or VER-020.

## Observations (not findings)
- SRC-032 to SRC-034 were read from the working tree, not with `git show`, and their records say uncommitted changes could not be ruled out. The source register in 01-stakeholders.md still describes them as "analyst read at the base SHA" with high confidence. Fixing the wording under F-023 would also address this.
- SRC-034 says company registration, ODPC registration and a DPIA (data protection impact assessment) sit outside the platform build and "gate financing" only. The planner sends personal data abroad. The candidate leaves the question of whether these apply to the lawyer's check of the data handling (LP-P4), which is acceptable. The lead may want to name them explicitly when briefing the lawyer.
- LP-P6 requires all of the platform's LP-1 to LP-11. SRC-034 quotes only LP-1, LP-4, LP-5, LP-6a, LP-6b and LP-11, so the others are cited without a quoted record.
- The equipment-counts row in "Kinds of number in a plan" is marked "decided", yet it rests on the analyst's reading of Q-002. The translator writing the Swahili county note (LP-P3) also rests on the analyst's reading. The candidate asks komy to confirm both at approval. The lead should put both in the approval brief explicitly.
- The pass-002 observations still apply as lead actions:
  - MANIFEST "Specialist consultations" is still empty.
  - The Profile, Framing and Policy receipts still quote what look like I-001 question numbers.
  - Mixed receipts on Q-033, Q-034, Q-039, Q-040, Q-045, Q-046 and Q-050.

## Closure of earlier findings
> One row per finding from every earlier pass. Closure is exactly one of fixed,
> withdrawn, disputed (the note answers the author's reason) or accepted-risk
> (the note cites the RISK-NNN a human accepted with pex.sh risk accept).

F-001 to F-014 (pass 001) were closed in requirements-002.md and are not
reopened. The rows below close every finding still open after pass 002.

| Finding | Pass | Closure | Note |
| --- | --- | --- | --- |
| F-001 | 001 | fixed | Closed as fixed in requirements-002.md and not reopened. Q-036 and Q-037 are answered. BR-007 and FR-011 still carry the notice, lawful basis, privacy contact and the lawyer-checked exception for Claude in v003. The launch-timing part, raised as F-016, is now fixed too. |
| F-002 | 001 | fixed | Closed as fixed in requirements-002.md and not reopened. "Where planner data may sit" names every place with its limit. The backup start-point part, raised as F-015, is now fixed. The AI provider's copy under the "anywhere" promise is raised as new F-024. |
| F-003 | 001 | fixed | Closed as fixed in requirements-002.md and not reopened. In v003, FR-002 and FR-005 still state the Q-039 contents and deep litter only. |
| F-004 | 001 | fixed | Closed as fixed in requirements-002.md and not reopened. "Kinds of number in a plan" lists every kind with its checker. Equipment counts (F-020) are now included. |
| F-005 | 001 | fixed | Closed as fixed in requirements-002.md and not reopened. NFR-006 and FR-012 still measure the check, and numbers in words (F-019) are now covered. |
| F-006 | 001 | fixed | Closed as fixed in requirements-002.md and not reopened. Q-015 and Q-042 are reflected in BR-001, LP-P3, LP-P4 and VER-017. |
| F-007 | 001 | fixed | Closed as fixed in requirements-002.md and not reopened. BR-008, RISK-011 and VER-026 still carry Q-043. |
| F-008 | 001 | fixed | Closed as fixed in requirements-002.md and not reopened. The read-back is recorded as Q-051 to Q-054. Approval preconditions 1 and 2 are met. The stale precondition 5 is raised as F-023. |
| F-009 | 001 | fixed | Closed as fixed in requirements-002.md and not reopened. Units (Q-045), ranges from the checked rules and the FR-015 conflict behaviour (Q-046) are unchanged in v003. |
| F-010 | 001 | fixed | Closed as fixed in requirements-002.md and not reopened. The guardrail counts (FR-012, FR-014) remain. PA-01 and PA-02 are now recorded in MANIFEST as A-001 and A-002. |
| F-011 | 001 | fixed | Closed as fixed in requirements-002.md and not reopened. FR-013 and VER-022 remain, and A-003 is now validated by komy (SRC-031). |
| F-012 | 001 | fixed | Closed as fixed in requirements-002.md and not reopened. Q-049 is reflected in BR-006, FR-008 and NFR-005 with the KES 25,000 cap and East Africa Time. |
| F-013 | 001 | fixed | Closed as fixed in requirements-002.md and not reopened. The 30/31-day leftover in the BR-005 example (F-021) is now fixed. |
| F-014 | 001 | fixed | Closed as fixed in requirements-002.md and not reopened. LP-P1 to LP-P5 name the specialists. CON-002's coverage is correct. Recording the specialists in MANIFEST is still a lead action (see observations). |
| F-015 | 002 | fixed | Q-058 answered b (SRC-031), keeping the Q-038 promise. The backups row, BR-005, FR-006, FR-011, RISK-010, VER-019, target step 9 and the glossary "Backup" entry now state one limit: no copy in any backup or recovery archive more than 31 days after the last visit, and a restore does not reset the clock. The new RISK-014 names the restore trade-off and leaves only the method to Gate 3 and Gate 4. The AI provider's copy under the "anywhere" promise is raised separately as F-024. |
| F-016 | 002 | fixed | Q-017 answered a (SRC-031). New LP-P6 (the platform's LP-1 to LP-11) and LP-P7 (signed processing terms with Anthropic, owner komy as data-owner) are added. New BR-009 states that no real farmer answers arrive and there is no public access until all of LP-P1 to LP-P7 are met, with VER-028. BR-007 and RISK-009 are updated. |
| F-017 | 002 | fixed | Q-059 answered a (SRC-031): every expert check is done before launch, and "approximate" labels appear only on test copies. BR-002, BR-009, FR-005, VER-016, VER-028, the "Kinds of number" table and "Launch preconditions" now agree. |
| F-018 | 002 | fixed | "Last visit, stated once" defines what moves the clock and lists what does not: komy's help openings, link previews and other automated fetches, openings after deletion, and backup restores. It also covers forwarded links and a harm pause. FR-004, BR-005, FR-006, NFR-003 and VER-004 carry it into their oracles. The definition matches komy's recorded Q-060 answer (option a). That the frozen text still calls it an unconfirmed proposal is raised as F-023. |
| F-019 | 002 | fixed | FR-003 counts numbers in figures, in English or Swahili words, in mixed forms and as amount words. NFR-006 requires at least 10 bad and 10 good word-form texts per language. VER-003 covers them. |
| F-020 | 002 | fixed | Equipment counts (feeders, drinkers, nest boxes, perches, and chick feeders and drinkers) are now a listed kind of number with the livestock officer or vet as checker. They are covered in LP-P1, FR-005, BR-002 and RISK-008. That this rests on the analyst's reading of Q-002 is flagged for komy's confirmation at approval (see observations). |
| F-021 | 002 | fixed | The BR-005 example now separates due (10:00 on 31 March), removal by the 02:00 run on 1 April, and no copy anywhere from 10:00 on 1 April. This matches the oracle and NFR-003. |
| F-022 | 002 | fixed | The platform facts are now in evidence records SRC-032 (component check), SRC-033 (event log) and SRC-034 (LP-1 to LP-11), present in the frozen bundle. The candidate's stale "proposed" wording and the working-tree retrieval caveat are covered under F-023 and the observations. |
