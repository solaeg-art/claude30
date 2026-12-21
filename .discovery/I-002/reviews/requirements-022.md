# Review - requirements pass 022

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: requirements
Pass: 022
Reviewer-role: independent-challenger
Fresh-context: yes
Candidate: baselines/requirements/v023
Candidate-hash: sha256:3e1b896e36f526bb384beb4b1dd44cc35437a508f372278355e9fb15ea5aeed9
Inputs: .discovery/I-002/baselines/requirements/v023/ compared against the approved .discovery/I-002/baselines/requirements/v022/. I read v023's MANIFEST.md header (Version, Previous). Both 02-requirements.md files are too large to read whole, and I have no shell to diff them. So I matched every section heading of both files by line number. Every section between "Changes in this rework" and "Open questions" keeps v022's line count, except "Stated once" (+8 lines: the dip-form paragraph +6, each fixture expectation +1) and "Exceptions" (+9 lines: "Picture budget reached"). The other added text is the eleventh-pass note, one change-table row, the eleventh-pass "Open questions" table and readings (56) to (58). I then read both versions side by side for: the pass notes and change table (v023 lines 120 to 239); the payback rule, the dip-form paragraph, the restock paragraph and both fixtures with their tables (v023 700 to 999, v022 677 to 766 and 843 to 937); "Exceptions" from "AI pictures stopped" to the end, and "Kinds of number" in full (v023 1298 to 1412, v022 1290 to 1372); BR-010, BR-011, FR-003, FR-005, FR-023, FR-024, FR-025, NFR-006, NFR-007, RISK-020, VER-002, VER-005, VER-032 and VER-037 in both; and in v023 only, "Approval preconditions", FR-014, RISK-006, VER-024, the eleventh-pass "Open questions" table and readings (56) to (58). I searched both files for "dip sentence", "come back around month", "At about month", "By about month", "until the next month", "set-aside" and the Q-165, Q-169 and Q-170 ids. Other inputs: .discovery/_toolkit/roles/independent-challenger.md; the project CLAUDE.md; requirements-021.md in full; the F-063 entry and summary of reviews/design-011.md, because the candidate says it closes that finding. From .discovery/I-002/MANIFEST.md I read the Latest-handoff line, the Baselines rows for requirements/v022 and v023, the Questions rows Q-161 to Q-170, and the Invalidations and handoff rows of 2026-12-11 14:55 and 15:01. The dispatch summarised which parts changed. I used that summary only as a list of claims to check, and I checked it against the text. I did not open drafts/ or any author working notes. I have no shell, so I did not recompute the aggregate hash. The hash above appears in the dispatch, in the MANIFEST.md Baselines row for requirements/v023 and in the Latest-handoff line, and all three match.
Verdict: CHANGES_REQUESTED
Residual-risks: none named here. RISK-020's statement and treatment changed, so komy's acceptance of its v022 wording does not carry over (reading 58). "Approval preconditions" point 5 still lists the other risks that need acceptance.

## Summary
The reopen is small and mostly clean. One medium finding (F-082) is
an exception path that the reopen created but did not carry into two
nodes outside its impact set.

