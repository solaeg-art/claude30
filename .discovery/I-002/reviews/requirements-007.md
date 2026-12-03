# Review - requirements pass 007

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: requirements
Pass: 007
Reviewer-role: independent-challenger
Fresh-context: yes
Candidate: baselines/requirements/v007
Candidate-hash: sha256:04dd1340a8caed4d52dbc658908347fe88292a4aefef4439c912dc6b3be63a3b
Inputs: .discovery/I-002/baselines/requirements/v007/. I read MANIFEST.md and artifacts/02-requirements.md: the status note, the "stated once" sections, target process, exceptions, both tables, approval and launch preconditions, BR-006, FR-005, FR-006, FR-007, FR-008, FR-011, FR-012, NFR-005, RISK-012 to RISK-015, VER-019 to VER-028, open questions, the "Answered since" sections and the notes for the lead. I also read artifacts/00-brief.md (the Gate 1 and Gate 2 questions section), the source register rows SRC-036 to SRC-044 in artifacts/01-stakeholders.md, and artifacts/evidence/SRC-041, SRC-042, SRC-043 and SRC-044 in full. Other inputs: .discovery/_toolkit/roles/independent-challenger.md; .discovery/_toolkit/discovery-flow.md (principles, human interaction protocol, Gates 2 to 4); .discovery/_toolkit/templates/initiative/REVIEW.md; the project CLAUDE.md; and the prior reviews requirements-001.md to requirements-006.md (006 in full; its closure table carries the F-001 to F-029 history). I read .discovery/I-002/MANIFEST.md only for question states and answers, approvals, decisions, baselines and the two latest Invalidations rows, as the dispatch directs. I did not open or use the drafts/ directory. The dispatch held no drafts and no author reasoning. I treated MANIFEST's "Latest-handoff" line as a claim to check, not as evidence. I have no shell, so I did not recompute the aggregate hash. The hash above comes from the dispatch, MANIFEST.md and the bundle manifest.
Verdict: CHANGES_REQUESTED
Residual-risks: none

## Summary
The two changes komy asked for are made correctly:

- **Q-068 (prepaid credit used up).** FR-012 (c), its oracle, VER-021,
  RISK-012 and the matching exceptions line now name used-up prepaid
  credit as a refusal that alerts komy at once. They cite SRC-042's
  finding that Anthropic publishes no HTTP status for this refusal. The
  oracle tests two guessed forms (HTTP 402 `billing_error`, and HTTP 400
  with a credit-balance message). It also names each lasting refusal form
  and each short failure form, which answers the pass-006 observation
  about forms that had no evidence behind them.
- **Q-067 (how standard keeping is shown).** LP-P7 (b)(i), VER-019,
  VER-028 and item (1a) of "Anthropic's copy, stated once" now use komy's
  Q-067 record set instead of the Console setting that SRC-041 shows
  ordinary organizations do not have. The four places agree with each
  other and with the Q-067 answer.

There is a problem outside those changes. In the same turn as Q-068
("group 3 confirmed, push"), komy also answered three Gate 2 questions:
Q-024, Q-028 and Q-030. He answered Q-064 when he approved v006. The
candidate still lists all four as open. It does not carry their answers,
and it gives no reason for leaving them out. One of them, Q-024 yes,
contradicts the cap rule in BR-006, FR-008 and NFR-005 as worded
(F-030). Two others create business rules that no requirement states
(F-031). The rest is stale status text (F-032), plus one low point about
the testability of FR-012 (F-033).

Every earlier finding stays closed (table below). Under the charter,
F-030 is a contradiction with a recorded owner answer on a "must" rule,
so this pass requests changes. Several of the nodes involved lie outside
the two latest impact sets. If komy has to widen the reopen again, that
is his decision, made through the lead.

## Findings

