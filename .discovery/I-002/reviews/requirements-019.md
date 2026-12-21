# Review - requirements pass 019

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: requirements
Pass: 019
Reviewer-role: independent-challenger
Fresh-context: yes
Candidate: baselines/requirements/v020
Candidate-hash: sha256:ecdf149e4eda1e3501c5d43cf0a9b3d5980fd0b8cee3e4900ef6d4fbf63d1c78
Inputs: .discovery/I-002/baselines/requirements/v020/. I read its MANIFEST.md. In 02-requirements.md I read lines 80 to 169 (the sixth to eighth pass notes and the change table), lines 420 to 742 ("The three cases", "How money ranges are built", "The first-year figure and when the setup money comes back", "The flock cycle" and the label rule), lines 960 to 1030 ("Kinds of number in a plan", "Where planner data may sit", "Approval preconditions" points 1 to 5), FR-002, FR-005, FR-020, NFR-006, VER-002 and VER-005 in full, the "Open questions" tables and PQ-161 (lines 2410 to 2444), and readings (39) to (49) in "Notes for the lead" (lines 2700 to 2801). I searched the file for "new flock", "late-payback" and "kienyeji fixture". I read the kienyeji lines of evidence/SRC-061.md by search. Other inputs: .discovery/_toolkit/roles/independent-challenger.md; the project CLAUDE.md; requirements-018.md in full. For F-001 to F-076 I relied on the closure table of pass 018 and rechecked only where v020 changed the text they concern. From .discovery/I-002/MANIFEST.md I read the Status and Latest-handoff lines, the Baselines row for requirements/v020, and the Questions rows Q-160 and Q-161. The dispatch gave no drafts or author reasoning beyond naming Q-160 and Q-161; I did not open drafts/ or any author working notes. I have no shell, so I did not recompute the aggregate hash. The hash above is the MANIFEST.md Baselines row for requirements/v020 and the dispatch's hash. The two match.
Verdict: CHANGES_REQUESTED
Residual-risks: none named here; "Approval preconditions" point 5 still lists the risks that need the risk-owner's acceptance, with RISK-017 put to komy on its own

## Summary
Both findings from pass 018 are fixed:
- **F-077:** "The flock cycle" now states what the money figures assume
  when a flock ends. It follows komy's answers faithfully:
  - Q-160: the spent hens are sold, that income counts, and a new flock
    is reared with about 5 months of no eggs, its costs counted.
  - Q-161: kienyeji borrow the layer cycle, marked low, with a plain
    line on the page. The old-hen price comes from PQ-161 option (a),
    which komy chose. Reading (48) says so openly.
  - The values sit in "Kinds of number in a plan" with their sources
    and confidence.
  - "Profit per month" is now defined as the average over one whole
    cycle, and its label says so.
  - A late-payback fixture and a kienyeji fixture are in VER-002,
    VER-005 and VER-032.
- **F-078:** the mix total's label names its start month. Each type's
  label names its own start. VER-005 checks this on the page, and
  NFR-006 has the bad text.

The review observations from pass 018 are taken up as readings (45) to
(47).

Nothing contradicts the recorded answers Q-160 and Q-161. I checked
whether choosing the earlier end of lay for the bad case could make it
other than the lowest case. With the tables' values (rearing costs a
bird well above a spent hen's price), a longer lay raises the cycle
average whenever the laying months are not a loss. When they are a
loss, the loss line shows anyway. So the "bad case is always the
lowest" claim behind the loss line still holds.

One new gap comes straight from the cycle (F-079, medium). Before Q-160,
once the birds produced, the running total of income less running costs
only went up. Under the flock cycle it falls during every rearing gap.
The payback rule still takes the first month the total reaches the setup
cost. The text still claims that the payback and the first-year figure
"never disagree", and that the setup-not-yet-back line "never says the
money comes back when the plan's own figures say it may not". Neither
claim is now guaranteed. Nothing on the page tells the farmer about the
money needed to restock, which the budget check leaves out under Q-143.

## Findings

