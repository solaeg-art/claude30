# Review - requirements pass 011

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: requirements
Pass: 011
Reviewer-role: independent-challenger
Fresh-context: yes
Candidate: baselines/requirements/v011
Candidate-hash: sha256:9bb279fb5b1bdf6e6843987119ef72e89d7c8680ffe3bf2b421c40e1b83d7eaf
Inputs: .discovery/I-002/baselines/requirements/v011/. I read the candidate's MANIFEST.md and compared its per-file hashes with v010's: only 00-brief.md, 01-stakeholders.md and 02-requirements.md changed, and SRC-051 was added. In artifacts/02-requirements.md I read the status note (including "Rework after review pass 010"), the exception "A plan is wrong and the farmer complains", FR-008, FR-010, FR-011, FR-012 and FR-014 in full, RISK-002, VER-024, "Answered since review pass 009", "Answered since review pass 010" and "Notes for the lead". I also read artifacts/evidence/SRC-051.md in full, OUTCOME-001 in artifacts/00-brief.md, and the "Wrong-plan report" glossary row and SRC-051 register row in artifacts/01-stakeholders.md. I searched the candidate for every Q-081 and SRC-051 reference, and I checked that FR-010's statement matches v010. Other inputs: .discovery/_toolkit/roles/independent-challenger.md; .discovery/_toolkit/templates/initiative/REVIEW.md; the project CLAUDE.md; and requirements-010.md in full. For F-001 to F-040 I relied on pass 010's closure table, which carries forward passes 001 to 009, and rechecked only where v011 changed text. As the dispatch directed, I read .discovery/I-002/MANIFEST.md for question states, approvals, risks and the Invalidations rows. No row has been added since 16:38:51Z, so this pass's impact set is the union of the rows from 08:17:07Z onward. I did not open drafts/. The dispatch held no drafts and no author reasoning. I have no shell, so I did not recompute the aggregate hash or diff whole files. The hash above comes from the dispatch and MANIFEST.md. A change that names neither Q-081 nor SRC-051 could escape the scope check described below.
Verdict: CHANGES_REQUESTED
Residual-risks: none

## Summary
F-041 is fixed. komy answered Q-081 a (SRC-051, high confidence; he named
the question id himself, against three stated options). A plan already
shown that used a rule later found wrong now shows a fixed notice and is
remade at the farmer's next visit after the resume. FR-014 carries this
in its statement, example and oracles (10) and (11). VER-024 has a
shown-plan case. FR-008 says how shown-plan remakes are paid. RISK-002's
treatment names the shown plans and what stays out of reach: farmers who
never return, and printed copies. OUTCOME-001, the exception text and the
glossary row each gain one clause. F-041's second point is also covered:
a final design made under corrected rules carries a notice that explains
why its numbers changed. The pass-010 observation on FR-012 counts is
answered in FR-014 without editing FR-012. Every Q-081 and SRC-051
reference sits either in a node within a recorded impact set (FR-014,
FR-008, VER-024, RISK-002, OUTCOME-001) or in prose sections.

Three new findings. One is medium; it is on the harm path and touches
safety:

- **F-042 (medium).** The notice starts only when komy records the
  checker's finding, and the only place he records it is a resume
  attempt. So for the whole time the checker has found a rule wrong but
  komy has not tried to resume, farmers opening plans built on that rule
  see no notice. That window may run for weeks while the corrected rule
  waits for its re-check.
- **F-043 (low).** Nothing says whether a remade final design counts
  again toward FR-010's final-design count, which is OUTCOME-001's
  success metric.
- **F-044 (low).** The candidate gives two different messages for
  confirming a noticed preliminary plan during the pause. After the
  resume, the "busy" message it uses gives the farmer the wrong reason.

All three can land in FR-014, VER-024 and OUTCOME-001, which are in
recorded impact sets. No new reopen is needed. F-042 changes an analyst
reading, so komy should see the corrected reading in his approval brief.

## Findings