### F-030 - [high] Q-024 "yes" contradicts the cap rule, and the candidate still calls Q-024 open
- Where: `artifacts/02-requirements.md`: the "Monthly cap reached"
  exception ("is open (Q-024)"); BR-006 Statement ("up to KES 25,000 a
  month, never more") and Open-questions; FR-008 Statement and
  Acceptance-oracle ("no request is made that could take the month past
  the cap"); NFR-005 Measure; the status note and "Open questions"
  ("Q-024 to Q-028 ... open").
- Problem: MANIFEST records Q-024 as answered: "yes: when the monthly cap
  is reached, farmers who already have a preliminary plan can still
  confirm and get their final design" (receipt "group 3 confirmed,
  push"). FR-005 has the planner prepare the final design and the full
  roadmap in the farmer's language, so a final design needs a Claude
  request. FR-008 and NFR-005 forbid any request that could take the
  month past KES 25,000. Q-024 yes requires that request after the cap
  is reached. The candidate does not record the answer. It does not say
  whether a final design is exempt from the cap, or whether part of the
  monthly budget is held back for final designs. It does not say what
  the farmer sees if a final design cannot be made.
- Why it matters: two recorded owner answers (Q-012 and Q-049 against
  Q-024) now conflict on a "must" cost rule. As written, a design that
  meets FR-008's oracle breaks Q-024, and a design that honours Q-024
  fails VER-008. The designer or the building team would have to choose
  which business rule gives way, which is a sponsor decision. A PASS
  here would put that conflict into the approved baseline.
- Requested change: record Q-024's answer in the requirements. Have komy,
  as sponsor, decide how it fits the "never more than KES 25,000" rule.
  Possible answers include part of the budget held back for final
  designs, final designs allowed to pass the cap, or the cap check
  applied to preliminary plans only. Then align BR-006, FR-008, NFR-005,
  VER-008, the "Monthly cap reached" exception and the open-question
  lists, and add an exception path if a final design can still be
  refused. If this needs nodes outside the current impact set, the lead
  asks komy to widen the reopen.

### F-031 - [medium] Q-030 and Q-028 answers create rules that no requirement carries
- Where: `artifacts/02-requirements.md` BR-002 Open-questions (Q-030) and
  "Notes for the lead" ("Q-030 now matters more"); RISK-008 Treatment
  ("later rule changes depend on Q-030"); RISK-006 Treatment ("a per-day
  or per-visitor limit, if komy wants one (Q-028)"); the exceptions
  section (no daily-cap path); the status note and "Open questions".
- Problem:
  - Q-030 is answered: "yes: the vet or livestock officer re-checks every
    later change to the planner's fixed rules". The candidate's own note
    says this matters because Q-059 allows no "approximate" label in
    production, so an unchecked change would reach farmers unlabelled.
    No BR, LP-P or VER states the re-check rule or checks it.
  - Q-028 is answered "yes" (a daily cap per device and overall). The
    numbers are set by Q-069 (5 per internet address, 60 overall) and
    Q-073 (about 10 per address in practice is acceptable). The farmer
    meets this cap directly, yet no requirement states it, and no
    exception says what the farmer sees when it is reached. Only the
    Gate 4 record DEC-015 refers to it (VER-203).
- Why it matters: the re-check rule is a safety control. Without a
  requirement and a verification, the Gate 6 packet cannot carry it, and
  a later rule change could reach farmers without the vet's check. The
  daily cap changes who gets a plan. Its message to the farmer is a
  product-owner decision that a design-level VER cannot settle.
- Requested change: carry Q-030's answer as a rule with its owner and a
  check, for example in BR-002 or LP-P1 and VER-016 or VER-028. Carry
  Q-028's answer as a rule, with the Q-069 numbers, the Q-073 tolerance
  or a pointer to Gate 4 for them, an exception path for a farmer who
  hits the cap, and a verification. Otherwise, state inside the candidate
  why each answer does not change a Gate 2 node and where it is carried
  instead. Update RISK-006 and RISK-008 to match.

### F-032 - [low] Stale status text after answers and decisions recorded since v006
- Where: `artifacts/02-requirements.md` status note, "Anthropic's copy,
  stated once" items (2) and (7), approval precondition 7, FR-011
  Open-questions, FR-012 Statement and Source, "Open questions" (including
  the "Q-064 (recorded, open)" subsection), "Notes for the lead" (F-026
  triggers, DEC-001); `artifacts/00-brief.md` "Questions raised at Gate 1".
- Problem:
  - Q-064 was answered "a" when komy approved v006 (MANIFEST Approvals,
    "Q-064 a"), and Q-063 is answered. The candidate still lists both as
    open, and item (2) still says "If Q-064 is answered (b) ...".
  - FR-012 still calls triggers (b) and (c) "an analyst proposal; komy
    settles them at approval", but the v006 approval records "komy
    confirmed the FR-012 alerts (b) and (c)".
  - Item (7) says DEC-001 is "proposed" and must still be replaced, but
    MANIFEST shows it superseded by DEC-011.
  - The brief still says Q-064 is open.
- Why it matters: the product owner will approve this exact text. Stale
  "open" and "proposal" labels misstate what he has already decided, and
  they would carry into the approval brief and the Gate 6 packet.
- Requested change: bring each status in line with MANIFEST. Where
  Q-064 a fixes which notice sentence applies under granted zero
  retention, say so in FR-011, item (2) and LP-P7 (b)(iv). The sentence
  itself can stay for translation and the lawyer's check.

### F-033 - [low] FR-012 (c) promises "whatever form" but leaves unlisted refusals undefined
- Where: `artifacts/02-requirements.md` FR-012 Statement ("alert (c) must
  catch that refusal whatever form Anthropic gives it") and
  Acceptance-oracle; VER-021.
- Problem: the oracle names fixed lasting forms (alert fires) and fixed
  short forms (alert does not fire). It says nothing about a response
  that is in neither list. SRC-042 lists HTTP 403 `permission_error` and
  an archived-workspace key as lasting, and neither is named. SRC-042
  also gives an empty prepaid balance in a form Anthropic has not
  published. The earlier "on no other answer" rule is gone. A design
  that recognises only the listed forms passes VER-021 but breaks the
  "whatever form" promise. That promise cannot be tested as written.
  SRC-042 also warns that Anthropic's message wording "can change, so
  don't match on it", yet two oracle forms are told apart only by their
  message.
- Why it matters: the tester and the designer must guess what alert (c)
  does on an unlisted refusal. Alert (b) limits the harm, since a lasting
  refusal soon passes 1 in 4 that day, so this is low.
- Requested change: state the rule for responses in neither list (for
  example, any refusal not in the short-failure list alerts at once, or
  only the listed forms do, with alert (b) as the backstop and the gap
  named in RISK-012). Add HTTP 403 to whichever list it belongs in. The
  candidate does not need to say how messages are recognised.

## Observations (not findings)
- **Is the Console capture in the Q-067 record set obtainable?** SRC-041
  could not find out what an ordinary organization's Console shows about
  keeping, or whether it has a Data retention page at all. Anthropic's
  published way to tell is "Check your contract terms or contact your
  Anthropic account representative". komy chose the record set knowingly,
  and the check fails closed. Still, before approval it would help to
  have komy look at his own Console once. If it shows nothing about zero
  retention, the "capture showing no zero retention active" element could
  fail for a reason unrelated to the rule. The last time this happened,
  it caused this reopen.
- **Q-069 and Q-073 are not reconciled.** The per-address cap is "at most
  5" in Q-069 and "up to about 10 in practice" in Q-073 (SRC-044). If
  F-031 brings the daily cap into the requirements, it should state the
  accepted tolerance, not "at most 5".
- **Carried over: "not retained by default".** SRC-041 offers a
  contextual reading but still no published reconciliation. LP-P7 (b)(v)
  remains the safeguard.
- **Seventh pass.** discovery-flow asks the lead to stop at a third pass
  and ask whether the framing is the problem. Passes 005 to 007 came from
  new evidence or new owner answers, not from unclear wording. MANIFEST
  still does not show that the framing question was asked.
- **MANIFEST housekeeping (script or lead):**
  - "Current-requirements" reads v006, which is invalidated;
  - the Coverage line describes v006;
  - the receipt and specialist items listed in pass 006 are still open:
    the empty "Specialist consultations" table, the I-001-looking Profile,
    Framing and Policy receipts, the mixed receipts on Q-033, Q-034,
    Q-039, Q-040, Q-045, Q-046 and Q-050, and the LP-P6 record quoting
    LP-2, LP-3 and LP-7 to LP-10.
- A PASS on a later pass will still not approve anything. komy, as
  product-owner, decides on the exact hash.

## Closure of earlier findings
> One row per finding from every earlier pass. Closure is exactly one of fixed,
> withdrawn, disputed (the note answers the author's reason) or accepted-risk
> (the note cites the RISK-NNN a human accepted with pex.sh risk accept).

| Finding | Pass | Closure | Note |
| --- | --- | --- | --- |
| F-001 | 001 | fixed | Still fixed in v007, which does not change FR-011. The notice before submit, the lawful basis, the privacy contact, the lawyer-checked exception for Claude and komy's confirmed Q-066 sentence all remain (stale Q-064 status: F-032). |
| F-002 | 001 | fixed | Not affected. "Where planner data may sit" still names every place with its limit, including the komy-owned-store row. |
| F-003 | 001 | fixed | Not affected. FR-002 and FR-005 keep the Q-039 contents, deep litter only. |
| F-004 | 001 | fixed | Not affected. "Kinds of number in a plan" still lists every kind with its checker. |
| F-005 | 001 | fixed | Still fixed. FR-012 alert (a), the 1-in-4 withheld-plan alert, and NFR-006 are unchanged. |
| F-006 | 001 | fixed | Not affected. Q-015 and Q-042 remain in BR-001, LP-P3, LP-P4 and VER-017. |
| F-007 | 001 | fixed | Not affected. BR-008, RISK-011 and VER-026 carry Q-043. |
| F-008 | 001 | fixed | Not affected. The read-back is recorded as Q-051 to Q-054, and approval preconditions 1 to 7 stay met. The new owner answers since v006 fall under F-030 to F-032, not under this finding. |
| F-009 | 001 | fixed | Not affected. The units (Q-045), the ranges from the checked rules and FR-015 (Q-046) are unchanged. |
| F-010 | 001 | fixed | Not affected. The FR-012 and FR-014 guardrails remain. A-001 and A-002 are recorded. |
| F-011 | 001 | fixed | Not affected. FR-013 and VER-022 remain. A-003 is validated. |
| F-012 | 001 | fixed | BR-006, FR-008 and NFR-005 still state the KES 25,000 cap, the "cannot pass the cap" rule, the exchange rate set by hand and East Africa Time, which is what F-012 asked for. The new conflict with Q-024's answer is raised separately as F-030. |
| F-013 | 001 | fixed | Not affected. The 30-day and 31-day senses are still stated once and used consistently. |
| F-014 | 001 | fixed | Not affected. LP-P1 to LP-P5 name the specialists. Recording them in MANIFEST is still a lead action. |
| F-015 | 002 | fixed | Not affected. The Q-058 b limit applies to the platform only, under Q-061 as re-answered. |
| F-016 | 002 | fixed | Still fixed, and the check is now more workable. LP-P7 (b)(i), VER-019 and VER-028 use komy's Q-067 record set to show standard keeping, in place of the Console setting SRC-041 shows ordinary organizations lack. The zero-retention branch is unchanged. |
| F-017 | 002 | fixed | Not affected. Q-059 a still applies. |
| F-018 | 002 | fixed | Not affected. "Last visit, stated once" rests on Q-060 a. |
| F-019 | 002 | fixed | Not affected. FR-003, NFR-006 and VER-003 still cover numbers in words and in mixed forms. |
| F-020 | 002 | fixed | Not affected. Equipment counts stay with the vet, as komy confirmed at the v004 approval. |
| F-021 | 002 | fixed | Not affected. The BR-005 example still matches its oracle. |
| F-022 | 002 | fixed | Not affected. SRC-032 to SRC-034 are cited with their working-tree caveat. |
| F-023 | 003 | fixed | Not affected. Q-060 is answered, and approval precondition 5 is met. |
| F-024 | 003 | fixed | Not affected in substance. The branch where the 31-day promise covers the platform only stands, with Q-065 a and Q-066 carried. |
| F-025 | 005 | fixed | Still fixed. Production uses exactly one of standard 30-day keeping or zero retention granted in writing. The record that shows standard keeping now follows Q-067 (SRC-044) consistently in item (1a), LP-P7 (b)(i), VER-019 and VER-028. |
| F-026 | 005 | fixed | Still fixed and widened. FR-012 (c) now also covers used-up prepaid credit (Q-068, SRC-043), billing failure, and named lasting and short forms from SRC-042. RISK-012, VER-021 and the exceptions line are aligned. Two leftovers are raised separately: the stale "analyst proposal" label (F-032) and unlisted forms (F-033). |
| F-027 | 005 | fixed | Not affected. Item (6), the komy-owned-store row, LP-P7 (b)(iii) and VER-019 remain. |
| F-028 | 005 | fixed | Not affected. Item (2) still states the basis accurately and cites the Q-066 confirmation. |
| F-029 | 005 | fixed | The fix asked for stands: item (7) says inside the candidate that DEC-001 was out of date and must be replaced. MANIFEST now shows DEC-001 superseded by DEC-011. The stale "proposed" wording in item (7) is raised as F-032. |
