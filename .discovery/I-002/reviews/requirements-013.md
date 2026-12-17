# Review - requirements pass 013

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: requirements
Pass: 013
Reviewer-role: independent-challenger
Fresh-context: yes
Candidate: baselines/requirements/v013
Candidate-hash: sha256:980d7eafac71079000fd51f7c5874ff61200653f647206a8319eb13ec8e8aeb8
Inputs: .discovery/I-002/baselines/requirements/v013/. I compared the per-file hashes in its MANIFEST.md with v012's. Only artifacts/02-requirements.md changed. 00-brief.md, 01-stakeholders.md, the five DEC files and SRC-001 to SRC-051 are byte-identical to v012. In 02-requirements.md I read in full: the status note (including "Third Gate 2 reopen"), "Target process", "Exceptions and manual fallbacks", "Kinds of number in a plan", FR-001, FR-002, FR-009, FR-011, FR-015, VER-001, VER-009, "Open questions" (PQ-111 to PQ-114), "Answered since review pass 010/011" and "Notes for the lead". I compared FR-001, FR-009, VER-009, the exception "Inputs too small or out of range" and the "Kinds of number" rows with v012's text. I searched all three v013 artifacts for "200,000", "band" and "FR-009". I read the "Budget band" glossary row and the SRC-021 register row in 01-stakeholders.md. Other inputs: .discovery/_toolkit/roles/independent-challenger.md; the project CLAUDE.md; requirements-012.md in full. For F-001 to F-044 I relied on the closure table of pass 012 and rechecked only where v013 changed text. From .discovery/I-002/MANIFEST.md I read the Status, Baselines, Questions, Risks and Invalidations sections. The rows of 2026-12-10T11:38:38Z, 11:43:45Z and 11:45:39Z make the impact set FR-001, FR-009, VER-009. As the dispatch directed, I read `evidence/I001-TASK-014/sitting.md`, which the candidate cites as the written copy of komy's words. I also read, read-only, the code the candidate's Notes cite at 8c5f960 in /home/user/nakuru-poultry-platform: apps/planner/engine.py, validate.py, views.py (the submit path), fields.py, wording.json, and the made-up tables ranges/houses.csv, rules/house.csv, rules/sketch_sizes.csv, rules/placement.csv and rules/budget_birds.csv. I used them only to test FR-009's claim that "any number shown is accepted". I looked at design v006 only to check for budget-band and FR-009 text. It is invalidated by the same rows. The dispatch's "what changed" summary is the lead's. I did not rely on it, and checked each point against the candidate. I did not open drafts/. I have no shell, so I did not recompute the aggregate hash or diff whole files. The hash above is the MANIFEST.md Baselines row for requirements/v013.
Verdict: CHANGES_REQUESTED
Residual-risks: none

## Summary
FR-001's change is clean. The budget band now offers only "KES 200,000
to 500,000" and "over KES 500,000", and the oracle checks that "under KES
200,000" is absent. FR-009 follows komy's answers as written in MANIFEST.md:
a heading line, then one line per wrong answer with the range in the
farmer's unit, his number not repeated, both languages. VER-009 runs every
case in both languages. Each changed node is in the recorded impact set,
and PQ-114 is honestly non-blocking.

One thing blocks approval. FR-009 promises that "any number shown is
accepted". It defines the numbers that "really pass" as the range and the
smallest house taken together. The rules as built also need room on the
land for the four sketch places, and they check the land's long and short
sides, not length and width. With the test copy's made-up rules,
FR-009's own example breaks the promise. The farmer is told "Length: must
be from 3 to 30 metres." He changes 2.5 to 3 and keeps 6 m. He is refused
again, and FR-009 defines no line for that refusal (F-045). A second
point: the statement that the budget band "cannot fail" is an assumption
about tables the fundi has not yet checked (F-046). The other findings
are low.

## Findings