### F-042 - [medium] The "rule since corrected" notice depends on komy trying to resume, so the plans it is meant to warn about show no notice during the pause
- Where: `artifacts/02-requirements.md` FR-014 Statement ("once komy has
  recorded that the checker found a checked rule or table wrong (with his
  first attempt to resume, a record kept when that attempt is refused;
  analyst reading)"), Example (farmer D: the notice appears on 29 June
  only because komy made a resume attempt on 28 June that he knew would
  be refused), Acceptance-oracle (9) and (10); VER-024 (rule-found-wrong
  case and shown-plan case, "after the finding is recorded"); "Notes for
  the lead", the Q-081 a bullet ("the notice applies from komy's record
  that a rule was found wrong (made with his first resume attempt)").
  Evidence: SRC-051 (Q-081: "When a rule is found wrong after a harm
  report ... what does a farmer see when he opens a plan already shown").
- Problem: Q-081 starts the notice at the moment the rule is found
  wrong. The candidate starts it when komy records the finding, and the
  only recording point it defines is a resume attempt. Under Q-079 a,
  that attempt is refused until the corrected version has been re-checked
  and approved. komy knows this, so his natural course is to wait and
  resume once the correction is approved. In that course:
  - no farmer sees the notice at any point during the pause, though the
    checker has already said the rule is wrong;
  - the notice and the remake both start at the resume, so the notice
    adds nothing for the pause period;
  - the notice appears earlier only if komy makes a resume attempt he
    knows will fail, and nothing requires that, nor sets a time limit for
    recording the finding.
  The example works only because it includes that futile attempt. Nothing
  in oracles (9) and (10) or in VER-024 checks that the notice appears
  soon after the checker reports.
- Why it matters: this is the harm path of a safety-profile initiative.
  While the pause holds, a farmer who already holds a plan built on a
  rule known to be wrong is the person most likely to be building from
  it. Q-076 a deliberately keeps his plan readable during the pause, and
  Q-081 a adds the notice so that reading it is not misleading. Tying the
  notice to a resume attempt makes it silently depend on komy doing
  something with no stated purpose. A builder following the oracle would
  ship the notice only at resume time in practice. komy, reading the
  approval brief, would likely not see that consequence.
- Requested change: make komy's record of the checker's finding
  something he enters when the checker reports, separate from any
  resume. Show the notice from that record, during the pause. Keep the
  resume refusal of Q-079 a working from the same record. In FR-014's
  example, oracle (10) and VER-024, check that a finding recorded with no
  resume attempt makes the notice appear. Update the approval-brief
  bullet to match. If the lead thinks Q-081 really means "from the
  resume", put that reading and its consequence (no notice during the
  pause) to komy as risk-owner and name it in RISK-002's residual.

