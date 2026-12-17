# Review - requirements pass 016

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: requirements
Pass: 016
Reviewer-role: independent-challenger
Fresh-context: yes
Candidate: baselines/requirements/v017
Candidate-hash: sha256:2f59ae4983869be1596ce7f0ce686c617befa0d878082047646d9d71410801dd
Inputs: .discovery/I-002/baselines/requirements/v017/. I read its MANIFEST.md and all of 02-requirements.md. I read 00-brief.md lines 1 to 160, 300 to 320, 540 to 555 and 800 to 840 (header, "What changed", "Where komy chose differently", the constraints and conflicts lines the last pass flagged, the assumptions and "Limits of this rework"). I read 01-stakeholders.md lines 14 to 101 and line 122 (stakeholder map, decision rights, and the glossary rows the last pass flagged). I spot-checked evidence SRC-061 for the bad-batch, break-even and "bad / typical / good" figures the candidate quotes. Other inputs: .discovery/_toolkit/roles/independent-challenger.md; the project CLAUDE.md; requirements-015.md in full. For F-001 to F-053 I relied on the closure tables of passes 012 to 015. I rechecked them only where v017 changed the text they concern. From .discovery/I-002/MANIFEST.md I read the Status line, the Baselines rows for requirements v016 and v017, the Questions rows Q-140 and Q-148 to Q-156, the Assumptions rows A-004 to A-006, the Risks table and the Transition log row 2026-12-11T10:18:50Z. The dispatch includes the lead's summary of what changed (Q-148 to Q-156, A-004 to A-006, and the note that Q-152 was komy's choice against the recommendation). I used it only to find places to check. I did not rely on it. I did not open drafts/ or any author working notes. I have no shell, so I did not recompute the aggregate hash. The hash above is the MANIFEST.md Baselines row for requirements/v017, the Status line and the dispatch's hash. All three match.
Verdict: CHANGES_REQUESTED
Residual-risks: none named here; "Approval preconditions" point 5 correctly lists the 20 risks that need the risk-owner's acceptance

## Summary
The rework writes komy's nine answers (Q-148 to Q-156) into the
requirements faithfully. Each one is traced in the "Answered in the third
and fourth passes" table and checked by a named VER. Every earlier finding
F-054 to F-066 is closed (see the closure table).

**Q-152 ("send anyway") is recorded honestly. It is not reversed and not
softened.** I checked these places:
- MANIFEST.md Q-152;
- the brief's table of answers against the recommendation;
- "How Q-140, Q-152 and Q-153 fit together";
- LP-P4, LP-P8, BR-009, BR-012, FR-026 and VER-028;
- RISK-017 (likelihood high, impact high);
- "Approval preconditions" point 5;
- the stakeholder and decision-rights rows.

Each place says plainly that komy chose it against the recommended "no AI
pictures until the terms and exception are in place". Each says he was told
it is a serious legal risk, and that the lawyer's view must still be
obtained in writing but does not stop the sending. Point 5 also requires his
acceptance of RISK-017 to be given knowingly, for that wording, and put to
him on its own. That is the right way to handle it.

Two medium findings remain. Each would force the building team to guess, or
gives komy a risk wording that the rules do not fully back:
- **F-067:** Two rules disagree about how "about X more" money and payback
  are shown. One says three cases, the other a two-ended range. The checks
  (oracles) follow both rules, so they contradict each other.
- **F-068:** The only time limit on sending against the lawyer's advice is
  the Q-153 stop. That stop depends on a "lawyer-checked exception", which
  is not defined as one the lawyer found adequate. So RISK-017's "at most
  until 3 months after launch" rests on a reading no requirement states.

Four low findings follow (F-069 to F-072).

## Findings

