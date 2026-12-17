# Review - requirements pass 023

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: requirements
Pass: 023
Reviewer-role: independent-challenger
Fresh-context: yes
Candidate: baselines/requirements/v024
Candidate-hash: sha256:b40f7b8ca0f8a87d0087c76987e6baa4293929e6e9f2105f9c76758ebb0fa348
Inputs: .discovery/I-002/baselines/requirements/v024/ compared against v023 (reviewed in pass 022) and, through v023, the approved v022. I compared the per-file SHA-256 tables of the v024 and v023 MANIFEST.md files: only artifacts/02-requirements.md changed; the brief, the stakeholder map, the decisions and the evidence files are byte for byte as in v023. I have no shell to diff, so I matched every section and node heading of both 02-requirements.md files by line number. The preamble grows by the twelfth-pass note (+23 lines), the change table by one row, "Stated once" by 24 lines (restock wording +2, fixture (iv) +22), "Exceptions" by 9 (Claude cap bullet +7, picture bullet +2), "Approval preconditions" by 15 (points 4 and 5), and "Open questions" by the new twelfth-pass table (+10). Every node from BR-001 to VER-038 keeps its v023 line count (offset 72 throughout). I then read side by side, in v024 and v023: the restock paragraph, all four fixtures and their tables, "Exceptions" from "Picture service unavailable" to the end, the "Kinds of number" payback and restock rows, "Approval preconditions" in full, BR-006, BR-011, FR-008, FR-014, FR-025, NFR-005, RISK-006, VER-008 and VER-024. In v024 only I read the pass notes and change table (lines 1 to 263), NFR-007, RISK-020, VER-002, VER-037, the eleventh- and twelfth-pass "Open questions" tables and readings (56) to (60) with the impact-set note. I searched v024 for "next month", "month changes", "Unchanged from v014", "Only picture money", "turned away by a harm pause", "two-dip", "fixture (iv)" and "At about month", and the 00-brief.md and 01-stakeholders.md files for "next month" and "governs". Other inputs: .discovery/_toolkit/roles/independent-challenger.md; the project CLAUDE.md; requirements-022.md in full. From .discovery/I-002/MANIFEST.md I read the Latest-handoff line, the Baselines rows for v022 to v024, the Questions rows Q-171 and Q-172, the Risks rows RISK-006 and RISK-020, the Invalidations rows of 2026-12-11 14:55:20, 15:08:23 and 15:15:42, and the handoff rows from 14:55:20 to 15:15:54. The dispatch summarised what the analyst changed; I used it only as a list of claims to check, against the text. I did not open drafts/ or any author working notes. I have no shell, so I did not recompute the aggregate hash; the hash above appears in the dispatch, the MANIFEST.md Baselines row for requirements/v024 and the Latest-handoff line, and all three match.
Verdict: CHANGES_REQUESTED
Residual-risks: none named here. RISK-006 and RISK-020 changed after komy's acceptance of their v022 wording (MANIFEST.md Risks), so both need his acceptance again for the frozen wording; "Approval preconditions" point 5 now says so.

## Summary
F-082 is fixed, and the new fixtures add up. One medium finding
(F-083) is the same kind of gap as F-082, created this time by Q-172:
FR-014 still says a step 1 result held back by a harm pause keeps its
step 2 set-aside, but FR-008 now releases that set-aside at day 7
through any harm pause. One low finding (F-084): FR-008 and FR-014
still describe themselves as unchanged from v014 except for small
points, although Q-171 and Q-172 changed their rules.

- **F-082 is closed, as komy chose (Q-171).** FR-025's definition of
  "confirms" now includes a press kept waiting during a harm pause. Such
  a press counts when pressed: the set-aside is kept from then, past
  day 7, or, if it was already released, the one-time room check is
  made then. FR-014's statement, example and oracle (2) say the same,
  and so do VER-024, "Exceptions" and reading (56) (b). The
  eleventh-pass reading that such a press did not count is marked as
  replaced. VER-037 has the pause-press case the review asked for.
