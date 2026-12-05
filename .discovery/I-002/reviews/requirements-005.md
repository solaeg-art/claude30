# Review - requirements pass 005

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: requirements
Pass: 005
Reviewer-role: independent-challenger
Fresh-context: yes
Candidate: baselines/requirements/v005
Candidate-hash: sha256:ff1700b354cb27e0ab0fff115374556f9904557975be969e47352b01683e639f
Inputs: .discovery/I-002/baselines/requirements/v005/ (MANIFEST.md; artifacts/02-requirements.md read in full; artifacts/00-brief.md conflicts 11 to 17, profile recommendation and Gate 1 questions; artifacts/01-stakeholders.md AI provider row, glossary rows "Notice", "Launch precondition", "Flagged item", "Backup"; artifacts/decisions/DEC-001.md read in full; artifacts/evidence/SRC-037, SRC-038 and SRC-039 read in full); .discovery/_toolkit/roles/independent-challenger.md; .discovery/_toolkit/discovery-flow.md (principles and question rules); .discovery/_toolkit/templates/initiative/REVIEW.md; project CLAUDE.md; .discovery/I-002/MANIFEST.md (read only for question states, approvals, decisions and the Invalidations row, as the dispatch names it); prior reviews .discovery/I-002/reviews/requirements-001.md to requirements-004.md. The drafts/ directory was not opened or used. The dispatch contained no drafts or author reasoning. This reviewer has no shell and did not recompute the aggregate hash; it is taken from the dispatch, MANIFEST.md and the bundle manifest.
Verdict: CHANGES_REQUESTED
Residual-risks: none

## Summary
The reopen was handled well. komy re-answered Q-061 after SRC-037 showed
that no Anthropic arrangement ends every kept copy within 31 days. The
candidate now does what that answer asks:

- The 31-day "no copy anywhere" promise is limited to the platform:
  planner records, backups, recovery archive and logs.
- The notice states Anthropic's own keeping separately: normally 30 days,
  flagged items up to 2 years, copies required by law longer. It never
  says Anthropic's copy is gone within 31 days.
- LP-P7 is rebuilt around written acceptance of the terms, komy's dated
  check that the notice is true, and the lawyer's check of the transfer
  from Kenya.
- RISK-015 names what remains.

Every node in the Invalidations impact set has been reworked consistently,
as have the brief, the stakeholder map and the glossary. The SRC-038
additions are disclosed and kept out of the rules.

One new medium finding blocks a PASS (F-025). Q-038 says "Claude is used
with its shortest keeping setting", and the notice tells farmers this.
SRC-037 shows that for an ordinary account the only setting is 30 days.
Anything shorter needs an application to Anthropic, which may be refused.
The candidate does not say which of these "shortest" means, and no check
tests it. This is the honesty point the reopen was about, so it should be
settled before komy approves. F-026 to F-029 are low. They can be fixed in
the same rework or carried as approval-brief points.

## Findings

### F-025 - [medium] "Shortest keeping setting" has no checkable meaning after SRC-037, and the notice repeats it to farmers
- Where: 02-requirements.md: "Anthropic's copy, stated once" item (1); target process step 9; "Where planner data may sit" (AI provider row); FR-006 Statement; FR-011 Statement and Acceptance-oracle; LP-P7 part (b) ("the shortest available, Q-038"); VER-019 Method; VER-028 Method; RISK-010 and RISK-015 Treatment; MANIFEST Q-038.
- Problem: Q-038 was answered before SRC-037 existed. SRC-037 (analysis item 4) found that an ordinary (non-ZDR) account has no setting to shorten keeping below 30 days. Shorter keeping exists only through two routes:
  - Legacy ZDR: asked for through Anthropic's sales team, eligibility not published, no Covered Models, no calls from a browser.
  - Enterprise Frontier Safeguards: in beta, Anthropic decides eligibility, and komy must supply his own storage bucket.

  The candidate treats a shorter arrangement as an optional Gate 3 choice (Q-064, DEC-001). That implies the standard 30 days meets Q-038, but the candidate never says so. LP-P7 (b) says "the shortest available" without saying available to whom, or whether komy must first apply for ZDR or EFS. VER-019 and VER-028 only check that production uses the setting recorded under LP-P7, not that it is the shortest. FR-011 tells the farmer that Claude is "used with its shortest keeping setting".
