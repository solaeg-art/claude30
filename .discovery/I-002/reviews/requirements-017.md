# Review - requirements pass 017

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: requirements
Pass: 017
Reviewer-role: independent-challenger
Fresh-context: yes
Candidate: baselines/requirements/v018
Candidate-hash: sha256:0e4aa49f19fad11fd8117aaf61ed100e950fb3bca4317da1cdd23dca697e13b3
Inputs: .discovery/I-002/baselines/requirements/v018/. I read its MANIFEST.md. In 02-requirements.md I read lines 1 to 840 (header, change table, "Stated once", processes, exceptions, kinds of number, data places, approval, launch and later checks), BR-009 to BR-015, FR-001 to FR-005, FR-015 to FR-026, NFR-001 to NFR-006, RISK-016 to RISK-020, all of VER-001 to VER-038, "Open questions" to line 2152 and "Notes for the lead" readings (24) to (37). I read 01-stakeholders.md lines 14 to 48 and the glossary row "Launch precondition" (line 106). I read 00-brief.md lines 14 to 33 and 138 to 149, and grepped it for the exposure-period lines. I did not re-read the decisions or the evidence files. Other inputs: .discovery/_toolkit/roles/independent-challenger.md; the project CLAUDE.md; requirements-016.md in full. For F-001 to F-066 I relied on the closure table of pass 016 and rechecked only where v018 changed the text they concern. From .discovery/I-002/MANIFEST.md I read the Status line, the Baselines rows for requirements v017 and v018, the Questions rows Q-147 to Q-159 and the Assumptions rows A-004 to A-006. The dispatch names the new answers (Q-147, Q-157, Q-158, Q-159). I used that only to find places to check. I did not open drafts/ or any author working notes. I have no shell, so I did not recompute the aggregate hash. The hash above is the MANIFEST.md Baselines row for requirements/v018 and the dispatch's hash. The two match.
Verdict: CHANGES_REQUESTED
Residual-risks: none named here; "Approval preconditions" point 5 correctly lists the 20 risks that need the risk-owner's acceptance, with RISK-017 to be put to komy on its own

## Summary
komy's four new answers are written in faithfully, and each matches its
MANIFEST.md row:
- **Q-147:** "Later checks", LC-1, LC-2, FR-017 and VER-016.
- **Q-157:** the deadline is komy's date, or 3 months after the earlier of
  launch and the first real sending, if that is earlier. This is applied
  the same way in "How Q-140, Q-152 and Q-153 fit together", LP-P8,
  BR-012, FR-026, RISK-017, VER-028 and VER-038.
- **Q-158:** LP-P10, BR-009 and VER-028. The fix and re-test runs before
  launch, and the read-through must use the wording that goes live.
- **Q-159:** the exception step counts only when the lawyer's written
  check finds it adequate. A check that finds it not adequate, or gives no
  finding, does not count. This closes F-068. RISK-017's "at most 3
  months" is now backed by the rules.

Q-152 is still recorded honestly as chosen against the recommendation.
RISK-017's changed wording is flagged for acceptance once, knowingly, for
the frozen text.

Every earlier finding F-067 to F-072 is closed (see the closure table).
The analyst readings (30) to (37) are listed for komy to confirm.

One medium finding remains (F-073). It is about farmer safety, and it
comes from the new F-069 rule. A plan whose setup money may never come
back gets no "You could lose money" line. The line it gets instead tells
the farmer to "see when it comes back". Three low findings follow (F-074
to F-076).

## Findings

