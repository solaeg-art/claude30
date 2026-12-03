# Review - requirements pass 012

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: requirements
Pass: 012
Reviewer-role: independent-challenger
Fresh-context: yes
Candidate: baselines/requirements/v012
Candidate-hash: sha256:e4247b602d1fe8c577638dadef2d96931ffaf100fb3d6664a5b322f2f6305ef9
Inputs: .discovery/I-002/baselines/requirements/v012/. I compared the per-file hashes in the candidate's MANIFEST.md with v011's. Only artifacts/02-requirements.md changed. 00-brief.md, 01-stakeholders.md, the five DEC files and SRC-001 to SRC-051 are byte-identical to v011. In 02-requirements.md I read the status note, including "Rework after review pass 011". I read FR-008, FR-010, FR-014, RISK-002 and VER-024 in full, plus the exception "A plan is wrong and the farmer complains", "Answered since review pass 011" and "Notes for the lead". I compared FR-010 with v011's text and it is unchanged. I also read OUTCOME-001 in 00-brief.md, the "Wrong-plan report" glossary row and the SRC-050 register row in 01-stakeholders.md, and the resume-related lines of evidence/SRC-050.md. I searched the three artifacts for leftovers of the old reading, in which komy records the finding when he tries to resume. Other inputs: .discovery/_toolkit/roles/independent-challenger.md; the Gate 2 section of .discovery/_toolkit/discovery-flow.md; .discovery/_toolkit/templates/initiative/REVIEW.md; the project CLAUDE.md; requirements-011.md and requirements-010.md in full. For F-001 to F-040 I relied on the closure tables of passes 010 and 011, which carry passes 001 to 009 forward, and rechecked only where v012 changed text. As the dispatch directed, I read .discovery/I-002/MANIFEST.md for question states, approvals, risks and the Invalidations rows. No row has been added since 16:38:51Z, so this pass's impact set is the union of the rows from 08:17:07Z onward, which includes OUTCOME-001 from Gate 1. I did not open drafts/. The dispatch held no drafts and no author reasoning. I have no shell, so I did not recompute the aggregate hash or diff whole files. The hash above comes from the dispatch and MANIFEST.md. A wording change elsewhere in 02-requirements.md that names none of F-042 to F-044, Q-081 or SRC-051 could escape my scope check.
Verdict: PASS
Residual-risks: none

## Summary
All three pass-011 findings are fixed. I raise no new finding.

- **F-042 (fixed).** komy now records the rule checker's finding as soon
  as the checker reports it, as a separate record, apart from any resume
  attempt. A finding not recorded earlier can still be recorded with the
  resume. From that record on, every shown plan that used the version
  found wrong shows the "rule since corrected" notice, during the pause.
  The Q-079 a resume refusal works from the same record. Remakes still
  start only after the resume. The example now records the finding on
  25 June with no resume attempt, and farmer D sees the notice on 26 June.
  Oracle (9) accepts a finding recorded "with no resume attempt or with
  the resume". Oracle (10) and VER-024's rule-found-wrong and shown-plan
  cases record the finding with no resume attempt. RISK-002's treatment
  and both approval-brief bullets match. The candidate rightly calls this
  the plain meaning of Q-081 a ("a rule found wrong"), not a new decision.
- **F-043 (fixed).** Each plan's final design counts once in FR-010's
  monthly count, the count behind OUTCOME-001's target. A remade final
  design, shown or held, does not count again. A final design made from a
  remade preliminary plan counts only if none of that plan was counted
  before. A held final design counts once, when it is produced. This is
  stated in FR-014 (statement, example and oracle (11)) and checked in
  VER-024. It is marked as an analyst reading for komy's approval brief.
  FR-010 is unchanged, as I checked against v011.
- **F-044 (fixed).** One message at each stage. During the pause, a
  confirm of a noticed preliminary plan shows the same fixed message as
  any confirm during the pause, and not the busy message. After the
  resume, the farmer's visit starts the remake. He sees the busy message
  only while the remake runs, after a failed attempt or once the day's
  third attempt is used. He sees the pause message if the remake does not
  fit under the cap, and a confirm then shows the same pause message.
  Oracle (10) and VER-024 name the expected message. No new wording is
  needed.