- Why it matters: This rule can be read two ways, and both are bad:
  - "Shortest" means the shortest that Anthropic offers at all. Then picking standard keeping at Gate 3 breaks a must rule, and the notice sentence becomes untrue.
  - "Shortest" means the shortest an ordinary account offers. Then the rule is always met by default, and telling farmers "shortest" overstates what was done for them.

  Either way, Gate 3 or the tester would have to settle the meaning of a data-owner promise in a sensitive initiative. The charter rules out acceptance oracles that a person cannot check, and LP-P7 (b) currently is one.
- Requested change: Say what "shortest keeping setting" means now that SRC-037 is known. Base it on an owner answer: re-asking Q-038 is allowed because the evidence changed (discovery-flow "Never re-ask an answered question unless evidence changed"). The answer should say whether komy must ask Anthropic for a shorter arrangement before launch, and what happens if Anthropic refuses. Then:
  - give LP-P7 (b), VER-019 and VER-028 something a person can check, for example a record of what was asked for, what Anthropic offered, and what was chosen;
  - align the FR-011 notice sentence so that what it tells the farmer is true under that meaning.

  If komy prefers to leave the choice to DEC-001, the requirement still needs to say which outcomes satisfy Q-038.

### F-026 - [low] A refusal from Anthropic, including its spend limit, gives farmers "busy" for as long as it lasts, with no alert to komy
- Where: 02-requirements.md: FR-008 Dependencies (new in v005); target process step 10; exceptions "AI unavailable or its text fails the check"; FR-012 Statement and Acceptance-oracle; RISK-012.
- Problem: v005 adds Anthropic's Console spend limit as a possible second stop (SRC-038). It says a refusal is treated like any failed AI request, so the farmer sees the busy message. FR-012 alerts komy only when more than 1 plan in 4 in a day is withheld by the text check. Plans not made because the AI service did not answer are counted but never trigger an alert. SRC-038 shows how long such a refusal can last:
  - a limit komy sets refuses requests until he raises it or the month changes;
  - a tier cap pauses until 00:00 UTC on the 1st, which is 03:00 East Africa Time;
  - a limit in US dollars can be reached before the planner's KES check stops anything, if the exchange rate komy sets by hand drifts.

  The same gap applies to an expired key or a suspended account.
- Why it matters: The planner could show "busy" for weeks with nobody told. FR-012's own rationale ("a check that blocks every plan would otherwise stop the service silently") and RISK-012 exist to prevent exactly this. Q-041's alert ("more than 1 plan in 4 is stopped") may already have been meant to cover it. The candidate reads it narrowly.
- Requested change: Say whether komy is alerted when AI-service failures, or a spend-limit refusal in particular, pass a share or last beyond a set time. This can be an owner answer or an analyst proposal for komy to settle at approval. Otherwise, record the gap as accepted in RISK-012 or a new risk. Also note the 3-hour offset between Anthropic's UTC month and the planner's East Africa Time month wherever the second stop is described.

### F-027 - [low] A store that komy owns because of the Anthropic arrangement is not placed under either promise
- Where: 02-requirements.md: "Where planner data may sit" (claims to list "every place"); FR-006 ("'Every store' means the platform's places in that list"); BR-005 Statement; Q-064; DEC-001 Option B.
- Problem: SRC-037 shows that Enterprise Frontier Safeguards needs the customer's own Amazon S3 or Google Cloud Storage bucket. Sealed copies of requests and replies sit there for up to 28 days, and "old versions and some objects stay longer". Q-064 already allows Gate 3 to pick a zero-retention arrangement. If EFS is picked, planner data sits in storage komy owns and pays for, probably outside Kenya. The candidate does not say whether that bucket counts as:
  - the platform: then the 31-day promise and the Kenya-only rule apply, which needs a written exception and the lawyer's check; or
  - Anthropic's side: then it falls outside the promise.
- Why it matters: Which promise covers a store is a data-owner decision. Left open, the designer would decide it at Gate 3. "Some objects stay longer" could also quietly break the 31-day platform promise.
- Requested change: State which limit, promise and Kenya-only treatment apply to any store that komy owns or controls and that holds planner data because of the Anthropic arrangement. If that needs the owner, record a question for the data-owner, due before the DEC-001 decision.