### F-067 - medium - "About X more" money and the payback line are both "three cases" and "a two-ended range"; the oracles contradict each other
- **Where:** "How money ranges are built" (first paragraph lists "payback
  and 'about X more'" among figures "shown as a bad, a typical and a good
  case"); BR-010 statement and oracle ("every derived figure appears as
  bad, typical and good cases"); FR-002 (c) and VER-002 ("setup money back
  ... as bad, typical and good cases"); against "How much fits" ("about X
  more" for money runs from low end minus budget to high end minus budget;
  "up to about KES N more"); FR-002's example ("up to about KES 30,000
  more"); FR-003 (the "up to about KES N more" exception; "the payback line
  ... is a range of months"); "The first-year figure and when the setup
  money comes back" (one range "from the good case's months to the bad
  case's"); FR-005 oracle; VER-032 ("apart from ... 'up to about KES N
  more'"); "Notes for the lead" readings (C) and (23).
- **Problem:**
  - **"About X more" for money.** It is defined three different ways:
    - a derived figure that must show three cases (BR-010, "How money
      ranges are built");
    - a two-ended range built from the good-case and bad-case money
      needed ("How much fits");
    - a single figure "up to about KES N more", allowed only as an
      exception (FR-003).

    A build that shows FR-002's own example line fails BR-010's oracle and
    VER-002. A build that shows three cases fails FR-003's exception, and
    the "up to" form no longer arises.
  - **Payback.** VER-002 and FR-002 (c) require "setup money back" as
    three cases. The payback section and reading (23) define a single
    range of months, from the good case to the bad case, with a special
    "not within 3 years in a bad case" form.
  - **Undefined starting points.**
    - It is not said when the payback months start counting. The
      first-year figure counts from the arrival of the first birds, but
      payback has no stated start.
    - It is not said whether a mixed plan shows payback per type, for the
      total, or both. FR-005 shows "each type's figures and the totals".
- **Why it matters:** A tester cannot satisfy every oracle at once. The
  builder would have to choose how two farmer-facing money lines are shown.
  One of them is the line a farmer reads when deciding whether to borrow
  more.
- **Requested change:** Say once, in "How money ranges are built", which
  derived figures are exceptions to the three-case display ("about X more"
  for money and payback), and how each is shown instead. Then align BR-010,
  FR-002 (c), FR-005, FR-020, VER-002, VER-005 and VER-032 with that rule.
  State the payback start point and the mixed-plan payback. Put both to
  komy as readings.

### F-068 - medium - The Q-153 stop, which is the only limit on sending against the lawyer's advice, depends on a "lawyer-checked exception" that is not required to be one the lawyer found adequate
- **Where:** "How Q-140, Q-152 and Q-153 fit together" point 3 ("If the
  lawyer's view is against the sending, the third step, a lawyer-checked
  exception, may never be done, and then the stop holds; so going ahead
  against the lawyer's advice lasts at most until 3 months after launch");
  LP-P8 "After launch"; BR-012 statement and oracle ("either the three
  steps are recorded or no picture request reaches the company"); FR-023;
  VER-028 (after launch, "all recorded"); VER-038; RISK-017 Statement,
  Treatment and Residual.
- **Problem:**
  - The stop lifts once "the picture company's keeping terms, accepted
    terms and lawyer-checked exception are all recorded". Nothing says the
    lawyer's check must find the exception adequate.
  - A record of an exception the lawyer checked and found wanting is still
    a "lawyer-checked exception" on a literal reading. That is the same gap
    F-059 found in LP-P8 before Q-152.
  - Under Q-152 the lawyer may already have advised against the sending.
    So this is the case most likely to arise.
  - The candidate's own conclusion ("the stop then holds") depends on the
    stricter reading. That reading is not stated as a rule, and it is not
    listed among the readings for komy.
  - RISK-017's wording tells komy the exposure lasts "at most until 3
    months after launch". komy must accept RISK-017 for exactly that
    wording (point 5). He would be accepting a time limit the requirements
    do not secure.
- **Why it matters:** This is farmer privacy. Real farm details could keep
  going, against legal advice, to a company with unknown keeping, with no
  end date. The Q-153 limit komy chose would not stop it.
- **Requested change:** Either:
  - state that the third step counts as done only when the Kenyan lawyer's
    written check finds the exception adequate for the sending (an analyst
    reading of Q-153's "privacy steps done", listed for komy); or
  - put that to komy as a short question.

  Then align LP-P8, BR-012, FR-023, VER-028, VER-038 and RISK-017. If the
  stricter reading is not adopted, correct RISK-017's "at most until 3
  months after launch" so the wording komy accepts is true.

### F-069 - low - The "You could lose money" line fires on a first-year figure that is negative only because setup is not yet recovered, and its proposed wording then misstates the case
- **Where:** "How money ranges are built" point 1 ("Whenever a case shown
  goes below zero ... 'You could lose money: in a bad case this farm costs
  more than it earns.'"); "The first-year figure and when the setup money
  comes back"; FR-002 (c); FR-005 (c); FR-020; NFR-006.
- **Problem:**
  - The first-year figure subtracts the whole setup cost (Q-150). For
    layers, the evidence has about 5 months of rearing before any eggs
    (SRC-061). So that figure will often be below zero in every case, the
    good case included.
  - The rule then puts the loss line beside it on most plans, including
    plans whose monthly profit is positive in all three cases.
  - The proposed words "in a bad case" are then false, because every case
    is negative.
  - The farmer is told "this farm costs more than it earns" when the
    figure only means he has not yet earned back his setup money. That is
    the payback line's job.
- **Why it matters:** A loss line that appears on almost every plan teaches
  farmers to ignore it. Q-148's loss line is meant to protect against
  exactly that kind of misreading (A-004, RISK-016).
- **Requested change:** Say which figures the loss line applies to, and
  how it reads when a figure is negative because setup is not yet
  recovered, as opposed to a running loss. For example, a separate fixed
  line pointing to the payback line. Make sure the proposed wording is true
  in every case it is shown. Add an NFR-006 good text and a VER-005 fixture
  for a plan with positive monthly profit and a negative first-year figure.

### F-070 - low - A cut plan can be for fewer than 20 birds of a type, which BR-014 says no plan is
- **Where:** BR-014 ("Each type is planned for 20 to 5,000 birds (Q-154)");
  "How much fits" case 2 and its boundary (judged against "the smallest
  house the tables allow"); FR-015; FR-002's example (the money cut);
  Exceptions "Very small or very large bird numbers".
- **Problem:** Q-154 limits what the farmer may type. The same-share cut
  and the money cut can still produce fewer than 20 birds of a type, for
  example 25 kienyeji asked with 60 per cent fitting gives 15. Case 2
  remains when every type is at or above its smallest house. Nothing says
  the smallest house holds at least 20 birds, or what happens when a cut
  goes below 20. BR-014 says no plan is below 20.
- **Requested change:** State whether a cut plan below 20 birds of a type
  is allowed (and fix BR-014's wording), or whether it falls to the
  FR-019 case. Add a fixture to VER-025.

### F-071 - low - While AI pictures are stopped (Q-153), it is not said whether new plans still set aside picture money
- **Where:** FR-023 "While pictures are stopped" ("set-aside amounts stay
  as FR-025 says"); FR-025; BR-011; RISK-020; Exceptions "AI pictures
  stopped".
- **Problem:**
  - FR-025 starts a new step 1 plan only if the picture budget can set
    aside the per-plan limit.
  - During a stop, no picture can be made. That stop may last
    indefinitely if the lawyer advised against the sending (F-068).
  - The candidate does not say whether new plans still need, and still
    take, a picture set-aside. Nor does it say whether plans held over
    from before the stop keep theirs.
  - If they do, picture money is tied up across months for pictures that
    cannot be made. A full picture budget then stops new plans, text
    included (RISK-020), with no picture spent at all.
- **Requested change:** State the picture budget gate and the set-aside
  rule while pictures are stopped. Give the analyst reading for komy, and
  add the case to VER-035 or VER-037.

### F-072 - low - Stale and incomplete lines in the stakeholder map and the brief
- **Where:** `01-stakeholders.md` glossary row "Launch precondition";
  `01-stakeholders.md` stakeholder rows "Farmers in Kenya" and "Kenyan
  authorities"; `00-brief.md` "Where komy chose differently", row Q-136, and
  line 309.
- **Problem:**
  - **Glossary row "Launch precondition".** It still says "listed as
    LP-P3 to LP-P9 ... with LP-P10 ... only if komy chooses it". komy
    chose it (Q-155), and LP-P10 is now a launch precondition.
  - **Stakeholder rows and brief row Q-136.** They describe the exposure
    to the picture company as running "from launch" until komy's date.
    RISK-017 and PQ-157 say it may start earlier, on the hosted test copy
    where strangers type real answers, once komy's acceptance and the
    lawyer's view are recorded. The farmer-facing stakeholder row
    therefore understates the exposure.
- **Requested change:** Make a wording-only update. Otherwise, have the
  approval brief state that RISK-017 governs the exposure period.

## Observations (not findings)
- **PQ-157 and PQ-158 being non-blocking is acceptable.** Both are due
  before design approval. The hosted test copy cannot send pictures until
  the building team has built them after design approval, and LP-P10's
  outcome matters only before launch. If PQ-157 is answered (a), RISK-017's
  wording changes and komy's acceptance would need to be given again for
  the new wording. The approval brief should say so.
- **Q-151's "all sources" for money and bird results** puts seller claims
  (for example the 150 to 280 eggs for kienyeji) into the good case without
  a written reason. That follows option (a) as offered (PQ-151 text, kept
  word for word), and reading (25) is faithful to it. It is komy's choice.
  The bad case and A-005's residual in RISK-016 cover it honestly.
- **LP-P10's "about 5 farmers"** is komy's wording. Gate 4 should fix a
  minimum number and the language each farmer read, so that VER-028 can be
  checked without judgement.
- **The consequence shown for Q-151** (the safer 3 layers per square metre
  makes houses and costs larger) is a good addition for komy's approval
  brief.
- **Decisions and older evidence** (DEC-001, 003, 011, 015 and 016; SRC-001
  to SRC-060, SRC-062 to SRC-064) are carried as before. I did not re-read
  them.
- **This verdict approves nothing.** komy decides on the exact hash, as
  product-owner and, for the 20 risks in point 5 (RISK-017 on its own), as
  risk-owner.

## Closure of earlier findings
> One row per finding from every earlier pass. Closure is exactly one of fixed,
> withdrawn, disputed (the note answers the author's reason) or accepted-risk
> (the note cites the RISK-NNN a human accepted with pex.sh risk accept).

| Finding | Pass | Closure | Note |
| --- | --- | --- | --- |
| F-001 | 001 | fixed | Still fixed. FR-011 keeps every earlier notice item. |
| F-002 | 001 | fixed | Not affected. An FR-009 refusal, including the new bird-number lines, stores no answers. |
| F-003 | 001 | fixed | Still fixed. Deep litter only, also for several houses per type (BR-014). |
| F-004 | 001 | fixed | Not affected. |
| F-005 | 001 | fixed | Not affected. |
| F-006 | 001 | fixed | Still fixed. The loss line, the two Q-156 lines and the FR-009 range line join the Q-070 list in both languages (VER-017). |
| F-007 | 001 | fixed | Not affected. |
| F-008 | 001 | fixed | Still fixed. MANIFEST.md Status shows only non-blocking questions open. Q-148 to Q-156 are answered; Q-147, PQ-157 and PQ-158 are non-blocking. |
| F-009 | 001 | fixed | Still fixed. |
| F-010 | 001 | fixed | Not affected. |
| F-011 | 001 | fixed | Not affected. |
| F-012 | 001 | fixed | Still fixed. FR-009 refusals, including bird numbers outside 20 to 5,000, make no AI or picture request. |
| F-013 | 001 | fixed | Not affected. |
| F-014 | 001 | fixed | Not affected. |
| F-015 | 002 | fixed | Not affected. |
| F-016 | 002 | fixed | Not affected. |
| F-017 | 002 | fixed | Still fixed. How derived numbers are built is now defined (F-054 fixed). The remaining display conflict is F-067. |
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
| F-030 | 007 | fixed | Still fixed. FR-008 is unchanged. |
| F-031 | 007 | fixed | Still fixed. |
| F-032 | 007 | fixed | Still fixed. The brief now says 02-requirements.md governs. |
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
| F-045 | 013 | fixed | Still fixed. Length, width and budget are still never refused for size. Bird numbers are limited by komy's Q-154, not by an analyst line. |
| F-046 | 013 | fixed | Not affected. |
| F-047 | 013 | fixed | Not affected. |
| F-048 | 013 | fixed | Still fixed. VER-001 adds the 20 and 5,000 limits. |
| F-049 | 013 | fixed | Still fixed. The FR-009 fixtures now run (1) to (13) without a gap. |
| F-050 | 013 | fixed | Not affected. |
| F-051 | 014 | withdrawn | Lapsed, as recorded in pass 015. |
| F-052 | 014 | withdrawn | Lapsed, as recorded in pass 015. |
| F-053 | 014 | fixed | Not affected. |
| F-054 | 015 | fixed | Q-148 answered and written in: the three-case rule, the bad case using high costs, low prices and poor results, the "You could lose money" line, no derived number without a source (FR-020, FR-021), and loss fixtures in VER-002, VER-005, VER-032 and VER-033. The display conflict for "about X more" and payback is new finding F-067. |
| F-055 | 015 | fixed | Q-149 answered: "enough" is judged at the high end. "How much fits", FR-002's example (275 layers, up to about KES 30,000 more), FR-015, FR-019, VER-025 and VER-031 are aligned. |
| F-056 | 015 | fixed | Q-150 answered: the first-year figure is after setup, a payback line is added, and every profit label says what is taken away (VER-002, VER-005). See F-069 for the loss line on that figure. |
| F-057 | 015 | fixed | Q-151 answered. FR-017 records confidence, full page or excerpt, and seller or not. The safer number applies for density, warmth and air, with komy's written reason for a seller-only or excerpt-only value. VER-016 checks the known disagreements first. Reading (25) matches the option as offered. |
| F-058 | 015 | fixed | FR-024 says the farmer's browser never contacts the picture company and the planner serves the pictures. VER-036 adds a browser outbound-request test that covers the printable form. |
| F-059 | 015 | fixed | Both questions were put and answered (Q-152 against the recommendation, Q-153 as recommended) and written into LP-P8, FR-026 and RISK-017. Q-152 is recorded honestly with its risk. The meaning of "lawyer-checked" for the stop is new finding F-068. |
| F-060 | 015 | fixed | Q-154 answered: 20 to 5,000 per type, and several houses when one of the largest size cannot hold the birds. BR-014, FR-022, VER-034 and the large-flock fixture are aligned. The cut below 20 is new finding F-070. |
| F-061 | 015 | fixed | The change table is corrected. The candidate states that earlier acceptances do not carry over. Point 5 lists all 20 risks: 5 new, 13 changed, and 2 restored word for word, which stand only if pex.sh finds them unchanged. MANIFEST.md Risks shows acceptances hashed per wording. |
| F-062 | 015 | fixed | A-004 to A-006 are recorded in MANIFEST.md. The read-through is a launch precondition (LP-P10, Q-155). The strong warnings are set by komy (Q-156). What happens on a misreading is PQ-158, non-blocking and due before design. |
| F-063 | 015 | fixed | Land X is defined as land area including the other places, or the side needed. The FR-015 example is corrected (14 m by 12 m to 14 m by 16 m: 4 m longer, 56 square metres). It is listed as reading (14). |
| F-064 | 015 | fixed | FR-003 names the only two single money figures. NFR-006 has both as good texts and a single exact price as a bad text. FR-003's exception is now one side of F-067's conflict, not a gap. |
| F-065 | 015 | fixed | FR-022 always marks the farmer's land outline. VER-031 and VER-034 check the houses running past it. |
| F-066 | 015 | fixed | The brief header and "Limits" are corrected. The glossary rows "Approximate label" and "Brooding corner" are corrected. The tables of answers against or without a recommendation are complete, with the status of Q-006, Q-030, Q-075 and Q-117. One stale line in the glossary row "Launch precondition" is now F-072. |
