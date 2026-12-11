# Review - requirements pass 021

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: requirements
Pass: 021
Reviewer-role: independent-challenger
Fresh-context: yes
Candidate: baselines/requirements/v022
Candidate-hash: sha256:504faf231a070d09ade89d453f5d87929e67ee7489988cc76be7d869ed39c45b
Inputs: .discovery/I-002/baselines/requirements/v022/. I read its MANIFEST.md. In 02-requirements.md I read lines 100 to 229 (the eighth to tenth pass notes and the change table), lines 451 to 1127 ("How money ranges are built", "The first-year figure and when the setup money comes back" with the three month-by-month tables, "The flock cycle"), the "Kinds of number in a plan" rows at lines 1355 to 1360, BR-010, FR-002, FR-003, FR-005, NFR-006, VER-002, VER-005, VER-032 and VER-033 in full, and readings (52) to (55) in "Notes for the lead" (lines 3222 to 3286). I searched the file for the old fixture months ("month 31", "25 to 34", "month 16", "18 to 22", "around month") to confirm none survive. Other inputs: .discovery/_toolkit/roles/independent-challenger.md; the project CLAUDE.md; requirements-020.md in full. For F-001 to F-079 I relied on the closure table of pass 020 and rechecked only where v022 changed the text they concern. From .discovery/I-002/MANIFEST.md I read the Latest-handoff line, the Baselines row for requirements/v022 and the Questions rows Q-162 and Q-163. The dispatch gave no drafts or author reasoning beyond naming F-080, F-081 and Q-162; I did not open drafts/ or any author working notes. I have no shell, so I did not recompute the aggregate hash. The hash above is the MANIFEST.md Baselines row for requirements/v022 and the dispatch's hash; the two match.
Verdict: PASS
Residual-risks: none named here; "Approval preconditions" point 5 still lists the risks that need the risk-owner's acceptance (RISK-016's ninth-pass treatment included; the tenth pass changes no RISK)

## Summary
F-080 and F-081 are fixed. No new finding.

- **F-080.** Both fixtures are rebuilt from stated made-up values, with
  a month-by-month table each, and a third (the setup-dipped check) is
  rebuilt as a broiler case. I re-worked every row of all three tables
  myself (month = 365/12 days, month 1 from the first birds' arrival,
  part months split by days, as the candidate states). Every event
  month, every monthly net and every running total matches to the
  nearest thousand. Every first-reach month, dip and payback month
  follows from the back-to-stay rule (Q-162). Details below.
- **F-081.** FR-005's statement and oracle and VER-005 now name the
  payback line, the restock line and "about X more" as the two-ended
  exceptions. That matches BR-010, VER-032 and "How money ranges are
  built".
- The corrected months are carried consistently into BR-010, FR-002,
  FR-005, NFR-006 (good and bad texts), VER-002, VER-005, VER-032,
  "Kinds of number" (month 18, 25 to 32; restock month 17) and reading
  (52). No old month (16, 31, 25 to 34, 18 to 22) survives.

### My re-work of the dip fixture (layers from day-old chicks)
- **Event months.** Good: first egg day 126 (4.14), sold day 560
  (18.41), chicks day 567 (18.64), new first egg day 693 (22.78),
  second sale day 1127 (37.05). Typical: 133 (4.37), 532 (17.49), 542
  (17.82), 675 (22.19), 1074 (35.31), chicks 1084 (35.64). Bad: 140
  (4.60), 504 (16.57), 518 (17.03), 658 (21.63), 1022 (33.60), chicks
  1036 (34.06). All match the stated months.
- **Part months.** I checked good month 5 (+106), 19 (+294), 23 (−93);
  typical month 5 (+23), 18 (+296), 23 (+77), 36 (+242); bad month 5
  (−51), 17 (+408), 18 (−265), 22 (−60), 34 (+412), 35 (−260). All
  match.
- **Running totals.** They match at every stated point.
- **Good case.** Below 1,250 at the end of month 17 (1,186). First
  reaches it at 18 (1,336), still above through the sale month 19 and
  months 20 and 21. Below at the end of 22, 23 and 24 (1,150; 1,057;
  1,207). At or above from 25 (1,357) to 36 (3,007). So R = 18 and the
  payback month is 25. The dip window now runs up to the payback month,
  as F-080 asked.