### F-045 - high - FR-009's "any number shown is accepted" is false against the rules as built, and a reachable refusal has no defined line
- **Where:** `02-requirements.md` FR-009 (statement: clause (a), "the
  numbers ... are the ones that really pass: for the length and width the
  range and the smallest house are taken together", "so any number shown
  is accepted"; example; oracle closing sentence); VER-009 ("a value at
  each number shown is accepted"); PQ-111's default.
- **Problem:** The rule engine at 8c5f960 refuses the land in two steps.
  The first step (`engine.inputs_out_of_range`) is the one FR-009
  describes: range, then length against the smallest house's length and
  width against its width. The second step (`engine.rule_plan`) puts the
  house along the land's longer side. It then needs room on that side for
  the "beside" places, and room on the shorter side for the far-row
  places. Otherwise it raises `RuleOutOfRange` ("the land cannot hold the
  smallest house and the four places"). `views.py` shows that refusal as
  the FR-009 message. With the made-up tables (smallest house 3 m by 2 m;
  feed store 3 m by 2 m and water point 2 m by 2 m beside it on flat, dry
  ground; manure shed 2 m deep on the far row), land of 3 m by 6 m on flat,
  dry ground passes the first step. It fails the second, because 6 − (3 +
  2) = 1 m, which is less than 3 m. That is FR-009's own example after the
  farmer follows the line. On flat, dry ground the land that really passes
  is at least 8 m on its longer side and 4 m on its shorter side. On
  sloping or wet ground the longer side must be at least 9 m. So the true
  lower limit for one side depends on the other side and on the ground
  answer. It is not a fixed range for each answer. Also, FR-009's "house's
  length for the length" differs from the engine's longer-side and
  shorter-side test. For that refusal none of clauses (a), (b) or (d)
  applies. Under FR-009's statement the farmer would see the heading line
  and no line, which is the "does not say which answer" problem komy asked
  to fix.
- **Why it matters:** komy accepted PQ-111 because the promise was that
  "any number shown is always accepted". The oracle and VER-009 test that
  promise, so a tester will find it fails at the boundary on the current
  tables. A builder cannot implement FR-009 without inventing two things:
  which numbers to show, and what a land-fit refusal says. A farmer who
  does exactly what the message says is refused again.
- **Requested change:** Make "the numbers that really pass" match what the
  checked rules actually accept, including the room the sketch places need
  and the longer-side and shorter-side test. Or narrow the promise to what
  is true. Either way, give the land-fit refusal (each answer in range, but
  the land cannot hold the smallest house and the places) a defined
  message that names the land. Add a fixture for it to FR-009's oracle and
  VER-009. If the fix changes what komy was told under PQ-111 (for
  example, the numbers depend on the ground answer, or the line names the
  land rather than one side), put it to him as a question. Do not settle
  it as an analyst reading.

### F-046 - medium - "The budget band cannot fail" is presented as fact but rests on tables not yet checked
- **Where:** FR-009 statement ("so the budget band cannot fail"); the
  exception "Inputs too small or out of range"; PQ-113's answer text.
- **Problem:** v012's FR-009 let the checked rules refuse a budget band
  that "cannot fit the smallest house". The code holds this as a rule value
  in the ranges table (`lowest_budget_band`, compared in
  `inputs_out_of_range`). Removing "under KES 200,000" means the band
  cannot fail with today's made-up value. But the budget-to-birds table and
  these limits are still to be checked by the fundi or quantity surveyor
  before launch (LP-P2, Q-033, Q-059). Nothing requires the checked table
  to plan at least the smallest house for "KES 200,000 to 500,000". If the
  checker finds otherwise, FR-001 still offers the band, FR-009 has no
  budget clause, and the refusal has no line.
- **Why it matters:** An assumption is stated as fact, and a later
  checker's finding would leave an unhandled refusal or force a silent
  change.
- **Requested change:** Make it a stated constraint. For example: every
  budget band on the form must plan at least the smallest house under the
  checked tables; the checker's sign-off confirms this; if it does not
  hold, FR-001 and FR-009 are reopened. Or keep a budget line in FR-009
  for that case. Say which, and add it to the approval brief.

### F-047 - low - Three-band text left in the target process and glossary
- **Where:** `02-requirements.md` "Target process" step 3 ("budget band
  (under KES 200,000; KES 200,000 to 500,000; over KES 500,000)");
  `01-stakeholders.md` glossary row "Budget band" ("One of three money
  ranges ... under KES 200,000 ...").
- **Problem:** Both still list the removed band and contradict FR-001's
  statement and oracle. The rework updated the exception and the "Kinds of
  number" row, but not these. (SRC-021's register row is a historical
  record and is correct as it stands.)
- **Why it matters:** komy and the designer read the target process and
  glossary as the plain description. The packet could carry the old list.
- **Requested change:** Bring step 3 and the glossary row into line with
  FR-001: two bands, with the removal cited to komy's "Remove the choice".
  01-stakeholders.md must be in the rework for this.

### F-048 - low - The only behavioural change to FR-001 has no explicit check in VER-001
- **Where:** VER-001 (method: "lists its fields"); "Notes for the lead"
  ("VER-001 ... needs no change").
- **Problem:** FR-001's only change is removing one choice. VER-001's
  method checks fields, not the choices in each field. The absence of
  "under KES 200,000" is tested only through FR-001's oracle text, not
  through the verification node that the packet's acceptance criteria are
  built from.
- **Requested change:** Have VER-001 check each field's choices against
  FR-001, in both languages, including that "under KES 200,000" is absent.
  That needs VER-001 in the impact set, or the lead records why the oracle
  alone is enough.

### F-049 - low - Traces point to draft-only numbering and to a mutable file outside the bundle
- **Where:** FR-009 ("the earlier clause (c) ... is removed", oracle "(10)
  removed", "(15) is now ..."); VER-009 ("case (10) is removed"); status
  note; FR-001 and FR-009 Source; PQ-111 to PQ-113.
- **Problem:** (i) v012's FR-009 has no lettered clauses and no numbered
  oracle cases. Its oracle is one sentence, and VER-009 covered
  below-minimum fixtures only. "Clause (c)", "case (10)" and the "old"
  case (15) exist only in an unfrozen draft. A reader comparing the
  approved v012 with v013 cannot follow them. What v012 really lost, its
  budget wording "the land or budget band cannot fit the smallest house",
  is not named. (ii) komy's words are cited to "the last line of
  `evidence/I001-TASK-014/sitting.md`". That file is outside the frozen
  bundle and can still be appended to. "yes, make the message say which
  answer is wrong" is already on line 25, not the last line. Line 26 also
  holds unrelated decisions. Earlier owner answers each got a frozen SRC
  record (SRC-045 to SRC-051). (iii) PQ-111 to PQ-114 have no rows in
  MANIFEST.md Questions. Their answers live only in the Invalidations
  rows.
- **Requested change:** Describe the removals against v012's text. Either
  number the new cases without a gap or say plainly that (10) is a
  placeholder from the draft. Record komy's 2026-12-10 words as an SRC
  evidence record in the bundle, or cite the MANIFEST.md rows alone. Ask
  the lead to record PQ-111 to PQ-114 as Questions rows and to cite the
  recorded ids.

### F-050 - low - Oracle (16) conflicts with one of PQ-114's own answers, and mixed cases are undefined
- **Where:** FR-009 oracle (the shared sentence for every fixture, and
  fixture (16)); PQ-114 example answer (b).
- **Problem:** The oracle's shared sentence says that for every fixture
  the message is "the approved heading line followed by exactly one line
  for each answer listed". Fixture (16) then defers to PQ-114. Answer (b)
  ("the general wording used today") would contradict that sentence. The
  new FR-009 no longer defines a general wording, so it would also have to
  be kept on the Q-070 list. VER-009 correctly leaves (16) out of the
  heading-line check, so FR-009 and VER-009 differ. What an old budget
  value plus a wrong number shows is not defined under either answer.
- **Requested change:** Leave (16) out of the shared sentence in FR-009, as
  VER-009 does. Have PQ-114 also settle the mixed case, and keep the
  general wording on the Q-070 list if (b) is chosen.

## Observations (not findings)
- **Metres in the form.** In metres the shown numbers are the rule limits,
  unrounded. The form's number step is 0.1 (`fields.py`). If a checked
  limit has two decimals, a farmer's phone browser may refuse to send the
  shown value. This is a design matter, but it bears on "any number shown
  is accepted".
- **Other decisions in the same written copy.** Line 26 of `sitting.md`
  also records komy renaming "komy" to "the platform" on every
  farmer-facing page and SMS, and a privacy-page line naming the
  responsible person or business. The planner pages are farmer-facing.
  The candidate neither applies nor scopes out these decisions. No I-002
  requirement I read puts komy's name in farmer-facing text, but the lead
  should confirm which initiative owns them.
- **Design and data-and-risk.** Design v006 maps FR-009 to "Rule engine
  refuses before any Claude call" (04-system-design.md) and to a single
  validation step (05-data-and-risk.md "Lineage and quality"). Both are
  invalidated by the 2026-12-10 rows. The Gate 4 rework needs a check for
  each answer, F-045's land-fit message, and the old-band path that
  "Notes for the lead" hands over.
- **Carried from earlier passes.** The Specialist consultations table is
  still empty. The stale SRC-050 register note and the VER-024
  held-design observation (pass 012) remain for the next time those files
  are opened.
- **This verdict approves nothing.** komy, as product-owner, decides on
  the exact hash after rework. The approval brief should put to him the
  analyst readings in "Notes for the lead": every failing answer named,
  and empty or unreadable numbers named. It should also put the answers
  to F-045 and F-046.

## Closure of earlier findings
> One row per finding from every earlier pass. Closure is exactly one of fixed,
> withdrawn, disputed (the note answers the author's reason) or accepted-risk
> (the note cites the RISK-NNN a human accepted with pex.sh risk accept).

| Finding | Pass | Closure | Note |
| --- | --- | --- | --- |
| F-001 | 001 | fixed | Not affected. FR-011 is unchanged. |
| F-002 | 001 | fixed | Not affected. "Where planner data may sit" is unchanged, and an FR-009 refusal stores no answers. |
| F-003 | 001 | fixed | Not affected. FR-002 and FR-005 keep the Q-039 contents. |
| F-004 | 001 | fixed | Not affected. "Kinds of number" changes only the fixed-text example ("over KES 500,000"). FR-009's message is not plan or AI text. |
| F-005 | 001 | fixed | Not affected. FR-012 alert (a) and NFR-006 are unchanged. |
| F-006 | 001 | fixed | Still fixed. FR-009's heading and lines are in English and Swahili and join the Q-070 list. |
| F-007 | 001 | fixed | Not affected. BR-008, RISK-011 and VER-026 carry Q-043. |
| F-008 | 001 | fixed | Still fixed. No blocking question is open. PQ-114 is non-blocking and due before the packet is frozen. See F-049 (iii) on recording it. |
| F-009 | 001 | fixed | Still fixed. FR-009 keeps "Birds other than layers cannot be asked for". The units and FR-015 are unchanged. |
| F-010 | 001 | fixed | Not affected. FR-014 is unchanged. |
| F-011 | 001 | fixed | Not affected. FR-013 and VER-022 remain. |
| F-012 | 001 | fixed | Not affected. FR-009 refusals make no AI request, so they draw nothing on the cap. |
| F-013 | 001 | fixed | Not affected. |
| F-014 | 001 | fixed | Not affected. Recording specialists in MANIFEST.md is still a lead action. |
| F-015 | 002 | fixed | Not affected. |
| F-016 | 002 | fixed | Not affected. |
| F-017 | 002 | fixed | Not affected. FR-017 governs later rule changes, which FR-009's numbers follow because they are read from the rules. |
| F-018 | 002 | fixed | Not affected. |
| F-019 | 002 | fixed | Not affected. FR-003, NFR-006 and VER-003 are unchanged. |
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
| F-032 | 007 | fixed | Still fixed. The status note's third-reopen paragraph and "Open questions" agree on PQ-114. Recording PQ-111 to PQ-114 in MANIFEST.md is raised as F-049 (iii). |
| F-033 | 007 | fixed | Not affected. |
| F-034 | 008 | fixed | Not affected. An FR-009 refusal holds nothing. |
| F-035 | 008 | fixed | Not affected. |
| F-036 | 008 | fixed | Not affected. |
| F-037 | 008 | fixed | Not affected. FR-011 is unchanged. |
| F-038 | 009 | fixed | Not affected. |
| F-039 | 009 | fixed | Not affected. |
| F-040 | 009 | fixed | Not affected. |
| F-041 | 010 | fixed | Not affected. |
| F-042 | 011 | fixed | Not affected. FR-014 and VER-024 are unchanged. |
| F-043 | 011 | fixed | Not affected. FR-010 is unchanged. FR-009 refusals produce no final design. |
| F-044 | 011 | fixed | Not affected. |