The pass-011 observations are also handled. FR-008's Source lists
SRC-051. RISK-002 names as a residual that a rule found wrong outside a
harm pause gives shown plans no notice. The approval brief states that
remakes are exempt from FR-018's daily limits but bounded by the remake
bound and the cap, and that shown-final-design remakes compete with new
plans for the monthly cap.

Every node v012 changes (FR-014, FR-008's Source, VER-024 and RISK-002)
is on a recorded Invalidations row. Everything else that changed is prose
(the status note, "Answered since review pass 011", "Notes for the
lead"). No blocking question is open in MANIFEST.md.

## Findings

None.

## Observations (not findings)
- **Stale SRC-050 register note.** The SRC-050 row of the source register
  in `01-stakeholders.md` still says "How the planner knows that the
  checker found a rule wrong (komy records it with the resume) is an
  analyst reading (FR-014)". The pass-010 rework paragraph in the status
  note of `02-requirements.md` says the same. Since F-042, FR-014 says
  komy records the finding as soon as the checker reports it. The
  pass-011 rework paragraph states that this replaces the earlier
  reading, and FR-014 governs, so a builder will not be misled. The
  register row should be brought into line the next time
  `01-stakeholders.md` is opened.
- **The notice depends on a manual step.** The notice now starts from
  komy's own record of the checker's finding. The planner cannot know
  when the checker reported, so a delay in recording delays the notice.
  This is a human process step, not a requirement gap. komy should hear
  it plainly in the approval brief, and the design or runbook could give
  him a simple way to make the record.
- **VER-024 and held final designs in FR-010.** Oracle (11) says a held
  final design counts once, when produced, and not again when remade.
  VER-024 checks FR-010's count only in the shown-plan case. A tester
  working from oracle (11) will cover the held case. Adding it to
  VER-024's changed-rule case would be tidier, at the next touch of
  VER-024 or in the packet's acceptance criteria.
- **What the F-043 reading counts.** Under the F-043 reading, a final
  design held during a harm pause counts toward the 20 a month when it is
  produced. That holds even if a rule it used is later found wrong, and
  even if the farmer never returns to see any final design. The brief's
  bullet (1) says "even if it is later remade". It could add "or never
  seen by the farmer", so komy knows exactly what the success count
  includes.
- **Carried from earlier passes, still open (script or lead):**
  Current-requirements in MANIFEST.md reads v006, and the Coverage line
  describes v006. The Specialist consultations table is empty. FR-018's
  cross-reference to remakes still awaits a widening, if komy wants it.
- **This PASS approves nothing.** It means only that no finding blocks the
  human decision. komy, as product-owner, decides on the exact hash
  above. The brief must put to him the analyst readings and proposals
  listed in "Notes for the lead". As risk-owner, at design approval, he
  accepts or refuses RISK-001 to RISK-015, including RISK-002's
  residuals. No risk is accepted in MANIFEST.md today. Under
  sensitive_workflows=fail-closed the initiative still cannot be handed
  to the building team.

## Closure of earlier findings
> One row per finding from every earlier pass. Closure is exactly one of fixed,
> withdrawn, disputed (the note answers the author's reason) or accepted-risk
> (the note cites the RISK-NNN a human accepted with pex.sh risk accept).

| Finding | Pass | Closure | Note |
| --- | --- | --- | --- |
| F-001 | 001 | fixed | Not affected. FR-011 is unchanged: notice, lawful basis, rights, privacy contact and komy's Q-066 sentence. |
| F-002 | 001 | fixed | Not affected. "Where planner data may sit" is unchanged. Findings and rule-version records stay in the planner's own records. |
| F-003 | 001 | fixed | Not affected. FR-002 and FR-005 keep the Q-039 contents, deep litter only. |
| F-004 | 001 | fixed | Not affected. "Kinds of number in a plan" still lists every kind with its checker, and FR-014 uses those checkers. |
| F-005 | 001 | fixed | Not affected. FR-012 alert (a) and NFR-006 are unchanged. Remake attempts count in FR-012's shares (FR-014). |
| F-006 | 001 | fixed | Not affected. Q-015 and Q-042 remain carried. Both notices and the pause and confirm messages are on the Q-070 two-language list. |
| F-007 | 001 | fixed | Not affected. BR-008, RISK-011 and VER-026 carry Q-043. |
| F-008 | 001 | fixed | Not affected. No blocking question is open in MANIFEST.md. F-042 to F-044 needed no new owner answer. |
| F-009 | 001 | fixed | Not affected. The units, ranges and FR-015 are unchanged. |
| F-010 | 001 | fixed | Still fixed. The harm pause, its rule-found-wrong extension and the shown-plan notice now start from komy's finding record, made when the checker reports (F-042). |
| F-011 | 001 | fixed | Not affected. FR-013 and VER-022 remain, and A-003 is validated. |
| F-012 | 001 | fixed | Not affected. The KES 25,000 cap, the hand-set rate and East Africa Time remain, and remakes stay under FR-008's exact-cap check. |
| F-013 | 001 | fixed | Not affected. The 30-day and 31-day senses are used consistently. |
| F-014 | 001 | fixed | Not affected. LP-P1 to LP-P5 name the specialists. Recording them in MANIFEST is still a lead action. |
| F-015 | 002 | fixed | Not affected. The Q-058 b limit applies to the platform only, under Q-061 as re-answered. |
| F-016 | 002 | fixed | Not affected. LP-P7 keeps the Q-067 record set in (b)(i), VER-019 and VER-028. |
| F-017 | 002 | fixed | Not affected. Q-059 a holds at launch, and FR-017 gates the resume after a rule is found wrong. |
| F-018 | 002 | fixed | Not affected. "Last visit, stated once" rests on Q-060 a and decides which openings start a remake. |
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
| F-030 | 007 | fixed | Not affected. Q-024 as settled by Q-074 A remains. The trade-off when a remade final design does not fit is marked for komy. |
| F-031 | 007 | fixed | Not affected. Q-030 and Q-075 are carried by BR-002, FR-017, VER-029, RISK-002 and RISK-008. Q-028, Q-069, Q-073 and Q-070 are carried by FR-018, VER-030 and RISK-006. |
| F-032 | 007 | fixed | Still fixed. The status note, "Open questions" and "Answered since review pass 011" match MANIFEST.md, which has no new question or reopen. |
| F-033 | 007 | fixed | Not affected. FR-012 (c), its oracle, VER-021 and RISK-012 keep the rule for unlisted refusals, marked as an analyst proposal. |
| F-034 | 008 | fixed | Not affected. A preliminary start with no shown plan releases its hold and set-aside amount. A failed remake keeps the plan's set-aside amount. |
| F-035 | 008 | fixed | Not affected. Rate-change re-valuation and the cap-wins rule remain consistent and apply to remakes through FR-008. |
| F-036 | 008 | fixed | Not affected. FR-018 and RISK-006 keep the shared-address and failed-start rules. FR-014 keeps remakes outside FR-018, and the approval brief now says so plainly. |
| F-037 | 008 | fixed | Not affected. FR-011's statement and oracle keep their v006 wording. |
| F-038 | 009 | fixed | Still fixed. The Q-079 a resume refusal now works from komy's separate finding record, or from one made with the resume. Oracle (9) and VER-024 test both. |
| F-039 | 009 | fixed | Not affected. The visit rule, the single-request rule and the bound of 1 attempt per visit and 3 per plan per Kenya day apply to all remakes. |
| F-040 | 009 | fixed | Not affected. The reading for a remake that does not fit is marked in FR-008 and FR-014 and listed for the approval brief. |
| F-041 | 010 | fixed | Still fixed. Shown plans on a version found wrong show the fixed notice and are remade after the resume (Q-081 a, SRC-051). The notice now starts from the finding record during the pause (F-042). |
| F-042 | 011 | fixed | FR-014: komy records the checker's finding as soon as the checker reports it, apart from any resume attempt. The notice shows from that record, during the pause, and the resume refusal uses the same record. Carried in the statement, the example (farmer D, 26 June, no resume attempt), oracles (9) and (10), VER-024's rule-found-wrong and shown-plan cases, RISK-002's treatment and the approval-brief bullets. The stale SRC-050 register note is an observation above. |
| F-043 | 011 | fixed | FR-014 (statement, example, oracle (11)) and VER-024: each plan's final design counts once in FR-010. A remade final design, shown or held, does not count again. A held final design counts once, when produced. Marked as an analyst reading for the approval brief. FR-010 is unchanged. |
| F-044 | 011 | fixed | FR-014 (statement, example, oracle (10)) and VER-024 name one message per stage. During the pause it is the fixed confirm message of (2), not the busy message. After the resume it is the busy message only while the remake runs (or after a failed or third attempt), and the pause message when the remake does not fit. No new wording. |
