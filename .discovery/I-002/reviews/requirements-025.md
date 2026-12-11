# Review - requirements pass 025

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: requirements
Pass: 025
Reviewer-role: independent-challenger
Fresh-context: yes
Candidate: baselines/requirements/v026
Candidate-hash: sha256:18ebe37a26c54b3a94bb2d859ed63db6f924f6ca21620acf99e66bd90a15478c
Inputs: .discovery/I-002/baselines/requirements/v026/ compared against v025, which pass 024 reviewed and komy approved. I compared the per-file SHA-256 tables of the v026 and v025 MANIFEST.md files. Only artifacts/02-requirements.md changed. The brief, the stakeholder map, the decisions and the evidence files are byte for byte as in v025. I have no shell to diff, so I matched every section and node heading of both 02-requirements.md files by line number:
- The preamble grows by the fourteenth-pass note (+18 lines).
- The change table grows by one row (+1).
- "Exceptions" grows by 8 lines: 6 in "Monthly Claude cap reached" and 2 in "Picture budget reached".
- "Approval preconditions" grows by 2 lines (point 4 names Q-174).
- "Open questions" grows by the fourteenth-pass table (+9).
- "Notes for the lead" grows by 37 lines: 4 in reading (56) (b), 2 in (59) (a), 3 in (61) and 28 for the new reading (64). The file ends at line 3750 in v026 and 3675 in v025, so these account for every added line.
- Every other section and every node from BR-001 to VER-038 keeps its v025 line count (offset 18, then 19, then 27, then 29, then 38).

I then read side by side, in v026 and v025, the following parts:
- "Exceptions" in full and "Approval preconditions" in full;
- BR-006, BR-011, FR-008, FR-014, FR-025, NFR-005 and NFR-007;
- RISK-006 and RISK-020;
- VER-008, VER-024 and VER-037;
- "Notes for the lead" from reading (56) to the end.

In v026 only I read the fourteenth-pass note, the change table and the fourteenth-pass "Open questions" table. I also read FR-023's statement and oracle, VER-035 and "Last visit" where they mention a harm pause. I searched v026 for "Q-174", "withdraw", "kept-then-noticed", "Kept Confirm", "during a harm pause", "counts when pressed" and "kept waiting for the resume". Every Q-174 or withdrawal hit is in a section or node named above. The other harm-pause hits are in unchanged text (FR-004, FR-023, VER-035, "Last visit") or in earlier pass notes.

Other inputs: .discovery/_toolkit/roles/independent-challenger.md; the project CLAUDE.md; requirements-024.md in full. From .discovery/I-002/MANIFEST.md I read:
- the Latest-handoff line;
- the Baselines rows for requirements v025 and v026;
- the Questions rows Q-170 to Q-174;
- the Risks rows, including RISK-006 and RISK-020, which komy accepted "as written in requirements v025";
- the Invalidations rows of 2026-12-11 14:55:20, 15:08:23, 15:15:42 and 17:17:26;
- the handoff rows from 15:27:06 to 17:22:21.

The dispatch summarised what the analyst changed. I used it only as a list of claims to check against the text. I did not open drafts/, the design files or any author working notes. I have no shell, so I did not recompute the aggregate hash. The hash above appears in the dispatch, in the MANIFEST.md Baselines row for requirements/v026 and in the Latest-handoff line, and all three match.
Verdict: PASS
Residual-risks: none named here. RISK-006 and RISK-020 are word for word as in v025, for which komy accepted both (MANIFEST.md Risks), so his acceptance should still match when `pex.sh` compares the wording. See the second observation on point 5.

## Summary
komy's Q-174 is written in faithfully and fits with Q-171 and Q-173. The
new kept-then-noticed fixture adds up, and nothing outside the reopen's
impact set changed. No earlier finding was open. No new finding. The
observations below are for the approval brief or Gate 4.