- **Typical and bad cases.** Typical first reaches its setup cost at
  29 (1,416 against 1,350) and stays. Bad first reaches it at 32
  (1,472 against 1,400) and stays, through its second sale and
  restock (1,584 at 36). Neither dips.
- **First-year figures and lines.** None reaches its setup cost by
  month 12, and all first-year figures are below zero. The cycle
  profit is above zero in every case. So the setup-not-yet-back line
  goes beside each case, with no loss line and no setup-loss line.
- **Payback line.** Only the good case dips, so the plain dip sentence
  applies: "...around month 18 ...; back to stay in about 25 to 32
  months". This is correct under the stated rule.
- **Restock lines.** The bad case's chicks arrive at 17.03 and 34.06,
  giving about months 17 and 34. The second runs past month 36 (first
  egg about 38.6), so its label is right.

### My re-work of the ready-to-lay gap fixture (bought at 19 weeks)
- **Event months.** Good: sold 14.04, chicks 14.27, new first egg
  18.41, second sale 32.68, chicks 32.91, next first egg 37.05.
  Typical: 13.12, 13.45, 17.82, 30.94, 31.27, 35.64. Bad: 12.20, 12.66,
  17.26, 29.23, 29.69, 34.29. All match.
- **Part months.** I checked good months 15 (+179), 19 (+23), 33
  (+377); typical months 14 (+185), 18 (−111), 31 (+476), 32 (−211), 36
  (−56); bad months 13 (+200), 18 (+48), 30 (+209), 35 (+39). All
  match.
- **Good and typical cases.** Good is below 1,500 through its first gap
  (highest 1,479 at 15). It first reaches the setup cost at 23 and
  stays (lowest later 2,869). Typical stays below 1,600 (highest 1,090
  before its gap), first reaches it at 27 and stays (lowest later
  1,818). Neither dips.
- **Bad case.**
  - It is below 1,700 through month 29 (1,543).
  - It first reaches the setup cost at month 30, the month that holds
    its second sale and its chicks (1,752).
  - It falls through the gap to 1,072 at 34, gains a little at the new
    first egg (1,111) and is at 1,236 at 36. That is about 1.7 months
    into the new flock's lay, below the setup cost.
  - R = 30, and there is no payback month. This is the version that
    pass 020 said can arise. Month 36 is now correctly described as
    early lay, not a rearing gap.
- **Lines.** Only the bad case dips, so "In a bad case, ... around
  month 30 ...; back to stay in about 23 to 27 months, or not within 3
  years in a bad case", with the setup-loss line, is correct.
  - Bad first-year case: its cycle profit is above zero and it is not
    back to stay, so it gets the setup-loss line.
  - Typical and good first-year cases: they do not reach the setup
    cost by month 12 and are back to stay, so they get the
    setup-not-yet-back line.
  - Restock lines: about months 12 (12.66) and 29 (29.69). Both match.

### My re-work of the setup-dipped check (broiler, typical case)
- **Sales.** The sale days 38.5 + 73k fall in months 2, 4, 7, 9, 11,
  14, 16 and 19, then 21, 23, 26 and so on.
- **Totals.** They match the table: 560 at 11 (first reach), 520 at 12,
  480 at 13, 640 at 14.
- **Back to stay from 14.** The average gain is about +43 a month, so
  each trough after month 14 is higher than the one before (600, 680,
  then higher).
- **The line.** The first-year figure is 520 less 550, below zero, and
  the case reached the setup cost at month 11. So the setup-dipped
  line is correct.
- **No layer case can fail this way.** The candidate says no layer or
  kienyeji case can reach the setup cost by month 11 and be below it at
  month 12. That holds under "The flock cycle". Month 12 is a laying
  month or a sale month in every layer and kienyeji case. The earliest
  restock chicks, bad case bought at 20 weeks and spent at 72 weeks
  with 14 days empty, arrive in month 13. One borderline case is a
  kienyeji flock bought ready to lay at about 22 weeks, whose new chicks
  could just fall in month 12. It is covered by the stated condition
  that the sale is larger than the chicks plus a part month of feed.

