# Review - requirements pass 008

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: requirements
Pass: 008
Reviewer-role: independent-challenger
Fresh-context: yes
Candidate: baselines/requirements/v008
Candidate-hash: sha256:af2ade12bfea86df498f375cd9bcde9d57874edfdd75e47e9bada752dd2c9643
Inputs: .discovery/I-002/baselines/requirements/v008/. I read artifacts/02-requirements.md in full; artifacts/00-brief.md (the "Questions raised at Gate 1" section); the SRC-043 to SRC-046 rows of the source register in artifacts/01-stakeholders.md; artifacts/evidence/SRC-045.md and SRC-046.md in full; and artifacts/decisions/DEC-015.md. Other inputs: .discovery/_toolkit/roles/independent-challenger.md; .discovery/_toolkit/discovery-flow.md (the Gate 2 section); .discovery/_toolkit/templates/initiative/REVIEW.md; the project CLAUDE.md; and the prior reviews requirements-001.md to requirements-007.md (007 in full, the others through their findings and verdicts). As the dispatch directed, I read .discovery/I-002/MANIFEST.md for question states and answers, approvals, decisions, baselines and the Invalidations rows. To confirm one point (F-037), I also read one line of the earlier frozen baseline v006 (FR-011 Statement). That baseline is frozen, not a draft, but it falls outside the strict input list, so I disclose it here. F-037 also stands on the candidate's own "Answered since" table. I did not open or use the drafts/ directory. The dispatch held no drafts and no author reasoning. I treated MANIFEST's "Latest-handoff" line as a claim to check, not as evidence. I have no shell, so I did not recompute the aggregate hash. The hash above comes from the dispatch and MANIFEST.md.
Verdict: CHANGES_REQUESTED
Residual-risks: none

## Summary
The four pass-007 findings are fixed:

- **F-030 (Q-024 against the exact cap).** komy's Q-074 A is carried
  consistently in target process step 10, the "Monthly cap reached"
  exception, BR-006, FR-008, NFR-005 and VER-008. The cap stays exact,
  each preliminary plan sets aside the most its final design can cost,
  new preliminary plans stop earlier, and the first attempt at a final
  design comes from its own set-aside amount. Two parts are the analyst's
  reading, not komy's words, and the candidate says so: the carry-over
  across the month change and what happens when an attempt fails. They are
  listed for the approval brief.
- **F-031 (Q-030, Q-028).** Q-030 and Q-075 are carried by BR-002, the new
  FR-017 and VER-029, RISK-002 and RISK-008. Q-028 is carried with Q-069,
  Q-073 and Q-070 by the new FR-018 and VER-030, a "Daily limit reached"
  exception and RISK-006. The per-address oracle tests within one web
  process, which matches the tolerance komy accepted.
- **F-032 (stale text).** The statuses now match MANIFEST: Q-063, Q-064 a,
  the FR-012 (b) and (c) confirmation, DEC-011 superseding DEC-001, and
  the brief.
- **F-033 (unlisted refusals).** FR-012 (c) now alerts on any refusal that
  is not on the short-failure list, and it names HTTP 403. VER-021 tests
  one unlisted form. The rule is marked as an analyst proposal for komy.

The new cap mechanism has one gap that a builder would have to guess at
(F-034, medium). An amount is set aside whenever a preliminary plan
**starts**. It is released only when a final design is shown or a plan is
deleted. The candidate does not say what happens when the preliminary
attempt produces no plan. That is a normal path: busy, withheld by the
check, or refused by Anthropic, and alert (a) tolerates up to 1 in 4. Read
literally, those amounts are never released, and the planner would pause
new plans for real farmers. Three low points follow: F-035 (an exchange-rate
change against the "first attempt is always made" oracle), F-036 (what the
daily limit does to real farmers) and F-037 (FR-011 was changed outside
every recorded impact set).

All the requested changes fall on nodes already in the impact sets
(BR-006, FR-008, NFR-005, VER-008, RISK-006, and the new FR-018), except
F-037. For F-037 the lead either records FR-011 or asks komy to widen the
reopen. Every earlier finding stays closed (table below).

## Findings

