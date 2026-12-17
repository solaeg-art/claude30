# Review - requirements pass 018

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: requirements
Pass: 018
Reviewer-role: independent-challenger
Fresh-context: yes
Candidate: baselines/requirements/v019
Candidate-hash: sha256:283373c9b1c7198562aaa676262e4df3817988beb70fbe8922cd9e683a3704d3
Inputs: .discovery/I-002/baselines/requirements/v019/. I read its MANIFEST.md. In 02-requirements.md I read lines 60 to 99 (the sixth-pass note and the start of the change table), lines 240 to 579 ("How Q-140, Q-152 and Q-153 fit together" point 3, "How much fits", "How money ranges are built", "The first-year figure and when the setup money comes back"), BR-010 to BR-015, FR-001 to FR-005, FR-020, FR-021, NFR-006, VER-002 to VER-005, VER-032, VER-033, readings (B) and (35) to (41) in "Notes for the lead", and RISK-017 by search. I searched the file for the laying period, restocking and the flock cycle. I read 01-stakeholders.md lines 14 to 53. I read the SRC-061 lines on the layer laying period and cycles by search. Other inputs: .discovery/_toolkit/roles/independent-challenger.md; the project CLAUDE.md; requirements-017.md in full. For F-001 to F-072 I relied on the closure table of pass 017 and rechecked only where v019 changed the text they concern. From .discovery/I-002/MANIFEST.md I read the Status and Latest-handoff lines, the Baselines row for requirements/v019, and the Questions rows Q-143, Q-148 and Q-150. The dispatch summarised the analyst's choice for the mixed-plan monthly total and asked me to judge it. I used that only to find the place to check, and I judged the frozen text. I did not open drafts/ or any author working notes. I have no shell, so I did not recompute the aggregate hash. The hash above is the MANIFEST.md Baselines row for requirements/v019 and the dispatch's hash. The two match.
Verdict: CHANGES_REQUESTED
Residual-risks: none named here; "Approval preconditions" point 5 still lists the risks that need the risk-owner's acceptance, with RISK-017 put to komy on its own

## Summary
All four findings from pass 017 are fixed:
- **F-073:** a setup-loss line, beginning with komy's words "You could
  lose money", is now shown wherever a case's setup money does not come
  back within 36 months. The setup-not-yet-back line is kept only for
  cases that do pay back. A no-payback fixture and NFR-006 texts back
  this up.
- **F-074:** the mixed-plan line rule and the comparison's per-month
  profit are stated, with fixtures.
- **F-075:** only the lawyer's written check of the exception decides
  whether the stop lifts.
- **F-076:** the legal reviewer row now matches RISK-017.

Nothing contradicts the recorded answers Q-143, Q-148 and Q-150. The new
rules are put to komy as readings (38) to (41).

**The mixed-plan choice.** The analyst chose that, in a mix, the
whole-plan monthly total describes the months once every type produces.
I judge that sound:
- It is the only reading under which the total is the sum of figures the
  farmer can see per type.
- The earlier, uneven months are not hidden. The whole-plan first-year
  figure and the payback line count them month by month from the first
  birds.
- The line beside each whole-plan first-year case follows the whole-plan
  payback. So the setup-not-yet-back line still cannot appear for a plan
  that does not pay back.
- A type that loses money keeps its own loss line.
- The alternative, starting the total at the first type's first sales,
  would set one type's sales against another's rearing costs. It would
  look like a steady figure when it is not.

The choice is honest in substance but not yet in what the farmer reads,
and it rests on a steadiness that the evidence does not support past
about month 18:
- The total's label does not tell the farmer when the total starts
  (F-078, low).
- The candidate never says what happens when a layer flock stops laying
  inside the 36-month payback window (F-077, medium). That gap goes
  beyond mixes. The planner would have to invent a business rule that
  decides which loss lines appear.

## Findings

### F-077 - medium - The payback and the monthly profit assume birds keep producing, but layer flocks stop laying inside the 36-month window, and no rule says what happens then
- **Where:** "The first-year figure and when the setup money comes back"
  ("added up month by month from the arrival of the first birds";
  "within 36 months"); "How money ranges are built" point 1 (the
  setup-loss and setup-not-yet-back lines, the mixed-plan total "once
  every type in the plan produces", the comparison's per-way payback
  "worked out for this test only"); "Kinds of number in a plan" row
  "Performance ranges used for income (laying rate, deaths, weeks to
  market)"; BR-010; FR-002 (c); FR-005 (c); FR-021; reading (39) ("one
  steady monthly figure"); the made-up example "about 15 to 20 months, or
  not within 3 years in a bad case".
