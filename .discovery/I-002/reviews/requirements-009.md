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
Candidate-hash: sha256:c5adaa572cc5cd8adc2e4fcad5a32447b91ce5bcd315b3dd9a31e6272dced2fa
Inputs: .discovery/I-002/baselines/requirements/v009/. I read all of artifacts/02-requirements.md (the status note, the target process, the exceptions, the tables, the launch preconditions, every BR, FR, NFR, CON, RISK and VER node, "Open questions", every "Answered since" table and "Notes for the lead"). I also read artifacts/evidence/SRC-047.md, SRC-048.md and SRC-049.md in full, the OUTCOME-001 node of artifacts/00-brief.md, and the lines of artifacts/01-stakeholders.md that cite SRC-047 to SRC-049. Other inputs: .discovery/_toolkit/roles/independent-challenger.md; .discovery/_toolkit/discovery-flow.md (the protocol and Gate 2 parts); .discovery/_toolkit/templates/initiative/REVIEW.md; the project CLAUDE.md; and requirements-008.md in full. For findings F-001 to F-033 I relied on pass 008's closure table, which carries forward passes 001 to 007, and checked each item against the v009 text. As the dispatch directed, I read .discovery/I-002/MANIFEST.md for question states and answers, approvals, decisions and the Invalidations rows. I did not open the drafts/ directory. The dispatch held no drafts and no author reasoning. I treated MANIFEST's "Latest-handoff" line as a claim to check, not as evidence. I have no shell, so I did not recompute the aggregate hash. The hash above comes from the dispatch and MANIFEST.md.
Verdict: CHANGES_REQUESTED
Residual-risks: none

## Summary
The four pass-008 findings are fixed:

- **F-034.** A preliminary start that produces no shown plan now releases
  at once both its unused hold and its final-design set-aside amount, and
  its actual cost stays recorded. This is carried in BR-006, FR-008
  (statement, example, oracle (6)), NFR-005, VER-008, step 10 and "Monthly
  cap reached".
- **F-035.** On an exchange-rate change, held and set-aside amounts are
  re-valued, and the cap wins if they no longer fit. FR-008 oracles (1),
  (3) and (9), NFR-005 and VER-008 exclude that case consistently. The
  candidate marks this as an analyst reading.
- **F-036.** FR-018 and RISK-006 now name the shared-address effect (citing
  DEC-015 and Q-073) and the effect of failed starts during an outage.
  Failed starts count toward the overall 60 but not toward the per-address
  5, marked as an analyst proposal. VER-030 tests this.
- **F-037.** FR-011's statement and oracle are back to their v006 wording.
  komy widened the reopen to FR-011 (Invalidations row 15:52:32Z, SRC-047),
  so its Open-questions edit is now recorded.

The reopen's new content is Q-076 a (final designs also wait during a harm
pause), Q-077 b (results already being written are held back) and Q-078 c
(a held result is shown only if no rule it used changed; otherwise it is
remade). It is carried in FR-014, VER-024, FR-008 (statement, source,
oracle (11)), RISK-002 and the "A plan is wrong" exception. Every changed
node is in a recorded impact set: FR-014 and FR-011 (15:52:32Z), VER-024
(15:56:07Z), and FR-008 and RISK-002 (11:37:41Z). FR-017 and FR-018 are
new in this reopen. I found no node outside these sets that differs from
what the impact sets allow. The oracles for the held and remade cases are
concrete and checkable. The worked examples in FR-014 add up.

Three findings remain, all in the new harm-pause material:

- **F-038 (medium).** Q-078 c protects farmers only when the corrected
  rule lands **during** the pause. The candidate does not say what happens
  when the rule checker finds a rule wrong and komy resumes before a
  corrected version is re-checked. In that case, held results built on the
  wrong rule are shown "as written", and new plans resume on it.
- **F-039 (low).** The remake is triggered "when the farmer next opens his
  link". The candidate does not say whether komy's help opening, a
  messaging-app link preview, or a second opening while a remake is still
  running also starts a paid AI request.