- **Q-172 is carried consistently.** The same 7-day release is in
  BR-006, FR-008 (statement, example, oracle items (3), (5), (10) and
  the new (13)), NFR-005, RISK-006, VER-008, the "Monthly Claude cap
  reached" exception and reading (59). FR-025's old sentence "Only
  picture money is released at 7 days" is replaced, and reading (56)
  (f) is marked as replaced. The late confirmer may press Confirm again
  for step 2. This differs from pictures, where the check is "judged
  once", and reading (59) (b) puts that choice to komy with its reason.
  If a press fails the Claude check, the picture check is not made at
  that press (FR-025, FR-014, reading (59) (c)), so the two checks
  cannot disagree. The Claude pause message no longer says "until the
  next month" in any requirement.
- **The VER-037 7-day fixture adds up.** Budget 300, per-plan limit
  30, recorded 180.
  - A to D start: set aside 120, total 300. A fifth plan would make
    330, so it is refused.
  - A confirms and its pictures cost 24: recorded 204, set aside 90,
    room 6.
  - D presses Confirm on 7 March, during the harm pause, and its 30 is
    kept.
  - By 11:00 on 9 March, B and C are released: set aside 30, room 66.
  - At the resume, D's pictures cost 24: recorded 228, set aside 0,
    room 72.
  - F starts: set aside 30, room 42.
  - B confirms: 228 + 30 + 30 = 288, so it passes. Recorded 252, set
    aside 30, room 18.
  - C confirms: 252 + 30 + 30 = 312, so it fails.
  - Recorded cost plus set-aside never goes above 300.
- **The VER-008 Claude 7-day fixture adds up.** Cap 100, most costs
  4 and 6, actual costs 3 and 5, recorded 70.
  - P, Q and R start: the checks give 80, 89 and 98. Recorded 79, set
    aside 18. A fourth plan would make 107, so it is refused.
  - P confirms: recorded 84, set aside 12, room 4.
  - R presses Confirm on 7 June, during the harm pause, and its 6 is
    kept.
  - By 11:00 on 9 June, Q is released: set aside 6, room 10.
  - At the resume, R's step 2 is made: recorded 89, set aside 0, room
    11.
  - T starts: the check gives 99. Recorded 92, set aside 6.
  - Q confirms: 104, so it fails.
  - T's step 2 is made: recorded 97, room 3.
  - Q presses again: 103, so it fails.
  - On 2 July Q presses again: 6, so it passes.
  - Holds included, the total never goes above 100.

  The examples in BR-006 (105 refused; 99 after the release), FR-008
  (105; 88 and 6; 82, then 63; released by 11:00 on 9 June), FR-014
  (start 18 June 10:00, so day 7 ends 25 June 10:00) and FR-025 (310;
  280) also add up.
- **Fixture (iv), where two cases dip, adds up and follows the rule.**
  I recomputed the dip fixture's good and typical running totals month
  by month from its table. Against setup costs of 1,100 and 1,160:
  - Good case: 1,036 at month 16, 1,186 at 17 (first reach), 1,150 at
    22, 1,057 at 23 (below) and 1,207 at 24, back to stay.
  - Typical case: 893 at 17, 1,189 at 18 (first reach), 1,024 at 19,
    1,146 at 27 (below) and 1,281 at 28, back to stay.
  - The bad case is unchanged: back to stay at 32, with no dip.
  - Every deciding month is at least 10 (KES 10,000) from its setup
    cost, as the fixture rule requires. The smallest margin is 14, at
    the typical case's month 27.
  - The expected line follows: "about 24 to 32 months", with R = 17
    and no case named.
  - The setup-not-yet-back line goes beside each first-year case. All
    three are below zero (436 - 1,100, 218 - 1,160 and 79 - 1,400),
    none reached its setup cost by month 12, and all are back to stay
    by month 36.
  - The restock lines do not change, because the bad case's event
    months and the new flocks' costs are those of (i).
  - VER-002 carries the line word for word.