### F-043 - [low] Remade final designs and the final-design count (FR-010, OUTCOME-001's metric)
- Where: `artifacts/02-requirements.md` FR-014 Statement (remakes of
  held final designs under Q-078 c, and of shown final designs under
  Q-081 a; the "Remakes and FR-012" clause covers FR-012 only); FR-010
  Statement ("counts final designs produced in each calendar month"),
  unchanged; `00-brief.md` OUTCOME-001 Metric ("final designs produced a
  month") and Target (20 a month).
- Problem: a shown final design that is remade under Q-081 a is produced
  twice. Taken literally, FR-010 counts it twice. A held final design that
  is never shown and is then remade under Q-078 c is ambiguous: one or two
  "produced"? The candidate settled the same question for FR-012 (every
  remake attempt counts) but says nothing for FR-010, and FR-010 counts
  toward the sponsor's success target.
- Why it matters: after a rule is found wrong, the remakes could
  overstate the very month in which the planner was found harmful. This
  could show komy progress toward 20 a month that is not real. The
  builder will guess.
- Requested change: say whether a remade final design (shown-plan or
  held) counts again in FR-010's monthly count, and whether a held final
  design that is never shown counts at all. This can go in FR-014 (as
  FR-012 was), or in OUTCOME-001's metric, without editing FR-010. Mark
  it as an analyst reading for the approval brief if komy has not
  answered it.

### F-044 - [low] Two different messages for confirming a noticed preliminary plan, and "busy" gives the wrong reason
- Where: `artifacts/02-requirements.md` FR-014 Statement ("A farmer who
  confirms his preliminary plan during the pause sees a polite fixed
  message" against "While a shown preliminary plan carries the notice
  and has not been remade, confirming it starts no final-design request
  and shows the busy message"), Example (farmer D on 29 June: no message
  named), Acceptance-oracle (2) and (10); VER-024 shown-plan case.
- Problem: during the pause both sentences apply to a noticed preliminary
  plan, and they name different messages. After the resume, the busy
  message ("The planner is busy, please try again later") gives the wrong
  reason. Confirming does nothing until the plan is remade, and when the
  remake is waiting for room under the cap, the same visit shows the
  pause message while confirming shows "busy". Neither the oracle nor
  VER-024 says which message the tester should expect.
- Why it matters: the farmer cannot tell that he must look at a remade
  plan before he can confirm. The tester cannot check the message, and
  the builder will pick one.
- Requested change: say which message shows when a noticed preliminary
  plan is confirmed, during the pause and after it. If a new fixed
  wording is needed (for example "your plan is being updated; please
  open it again to see the new plan"), add it to the Q-070 list. Name the
  expected message in oracle (10) and VER-024.

## Observations (not findings)
- **FR-008 bookkeeping.** FR-008's statement now cites Q-081 a and
  SRC-051, but its Source field does not list SRC-051. Its oracle (11)
  and VER-008 cover held-result remakes only. Shown-plan remake payment
  is checked in FR-014 oracle (10) and VER-024, which is enough for a
  builder who reads both nodes. One Source entry would tidy this.
- **"Cap and limits apply".** The candidate reads "limits" as the
  analyst's remake bound, and it exempts remade preliminary plans from
  FR-018's daily limits. In this initiative, "limits" usually means
  FR-018's daily limits, and komy's option (a) is the lead's text.
  The reading is listed for the approval brief. The brief should say
  plainly that, under this reading, remakes are not limited daily.
- **Rules corrected outside a harm pause.** Q-081 a covers only a rule
  found wrong after a harm report (Q-079). A rule the vet finds wrong in
  an ordinary FR-017 re-check, with no harm report, gives shown plans no
  notice and no remake. This matches the question as asked. It may be
  worth one line in RISK-002 or the approval brief, so komy knows where
  the protection stops.
- **Volume of shown-plan remakes.** Shown final designs are remade
  wholly from the free room under the cap. After a widely used rule is
  found wrong, those remakes compete with new preliminary plans for the
  month's KES 25,000. The cap stays exact (Q-074 A), but new plans may
  pause earlier that month. The approval brief could mention this.
- **Carried from pass 010, still open (script or lead):**
  Current-requirements in MANIFEST.md reads v006, and the Coverage line
  describes v006. The Specialist consultations table is empty. FR-018's
  cross-reference to remakes still awaits a widening, if komy wants it.
- A PASS on a later pass will still not approve anything. komy, as
  product-owner, decides on the exact hash, and as risk-owner accepts
  RISK-001 to RISK-015 at design approval. No risk is accepted in
  MANIFEST.md today.

## Closure of earlier findings
> One row per finding from every earlier pass. Closure is exactly one of fixed,
> withdrawn, disputed (the note answers the author's reason) or accepted-risk
> (the note cites the RISK-NNN a human accepted with pex.sh risk accept).

| Finding | Pass | Closure | Note |
| --- | --- | --- | --- |
| F-001 | 001 | fixed | Not affected. FR-011 is unchanged from v010: notice, lawful basis, rights, privacy contact and komy's Q-066 sentence. |
| F-002 | 001 | fixed | Not affected. "Where planner data may sit" is unchanged. Results removed when a remake replaces them leave the planner's records. Rule-version and found-wrong records stay in the planner's own records. |
| F-003 | 001 | fixed | Not affected. FR-002 and FR-005 keep the Q-039 contents, deep litter only. |
| F-004 | 001 | fixed | Not affected. "Kinds of number in a plan" still lists every kind with its checker. FR-014 uses those checkers. |
| F-005 | 001 | fixed | Not affected. FR-012 alert (a) and NFR-006 are unchanged. FR-014 now says remake attempts count in FR-012's shares. |
| F-006 | 001 | fixed | Not affected. Q-015 and Q-042 remain carried. Both new notices join the Q-070 two-language list. |
| F-007 | 001 | fixed | Not affected. BR-008, RISK-011 and VER-026 carry Q-043. |
| F-008 | 001 | fixed | Not affected. No blocking question is open. Q-081 is answered a (MANIFEST.md Questions row Q-081, SRC-051). |
| F-009 | 001 | fixed | Not affected. The units, ranges and FR-015 are unchanged. |
| F-010 | 001 | fixed | Still fixed and extended to shown plans by Q-081 a. When the notice starts is raised as F-042. |
| F-011 | 001 | fixed | Not affected. FR-013 and VER-022 remain, and A-003 is validated. |
| F-012 | 001 | fixed | Not affected. The KES 25,000 cap, the hand-set rate and East Africa Time remain. Shown-plan remakes stay under FR-008's exact-cap check. |
| F-013 | 001 | fixed | Not affected. The 30-day and 31-day senses are used consistently, and a noticed plan follows the usual deletion rule. |
| F-014 | 001 | fixed | Not affected. LP-P1 to LP-P5 name the specialists. Recording them in MANIFEST is still a lead action. |
| F-015 | 002 | fixed | Not affected. The Q-058 b limit applies to the platform only, under Q-061 as re-answered. |
| F-016 | 002 | fixed | Not affected. LP-P7 keeps the Q-067 record set in (b)(i), VER-019 and VER-028. |
| F-017 | 002 | fixed | Not affected. Q-059 a holds at launch. FR-017 gates the resume after a rule is found wrong. |
| F-018 | 002 | fixed | Not affected. "Last visit, stated once" rests on Q-060 a. FR-014 uses it for shown-plan remakes too. |
| F-019 | 002 | fixed | Not affected. FR-003, NFR-006 and VER-003 are unchanged, and remakes pass the same check. |
| F-020 | 002 | fixed | Not affected. Equipment counts stay with the vet. |
| F-021 | 002 | fixed | Not affected. The BR-005 example still matches its oracle. |
| F-022 | 002 | fixed | Not affected. SRC-032 to SRC-034 are cited with their working-tree caveat. |
| F-023 | 003 | fixed | Not affected. Q-060 is answered, and approval precondition 5 is met. |
| F-024 | 003 | fixed | Not affected. The platform-only 31-day promise stands, with Q-065 a, Q-066 and Q-064 a carried. |
| F-025 | 005 | fixed | Not affected. Production uses exactly one of standard 30-day keeping (Q-067 record set) or zero retention granted in writing. |
| F-026 | 005 | fixed | Not affected. FR-012 (c) still alerts on every refusal that is not a listed short failure. |
| F-027 | 005 | fixed | Not affected. Item (6), LP-P7 (b)(iii) and VER-019 remain. |
| F-028 | 005 | fixed | Not affected. Item (2) still states the basis accurately and records Q-064 a. |
| F-029 | 005 | fixed | Not affected. Item (7) says DEC-001 is superseded by DEC-011, matching MANIFEST. |
| F-030 | 007 | fixed | Not affected. Q-024 as settled by Q-074 A remains. The trade-off when a remade final design does not fit, now also for shown final designs, is marked for komy. |
| F-031 | 007 | fixed | Not affected. Q-030 and Q-075 are carried by BR-002, FR-017, VER-029, RISK-002 and RISK-008, and Q-028, Q-069, Q-073 and Q-070 by FR-018, VER-030 and RISK-006. |
| F-032 | 007 | fixed | Still fixed. The status note and "Open questions" match MANIFEST, including Q-081 a. |
| F-033 | 007 | fixed | Not affected. FR-012 (c), its oracle, VER-021 and RISK-012 keep the rule for unlisted refusals, marked as an analyst proposal. |
| F-034 | 008 | fixed | Not affected. A preliminary start with no shown plan releases its hold and its set-aside amount. A failed remake keeps the plan's set-aside amount, which is consistent because the plan exists. |
| F-035 | 008 | fixed | Not affected. Rate-change re-valuation and the cap-wins rule remain consistent, and they apply to shown-plan remakes through FR-008. |
| F-036 | 008 | fixed | Not affected. FR-018 and RISK-006 keep the shared-address and failed-start rules. FR-014 keeps remakes outside FR-018. |
| F-037 | 008 | fixed | Not affected. FR-011's statement and oracle keep their v006 wording. |
| F-038 | 009 | fixed | Still fixed. The Q-079 a resume refusal stands in FR-014 oracle (9) and VER-024. F-042 asks that the finding be recordable apart from a resume attempt. The refusal itself is unchanged. |
| F-039 | 009 | fixed | Still fixed. The same visit rule, single-request rule and bound of 1 per visit and 3 per Kenya day now also apply to shown-plan remakes (FR-014 statement and oracle (10), VER-024). |
| F-040 | 009 | fixed | Still fixed. The reading for a remake that does not fit is marked in FR-008 and FR-014, now including shown-plan remakes, and is listed for the approval brief. |
| F-041 | 010 | fixed | komy answered Q-081 a (SRC-051). Shown plans that used a version recorded as wrong show a fixed notice (Q-070 list), stay readable, and are remade at the first visit after the resume, under the cap and the remake bound. A final design made under the corrected version carries a "made under corrected rules" notice, which explains changed numbers. Plans on versions merely replaced are untouched. RISK-002 names the residual: farmers who do not return, and printed copies. Carried in FR-014 (statement, example, oracles (10) and (11)), FR-008, VER-024, RISK-002, OUTCOME-001, the exception text and the glossary row. When the notice starts is raised separately as F-042. |
