# Review - requirements pass 026

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: requirements
Pass: 026
Reviewer-role: independent-challenger
Fresh-context: yes
Candidate: baselines/requirements/v027
Candidate-hash: sha256:40df3ef8bb84a57abf4eb68e1fcb988438b6b7d524345502486cabef6cdb58b4
Inputs: .discovery/I-002/baselines/requirements/v027/ compared against v026, which pass 025 reviewed and komy approved.

How I found what changed:
- I compared the per-file SHA-256 tables of the v027 and v026 MANIFEST.md files. The brief, the stakeholder map, the 5 decisions DEC-001 to DEC-016 and all evidence files are byte for byte as in v026. artifacts/02-requirements.md changed. Two decisions are new to the bundle: DEC-028 (superseded) and DEC-033 (decided by komy as architect, Option A). I read both in full.
- I have no shell to diff, so I matched every `## ` heading of both 02-requirements.md files by line number.
  - The preamble grows by 50 lines (the fifteenth-pass note) and the change table by 1 row.
  - "Stated once" grows by 5 lines ("A mixed plan" and "The flock cycle").
  - "Approval preconditions" grows by 3 lines (point 4).
  - "Open questions" grows by 28 lines, and "Notes for the lead" by reading (65).
  - Every node from BR-001 to VER-038 keeps its v026 line count, at offsets +56 and then +59.
- Node statements are single long lines, so a line count cannot show edits inside them. For the ids the fifteenth-pass note says did not change (BR-002, BR-010, VER-023, RISK-003 and RISK-012), I read the v027 text. I rely on the change table for the rest.

What I read:
- In v027 and v026 side by side: FR-003, FR-020 and VER-032. In v027 FR-019 is unchanged, so I read it in v026.
- In v027 only:
  - the fifteenth-pass note and change-table row;
  - FR-002, FR-005, NFR-002, NFR-006, VER-003, VER-023, BR-002, RISK-003;
  - "A mixed plan" (lines 715 to 744) and "The flock cycle" for kienyeji and the labels (lines 1240 to 1301);
  - "Kinds of number in a plan", "Approval preconditions" points 4 and 5, the fifteenth-pass "Open questions" tables and PQ-181/PQ-182, and reading (65).
- Searches in v027: "rounded", "first sales fall", "month 6", "budget check", "ordinal", "kwanza", "mara moja".

Other inputs:
- .discovery/_toolkit/roles/independent-challenger.md and the project CLAUDE.md.
- requirements-025.md in full.
- From .discovery/I-002/MANIFEST.md:
  - the Latest-handoff line;
  - the Baselines rows for requirements v026 and v027;
  - the Approvals rows up to handoff/v037;
  - the Questions rows Q-106 and Q-178 to Q-182;
  - the Invalidations row and handoff rows of 2026-12-12T18:14:32Z and 18:27:42Z.
- A search of the earlier review files for "ordinal", which found readiness-009 on Q-106.

The dispatch gave no drafts and no author reasoning. I did not open drafts/, design files or task files. I have no shell, so I did not recompute the aggregate hash. The hash above matches the dispatch, the MANIFEST.md Baselines row for requirements/v027 and the Latest-handoff line.
Verdict: CHANGES_REQUESTED
Residual-risks: none

## Summary
Q-180 is written in faithfully. FR-003 now says Claude writes words only, with named slots from the plan's slot list. The check refuses any number written outside a slot, even when it is correct, and any slot not on the list. The money and range rules now apply to the values the planner puts into the slots. NFR-006 and VER-003 follow. Q-181 is written into "A mixed plan" and "The flock cycle" consistently: layers month 5, kienyeji month 6 (22 weeks falls in month 6) and broilers week 6. No rounding rule is left for labels. Q-182's NFR-002 change is clean.

Two medium findings block a PASS:
- FR-020's new top-line exception depends on a budget check that exists only in step 1 (F-085).
- Under "no number outside a slot", the requirements do not say whether ordinals and number idioms count as numbers. That decides both what can wrongly reach farmers and how many good texts are refused (F-086).

## Findings