- **The restock wording follows Q-165 (b).** "The restock line" and the
  "Kinds of number" restock row now give "By about month X (counted
  from when your first birds arrive) ...", citing Q-165 (b). Pass 022's
  observation is taken up, and readings (52), (53) and (57) are marked
  as superseded where they differ.
- **Nothing else changed.** Outside the sections and nodes named above,
  every heading keeps its v023 line count. The dip-form paragraph,
  fixtures (i) to (iii) with their tables, the other "Exceptions"
  bullets, the payback row of "Kinds of number", BR-011, NFR-007 and
  RISK-020 are word for word as in v023. The changed nodes (BR-006,
  FR-008, FR-014, FR-025, NFR-005, RISK-006, VER-002, VER-008, VER-024
  and VER-037) are the ones the three Invalidations rows name, plus
  FR-025 and VER-002, which were already in the 14:55:20 set. The
  twelfth-pass change-table row and the impact-set note list the same
  ids.
- **"Approval preconditions" now has points 4 and 5 right.** Q-165 and
  Q-169 to Q-172 are listed as answered. Point 5 says komy's acceptance
  covered the v022 wording and names RISK-006 and RISK-020 as needing
  acceptance again. Both match the MANIFEST.md Risks rows.

Nothing new touches privacy.

## Findings

### F-083 - medium - A step 1 result held back by a harm pause: FR-014 says it keeps its step 2 set-aside, but FR-008 now releases that set-aside at day 7 through any harm pause
- **Where.**
  - v024 02-requirements.md, FR-014 statement, which has the same
    words as v022 and v023: "A step 1 or step 2 request already
    running when the harm report is recorded is held back (Q-077 b)
    ... the farmer sees the pause message (with his private link, for
    a held step 1 result) ...; a held step 1 result keeps its step 2
    set-aside amount".
  - FR-014 oracle (6): "held results are handled as the statement
    says", which VER-024 covers.
  - FR-008 statement (changed in this pass for Q-172): "if the farmer
    has not confirmed within 7 days of the plan's start, the amount set
    aside for his step 2 is released; the 7 days ... keep running
    through any harm pause (FR-014)". Oracle (13) says the same.
  - FR-014's earlier sentence "set-aside amounts otherwise follow
    FR-008 and FR-025, their 7-day release included". It sits in the
    confirm sentence, before the held-result sentence.
- **Problem.**
  - Before Q-172, the Claude step 2 set-aside lasted until step 2 or
    deletion, so "a held step 1 result keeps its step 2 set-aside
    amount" was always true.
  - Since Q-172, it contradicts FR-008 when a harm pause outlasts day
    7 of a plan whose step 1 was held. Day 7 counts from the plan's
    first step 1 start, which is the held request itself.
  - The farmer of a held step 1 result cannot confirm in time. During
    the pause he sees only the pause message, not his result. So no
    Confirm press can save the set-aside under Q-171, and none of
    readings (56), (59) or (60) covers this case.
  - The candidate does not say which rule wins:
    - the specific "keeps", so the set-aside stays until the resume and
      then follows the normal 7 days or some new clock; or
    - the general 7-day release, so this farmer becomes a late
      confirmer through no act of his own.
  - The picture set-aside of a held step 1 result is not mentioned in
    FR-014, so FR-025's release applies to it. That would make the two
    set-asides of one plan behave differently under the first reading.