### Margins
At every month that decides a result, the totals sit at least 10
thousand from the setup cost, as stated:
- dip fixture: 86, 100, 43 and 107 at the good case's turning points;
  69 and 66 for the typical case; 58 and 72 for the bad case;
- ready-to-lay gap fixture: 21, 28 and 122 for the good case; 36 and 99
  for the typical case; 157 and 52 for the bad case;
- broiler check: exactly 10.

Nothing new touches privacy.

## Findings
None.

## Observations (not findings)
- **When bought birds start laying in the ready-to-lay fixture.** The
  bought flock lays from month 1 in every case ("birds bought; laying",
  a full laying month). The bad case's own first-egg age is 20 weeks
  (stated for new flocks), and the arrival age is 19 weeks.
  - **Why it matters.** If a build applied the bad case's 20-week first
    egg to the bought flock, about one week of month 1 would earn no
    eggs. That costs roughly 50 to 70 thousand. The bad case's margin
    at month 30 is only 52, so it would then never reach the setup
    cost, and the expected dip sentence would not appear.
  - **Why it is not a finding.** "The made-up tables at Gate 4 must
    give these monthly figures" already pins month 1. The cycle's own
    example (bought at 18 to 20 weeks, sold 52 to 62 weeks later) pairs
    arrival age with first-egg age, so the fixture is consistent with
    it.
  - **What Gate 4 should do.** State that a flock bought ready to lay
    lays from arrival. If the approved arrival age is below a case's
    first-egg age, settle the rule.