### F-085 - [medium] The "not enough" top line's month is said to show "in the budget check", but step 2 and printed plans have no budget check
- Where: artifacts/02-requirements.md FR-020 (Statement and Acceptance-oracle), VER-032 (Method); read with FR-019 and FR-005.
- Problem:
  - FR-019 puts the top line "Your land or money is not enough; you would need about X more" first on every step 1 and step 2 page, on screen and printed. For money, X is a range in KES.
  - FR-020 now exempts that range from carrying its month, "the month of that same range showing with it in the budget check" (Q-182). VER-032 says the same.
  - Only step 1 has a budget check (FR-002 (b)). FR-005's step 2 contents have none. FR-005 shows "about X more" only "where it appears", and FR-019's step 2 money line, "These costs are for the birds you asked for. Your money does not cover them.", has no range.
  - So on every step 2 page and printed step 2 plan, the top-line money range carries no month, and no paired range with a month sits on that page.
  - It is also not said whether the 6-month old-figure flag applies to the top-line range. FR-020 flags "a range whose month last checked is more than 6 whole months" old, and VER-032 expects "exactly" those ranges flagged.
  - PQ-182 put the reading to komy as observed "while step 1 was built". The written rule is wider than what was asked.
- Why it matters:
  - A money figure would reach the farmer on the step 2 plan, the one he builds and borrows from, with no date. That goes against FR-020's own rationale ("A money figure is only as good as its date and source") and RISK-016.
  - A tester cannot decide VER-032 for a step 2 fixture.
  - The building team would have to guess, for step 2 and for printing, where the month and the flag go.
- Requested change:
  - Say where the top-line range's month, and its old-figure flag if any, shows on step 2 pages and printed forms. Alternatively, limit the exception to step 1 results.
  - Or, if komy wants no month on the step 2 top line either, record that as his answer rather than as a reading of Q-182.
  - Update FR-020's oracle and VER-032 to match, including a step 2 "not enough" fixture.

### F-086 - [medium] Under "no number outside a slot", whether ordinals and number idioms count as numbers is not settled
- Where: artifacts/02-requirements.md FR-003 (Statement: "A number is a number for this check however it is written ..."; Acceptance-oracle), NFR-006 (Scenario and Measure: "words that look like number words but state no amount"), reading (65) (b); MANIFEST.md Q-106.
- Problem:
  - FR-003 now refuses any number outside a slot. It defines a number by examples: figures, words, mixed forms, and amount words such as "half", "double", "nusu" and "mara mbili".
  - It does not say whether ordinals ("first", "fifth week", "kwanza", "mwezi wa tano") or number idioms ("mara moja", meaning "at once", and "no one") are numbers.
  - NFR-006's new good texts cover only "no one" and "every one of the feeders", as an analyst reading.
  - Q-106 (komy, Gate 6) ruled that "eleventh-hour" is an idiom, not a number. readiness-009 records that the built reader reads ordinals as numbers. Neither ruling is in the requirements.
  - Under v026 an ordinal had to equal the tables, so a wrong one was caught. Under v027 an ordinal is either refused everywhere or allowed with no check, and the requirements do not say which.
- Why it matters:
  - If ordinals are not numbers, a wrong timing such as "sell your broilers in the fourth week" (tables: about week 6) passes the check and reaches the farmer (RISK-003).
  - If they are, every Claude sentence with "first" or "kwanza", which is very common in Swahili, is refused and the farmer sees "busy" (RISK-012).
  - NFR-006 measures neither case, so the 100 percent and 10 percent targets can be met while either failure happens.
  - A person checking FR-003's oracle against such a text cannot tell which way it should go.
- Requested change:
  - State in FR-003 whether ordinals count as numbers, and how idioms are treated, citing Q-106. Ask komy if this is not already decided.
  - Add bad texts (a wrong or correct ordinal timing outside a slot) and good texts (idiomatic "first", "kwanza", "mara moja") to NFR-006's set and Measure in both languages, and add them to VER-003.