### F-028 - [low] The notice wording about Anthropic is called "komy's words", but the evidence shows he chose an option label
- Where: 02-requirements.md: "Anthropic's copy, stated once" item (2) ("in komy's words"); "Where planner data may sit" (AI provider row, "in komy's words"); FR-011 Source; "Notes for the lead".
- Problem: SRC-039 says komy's words were only "Reopen I-002 requirements, option A, push". The detail recorded on Q-061 was written by the lead: 30 days normally, flagged items up to 2 years, legal copies longer, the lawyer checks the wording. It restates an options message that is not stored in the repository. SRC-039 flags this caveat and the lead's interest. The candidate presents the detail as komy's own wording.
- Why it matters: This text goes into a lawyer-checked legal notice on a sensitive initiative. The charter treats evidence weaker than the claim it supports as a defect.
- Requested change: State the basis of the wording accurately: komy chose option A, and the detail is the lead's recorded statement of that option. Add an explicit approval-brief point asking komy to confirm the notice content about Anthropic when he approves.

### F-029 - [low] The frozen DEC-001 contradicts the reopened requirements it sits beside
- Where: artifacts/decisions/DEC-001.md (title, Evidence citing SRC-036, "Why now", Option A cons, Defer, Recommendation); cited by 02-requirements.md "Anthropic's copy, stated once" item (1) and Q-064; MANIFEST Decisions row DEC-001 (proposed, Superseded-by none) and the Invalidations impact set (DEC-001 not listed).
- Problem: DEC-001 is part of this frozen candidate. It still frames the choice as making "Anthropic's copy gone within 31 days of the last visit". It cites the superseded SRC-036. Its recommendation depends on Anthropic's reserved keeping ending within 30 days, which SRC-037 shows cannot happen. The requirements send the arrangement choice to DEC-001. The candidate's "Notes for the lead" admit the record is stale, but nothing in the bundle or in MANIFEST marks it as not current.
- Why it matters: komy would approve a hash that includes a decision record built on an answer he has withdrawn. Gate 3 could put that stale record in front of him.
- Requested change: Make sure DEC-001 is superseded by a new proposal before Gate 3 presents it, or say plainly inside the candidate that the frozen DEC-001 does not reflect the reopened Q-061. This is mostly a lead action and does not block approval on its own.

## Observations (not findings)
- **Fifth review pass.** As pass 004 noted, discovery-flow asks the lead to
  stop at a third pass and ask whether the problem is the framing. This
  pass was caused by new evidence, not by unclear wording, and the
  remaining findings are narrow.
- **Confirmations from the v004 approval are not carried over.** komy's
  v004 approval (MANIFEST Approvals) confirmed four analyst readings: the
  vet checks equipment counts, the translator writes the Swahili county
  note, the lawyer states whether ODPC registration and a DPIA are needed,
  and komy does the LP-P7 check. v005 still says "komy may confirm at
  approval" for the first three, without citing that confirmation. The
  fourth point now means something different. LP-P7 (b) is now a check
  that the notice is true, not a check of the keeping period. So it
  correctly goes back into the approval brief.
- **Q-064 status.** The candidate calls Q-064 "proposed", but MANIFEST
  already records it as an open non-blocking Gate 3 question. It is
  correctly non-blocking: the notice either way must be true (FR-011, LP-P7
  b), and that is checked before launch.
- **"Normally 30 days" rests on medium-confidence evidence.** SRC-037
  could not reach Anthropic's own retention article. It did not find what
  the 30 days count from, and it notes that the API documentation says
  content "is not retained by default". The quotes also came through a
  summarising fetch tool. LP-P7 (b) and (a) are the right safeguards. komy
  or the lawyer should compare the live pages before accepting the terms.
- **Lead actions still open from earlier passes:** the MANIFEST "Specialist
  consultations" table is still empty for LP-P1 to LP-P5. The Profile,
  Framing and Policy receipts quote what look like I-001 numbers. The
  receipts on Q-033, Q-034, Q-039, Q-040, Q-045, Q-046 and Q-050 quote
  turns that include another initiative's approvals. LP-P6 still needs a
  record quoting LP-2, LP-3 and LP-7 to LP-10 before VER-028 can pass.
- **Brief wording.** "Open: Q-014 to Q-018" in 00-brief.md "Questions
  raised at Gate 1" is still stale, as noted in pass 004. It changes no
  requirement.