- **Only the stated parts changed.** The changed nodes are BR-010,
  BR-011, FR-003, FR-023 (statement, oracle, Source, and VER-037 added
  to Verification), FR-025, NFR-006, NFR-007, RISK-020, VER-002,
  VER-005, VER-032 and VER-037. The changed sections are the dip-form
  paragraph and the two fixture expectations, "Picture budget reached",
  and the payback row of "Kinds of number". The rest is new and
  additive: the pass note, one change-table row, the eleventh-pass
  questions table and readings (56) to (58). I compared FR-005,
  FR-024, the other "Kinds of number" rows, the other "Exceptions"
  bullets, both fixture tables and the restock paragraph word by word.
  They are unchanged. The unchanged nodes that mention the dip sentence
  (FR-002, FR-005, FR-020, BR-010's oracle) do not say which comes
  first, so the new order does not contradict them.
- **The new order is faithful to Q-165 (a).** The back-to-stay months
  come first, then the dip sentence, which names the dipping case when
  only one case dips. The two fixture lines follow this rule:
  - dip fixture: "Your setup money is back to stay in about 25 to 32
    months. In a good case, it may come back around month 18 ...";
  - ready-to-lay gap fixture: "... about 23 to 27 months, or not within
    3 years in a bad case. In a bad case, it may come back around month
    30 ...".

  These are carried into NFR-006, VER-002, VER-005, VER-032 and the
  "Kinds" row. The fixture tables are unchanged from v022, which pass
  021 re-worked. The good case is the only one that dips in the dip
  fixture, and the bad case is the only one in the ready-to-lay
  fixture, so the case names are right.
- **The picture changes are faithful to Q-169 and Q-170.** An
  unconfirmed plan's set-aside is released 7 days after the plan's
  start. The count runs through a harm pause, and visits do not move
  it. Room for a late confirmation is checked once, when the farmer
  confirms. The pause message drops "until the next month". RISK-020
  states the real pause lengths and that misuse can restart a pause.
  This closes design-011 F-063 for the picture budget: a start-based
  clock cannot be kept alive by visits.
- **The 7-day fixture (VER-037) adds up.** Budget 300, per-plan limit
  30, recorded 180.
  - A, B, C and D start: 210, 240, 270, 300. All pass, and 120 is set
    aside.
  - The fifth start: 180 + 120 + 30 = 330, so it is refused.
  - A confirms and its pictures cost 24: recorded 204, set aside 90,
    room 6, so new plans stay paused.
  - The 7 days end at 10:00 on 9 March and the release is due by
    11:00. Set aside 0, room 96, although B was opened on 5 and 8
    March and the harm pause is on.
  - F and G start after the pause ends: set aside 60, room 36.
  - B confirms: 204 + 60 + 30 = 294, so the check passes. Recorded 228,
    6 released, set aside 60, room 12.
  - C confirms: 228 + 60 + 30 = 318, so the check fails. C gets no
    pictures, then or later.
  - Recorded cost plus set-aside never goes above 300.

  The examples in BR-011 and FR-025 (310 refused; 280 after release)
  also add up.
- **One gap: a Confirm press during a harm pause (F-082).** FR-014 and
  VER-024 were left as they were. They say such a confirm keeps its
  confirm choice and its picture set-aside, and goes ahead at the
  resume. The new FR-025 rule says a press "turned away by a harm
  pause" does not count, and the 7-day release goes on. The candidate
  does not say how the two fit when the pause runs past day 7 of the
  plan. A tester would get conflicting expectations from VER-024 and
  VER-037.

Nothing new touches privacy.

## Findings

### F-082 - medium - A confirm made during a harm pause: FR-014 and VER-024 keep it and its picture set-aside, FR-025 does not count it, and nothing says when the one-time room check is made
- **Where.**
  - v023 02-requirements.md, FR-025 statement: "'Confirms' means the
    farmer's first Confirm press that is let through to step 2, not one
    turned away by a harm pause (analyst reading)". Also the release
    rule "keep running through any harm pause".
  - Reading (56) (b).
  - FR-014 statement (unchanged from v022): during the pause "a confirm
    shows a polite fixed message, makes no request and keeps the plan,
    its confirm choice and its set-aside amounts (FR-008, FR-025)".
    FR-014's example: "when A confirms, he sees the fixed message and
    both set-aside amounts stay", then the resume comes on 2 July.
    FR-014's oracle (5): "after the resume ... a waiting confirm makes
    its step 2 request".
  - VER-024 (unchanged): "a confirm during the pause keeps the picture
    set-aside amount".
  - VER-037's 7-day fixture, where nobody confirms during the harm
    pause.
- **Problem.**
  - Under FR-014, a press during a harm pause is not turned away. It is
    kept as a waiting confirm and goes through at the resume. So
    FR-025's definition does not say whether that kept press counts:
    - **At the press.** The farmer confirmed within 7 days, so his
      set-aside must not be released.
    - **At the resume.** The set-aside is released at day 7, and the
      one-time room check happens at the resume.
  - VER-024 tests that the set-aside is kept. On FR-014's own timeline
    (A confirms on or after 21 June, resume on 2 July), A's set-aside
    would be released under FR-025, which contradicts VER-024.
  - The reopen's impact set left out FR-014 and VER-024, although Q-170
    was asked about exactly the harm-pause case.
- **Why it matters.**
  - The builder and tester must guess a business rule: does a farmer
    who confirmed in time, but was held by komy's harm pause, keep his
    guaranteed pictures? They must also guess when his room check runs.
    Two acceptance checks (VER-024 and VER-037) would then expect
    different results for the same plan.
  - The stakes for the farmer are small, since pictures are for
    illustration only. But the gap sits in the very rule Q-170 decided.
  - It is also a likely place for a builder to re-open the F-063 hole
    by holding set-asides on a waiting confirm.
- **Requested change.**
  - Say in FR-025 (and reading 56 (b)) whether a confirm kept during a
    harm pause counts as confirming at the press, or only when it goes
    through at the resume. If only at the resume, say that the
    one-time room check is made then. Q-170's "keep counting regardless
    of a harm pause" points to the second, but komy should confirm it
    as an analyst reading.
  - Align FR-014's statement and example and VER-024's "keeps the
    picture set-aside amount" with that rule, for example "until its
    7-day release (FR-025)".
  - Add a case to the VER-037 7-day fixture. For example, a plan
    started on 2 March whose farmer presses Confirm on 7 March, during
    the harm pause, with its expected set-aside, release and pictures.

## Observations (not findings)
- **The restock wording (Q-165 (b)) is only partly carried.**
  - Only NFR-006's sample and FR-003's accepted forms use komy's
    deadline wording, "By about month X (counted from when your first
    birds arrive) ...".
  - "The restock line" and the "Kinds of number" restock row still give
    "At about month X ..." as the "proposed English wording from komy's
    answer". That was true of Q-163 but has been superseded by Q-165
    (b).
  - Reading (57) says so openly. Q-165 is non-blocking and is timed
    "with the wording list", and FR-003 accepts both forms. So no build
    or check fails, and I do not raise a finding.
  - The design's wording list should carry the (b) form. The next
    rework that touches "The restock line" should cite Q-165 (b) there.