- **Problem:**
  - **The evidence.** SRC-061 says layers lay for about 12 to 13 months,
    to about 72 to 80 weeks, and one flock lasts about 17 to 18 months
    including rearing and cleaning. It also says "No Kenyan rule for when
    to sell hens was found". Improved kienyeji have similar limits.
  - **The window.** A day-old layer flock starts laying at about month 5
    and is spent at about month 17 to 19. The payback count runs to month
    36. So any payback after about month 18, including the made-up
    example's 20 months and every "not within 3 years" decision, depends
    on what the plan assumes after the first flock. There are three
    possibilities:
    - the hens keep laying at the same rate;
    - the spent hens are sold (which adds income) and a new flock is
      reared with no eggs for about 5 months;
    - the farm stops.
  - **The gap.** The candidate states none of these. No table row holds
    the laying period, the gap before the next flock or the price of a
    spent hen. "Profit per month once the birds produce" is not said to be
    the profit during lay or an average over the whole flock cycle.
    Broilers are covered, because "batches a year" includes the time the
    house stands empty.
  - **The safety effect.** If the builder takes the simplest reading
    (hens lay at the same rate forever), the payback comes too early, and
    some bad cases that really do not pay back within 36 months would be
    shown as paying back. Those cases would get the setup-not-yet-back
    line ("See when it comes back below") instead of the setup-loss line.
    That brings back the F-073 problem by another route.
  - **The mix.** The same gap weakens reading (39)'s "steady monthly
    figure". From about month 18 a layer-and-broiler mix is again in a
    period where only some types produce.
- **Why it matters:** This is a business assumption, so the Gate 4
  planner cannot settle it without inventing one. It decides which
  "You could lose money" lines a farmer sees on the money he may borrow
  (RISK-016, A-004).
- **Requested change:**
  - State the flock-cycle assumption used by the payback count, the
    monthly profit and the comparison's per-way payback test, as an
    analyst reading for komy to confirm or as a question to him. It
    should say:
    - how long layers and kienyeji are kept;
    - whether a new flock is reared, and how its rearing gap counts;
    - whether spent-hen sales count as income;
    - whether "profit per month once the birds produce" is the profit
      during lay or an average over the cycle, and how the label says so.
  - Add the needed values to "Kinds of number in a plan", with their
    sources and the vet or livestock officer later check (LC-1).
  - Add a layer fixture whose payback, in some case, falls after the end
    of the first flock's laying period (VER-002, VER-005, VER-032).
  - Bring reading (39)'s wording into line with the assumption.