### F-034 - [medium] An amount set aside for a preliminary plan that is never produced is never released
- Where: `artifacts/02-requirements.md` FR-008 Statement ("When it starts a
  preliminary plan, it sets aside ... An amount set aside is released when
  the final design is shown or the plan is deleted") and Acceptance-oracle
  (5); BR-006 Statement; NFR-005 Measure; VER-008 Method; the "Monthly cap
  reached" exception; target process step 10.
- Problem: an amount is set aside when a preliminary plan **starts**, before
  its AI request. Many starts produce no plan: the AI is busy or does not
  answer, the text fails the FR-003 check, or Anthropic refuses (FR-012
  counts all three, and alert (a) only fires above 1 in 4 a day). The
  candidate names two release events, "final design shown" and "plan
  deleted". Neither happens to a start that produced no plan: no link was
  given, and nothing may exist to delete. The candidate does not say
  whether a planner record exists for a failed start, or whether its last
  visit starts a 30-day clock. VER-008 never makes a preliminary attempt
  fail. Under the carry-over rule, these amounts also count against every
  later month.
- Why it matters: BR-006 is a "must" rule that keeps the planner open to
  real farmers within the cap. One literal reading leaks a set-aside amount
  on every failed start. Over time the leaked amounts fill the room under
  the cap, and new preliminary plans pause, possibly for good, with no
  month change to clear them. Another reading holds them for 30 days. A
  third releases them at once. A builder or tester would have to pick one.
  The choice changes how many farmers get a plan, which is a cost rule
  komy decided (Q-074 A).
- Requested change: say when the set-aside amount for a preliminary start
  that produces no shown plan is released (for example, at once when no
  preliminary plan is shown), and whether its own cost is still recorded.
  Add that case to FR-008's oracle and to VER-008. If it is an analyst
  reading of Q-074 A, list it with the other readings for komy's approval
  brief.

### F-035 - [low] An exchange-rate change can break "the first final-design attempt is always made" or the exact cap
- Where: `artifacts/02-requirements.md` FR-008 Statement and
  Acceptance-oracle (1), (3) and (6); NFR-005 Measure ("0 waiting
  preliminary plans whose first final-design attempt is refused because of
  the cap"); the "Monthly cap reached" exception.
- Problem: set-aside amounts are in KES at the rate komy set when the plan
  started. If komy later raises the rate (the shilling weakens), the most a
  final design can cost in KES becomes larger than its set-aside amount.
  The candidate covers a rate change only for a **retry** after a failed
  attempt. It does not say whether existing set-aside amounts are recalculated
  at a rate change. If they are, oracle (1) can fail with no request made.
  If they are not, a first attempt that oracle (3) and NFR-005 require can
  take recorded cost past the cap, which the Statement and oracle (6)
  forbid.
- Why it matters: in this edge case two oracles of the same "must" rule
  cannot both pass, and the designer would decide which one gives way.
  komy sets the rate by hand and changes are rare, so this is low.
- Requested change: state what a rate change does to existing set-aside
  amounts, and what happens to a first attempt that its set-aside amount
  and the free room no longer cover. Align FR-008, NFR-005 and VER-008.
  Mark it as an analyst reading if komy has not decided it.

### F-036 - [low] What the daily limit does to real farmers is not stated: shared addresses and failed attempts
- Where: `artifacts/02-requirements.md` FR-018 Statement ("A 'new plan' is
  a new preliminary plan for which an AI request is started"); RISK-006
  Statement and Treatment; the "Daily limit reached" exception;
  `artifacts/decisions/DEC-015.md` Cons and Record 2.
- Problem:
  - DEC-015 records that "farmers sharing an address share the limit".
    It also notes, from the designer's background knowledge and
    unverified, that many Kenyan mobile users share addresses through
    their operator. komy acknowledged this at the decision ("people sharing
    one connection count together"). The Gate 2 nodes now make the
    per-address limit a "must" rule, but RISK-006 names only misuse. It
    does not name the effect on real farmers: one farmer's plans can turn
    away others on the same connection.
  - By FR-018's own definition, a start whose AI request fails (busy,
    withheld, refused) counts toward both limits. During an Anthropic
    outage, farmers retrying can use up their 5 and the day's 60 before the
    service is back. Nothing in FR-018, RISK-006 or RISK-012 says so, and
    komy's Q-069 answer ("5 new plans a day") does not settle it.
- Why it matters: these are the ways real farmers will most often meet the
  daily limit. The product owner is about to approve the rule without
  seeing either effect in the requirements, and RISK-006 goes to the
  risk-owner with that gap.
- Requested change: name both effects in RISK-006 or FR-018, citing DEC-015
  for the shared-address effect. State whether failed starts count toward
  the limits. If that is an analyst reading of Q-069, list it for komy's
  approval brief.

### F-037 - [low] FR-011 changed although no recorded reopen lists it
- Where: `artifacts/02-requirements.md` FR-011 Statement ("Under zero
  data retention granted by Anthropic, the sentence states that shorter
  period (Q-064 a, ...)") and Open-questions; the "Answered since the
  second Gate 2 reopen" row for Q-064, which lists FR-011 among the places
  changed; MANIFEST.md Invalidations rows from 2026-12-01T08:17:07Z to
  11:53:58Z.
- Problem: the four Invalidations rows against v006 list FR-012, VER-021,
  RISK-012, VER-019, VER-028, BR-002, BR-006, FR-008, NFR-005, VER-008,
  RISK-002, RISK-006 and RISK-008. FR-011 is not among them, yet the
  candidate changes its Statement and Open-questions (pass 007's F-032
  asked for this). The change only restates Q-064 a, which komy gave at the
  v006 approval, so the meaning does not change. But FR-011 is an approved
  node on the notice, the core privacy control of a sensitive initiative,
  and the record of what this reopen touched now leaves it out.
- Why it matters: impact sets tell Gate 3 and Gate 4 what to recheck. A
  changed node missing from them weakens the trace for a decision that
  komy, as data-owner, owns.
- Requested change: have the lead record FR-011 against this reopen, by
  asking komy to widen it to FR-011 or by whatever the script allows.
  Alternatively, return FR-011 to its v006 wording and keep the Q-064 a
  status in the prose sections only. Either is fine. This does not need a
  new owner answer.

## Observations (not findings)
- **How much Q-074 A holds back.** Each waiting preliminary plan holds its
  set-aside amount until its final design or its deletion. Each farmer's
  visit can renew that by another 30 days, and the amounts carry across
  months. With up to 60 new plans a day and most never confirmed, the
  reserved total could take a large share of KES 25,000. How large depends
  on the Gate 4 maximum-cost figures. komy chose "new preliminary plans
  stop earlier" knowingly. A worked example with the Gate 4 figures, set
  against the 20 final designs a month target (A-002), would show him how
  much earlier.
- **Rule versions between the preliminary plan and the final design.**
  Under FR-017, a farmer's final design may use a newer rule version than
  his preliminary plan, so sizes or bird numbers can differ between the
  two. Nothing forbids this. The product owner may want the final design
  to say so.
- **Harm pause and final designs.** FR-014 pauses only new plans (Q-057:
  "existing plan links keep working"). FR-008 and FR-018 now say outright
  that final designs are always made. So during a harm pause, final
  designs keep being made from the very rules the harm report may concern.
  Q-057 may have meant only that existing plans stay viewable. Worth one
  line in the approval brief. It is outside this reopen's impact set.
- **FR-017 Dependencies** names only LP-P1. LP-P2 also applies now.
- **Id reuse.** As SRC-045 and SRC-046 note, MANIFEST receipts on Q-033 and
  Q-040 quote "Q-075 a, Q-074 public at once", and the Policy-receipt
  quotes "Q-024 yes", all in another initiative's sense. Since I-002 now
  has its own Q-024, Q-074 and Q-075, a reader can confuse them. This is
  the same housekeeping item raised in passes 006 and 007, and it is now
  sharper.
- **MANIFEST housekeeping (script or lead), still open:** Current-requirements
  reads v006, the Coverage line describes v006, the Specialist
  consultations table is empty, and the LP-P6 record quotes only part of
  LP-1 to LP-11.
- **Eighth pass.** As in pass 007, the passes since 005 came from new
  evidence or new owner answers, not from unclear wording. MANIFEST still
  does not show that the framing question discovery-flow suggests after a
  third pass was asked.
- A PASS on a later pass will still not approve anything. komy, as
  product-owner, decides on the exact hash.

## Closure of earlier findings
> One row per finding from every earlier pass. Closure is exactly one of fixed,
> withdrawn, disputed (the note answers the author's reason) or accepted-risk
> (the note cites the RISK-NNN a human accepted with pex.sh risk accept).

| Finding | Pass | Closure | Note |
| --- | --- | --- | --- |
| F-001 | 001 | fixed | Still fixed. FR-011 keeps the notice before submit, the lawful basis, the rights, the privacy contact and komy's confirmed Q-066 sentence. Its Q-064 status is now current. The change outside the impact sets is raised separately as F-037. |
| F-002 | 001 | fixed | Not affected. "Where planner data may sit" still names every place with its limit. FR-018's per-address count adds no place (DEC-015 A, in memory only). |
| F-003 | 001 | fixed | Not affected. FR-002 and FR-005 keep the Q-039 contents, deep litter only. |
| F-004 | 001 | fixed | Not affected. "Kinds of number in a plan" still lists every kind with its checker. FR-017 now also covers later changes. |
| F-005 | 001 | fixed | Not affected. FR-012 alert (a) and NFR-006 are unchanged. |
| F-006 | 001 | fixed | Not affected. Q-015 and Q-042 remain in BR-001, LP-P3, LP-P4 and VER-017. The daily-limit message is in the Q-070 two-language list. |
| F-007 | 001 | fixed | Not affected. BR-008, RISK-011 and VER-026 carry Q-043. |
| F-008 | 001 | fixed | Not affected. Approval preconditions 1 to 7 stay met. Precondition 3 now lists Q-074 as answered. |
| F-009 | 001 | fixed | Not affected. The units, the ranges from the checked rules and FR-015 are unchanged. |
| F-010 | 001 | fixed | Not affected. The FR-012 and FR-014 guardrails remain. A-001 and A-002 are recorded. |
| F-011 | 001 | fixed | Not affected. FR-013 and VER-022 remain. A-003 is validated. |
| F-012 | 001 | fixed | The KES 25,000 cap, the "cannot pass the cap" rule, the hand-set rate stored with each cost, and East Africa Time all remain in BR-006, FR-008 and NFR-005. The new gaps in the set-aside mechanism are raised as F-034 and F-035. |
| F-013 | 001 | fixed | Not affected. The 30-day and 31-day senses are still stated once and used consistently. |
| F-014 | 001 | fixed | Not affected. LP-P1 to LP-P5 name the specialists. Recording them in MANIFEST is still a lead action. |
| F-015 | 002 | fixed | Not affected. The Q-058 b limit applies to the platform only, under Q-061 as re-answered. |
| F-016 | 002 | fixed | Not affected. LP-P7 keeps the Q-067 record set in (b)(i), VER-019 and VER-028. |
| F-017 | 002 | fixed | Still fixed and extended. Q-059 a holds at launch, and FR-017 now stops an unchecked later change from reaching farmers unlabelled. |
| F-018 | 002 | fixed | Not affected. "Last visit, stated once" rests on Q-060 a. |
| F-019 | 002 | fixed | Not affected. FR-003, NFR-006 and VER-003 still cover numbers in words and mixed forms. |
| F-020 | 002 | fixed | Not affected. Equipment counts stay with the vet, and FR-017 (a) gives their later changes to the vet too. |
| F-021 | 002 | fixed | Not affected. The BR-005 example still matches its oracle. |
| F-022 | 002 | fixed | Not affected. SRC-032 to SRC-034 are cited with their working-tree caveat. |
| F-023 | 003 | fixed | Not affected. Q-060 is answered and approval precondition 5 is met. |
| F-024 | 003 | fixed | Not affected. The platform-only 31-day promise stands, with Q-065 a, Q-066 and Q-064 a carried. |
| F-025 | 005 | fixed | Not affected. Production uses exactly one of standard 30-day keeping (shown by the Q-067 record set) or zero retention granted in writing. |
| F-026 | 005 | fixed | Still fixed. FR-012 (c) now also alerts on any refusal not on the short-failure list, so an unpublished form is not missed. |
| F-027 | 005 | fixed | Not affected. Item (6), the komy-owned-store row, LP-P7 (b)(iii) and VER-019 remain. |
| F-028 | 005 | fixed | Not affected. Item (2) still states the basis accurately and now records Q-064 a. |
| F-029 | 005 | fixed | Item (7) now says DEC-001 is superseded by DEC-011, matching MANIFEST. |
| F-030 | 007 | fixed | Q-024 is recorded as answered and reconciled by Q-074 A (SRC-045) in target process step 10, the "Monthly cap reached" exception (with a fallback when a final design still cannot be made), BR-006, FR-008, NFR-005 and VER-008. The open-question lists are updated. The readings that are not komy's words are marked for his approval brief. Remaining gaps in the mechanism are F-034 and F-035. |
| F-031 | 007 | fixed | Q-030 and Q-075 are carried by BR-002, FR-017, VER-029, RISK-002 and RISK-008. FR-017 names the checker, komy's approval and a dated, version-named record. Q-028, Q-069, Q-073 and Q-070 are carried by FR-018, VER-030, the "Daily limit reached" exception and RISK-006. The per-address bound states the accepted tolerance, as the pass-007 observation asked. Effects on real farmers that are still unstated are raised as F-036. |
| F-032 | 007 | fixed | The status note, item (2), item (7), approval precondition 7, FR-011, FR-012, "Open questions", "Notes for the lead" and the brief now match MANIFEST. The Q-064 subsection reads "answered a". The FR-011 edit falls outside the recorded impact sets, which is raised as F-037. |
| F-033 | 007 | fixed | FR-012 (c) states a rule for refusals in neither list (alert, as an analyst proposal for komy), and HTTP 403 `permission_error` and archived-workspace keys are listed as lasting forms. VER-021 tests an unlisted form. RISK-012 names the rule. The candidate no longer relies on message wording to tell lasting forms apart. |
