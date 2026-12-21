# Review - requirements pass 020

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: requirements
Pass: 020
Reviewer-role: independent-challenger
Fresh-context: yes
Candidate: baselines/requirements/v021
Candidate-hash: sha256:22ae7c7b87d01c4f78c38a825a22052b083a2df3d9c763f453b614e3077c5014
Inputs: .discovery/I-002/baselines/requirements/v021/. I read its MANIFEST.md. In 02-requirements.md I read lines 105 to 194 (the eighth and ninth pass notes and the change table), lines 355 to 900 ("How much fits", "How money ranges are built", "The first-year figure and when the setup money comes back", "The flock cycle"), the "Kinds of number in a plan" rows at lines 1140 to 1160, "Approval preconditions" points 1 to 4, BR-010, FR-002, FR-003, FR-005, NFR-006, RISK-016, VER-002, VER-005, VER-032 and VER-033 in full, and readings (50) to (54) in "Notes for the lead" (lines 2980 to 3051). I searched the file for "dip fixture", "ready-to-lay gap", "setup-dipped", "back to stay", "restock", Q-162 and Q-163. Other inputs: .discovery/_toolkit/roles/independent-challenger.md; the project CLAUDE.md; requirements-019.md in full. For F-001 to F-078 I relied on the closure table of pass 019 and rechecked only where v021 changed the text they concern. From .discovery/I-002/MANIFEST.md I read the Status and Latest-handoff lines, the Baselines row for requirements/v021, and the Questions rows Q-160 to Q-163. The dispatch gave no drafts or author reasoning beyond naming Q-162 and Q-163; I did not open drafts/ or any author working notes. I have no shell, so I did not recompute the aggregate hash. The hash above is the MANIFEST.md Baselines row for requirements/v021 and the dispatch's hash. The two match. The dispatch asked for "APPROVED or CHANGES_REQUESTED"; the charter allows only PASS or CHANGES_REQUESTED at this gate, and a reviewer never approves, so I use the charter's words.
Verdict: CHANGES_REQUESTED
Residual-risks: none named here; "Approval preconditions" point 5 still lists the risks that need the risk-owner's acceptance, with RISK-016's treatment changed again in this pass

## Summary
F-079 is fixed. The candidate follows komy's answers faithfully:
- **Q-162:** the payback month is now the earliest month from which the
  running total stays at or above the setup cost through month 36. A case
  below the setup cost at month 36 shows "not within 3 years" with the
  setup-loss line, even if it reached the setup cost earlier. A case that
  comes back and then dips gets a plain dip sentence. The months shown
  are always back-to-stay months.
- **The "never disagree" claim** is replaced by what holds. I checked
  each combination of first-year figure and payback month. With the new
  setup-dipped line, no line beside a first-year case contradicts the
  payback line.
- **The setup-not-yet-back line** now appears only for a case that is
  back to stay by month 36. That restores the F-073 guarantee.