- **Why it matters.**
  - This is a builder's guess on a business rule in a must
    requirement. It is the same kind of gap as F-082, in the same node.
  - It decides whether a farmer whose plan was frozen by komy's harm
    pause keeps his guaranteed step 2, which is the full plan he asked
    for. Under Q-172 (b) he can still press again, so a wrong guess
    costs him a wait, not the plan.
  - A tester building VER-024 item (6) and VER-008 item (13) on one
    held plan would get conflicting expected results.
  - Q-170's "keep counting regardless of a harm pause" points to the
    release. Q-171's reasoning (a farmer who acted in time keeps his
    money) points the other way. So this needs komy's choice or an
    analyst reading he confirms.
- **Requested change.**
  - State in FR-014, and in FR-008 or reading (59), what happens to
    both set-asides of a step 1 result held back by a harm pause when
    the pause runs past day 7 of its plan. If the 7 days are extended
    or restarted, say when the farmer's 7 days end.
  - Align FR-014's "keeps its step 2 set-aside amount" with that rule.
  - Add the case to the VER-008 fixture, or to VER-024 with its
    expected set-aside, release and step 2.

### F-084 - low - FR-008 and FR-014 still call themselves unchanged from v014 apart from small points, though Q-171 and Q-172 changed their rules
- **Where.**
  - v024 02-requirements.md, FR-008 statement: "Unchanged from v014
    except that 'AI cost' means the Claude cost only, 'preliminary
    plan' means the step 1 result and 'final design' means the step 2
    text".
  - FR-014 statement: "Unchanged from v014 in every rule, except who
    looks and how a wrong number is corrected (Q-129), and in names".
  - FR-008 Source: "readings confirmed at the v012 approval".
- **Problem.**
  - Both statements now contain new rules. FR-008 has the 7-day
    release of the step 2 set-aside, the late confirmer's room check,
    and the repeatable press with its new fixed message. FR-014 has a
    Confirm during a harm pause counting when pressed. Each new rule is
    cited inline (Q-171, Q-172), but each node's opening sentence still
    says the opposite.
  - The change table's early row "FR-008 ... rules unchanged" is
    history, and the twelfth-pass row lists both ids. The node text
    itself is what the approval brief and Gate 4 read, though.
- **Why it matters.**
  - komy approves these nodes on their own text. A statement that says
    it changes nothing but names invites him to skip new rules that
    need his confirmation: reading (59) (b), the repeatable press, is
    an analyst choice.
  - FR-008's Source suggests that the whole node was confirmed at the
    v012 approval.
- **Requested change.** Make each opening sentence, and FR-008's
  Source, name the Q-171 and Q-172 changes, or drop the "unchanged
  except" claim. Make clear which parts are confirmed readings and
  which are new analyst readings.

## Observations (not findings)
- **No fixture has a press during a harm pause after the 7-day
  release.**
  - VER-024 says such a press "has the room checks of FR-008 and FR-025
    made at that press", citing "the pause-press cases of the VER-008
    and VER-037 7-day fixtures". Both fixtures have only an in-time
    press (R and D on day 5).
  - FR-014 has a further branch: a press that fails FR-008's check "is
    not kept and shows FR-008's message instead". No fixture has it.
  - The checks are stated in words that a tester can build, so I raise
    no finding. Gate 4 should add both, for example a press on 10 June
    before 09:00 for Q.
- **Noticed step 1 results and Q-171.** FR-014 says "a noticed step 1
  result cannot be confirmed until it is remade". That plan's 7 days
  run on through the pause, and its farmer becomes a late confirmer
  after the remake.
  - I read the specific rule as winning over "a confirm ... counts as
    confirming at the moment it is pressed", which follows Q-170.
  - komy should still see that this farmer, like the farmer in F-083,
    loses his guarantee without any act of his own.
- **The 01-stakeholders.md glossary is stale.** Its "Monthly cap" row
  still says "pauses until next month". Reading (59) (d) says so, and
  the file's own header says 02-requirements.md governs where they
  differ, so no build or check fails. It should be aligned with the
  next change to that file.