## Closure of earlier findings
> One row per finding from every earlier pass. Closure is exactly one of fixed,
> withdrawn, disputed (the note answers the author's reason) or accepted-risk
> (the note cites the RISK-NNN a human accepted with pex.sh risk accept).

| Finding | Pass | Closure | Note |
| --- | --- | --- | --- |
| F-001 | 001 | fixed | Still fixed in v005. BR-007 and FR-011 keep the notice before submit, the lawful basis, the platform's privacy contact (Q-037) and the lawyer-checked exception for Claude outside Kenya (Q-036). The notice now also states Anthropic's keeping, and the lawyer checks that wording and the transfer (LP-P4, LP-P7). |
| F-002 | 001 | fixed | Still fixed in v005. "Where planner data may sit" names every platform place with its limit. The AI provider row now states that Anthropic's copy is outside the 31-day promise and gives the published keeping (SRC-037). F-027 raises one new possible place. |
| F-003 | 001 | fixed | Not affected by the reopen. FR-002 and FR-005 still state the Q-039 contents, deep litter only, no cages. |
| F-004 | 001 | fixed | Not affected by the reopen. "Kinds of number in a plan" still lists every kind with its checker. |
| F-005 | 001 | fixed | Not affected by the reopen. NFR-006 still sets the measured test set (Q-041), and FR-012 counts withheld plans with the 1-in-4 alert. F-026 is a separate gap about AI-service failures. |
| F-006 | 001 | fixed | Not affected by the reopen. Q-015 and Q-042 are reflected in BR-001, LP-P3, LP-P4 and VER-017. |
| F-007 | 001 | fixed | Not affected by the reopen. BR-008, RISK-011 and VER-026 carry Q-043. |
| F-008 | 001 | fixed | Read-back recorded as Q-051 to Q-054. Approval preconditions 1 to 6 are marked met. Precondition 6 now records the Q-061 re-answer (SRC-039), which matches MANIFEST. |
| F-009 | 001 | fixed | Not affected by the reopen. Units (Q-045), ranges from the checked rules and FR-015 (Q-046) are unchanged. |
| F-010 | 001 | fixed | Not affected by the reopen. The harm and quality guardrails (FR-012, FR-014) remain. A-001 and A-002 are recorded. |
| F-011 | 001 | fixed | Not affected by the reopen. FR-013 and VER-022 remain. A-003 is validated. |
| F-012 | 001 | fixed | BR-006, FR-008 and NFR-005 keep the KES 25,000 cap, the "cannot pass the cap" rule, the exchange rate set by hand and East Africa Time. Anthropic's spend limit is added only as a possible second stop and does not replace the rule. |
| F-013 | 001 | fixed | The two senses of 30 and 31 days are still stated once and used consistently. The 31-day sense is now limited to the platform. |
| F-014 | 001 | fixed | LP-P1 to LP-P5 still name the specialists, and CON-002's coverage is stated correctly. Recording them in MANIFEST is still a lead action (observations). |
| F-015 | 002 | fixed | The Q-058 b limit (no copy more than 31 days after the last visit) is unchanged for the platform, and is now explicitly limited to the platform by Q-061 as re-answered (SRC-039). BR-005, FR-006, FR-011 and the status note agree. |
| F-016 | 002 | fixed | BR-009, LP-P6, LP-P7 and VER-028 remain. LP-P7 now requires terms accepted in writing, komy's dated check that the notice is true, and the lawyer's transfer check. F-025 asks for a checkable meaning of one term inside LP-P7 (b). |
| F-017 | 002 | fixed | Not affected by the reopen. Q-059 a still applies: every expert check before launch, "approximate" labels on test copies only. |
| F-018 | 002 | fixed | Not affected by the reopen. "Last visit, stated once" rests on Q-060 a (SRC-035), carried by FR-004, BR-005, FR-006, NFR-003 and VER-004. |
| F-019 | 002 | fixed | Not affected by the reopen. FR-003, NFR-006 and VER-003 still cover numbers in words and mixed forms in both languages. |
| F-020 | 002 | fixed | Equipment counts remain a listed kind with the vet as checker. komy confirmed this reading at the v004 approval (observations). |
| F-021 | 002 | fixed | The BR-005 example still matches its oracle and NFR-003. It now says "no copy of it exists anywhere in the platform", consistent with the reopened promise. |
| F-022 | 002 | fixed | Not affected by the reopen. SRC-032 to SRC-034 are cited as evidence records, with their working-tree caveat. |
| F-023 | 003 | fixed | Not affected by the reopen. Q-060 is treated as answered (SRC-035), and approval precondition 5 is met. |
| F-024 | 003 | fixed | The data-owner first answered "yes, the promise covers Anthropic's copy" (SRC-036), then reopened and answered "no" (SRC-039) after SRC-037. v005 follows the "does not" branch of the requested change: BR-005, FR-006, FR-011 and the status note now limit the promise to the platform, the notice states Anthropic's keeping separately, and RISK-010, RISK-015, VER-019 and VER-020 are aligned. |
