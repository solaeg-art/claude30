# Review - requirements pass 024

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: requirements
Pass: 024
Reviewer-role: independent-challenger
Fresh-context: yes
Candidate: baselines/requirements/v025
Candidate-hash: sha256:a7949f3b085e50c90341bfcee1a9cb0fd70f5c0de887cc0be408367abaacb18e
Inputs: .discovery/I-002/baselines/requirements/v025/ compared against v024, which pass 023 reviewed. I compared the per-file SHA-256 tables of the v025 and v024 MANIFEST.md files. Only artifacts/02-requirements.md changed. The brief, the stakeholder map, the decisions and the evidence files are byte for byte as in v024. I have no shell to diff, so I matched every section and node heading of both 02-requirements.md files by line number:
- The preamble grows by the thirteenth-pass note (+24 lines; the twelfth-pass note's sentence on FR-008, NFR-005 and VER-008 is corrected in place).
- The change table grows by one row (+1), "Exceptions" by 4 lines (two Q-173 sentences) and "Approval preconditions" by 1 (point 4 names Q-173).
- "Open questions" grows by the new thirteenth-pass table (+8).
- "Notes for the lead" grows by readings (61) to (63) and a closing sentence on the twelfth-pass impact-set note.
- Every other section and every node from BR-001 to VER-038 keeps its v024 line count (offset 25, then 29, then 30, then 38).

I then read side by side, in v025 and v024: the twelfth- and thirteenth-pass notes, the change table's last rows, "Exceptions" in full, "Approval preconditions" in full, BR-006, BR-011, FR-008, FR-014, FR-025, NFR-005, NFR-007, RISK-006, RISK-020, VER-008, VER-024, VER-037, reading (56) (c) to (h) and the impact-set note. In v025 only I read the thirteenth-pass "Open questions" table, readings (59) to (63), FR-023's statement, and BR-005 and FR-006 where they mention 7 days. I searched v025 for "Q-173", "from the resume", "from komy's resume", "early next month", "through any harm pause", "harm pause ran through", "pause message" and "7 days" or "7-day", and checked that every hit is in a section or node named above, apart from the unchanged FR-023, BR-005, FR-006 and FR-011 lines.

Other inputs: .discovery/_toolkit/roles/independent-challenger.md; the project CLAUDE.md; requirements-023.md in full. From .discovery/I-002/MANIFEST.md I read:
- the Latest-handoff line;
- the Baselines rows for v022 to v025;
- the Questions rows Q-169 to Q-173;
- the Risks rows, RISK-006 and RISK-020 included;
- the Invalidations rows of 2026-12-11 14:55:20, 15:08:23 and 15:15:42;
- the handoff rows from 14:55:20 to 15:27:06.

The dispatch summarised what the analyst changed. I used it only as a list of claims to check against the text. I did not open drafts/ or any author working notes. I have no shell, so I did not recompute the aggregate hash. The hash above appears in the dispatch, in the MANIFEST.md Baselines row for requirements/v025 and in the Latest-handoff line, and all three match.
Verdict: PASS
Residual-risks: none named here. As in pass 023, RISK-006 and RISK-020 changed after komy accepted their v022 wording, so both need his acceptance again for the frozen wording ("Approval preconditions" point 5). This pass did not change them: both are word for word as in v024.

## Summary
F-083 and F-084 are fixed. komy's Q-173 is written in faithfully and
consistently, the new held-result fixture adds up, and nothing outside
the reopen's impact set changed. No new finding. The observations below
are for the approval brief or Gate 4.

- **F-083 is closed, as komy chose (Q-173: "keeps both set-asides until
  the harm pause ends plus 7 days").**
  - FR-014's held-result sentence now says that a held step 1 result
    keeps both its step 2 set-aside and its picture set-aside through
    the pause and until 7 days after the resume. Its 7 days count from
    the resume, a remade step 1 does not move them, and both amounts
    are released no later than 1 hour after the date if the farmer has
    not confirmed.
  - FR-008 and FR-025 each state this as "the one exception" to the
    clock that counts from the plan's start.
  - BR-006 and BR-011 carry the exception in a bracket, NFR-005 and
    NFR-007 in their measures, and "Exceptions" in both cap bullets.
  - The oracles follow: FR-008 item (13), FR-014 item (6) and FR-025.
    VER-024 has the fixture, and VER-008 and VER-037 point to it.
  - The two set-asides cannot part, since both rules count from the
    resume. "Through any harm pause" no longer appears anywhere without
    the exception beside it, except in summaries that defer to FR-008
    or FR-025 (see the observations).
- **Reading (61) is sound.**
  - "Harm pause ends" is read as komy's resume, with the same 1-hour
    release sweep. That is a reading for komy to confirm.
  - Its claim that the new date is always later than the plan's own
    day 7 holds. The plan starts no later than the held request, which
    was already running at the harm report, and the resume comes after
    the report.
- **Reading (62) on risk is sound.** New plans are stopped for the whole
  harm pause, so keeping a held result's set-asides through the pause
  cannot extend a misuse pause. After the resume the hold is at most
  7 days, the same bound RISK-006 and RISK-020 state. Leaving both risks
  unchanged is therefore right, and their need for re-acceptance stands
  as before.
- **F-084 is closed.**
  - FR-008 and FR-014 now open with "What changed", naming the v014
    changes and the post-v022 rules: Q-171, Q-172 and Q-173, plus FR-008's
    analyst readings 59 (b) and (d).
  - FR-008's Source now says only the v014 rules' readings were
    confirmed at v012, and names readings 59 (b) and (d) as not yet
    confirmed.
  - FR-014's closing sentence names Q-171 and Q-173.
  - Two further unconfirmed readings sit unlabelled inside these nodes
    (first observation). They are listed in "Notes for the lead", which
    "Approval preconditions" point 6 puts to komy, so I raise no
    finding.
- **The held-result fixture in VER-024 adds up.** Claude cap 100, most
  costs 4 and 6, actual costs 3 and 5, recorded 67. Picture budget 300,
  per-plan limit 30, 3 pictures cost 24, recorded 180.
  - M starts on 1 September at 10:00. The checks give 77 and 210.
    Claude recorded 70, set aside 6; pictures set aside 30.
  - By 11:00 on 8 September M is released. Claude room 30; picture
    room 120.
  - K starts on 8 September at 12:00. The checks give 80 and 210.
    Claude recorded 73, set aside 6; pictures set aside 30.
  - L starts at 12:05. The checks give 89 and 240. Claude recorded 76,
    set aside 12; pictures set aside 60.
  - H starts on 9 September at 09:59. The checks give 98 and 270. The
    harm report comes at 10:00, and H's step 1 is held at a cost of 3.
    Claude recorded 79, set aside 18, room 3. Pictures set aside 90,
    room 30.
  - M presses on 10 September and fails, 79 + 18 + 6 = 103. The press is
    not kept, and no picture check is made. This follows FR-014 and
    FR-025.
  - K presses on 11 September, inside its 7 days, so its money is kept.
  - L is released by 13:05 on 15 September (its 7 days end at 12:05).
    Claude set aside 12, room 9. Pictures set aside 60, room 60.
  - H is still kept at 10:59 on 16 September. This is the Q-173 check.
  - L presses on 17 September and passes, 79 + 12 + 6 = 97. Claude set
    aside 18, room 3. The picture check passes, 180 + 60 + 30 = 270.
    Pictures set aside 90, room 30.
  - Resume on 20 September at 09:00. H's date becomes 27 September at
    09:00. K and L get their step 2 and pictures. Claude recorded 89,
    set aside 6, room 5. Pictures recorded 228, set aside 30, room 42.
  - M presses on 21 September and fails, 89 + 6 + 6 = 101.
  - H confirms on 25 September. Claude recorded 94, set aside 0, room 6.
    Pictures recorded 252, set aside 0, room 48.
  - M presses on 28 September. The Claude check passes, 94 + 0 + 6 =
    100. Then M's first picture check passes, 252 + 0 + 30 = 282.
    Claude recorded 99; pictures recorded 276.
  - Variant: if H had not confirmed, both amounts would be released by
    10:00 on 27 September. Claude room 11; picture room 72.
  - The highest totals are exactly 100 (M on 28 September) and 300
    (start of the month). Neither limit is passed. The fixture also
    covers pass 023's first observation: a press during a harm pause
    after the release, one failing (M) and one passing (L).
- **Nothing outside the reopen changed.**
  - The ids changed in this pass are BR-006, BR-011, FR-008, FR-014,
    FR-025, NFR-005, NFR-007, VER-008, VER-024 and VER-037. All of them
    are in the Invalidations rows of 2026-12-11 14:55:20, 15:08:23 and
    15:15:42, and the thirteenth-pass change-table row lists exactly
    these.
  - In BR-006 and BR-011 the only changes are the Q-173 bracket and the
    Q-173 source.
  - Outside the ids, the changes are the "Exceptions" sentences,
    "Approval preconditions" point 4, the "Open questions" table, the
    preamble notes and the new readings.
  - RISK-006 and RISK-020 are word for word as in v024, so their
    acceptance state is unchanged. The other changed nodes differ only
    where the thirteenth-pass row says.
  - Other review observations taken up:
    - VER-008's title now names the 7-day release.
    - The shared pause message and the late confirmer's message now add
      "... early next month", so the advice stays true when a pause
      lasts to the month change.
    - The twelfth-pass sentence on FR-008, NFR-005 and VER-008 is
      corrected in place, and so is the impact-set note.
    - The noticed-result case is put to komy as a consequence in
      reading (62).

Nothing new touches privacy.

## Findings
None.

## Observations (not findings)
- **Two unconfirmed readings are still unlabelled in FR-008 and
  FR-014.**
  - FR-008 says "The other rules are those of v014, whose readings were
    confirmed at the v012 approval", and reading (63) says that "the
    readings in FR-008 not yet confirmed by komy are 59 (b) and (d)".
    FR-008 also carries two other new readings:
    - the 1-hour release bound for the Claude set-aside (reading 59
      (a); FR-025 and NFR-007 label the same bound "analyst proposal");
    - the remade-step-1 rule "once that amount is released at 7 days,
      it is set aside again only at a confirmation whose room check
      passes" (reading 59 (e)).
  - FR-014 says "The other rules are those of v014", yet it carries
    reading 59 (c) ("a press that fails FR-008's check is not kept") and
    reading (61)'s 1-hour sweep.
  - All of these are in "Notes for the lead", which point 6 puts to
    komy, so no decision is lost. The approval brief should list them
    with 59 (b) and (d), and the node wording could be aligned at the
    next change.
- **Short summaries that omit the held-result exception.** Each defers
  to the full rule:
  - BR-006's oracle ("As in FR-008, NFR-005 and VER-008 ... the step 2
    set-aside of a plan not confirmed 7 days after its start is
    released");
  - FR-008 oracle item (5), which item (13) completes;
  - FR-023's bracket on plans started before a picture stop ("released
    as FR-025 says (... or 7 days after the plan's start ...)").

  The full rule and the fixture are explicit, so a tester cannot go
  wrong. Gate 4 should build from FR-008 (13), FR-014 (6), FR-025 and
  VER-024.
- **Edge cases reading (61) leaves to komy.** A held result that is
  removed at the resume and waits for a remake during a second harm
  pause can still lose its set-asides. The reading says so and leaves
  it. A remade step 1 that is itself held by a later harm report, on a
  plan whose set-asides were already released, has nothing to keep, so
  its farmer becomes a late confirmer. These are rare. Gate 4 can add a
  made-up check, and komy should see the first case with the
  noticed-result consequence in reading (62).
- **The harm-pause message.** FR-014 shows "the pause message" to a
  new-plan submit and to a held step 1 farmer. If this is the shared
  cap message, its new advice "please try again early next month" may
  not hold for a harm pause, which a month change does not end. Its
  opening "New plans are paused for now" also fits a held farmer
  poorly. These are wordings on the Q-070 list, with final words left
  to the translator and the lawyer. That list should say whether the
  harm pause has its own message.
- **Earlier readings not marked in place.** Reading (63) says its
  wordings replace those quoted in readings (56) (h) and (59) (b), but
  those two readings are not marked as replaced where they stand,
  unlike (56) (f) and (57). A reader of the notes alone could take the
  old wording as current.
- **Small citation points.**
  - VER-008 cites "(Q-173)" for the after-release presses, which are
    Q-171 and Q-172 cases. The held result is the Q-173 case.
  - NFR-007's Source still lists only Q-135, Q-139, Q-169 and Q-170,
    though its measure now cites Q-173.
- **The 01-stakeholders.md glossary is still stale** ("Monthly cap ...
  pauses until next month"). The file is unchanged, and 02-requirements.md
  governs, as pass 023 noted.
- **A typical-only dip still has no fixture.** Reading (57) leaves it
  to Gate 4.
- **This verdict approves nothing.** komy decides on the exact hash, as
  product-owner, sponsor and risk-owner. RISK-006 and RISK-020 need his
  acceptance again, and readings (59) to (63) need his confirmation.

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
| F-006 | 001 | fixed | Still fixed. The changed pause message and late-confirmer message stay on the Q-070 list, with final words left to the translator and the lawyer. |
| F-007 | 001 | fixed | Not affected. |
| F-008 | 001 | fixed | Still fixed. Q-173 is answered in MANIFEST.md and written in, and no question is open. |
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
| F-061 | 015 | fixed | Still fixed. The change table adds the thirteenth pass. RISK-006 and RISK-020 are unchanged since v024, and point 5 still names both as needing acceptance again. |
| F-062 | 015 | fixed | Not affected. |
| F-063 | 015 | fixed | Not affected. This gate's F-063 is the "about X more" land finding, not design-011 F-063. |
| F-064 | 015 | fixed | Not affected. |
| F-065 | 015 | fixed | Not affected. |
| F-066 | 015 | fixed | Not affected. |
| F-067 | 016 | fixed | Not affected. |
| F-068 | 016 | fixed | Not affected. |
| F-069 | 016 | fixed | Not affected. |
| F-070 | 016 | fixed | Not affected. |
| F-071 | 016 | fixed | Still fixed. FR-025's picture-stop paragraph is unchanged. |
| F-072 | 016 | fixed | Not affected. |
| F-073 | 017 | fixed | Not affected. |
| F-074 | 017 | fixed | Not affected. |
| F-075 | 017 | fixed | Not affected. |
| F-076 | 017 | fixed | Not affected. |
| F-077 | 018 | fixed | Not affected. |
| F-078 | 018 | fixed | Not affected. |
| F-079 | 019 | fixed | Not affected. |
| F-080 | 020 | fixed | Not affected. The fixtures and their tables are outside this pass's changes. |
| F-081 | 020 | fixed | Not affected. |
| F-082 | 022 | fixed | Still fixed. Q-171's "counts when pressed" stands in FR-008, FR-014, FR-025 and VER-024. The held-result fixture adds after-release pause presses, one failing (M) and one passing (L). |
| F-083 | 023 | fixed | komy's Q-173 is written into FR-014, FR-008, FR-025, BR-006, BR-011, NFR-005, NFR-007 and "Exceptions". Both set-asides of a held step 1 result are kept until 7 days after the resume, counted from the resume, and released within 1 hour after that if he has not confirmed. FR-014's "keeps" now agrees with the release rule. VER-024's held-result fixture has the expected set-aside, release and step 2, and it adds up. |
| F-084 | 023 | fixed | FR-008 and FR-014 open with "What changed", naming Q-171, Q-172 and Q-173 and FR-008's readings 59 (b) and (d). FR-008's Source no longer claims the whole node was confirmed at v012. Two further readings still sit unlabelled in the nodes; they are listed in "Notes for the lead" (first observation). |