- **Faithful to Q-174** ("Confirm again: remake step 1 first, the farmer
  sees the corrected figures and confirms again; the kept money stays
  reserved for 7 days after the pause ends, then is released if not
  confirmed").
  - FR-014 says what triggers the rule: a Confirm kept during the
    pause, plus komy's recorded finding naming a table version that
    farmer's step 1 used. From that record on, the kept Confirm no
    longer counts.
  - After the resume, no request is made for it. At his first counted
    visit the step 1 is remade first, and he sees the corrected figures
    and must press Confirm again.
  - Both set-asides stay until 7 days after the resume, whatever his
    visits or the remade step 1 do. A new Confirm by then is paid from
    them. Otherwise they are released within 1 hour, and a later press
    is a confirmation after the release.
  - FR-008 and FR-025 each state this as "the second exception". BR-006
    and BR-011 carry it in their brackets, NFR-005 and NFR-007 in their
    measures, and "Exceptions" in both cap bullets. FR-008 (13), FR-014
    (2), (5), (6) and (10), and FR-025's oracle follow.
  - "Resume" for "the pause ends" is the same reading as Q-173 (reading
    61). Reading (64) (a) puts it to komy.
  - The granularity matches v025. The finding names a version, which is
    the same test that already decides the "figure since corrected"
    notice (Q-081 a). So withdrawn Confirms are exactly the kept Confirms
    on noticed results.
- **Consistent with Q-171 and Q-173.**
  - Q-171's "counts when pressed" stands, with "unless withdrawn" added
    in FR-014, FR-025's meaning of "confirms" and NFR-005's measure.
    FR-025 says the withdrawn press stops counting and his confirmation
    becomes his first press on the remade step 1. So the one-time
    picture judgment and the Claude room check apply cleanly after the
    release (reading 64 (c)).
  - Q-173's held result and Q-174's withdrawn Confirm share one date
    (resume + 7 days) and one release sweep. A held result whose version
    was replaced is removed and remade (Q-078 c) under the same date, so
    the two rules cannot disagree.
  - Reading (64) (a)'s claim holds: the date is always later than the
    plan's own day 7. The press was made during the pause, the plan
    started before it, and new plans cannot start during a harm pause.
  - Reading (64) (b) is right that a press after the record is not
    possible: v025 already blocks Confirm on a noticed result. So only
    presses kept before the record are withdrawn.
- **The kept-then-noticed fixture in VER-024 adds up.** It uses the
  held-result fixture's figures: cap 100, most costs 4 and 6, actual
  costs 3 and 5, picture budget 300, per-plan limit 30, 3 pictures
  costing 24. On 1 October, Claude recorded is 60 and pictures recorded
  is 150.
  - W starts on 2 October at 10:00. The checks give 70 and 180. Claude
    recorded 63, set aside 6; pictures set aside 30.
  - V starts at 10:30. The checks give 79 and 210. Claude recorded 66,
    set aside 12, room 22. Pictures set aside 60, room 90.
  - The harm report comes on 3 October. Both press on 4 October, inside
    their 7 days, and are kept.
  - The finding on 6 October names W's layer version L1. W is withdrawn;
    V, a broiler plan, is not.
  - On W's visit on 7 October there is no remake, and Confirm is not
    possible on the noticed result.
  - W's amounts are still kept at 11:00 on 9 October, past the plan's day
    7 (10:00 plus the 1-hour sweep). This is the Q-174 check.
  - Resume on 12 October at 09:00. V's step 2 and pictures are made, and
    nothing is made for W. Claude recorded 71, 1 released, set aside 6,
    room 23. Pictures recorded 174, 6 released, set aside 30, room 96.
  - Remake on 14 October: check 71 + 6 + 4 = 81, with the step 2 amount
    already counted, as FR-008 says for remakes. Claude recorded 74, set
    aside 6, room 20. No step 2 at that visit.
  - (a) W confirms on 16 October. Step 2 carries the corrected-figures
    notice. Claude recorded 79, set aside 0, room 21. Pictures recorded
    198, set aside 0, room 102.
  - (b) Variant: visits on 17 and 18 October, then release by 10:00 on 19
    October (resume 09:00 + 7 days + 1 hour). Claude room 26; picture
    room 126.
  - The press on 20 October is after the release. Claude check 74 + 0 +
    6 = 80, picture check 174 + 0 + 30 = 204. End: Claude recorded 79,
    pictures recorded 198, nothing set aside.
  - The highest totals are 81 and 210, within 100 and 300. The fixture
    covers the withdrawal, the release ignoring visits, payment from the
    kept amounts, and the after-release path with both checks.
- **Nothing outside the reopen changed.**
  - The ids changed are BR-006, BR-011, FR-008, FR-014, FR-025, NFR-005,
    NFR-007, VER-008, VER-024 and VER-037. All of them are in the
    Invalidations row of 2026-12-11 17:17:26, and the fourteenth-pass
    change-table row lists exactly these.
  - In BR-006 and BR-011 the only changes are the Q-174 bracket and the
    Q-174 source and review citation.
  - VER-008 and VER-037 change only by the pointer to the new fixture.
    The held-result fixture and the 7-day fixtures are word for word as
    in v025.
  - FR-014's example is unchanged. Farmer A's plan is a broiler plan that
    used no value found wrong, so Q-174 does not touch it.
  - FR-025's example and FR-008's example are unchanged.
  - Outside the ids, the changes are the "Exceptions" sentences,
    "Approval preconditions" point 4, the "Open questions" table, the
    preamble note, the change-table row, the bracketed fourteenth-pass
    notes in readings (56) (b), (59) (a) and (61), and reading (64).
  - RISK-006 and RISK-020 are word for word as in v025.
  - Pass 024's citation point on NFR-007's Source is taken up: it now
    names Q-173 and Q-174.
- **Reading (64) (f) on risk is sound.** The rule holds money longer
  only for plans with a kept press at the moment komy records a finding,
  and at most 7 days past the resume. No one can start a harm pause or a
  finding at will through the planner, so it cannot be used to hold the
  cap or the budget. Leaving RISK-006 and RISK-020 unchanged is right.

Nothing new touches privacy.

## Findings
None.

## Observations (not findings)
- **The record of this pass leaves out one changed section.**
  "Approval preconditions" point 4 gains two lines naming Q-174. The
  fourteenth-pass change-table row and the preamble note do not list it,
  but the thirteenth-pass row did list point 4 for Q-173. The change is
  correct; only the list of changed sections is short.
- **Point 5 no longer gives the current risk state.** MANIFEST.md
  records komy's acceptance of RISK-006 and RISK-020 "as written in
  requirements v025", after pass 024. Point 5 still says both "need
  komy's acceptance again for the wording frozen with these
  requirements". Both are unchanged in v026, so that acceptance should
  still match. The approval brief should give the current state rather
  than ask again. Whether to ask again is the lead's and komy's call;
  this review accepts no risk.
- **A rare picture case: a kept press whose picture check failed.**
  - The case: a farmer presses during a harm pause after his 7-day
    release. The Claude check passes, the picture check fails, and the
    press is kept with a Claude set-aside only. Then the finding
    withdraws it.
  - FR-025 settles it: the withdrawn press "stops counting". So his
    press on the remade step 1 is his confirmation, and the one-time
    picture check is made then.
  - But "Exceptions" and reading (64) (c) speak of "both set-asides"
    being kept and of "Confirm again" before the release being "paid
    from the kept amounts". Here there is no picture amount to pay
    from.
  - Gate 4 should test this case from FR-025's wording. komy may want
    to confirm that a withdrawn press also cancels a failed picture
    judgment.
- **What the withdrawn farmer is told.** FR-014 says he "must press
  Confirm again". He earlier saw the pause confirm message, which told
  him his press was kept. After the record he sees the "figure since
  corrected" notice. After the resume he sees the remade step 1 with
  the Confirm choice.
  - No fixed line says that his earlier Confirm no longer counts, or
    that his place is kept only until a date.
  - Reading (64) (d) notes that a farmer who does not visit before
    resume + 7 days loses the kept amounts. The same happens if a
    remake fails or does not fit.
  - A fixed line for this case belongs on the Q-070 list, with final
    words left to the translator and the lawyer.
- **Earlier observations still stand.** These are unchanged in this
  pass:
  - Short summaries omit the Q-173 and Q-174 exceptions but defer to
    the full rule: BR-006's oracle, FR-008 item (5) and FR-023's
    picture-stop bracket.
  - The pause message's fit for a harm pause is still open.
  - Readings (56) (h) and (59) (b) are not marked as replaced in place.
  - VER-008 cites "(Q-173)" for after-release presses.
  - The 01-stakeholders.md glossary is stale.
  - A typical-only dip still has no fixture.
  None of these blocks the decision.
- **This verdict approves nothing.** komy decides on the exact hash, as
  product-owner, sponsor and risk-owner. The readings in "Notes for the
  lead", reading (64) included, need his confirmation.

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
| F-006 | 001 | fixed | Still fixed. The fixed messages stay on the Q-070 list, with final words left to the translator and the lawyer; a line for the withdrawn farmer may join it (fourth observation). |
| F-007 | 001 | fixed | Not affected. |
| F-008 | 001 | fixed | Still fixed. Q-174 is answered in MANIFEST.md and written in, and no question is open. |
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
| F-061 | 015 | fixed | Still fixed. The change table adds the fourteenth pass and says "No RISK changes", which holds: RISK-006 and RISK-020 are word for word as in v025. Point 5's wording on them is out of date (second observation). |
| F-062 | 015 | fixed | Not affected. |
| F-063 | 015 | fixed | Not affected. This gate's F-063 is the "about X more" land finding, not design-011 F-063. |
| F-064 | 015 | fixed | Not affected. |
| F-065 | 015 | fixed | Not affected. |
| F-066 | 015 | fixed | Not affected. |
| F-067 | 016 | fixed | Not affected. |
| F-068 | 016 | fixed | Not affected. |
| F-069 | 016 | fixed | Not affected. This gate's F-069 is the loss-line finding, not design-012 F-069. |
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
| F-080 | 020 | fixed | Not affected. The money fixtures and their tables are outside this pass's changes. |
| F-081 | 020 | fixed | Not affected. |
| F-082 | 022 | fixed | Still fixed. Q-171's "counts when pressed" stands in FR-008, FR-014, FR-025 and VER-024, now with "unless withdrawn under FR-014" (Q-174). The VER-008, VER-037 and held-result fixtures are unchanged. |
| F-083 | 023 | fixed | Still fixed. Q-173's held-result rule and fixture are unchanged. The Q-174 rule uses the same date (resume + 7 days) and release sweep, so the two cannot part. |
| F-084 | 023 | fixed | Still fixed. FR-008's and FR-014's "What changed" openings now also name Q-174, and FR-008's Source cites it. |