### F-078 - low - In a mix the farmer is not told from when the total monthly profit applies
- **Where:** "How money ranges are built" point 1, "A mixed plan" (the
  total "describes the months once every type in the plan produces");
  the label rule ("per month once the birds produce: income less running
  costs; the setup cost is not taken away"); BR-010 ("once every type
  produces"); BR-014; FR-002 (c); FR-005 (c); VER-005 ("the total monthly
  profit describes the months once both types produce"); NFR-006.
- **Problem:**
  - The candidate defines the mix total as the months once every type
    produces, but the only label it requires is the general "per month
    once the birds produce". A farmer with broilers and layers will read
    "once the birds produce" as starting from the broilers' first sale at
    about 6 weeks. The total in fact starts at the layers' first eggs at
    about 5 months.
  - For the 4 months between, the page shows a monthly figure that does
    not describe those months.
  - The budget check does cover each type's running costs until its own
    first sales (reading (B)), so this does not leave the farmer short of
    cash. It is still a figure that reads as true for months it does not
    cover.
  - VER-005's "describes the months once both types produce" can only be
    checked as arithmetic. Nothing on the page shows it.
- **Why it matters:** The analyst's choice is honest only if the farmer
  can see what the total covers. The candidate's own label rule, "every
  profit label says plainly what is and is not taken away", aims at the
  same kind of plainness.
- **Requested change:**
  - Require the mix total's label to say that it applies once every type
    produces, from about when according to the tables (for example "from
    about month 5, when the layers start laying"). Say whether each
    type's own monthly label names its start too.
  - Add this to the VER-005 mixed-fixture oracle as something visible on
    the page.
  - Add an NFR-006 bad text that presents the mix total as earned from
    the first broiler sale.
  - Put the label to komy with reading (39).

## Observations (not findings)
- **Shared running costs in a mix.** Per-type monthly profit, and so the
  per-type loss line, needs every running cost to belong to one type. The
  candidate refuses to split shared setup places for lack of a rule from
  the sources. If the tables hold any shared running cost (for example
  one worker's labour or the power for a shared water point), Gate 3 or
  Gate 4 needs a stated split or a statement that none exists, not an
  invented one.
- **"May not come back" when even the good case does not.** When the
  payback line says "not within 3 years" in every case, the setup-loss
  line's "may not" is milder than the plan's own figures. Given that
  every figure is an estimate, I accept "may". komy should see this case
  in the approval brief.
- **The mixed fixture is in VER-005 only.** Step 1 also shows a
  whole-plan first-year figure for a mix (FR-002 (c)), but VER-002 has no
  mixed line-rule case. This follows F-074 as requested. Gate 4 may want
  the same fixture in VER-002.
- **Reading (39) quotes the lead's dispatch** as the source of the
  alternative start. That is a record of the reasoning, not a recorded
  answer. The choice still rests on komy confirming it.
- **Earlier observations stand:** VER-028's check on the deadline needs
  its own timing and evidence owner; reading (37) needs a minimum number
  of farmers and the language each one read, fixed at Gate 4; the 20-bird
  floor example should be shown to komy.
- **This verdict approves nothing.** komy decides on the exact hash, as
  product-owner and as risk-owner, with RISK-017 put to him on its own.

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
| F-006 | 001 | fixed | Still fixed. The setup-loss line joins the Q-070 list, with the translator and the lawyer. |
| F-007 | 001 | fixed | Not affected. |
| F-008 | 001 | fixed | Still fixed. MANIFEST.md records "no open question" for v019, and the candidate proposes none. |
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
| F-032 | 007 | fixed | Still fixed. The stakeholder map still says RISK-017 governs. |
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
| F-054 | 015 | fixed | Still fixed. F-077 concerns the flock-cycle assumption behind the payback, not the loss-line rule. |
| F-055 | 015 | fixed | Not affected. |
| F-056 | 015 | fixed | Still fixed. |
| F-057 | 015 | fixed | Not affected. |
| F-058 | 015 | fixed | Not affected. |
| F-059 | 015 | fixed | Not affected. |
| F-060 | 015 | fixed | Not affected. |
| F-061 | 015 | fixed | Still fixed. The change table adds the sixth pass. RISK-017's wording correction (F-075) is noted for acceptance against the frozen text. |
| F-062 | 015 | fixed | Not affected. |
| F-063 | 015 | fixed | Not affected. |
| F-064 | 015 | fixed | Still fixed. FR-003 also refuses text saying the setup money will come back for a "not within 3 years" case. |
| F-065 | 015 | fixed | Not affected. |
| F-066 | 015 | fixed | Not affected. |
| F-067 | 016 | fixed | Still fixed. |
| F-068 | 016 | fixed | Still fixed. |
| F-069 | 016 | fixed | Still fixed. |
| F-070 | 016 | fixed | Not affected. |
| F-071 | 016 | fixed | Not affected. |
| F-072 | 016 | fixed | Still fixed. |
| F-073 | 017 | fixed | The setup-loss line ("You could lose money: your setup money may not come back within 3 years.") sits beside a payback line saying "not within 3 years" and beside each first-year case that is not a running loss but does not pay back within 36 months (a monthly profit of exactly zero included). The setup-not-yet-back line is shown only for cases that pay back. BR-010, FR-002, FR-003, FR-005, FR-020, NFR-006, VER-002, VER-005 and VER-032 carry the no-payback fixture, with good and bad texts. This is reading (38). F-077 is a separate gap in the inputs that decide whether a case pays back. |
| F-074 | 017 | fixed | In a mix, the whole plan's total monthly profit (once every type produces) and the whole-plan payback decide the first-year line. Each type keeps its own loss line. Each way's comparison profit is per month with setup not taken away, labelled so, with its own setup-loss test. There are mixed and comparison fixtures in VER-005 and VER-033. These are readings (39) and (40). The farmer-facing label of the mix total is new finding F-078. |
| F-075 | 017 | fixed | Point 3 of "How Q-140, Q-152 and Q-153 fit together", RISK-017's treatment and reading (41) now say that only the written check of the exception decides step (iii) and the stop, and that an earlier adverse view does not by itself keep the stop in place. |
| F-076 | 017 | fixed | The legal reviewer row now describes the exposure from the first real sending, possibly before launch, for at most 3 months from launch or that sending, whichever comes first, with RISK-017 governing and Q-159 noted. |