### F-073 - medium - A case whose setup money does not come back within 3 years gets no loss line, and the setup-not-yet-back line it gets says the money will come back
- **Where:** "How money ranges are built" point 1 (the loss line "for a
  running loss only"; the setup-not-yet-back line, proposed "Below zero
  because your setup money has not yet come back in the first year. See
  when it comes back below."); "The first-year figure and when the setup
  money comes back" ("not within 3 years"; "about N months, or not within
  3 years in a bad case"); BR-010; FR-002 (c); FR-005 (c); FR-020;
  NFR-006; VER-002, VER-005, VER-032; RISK-016 Treatment; "Notes for the
  lead" reading (33).
- **Problem:**
  - Under the new rule, a first-year case below zero gets the
    setup-not-yet-back line, and no loss line, whenever that case's
    monthly profit is zero or more.
  - That includes cases whose monthly profit is zero or small. In those
    cases the setup money does not come back within 36 months, or never
    comes back. The evidence makes this likely in the bad case. SRC-061
    has 100 hens at about break-even at 65 per cent lay.
  - The farmer then sees no "You could lose money" anywhere for that
    case. Beside the first-year figure he is told "See when it comes back
    below". The payback line then says "not within 3 years".
  - So the wording implies the money will come back, while the plan's
    own figures say it may not. That fails the candidate's own test: "The
    wording is true whenever it is shown".
  - Q-148 ("so it can show a loss, with a You could lose money line") is
    meant to warn a farmer who may borrow for the setup. A farmer who
    puts in setup money and does not get it back in 3 years has lost
    money on any plain reading.
  - None of the fixtures covers this case. The setup fixture has payback
    inside the range, and the loss fixture has a negative monthly profit.
- **Why it matters:** This is the money a farmer or his family may borrow
  (RISK-016, A-004). The warning komy chose is missing in exactly the case
  where the bad case does not pay back. The line shown instead reassures
  him.
- **Requested change:** Say what sits beside a first-year case, and
  beside the payback line, when that case's setup money does not come
  back within 36 months:
  - for example the loss line, or a fixed variant such as "You could lose
    money: in a bad case the setup money does not come back within 3
    years";
  - and the setup-not-yet-back line only when that case pays back within
    36 months.

  Make every proposed wording true in every case where it is shown. Add a
  fixture to VER-002, VER-005 and VER-032: monthly profit at or above
  zero and payback "not within 3 years" in the bad case. Add a good text
  and a bad text to NFR-006. Put the rule to komy as a reading next to
  (33).

### F-074 - low - Which "profit per month" decides the line on a mixed plan's first-year figure, and what the comparison's "profit" covers, are not stated
- **Where:** "How money ranges are built" point 1 ("if the same case's
  profit per month once the birds produce is zero or more"); "A mixed
  plan" (first-year figure and payback for the whole plan only; every other
  figure per type and in total); BR-014; FR-021 (each way's "profit
  range"); FR-005 (d); VER-033.
- **Problem:**
  - **The mixed plan.** In a mix, the first-year figure is shown only for
    the whole plan, but profit per month is shown per type and in total.
    The rule does not say which monthly profit decides between the
    setup-not-yet-back line and the loss line. The obvious reading is the
    total, but it is not stated.
  - **When "once the birds produce" starts.** In a mix it is not defined
    for the total, because broilers sell at about 5 to 6 weeks and layers
    lay from about 5 months.
    - Example: in the bad case, broiler monthly profit is below zero and
      the total is above it. The farmer then sees a loss line beside the
      broiler figure and the reassuring line beside the whole-plan first
      year.
  - **The comparison.** FR-021 does not say whether each way's "profit"
    is per month or over a period that takes away setup. If the "build"
    way's profit takes away the building cost, the loss line would fire on
    setup that has not yet come back. That is the F-069 problem again, now
    inside the comparison, which the loss-line rule covers ("each way's
    profit").
- **Requested change:**
  - Name the monthly profit that the first-year line rule uses in a mix,
    and when a mix's total monthly profit starts.
  - State the period and what is taken away for each way's profit in the
    comparison, under the same label rule.
  - Add a mixed fixture to VER-005 and a comparison case to VER-033.

### F-075 - low - Two places say an adverse lawyer's view keeps the stop in place, which Q-159 does not say
- **Where:** "How Q-140, Q-152 and Q-153 fit together" point 3 ("If the
  lawyer's view is against the sending, or the lawyer does not find the
  exception adequate, step (iii) is not done and AI pictures stay stopped
  after the deadline"); RISK-017 Treatment ("if the lawyer advised against
  the sending or does not find the exception adequate, the stop holds
  after that limit"); against Exceptions "AI pictures stopped" ("the stop
  lasts until he does"), LP-P8, BR-012's oracle and VER-028. Those turn only
  on the written check finding the exception adequate.
- **Problem:**
  - There are two lawyer records:
    - the LP-P4 / LP-P8 (2) view, given before any terms or exception
      exist;
    - the Q-159 written check of the exception.
  - Point 3 and RISK-017 treat an adverse first view as if it made step
    (iii) not done. Read literally, the stop would then hold even after
    the lawyer later checks a real exception and finds it adequate. The
    oracles and Q-159 say it lifts.
  - RISK-017 is the wording komy must accept word for word, so the
    sentence should be exact.
- **Requested change:** Make a wording-only change: step (iii) and the
  stop depend only on the written check of the exception (Q-159). An
  earlier adverse view does not by itself keep the stop in place, but in
  practice it makes a later adequate finding less likely.

### F-076 - low - One stakeholder row still describes the picture-company exposure as running "from launch"
- **Where:** `01-stakeholders.md` row "Legal reviewer for the warnings and
  data handling" ("the lawyer must be shown that this transfer runs
  unchecked from launch until that date").
- **Problem:** F-072 fixed the farmer, authority and picture-company rows,
  and the header says the exposure "can start before launch". This row
  still says "from launch". What the lawyer is shown is the basis of the
  LP-P8 (2) view. Under Q-157 that view should cover sending from the
  hosted test copy before launch, and the 3-month count from whichever
  comes first.
- **Requested change:** Make a wording-only update in line with the other
  rows, or point the row to RISK-017 as governing.

## Observations (not findings)
- **VER-028 is an inspection "before the planner is first reachable".**
  Its last part is a check "on the deadline", which may come after
  launch. Gate 4 should give that part its own timing and evidence owner
  (data-owner), so the check is not taken as done at launch.
- **LP-P8 (3) still bounds komy's date at "no later than 3 months after
  launch".** That is consistent: the deadline sentence then brings it
  forward under Q-157. Reading (36) states this plainly.
- **Reading (37), "more than half" of about 5 farmers,** is a reasonable
  reading of "until most understand it". Gate 4 should still fix the
  minimum number shown and record the language each farmer read (as
  noted in pass 016).
- **The 20-bird floor (reading 34) sends a mix with a small type to the
  "not enough" route for the full number asked.** That plan is larger
  than what fits. It follows Q-142's same share and is put to komy. The
  approval brief should show him the example (200 layers and 25 kienyeji).
- **Decisions and older evidence** are carried with the hashes in the
  v018 MANIFEST.md. I did not re-read them.
- **This verdict approves nothing.** komy decides on the exact hash: as
  product-owner, and as risk-owner for the 20 risks in point 5, with
  RISK-017 put to him on its own.

## Closure of earlier findings
> One row per finding from every earlier pass. Closure is exactly one of fixed,
> withdrawn, disputed (the note answers the author's reason) or accepted-risk
> (the note cites the RISK-NNN a human accepted with pex.sh risk accept).

| Finding | Pass | Closure | Note |
| --- | --- | --- | --- |
| F-001 | 001 | fixed | Not affected. |
| F-002 | 001 | fixed | Not affected. |
| F-003 | 001 | fixed | Still fixed. Deep litter only (BR-014). |
| F-004 | 001 | fixed | Not affected. |
| F-005 | 001 | fixed | Not affected. |
| F-006 | 001 | fixed | Still fixed. The setup-not-yet-back line joins the Q-070 list, with the translator and the lawyer (VER-017). |
| F-007 | 001 | fixed | Not affected. |
| F-008 | 001 | fixed | Still fixed. MANIFEST.md shows Q-147, Q-157, Q-158 and Q-159 answered. The candidate proposes no open question. |
| F-009 | 001 | fixed | Not affected. |
| F-010 | 001 | fixed | Not affected. |
| F-011 | 001 | fixed | Not affected. |
| F-012 | 001 | fixed | Not affected. |
| F-013 | 001 | fixed | Not affected. |
| F-014 | 001 | fixed | Not affected. |
| F-015 | 002 | fixed | Not affected. |
| F-016 | 002 | fixed | Not affected. |
| F-017 | 002 | fixed | Still fixed. The display conflict (F-067) is resolved. |
| F-018 | 002 | fixed | Not affected. |
| F-019 | 002 | fixed | Not affected. |
| F-020 | 002 | fixed | Not affected. |
| F-021 | 002 | fixed | Not affected. |
| F-022 | 002 | fixed | Not affected. |
| F-023 | 003 | fixed | Not affected. |
| F-024 | 003 | fixed | Not affected. |
| F-025 | 005 | fixed | Not affected. |
| F-026 | 005 | fixed | Not affected. |
| F-027 | 005 | fixed | Not affected. |
| F-028 | 005 | fixed | Not affected. |
| F-029 | 005 | fixed | Not affected. |
| F-030 | 007 | fixed | Not affected. |
| F-031 | 007 | fixed | Not affected. |
| F-032 | 007 | fixed | Still fixed. Both the brief and the stakeholder map say 02-requirements.md and RISK-017 govern. |
| F-033 | 007 | fixed | Not affected. |
| F-034 | 008 | fixed | Not affected. |
| F-035 | 008 | fixed | Not affected. |
| F-036 | 008 | fixed | Not affected. |
| F-037 | 008 | fixed | Not affected. |
| F-038 | 009 | fixed | Not affected. |
| F-039 | 009 | fixed | Not affected. |
| F-040 | 009 | fixed | Not affected. |
| F-041 | 010 | fixed | Not affected. |
| F-042 | 011 | fixed | Not affected. |
| F-043 | 011 | fixed | Not affected. |
| F-044 | 011 | fixed | Not affected. |
| F-045 | 013 | fixed | Not affected. |
| F-046 | 013 | fixed | Not affected. |
| F-047 | 013 | fixed | Not affected. |
| F-048 | 013 | fixed | Not affected. |
| F-049 | 013 | fixed | Not affected. |
| F-050 | 013 | fixed | Not affected. |
| F-051 | 014 | withdrawn | Lapsed, as recorded in pass 015. |
| F-052 | 014 | withdrawn | Lapsed, as recorded in pass 015. |
| F-053 | 014 | fixed | Not affected. |
| F-054 | 015 | fixed | Still fixed. See F-073 for one gap in the new loss-line rule. |
| F-055 | 015 | fixed | Not affected. |
| F-056 | 015 | fixed | Still fixed. Payback now has a stated start (F-067). |
| F-057 | 015 | fixed | Not affected. |
| F-058 | 015 | fixed | Not affected. |
| F-059 | 015 | fixed | Still fixed. The remaining "lawyer-checked" gap was F-068, now fixed. |
| F-060 | 015 | fixed | Still fixed. The cut below 20 is closed under F-070. |
| F-061 | 015 | fixed | Still fixed. The change table adds the fifth pass. Point 5 notes RISK-017's changed wording and that it is accepted once, for the frozen text. |
| F-062 | 015 | fixed | Still fixed. What happens on a misreading is now Q-158, written into LP-P10. |
| F-063 | 015 | fixed | Not affected. |
| F-064 | 015 | fixed | Still fixed. FR-003 now also allows the payback range forms. |
| F-065 | 015 | fixed | Not affected. |
| F-066 | 015 | fixed | Still fixed. |
| F-067 | 016 | fixed | "How money ranges are built" states once which figures show three cases and that "about X more" for money and payback are the only two two-ended ranges. BR-010, FR-002, FR-003, FR-005, FR-020, VER-002, VER-005 and VER-032 follow it. Payback counts from the arrival of the first birds, and a mix shows it for the whole plan. These are readings (30) to (32), for komy. |
| F-068 | 016 | fixed | Put to komy as Q-159 and answered as recommended. The exception counts only when the lawyer's written check finds it adequate. LP-P8, BR-012, FR-023, RISK-017, VER-028 and VER-038 are aligned, so RISK-017's "at most 3 months" now holds. One wording overstatement remains as F-075. |
| F-069 | 016 | fixed | The loss line is now for a running loss. A separate setup-not-yet-back line is added, with a setup fixture in VER-002, VER-005 and VER-032 and an NFR-006 good text. The case where setup does not come back within 3 years is new finding F-073. |
| F-070 | 016 | fixed | No plan goes below 20 birds of a type. The cut instead falls to FR-019 for the number asked. BR-014, FR-015, FR-019, VER-025 and VER-031 are aligned, with the 25-kienyeji fixtures. This is reading (34). |
| F-071 | 016 | fixed | While pictures are stopped, there is no budget check and no set-aside for new plans, and they never get pictures. Plans started earlier keep their set-aside. FR-023, FR-025, Exceptions, RISK-020, VER-035 and VER-037 are aligned. This is reading (35). |
| F-072 | 016 | fixed | The glossary row "Launch precondition" lists LP-P10 as chosen. The farmer, authority and picture-company rows and brief row Q-136 now show the exposure starting at the first real sending and point to RISK-017. One further row with the same stale wording is new finding F-076. |