- **One stale sentence in the pass note.** The twelfth-pass note
  (lines 193 to 195) says FR-008, NFR-005 and VER-008 are "outside the
  Invalidations row's named ids". The 2026-12-11T15:15:42 row names
  them, so the reopen's record is complete.
- **VER-008's title** still ends "new plans resume next month". The
  method and FR-008 oracle (10) now say "or earlier when a 7-day
  release frees enough room". This is harmless, but the title could
  say so.
- **The shared pause message.** FR-008 makes the Claude pause message
  the picture one, "Please try again in a few days". For the Claude
  cap, a pause caused by recorded cost lasts until the month changes,
  so "a few days" can mean up to a month. Reading (56) (h) already
  calls this "advice, not a promise". komy should see it for the
  Claude cap too, where it is more likely.
- **A typical-only dip still has no fixture.** Reading (57) leaves it
  to Gate 4.
- **This verdict approves nothing.** komy decides on the exact hash,
  as product-owner, sponsor and risk-owner. RISK-006 and RISK-020 need
  his acceptance again.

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
| F-006 | 001 | fixed | Still fixed. The late confirmer's Claude message and the restock deadline wording join the Q-070 list, with final words left to the translator and the lawyer. |
| F-007 | 001 | fixed | Not affected. |
| F-008 | 001 | fixed | Still fixed. Q-171 and Q-172 are answered in MANIFEST.md, and no question is open. F-083 asks for a reading or a question, not for a currently open one. |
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
| F-054 | 015 | fixed | Still fixed. Fixture (iv) uses the same two-ended payback form. |
| F-055 | 015 | fixed | Not affected. |
| F-056 | 015 | fixed | Still fixed. Fixture (iv)'s first-year lines follow the rule. |
| F-057 | 015 | fixed | Not affected. |
| F-058 | 015 | fixed | Not affected. |
| F-059 | 015 | fixed | Not affected. |
| F-060 | 015 | fixed | Not affected. |
| F-061 | 015 | fixed | Still fixed. The change table adds the twelfth pass, and point 5 says that RISK-006's and RISK-020's changes void their v022 acceptances. |
| F-062 | 015 | fixed | Not affected. |
| F-063 | 015 | fixed | Not affected. This gate's F-063 is the "about X more" land finding, not design-011 F-063. |
| F-064 | 015 | fixed | Not affected. |
| F-065 | 015 | fixed | Not affected. |
| F-066 | 015 | fixed | Not affected. |
| F-067 | 016 | fixed | Still fixed. Fixture (iv) shows back-to-stay months, never first-reach months. |
| F-068 | 016 | fixed | Not affected. |
| F-069 | 016 | fixed | Not affected. |
| F-070 | 016 | fixed | Not affected. |
| F-071 | 016 | fixed | Still fixed. Nothing is set aside during a picture stop, and FR-025's stop paragraph is unchanged. |
| F-072 | 016 | fixed | Not affected. |
| F-073 | 017 | fixed | Not affected. |
| F-074 | 017 | fixed | Not affected. |
| F-075 | 017 | fixed | Not affected. |
| F-076 | 017 | fixed | Not affected. |
| F-077 | 018 | fixed | Not affected. |
| F-078 | 018 | fixed | Not affected. |
| F-079 | 019 | fixed | Not affected. |
| F-080 | 020 | fixed | Still fixed. Fixtures (i) to (iii) and their tables are word for word as in v023. Fixture (iv) reuses (i)'s table, and I re-checked it month by month. |
| F-081 | 020 | fixed | Not affected. |
| F-082 | 022 | fixed | komy's Q-171 ("counts when pressed") is written into FR-025's definition of "confirms", FR-014's statement, example and oracle, VER-024, "Exceptions" and reading (56) (b). VER-037 has D's pause-press case, and it adds up. The release rule and VER-024 no longer conflict for a confirm pressed during a pause. F-083 is a separate case: a held step 1 result, whose farmer cannot press Confirm. |
