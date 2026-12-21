# Review - requirements pass 014

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: requirements
Pass: 014
Reviewer-role: independent-challenger
Fresh-context: yes
Candidate: baselines/requirements/v014
Candidate-hash: sha256:0560ac34ce213424c23301fe14e88e0fa2f816980c39e395aa4d886d71038cc2
Inputs: .discovery/I-002/baselines/requirements/v014/. I compared the per-file hashes in its MANIFEST.md with v013's. 00-brief.md, the five DEC files and SRC-051 are byte-identical. 01-stakeholders.md and 02-requirements.md changed. In 02-requirements.md I read: the status note's "Third Gate 2 reopen" and "Rework after review pass 013" paragraphs, "Target process" step 3, the exception "Inputs too small or out of range", the "Kinds of number in a plan" table, FR-001, FR-009, VER-001, VER-009, "Open questions" (PQ-111 to PQ-115) and "Notes for the lead". I searched all v014 artifacts for "200,000", "F-045" to "F-050", "PQ-115", "Q-111" to "Q-114", "token" and "not on the list". In 01-stakeholders.md I read the glossary row "Budget band" and the register rows SRC-021 and SRC-022. Other inputs: .discovery/_toolkit/roles/independent-challenger.md; the project CLAUDE.md; requirements-013.md in full. For F-001 to F-044 I relied on the closure tables of passes 012 and 013 and rechecked only where v014 changed text. From .discovery/I-002/MANIFEST.md I read the Status section, the Baselines rows for requirements v013 and v014, the Questions rows Q-111 to Q-114, the Risks acceptance rows and the Invalidations rows from 2026-12-10. As the dispatch directed, I read `evidence/I001-TASK-014/sitting.md` (lines 25 to 28 hold komy's 2026-12-10 decisions). I also read, read-only, the code at 8c5f960 in /home/user/nakuru-poultry-platform: apps/planner/engine.py, tables.py, validate.py, fields.py, views.py (the submit path), the length and width labels in wording.json, and the made-up tables ranges/houses.csv, rules/house.csv, rules/density.csv, rules/sketch_sizes.csv, rules/placement.csv and rules/budget_birds.csv. I used them to test the land-size numbers and the promise that a value at each shown limit passes. The dispatch's summary of what changed is the lead's. I did not rely on it, and checked each point against the candidate. I did not open drafts/. I have no shell, so I did not recompute the aggregate hash or diff whole files. The hash above is the MANIFEST.md Baselines row for requirements/v014.
Verdict: PASS
Residual-risks: none

## Summary
The rework closes all six findings from pass 013.

FR-009 now has a land-size clause (d). It refuses land whose length and
width each fit, but which cannot hold the smallest house plus the four
places. The promise is narrowed: a value at each shown limit "passes
that line's check, provided the other answers fit". I checked the
clause numbers against `engine.rule_plan` at 8c5f960 and the made-up
tables:

- **Flat, dry or "not sure" ground.** The places beside the house are
  feed store 3 m and water point 2 m. So the longer side needs 3 + 5 =
  8 m. The far row is 2 m deep, so the shorter side needs 2 + 2 = 4 m.
  The far row's length (5 m) also fits within 8 m. The smallest land is
  8 by 4 m.
- **Sloping or wet ground.** Beside the house are the feed store 3 m and
  the manure shed 3 m, so the longer side needs 9 m. The shorter side
  still needs 4 m. The smallest land is 9 by 4 m.

Each smallest land makes a plan with room for 40 birds. In feet it
shows as 26.3 by 13.2 and 29.6 by 13.2. These convert back to at least
8, 9 and 4 m, so the rounding up holds.

Each length, width and layers limit shown also passes its own line:
3 and 30 m, 2 and 12 m, 9.9 and 98.4 ft, 6.6 and 39.3 ft, 20 and 5000
layers. FR-009's example (3 m by 6 m on flat ground gives one land-size
line, "about 8 by 4") matches the engine. Fixtures (14) to (16) test it.
komy answered PQ-115 with this wording ("Yes, like that (Recommended)",
sitting.md line 28; MANIFEST.md Q-114).

Three low findings remain. None blocks the decision:

- The shown lower limits for length and width can never give a plan on
  their own (F-051).
- Clause (a) judges the length and width by their labels, while (d)
  judges the longer and shorter sides (F-052).
- The candidate still calls PQ-115 open and does not cite the Q ids
  that are now recorded (F-053).

## Findings

### F-051 - low - The lower limits on the length and width lines can never give a plan by themselves
- **Where:** `02-requirements.md` FR-009 clause (a) and the promise
  sentence; "Notes for the lead", approval-brief point (2).
- **Problem:** On the made-up tables, every land with a side under 4 m
  fails (d) on every ground answer. The shorter side needs 4 m. Yet the
  lines say "Length: must be from 3 to 30 metres." and "Width: must be
  from 2 to 12 metres." A farmer who does exactly what the line says
  (enters 3, or 2) is always refused again, now with the land-size line.
  The narrowed promise is true as worded, because the value passes "that
  line's" check. But the shown lower limit is a number that never leads
  to a plan. The approval brief says only that a farmer who corrects a
  side "may then see" the land-size line. It does not say this happens
  every time someone follows a lower limit.