## Observations (not findings)
- **Two ways of naming a month in one plan.**
  - Reading (65) (d) counts label months by the month the event falls in, with month 1 starting at arrival. So 22 weeks is month 6.
  - The restock month X is elapsed months rounded down ("about month 17 (17.0, rounded down)", "about month 12 (12.7, rounded down)").
  - Both lean to the safe side: no profit is shown before the first sales, and the restock warning comes early. But reading (65) (d) says its counting is "as in 'The first-year figure and when the setup money comes back'", which is where the rounding-down rule sits.
  - Gate 4 should keep the two rules apart on purpose. komy may want the approval brief to say so.
- **Point 5 still asks again for RISK-006 and RISK-020.** MANIFEST.md records komy's acceptance of both for the v025 wording, and v027 does not change them. Same as pass 025's second observation.
- **"Kinds of number in a plan" still says these kinds may appear "in figures, in words ... or mixed", and BR-002 says numbers "in figures or in words" come from the tables, while the table lists answers from the form.** Reading (65) (c) explains that these now govern the planner's own layout and slot values. That holds, but a reader could take them to allow Claude's words. A pointer to FR-003 would remove the doubt. This is not a contradiction of the rule.
- **FR-003 says every slot value "equals the value the fixed tables give", but the oracle fills slots with the farmer's own answers.** v026 had the same wording, and the "Kinds" table settles it. It is not new.
- **Earlier observations still stand:**
  - the stale 01-stakeholders.md glossary;
  - the pause message's fit for a harm pause;
  - readings (56) (h) and (59) (b) not marked as replaced;
  - VER-008's "(Q-173)" citation;
  - no typical-only dip fixture;
  - the withdrawn-press picture case and its fixed line (pass 025).
- **This verdict approves nothing.** komy decides on the exact hash. Reading (65) needs his confirmation.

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
| F-006 | 001 | fixed | Still fixed. Fixed messages stay on the Q-070 list. |
| F-007 | 001 | fixed | Not affected. |
| F-008 | 001 | fixed | Still fixed. Q-180 to Q-182 are answered in MANIFEST.md and written in, and no analyst question is open. |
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
| F-054 | 015 | fixed | Not affected. |
| F-055 | 015 | fixed | Not affected. |
| F-056 | 015 | fixed | Not affected. |
| F-057 | 015 | fixed | Not affected. |
| F-058 | 015 | fixed | Not affected. |
| F-059 | 015 | fixed | Not affected. |
| F-060 | 015 | fixed | Not affected. |
| F-061 | 015 | fixed | Still fixed. The fifteenth-pass row says "No RISK changes"; RISK-003 and RISK-012, the risks this rule touches, keep their wording (reading 65 (c)). Point 5's state is out of date (observation). |
| F-062 | 015 | fixed | Not affected. |
| F-063 | 015 | fixed | Not affected. |
| F-064 | 015 | fixed | Still fixed. FR-003 keeps the two single money figures, now as slot values. |
| F-065 | 015 | fixed | Not affected. |
| F-066 | 015 | fixed | Not affected. |
| F-067 | 016 | fixed | Not affected. |
| F-068 | 016 | fixed | Not affected. |
| F-069 | 016 | fixed | Not affected. |
| F-070 | 016 | fixed | Not affected. |
| F-071 | 016 | fixed | Not affected. |
| F-072 | 016 | fixed | Not affected. |
| F-073 | 017 | fixed | Not affected; the setup-loss texts remain in NFR-006. |
| F-074 | 017 | fixed | Not affected. |
| F-075 | 017 | fixed | Not affected. |
| F-076 | 017 | fixed | Not affected. |
| F-077 | 018 | fixed | Still fixed. The flock-cycle labels keep their start and average wording, with the Q-181 month. |
| F-078 | 018 | fixed | Still fixed. The mix total's label names the month every type sells, now by the Q-181 rule. |
| F-079 | 019 | fixed | Not affected. |
| F-080 | 020 | fixed | Not affected. |
| F-081 | 020 | fixed | Not affected. |
| F-082 | 022 | fixed | Not affected. |
| F-083 | 023 | fixed | Not affected. |
| F-084 | 023 | fixed | Not affected. |