- **Q-163:** the restock line ("At about month X you will need about
  KES A to B for new chicks and feed") is a two-ended range outside the
  budget check. The spent-hen sale is not taken off, which is the safer
  reading, and it is put to komy. I checked the restock months against
  "The flock cycle": the bad case's 72 weeks plus 14 days empty gives
  about months 17 and 34 for day-old flocks and about 12 and 29 for
  flocks bought ready to lay. Those match the stated rounding.
- FR-003 and NFR-006 refuse a first-reach month given as the payback,
  and a claim that the budget covers the restock.
- The observations from pass 019 are taken up as readings (50) to (54).

Two new defects remain:
- **F-080 (medium).** Neither new fixture can arise under the
  candidate's own flock cycle and back-to-stay rule. Their expected
  lines are pinned in the oracles and in NFR-006, and they are the
  examples to show komy.
- **F-081 (low).** FR-005 and VER-005 still say every money figure
  except the payback line shows three cases. That contradicts the
  restock line.

Nothing new touches privacy. The restock line and the dip sentence use
only table values and months.

## Findings

### F-080 - medium - The dip fixture and the ready-to-lay gap fixture cannot arise under the candidate's own flock cycle and back-to-stay rule, yet their exact expected lines are pinned
- **Where:**
  - "The first-year figure and when the setup money comes back", "The
    two fixtures for F-079 and their expected lines".
  - "How money ranges are built" point 3 (the dip and ready-to-lay gap
    fixtures).
  - The fixture lists and expected results in VER-002, VER-005 and
    VER-032, and the oracles of FR-002, FR-005 and BR-010.
  - The NFR-006 good texts ("around month 16 ... back to stay in about
    25 to 34 months", "In a bad case ... around month 31 ...") and its
    bad text ("By about month 31 your setup money is back").
  - Reading (52), which names both fixtures as the examples to show
    komy.
- **Problem:**
  - **The dip fixture contradicts the back-to-stay rule.** The good
    case is "below it in months 18 to 22 (the rearing gap) and is back
    to stay from month 25". By the candidate's own definition, if the
    total is at or above the setup cost at the end of months 23 and 24,
    the payback month is 23, not 25. So the fixture as stated gives a
    different expected line from the one written.
  - **The dip window is also off the cycle.** Under "The flock cycle"
    the good case is spent at 80 weeks of age. From day-old chicks that
    is about 18.4 months, so the hens still lay through month 18 and are
    sold in month 19. The new chicks arrive about a week later and lay
    from about month 23. The tables give a laying rate, not a curve, so
    the total rises through month 18. After first reaching the setup
    cost at month 16 it cannot be below it at the end of month 18. The
    falling stretch is about months 19 to 23.
  - **The ready-to-lay fixture's bad case cannot first reach the setup
    cost at month 31.** Bought at 18 to 20 weeks and spent at 72 weeks,
    the bad-case flock is sold at about month 12 to 12.4. Its replacement
    arrives about two weeks later and is spent at about month 29 to 29.5.
    The candidate itself says "spent in its turn at about month 29 to
    33" and puts the bad case's second restock at month 29. The second
    rearing gap therefore runs from the sale in about month 30 to the
    first eggs in about month 34 to 35. In that gap there are costs and
    no eggs, so the running total only falls. If it is at or above the
    setup cost at the end of month 31, it was already there at the end
    of month 30. The first-reach month cannot be 31.
  - **The bad case is not in its rearing gap at month 36.** By month 36
    the bad case has been laying again for about one to two months. The
    fixture's words "below it at month 36, in the second flock's rearing
    gap" are true only of the good case, whose second gap runs to about
    month 37.
  - **A version that can arise exists.** The bad case first reaches the
    setup cost at about month 30, helped by the spent-hen sale. It falls
    below during the gap and is still below at month 36, because the
    new flock's first eggs have not yet made up the rearing cost. Its R
    would be 30, not 31.
- **Why it matters:** The fixtures run made-up tables through the
  planner, which counts month by month through "The flock cycle".
  - **The tests break.** A correct build cannot produce the expected
    lines word for word. The test would then fail a correct build, or
    the tester would make up new expected months. These fixtures were
    requested (F-079) so that nobody has to guess.
  - **komy would see wrong examples.** Reading (52) puts these fixtures
    to him as the examples of the new rule. The ready-to-lay example
    tells him the bad case is still raising new hens at month 36, which
    the candidate's own cycle says it is not.
- **Requested change:**
  - Restate both fixtures so each month (sale, chick arrival, first egg,
    first-reach month, the months below the setup cost, payback month)
    follows from "The flock cycle" for that case and from the
    back-to-stay definition. For the dip fixture, make the months below
    the setup cost run up to the payback month. For the ready-to-lay gap
    fixture, put the bad case's first-reach month at or before its
    spent-hen sale and describe month 36 as the new flock's early lay,
    not its rearing gap.
  - Carry the corrected months into the expected lines, the VER-002
    fixture list, the NFR-006 good and bad texts, and reading (52).
  - Or say plainly that these two fixtures supply month-by-month totals
    directly, not tables. Then a separate check is still needed that the
    cycle count produces a dip.

### F-081 - low - FR-005 and VER-005 still say every money figure except the payback line shows three cases, which the restock line breaks
- **Where:**
  - FR-005 Statement: "every money figure in (a) to (d) is shown as
    bad, typical and good cases except the payback line".
  - FR-005 Acceptance-oracle: "every money figure other than the
    payback line shows bad, typical and good cases".
  - VER-005 Method: "every money figure other than the payback line
    shows dated bad, typical and good cases".
- **Problem:** The restock line is a money figure in step 2. FR-005 (c),
  BR-010 and "How money ranges are built" exception (c) show it as one
  two-ended range. FR-005's own oracle and VER-005 then require it as
  three cases, and in the same text also require "every restock line is
  one range in KES". VER-032 states it correctly: "nothing else shows a
  two-ended range in place of three cases".
- **Why it matters:** The oracle contradicts itself, so a tester of
  step 2 cannot pass a correct restock line under both clauses.
  "How money ranges are built" says it is "the only place this is
  decided", so the fix is small. It is still a contradiction in a
  must-have requirement's oracle.
- **Requested change:** In the FR-005 statement and oracle and in
  VER-005, name the restock line as an exception beside the payback
  line, or refer to the exceptions in "How money ranges are built".

## Observations (not findings)
- **The cases are assumed to stay in order under the cycle.** The
  payback line's forms assume the good case pays back no later than the
  typical case, and the typical no later than the bad. Before the flock
  cycle a steady monthly figure made that automatic. Now each case has
  its own sale and restock months. For example, a ready-to-lay good case
  is in its second rearing gap at month 36 while the bad case is laying.
  With realistic table values the good case's better prices keep it
  ahead, and I found no realistic case that breaks the order. Still,
  there is no line form for "typical or good not back to stay while the
  bad case is". Gate 4 should test that the order holds on the approved
  tables. It should also say what the planner does if it ever fails,
  for example treat it as a table error for komy.
- **Late restocks.** A restock at about month 34 counts costs that fall
  after month 36. That is right, since the farmer still needs the money,
  but the label could say the amount runs past the 3 years. This is
  wording for Gate 4 and the translator.
- **The restock example in "Kinds of number"** says "month 16". The
  flock cycle gives month 17 for the bad case from day-old chicks. It is
  only an example, but Gate 4 should align it.
- **Kienyeji time to first egg** uses the 5-month end in every case. As
  reading (50) says itself, this departs from Q-151's "range over all
  sources" for the good and typical cases. It is safe in direction, and
  it is put to komy.
- **The third check** (a ready-to-lay case that reaches the setup cost by
  month 11 and is below it at month 12) is hard to build with realistic
  values, because the spent-hen sale in month 12 usually outweighs the
  new chicks. Made-up tables can build it. Gate 4 should apply the same
  cycle check as F-080 asks.
- **Earlier observations stand:** VER-028's deadline check needs its
  own timing and evidence owner; reading (37) needs a minimum number of
  farmers and the language each read, fixed at Gate 4; the 20-bird floor
  example, a ready-to-lay example (reading 51) and the weak spent-hen
  prices should be shown to komy.
- **This verdict approves nothing.** komy decides on the exact hash, as
  product-owner and as risk-owner, with RISK-017 put to him on its own
  and RISK-016's changed treatment needing his acceptance again.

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
| F-006 | 001 | fixed | Still fixed. The dip sentence, the setup-dipped line and the restock line join the Q-070 list. |
| F-007 | 001 | fixed | Not affected. |
| F-008 | 001 | fixed | Still fixed. MANIFEST.md records Q-162 and Q-163 answered and "no open question" for v021. |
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
| F-054 | 015 | fixed | Still fixed. The restock line is a third two-ended exception, stated in "How money ranges are built" and BR-010; FR-005's leftover wording is F-081. |
| F-055 | 015 | fixed | Still fixed. The restock money is outside the budget check, as Q-163 says. |
| F-056 | 015 | fixed | Still fixed. The "never disagree" claim reopened in pass 019 is replaced by statements that hold (see F-079). |
| F-057 | 015 | fixed | Not affected. |
| F-058 | 015 | fixed | Not affected. |
| F-059 | 015 | fixed | Not affected. |
| F-060 | 015 | fixed | Not affected. |
| F-061 | 015 | fixed | Still fixed. The change table adds the ninth pass; RISK-016 is listed as changed. |
| F-062 | 015 | fixed | Not affected. |
| F-063 | 015 | fixed | Not affected. |
| F-064 | 015 | fixed | Still fixed. FR-003 allows the restock line and the back-to-stay payback as ranges and refuses a first-reach month given as the payback. |
| F-065 | 015 | fixed | Not affected. |
| F-066 | 015 | fixed | Not affected. |
| F-067 | 016 | fixed | Still fixed. The payback month now means back to stay (Q-162). |
| F-068 | 016 | fixed | Not affected. |
| F-069 | 016 | fixed | Still fixed. The setup-not-yet-back line appears only for a case back to stay by month 36 whose total had not reached the setup cost by month 12; the setup-dipped line covers the other case. |
| F-070 | 016 | fixed | Not affected. |
| F-071 | 016 | fixed | Not affected. |
| F-072 | 016 | fixed | Not affected. |
| F-073 | 017 | fixed | Still fixed, now also for cases that reach the setup cost and are below it at month 36. |
| F-074 | 017 | fixed | Not affected. |
| F-075 | 017 | fixed | Not affected. |
| F-076 | 017 | fixed | Not affected. |
| F-077 | 018 | fixed | Still fixed. Kienyeji now use one time to first egg of their own (reading 50). |
| F-078 | 018 | fixed | Not affected. |
| F-079 | 019 | fixed | Q-162 written in: payback is the earliest month from which the running total stays at or above the setup cost through month 36; a case below it at month 36 shows "not within 3 years" with the setup-loss line; a dip is said plainly; shown months are back-to-stay months. The "never disagree" claim and the setup-not-yet-back guarantee are restated so that they hold, with the new setup-dipped line. Q-163 written in: the restock line as a two-ended range, outside the budget check. The requested dip and ready-to-lay fixtures are added to VER-002, VER-005 and VER-032 with expected lines; that those fixtures do not fit the flock cycle is new finding F-080. |