- **Why it matters:** komy asked for the message because his own submit
  was refused without saying why. On the test copy, following a
  length or width line to its lower limit will repeat that experience.
  He should decide this knowing it is certain, not just possible.
- **Requested change:** In the approval brief, state plainly that, on
  the current made-up tables, every value from the shown lower limit up
  to 4 m is always refused by the land-size line. Offer the
  alternatives for komy to choose from, for example:
  - show the land-size line together with a side line when that side is
    also below the smallest land's shorter side; or
  - keep it as is.

  Do not settle it as an analyst reading.

### F-052 - low - Clause (a) judges length and width by their labels while (d) judges longer and shorter sides
- **Where:** FR-009 clause (a) ("the house's length for the length, its
  width for the width") and clause (d); FR-001 (length and width ranges
  for each field).
- **Problem:** The engine's first check (`inputs_out_of_range`) compares
  the length with the smallest house's length and the width with its
  width. It also checks each against its own range (width at most 12 m
  on the made-up tables). The land check that (d) describes puts the
  house along the longer side, whichever label that side has. The form
  labels are "Length of the space" and "Width of the space" and do not
  say which is the longer side. Two results follow:
  - **Today.** A 20 m by 4 m plot entered as length 4, width 20 is
    refused with the width line. Entered as length 20, width 4, it
    plans.
  - **With checked tables.** If the smallest house's length is more
    than its width plus the far-row depth, (a) can refuse land that (d)
    would plan. The farmer is then given a length limit that is not
    real.

  Pass 013 (F-045) pointed to this difference. v014 narrowed the promise
  but left (a) tied to the labels.
- **Why it matters:** The line's number can depend on which side the
  farmer called "length", not on his land. Nothing in the checkers'
  sign-off makes sure (a) never refuses land that (d) would accept.
- **Requested change:** Choose one, and say which. (1) Judge (a)'s
  smallest-house test on the longer and shorter sides, as (d) does. (2)
  State as a condition the checkers confirm that (a) never refuses land
  that (d) accepts, and tell the farmer on the form which side is the
  length. Either way, record the 20 by 4 entered as 4 by 20 case for
  Gate 4 or as a fixture.

### F-053 - low - The candidate still calls PQ-115 open and does not cite the recorded Q ids
- **Where:** FR-009 statement ("proposed wording ..., PQ-115") and
  Open-questions; the status note ("wording proposed as PQ-115");
  "Open questions" and PQ-115 (no Answer line); "Notes for the lead"
  ("PQ-115 ... is open"; "Please record PQ-111 to PQ-115").
- **Problem:** MANIFEST.md now records Q-114 (PQ-115) as answered,
  "Yes, like that (Recommended)", receipt
  user-turn:2026-12-10-pq115-land-line. sitting.md line 28 holds the
  same answer. The candidate presents PQ-115 as an open proposal. The
  recorded ids do not map one-to-one to the PQ ids:
  - Q-111 is PQ-111 and PQ-112 together;
  - Q-112 is PQ-113;
  - Q-113 is PQ-114 (receipt user-turn:2026-12-10-pq114-old-budget);
  - Q-114 is PQ-115.

  The candidate cites none of these ids or receipts. PQ-114's answer is
  cited only to line 27 of a file outside the bundle.
- **Why it matters:** komy approves this exact hash. The text he approves
  should not ask him a question he has already answered. Gate 6 also
  needs the PQ-to-Q mapping to confirm that no question is left open.
- **Requested change:** The approval brief must state that PQ-111 to
  PQ-115 are answered under Q-111 to Q-114, with that mapping and those
  receipts. If the candidate is reworked for any other reason, add the
  answer and the Q ids to PQ-111 to PQ-115 and to FR-009's
  Open-questions, and drop "proposed" from the land-size wording.

## Observations (not findings)
- **"About" in the land-size line.** In metres the smallest land is not
  rounded, so "about 8 by 4" is exact. A farmer with 7.9 by 4 m on flat
  ground is refused. komy approved this wording. The Swahili text on the
  Q-070 list should not soften it further.
- **FR-009's example leaves out the place sizes.** The example's Given
  names the ranges and the smallest house. It does not name the place
  sizes and placement that produce "about 8 by 4". Oracle (14) relies on
  "the test copy's made-up rules", which is enough to test. A reader of
  the example alone cannot work out the 8 by 4.
- **The smallest land in general.** On the made-up tables the smallest
  land is clear: the longer side is at least the house length plus the
  places beside it, and at least the far row's length; the shorter side
  is at least the house width plus the far-row depth. If checked tables
  ever need a shorter side larger than that longer side, a literal
  "longer side by shorter side" could show a pair that does not exist.
  Gate 4 should define it as max(longer, shorter) by shorter.