### F-079 - medium - Under the flock cycle the running total falls during each rearing gap, so "the setup money comes back in N months" can be followed by months where it has not, including at month 36
- **Where:**
  - "The first-year figure and when the setup money comes back",
    "When the months start and what they count". This holds the payback
    rule ("the first month at whose end the income less running costs
    ... reaches the setup cost") and the claim "the two figures never
    disagree".
  - The same section's "Counted through the flock cycle".
  - "How money ranges are built" point 1. This holds the
    setup-not-yet-back line, "so it never says the money comes back when
    the plan's own figures say it may not".
  - The made-up example "about 15 to 20 months, or not within 3 years in
    a bad case", which is reused as an NFR-006 good text.
  - "The flock cycle" (Layers; the new flock always from day-old chicks).
  - Reading (42), which notes that the new flock's chicks and rearing
    are "not in the budget check ... in the first-year figure and
    payback only".
  - The affected requirements and checks: BR-010, FR-002 (c),
    FR-005 (c), FR-021 (each way's payback test), VER-002, VER-005 and
    VER-032.
- **Problem:**
  - **The rule assumed a total that only rises.** Before Q-160, monthly
    profit was steady and zero or more, so once the total reached the
    setup cost it stayed there. "The flock cycle" now puts a restock in
    every layer and kienyeji cycle. The hens are sold for about KES 380
    to 400 each (kienyeji 800 to 1,000). New chicks and feed to point of
    lay then cost about KES 850 to 900 a bird (SRC-063), over about 19 to
    22 weeks with no eggs. The running total therefore drops during each
    gap.
  - **Day-old flocks.** The candidate's own example has a good case that
    pays back at month 15. The first flock is spent at about month 17 to
    18.5. A case that first reaches the setup cost before or around then
    can fall below it again during the gap (about months 18 to 23) and
    only reach it again later. The page says "comes back in about 15
    months". At month 20 the farmer is behind again and must find money
    for a new flock.
  - **Flocks started as birds ready to lay.** By my arithmetic from "The
    flock cycle", the second flock's rearing gap falls at about months
    29 to 34 in the bad case and about months 32.5 to 37 in the good
    case. A case can first reach the setup cost at about month 31 or 32
    and be below it again at month 36. The plan would show a payback in
    months, and the setup-not-yet-back line beside that first-year case,
    while the plan's own month-36 figure says the setup money is not
    back. That is the F-073 problem again by another route.
  - **The "never disagree" claim.** A ready-to-lay flock can be spent
    and restocked inside the first 12 months. The text itself says
    "within the first 12 months" can happen. Then a case could reach the
    setup cost by month 11 and have a first-year figure below zero at
    month 12. The first-year line rule would then show "Below zero
    because your setup money has not yet come back in the first year"
    next to a payback line that says it came back in month 11. This is
    unlikely with real figures, but the candidate states the opposite as
    a rule, and made-up fixtures can reach it.
  - **What the farmer sees.** The budget check covers only costs until
    the first sales (Q-143). The layer label mentions "about 5 months
    rearing a new flock with no eggs". Nothing says that at about month
    17 to 18 the farmer needs money for new chicks and feed, roughly how
    much, or that the spent-hen sale covers only part of it. A farmer
    repaying a loan from the payback month is the RISK-016 and A-004
    case.
- **Why it matters:** These are business rules, not build details:
  - what "the setup money comes back" means when the total can fall
    back;
  - what is shown when it has come back and then gone again by month 36;
  - whether the farmer is told about the restocking money.

  A Gate 4 planner cannot pick among them without inventing one, and
  the choice decides which "You could lose money" lines a farmer sees.
  The fixtures cannot catch it either. The late-payback fixture tests a
  payback that falls after the first flock's sale, not one that falls
  before it and is then lost.
- **Requested change:**
  - State, as an analyst reading for komy or as a question to him, what
    the payback month is under the flock cycle:
    - the first month the running total reaches the setup cost, or the
      month from which it stays at or above the setup cost through month
      36;
    - what the payback line and the first-year line show for a case that
      reaches the setup cost and is below it again at month 36. The
      setup-not-yet-back line must not appear for such a case.
  - Correct or qualify the "never disagree" claim and the
    setup-not-yet-back guarantee to match the chosen rule.
  - Decide, as a reading or question for komy, whether the plan tells
    the farmer about the restocking money (about when, and roughly how
    much as cases from the tables, less the spent-hen sale). Note that
    the budget check does not cover it (Q-143).
  - Add fixtures to VER-002, VER-005 and VER-032:
    - a day-old layer case that reaches the setup cost before the first
      flock is spent and falls below it during the rearing gap;
    - a ready-to-lay case that reaches it in the low 30s and is in a
      rearing gap at month 36.

    State the expected payback line and first-year lines for each.

## Observations (not findings)
- **Kienyeji first egg.** The cycle borrows the layers' first egg at 18
  to 20 weeks, while "egg numbers, feed and prices stay their own".
  SRC-061 gives kienyeji maturity as 3 to 5 months ("4.5 months" in one
  record). The budget check ("until the first sales") and the label start
  month need one kienyeji time to first egg. Gate 4 should confirm that
  the borrowed value is the one both use, not a separate kienyeji table
  value.
- **"About 18 months" in Q-160.** The candidate reads the spent point as
  an age (72 to 80 weeks), so a flock bought ready to lay is sold about
  12 to 14 months after it arrives. That is the sound reading, but komy
  said "about 18 months". Show him a ready-to-lay example in the approval
  brief.
- **The kienyeji fixture is not in every oracle.** It is in VER-002,
  VER-005 and VER-032 but not in the list under "The rule is checkable"
  or in the FR-002, FR-005 and FR-020 oracles. FR-005's Source line also
  does not cite Q-160 or Q-161. This is traceability only; Gate 4 can
  align it.
- **Old-hen prices are weak.** The layer spent-hen price is a single
  2022 Kiambu figure marked "placeholder". The kienyeji old-hen price
  may have a lower bad-case end (Sh600, reading 48). Both feed every
  layer and kienyeji payback. The candidate says this plainly as a
  consequence to show komy. It stands as a risk for komy, not a defect.
- **Cleaning time for layer houses** is borrowed from broiler houses and
  marked low. This is acceptable as stated; the vet's check (LC-1)
  should cover it.
- **Earlier observations stand:** VER-028's check on the deadline needs
  its own timing and evidence owner; reading (37) needs a minimum number
  of farmers and the language each one read, fixed at Gate 4; the
  20-bird floor example should be shown to komy.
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
| F-006 | 001 | fixed | Still fixed. The stronger setup-loss line and the borrowed-from-layers line join the Q-070 list. |
| F-007 | 001 | fixed | Not affected. |
| F-008 | 001 | fixed | Still fixed. MANIFEST.md records Q-160 and Q-161 answered and "no open question" for v020. |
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
| F-054 | 015 | fixed | Still fixed. The bad case stays the lowest under the flock cycle (see Summary). F-079 concerns the payback rule, not the loss-line rule. |
| F-055 | 015 | fixed | Not affected. |
| F-056 | 015 | fixed | Still fixed as to what the first-year figure takes away. Its "never disagree" claim with the payback line is reopened under F-079. |
| F-057 | 015 | fixed | Still fixed. Borrowed kienyeji values are marked low whatever the layer value's confidence. |
| F-058 | 015 | fixed | Not affected. |
| F-059 | 015 | fixed | Not affected. |
| F-060 | 015 | fixed | Not affected. |
| F-061 | 015 | fixed | Still fixed. The change table adds the seventh and eighth passes; RISK-016 is listed as changed. |
| F-062 | 015 | fixed | Not affected. |
| F-063 | 015 | fixed | Not affected. |
| F-064 | 015 | fixed | Still fixed. FR-003 also refuses text that presents the hens as laying past the tables' laying period. |
| F-065 | 015 | fixed | Not affected. |
| F-066 | 015 | fixed | Not affected. |
| F-067 | 016 | fixed | Still fixed as to form and start; the meaning of the payback month under the cycle is F-079. |
| F-068 | 016 | fixed | Not affected. |
| F-069 | 016 | fixed | Still fixed as a rule. Its guarantee that the setup-not-yet-back line appears only for cases that pay back now depends on F-079. |
| F-070 | 016 | fixed | Not affected. |
| F-071 | 016 | fixed | Not affected. |
| F-072 | 016 | fixed | Not affected. |
| F-073 | 017 | fixed | Still fixed for cases that never reach the setup cost. F-079 covers cases that reach it and then fall back. |
| F-074 | 017 | fixed | Still fixed. The mix total is the sum of each type's cycle average. |
| F-075 | 017 | fixed | Not affected. |
| F-076 | 017 | fixed | Not affected. |
| F-077 | 018 | fixed | "The flock cycle" states the assumption from Q-160 and Q-161: layers spent at 72 to 80 weeks, spent-hen income counted, a new flock from day-old chicks with about 19 to 22 weeks of no eggs, its costs counted, repeating to month 36; broilers covered by batches a year; kienyeji borrow the layer cycle, marked low, with a plain line. The values and sources are in "Kinds of number"; which end each case uses is stated. "Profit per month" is the average over one whole cycle, and the label says so. The late-payback and kienyeji fixtures are in VER-002, VER-005 and VER-032. Reading (39) is reworded. A consequence of the cycle for the payback rule is new finding F-079. |
| F-078 | 018 | fixed | The mix total's label names the month from which every type sells, and each type's label names its own start, from the tables for the chosen flock start. VER-005 checks it on the page, NFR-006 has the bad text "From your first broiler sale ...", and reading (43) puts it to komy. |