- **Two month conventions.** The restock month X is rounded down from
  elapsed months: chicks at 17.03 give "about month 17", while the
  event table puts them in month 18 (and 12.66 is month 13 against
  "about month 12"). This follows the stated rule ("warned no later
  than the earliest case"). Gate 4 and the translator should make sure
  "about month 17" reads as a deadline the farmer can meet.
- **Restock label past month 36.** In the ready-to-lay fixture's second
  restock, the bad case's new flock first lays at 34.3, but the good
  case's at 37.05. A to B spans good to bad, so whether that line takes
  the "includes months after the 3 years" label depends on which case
  decides. The expected result does not say. A related gap is in the
  dip fixture's second restock (month 34): the good case has no second
  restock within 36 months (sale at 37.1), so the A end must come from
  the good-case values for a restock it does not reach. Gate 4 should
  state both rules and pin them in the fixtures' expected lines.
- **Dip sentence when only the good case dips.** The dip fixture's line
  "Your setup money may come back around month 18 ..." does not say
  that month 18 is a good-case month. A farmer may read it as the
  typical case. The rule adds "In a bad case" only when the bad case
  alone dips. The wording should be put to komy with the translator.
  Something like "In a good case" or "at best" would be symmetric. The
  ready-to-lay form "In a bad case ... it is back to stay in about 23
  to 27 months" also needs care so that 23 to 27 is not read as the
  bad case's months.
- **Case-order failure path.** The proposal to show no payback line and
  treat the plan as a table error for komy is not reflected in BR-010,
  FR-002 or FR-005, which say the plan always says when the setup money
  comes back. It is also not in "Exceptions and manual fallbacks" or in
  a fixture. Gate 4 should add a fixture and say what the farmer sees
  in place of the line (for example FR-020's no-figure line).
- **The broiler check has only the typical case.** The broiler check's
  typical case dips, so a full plan built on it would also need the
  payback line's dip sentence. The check pins only the first-year line,
  which is all it is for. Gate 4 should not read it as a full fixture.
- **Earlier observations stand.** VER-028's deadline check needs its own
  timing and evidence owner. Reading (37) needs a minimum number of
  farmers and the language each read, fixed at Gate 4. The kienyeji
  5-month first egg departs from Q-151 for the good and typical cases
  (reading 50) and is put to komy. The 20-bird floor example, a
  ready-to-lay example and the weak spent-hen prices should be shown to
  komy.
- **This verdict approves nothing.** PASS means no finding blocks the
  human decision. komy decides on the exact hash, as product-owner and
  as risk-owner, with RISK-017 put to him on its own and the risks in
  "Approval preconditions" point 5 (RISK-016 included) needing his
  acceptance.

## Closure of earlier findings
> One row per finding from every earlier pass. Closure is exactly one of fixed,
> withdrawn, disputed (the note answers the author's reason) or accepted-risk
> (the note cites the RISK-NNN a human accepted with pex.sh risk accept).

| Finding | Pass | Closure | Note |
| --- | --- | --- | --- |
| F-001 | 001 | fixed | Not affected. |
| F-002 | 001 | fixed | Not affected. |
| F-003 | 001 | fixed | Not affected. |
| F-004 | 001 | fixed | Not affected. |
| F-005 | 001 | fixed | Not affected. |
| F-006 | 001 | fixed | Still fixed. The new "runs past the 3 years" restock label joins the Q-070 list. |
| F-007 | 001 | fixed | Not affected. |
| F-008 | 001 | fixed | Still fixed. MANIFEST.md records "no open question" for v022. |
| F-009 | 001 | fixed | Not affected. |
| F-010 | 001 | fixed | Not affected. |
| F-011 | 001 | fixed | Not affected. |
| F-012 | 001 | fixed | Not affected. |
| F-013 | 001 | fixed | Not affected. |
| F-014 | 001 | fixed | Not affected. |
| F-015 | 002 | fixed | Not affected. |
| F-016 | 002 | fixed | Not affected. |
| F-017 | 002 | fixed | Not affected. |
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
| F-032 | 007 | fixed | Not affected. |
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
| F-054 | 015 | fixed | Still fixed. FR-005 and VER-005 now name the same three two-ended exceptions as "How money ranges are built" (F-081). |
| F-055 | 015 | fixed | Not affected. |
| F-056 | 015 | fixed | Still fixed. The restated first-year and payback statements hold on all three rebuilt fixtures. |
| F-057 | 015 | fixed | Not affected. |
| F-058 | 015 | fixed | Not affected. |
| F-059 | 015 | fixed | Not affected. |
| F-060 | 015 | fixed | Not affected. |
| F-061 | 015 | fixed | Still fixed. The change table adds the tenth pass and says no RISK changes. |
| F-062 | 015 | fixed | Not affected. |
| F-063 | 015 | fixed | Not affected. |
| F-064 | 015 | fixed | Not affected. |
| F-065 | 015 | fixed | Not affected. |
| F-066 | 015 | fixed | Not affected. |
| F-067 | 016 | fixed | Still fixed. Payback months in every fixture are back-to-stay months. |
| F-068 | 016 | fixed | Not affected. |
| F-069 | 016 | fixed | Still fixed. Setup-not-yet-back, setup-dipped and setup-loss lines each fall on the right cases in the rebuilt fixtures. |
| F-070 | 016 | fixed | Not affected. |
| F-071 | 016 | fixed | Not affected. |
| F-072 | 016 | fixed | Not affected. |
| F-073 | 017 | fixed | Still fixed. The ready-to-lay gap fixture's bad case, which reaches and then falls below its setup cost, gets the setup-loss line and never the setup-not-yet-back line. |
| F-074 | 017 | fixed | Not affected. |
| F-075 | 017 | fixed | Not affected. |
| F-076 | 017 | fixed | Not affected. |
| F-077 | 018 | fixed | Not affected. |
| F-078 | 018 | fixed | Not affected. |
| F-079 | 019 | fixed | Still fixed. The requested fixtures now exist in a form that can arise (F-080). |
| F-080 | 020 | fixed | Both fixtures are rebuilt with stated made-up values and month-by-month tables. I re-worked every event month, part month and running total, and they follow "The flock cycle" and the back-to-stay rule. Dip fixture: good case first reaches 1,250 at month 18, is below at 22 to 24 and is back to stay from 25; typical 29, bad 32; line "about 25 to 32 months" with R = 18. Ready-to-lay gap fixture: good 23, typical 27; bad case first reaches 1,700 at month 30 (its second sale), is below at 36 in early lay; R = 30, "or not within 3 years in a bad case". The setup-dipped check is rebuilt as a broiler case that can arise. The months are carried into BR-010, FR-002, FR-005, NFR-006, VER-002, VER-005, VER-032, "Kinds of number" and reading (52). |
| F-081 | 020 | fixed | FR-005 statement and oracle and VER-005 name the payback line, the restock line and "about X more" as the two-ended exceptions, consistent with BR-010, VER-032 and "How money ranges are built". |