- **Refusals outside FR-009's lines.** A submit with no form token, or
  an unlisted value for a choice other than the budget, gets the general
  message at 8c5f960. "Notes for the lead" hands these to Gate 4. FR-009
  says "the heading line never appears alone" and PQ-114 says the general
  wording is "no longer used for the farmer's answers". Gate 4 should
  give these cases a separate message, not the heading line alone.
- **Budget-band index after the removal.** The engine compares the
  band's position in a three-band list with `lowest_budget_band`.
  Removing "under KES 200,000" from the form needs Gate 4 to keep that
  comparison right ("Notes for the lead" already calls it a design
  matter).
- **This verdict approves nothing.** komy, as product-owner, decides on
  the exact hash. The approval brief should carry F-051 and F-053, the
  narrowed promise, and the budget line (e) kept for a raised band.

## Closure of earlier findings
> One row per finding from every earlier pass. Closure is exactly one of fixed,
> withdrawn, disputed (the note answers the author's reason) or accepted-risk
> (the note cites the RISK-NNN a human accepted with pex.sh risk accept).

| Finding | Pass | Closure | Note |
| --- | --- | --- | --- |
| F-001 | 001 | fixed | Not affected. FR-011 is unchanged. |
| F-002 | 001 | fixed | Not affected. An FR-009 refusal stores no answers. |
| F-003 | 001 | fixed | Not affected. |
| F-004 | 001 | fixed | Not affected. The FR-009 message is not plan or AI text. |
| F-005 | 001 | fixed | Not affected. |
| F-006 | 001 | fixed | Still fixed. The land-size and budget lines are in English and Swahili and join the Q-070 list. |
| F-007 | 001 | fixed | Not affected. |
| F-008 | 001 | fixed | Still fixed. No blocking question is open. PQ-115 is answered in MANIFEST.md (Q-114). See F-053. |
| F-009 | 001 | fixed | Still fixed. FR-009 keeps "Birds other than layers cannot be asked for". |
| F-010 | 001 | fixed | Not affected. |
| F-011 | 001 | fixed | Not affected. |
| F-012 | 001 | fixed | Not affected. FR-009 refusals make no AI request. |
| F-013 | 001 | fixed | Not affected. |
| F-014 | 001 | fixed | Not affected. |
| F-015 | 002 | fixed | Not affected. |
| F-016 | 002 | fixed | Not affected. |
| F-017 | 002 | fixed | Not affected. FR-009's numbers, including the smallest land, are read from the checked rules and follow FR-017. |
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
| F-032 | 007 | fixed | Still fixed within the candidate: the status note, FR-009 and "Open questions" agree with each other. Their disagreement with MANIFEST.md on PQ-115 is F-053. |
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
| F-045 | 013 | fixed | Clause (d) gives the land-fit refusal its own "Land size" line, judged on the longer and shorter sides and the ground answer, with the smallest land in the farmer's unit. The promise is narrowed to "passes that line's check, provided the other answers fit" (one of the two changes pass 013 offered). "Every refusal names at least one answer" is added. Fixtures (14) to (16) and VER-009 cover it, with "the smallest land shown ... makes a plan". Against the engine at 8c5f960 and the made-up tables: 8 by 4 m on flat or "not sure" ground, 9 by 4 m on sloping or wet ground, both plan (40 birds). The feet values round up safely. Every shown length, width and layers limit passes its own line. The change in what komy was told went to him as PQ-115, answered "Yes, like that (Recommended)" (MANIFEST.md Q-114; sitting.md line 28). What remains is raised as F-051 (shown lower limits never plan) and F-052 (labels against longer and shorter sides). |
| F-046 | 013 | fixed | FR-009 keeps a budget line (e) for a checked table that raises the lowest band, scoped to that case. Fixture (20) and VER-009 test it. The exception text and "Notes for the lead" (3) say the band cannot fail only while the lowest band is "KES 200,000 to 500,000". This is one of the two options requested, named in the approval brief. |
| F-047 | 013 | fixed | "Target process" step 3 and the 01-stakeholders.md glossary row "Budget band" list two bands and cite komy's "Remove the choice". SRC-021's register row correctly stays historical. |
| F-048 | 013 | fixed | VER-001 now checks each fixed-choice field's choices in English and Swahili, including exactly the two budget bands and no "under KES 200,000". VER-001 is in the impact set (MANIFEST.md Invalidations 2026-12-10T11:51:45Z). |
| F-049 | 013 | fixed | (i) The status note describes the removals against v012's text, including v012's "the land or budget band ... cannot fit the smallest house". Oracle cases run (1) to (20) without a gap. (ii) komy's words are cited to MANIFEST.md Invalidations rows and to specific lines of sitting.md. Those lines are correct (25 request; 26 PQ-111 to PQ-113; 27 PQ-114). (iii) The lead has recorded Q-111 to Q-114. The candidate not citing them is F-053. |
| F-050 | 013 | fixed | PQ-114 is answered (a). Fixtures (18) and (19) now list the budget line, so the shared oracle sentence ("exactly one line for each answer listed") holds for every fixture, as in VER-009. The mixed case (old budget plus another wrong answer) is defined by fixture (19). The general wording is no longer used for the farmer's answers. |