- **The dip sentence when two or three cases dip.** It names no case,
  and R is the earliest first-reach month (reading 57). Pass 021's
  concern comes back in this form: R may be the good case's month and
  read as every case's. Q-165 (a) speaks only of one dipping case, and
  no fixture covers two dipping cases. Gate 4 should add one, and komy
  should see the unnamed form with the translator.
- **"Approval preconditions" was not updated.**
  - Point 4 does not list Q-165, Q-169 and Q-170. "No question proposed
    by the analyst is open" is still true.
  - Point 5 lists RISK-020 as "new, never accepted". MANIFEST.md records
    komy's acceptance of its v022 wording. The effect is right, since
    the new wording needs acceptance (reading 58), but the approval
    brief should say that the earlier acceptance was for v022 wording.
- **The Claude cap has the same revisit mechanism.**
  - Reading (56) (f) keeps the Claude step-2 set-aside until step 2 or
    deletion. Deletion comes 30 days after the last visit, so revisits
    still keep Claude set-asides alive with no time limit.
  - design-011 F-063 noted this and left it to RISK-006. RISK-006 does
    not name the revisit pattern.
  - This is outside Q-169's scope and unchanged from approved v022, so
    it is not a finding here. komy should know that the 7-day bound
    covers only the picture budget.
- **Readings komy should see.**
  - **56 (c), the release hour.** A confirm in the hour after day 7 can
    still be paid from the set-aside. That is slightly more generous
    than "within 7 days" and harmless.
  - **56 (d), "judged once".** This also bars new pictures at a remade
    step 2, which departs from Q-144's remake rule.
  - **56 (g), the late confirmer's line.** It reuses "could not be made
    now" though no retry follows.

  The candidate flags all three for komy.
- **Two findings share the number F-063.** design-011 F-063 is a
  design-gate finding. It is not this gate's F-063, which was fixed in
  pass 015.
- **This verdict approves nothing.** komy decides on the exact hash,
  as product-owner, sponsor and risk-owner. RISK-020's new wording needs
  his acceptance.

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
| F-006 | 001 | fixed | Still fixed. The new dip-sentence forms and the pause message join the Q-070 list. |
| F-007 | 001 | fixed | Not affected. |
| F-008 | 001 | fixed | Still fixed. Q-165, Q-169 and Q-170 are answered in MANIFEST.md, and no question is open. |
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
| F-054 | 015 | fixed | Still fixed. FR-003, VER-005 and VER-032 still name the same two-ended lines. |
| F-055 | 015 | fixed | Not affected. |
| F-056 | 015 | fixed | Still fixed. The fixtures' first-year lines are unchanged. |
| F-057 | 015 | fixed | Not affected. |
| F-058 | 015 | fixed | Not affected. |
| F-059 | 015 | fixed | Not affected. |
| F-060 | 015 | fixed | Not affected. |
| F-061 | 015 | fixed | Still fixed. The change table adds the eleventh pass, and RISK-020's change is said to void its earlier acceptance. |
| F-062 | 015 | fixed | Not affected. |
| F-063 | 015 | fixed | Not affected. This gate's F-063 is the "about X more" land finding, not design-011 F-063. |
| F-064 | 015 | fixed | Still fixed. FR-003 lists the dip and restock forms it accepts. |
| F-065 | 015 | fixed | Not affected. |
| F-066 | 015 | fixed | Not affected. |
| F-067 | 016 | fixed | Still fixed. Payback months stay back-to-stay months, now given first. |
| F-068 | 016 | fixed | Not affected. |
| F-069 | 016 | fixed | Not affected. |
| F-070 | 016 | fixed | Not affected. |
| F-071 | 016 | fixed | Still fixed. During a picture stop nothing is set aside, and a late confirm during a stop gets no pictures (FR-025). |
| F-072 | 016 | fixed | Not affected. |
| F-073 | 017 | fixed | Still fixed. The ready-to-lay bad case keeps the setup-loss line. |
| F-074 | 017 | fixed | Not affected. |
| F-075 | 017 | fixed | Not affected. |
| F-076 | 017 | fixed | Not affected. |
| F-077 | 018 | fixed | Not affected. |
| F-078 | 018 | fixed | Not affected. |
| F-079 | 019 | fixed | Not affected. |
| F-080 | 020 | fixed | Still fixed. The fixture tables are word for word as in v022. Only the expected lines were reordered and named, and they match the tables. |
| F-081 | 020 | fixed | Not affected. |