- **F-040 (low).** Some new analyst readings are not carried to every place
  komy and the risk-owner will look. The main one: a remade final design
  that does not fit under the cap waits for the next month, which trades
  against Q-074 A's promise.

Each requested change falls on nodes already in the recorded impact sets
(FR-014, VER-024, FR-008, RISK-002) or in prose sections. None of them needs
a new reopen. F-038 may need one owner answer, or it may go to komy's
approval brief as an analyst reading. That is the lead's call.

## Findings

### F-038 - [medium] A rule found wrong but corrected only after the resume defeats Q-078 c and FR-014's purpose
- Where: `artifacts/02-requirements.md` FR-014 Statement ("From then until
  the rule checker ... has looked and komy resumes the planner"; "If none
  of them was replaced by a new version during the pause, opening his link
  shows the held result as it was written"), Rationale ("a pause stops a
  wrong rule from reaching more farmers") and Acceptance-oracle (6) and
  (8); VER-024 (unchanged-rule and changed-rule cases); the "A plan is
  wrong and the farmer complains" exception; RISK-002 Treatment. Evidence:
  SRC-049 (Q-078 asks "If the rule checker finds a rule wrong and it is
  changed during the harm pause").
- Problem: the pause ends when the checker "has looked" and komy resumes.
  The candidate does not cover what happens when the checker finds a rule
  wrong and the corrected version is not yet re-checked and approved under
  FR-017. A vet's re-check can take days, so komy might resume first.
  Under the literal text, the result is:
  - every held result built on the wrong rule counts as "not replaced
    during the pause" and is shown as written;
  - new preliminary plans and final designs resume on the rule the checker
    just found wrong;
  - a corrected version that arrives after the resume does not reach the
    held results already shown.

  Q-078's own question assumes the rule "is changed during the harm
  pause". Its answer (c) does not decide this case, and the candidate does
  not say whether the case can occur.
- Why it matters: this is the harm path of a safety-profile initiative.
  FR-014's stated purpose, and the protection komy chose with Q-078 c, is
  to stop a rule found wrong from reaching more farmers. As written, both
  depend on when komy presses "resume", and no requirement or oracle shows
  him the consequence. RISK-002 goes to the risk-owner without this gap.
- Requested change: state what happens when the checker finds a rule
  wrong. Either the pause holds until a corrected version is re-checked
  and approved under FR-017 (so "has looked" includes that), or komy may
  resume earlier and the candidate says what held results and new plans
  then use. Add the case to FR-014's oracle and to VER-024, and name the
  outcome in RISK-002. If the chosen rule goes beyond Q-047 and Q-078 c,
  put it to komy as risk-owner, as a question or as a clearly marked item
  in his approval brief.

### F-039 - [low] Which openings start a remake, and so a paid AI request, is not defined
- Where: `artifacts/02-requirements.md` FR-014 Statement ("the plan is
  made again under the corrected rules ... when the farmer next opens his
  link after the resume"; "the remake is tried again when he next opens his
  link") and Acceptance-oracle (8); VER-024 changed-rule case; compare
  "Last visit, stated once", FR-004 and FR-013 (komy's help opening "shows
  the plan like any opening").
- Problem: a remake starts a paid Claude request, and it is triggered by
  "opening his link". The candidate defines precisely which openings are
  *visits*: a person's page load counts; komy's help opening, link-preview
  fetches and openings after deletion do not. It never says whether the
  same split decides which openings start a remake. Three cases are open:
  - **Link previews.** A preview fetch when the farmer pastes his link into
    a chat could start a remake with no person present.
  - **komy's help opening.** komy opening a link the farmer sent him could
    start a remake, so komy would trigger a new plan and its cost for the
    farmer he is helping.
  - **Repeated openings.** A reload while a remake request is still running
    could start a second remake. After a failed remake, every reload starts
    another request, and these are not limited daily (FR-014: remakes are
    not new plans for FR-018).
- Why it matters: each guess changes cost under the exact cap and whether a
  non-person fetch sends a farmer's answers to Anthropic. The builder or
  tester would have to choose, and VER-024 tests only a plain opening.
- Requested change: say which openings start a remake (for example, only a
  person's page load as defined under "Last visit, stated once", not komy's
  help opening or an automated fetch). Say that an opening while a remake
  is running does not start another. Add these cases to FR-014's oracle (8)
  and VER-024. If any of this is an analyst reading, list it with the other
  Q-078 readings for komy's approval brief.

### F-040 - [low] Some Q-077 and Q-078 readings are not carried to the approval brief, RISK-002 or the glossary
- Where: `artifacts/02-requirements.md` FR-008 Statement ("If the remake
  does not fit, the cap wins as above ... the remake is tried after the
  month changes") and Open-questions; FR-014 Statement (same case);
  "Notes for the lead", bullet "For komy's approval brief (Q-074 A and
  Q-069 readings)"; RISK-002 Treatment; `artifacts/01-stakeholders.md`
  glossary row "Wrong-plan report".
- Problem:
  - **The cap-wins case for remakes is not marked.** A remade final design
    that does not fit under the cap makes the farmer wait for the next
    month. The candidate presents this as following from the rules. FR-008
    marks only its last sentence (a remake producing no result) as an
    analyst reading. This is the same trade-off against Q-074 A's promise
    ("every farmer with a preliminary plan can still get his final design")
    that the failed-attempt and rate-change cases make, and the candidate
    marks those as analyst readings for komy. The remake case is not listed
    in FR-008's Open-questions or in the approval-brief bullet. It is also
    the likeliest way for it to happen: after the resume, new preliminary
    plans fill the free room before the remake needs it.
  - **The approval-brief list is incomplete.** The status note lists the
    Q-077 and Q-078 readings for komy: the private link given with the
    pause message, a held plan counted as shown for FR-018, "the rule it
    used" meaning any rule or table, the remake made at the next opening,
    removal at the resume, a failed remake keeping the plan, and remakes
    not limited daily. The approval-brief bullet in "Notes for the lead",
    which the lead works from, does not include them.
  - **RISK-002 Treatment omits Q-078 c.** It names Q-076 a and Q-077 b but
    not the protection Q-078 c adds: held results built on a changed rule
    are remade, not shown.
  - **The glossary row is out of date.** The "Wrong-plan report" row cites
    Q-047, Q-076 a and Q-077 b but not Q-078 c.
- Why it matters: komy is a non-technical owner approving on a summary. A
  reading he never sees in the brief is in effect decided by the analyst.
  The risk-owner reviews RISK-002 without the treatment it now has.
- Requested change: mark the remake-does-not-fit case as an analyst reading
  of Q-074 A with Q-078 c in FR-008 and FR-014. Add it and the other Q-077
  and Q-078 readings to the approval-brief list in "Notes for the lead".
  Name Q-078 c in RISK-002's treatment. Bring the glossary row up to date.

## Observations (not findings)
- **OUTCOME-001 guardrail (Gate 1 node).** The guardrail in
  `00-brief.md` still says a harm report "pauses new plans". Under Q-076 a
  it also pauses final designs. OUTCOME-001 is a Gate 1 node and outside
  every impact set, and the text is incomplete rather than wrong. Worth one
  line in the approval brief, or a later Gate 1 tidy-up if komy wants it.
- **FR-018 and remakes.** FR-018 defines a "new plan" as "a new
  preliminary plan for which an AI request is started". Read alone, that
  could include a remade preliminary plan. FR-014 says remakes are not new
  plans for FR-018, and "Notes for the lead" says FR-018 was left unedited
  on purpose. A cross-reference in FR-018 would save a builder from
  reconciling the two nodes.
- **The remade request's cost was not in komy's option.** SRC-049 notes
  that "(a new AI request and its cost)" appears in Q-078's option (b) and
  in the lead's restatement, not in option (c). A remake must make a
  request, so the meaning holds. The brief should still show komy the cost
  side.
- **Rule versions between the preliminary plan and the final design**
  (from pass 008) still stand for plans that were not held. After a rule
  change, a waiting farmer's final design may use newer numbers than his
  preliminary plan.
- **Ninth pass.** Since pass 005 the passes have come from new owner
  answers or new evidence, each widening the harm-pause and cap mechanics.
  MANIFEST still does not show that the framing question discovery-flow
  suggests after a third pass was asked. The cap and harm-pause mechanics
  are now detailed enough that the lead may want to ask komy whether any
  of this belongs at Gate 3 or Gate 4 rather than in the requirements.
- **MANIFEST housekeeping (script or lead), still open:**
  Current-requirements reads v006, and the Coverage line describes v006.
  The Specialist consultations table is empty. The Q-024, Q-074 and Q-075
  id reuse in earlier receipts is still open.
- A PASS on a later pass will still not approve anything. komy, as
  product-owner, decides on the exact hash.

## Closure of earlier findings
> One row per finding from every earlier pass. Closure is exactly one of fixed,
> withdrawn, disputed (the note answers the author's reason) or accepted-risk
> (the note cites the RISK-NNN a human accepted with pex.sh risk accept).

| Finding | Pass | Closure | Note |
| --- | --- | --- | --- |
| F-001 | 001 | fixed | Still fixed. FR-011 keeps the notice before submit, the lawful basis, the rights, the privacy contact and komy's confirmed Q-066 sentence, in its v006 wording. |
| F-002 | 001 | fixed | Not affected. "Where planner data may sit" still names every place with its limit. Held results and rule-version records sit in the planner's own records under the same limit (FR-014: a held result whose rule changed is removed at the resume). |
| F-003 | 001 | fixed | Not affected. FR-002 and FR-005 keep the Q-039 contents, deep litter only. |
| F-004 | 001 | fixed | Not affected. "Kinds of number in a plan" still lists every kind with its checker. |
| F-005 | 001 | fixed | Not affected. FR-012 alert (a) and NFR-006 are unchanged. |
| F-006 | 001 | fixed | Not affected. Q-015 and Q-042 remain in BR-001, LP-P3, LP-P4 and VER-017. The harm-pause confirm message is in the Q-070 two-language list. |
| F-007 | 001 | fixed | Not affected. BR-008, RISK-011 and VER-026 carry Q-043. |
| F-008 | 001 | fixed | Not affected. Approval preconditions 1 to 7 stay met. No blocking question is open (Q-076 to Q-078 answered). |
| F-009 | 001 | fixed | Not affected. The units, the ranges from the checked rules and FR-015 are unchanged. |
| F-010 | 001 | fixed | Still fixed and extended. The FR-014 harm pause now also stops final designs and holds in-flight results (Q-076 a, Q-077 b). The gap when a rule is corrected after the resume is raised as F-038. |
| F-011 | 001 | fixed | Not affected. FR-013 and VER-022 remain, and A-003 is validated. |
| F-012 | 001 | fixed | The KES 25,000 cap, the hand-set rate stored with each cost and East Africa Time remain in BR-006, FR-008 and NFR-005. Remakes are paid under the same exact-cap check (FR-008 oracle (11)). |
| F-013 | 001 | fixed | Not affected. The 30-day and 31-day senses are still used consistently, including for held plans (FR-014). |
| F-014 | 001 | fixed | Not affected. LP-P1 to LP-P5 name the specialists. Recording them in MANIFEST is still a lead action. |
| F-015 | 002 | fixed | Not affected. The Q-058 b limit applies to the platform only, under Q-061 as re-answered. |
| F-016 | 002 | fixed | Not affected. LP-P7 keeps the Q-067 record set in (b)(i), VER-019 and VER-028. |
| F-017 | 002 | fixed | Not affected. Q-059 a holds at launch, and FR-017 keeps unchecked later changes from reaching farmers. |
| F-018 | 002 | fixed | Not affected. "Last visit, stated once" rests on Q-060 a, and FR-014 says openings during a harm pause count as visits. Whether the same definition decides which openings start a remake is raised as F-039. |
| F-019 | 002 | fixed | Not affected. FR-003, NFR-006 and VER-003 still cover numbers in words and mixed forms. Remakes pass the same check. |
| F-020 | 002 | fixed | Not affected. Equipment counts stay with the vet, and FR-017 (a) gives their later changes to the vet. |
| F-021 | 002 | fixed | Not affected. The BR-005 example still matches its oracle. |
| F-022 | 002 | fixed | Not affected. SRC-032 to SRC-034 are cited with their working-tree caveat. |
| F-023 | 003 | fixed | Not affected. Q-060 is answered, and approval precondition 5 is met. |
| F-024 | 003 | fixed | Not affected. The platform-only 31-day promise stands, with Q-065 a, Q-066 and Q-064 a carried. |
| F-025 | 005 | fixed | Not affected. Production uses exactly one of standard 30-day keeping (shown by the Q-067 record set) or zero retention granted in writing. |
| F-026 | 005 | fixed | Not affected. FR-012 (c) still alerts on every refusal that is not a listed short failure. |
| F-027 | 005 | fixed | Not affected. Item (6), the komy-owned-store row, LP-P7 (b)(iii) and VER-019 remain. |
| F-028 | 005 | fixed | Not affected. Item (2) still states the basis accurately and records Q-064 a. |
| F-029 | 005 | fixed | Not affected. Item (7) says DEC-001 is superseded by DEC-011, matching MANIFEST. |
| F-030 | 007 | fixed | Not affected. Q-024 as settled by Q-074 A remains in step 10, "Monthly cap reached", BR-006, FR-008, NFR-005 and VER-008. FR-014 says a harm pause still stops final designs where FR-008 says they are made (Q-076 a). The unmarked remake-does-not-fit reading is raised as F-040. |
| F-031 | 007 | fixed | Not affected. Q-030 and Q-075 are carried by BR-002, FR-017, VER-029, RISK-002 and RISK-008, and Q-028, Q-069, Q-073 and Q-070 by FR-018, VER-030 and RISK-006. FR-014 now uses FR-017's version records. |
| F-032 | 007 | fixed | Still fixed. The status notes and the "Open questions" list match MANIFEST, including Q-076 a, Q-077 b and Q-078 c. |
| F-033 | 007 | fixed | Not affected. FR-012 (c), its oracle, VER-021 and RISK-012 keep the rule for unlisted refusals, marked as an analyst proposal. |
| F-034 | 008 | fixed | A start that produces no shown preliminary plan releases its unused hold and its whole final-design set-aside amount at once, and its actual cost stays recorded. Carried in BR-006, FR-008 (statement, example, oracle (6)), NFR-005, VER-008 (failed starts by busy, silent, refusal, timeout and failed check), step 10 and "Monthly cap reached". FR-014 keeps a held plan outside this case, correctly. |
| F-035 | 008 | fixed | On a rate change, held and set-aside amounts are re-valued, and the cap wins if they no longer fit. FR-008 oracles (1), (3) and (9), NFR-005 and VER-008 exclude the case consistently. It is marked as an analyst reading and listed for komy's approval brief. |
| F-036 | 008 | fixed | FR-018 and RISK-006 name the shared-address effect (DEC-015, Q-073) and the outage effect. Failed starts count toward the overall 60 but not toward the per-address 5, marked as an analyst proposal for komy and tested in VER-030. |
| F-037 | 008 | fixed | FR-011's statement and oracle are back to their v006 wording. komy widened the reopen to FR-011 (Invalidations row 2026-12-01T15:52:32Z, SRC-047), so its Open-questions edit (Q-064 answered a) is now in a recorded impact set. |
