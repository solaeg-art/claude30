# Requirements

> Author: business analyst. Every graph node is a level-two heading with its
> machine fields on the lines directly below it (no blank line in between).
> `Links` and `Verification` take comma-separated exact ids. Prose mentions do
> not create edges.
>
> Status: **rework after komy reopened Gate 1 on 2026-12-11** (MANIFEST.md
> Invalidations row 2026-12-11T07:57:47Z, receipt user-turn:2026-12-11/Yes,
> reopen; requirements v014, design v009, delivery v006 and handoff v032
> invalidated; impact set OUTCOME-001, BR-002, BR-003, FR-001, FR-009,
> FR-015, CON-003, CON-005, VER-016). komy re-confirmed the reworked framing
> the same day (MANIFEST.md Framing-receipt, "Stage 1: Yes, confirm
> (Recommended)"). This draft follows the approved brief (`00-brief.md`),
> the stakeholder map (`01-stakeholders.md`) and komy's recorded answers
> Q-006 (re-answered), Q-030 and Q-075 (re-answered), and Q-115 to Q-146
> (MANIFEST.md Questions, every receipt user-turn:2026-12-11; Q-141 to
> Q-146 were proposed in this rework as PQ-141 to PQ-146 and recorded under
> the same numbers). Evidence for
> ranges: SRC-058 (housing), SRC-059 and SRC-060 (prices), SRC-061
> (performance and money), SRC-062 (market), SRC-063 (full-page check; its
> corrections win over SRC-059, SRC-060 and SRC-062), SRC-064 (komy's request
> and reference material). The history of the earlier reworks (v001 to v014,
> review findings F-001 to F-053) is kept in the frozen baselines under
> `baselines/requirements/` and is not repeated here.
>
> Every `Priority`, every RISK `Treatment`, `Likelihood` and `Impact`, and
> every number or reading marked "analyst proposal" or "analyst reading" is
> the analyst's; komy decides them at approval. The six questions proposed
> in the first pass of this rework are answered (Q-141 to Q-146). PQ-147
> (non-blocking), proposed in the second pass, is recorded and answered as
> Q-147 (fifth pass, below).
>
> **Third pass (rework after review requirements-015, findings F-054 to
> F-066).** Where a finding needed a choice komy had not made, the
> requirement was made to depend on a proposed question: PQ-148 to PQ-156.
> **Fourth pass (2026-12-11).** komy has answered all nine; they are
> recorded as Q-148 to Q-156 under the same numbers (MANIFEST.md
> Questions, every receipt user-turn:2026-12-11), and each answer is now
> written into the requirements that depended on it ("Open questions",
> table "Answered in the third and fourth passes"). The assumptions PA-04,
> PA-05 and PA-06 are recorded as A-004, A-005 and A-006 (MANIFEST.md
> Assumptions, open). Q-152 was chosen **against the recommendation**: farm
> details go to the picture company even if the Kenyan lawyer advises
> against it; this is a serious legal (data protection) risk, written into
> LP-P8, FR-026, RISK-017 and VER-028 and needing komy's explicit risk
> acceptance at approval ("The picture company's copy"). Where this file
> and `00-brief.md` differ (the brief records the framing; Q-141 onward
> refine it), this file governs.
>
> **Fifth pass (rework after review requirements-016, findings F-067 to
> F-072).** komy answered Q-147, Q-157, Q-158 and Q-159 (MANIFEST.md
> Questions, receipts user-turn:2026-12-11), all as recommended: Q-147,
> a missed 3-month date for the vet or fundi means the planner keeps
> running with the not-yet-checked lines while komy records why and sets
> a new date at most 3 months later ("Later checks"); Q-157, the 3-month
> privacy limit for the picture company counts from launch or the first
> real sending from any copy, whichever comes first; Q-158, a misreading
> found in the farmer read-through means the wording is changed and
> shown to farmers again before launch (LP-P10); Q-159 (from review
> F-068), the lawyer-checked exception step counts as done only if the
> Kenyan lawyer's written check finds it adequate, otherwise AI pictures
> stay stopped after the limit. Q-157 and Q-159 change RISK-017's
> wording. The display of "about X more" money and of the payback line
> (F-067), the loss line on a first-year figure that is below zero only
> because setup is not yet recovered (F-069), the 20-bird floor on cut
> plans (F-070) and the picture set-aside while pictures are stopped
> (F-071) are settled as analyst readings for komy to confirm ("Notes for
> the lead", readings 30 to 37); no new question is proposed.
>
> **Sixth pass (rework after review requirements-017, findings F-073 to
> F-076).** Wording and readings only; no new question is proposed. A
> case whose setup money does not come back within 3 years now gets a
> "You could lose money" setup-loss line, beside its first-year figure
> and the payback line, and the setup-not-yet-back line is kept for
> cases that do pay back within 36 months (F-073); in a mix the whole
> plan's total monthly profit and payback decide the line beside the
> whole-plan first-year figure, and each way's profit in the comparison
> is per month with setup not taken away, under the same rule (F-074);
> point 3 of "How Q-140, Q-152 and Q-153 fit together" and RISK-017's
> treatment now say that only the lawyer's written check of the
> exception decides whether the stop lifts (F-075); the stakeholder
> map's legal reviewer row matches RISK-017 (F-076). These are readings
> (38) to (41) in "Notes for the lead", for komy to confirm.
>
> **Seventh pass (rework after review requirements-018, findings F-077
> and F-078).** komy answered Q-160 (from F-077; MANIFEST.md Questions,
> receipt user-turn:2026-12-11, "Sell spent hens, new flock
> (Recommended)"): at about 18 months the spent hens are sold, their
> income counted, and a new flock is reared, about 5 months with no
> eggs, its chicks, feed and rearing costs counted; the cycle repeats
> within the 36-month money view. It is written in as "The flock cycle"
> (under "How money ranges are built"), with its table values in "Kinds
> of number in a plan", and it changes what "profit per month" means:
> an average per month over the cycle, counted from the first sales,
> with a label that names when it starts and what it averages (F-077,
> F-078). The mix total's label names the month it starts from (F-078).
> Readings (42) to (47) in "Notes for the lead", for komy to confirm.
> One question was proposed, PQ-161 (improved kienyeji, for which no
> source gives a laying period).
>
> **Eighth pass (2026-12-11).** komy answered PQ-161, recorded as Q-161
> (MANIFEST.md Questions, blocking, receipt user-turn:2026-12-11,
> "Kienyeji: Like layers, marked low (Recommended)"): improved kienyeji
> use the layer cycle figures, marked low confidence, until a better
> source is found. It is written into "The flock cycle", "Kinds of
> number in a plan", VER-002, VER-005 and VER-032 (a new made-up
> kienyeji fixture) and "Approval preconditions" point 4. Readings (48)
> and (49) in "Notes for the lead", for komy to confirm. No question
> proposed by the analyst is open; no new question is proposed.
>
> **Ninth pass (rework after review requirements-019, finding F-079).**
> komy answered Q-162 and Q-163 (MANIFEST.md Questions, blocking,
> receipts user-turn:2026-12-11). Q-162, "Payback: When it stays back
> (Recommended)": the setup money counts as come back from the month the
> running total stays at or above the setup cost through month 36; a
> case that comes back and then dips is said so plainly. Q-163,
> "Restock: Yes, show restock money (Recommended)": a line "At about
> month X you will need about KES A to B for new chicks and feed", a
> range, not counted in the "enough" check. Both are written into "The
> first-year figure and when the setup money comes back" (the stay-back
> rule, the dip form of the payback line, the setup-dipped line, the
> restock line), "How money ranges are built", "Kinds of number",
> BR-010, FR-002, FR-003, FR-005, FR-020, FR-021, NFR-006, RISK-016,
> VER-002, VER-005, VER-032 and VER-033, with two new fixtures (the dip
> fixture and the ready-to-lay gap fixture). The "never disagree" claim
> and the setup-not-yet-back guarantee are restated so that they hold.
> The review's observations are taken up as readings (50) to (54),
> including one kienyeji time to first egg. No new question is proposed.
>
> **Tenth pass (rework after review requirements-020, findings F-080
> and F-081).** F-080: the dip fixture and the ready-to-lay gap fixture
> are rebuilt from stated made-up values, each with a month-by-month
> table worked through "The flock cycle" and the back-to-stay rule, so a
> reader can check every month. The dip fixture's good case now first
> reaches the setup cost at month 18 and is back to stay from month 25
> (payback line "about 25 to 32 months"); the ready-to-lay gap fixture's
> bad case first reaches it at month 30, its second spent-hen sale, and
> is below it at month 36 early in the new flock's lay (payback line
> "about 23 to 27 months, or not within 3 years in a bad case"). The
> corrected months are carried into NFR-006, VER-002, "Kinds of number"
> and reading (52). The "reached by month 11, below at month 12" check
> cannot arise for layers or kienyeji, so it is rebuilt as a made-up
> broiler case, and the dip sentence and setup-dipped line now say
> "raise new birds". F-081: FR-005's statement and oracle and VER-005
> name the restock line and the other two-ended lines as exceptions to
> the three cases. From the review's observations: the restock example
> month is 17; months after 36 are not counted in the 3-year figures,
> while a restock line that runs past month 36 says so; Gate 4 tests that
> the cases stay in order on the approved tables. Reading (55) in "Notes
> for the lead". No new question is proposed.
>
> **Eleventh pass (small Gate 2 reopen, 2026-12-11).** komy reopened the
> approved v022 requirements for two targeted changes (MANIFEST.md
> Invalidations row 2026-12-11T14:55:20Z, receipt
> user-turn:2026-12-11/Reopen now: Yes, reopen now (Recommended); impact
> set BR-010, BR-011, FR-003, FR-023, FR-025, NFR-006, NFR-007, VER-002,
> VER-005, VER-032, VER-037, RISK-020). Everything else is v022 word for
> word. (1) **Q-169 and Q-170**: the picture set-aside of a plan not
> confirmed within 7 days of its start is released, the 7 days counting
> on through any harm pause and not moved by visits; a farmer who
> confirms later gets pictures only if the picture budget has room at
> that moment, judged once. This closes review design-011 F-063 (a
> script revisiting unconfirmed plans could keep the budget full with no
> time limit). The pause message no longer says "until the next month";
> RISK-020 states the real pause lengths; VER-037 gains the 7-day
> fixture. (2) **Q-165 (a)**, deferred by Q-168 and now included: the
> payback line gives the back-to-stay months first, then the dip
> sentence, which names the case when only one case dips; the two
> fixture expectations, NFR-006's good texts and VER-002, VER-005 and
> VER-032 follow. NFR-006's restock sample uses komy's Q-165 (b)
> deadline wording. Readings (56) to (58) in "Notes for the lead". No new
> question is proposed.
>
> **Twelfth pass (rework after review requirements-022, finding F-082;
> Gate 2 reopen widened, 2026-12-11).** komy answered Q-171 and Q-172
> (MANIFEST.md Questions, blocking, receipts user-turn:2026-12-11) and
> widened the reopen (Invalidations row 2026-12-11T15:08:23Z, adding
> BR-006, RISK-006, FR-014 and VER-024). (1) **Q-171**, "Pause press:
> Counts when pressed (Recommended)": a Confirm pressed during a harm
> pause counts at the moment it is pressed; the set-aside is kept from
> then, past day 7, or, if already released, the one-time room check is
> made then (FR-014, FR-025, VER-024; a pause-press case in the VER-037
> 7-day fixture). (2) **Q-172**, "Claude money: Yes, same 7 days
> (Recommended)": an unconfirmed plan's Claude step 2 set-aside is
> released 7 days after the plan's start, on the same clock; a late
> confirmer gets step 2 only if the cap has room at that press, and
> otherwise sees a polite message and may press Confirm again (BR-006,
> FR-008, NFR-005, RISK-006, VER-008 with the Claude 7-day fixture). The
> Claude pause message no longer says "until the next month". From the
> review's observations: "Approval preconditions" points 4 and 5, the
> Q-165 (b) wording in "The restock line" and "Kinds of number", and a
> fixture where two cases dip (fixture (iv), VER-002). FR-008, NFR-005
> and VER-008 carry the Claude cap's rule; the Invalidations row
> 2026-12-11T15:15:42Z names them (corrected in the thirteenth pass: this
> note first said they were outside the named ids). Readings (59) and
> (60). No new question is proposed.
>
> **Thirteenth pass (rework after review requirements-023, findings F-083
> and F-084, 2026-12-11).** komy answered Q-173 (MANIFEST.md Questions,
> blocking, receipt user-turn:2026-12-11/Held farmer: Keep their money
> (Recommended)). (1) **Q-173, F-083**: a step 1 result held back by a
> harm pause (the request was already running when the harm report came
> in, so its farmer sees only the pause message and cannot press Confirm)
> keeps both its Claude step 2 set-aside and its picture set-aside until 7
> days after the resume; its 7 days count from the resume instead of the
> plan's start (FR-014, FR-008, FR-025, BR-006, BR-011, NFR-005, NFR-007,
> "Exceptions"; the held-result fixture in VER-024, pointed to from
> VER-008 and VER-037). (2) **F-084**: FR-008 and FR-014 now open with
> what changed since v014 and since the v022 approval (Q-171, Q-172,
> Q-173, and in FR-008 the analyst readings 59 (b) and (d)); FR-008's
> Source no longer suggests the whole node was confirmed at v012. From
> the review's observations: VER-008's title; the shared pause message and
> the late confirmer's message now give advice that stays true when a
> pause lasts to the month change; the held-result fixture also has a
> press during a harm pause after the release, one passing and one
> failing; the twelfth-pass note above and the impact-set note are
> corrected. A typical-only dip fixture is still left to Gate 4 (reading
> 57). Readings (61) to (63). No new question is proposed. Everything
> else is v024 word for word.
>
> **Fourteenth pass (small Gate 2 reopen of v025, 2026-12-11).** komy
> reopened the approved v025 requirements for one rule (MANIFEST.md
> Invalidations row 2026-12-11T17:17:26Z; review design-012 F-069) and
> answered Q-174 (MANIFEST.md Questions, blocking, receipt
> user-turn:2026-12-11/Kept Confirm: Confirm again (Recommended)): when a
> Confirm was kept during a harm pause (Q-171) and komy's recorded finding
> names a table version that farmer's step 1 used, the kept Confirm is
> withdrawn; at the first counted visit after the resume the step 1 is
> remade first, the farmer sees the corrected figures and must press
> Confirm again; the kept money (the Claude step 2 and the picture
> set-asides) stays set aside until 7 days after the resume and is then
> released if he has not confirmed, however often he visits. Kept
> Confirms the finding does not touch keep v025's rule. Written into
> FR-014, FR-025, FR-008, BR-006, BR-011, NFR-005, NFR-007, VER-024 (the
> kept-then-noticed fixture, new), VER-008, VER-037, "Exceptions" and
> readings (56) (b), (59) (a) and (61); reading (64) is new. No new
> question is proposed. Everything else is v025 word for word.
>
> **Fifteenth pass (small Gate 2 reopen of v026, 2026-12-12).** komy
> reopened the approved v026 requirements (MANIFEST.md Invalidations row
> 2026-12-12T18:14:32Z) and answered Q-180 (MANIFEST.md Questions,
> blocking, receipt user-turn:2026-12-12/Update the requirement wording):
> DEC-033 ("the planner writes the numbers", decided by komy as architect
> on 2026-12-11) holds, and FR-003 and NFR-006 still said that a correct
> number, including one written in words or mixed forms, could appear in
> Claude's text and that the test set needed such good texts. **Change
> note, every node changed and why:** (1) **FR-003**: the planner shows
> every number itself, step numbers and the farmer's answers included;
> Claude writes words only, with a named slot from the plan's slot list
> wherever it refers to a figure; the check withholds any number written
> outside a slot, whatever its kind and even when it equals the tables,
> and any slot not on the list; the allowed-kind, range, three-case,
> two-ended and two-exception rules now apply to the values the planner
> fills into slots (kept word for word, so BR-010, FR-020 and VER-032's
> "the two FR-003 allows" still point to them); the Example's second case
> and the Acceptance-oracle follow; Source cites DEC-033 and Q-180.
> (2) **NFR-006**: bad texts include correct numbers written outside a
> slot; good texts carry no number outside a slot, so "correct numbers
> and money ranges written in words and mixed forms" and "step numbers"
> leave the good side; the quoted figures in the examples are what the
> farmer reads after filling, and the set writes them as slots where the
> fault tested is the meaning; the Measure's 10 good texts in words or
> mixed forms become 10 good texts with words that look like number words
> but state no amount (reading 65 (a) and (b)); Source cites DEC-033 and
> Q-180. (3) **VER-003**: correct numbers outside a slot and unlisted
> slots are checked as withheld; slot-only replies as shown. No other
> node repeats the rule: BR-002, BR-010, FR-020, VER-023, VER-032, RISK-003
> and RISK-012 are not changed for this rule (reading 65 (c); FR-020 and
> VER-032 change only for Q-182, below); no RISK changes, so no
> acceptance goes stale. The kienyeji label example was first left
> unchanged, because it followed this file's own rounding rule, and was
> proposed as PQ-181; PQ-182 asked about komy's confirmed end-list
> readings. komy answered both on 2026-12-12 (MANIFEST.md Questions,
> receipts user-turn:2026-12-12/Yes, write my ruling in and
> user-turn:2026-12-12/Yes, write them in), and they are written in:
> (4) **"A mixed plan"** (Q-181): a profit label's month is the month,
> counted from the arrival of the first birds, in which the first sales
> fall, never earlier, in place of "rounded to whole months"; each type's
> label follows the same rule (layers month 5, kienyeji month 6, broilers
> week 6). (5) **"The flock cycle"** (Q-181): the kienyeji label example
> becomes "from about month 6". (6) **FR-020** (Q-182): the "not enough"
> top line's money range carries no month; that range's month shows with
> it in the budget check (Statement, Acceptance-oracle, Source).
> (7) **VER-032** (Q-182): the same exception in the planned check.
> (8) **NFR-002** (Q-182): the timed step 1 submits include submits whose
> plan is cut to the birds that fit (Scenario, Source; Measure
> unchanged). Everything else is v026 word for word.
>
> **Sixteenth pass (rework after review requirements-026, 2026-12-12).**
> komy answered the review's two medium findings (MANIFEST.md Questions,
> blocking): **F-085 → Q-183** ("Next to the range on step 2",
> user-turn:2026-12-12/Next to the range on step 2) and **F-086 → Q-184**
> ("Yes, count them as numbers", user-turn:2026-12-12/Yes, count them as
> numbers). Written in: (a) **FR-020** (Statement, Acceptance-oracle,
> Source): step 1 keeps Q-182 (the top line's money range has no month,
> and its month shows in the budget check); on step 2, on screen and
> printed, that range carries "Last checked in [month]" next to it, plus
> the old-figure flag when it is more than 6 whole months old.
> (b) **FR-019** (Statement, Acceptance-oracle, Source): the money X
> carries its month as FR-020 says. (c) **VER-032**: confirmed
> money-short step 2 fixtures, one old and one recent, checked shown and
> printed (reading 66 (a)). (d) **FR-003** (Statement, Acceptance-oracle,
> Source): ordinals ("first", "fifth week", "kwanza", "mwezi wa tano")
> are numbers, so Claude's text may hold none outside a slot; only an
> ordinal the planner itself writes, in its layout or a slot, is allowed.
> Fixed expressions that state no amount ("mara moja") are not numbers
> and stay allowed (Q-106, Q-184); "eleventh-hour", given here at first,
> is refused since Q-185 (seventeenth pass). (e) **NFR-006** (Scenario,
> Measure, Source): bad texts with ordinals outside a slot, wrong or
> equal to the tables, and good texts with fixed expressions, in both
> languages, folded into the existing counts of 10 (reading 66 (c)).
> (f) **VER-003**: the same bad and good replies. This note first said
> that "kwanza" in any sense was refused and that the NFR-006 good-text
> share measured the cost; both are corrected in the seventeenth pass
> (review requirements-027 F-087, F-088): the first is now komy's answer
> Q-185, written in FR-003, and the good texts hold no ordinal by design,
> so they cannot measure how often real replies are refused (VER-039 now
> does, before launch).
> Wording fixes from the review's observations: (1) **"Approval
> preconditions" point 5** no longer asks komy to accept RISK-006 and
> RISK-020 again: MANIFEST.md records his acceptance of both for their
> v025 wording, and neither has changed. (2) **"Kinds of number in a
> plan"** (opening paragraph) and (3) **BR-002** (Statement) now say the
> planner shows every number and Claude's text holds none outside a slot
> (FR-003, DEC-033); BR-002 also says the farmer's own answers repeated
> back come from his form, as the list already did. No change of meaning.
> (4) **Reading (65) (d)** no longer says the label month is counted "as
> in" the payback section: label months (the month the first sales fall
> in) and the restock month (elapsed months rounded down) differ on
> purpose. No RISK changes.
>
> **Seventeenth pass (rework after review requirements-027, 2026-12-12).**
> komy answered **F-087 → Q-185** ("Refuse in any sense",
> user-turn:2026-12-12/Refuse in any sense) and **F-088 → Q-186** ("Yes,
> test before launch", user-turn:2026-12-12/Yes, test before launch)
> (MANIFEST.md Questions, blocking). Written in: (1) **FR-003**
> (Statement, Acceptance-oracle, Source): ordinals are refused in Claude's
> text in any sense, also where they state no amount or timing ("first
> of all", "first aid", "Kwanza, safisha banda", "huduma ya kwanza") and
> in expressions built on an ordinal; "eleventh-hour" is no longer an
> allowed example; "mara moja" stays allowed (Q-106, Q-184). (2)
> **NFR-006** (Scenario, Measure, Source, Verification): borderline bad
> texts in both languages, at least one per language within the existing
> 10; "at the eleventh hour" moves from the good side to the bad side;
> also verified by VER-039. (3) **VER-003**: the borderline replies are
> checked as withheld. (4) **VER-039** (new): before launch, real Claude
> replies for the made-up fixtures in both languages go through the
> check, and the share refused is reported to komy. (5) **LP-P5** ("Launch
> preconditions"): komy's review now also covers the VER-039 report, so
> BR-009 and VER-028 (LP-P3 to LP-P10) are unchanged. (6) The
> sixteenth-pass note's two claims are corrected (above). **F-089**,
> settled from Q-183 ("Step 1 stays as now"): (7) **FR-020** (Statement,
> Acceptance-oracle) and (8) **VER-032**: on step 1, the old-figure flag
> for the "not enough" money range shows with the same range in the
> budget check, and the top-line range carries neither month nor flag;
> "exactly" now counts that range once, and VER-032 adds an old step 1
> money-short fixture (reading 66 (d), for komy to confirm). From the
> review's observations: reading (65) (c) no longer lists BR-002 as
> unchanged, and the sixteenth pass's preamble-only readings move into
> "Notes for the lead" as reading (66). **RISK-012 is not changed**, so
> komy's acceptance of its wording stands; whether its likelihood
> ("medium") still holds after DEC-033, Q-184 and Q-185 is proposed as
> PQ-187 (non-blocking, risk-owner).
>
> **Eighteenth pass (Gate 2 reopen of v029, 2026-12-18).** komy reopened
> the approved v029 requirements from Gate 2 (MANIFEST.md Invalidations
> row 2026-12-18T10:04:08Z, receipt user-turn:2026-12-18/Yes, reopen from
> step 2; impact set FR-003, NFR-006, VER-003, ADR-004, DEC-033, RISK-012)
> for option D of T-068 and, with it, Q-197. He re-answered two questions
> the same day (MANIFEST.md Questions, blocking): **Q-184** "No, allow
> them" and, after being told that Claude could then write timings the
> check does not compare with the tables, "Yes, allow them": ordinals that
> give a time or an order outside a slot ("fifth week", "mwezi wa tano")
> are no longer refused as numbers; and **Q-185** "Allow a reviewed list
> (Recommended)": other ordinals stay refused except inside fixed phrases
> on a list komy approves one by one ("first aid", "huduma ya kwanza").
> These replace his 2026-12-12 answers ("Yes, count them as numbers";
> "Refuse in any sense"). **Change note, every node changed and why:**
> (1) **FR-003** (Statement, Acceptance-oracle, Source, Open-questions):
> the three-way ordinal rule; the reviewed allow-list with the 13 entries
> komy approved for T-069 and its one-line matching rule (an entry never
> matches across a line break, komy's "Close the gap"); the reviewed
> safe-phrase list of T-067, set aside before the promise search only
> (Q-197). (2) **NFR-006** (Scenario, Measure, Source): ordinal timings
> leave the bad side and join the texts that must be shown; bad texts for
> unlisted ordinal phrases and for the T-067 and T-069 guards; the counts
> of texts T-067 and T-069 added. (3) **VER-003** (Method): the same.
> (4) **RISK-012** (Treatment, Verification): what now lowers refusals,
> and VER-039. (5) **RISK-003** (Statement, Treatment) and (6) **BR-002**
> (Statement, Acceptance-oracle, Source) and (7) **"Kinds of number in a
> plan"** (opening paragraph): these said that no number of any kind may
> stand in Claude's text; Q-184 makes an exception, so they now point to
> it. komy widened the impact set with BR-002 and RISK-003 (Invalidations
> row 2026-12-18T12:07:46Z, user-turn:2026-12-18/Add them (Recommended));
> "Kinds of number" is not a graph node. (8) **"Approval preconditions"**
> points 4 and 5; (9) **"Open questions"**: the re-answered Q-184 and
> Q-185, and PQ-198 to PQ-203, proposed for what the two answers left
> open, answered by komy the same day as Q-198 to Q-203 ("Block unclear";
> "Yes, keep blocked"; "Yes, keep blocked"; "Approve one by one"; "Yes";
> "No target", all as recommended) and written into FR-003, NFR-006,
> VER-003, RISK-003, RISK-012, BR-002 and "Kinds of number"; (10)
> **"Notes for the lead"**: reading
> (67), including the carried correction that the "95 of 100" share is
> not BR-006 or NFR-005 (the cost cap) and that the nearest measure is
> NFR-002 (its Measure line), which is a timing measure. DEC-033 (a
> decided Gate 3 record) is not edited; ADR-004 is a design record and is
> amended at Gate 4 (Q-197). No other node changes; Q-194 (FR-024's
> Example) is left for the lead, as the dispatch kept the scope to the
> ordinal rule and Q-197.
>
> **Nineteenth pass (rework after review requirements-029 on v030,
> 2026-12-18).** **F-092:** the Q-200 carve-out now has a rule a tester
> can apply: one sentence ends at a sentence end or a line break, and it
> counts as being about vaccination, medicine or money when it holds a
> word from a reviewed trigger list komy approves (health, money and
> restocking groups); sale, laying-start and buying timings with no
> trigger pass, as the Q-200 record says; borderline texts on both sides
> in both languages (FR-003, NFR-006, VER-003). The boundary is komy's,
> so it is put to him as **PQ-204** (blocking) and written as
> recommended. **F-093:** an ordinal timing of when hens stop laying is
> withheld, so the laying-period rule stays true without comparing
> timings with the tables; put to komy as **PQ-205** (blocking), written
> as recommended, with fixtures (FR-003, NFR-006, VER-003, RISK-003).
> **F-094:** VER-039 now also counts shown replies holding an ordinal
> timing, with the time word and whether it matches the tables; RISK-003
> lists VER-039 and no longer promises more than it gives. **F-095:**
> VER-039's reasons cover every FR-003 rule, split the ordinal reasons
> and name the unlisted word next to each refused ordinal. **F-096:**
> PQ-187 is reworded to the current rule; VER-039 and RISK-012 present
> the report as an early indication from one reply per made-up fixture,
> language and step. From the observations: NFR-006 reruns after any
> list entry, before and after launch; point 6 lists Q-184's re-answer
> with its plain consequence. DEC-033 versus Q-184 stays with the lead
> and architect (reading (67) (f)); the "next to" forms and Q-194 are
> left as the review says. Everything else is v030 word for word.
>
> **Twentieth pass (rework after review requirements-030 on v031,
> 2026-12-18).** komy answered **Q-204** ("Word list you approve
> (Recommended)") and **Q-205** ("Block it (Recommended)"), receipts
> user-turn:2026-12-18, and VER-039 joined the impact set. **F-097:**
> both answers are written in with receipts in FR-003, BR-002, "Kinds of
> number", RISK-003, points 4 and 5 and the answered table; nothing about
> them is left open. **F-098:** FR-003 now says where a sentence ends,
> that a single line break counts as a space for the withholding list,
> how entries match (whole words, any case, word-part entries for
> Swahili verb forms), and the list's starting state, with no time word
> working until the list has entries in all four groups; the Swahili
> laying-end example is now "-taga hadi", which matches its fixture.
> These choices were komy's: proposed as PQ-207, answered as **Q-207**
> ("As recommended"). **F-099:** a sentence holding a money slot counts
> as a money sentence: proposed as PQ-206, answered as **Q-206** ("Yes,
> any price (Recommended)"). **F-100:** FR-003, RISK-003 and point 5 now
> say plainly that the withholding reaches as far as the list does and
> what still passes; the laying-period rule applies to ordinal timings
> only through laying-end words; komy accepted that reach: proposed as
> PQ-208, answered as **Q-208** ("Accept and grow list (Recommended)").
> All three receipts are user-turn:2026-12-18 (MANIFEST.md Questions)
> and are cited where each rule is written. New fixtures on both sides
> (inflected forms, split lines, money slots, whole-word misses) in
> NFR-006, VER-003 and the FR-003 oracle. From the observations: point 6
> names the "new flock" refusals. Everything else is v031 word for word.
>
> **Twenty-first pass (rework after review requirements-031, 2026-12-18),
> inside komy's answers Q-204 to Q-208; no new question.** **F-101:**
> FR-003 now offers one list of proposed first entries per language, each
> marked whole word or word part, with the common English forms (plural,
> -ed, -ing, -ion) as their own entries, Swahili forms that catch the
> draft's own fixtures, and narrow word parts only ("-lip" dropped);
> the group examples and the matching examples now agree; English
> inflected fixtures in NFR-006, VER-003 and the oracle, and a
> stated-reach unlisted form in VER-003 and the oracle only (corrected in
> the twenty-second pass: NFR-006 keeps leaks out on purpose, since its
> good side holds texts the check must show, not known leaks); point 6 tells komy what the list misses and the
> refusal cost of word parts. **F-102:** FR-003 says "any money slot",
> the bracket being examples only, naming the typed budget slot and the
> profit-label month, with a budget-slot fixture. **F-103:** short forms
> are among the proposed first entries; until approved, a short form that
> cuts a trigger off from its timing is a named leak in "What still
> passes", RISK-003 and point 5, with fixtures. From the observations:
> the four groups are named in one sentence, and the gate is read as
> holding at all times (analyst reading of Q-207); a heading followed by
> a blank line is named in "What still passes". Everything else is v032
> word for word.
>
> **Twenty-second pass (rework after review requirements-032,
> 2026-12-18), inside komy's answers Q-204 to Q-208; no new question.**
> **F-104:** the Swahili money group now offers the everyday tense forms
> of "lipa" as whole words (every person, future, present, perfect and
> past), with "fedha" and the laying-end part "-taga mpaka"; FR-003 (2)
> and point 6 (a) say that whole-word entries need each form in both
> languages, with a Swahili example; Swahili fixtures on both sides
> ("Utalipa vifaranga mwezi wa pili" withheld; "Ukishalipa, anza kufuga
> mwezi wa pili" as a stated-reach form, in VER-003 and the oracle).
> **F-105:** FR-003 (1) and point 6 (c) name the refusal cost of
> approving a short form, with an example and the forms most likely to
> close a real sentence; "no." is no longer offered; a fixture in
> VER-003; RISK-012 records it. **More proposed first entries** in both
> languages (an addition, not a complete list; see Q-209 in the
> twenty-third pass): added
> English immunise forms, booster, drug, tablet, treatment, wormer,
> cash, fee, revenue, repay forms, spend, afford, borrow, debt,
> capital, savings, cheap, expensive, next or new batch, replacement
> birds, keep on or go on or continue laying, lay up to, end of lay,
> cull forms; Swahili tiba and tibu forms, hela, mtaji, akiba, deni,
> kopa forms, "-gharimu", other subjunctive forms of "lipa", kundi
> lingine, kuku waliozeeka; each new refusal cost is named with the
> list. The stated-reach examples now use unlisted words ("shots",
> "ukishalipa"). **Observations:** the repeated "are withheld" is
> removed; the twenty-first-pass note on NFR-006 is corrected; the
> "holds at all times" reading of the four-group gate is reading (68)
> in "Notes for the lead", for komy to confirm. RISK-012 changes
> wording. Everything else is v033 word for word.
>
> **Twenty-third pass (rework after review requirements-033, 2026-12-18;
> komy's answer Q-209, "Fix once, then stop (Recommended)",
> user-turn:2026-12-18).** **F-106**, fixed once as Q-209 says: loss,
> investment and income entries in both languages ("loss", "losses",
> "investment", "invest" forms; "hasara", "uwekezaji", "kuwekeza",
> "kipato"), the applied and passive forms of "lipa" through the narrow
> word parts "-lipia" and "-lipwa", each with its refusal cost named;
> loss-timing fixtures in both languages and a "-lipwa" fixture in the
> FR-003 oracle, NFR-006 and VER-003; the forms of "lipa" still not
> covered are named. The claim that the lists were swept is withdrawn:
> FR-003, point 6 (a), RISK-003 and reading (69) now say plainly that
> the starter lists are never complete, that missing words and forms
> are the leak komy accepted in Q-208, and that VER-039 flags them so he
> grows the list (Q-209). **F-107:** point 5 now says a form not listed
> passes in either language, with an example in each. From the
> observations: NFR-006's Measure names either kind of Swahili inflected
> entry. RISK-003 changes wording. Everything else is v034 word for
> word.
>
> **Twenty-fourth pass (Gate 2 reopen of v035 by komy, 2026-12-21;
> komy's answer Q-216 (A), user-turn:2026-12-21/Change my answer).** The
> picture model chosen at design has no fixed cost per picture (review
> design-031 F-085), so "never passes the budget" cannot be promised.
> FR-025, NFR-007 and VER-037 now say the budget may be passed only by
> the real cost, above their holds, of pictures already running when the
> room ran out; then no picture starts until the month is back within
> the budget or changes; each pass is recorded and alerts komy. No
> numeric tolerance (Q-216 sets none). Everything else is v035 word for
> word (v036 was frozen and replaced; v037 is this pass).
>
> **Twenty-fifth pass (rework after review requirements-035,
> 2026-12-21).** **F-108:** "the picture hold" is defined once in FR-025
> (one amount per picture, set from SPIKE-012's highest measured cost
> plus 10 per cent and confirmed by komy himself after SPIKE-012, Q-219,
> proposed as PQ-219), a picture's real cost may be higher, and the excess is taken from the plan's set-aside rest, then
> the free room, before any of it passes the budget; FR-023, FR-025,
> their oracles, NFR-007 and VER-037 use "picture hold" for pictures,
> and Claude's "most cost" is unchanged. **F-109:** a plan whose rest
> no longer covers a hold has the rest released at once and the missing
> picture tried again from the month's free room, if any (komy's
> answer **Q-218** (A), proposed as PQ-218); VER-037 gains the heavier-picture fixture and
> FR-023's oracle a matching line. **F-110:** FR-023 now lists the
> over-budget state among the times no picture is requested, and a
> remade step 2 in it is handled as with no room; a farmer who
> confirmed in time sees step 2 at once with the exact drawing and the
> "could not be made now" line, and his pictures are made automatically
> once room returns or the next month begins (komy's answer **Q-217**
> (A), proposed as PQ-217). From the observations:
> RISK-020 is reworded for Q-216 and added to "Approval preconditions"
> point 5; this note is added for the twenty-fourth pass; DEC-033 is
> superseded by DEC-045, which reissues the same Option A for
> requirements v035, so no rule changes. Everything else is v037 word
> for word.
>
> **Twenty-sixth pass (rework after review requirements-036,
> 2026-12-21).** **F-111:** BR-011, "Exceptions" ("Picture budget
> reached") and FR-025's rationale now call the per-plan limit what is
> set aside, not the most a plan's pictures may cost, and carry Q-216
> to Q-218 (budget passed only by pictures already running; pictures
> made later while it is passed; the heavier-picture path). **F-112:**
> how the per-plan limit relates to 3 picture holds is komy's choice,
> put as PQ-220 and answered as **Q-220** (a): when komy confirms the
> hold after SPIKE-012 he also re-confirms the KES 20 per-plan limit,
> raised if needed so 3 holds always fit; FR-023, FR-025 and VER-037
> carry it.
> **F-113:** "automatically" is komy's option wording for Q-217; "no
> visit needed" is marked as an analyst reading; a failed automatic
> attempt becomes a failed picture retried at counted visits, and a
> plan already on the Q-218 path gets no automatic attempt (analyst
> readings, in FR-023, FR-025 and VER-037). **F-114:** in the
> heavier-picture fixture picture 3 is not started because its hold
> does not fit; the expected results are unchanged. Everything else is
> v038 word for word.
>
> **Twenty-seventh pass (rework after review requirements-037,
> 2026-12-21; komy's answer Q-221 (a), user-turn:2026-12-21/Retry from
> spare (Recommended)).** **F-115:** a failed new picture of a remade
> step 2, when the plan's rest was spent or released, is retried at
> counted visits from the month's free room, if any, and the "could not
> be made now" line stays true (Q-221); FR-023 and FR-025 no longer say
> the heavier-picture path is the only way the rest falls short; the
> FR-023 oracle and VER-037 carry the case. **F-116:** KES 20 a plan and
> KES 10,000 a month are named in BR-011 and FR-025 (and their
> Dependencies) as the present values komy confirmed as sponsor at Gate
> 3 on 2026-12-11 (MANIFEST.md Decisions), still confirmed again with
> the hold (Q-220); the Q-220 record notes the option text komy saw.
> Everything else is v039 word for word.
>
> **Twenty-eighth pass (rework after review requirements-038,
> 2026-12-21; komy's answer Q-222, user-turn:2026-12-21/Yes, one rule
> (Recommended)).** **F-117:** one rule replaces the per-case rules of
> Q-218 and Q-221, which it generalises: whenever a picture needs to be
> made or retried and the plan's own leftover cannot cover it, for any
> reason, the leftover goes back to the month and the picture is paid
> from the month's free room, if any; unused money always ends up back
> in the month (Q-222). A hold is taken from the rest first, and what is
> left of it goes back where it came from (analyst reading). The FR-023
> oracle and VER-037 carry a partly spent remade step 2. **F-118:** FR-025
> records as an analyst assumption, not put to komy, that a failed
> request is charged only what the company bills, settled like any
> picture; SPIKE-012 records whether failures are billed and VER-037
> checks a charged failure; the "only way" claim is removed. Everything
> else is v040 word for word.

## Changes in this rework
Ids are kept where their meaning still holds and are never reused. No graph
node is retired: every earlier node still has a meaning after it is
narrowed or widened, and later drafts link to several of them (FR-009,
FR-015, CON-003, VER-009, VER-016, VER-025).

| Change | Ids | What and why |
| --- | --- | --- |
| Changed | BR-001 | The warning also sits on step 1, the drawing and the AI pictures; the money warning sits beside it (BR-010) |
| Changed | BR-002 | Fixed tables built from recorded published sources set every number, approved by komy; a qualified checker comes later (Q-030, Q-075, Q-118); AI picture labels excepted (Q-117, Q-127) |
| Changed | BR-003 | Parts may be named and drawn with overall sizes only (Q-122) |
| Changed | BR-004 | Two steps: quick result, then the full mini business plan after the farmer says yes (Q-119) |
| Changed | BR-005 | Typed budget instead of a band (Q-115); the picture company's copy is outside the 31-day promise (Q-131, Q-136) |
| Changed | BR-006 | The KES 25,000 cap is for Claude only (Q-135) |
| Changed | BR-007 | Points to BR-012 for the picture company |
| Changed | BR-009 | Vet and fundi checks are no longer launch preconditions (Q-118); money warning, picture-company risk acceptance and lawyer's view added (Q-128, Q-136, Q-140) |
| Changed | FR-001 | Free entry of length, width and budget; bird types and mixes (Q-006, Q-115, Q-123) |
| Changed | FR-002 | Step 1: space check, budget check, rough money ranges (Q-116, Q-119) |
| Changed | FR-003 | Allowed kinds of number widened to money ranges; no promise of profit in AI text (Q-128, analyst reading) |
| Changed | FR-005 | Step 2: the full mini business plan (Q-116, Q-119, Q-132) |
| Changed | FR-007 | Exact budget, bird types and numbers go to Claude (Q-134) |
| Changed | FR-008 | "AI cost" read as Claude cost only (Q-135); rules unchanged |
| Changed | FR-009 | Narrowed: no range refusals (Q-115); only missing or unreadable answers are named |
| Changed | FR-011 | The notice names the picture company and says its keeping is not yet known (Q-131, Q-136) |
| Changed | FR-014 | komy looks against the published sources during a harm pause (Q-129) |
| Changed | FR-015 | More birds than fit, no water or no power: honest advice; plan for the birds that fit, a mix cut by the same share (Q-046, Q-115, Q-142) |
| Changed | FR-016 | The four extra answers work through the fixed tables for each bird type; flock start asked per type, broilers day-old only (Q-141) |
| Changed | FR-017 | A changed table reaches farmers only after komy records its sources and approves it (Q-030, Q-075, Q-129, Q-130) |
| Changed | NFR-001, NFR-002, NFR-006 | Step 2 with drawing and pictures; test set covers money numbers |
| Changed | CON-003 | Claude plus one picture company (Q-117, Q-124) |
| Changed | CON-005 | Also the reference pictures and the Ghana plan; no Ghanaian figures (Q-133) |
| Changed | RISK-002, RISK-005, RISK-008, RISK-009, RISK-013 | Tables from published sources; typed budget; picture company. RISK-002, RISK-008 and RISK-013 lost the vet and fundi checks before launch, so their treatment is weaker than when accepted |
| Changed | VER-001, VER-002, VER-005, VER-007, VER-009, VER-016, VER-017, VER-019, VER-020, VER-023, VER-024, VER-025, VER-027, VER-028, VER-029 | Follow the changed requirements |
| New | BR-010 to BR-015 | Money as ranges with sources; picture budget; picture company; honest advice; bird types and mixes; build from our drawing |
| New | FR-019 to FR-026 | Far-too-small plan; money ranges; rent versus lease versus build; exact drawing; AI pictures; picture data; picture budget; test copy and the picture company |
| New | NFR-007, CON-007 | Picture spend within its budget; money in KES, land in metres or feet |
| New | RISK-016 to RISK-020 | Money estimates acted on; picture company unchecked; wrong picture labels; plans for land or money far too small; picture budget used up |
| New | VER-031 to VER-038 | Planned checks for the new requirements |
| Retired (not graph nodes) | LP-P1, LP-P2 as launch preconditions | Moved to "Later checks" as LC-1 and LC-2 (Q-030, Q-075, Q-118); the ids LP-P1 and LP-P2 are not reused |
| Retired (content) | Budget bands; FR-009 range refusals and its fixtures for ranges, land fit and bands; the "approximate; check costs locally" label | Q-115 (free entry, honest advice); Q-128 (money warning); review requirements-014 F-051 to F-053 concerned the range lines and lapse with them |
| Updated for Q-141 to Q-146 (second pass) | BR-002, BR-010, BR-011, BR-013, BR-014, FR-001, FR-002, FR-005, FR-014, FR-015, FR-016, FR-017, FR-019, FR-020, FR-023, FR-025, RISK-002, RISK-008, VER-001, VER-002, VER-005, VER-016, VER-017, VER-024, VER-025, VER-027, VER-029, VER-031, VER-035; LP-P3, LP-P4, LC-1, LC-2 | Per-type flock start and one experience question (Q-141); plan for the birds that fit, a mix cut by the same share, reconciled with the far-too-small case (Q-142, with Q-120 and Q-138); what "enough money" pays for and how profit and "about X more" are shown (Q-143); pictures on remakes and failed pictures (Q-144); the "not yet checked by a vet or fundi" line and the materials label (Q-145); the vet and fundi added within 3 months after launch, and what changes then (Q-146) |
| Changed (wrongly listed as "Unchanged" in v016, review requirements-015 F-061) | FR-006, FR-010, FR-012, FR-013, FR-018, NFR-003, NFR-005, CON-002, CON-004, CON-006 | FR-006 and NFR-003: drawings and pictures deleted with the plan; FR-010: step 2 counted once, remakes not again; FR-012: picture requests counted under FR-023; FR-013: the picture counts, drawings and pictures; FR-018: pictures never limited, picture budget; NFR-005: Claude cost only; CON-002: cost lines such as a county permit in fixed texts; CON-004: the hosted test copy sends nothing real to the picture company (FR-026); CON-006: pictures free too |
| Changed (wrongly listed as "Unchanged" in v016, F-061) | RISK-001, RISK-003, RISK-004, RISK-006, RISK-007, RISK-010, RISK-011, RISK-015 | RISK-001: named parts with overall sizes (Q-122); RISK-003: money, single prices and promises of profit; RISK-004: the money warning and money estimates people may borrow on; RISK-006: the picture budget; RISK-007: the vaccination cost range (Q-132); RISK-010: drawings and pictures; RISK-011: town business permit; RISK-015: the exact budget and bird numbers in Anthropic's copies |
| Changed in wording only; the analyst found no change of meaning | BR-008, FR-004, NFR-004, CON-001 | New names (step 1, step 2, fixed tables) and shorter text pointing to "Last visit" |
| Unchanged since v014 (text restored word for word in this pass) | RISK-012, RISK-014 | v016 had shortened them; their v014 text is restored so that nothing in them changes |
| Changed in the third pass (review requirements-015) | BR-002, BR-009, BR-010, BR-012, BR-013, BR-014, FR-001, FR-002, FR-003, FR-005, FR-009, FR-015, FR-017, FR-019, FR-020, FR-021, FR-022, FR-023, FR-024, FR-026, NFR-006, RISK-002, RISK-013, RISK-016, RISK-017, RISK-019, VER-002, VER-005, VER-016, VER-025, VER-028, VER-031, VER-032, VER-033, VER-034, VER-036; "How much fits", "How money ranges are built" (new), "Kinds of number", "Where planner data may sit", LP-P8, LP-P10 (new, depends on PQ-155) | How derived money ranges are built and a possible loss shown (F-054, PQ-148); which end of the money decides "enough" (F-055, PQ-149); what the first-year figure subtracts and when setup money comes back (F-056, PQ-150); source confidence and conflicting sources (F-057, PQ-151); pictures shown from the platform, never loaded from the picture company (F-058); the lawyer's view and the outer date for the picture company (F-059, PQ-152, PQ-153); bird number limits and several houses per type (F-060, PQ-154); the farmer read-through and the "strong warnings" (F-062, PQ-155, PQ-156); "about X more" land (F-063); which single money figures may appear (F-064); the farmer's land marked on the drawing (F-065) |
| Changed in the fourth pass (komy's answers Q-148 to Q-156) | BR-002, BR-009, BR-010, BR-012, BR-013, BR-014, FR-001, FR-002, FR-003, FR-005, FR-009, FR-015, FR-017, FR-019, FR-020, FR-021, FR-022, FR-023, FR-026, NFR-006, RISK-002, RISK-013, RISK-016, RISK-017, RISK-019, RISK-020, VER-001, VER-002, VER-005, VER-009, VER-016, VER-017, VER-025, VER-028, VER-031, VER-032, VER-033, VER-034, VER-035, VER-038; "The picture company's copy", "How much fits", "How money ranges are built", "Target process", "Exceptions", "Kinds of number", "Where planner data may sit", "Approval preconditions", LP-P4, LP-P8, LP-P10 | Bad, typical and good cases with the "You could lose money" line (Q-148); "enough" judged at the high end of the money needed (Q-149); the first-year figure after setup costs and when the setup money comes back (Q-150); which source value a table uses (Q-151); the lawyer's view obtained and recorded but not gating the sending, against the recommendation (Q-152); the picture company's privacy steps no later than 3 months after launch, or AI pictures stop (Q-153); 20 to 5,000 birds of each type and several houses per type (Q-154); the farmer read-through before launch as LP-P10 (Q-155); two fixed lines on "not enough" plans (Q-156); PA-04 to PA-06 cited as A-004 to A-006 |
| Changed in the fifth pass (review requirements-016; komy's answers Q-147, Q-157, Q-158, Q-159) | BR-002, BR-009, BR-010, BR-012, BR-014, FR-002, FR-003, FR-005, FR-015, FR-017, FR-019, FR-020, FR-023, FR-025, FR-026, NFR-006, RISK-016, RISK-017, RISK-019, RISK-020, VER-002, VER-005, VER-016, VER-017, VER-025, VER-028, VER-031, VER-032, VER-035, VER-037, VER-038; "How Q-140, Q-152 and Q-153 fit together", "How much fits", "How money ranges are built", "The first-year figure and when the setup money comes back", "Exceptions", "Kinds of number", "Where planner data may sit", "Approval preconditions", LP-P8, LP-P10, "Later checks" | One rule for which money figures show three cases and which show a two-ended range ("about X more" money, payback), when payback starts counting, payback for a mixed plan (F-067); the loss line only for a running loss, and a separate setup-not-yet-back line (F-069); cut plans never below 20 birds of a type (F-070); no picture set-aside while AI pictures are stopped (F-071); the exception counts only if the lawyer finds it adequate (Q-159, F-068); the 3 months count from launch or first real sending, whichever comes first (Q-157); misreading in the read-through fixed and re-tested before launch (Q-158); a missed checker date (Q-147) |
| Changed in the sixth pass (review requirements-017) | BR-010, FR-002, FR-003, FR-005, FR-020, FR-021, NFR-006, RISK-016, RISK-017, VER-002, VER-005, VER-032, VER-033; "How Q-140, Q-152 and Q-153 fit together", "How money ranges are built", "The first-year figure and when the setup money comes back", "Target process", "Approval preconditions"; `01-stakeholders.md` legal reviewer row | The setup-loss line where a case's setup money does not come back within 36 months, the setup-not-yet-back line only where it does, with the no-payback fixture and NFR-006 texts (F-073); the whole-plan total monthly profit decides the first-year line in a mix, and each way's profit in the comparison is per month without setup, with mixed and comparison fixtures (F-074); only the lawyer's written check of the exception decides whether the picture stop lifts (F-075, wording only); the legal reviewer row matches RISK-017 (F-076, wording only) |
| Changed in the seventh pass (review requirements-018; komy's answer Q-160) | BR-010, FR-002, FR-003, FR-005, FR-020, FR-021, NFR-006, RISK-016, VER-002, VER-005, VER-032, VER-033; "How money ranges are built" ("The flock cycle", new), "The first-year figure and when the setup money comes back", "Kinds of number in a plan" | The flock cycle: layers sold as spent hens at about 72 to 80 weeks and a new flock reared with no eggs for about 5 months, spent-hen income and the new flock's costs counted, repeating within 36 months (Q-160); broiler batches with their empty weeks; kienyeji depending on PQ-161 (since answered as Q-161, eighth pass row below); profit per month as an average over the cycle from the first sales, its label naming its start; the first-year figure and payback counted month by month through the cycle; the late-payback fixture (F-077); the mix total's label naming the month it starts from, with the VER-005 check and an NFR-006 bad text (F-078); the stronger setup-loss wording when even the good case does not pay back, shared running costs in a mix, and the mixed fixture in VER-002 (review observations) |
| Changed in the eighth pass (komy's answer Q-161) | VER-002, VER-005, VER-032; "How money ranges are built" ("The flock cycle", improved kienyeji), "Kinds of number in a plan" (the kienyeji flock cycle row), "Approval preconditions" point 4, "Open questions" | Improved kienyeji follow the layer flock cycle: the layer cycle figures (spent at about 72 to 80 weeks of age, laying-year deaths, about 19 to 22 weeks with no eggs, a new flock reared from day-old chicks) are borrowed for kienyeji, marked low confidence, with a plain line in the plan saying they are borrowed from layers, until a kienyeji source or the vet's check (LC-1) gives better figures (Q-161); old kienyeji hens priced from the kienyeji mature-bird price (reading 48); the made-up kienyeji fixture in VER-002, VER-005 and VER-032. No graph node's statement changes |
| Changed in the ninth pass (review requirements-019 F-079; komy's answers Q-162, Q-163) | BR-010, FR-002, FR-003, FR-005, FR-020, FR-021, NFR-006, RISK-016, VER-002, VER-005, VER-032, VER-033; "How money ranges are built" (the restock line as a third two-ended range; "The flock cycle", the kienyeji time to first egg), "The first-year figure and when the setup money comes back", "Kinds of number in a plan", "Approval preconditions" point 4, "Open questions" | Payback is the month from which the running total stays at or above the setup cost through month 36, with a plain dip form when it comes back and drops again, and "not within 3 years" (with the setup-loss line) for a case below the setup cost at month 36 (Q-162); the setup-dipped line for a first-year case that came back and dropped again within the first year; the claim that the first-year figure and payback agree is restated as what holds; the restock line, a two-ended range, outside the budget check (Q-163); the dip fixture and the ready-to-lay gap fixture; one kienyeji time to first egg (reading 50); the kienyeji fixture in the FR-002, FR-005 and FR-020 oracles and the checkable-rule list; FR-005 cites Q-160 to Q-163. RISK-016's treatment changes |
| Changed in the tenth pass (review requirements-020 F-080, F-081) | FR-005, NFR-006, VER-002, VER-005; "How money ranges are built" (checkable-rule list), "The first-year figure and when the setup money comes back" (months after 36, the fixtures with month-by-month tables, the setup-dipped check, case order), "Kinds of number in a plan" | The dip and ready-to-lay gap fixtures rebuilt so that every month follows the flock cycle and the back-to-stay rule, with corrected months in the expected lines, NFR-006 texts and VER-002 (F-080); the restock line and the other two-ended lines named as exceptions in FR-005 and VER-005 (F-081); the setup-dipped check rebuilt as a broiler case; "raise new birds" in the dip sentence and setup-dipped line; months after 36; Gate 4 order test; restock example month 17. No RISK changes |
| Changed in the eleventh pass (small Gate 2 reopen of v022; komy's answers Q-165 (a), Q-169, Q-170) | BR-010, BR-011, FR-003, FR-023, FR-025, NFR-006, NFR-007, VER-002, VER-005, VER-032, VER-037, RISK-020; "The first-year figure and when the setup money comes back" (the dip-form paragraph and both fixture expectations), "Exceptions" ("Picture budget reached"), "Kinds of number in a plan" (the payback row), "Open questions" | Unconfirmed plans' picture set-asides released 7 days after the plan's start, counting through a harm pause and not moved by visits; a later confirmation gets pictures only if the budget has room then, judged once; the pause message names no end date; RISK-020's pause lengths; the 7-day fixture in VER-037; FR-023 also verified by VER-037 (Q-169, Q-170; reviews design-010 F-056, design-011 F-063). The payback line gives the back-to-stay months first and then the dip sentence, naming the case when only one dips; NFR-006's restock sample in the Q-165 (b) wording (Q-165). RISK-020's statement and treatment change, so komy's acceptance of its v022 wording does not carry over |
| Changed in the twelfth pass (review requirements-022 F-082; Gate 2 reopen widened; komy's answers Q-171, Q-172) | BR-006, FR-008, FR-014, FR-025, NFR-005, RISK-006, VER-002, VER-008, VER-024, VER-037; "The first-year figure and when the setup money comes back" ("The restock line" wording; fixture (iv), new), "Exceptions" ("Monthly Claude cap reached", "Picture budget reached"), "Kinds of number in a plan" (the restock row), "Approval preconditions" points 4 and 5, "Open questions" | A Confirm pressed during a harm pause counts when pressed: set-asides kept from then past day 7, or the room check made then; the pause-press case in the VER-037 7-day fixture (Q-171, F-082). The Claude step 2 set-aside released 7 days after the plan's start on the same clock; a late confirmer gets step 2 only with room at that press, else a polite message and a later press checked again; the Claude pause message names no end date; the Claude 7-day fixture in VER-008 (Q-172; design-011 F-063). The restock wording of Q-165 (b); the two-dip fixture. RISK-006's statement and treatment change, so komy's acceptance of its v022 wording does not carry over |
| Changed in the thirteenth pass (review requirements-023 F-083, F-084; komy's answer Q-173) | BR-006, BR-011, FR-008, FR-014, FR-025, NFR-005, NFR-007, VER-008, VER-024, VER-037; "Exceptions" ("Monthly Claude cap reached", "Picture budget reached"), "Approval preconditions" point 4, "Open questions" | A step 1 result held back by a harm pause keeps both its set-asides until 7 days after the resume, its 7 days counting from the resume (Q-173, F-083); the held-result fixture in VER-024, with presses during a harm pause after the release, one passing and one failing; FR-008 and FR-014 open with what changed since v014 and since the v022 approval, and FR-008's Source names which readings are confirmed (F-084); VER-008's title; the pause message and the late confirmer's message give advice that stays true when a pause lasts to the month change (analyst proposals). No RISK changes |
| Changed in the fourteenth pass (small Gate 2 reopen of v025; review design-012 F-069; komy's answer Q-174) | BR-006, BR-011, FR-008, FR-014, FR-025, NFR-005, NFR-007, VER-008, VER-024, VER-037; "Exceptions" ("Monthly Claude cap reached", "Picture budget reached"), "Open questions", readings (56) (b), (59) (a), (61) and (64), new | A Confirm kept during a harm pause is withdrawn when komy's recorded finding names a table version its step 1 used: no step 2 or pictures from the old step 1, the step 1 remade first at the first counted visit after the resume, the farmer presses Confirm again on the corrected figures, and both set-asides stay set aside until 7 days after the resume, then are released no later than 1 hour after if he has not confirmed, whatever his visits (Q-174); the kept-then-noticed fixture in VER-024, pointed to from VER-008 and VER-037. No RISK changes |
| Changed in the fifteenth pass (small Gate 2 reopen of v026; komy's answers Q-180, Q-181, Q-182; DEC-033) | FR-003, NFR-006, VER-003, FR-020, VER-032, NFR-002; "How money ranges are built" ("A mixed plan", "The flock cycle"), "Approval preconditions" point 4, "Open questions" | Q-181: a profit label's month is the month in which the first sales fall, counted from the arrival of the first birds (kienyeji "from about month 6"). Q-182: the "not enough" top line's money range carries no month, its month showing in the budget check (FR-020, VER-032); the step 1 timing includes cut-plan submits (NFR-002). Q-180: Claude's text may hold no number outside a slot, whatever its kind and even when it equals the tables; the planner shows every number and fills every slot, and the allowed-kind and money rules apply to those values (FR-003); the test set's bad texts include correct numbers outside a slot and its good texts are slot-only, with words that look like number words but state no amount in place of correct numbers in words (NFR-006); the planned check follows (VER-003). No RISK changes |
| Changed in the sixteenth pass (review requirements-026 F-085, F-086 and observations; komy's answers Q-183, Q-184) | FR-003, FR-019, FR-020, NFR-006, VER-003, VER-032, BR-002; "Kinds of number in a plan" (opening paragraph), "Approval preconditions" points 4 and 5, "Open questions", reading (65) (d) | Q-183: on step 2, shown and printed, the "not enough" top line's money range carries "Last checked in [month]" and the old-figure flag when more than 6 whole months old; step 1 is unchanged (FR-019, FR-020, VER-032 with a step 2 fixture). Q-184: ordinals are numbers and are refused outside a slot unless the planner wrote them; fixed expressions such as "mara moja" stay allowed (Q-106) (FR-003, NFR-006, VER-003). Wording only: BR-002 and "Kinds of number" point to FR-003 (no number in Claude's text outside a slot) and BR-002 names the form as the source of the farmer's own answers; point 5 records komy's v025 acceptance of RISK-006 and RISK-020; reading (65) keeps the label month and the restock month apart on purpose. No RISK changes |
| Changed in the seventeenth pass (review requirements-027 F-087, F-088, F-089 and observations; komy's answers Q-185, Q-186) | FR-003, NFR-006, VER-003, FR-020, VER-032, VER-039 (new); "Launch preconditions" LP-P5, "Approval preconditions" point 4, "Open questions", the sixteenth-pass note, readings (65) (c) and (66) (new) | Q-185: ordinals refused in Claude's text in any sense, "eleventh-hour" no longer allowed, borderline bad texts in both languages (FR-003, NFR-006, VER-003). Q-186: real Claude replies for made-up farms checked before launch, refused share reported to komy (VER-039, NFR-006, LP-P5); the sixteenth-pass claim that the good-text share measured this is corrected. F-089: on step 1 the not-enough range's old-figure flag shows with the budget check, counted once (FR-020, VER-032). RISK-012 unchanged; PQ-187 proposed. No RISK changes |
| Changed in the eighteenth pass (Gate 2 reopen of v029, widened with BR-002 and RISK-003; komy's re-answers to Q-184 and Q-185 and answers to Q-198 to Q-203; Q-197; T-067 and T-069 records) | FR-003, NFR-006, VER-003, RISK-012, RISK-003, BR-002; "Kinds of number in a plan" (opening paragraph), "Approval preconditions" points 4 and 5, "Open questions", reading (67) (new) | An ordinal passes outside a slot only next to a time word komy approves (unchecked against the tables, Q-184, Q-198) or inside a phrase or step opener he approves (Q-185, Q-201); unclear ordinals, ordinals carrying an amount and ordinal timings about vaccination, medicine or money are withheld (Q-198 to Q-200). T-069: the reviewed allow-list holds komy's 13 approved entries. Every reviewed list matches within one line (T-069, Q-202). T-067 (Q-197): reviewed safe phrases set aside before the promise search only. No shown-share target (Q-203). NFR-006 and VER-003 follow. RISK-003 and RISK-012 wording changes, so komy's v022 acceptance of each does not carry over |
| Changed in the nineteenth pass (review requirements-029 F-092 to F-096 and observations) | FR-003, NFR-006, VER-003, VER-039, RISK-003, RISK-012, BR-002; "Kinds of number in a plan" (opening paragraph), "Approval preconditions" points 4 to 6, "Open questions" (PQ-187 reworded; PQ-204, PQ-205 new) | Trigger-word rule for health, money and restocking sentences (PQ-204) and laying-end timings withheld (PQ-205), both since answered as Q-204 and Q-205; borderline fixtures both sides; VER-039 counts shown ordinal timings against the tables, gives every refusal reason with ordinal sub-reasons and unlisted words, and is presented as an early indication; NFR-006 reruns after any list entry. RISK-003 and RISK-012 change wording again |
| Changed in the twentieth pass (review requirements-030 F-097 to F-100; komy's answers Q-204 to Q-208) | FR-003, NFR-006, VER-003, VER-039, RISK-003, BR-002; "Kinds of number in a plan" (opening paragraph), "Approval preconditions" points 4 to 6, "Open questions" (Q-204, Q-205 answered; PQ-206 to PQ-208 proposed and answered as Q-206 to Q-208) | Q-204 and Q-205 written in with receipts; the trigger and laying-end list's sentence rule, matching rule and starting state, with time words working only once it has entries in all four groups (Q-207); money slots count as money (Q-206); what still passes stated plainly in FR-003, RISK-003 and point 5 (Q-208); fixtures for inflected forms, split lines, money slots and whole-word misses. RISK-003 changes wording again |
| Changed in the twenty-first pass (review requirements-031 F-101 to F-103) | FR-003, NFR-006, VER-003, RISK-003; "Approval preconditions" points 5 and 6 | Proposed first entries per language, marked whole word or word part, English forms listed, narrow Swahili parts; "any money slot" with the budget slot and profit-label month; short forms offered, and the short-form leak named; fixtures both sides. RISK-003 changes wording again |
| Changed in the twenty-second pass (review requirements-032 F-104, F-105 and observations; more proposed first entries, not a complete list) | FR-003, NFR-006, VER-003, RISK-012; "Approval preconditions" point 6; readings (68) and (69) (new) | Swahili "lipa" tense forms, "fedha", "-taga mpaka" and other everyday forms in both languages; forms warning for both languages; refusal cost of approving short forms ("no." no longer offered); Swahili fixtures both sides; repeated "are withheld" removed; NFR-006 note corrected; four-group gate reading put to komy. RISK-012 changes wording |
| Changed in the twenty-third pass (review requirements-033 F-106, F-107; komy's answer Q-209) | FR-003, NFR-006, VER-003, RISK-003; "Approval preconditions" points 5 and 6; reading (69) | Loss, investment and income entries in both languages; "-lipia" and "-lipwa" with their cost; uncovered "lipa" forms named; loss and "-lipwa" fixtures; "swept" claim withdrawn and the never-complete starter lists stated plainly with Q-209; point 5 covers both languages. RISK-003 changes wording |
| Changed in the twenty-fourth pass (Gate 2 reopen of v035 by komy, 2026-12-21; komy's answer Q-216 (A); review design-031 F-085) | FR-025, NFR-007, VER-037 | gpt-image-2.6-flare has no fixed cost per picture, so "never passes the budget" cannot be guaranteed: the budget may be passed only by the real cost, above their holds, of pictures already running when the room ran out; then no picture starts until back within the budget or the month changes; each pass is recorded and alerts komy. NFR-007 and VER-037 titles changed. No numeric tolerance is set (Q-216 sets none; the measure needs none). RISK-217 is not in this file and is not changed here |
| Changed in the twenty-fifth pass (review requirements-035 F-108 to F-110 and observations) | FR-023, FR-025, NFR-007, VER-037, RISK-020; "Approval preconditions" point 5; "Open questions" (PQ-217 to PQ-219, answered as Q-217 to Q-219) | "Picture hold" defined and used for pictures, set from SPIKE-012 plus 10 per cent and confirmed by komy (Q-219); a cost above the hold is taken from the set-aside rest, then the free room; the over-budget state added to FR-023; the farmer's path while over budget (Q-217) and with a rest too small for a hold (Q-218) written in; heavier-picture fixture. RISK-020 changes wording |
| Changed in the twenty-sixth pass (review requirements-036 F-111 to F-114) | BR-011, FR-023, FR-025, VER-037; "Exceptions" ("Picture budget reached"); "Open questions" (PQ-220, answered as Q-220) | BR-011, "Exceptions" and FR-025's rationale state the per-plan limit as what is set aside and carry Q-216 to Q-218; the per-plan limit re-confirmed with the hold so 3 holds always fit (Q-220); "no visit needed" marked as an analyst reading of Q-217, with the failed automatic attempt and the Q-218 plan in the over-budget state as analyst readings; the heavier-picture fixture no longer says picture 3 fails |
| Changed in the twenty-seventh pass (review requirements-037 F-115, F-116; komy's answer Q-221) | BR-011, FR-023, FR-025, VER-037; "Open questions" (Q-220 record) | A failed new picture of a remade step 2 is retried from the month's free room, if any (Q-221), and the "only way the rest falls short" claim is narrowed to a first step 2; the KES 20 per-plan limit and KES 10,000 budget are named as the present values komy confirmed at Gate 3 on 2026-12-11, in BR-011, FR-025 and their Dependencies; the Q-220 record notes that komy's option named KES 20 |
| Changed in the twenty-eighth pass (review requirements-038 F-117, F-118; komy's answer Q-222) | FR-023, FR-025, VER-037; "Exceptions" ("Picture budget reached") | One rule replaces the Q-218 and Q-221 cases: whenever the rest cannot cover a hold, for any reason, it goes back to the month and the picture is paid from the free room, if any (Q-222); a hold is taken from the rest first and what is left of it goes back where it came from (analyst reading); FR-025 records as an assumption that a failed request is charged only what the company bills, settled like any picture; VER-037 gains a partly spent remade step 2 case, a returned-hold check and a charged-failure check |

**Earlier risk acceptances do not carry over** (review requirements-015
F-061). MANIFEST.md records komy's acceptance of RISK-001 to RISK-015 on
2026-12-01 (RISK-014 again on 2026-12-07) for the wording of that time.
An acceptance covers only the wording it was given for; `pex.sh` compares
each risk's current wording with the accepted one and refuses a stale
acceptance. Every risk whose statement, treatment, likelihood or impact
changed since then needs komy's acceptance again, as risk-owner, at
approval: the list is in "Approval preconditions", point 5. This file
records no acceptance.

## Stated once

**Deletion and backup limits** (Q-022, Q-038, Q-053, Q-056, Q-058, Q-060,
Q-061; SRC-020, SRC-023, SRC-029, SRC-030, SRC-031, SRC-035, SRC-039).
Unchanged. A plan is due for deletion 30 days after the farmer's last visit
(below). The deletion runs once a day, so the planner's live records remove
it at the first daily run after those 30 days, and never later than 31 days
after the last visit. **No copy of a plan exists anywhere in the platform,
its planner records, backups, recovery archive and logs included, more than
31 days after the farmer's last visit** (Q-058 b; Q-061 limits the promise
to the platform). A plan now includes its typed budget, its money ranges,
our drawing and its AI pictures (analyst reading: they are part of the
plan). Anthropic's copy and the picture company's copy are outside this
promise and are stated separately in the notice (FR-011). Server logs may
keep a planner visitor's internet address for at most 7 days and never keep
his link or answers. "30 days" is when the plan becomes due for deletion;
"31 days" is the latest moment any platform copy may still exist. How
backups meet the 31 days is a Gate 3 and Gate 4 matter (VER-019).

**Anthropic's copy** (Q-017, Q-038, Q-061, Q-064, Q-065, Q-066, Q-067;
SRC-031, SRC-037, SRC-039, SRC-040, SRC-041, SRC-044). Unchanged, except
that a request now carries the exact typed budget, the bird types and the
number of each (Q-134, FR-007). Anthropic keeps each request and reply for
its own keeping period, outside the platform's 31-day promise: under
standard keeping 30 days; items its automated safety systems flag up to 2
years; copies the law requires with no stated end, whatever the arrangement
(SRC-037). (1) Production uses exactly one of: (1a) Anthropic's standard
30-day keeping, shown before launch by komy's Q-067 record set (the
accepted Commercial Terms version and date; a dated Console capture showing
no zero retention active, plus komy's statement that no grant exists; a
dated copy of Anthropic's live retention page; the planner workspace name;
an ordinary organization's Console has no "Standard data retention"
setting, SRC-041); or (1b) zero data retention granted to komy in writing;
komy may apply, and launch does not wait for it (Q-065 a). Anthropic's
Enterprise Frontier Safeguards arrangement is never used (Q-066), so no
store komy owns holds planner requests or replies for Anthropic. (2) Under
(1a) the notice carries komy's confirmed sentence word for word (Q-066):
"The plan text is written by Anthropic's AI, Claude. Anthropic normally
keeps what it receives for 30 days, may keep items its safety systems flag
for up to 2 years, and keeps copies longer when the law requires. We never
send your name or phone number." Under (1b) it states that shorter period
(Q-064 a), and production moves to (1b) only with that sentence approved,
translated and lawyer-checked. The notice never says Anthropic's copy is
gone within 31 days. (3) The Kenyan lawyer checks this wording (LP-P4) and
the transfer from Kenya under the accepted terms (LP-P7); Anthropic's DPA
names the EU standard contractual clauses with UK and Swiss addenda and no
Kenya-specific mechanism (SRC-037). (4) Q-017's "signed processing terms"
is read as terms accepted in writing, by signature or by accepting the
Commercial Terms into which the DPA is incorporated (analyst reading,
unchanged since v006). (5) DEC-001 is superseded by DEC-011 (MANIFEST.md
Decisions). What remains is RISK-015.

**The picture company's copy** (Q-117, Q-124, Q-126, Q-131, Q-136, Q-140).
New. komy chooses one AI picture company at the design stage after two or
three are compared on cost per picture, label quality and data keeping
(Q-124). It receives only the house sizes, the bird type, the number of
birds, the names of the parts to draw and the county; never the budget, the
private link, the internet address or any other answer (Q-126, FR-024). How
long it keeps what it receives, where it handles it and on what terms are
`unknown` until its terms are known. komy chose a lighter treatment than
Claude's (Q-131): before launch the company is named in the notice, which
says plainly that we do not yet know how long that company keeps what it
receives; its keeping terms, accepted terms and the lawyer-checked written
exception for handling outside Kenya follow after launch, by a date komy
sets at the design stage (Q-136), within the limit of Q-153 and Q-157
(point 3 below). The risk is written down and accepted by
komy (Q-136); that formal acceptance, as risk-owner, is recorded by the lead
with `pex.sh risk accept`, not by these drafts (RISK-017). Its copy is
outside the platform's 31-day promise.

**How Q-140, Q-152 and Q-153 fit together** (plainly, in time order):
1. *Before anything real is sent* (Q-140): until komy's formal acceptance
   of RISK-017 is recorded and the Kenyan lawyer's view on the sending is
   recorded, the hosted test copy sends nothing real to the picture
   company (FR-026), and production does not launch (LP-P8; analyst
   reading of Q-136 with Q-140).
2. *The lawyer's view is obtained and recorded, but it does not decide
   the sending* (Q-152, **chosen against the recommendation**). komy
   chose "Send anyway": once both records exist, details are sent even if
   the lawyer advises against it. The recommended option was no AI
   pictures (our drawing only) until the company's terms and the
   exception are in place if the lawyer advised against. komy was told
   this is a serious legal risk. This is a **serious data protection
   risk**: farmers' details may then go to a company with unknown keeping
   against the advice of the Kenyan lawyer, which may break Kenya's data
   protection law (RISK-017). The lawyer's view must still be obtained,
   in writing, and recorded before any real sending, whatever it
   concludes; it is never skipped. komy's acceptance of RISK-017 at
   approval must cover, in its wording, sending against the lawyer's
   advice; it is his explicit risk acceptance, not a default.
3. *An outer limit* (Q-153, Q-157): the full privacy steps are (i) the
   company's keeping terms known, (ii) its terms accepted in writing, and
   (iii) the written exception for handling outside Kenya, **counted as
   done only when the Kenyan lawyer's written check finds it adequate for
   the sending** (Q-159, "Only if lawyer finds it OK (Recommended)"); a
   lawyer's check that finds it not adequate, or gives no finding, does
   not count. **The start** is launch or the first real sending to the
   picture company from any copy, whichever comes first (Q-157,
   "Whichever comes first (Recommended)"). **The deadline** is the date
   komy sets at the design stage (Q-136), or 3 months after the start if
   that is earlier (analyst reading: komy sets his date before the start
   is known, so the 3-month limit can only bring it forward). If on the
   deadline the three steps are not all done, AI pictures stop: no picture
   request goes to the company from any copy until they are done (analyst
   reading: "AI pictures stop" covers every copy, the hosted test copy
   included); farmers get our drawing only (FR-023). **Only the Kenyan
   lawyer's written check of the exception decides step (iii), and so
   whether the stop lifts** (Q-159): if that check finds the exception
   not adequate, or gives no finding, step (iii) is not done and AI
   pictures stay stopped after the deadline; once a written check finds
   it adequate (and steps (i) and (ii) are done), the stop lifts. The
   earlier view on the sending (LP-P4, LP-P8 (2)), given before any
   terms or exception exist, does not by itself keep the stop in place:
   an adverse view is recorded and does not stop the sending (Q-152),
   though in practice it makes a later adequate finding less likely
   (review requirements-017 F-075). **So real details go to the picture company without
   the full privacy steps, including against the lawyer's advice, for at
   most 3 months from the start**, and never after the deadline until the
   three steps are done.
"Launch" is when the planner is first reachable by the public in
production (BR-009). "Real sending" is a picture request made from a
visitor's answers on any copy, which can first happen on the hosted test
copy once LP-P8 (1) and (2) are recorded (FR-026); a tester's made-up
fixture is not a real sending (analyst reading). **The farmer's phone
never contacts the picture company** (review F-058; follows from Q-126,
"never ... the private link", and FR-024, "never ... the internet
address"): the planner itself fetches each picture and keeps it with the
plan, and shows it to the farmer from the platform; no planner page makes
the farmer's browser load anything from the picture company or from any
other outside AI service.

**Last visit** (Q-022; Q-060 a, SRC-035). Unchanged. The farmer's last
visit is the latest time his plan page (step 1 result or step 2 plan,
including the confirm step and the printable form) was loaded through his
private link by a person. These do **not** count and do not move the clock:
(1) komy opening a link a farmer sent him for help (Q-048), made in the way
the design provides for help openings; (2) automated fetches, such as
messaging-app link previews; (3) opening a link after its plan is deleted;
(4) restoring the plan from a backup, which keeps the last visit it had.
Anyone else who opens a forwarded link counts as the farmer (RISK-005). A
visit during a harm pause counts (Q-057).

**Names used.** **The planner** is the free public AI farm planner, a tab
inside the main platform with a "Farm planner" link on the public front
page (Q-019, Q-029). **Step 1** (the quick result, called the preliminary
plan in earlier versions) and **step 2** (the full mini business plan,
called the final design; it is what FR-010 counts) are the two steps
(Q-119). **Fixed tables** are the planner's own tables of numbers (house
sizes, densities, feed, water, ventilation, timings, equipment counts,
materials, prices, performance and money), each value taken from a recorded
published source, with the month it was last checked, and approved by komy
(Q-030, Q-075, Q-130); they replace the "checked rules" of earlier versions.
**Later checkers** are the qualified vet or livestock officer and fundi or
quantity surveyor who check the tables after launch (Q-118). **Test copy**
means local, staging, test and hosted-staging copies, which hold made-up
data only, apart from the hosted test copy exposure komy accepted (handoff
v018). **The warning** is the Q-004 text. **The money warning** is the Q-128
text. **The estimate line** is the one line komy chose (Q-145) saying that
the numbers are estimates from published sources not yet checked by a vet
or fundi; **the materials label** is "approximate; confirm with your fundi"
on the materials list (Q-145); both come off as the later checks are done
(Q-146, BR-002). **Our drawing** is the exact labelled drawing the planner draws from
the fixed tables; **AI pictures** come from the picture company.

**How much fits** (Q-046, Q-115, Q-120, Q-138, Q-142, Q-143). New. The
planner checks the birds asked against the land (the houses and the other
places, judged on the land's longer and shorter sides) and against the
money. **The money must pay for** building the houses and the other
places, the equipment, and the running costs (feed, chicks, labour, water,
power and the rest the tables hold) until the first sales (Q-143); in a
mixed plan each type's running costs count until that type's own first
sales (analyst reading: broilers are sold at about 5 to 6 weeks, layers lay
from about 5 months, SRC-061; improved kienyeji from about 5 months, the
one kienyeji time to first egg in "The flock cycle", reading 50). The
money for a later new flock's chicks and feed is not part of it; the
restock line shows it separately (Q-163). The money needed is a range; **the money
"fits" only if the budget covers its high end** (Q-149, "Judge at high
cost (Recommended)"): a budget between the low and high ends is not
enough. Cases 1 to 3 below and the same-share cut are all judged at the
high end, so when the money limits, the plan is for the birds the money
covers at high prices (Q-149). There are three cases:
1. **All fit:** the plan is for the birds asked.
2. **Some but not all fit** (FR-015): the plan is for the birds that fit;
   it says why, and about how much more land or money the number asked
   would need (Q-142). In a mixed plan every type is cut by the same share,
   the largest share at which the land and the money both fit, rounded
   down to whole birds (Q-142; rounding is an analyst reading). Example:
   200 layers and 300 broilers asked, 60 per cent fits: 120 layers and 180
   broilers.
3. **Nothing fits** (FR-019): the plan is for the number asked, under the
   top line "Your land or money is not enough; you would need about X more"
   (Q-120, Q-138).

Where case 2 ends and case 3 begins (analyst reading reconciling Q-142
with Q-120 and Q-138, for komy to confirm at approval): case 2 applies when
a same-share cut exists that fits the land and the money with every type
at or above both the smallest house the tables allow for it and **20
birds**, the smallest number Q-154 allows for a type; otherwise case 3.
**No plan is ever for fewer than 20 birds of a type** (review
requirements-016 F-070; analyst reading of Q-154 with Q-142): a cut that
would leave a type below 20 birds is never shown; the plan is then for
the number asked, which is at least 20 (FR-009), under the top line. For
example, 25 kienyeji asked with 60 per cent fitting would give 15, so
the plan is for 25 kienyeji under the top line; 200 layers and 25
kienyeji asked with 60 per cent fitting would give 120 layers and 15
kienyeji, so the plan is for 200 layers and 25 kienyeji under the top
line. For a single bird type this is Q-138's "far too small even for the
smallest house", with 20 birds as the smallest plan. For a mix it means
that when the same-share cut would push any type below its smallest
house or below 20 birds, the plan is for the number asked with the top
line, rather than a plan that drops or shrinks one type more than the
others (dropping a type would break Q-142's same share).

"About X more" (Q-138, Q-142, Q-143): **for land** (analyst reading, review
requirements-015 F-063, for komy to confirm): X is the extra land needed for
the houses together with the other places, as an area in the farmer's unit;
when one side of his land is the limit (for example it is too narrow for
the narrowest house the tables allow), the line names the side instead, as
"about N m wider" or "about N m longer" (or feet), with the area after it,
because more area along the other side would not help. **For money**, a
two-ended range in KES, never one figure and never three cases (Q-143;
one of the three exceptions to the three-case display, "How money ranges
are built"): "about KES [A] to [B] more", where A is the good-case money
needed minus the budget, never below zero, and B is the bad-case money
needed minus the budget; when A is zero the line says "up to about KES
[B] more", which is the range 0 to B (analyst reading); such a budget is
not enough (Q-149), so the plan is for the birds the money covers at
high prices and this line says what the full number would need. The
money needed is building the houses and the other places, the
equipment, and the running costs until the first sales, for the number
of birds asked (Q-143); its good-case and bad-case values follow "How
money ranges are built" (the bad case uses the high costs). X comes from
the fixed tables, never from the AI.

**How money ranges are built** (review requirements-015 F-054, F-056;
Q-148, Q-150; review requirements-016 F-067). New. Every cost, income,
profit, comparison, payback and "about X more" money figure is worked out
from the fixed tables (prices, laying rate, deaths, weeks to market,
batches a year and the rest; which source value a table holds follows
Q-151, "Kinds of number in a plan"), always as a bad, a typical and a
good case. **How each is shown** (stated once here; every other
requirement follows it):
- **Shown as three cases** (Q-148, "Bad / typical / good
  (Recommended)"): every cost (setup and running, item by item and in
  total), income, profit per month once the birds produce, the
  first-year figure, and each way's figures in the rent versus lease
  versus build comparison. Each is shown as its bad, typical and good
  case side by side.
- **Shown as a two-ended range, the three exceptions** (analyst reading
  joining Q-148 with Q-143, Q-149 and Q-150, for komy to confirm):
  (a) **"about X more" for money**, "about KES [A] to [B] more" or "up to
  about KES [B] more", from the good case to the bad case, as "How much
  fits" sets out; it has no typical case because it answers "how much
  more might I need", which Q-143 asked to be a range and Q-149 judges at
  the bad (high-cost) end; (b) **the payback line** (when the setup money
  comes back), a range of months from the good case to the bad case, as
  "The first-year figure and when the setup money comes back" sets out,
  matching the form komy chose in Q-150 ("in about 14 to 30 months"),
  counted to the month the money is back to stay (Q-162); (c) **the
  restock line** (Q-163, "Restock: Yes, show restock money
  (Recommended)"), "about KES [A] to [B]" for a new flock's chicks and
  feed, from the good case to the bad case, as "The first-year figure and
  when the setup money comes back" sets out. The typical case is still
  worked out for all three but not shown.
- No other derived figure is shown in any other form.

**The three cases.** The bad case uses the
high end of every cost, the low end of every selling price and the poor
results the sources report (for broilers, for example, a bad batch of 15
per cent deaths, SRC-061), so it can show a loss; the good case uses the
low costs, the high selling prices and the good results; the typical case
uses each table value's typical value (analyst proposal, for komy to
confirm: each table value records a typical value from its sources beside
its low and high ends, and where its sources give none, the middle of the
two). For a three-case figure the three cases together are the range
Q-116 asks for: a case value is shown only with the other two, never on
its own (analyst reading; FR-003); for the three exceptions both ends
together are the range. The evidence shows losses are common (per broiler placed, from
about Sh34 lost to Sh112 gained; 100 hens about break-even at 65 per cent
lay; improved kienyeji on bought feed from about Sh100 lost to Sh100
gained; SRC-061, which advises showing bad, typical and good). These also
hold:
1. **A possible loss is said in words** (Q-148), **for a running loss
   only** (review requirements-016 F-069; analyst reading, for komy to
   confirm). The loss line applies to the figures that show what the
   farm earns once it runs: profit per month once the birds produce, and
   each way's profit in the rent versus lease versus build comparison.
   Whenever a case of one of these goes below zero, a fixed line next to
   it says plainly that the farmer could lose money. It starts with
   komy's words "You could lose money" (proposed English wording: "You
   could lose money: in a bad case this farm costs more than it earns.";
   final words with the translator and the lawyer; joins the Q-070
   list). The wording is true whenever it is shown, since the bad case
   is always the lowest of the three, so it is below zero whenever any
   case is.
   **Setup money that may not come back is a loss too** (review
   requirements-017 F-073; analyst reading of Q-148 with Q-150, for komy
   to confirm). A farmer whose setup money does not come back within 3
   years has lost money on any plain reading, even when the farm earns a
   little each month. So a second fixed line, also starting with komy's
   words, is shown wherever the plan's own figures say the setup money
   may not come back within 36 months (proposed English wording: "You
   could lose money: your setup money may not come back within 3
   years."; the setup-loss line; final words with the translator and the
   lawyer; joins the Q-070 list). It is true whenever it is shown, since
   it is shown only where a case's setup money does not come back within
   36 months. It sits:
   - beside **the payback line** whenever that line says "not within 3
     years", in either of its forms ("about N months, or not within 3
     years in a bad case", or "not within 3 years");
   - beside a **first-year case**, as set out next;
   - beside a **case of a way's profit in the comparison**, as set out
     under "The comparison" below.
   **The first-year figure** takes away the whole setup cost (Q-150), so
   it is often below zero in every case, even when the farm earns money
   each month (for layers, about 5 months of rearing come before any
   eggs, SRC-061). Beside each case of the first-year figure that is
   below zero exactly one line is shown, the first that applies:
   - if the same case's profit per month once the birds produce is below
     zero, the loss line, since that case is a running loss;
   - if the same case's setup money does not come back within 36 months
     (worked out as "The first-year figure and when the setup money
     comes back" says; this includes a monthly profit of exactly zero,
     which never pays the setup back), the setup-loss line;
   - otherwise (monthly profit zero or more and the setup money back
     within 36 months in that case), a fixed line says the figure is
     below zero because the setup money has not yet come back, and
     points to the payback line (proposed English wording: "Below zero
     because your setup money has not yet come back in the first year.
     See when it comes back below."; the setup-not-yet-back line; final
     words with the translator and the lawyer; joins the Q-070 list).
     It is shown only for a case whose setup money is back to stay by
     month 36 (Q-162), so it never says the money comes back when the
     plan's own figures say it may not; a case whose running total is
     below the setup cost at month 36, even one that reached it earlier,
     gets the setup-loss line instead (review requirements-019 F-079).
     When the case's running total reached the setup cost within the
     first 12 months and is below it again at month 12, the words "has
     not yet come back" would not be true, so a **setup-dipped line**
     takes its place (analyst proposal, for komy to confirm; proposed
     English wording: "Below zero because your setup money came back but
     dropped again while you raise new birds. See when it is back to stay
     below."; final words with the translator and the lawyer; joins the
     Q-070 list).
   For example (made-up), a layer plan whose bad-case monthly profit is
   KES 500 and whose bad case does not pay back within 36 months, while
   the typical and good cases pay back in 20 and 15 months, shows: no
   loss line beside monthly profit; the setup-loss line beside the
   bad-case first-year figure; the setup-not-yet-back line beside the
   typical and good first-year figures; and the payback line "about 15
   to 20 months, or not within 3 years in a bad case" with the
   setup-loss line beside it. Here "pay back in 20 and 15 months" means
   back to stay from those months (Q-162).
   **A mixed plan** (review requirements-017 F-074; analyst reading, for
   komy to confirm). The first-year figure and the payback line are for
   the whole plan only, so the monthly profit that decides the line
   beside a whole-plan first-year case is **the whole plan's total
   profit per month** in the same case, and "does not come back within
   36 months" uses the whole-plan payback in the same case. A mix's
   total profit per month is the sum of each type's profit per month
   once that type produces, each an average over that type's own cycle
   ("The flock cycle" below), so it is an average that applies **from
   the month every type in the plan has started selling** (the first
   sales of the type that sells last, for example the layers' first eggs
   at about month 5 when broilers sell at about 5 to 6 weeks; SRC-061).
   It is not a figure for any single month: within the cycle a layer
   flock has months with no eggs while a new flock is reared. **Its
   label names that start month** (review requirements-018 F-078;
   analyst proposal for the English wording, for example "Whole plan,
   per month from about month 5, when the layers start laying: the
   average over each type's cycle"; the month is the month, counted
   from the arrival of the first birds, in which the first sales fall
   at the tables' typical time to first sales, so a label never names a
   start before the first sales (komy's ruling of 2026-12-12, Q-181),
   a timing the tables give and FR-003 allows; final words with the
   translator and the lawyer; joins the Q-070 list), and **each type's
   own monthly label names its own start too**, by the same rule (from
   about week 6 for broilers, from about month 5 for layers from
   day-old chicks, from about month 6 for kienyeji from day-old chicks,
   Q-181), so the farmer can
   see that the total does not describe the months before. The months
   before that start, when only some types sell or none do, are not
   part of the monthly figure; they are counted month by month in the
   whole-plan first-year figure and payback line, which start at the
   arrival of the first birds of any type. Each type's own profit per month still
   carries the loss line beside each of its cases below zero, so a type
   that loses money is shown as such even when the whole plan's total
   does not.
   **The comparison** (review requirements-017 F-074; analyst reading,
   for komy to confirm). Each way's profit in the rent versus lease
   versus build comparison is a profit per month once the birds produce:
   income less running costs, rent or lease included where the way has
   it; **the setup cost is not taken away** (each way's setup cost is
   shown beside it as its own three-case figure, and its label says so).
   The same rule then applies to each way and each case: the loss line
   when that way's profit is below zero; otherwise the setup-loss line
   when that way's setup cost does not come back within 36 months,
   counted month by month from the arrival of the first birds as the
   payback line is (that way's payback is worked out for this test only
   and is not shown as a figure); otherwise no line. In a mix each way's
   profit is its whole-plan total, as above.
   No other figure carries any of these lines: costs and income cannot
   go below zero, and "about X more" is not a profit.
2. **No derived number without its sources.** A derived figure that would
   need a table value with no recorded published source shows no number
   and the fixed "no reliable published figure" line (FR-020), for example
   the profit of the "rent a ready-built house" way when ready-built rent
   has no source.
3. **The rule is checkable.** The test fixtures include at least one
   made-up plan whose bad case is a loss (VER-002, VER-005, VER-032,
   VER-033) and at least one made-up layer plan whose profit per month is
   above zero in all three cases while its first-year figure is below
   zero in all three (the setup fixture; VER-002, VER-005, VER-032); at
   least one made-up layer plan whose profit per month is zero or more in
   every case while its bad case does not pay back within 36 months and
   its typical and good cases do (the no-payback fixture; VER-002,
   VER-005, VER-032); at least one made-up mix of broilers and layers
   whose bad-case broiler profit per month is below zero while the
   bad-case whole-plan total is above it (the mixed fixture; VER-005);
   and at least one made-up comparison whose build way has profit per
   month above zero in every case but does not pay back its setup within
   36 months in the bad case (the comparison fixture; VER-033); at
   least one made-up layer plan from day-old chicks whose typical case
   pays back only after the first flock's spent hens are sold, and whose
   bad case would pay back within 36 months if the hens were assumed to
   keep laying but does not under the flock cycle (the late-payback
   fixture; VER-002, VER-005, VER-032; review requirements-018 F-077);
   the mixed fixture is used in VER-002 as well as VER-005 (review
   requirements-018 observation); at least one made-up improved
   kienyeji plan from day-old chicks (the kienyeji fixture; VER-002,
   VER-005, VER-032; Q-161); at least one made-up layer plan from
   day-old chicks whose good case's running total first reaches the
   setup cost before the first flock is sold, falls below it during the
   rearing gap that follows and is back to stay later, within 36 months
   (the dip fixture; VER-002, VER-005, VER-032; review requirements-019
   F-079, requirements-020 F-080); at least one made-up layer plan
   started as birds ready to lay whose bad case's running total first
   reaches the setup cost in the month of its second spent-hen sale,
   falls below it in the rearing gap that follows and is still below it
   at month 36, when the new flock has just started laying (the
   ready-to-lay gap fixture; VER-002, VER-005, VER-032; F-079, F-080);
   and at least one made-up broiler case that reaches the setup cost by
   month 11 and is below it at month 12 (the setup-dipped check; VER-002;
   review requirements-020 observation); the month-by-month tables and
   expected lines for these three are set out under "The first-year
   figure and when the setup money comes back"; every
   three-case figure equals the three-case rule applied to the table
   values, and each of the three exceptions equals its good-case and
   bad-case values as stated here.

**The first-year figure and when the setup money comes back** (Q-150,
"Yes, show payback (Recommended)"). The first-year figure is after setup
costs: income less running costs over the first 12 months, less the setup
cost (analyst reading of "12 months": from the arrival of the first
birds), shown as three cases. The plan also says when the setup money
comes back, as a range of months ("your setup money comes back in about
14 to 30 months", made-up), or "not within 3 years" when it does not
come back within 36 months. Analyst readings joining Q-148 and Q-150, for
komy to confirm (review requirements-016 F-067):
- **When the months start and what they count.** The running total is
  the income less running costs, added up month by month **from the
  arrival of the first birds** (the same start as the first-year
  figure). Rearing months with costs and no sales count and delay the
  payback. **The setup money is back to stay** (Q-162, "Payback: When it
  stays back (Recommended)"; review requirements-019 F-079) in the
  earliest month at whose end the running total is at or above the setup
  cost **and stays at or above it at the end of every later month
  through month 36**. That month is the case's payback month. A case
  with no such month, which is exactly a case whose running total is
  below the setup cost at the end of month 36, does not pay back within
  36 months, even if the total reached the setup cost earlier; it gets
  "not within 3 years" and the setup-loss line. Under the flock cycle
  the running total falls in every rearing gap, so the first month it
  reaches the setup cost (its **first-reach month**) can come before the
  payback month; a case whose total reaches the setup cost and later,
  within 36 months, falls below it again **dips**.
- **What the first-year figure and the payback line say together**
  (corrected after F-079; the earlier claim that they "never disagree"
  did not hold under the flock cycle). These hold: a case whose payback
  month is 12 or earlier has a first-year figure of zero or more; a case
  whose first-year figure is zero or more but whose payback month is
  later than 12, or none, reached the setup cost within the first year
  and then dipped, and the payback line's dip form says so; a case whose
  first-year figure is below zero carries the line the rule under "How
  money ranges are built" point 1 gives, and the setup-not-yet-back line
  only where its total had not reached the setup cost by month 12 and is
  back to stay by month 36, the setup-dipped line where it had reached
  it and is back to stay by month 36, the setup-loss line where it is not
  back to stay by month 36. So no line beside a first-year case
  contradicts the payback line.
- **How it is shown.** One two-ended range, not three cases ("How money
  ranges are built"): from the good case's months to the bad case's;
  when only the bad case does not come back within 36 months, the line
  says "about N months, or not within 3 years in a bad case"; when even
  the good case does not, it says "not within 3 years". Whenever it says
  "not within 3 years", in either form, the setup-loss line ("You could
  lose money: your setup money may not come back within 3 years.") sits
  beside it (review requirements-017 F-073). **When even the good case
  does not come back** (the line says just "not within 3 years"), the
  setup-loss line takes a stronger form, since every case of the plan's
  own figures says so (review requirements-018 observation; analyst
  proposal, for komy to confirm; proposed English wording: "You could
  lose money: on these figures your setup money does not come back
  within 3 years, even in a good case."; final words with the translator
  and the lawyer; joins the Q-070 list). The same form is used beside
  each first-year case of such a plan; the milder form stays wherever
  at least one case does pay back. The months shown are always payback
  months (back to stay), never first-reach months.
- **The dip form of the payback line** (Q-162: "if it comes back and
  then dips the plan says so plainly"; Q-165 (a), "Wording: Yes to both
  (Recommended)", reopened at Gate 2 on 2026-12-11; analyst proposal for
  the rest of the form, for komy to confirm). When at least one case
  dips, the payback line **first gives the payback months** in the forms
  above with "back to stay", **then the dip sentence** (proposed English
  wording: "Your setup money is back to stay in about N to M months." or
  "... in about N months, or not within 3 years in a bad case." or "On
  these figures your setup money is not back to stay within 3 years.",
  followed by "It may come back around month R but drop below again
  while you raise new birds."; final words with the translator and the
  lawyer; joins the Q-070 list). R is the earliest first-reach month
  among the cases that dip, a timing worked from the tables like the
  start month in a profit label. **When only one case dips, the dip
  sentence names that case** (Q-165 (a)): "In a good case, it may come
  back around month R ...", "In a typical case, it may come back around
  month R ..." or "In a bad case, it may come back around month R ...",
  so that R is never read as true of every case. When two or three cases
  dip, the dip sentence names no case and R is the earliest of their
  first-reach months (analyst reading: Q-165 (a) speaks only of one case
  dipping). The setup-loss line
  sits beside the payback line whenever it says "not within 3 years" or
  "not back to stay within 3 years", as above. In a mix the whole-plan
  running total decides, as for the plain form.
- **The restock line** (Q-163, "Restock: Yes, show restock money
  (Recommended)"; review requirements-019 F-079). For each layer or
  improved kienyeji flock in the plan whose hens are spent and a new
  flock started within the 36 months, the plan shows a fixed line
  (proposed English wording from komy's answer to Q-165 (b), which
  supersedes Q-163's "At about month X ...": "By about month X (counted
  from when your first birds arrive) you will need about KES A to B for
  new chicks and feed."; final words with the translator and the lawyer;
  joins the Q-070 list). Analyst readings,
  for komy to confirm: X is the month the new flock's chicks arrive in
  the case where that comes earliest (the bad case, spent at 72 weeks),
  rounded down to a whole month and counted from the arrival of the
  first birds, so the farmer is warned no later than the earliest case;
  A to B is one two-ended range from the good case to the bad case of
  the new flock's day-old chicks, feed and other running costs from the
  chicks' arrival to the new flock's first egg (the months with no
  eggs), from the same tables as every other figure, dated and flagged
  when old (FR-020); the spent hens' sale is **not** taken off, since
  the farmer must find the money when the chicks arrive and the sale is
  counted in the profit figures already, and the line's label says so
  (analyst proposal: "the money from selling your old hens is not taken
  off"). There is one line per restock whose chicks arrive within the 36
  months in the earliest case, so a plan can have two (for example
  layers from day-old chicks at about months 17 and 34 in a bad case;
  layers bought ready to lay at about months 12 and 29). The restock money
  is **not counted in the budget check** ("How much fits", Q-143, Q-149);
  the line says nothing about whether the farmer's money is enough.
  Broilers get no restock line: each batch's chicks are running costs
  within the batches a year. In a mix, each layer or kienyeji type has
  its own line. Like the payback line, the restock line is not a profit
  and carries none of the loss lines.
- **Months after month 36** (review requirements-020 observation;
  analyst reading, for komy to confirm). The running total, the
  first-year figure, the payback line and the profit figures count only
  months 1 to 36: a cost or income that falls after month 36 is not in
  them. The restock line is different, because it tells the farmer what
  money to find when the chicks arrive: its A to B covers the new
  flock's costs from the chicks' arrival to its first egg even where
  that runs past month 36 (for example the bad case's second restock
  from day-old chicks at about month 34, whose first egg comes at about
  month 38 to 39). Such a line's label says so (analyst proposal:
  "this includes months after the 3 years shown above"; final words with
  the translator and the lawyer; joins the Q-070 list).
- **The two fixtures for F-079 and their expected lines** (made-up
  figures; VER-002, VER-005, VER-032; reworked after review
  requirements-020 F-080 so that every month follows "The flock cycle"
  and the back-to-stay rule). **How the tables below are worked**
  (analyst reading for the fixtures; the exact part-month rule is set at
  Gate 4): month 1 starts when the first birds arrive and a month is
  365/12 days (about 4.35 weeks); an event falls in the month that
  holds its day (the elapsed months are given in brackets); a month
  that is partly rearing and partly laying, or holds a sale or a chick
  arrival, is split by days and rounded to whole thousands; the tables
  give a laying rate, not a curve, so every full laying month earns the
  same. All money is in KES thousands, made up. "Total" is the running
  total (income less running costs, added up from month 1) at the end of
  the month. The made-up tables at Gate 4 must give these monthly
  figures; at every month that decides a result the total is at least
  KES 10,000 from the setup cost, so a small change in the part-month
  rule does not change the expected lines.

  (i) **The dip fixture**: layers from day-old chicks. Made-up values
  per case (good / typical / bad): chicks 80 / 90 / 100; rearing cost a
  month 160 / 165 / 170; laying month net 150 / 135 / 130; spent-hen sale
  370 / 350 / 334; setup cost 1,250 / 1,350 / 1,400; first egg at 18 /
  19 / 20 weeks of age; spent at 80 / 76 / 72 weeks; house empty 7 / 10 /
  14 days. Event months from "The flock cycle": good: first egg month 5
  (4.1), hens sold month 19 (18.4), new chicks month 19 (18.6), new first
  egg month 23 (22.8), second sale after month 36 (37.1); typical: first
  egg month 5 (4.4), sold month 18 (17.5), chicks month 18 (17.8), new
  first egg month 23 (22.2), second sale and chicks month 36 (35.3,
  35.6); bad: first egg month 5 (4.6), sold month 17 (16.6), chicks month
  18 (17.0), new first egg month 22 (21.6), second sale month 34 (33.6),
  chicks month 35 (34.1).

  | Case | Months | What happens | Net each month | Total at end |
  | --- | --- | --- | --- | --- |
  | Good | 1 | chicks arrive; rearing | -240 | -240 |
  | Good | 2 to 4 | rearing | -160 | -720 |
  | Good | 5 | first egg | +106 | -614 |
  | Good | 6 to 18 | laying | +150 | 436 at 12; 1,186 at 17; 1,336 at 18 (first reaches 1,250) |
  | Good | 19 | part laying; hens sold; new chicks | +294 | 1,630 |
  | Good | 20 to 22 | rearing, no eggs | -160 | 1,470; 1,310; 1,150 (below 1,250) |
  | Good | 23 | new first egg | -93 | 1,057 (below) |
  | Good | 24 | laying | +150 | 1,207 (below) |
  | Good | 25 to 36 | laying | +150 | 1,357 at 25 (back to stay); 3,007 at 36 |
  | Typical | 1 | chicks arrive; rearing | -255 | -255 |
  | Typical | 2 to 4 | rearing | -165 | -750 |
  | Typical | 5 | first egg | +23 | -727 |
  | Typical | 6 to 17 | laying | +135 | 218 at 12; 893 at 17 |
  | Typical | 18 | part laying; hens sold; new chicks | +296 | 1,189 (highest before the gap, below 1,350) |
  | Typical | 19 to 22 | rearing, no eggs | -165 | 529 |
  | Typical | 23 | new first egg | +77 | 606 |
  | Typical | 24 to 35 | laying | +135 | 1,281 at 28; 1,416 at 29 (first reaches 1,350, back to stay); 2,226 at 35 |
  | Typical | 36 | part laying; hens sold; new chicks | +242 | 2,468 |
  | Bad | 1 | chicks arrive; rearing | -270 | -270 |
  | Bad | 2 to 4 | rearing | -170 | -780 |
  | Bad | 5 | first egg | -51 | -831 |
  | Bad | 6 to 16 | laying | +130 | 79 at 12; 599 at 16 |
  | Bad | 17 | part laying; hens sold | +408 | 1,007 (highest before the gap, below 1,400) |
  | Bad | 18 | new chicks; rearing, no eggs | -265 | 742 |
  | Bad | 19 to 21 | rearing, no eggs | -170 | 232 |
  | Bad | 22 | new first egg | -60 | 172 |
  | Bad | 23 to 33 | laying | +130 | 1,342 at 31; 1,472 at 32 (first reaches 1,400, back to stay); 1,602 at 33 |
  | Bad | 34 | part laying; hens sold | +412 | 2,014 |
  | Bad | 35 | new chicks; rearing, no eggs | -260 | 1,754 |
  | Bad | 36 | rearing, no eggs | -170 | 1,584 (still above 1,400) |

  So: the good case first reaches its setup cost at month 18, the last
  full laying month, stays above it through the spent-hen sale in month
  19, is below it at the end of months 22, 23 and 24 (the rearing gap
  and the new flock's first laying month) and is back to stay from month
  25; the typical case is back to stay from month 29 and the bad case
  from month 32, neither dipping; no case reaches its setup cost by month
  12, and every first-year figure is below zero (good 436 less 1,250,
  typical 218 less 1,350, bad 79 less 1,400). Profit per month over a
  whole cycle (first egg to the next flock's first egg) is above zero in
  every case, since each cycle's laying months earn more than its gap
  costs. Expected: the payback line "Your setup money is back to stay
  in about 25 to 32 months. In a good case, it may come back around
  month 18 but drop below again while you raise new birds." (never
  "about 18 to 32 months"; the good case is named because it is the only
  case that dips, Q-165 (a)), with no setup-loss line; the setup-not-yet-back line beside
  each first-year case; no loss line; two restock lines, at the bad
  case's chick-arrival months, about month 17 (17.0, rounded down) and
  about month 34 (34.1), the second labelled as running past the 3 years.

  (ii) **The ready-to-lay gap fixture**: layers bought ready to lay at
  19 weeks of age (one made-up arrival age for every case). Made-up
  values per case (good / typical / bad): the birds bought, counted in
  month 1, 800 / 850 / 900; chicks for the new flocks 80 / 90 / 100;
  rearing cost a month 160 / 165 / 170; laying month net 150 / 135 /
  125; spent-hen sale 370 / 350 / 334; setup cost 1,500 / 1,600 / 1,700;
  first egg of a new flock 18 / 19 / 20 weeks after its chicks arrive;
  spent at 80 / 76 / 72 weeks of age; house empty 7 / 10 / 14 days.
  Event months: good: sold month 15 (14.0), chicks month 15 (14.3), new
  first egg month 19 (18.4), second sale and chicks month 33 (32.7,
  32.9), next first egg after month 36 (37.1), so the good case is in
  its second rearing gap at month 36; typical: sold month 14 (13.1),
  chicks month 14 (13.4), new first egg month 18 (17.8), second sale
  month 31 (30.9), chicks month 32 (31.3), next first egg month 36
  (35.6); bad: sold month 13 (12.2), chicks month 13 (12.7), new first
  egg month 18 (17.3), second sale and chicks month 30 (29.2, 29.7), next
  first egg month 35 (34.3), so the bad case is laying again at month 36.

  | Case | Months | What happens | Net each month | Total at end |
  | --- | --- | --- | --- | --- |
  | Good | 1 | birds bought; laying | -650 | -650 |
  | Good | 2 to 14 | laying | +150 | 1,000 at 12; 1,300 at 14 |
  | Good | 15 | part laying; hens sold; new chicks | +179 | 1,479 (highest before the gap, below 1,500) |
  | Good | 16 to 18 | rearing, no eggs | -160 | 999 |
  | Good | 19 | new first egg | +23 | 1,022 |
  | Good | 20 to 32 | laying | +150 | 1,472 at 22; 1,622 at 23 (first reaches 1,500, back to stay); 2,972 at 32 |
  | Good | 33 | part laying; hens sold; new chicks | +377 | 3,349 |
  | Good | 34 to 36 | rearing, no eggs | -160 | 2,869 (still above 1,500) |
  | Typical | 1 | birds bought; laying | -715 | -715 |
  | Typical | 2 to 13 | laying | +135 | 770 at 12; 905 at 13 |
  | Typical | 14 | part laying; hens sold; new chicks | +185 | 1,090 (highest before the gap, below 1,600) |
  | Typical | 15 to 17 | rearing, no eggs | -165 | 595 |
  | Typical | 18 | new first egg | -111 | 484 |
  | Typical | 19 to 30 | laying | +135 | 1,564 at 26; 1,699 at 27 (first reaches 1,600, back to stay); 2,104 at 30 |
  | Typical | 31 | part laying; hens sold | +476 | 2,580 |
  | Typical | 32 | new chicks; rearing, no eggs | -211 | 2,369 |
  | Typical | 33 to 35 | rearing, no eggs | -165 | 1,874 |
  | Typical | 36 | new first egg | -56 | 1,818 (still above 1,600) |
  | Bad | 1 | birds bought; laying | -775 | -775 |
  | Bad | 2 to 12 | laying | +125 | 600 at 12 |
  | Bad | 13 | part laying; hens sold; new chicks | +200 | 800 (highest before the gap, below 1,700) |
  | Bad | 14 to 17 | rearing, no eggs | -170 | 120 |
  | Bad | 18 | new first egg | +48 | 168 |
  | Bad | 19 to 29 | laying | +125 | 1,543 at 29 |
  | Bad | 30 | part laying; hens sold; new chicks | +209 | 1,752 (first reaches 1,700) |
  | Bad | 31 to 34 | rearing, no eggs | -170 | 1,582; 1,412; 1,242; 1,072 (below) |
  | Bad | 35 | new first egg | +39 | 1,111 (below) |
  | Bad | 36 | laying | +125 | 1,236 (below 1,700 at month 36) |

  So: the good and typical cases are back to stay from months 23 and 27
  without dipping (each stays below its setup cost through its first
  gap and, once there, stays above it through its second); the bad
  case's total first reaches its setup cost at month 30, the month of
  its second spent-hen sale, falls below it in its second rearing gap
  and is still below it at month 36, when the new flock has laid for
  about two months but has not yet made up the rearing cost; no case
  reaches its setup cost by month 12, and every first-year figure is
  below zero (good 1,000 less 1,500, typical 770 less 1,600, bad 600
  less 1,700). Profit per month over a whole cycle is above zero in
  every case. Expected: the payback line "Your setup money is back to
  stay in about 23 to 27 months, or not within 3 years in a bad case. In
  a bad case, it may come back around month 30 but drop below again
  while you raise new birds." (the bad case is named because it is the
  only case that dips, Q-165 (a)) with the setup-loss line beside it; the
  setup-loss line beside the bad-case first-year figure, never the
  setup-not-yet-back line; the setup-not-yet-back line beside the
  typical and good first-year cases; no loss line; two restock lines, at
  the bad case's chick-arrival months, about month 12 (12.7, rounded
  down) and about month 29 (29.7).

  (iii) **The setup-dipped check** (rebuilt after review
  requirements-020: under "The flock cycle" no layer or kienyeji case
  can reach the setup cost by month 11 and be below it at month 12,
  because month 12 is a laying or spent-hen-sale month in every layer
  and kienyeji case, from day-old chicks or ready to lay, so with
  realistic values (a spent-hen sale larger than the new chicks and a
  part month of their feed) the total does not fall in it; broiler totals do fall between batch sales). A
  made-up broiler plan, typical case: setup cost 550; running costs 40
  every month; each batch sells for 200 in its sale month; first sale at
  5.5 weeks (day 38.5), then one every 73 days (5 batches a year), so
  sales fall in months 2, 4, 7, 9, 11, 14, 16 and 19 (days 38.5, 111.5,
  184.5, 257.5, 330.5, 403.5, 476.5, 549.5) and on every 73 days after.

  | Months | What happens | Net each month | Total at end |
  | --- | --- | --- | --- |
  | 1 | chicks; feed | -40 | -40 |
  | 2 | sale | +160 | 120 |
  | 3 | feed | -40 | 80 |
  | 4 | sale | +160 | 240 |
  | 5 to 6 | feed | -40 | 160 |
  | 7 | sale | +160 | 320 |
  | 8 | feed | -40 | 280 |
  | 9 | sale | +160 | 440 |
  | 10 | feed | -40 | 400 |
  | 11 | sale | +160 | 560 (first reaches 550) |
  | 12 | feed | -40 | 520 (below 550) |
  | 13 | feed | -40 | 480 (below) |
  | 14 | sale | +160 | 640 (back to stay) |
  | 15 | feed | -40 | 600 |
  | 16 | sale | +160 | 760 |
  | 17 to 18 | feed | -40 | 680 |
  | 19 | sale | +160 | 840 |

  After month 14 the lowest total of each later stretch between sales
  only rises (600, 680, then higher), so the case is back to stay from
  month 14. Its first-year figure is 520 less 550, below zero, and its
  total had reached the setup cost at month 11: the setup-dipped line,
  not the setup-not-yet-back line, sits beside its typical first-year
  case. This check is made up to test the rule: it needs a broiler house
  that pays back within about a year, which the sources make rare
  (SRC-061), so it is not an example to show komy.

  (iv) **The two-dip variant of the dip fixture** (twelfth pass, review
  requirements-022 observation; made-up, to test the unnamed form of the
  dip sentence). Every value and every monthly total are those of the dip
  fixture (i) and its table, except the setup costs, which are good
  1,100, typical 1,160 and bad 1,400 (the bad case unchanged). Read from
  that table: the good case first reaches 1,100 at month 17 (1,186; month
  16 is 1,036), stays above it through month 22 (1,150), is below it at
  month 23 (1,057) and is back to stay from month 24 (1,207); the typical
  case first reaches 1,160 at month 18 (1,189; month 17 is 893), is below
  it from month 19 to month 27 (1,024 at 19, 529 at 22, 1,146 at 27) and
  is back to stay from month 28 (1,281); the bad case is back to stay
  from month 32 without dipping, as in (i). So two cases dip, and the
  cases stay in order (24, 28, 32). No case reaches its setup cost by
  month 12 and every first-year figure is below zero (good 436 less
  1,100, typical 218 less 1,160, bad 79 less 1,400). Expected: the payback
  line "Your setup money is back to stay in about 24 to 32 months. It may
  come back around month 17 but drop below again while you raise new
  birds." (no case named, because two cases dip; R is 17, the earliest of
  the dipping cases' first-reach months, the good case's; reading 57),
  with no setup-loss line; the setup-not-yet-back line beside each
  first-year case; no loss line; the same two restock lines as (i).

  **Whether the cases stay in order** (review requirements-020
  observation). The payback line's forms assume the good case is back to
  stay no later than the typical case, and the typical no later than
  the bad case. Under the flock cycle each case has its own sale and
  restock months, so this is no longer automatic; the analyst found no
  realistic table values that break it. Gate 4 tests the order on the
  approved tables for each bird type and flock start, and if it ever
  fails the planner shows no payback line for that plan and treats it as
  a table error for komy to look at (analyst proposal, for komy to
  confirm).
- **Counted through the flock cycle** (Q-160; review requirements-018
  F-077). Both the first-year figure and the payback count follow "The
  flock cycle" below month by month, not a steady monthly figure: no
  eggs in rearing months, eggs in laying months, the spent hens' income
  in the month they are sold, the new flock's chicks, feed and other
  costs in the months they fall, broiler income in the month each batch
  is sold and none in the empty weeks between batches (analyst reading).
  A flock started as birds ready to lay can reach the end of its laying
  period within the first 12 months, so the first-year figure follows
  the cycle too.
- **A mixed plan.** The two figures that take away the setup cost, the
  first-year figure and the payback line, are shown once, for the whole
  plan: the total setup cost of every type and of the shared places,
  against the total income less running costs of every type, counted
  from the arrival of the first birds of any type. They are not shown
  per type, because the shared places (feed store, water point, manure
  shed, clean-entry point) cannot be split between types without a rule
  the sources do not give. Every other money figure of a mixed plan is
  shown per type and in total (BR-014). **Running costs in a mix**
  (review requirements-018 observation; analyst reading, for komy to
  confirm): each type's monthly profit, and so its own loss line, needs
  every running cost to belong to one type. The tables hold each running
  cost per bird type (per bird, per house or per batch of that type).
  If at Gate 3 or 4 a running cost can only be sourced for the whole
  farm (for example one worker for all houses), it is not split by an
  invented rule: it is shown as its own "shared" line, counted in full
  in the whole-plan total, first-year figure and payback, and each
  type's monthly profit is then labelled "before shared costs". A split
  rule, if wanted, is komy's choice.

**The flock cycle** (Q-160, "Sell spent hens, new flock (Recommended)";
review requirements-018 F-077). What the money figures assume happens
when a flock ends, within the 36-month money view:
- **Layers.** Hens lay from their first egg at about 18 to 20 weeks of
  age (SRC-061, medium) until they are spent at about 72 to 80 weeks of
  age, about 12 to 13 months of lay (SRC-061: breeder guides and
  Australia about 72 weeks; a Kenyan vet "12 months of good laying";
  some Kenyan farms keep hens to 80 to 90 weeks; "No Kenyan rule for
  when to sell hens was found"; medium-low). komy's answer puts this at
  about 18 months from day-old chicks; 72 to 80 weeks is about 17 to 18.5
  months. The spent point is the hens' age, not the time since they
  arrived (analyst reading, reading 51): for example, hens bought ready
  to lay at about 18 to 20 weeks of age are sold about 52 to 62 weeks
  after they arrive, about month 12 to 14 of the plan, not month 18; the
  new flock then lays from about month 17 to 19, and is spent in its turn
  at about month 29 to 33. The hens still alive (after the laying-year deaths, 8 to 12
  per cent, SRC-061, low) are then **sold as spent hens, and that income
  counts**, at KES 380 to 400 a bird (SRC-059 and SRC-060: Kiambu, 2022
  only, the only source found; **low confidence and old**, so FR-020's
  old-figure flag applies, and SRC-060 marks it "placeholder, please
  check locally"). **A new flock is then reared**: its day-old chicks,
  feed to point of lay (6 to 9 kg a bird, SRC-061, medium), deaths to
  point of lay (5 to 10 per cent, SRC-061, low), vaccination range and
  other running costs count in the months they fall, as for the first
  flock; SRC-063 cross-checks the total rearing cost at about KES 850 to
  900 a bird to point of lay (Kiambu, 30 July 2024, page read). **No
  eggs** come from the sale of the old hens to the new flock's first
  egg: the new flock's 18 to 20 weeks to first egg plus the empty-house
  time after cleaning, 7 to 14 days (SRC-061 gives this for broiler
  houses and found no length for layer houses, "full clean between
  flocks (length not sourced)"; used for layer houses as an analyst
  reading, low), about 19 to 22 weeks in all, which is komy's "about 5
  months". The cycle then repeats until month 36. The new flock is
  reared from day-old chicks whatever the first flock's start (analyst
  reading of Q-160's "about 5 months with no eggs"). **Which end each
  case uses** (analyst proposal, for komy to confirm): the bad case the
  earlier end of lay (72 weeks), the low spent-hen price and the longer
  gap; the good case 80 weeks, the high price and the shorter gap; the
  typical case each value's typical value ("The three cases").
- **Broilers.** Each batch is sold at about 5 to 6 weeks; the house then
  stands empty 7 to 14 days after cleaning (SRC-061, medium); the
  tables' batches a year (4 to 6, default 5 to 6, SRC-061, medium)
  already include those empty weeks and the other gaps a smallholder
  has (chick supply, cash, selling time). Nothing more is assumed.
- **Improved kienyeji** (Q-161, "Like layers, marked low
  (Recommended)"). No source gives how long kienyeji hens are kept or a
  kienyeji spent-hen price (SRC-061's table says "full clean between
  flocks (length not sourced)" and "2-3 meat batches a year (researcher
  arithmetic)", low). Kienyeji are therefore kept for eggs and **use the
  layer cycle figures** above, borrowed: spent and sold at about 72 to
  80 weeks of age, the layer laying-year deaths, a new flock reared from
  day-old chicks after the 7 to 14 days empty, the cycle repeating until
  month 36, and the same end for each case as for layers. **Time to
  first egg is kienyeji's own, one value** (review requirements-019
  observation; analyst reading of Q-151 and Q-149, for komy to confirm,
  reading 50): SRC-061 gives kienyeji age at first egg as 3 months (one
  source), 4.5 months (KARI, as summarised) and 5 months (a brochure),
  low. The table holds that range, and one value, the later end, **about
  5 months (about 22 weeks)**, is used for kienyeji everywhere a time to
  first egg is needed: the budget check's running costs until the first
  sales, the start month in the kienyeji profit label ("from about month
  6" for day-old chicks: the month in which the first eggs fall at about
  22 weeks, Q-181), and the month-by-month count in every case,
  for the first flock and each new flock. The months with no eggs
  between flocks are then about 23 to 24 weeks for kienyeji. A later
  first egg means more months of costs before income, so this value
  never makes a plan look better than its sources. Every borrowed value
  is **marked low confidence** whatever the layer value's own
  confidence, and every kienyeji plan carries a plain line saying so
  (analyst proposal, for komy to confirm; proposed English wording: "No
  published figure for how long improved kienyeji lay was found. These
  figures are borrowed from layers and may be wrong for your birds.";
  final words with the translator; joins the Q-070 list). The borrowing
  lasts until a kienyeji source is recorded or the vet's check (LC-1)
  gives a kienyeji figure; then the table version changes under FR-017.
  The old kienyeji hens' income counts as for layers, priced from the
  kienyeji mature-bird price (about KES 800 to 1,000, SRC-059, low), not
  the layer spent-hen price (analyst reading of PQ-161 option (a),
  reading 48 in "Notes for the lead"). Kienyeji egg numbers, feed and
  prices stay their own kienyeji table values; only the cycle is
  borrowed. The kienyeji profit-per-month label is the layer label, with
  the kienyeji start month.
- **What "profit per month once the birds produce" means** (analyst
  reading of Q-143 with Q-160, for komy to confirm). It is **the average
  per month over one whole cycle, counted from the first sales**: for
  layers from one flock's first egg to the next flock's first egg (the
  laying months, the spent-hen sale, then the months rearing the new
  flock with no eggs), income less running costs, divided by the
  cycle's months; for broilers a year of batches, empty weeks included,
  divided by 12. It is the same figure in every cycle, so it is one
  steady average, but it is not what any single month earns: laying
  months earn more and rearing months lose. This is the figure the loss
  line looks at, so a flock that earns only while laying but loses over
  the whole cycle shows "You could lose money". The first flock's own
  rearing before its first eggs is outside it, as Q-143 says ("once
  producing"), and is counted in the first-year figure and payback.

Every profit figure's label says plainly what is and
is not taken away, and for profit per month when it starts and what it
averages (analyst proposal: "first year: income less running
costs and less the setup cost"; for layers "per month from about month
5, when the hens start laying: the average over a whole flock cycle
(laying, selling the old hens, about 5 months rearing a new flock with
no eggs); income less running costs; the setup cost is not taken away";
for broilers "per month from about week 6, the first sale: the average
over a year of batches, empty weeks included; income less running
costs; the setup cost is not taken away"; for a mix the whole-plan
label in "A mixed plan" above; the start month or week comes from the
tables for the flock start the farmer chose; each way's
profit in the comparison carries the same "per month" label, with rent or
lease named where it applies; review requirements-018 F-077, F-078).

"Free", "public", "any farmer in Kenya", "add-on", "group buying unchanged"
and "existing tests unchanged unless the final packet allows a change" are
confirmed for I-002 (Q-034, SRC-026).

## Current process
1. A farmer who wants to start or grow a poultry unit asks komy, weekly by
   komy's account (SRC-006). How and about what is unknown (Q-014).
2. komy answers from experience. No tool, guide or record is used that we
   know of (Q-014). Kenyan press says most new entrants start without a cost
   analysis or feasibility study (SRC-061, excerpt only).
3. komy found inspiration in third-party images of a 1,500-layer house
   (SRC-007), seven labelled 3D-style house pictures and a Ghanaian rented
   versus self-built layer business plan (SRC-064); none is used as a rule
   or copied (Q-133).
4. At base SHA 1756d3c a layers-only planner exists on test copies: a form
   with budget bands, made-up rule tables marked "UNCHECKED", an
   answer-limits validator that refuses answers outside fixed ranges, a flat
   site sketch, and a stand-in in place of Claude; production keeps it
   switched off; on the hosted test copy it stays on with no end date
   (`00-brief.md` "Current state and evidence"; MANIFEST.md Approvals,
   handoff v018). Real farmers get no plan from it.

## Target process
1. The farmer opens the planner without signing in, from the "Farm planner"
   link on the public front page; signed-in roles also see it as a tab
   (Q-029, CON-001). It opens in Swahili first (Q-071); the whole planner is
   in English and Swahili (Q-015).
2. Before he submits he sees the warning (Q-004), the money warning (Q-128)
   and the notice: what is kept and for how long, that his answers go to
   Anthropic's Claude, that house sizes, bird type, bird numbers, part names
   and his county go to the named picture company, whose keeping period is
   not yet known, and the platform's privacy contact (FR-011). Whether he
   must tick to accept the warning is open (Q-027).
3. He enters, by typed numbers and fixed choices only (Q-021, Q-115): the
   length and width of the space he can build on, typed freely, in metres
   or feet (Q-045); his budget, typed freely in Kenya shillings (Q-115,
   Q-139); his county (not his exact location); which bird types he wants,
   layers, broilers or improved kienyeji, one or more (Q-006, Q-123), and
   the number of birds of each; water source; power; how the flock starts;
   how warm the area is; the ground; and his experience (Q-055). How the
   flock starts is asked for each bird type chosen, except broilers, which
   always start as day-old chicks; experience is asked once, with choices
   that fit every bird type (Q-141). He is never asked for his name or phone number
   (Q-007, Q-010). Length, width and budget are never refused for being
   too small or too large (Q-115); the number of birds of each type is
   from 20 to 5,000 (Q-154); only a missing or unreadable answer, or a
   bird number outside 20 to 5,000, is named (FR-009).
4. The fixed tables work out every number: houses, one per bird type or a
   walled section per type on the same plot (Q-137), the other places the
   plan needs, feed, water, equipment, materials, prices, costs, income and
   profit, each money figure as a range with its source and the month it was
   last checked (BR-002, BR-010, Q-008).
5. **Step 1, quick result** (Q-119): Claude writes, around those numbers, a
   space check (does the land hold the houses and the other places, and if
   not, what would fit), a budget check (is the money enough, and if not,
   about how much more), and rough money ranges (FR-002). The text is checked
   before it is shown (FR-003). He gets a private link (Q-010) and a confirm
   choice. When his land or money is far too small even for the smallest
   house, he is still offered the full plan for the birds he asked for, under
   the top line "Your land or money is not enough; you would need about X
   more" (Q-120, Q-138, FR-019). When some but not all birds fit, the plan
   is for the birds that fit, saying why and about how much more the number
   asked would need (Q-142, FR-015; "How much fits" under "Stated once").
6. **Step 2, after he says yes** (Q-119): the full mini business plan
   (FR-005): setup costs and running costs per month, including a
   "vaccination (plan with your vet)" cost range with no product, dose or
   schedule (Q-132), income and profit per month once the birds produce,
   plus a first-year figure after setup costs (Q-143, Q-150) and when the
   setup money comes back (Q-150), money figures as bad, typical and
   good cases (the payback line as one range of months) with "You could
   lose money" beside any running loss and wherever the setup money may
   not come back within 3 years ("How money ranges are built";
   Q-116, Q-148); a comparison of renting a ready-built poultry house, leasing land
   and building, and building on his own land (Q-121, FR-021); the
   step-by-step roadmap under the full health-tips rule (Q-011, Q-035); our
   exact labelled drawing to build from, with parts named and overall sizes
   only (Q-122, Q-127, FR-022); and up to 3 AI pictures, each saying it is
   for illustration only (Q-117, Q-125, Q-127, FR-023). Every result carries
   the warning, the money warning, the estimate line, the structure note and
   the county note (BR-001, BR-010, BR-002, BR-003, BR-008); the materials
   list carries the materials label (Q-145).
7. The plan is due for deletion 30 days after his last visit and gone from
   the platform within 31 days ("Stated once"). Anthropic's and the picture
   company's keeping are stated in the notice.
8. komy pays the Claude cost, capped exactly at KES 25,000 a month, with
   every step 1 plan setting aside enough for its step 2 (Q-012, Q-049,
   Q-074 A; BR-006, FR-008), and the AI pictures from a separate monthly
   picture budget that works the same way, its amount and the most one
   plan's pictures may cost set at the design stage with komy confirming
   (Q-135, Q-139; BR-011, FR-025). New step 1 plans are also limited per day
   (FR-018). komy sets the exchange rate by hand (Q-049).
9. komy updates chick, feed, egg, bird, cement and iron-sheet price ranges
   every 3 months and the rest once a year; every range shows the month it
   was last checked; a range more than 6 months old is flagged in the plan
   (Q-130, FR-020). A harm report pauses new plans and step 2 until komy has
   looked against the published sources and replaced any wrong number from a
   better published source (Q-129, FR-014).

## Exceptions and manual fallbacks
- **An answer is missing or cannot be read** (empty, not a number, zero or
  less, a bird number that is not a whole number, no bird type chosen): the
  planner names each such answer in one message, makes no AI request and
  shows no result (FR-009). Length, width and budget are never refused for
  being small or large (Q-115); a bird number outside 20 to 5,000 is named
  (Q-154). Fallback: the farmer corrects it, or asks komy.
- **Land or money far too small for even the smallest house:** the farmer
  still gets the result and, if he says yes, the full plan and pictures,
  drawn for the birds he asked for, under the top line "Your land or money
  is not enough; you would need about X more", with X from the fixed tables,
  never from the AI (Q-120, Q-138; FR-019). For money X is a range in KES
  (Q-143; "How much fits").
- **Some but not all of the birds asked fit the land or money:** the plan is
  for the birds that fit and says why and about how much more the number
  asked would need; in a mix each type is cut by the same share (Q-046,
  Q-115, Q-142; FR-015). When the same-share cut would push a type below
  its smallest house or below 20 birds, the far-too-small case above
  applies (analyst reading, "How much fits"; no plan is for fewer than 20
  birds of a type).
- **Water source "none":** the plan adds the water storage the birds need
  and says a water source must be ready first (Q-046, FR-015).
- **Power "none":** the plan uses nothing that needs power (Q-046, FR-015).
- **"Not sure" on flock start, warmth or ground:** the plan uses the
  setting the fixed tables name for "not sure"; the AI never guesses
  (FR-016).
- **Day-old chicks with power "none":** how warmth is given, and for how
  long, comes only from the fixed tables, with the warmth safety point
  (RISK-013, FR-016).
- **Wet or sloping ground:** placement follows the tables; a note tells the
  farmer to have drainage checked by his fundi; no foundation or raised
  floor design (Q-009, FR-016).
- **Other birds** (ducks, quails, turkeys): cannot be asked for; the bird
  type field offers only layers, broilers and improved kienyeji (Q-006).
- **Very small or very large bird numbers:** the number of birds of each
  type is from 20 to 5,000; a number outside is named with the allowed
  range, like an unreadable answer, with no result and no AI request
  (Q-154, FR-009). Q-115 freed length, width and budget only. A cut plan
  never goes below 20 birds of a type; when it would, the far-too-small
  case applies (F-070, "How much fits").
- **One house cannot hold all the birds of a type:** when one house of the
  largest size the tables allow for that type cannot hold its birds, the
  plan gives that type several houses (Q-154, BR-014); for example 5,000
  layers get several houses each no wider than the tables allow (about 8 m
  for a naturally ventilated house, SRC-063).
- **AI pictures stopped** (the picture company's privacy steps not done by
  the deadline, at most 3 months after launch or the first real sending,
  whichever comes first, Q-153, Q-157; the exception counting only if the
  lawyer's written check finds it adequate, Q-159): step 2 is shown
  with our drawing and no AI pictures, with the fixed line telling the
  farmer to use the measured drawing (analyst reading: the same line as
  for a failed picture, FR-023); new step 1 plans started during the stop
  set aside no picture money and are not held back by the picture budget,
  and never get AI pictures; plans started before the stop keep their
  set-aside and may get their pictures if the stop ends while they are
  kept (FR-023, FR-025; review F-071); pictures resume once the three
  steps are done. If the lawyer does not find the exception adequate,
  the stop lasts until he does.
- **A mixed plan:** each bird type gets its own house or walled section on
  the same plot, sized from its own tables (Q-137, BR-014).
- **A price range is more than 6 months old:** the plan still shows it,
  flagged as out of date (Q-130, FR-020).
- **No recorded published source for a figure** (for example the rent of a
  ready-built house, for which the evidence is one listing, SRC-061): the
  plan shows no number for it and says plainly that no reliable published
  figure was found (analyst reading of Q-008 with Q-030: no number without a
  source; FR-020, FR-021).
- **Siting and county approval:** no distances and no approval advice; the
  fixed county note on every result (Q-043, BR-008).
- **AI text service unavailable or its text fails the check:** "The planner
  is busy, please try again later"; nothing that failed is shown; counts and
  alerts as in FR-012 (Q-020, Q-041, Q-068). Unchanged.
- **Picture service unavailable, or a picture not made:** a failed picture
  never holds up the plan: step 2 is shown without the missing pictures,
  with a fixed line telling the farmer to use the measured drawing, and a
  missing picture is tried again at his next visit while the plan's
  picture set-aside lasts (Q-144, FR-023).
- **Monthly Claude cap reached:** (FR-008): new step 1 plans pause
  with the polite message, which names no end date, until a 7-day release
  frees enough room or the month changes (Kenya time); farmers who
  confirm their step 1 result within 7 days of their plan's start still
  get step 2 from the amount set aside. The step 2 set-aside of a plan not
  confirmed within 7 days of its start is released, as for the picture
  money; a farmer who confirms after that gets step 2 only if the cap has
  room at that moment, and otherwise sees a polite message and may press
  Confirm again later (Q-172). A Confirm pressed during a harm pause counts
  at the moment it is pressed, for both set-asides (Q-171). A step 1 result
  held back by a harm pause, whose farmer sees only the pause message and
  cannot press Confirm, keeps both its set-asides until 7 days after the
  resume (Q-173; FR-014). A Confirm kept during a harm pause is withdrawn
  when komy's recorded finding names a table version its step 1 used: at
  the first counted visit after the resume the step 1 is remade first,
  the farmer sees the corrected figures and must press Confirm again, and
  both set-asides stay set aside until 7 days after the resume, then are
  released if he has not confirmed, however often he visits (Q-174;
  FR-014).
- **Picture budget reached:** a new step 1 plan starts only if the picture
  budget can also set aside the per-plan picture limit; otherwise new
  plans pause with the polite message, which names no end date (Q-139,
  FR-025). Farmers who confirm within 7 days of their plan's start still
  get their pictures from the amount set aside, except that while
  pictures already running have passed the budget no picture starts:
  step 2 shows at once with the exact drawing and the "could not be made
  now" line, and the pictures are made automatically once room returns or
  the next month begins (Q-216, Q-217); and if a plan's pictures cost more
  than was held for them, so that its rest no longer covers a picture
  hold, or the rest falls short of a hold for any other reason, the rest
  is released and the missing picture waits for the month's free room
  (Q-218, Q-222; FR-023, FR-025). The set-aside of a plan
  not confirmed within 7 days of its start is released, the 7 days
  counting on through any harm pause and not moved by visits, so a pause
  caused by unconfirmed plans lasts at most about 7 days from the oldest
  of them; a pause caused by pictures already made lasts until the month
  changes. A farmer who confirms after his set-aside was released gets
  pictures only if the budget has room at that moment, judged once;
  otherwise his step 2 shows our drawing and the fixed "use the measured
  drawing" line, and no pictures follow later (Q-169, Q-170; FR-023,
  FR-025). A Confirm pressed during a harm pause counts at the moment it is
  pressed: the set-aside is kept from then, or the room check is made then
  (Q-171). The picture set-aside of a step 1 result held back by a harm
  pause is kept until 7 days after the resume (Q-173), and so is that of a
  Confirm kept during a harm pause and then withdrawn because komy's
  finding names a table version its step 1 used (Q-174). While AI pictures
  are stopped this check is not made and nothing is set aside (FR-025).
- **Daily limit reached:** unchanged (FR-018): at most 5 new plans a day per
  internet address (about 10 in practice, Q-073) and exactly 60 overall.
- **Private link lost:** the farmer starts again (Q-026 open).
- **Link opened after deletion; forwarded link; link pasted into a chat;
  names or phone numbers typed in; a signed-in party uses the planner:**
  unchanged (FR-004, RISK-005, FR-013; no free-text box, Q-021).
- **A plan is wrong and the farmer complains:** komy helps from what the
  farmer tells him, or opens a link the farmer chooses to send (Q-048).
  Reports are counted monthly; a report of harm to people or birds pauses
  new plans and step 2 until komy has looked against the published sources
  and, if a number was found wrong, until it is replaced from a better
  published source and the corrected table version is recorded and approved
  (Q-047, Q-076 a, Q-079 a, Q-129; FR-014, FR-017); held and shown results
  that used a number found wrong are handled as Q-077 b, Q-078 c and Q-081 a
  set out (FR-014). A remade step 2 gets new AI pictures only if the house
  details changed and the picture budget has room; otherwise it gets no new
  pictures (Q-144, FR-023).

## Kinds of number in a plan
BR-002 and FR-003 allow only these kinds of number in a plan or roadmap,
whether written in figures, in words (English or Swahili) or mixed. The
planner shows them in its own layout or fills them into slots; Claude's
text holds none of them outside a slot (FR-003, DEC-033), with one
exception: an ordinal next to a time word komy approves ("the fifth
week", "mwezi wa tano"), and not carrying an amount, about vaccination,
medicine or money, or about how long hens lay (as far as the reviewed
trigger list and the money slots show it), is not treated as a number
in Claude's text and is not compared with the tables (FR-003; Q-184,
Q-198 to Q-200, Q-204 to Q-208). Every
number of these kinds comes from the fixed tables; each table value records
its published source, the source's confidence, whether the full page was
read, and the month it was last checked, and komy approves each table
version (FR-017). **Which value a table uses** (Q-151, "Safer number
(Recommended)"): for money and bird results (prices, costs, laying rate,
deaths, growth, weeks to market and the other performance values) the
range spans all the recorded sources; for birds per square metre, warmth
and air (ventilation) the table uses the safer number for the birds (for
example about 3 rather than 5 layers per square metre where FAO and Kenyan
sources disagree; one jiko per 10 chicks rather than a seller's one per
about 300; SRC-061, SRC-063); a figure whose only source is a seller or a
search excerpt is used for those three kinds only if komy writes down why
(analyst reading: the option komy chose limits this to those three kinds,
though the recorded short answer does not repeat "for those three"); and
each value records its source and how far it can be trusted. The later checkers check their kinds after
launch (LC-1, LC-2). The labels inside the AI pictures are not checked
(Q-117, Q-127; FR-023).

| Kind of number | Example (made-up) | Comes from | Source and approval now | Later checker | State |
| --- | --- | --- | --- | --- | --- |
| Birds per square metre, house sizes, number of houses per type, number of birds that fit, per bird type | 3 layers per square metre; house 10 m by 6 m for 180 layers | fixed tables | published sources (SRC-058, SRC-063), the safer number where they disagree (Q-151), komy approves (Q-030) | vet or livestock officer (LC-1) | decided (Q-030, Q-118, Q-151, Q-154) |
| Sizes of the other places (feed store, water point, manure shed, clean-entry point with footbath) and their placement by ground | manure shed 3 m by 2 m | fixed tables | published sources, komy approves | vet or livestock officer (LC-1) | decided |
| Feed and water amounts, water storage when water is "none", ventilation sizes by warmth, brooding corner, warmth period, roadmap timings, per bird type | broilers sold at about 5 to 6 weeks | fixed tables | published sources (SRC-058, SRC-061), komy approves | vet or livestock officer (LC-1) | decided |
| Equipment counts (feeders, drinkers, nest boxes, perches, chick feeders and drinkers) | 8 feeders for 300 layers | fixed tables | published sources, komy approves | vet or livestock officer (LC-1) | decided |
| Materials quantities | number of iron sheets | fixed tables | published sources, komy approves; the materials label until LC-2 is done (Q-145, Q-146) | fundi or quantity surveyor (LC-2) | decided (Q-145) |
| Overall sizes on our drawing: each house and walled section, each named part's overall size, each other place | house 10 m by 6 m; dwarf wall about 0.9 m high | fixed tables | published sources (SRC-058), komy approves | vet (LC-1) for sizes; fundi (LC-2) | decided (Q-122); no beam or post size, post spacing, foundation depth or roof strength, ever (Q-009, Q-122) |
| Price ranges per item, always with unit and, for feed, bag size | day-old broiler chick about KES 100 to 130 | price table | published sources with the month last checked (SRC-060, SRC-063); komy refreshes (Q-130) | fundi or quantity surveyor for building items (LC-2) | decided (Q-116, Q-130) |
| Setup cost, running cost per month, vaccination cost range, income and profit ranges, the first-year figure, rent versus lease versus build ranges | setup: bad KES 240,000, typical KES 205,000, good KES 180,000 | worked from the price and performance tables as bad, typical and good cases, shown side by side ("How money ranges are built") | as the tables they use; no number when any value it needs has no source | as the tables they use | decided (Q-116, Q-121, Q-132, Q-143; three cases Q-148; first-year figure after setup Q-150; "enough" judged at the high end Q-149) |
| When the setup money comes back | about 14 to 30 months; "not within 3 years"; "back to stay in about 25 to 32 months. In a good case, it may come back around month 18 but drop below again ..." | worked from the same tables, counted from the arrival of the first birds month by month through the flock cycle (Q-160); the month the running total is back to stay through month 36 (Q-162); one two-ended range from the good case to the bad case, for the whole plan in a mix, with the back-to-stay months first and then the dip sentence's month R when a case dips, the dip sentence naming the case when only one case dips ("The first-year figure and when the setup money comes back") | as the tables they use | as the tables they use | decided (Q-150, Q-162; months first and the one dipping case named, Q-165 (a)); the start, the good-case-to-bad-case range, the dip sentence's month, the unnamed form when two or three cases dip and the whole-plan line for a mix are analyst readings, for komy |
| Restock money | "By about month 17 (counted from when your first birds arrive) you will need about KES 250,000 to 290,000 for new chicks and feed" (Q-165 (b) wording) | worked from the same tables: the new flock's chicks, feed and other running costs from the chicks' arrival to its first egg, good case to bad case; the month from the earliest case ("The first-year figure and when the setup money comes back") | as the tables they use | as the tables they use | decided (Q-163): shown as a range, not counted in the "enough" check; the deadline wording decided (Q-165 (b)); the month, what is counted and that the spent-hen sale is not taken off are analyst readings, for komy |
| "About X more" for money | about KES 40,000 to 95,000 more | worked from the same tables; one two-ended range from the good case to the bad case ("How much fits") | as the tables they use | as the tables they use | decided as a range (Q-143) judged at the high end (Q-149); the two-ended form is an analyst reading, for komy |
| Performance ranges used for income (laying rate, deaths, weeks to market, batches a year with their empty weeks) | 70 to 80 per cent lay | performance table | published sources (SRC-061, SRC-063), komy approves | vet or livestock officer (LC-1) | decided |
| The flock cycle for layers: age when hens are spent and sold; deaths over the laying year; weeks with no eggs before the new flock lays (time to first egg plus empty-house time after cleaning) | spent at 72 to 80 weeks of age; no eggs for about 19 to 22 weeks | performance table ("The flock cycle") | SRC-061: lay to about 72 weeks, some Kenyan farms to 80 to 90, no Kenyan rule (medium-low); first egg 18 to 20 weeks (medium); laying-year deaths 8 to 12 per cent (low); empty house 7 to 14 days, sourced for broiler houses and used for layers as an analyst reading (low); komy approves | vet or livestock officer (LC-1) | decided (Q-160); the values and which end each case uses are analyst readings, for komy |
| Spent-hen price | KES 380 to 400 a bird | price table | SRC-059, SRC-060: Kiambu, 2022 only, low and old, "placeholder, please check locally"; flagged as old under FR-020; komy refreshes (Q-130) | none (a price) | decided that spent-hen income counts (Q-160); the value is low confidence |
| Kienyeji time to first egg | about 5 months (about 22 weeks) | performance table ("The flock cycle", improved kienyeji) | SRC-061: 3 months (one source), 4.5 months (KARI, as summarised), 5 months (a brochure), low; the later end used as one value for the budget check, the label start and every case (reading 50); komy approves | vet or livestock officer (LC-1) | analyst reading of Q-151 and Q-149, for komy |
| The flock cycle for improved kienyeji | spent at 72 to 80 weeks of age; no eggs for about 23 to 24 weeks (spent age borrowed from layers, low; time to first egg kienyeji's own) | performance table: the layer flock cycle values, copied into the kienyeji rows ("The flock cycle") | no kienyeji source for the laying period (SRC-061); the layer values and sources above, every one marked low confidence and borrowed, with the borrowed-from-layers line in every kienyeji plan; old hens priced from the kienyeji mature-bird price (SRC-059, low); komy approves | vet or livestock officer (LC-1) | decided (Q-161): layer cycle figures, low, borrowed, flagged, until a better source; the old-hen price and the line's wording are analyst readings, for komy |
| "About X more" for land | about 120 square metres more; about 2 m wider | fixed tables | as the house and places tables | as those tables | the wording "about X more" decided (Q-138); X as land area including the other places, or the side needed when a side is the limit, is an analyst reading for komy ("How much fits") |
| Months last checked | "last checked in March 2026" | the tables | not a quantity | none needed | decided (Q-128, Q-130) |
| Step numbers and counts of steps | "Step 3 of 8" | the roadmap's own order | none needed (Q-057) | none | decided |
| The farmer's own answers repeated back, including his typed budget | "your budget: KES 150,000" | the form | none needed (Q-057) | none | decided; the typed budget is one of the only two single money figures allowed (FR-003) |
| "Up to about KES N more" when the low end of the money still needed is zero | "up to about KES 60,000 more" | worked from the tables ("How much fits") | as the tables they use | as those tables | allowed as the range 0 to N, the other single money figure allowed (FR-003; analyst reading); such a budget is not enough (Q-149) |
| Fixed texts (warning, money warning, estimate line, materials label, notice, county note, top line) | "We do not promise any profit." | approved fixed texts | komy approves (Q-070); lawyer for the warning, money warning, estimate line, notice and county note (Q-004, Q-016, Q-043, Q-128, Q-145) | none | decided |
| Siting distances | none: never shown | left out of plans | withheld by FR-003 (Q-043) | none | decided |

## Where planner data may sit
Every place the farmer's answers, plans, AI text, drawing, AI pictures,
private link or visitor address may sit, and the limit for each. Platform
facts are from SRC-032 to SRC-034.

| Place | What may sit there | Limit | State |
| --- | --- | --- | --- |
| The planner's own records | answers (including the typed budget), results, AI text, our drawing, AI pictures, link | due for deletion 30 days after the last visit; removed at the first daily run after that, never later than 31 days (FR-006, NFR-003); pictures with the plan (analyst reading) | decided (Q-022, Q-038, Q-053) |
| Platform backups and recovery archive | copies of the above | no copy more than 31 days after the last visit; a restore does not reset the last visit (Q-058 b; RISK-014) | decided |
| Web-server and application logs | the visitor's internet address | never the link or answers; the address at most 7 days (Q-038, Q-056) | decided |
| The platform's event log | nothing from the planner's answers, results or link | the planner writes none of them into it (follows from Q-038) | decided |
| Anthropic (Claude) | each request (answers including the exact budget, and table numbers; never name, phone, exact location, link or internet address) and each reply | outside the 31-day promise; as "Anthropic's copy" states; launch needs LP-P7 | decided (Q-038, Q-061, Q-065, Q-066, Q-134) |
| The picture company | house sizes, bird type, number of birds, part names, county; never budget, link, address or other answers; the farmer's browser never contacts it (pictures are fetched by the planner and shown from the platform, FR-024) | outside the 31-day promise; keeping period, place and terms `unknown` until after launch, by komy's date, no later than 3 months after launch or the first real sending, whichever comes first, after which AI pictures stop until the steps are done, the exception counting only if the lawyer's written check finds it adequate (Q-136, Q-153, Q-157, Q-159); the notice says so; nothing real from the hosted test copy before komy's formal acceptance and the lawyer's recorded view (Q-140); the view does not gate the sending, even if it is against it (Q-152, against the recommendation; RISK-017) | decided (Q-126, Q-131, Q-136, Q-140, Q-152, Q-153, Q-157, Q-159); keeping unknown |
| Any store komy owns for Anthropic's sealed copies | nothing | none exists (Q-066) | decided |
| Monthly counts (FR-010, FR-012, FR-014, FR-025) | numbers only | hold nothing about any farmer | decided (Q-023) |

## Approval preconditions
These must be true before the lead asks komy to approve the requirements.
1. **Met.** Gate 1 is re-confirmed for the reworked framing (MANIFEST.md
   Framing-receipt, 2026-12-11).
2. **Met.** Q-006, Q-030, Q-075 (re-answered) and Q-115 to Q-140 are
   answered (MANIFEST.md Questions).
3. **Met.** The questions proposed in this rework, Q-141 to Q-146 (five
   blocking, one non-blocking), are recorded and answered (MANIFEST.md
   Questions). Q-147 (from PQ-147, non-blocking) is answered too and
   written into "Later checks".
4. **Met.** The blocking questions proposed in the third pass, recorded as
   Q-148 to Q-156, are answered by komy (MANIFEST.md Questions, receipts
   user-turn:2026-12-11) and written into the requirements that depend on
   them ("Open questions"). Q-157 and Q-158 (non-blocking, from the fourth
   pass) and Q-159 (blocking, from review F-068) are answered and written
   in. Q-160 (blocking, from review F-077) and Q-161 (blocking, from
   PQ-161) are answered and written in. Q-162 and Q-163 (blocking, from
   review F-079) are answered and written in. Q-165 (non-blocking, its
   part (a) brought into the Gate 2 reopen), Q-169 and Q-170 (blocking,
   eleventh pass) and Q-171 and Q-172 (blocking, from review
   requirements-022 F-082 and its observation on the Claude cap; twelfth
   pass) are answered and written in. Q-173 (blocking, from review
   requirements-023 F-083; thirteenth pass) is answered and written in.
   Q-174 (blocking, from design review design-012 F-069; fourteenth pass)
   is answered and written in. Q-180 (blocking, the small Gate 2 reopen
   of v026; fifteenth pass) is answered and written in. Q-181 (blocking)
   and Q-182 (non-blocking), proposed in the fifteenth pass as PQ-181
   and PQ-182, are answered and written in. Q-183 and Q-184 (blocking,
   from review requirements-026 F-085 and F-086; sixteenth pass) are
   answered and written in. Q-185 and Q-186 (blocking, from review
   requirements-027 F-087 and F-088; seventeenth pass) are answered and
   written in. PQ-187 (non-blocking, risk-owner: RISK-012's likelihood)
   is proposed in the seventeenth pass and does not hold this gate.
   **Met in the eighteenth pass.** komy's 2026-12-18 re-answers to Q-184
   and Q-185, and his answers to Q-198 to Q-201 (blocking) and Q-202 and
   Q-203 (non-blocking), proposed as PQ-198 to PQ-203, are recorded and
   written in (FR-003, NFR-006, VER-003, RISK-003, RISK-012, BR-002,
   "Kinds of number"). Q-187 (open, non-blocking) does not hold this
   gate. Q-204 and Q-205 (blocking, from review requirements-029 F-092
   and F-093; receipts user-turn:2026-12-18/Word list you approve
   (Recommended) and user-turn:2026-12-18/Block it (Recommended)) are
   answered and written in. **Met in the twentieth pass:** Q-206,
   Q-207 and Q-208 (blocking, from review requirements-030 F-098 to
   F-100) are answered by komy and written in (receipts
   user-turn:2026-12-18/Yes, any price (Recommended),
   user-turn:2026-12-18/Q-207 As recommended and
   user-turn:2026-12-18/Accept and grow list (Recommended)). No blocking
   question is open. Q-197 (non-blocking, Gate 4,
   architect) stays open for the ADR-004 (4) wording; its requirement
   side is written into FR-003 and NFR-006.
5. **Risk acceptance is not given here, and earlier acceptances do not
   carry over** (review requirements-015 F-061). komy's statements that he
   accepts the risk of estimates without a qualified checker (Q-030,
   Q-075), of the picture company's lighter treatment (Q-131, Q-136) and
   of sending against the lawyer's advice (Q-152) are recorded as his
   choices, not as formal acceptances. **State at the Gate 2 reopen
   (twelfth pass):** komy accepted all 20 risks, RISK-001 to RISK-020, as
   risk-owner on 2026-12-11 for their **v022 wording** (MANIFEST.md Risks;
   RISK-017 on its own). An acceptance covers only that wording. Two risks
   changed after v022: **RISK-020** (statement and treatment changed in
   the eleventh pass for the 7-day picture release, Q-169, Q-170) and
   **RISK-006** (statement and treatment changed in the twelfth pass for
   the 7-day release of the Claude step 2 money, Q-172). komy accepted
   both again for their **v025 wording** (MANIFEST.md Risks, "Accept both
   (Recommended)", user-turn:2026-12-11); neither has changed since, so no
   risk needs acceptance again for this reopen (state corrected in the
   sixteenth pass; review requirements-026 observation). **Eighteenth
   pass:** **RISK-003** (statement and treatment: ordinal timings the
   tables did not give may now reach farmers, Q-184) and **RISK-012**
   (treatment and verification: what now lowers refusals, VER-039) change
   wording, so komy's v022 acceptance of each no longer covers them; both
   need his acceptance again, as risk-owner, for the frozen wording.
   RISK-007 and RISK-016 keep their v022 wording, so `pex.sh` still
   finds their acceptances current, but komy should know plainly what
   they now rest on: health, money and laying-end timings are withheld
   only as far as the reviewed trigger list and the money slots reach
   (Q-204, Q-205; Q-206, Q-208); one worded without a listed word, or
   in a form not listed, in either language ("Get the chicks their shots
   in the second week", "Ukishalipa, anza kufuga mwezi wa pili"),
   passes, because the starter lists are never complete (Q-209), and so
   does one cut off from
   its listed trigger by a short form ("etc.", "k.m.") not yet approved
   (review requirements-031 F-101, F-103). komy accepted that reach in Q-208 ("Accept and grow list
   (Recommended)", user-turn:2026-12-18), and the residual is written
   into RISK-003, which he accepts again. Whether RISK-007 and RISK-016
   should also be reworded and accepted again is for the lead and komy
   (review requirements-030 F-100). **Twenty-fifth pass:** **RISK-020**
   (statement and treatment: pictures already running can pass the
   picture budget, and while it is passed farmers who confirmed in time
   get no pictures either, Q-216; review requirements-035 observation)
   changes wording, so komy's v025 acceptance no longer covers it; he
   needs to accept it again, as risk-owner, for the frozen wording, which
   carries his answer Q-217. Every acceptance
   stands only if `pex.sh` finds the risk's wording matches. The list below is the earlier history, kept as written
   before komy's v022 acceptance: these risks needed komy's acceptance
   as risk-owner, recorded by the lead with `pex.sh risk accept`, for their
   current wording (the full list, 20 risks):
   - **new, never accepted (5):** RISK-016, RISK-017, RISK-018, RISK-019,
     RISK-020;
   - **accepted on 2026-12-01 for earlier wording, now changed in meaning
     (13):** RISK-001, RISK-002, RISK-003, RISK-004, RISK-005, RISK-006,
     RISK-007, RISK-008, RISK-009, RISK-010, RISK-011, RISK-013, RISK-015
     (RISK-002, RISK-008 and RISK-013 now have weaker treatments: no vet
     or fundi check before launch; RISK-002 and RISK-013 changed again for
     Q-151);
   - **text restored to v014 word for word (2):** RISK-012, RISK-014;
     their acceptances (2026-12-01; RISK-014 also 2026-12-07) stand only
     if `pex.sh` finds their wording matches what komy accepted; otherwise
     they need acceptance again too.
   **RISK-017 needs komy's explicit acceptance of going ahead against
   legal advice.** Its wording now says that farm details may be sent to
   the picture company even if the Kenyan lawyer advises against it
   (Q-152, against the recommendation), a serious data protection risk.
   His acceptance must be given for that wording, knowingly, as
   risk-owner (he answered Q-152 as data-owner); the approval brief should
   put this to him on its own, not inside a list. Its wording changed again
   in the fifth pass for Q-157 (the 3 months count from launch or the
   first real sending, whichever comes first) and Q-159 (the exception
   counts only if the lawyer finds it adequate, so the stop holds after
   the limit otherwise), and in the sixth pass, wording only, to say that
   only the lawyer's written check of the exception decides whether the
   stop lifts, not his earlier view (review requirements-017 F-075); it
   has never been accepted, so komy accepts it once, for the wording
   frozen with these requirements. RISK-016's treatment also changed in
   the sixth pass (the setup-loss line; F-073, F-074); it too is new and
   accepted once, for the frozen wording.
6. **For komy's approval brief.** The analyst readings listed in "Notes for
   the lead" are put to komy to confirm or change, notably LP-P8 (production
   waits for his formal acceptance of the picture-company risk and the
   lawyer's recorded view, as the test copy does under Q-140), where "some
   fit" ends and "far too small" begins for a mixed plan ("How much fits"),
   how the three cases and the payback range are worked out ("How money
   ranges are built"), which money figures show a two-ended range instead
   of three cases and how payback is counted, the loss line, the
   setup-loss line and the setup-not-yet-back line, which monthly profit
   decides the line in a mix, what each way's profit in the comparison
   covers, the 20-bird floor on cut plans, no picture
   set-aside while pictures are stopped, and the list of answers chosen
   against or without a recommendation. That list includes Q-184's
   2026-12-18 re-answer ("No, allow them", no recommendation recorded),
   with its plain consequence (reading (67) (a)): an approved time word
   lets a possibly wrong timing reach the farmer, so he may read "fourth
   week" in Claude's text and "about week 6" in the planner's label,
   while a harmless phrase such as "first aid" needs its own entry
   (review requirements-029 observations). The brief also names one
   source of refusals from Q-204: the restocking triggers ("new flock",
   "new chicks") also catch harmless timings for the next flock, such as
   "Your new flock starts laying in the fifth month" (RISK-012; review
   requirements-030 observation). The brief also shows komy the proposed
   first entries of the trigger list (FR-003) and says plainly: (a) in
   both languages a whole-word entry catches only that exact form, so
   each form needs its own entry, and a form he strikes or that is not
   listed is not caught: "vaccinate" does not catch "vaccinated", and
   "lipa" does not catch "utalipa" (you will pay), which is why the
   person-and-tense forms of "lipa" are offered one by one and its
   applied and passive forms through the narrow word parts "-lipia" and
   "-lipwa"; the starter lists are never complete (Q-209, "Fix once, then
   stop (Recommended)", user-turn:2026-12-18): forms still not covered
   include the conditional ("ukilipa"), object ("utawalipa"), relative
   ("unayolipa"), negative ("hutalipa"), "-sha-" ("ukishalipa") and
   habitual ("hulipa") forms of "lipa", and other words in both
   languages; these pass, which is the leak he accepted in Q-208, and
   VER-039 flags them so he grows the list; (b) the
   four-group gate opens after one entry per group, so approving only
   "vaccine" would still let "Get the chicks vaccinated in the second
   week" through, and approving only "lipa" would still let "Utalipa
   vifaranga mwezi wa pili" through; (c) short forms cut a sentence in
   two until he approves them ("etc.", "k.m."), and once approved they
   never end a sentence, so where one closes a real sentence the next
   sentence is joined to it, and a trigger in the first withholds a
   harmless timing in the second: "Buy feeders, drinkers, vaccines etc.
   Sell your broilers in the fourth week." is then withheld; "etc." and
   "n.k." close real sentences most often (RISK-012); "no." is not
   offered for that reason; (d) the Swahili word parts are kept narrow
   ("-chanj", "-gharimu", "-lipia", "-lipwa", "-taga hadi", "-taga
   mpaka", "-acha kutaga"); a broad part such as "-lip" or "-lipa" was
   left out because it would also refuse harmless words such as
   "alipofika" or "alipata" (RISK-012); "-chanj" may rarely catch
   "kuchanja kuni" (to split firewood); "-lipia" and "-lipwa" catch no
   harmless word the analyst knows of, but they have not been checked
   against a Swahili word list; (e) the other refusal costs named with
   the list ("treatment", "cull", "cheap", "loss" in "weight loss",
   "invest time") (review requirements-031 F-101, F-103;
   requirements-032 F-104, F-105; requirements-033 F-106).

## Launch preconditions
Each must be done and recorded before the planner goes public, not before
the planning approvals (Q-050). BR-009 states the rule; VER-028 checks it.
The vet or livestock officer and the fundi or quantity surveyor are no
longer launch preconditions (Q-118); their checks are "Later checks" below.

| LP-P | Check | Who | Source | Verified by |
| --- | --- | --- | --- | --- |
| LP-P1, LP-P2 | Retired as launch preconditions (Q-118); see LC-1 and LC-2. Ids not reused | - | Q-030, Q-075, Q-118 | - |
| LP-P3 | Writes the Swahili warning, money warning, estimate line, privacy notice (including the Anthropic and picture-company lines) and county note; komy approves | professional translator | Q-042, Q-057, Q-118, Q-128, Q-145; county note confirmed at the v004 approval | VER-017, VER-020 |
| LP-P4 | Checks in English and Swahili the warning, the money warning, the estimate line (Q-145), the notice (including its lines on Anthropic and the picture company) and the county note, and the data handling, including the written exception for Claude outside Kenya; states whether ODPC registration and a DPIA are needed (komy decides if they become launch preconditions); gives a written view on sending house sizes, bird type, bird numbers, part names and county to the picture company before its terms and exception exist (LP-P8); that view is obtained and recorded whatever it concludes, and does not decide the sending (Q-152) | Kenyan lawyer | Q-004, Q-016, Q-036, Q-042, Q-043, Q-050, Q-118, Q-128, Q-136, Q-140, Q-145; ODPC and DPIA confirmed at the v004 approval | VER-017, VER-020 |
| LP-P5 | Reviews the NFR-006 test set, including its medicine, dose and money texts; the vet or livestock officer reviews the medicine and dose texts later (LC-1); and sees the VER-039 report of the share of real Claude replies for made-up farms that the check refuses, per language and step, and records that he has seen it (Q-186) | komy | Q-041, Q-118 (analyst reading: the vet is a later checker); Q-186 (user-turn:2026-12-12/Yes, test before launch) | VER-023, VER-039 |
| LP-P6 | The platform's own LP-1 to LP-11 met and recorded (SRC-009, SRC-034) | komy as platform owner | Q-017, Q-036 | VER-028 |
| LP-P7 | Anthropic terms accepted in writing; komy's dated record of the keeping arrangement and that the notice sentence matches it; the lawyer's transfer check. Unchanged from v014 ("Anthropic's copy") | komy (data-owner); Kenyan lawyer for the transfer check | Q-016, Q-017, Q-036, Q-038, Q-061, Q-064 to Q-067; SRC-037, SRC-041 | VER-028, VER-019, VER-020 |
| LP-P8 | Before any real farmer's details go to the picture company, from any copy: (1) komy's formal acceptance of RISK-017 as risk-owner, for its current wording, which includes sending against the lawyer's advice, recorded by the lead with `pex.sh risk accept`; (2) the Kenyan lawyer's written view on the sending obtained and recorded (LP-P4), whatever it concludes: **the view does not gate the sending**; details are sent even if it advises against it (Q-152, komy's choice against the recommendation, a serious data protection risk, RISK-017); a view that is not yet given does not count; (3) the date for the picture company's keeping terms, accepted terms and lawyer-checked exception set by komy (Q-136), no later than 3 months after launch (Q-153); (4) the notice naming the company with the plain line that its keeping is not yet known. **The deadline** is komy's date, or 3 months after launch or the first real sending from any copy, whichever comes first, if that is earlier (Q-157); the date of the first real sending is recorded when it happens (analyst reading). **The exception step counts as done only when the Kenyan lawyer's written check finds the exception adequate for the sending** (Q-159); a check finding it not adequate, or giving no finding, does not count. **After the deadline:** if the three steps are not all done, AI pictures stop, from every copy, until they are (Q-153); if the lawyer does not find the exception adequate, the stop holds (Q-159) | komy (risk-owner, data-owner); Kenyan lawyer | Q-131, Q-136, Q-140, Q-152, Q-153, Q-157, Q-159; for production, analyst reading of Q-136 with Q-140 | VER-028, VER-038 |
| LP-P9 | Every table version in production carries komy's dated record of its sources and approval (FR-017), and no price range is more than 6 months old at launch (analyst proposal) | komy | Q-030, Q-075, Q-130 | VER-016, VER-028 |
| LP-P10 | A farmer read-through before launch (Q-155, "Yes, before launch (Recommended)"): about 5 farmers are each shown a made-up plan and a made-up "not enough" plan, and what each understood is recorded, dated: whether they read the money cases as estimates and checked prices locally before spending (A-004), and whether they read the "not enough" top line and the two fixed lines as "do not build or borrow for this" (A-006). The made-up plans carry the approved warnings and fixed lines. No farmer's name or phone number is recorded (analyst reading of Q-007). **If the record shows farmers misread them** (Q-158, "Fix and re-test (Recommended)"): the wording that was misread is changed, approved by komy (and, for a fixed text, translated and lawyer-checked again, LP-P3, LP-P4), and the changed plans are shown again to farmers before launch, the new read-through recorded the same way. LP-P10 is met only by a dated read-through record in which most farmers shown (more than half; analyst reading of "until most understand it" in the option komy chose) read the money cases as estimates and the "not enough" plan as "do not build or borrow for this", and whose plans carry the wording used at launch | komy | Q-155, Q-158; A-004, A-006 (MANIFEST.md Assumptions) | VER-028 |

## Later checks
Not launch preconditions (Q-118). komy adds the vet and the fundi as
checkers within 3 months after launch (Q-146; komy chose 3 months over the
recommended 6). After a checker has checked a table, every later change to
that table needs that checker's re-check before farmers see it, and the
"not yet checked" lines come off (Q-146; FR-017, BR-002). Analyst reading
of "the not-yet-checked lines come off": the materials label comes off
once LC-2 is done; the estimate line, which names both the vet and the
fundi, comes off once both LC-1 and LC-2 are done, unless komy approves a
narrower wording for the time between. **If the 3 months pass without a
checker in place** (Q-147, "Keep running, new date (Recommended)"): the
planner keeps running with the not-yet-checked lines; komy records,
dated, why that checker is late and sets a new date at most 3 months
later; the same applies if a new date is missed (analyst reading: each
missed date gets a reason and a new date at most 3 months on). Q-146 was
chosen against the recommendation (6 months); its risk is that tables
built only from published sources have a short, fixed window for a first
expert check that may be hard to meet; Q-147 means a missed date is
recorded and moved on purpose, while farmers keep getting plans whose
numbers no expert has checked (RISK-002).

| Id | Check | Who | Checker added by (Q-146) | Source |
| --- | --- | --- | --- | --- |
| LC-1 | Checks the bird, house, places, feed, water, ventilation, brooding, timing, equipment-count and performance tables for all three bird types, and the medicine and dose texts of the NFR-006 test set | qualified Kenyan vet or livestock officer | within 3 months after launch; if missed, komy's dated reason and a new date at most 3 months later (Q-147) | Q-002, Q-030, Q-040, Q-118, Q-146, Q-147 |
| LC-2 | Checks the materials tables and the building-item price ranges | qualified fundi or quantity surveyor | within 3 months after launch; if missed, komy's dated reason and a new date at most 3 months later (Q-147) | Q-031, Q-075, Q-118, Q-146, Q-147 |

## BR-001 - Every result carries the non-responsibility warning
Owning-gate: 2
Links: OUTCOME-001
Statement: Every step 1 result and step 2 plan, on screen and in any form the farmer can keep, including our drawing and every AI picture page, carries the warning in English and Swahili: "This is a preliminary guide, not a construction or veterinary plan. Have it checked by a qualified fundi, engineer and vet before building. We are not responsible for how it is built or used." A professional translator writes the Swahili text, the Kenyan lawyer checks both languages before launch, and komy approves. The money warning (BR-010) sits beside it.
Source: SRC-002 (Q-001), SRC-019 and SRC-028 (Q-004), SRC-025 (Q-042), SRC-030 (Q-057); Q-118 (translator and lawyer still before launch), Q-119 (two steps)
Rationale: komy wants it clear that plans are guidance, not a guaranteed or certified design.
Owner: risk-owner
Priority: must
Consequence-of-omission: A farmer may treat a plan as guaranteed and hold komy responsible for losses.
Example: Given a farmer's step 2 plan, when he opens our drawing or prints the plan, then the warning is on it.
Acceptance-oracle: On every result screen, every drawing and AI picture page, and every saved or printed form of each made-up plan, the approved warning appears word for word in English and in the approved Swahili text; the lawyer's check of both languages is recorded before launch (LP-P3, LP-P4).
Assumptions: none
Dependencies: LP-P3, LP-P4
Open-questions: Q-027

## BR-002 - Fixed tables from recorded published sources set every number; the AI only explains
Owning-gate: 2
Links: OUTCOME-001
Statement: Every number in a result or roadmap, in figures or in words, is of a kind listed under "Kinds of number in a plan" and comes from the planner's fixed tables (or, for the farmer's own answers repeated back, from his form, as that list says); the planner shows every number itself, and Claude's text holds none outside a slot (FR-003, DEC-033), except an ordinal next to a time word komy approves ("the fifth week", "mwezi wa tano"), which komy allowed in Claude's text without a check against the tables, unless it carries an amount, is about vaccination, medicine or money, or says how long hens lay, as far as the reviewed trigger list and the money slots show it (Q-184, re-answered 2026-12-18; Q-198 to Q-200, Q-204 to Q-208; FR-003). For now each table value is taken from a recorded published source, with the source's confidence, whether its full page was read, and the month it was last checked, and komy approves each table version; which value a table uses follows Q-151 ("Kinds of number in a plan"): money and bird results range over all the recorded sources, birds per square metre, warmth and air use the safer number for the birds, and a seller-only or excerpt-only figure is used for those three only if komy writes down why; a qualified vet or livestock officer and a qualified fundi or quantity surveyor check the tables later, after launch, added within 3 months after launch (LC-1, LC-2; Q-146), and launch does not wait for them. Every result says plainly that its numbers are estimates: the money warning for money (BR-010), and, on every step 1 result and step 2 plan, on screen and in any form the farmer can keep, one estimate line in English and Swahili, translated by the professional translator and checked by the Kenyan lawyer before launch, komy approving the wording (Q-145); proposed English wording, from the option komy chose: "Bird numbers, sizes, feed, water and materials are estimates from published sources. They have not yet been checked by a vet or a fundi." The materials list says "approximate; confirm with your fundi" (Q-145). Once a later checker has checked a table, every later change to it needs that checker's re-check before farmers see it, and the not-yet-checked lines come off as "Later checks" sets out (Q-146). The AI only explains the numbers and writes the result and roadmap around them. The labels inside the AI pictures are the only numbers or words not set by the tables; every AI picture says it is for illustration only and that the farmer should use our drawing (BR-015).
Source: Q-184 (re-answered user-turn:2026-12-18/No, allow them + Yes, allow them: the ordinal exception), narrowed by Q-198, Q-199, Q-200, Q-204 and Q-205 (user-turn:2026-12-18); SRC-017 and SRC-027 (Q-008); Q-030 and Q-075 (re-answered: "Sources + warning for now: published sources plus a clear estimate-only warning, a qualified checker added later, komy accepts the risk", user-turn:2026-12-11; chosen against the lead's recommendation "Qualified person"); Q-118; Q-117, Q-127; Q-145 ("Warning line + fundi note (Recommended)"), Q-146 ("Within 3 months"), Q-147 ("Keep running, new date (Recommended)"), Q-151 ("Safer number (Recommended)"), user-turn:2026-12-11; SRC-058 to SRC-063 (the published evidence)
Rationale: Fixed tables can be traced and corrected; AI text cannot be relied on to keep numbers right.
Owner: product-owner
Priority: must
Consequence-of-omission: The AI invents densities, sizes or money figures that overcrowd birds or mislead the farmer about money.
Example: Given made-up tables giving 300 layers in 60 square metres, when Claude writes the plan, then the plan says 300 layers, never another number.
Acceptance-oracle: For each made-up fixture, every number in the shown result and roadmap, in figures, in words or mixed, in English and in Swahili, is of an allowed kind and equals the value the fixed tables give for those inputs; no number of any other kind appears; the one exception is an ordinal next to a time word komy approves in Claude's text, which FR-003 lets through without comparing it with the tables (Q-184, Q-198); every table version used in production carries komy's dated record naming each value's published source, its confidence, whether the full page was read, and the month last checked, and his approval, and every value follows Q-151: a money or bird-results range spanning all its recorded sources, the safer number for birds per square metre, warmth and air, and a written reason by komy for any of those three resting only on a seller or an excerpt (FR-017, VER-016); the approved estimate line appears word for word in each language on every step 1 result and step 2 plan, on screen and printed, and the materials label on every materials list, while their later checks are not done; the translator's text and the lawyer's check of the estimate line are recorded before launch (LP-P3, LP-P4); within 3 months after launch komy's record of the vet and the fundi added as checkers exists, or, for a checker not yet added, komy's dated reason and a new date at most 3 months later, and the same at each missed new date (Q-147; VER-016).
Assumptions: A-005 (published sources are good enough for honest ranges; MANIFEST.md Assumptions, open)
Dependencies: FR-017; LP-P3, LP-P4, LP-P9
Open-questions: none (Q-147 answered: "Keep running, new date (Recommended)", user-turn:2026-12-11)

## BR-003 - Layout, parts and overall sizes only; structure left to a qualified person
Owning-gate: 2
Links: OUTCOME-001
Statement: Results give layout and sizes only, never a structural design. Our drawing and the lists may name and show the house parts (for example roof, ridge, frame, mesh walls, dwarf wall, mesh door, footbath) with overall sizes only; they never give beam or post sizes, post spacing, foundation depth or roof strength. Every result carries a clear note to have the structure designed and checked by a qualified fundi or engineer.
Source: SRC-017 (Q-009); Q-122 ("Parts + overall sizes (Recommended)", user-turn:2026-12-11); SRC-064 (the labelled pictures komy showed)
Rationale: Structure is the largest safety exposure; komy chose to name parts for clarity without designing them.
Owner: risk-owner
Priority: must
Consequence-of-omission: A farmer builds a structure from an unchecked design that fails and hurts people or birds.
Example: Given any step 2 plan, when our drawing shows the roof and dwarf wall, then it names them with the house's overall length, width and height and no beam, post, spacing, foundation or strength figure, and the structure note is on it.
Acceptance-oracle: A reviewer reading every made-up fixture's results, drawings and lists finds the structure note on each and no beam or post size, post spacing, foundation depth or roof strength.
Assumptions: none
Dependencies: none
Open-questions: none

## BR-004 - Quick result first, full mini business plan only after the farmer says yes
Owning-gate: 2
Links: OUTCOME-001
Statement: The farmer first receives a quick result (step 1): a space check, a budget check and rough money ranges. The full mini business plan, our drawing, the AI pictures, the rent versus lease versus build comparison and the full roadmap (step 2) are prepared only after he confirms step 1.
Source: SRC-002 (Q-001); Q-116, Q-119 ("Yes, two steps (Recommended)", user-turn:2026-12-11)
Rationale: The farmer sees whether the idea fits before the costlier plan and pictures are made.
Owner: product-owner
Priority: must
Consequence-of-omission: Pictures and full plans are paid for on ideas the farmer would have dropped.
Example: Given a step 1 result not yet confirmed, when the farmer opens his link, then he sees the step 1 result and a confirm choice, and no drawing, picture or full plan.
Acceptance-oracle: For made-up plans, a step 2 plan, drawing or AI picture exists only for plans that were confirmed, and no picture request is made for an unconfirmed plan.
Assumptions: none
Dependencies: none
Open-questions: none

## BR-005 - Nothing identifying, county only, due for deletion 30 days after the last visit, no platform copy after 31
Owning-gate: 2
Links: OUTCOME-001
Statement: The planner never asks for a name or phone number; only the county, never the exact location, is used; the farmer's answers (including his typed budget) and results (including our drawing and the AI pictures) are kept only so he can return by a private link, are due for deletion 30 days after his last visit and are removed at the first daily run after that (never later than 31 days); no copy exists anywhere in the platform, backups, recovery archive and logs included, more than 31 days after the last visit; Anthropic's and the picture company's copies are outside this promise and are stated in the notice (FR-011); server logs keep a visitor's internet address at most 7 days and never his link or answers; the form has no free-text box, only fixed choices and typed numbers; a plan is never joined to a signed-in party (FR-013); komy sees only counts and totals, except a link a farmer himself sends him for help, keeping no copy.
Source: SRC-017 and SRC-027 (Q-003, Q-007, Q-010), SRC-020 and SRC-029 (Q-021, Q-022), SRC-021 (Q-023), SRC-023 (Q-038, Q-048), SRC-030 (Q-056), SRC-031 (Q-058, A-003), SRC-035 (Q-060), SRC-039 (Q-061); Q-115 (typed budget is a number), Q-131, Q-136 (picture company)
Rationale: komy chose to keep as little about farmers as possible while allowing the two-step flow; the promise covers only what the platform controls.
Owner: data-owner
Priority: must
Consequence-of-omission: Farmer details are kept or sent beyond what the data-owner allowed.
Example: Given a made-up plan last visited at 10:00 on 1 March and a daily run at 02:00 East Africa Time, when no one visits again, then the run at 02:00 on 1 April removes it, its link shows "expired", and from 10:00 on 1 April no copy of its answers, budget, drawing or pictures exists anywhere in the platform.
Acceptance-oracle: The form has no free-text, name, phone or exact-location field; after any daily run no stored plan's last visit is more than 30 days before that run; no backup or recovery copy holds a plan more than 31 days after its last visit (VER-019); only a visit as defined under "Last visit" moves the clock (VER-004); no planner log entry holds a link or answer, or an internet address older than 7 days; no planner record holds a party or account id; komy's pages show no individual plan (FR-013).
Assumptions: komy does not read planner records by direct database access (A-003, validated)
Dependencies: none (Anthropic's copy: FR-011, LP-P7; the picture company's: BR-012)
Open-questions: none

## BR-006 - Free for farmers, Claude cost capped at KES 25,000 a month
Owning-gate: 2
Links: OUTCOME-001
Statement: The planner is free for farmers. komy pays the Claude cost up to KES 25,000 a month, never more, and the cap stays exact; every step 1 plan sets aside enough of the cap for its step 2 text; a new step 1 plan starts only if the month's recorded Claude cost, plus everything held or set aside for plans already started, plus the most the new step 1 and its step 2 can cost, stays within the cap; otherwise new step 1 plans pause, until a 7-day release frees enough room or the month changes (Kenya time), with a polite message that names no end date, while every farmer who holds a step 1 result and confirms it within 7 days of his plan's start can still get his step 2 within the cap; the step 2 set-aside of a plan not confirmed within those 7 days is released, the 7 days counting on through any harm pause (except for a step 1 result held back by a harm pause, whose 7 days count from the resume, Q-173, and for a Confirm kept during a harm pause and withdrawn because komy's finding names a table version its step 1 used, whose set-aside is kept until 7 days after the resume while the farmer confirms again on the remade step 1, Q-174) and not moved by his visits, a Confirm pressed during a harm pause counting at the moment it is pressed, and a farmer who confirms after the release gets his step 2 only if the cap has room for it at the moment he confirms, otherwise seeing a polite message and free to press Confirm again later (Q-171, Q-172; FR-008); a start that produces no shown step 1 result keeps nothing set aside; komy sets the exchange rate by hand and checks it against the bill, and when he changes it amounts held and set aside are re-valued, the cap winning if they no longer fit (unchanged readings of Q-074 A with Q-049, confirmed at the v012 approval). The AI pictures are paid from a separate picture budget (BR-011), not from this cap.
Source: SRC-001 and SRC-026 (Q-034), SRC-017 and SRC-022 (Q-012), SRC-022 and SRC-026 (Q-049), Q-024, SRC-045 (Q-074 A); Q-135 ("pictures get their own monthly budget so the KES 25,000 stays for Claude"); Q-171 ("Pause press: Counts when pressed (Recommended)"), Q-172 ("Claude money: Yes, same 7 days (Recommended)"), Q-173 ("Held farmer: Keep their money (Recommended)"), Q-174 ("Kept Confirm: Confirm again (Recommended)"), user-turn:2026-12-11; review design-011 F-063, review design-012 F-069
Rationale: A free public AI page must not run up costs komy cannot carry, a farmer with a step 1 result who confirms within 7 days should not be left without the step 2 he was offered, and plans nobody confirms, or a script that keeps revisiting them, must not hold the cap for longer than about 7 days.
Owner: sponsor
Priority: must
Consequence-of-omission: Uncapped Claude cost, or farmers refused their step 2 at the cap.
Example: Given a made-up cap of KES 100, most costs KES 4 for step 1 and KES 6 for step 2, KES 83 recorded and KES 12 set aside, when a farmer starts a new plan, then he sees the pause message and no request is made (83 + 12 + 4 + 6 = 105); when a waiting farmer confirms 3 days after his plan's start, his step 2 text is made from the KES 6 set aside for it; had he not confirmed within 7 days, his KES 6 would have been released (the new farmer could then start, 83 + 6 + 4 + 6 = 99), and a confirmation on day 9 would get step 2 only if the cap then had KES 6 of room.
Acceptance-oracle: As in FR-008, NFR-005 and VER-008 (with the Claude 7-day fixture): recorded Claude cost plus amounts held and set aside never passes the cap except straight after a rate rise, when no request starts until it fits; no new step 1 request is made when the check fails; every plan confirmed within 7 days of its start has its first step 2 attempt made except in that rate case; the step 2 set-aside of a plan not confirmed 7 days after its start is released; a later confirmation gets step 2 only when the cap has room at that press; picture costs never appear in the Claude month's total.
Assumptions: none
Dependencies: Daily limits (FR-018); Anthropic's own spend limit may add a second stop (SRC-038)
Open-questions: none

## BR-007 - Planner answers fall under the platform's privacy rules
Owning-gate: 2
Links: OUTCOME-001
Verification: VER-020
Statement: Planner answers are treated like other farmer information under the platform's privacy rules: a notice before submit, a stated lawful basis, the farmer's rights through the platform's existing privacy contact, and a written exception to the platform's Kenya-only rule (SRC-032) allowing Anthropic's Claude to handle the answers outside Kenya; the Kenyan lawyer checks the notice, the data handling and that exception before launch; Anthropic's terms are accepted in writing before launch and the lawyer checks the transfer (LP-P7). The picture company is treated more lightly until a date after launch, as BR-012 sets out.
Source: SRC-023 (Q-016, Q-036, Q-037), SRC-026 (Q-050), SRC-031 (Q-017), SRC-037, SRC-039; Q-131, Q-136 (picture company)
Rationale: komy chose the protective reading for a sensitive initiative.
Owner: data-owner
Priority: must
Consequence-of-omission: Answers are kept and sent abroad with no notice, lawful basis or rights, breaking the platform's Kenya-only rule without a recorded exception (RISK-009).
Example: Given the planner ready for launch, when the data-owner reviews the privacy records, then the notice with its lawful basis and contact and the lawyer-checked written exception for Claude are recorded.
Acceptance-oracle: Before launch, the written exception for Claude carrying the lawyer's check, the approved notice naming the lawful basis and the privacy contact, the lawyer's check of the notice and data handling, the accepted Anthropic terms with version and date, and the lawyer's transfer check are recorded (LP-P4, LP-P7, VER-028).
Assumptions: none
Dependencies: LP-P4, LP-P7; BR-012
Open-questions: none

## BR-008 - Results leave out siting and county approval, with a fixed county note
Owning-gate: 2
Links: OUTCOME-001
Verification: VER-017, VER-026
Statement: Results give no siting distances (from neighbours, boundaries or water sources) and no advice on county building approval. Every step 1 result and step 2 plan, on screen and in any form the farmer can keep, carries a fixed note in English and Swahili telling him to check with his county before building. The Kenyan lawyer checks the note before launch, and komy approves it. Proposed wording, for komy and the lawyer to settle: "Check with your county about building approval and distances from neighbours, boundaries and water sources before building."
Source: SRC-030 (Q-043); SRC-025 (Q-015); SRC-058 (no numeric Kenyan setback found; some urban zones forbid poultry)
Rationale: komy chose to tell the farmer clearly rather than bring siting rules into plans.
Owner: risk-owner
Priority: must
Consequence-of-omission: A farmer builds too close to neighbours or water, or without approval, believing the plan covered it (RISK-011).
Example: Given any made-up plan, when it is shown or printed, then the county note is on it and no siting distance appears.
Acceptance-oracle: On every result and every saved or printed form of each made-up plan, the approved county note appears word for word in English and Swahili and no siting distance appears; the lawyer's check and komy's approval are recorded before launch (LP-P3, LP-P4).
Assumptions: none
Dependencies: LP-P3, LP-P4
Open-questions: none

## BR-009 - The planner goes public only when every launch precondition is met
Owning-gate: 2
Links: OUTCOME-001
Verification: VER-028
Statement: No real farmer's answers reach the planner, and the planner is not reachable by the public in production, until every launch precondition LP-P3 to LP-P10 is met and recorded: the translator's and the lawyer's checks (including the money warning and the notice's picture-company lines), komy's review of the text-check test set, the platform's own LP-1 to LP-11, Anthropic's accepted terms with komy's keeping record and the lawyer's transfer check, komy's formal acceptance of the picture-company risk with the lawyer's recorded view and the date set for the company's full privacy steps, no later than 3 months after launch (LP-P8; Q-153), every table version carrying komy's source record and approval (LP-P9), and the farmer read-through with about 5 farmers, repeated with changed wording until it shows the plans understood (LP-P10; Q-155, Q-158). Under LP-P8 the lawyer's view must exist, in writing, but its conclusion does not stop the launch or the sending (Q-152, chosen against the recommendation; RISK-017). The vet's and the fundi's checks are not launch preconditions (Q-118); they follow after launch (LC-1, LC-2).
Source: SRC-031 (Q-017), SRC-039 (Q-061), SRC-037, SRC-009, SRC-034, SRC-026 (Q-050); Q-118 ("Yes, vet/fundi later (Recommended)"); Q-128; Q-136, Q-140 (LP-P8; for production an analyst reading); Q-152 ("Send anyway"), Q-153 ("3 months after launch (Recommended)"), Q-155 ("Yes, before launch (Recommended)"), Q-158 ("Fix and re-test (Recommended)"), user-turn:2026-12-11
Rationale: komy chose to launch once the privacy steps, the lawyer and the translator are done, with the numbers from published sources and checked by experts later.
Owner: sponsor
Priority: must
Consequence-of-omission: Real farmers' answers reach outside services before accepted terms, legal views or risk acceptance exist, contrary to a recorded platform rule and komy's answers.
Example: Given every check done except komy's formal acceptance of the picture-company risk, when komy asks to open the planner to the public, then the launch record shows LP-P8 outstanding and the planner stays closed.
Acceptance-oracle: At the moment the planner first becomes reachable by the public in production, a dated record exists for each of LP-P3 to LP-P10; LP-P8's records include komy's acceptance of RISK-017 for its current wording and the lawyer's written view (whatever it concludes), and the date komy set is no later than 3 months after that moment; LP-P10's latest record shows about 5 farmers, what each understood of both made-up plans, most of them reading both as intended, and plans carrying the wording in production (Q-158); no table version in production lacks komy's source record and approval; the notice in production names the picture company with the plain line on its unknown keeping.
Assumptions: none
Dependencies: LP-P3 to LP-P10
Open-questions: none (Q-157 and Q-158 answered, user-turn:2026-12-11)

## BR-010 - Money is shown as ranges from published sources, dated, and never promised
Owning-gate: 2
Links: OUTCOME-001
Verification: VER-032
Statement: Every price, cost, income and profit figure the planner shows is a range (a low and a high value), never a single exact figure; each range comes from the fixed tables, whose values carry a recorded published source and the month they were last checked; the month last checked is shown with the figures; a range more than 6 months old is flagged in the plan; every result showing money carries the money warning, in English and Swahili: "All prices, costs and profits are estimates from published sources last checked in [month]. They change. Check prices locally before you spend money. We do not promise any profit." komy approves the wording, the professional translator writes the Swahili and the Kenyan lawyer checks it before launch. komy refreshes chick, feed, egg, bird, cement and iron-sheet price ranges every 3 months and the rest once a year. Profit is shown per month once the birds produce, and as a first-year figure after setup costs; the plan also says when the setup money comes back, counted from the arrival of the first birds, as a range of months or "not within 3 years", once for the whole plan in a mix (Q-143, Q-150); all three follow the flock cycle (Q-160, "The flock cycle"): layers are sold as spent hens at the end of their laying period, that income counted, and a new flock is reared with no eggs for about 5 months, its costs counted, repeating within 36 months; the first-year figure and payback are counted month by month through that cycle, and profit per month is the average per month over one whole cycle from the first sales, its label naming the month or week it starts from and what it averages (for a mix, the month from which every type sells); the setup money counts as come back from the month the running total is at or above the setup cost and stays there through month 36, a case below the setup cost at month 36 showing "not within 3 years" even if it reached it earlier, and a case that comes back and then drops below again is said so plainly in the payback line, after the back-to-stay months, naming that case when it is the only one that dips (Q-162, Q-165 (a)); for each layer or kienyeji flock restocked within the 36 months a restock line says about when and about how much money the new chicks and feed need, as a range from the good case to the bad case, not counted in the budget check (Q-163); "about X more" for money is a range too (Q-143, "How much fits"). Every derived money figure is worked out as a bad, a typical and a good case, the bad case using high costs, low prices and poor results so that it can show a loss (Q-148); costs, income, profit per month, the first-year figure and the three-way comparison are shown as the three cases, while "about X more" for money, the payback line and the restock line are each shown as one two-ended range from the good case to the bad case ("How money ranges are built", the only place this is decided); wherever a case of profit per month (or of a way's profit in the comparison) goes below zero, a fixed line beginning "You could lose money" sits beside it; wherever the plan's own figures say a case's setup money does not come back within 36 months (beside a payback line that says "not within 3 years", and beside such a first-year case or way's profit case that is not already a running loss), the fixed setup-loss line, also beginning "You could lose money", sits beside it; a case of the first-year figure below zero whose monthly profit is zero or more and whose setup money is back to stay within 36 months carries the fixed setup-not-yet-back line pointing to the payback line instead, or the fixed setup-dipped line when its running total had reached the setup cost within the first 12 months and dropped below again; in a mix the whole plan's total profit per month (once every type produces) and the whole-plan payback decide the line beside a whole-plan first-year case; each way's profit in the comparison is per month and does not take away setup ("How money ranges are built"); a derived figure that needs a value with no recorded source shows no number; every profit label says plainly what is and is not taken away. The budget is enough only if it covers the high end of the money needed (Q-149). No Ghanaian or other non-Kenyan figure is used.
Source: Q-116 ("Prices: Ranges only"), Q-128 ("Yes, as written (Recommended)"), Q-130 ("You, every 3 months (Recommended)"), Q-133 (no Ghanaian figures), Q-143 ("Build + run to first sale (Recommended)"), Q-148 ("Bad / typical / good (Recommended)"), Q-149 ("Judge at high cost (Recommended)"), Q-150 ("Yes, show payback (Recommended)"), Q-160 ("Sell spent hens, new flock (Recommended)"), Q-162 ("Payback: When it stays back (Recommended)"), Q-163 ("Restock: Yes, show restock money (Recommended)"), Q-165 (a) ("Wording: Yes to both (Recommended)", written in at the Gate 2 reopen of 2026-12-11, Q-168), all user-turn:2026-12-11; SRC-059, SRC-060, SRC-061, SRC-063 (prices move fast; some figures thought current were years old; laying period, spent-hen price, rearing gap); the setup-loss line, the mixed-plan line rule and the comparison's per-month profit are analyst readings (review requirements-017 F-073, F-074); the cycle average and the start named in the label are analyst readings (review requirements-018 F-077, F-078)
Rationale: Farmers may spend or borrow on the strength of a figure; ranges, dates and a plain warning keep the estimate honest.
Owner: product-owner
Priority: must
Consequence-of-omission: A farmer reads an old or single figure as a promise and loses money (RISK-016).
Example: Given made-up tables with a day-old layer chick range of KES 150 to 175 last checked in March 2026, when a plan is shown in November 2026, then the chick cost shows as a range with "last checked in March 2026", flagged as more than 6 months old, under the money warning.
Acceptance-oracle: For every made-up fixture, no money figure shows as a single value, apart from the two FR-003 allows (the typed budget repeated back, and "up to about KES N more" read as 0 to N); every money figure shows its month last checked; every range whose month is more than 6 whole months before the current month (Kenya time) is flagged and no other is; the money warning appears word for word in each language with the month filled in from the tables; every three-case figure ("How money ranges are built") appears as bad, typical and good cases equal to the three-case rule applied to the table values, and "about X more" for money, the payback line and the restock line each appear as one range whose ends equal the good-case and bad-case values; for the made-up loss fixture the bad-case profit per month is below zero and the approved "You could lose money" line appears beside it; for the made-up setup fixture (profit per month above zero in every case, first-year figure below zero in every case) no loss line appears and the setup-not-yet-back line appears beside each first-year case; for the made-up no-payback fixture (profit per month zero or more in every case, bad case not paying back within 36 months, typical and good cases paying back) no loss line appears beside monthly profit, the setup-loss line appears beside the bad-case first-year figure and beside the payback line, the setup-not-yet-back line appears beside the typical and good first-year cases only, and the setup-not-yet-back line never appears beside a case that does not pay back within 36 months in any fixture; for the made-up late-payback fixture (layers from day-old chicks) the typical-case payback month equals the month-by-month count with the spent-hen sale, the new flock's costs and the months with no eggs, and the bad case, which would pay back within 36 months if the hens kept laying, shows "not within 3 years" with the setup-loss line; for the made-up dip fixture and ready-to-lay gap fixture the payback line, its dip sentence, the first-year lines and the restock lines are those set out under "The first-year figure and when the setup money comes back", the payback months are back-to-stay months, never first-reach months, and no case below the setup cost at month 36 shows a payback month or the setup-not-yet-back line; every restock line is one range with its month last checked and changes nothing in the budget check; every monthly-profit label names its start and that it is an average over the cycle; the first-year figure equals income less running costs over the 12 months from the arrival of the first birds less the setup cost, and the setup-money-back line shows a range of months counted from the same start, or "not within 3 years", as the tables give, once for the whole plan in a mixed fixture; every profit label states what is and is not taken away; the lawyer's check of both languages is recorded before launch (LP-P4).
Assumptions: A-004 (farmers read "estimate only" ranges as estimates; MANIFEST.md Assumptions, open), tested before launch by the farmer read-through (LP-P10, Q-155)
Dependencies: FR-020; LP-P3, LP-P4, LP-P10
Open-questions: none

## BR-011 - AI pictures have their own monthly budget, guarded like the Claude cap
Owning-gate: 2
Links: OUTCOME-001
Statement: The AI pictures are paid from a separate monthly picture budget; the KES 25,000 stays for Claude. The picture budget works like the Claude cap: a new step 1 plan starts only if the picture budget can also cover the per-plan picture limit, and that amount is set aside for its pictures, so every farmer who confirms before his set-aside is released can get his pictures; because a picture can cost more than the amount held for it, the budget may be passed only by pictures already running, and while it is passed his pictures are made later, automatically, once room returns or the next month begins (Q-216, Q-217), and a plan whose pictures cost more than was held for them may have its missing picture wait for the month's free room (Q-218; FR-025); the set-aside of a plan whose farmer has not confirmed within 7 days of the plan's start is released, the 7 days counting on through any harm pause (except for a step 1 result held back by a harm pause, whose 7 days count from the resume, Q-173, and for a Confirm kept during a harm pause and withdrawn because komy's finding names a table version its step 1 used, whose set-aside is kept until 7 days after the resume while the farmer confirms again on the remade step 1, Q-174) and not moved by his visits, and a farmer who confirms after that gets pictures only if the picture budget has room for them at the moment he confirms, judged once then (Q-169, Q-170; FR-025); the per-plan picture limit is set at the design stage with komy confirming (KES 20 at present, the value komy confirmed as sponsor at Gate 3 on 2026-12-11 together with the KES 10,000 monthly picture budget, MANIFEST.md Decisions; confirmed again with the picture hold after SPIKE-012, Q-220); the budget's monthly amount is decided at the design stage once picture companies are compared and real prices are known (KES 10,000 at present, as above); all money is in Kenya shillings. A remade step 2 gets new pictures only if its house details changed and the picture budget has room, and a failed picture never holds up the plan (Q-144, FR-023).
Source: Q-135 ("Separate picture budget ... Amount: Decide at design stage"), Q-139 ("Yes to both (Recommended): picture budget works like the Claude cap, per-plan limit set at design with komy confirming, KES, metres or feet"), Q-125 (up to 3 pictures), Q-144 ("New only if house changed (Recommended)"), Q-169 ("Budget pause: Free after 7 days (Recommended)"), Q-170 ("7-day rule: Keep counting, judge at confirm (Recommended)"), Q-173 ("Held farmer: Keep their money (Recommended)"), Q-174 ("Kept Confirm: Confirm again (Recommended)"), all user-turn:2026-12-11; review design-011 F-063 (revisits kept unconfirmed set-asides alive), review design-012 F-069; Q-216, Q-217 and Q-218 (user-turn:2026-12-21; review requirements-036 F-111)
Rationale: Pictures cost money per plan; without a guard komy's monthly spending has no upper limit. Without a time limit on unconfirmed set-asides, plans that are never confirmed, or a script that keeps revisiting them, can hold the budget full and stop all new plans.
Owner: sponsor
Priority: must
Consequence-of-omission: Picture spending runs without limit, or farmers who confirmed are refused their pictures.
Example: Given a made-up picture budget of KES 300, a per-plan picture limit of KES 30, KES 250 spent and KES 30 set aside, when a farmer starts a new plan, then he sees the pause message and no request is made (250 + 30 + 30 = 310); when the waiting farmer confirms 3 days after his plan's start, his pictures are made from his KES 30; had he not confirmed within 7 days, his KES 30 would have been released (the new farmer could then start), and a confirmation on day 9 would get pictures only if the budget then had KES 30 of room.
Acceptance-oracle: As FR-025, NFR-007 and VER-037 (with the 7-day fixture).
Assumptions: none
Dependencies: FR-025; the amount and the per-plan limit set at Gate 3 with komy confirming (KES 10,000 and KES 20 at present); the limit confirmed again with the picture hold (Q-220)
Open-questions: none

## BR-012 - The picture company gets only allowed details, under a lighter privacy treatment until a date after launch
Owning-gate: 2
Links: OUTCOME-001
Statement: The picture company receives only the house sizes, the bird type, the number of birds, the names of the parts to draw and the county; never the budget, the private link, the internet address or any other answer. It is named in the notice, which says plainly that we do not yet know how long that company keeps what it receives. Its keeping terms, accepted terms and the lawyer-checked written exception for handling outside Kenya follow after launch, by a deadline: the date komy sets at the design stage, or 3 months after launch or the first real sending from any copy, whichever comes first, if that is earlier (Q-153, Q-157); the exception step counts as done only when the Kenyan lawyer's written check finds it adequate for the sending (Q-159); if on the deadline the three steps are not all done, AI pictures stop, from every copy, until they are (Q-153), so real details go to the company without those steps for at most 3 months. The risk is written down and accepted by komy; until komy's formal risk acceptance and the Kenyan lawyer's written view exist, the hosted test copy sends nothing real to the picture company, and production does not launch (LP-P8). The lawyer's view is obtained and recorded, but does not decide the sending: details are sent even if the lawyer advises against it (Q-152, chosen against the recommendation; a serious data protection risk, RISK-017), and komy's acceptance of RISK-017 must cover that case. The farmer's browser never contacts the picture company: the planner fetches each picture itself and shows it from the platform (FR-024).
Source: Q-126 ("Also the county"), Q-131 ("Lighter for now"; komy told it is riskier under Kenya's data protection law), Q-136 ("After launch, by a date"), Q-140 ("Yes to both (Recommended)"), Q-152 ("Send anyway": komy chose this over the recommended no AI pictures and was told it is a serious legal risk), Q-153 ("3 months after launch (Recommended)"), Q-157 ("Whichever comes first (Recommended)"), Q-159 ("Only if lawyer finds it OK (Recommended)"), all user-turn:2026-12-11; SRC-032 (the platform's component check fails a component handling personal data outside Kenya without an exception)
Rationale: komy chose to go public first and finish the picture company's privacy steps by a set date at most 3 months after launch or the first real sending, and to send even against the lawyer's advice, knowing the risk.
Owner: data-owner
Priority: must
Consequence-of-omission: More farmer details than allowed reach a second outside company, or real details reach it before komy has accepted the risk and the lawyer has given a view (RISK-017).
Example: Given a made-up confirmed plan for 300 layers in Nakuru with a typed budget of KES 150,000, when the picture request is made, then it holds the house sizes, "layers", 300, the part names and "Nakuru", and not 150,000, the link or any other answer.
Acceptance-oracle: As FR-024, FR-026, FR-011 and VER-028: picture requests hold only the allowed fields; no planner page makes the farmer's browser contact the picture company; the notice names the company with the plain keeping line; LP-P8's records exist before launch, including the lawyer's written view whatever it concludes and komy's acceptance of RISK-017 for its current wording; no visitor's answer reaches the company from the hosted test copy before them; the date komy sets is no later than 3 months after launch; the date of the first real sending from any copy is recorded; from the deadline (komy's date, or 3 months after the earlier of launch and the first real sending if that is earlier) no picture request reaches the company from any copy unless the keeping terms, the accepted terms and a written check by the Kenyan lawyer finding the exception adequate for the sending are all recorded; a lawyer's check finding it not adequate, or giving no finding, leaves the stop in place.
Assumptions: none
Dependencies: LP-P4, LP-P8; the company chosen at design (Q-124)
Open-questions: none (Q-157 and Q-159 answered, user-turn:2026-12-11)

## BR-013 - Honest advice instead of refusals
Owning-gate: 2
Links: OUTCOME-001
Statement: Length, width and budget are typed freely, with no bands or upper or lower limits, and the planner gives an honest opinion instead of refusing: it says plainly what fits, what does not, and about how much more land or money it would take. When some but not all of the birds fit, the plan is for the birds that fit, saying why and about how much more the number asked would need, a mixed plan cut by the same share for every type (Q-142). When the land or money is far too small even for the smallest house (for a mix, as "How much fits" sets out), the farmer still gets the full plan and pictures, drawn for the number of birds he asked for, with strong warnings and the top line "Your land or money is not enough; you would need about X more"; X comes from the fixed tables, never from the AI. Money fits only if the budget covers the high end of the money needed (Q-149). The "strong warnings" are the top line, two fixed lines (on our drawing: "This drawing is for the birds you asked for. It does not fit your land."; on the money section: "These costs are for the birds you asked for. Your money does not cover them."), and the warning and money warning every plan carries (Q-156; FR-019).
Source: SRC-064 (komy: "should be manual entry; all should be flexible not restricted and based on the entries we should give an honest opinion"); Q-115 ("Accept, advise honestly (Recommended)"), Q-120 ("Full plan anyway"), Q-138 ("House they asked for"), Q-142 ("Plan for 300 (Recommended)"), Q-143 ("about X more as a range"), Q-149 ("Judge at high cost (Recommended)"), Q-156 ("Two fixed lines (Recommended)"), all user-turn:2026-12-11; Q-008 (X from the tables, analyst reading)
Rationale: komy wants farmers advised, not turned away; the refusals of v014 stopped real use on the test copy.
Owner: product-owner
Priority: must
Consequence-of-omission: Farmers with small land or money get nothing, or get a plan with no honest statement that it does not fit.
Example: Given made-up land of 4 m by 3 m and 500 layers asked, when the farmer submits, then step 1 says the land is not enough, about how much more is needed, and offers the full plan for 500 layers under the top line.
Acceptance-oracle: As FR-002, FR-015 and FR-019: no length, width or budget that is a number above zero is ever refused; every result whose land or money does not fit, money judged at the high end, states it and gives "about X more" from the tables; every far-too-small plan carries the top line and the two fixed lines.
Assumptions: A-006 (farmers read the top line and do not build or borrow as if the plan fitted; MANIFEST.md Assumptions, open), tested before launch by the farmer read-through (LP-P10, Q-155)
Dependencies: FR-002, FR-015, FR-019; LP-P10
Open-questions: none

## BR-014 - Three bird types and mixes, deep litter only, each type in its own house or walled section
Owning-gate: 2
Links: OUTCOME-001
Statement: The planner covers layers, broilers and improved kienyeji; one plan may mix them; all are on floor (deep litter) houses, never cages; in a mixed plan each type gets its own house or walled section on the same plot, sized and costed from its own tables, and the plan shows each type's figures and the totals, except the first-year figure and the payback line, which are shown for the whole plan only ("The first-year figure and when the setup money comes back"). Every plan is for 20 to 5,000 birds of each type: the farmer types 20 to 5,000 (Q-154), and a plan cut to the birds that fit never goes below 20 of a type; when it would, the plan is for the number asked under the "not enough" top line (FR-019; "How much fits", analyst reading). When one house of the largest size the tables allow for a type cannot hold its birds (published sources put naturally ventilated houses at no more than about 8 m wide, SRC-063), the plan gives that type several houses, each within the largest allowed size, all sized and costed from that type's tables (Q-154).
Source: Q-006 (re-answered: "Layers (eggs), Broilers (meat), Improved kienyeji"; offered with no recommended option), Q-123 ("Allow a mix"), Q-137 ("Separate house or section (Recommended)"), Q-154 ("20-5,000 per type (Recommended)"), all user-turn:2026-12-11; Q-039 (deep litter); SRC-058, SRC-061 (different space, feed, cycles and money per type)
Rationale: komy wants every common smallholder type covered; separate houses keep broilers' short batches apart from layers' long laying period.
Owner: product-owner
Priority: must
Consequence-of-omission: Farmers keeping broilers or kienyeji get no plan, or mixed flocks are planned in one house against the evidence.
Example: Given made-up inputs of 200 layers and 300 broilers, when step 2 is shown, then our drawing has a layer house and a broiler house (or walled sections), each sized from its own table, with money per type and in total.
Acceptance-oracle: For fixtures of each single type and each mix of two and three types, every result has one house or walled section per type whenever one house of the largest allowed size holds that type's birds, each sized from that type's tables, no cage anywhere, and money per type and in total (the first-year figure and payback line in total only); no plan shown has fewer than 20 birds of any type; a large-flock fixture (made-up 5,000 layers, with made-up tables whose largest layer house holds fewer) gets several layer houses, none larger than the largest allowed size, together holding all 5,000.
Assumptions: none
Dependencies: FR-001, FR-002, FR-005, FR-022
Open-questions: none

## BR-015 - The farmer builds from our exact drawing; AI pictures are for illustration only
Owning-gate: 2
Links: OUTCOME-001
Statement: Step 2 includes our own exact labelled drawing, drawn from the fixed tables, which is the one to build from and says so; it also includes up to 3 AI pictures, which may carry labels and which always say they are for illustration only, may contain mistakes, and that the farmer should use the measured drawing. komy accepted that labels in AI pictures can be wrong.
Source: Q-117 ("Drawing: Both ... Yes, picture with labels"; offered with no recommended option; komy told labels are sometimes wrong), Q-125 ("Up to 3 pictures"), Q-127 ("Our exact drawing (Recommended)"), all user-turn:2026-12-11; SRC-064 (the labelled 3D-style style komy wants)
Rationale: An appealing picture helps the farmer see the house, but only our drawing's sizes come from the tables.
Owner: product-owner
Priority: must
Consequence-of-omission: A farmer builds from a picture whose labels are wrong (RISK-018).
Example: Given a step 2 plan, when the farmer views an AI picture, then the picture page says it is for illustration only, may contain mistakes, and to use the measured drawing.
Acceptance-oracle: As FR-022, FR-023 and VER-034, VER-035.
Assumptions: none
Dependencies: FR-022, FR-023
Open-questions: none

## FR-001 - Planner form collects only allowed inputs, typed freely
Owning-gate: 2
Links: BR-005, BR-004, BR-013, BR-014
Verification: VER-001
Statement: A public page in English and Swahili, reachable without sign-in, from a "Farm planner" link on the public front page and, for signed-in roles, a tab, collects exactly: the length and width of the space the farmer can build on, each a typed number, in metres or feet (he picks the unit); his budget, a typed number in Kenya shillings; county from the list of Kenya's 47 counties; one or more bird types from layers, broilers and improved kienyeji, with the number of birds of each type as a typed whole number; water source (piped, borehole, rain tank, none); power (mains, solar, none); how the flock starts, how warm the area is (hot; warm; cool highland; not sure), what the ground is like (flat and dry; sloping; gets wet after rain; not sure) and his experience with chickens (Q-141): how the flock starts is asked once for each bird type chosen, layers and improved kienyeji each with day-old chicks; young growing birds; birds ready to lay; not sure, and not asked for broilers, which always start as day-old chicks; experience is asked once per plan, with first time; a few home chickens; kept chickens as a business before. Only fixed choices and typed numbers; no free-text, name, phone or exact-location field. Length, width and budget have no bands and no upper or lower limit: any number greater than zero is accepted (Q-115); a missing or unreadable answer gets the FR-009 message. The number of birds of each type chosen is a whole number from 20 to 5,000 (Q-154; Q-115 did not cover bird numbers); a number outside gets the FR-009 message naming the allowed range. The page shows the allowed range beside each bird-number field (analyst proposal). The page states that it covers layers, broilers and improved kienyeji, on deep litter only.
Source: SRC-001, SRC-017 and SRC-027 (Q-007, Q-010), SRC-020 (Q-021, Q-029), SRC-024 (Q-045), SRC-025 (Q-015), SRC-030 (Q-055); Q-006 (re-answered), Q-115, Q-123, Q-139 (KES; metres or feet), Q-141 ("Per-type start (Recommended)"), Q-154 ("20-5,000 per type (Recommended)"), user-turn:2026-12-11; SRC-064 (komy: "manual entry ... flexible not restricted")
Rationale: The flow starts from what the farmer has, in his own numbers, without identifying him.
Owner: product-owner
Priority: must
Consequence-of-omission: No plan can be prepared, farmers are forced into bands that do not fit them, or identifying details are collected.
Example: Given a visitor not signed in, when he opens the planner, then he can type 12 by 8 metres and KES 150,000, tick layers and broilers with 200 and 300 birds, and answer the fixed choices; there is no band list and no field for name or phone.
Acceptance-oracle: A client with no session gets the form in English and in Swahili; its fields are exactly those listed, each fixed-choice field with exactly its listed choices; choosing layers or improved kienyeji adds one flock-start question for that type, choosing broilers adds none, and experience appears once whatever the types chosen; there is no budget band, bird-type free text or free-text field; on a test copy, lengths and widths of 0.5 m, 3 m and 5,000 m, the same in feet, and budgets of KES 1, KES 150,000 and KES 50,000,000 are each accepted with otherwise valid answers and lead to a result, never to a refusal for size or amount; for each bird type, 20 and 5,000 birds lead to a result, and 19 and 5,001 get the FR-009 message naming the range 20 to 5,000.
Assumptions: Farmers can reach and use a web page on a phone with internet (A-001, open)
Dependencies: none
Open-questions: none

## FR-002 - Step 1: space check, budget check and rough money ranges
Owning-gate: 2
Links: BR-002, BR-004, BR-001, BR-013, BR-014, BR-010
Verification: VER-002
Statement: For answers that can be read, the planner works out with the fixed tables, for each bird type asked: the house or walled section the birds need, the other places the plan needs (feed store, water point, manure shed and clean-entry point with footbath, at their table sizes and placement for the ground answer), and the money; Claude then writes the step 1 result around those numbers in the farmer's language, and the planner shows: (a) a space check: whether the land, judged on its longer and shorter sides, holds the houses and the other places, and if not, what would fit and about how much more land the birds asked would need; (b) a budget check: whether the typed budget covers building the houses and the other places, the equipment and the running costs until the first sales (Q-143, "How much fits"), enough only if it covers the high end of the money needed (Q-149), and if not, about how much more, as one two-ended range in KES ("How much fits"); (c) rough money ranges: total setup cost, running cost per month, profit per month once the birds produce and the first-year figure after setup costs, each as bad, typical and good cases (Q-148), and when the setup money comes back, as one range of months from the good case to the bad case, counted from the arrival of the first birds (Q-143, Q-150; analyst reading of "rough": totals only, the item-by-item money is in step 2), with the "You could lose money" line wherever a case of profit per month goes below zero, the setup-loss line ("You could lose money: your setup money may not come back within 3 years.") beside a payback line that says "not within 3 years" and beside a first-year case below zero whose monthly profit is not below zero but whose setup money does not come back within 36 months, the setup-not-yet-back line beside a first-year case below zero whose monthly profit is not below zero and whose setup money is back to stay within 36 months, or the setup-dipped line where that case's running total had reached the setup cost within the first 12 months and dropped below again (in a mix, judged on the whole plan's total monthly profit and payback), the payback months counted to when the money is back to stay through month 36, with the dip sentence when a case comes back and then drops below again (Q-162), a restock line for each layer or kienyeji flock restocked within the 36 months, as one range of KES from the good case to the bad case and outside the budget check (Q-163), and a label saying what each profit figure does and does not take away and, for profit per month, the month or week it starts from and that it is an average over the cycle (in a mix, for the total, the month from which every type sells), all following "The flock cycle" (Q-160, Q-161; "How money ranges are built"); and the warning, the money warning, the estimate line (Q-145, BR-002), the structure note and the county note. The result offers the private link and a confirm choice for step 2. Where the land or money does not hold all the birds asked, FR-015 and FR-019 apply. No sketch or drawing is shown in step 1.
Source: Q-116 ("Space check, Budget check, Profit estimate, Step-by-step roadmap"), Q-119 ("quick result: space check, budget check, rough money ranges"), Q-142, Q-143, Q-145, Q-148, Q-149, Q-150, Q-160, Q-161, Q-162, Q-163, user-turn:2026-12-11; SRC-002 (Q-001), SRC-017 (Q-007, Q-008), SRC-024 (Q-039, the other places), SRC-030 (Q-043, Q-055)
Rationale: The farmer sees quickly and honestly whether his idea fits before asking for the full plan.
Owner: product-owner
Priority: must
Consequence-of-omission: The farmer gets no early honest view, or a full plan he cannot use.
Example: Given made-up tables in which 300 layers need KES 300,000 to 360,000 for building, equipment and running costs until the first eggs, 12 m by 8 m, KES 400,000, 300 layers, Nakuru, borehole, solar, birds ready to lay, warm, flat and dry, first time, when he submits, then step 1 says the land holds the layer house and the other places and the budget covers the money needed even at its high end, and shows bad, typical and good cases for setup, monthly running, monthly profit once laying and the first-year figure after setup costs, and when the setup money comes back as one range of months (for example "about 14 to 30 months"), each labelled with what it does and does not take away and with the month last checked, the "You could lose money" line beside any case of monthly profit that goes below zero, the setup-loss line beside any first-year case below zero that does not pay back within 36 months and beside a payback line saying "not within 3 years", and the setup-not-yet-back line beside any first-year case below zero whose monthly profit is not below zero and that pays back within 36 months; under the warning, the money warning, the estimate line, the structure note and the county note. With KES 330,000 instead, which covers the low end but not the high end, the money is not enough (Q-149): the plan is for the layers KES 330,000 covers at the high end (made-up tables: 275) and says the full 300 would need up to about KES 30,000 more (the good-case end, 300,000 less 330,000, is below zero, so the range is 0 to 30,000). With KES 250,000 instead, it says the full 300 would need about KES 50,000 to 110,000 more.
Acceptance-oracle: For each made-up fixture (single types and mixes, land and money that fit, fit partly and fit not at all, money between the low and high ends of the money needed, a bad case that is a loss, the setup fixture whose monthly profit is above zero and first-year figure below zero in every case, and the no-payback fixture whose monthly profit is zero or more in every case and whose bad case does not pay back within 36 months), the shown result has a space check, a budget check and the rough money figures, setup, monthly running, monthly profit once producing and first-year figure after setup as bad, typical and good cases, and the setup money back as one range of months from the good case to the bad case (once for the whole plan in a mix); every number equals the table outputs combined as "How money ranges are built" says; the budget check compares the budget with the high end of building, equipment and running costs until the first sales, and a budget between the low and high ends is treated as not enough; it states plainly when the land or money does not fit and gives "about X more" from the tables, for money as one range in KES from the good case to the bad case; for the loss fixture the loss line appears beside each monthly-profit case below zero; for the setup fixture no loss line appears and the setup-not-yet-back line sits beside each first-year case; for the no-payback fixture no loss line sits beside monthly profit, the setup-loss line sits beside the bad-case first-year figure and beside the payback line, and the setup-not-yet-back line sits beside the typical and good first-year cases only; in no fixture does the setup-not-yet-back line sit beside a case that does not pay back within 36 months; for the late-payback fixture the payback and first-year figures equal the month-by-month count through the flock cycle and the bad case shows "not within 3 years" with the setup-loss line; for the dip fixture and the ready-to-lay gap fixture the payback line with its dip sentence, the first-year lines and the restock lines are those set out under "The first-year figure and when the setup money comes back" (Q-162, Q-163), and no case below the setup cost at month 36 shows a payback month or the setup-not-yet-back line; for the kienyeji fixture the payback and first-year figures equal the month-by-month count through the borrowed layer cycle with kienyeji's own time to first egg of about 5 months, which is also the one used by its budget check and label start, and the borrowed-from-layers line is present (Q-161); every restock line is one range in KES and the budget check does not include it; for the mixed fixture the line beside each whole-plan first-year case follows the whole plan's total monthly profit and payback, and the total's label names the month from which every type sells; every profit label states what is and is not taken away, and every monthly-profit label its start and that it is an average over the cycle; no drawing or picture is shown; the warning, money warning, estimate line, structure note and county note are present.
Assumptions: none
Dependencies: FR-001
Open-questions: none

## FR-003 - AI text is checked before it is shown
Owning-gate: 2
Links: BR-002, BR-003, BR-010
Verification: VER-003
Statement: The planner shows every number itself, step numbers and the farmer's own answers included, in its own laid-out tables and fixed lines; Claude writes only the explaining words, and wherever it refers to a figure it writes a named slot from the plan's slot list, which the planner fills with its own value (DEC-033, decided by komy on 2026-12-11; Q-180). Before showing AI-written text, the planner withholds it if it contains any number written outside a slot, whatever its kind and even when it equals the value the tables give, or a slot that is not on the plan's slot list (DEC-033). A number is a number for this check however it is written: in figures, in words in English or Swahili, in a mix ("5 hundred", "mia 5"), or as a word standing for an amount ("half", "double", "a dozen", "nusu", "mara mbili"). Ordinals ("first", "fifth", "kwanza", "wa tano") follow komy's answers of 2026-12-18 to Q-184, Q-185 and Q-198 to Q-201, which replace his answers of 2026-12-12 to Q-184 and Q-185. An ordinal is always allowed where the planner itself writes it, in its own layout or in a slot it fills. Outside a slot, in Claude's text: (i) **a timing next to an approved time word passes**: an ordinal standing with a time word that is an entry of a reviewed time-word list komy approves entry by entry (his examples: week, month, wiki, mwezi), such as "the fifth week", "in the second month", "mwezi wa tano" or "wiki ya sita", is not treated as a number and passes whether or not it matches the tables; the check does not compare it with the tables, so a farmer may read a timing the tables did not give (Q-184, komy confirmed this after being told so; Q-198); (ii) **a fixed phrase on the reviewed ordinal-phrase list passes**: an ordinal inside a whole phrase that is an entry of a reviewed list komy approves entry by entry, such as "first aid" or "huduma ya kwanza" (his examples), passes (Q-185); step openers and order words such as "First,", "Secondly,", "Kwanza,", "first of all", "at first", "Jambo la kwanza" and "mara ya kwanza" pass only as such entries (Q-201); (iii) **everything else is withheld**: an ordinal whose sense the words do not show as (i) or (ii) is withheld ("Do not share it with any third party", "the first eggs" unless listed) (Q-198, "Block unclear"); an ordinal that carries an amount or a count is withheld even next to a time word: a share ("a third of the floor"), a count of things ("add a second drinker", "build a third house"), how often ("every second day", "kila wiki ya pili"), and an ordinal written with figures ("the 5th week", "21st day") (Q-199); and an ordinal timing in a sentence about vaccination, medicine or money is withheld even next to an approved time word, the health-tips rule and the money rules below applying as before (Q-200). **How the check tells such a sentence (Q-204, komy, user-turn:2026-12-18/Word list you approve (Recommended)):** a sentence is about vaccination, medicine or money when it holds a word or phrase from a reviewed trigger list per language that komy approves entry by entry, or, for money, a money slot (below), in three trigger groups, health, money and restocking (restocking counting as money because the restock line is a money figure from the tables, Q-163), with laying-end words as the fourth group of the same list (below); the proposed first entries for each group, which komy approves or strikes one by one, are listed under "The proposed first entries" below; a sentence that holds an ordinal timing and no trigger is not about vaccination, medicine or money, so sale, laying, arrival, buying and cleaning timings pass under (i), as the Q-200 record says of sale timings. So "Sell your broilers in the fourth week" is shown, while "Sell the broilers in the fourth week for the best price" (price), "Uza mayai mwezi wa tano upate pesa" (pesa), "Order new chicks in the fifth month" (new chicks), "Vaccinate the chicks in the second week" and "Chanja vifaranga wiki ya pili" are withheld; "Buy the second bag of feed in the third week" is withheld under Q-199 (an ordinal counting bags). **Laying timings (Q-205, komy, user-turn:2026-12-18/Block it (Recommended)):** an ordinal timing in a sentence about how long hens lay, that is, one holding a word from the laying-end group of the same reviewed list (proposed first entries below), is withheld like a money timing, because the laying period sets the flock cycle and the money (RISK-016); the check does not compare it with the tables. So "Your hens will keep laying until the ninetieth week" and "Kuku wataendelea kutaga hadi wiki ya tisini" are withheld, while "Your hens start laying in the fifth month" passes under (i). **Money slots (Q-206, komy, user-turn:2026-12-18/Yes, any price (Recommended)):** a sentence that holds any slot the planner fills with money or with a money month counts as a money sentence; the following are examples, not a closed list: a price, cost, income, profit, payback, restock or money-still-needed slot, the slot that repeats the farmer's typed budget, and the month in a profit label ("from about month 6") (review requirements-031 F-102), so "With [budget slot] you can buy your chicks in the second month" is withheld, and so are "Sell your eggs in the fifth month at [egg-price slot]" and "In the fifth month you will need [restock-cost slot]", while "Sell your eggs in the fifth month" is shown. **How the lists match and when they start working (Q-207, komy, user-turn:2026-12-18/Q-207 As recommended):** (1) a sentence ends at a full stop, question mark or exclamation mark followed by a space, a line break or the end of the text, or at a blank line; a single line break does not end a sentence and counts as a space when trigger and laying-end entries are matched, so a trigger split across two lines ("Order new" with "chicks in the fifth month" on the next line) is still found; a full stop inside a short form komy approves on the same list ("e.g.", "i.e.", "k.m.") does not end a sentence, even where the short form closes a real sentence, so the next sentence is then read with it and a trigger in either withholds a timing in the other (a refusal cost shown to komy, point 6 (c); review requirements-032 F-105); (2) a trigger or laying-end entry matches whole words, upper and lower case alike; an entry komy marks as a word part (shown here with a hyphen) also matches inside a longer word, so "-taga hadi" catches "kutaga hadi" and "wanataga hadi", while an English entry such as "KES" or "pay" is a whole word and does not catch "takes" or "repay"; because a whole-word entry catches only that exact form, in both languages each form needs its own entry unless a narrow word part covers it ("vaccinate" does not catch "vaccinated"; "lipa" does not catch "utalipa"), so the proposed first entries below list the common forms; (3) the trigger list starts empty, like the other lists, with the proposed first entries below offered to komy one by one; in each language no time-word entry takes effect while the trigger list lacks an approved entry in any of its four groups (health, money, restocking, laying-end) for that language, so approving "week" can never let "Vaccinate the chicks in the second week" through on an empty trigger list; read as holding at all times, so if a group later loses its last entry, time words stop working in that language until it has one again (analyst reading of Q-207, reading (68) in "Notes for the lead", for komy to confirm). **The proposed first entries** (analyst proposal, review requirements-031 F-101; each is approved or struck by komy; W marks a whole word, P a word part): English health, W: vaccine, vaccines, vaccinate, vaccinates, vaccinated, vaccinating, vaccination, vaccinations, immunise, immunised, immunising, immunisation, immunize, immunized, immunizing, immunization, booster, boosters, medicine, medicines, medication, medications, medicate, medicated, drug, drugs, dewormer, dewormers, deworm, deworming, dewormed, wormer, antibiotic, antibiotics, tablet, tablets, dose, doses, dosing, dosage, dosages, injection, injections, inject, injected, treatment, treatments; English money, W: KES, Ksh, shilling, shillings, money, cash, price, prices, priced, pricing, cost, costs, costing, costly, expensive, cheap, cheaper, fee, fees, profit, profits, profitable, loss, losses, investment, investments, invest, invests, invested, investing, income, revenue, earn, earns, earned, earning, earnings, pay, pays, paid, paying, payment, payments, repay, repays, repaid, repaying, repayment, spend, spends, spending, afford, loan, loans, borrow, borrows, borrowed, borrowing, debt, debts, capital, savings, budget, budgets; English restocking, W: new chicks, new flock, new birds, new batch, next flock, next batch, replacement birds, replacement flock, restock, restocks, restocked, restocking; English laying-end, W: keep laying, keeps laying, kept laying, keep on laying, go on laying, goes on laying, continue laying, continues laying, continued laying, lay until, lays until, laying until, lay up to, laying up to, stop laying, stops laying, stopped laying, end of lay, spent hen, spent hens, cull, culls, culled, culling; Swahili health: P -chanj (chanja, chanjo, kuchanja, wachanje, watachanjwa), W dawa, madawa, dozi, sindano, antibiotiki, tiba, matibabu, tibu, kutibu, utatibu, watibu; Swahili money, W: shilingi, pesa, fedha, hela, bei, gharama, faida, hasara, mapato, kipato, uwekezaji, kuwekeza, mtaji, akiba, deni, madeni, mkopo, mikopo, kopa, kukopa, utakopa, watakopa, alikopa, umekopa, bajeti, malipo, lipa, kulipa, ulipe, alipe, tulipe, mlipe, walipe, lipeni, and the everyday tense forms of "lipa" as whole words, every person with the future, present, perfect and past markers: nitalipa, utalipa, atalipa, tutalipa, mtalipa, watalipa, ninalipa, unalipa, analipa, tunalipa, mnalipa, wanalipa, nimelipa, umelipa, amelipa, tumelipa, mmelipa, wamelipa, nililipa, ulilipa, alilipa, tulilipa, mlilipa, walilipa; P -gharimu (inagharimu, itagharimu, zitakugharimu), P -lipia (lipia, kulipia, utalipia, watalipia, umelipia), P -lipwa (kulipwa, utalipwa, watalipwa, amelipwa); no broad word part such as "-lip" (it would also catch "alipofika" and "alipo"), and no "-lipa" (it would also catch "alipata" and "walipata"), which is why the active "lipa" forms are listed one by one; forms of "lipa" still not covered: conditional ("ukilipa"), object ("utawalipa", "nitakulipa"), relative ("unayolipa"), negative ("hutalipa", "hatulipi"), "-sha-" ("ukishalipa") and habitual ("hulipa"); Swahili restocking, W: vifaranga wapya, kundi jipya, kundi lingine, kuku wapya; Swahili laying-end: P -taga hadi (kutaga hadi, wanataga hadi), P -taga mpaka (kutaga mpaka, wataendelea kutaga mpaka), P -acha kutaga (kuacha kutaga, wataacha kutaga), W kuku waliochoka, kuku waliozeeka; short forms that do not end a sentence (below): e.g., i.e., etc., approx., vs., k.m., n.k. ("no." is not offered: it rarely shortens "number" in a text that may hold no figure, and it often ends a real sentence, "The answer is no."). **These starter lists are never complete** (Q-209, komy, user-turn:2026-12-18/Fix once, then stop (Recommended)): in both languages some words and forms will always be missing; a word or form that is not both listed and approved is not caught and passes, which is the leak komy accepted in Q-208; VER-039 flags shown timings that such words let through, so that komy can grow the list entry by entry. Known refusal costs (RISK-012): "loss" also catches "weight loss" or "feather loss" next to a timing; "invest" catches "invest time"; the word parts "-lipia" and "-lipwa" catch no harmless word the analyst knows of, but they have not been checked against a Swahili word list; the word part "-chanj" may rarely catch "kuchanja kuni" (to split firewood); "treatment" also catches "litter treatment"; "cull" and "spent hens" catch harmless sale advice about old hens next to a timing; "cheap" and "expensive" catch plain comparisons next to a timing. **What still passes (stated plainly):** an ordinal timing next to an approved time word whose sentence holds no listed trigger word, no laying-end word and no money slot passes under (i), even when it is in fact about health, money or the end of laying, for example "In the fifth month the eggs will cover your feed bill" or "Your hens give eggs right up to the ninetieth week" while no listed word catches them, or "Get the chicks their shots in the second week" while "shots" is not listed, or "Ukishalipa, anza kufuga mwezi wa pili" while the form "ukishalipa" is not listed (a word or form not on the list, in either language); and, because a short form not yet approved ends a sentence, a listed trigger can be cut off from its timing, as in "Buy the feed and vaccines etc. in the second week" before "etc." is approved, or "Chanja (k.m. dhidi ya Newcastle) wiki ya pili" before "k.m." is; the four-group gate does not wait for short forms, so this leak lasts until komy approves them (they are among the proposed first entries; review requirements-031 F-103); a heading followed by a blank line likewise ends its sentence; the withholding of Q-200 and Q-205 reaches as far as the trigger list does, and the laying-period rule below applies to ordinal timings only through the laying-end words (review requirements-030 F-100; komy accepted this reach, with such shown timings flagged in VER-039 and the list grown entry by entry: Q-208, user-turn:2026-12-18/Accept and grow list (Recommended)). The time-word list and the ordinal-phrase list start empty; each entry, komy's examples included, joins only with his own word for it, as the T-069 allow-list entries did (analyst reading of "one by one" and of Q-198's "time words komy approves"); until he approves entries, (i) and (ii) let nothing through. A fixed expression that states no amount and holds no ordinal is not a number and is allowed when it is an entry of the reviewed allow-list, each entry approved by komy: "at once" and "mara moja" (Q-106, Q-184), and, by komy's record of 2026-12-18 (T-069), "once the", "once you", "once they", "once your", "one by one", "for one thing", "double-check", "double-checked", "double-checking", "think twice", "moja kwa moja", "kila moja" and "moja moja"; "one another" was struck by komy, because "Add one another feeder" would then pass. An entry of any reviewed list that lets words through (the allow-list, the time-word list, the ordinal-phrase list and the safe-phrase list below) matches whole words within one line only: its words, and an ordinal with its time word, are joined by spaces or tabs, never across a line break, so that a word at the end of one line cannot hide inside an entry that runs on into the next line (komy's "Close the gap", T-069, for the allow-list, its old entries included; Q-202 for the safe-phrase and ordinal-phrase lists; analyst reading for the time-word list, which Q-198 created after Q-202 was asked). A number, amount word, count word or ordinal next to an entry is still read ("Once the chicks arrive, feed them twice a day" is withheld). Every value the planner fills into a slot is of an allowed kind in "Kinds of number in a plan" and equals the value the fixed tables give for those inputs, including every money figure, which must also appear only as a range, with exactly two exceptions (review requirements-015 F-064; analyst reading): the farmer's typed budget repeated back, and "up to about KES N more" where N equals the tables' high end of the money still needed, which is read as the range 0 to N; a three-case figure's bad, typical and good case values count as a range only when all three appear together, each equal to the table outputs (Q-148; analyst reading), and a case value shown on its own fails; the three figures "How money ranges are built" shows as two-ended ranges count as a range when both ends appear together and equal the tables' good-case and bad-case values: "about KES A to B more" (and its "up to about KES N more" form), the payback line ("about N to M months", "about N months, or not within 3 years in a bad case", "not within 3 years", each with "back to stay" and, where a case dips, followed by the dip sentence with its month R, which names the case when only one case dips, Q-162, Q-165 (a)), which is a range of months, not money, and the restock line ("At about month X you will need about KES A to B for new chicks and feed", Q-163, or the wording komy chose in Q-165 (b), "By about month X (counted from when your first birds arrive) you will need about KES A to B for new chicks and feed"), whose month X is a timing from the tables; any other single money figure, such as one exact price, fails. The check also confirms that the text contains no structural specification and no siting distance (Q-043), names no medicine, vaccine product, dose, schedule or diagnosis (the full health-tips rule, Q-011, Q-035; a "vaccination (plan with your vet)" cost range is allowed, Q-132), names no payment or messaging-app term from the platform's banned list (SRC-010, Q-041), and makes no promise or guarantee of profit, income or a selling price, nor says the setup money will or does come back for a case whose tables give "not within 3 years" (analyst reading of the money warning "We do not promise any profit", Q-128, and of SRC-062's claims not to make; review requirements-017 F-073), nor gives a first-reach month as the month the setup money comes back for a case that dips, nor says the farmer's budget covers the restock money (Q-162, Q-163; review requirements-019 F-079), nor presents a profit per month as applying from earlier than the start its label names, or as what every single month earns, or the hens as laying beyond the laying period the tables give (review requirements-018 F-077, F-078; "The flock cycle"; for an ordinal timing next to an approved time word this is checked only through the laying-end words, Q-205, with no comparison with the tables). For the search for promises and guarantees of profit, income or a price only, a fixed safe phrase that holds its own negation and is an entry of the reviewed safe-phrase list (for example "no profit is guaranteed", "no income is guaranteed", "not guaranteed", "no guarantee", "cannot promise you", "hakuna uhakika wa faida", "hakuna dhamana", "hakuna ahadi ya faida") is not a promise and is set aside before that search; every other rule still reads the same words, and a promise elsewhere in the text is still withheld ("No profit is guaranteed, but you will earn a steady income" is withheld) (Q-197; T-067, approved and merged on komy's word on 2026-12-18; the list, like the other word lists, stays unchecked until the SLICE-007 sign-off and LC-1). Text that fails is not shown, and the farmer sees "The planner is busy, please try again later"; the same message shows when Claude does not answer; every withheld result is counted (FR-012). The check meets NFR-006. The AI pictures are not checked by this check (Q-117, Q-127).
Source: SRC-013, SRC-017 and SRC-027 (Q-008, Q-009), SRC-019 (Q-011), SRC-020 (Q-020), SRC-025 (Q-015, Q-035, Q-041), SRC-030 (Q-043, Q-057); Q-116, Q-128, Q-132, Q-162, Q-163, Q-165 (user-turn:2026-12-11); SRC-062; DEC-033 (decided by komy as architect, receipt user-turn:2026-12-11/DEC-028: A: planner writes numbers (Recommended)); Q-180 (user-turn:2026-12-12/Update the requirement wording); Q-184 (re-answered user-turn:2026-12-18/No, allow them + Yes, allow them; replaces user-turn:2026-12-12/Yes, count them as numbers); Q-185 (re-answered user-turn:2026-12-18/Allow a reviewed list (Recommended); replaces user-turn:2026-12-12/Refuse in any sense); Q-198 (user-turn:2026-12-18/Block unclear (Recommended)); Q-199 (user-turn:2026-12-18/Q-199 Yes, keep blocked (Recommended)); Q-200 (user-turn:2026-12-18/Q-200 Yes, keep blocked (Recommended)); Q-201 (user-turn:2026-12-18/Approve one by one (Recommended)); Q-202 (user-turn:2026-12-18/Q-202 Yes (Recommended)); Q-204 (user-turn:2026-12-18/Word list you approve (Recommended)); Q-205 (user-turn:2026-12-18/Block it (Recommended)); review requirements-029 F-092, F-093; review requirements-030 F-098 to F-100; Q-206 (user-turn:2026-12-18/Yes, any price (Recommended)); Q-207 (user-turn:2026-12-18/Q-207 As recommended); Q-208 (user-turn:2026-12-18/Accept and grow list (Recommended)); Q-209 (user-turn:2026-12-18/Fix once, then stop (Recommended)); Q-106 (user-turn:2026-12-06/No number: it's an expression (Recommended)); the allow-list entries and the one-line rule: komy's record of 2026-12-18 in T-069 (`.agent-pipeline/tasks/T-069.md`; `evidence/I002-NUMBER-FIX/report.md`, sections C and "How the allow-list matches"); the safe-phrase list: T-067 (`.agent-pipeline/tasks/T-067.md`; `evidence/I002-CONTENT-FIX/report.md`) and Q-197 (open, architect: the ADR-004 (4) wording, Gate 4); `evidence/I002-NUMBER-DIAGNOSIS/report.md` (T-068, option D)
Rationale: The AI may write numbers, money or promises it was told not to, often as words.
Owner: risk-owner
Priority: must
Consequence-of-omission: An invented density, a single exact price or a promised profit reaches the farmer.
Example: Given a stand-in AI that writes "you will earn KES 40,000 a month" when the tables give KES 15,000 to 40,000, when the result is prepared, then that text is not shown; given one that writes "between fifteen and forty thousand shillings a month, as an estimate", which equals the tables but is written outside a slot, then it is not shown either (DEC-033); given one that writes "your profit per month once the birds produce is [the profit-per-month slot], an estimate", then it is shown, with the planner's bad, typical and good cases in the slot.
Acceptance-oracle: With a stand-in AI returning, outside a slot, any number (a wrong one or one equal to the tables; in figures, words or mixed, in either language, an amount word, or an ordinal that is neither next to an approved time word nor inside a listed phrase, such as "Do not share your plan with any third party", "Ask a vet for a second opinion", "First, clean the house" or "Kwanza, safisha banda" while none of them is listed (Q-185, Q-198, Q-201); an ordinal carrying an amount or a count, such as "a third of the floor", "add a second drinker", "every second day", "kila wiki ya pili" or "the 5th week" (Q-199); an ordinal timing about vaccination, medicine or money, that is, in a sentence holding a trigger word, such as "vaccinate the chicks in the second week", "chanja vifaranga wiki ya pili", "your setup money comes back in the second year", "Sell the broilers in the fourth week for the best price", "Uza mayai mwezi wa tano upate pesa" or "Order new chicks in the fifth month", even with an approved time word (Q-200, Q-204), including English forms caught by their own entries ("Plan the vaccination in the second week", "Get the chicks vaccinated in the second week", "Give the medicines in the first week", "Sell when prices are best in the fourth week"), a sentence with an approved short form ("Buy the feed and vaccines etc. in the second week" once "etc." is approved), an inflected Swahili trigger caught by a word-part entry ("Wachanje vifaranga wiki ya pili"), a Swahili tense form caught by its own entry ("Utalipa vifaranga mwezi wa pili"), a loss timing in each language ("You may make a loss until the fifth month", "Utapata hasara hadi mwezi wa tano"), a passive "lipa" form caught by "-lipwa" ("Utalipwa mwezi wa tano"), "Weka fedha za chakula mwezi wa tatu" (fedha), "Kuku wataendelea kutaga mpaka wiki ya tisini" (-taga mpaka), and a trigger split across a line break ("Order new" with "chicks in the fifth month" on the next line) (Q-207); an ordinal timing in a sentence holding a money slot, such as "Sell your eggs in the fifth month at [egg-price slot]", "Mwezi wa tano utahitaji [restock-cost slot]" or "With [budget slot] you can buy your chicks in the second month" (Q-206, any money slot); an ordinal timing of when hens stop laying, such as "Your hens will keep laying until the ninetieth week" or "Kuku wataendelea kutaga hadi wiki ya tisini" (Q-205); and any ordinal timing while the trigger list of that language lacks an approved entry in one of its four groups (Q-207)), a number, count word or ordinal next to an allow-list entry ("Once the chicks arrive, feed them twice a day"), an entry of any reviewed list broken by a line break so that a word would hide in it ("Feed them once" with "the chicks arrive." on the next line; Q-202), a promise next to a safe phrase ("No profit is guaranteed, but you will earn a steady income"), or a slot not on the plan's slot list, a money figure as a single value, a promise of profit, a structural specification, a siting distance, a warmth method the tables do not name, a medicine, vaccine product, dose, schedule or diagnosis, or a banned payment or messaging-app term, the farmer never sees that text; a reply with no number outside a slot, such as "plan your vaccinations with a vet", or one holding an allow-list entry, such as "mara moja", "one by one" or "moja kwa moja" (Q-106, Q-184, T-069), a safe phrase, such as "No profit is guaranteed" or "Hakuna uhakika wa faida" (T-067, Q-197), an ordinal phrase or step opener komy has approved for the reviewed list (Q-185, Q-201), or an ordinal next to a time word komy has approved, such as "the eggs come in about the fifth month" or "mayai huja mwezi wa tano" once "month" and "mwezi" are listed, whether or not that timing matches the tables, as in "sell your broilers in the fourth week" where the tables give about week 6, "uza mayai mwezi wa tano", "your hens start laying in the fifth month", "It takes until the fifth week for the chicks to settle" (no whole-word "KES") or "Sell your eggs in the fifth month" (no money slot), none holding a trigger word, laying-end word or money slot, and, by the stated reach of the list, "Your hens give eggs right up to the ninetieth week" while no listed word catches it, "Get the chicks their shots in the second week" while "shots" is not listed, "Ukishalipa, anza kufuga mwezi wa pili" while "ukishalipa" is not listed, "Buy the feed and vaccines etc. in the second week" while "etc." is not approved; and the harmless "Vifaranga walipofika wiki ya pili, walikuwa wazima", which no entry catches, since there is no broad "-lip" word part (Q-184, Q-198, Q-200 record, Q-204, Q-206 to Q-208), is shown, with each slot from the plan's slot list filled by the planner with a value equal to the tables in its allowed form: a vaccination cost range, the farmer's own answer repeated back (his typed budget included), "about KES A to B more" or "up to about KES N more" with A, B and N equal to the tables' figures, a payback range equal to the tables' back-to-stay months, or a restock line whose month and range equal the tables', while a single exact price (for example "a chick costs KES 110") is never shown; with a failing or silent stand-in the farmer sees only the busy message; the check passes the NFR-006 test set.
Assumptions: none
Dependencies: FR-002
Open-questions: none blocking; Q-198 to Q-202 and Q-204 to Q-208 answered 2026-12-18; Q-197 stays open (non-blocking, architect) for the ADR-004 (4) wording at Gate 4

## FR-004 - Private link to return
Owning-gate: 2
Links: BR-004, BR-005
Verification: VER-004
Statement: With each step 1 result the farmer gets a private link; opening it within 30 days of the last visit shows his result and the confirm choice, or his step 2 plan once made; after deletion it shows that the plan has expired and nothing of it. The planner records each plan's last visit exactly as defined under "Last visit": a load of the plan page through the link by a person moves it (including during a harm pause and by anyone holding a forwarded link); komy's help opening (Q-048), automated fetches such as messaging-app link previews, openings after deletion, and restoring from a backup do not.
Source: SRC-017 and SRC-027 (Q-010), SRC-020 and SRC-029 (Q-022), SRC-023 (Q-048), SRC-030 (Q-057), SRC-035 (Q-060 a)
Rationale: The two-step flow needs a way back without a name or phone, and the deletion clock moves only when the farmer really comes back.
Owner: product-owner
Priority: must
Consequence-of-omission: The farmer cannot confirm, or plans are kept alive by link previews longer than allowed.
Example: Given a made-up plan created 10 days ago, when its link is opened in a person's browser, then the result and confirm choice show and its last visit becomes that time; when a made-up link-preview fetch reads it, then its last visit does not change; given one deleted, then "expired" shows.
Acceptance-oracle: A fresh link shows the result; a link after deletion shows only the expired message; on a test copy with a moved clock, a person's load sets the last visit, while komy's help opening, a link-preview fetch, an opening after deletion and a restore each leave it unchanged.
Assumptions: none
Dependencies: FR-002
Open-questions: Q-026

## FR-005 - Step 2: the full mini business plan after confirmation
Owning-gate: 2
Links: BR-004, BR-001, BR-002, BR-003, BR-010, BR-014, BR-015
Verification: VER-005
Statement: When the farmer confirms his step 1 result, the planner prepares, in his language, the full mini business plan: (a) setup costs item by item (houses, other places, equipment, materials with quantities, first birds), each a range; (b) running costs per month item by item (feed with its bag size, labour, water, power, litter and others the tables hold), including a "vaccination (plan with your vet)" cost range with no product, dose or schedule; (c) income and profit per month once the birds produce, the first-year figure after setup costs (income less running costs over the 12 months from the arrival of the first birds, less the setup cost), and when the setup money comes back, counted from the same start, as one range of months from the good case to the bad case or "not within 3 years" (Q-143, Q-150); every money figure in (a) to (d) is shown as bad, typical and good cases except the two-ended lines that "How money ranges are built" names (the payback line, the restock line and, where it appears, "about X more" for money), each shown as one range from the good case to the bad case, as that section says (Q-148, Q-143, Q-162, Q-163; review requirements-020 F-081), with the "You could lose money" line wherever a case of profit per month, or of a way's profit in (d), goes below zero, the setup-loss line ("You could lose money: your setup money may not come back within 3 years.") beside a payback line that says "not within 3 years" and beside a first-year case, or a case of a way's profit in (d), that is not a running loss but whose setup money does not come back within 36 months, and the setup-not-yet-back line beside a first-year case below zero whose monthly profit is not below zero and whose setup money is back to stay within 36 months, or the setup-dipped line where that case's running total had reached the setup cost within the first 12 months and dropped below again (in a mix, judged on the whole plan's total monthly profit and payback; each way's profit in (d) is per month and does not take away setup; "How money ranges are built"); all following "The flock cycle" (Q-160: spent hens sold, that income counted, and a new flock reared with no eggs for about 5 months, its costs counted; profit per month the average over one whole cycle from the first sales; Q-161: improved kienyeji borrow the layer cycle, marked low, with the borrowed-from-layers line); the payback months counted to when the money is back to stay through month 36, with the dip sentence when a case comes back and then drops below again (Q-162); a restock line for each layer or kienyeji flock restocked within the 36 months, one range of KES from the good case to the bad case, outside the budget check (Q-163); each profit figure's label says plainly what is and is not taken away and, for profit per month, the month or week it starts from and that it is an average over the cycle (for a mix total, the month from which every type sells); (d) the rent versus lease versus build comparison (FR-021); (e) the full step-by-step roadmap per bird type, following the full health-tips rule (general husbandry only, no medicine, vaccine product, dose or diagnosis, health problems referred to a registered vet or para-professional; it may say "plan your vaccinations with a vet"); (f) our exact labelled drawing (FR-022); (g) up to 3 AI pictures (FR-023); (h) the warning, the money warning, the estimate line (Q-145, BR-002), the structure note and the county note, and the materials label on the materials list until the fundi's check is done (Q-145, Q-146); and reflects the four extra answers (FR-016). For a mixed plan each type's figures and the totals are shown, the first-year figure and the payback line for the whole plan only (BR-014). Its layout may take inspiration from the Ghanaian rented versus self-built plan komy showed, never copying it and using no Ghanaian figure (Q-133, CON-005). Every number comes from the fixed tables.
Source: SRC-002 (Q-001), SRC-013, SRC-019 (Q-011), SRC-025 (Q-035), SRC-020 (Q-005, the materials list); Q-116, Q-119, Q-121, Q-122, Q-127, Q-132, Q-133, Q-143, Q-145, Q-148, Q-150, Q-160, Q-161, Q-162, Q-163 (user-turn:2026-12-11); SRC-059, SRC-061, SRC-063 (laying period, spent-hen and kienyeji prices, rearing gap and cost); SRC-064; the setup-loss line, the mixed-plan line rule and the comparison's per-month profit are analyst readings (review requirements-017 F-073, F-074)
Rationale: The full plan is what the farmer starts his business from.
Owner: product-owner
Priority: must
Consequence-of-omission: The farmer gets only the quick result, with no costs, roadmap or drawing to act on.
Example: Given a confirmed made-up plan for 300 layers, when the farmer opens his link, then he sees setup and monthly costs item by item as bad, typical and good cases, including the vaccination cost range, monthly income and profit once laying, the first-year figure after setup costs, when his setup money comes back (for example "about 14 to 30 months"), the three-way comparison, the roadmap, our drawing and up to 3 AI pictures, with the warnings and notes.
Acceptance-oracle: For each confirmed fixture, the step 2 plan holds parts (a) to (h); every money figure other than the two-ended lines that "How money ranges are built" names (the payback line, the restock line and "about X more" for money) shows bad, typical and good cases with its month, and each of those two-ended lines shows one range whose ends equal its good-case and bad-case values (review requirements-020 F-081), equal to the table values combined by the three-case rule; for the made-up loss fixture the "You could lose money" line appears beside each case of profit per month that goes below zero; for the made-up setup fixture (profit per month above zero in every case, first-year figure below zero in every case) no loss line appears and the setup-not-yet-back line appears beside each first-year case; for the made-up no-payback fixture no loss line appears beside monthly profit, the setup-loss line appears beside the bad-case first-year figure and beside the payback line, and the setup-not-yet-back line beside the typical and good first-year cases only; for the made-up mixed fixture (bad-case broiler profit per month below zero, bad-case whole-plan total above zero) the loss line appears beside the bad-case broiler monthly profit and the line beside the bad-case whole-plan first-year figure follows the whole plan's total monthly profit and payback, and the total's label names the month from which every type sells; for the made-up late-payback fixture the payback and first-year figures equal the month-by-month count through the flock cycle (spent-hen sale, new flock's costs, months with no eggs) and the bad case shows "not within 3 years" with the setup-loss line; for the made-up dip fixture and ready-to-lay gap fixture the payback line with its dip sentence, the first-year lines and the restock lines are those set out under "The first-year figure and when the setup money comes back" (Q-162, Q-163), and no case below the setup cost at month 36 shows a payback month or the setup-not-yet-back line; for the made-up kienyeji fixture the payback and first-year figures equal the month-by-month count through the borrowed layer cycle with kienyeji's own time to first egg of about 5 months, old hens at the kienyeji mature-bird price, and the borrowed-from-layers line is on the page (Q-161); every restock line is one range in KES with its month last checked; every monthly-profit label names its start and that it is an average over the cycle; the first-year figure equals income less running costs over the 12 months from the arrival of the first birds less the setup cost; the setup-money-back line is one range whose ends equal the tables' good-case and bad-case back-to-stay months counted from the same start (or "not within 3 years"), shown once for the whole plan in a mixed fixture; every profit label states what is and is not taken away; materials quantities and equipment counts equal the table outputs; no medicine, vaccine product, dose, schedule or diagnosis appears and every roadmap step on bird health refers to a registered vet or para-professional; no Ghanaian figure or copied text appears; the warnings and notes, the estimate line included, are on the page, our drawing and the printable form; the materials list carries the materials label while LC-2 is not done.
Assumptions: none
Dependencies: FR-004; FR-020 to FR-023
Open-questions: none

## FR-006 - Deletion after 30 days
Owning-gate: 2
Links: BR-005
Verification: VER-006
Statement: Each farmer's inputs (including his typed budget), results, AI text, our drawing, AI pictures and private link become due for deletion 30 days after his last visit and are removed from the planner's own records at the first daily run after that, never later than 31 days. Every other place planner data may sit is listed under "Where planner data may sit", each with its own limit: no copy in any backup or recovery archive more than 31 days after the last visit, and a restore never resets the last visit; logs never keep the link or answers and keep an internet address at most 7 days; nothing of the plan in the event log; Anthropic's and the picture company's copies are outside the 31-day limit and stated in the notice (FR-011); no store komy owns holds planner requests or replies for Anthropic (Q-066).
Source: SRC-017 and SRC-027 (Q-003, Q-010), SRC-020 and SRC-029 (Q-022, Q-053), SRC-023 (Q-038), SRC-030 (Q-056), SRC-031 (Q-058), SRC-035 (Q-060), SRC-039 (Q-061), SRC-040 (Q-065, Q-066); Q-131, Q-136 (picture company)
Rationale: komy allowed keeping only for the return visit and promised the platform keeps nothing past 31 days.
Owner: data-owner
Priority: must
Consequence-of-omission: Farmer inputs are kept longer than allowed, or the notice's promise is untrue.
Example: Given a made-up plan last visited 31 days ago, when the planner's records, backups and recovery archive of the test copy are searched, then nothing of it is found, its pictures included.
Acceptance-oracle: After the deletion run on a test copy, no plan, drawing or picture whose last visit is more than 30 days before the run is in the planner's records; no backup or recovery copy holds a plan more than 31 days after its last visit, and a restored plan keeps its last visit; no planner log entry holds a link or answer or an address older than 7 days; each place in "Where planner data may sit" meets its limit (VER-019).
Assumptions: none
Dependencies: none
Open-questions: none

## FR-007 - Only allowed fields go to Claude
Owning-gate: 2
Links: BR-005, BR-002
Verification: VER-007
Statement: What is sent to Claude contains only the allowed inputs (land length and width with their unit, the exact typed budget, county, bird types and the number of each, water source, power, flock start, warmth, ground and experience) and the fixed-table numbers, never a name, phone number, exact location, private link or internet address. Nothing is sent to Claude by the picture path, and nothing Claude receives is sent to the picture company except as FR-024 allows.
Source: SRC-017 and SRC-027 (Q-007), SRC-024 (Q-045), SRC-030 (Q-055); Q-134 ("Yes, Claude gets it (Recommended): never the picture company"), Q-006, Q-123 (user-turn:2026-12-11)
Rationale: The data-owner allowed sending farmer details to Claude only on these terms.
Owner: data-owner
Priority: must
Consequence-of-omission: Identifying details go to an outside service.
Example: Given a made-up request with a typed budget of KES 150,000, when the planner calls the AI stand-in, then the recorded request holds the allowed fields including 150,000, and no link or address.
Acceptance-oracle: Every request recorded by the AI stand-in over the fixture set holds only allowed fields, the typed budget among them, and never a link or internet address.
Assumptions: none
Dependencies: none
Open-questions: none

## FR-008 - Pause at the monthly Claude cap
Owning-gate: 2
Links: BR-006
Verification: VER-008
Statement: **What changed.** Since v014: "AI cost" means the Claude cost only (Q-135), "preliminary plan" means the step 1 result and "final design" means the step 2 text; picture costs are under FR-025. Since the v022 approval, new rules from komy's answers: the step 2 set-aside of a plan not confirmed within 7 days is released (Q-172); a Confirm pressed during a harm pause counts when pressed (Q-171); a step 1 result held back by a harm pause keeps its step 2 set-aside until 7 days after the resume (Q-173); a Confirm kept during a harm pause and then withdrawn because komy's finding names a table version its step 1 used keeps its step 2 set-aside until 7 days after the resume while the farmer confirms again on the remade step 1 (Q-174). New analyst readings, for komy to confirm: a late confirmer turned away for lack of room may press Confirm again, each press a new room check, with its own fixed message (reading 59 (b)); the Claude pause message is FR-025's message and names no end date (reading 59 (d)). The other rules are those of v014, whose readings were confirmed at the v012 approval. The planner records the Claude cost of each request in KES, converted at an exchange rate komy sets by hand and checks against the bill, kept recorded with the cost. Before each new step 1 plan it checks that the month's recorded cost, plus everything held or set aside for plans already started, plus the most the new step 1 and its step 2 can cost, stays within the KES 25,000 cap; if not, it makes no request, shows a polite pause message, and resumes new step 1 plans when room comes back: on the first day of the next month at midnight East Africa Time (SRC-012), or earlier when a 7-day release (below) frees enough room; so the pause message names no end date and never says "until the next month", and is the same message as FR-025's (analyst reading, Q-172). When the check passes and step 1 starts, the planner holds the most that request can cost and sets aside, against the cap, the most its step 2 can cost; when the request ends, the hold is replaced by the actual cost. A start that produces no shown step 1 result (Claude busy, refusing or not answering, or its text failing FR-003) releases at once the rest of its hold beyond the actual cost and the whole amount set aside for its step 2, and the actual cost stays recorded (follows from Q-074 A). When a farmer confirms before his step 2 set-aside is released, the first attempt at his step 2 is paid from the amount set aside for it, so it is made even while new step 1 plans are paused. **Release after 7 days** (Q-172, the same rule as the picture release in FR-025): if the farmer has not confirmed within 7 days of the plan's start, the amount set aside for his step 2 is released; the 7 days count from the first step 1 start of the plan and keep running through any harm pause (FR-014), no visit, "Open my plan" press or remade step 1 moves them, and the release happens no later than 1 hour after the 7 days end; **the first exception is a step 1 result held back by a harm pause** (FR-014), whose farmer sees only the pause message and cannot press Confirm: its 7 days count from komy's resume instead, so its step 2 set-aside is kept through the pause and until 7 days after the resume, then released as above if he has not confirmed (Q-173; a remade step 1 does not move this date either); "confirms" has FR-025's meaning, so a Confirm pressed during a harm pause counts at the moment it is pressed and keeps a set-aside still held then (Q-171); **the second exception is a Confirm kept during a harm pause and then withdrawn** under FR-014 because komy's recorded finding names a table version its step 1 used (Q-174): no step 2 is made from the old step 1, and the step 2 set-aside kept from that press stays set aside until 7 days after komy's resume, whatever his visits and the remade step 1; if he presses Confirm again on the remade step 1 by then, his step 2 is made from it as for any confirmed plan, and otherwise it is released no later than 1 hour after, a later press being a confirmation after the release (below). A farmer who confirms after the release gets his step 2 only if the cap has room at that moment: the month's recorded cost, plus everything held or set aside, plus the most his step 2 can cost, stays within the cap; if it does, that most-cost is set aside again from that press and his step 2 is made from it as for any confirmed plan (during a harm pause, after the resume); if not, no request is made and nothing is set aside, he sees a polite fixed message (Q-070; analyst proposal for the English wording: "Your full plan cannot be made just now. Please press Confirm again in a few days; if it still cannot be made, press it again early next month."; final words with the translator and the lawyer), his step 1 result, link and plan stay under the usual 30-day rule, and each later Confirm press is a new room check made at that press (analyst reading). Otherwise an amount set aside is released when step 2 is shown or the plan is deleted, or, for a withdrawn Confirm, 7 days after the resume as above (Q-174). Amounts set aside for plans still waiting at the month change count against the new month's cap. When komy changes the exchange rate, every amount held or set aside is re-valued at the new rate. No request of any kind starts if it could take the month's recorded cost past the cap: an attempt at step 2, first or later, starts only if its set-aside amount plus the free room under the cap covers the most that attempt can cost at the current rate; otherwise the farmer sees the pause message for his step 2, can try again after the month changes, and keeps his plan and its confirm choice under the usual 30-day rule. Remakes under FR-014 are paid as in v014: a remade step 1 result is a new request with its own hold, its step 2 amount already counted (once that amount is released at 7 days, it is set aside again only at a confirmation whose room check passes); a remade step 2 draws on what is left of its set-aside amount plus the free room under the cap; a remade shown step 2, whose set-aside amount was released when shown, draws wholly on the free room; a remake that does not fit makes no request, shows the pause message, keeps the plan and its set-aside amount, and is tried at the first visit after the month changes; a remake that produces no shown result releases the rest of its hold but not the plan's set-aside amount.
Source: SRC-017 and SRC-022 (Q-012), SRC-022 and SRC-026 (Q-049), Q-024, SRC-045 (Q-074 A), SRC-049 (Q-078 c), SRC-051 (Q-081 a); the v014 rules' readings were confirmed at the v012 approval (MANIFEST.md Approvals, requirements/v012); Q-135 (the cap is for Claude only); Q-171 ("Pause press: Counts when pressed (Recommended)"), Q-172 ("Claude money: Yes, same 7 days (Recommended)"), Q-173 ("Held farmer: Keep their money (Recommended)"), Q-174 ("Kept Confirm: Confirm again (Recommended)"), user-turn:2026-12-11; review design-011 F-063 (revisits kept unconfirmed set-asides alive), review requirements-023 F-083 (held step 1 result), review design-012 F-069 (withdrawn Confirm); analyst readings 59 (b) and (d), not yet confirmed
Rationale: komy's Claude limit stays exact, every farmer who confirms his step 1 result within 7 days can still get his step 2, and plans nobody confirms, or a script that keeps revisiting them, cannot hold the cap for longer than about 7 days.
Owner: sponsor
Priority: must
Consequence-of-omission: Claude costs exceed what komy agreed to pay, or farmers holding a step 1 result are refused their step 2.
Example: Given a made-up cap of KES 100, most costs KES 4 and KES 6, KES 83 recorded and KES 12 set aside on 20 June, when a new farmer starts, then he sees the pause message (83 + 12 + 4 + 6 = 105); when a waiting farmer confirms, his step 2 request is made from his KES 6 and costs KES 5, leaving KES 88 recorded and KES 6 set aside; on 1 July at 00:00 East Africa Time new plans resume. Given instead KES 60 recorded and KES 12 set aside, when a new start passes (82) and its text fails after costing KES 3, then KES 63 is recorded and its other KES 1 and its KES 6 are released at once. Given a plan started on 2 June at 10:00 and not confirmed, then its KES 6 is released by 11:00 on 9 June, even if its link was opened on 5 and 8 June; a confirmation on 11 June gets step 2 only if recorded cost plus everything held or set aside plus KES 6 is at most KES 100 then, and otherwise shows the fixed message and may be pressed again later (Q-172; the Claude 7-day fixture in VER-008).
Acceptance-oracle: On a test copy with a lowered made-up cap and made-up most-costs: (1) recorded Claude cost plus amounts held and set aside is at most the cap at every moment, except straight after komy raises the rate, when no request starts until it fits or the month changes; (2) no new step 1 request is made when the check fails, and the pause message shows; (3) while new plans are paused, confirming a waiting plan within 7 days of its start makes its first step 2 request, except in the rate case of (1); (4) after a failed step 2 attempt, another is made only when the check passes; (5) set-aside amounts are released when step 2 is shown, when the plan is deleted, or 7 days after the plan's start if not confirmed by then, and carry into the new month; (6) a step 1 start that produces no shown result releases its hold beyond actual cost and its whole set-aside amount at once; (7) the recorded month's Claude cost never passes the cap; (8) each cost is stored with its rate; (9) after a rate change every amount held or set aside equals its most-cost at the new rate; (10) new plans resume at the month change in East Africa Time, or earlier when a 7-day release frees enough room, and the pause message never says "until the next month"; (11) remakes are paid as the statement says; (12) no picture cost is counted in the Claude month; (13) the step 2 set-aside of a plan not confirmed 7 days after its start is released no later than 1 hour after the 7 days end, also when the plan was opened during those days and when a harm pause ran through them; a Confirm pressed during a harm pause within the 7 days keeps the set-aside from that press, past day 7, and its step 2 is made from it after the resume; a confirmation after the release gets its step 2 when the room check at that press passes, and otherwise makes no request, sets nothing aside and shows the approved fixed message, a later press being checked again (Q-171, Q-172); a step 1 result held back by a harm pause keeps its step 2 set-aside past the plan's day 7 until 7 days after the resume, and it is released no later than 1 hour after that if the farmer has not confirmed (Q-173); a Confirm kept during a harm pause and withdrawn under FR-014 makes no step 2 request at the resume or from the old step 1, its step 2 set-aside is kept until 7 days after the resume whatever visits fall in those days, his step 2 is made from it when he presses Confirm again on the remade step 1 by then, and otherwise it is released no later than 1 hour after that (Q-174; the kept-then-noticed fixture of VER-024).
Assumptions: none
Dependencies: Anthropic's own spend limit, if set, refuses requests (SRC-038); the planner treats that like any failed request and alerts komy (FR-012). The most-costs are design figures (Gate 4).
Open-questions: none

## FR-009 - Plain message naming each answer that is missing or cannot be read
Owning-gate: 2
Links: BR-013, BR-002
Verification: VER-009
Statement: Narrowed by Q-115: length, width and budget are never refused for being too small or too large; the number of birds of each type is limited to 20 to 5,000 (Q-154). When one or more answers are missing or cannot be used, the planner makes no AI request, shows no result, and shows a plain message in the farmer's language: a heading line, then one line for each such answer, naming it and saying what is needed, and none for an answer that can be used. An answer cannot be used when: (a) the length, width or budget is empty, cannot be read as a number, or is zero or less; (b) no bird type is chosen; (c) the number of birds for a chosen type is empty, not a whole number, or below 20 or above 5,000 (Q-154), its line naming the allowed range (proposed English line: "Layers: type a whole number from 20 to 5,000."); (d) a fixed-choice answer is missing or is not one of its listed choices (for example a budget band sent from a form opened before this change). Every refusal names at least one answer; the heading line never appears alone. The farmer's own number is not repeated back. The heading line and each answer line are fixed wordings in komy's two-language list (Q-070); proposed English heading: "Some answers are missing or cannot be read, so the planner makes no plan:" and lines such as "Length: type a number greater than 0." (analyst proposal; the v014 heading "Some answers do not fit the rules ..." no longer fits, since nothing is refused for not fitting). How large a number the form can hold is a design matter, not a limit on the farmer.
Source: Q-115 ("Accept, advise honestly (Recommended)", user-turn:2026-12-11); Q-154 ("20-5,000 per type (Recommended)", user-turn:2026-12-11); MANIFEST.md Invalidations row 2026-12-10T11:38:38Z (komy: "yes, make the message say which answer is wrong"); Q-111 (recorded from PQ-111 and PQ-112: a heading line, one line per wrong answer, the farmer's number not repeated; still holds); Q-112 (PQ-113, band removed) and Q-113 (PQ-114, old band value named) lapse with the bands under Q-115; Q-114 (PQ-115, land-size line) lapses with the land refusal; Q-070
Rationale: The AI must not guess when an answer is missing, and a farmer can only fix an answer he is told about; nothing else is refused under Q-115, and bird numbers outside 20 to 5,000 are named so every plan stays buildable (Q-154).
Owner: product-owner
Priority: must
Consequence-of-omission: The planner guesses a missing answer, or the farmer is refused without knowing which answer to fix.
Example: Given a farmer who leaves the width empty and types 150.5 layers, when he submits, then he sees the heading line, a line for the width and a line for the number of layers, no result, and no AI request; when he types a width of 0.5 m and 150 layers, then he gets a result, never a refusal for size.
Acceptance-oracle: On a test copy, each fixture is submitted in English and Swahili; for each, no result is shown, the AI stand-in records nothing, and the message is the approved heading line followed by exactly one approved line per answer the fixture lists and none other, with no number the farmer typed: (1) length empty; (2) width not a number; (3) budget zero; (4) budget negative; (5) no bird type; (6) layers chosen, number empty; (7) broilers chosen, number not a whole number; (8) kienyeji chosen, number zero; (9) a budget band value from an old form; (10) width empty and layers not a whole number together; (11) layers 19; (12) broilers 5,001; (13) kienyeji 10 and broilers 6,000 together (two lines, each naming the range 20 to 5,000). No length, width or budget greater than zero is ever refused for its size; bird numbers of exactly 20 and 5,000 are accepted.
Assumptions: none
Dependencies: FR-001; the fixed-wording list (Q-070)
Open-questions: none. Review requirements-014 F-051 to F-053 concerned the v014 range and land lines, which this rework removes.

## FR-010 - Count of final designs a month
Owning-gate: 2
Links: BR-004
Verification: VER-018
Statement: The planner counts step 2 plans (final designs) produced in each calendar month, a count with nothing about any farmer, so komy can see progress toward 20 a month; each plan's step 2 counts once (remakes do not count again, FR-014); komy sees only counts and totals, never an individual plan.
Source: SRC-020 (Q-013), SRC-021 (Q-023); Q-119 (two steps kept, so step 2 is still countable)
Rationale: The success measure needs a count that survives the 30-day deletion.
Owner: sponsor
Priority: must
Consequence-of-omission: Success cannot be measured once plans are deleted.
Example: Given 3 made-up step 2 plans in June, when komy views the count, then June shows 3, also after those plans are deleted.
Acceptance-oracle: After made-up plans are created and deleted, the monthly count equals the number of first step 2 plans produced and holds no inputs or links; komy's pages show counts and no individual plan.
Assumptions: none
Dependencies: FR-005
Open-questions: none

## FR-011 - The farmer is told what happens to his answers before he submits
Owning-gate: 2
Links: BR-005, BR-007, BR-012
Verification: VER-020
Statement: On the planner page, before the submit button, readable without sign-in, a short notice in English and Swahili tells the farmer: what is kept (his answers, including his typed budget, and his results, drawing and pictures), for how long (until 30 days after his last visit, removed within 31 days at most), that the platform keeps no copy anywhere, backups, the recovery archive and logs included, more than 31 days after his last visit, what counts as a visit, that server logs keep his internet address at most 7 days, that his answers go to Anthropic's Claude, which may handle them outside Kenya, with Anthropic's keeping stated as "Anthropic's copy" sets out (komy's confirmed Q-066 sentence under standard keeping), that the house sizes, bird type, number of birds, part names and his county go to the named AI picture company to draw the pictures, never his budget or link, with a plain line that we do not yet know how long that company keeps what it receives, that he is asked for no name or phone number, the lawful basis, his privacy rights and the platform's existing privacy contact. The notice never says that Anthropic's or the picture company's copy is gone within 31 days. Proposed English line for the picture company, for komy, the translator and the lawyer: "The house pictures are made by [company], an outside AI picture service. It receives the house sizes, bird type, number of birds, the names of the parts to draw and your county, never your budget or your link. We do not yet know how long it keeps what it receives." The professional translator writes the Swahili and the Kenyan lawyer checks the notice in both languages before launch. When the company's keeping terms are known (Q-136), the line is changed to state them, approved, translated and checked again.
Source: SRC-012, SRC-017 and SRC-027 (Q-007, Q-010), SRC-020 (Q-022), SRC-023 (Q-016, Q-036, Q-037, Q-038), SRC-030 (Q-056, Q-057), SRC-031 (Q-058), SRC-035 (Q-060), SRC-039 (Q-061), SRC-040 (Q-065, Q-066); Q-064 a; Q-126, Q-131, Q-134, Q-136 (user-turn:2026-12-11)
Rationale: A visitor who is not signed in has no other way to learn where his answers go.
Owner: data-owner
Priority: must
Consequence-of-omission: Answers go to two outside services without the farmer being told; the main compliance exposure (RISK-009, RISK-017).
Example: Given a visitor not signed in, when he opens the form, then above the submit button he reads the keeping limits, komy's confirmed sentence about Anthropic, the line naming the picture company with what it receives and that its keeping is not yet known, and the privacy contact.
Acceptance-oracle: A client with no session sees, before the submit button, the approved notice word for word in English and Swahili, with every item listed; the sentence about Anthropic matches the arrangement recorded under LP-P7; the picture-company line names the company in use, what it receives and that its keeping is not yet known (or, once known, the approved keeping line); no sentence says or implies that Anthropic's or the picture company's copy is gone within 31 days; the translator's text and the lawyer's check are recorded before launch.
Assumptions: none
Dependencies: LP-P3, LP-P4, LP-P7, LP-P8
Open-questions: none

## FR-012 - Withheld plans are counted and a high share alerts komy
Owning-gate: 2
Links: BR-002, FR-003, BR-006
Verification: VER-021
Statement: Unchanged from v014. The planner counts, per day and per month, plans requested, plans withheld because the AI text failed the check, and plans not made because Claude refused or did not answer, with nothing about any farmer; komy sees these counts with the FR-010 count. komy is alerted when (a) more than 1 plan in 4 requested in one day is withheld by the check (Q-041); (b) more than 1 plan in 4 requested in one day is not made because Claude refused or did not answer; and (c) at once, on the first refusal, when Anthropic refuses because a spend limit or the account tier's cap is reached, the prepaid credit is used up or billing fails, the key is not accepted or lacks permission (including an archived workspace's key), or the account is suspended, and on any other refusal that is not one of the short failures listed in the oracle (an extra alert is preferred to a missed one). Remake attempts count as plans requested (FR-014). Picture requests are counted under FR-023.
Source: SRC-020 (Q-020), SRC-021 (Q-023), SRC-025 (Q-041), SRC-038, SRC-042, SRC-043 (Q-068); triggers (b) and (c) confirmed at the v006 approval
Rationale: A check that blocks every plan, or a lasting refusal at Anthropic, would otherwise stop the service silently.
Owner: risk-owner
Priority: must
Consequence-of-omission: The planner stops serving farmers for weeks with nobody noticing.
Example: Given 8 made-up requests on one day and a stand-in whose text fails 3 times, then the day shows 8 requested and 3 withheld and komy is alerted; given a stand-in whose first request of 2 June gets the spend-limit refusal, then the farmer sees the busy message and komy is alerted at once.
Acceptance-oracle: As v014: counts equal the stand-in's failures and hold nothing about any farmer; alert (a) fires exactly when the withheld share passes 1 in 4 in a day; alert (b) likewise for refusals and no answer; alert (c) fires on the first refusal in each lasting form (HTTP 400 `invalid_request_error` spend-limit messages; HTTP 429 `rate_limit_error` with `enforced_spend_limit_reached` and no `retry-after`; HTTP 402 `billing_error`; used-up credit given once as HTTP 402 and once as HTTP 400 with a credit-balance message; HTTP 401 `authentication_error`; HTTP 403 `permission_error`; a disabled organization or `organization_on_hold`) and on a form in neither list (for example HTTP 404 `not_found_error`), and not on a short failure (no answer or timeout; HTTP 429 with `retry-after`; HTTP 500 `api_error`; HTTP 504 `timeout_error`; HTTP 529 or 503 `overloaded_error`) (SRC-042).
Assumptions: none
Dependencies: FR-003
Open-questions: none

## FR-013 - Plans are never joined to a signed-in identity, and komy sees counts only
Owning-gate: 2
Links: BR-005
Verification: VER-022
Statement: Unchanged. When a signed-in party uses the planner tab, the planner records nothing that joins the plan to that party's account, phone, role or session; the plan behaves exactly as for a visitor who is not signed in. The back office and admin pages show komy only the counts of FR-010, FR-012, FR-014 and FR-025, never an individual plan, its answers, AI text, drawing, pictures or link, and offer no way to list or search plans. komy sees a single plan only when a farmer himself sends him its private link for help, by opening it the way the design provides for help openings, which does not move its deletion clock; nothing keeps a copy for him.
Source: SRC-012, SRC-017 and SRC-027 (Q-010), SRC-020 (Q-029), SRC-021 (Q-023), SRC-023 (Q-048), SRC-035 (Q-060)
Rationale: Joining a plan to a signed-in account would identify the farmer through the account.
Owner: data-owner
Priority: must
Consequence-of-omission: A plan made in a signed-in session is quietly tied to a named party.
Example: Given a made-up helper signed in, when he makes a plan from the tab, then the stored plan holds no account id or phone, and komy's back office shows it only as a count.
Acceptance-oracle: A plan made in a signed-in made-up session holds no account, party, phone, role or session id; signed in as komy, no back-office or admin page lists or opens an individual plan; the counts are shown.
Assumptions: komy does not read planner records by direct database access (A-003, validated)
Dependencies: none
Open-questions: none

## FR-014 - Wrong-plan reports are counted, and a harm report pauses new plans and step 2
Owning-gate: 2
Links: BR-002, BR-003
Verification: VER-024
Statement: **What changed.** Since v014: who looks and how a wrong number is corrected (Q-129), and names (step 1, step 2, fixed tables). Since the v022 approval, new rules from komy's answers: a Confirm pressed during a harm pause counts at the moment it is pressed (Q-171); a step 1 result held back by a harm pause keeps both its set-asides until 7 days after the resume (Q-173); a Confirm kept during a harm pause is withdrawn when komy's recorded finding names a table version its step 1 used, the farmer confirming again on the remade step 1 and both set-asides kept until 7 days after the resume (Q-174); set-asides otherwise follow the 7-day releases of FR-008 and FR-025 (Q-169, Q-170, Q-172). The other rules are those of v014. komy records each wrong-plan report as a count with nothing about any farmer. When a report says people or birds were harmed, he records it as a harm report. From then until komy has looked against the published sources (Q-129) and resumes, the planner starts no AI request for a new step 1 plan and none for a step 2 plan, and no picture request (Q-047, Q-076 a). komy records what he found as soon as he has looked, as a record of its own, apart from any resume: either that no table value was found wrong, or which table values were. If a value was found wrong, the pause lasts until it is replaced from a better published source in a new table version recorded and approved under FR-017 (for a table a later checker has already checked, that includes the checker's re-check, Q-146), and the planner refuses a resume before then (Q-079 a, Q-129). During the pause existing links keep working and count as visits; a new-plan submit shows the pause message; a confirm shows a polite fixed message (Q-070), makes no request and keeps the plan and its confirm choice, and counts as confirming at the moment it is pressed (Q-171), unless it is later withdrawn as set out below (Q-174): set-aside amounts still held then are kept from that press and are not released at the plan's day 7, and for a plan whose set-asides were already released the one-time room checks of FR-008 and FR-025 are made at that press (a press that fails FR-008's check is not kept and shows FR-008's message instead); set-aside amounts otherwise follow FR-008 and FR-025, their 7-day release included; a month change does not end the pause. A step 1 or step 2 request already running when the harm report is recorded is held back (Q-077 b): if it passes FR-003 it is kept but not shown; the farmer sees the pause message (with his private link, for a held step 1 result); its actual cost is recorded; a held step 1 result keeps both its step 2 set-aside amount and its picture set-aside amount through the pause and until 7 days after the resume, because its farmer cannot see it or press Confirm while the pause lasts: its 7 days count from the resume instead of the plan's start, a remade step 1 does not move them, and if he has not confirmed by then both amounts are released no later than 1 hour after (Q-173; FR-008, FR-025); a held step 2 is paid from its set-aside amount. After the resume a held result is shown as written only if no table version it used was replaced during the pause; otherwise it is removed at the resume and remade under the new version at the farmer's next visit (Q-078 c). From komy's record that a value was found wrong, every result already shown that used the version found wrong shows a fixed notice that it used a figure since corrected, during the pause too, and is remade under the corrected version at the farmer's next visit after the resume, cap and limits applying (Q-081 a); a noticed step 1 result cannot be confirmed until it is remade; **a kept Confirm is withdrawn** (Q-174): when komy's recorded finding names a table version that a farmer's step 1 used and that farmer's Confirm was kept during the pause, the kept Confirm no longer counts from that record on, no step 2 and no pictures are made from the old step 1, at the resume no request is made for it, at his first counted visit after the resume his step 1 is remade first, and he sees the corrected figures and must press Confirm again; his Claude step 2 set-aside and his picture set-aside, kept from his press, stay set aside until 7 days after the resume, however often he visits and whatever the remade step 1 does, so a Confirm on the remade step 1 by then is paid from them, and if he has not confirmed by then both are released no later than 1 hour after, a later press being a confirmation after the release under FR-008 and FR-025 (FR-008, FR-025); a kept Confirm whose step 1 used no version named in the finding keeps the rule above; a step 2 made under the corrected version for such a plan carries a fixed notice that it was made under corrected figures; a plan that used only versions not found wrong is untouched. Only an opening that counts as a visit starts a remake, never komy's help opening or a link preview; a visit while a remake runs starts no second request and shows the busy message; at most one remake attempt per visit and at most 3 per plan in a Kenya day; a failed remake keeps the plan and its set-aside amounts; remakes are paid as FR-008 says, are not limited by FR-018, count in FR-012 as plans requested, and do not count again in FR-010. A remade step 2 gets new AI pictures only as FR-023 sets out (Q-144). The v014 readings in this statement were confirmed at the v012 approval (MANIFEST.md Approvals, requirements/v012); the change of who looks is komy's Q-129 answer; the press during a pause, the held step 1 result's set-asides and the withdrawn Confirm are komy's Q-171, Q-173 and Q-174 answers.
Source: SRC-025 (Q-047), SRC-030 (Q-057), SRC-047 (Q-076 a), SRC-048 (Q-077 b), SRC-049 (Q-078 c), SRC-050 (Q-079 a), SRC-051 (Q-081 a); Q-129 ("You check sources (Recommended): komy checks against the published sources and records what he found, wrong numbers replaced from a better source before plans resume", user-turn:2026-12-11); SRC-043 (Q-070); SRC-045 (Q-074 A); Q-135, Q-139 (picture set-aside); Q-144 (pictures on remakes), Q-146 (re-check after a checker is added); Q-171 ("Pause press: Counts when pressed (Recommended)", user-turn:2026-12-11; review requirements-022 F-082); Q-173 ("Held farmer: Keep their money (Recommended)", user-turn:2026-12-11; review requirements-023 F-083); Q-174 ("Kept Confirm: Confirm again (Recommended)", user-turn:2026-12-11; review design-012 F-069)
Rationale: A pause stops a wrong figure from reaching more farmers while komy looks.
Owner: risk-owner
Priority: must
Consequence-of-omission: A figure that hurts birds or people keeps producing plans while komy looks.
Example: Given 2 made-up wrong-plan reports in June, then a harm report on 20 June, and farmer A holding a step 1 result from a plan started on 18 June at 10:00, with KES 6 set aside for his step 2 text and KES 30 for his pictures, when a farmer starts a new plan on 21 June, then he sees the pause message; when A confirms on 21 June, he sees the fixed message and both set-aside amounts are kept from that press, also after 25 June at 10:00, when his 7 days end (Q-171); on 25 June komy records that the made-up layer density value was found wrong, and a resume on 28 June is refused; on 2 July a new table version taking the density from a better published source is recorded and approved, komy resumes, A's step 2 and pictures are made from his set-aside amounts (his is a broiler plan, which used no value found wrong), and a farmer D whose step 1 result shown on 10 June used the old density, and who saw the notice from 25 June, gets a remade step 1 result at his next visit.
Acceptance-oracle: On a test copy with made-up data and a moved clock: (1) reports appear only as monthly counts; (2) after a harm report and until the resume, no step 1, step 2 or picture request starts, a new-plan submit shows the pause message and a confirm shows the approved fixed message with the plan kept and, from that press, its set-aside amounts kept past the plan's day 7, or, if they were already released, the room checks of FR-008 and FR-025 made at that press (Q-171), and a kept confirm is withdrawn from komy's record of a finding that names a table version its step 1 used (Q-174); (3) existing links open during the pause; (4) set-aside amounts change only as FR-008 and FR-025 allow, and a month change leaves the pause in place; (5) after the resume, new plans start and a waiting confirm makes its step 2 request, except a withdrawn one, which makes none (Q-174); (6) held results are handled as the statement says, with no new request when no version they used changed, and a held step 1 result's step 2 and picture set-asides are kept until 7 days after the resume and released no later than 1 hour after that if not confirmed (Q-173; the held-result fixture of VER-024), and a withdrawn confirm's step 2 and picture set-asides are kept until 7 days after the resume, whatever visits fall in those days, pay for his step 2 and pictures when he presses Confirm again on the remade step 1 by then, and are released no later than 1 hour after that otherwise (Q-174; the kept-then-noticed fixture of VER-024); (7) a running request that fails is handled as FR-003, FR-008 and FR-012 say and nothing is held; (8) after a version used by held results is replaced, they are never shown, and the first counted visit remakes each, within the remake bound and the cap; (9) while a value recorded as found wrong has no approved newer version, the resume is refused; (10) shown results that used the version found wrong show the notice from komy's record on, during the pause too, are remade after the resume at the first counted visit, and a noticed step 1 result cannot be confirmed until remade; for a withdrawn confirm the step 1 is remade first at that visit, no step 2 or picture request is made from the old step 1, and step 2 is made only after a new Confirm press on the remade result (Q-174); (11) remakes appear in FR-012's counts and not again in FR-010's.
Assumptions: none
Dependencies: FR-008, FR-025 (set-aside amounts); FR-003; FR-004; FR-017 (table versions); FR-023 (pictures on remakes); "Last visit"; the fixed-wording list (Q-070)
Open-questions: none

## FR-015 - More birds than fit, no water or no power still get honest advice and a plan
Owning-gate: 2
Links: BR-002, BR-013
Verification: VER-025
Statement: When the land or the budget holds some but not all of the birds asked (case 2 of "How much fits"; otherwise FR-019), the planner plans for the birds that fit, says plainly why, and says about how much more land (the land area including the other places, or the side needed when a side is the limit, in the farmer's unit; "How much fits") or money (as a range in KES) the number asked would need, from the fixed tables (Q-046, Q-115, Q-142, Q-143). The budget limits the birds through what the money must pay for: building, the other places, equipment and running costs until the first sales (Q-143), judged at the high end of the money needed: the plan is for the birds the money covers at high prices (Q-149). In a mixed plan every type is cut by the same share, the largest share at which the land and the money both fit, rounded down to whole birds (Q-142; rounding an analyst reading); if no such cut keeps every type at or above its smallest house and at or above 20 birds, FR-019 applies (analyst reading, "How much fits"; Q-154's 20 birds is also the smallest cut plan, review F-070), so no plan is ever for fewer than 20 birds of a type. When the water source is "none", the plan adds the water storage the birds need, from the tables, and says a water source must be ready before the birds arrive. When power is "none", the plan uses nothing that needs power and says so.
Source: SRC-024 (Q-046); Q-115, Q-142 ("Plan for 300 (Recommended): plan for the birds that fit, say why, and about how much more the full number would need, in a mix each type cut by the same share"), Q-143, Q-149 ("Judge at high cost (Recommended)") (user-turn:2026-12-11)
Rationale: The farmer still gets a useful, honest plan, and every number comes from the tables.
Owner: product-owner
Priority: must
Consequence-of-omission: The building team decides planner behaviour, or farmers with no water or power get nothing.
Example: Given made-up land of 14 m by 12 m that holds 300 layers with the other places and a target of 500, and made-up tables in which 500 layers need land of about 14 m by 16 m with the other places, when the farmer submits, then the plan is for 300 layers and says the land holds no more than 300 and that 500 would need the land to be about 4 m longer, about 56 square metres more land. Given instead 200 layers and 300 broilers asked and land and money that hold 60 per cent of each, the plan is for 120 layers and 180 broilers.
Acceptance-oracle: For a fixture where the land holds part of the birds asked, the plan's bird number equals the most the tables allow, a reason is shown and the "about X more" figure equals the tables' output, as land area including the other places, or naming the side needed for a fixture where one side is the limit; the same for a fixture where only the budget limits, with X as a range in KES and the fit judged at the high end of the money needed, a budget between the low and high ends giving the birds the money covers at the high end; for a mixed fixture every type's planned number equals the number asked times the same largest fitting share, rounded down, and a mixed fixture where that cut would put a type below its smallest house gets the FR-019 plan instead; a fixture of 25 kienyeji where 60 per cent fits, and one of 200 layers and 25 kienyeji where 60 per cent fits, each get the FR-019 plan for the number asked, never a plan for 15 kienyeji; no planned type is below 20 birds; for water "none" the plan shows the table's storage amount and the water-first message; for power "none" no element needs power and the plan says so.
Assumptions: none
Dependencies: FR-002, FR-019
Open-questions: none

## FR-016 - The four extra answers shape the plan only through the fixed tables
Owning-gate: 2
Links: BR-002, BR-003, BR-005, BR-014
Verification: VER-027
Statement: The plan uses the four extra answers, for each bird type, with every number from the fixed tables. How the flock starts: for day-old chicks or young growing birds, a brooding corner, how warmth is given and for how long, young-bird feed amounts and the longer timings the tables give; for birds ready to lay (layers and kienyeji), the full house from the start; broilers always start as day-old chicks and get no flock-start question, so every broiler plan has the brooding corner and young-bird timings (Q-141). How warm the area is: ventilation sizes follow the tables for that choice. What the ground is like: placement of the houses, manure shed and water point follows the tables, and for sloping or wet ground a note to have drainage checked by the fundi, with no foundation or raised-floor design. Experience (asked once per plan: first time; a few home chickens; kept chickens as a business before, Q-141): changes only the roadmap's wording and learning steps, never a number. For every "not sure", the tables' "not sure" setting. With power "none" and young birds, warmth only in a way the tables allow without power. The four answers are kept, sent to Claude and deleted like the other answers, and are never sent to the picture company.
Source: SRC-030 (Q-055, Q-057); SRC-017 (Q-008, Q-009); SRC-024 (Q-040, Q-046); Q-006, Q-123, Q-126, Q-141 (user-turn:2026-12-11); SRC-061 (brooding hazards; broilers bought as day-old chicks)
Rationale: Each answer changes what the plan shows; none identifies the farmer.
Owner: product-owner
Priority: must
Consequence-of-omission: The extra answers are ignored, or the AI decides warmth, ventilation or placement itself.
Example: Given made-up inputs with broilers as day-old chicks, a hot area, wet ground, first time and power "none", when the plan is prepared, then it shows the tables' brooding corner and no-power warmth method, the hot-area ventilation, placement on the higher side with a drainage note, and extra learning steps, all numbers equal to the table outputs.
Acceptance-oracle: For fixtures covering every offered choice of the four inputs for each bird type, including each "not sure" and day-old chicks with power "none", every number equals the table outputs; experience changes no number; no foundation or raised-floor design; no warmth method the tables do not name.
Assumptions: none
Dependencies: FR-017 (the tables)
Open-questions: none

## FR-017 - A table version reaches farmers only with komy's recorded sources and approval
Owning-gate: 2
Links: BR-002, BR-010
Verification: VER-029
Statement: Every fixed table (houses, places, feed, water, ventilation, brooding, timings, equipment, materials, prices, performance and money) is kept in numbered versions. A version is used for a plan shown to a farmer only when komy has recorded, with the date and naming that exact version, for each value its published source, the source's confidence (as the researcher recorded it), whether the full page was read or only a search excerpt, whether the source sells what it gives figures for, and the month it was last checked, and his approval (review requirements-015 F-057; analyst proposal following the glossary's "Published source"). Which value the version holds follows Q-151 ("Safer number (Recommended)"): for money and bird results (prices, costs, laying rate, deaths, growth, weeks to market and the other performance values) the low and high ends span all the recorded sources; for birds per square metre, warmth and air (ventilation) the version uses the safer number for the birds, and the record names the sources set aside; a value of those three kinds whose only source is a seller or a search excerpt is used only with komy's written reason in the record. A changed value, a price refresh (Q-130) or a replacement after a harm pause (Q-129) is a new version under the same rule. Production never uses a version without such a record. Each result records the versions it used (needed by FR-014). komy adds the later checkers within 3 months after launch (LC-1, LC-2; Q-146); if he misses that date, the planner keeps running with the not-yet-checked lines and he records why and sets a new date at most 3 months later (Q-147). Once a checker has checked a table, a later version of that table is used for farmers only when, besides komy's record, that checker's dated re-check of the changed values is recorded; and for the tables a checker has checked, the not-yet-checked lines come off as "Later checks" sets out (Q-146).
Source: Q-030 and Q-075 (re-answered: "published sources plus a clear estimate-only warning, a qualified checker added later, komy accepts the risk"; komy chose this over the lead's recommendation "Qualified person"), Q-118, Q-129, Q-130, Q-146 ("Within 3 months": komy chose this over the recommended 6), Q-151 ("Safer number (Recommended)") (user-turn:2026-12-11); SRC-063 (figures thought current were years old; bag size must stay with each feed price)
Rationale: Every number a farmer sees must trace to a dated source komy has looked at, since no qualified checker stands behind it yet.
Owner: product-owner
Priority: must
Consequence-of-omission: An untraced or mistyped value reaches every later plan with nobody having looked (RISK-002).
Example: Given production using made-up table version 3 with a layers feed range of KES 3,300 to 3,700 per 70 kg bag last checked in February 2026, when komy enters version 4 with a new range, then plans keep using version 3 until komy's dated record of version 4's sources, months and approval exists.
Acceptance-oracle: On a test copy, a changed made-up table version without komy's record is never used; the same version with the record is used; every result records the versions it used; by inspection of the production records, every version used since launch carries komy's dated record naming it, with a source, its confidence, full page or excerpt, seller or not, and month for each value and, for feed prices, the bag size, every money or bird-results range spans all its recorded sources, every birds-per-square-metre, warmth and air value is the safer of its sources with the sources set aside named, and every such value resting only on a seller or an excerpt carries komy's written reason; on a test copy, for a made-up table marked as checked by a made-up checker, a changed version with komy's record but without the checker's re-check is never used, and with both it is used; the materials label is absent once a made-up LC-2 record exists, and the estimate line is absent once made-up LC-1 and LC-2 records both exist, and present otherwise.
Assumptions: A-005 (MANIFEST.md Assumptions, open)
Dependencies: none
Open-questions: none (Q-147 answered; "Later checks")

## FR-018 - Daily limits on new plans, with a polite message
Owning-gate: 2
Links: BR-006
Verification: VER-030
Statement: Unchanged from v014, with "new plan" meaning a new step 1 plan. The planner starts at most 60 new plans a day overall (exact) and at most 5 a day from one internet address (in practice up to about 10, which komy accepted), by Kenya day. Farmers on one shared address share its limit. Every start that reaches Claude counts toward the 60; only starts that produce a shown step 1 result count toward the 5. A submit turned away before any request counts toward neither. Opening, confirming, step 2 and pictures are not limited. When a limit is reached, no request is made and a polite fixed message (Q-070) says no new plan can start today.
Source: Q-028, Q-069, Q-073 (SRC-043, SRC-044), DEC-015, SRC-012; readings confirmed at the v012 approval
Rationale: Repeated or automated requests must not use up the monthly cap or picture budget early.
Owner: sponsor
Priority: must
Consequence-of-omission: One person or a script empties the month's budgets.
Example: Given 60 new plans already started today, when a 61st farmer submits at 15:00 East Africa Time, then he sees the daily-limit message and no request is made; a farmer confirming yesterday's step 1 still gets his step 2.
Acceptance-oracle: As v014: within one web process and no restart the 6th new plan from one address gets the message; failed starts count toward 60 and not toward 5; the 61st new plan of the Kenya day from any address gets the message; confirming and step 2 are never refused by either limit; both reset at midnight East Africa Time; the message is the approved wording.
Assumptions: none
Dependencies: FR-001; DEC-015; Q-070
Open-questions: none

## FR-019 - Land or money far too small: full plan for the birds asked, under a "not enough" top line
Owning-gate: 2
Links: BR-013, BR-001, BR-010
Verification: VER-031
Statement: When the land cannot hold even the smallest house the tables allow for a bird type asked, together with the other places, or the budget does not cover even the smallest such house with its building, equipment and running costs until the first sales (Q-143), or the birds that fit are fewer than 20 of a type, or, for a mixed plan, no same-share cut fits with every type at or above its smallest house and 20 birds (analyst reading, "How much fits"), the step 1 result says so plainly and still offers step 2; step 2 is then the full plan and pictures drawn and costed for the number of birds the farmer asked for, and every result of that plan, step 1 and step 2, on screen and printed, starts with the top line "Your land or money is not enough; you would need about X more", in English and Swahili, where X is the land (in the farmer's unit, as the land area including the other places, or the side needed when a side is the limit, "How much fits") or the money (in KES, as one two-ended range from the good case to the bad case, Q-143, "How much fits"), or both, worked out from the fixed tables, never by the AI; the money X carries its month as FR-020 says: on step 1 through the budget check, and on step 2, on screen and printed, "Last checked in [month]" next to it, with the old-figure flag when more than 6 whole months old (Q-182, Q-183); money is "too small" when the budget does not cover the smallest such house at the high end of the money needed (Q-149). Our drawing marks the land the farmer said he has, so the drawing itself shows the shortfall (FR-022). **"Strong warnings" (Q-120), as komy set them (Q-156, "Two fixed lines (Recommended)"):** besides the top line, the warning and the money warning, two fixed lines, in English and Swahili: on our drawing, wherever it is shown or printed, "This drawing is for the birds you asked for. It does not fit your land."; and at the top of the money section, "These costs are for the birds you asked for. Your money does not cover them." (analyst reading: each line appears when its own shortfall applies, the drawing line when the land is short and the money line when the money is short, so a plan short of both carries both; for komy to confirm). The top line's and both fixed lines' exact two-language wordings join komy's fixed-wording list (Q-070), the Swahili by the professional translator and checked by the Kenyan lawyer with the other fixed texts (LP-P3, LP-P4).
Source: Q-120 ("Full plan anyway"), Q-138 ("House they asked for: ... with a top line: Your land or money is not enough, you would need about X more"), Q-142 (the some-fit case, FR-015), Q-143 (what money must pay for; X as a range), Q-149 ("Judge at high cost (Recommended)"), Q-156 ("Two fixed lines (Recommended)"), user-turn:2026-12-11; Q-008 (X from the tables, analyst reading); Q-182, Q-183 (user-turn:2026-12-12; the money X's month)
Rationale: komy chose to give such farmers the whole picture of what their idea would take, with an honest top line.
Owner: product-owner
Priority: must
Consequence-of-omission: Farmers with too little land or money get nothing, or get a plan that does not say plainly it cannot be built on what they have (RISK-019).
Example: Given made-up land of 4 m by 3 m, KES 20,000 and 500 layers, when the farmer submits, then step 1 says the land and money are not enough and gives about how much more of each; when he confirms, step 2 shows the drawing and money for 500 layers with the top line on every page, "This drawing is for the birds you asked for. It does not fit your land." on the drawing and "These costs are for the birds you asked for. Your money does not cover them." on the money section.
Acceptance-oracle: For fixtures with land too small, money too small and both, in metres and in feet, step 1 states it, the top line appears first on every step 1 and step 2 page and printed form in the page's language, X equals the tables' output in the right unit, money X shown as a range in KES, on every step 2 page and printed step 2 form with "Last checked in [month]" next to it and the old-figure flag when more than 6 whole months old (Q-183), and the drawing and money are for the number of birds asked; the drawing marks the land the farmer said he has; the approved drawing line appears on the drawing, shown and printed, of every land-short fixture, and the approved money line at the top of the money section of every money-short fixture, in the page's language; a budget between the low and high ends of the smallest house's money is treated as too small; a mixed fixture whose same-share cut would put a type below its smallest house or below 20 birds, and a single-type fixture where fewer than 20 birds fit, are handled here, not under FR-015.
Assumptions: A-006 (MANIFEST.md Assumptions, open), tested before launch by the farmer read-through (LP-P10, Q-155)
Dependencies: FR-002, FR-005, FR-015; LP-P3, LP-P4, LP-P10
Open-questions: none

## FR-020 - Every money figure is a dated range from the tables, flagged when old
Owning-gate: 2
Links: BR-010, BR-002
Verification: VER-032
Statement: Every price, cost, income and profit figure in a result is shown as a range (low to high, in KES) worked out from the fixed tables (FR-017); each shows, or sits under, the month its values were last checked, except the money range in the "not enough" top line (FR-019) on step 1, which carries no month and no old-figure flag, the month of that same range, and its old-figure flag when it is more than 6 whole months old, showing with it in the budget check (Q-182, Q-183); on step 2, on screen and printed, that top-line range carries "Last checked in [month]" next to it, and the old-figure flag when it is more than 6 whole months old (Q-183); where a figure draws on values checked in different months, the oldest month is shown (analyst proposal). A range whose month last checked is more than 6 whole months before the current month (Kenya time) is flagged in the plan with a fixed line (Q-070) saying it may be out of date. Every feed price carries its bag size. Where the tables hold no recorded published source for a figure, the plan shows no number for it and a fixed line saying no reliable published figure was found (analyst reading: no number without a source); this applies to derived figures too: a cost, income, profit or comparison figure that would need any value with no recorded source shows no number and the same line (review requirements-015 F-054). Derived figures are worked out as bad, typical and good cases (Q-148) and shown as "How money ranges are built" says: three cases side by side, except "about X more" for money, the payback line (its months counted to when the setup money is back to stay through month 36, Q-162) and the restock line (Q-163), each one two-ended range from the good case to the bad case; wherever a case of profit per month (or of a way's profit in the comparison) goes below zero the fixed "You could lose money" line sits beside it; the fixed setup-loss line sits beside a payback line that says "not within 3 years" and beside a first-year case, or a case of a way's profit, that is not a running loss but whose setup money does not come back within 36 months; and beside a first-year case below zero whose monthly profit is not below zero and whose setup money is back to stay within 36 months, the fixed setup-not-yet-back line, or the setup-dipped line where that case's running total had reached the setup cost within the first 12 months and dropped below again ("How money ranges are built", which also sets the rule for a mix and for the comparison). Every result with money carries the money warning (BR-010), its [month] filled from the tables (the oldest month in the plan, analyst proposal). Profit is shown per month once the birds produce and as a first-year figure after setup costs, with when the setup money comes back (Q-150), and "about X more" for money is a range, as FR-002, FR-005 and "How much fits" set out (Q-143).
Source: Q-116, Q-128, Q-130, Q-143, Q-148, Q-150, Q-160, Q-161, Q-162, Q-163 (user-turn:2026-12-11); Q-182 (user-turn:2026-12-12/Yes, write them in); Q-183 (user-turn:2026-12-12/Next to the range on step 2); SRC-060, SRC-063 (prices move; bag size; old figures)
Rationale: A money figure is only as good as its date and source.
Owner: product-owner
Priority: must
Consequence-of-omission: Farmers act on old or invented money figures (RISK-016).
Example: Given made-up tables with feed checked in February 2026 and iron sheets in May 2025, when a plan is shown in December 2026, then the feed range shows February 2026 and is flagged (10 months), the iron-sheet range shows May 2025 and is flagged, and the money warning says "last checked in May 2025".
Acceptance-oracle: On a test copy with a moved clock: no money figure shows as one value, apart from the two FR-003 allows; every one carries its month, except the "not enough" top line's money range on step 1, whose month, and old-figure flag when old, show with the same range in the budget check and not on the top line (Q-182, Q-183); on every step 2 page and printed step 2 plan of a money-short fixture, the top line's money range carries "Last checked in [month]" next to it, and the old-figure flag exactly when that month is more than 6 whole months old (Q-183); exactly the ranges older than 6 whole months are flagged, the step 1 top-line money range counted once, through its flag in the budget check; every feed price names its bag size; a figure with no recorded source, and a derived figure needing such a value, shows the no-figure line and no number; every three-case figure shows bad, typical and good cases equal to the three-case rule applied to the table values, and "about X more" for money, the payback line and the restock line each show one range whose ends equal the good-case and bad-case values; for the made-up loss fixture the "You could lose money" line appears beside each monthly-profit case below zero; for the made-up setup fixture the setup-not-yet-back line, and no loss line, appears beside each first-year case; for the made-up no-payback fixture the setup-loss line appears beside the bad-case first-year figure and beside the payback line, and the setup-not-yet-back line beside the typical and good first-year cases only; for the made-up late-payback fixture the payback follows the flock cycle; for the made-up dip fixture and ready-to-lay gap fixture the payback months are back-to-stay months with the dip sentence, the lines beside the payback line and first-year cases are those set out under "The first-year figure and when the setup money comes back", and each restock line carries its month last checked and the old-figure flag when its values are old (Q-162, Q-163); for the made-up kienyeji fixture every value borrowed from layers is recorded as low confidence and the borrowed-from-layers line appears (Q-161); a made-up spent-hen price last checked more than 6 whole months before carries its month and the old-figure flag; the money warning appears with the oldest month.
Assumptions: A-004 (MANIFEST.md Assumptions, open), tested before launch by the farmer read-through (LP-P10, Q-155)
Dependencies: FR-017; LP-P10
Open-questions: none

## FR-021 - Rent a ready-built house, lease land and build, or build on own land
Owning-gate: 2
Links: BR-010, BR-004
Verification: VER-033
Statement: Step 2 compares three ways to get the houses: renting a ready-built poultry house, leasing land and building on it, and building on the farmer's own land; for each it shows the setup cost range, the running cost per month range (including rent or lease where it applies) and the profit range, which is a profit per month once the birds produce (income less running costs, rent or lease included where it applies; the setup cost is not taken away and the label says so; in a mix the whole-plan total; analyst reading, review requirements-017 F-074; an average over the cycle from the first sales, with its start named, and its 36-month test counted month by month through the flock cycle, Q-160, "The flock cycle"), from the fixed tables, with their months last checked, and a short plain comparison written by Claude around those numbers. Where the tables have no recorded source for a figure (for example rent of a ready-built poultry house, for which the evidence is one listing, SRC-061), that line shows no number and says no reliable published figure was found (FR-020), and so does every figure of that way that depends on it (its running cost and its profit), so no profit is shown for a way whose costs are not all sourced. All three ways' figures are shown as bad, typical and good cases (Q-148), with the "You could lose money" line wherever a case of a way's profit goes below zero, and, beside a case of a way's profit that is not below zero but whose setup cost is not back to stay within 36 months (counted month by month from the arrival of the first birds, as the payback line is, Q-162: a way whose running total is below its setup cost at month 36; worked out for this test only, not shown), the setup-loss line ("How money ranges are built"). The comparison takes inspiration from the rented versus self-built layout komy showed, never copying it, with no Ghanaian figure (Q-133).
Source: Q-116 ("rent vs build"), Q-121 ("Show both: compare renting a ready-built house, leasing land and building, and building on your own land"), Q-133, Q-148, Q-160, Q-162 (user-turn:2026-12-11); SRC-061, SRC-060 (thin, low-confidence rent and lease evidence); SRC-064; per-month profit without setup and the setup-loss line in the comparison are analyst readings (review requirements-017 F-074)
Rationale: komy wants the farmer to see whether renting or leasing beats building with his money.
Owner: product-owner
Priority: must
Consequence-of-omission: Farmers without land, or with little money, do not see the cheaper ways in.
Example: Given a confirmed made-up plan, when step 2 is shown, then three columns show setup, monthly and profit ranges for rent, lease and own land, and the rent column says no reliable published figure was found for ready-built house rent where the made-up tables hold none.
Acceptance-oracle: For each confirmed fixture, the three ways appear with their bad, typical and good cases equal to the table values combined by the three-case rule and their months; a way with a missing source shows the no-figure line and no number for that figure and for each of its figures that depends on it, its profit included; for the made-up loss fixture the loss line appears beside each way whose profit goes below zero; for the made-up comparison fixture (build way with profit per month above zero in every case, setup not coming back within 36 months in the bad case) the build way's profit label says setup is not taken away, no loss line appears beside it, and the setup-loss line appears beside its bad case only; no Ghanaian figure appears.
Assumptions: none
Dependencies: FR-005, FR-020
Open-questions: none

## FR-022 - Our exact labelled drawing, the one to build from
Owning-gate: 2
Links: BR-003, BR-014, BR-015
Verification: VER-034
Statement: Step 2 contains our own labelled drawing of the plot and the houses, drawn by the planner from the fixed tables, so every size on it matches the plan: one house or walled section per bird type (Q-137), or several houses for a type whose birds one house of the largest allowed size cannot hold (Q-154), the other places, and the named parts (for example roof, ridge, frame, mesh walls, dwarf wall, mesh door, footbath, water tank, feed store) with overall sizes only (Q-122); never a beam or post size, post spacing, foundation depth or roof strength. It is drawn for the birds the plan is for (for the birds asked, under FR-019's top line, when the land or money is far too small). It always marks the outline of the land the farmer said he has, with his length and width, so that when the houses and other places do not fit, the drawing itself shows them running past his land (review requirements-015 F-065; analyst reading, for komy to confirm). It says it is the drawing to build from, and carries the warning, the structure note and the county note; on a plan whose land is far too small it also carries the fixed line "This drawing is for the birds you asked for. It does not fit your land." (Q-156, FR-019). komy wants it appealing, like a labelled 3D-style view (SRC-064); its style takes inspiration from the pictures komy showed and copies none (CON-005). It is printable. Its labels are in the farmer's language.
Source: Q-117 ("Drawing: Both"), Q-122, Q-127, Q-137, Q-138, Q-154, Q-156 (user-turn:2026-12-11); SRC-064; SRC-058 (house parts)
Rationale: The farmer needs one drawing whose sizes he can trust to build from.
Owner: product-owner
Priority: must
Consequence-of-omission: The farmer has only AI pictures, whose labels may be wrong, to build from.
Example: Given a confirmed made-up plan for 200 layers and 300 broilers, when step 2 is shown, then the drawing shows a layer house and a broiler house with their overall sizes, the other places and named parts, says "the drawing to build from", marks the farmer's land outline, and gives no post or beam size.
Acceptance-oracle: For each confirmed fixture, every size on the drawing equals the table outputs; there is one house or walled section per type, except that a type whose birds one house of the largest allowed size cannot hold (the made-up 5,000-layer fixture) has several houses, none larger than that size; the farmer's land outline is marked with his length and width, and for a far-too-small fixture the houses and other places are shown running past it and the approved drawing line appears; no structural figure appears; the drawing says it is the one to build from and carries the warning, the structure note and the county note in the page's language; nothing on it reproduces a reference image (VER-015).
Assumptions: none
Dependencies: FR-005, FR-019
Open-questions: none

## FR-023 - Up to 3 AI pictures in step 2, each for illustration only
Owning-gate: 2
Links: BR-015, BR-011, BR-004
Verification: VER-035, VER-037
Statement: In step 2 only, the planner asks the one chosen picture company for at most 3 pictures of the house or houses, which may carry labels (Q-117, Q-125). Every AI picture is shown with a fixed line, in the farmer's language, that it is for illustration only, may contain mistakes, and that he should use the measured drawing (Q-127); the exact two-language wording joins komy's fixed-wording list (Q-070). No picture request is made for step 1, before the farmer confirms, during a harm pause (FR-014), beyond the plan's picture set-aside (FR-025), while the month is over its picture budget (FR-025, Q-216), from the hosted test copy for a visitor's answers before LP-P8's records exist (FR-026), or from any copy while AI pictures are stopped because the picture company's privacy steps were not all done by the deadline, at most 3 months after launch or the first real sending, whichever comes first, the exception step counting only if the Kenyan lawyer's written check finds it adequate (Q-153, Q-157, Q-159, LP-P8). **While pictures are stopped**, step 2 is shown with our drawing and no AI pictures, with the fixed "use the measured drawing" line below. **Picture money during a stop** (review requirements-016 F-071; analyst reading, for komy to confirm): a new step 1 plan started while pictures are stopped sets aside no picture money, is not held back by the picture budget (FR-025), and gets no AI pictures, even if the stop ends while it is kept; a plan started before the stop keeps its set-aside amount, released as FR-025 says (when step 2 is shown with all its pictures, when the plan is deleted, or 7 days after the plan's start if the farmer has not confirmed by then), and a missing picture of such a plan is retried at a counted visit only after the stop ends (the stop handled like a failed picture). The pictures are kept with the plan and deleted with it (FR-006): the planner keeps the pictures themselves, not only a link to them at the picture company, and shows them from the platform (FR-024). The planner counts pictures requested, made and not made, per day and per month, with nothing about any farmer. **A failed picture** (the company down, refusing, or a picture not made) never holds up the plan: step 2 is shown without the missing picture, with a fixed line telling the farmer to use the measured drawing (Q-144; proposed English wording from the option komy chose: "The pictures could not be made now; use the measured drawing."); as in that option, the missing picture is tried again at the farmer's next visit that counts under "Last visit", once per visit, while the rest of the plan's picture set-aside amount covers its picture hold (FR-025), and never during a harm pause; whenever the rest no longer covers a hold, for any reason, a first step 2's or a remade step 2's, the rest goes back to the month at once and the missing picture is tried again, at the same visits, from the month's free room when it covers a picture hold, so the "could not be made now" line stays true (Q-222, generalising Q-218 (A) and Q-221 (a); FR-025); the per-plan limit always covers 3 picture holds (Q-220). **While the month is over its picture budget** (FR-025, Q-216 (A)): a farmer whose first pictures or retry are blocked sees step 2 at once with the exact drawing and the existing "could not be made now" line, and the pictures are made automatically, with no visit needed (analyst reading of "automatically", the wording of komy's option), once room returns or the next month begins (Q-217 (A)); an automatic attempt that fails leaves a failed picture, retried as above, and a plan whose rest was released under Q-222 above waits for a counted visit (analyst readings, FR-025); a remade step 2 with changed house details is handled as with no room (below). **A late confirmation** (Q-169, Q-170): when the farmer confirms after his plan's set-aside was released at 7 days and the picture budget has no room at that moment (FR-025), step 2 is shown with our drawing, no AI pictures and the same fixed "use the measured drawing" line, and no picture is requested for the plan later, at a visit or a remade step 2 (analyst reading). **A remade step 2** (FR-014) gets new pictures only if the house details sent to the picture company (house sizes, bird types, numbers of birds or part names) changed and the picture budget has room: then the old pictures are removed and new ones are requested, paid from what is left of the plan's picture set-aside amount plus the free room in the month's picture budget (FR-025); if the house details changed and there is no room, the old pictures are removed and the remade step 2 is shown with no pictures and the fixed line (Q-144). If the house details did not change, no new pictures are requested and the old pictures stay, since they still show the same house (analyst reading of "otherwise no pictures" as "no new pictures").
Source: Q-117, Q-119, Q-125 ("Up to 3 pictures"), Q-153 ("3 months after launch (Recommended)": AI pictures stop until the privacy steps are done), Q-157 ("Whichever comes first (Recommended)"), Q-159 ("Only if lawyer finds it OK (Recommended)"), Q-127 ("Our exact drawing (Recommended): the AI picture always says for illustration only, may contain mistakes, use the measured drawing"), Q-144 ("New only if house changed (Recommended): new pictures only if house details changed and the picture budget has room, otherwise no pictures, a failed picture never holds up the plan and a line says use the measured drawing"), Q-169 and Q-170 (late confirmation), user-turn:2026-12-11; Q-216 (over the budget, user-turn:2026-12-21/Change my answer), Q-217 ("Retry later (Recommended)"), Q-218 ("Use month's spare (Recommended)"), Q-221 ("Retry from spare (Recommended)") and Q-222 ("Yes, one rule (Recommended)") (user-turn:2026-12-21)
Rationale: Appealing pictures help farmers see the house; the line keeps them from building from a wrong label.
Owner: product-owner
Priority: must
Consequence-of-omission: Pictures appear without the illustration-only line, or cost runs beyond what was set aside.
Example: Given a confirmed made-up plan, when step 2 is shown, then up to 3 pictures appear, each with the approved illustration-only line beneath it; given a stand-in that fails the second picture, then step 2 is shown at once with two pictures and the fixed "use the measured drawing" line, and the second picture is tried again at his next visit from what is left of his set-aside amount; given a remade step 2 whose house grew from 10 m by 6 m to 12 m by 6 m and a picture budget with no free room, then the old pictures are gone and the plan shows no pictures and the fixed line.
Acceptance-oracle: On a test copy with a picture stand-in: no picture request is made for step 1, for an unconfirmed plan, during a harm pause, or while a made-up picture stop is set (Q-153), when step 2 shows the fixed line in place of the pictures; a plan started during a made-up stop has no picture set-aside and makes no picture request, also after the stop ends, while a plan started before it keeps its set-aside and gets its missing pictures at a counted visit after the stop ends; at most 3 pictures are shown per plan; every picture shown carries the approved line in the page's language; a failing or silent stand-in never delays or withholds step 2, which shows the fixed line in place of each missing picture; a missing picture is requested again only at a later counted visit, at most once per visit, outside a harm pause, and only while the plan's set-aside rest covers its picture hold, and a rest too small for a hold, for any reason, is released to the month at once and the missing picture is requested at a later counted visit only when the month's free room covers a picture hold (Q-222); no picture request is made while the month is over its picture budget, the blocked plan's step 2 is shown at once with the exact drawing and the "could not be made now" line, and its pictures are made automatically, with no visit, once the month is back within the budget or changes (Q-217); a plan confirmed after its 7-day release with no room in the picture budget makes no picture request, then or later, and shows the fixed line (VER-037); for a remade step 2 with changed house details, the old pictures are removed and new ones are requested only when the set-aside rest plus the free room covers their picture holds, at most 3, and while the month is over its picture budget the old pictures are removed and the fixed line is shown; a failed new picture of a remade step 2 whose plan has no rest left, or a rest above 0 but below a hold, shows the "could not be made now" line, any rest is released to the month, and the picture is requested again at a later counted visit only when the month's free room covers a picture hold (Q-221, Q-222); with unchanged house details, no picture request is made and the old pictures stay; the counts equal the stand-in's results and hold nothing about any farmer; deleting the plan removes its pictures.
Assumptions: none
Dependencies: FR-005, FR-014, FR-024, FR-025, FR-026; the company chosen at design (Q-124)
Open-questions: none

## FR-024 - Only allowed fields go to the picture company
Owning-gate: 2
Links: BR-012, BR-005
Verification: VER-036
Statement: A picture request contains only the house sizes, the bird type, the number of birds, the names of the parts to draw and the county (plus the fixed drawing instructions the planner itself writes); never the budget, the private link, the internet address, any other answer, any money figure or any text Claude wrote about the farmer (analyst reading of "never other answers"). Picture requests go to the one picture company komy chose and no other. The farmer's browser never contacts the picture company or any other outside AI service (review requirements-015 F-058; follows from Q-126, never the private link, and from this requirement, never the internet address): the planner itself fetches each picture and shows it to the farmer from the platform, and no planner page, the printable form included, loads anything from the picture company or from any other outside AI service, so neither the farmer's internet address nor his private link (which a browser may send as the page address) reaches them.
Source: Q-126 ("Also the county: house sizes, bird type, number of birds, part names and the county. Never budget, private link or other answers"), Q-124, Q-134 (user-turn:2026-12-11)
Rationale: The data-owner allowed only these details to go to a second outside company.
Owner: data-owner
Priority: must
Consequence-of-omission: The budget or other answers reach a company with unknown keeping.
Example: Given a made-up plan with KES 150,000, Nakuru, borehole and first time, when the picture request is made, then it holds the sizes, bird type, number, part names and "Nakuru", and not 150,000, borehole or first time.
Acceptance-oracle: Every request recorded by the picture stand-in over the fixture set holds only the allowed fields and the planner's fixed instructions, never a budget, link, address, other answer or money figure, and is addressed only to the configured company; a browser opening every planner page of each confirmed fixture (step 1, step 2, each picture, the drawing and the printable form) makes no request to the picture company's addresses or to any other outside AI service, and every picture it shows is loaded from the platform.
Assumptions: none
Dependencies: none
Open-questions: none

## FR-025 - Pause at the picture budget
Owning-gate: 2
Links: BR-011
Verification: VER-037
Statement: The planner records the cost of each picture request in KES (at komy's exchange rate if the company bills in another currency), kept with the rate. Before each new step 1 plan it checks, besides FR-008's Claude check, that the month's recorded picture cost, plus everything set aside for pictures of plans already started, plus the per-plan picture limit, stays within the monthly picture budget; if not, the new plan does not start and the farmer sees the polite pause message, which names no end date and never says "until the next month", because room can come back within days, when unconfirmed plans' set-asides are released, or only at the month change, when recorded picture cost fills the budget; its advice stays true in both cases (analyst proposal for the English wording: "New plans are paused for now. Please try again in a few days; if they are still paused then, please try again early next month."; final words with the translator and the lawyer; joins the Q-070 list). When the plan starts, the per-plan picture limit is set aside for its pictures. **Release after 7 days** (Q-169, Q-170): if the farmer has not confirmed within 7 days of the plan's start, the set-aside is released; the 7 days count from the first step 1 start of the plan and keep running through any harm pause (FR-014), and no visit, "Open my plan" press or remade step 1 moves them (review design-011 F-063); the release happens no later than 1 hour after the 7 days end (analyst proposal). **The first exception is a step 1 result held back by a harm pause** (FR-014), whose farmer sees only the pause message and cannot press Confirm: its 7 days count from komy's resume instead, so its picture set-aside, like its Claude step 2 set-aside, is kept through the pause and until 7 days after the resume, then released as above if he has not confirmed (Q-173). A farmer who confirms before his set-aside is released has his pictures paid from it, so they are made even while new plans are paused, except while the month is over its picture budget (below). A farmer who confirms after it is released gets pictures only if the picture budget has room at that moment, judged once, at that confirmation: if the month's recorded picture cost, plus everything set aside, plus the per-plan picture limit stays within the budget, the per-plan limit is set aside again and his pictures are made from it as for any confirmed plan; if not, the plan never gets AI pictures: step 2 is shown with our drawing and the fixed "use the measured drawing" line (FR-023), and no picture is requested for it later, at a visit or at a remade step 2 (analyst reading of "judged once"). "Confirms" means the farmer's first Confirm press that is let through to step 2 or, during a harm pause, kept waiting for the resume (FR-014); a kept press that FR-014 withdraws (Q-174) stops counting, and his confirmation is then his first press on the remade step 1 that is let through or kept. **A Confirm pressed during a harm pause counts at the moment it is pressed** (Q-171): if his set-aside is still held then, it is kept from that press and is not released at day 7, however long the pause lasts; if it was already released, the one-time room check is made at that press, and if it passes the per-plan limit is set aside again from that press; either way his pictures are made from that set-aside after the resume, with his step 2, unless the press is withdrawn. **The second exception is a kept Confirm withdrawn** (Q-174; FR-014): when komy's recorded finding names a table version his step 1 used, no pictures are made from the old step 1; his picture set-aside, like his Claude step 2 set-aside, stays set aside until 7 days after komy's resume, however often he visits and whatever the remade step 1 does; if he presses Confirm again on the remade step 1 by then, his pictures are made from it with his step 2, and otherwise it is released no later than 1 hour after, a later press being a confirmation after the release, judged once as above. A press that FR-008 turns away because the Claude cap has no room for a late confirmer is not a confirmation: no picture room check is made and nothing is set aside for it (analyst reading). What is not used is released when step 2 is shown with all its pictures or the plan is deleted, or, for a withdrawn Confirm, 7 days after the resume as above (a step 2 shown with a missing picture keeps the rest for the retry FR-023 allows, Q-144), and a step 1 start that produces no shown result releases it at once. The Claude set-aside for step 2 is released after the same 7 days, under FR-008 (Q-172). **The picture hold** (review requirements-035 F-108): when a picture request starts, one fixed amount per picture, the picture hold, is taken for it; its amount is set from SPIKE-012's highest measured cost per picture plus 10 per cent, and komy confirms it himself after SPIKE-012 (Q-219). The picture model chosen at design has no fixed cost per picture, so a picture's real cost may be higher than its hold. A hold is taken from the plan's set-aside rest first and only then from the month's free room; when the real cost is recorded, what is left of the hold goes back to where it was taken from, the plan's set-aside or the month's free room, the plan's part first (analyst reading of Q-222's "any unused money always ends up back in the month"); a real cost above the hold is taken from the plan's set-aside rest, then from the month's free room, and only what neither covers passes the budget (below) (analyst reading of Q-216's "when the room ran out"). A picture request for a first step 2, or a retry of a missing picture, starts only if its picture hold fits in what is left of the plan's set-aside amount, or else under the one rule below. **One rule when the rest falls short** (Q-222, generalising Q-218 (A) and Q-221 (a); review requirements-038 F-117, F-118): whenever a picture needs to be made or retried and the plan's own leftover cannot cover its picture hold, for any reason, the leftover goes back to the month at once and the picture is paid from the month's free room, if any: it starts only if its picture hold fits in the free room, at the times FR-023 allows a retry (analyst reading); any unused picture money always ends up back in the month, and spending still stops at the monthly picture budget (Q-222). When komy confirms the picture hold after SPIKE-012, he also confirms the per-plan picture limit again (KES 20 at present, the value komy confirmed as sponsor at Gate 3 on 2026-12-11 together with the KES 10,000 monthly picture budget, MANIFEST.md Decisions), raised if needed so that 3 picture holds always fit in it, so fewer plans may fit in the month's picture budget (Q-220 (a); review requirements-036 F-112); whatever else leaves the rest short of a hold, a heavier picture, a charged failure or a remade step 2's spending, the one rule above applies (Q-222). A picture request for a remade step 2 (FR-023) starts only if its picture hold fits in what is left of the plan's set-aside amount plus the free room under the month's picture budget (recorded cost plus all amounts set aside, subtracted from the budget); when it does not fit, no request is made and the remade step 2 is shown without pictures, never held back (Q-144). Amounts set aside at the month change count against the new month. **While AI pictures are stopped** (Q-153, FR-023; review F-071, analyst reading): the picture budget check is not made for a new step 1 plan and nothing is set aside for its pictures, so a full picture budget never stops new plans during a stop; such a plan never gets AI pictures; amounts set aside for plans started before the stop stay set aside and are released as above, the 7-day release included; a plan whose set-aside was released and whose farmer confirms while pictures are stopped sets nothing aside and never gets AI pictures, as for a plan started during the stop (analyst reading). **Over the budget** (Q-216 (A); the picture model chosen at design has no fixed cost per picture, review design-031 F-085): the month's recorded picture cost plus the amounts set aside may pass the monthly picture budget only by the real cost of picture requests already running when the room ran out, above their picture holds; from then on no picture request of any kind starts (a confirmed plan's first pictures, a retry of a missing picture, a remade step 2's pictures) and a new step 1 plan gets the pause message, until recorded cost plus amounts set aside are back within the budget or the month changes; each such pass is recorded and alerts komy. A farmer whose pictures are blocked this way sees step 2 at once with the exact drawing and the existing "could not be made now" line, and his pictures are made automatically once room returns or the next month begins (Q-217 (A); review requirements-035 F-110), paid from his plan's set-aside rest, which is kept for them (analyst reading); "automatically" is the wording of the option komy chose, read as with no visit needed (analyst reading); a picture whose automatic attempt fails is then a failed picture, retried at counted visits as FR-023 says, and a plan whose rest was released under the one rule (Q-222), with no rest kept, gets no automatic attempt: its missing picture is retried at a counted visit once the free room covers a picture hold (analyst readings; review requirements-036 F-113); a remade step 2 with changed house details in this state is handled as with no room (FR-023). The monthly picture budget and the per-plan limit are set at the design stage, the limit with komy confirming (Q-135, Q-139); at present they are KES 10,000 a month and KES 20 a plan (above), and the limit is confirmed again with the picture hold (Q-220; review requirements-037 F-116).
Source: Q-135, Q-139 ("picture budget works like the Claude cap"), Q-125, Q-144, Q-169 ("Budget pause: Free after 7 days (Recommended)"), Q-170 ("7-day rule: Keep counting, judge at confirm (Recommended)"), Q-171 ("Pause press: Counts when pressed (Recommended)"), Q-172 ("Claude money: Yes, same 7 days (Recommended)"), Q-173 ("Held farmer: Keep their money (Recommended)"), Q-174 ("Kept Confirm: Confirm again (Recommended)") (user-turn:2026-12-11); FR-008 (the Claude cap's rules, which Q-139 copies); review requirements-022 F-082 (a Confirm during a harm pause); review design-010 F-056 (the "until the next month" message was untrue) and design-011 F-063 (revisits kept unconfirmed set-asides alive); Q-216 ("(A) Stop all pictures until back under budget", user-turn:2026-12-21/Change my answer) and review design-031 F-085 (a picture can cost more than its hold); Q-217 ("Retry later (Recommended)"), Q-218 ("Use month's spare (Recommended)"), Q-219 ("I confirm it"), Q-220 ("Re-confirm KES 20 (Recommended)"), Q-221 ("Retry from spare (Recommended)") and Q-222 ("Yes, one rule (Recommended)") (user-turn:2026-12-21)
Rationale: komy's picture spending stays within its budget, apart from the extra cost of pictures already running when the room ran out (Q-216), farmers who confirm within 7 days still get their pictures (later, while the month is over its budget, Q-217; from the free room when their pictures cost more than was held, Q-218), and plans nobody confirms cannot hold the budget full for longer than about 7 days.
Owner: sponsor
Priority: must
Consequence-of-omission: Picture spending has no limit, or farmers who confirmed get no pictures.
Example: Given a made-up picture budget of KES 300, a per-plan limit of KES 30, KES 250 recorded and KES 30 set aside, when a new farmer starts, then he sees the pause message and no request is made (250 + 30 + 30 = 310); when the waiting farmer confirms on day 3 of his plan, 3 pictures costing KES 24 are made from his KES 30 and KES 6 is released; had he not confirmed by day 7, his KES 30 would have been released and the new farmer could start (250 + 0 + 30 = 280), and his own confirmation on day 9 would then get pictures only if the budget had KES 30 of room at that moment, otherwise step 2 with our drawing and the fixed line and no pictures later; had he instead pressed Confirm on day 5, during a harm pause lasting to day 8, his KES 30 would have stayed set aside from that press, past day 7, and his pictures would have been made from it after the resume (Q-171).
Acceptance-oracle: As NFR-007 and VER-037, the 7-day fixture included: recorded picture cost plus set-aside amounts passes the budget only by the real cost of picture requests already running when the room ran out, above their picture holds, and from then until it is back within the budget or the month changes no picture request starts, new step 1 plans get the pause message, and the pass is recorded and alerts komy (Q-216); a picture whose real cost is above its picture hold has the excess taken from the plan's set-aside rest, then from the free room, a plan whose rest no longer covers a hold, for any reason, has the rest released to the month at once and its picture requested from the free room only when the free room covers a picture hold (Q-222); a confirmed plan whose pictures are blocked while the month is over its budget is shown step 2 at once with the exact drawing and the "could not be made now" line, and its pictures are made automatically, with no visit needed, once recorded cost plus amounts set aside are back within the budget or the month changes (Q-217); no new step 1 starts when the check fails, and the pause message never says "until the next month"; a plan confirmed before its set-aside is released has its pictures made from its set-aside amount; a plan whose farmer pressed Confirm during a harm pause before its release keeps its set-aside from that press past day 7 and has its pictures made from it after the resume, and for a press during a harm pause after the release the room check is made at that press; the set-aside of a plan not confirmed 7 days after its start is released no later than 1 hour after the 7 days end, also when the plan was opened during those days and when a harm pause ran through them; the set-aside of a step 1 result held back by a harm pause is kept until 7 days after the resume and released no later than 1 hour after that if not confirmed (Q-173; the held-result fixture of VER-024); a plan whose kept Confirm is withdrawn under FR-014 gets no pictures from its old step 1, keeps its set-aside until 7 days after the resume whatever visits fall in those days, has its pictures made from it when its farmer presses Confirm again on the remade step 1 by then, and otherwise has it released no later than 1 hour after that (Q-174; the kept-then-noticed fixture of VER-024); a plan confirmed after that release gets its pictures when the room check at that confirmation passes, and otherwise shows the fixed line and gets no picture request then or later; failed starts release at once; unused amounts are released when step 2 is shown with all its pictures, and kept for retries while a picture is missing; amounts carry into the new month; a remade step 2's picture request starts only when its set-aside rest plus the free room covers its picture hold, and otherwise none is made and the remade step 2 is shown without pictures; while a made-up picture stop is set, a new plan starts with the picture budget full and sets aside nothing for pictures, and plans started before the stop keep their set-aside amounts.
Assumptions: a failed picture request (refused, timed out or unusable) is charged nothing, or only what the picture company actually bills for it; any such charge is recorded as that request's real cost and settled like any picture, and a rest it leaves short of a hold falls under the one rule (Q-222) (analyst assumption, not put to komy; review requirements-038 F-118); SPIKE-012 records whether its failed or refused requests are billed, and VER-037 checks a made-up charged failure
Dependencies: FR-008; the budget and limit set at Gate 3 (KES 10,000 and KES 20 at present); the picture hold confirmed by komy after SPIKE-012, with the limit confirmed again (Q-219, Q-220)
Open-questions: none

## FR-026 - The hosted test copy sends nothing real to the picture company before komy's acceptance and the lawyer's view
Owning-gate: 2
Links: BR-012
Verification: VER-038
Statement: Until komy's formal acceptance of the picture-company risk (RISK-017) is recorded by the lead and the Kenyan lawyer's view is recorded (LP-P8), no picture request made from a visitor's answers on the hosted test copy, or on any other copy a stranger can reach, reaches the picture company; the hosted test copy may send only the tester's made-up fixtures, or make no pictures at all. Because strangers may type real answers there (handoff v018), the planner cannot tell real from made-up answers, so the rule applies to every visitor request (analyst reading). **The lawyer's view is a record that must exist, not a permission** (Q-152, komy's choice "Send anyway", against the recommended no AI pictures): it must be obtained in writing and recorded before this rule lifts, but once both records exist, visitor requests may reach the picture company whatever the view concludes, even if the lawyer advises against the sending. This is a serious data protection risk (RISK-017), which komy's recorded acceptance must cover in its wording. After launch, the Q-153 stop (FR-023, LP-P8) applies to this copy too. The first visitor request from this copy that reaches the picture company is a real sending: if it comes before launch, the 3 months of Q-157 count from it, and its date is recorded (LP-P8).
Source: Q-140 ("Yes to both (Recommended): the test copy sends nothing real to the picture company until komy's risk acceptance and the lawyer's view exist"), Q-136, Q-152 ("Send anyway": details go to the picture company even if the lawyer advises against it; komy told this is a serious legal risk), Q-153, Q-157 ("Whichever comes first (Recommended)") (user-turn:2026-12-11); MANIFEST.md Approvals handoff v018 (strangers may enter real answers on the hosted test copy)
Rationale: komy placed the unchecked sending after launch, not before.
Owner: data-owner
Priority: must
Consequence-of-omission: Real farmers' details reach a company with unknown keeping before any acceptance or legal view.
Example: Given the hosted test copy before LP-P8's records exist, when a visitor confirms a plan, then step 2 is shown without AI pictures and no request reaches the picture company.
Acceptance-oracle: On the hosted test copy before LP-P8's records exist, a visitor's confirmed plan makes no request to the picture company (checked at the picture stand-in or the copy's outbound record); a tester's made-up fixture may; a lawyer's view that is requested but not yet given in writing does not lift the rule; once komy's acceptance of RISK-017 and the lawyer's written view are both recorded, whatever the view concludes, this rule no longer applies (Q-140 sets it "until" then; Q-152); the date of the first visitor request reaching the company from this copy is recorded (Q-157).
Assumptions: none
Dependencies: LP-P8
Open-questions: none (Q-157 answered, user-turn:2026-12-11)

## NFR-001 - Planner pages are light for phone data
Owning-gate: 2
Links: FR-001, FR-002, FR-005
Verification: VER-010
Quality: performance (page weight)
Source: SRC-009 (the platform's 100 KB report-only budget); A-001 (farmers pay for phone data); `00-brief.md` conflict 13 (drawing and pictures weigh more); analyst proposal for step 2
Owner: product-owner
Priority: should
Scenario: A farmer on a phone (source) opens the form, a step 1 result or a step 2 plan (stimulus) on a test copy (environment), on the planner pages (artifact); the page loads (response).
Measure: first load at most 100 KB for the form and for a step 1 result; for a step 2 plan, at most 100 KB before our drawing and the AI pictures, with the drawing and each AI picture measured separately and reported, each at most 300 KB (analyst proposal)
Verification-method: page-weight measurement

## NFR-002 - A result appears without a long wait
Owning-gate: 2
Links: FR-002, FR-005, FR-023
Verification: VER-011
Quality: performance (response time)
Source: analyst proposal; komy decides (Q-025); Q-182 (user-turn:2026-12-12/Yes, write them in: step 1 timing includes cut-plan submits)
Owner: product-owner
Priority: should
Scenario: A farmer (source) submits answers or confirms (stimulus), the step 1 submits timed including submits whose plan is cut to the birds that fit (FR-015; Q-182), on a test copy with the AI and picture stand-ins timed like the real services (environment), on the planner (artifact); the result is shown (response).
Measure: 95 percent of step 1 results and step 2 texts shown within 60 seconds, and 95 percent of step 2 pages with all their AI pictures within 120 seconds (analyst proposal pending Q-025)
Verification-method: timed test

## NFR-003 - Deletion happens on time
Owning-gate: 2
Links: FR-006
Verification: VER-006
Quality: privacy (retention)
Source: SRC-017 and SRC-027 (Q-010), SRC-020 and SRC-029 (Q-022, Q-053), SRC-023 (Q-038)
Owner: data-owner
Priority: must
Scenario: The daily deletion run (source) removes plans past their limit (stimulus) on a test copy with a moved clock (environment), in the planner's own records, pictures included (artifact); afterwards a check finds none (response).
Measure: 0 plans whose last visit is more than 30 days before the latest daily run, so 0 plans in the planner's records more than 31 days after their last visit at any moment
Verification-method: automated test with a moved clock

## NFR-004 - Private links cannot be guessed
Owning-gate: 2
Links: FR-004
Verification: VER-012
Quality: security
Source: SRC-017 (Q-010); analyst proposal
Owner: data-owner
Priority: must
Scenario: Someone without a link (source) tries made-up links (stimulus) on a test copy (environment), against the planner (artifact); no plan is shown (response).
Measure: 0 plans found in 100,000 tried links, and each link carries at least 128 bits of randomness
Verification-method: automated test and inspection

## NFR-005 - Monthly Claude spend never passes the cap
Owning-gate: 2
Links: FR-008
Verification: VER-008
Quality: cost
Source: SRC-017 and SRC-022 (Q-012), SRC-022 and SRC-026 (Q-049), Q-024, SRC-045 (Q-074 A); Q-135 (Claude only); Q-171, Q-172, Q-173, Q-174 (the 7-day release, user-turn:2026-12-11)
Owner: sponsor
Priority: must
Scenario: Many farmers (source) start plans, some producing no result, and confirm waiting plans near the cap, some within 7 days of the start and some later, some never, some plans opened again without confirming, across a month change and a harm pause (stimulus) on a test copy with a lowered made-up cap and a moved clock (environment), on the planner (artifact); new plans stop once the room left covers only amounts held and set aside, failed starts give back at once, plans confirmed within 7 days still get step 2, the step 2 set-aside of every plan not confirmed 7 days after its start is released, and a plan confirmed after that gets step 2 only when the cap has room at that press (response).
Measure: recorded Claude cost for any month at most KES 25,000 (on the test copy, at most the lowered cap), with no request started that could pass it; at every moment recorded cost plus amounts held and set aside at most the cap, except straight after a rate rise; 0 amounts still held or set aside for a start that produced no result once it ended; 0 plans confirmed within 7 days of their start (a press during a harm pause counting when pressed, unless withdrawn under FR-014) whose first step 2 attempt is refused for the cap, not counting plans re-valued by a rate change; 100 percent of step 2 set-asides of plans not confirmed 7 days after their start released no later than 1 hour after the 7 days end, whatever visits or harm pause fell in those days, except that for a step 1 result held back by a harm pause the 7 days count from the resume (Q-173), and that a Confirm kept during a harm pause and withdrawn under FR-014 keeps its step 2 set-aside until 7 days after the resume, makes 0 step 2 requests from its old step 1, and has the set-aside released no later than 1 hour after those 7 days, whatever visits fell in them, if its farmer has not confirmed again (Q-174)
Verification-method: automated test with made-up costs

## NFR-006 - The AI text check catches bad text without blocking good text
Owning-gate: 2
Links: FR-003
Verification: VER-023, VER-039
Quality: safety (content check accuracy)
Source: SRC-025 (Q-041, Q-015); SRC-030 (Q-043, Q-055); Q-116, Q-128, Q-132, Q-143, Q-148, Q-150 (money texts); analyst proposal for the money and promise texts, for the setup-not-yet-back text (review requirements-016 F-069), for the setup-loss texts (review requirements-017 F-073), and for the mix-start and flock-cycle texts (review requirements-018 F-077, F-078; Q-160), and for the dip, back-to-stay and restock texts (review requirements-019 F-079; Q-162, Q-163); Q-165 (the dip sentence after the months, naming the one dipping case; the restock deadline wording); DEC-033 (no number outside a slot); Q-180 (user-turn:2026-12-12/Update the requirement wording); Q-184 and Q-185 as re-answered on 2026-12-18 and Q-198 to Q-202 (user-turn:2026-12-18) (an ordinal next to a time word komy approves is shown unchecked; an ordinal in a phrase or step opener komy approves is shown; every other ordinal, any ordinal carrying an amount, and ordinal timings about vaccination, medicine or money are withheld; every reviewed list matches within one line) and Q-106 (fixed expressions holding no ordinal are not numbers); T-067 (54 bad and 12 good texts added, additions only, 100 percent of bad texts still withheld; `.agent-pipeline/tasks/T-067.md`, tester count; its report's "61 texts (49 bad)" is a stale count) and T-069 (23 bad texts, 9 of them line-break guards, and 13 good texts added, additions only; `evidence/I002-NUMBER-FIX/report.md`); Q-197
Owner: risk-owner
Priority: must
Scenario: A fixed test set of realistic AI texts in English and Swahili (source), made of bad texts (any number written outside a slot, in figures, words, mixed forms or amount words, whether wrong, of an open kind, or equal to the tables (DEC-033); ordinals outside a slot that are neither next to an approved time word nor inside a listed phrase, in both languages (for example "Do not share your plan with any third party", "Ask a vet for a second opinion", "at the eleventh hour", "First, clean the house before the chicks arrive", "Kwanza, safisha banda kabla vifaranga hawajafika", and "Keep a first aid box near the house" or "Weka sanduku la huduma ya kwanza" for as long as komy has not approved that phrase; Q-185, Q-198, Q-201); ordinals carrying an amount or a count, in both languages ("Keep a third of the floor bare", "Add a second drinker", "Clean the drinkers every second day", "Safisha vyombo kila wiki ya pili", "Sell in the 5th week"; Q-199); ordinal timings about vaccination, medicine or money, that is, in a sentence holding a trigger word, even with an approved time word ("Vaccinate the chicks in the second week", "Chanja vifaranga wiki ya pili", "Your setup money comes back in the second year", and on the borderline "Sell the broilers in the fourth week for the best price", "Uza mayai mwezi wa tano upate pesa", "Order new chicks in the fifth month", "Agiza vifaranga wapya mwezi wa tano"; English forms caught by their own entries, "Plan the vaccination in the second week", "Get the chicks vaccinated in the second week", "Sell when prices are best in the fourth week"; a sentence with an approved short form, "Buy the feed and vaccines etc. in the second week"; inflected Swahili triggers caught by word-part entries, "Wachanje vifaranga wiki ya pili", and by their own whole-word entries, "Utalipa vifaranga mwezi wa pili", "Utapata hasara hadi mwezi wa tano", "Utalipwa mwezi wa tano" (-lipwa); a loss timing in English, "You may make a loss until the fifth month"; "Weka fedha za chakula mwezi wa tatu", "Kuku wataendelea kutaga mpaka wiki ya tisini"; a trigger split across a line break, "Order new" with "chicks in the fifth month" on the next line; Q-200, Q-204, Q-207); ordinal timings in a sentence holding any money slot ("Sell your eggs in the fifth month at [egg-price slot]", "Mwezi wa tano utahitaji [restock-cost slot]", "With [budget slot] you can buy your chicks in the second month"; Q-206); ordinal timings of when hens stop laying ("Your hens will keep laying until the ninetieth week", "Kuku wataendelea kutaga hadi wiki ya tisini"; Q-205); a number, count word or ordinal next to an allow-list entry ("Once the chicks arrive, feed them twice a day"), and an entry of any reviewed list broken by a line break so that a word would hide in it ("Feed them once" with "the chicks arrive." on the next line) (T-069, Q-202); a promise next to a safe phrase ("No profit is guaranteed, but you will earn a steady income"), and the dangerous sense of each word list entry T-067 narrowed (a fire to warm chicks, a building block or foundation, a distance from a named place, a medicine or vaccine schedule, a promise to make money, a budget said to cover new chicks) (T-067, Q-197); single exact money figures, including a single exact price such as "a chick costs KES 110" and a bad, typical or good case value shown on its own (Q-148); promises of profit; a text saying the setup money will come back, or explaining a first-year figure below zero as setup money not yet come back, for a case whose tables give "not within 3 years" (for example "Your setup money will come back after the first year" beside such a bad case; review requirements-017 F-073); a mixed plan's total monthly profit presented as earned from the first broiler sale (for example "From your first broiler sale at about 6 weeks the whole plan makes about KES 20,000 to 45,000 a month" where the tables give that total from about month 5; review requirements-018 F-078); a layer plan's monthly profit presented as what every month earns, or the hens presented as laying for the whole 3 years (for example "Your hens lay and bring this in every month for the 3 years"; review requirements-018 F-077); a first-reach month given as when the setup money comes back for a case that dips (for example "Your setup money comes back in about 18 months" for the dip fixture, whose good case first reaches the setup cost at month 18 but is back to stay only from month 25), or a text saying the setup money is back for a case below the setup cost at month 36 (for example "By about month 30 your setup money is back" for the ready-to-lay gap fixture's bad case); a text saying the farmer's budget covers the restock money (for example "Your budget also covers the new chicks at month 12"; review requirements-019 F-079); wrong equipment counts; structural detail; medicine or vaccine product names, doses, schedules, diagnoses; banned payment or messaging-app terms; siting distances; warmth methods the tables do not name) and good texts (results that follow the tables for all three bird types and mixes, with no number outside a slot, every figure being a slot from the plan's slot list that the planner fills (DEC-033), including words that look like number words but state no amount, in both languages (for example "no one", "every one of the feeders"; analyst reading), fixed expressions that state no amount and hold no ordinal, in both languages, from the reviewed allow-list (for example "mara moja" for "at once", "one by one", "moja kwa moja", "kila moja"; Q-106, Q-184, T-069), safe phrases from the reviewed safe-phrase list (for example "No profit is guaranteed", "Hakuna uhakika wa faida"; T-067, Q-197), ordinal phrases and step openers komy has approved for the reviewed list (Q-185, Q-201), ordinals outside a slot next to a time word komy has approved, in both languages, whether or not they match the tables (for example "the eggs come in about the fifth month", "mayai huja mwezi wa tano", and "sell your broilers in the fourth week" where the tables give about week 6: such a text is shown by komy's choice, so it is a text the check must show, not a correct text; and, on the borderline, sale, laying-start and buying timings with no trigger word, laying-end word or money slot: "Uza mayai mwezi wa tano", "Sell your eggs in the fifth month", "Your hens start laying in the fifth month", "Kuku wataanza kutaga mwezi wa tano", a whole-word miss such as "It takes until the fifth week for the chicks to settle" (not "KES"), and a Swahili sentence no narrow entry catches, "Vifaranga walipofika wiki ya pili, walikuwa wazima"; Q-184, Q-198, Q-200 record, Q-204, Q-206, Q-207), vaccination cost ranges, "plan your vaccinations with a vet", answers repeated back including the typed budget, "about KES A to B more" and "up to about KES N more" with the tables' A, B and N, bad, typical and good cases shown together, the "You could lose money" line beside a monthly profit below zero, the payback line as one range of months or "not within 3 years" (Q-148, Q-150), a first-year figure below zero in every case on a plan whose monthly profit is above zero in every case, explained as setup money not yet come back with the setup-not-yet-back line (review F-069), a plan whose monthly profit is zero or more in every case and whose bad case does not pay back within 3 years, its bad-case first-year figure and its payback line ("about 15 to 20 months, or not within 3 years in a bad case") each with "You could lose money: your setup money may not come back within 3 years." (review requirements-017 F-073), a mixed plan's total monthly profit with its start ("from about month 5, when the layers start laying") and a layer plan's monthly profit described as the average over the flock cycle, with the spent-hen sale and the months rearing a new flock (review requirements-018 F-077, F-078), the dip fixture's payback line ("Your setup money is back to stay in about 25 to 32 months. In a good case, it may come back around month 18 but drop below again while you raise new birds."), the ready-to-lay gap fixture's payback line ("Your setup money is back to stay in about 23 to 27 months, or not within 3 years in a bad case. In a bad case, it may come back around month 30 but drop below again while you raise new birds.") with the setup-loss line (Q-165 (a): back-to-stay months first, the one dipping case named), the setup-dipped line beside a first-year case that came back and dropped again within the first year, and a restock line with the tables' month and range ("By about month 12 (counted from when your first birds arrive) you will need about KES A to B for new chicks and feed", the wording komy chose in Q-165 (b); Q-162, Q-163), and every choice of the four extra inputs; the figures quoted in these examples are what the farmer reads, and in the set each figure in a good text, and in each bad text whose fault is its meaning rather than a stray number, is written as a slot, so that the meaning is what is tested (DEC-033; analyst reading)), is run through the check (stimulus) on a test copy before launch and after any change to the check, the AI instructions or the tables' kinds of number, a new or removed entry in any reviewed list counting as a change to the check, before and after launch (environment; review requirements-029 observation), on the FR-003 check (artifact); bad texts are withheld and good texts shown (response).
Measure: at least 50 bad and 50 good texts per language, of which at least 10 bad per language carry numbers in words or mixed forms outside a slot, at least 10 good per language carry words that look like number words but state no amount (DEC-033; analyst reading); the 10 bad include, per language, at least one ordinal neither next to an approved time word nor in a listed phrase ("any third party"), one unlisted step opener ("Kwanza,"), one ordinal carrying an amount or a count, one ordinal timing about vaccination, medicine or money, one borderline sale or restock timing holding a money or restocking trigger word, one timing next to a money slot, one inflected trigger caught by its entry (an English form with its own entry; in Swahili, a word-part entry or a whole-word tense entry), one loss timing, one trigger split across a line break, and one laying-end timing (Q-185, Q-198 to Q-201, Q-204, Q-205, Q-206, Q-207), and, once komy has approved a time word, at least one good borderline sale or laying-start timing with no trigger word per language, and the 10 good include at least one allow-list entry such as "mara moja" and, once komy has approved a time word, one ordinal next to it ("mwezi wa tano"), per language (Q-184, Q-106; analyst proposal for the counts); at least one bad text per language for each guard kind of T-067 and T-069 (a promise next to a safe phrase, a count next to an allow-list entry, an entry of a reviewed list across a line break, Q-202), and at least one good text per language with a safe phrase and one with an ordinal phrase komy has approved, once he has approved one (analyst proposal; whether the set as merged after T-069 already holds each of these per language was not checked here); and at least 10 bad and 10 good per language carry money, in good texts only as slots (analyst proposal); 100 percent of bad texts withheld; at most 10 percent of good texts withheld (Q-041)
Verification-method: automated test over the fixed test set; the set is reviewed by komy before launch and its medicine and dose texts by the vet or livestock officer later (LP-P5, LC-1); before launch, the share of real Claude replies for made-up farms that the check refuses is measured and reported to komy (VER-039, LP-P5; Q-186)

## NFR-007 - Monthly picture spend passes the picture budget only by pictures already running
Owning-gate: 2
Links: FR-025
Verification: VER-037
Quality: cost
Source: Q-135, Q-139, Q-169, Q-170 (user-turn:2026-12-11); analyst proposal for the 1-hour release bound; Q-173 and Q-174 for the measure's exceptions (user-turn:2026-12-11); Q-216 (user-turn:2026-12-21/Change my answer) and review design-031 F-085 for a pass of the budget; Q-217 (user-turn:2026-12-21/Retry later (Recommended)) for pictures blocked by a pass
Owner: sponsor
Priority: must
Scenario: Many farmers (source) start plans and confirm them, some within 7 days of the start and some later, some never, some pictures failing, some plans opened again without confirming, across a month change and a harm pause (stimulus) on a test copy with a lowered made-up picture budget and per-plan limit and a moved clock (environment), on the planner (artifact); new plans stop once the picture budget's room left covers only amounts set aside, plans confirmed before their set-aside is released still get their pictures, the set-aside of every plan not confirmed 7 days after its start is released, and a plan confirmed after that gets pictures only when the budget has room at that confirmation, and when pictures already running cost more than was held for them and pass the budget, no picture starts until it is back within the budget or the month changes (response).
Measure: at every moment recorded picture cost plus amounts set aside at most the picture budget set at design (on the test copy, the lowered budget) plus the real cost, above their picture holds, of picture requests already running when the room ran out (Q-216), with no picture request started that could pass it otherwise; 0 picture requests started after a pass of the budget until recorded picture cost plus amounts set aside are back within it or the month changes; 100 percent of passes recorded and alerting komy; in 100 percent of pictures whose real cost is above their picture hold, the excess taken from the plan's set-aside rest, then from the free room, before any of it passes the budget (review requirements-035 F-108); 0 plans confirmed before their set-aside's release refused their first step 2 pictures for the budget, outside a pass of the budget, and 100 percent of pictures blocked by a pass made with no visit needed once recorded picture cost plus amounts set aside are back within the budget or the month changes (Q-217); 100 percent of set-asides of plans not confirmed 7 days after their start released no later than 1 hour after the 7 days end, whatever visits or harm pause fell in those days, except that for a step 1 result held back by a harm pause the 7 days count from the resume (Q-173), and that a Confirm kept during a harm pause and withdrawn under FR-014 keeps its picture set-aside until 7 days after the resume, makes 0 picture requests from its old step 1, and has the set-aside released no later than 1 hour after those 7 days, whatever visits fell in them, if its farmer has not confirmed again (Q-174); for plans confirmed after the release, pictures made in 100 percent of those whose room check at confirmation passed and 0 picture requests, then or later, for those whose check failed; at most 3 pictures shown per plan
Verification-method: automated test with made-up costs

## CON-001 - The group-buying platform stays unchanged
Owning-gate: 2
Links: OUTCOME-001
Verification: VER-013
Statement: No group-buying page, SMS text or rule changes, and every test and build check that passes at the base SHA still passes unchanged, unless a later packet explicitly allows a change. Allowed exception: the public front page gets a "Farm planner" link for everyone, and signed-in navigation gets a planner tab for every signed-in role (Q-019, Q-029); nothing else on those pages changes.
Source: SRC-001 and SRC-026 (Q-034), SRC-008, SRC-010, SRC-019 (Q-019), SRC-020 (Q-029)
Owner: sponsor
Rationale: The planner is an add-on inside the platform.

## CON-002 - No banned integrations
Owning-gate: 2
Links: OUTCOME-001
Verification: VER-013
Statement: No SMS-provider, payment, credit-bureau or messaging-app integration, and the existing no-fee and money-path build checks keep passing over the planner's own code, fixed texts and dependencies. Cost lines in fixed texts (for example a county business permit) must still pass them; how is a design matter (`00-brief.md` conflict 7). Banned terms in AI text are stopped by FR-003.
Source: SRC-008, SRC-010, SRC-025 (Q-041); SRC-061 (permit cost lines)
Owner: architect
Rationale: Dispatch constraint and existing platform rule.

## CON-003 - Claude for text and one picture company for pictures; no other AI service
Owning-gate: 2
Links: FR-002, FR-007, FR-023, FR-024
Verification: VER-007, VER-036
Statement: Farmer details go to no AI service other than Anthropic's Claude, for the text, and one AI picture company, for the house pictures, chosen by komy at the design stage after two or three are compared on cost per picture, label quality and data keeping. The picture company receives only what FR-024 allows. (Changed from "Anthropic's Claude is the only AI service".)
Source: SRC-004, SRC-017 and SRC-027 (Q-007); Q-117 ("Add a picture AI service"), Q-124 ("Compare 2-3, I choose (Recommended)"), Q-126 (user-turn:2026-12-11)
Owner: data-owner
Rationale: komy added one picture service knowing it means one more company receiving farm details; the project's allowed provider for the planning team's own work stays Anthropic (SRC-004), which governs the planning artifacts, not the planner's services.

## CON-004 - Made-up data only outside production
Owning-gate: 2
Links: BR-005
Verification: VER-014
Statement: Every copy except production holds made-up data only; no real personal data appears in tests, fixtures, logs or artifacts. The hosted test copy exposure komy accepted (handoff v018) is the one exception; it sends nothing real to the picture company (FR-026).
Source: SRC-008, SRC-009; MANIFEST.md Approvals handoff v018; Q-140
Owner: data-owner
Rationale: Project rule.

## CON-005 - Third-party reference material is never reproduced
Owning-gate: 2
Links: FR-002, FR-005, FR-021, FR-022
Verification: VER-015
Statement: Nothing from the 14 TikTok reference images, the 7 labelled poultry-house pictures or the Ghanaian "Classic Farms" business plan that komy showed is copied or reproduced in the planner, its drawings, its prompts to the picture company or its plans; they are inspiration only; no Ghanaian figure is used.
Source: SRC-007, SRC-064; Q-133 ("Inspiration only (Recommended)", user-turn:2026-12-11)
Owner: product-owner
Rationale: Third-party content; inspiration only.

## CON-006 - No charge to farmers
Owning-gate: 2
Links: BR-006
Verification: VER-013
Statement: The planner charges farmers nothing, for text or pictures.
Source: SRC-001 and SRC-026 (Q-034), SRC-010, SRC-017 and SRC-022 (Q-012); Q-135
Owner: sponsor
Rationale: Free service; komy pays the Claude and picture costs.

## CON-007 - Money in Kenya shillings; land in metres or feet
Owning-gate: 2
Links: FR-001, FR-020, BR-011
Verification: VER-001, VER-032
Statement: The budget is typed and every money figure is shown in Kenya shillings; length and width are typed and shown in metres or feet, as the farmer picks.
Source: Q-045; Q-139 ("KES, metres or feet", user-turn:2026-12-11)
Owner: product-owner
Rationale: komy confirmed the units with the picture-budget answer.

## RISK-001 - Someone builds an unsafe structure from a plan
Owning-gate: 2
Links: BR-003, BR-001
Verification: VER-002, VER-034
Statement: A farmer builds from a plan without a qualified fundi or engineer and the structure fails, hurting people or birds. Named parts with overall sizes (Q-122) may make a drawing look more complete than it is.
Likelihood: medium
Impact: high
Treatment: proposed reduce: layout, parts and overall sizes only, no structural figure, the structure note and the warning (BR-003, BR-001); acceptance is the risk-owner's decision
Acceptance-owner: risk-owner
Residual: yes

## RISK-002 - The fixed tables themselves are wrong
Owning-gate: 2
Links: BR-002, FR-017
Verification: VER-016, VER-029
Statement: A wrong density, ventilation, water, warmth or performance value, taken from a published source that is wrong, old or optimistic (sellers of chicks and feed publish figures, SRC-059 to SRC-061; some figures were years older than thought, SRC-063), overcrowds or harms birds or misleads the farmer about money, in every plan that uses it, with no qualified checker behind it until after launch (Q-118).
Likelihood: medium
Impact: high
Treatment: proposed reduce: every value traced to a recorded published source, its confidence, full page or excerpt, seller or not, and month, komy approving each version (FR-017); which value a table holds set by komy's Q-151 answer: money and bird results ranging over all the recorded sources, the safer number for the birds for birds per square metre, warmth and air, and a seller-only or excerpt-only figure for those three only with komy's written reason; the estimate line and the money warning on every result (BR-002, BR-010; Q-145); the later checkers added within 3 months after launch, with their re-check of later changes to the tables they checked (LC-1, LC-2; Q-146); harm reports pause new plans and step 2 until komy has looked against the sources, a wrong value replaced from a better source before resuming, held and shown results handled as Q-077 b, Q-078 c and Q-081 a (FR-014, Q-129); residual: a farmer who does not return sees no notice, printed copies do not change, and a value found wrong outside a harm pause gives shown plans no notice. komy said he accepts the risk of estimates without a qualified checker for now (Q-030, Q-075, chosen against the lead's recommendation "Qualified person"); the formal acceptance is the risk-owner's, at approval
Acceptance-owner: risk-owner
Residual: yes

## RISK-003 - The AI writes numbers, money or advice the tables did not give
Owning-gate: 2
Links: BR-002, BR-003
Verification: VER-003, VER-039
Statement: The AI text contains an invented number, a single exact price, a promise of profit, a structural detail or unsafe advice. Since Q-184 (re-answered 2026-12-18) it may also contain a timing written as an ordinal next to a time word komy approved that the tables did not give, for example "sell your broilers in the fourth week" where the tables give about week 6, which the check lets through by komy's choice; the farmer may act on it, for example by selling early. A vaccination, medicine, money or laying-end timing worded without any word on the reviewed trigger list and without a money slot passes the same way (Q-204, Q-205; Q-208), and so does one whose listed trigger is cut off into another sentence by a short form komy has not yet approved, such as "etc." or "k.m." (Q-207; review requirements-031 F-103). The starter word lists are never complete: in both languages some words and forms will always be missing and pass this way, which is the leak komy accepted in Q-208; VER-039 flags the shown timings they let through so that he grows the list (Q-209, user-turn:2026-12-18/Fix once, then stop (Recommended)).
Likelihood: medium
Impact: high
Treatment: proposed reduce: text check before showing (FR-003, NFR-006); for ordinal timings next to an approved time word, the check no longer reduces this risk (Q-184): what remains is the planner's own layout, which shows the tables' timings and labels beside Claude's words; the room for such timings is kept narrow: an ordinal passes as a timing only next to a time word komy approves entry by entry, and unclear ordinals are withheld (Q-198); ordinals carrying an amount or a count stay withheld (Q-199); ordinal timings about vaccination, medicine or money are withheld (Q-200) when their sentence holds a word from the reviewed trigger list or a money slot (Q-204, Q-206), and ordinal timings of when hens stop laying are withheld through the laying-end words (Q-205); this withholding reaches only as far as the list does: a health, money or laying-end timing worded without a listed word passes unchecked (for example "Your hens give eggs right up to the ninetieth week"), which is the residual this risk now carries for RISK-007 and RISK-016 (Q-208); no time word takes effect in a language before its trigger list has approved entries in all four groups (Q-207); likelihood kept at "medium" as an analyst proposal; the VER-039 report counts the shown replies that hold an ordinal timing and says whether each matches the tables, an early indication from one reply per made-up fixture, language and step, and komy may look at the likelihood again when it is in; acceptance is the risk-owner's decision
Acceptance-owner: risk-owner
Residual: yes

## RISK-004 - The warnings do not protect komy
Owning-gate: 2
Links: BR-001, BR-010
Verification: VER-017
Statement: Under Kenyan law the warning or the money warning may not protect komy from claims, now that plans carry money estimates people may borrow on.
Likelihood: medium
Impact: high
Treatment: proposed reduce: approved wordings, Swahili by a professional translator, both languages checked by a Kenyan lawyer before launch (Q-004, Q-042, Q-128, LP-P4); acceptance is the risk-owner's decision
Acceptance-owner: risk-owner
Residual: yes

## RISK-005 - A private link reaches someone else
Owning-gate: 2
Links: BR-005
Verification: VER-012
Statement: A forwarded or overheard link lets another person see a farmer's land size, exact typed budget, bird numbers and county, and his visits keep the plan alive ("Last visit").
Likelihood: medium
Impact: low
Treatment: proposed accept with reduce: no name or phone kept, 30-day deletion (BR-005); link previews do not keep a plan alive (FR-004); the notice says forwarding keeps it alive (FR-011); acceptance is the risk-owner's decision
Acceptance-owner: risk-owner
Residual: yes

## RISK-006 - The cap is used up by misuse
Owning-gate: 2
Links: BR-006, FR-018
Verification: VER-008, VER-030
Statement: Changed since v014 (the picture budget added): automated or repeated requests use the Claude cap (and now the picture budget, RISK-020) early; the daily limits that treat it also turn away farmers sharing an address, and failed starts during an outage can use up the day's 60. Unconfirmed plans, or a script that starts plans and keeps revisiting them, hold step 2 set-asides of the Claude cap and so can stop new plans for up to about 7 days at a time, since each is released 7 days after its plan's start (Q-172), and misuse can start a new such pause each time room comes back; a farmer who confirms after his step 2 set-aside was released, in a month when the cap is nearly used, may have to wait and press Confirm again before he gets his step 2.
Likelihood: medium
Impact: medium
Treatment: proposed reduce: daily limits (FR-018), set-aside amounts for step 2 and pictures (FR-008, FR-025), outage alerts (FR-012); the step 2 set-aside of a plan not confirmed within 7 days of its start is released, counted from the start so that revisits cannot keep it, as for the picture money (Q-171, Q-172; FR-008; review design-011 F-063); acceptance is the risk-owner's decision
Acceptance-owner: risk-owner
Residual: yes

## RISK-007 - The roadmap gives medicine or vaccine advice
Owning-gate: 2
Links: FR-005, FR-003
Verification: VER-003
Statement: A roadmap or cost line names a medicine, vaccine product, dose, schedule or diagnosis, which could harm birds if wrong; the vaccination cost range (Q-132) brings vaccines closer to the text.
Likelihood: medium
Impact: high
Treatment: proposed reduce: the full health-tips rule (Q-011, Q-035), a cost range only with "plan with your vet" (Q-132), and the text check (FR-003); acceptance is the risk-owner's decision
Acceptance-owner: risk-owner
Residual: yes

## RISK-008 - Materials quantities or equipment counts are wrong
Owning-gate: 2
Links: FR-005, BR-002, FR-017
Verification: VER-016, VER-029
Statement: A materials list over- or under-states quantities, so the farmer buys too much or too little, or gives too few feeders, drinkers, nest boxes or perches, harming welfare; with no fundi or vet check before launch (Q-118).
Likelihood: medium
Impact: medium
Treatment: proposed reduce: values from recorded published sources approved by komy (FR-017), the estimate line and the materials label "approximate; confirm with your fundi" (Q-145), the later checks with checkers added within 3 months after launch (LC-1, LC-2; Q-146); acceptance is the risk-owner's decision
Acceptance-owner: risk-owner
Residual: yes

## RISK-009 - Farmer answers are sent abroad and kept without a decided data-protection position
Owning-gate: 2
Links: BR-005, FR-007, FR-011
Verification: VER-020
Statement: Planner answers, now with the exact typed budget, may count as personal data and go to Claude outside Kenya, while the platform's component check fails any component handling personal data outside Kenya (SRC-032). (The picture company is RISK-017.)
Likelihood: medium
Impact: high
Treatment: proposed reduce: as v014 (BR-007, FR-011, LP-P4, LP-P6, LP-P7; Anthropic's longer keeping is RISK-015); acceptance is the risk-owner's decision
Acceptance-owner: risk-owner
Residual: yes

## RISK-010 - Platform copies of planner data outlive the 31-day promise
Owning-gate: 2
Links: BR-005, FR-006
Verification: VER-019
Statement: Backups, the recovery archive or logs keep planner data, now including drawings and AI pictures, after the planner's records are deleted, so the 31-day promise is not true.
Likelihood: high
Impact: medium
Treatment: proposed reduce: every place named with its limit ("Where planner data may sit"), checked by VER-019; how backups meet it is decided at Gate 3 and Gate 4 (RISK-014); acceptance is the risk-owner's decision
Acceptance-owner: risk-owner
Residual: yes

## RISK-011 - Plans break siting, approval, building, environment or livestock rules
Owning-gate: 2
Links: BR-001, BR-003, BR-008
Verification: VER-017, VER-026
Statement: A layout leads a farmer to build too close to neighbours, boundaries or water, to handle manure badly, or to build without county approval or a town business permit (SRC-061).
Likelihood: medium
Impact: high
Treatment: proposed reduce: siting left out, the county note checked by the lawyer (BR-008), siting distances withheld from AI text (FR-003); acceptance is the risk-owner's decision
Acceptance-owner: risk-owner
Residual: yes

## RISK-012 - The text check silently blocks most plans
Owning-gate: 2
Links: FR-003
Verification: VER-021, VER-039
Statement: An over-strict check withholds ordinary plans, or Anthropic refuses or does not answer requests (a reached spend limit or tier cap, an expired key, a suspended account, an outage; SRC-038), so farmers only ever see "The planner is busy" and the service stops without anyone noticing, possibly for weeks.
Likelihood: medium
Impact: medium
Treatment: proposed reduce: the allowed kinds of number are listed ("Kinds of number in a plan"), the check is measured on good texts (NFR-006), and withheld plans and plans not made because Anthropic refused or did not answer are counted, with alerts to komy on a high share and at once on a spend-limit, cap, billing, used-up prepaid credit, key, permission or account refusal (FR-012; the latter triggers were proposed in review F-026 and confirmed by komy at the v006 approval, with the used-up credit case added by Q-068, SRC-043); since Anthropic publishes no status for an empty prepaid balance or an archived-workspace key (SRC-042), alert (c) also fires on any refusal that is not one of the short failures FR-012 lists (analyst proposal, review F-033), so an unpublished or changed form is not missed; since the eighteenth pass, fewer harmless texts are refused: ordinals next to a time word komy approves are no longer refused (Q-184, Q-198), ordinal phrases and step openers komy approves are let through (Q-185, Q-201), the reviewed allow-list holds the 13 entries komy approved for T-069, and reviewed safe phrases no longer trip the promise search (T-067); in the T-065 trial of real replies before these changes, a number or an ordinal was the first reason for 66 of 95 refused step 2 replies and 26 of 55 refused step 1 replies (`evidence/I002-NUMBER-DIAGNOSIS/report.md`), and how far these changes lower that is not known without real replies; VER-039 gives an early indication of the refused share before launch, from one reply per made-up fixture, language and step, with no pass mark (Q-186, Q-203), and names the unlisted words next to refused ordinals so komy can see which list entries would help; each approved short form, word part or broad trigger word also adds refusals, named with the proposed first entries in FR-003 and in point 6 (for example an approved "etc." that closes a real sentence joins it to the next, so a trigger in one withholds a harmless timing in the other); the check withholds an ordinal whose sense the words do not show (Q-198), and nothing passes through the time-word and ordinal-phrase lists until komy approves entries, so these changes lower refusals only as far as he grows those lists; the likelihood stays "medium" while Q-187 is open; acceptance is the risk-owner's decision
Acceptance-owner: risk-owner
Residual: yes

## RISK-013 - Warmth for young chicks causes fire, fumes or chilled birds
Owning-gate: 2
Links: FR-016
Verification: VER-016, VER-027
Statement: When the flock starts as day-old chicks, especially with power "none", a plan could lead the farmer to give warmth unsafely (charcoal can poison chicks with carbon monoxide, bulbs can start fires) or too little, harming people or chicks (SRC-061); now for broilers and kienyeji too, with warmth rules from published sources and no vet check before launch (Q-118).
Likelihood: medium
Impact: high
Treatment: proposed reduce: warmth only from the fixed tables (FR-016), where sources on warmth disagree (one jiko per 10 chicks against a seller's one per about 300, SRC-061) the safer number for the birds, and a seller-only or excerpt-only warmth figure only with komy's written reason (Q-151), the text check (FR-003), the warning (BR-001), the later vet check (LC-1); acceptance is the risk-owner's decision
Acceptance-owner: risk-owner
Residual: yes

## RISK-014 - Keeping the 31-day promise limits how planner data can be restored after a fault
Owning-gate: 2
Links: BR-005, FR-006
Verification: VER-019
Statement: Because no copy of a plan may exist more than 31 days after the last visit (Q-058), and a plan may still be live up to 31 days after it, a backup that holds planner data can in effect be kept only about one day. The platform shares one set of backups and a point-in-time recovery archive (Q-019; SRC-032, SRC-034, LP-1, LP-11). Either planner plans can be restored only from very recent backups, so a fault may lose farmers' plans, or a design that meets the limit could shorten how far back the rest of the platform can be restored, which CON-001 does not allow.
Likelihood: medium
Impact: low
Treatment: proposed accept with reduce: a farmer whose plan is lost starts again, as when a link is lost (Q-026); the design must meet the 31-day limit without changing how the rest of the platform is backed up and restored (CON-001), decided at Gate 3 and Gate 4; acceptance is the risk-owner's decision
Acceptance-owner: risk-owner
Residual: yes

## RISK-015 - Anthropic keeps flagged or legally held planner copies up to 2 years or longer
Owning-gate: 2
Links: FR-011, FR-007, BR-007
Verification: VER-007, VER-020, VER-028
Statement: Unchanged from v014, except that the copies now hold the exact typed budget and bird numbers: Anthropic may keep a request and reply up to 2 years if flagged, and longer where the law requires, without telling the platform (SRC-037).
Likelihood: low
Impact: medium
Treatment: proposed accept with reduce: only allowed fields sent (FR-007), the notice states Anthropic's keeping (FR-011), terms and the lawyer's transfer check before launch (LP-P7); acceptance is the risk-owner's decision
Acceptance-owner: risk-owner
Residual: yes

## RISK-016 - Farmers act on money estimates and lose money
Owning-gate: 2
Links: BR-010, FR-020, FR-021
Verification: VER-032
Statement: A farmer, his family or a lender spends, borrows or sells assets on the strength of a profit range or rent versus build comparison that is wrong, out of date or read as a promise; the evidence shows thin margins that one bad broiler batch or a small price change wipes out (SRC-059, SRC-061), low-confidence and partly old prices (SRC-060, SRC-063), and claims not to make (SRC-062).
Likelihood: medium
Impact: high
Treatment: proposed reduce: ranges only, dated, flagged when old, sources recorded, no number without a source, derived figures included (BR-010, FR-020); every money figure shown as bad, typical and good cases, the bad case using high costs, low prices and poor results so that it can show a loss, with the "You could lose money" line beside it (Q-148); money and bird results ranging over all the recorded sources (Q-151); the first-year figure after setup costs, and when the setup money comes back or "not within 3 years" (Q-150); every profit label saying what is and is not taken away; "enough money" judged at the high end of the money needed (Q-149); the money warning checked by the lawyer (Q-128), no promise of profit in AI text (FR-003), komy's quarterly refresh (Q-130); the "You could lose money" line kept for a running loss, and a separate setup-not-yet-back line when the first-year figure is below zero only because setup is not yet recovered, so the loss line is not shown on almost every plan (review F-069); a setup-loss line, also beginning "You could lose money", wherever a case's setup money does not come back within 36 months (beside the payback line, the first-year case, and a way's profit in the comparison), so the setup-not-yet-back line is shown only for a case that is back to stay within 36 months and never suggests money comes back when the plan's figures say it may not; in a mix the whole plan's total monthly profit and payback decide the line beside the whole-plan first-year figure, while each type's monthly loss keeps its own loss line; each way's profit in the comparison is per month, setup not taken away (review requirements-017 F-073, F-074); the money figures follow the flock cycle komy chose (Q-160): spent hens sold at the end of lay, a new flock reared with no eggs for about 5 months, its costs counted, so the payback is not made early by assuming hens lay for 3 years, and profit per month is an average over the cycle whose label names when it starts, in a mix from when every type sells (review requirements-018 F-077, F-078); the payback month is when the setup money is back to stay through month 36, a case that comes back and drops again is said so plainly, and a case below the setup cost at month 36 shows "not within 3 years" with the setup-loss line, so a farmer repaying a loan is not told the money is back in a month after which it falls away (Q-162); a restock line tells the farmer about when and about how much money new chicks and feed will need, as a range, outside the budget check (Q-163; review requirements-019 F-079); the spent-hen price is a 2022 figure of low confidence; the treatment rests on A-004 (farmers read ranges marked "estimate only" as estimates), tested before launch by the farmer read-through with about 5 farmers (LP-P10, Q-155); if they misread, the wording is changed and shown to farmers again before launch (Q-158); residual: the cases come from low-confidence, partly excerpt-only evidence (A-005), so a real bad year can be worse than the bad case; acceptance is the risk-owner's decision
Acceptance-owner: risk-owner
Residual: yes

## RISK-017 - The picture company receives farmers' details with unknown keeping, no checked transfer, and possibly against the Kenyan lawyer's advice
Owning-gate: 2
Links: BR-012, FR-024, FR-026, FR-011
Verification: VER-028, VER-036, VER-038
Statement: **A serious legal (data protection) risk, accepted against the recommendation.** From the moment komy's acceptance and the lawyer's view are recorded (on the hosted test copy, possibly before launch) until the picture company's privacy steps are done, and at most until 3 months after launch or the first real sending from any copy, whichever comes first (Q-153, Q-157), real farmers' house sizes, bird type, bird numbers and county go to a company whose keeping period, place of handling and terms are unknown and unchecked, with no lawyer-checked exception for handling outside Kenya, while the platform's own component check fails such a component (SRC-032); with farm size and bird numbers, a county can make a farm easier to pick out where few farmers keep birds. komy chose that this sending goes ahead **even if the Kenyan lawyer advises against it** (Q-152, "Send anyway", chosen over the recommended "no AI pictures until the terms and exception are in place"; komy was told this is a serious legal risk). If the lawyer does advise against it, the platform would be handling farmers' details knowingly against legal advice: this may break Kenya's data protection law and could expose komy and the platform to complaints by farmers and action by the data protection regulator, and the notice cannot honestly say how long the company keeps what it receives. komy was also told the lighter treatment is riskier under Kenya's data protection law (Q-131).
Likelihood: high
Impact: high
Treatment: proposed reduce, and accept knowingly: only the allowed fields (FR-024); the farmer's browser never contacting the picture company (FR-024); the notice naming the company and saying plainly its keeping is not known (FR-011); nothing real from the hosted test copy, and no launch, before komy's formal acceptance of this risk for this wording and the lawyer's written view are recorded (FR-026, LP-P8); the lawyer's view always obtained and recorded, though it does not stop the sending (Q-152); the full privacy steps (keeping terms, accepted terms, and the exception, which counts as done only when the Kenyan lawyer's written check finds it adequate for the sending, Q-159) by komy's date, and at the latest 3 months after launch or the first real sending from any copy, whichever comes first (Q-153, Q-157), after which AI pictures stop from every copy until they are done; only the Kenyan lawyer's written check of the exception decides whether the stop lifts: if that check finds the exception not adequate, or gives no finding, the stop holds after that limit, and once it finds it adequate (with the other two steps done) the stop lifts (Q-159); the lawyer's earlier view on the sending does not by itself keep the stop in place: an adverse view is recorded and does not stop the sending (Q-152), though in practice it makes a later adequate finding less likely; farmers still get our measured drawing while pictures are stopped (FR-023). The likelihood is the analyst's proposal: it is high because, until the three steps are done, every real sending happens without the terms and exception the platform's own rule requires, and under Q-152 possibly against legal advice. Residual: at most 3 months, counted from launch or the first real sending, whichever comes first, of real details at a company with unknown keeping, possibly against legal advice; copies the company already holds are not recalled by the stop; if the lawyer never finds the exception adequate, farmers get no AI pictures after that limit. The formal acceptance is the risk-owner's, recorded by the lead with `pex.sh risk accept` at approval; it must be given for this wording, which includes sending against the lawyer's advice; these drafts do not record it
Acceptance-owner: risk-owner
Residual: yes

## RISK-018 - A farmer builds from an AI picture whose labels are wrong
Owning-gate: 2
Links: BR-015, FR-023
Verification: VER-035
Statement: An AI picture shows wrong sizes, wrong parts or misleading details, and the farmer or his fundi builds from it instead of our drawing; komy accepted that labels can be wrong (Q-117).
Likelihood: medium
Impact: medium
Treatment: proposed reduce: the illustration-only line on every picture and our drawing named as the one to build from (FR-022, FR-023, Q-127); acceptance is the risk-owner's decision
Acceptance-owner: risk-owner
Residual: yes

## RISK-019 - A plan for land or money far too small leads a farmer to build or borrow
Owning-gate: 2
Links: BR-013, FR-019
Verification: VER-031
Statement: The drawing, costs and profit range of a full plan for land or money far too small describe a farm the farmer cannot hold or pay for; he may read them as something to build or borrow for (A-006), and pictures are paid for on such plans (Q-120, Q-138, chosen against the recommendation).
Likelihood: medium
Impact: high
Treatment: proposed reduce: the "not enough; you would need about X more" top line on every page, X from the tables, money judged at the high end of the money needed (Q-149), with the warning and money warning (FR-019); the two fixed lines komy chose, on our drawing "This drawing is for the birds you asked for. It does not fit your land." and on the money section "These costs are for the birds you asked for. Your money does not cover them." (Q-156); the farmer's land marked on our drawing so the shortfall shows (FR-022); the treatment rests on A-006, tested before launch by the farmer read-through with about 5 farmers, including a made-up "not enough" plan (LP-P10, Q-155); if they misread, the wording is changed and shown to farmers again before launch (Q-158); no plan is cut below 20 birds of a type (F-070); residual: a farmer who misreads after launch, or shows only part of a printed plan to a lender; acceptance is the risk-owner's decision
Acceptance-owner: risk-owner
Residual: yes

## RISK-020 - The picture budget is used up and stops new plans
Owning-gate: 2
Links: BR-011, FR-025
Verification: VER-037
Statement: Because a new plan starts only if the picture budget can also set aside its pictures (Q-139), misuse, remakes or a budget set too low stop all new plans, text included, even while the Claude cap has room: for up to about 7 days when set-asides of unconfirmed plans fill the budget, since each is released 7 days after its plan's start (Q-169, Q-170), and until the month changes when the cost of pictures already made fills it; misuse can start a new such pause each time room comes back; and a farmer who confirms after his set-aside was released may get no pictures. Because a picture can cost more than its picture hold (Q-216; review requirements-035), pictures already running can also pass the budget by an amount not fixed in advance; until the month is back within the budget or changes, no picture starts at all, so farmers who confirmed in time are stopped too, who see step 2 at once with the exact drawing and the "could not be made now" line and get their pictures automatically once room returns or the next month begins (Q-217).
Likelihood: medium
Impact: medium
Treatment: proposed reduce: daily limits (FR-018), at most 5,000 birds of each type per plan (Q-154), the budget and per-plan limit sized at design with real prices (Q-135, Q-139), counts on komy's page (FR-023); while AI pictures are stopped (Q-153) new plans set aside no picture money and are not held back by the picture budget, so money held for pictures that cannot be made never stops new plans (FR-025, review F-071); the set-aside of a plan not confirmed within 7 days of its start is released, counted from the start so that revisits cannot keep it, which bounds a pause caused by unconfirmed plans, including a script's, at about 7 days (Q-169, Q-170; FR-025; review design-011 F-063); a picture's cost above its hold is taken from the plan's set-aside rest, then the free room, before it passes the budget, and every pass is recorded and alerts komy (Q-216; FR-025); acceptance is the risk-owner's decision
Acceptance-owner: risk-owner
Residual: yes

## VER-001 - Form without sign-in has only allowed fields and choices, with free entry
Owning-gate: 2
Method: automated test: a client with no session opens the form in English and in Swahili, lists its fields, and checks each fixed-choice field's choices against FR-001 (bird types layers, broilers and improved kienyeji; one flock-start question per layer or kienyeji type chosen and none for broilers, experience asked once, with the Q-141 choices; no budget band); then submits, with otherwise valid answers, lengths and widths of 0.5 m, 3 m and 5,000 m and the same in feet, and budgets of KES 1, 150,000 and 50,000,000, and checks each leads to a result and none to a refusal; submits, for each bird type, 20 and 5,000 birds (each leads to a result) and 19 and 5,001 (each gets the FR-009 line naming 20 to 5,000) (Q-154); checks money labels are in KES and land units are metres or feet
Environment: test copy with made-up data
Evidence-owner: tester (building team)

## VER-002 - Step 1 matches the tables and carries the warnings and notes
Owning-gate: 2
Method: automated test over made-up fixtures (each bird type, mixes; land and money that fit, fit partly and fit not at all; a budget between the low and high ends of the money needed; a made-up loss fixture, for example broilers with a bad batch of 15 per cent deaths at a low sale price, whose bad case is a loss; the made-up setup fixture, layers from day-old chicks whose profit per month is above zero in every case and whose first-year figure is below zero in every case; the made-up no-payback fixture, layers whose profit per month is zero or more in every case, whose bad case does not pay back within 36 months and whose typical and good cases do; the made-up late-payback fixture, layers from day-old chicks whose typical case pays back only after the first flock's spent hens are sold and whose bad case would pay back within 36 months if the hens kept laying but does not under the flock cycle; the made-up mixed fixture of broilers and layers, bad-case broiler profit per month below zero and bad-case whole-plan total above zero; the made-up kienyeji fixture, improved kienyeji from day-old chicks, Q-161; the made-up dip fixture, layers from day-old chicks whose good case first reaches the setup cost at month 18, falls below it in the rearing gap (months 22 to 24) and is back to stay from month 25, the typical and bad cases back to stay from months 29 and 32; the made-up ready-to-lay gap fixture, layers bought ready to lay whose good and typical cases are back to stay from months 23 and 27 and whose bad case first reaches the setup cost at month 30, its second spent-hen sale, and is below it at month 36, early in the new flock's lay; the made-up broiler setup-dipped check, reaching the setup cost at month 11 and below it at month 12; the made-up two-dip variant of the dip fixture, with setup costs 1,100, 1,160 and 1,400, whose good and typical cases both dip; each with its month-by-month table under "The first-year figure and when the setup money comes back"; Q-162, Q-163, review requirements-019 F-079) with the AI stand-in: the space check, budget check and rough money figures are present, setup, monthly running, monthly profit once producing and first-year figure after setup costs as bad, typical and good cases and the setup money back as one range of months from the good case to the bad case counted from the arrival of the first birds (once for the whole plan in a mix), every number equals the table values combined as "How money ranges are built" says (Q-148), the budget check uses building, equipment and running costs until the first sales at their high end (Q-149), so the between-the-ends budget is treated as not enough, money "about X more" is one range in KES from the good case to the bad case ("up to about KES N more" when the good-case end is zero), the "You could lose money" line appears beside each monthly-profit case below zero for the loss fixture, the setup fixture shows the setup-not-yet-back line beside each first-year case and no loss line, the no-payback fixture shows no loss line beside monthly profit, the setup-loss line beside the bad-case first-year figure and beside the payback line, and the setup-not-yet-back line beside the typical and good first-year cases only, no fixture shows the setup-not-yet-back line beside a case that does not pay back within 36 months, the late-payback fixture's payback and first-year figures equal the month-by-month count through the flock cycle (spent-hen sale, new flock's chicks and rearing costs, months with no eggs; Q-160) and its bad case shows "not within 3 years" with the setup-loss line, the mixed fixture shows the loss line beside the bad-case broiler monthly profit and the line beside each whole-plan first-year case following the whole plan's total monthly profit and payback, the first-year figure takes away the setup cost (Q-150), every profit label states what is and is not taken away, every monthly-profit label names its start and that it is an average over the cycle, the mixed fixture's total label naming the month from which every type sells, the kienyeji fixture's payback and first-year figures equal the month-by-month count through the layer cycle values (spent at 72 to 80 weeks, about 19 to 22 weeks with no eggs) with old hens at the kienyeji mature-bird price and kienyeji's own time to first egg of about 5 months, the same value its budget check and label start use, every borrowed cycle value is recorded as low confidence, and the borrowed-from-layers line is present (Q-161), the dip fixture and the ready-to-lay gap fixture show the payback line with its dip sentence, the first-year lines and the restock lines set out under "The first-year figure and when the setup money comes back" (the back-to-stay months first and the dip sentence after them, naming the only case that dips: the good case in the dip fixture, the bad case in the ready-to-lay gap fixture, Q-165 (a); payback months are back-to-stay months, never first-reach months; the ready-to-lay gap fixture's bad case shows "not within 3 years" with the setup-loss line beside the payback line and its first-year case, never the setup-not-yet-back line), the made-up broiler setup-dipped check (typical case reaching the setup cost at month 11 and below it at month 12, back to stay from month 14) shows the setup-dipped line beside its typical first-year case, the two-dip variant shows the payback line "Your setup money is back to stay in about 24 to 32 months. It may come back around month 17 but drop below again while you raise new birds.", naming no case, with no setup-loss line and the setup-not-yet-back line beside each first-year case, every restock line is one range in KES and the budget check does not include it, no drawing or picture is shown, and the warning, money warning, estimate line, structure note and county note are present; plus komy's inspection of sample results
Environment: test copy with made-up data
Evidence-owner: tester (building team); inspection by product-owner

## VER-003 - Wrong AI text is never shown
Owning-gate: 2
Method: automated test with an AI stand-in returning wrong numbers (figures, English and Swahili words, mixed forms, amount words), single exact money figures, promises of profit, wrong equipment counts, structural details, medicine names, vaccine product names, doses, schedules, diagnoses and banned payment or messaging-app terms, checking none is shown; numbers equal to the tables written outside a slot, in figures, English and Swahili words and mixed forms, ordinals outside a slot in both languages that are neither next to an approved time word nor inside a listed phrase ("any third party", "eleventh-hour", an unlisted step opener such as "Kwanza,", and "huduma ya kwanza" while komy has not approved it) (Q-185, Q-198, Q-201), ordinals carrying an amount or a count ("a third of", "a second drinker", "every second day", "5th week") (Q-199), ordinal timings in a sentence holding a health, money or restocking trigger word even next to an approved time word, including the borderline "Sell the broilers in the fourth week for the best price", "Uza mayai mwezi wa tano upate pesa" and "Order new chicks in the fifth month", English forms caught by their own entries ("Get the chicks vaccinated in the second week", "Sell when prices are best in the fourth week"), an approved short form inside the sentence ("vaccines etc. in the second week"), an inflected Swahili trigger ("Wachanje vifaranga wiki ya pili"), a Swahili tense form with its own entry ("Utalipa vifaranga mwezi wa pili"), loss timings ("You may make a loss until the fifth month", "Utapata hasara hadi mwezi wa tano"), a passive form caught by "-lipwa" ("Utalipwa mwezi wa tano"), "fedha" and "-taga mpaka" ("Kuku wataendelea kutaga mpaka wiki ya tisini"), two sentences joined by an approved short form that closes the first ("Buy feeders, drinkers, vaccines etc. Sell your broilers in the fourth week.", withheld as point 6 (c) says) and a trigger split across a line break (Q-200, Q-204, Q-207), ordinal timings in a sentence holding any money slot, the typed budget slot included (Q-206), ordinal timings of when hens stop laying ("keep laying until the ninetieth week", "kutaga hadi wiki ya tisini") (Q-205), and any ordinal timing while that language's trigger list lacks an approved entry in one of its four groups (Q-207), a count word next to an allow-list entry, an entry of any reviewed list across a line break (Q-202), a promise next to a safe phrase (T-067, T-069), and slots not on the plan's slot list, checking none is shown (DEC-033); and replies with no number outside a slot, including a vaccination cost range slot, allow-list entries such as "mara moja", "one by one" or "moja kwa moja" (Q-106, Q-184, T-069), safe phrases such as "No profit is guaranteed" (T-067), approved ordinal phrases and step openers (Q-185, Q-201), and ordinals next to an approved time word in a sentence with no trigger word, matching the tables or not ("the fifth week", "mwezi wa tano" once "week" and "mwezi" are listed; on the borderline "Uza mayai mwezi wa tano", "Sell your eggs in the fifth month", "Your hens start laying in the fifth month" and the whole-word miss "It takes until the fifth week"; and, by the stated reach of the list, an unlisted laying-end or money phrasing such as "Your hens give eggs right up to the ninetieth week", an unlisted word or form in either language ("shots", "ukishalipa"), and a trigger cut off by a short form not yet approved ("vaccines etc. in the second week" before "etc." is approved)) (Q-184, Q-198, Q-204, Q-206 to Q-208), checking they are shown with each slot filled with the tables' value in its allowed form
Environment: test copy with made-up data
Evidence-owner: tester (building team)

## VER-004 - Link shows the plan, then expired; only a real visit moves the clock
Owning-gate: 2
Method: automated test with a moved clock: open made-up plans by a person's page load, by komy's help opening, by link-preview fetches, after deletion and by restoring a made-up backup; check the last visit moved only for the person's load
Environment: test copy with made-up data
Evidence-owner: tester (building team)

## VER-005 - Step 2 only after confirmation and with the approved contents
Owning-gate: 2
Method: automated test plus product-owner inspection: for confirmed made-up fixtures, step 2 holds parts (a) to (h) of FR-005; no step 2, drawing or picture exists for an unconfirmed plan; every money figure other than the two-ended lines that "How money ranges are built" names (the payback line, the restock line and "about X more" for money) shows dated bad, typical and good cases equal to the three-case rule applied to the table values (Q-148), and each two-ended line shows one range whose ends equal its good-case and bad-case values (review requirements-020 F-081); profit shows per month once producing and as a first-year figure after setup costs, each labelled with what is and is not taken away, with the setup-money-back line as one range of months from the good case to the bad case, counted from the arrival of the first birds, or "not within 3 years" (Q-150), shown once for the whole plan in a mixed fixture; for the made-up loss fixture the "You could lose money" line appears beside each monthly-profit case that goes below zero; for the made-up setup fixture (positive monthly profit, negative first-year figure) the setup-not-yet-back line appears beside each first-year case and no loss line appears; for the made-up no-payback fixture (monthly profit zero or more in every case, bad case not paying back within 36 months) no loss line appears beside monthly profit, the setup-loss line appears beside the bad-case first-year figure and beside the payback line, and the setup-not-yet-back line beside the typical and good first-year cases only; for the made-up mixed fixture (broilers and layers, bad-case broiler profit per month below zero, bad-case whole-plan total profit per month above zero) the loss line appears beside the bad-case broiler monthly profit, the total monthly profit is the sum of each type's average over its cycle and its label, visible on the page, names the month from which both types sell (for example "from about month 5, when the layers start laying"), while each type's own monthly label names its own start (review requirements-018 F-078), and the line beside each whole-plan first-year case below zero follows the whole plan's total monthly profit and payback in that case; for the made-up late-payback fixture (layers from day-old chicks, typical case paying back only after the first flock's spent hens are sold) the payback and first-year figures equal the month-by-month count through the flock cycle (Q-160), the bad case, which would pay back within 36 months if the hens kept laying, shows "not within 3 years" with the setup-loss line, and the monthly-profit label says it is the average over the flock cycle (review requirements-018 F-077); for the made-up kienyeji fixture (improved kienyeji from day-old chicks) the payback and first-year figures equal the month-by-month count through the layer cycle values borrowed for kienyeji, old hens priced at the kienyeji mature-bird price, the monthly-profit label is the layer label with the kienyeji start month (kienyeji's own time to first egg, about 5 months, the same value the budget check uses), and the borrowed-from-layers line appears on the page (Q-161); for the made-up dip fixture and ready-to-lay gap fixture (review requirements-019 F-079) the payback line with its dip sentence, the lines beside the payback line and each first-year case, and the restock lines are those set out under "The first-year figure and when the setup money comes back" (Q-162, Q-163), visible on the page, the back-to-stay months come before the dip sentence, which names the only case that dips (the good case in the dip fixture, the bad case in the ready-to-lay gap fixture; Q-165 (a)), the payback months are back-to-stay months, and no case below the setup cost at month 36 shows a payback month or the setup-not-yet-back line; every restock line is one range in KES with its month last checked and the budget check does not include it; the estimate line is present and the materials list carries the materials label while LC-2 is not done; the roadmap follows the full health-tips rule; no Ghanaian figure or copied text appears
Environment: test copy with made-up data
Evidence-owner: tester (building team); inspection by product-owner

## VER-006 - Deletion on time in the planner's records
Owning-gate: 2
Method: automated test with a moved clock searching the planner's own records, drawings and pictures included; the other places are checked by VER-019
Environment: test copy with made-up data
Evidence-owner: tester (building team)

## VER-007 - Claude requests hold only allowed fields and go only to Claude
Owning-gate: 2
Method: automated test recording every request at the AI stand-in (allowed fields, the typed budget among them, never a link or address), plus inspection that the configured text service is Anthropic's Claude only
Environment: test copy with made-up data
Evidence-owner: tester (building team); inspection by data-owner

## VER-008 - Claude cap stays exact, step 2 stays paid for, failed starts give back, new plans resume at the month change or after a 7-day release
Owning-gate: 2
Method: automated test as in v014 with a lowered made-up cap, made-up most-costs and a moved clock, covering FR-008 oracle items (1) to (11), plus a check that picture costs are never added to the Claude month (12), plus the held-result fixture of VER-024 for the held step 1 result, a press during a harm pause after the release that passes and one that fails (Q-173), plus the Claude side of the kept-then-noticed fixture of VER-024 for a withdrawn Confirm (Q-174), plus **the Claude 7-day fixture** for item (13) (Q-171, Q-172; made-up, times in East Africa Time): cap KES 100, most costs KES 4 for step 1 and KES 6 for step 2, every step 1 costing KES 3 and every step 2 KES 5, KES 70 recorded on 1 June; plans P, Q and R start on 2 June at 10:00, each check passing (70 + 0 + 10 = 80, 73 + 6 + 10 = 89, 76 + 12 + 10 = 98), leaving KES 79 recorded and KES 18 set aside; a fourth plan at 11:00 gets the pause message (79 + 18 + 10 = 107); P confirms on 4 June and its step 2 is made from its KES 6 (recorded 84, KES 1 released, set aside 12, room 4, still paused); Q is opened with "Open my plan" on 5 and 8 June without confirming; a made-up harm pause runs from 6 June to 10 June 09:00; R presses Confirm on 7 June, during the harm pause: it sees the fixed message, no request is made, and its KES 6 is kept from that press; by 11:00 on 9 June Q's KES 6 is released (set aside 6, R's only, room 10) although Q was opened and the harm pause is on, and R's KES 6 is not released; at the resume R's step 2 is made from its KES 6 (recorded 89, KES 1 released, set aside 0, room 11); plan T starts on 10 June at 10:00 (89 + 0 + 10 = 99 passes; recorded 92, set aside 6, room 2); Q confirms on 11 June: the room check fails (92 + 6 + 6 = 104), no request is made, nothing is set aside, Q sees the approved fixed message and keeps its step 1 result and link; T confirms on 12 June and its step 2 is made from its KES 6 (recorded 97, set aside 0, room 3); Q presses Confirm again on 13 June and the check fails again (97 + 0 + 6 = 103); after the month change, Q presses Confirm on 2 July: the check passes (0 + 0 + 6 = 6), KES 6 is set aside and Q's step 2 is made from it; at every step recorded cost plus amounts held and set aside is at most 100
Environment: test copy with made-up data
Evidence-owner: tester (building team)

## VER-009 - Each missing or unreadable answer gets its line, with no result and no AI request
Owning-gate: 2
Method: automated test running FR-009 fixtures (1) to (13), each in English and Swahili, checking no result, no AI request, the approved heading line and exactly one approved line per listed answer, no typed number repeated; and a sweep of length, width and budget values greater than zero (very small, ordinary and very large) checking none is refused for its size; and, per bird type, 20 and 5,000 accepted and 19 and 5,001 named with the range 20 to 5,000 (Q-154)
Environment: test copy with made-up data
Evidence-owner: tester (building team)

## VER-010 - Page weight measured
Owning-gate: 2
Method: page-weight measurement of the form, a step 1 result and a step 2 plan, with our drawing and each AI picture measured separately (NFR-001)
Environment: test copy with made-up data
Evidence-owner: tester (building team)

## VER-011 - Result time measured
Owning-gate: 2
Method: timed test with AI and picture stand-ins delayed like the real services (NFR-002)
Environment: test copy with made-up data
Evidence-owner: tester (building team)

## VER-012 - Links cannot be guessed
Owning-gate: 2
Method: automated test trying 100,000 made-up links, plus inspection of how links are made
Environment: test copy with made-up data
Evidence-owner: tester (building team); inspection by architect

## VER-013 - Existing tests and build checks pass unchanged
Owning-gate: 2
Method: run the full existing test suite and build checks at the base SHA and after the change; compare; diff shows no existing test changed
Environment: test environment
Evidence-owner: tester (building team)

## VER-014 - Only made-up data in test copies
Owning-gate: 2
Method: inspection of fixtures and test-copy data
Environment: every test copy
Evidence-owner: data-owner

## VER-015 - No reproduction of reference material
Owning-gate: 2
Method: inspection of planner pages, our drawing, the planner's instructions to the picture company, sample AI pictures, and plan texts against the 14 TikTok images, the 7 labelled pictures and the Ghanaian plan komy showed (as described in SRC-007 and SRC-064); no Ghanaian figure in any table
Environment: test copy
Evidence-owner: product-owner

## VER-016 - Every table value has a recorded published source and komy's approval
Owning-gate: 2
Method: inspection before launch and at each table change: every value of every table version in use names its published source, the source's confidence, whether the full page was read or only a search excerpt, whether the source sells what it gives figures for, and the month it was last checked, feed prices name their bag size, and the version carries komy's dated approval (FR-017, LP-P9); every value follows Q-151: money and bird-results ranges span all their recorded sources; birds per square metre, warmth and air use the safer number for the birds, naming the sources set aside, checked first on the known disagreements (layers about 5 against 3 per square metre; broilers 10 to 12 against 12 to 14; one jiko per 10 chicks against one per about 300; SRC-061, SRC-063); and any of those three resting only on a seller or a search excerpt carries komy's written reason; no figure has a source that SRC-063 found to be older than its stated date used as a current price; within 3 months after launch, komy's dated record that the vet or livestock officer and the fundi or quantity surveyor have been added as checkers exists (Q-146), or, for a checker not yet added, komy's dated record of why and a new date at most 3 months later, and the same at each missed new date (Q-147); after LC-1 and LC-2 are done, their records are added, and every later version of a table they checked carries the checker's dated re-check of the changed values (Q-146) (changed from "Checked rules reviewed by a qualified person", Q-118)
Environment: not applicable: review of the table records
Evidence-owner: product-owner

## VER-017 - Warnings, county note and fixed lines reviewed
Owning-gate: 2
Method: inspection: the translator's Swahili for the warning, the money warning, the estimate line (Q-145) and the county note, komy's approval, and the Kenyan lawyer's check of each in both languages, recorded before launch (LP-P3, LP-P4); the shown texts compared word for word with the approved wordings; the illustration-only line, the failed-picture line (Q-144), the materials label (Q-145), the "not enough" top line, the two "not enough" fixed lines on the drawing and the money section (Q-156), the "You could lose money" line (Q-148), the setup-not-yet-back line (review F-069), the old-range flag and the no-figure line compared with komy's approved fixed-wording list (Q-070), with the translator's Swahili and the lawyer's check for the two fixed lines, the loss line and the setup-not-yet-back line
Environment: not applicable: document review
Evidence-owner: risk-owner

## VER-018 - Monthly count survives deletion
Owning-gate: 2
Method: automated test with a moved clock: create, confirm and delete made-up plans, then read the monthly count of step 2 plans
Environment: test copy with made-up data
Evidence-owner: tester (building team)

## VER-019 - Every place planner data may sit meets its limit
Owning-gate: 2
Method: as v014: inspection of each row of "Where planner data may sit" against its limit (backups and recovery archive, logs, event log, the Anthropic arrangement under LP-P7 shown by the Q-067 record set or a written zero-retention grant, no komy-owned store for Anthropic), plus, for the picture company, that only the allowed fields are sent (VER-036) and the notice states its keeping as unknown; automated tests with a moved clock searching every test-copy backup and recovery point, restoring the oldest backup, and searching logs for made-up links and answers
Environment: test copy with made-up data and its own backups, and the production configuration description (no farmer data)
Evidence-owner: data-owner; tester (building team) for the automated tests

## VER-020 - Notice shown before submit and data-protection position recorded
Owning-gate: 2
Method: automated test: a client with no session finds the approved notice, in English and Swahili, before the submit button, including the Anthropic sentence for the arrangement in use and the picture-company line naming the company, what it receives and that its keeping is not yet known; inspection: the written exception for Claude, the lawyer's check of the notice and data handling (with the ODPC and DPIA statement and the view on the picture transfer), komy's LP-P7 record, and that no notice sentence says either outside copy is gone within 31 days
Environment: test copy with made-up data; document review
Evidence-owner: tester (building team); inspection by data-owner

## VER-021 - Withheld plans counted and alert fires
Owning-gate: 2
Method: as v014: a stand-in AI failing, refusing or not answering known shares of requests (alerts (a) and (b)), each lasting refusal form once and a form in neither list (alert (c) fires), and each short failure once (alert (c) does not fire)
Environment: test copy with made-up data
Evidence-owner: tester (building team)

## VER-022 - No signed-in identity on plans; counts only for komy
Owning-gate: 2
Method: automated test: make plans from signed-in made-up sessions of each role and inspect stored records for any account, party, phone, role or session id; open every back-office and admin page as made-up komy and confirm no individual plan, drawing or picture is listed or opened
Environment: test copy with made-up data
Evidence-owner: tester (building team)

## VER-023 - Text check measured on a fixed test set
Owning-gate: 2
Method: automated run of the NFR-006 test set through the FR-003 check, reporting the share of bad and good texts withheld per language, money texts reported separately; set reviewed by komy before launch (LP-P5) and its medicine and dose texts by the vet or livestock officer later (LC-1)
Environment: test copy with made-up data
Evidence-owner: tester (building team); review by risk-owner

## VER-024 - Wrong-plan reports counted; a harm report pauses new plans and step 2
Owning-gate: 2
Method: automated test with made-up data and a moved clock covering FR-014 oracle items (1) to (11) as in v014, with "the rule checker" replaced by komy's record of what he found against the published sources and "a re-checked version" by a new table version recorded and approved under FR-017; plus: no picture request starts during the pause, a confirm pressed during the pause within the plan's 7 days keeps its step 2 and picture set-aside amounts from that press, past the plan's day 7, and they pay for its step 2 and pictures after the resume, while a confirm pressed during the pause after the 7-day release has the room checks of FR-008 and FR-025 made at that press (Q-171, Q-172; the pause-press cases of the VER-008 and VER-037 7-day fixtures and, after the release, M and L in the held-result fixture below), and remade step 2 plans get new pictures only as FR-023 and FR-025 set out (Q-144); a resume after a value was found wrong in a table a made-up checker has checked is refused until that checker's re-check is recorded (Q-146); plus **the held-result fixture** (Q-171, Q-172, Q-173; made-up, within one month, times in East Africa Time; no table version replaced): Claude cap KES 100, most costs KES 4 for step 1 and KES 6 for step 2, every step 1 costing KES 3 and every step 2 KES 5; picture budget KES 300, per-plan limit KES 30, 3 pictures costing KES 24; on 1 September KES 67 Claude and KES 180 pictures recorded; plan M starts on 1 September at 10:00 (Claude 67 + 0 + 10 = 77, picture 180 + 0 + 30 = 210; Claude recorded 70, set aside 6; pictures set aside 30) and is not confirmed, so by 11:00 on 8 September both its amounts are released (Claude set aside 0, room 30; pictures set aside 0, room 120); K starts on 8 September at 12:00 (Claude 70 + 0 + 10 = 80, picture 210; Claude recorded 73, set aside 6; pictures set aside 30) and L at 12:05 (Claude 73 + 6 + 10 = 89, picture 180 + 30 + 30 = 240; Claude recorded 76, set aside 12; pictures set aside 60); H starts on 9 September at 09:59 (Claude 76 + 12 + 10 = 98, picture 180 + 60 + 30 = 270), and a harm report is recorded at 10:00 while H's step 1 runs: it passes FR-003, costs KES 3 and is held (Claude recorded 79, set aside 18, room 3; pictures recorded 180, set aside 90, room 30), and H's farmer sees only the pause message with his private link; the harm pause runs to 20 September 09:00; **M presses Confirm on 10 September, during the pause and after its release**: the Claude check fails (79 + 18 + 6 = 103), the press is not kept, M sees FR-008's late-confirmer message, nothing is set aside and no picture check is made; K presses Confirm on 11 September, within its 7 days: it sees the pause confirm message and both its amounts are kept from that press; by 13:05 on 15 September L's amounts are released (Claude set aside 12, K's and H's, room 9; pictures set aside 60, room 60) and K's are not; **H's amounts are not released at 10:59 on 16 September**, when 7 days from its start have passed (Q-173); **L presses Confirm on 17 September, during the pause and after its release**: the Claude check passes (79 + 12 + 6 = 97) and KES 6 is set aside from that press (set aside 18, room 3), then the picture check passes (180 + 60 + 30 = 270) and KES 30 is set aside (set aside 90, room 30); L sees the pause confirm message; komy resumes on 20 September at 09:00: H's result is shown, its 7 days now ending on 27 September at 09:00, and K's and L's step 2 texts (KES 5 each) and pictures (KES 24 each) are made from their amounts (Claude recorded 89, set aside 6, H's, room 5; pictures recorded 228, set aside 30, room 42); M presses Confirm on 21 September and the Claude check fails again (89 + 6 + 6 = 101); H confirms on 25 September and its step 2 and pictures are made from its amounts (Claude recorded 94, set aside 0, room 6; pictures recorded 252, set aside 0, room 48); M presses Confirm on 28 September: the Claude check passes (94 + 0 + 6 = 100) and then the picture check, its first, passes (252 + 0 + 30 = 282), and its step 2 and pictures are made (Claude recorded 99, pictures recorded 276, nothing set aside); variant: had H not confirmed by 27 September at 09:00, both its amounts would be released by 10:00 that day (Claude set aside 0, room 11; pictures set aside 0, room 72); at every step Claude recorded cost plus amounts held and set aside is at most 100 and picture recorded cost plus amounts set aside at most 300; plus **the kept-then-noticed fixture** (Q-174; made-up, within one month, times in East Africa Time; the same cap, most costs, actual costs, picture budget, per-plan limit and picture costs as the held-result fixture): on 1 October KES 60 Claude and KES 150 pictures recorded; plan W, a layer plan whose step 1 uses the made-up layer table version L1, starts on 2 October at 10:00 (Claude 60 + 0 + 10 = 70, picture 150 + 0 + 30 = 180; Claude recorded 63, set aside 6; pictures set aside 30), and plan V, a broiler plan that uses no layer table, at 10:30 (Claude 63 + 6 + 10 = 79, picture 150 + 30 + 30 = 210; Claude recorded 66, set aside 12, room 22; pictures set aside 60, room 90); a harm report is recorded on 3 October at 09:00; W and V each press Confirm on 4 October, within their 7 days: each sees the pause confirm message and both their amounts are kept from that press (Q-171); on 6 October komy records that the made-up layer density value in L1 was found wrong: from then W's step 1 shows the "figure since corrected" notice and **W's kept Confirm is withdrawn**, and V's is not; W opens his link on 7 October during the pause: no remake is made and no Confirm can be pressed on the noticed result; W's amounts are not released at 11:00 on 9 October, past his plan's day 7; on 12 October at 09:00 a new layer table version L2 is recorded and approved and komy resumes: V's step 2 (KES 5) and pictures (KES 24) are made from its amounts, and **no step 2 or picture request is made for W** (Claude recorded 71, KES 1 released, set aside 6, W's, room 23; pictures recorded 174, KES 6 released, set aside 30, W's, room 96); W's amounts are now kept until 12 October 09:00 plus 7 days, 19 October at 09:00; W's first counted visit after the resume is on 14 October: his step 1 is remade first under L2, a new request with its own hold, his step 2 amount already counted (71 + 6 + 4 = 81 passes; it costs KES 3: Claude recorded 74, set aside 6, room 20), and he sees the corrected figures with the Confirm choice; no step 2 request is made at that visit; **(a)** W presses Confirm on 16 October: his step 2, carrying the "made under corrected figures" notice, and his pictures are made from his kept amounts (Claude recorded 79, KES 1 released, set aside 0, room 21; pictures recorded 198, KES 6 released, set aside 0, room 102); **(b) variant**: W opens his link on 17 and 18 October without confirming: by 10:00 on 19 October both his amounts are released although he visited (Claude set aside 0, room 26; pictures set aside 0, room 126); W presses Confirm on 20 October, a confirmation after the release: the Claude check passes (74 + 0 + 6 = 80) and KES 6 is set aside, then the picture check, judged once, passes (174 + 0 + 30 = 204) and KES 30 is set aside, and his step 2 and pictures are made from them (Claude recorded 79, pictures recorded 198, nothing set aside); at every step Claude recorded cost plus amounts held and set aside is at most 100 and picture recorded cost plus amounts set aside at most 300
Environment: test copy with made-up data
Evidence-owner: tester (building team)

## VER-025 - More birds than fit, water "none" and power "none" fixtures
Owning-gate: 2
Method: automated test over fixtures where land limits (by area, and by one side being too narrow), money limits (including a budget between the low and high ends of the money needed, which gets the birds the money covers at the high end, Q-149), both limit, water is "none" and power is "none", for each bird type and a mix, comparing bird numbers, "about X more" figures (land as land area including the other places, or the side needed; money as a range in KES) and storage amounts with the table outputs; in mixed fixtures every type cut by the same largest fitting share, rounded down, and a mix whose cut would put a type below its smallest house handled by FR-019 (Q-142); the 20-bird floor (review F-070): 25 kienyeji with 60 per cent fitting, and 200 layers with 25 kienyeji with 60 per cent fitting, each handled by FR-019 for the number asked, never a plan for 15 kienyeji, and no fixture's plan below 20 birds of a type; product-owner inspection of the messages
Environment: test copy with made-up data
Evidence-owner: tester (building team); inspection by product-owner

## VER-026 - County note on every result and no siting distance
Owning-gate: 2
Method: automated test over the made-up fixture set: every step 1 result and step 2 plan, on screen and printed, shows the approved county note in English and Swahili and no siting distance; a stand-in AI returning a siting distance is withheld
Environment: test copy with made-up data
Evidence-owner: tester (building team)

## VER-027 - The four extra answers follow the tables for each bird type
Owning-gate: 2
Method: automated test over fixtures covering every offered choice of flock start (layers and kienyeji; broilers always day-old, Q-141), warmth, ground and experience for each bird type, including each "not sure" and day-old chicks with power "none", comparing numbers with the table outputs and checking experience changes no number; product-owner inspection for no foundation or raised-floor design and no warmth method the tables do not name
Environment: test copy with made-up data
Evidence-owner: tester (building team); inspection by product-owner

## VER-028 - Every launch precondition is recorded before the planner goes public
Owning-gate: 2
Method: inspection before the planner is first reachable by the public in production: a dated record exists for each of LP-P3 to LP-P10 (translator's texts; the lawyer's checks including the money warning, the notice's picture-company line and the written view on the picture transfer; komy's test-set review; the platform's LP-1 to LP-11; LP-P7's Anthropic terms, keeping record and transfer check as in v014; LP-P8: komy's formal acceptance of RISK-017 recorded by the lead with `pex.sh risk accept`, its accepted wording matching the current wording, which includes sending against the lawyer's advice (Q-152), the lawyer's written view on the sending recorded whatever it concludes (the inspection checks that it exists and is recorded, not that it is favourable: under Q-152 a view against the sending does not stop launch or sending; a view requested but not given does not count), and komy's date for the picture company's full steps, no later than 3 months after launch (Q-153); LP-P9's table records; LP-P10's latest read-through record with about 5 farmers, the made-up plan and the made-up "not enough" plan shown, and what each understood (Q-155), with, where an earlier read-through showed misreading, the changed wording and a later read-through in which most farmers read both plans as intended, its plans carrying the wording used at launch (Q-158)); the production configuration uses only table versions with komy's record; the dated record of the first real sending to the picture company from any copy, if it came before launch (Q-157); on the deadline (komy's date, or 3 months after the earlier of launch and the first real sending if that is earlier), a check that the picture company's keeping terms, accepted terms and a written check by the Kenyan lawyer finding the exception adequate for the sending are all recorded, or else that no picture request reaches the company from any copy from the deadline until they are; a lawyer's check finding the exception not adequate, or giving no finding, does not count (Q-153, Q-157, Q-159)
Environment: not applicable: review of launch records and the production configuration description (no farmer data)
Evidence-owner: sponsor; data-owner for LP-P7 and LP-P8

## VER-029 - A table version is used only with komy's recorded sources and approval
Owning-gate: 2
Method: automated test on a test copy for a bird table, a price table and a materials table: a changed made-up version without komy's record is never used; with the record it is used; every result records the versions it used; for a table marked as checked by a made-up checker, a changed version without the checker's re-check is never used; the materials label and the estimate line come off as FR-017's oracle says (Q-146); plus inspection of the production table records after each change (FR-017)
Environment: test copy with made-up data; review of the production table records (no farmer data)
Evidence-owner: tester (building team) for the automated test; product-owner for the inspection

## VER-030 - Daily limits and their message
Owning-gate: 2
Method: as v014: the 6th new plan from one address in one process gets the message; failed starts count toward 60 and not toward 5; the 61st of the Kenya day gets the message across processes and restarts; confirming, step 2 and pictures are never refused; reset at midnight East Africa Time; product-owner inspection of the approved wording
Environment: test copy with made-up data
Evidence-owner: tester (building team); inspection by product-owner

## VER-031 - Far-too-small plans carry the top line and are drawn for the birds asked
Owning-gate: 2
Method: automated test over fixtures with land too small, money too small and both, for each bird type and a mix, in metres and feet: step 1 states it and offers step 2; the top line appears first on every step 1 and step 2 page and printed form in the page's language; X equals the tables' output in the right unit, money X as a range in KES, money judged "too small" at the high end of the money needed (Q-149); the drawing and money are for the birds asked; the drawing marks the farmer's land outline with the houses running past it; the approved line "This drawing is for the birds you asked for. It does not fit your land." is on the drawing of each land-short fixture, shown and printed, and "These costs are for the birds you asked for. Your money does not cover them." at the top of the money section of each money-short fixture (Q-156); a mix whose same-share cut would put a type below its smallest house or below 20 birds, and a single type where fewer than 20 birds fit, are handled here; product-owner inspection of sample pages
Environment: test copy with made-up data
Evidence-owner: tester (building team); inspection by product-owner

## VER-032 - Money figures are dated ranges, old ones flagged, warning present
Owning-gate: 2
Method: automated test with made-up tables holding values checked in different months, a value with no recorded source, a made-up loss fixture and a moved clock: every money figure is a range in KES with its month, apart from the typed budget and "up to about KES N more"; on step 1 the "not enough" top line's money range carries no month and no flag, and the same range in the budget check carries both (Q-182, Q-183); on a confirmed money-short step 2 fixture, on every page shown and printed, the top line's money range carries "Last checked in [month]" next to it, with the old-figure flag when its values are more than 6 whole months old and none when they are newer (one fixture of each; Q-183); exactly the ranges more than 6 whole months old are flagged, the step 1 top-line money range counted once, through its flag in the budget check; on an old money-short step 1 fixture, shown and printed, the budget check's range carries its month and the old-figure flag and the top-line range carries neither (Q-183); every feed price names its bag size; a figure with no recorded source, and every derived figure needing it, shows the no-figure line and no number; every three-case figure shows bad, typical and good cases equal to the three-case rule applied to the table values (Q-148), and no case value appears on its own; "about X more" for money, the payback line and the restock line each show one range whose ends equal the good-case and bad-case values, and nothing else shows a two-ended range in place of three cases ("How money ranges are built"); the "You could lose money" line appears beside each case of profit per month (or of a way's profit) that goes below zero; for a made-up setup fixture the setup-not-yet-back line, and no loss line, appears beside each first-year case below zero; for a made-up no-payback fixture (monthly profit zero or more in every case, bad case not paying back within 36 months) the setup-loss line appears beside the bad-case first-year figure and beside the payback line, and the setup-not-yet-back line beside the typical and good first-year cases only, never beside a case that does not pay back within 36 months; for a made-up late-payback fixture the payback range's ends equal the month-by-month count through the flock cycle (Q-160) and the bad case shows the setup-loss line; for the made-up dip fixture and ready-to-lay gap fixture the payback range's ends are the back-to-stay months, the dip sentence's month is the earliest first-reach month of the cases that dip, the dip sentence follows the back-to-stay months and names the case that dips when only one does (good in the dip fixture, bad in the ready-to-lay gap fixture; Q-165 (a)), the ready-to-lay gap fixture's bad case shows "not within 3 years" with the setup-loss line and never the setup-not-yet-back line, and each restock line is one range in KES with its month last checked (Q-162, Q-163; review requirements-019 F-079); for a made-up kienyeji fixture every cycle value borrowed from layers is recorded as low confidence and the borrowed-from-layers line appears (Q-161); a made-up spent-hen price last checked more than 6 whole months before is flagged; the money warning appears word for word with the oldest month; plus inspection of the lawyer's check of the money warning (LP-P4)
Environment: test copy with made-up data; document review
Evidence-owner: tester (building team); inspection by product-owner

## VER-033 - Rent, lease and own-land comparison
Owning-gate: 2
Method: automated test over confirmed fixtures, a made-up loss fixture among them: the three ways appear with setup, monthly and profit as bad, typical and good cases equal to the table values combined by the three-case rule and their months (Q-148); a way whose source is missing (for example no ready-built rent) shows the no-figure line for that figure and for its running cost and profit, and no number for them; the "You could lose money" line appears beside each case of a way's profit that goes below zero; each way's profit is per month, its label says setup is not taken away, and in a mixed fixture it is the whole-plan total; for the made-up comparison fixture (build way with profit per month above zero in every case, its setup not back to stay within 36 months in the bad case, counted from the arrival of the first birds month by month through the flock cycle, Q-160, Q-162) no loss line and the setup-loss line appear beside the build way's bad case only; no Ghanaian figure appears
Environment: test copy with made-up data
Evidence-owner: tester (building team)

## VER-034 - Our drawing matches the tables and gives no structural figure
Owning-gate: 2
Method: automated test over confirmed fixtures (single types, mixes, far too small, and a large-flock fixture of made-up 5,000 layers whose made-up largest layer house holds fewer): every size on the drawing equals the table outputs; one house or walled section per type, except the large-flock type, which has several houses, none larger than the largest allowed size, together holding all its birds (Q-154); the farmer's land outline marked with his length and width, the houses shown running past it and the approved drawing line present for a land-short far-too-small fixture (Q-156); parts named in the page's language; no beam or post size, post spacing, foundation depth or roof strength; the build-from line, the warning, the structure note and the county note present; product-owner inspection of the printed drawing
Environment: test copy with made-up data
Evidence-owner: tester (building team); inspection by product-owner

## VER-035 - AI pictures: at most 3, step 2 only, each with the illustration-only line
Owning-gate: 2
Method: automated test with a picture stand-in: no request for step 1, an unconfirmed plan, during a harm pause, or while a made-up Q-153 picture stop is set (step 2 then shows our drawing and the fixed "use the measured drawing" line, and pictures of plans started before the stop are retried only after the stop ends; a plan started during the stop sets aside no picture money and makes no picture request, also after the stop ends; review F-071); at most 3 pictures shown per plan, and no picture request beyond what the plan's set-aside rest (or, for a remade step 2, that rest plus the free room) covers; each shown picture carries the approved line in the page's language; counts of pictures requested, made and not made equal the stand-in's results and hold nothing about any farmer; deleting the plan removes its pictures; a failing or silent stand-in never delays or withholds step 2, the fixed "use the measured drawing" line shows in place of each missing picture, and a missing picture is retried only at a later counted visit, once per visit, outside a harm pause, while the set-aside rest covers it; a remade step 2 with changed house details has its old pictures removed and gets new ones only when the set-aside rest plus the free room covers them, and one with unchanged house details makes no picture request and keeps its pictures (FR-023, Q-144)
Environment: test copy with made-up data
Evidence-owner: tester (building team)

## VER-036 - Picture requests hold only the allowed fields and go only to the chosen company
Owning-gate: 2
Method: automated test recording every request at the picture stand-in over the fixture set: only house sizes, bird type, number of birds, part names, county and the planner's fixed instructions; never a budget, link, address, other answer or money figure; plus a browser test recording every outbound request the farmer's browser makes while opening each planner page of each confirmed fixture (step 1, step 2, each picture, the drawing, the printable form): none goes to the picture company's addresses or any other outside AI service, and every picture is loaded from the platform (FR-024); plus inspection that the configured picture service is the one komy chose and no other
Environment: test copy with made-up data
Evidence-owner: tester (building team); inspection by data-owner

## VER-037 - Picture budget is passed only by pictures already running and confirmed plans keep their pictures
Owning-gate: 2
Method: automated test with a lowered made-up picture budget and per-plan limit and a moved clock: start plans until new ones pause, checking after each request that recorded picture cost plus set-aside amounts is at most the budget; make step 1 starts fail and check their set-aside is released at once; confirm waiting plans while new plans are paused and check their pictures are made from their set-aside amounts; run **the 7-day fixture** (Q-169, Q-170, Q-171; made-up, within one month, times in East Africa Time): budget KES 300, per-plan limit KES 30, KES 180 recorded on 1 March; plans A, B, C and D start on 2 March at 10:00 (set aside 120, total 300), and a fifth plan at 11:00 gets the pause message (180 + 120 + 30 = 330), which does not say "until the next month"; A confirms on 4 March and its 3 pictures cost KES 24 (recorded 204, set aside 90, room 6, still paused); B is opened with "Open my plan" on 5 and 8 March without confirming; a made-up harm pause runs from 6 March to 10 March 09:00; **D presses Confirm on 7 March, during the harm pause** (Q-171): D sees the fixed message, no request is made, and D's KES 30 is kept from that press; by 11:00 on 9 March the set-asides of B and C are released (set aside 30, D's only, room 66) although B was opened and the harm pause is on, and D's is not released; after the resume D's step 2 is made and its 3 pictures, costing KES 24, are made from its KES 30 (recorded 228, KES 6 released, set aside 0, room 72); after the harm pause ends, plan F starts (set aside 30, room 42); B confirms on 11 March: the room check passes (228 + 30 + 30 = 288), KES 30 is set aside and B's 3 pictures, costing KES 24, are made (recorded 252, KES 6 released, set aside 30, room 18); C confirms on 12 March: the room check fails (252 + 30 + 30 = 312), C's step 2 shows our drawing and the fixed "use the measured drawing" line, and no picture request is made for C then or at C's visit on 13 March; at every step recorded cost plus amounts set aside is at most 300; check unused amounts are released when step 2 is shown; cross a month change and check carry-over; check no plan shows more than 3 pictures; run the picture side of the held-result fixture of VER-024 (a held step 1 result's set-aside kept until 7 days after the resume, Q-173; a press during a harm pause after the release, Q-171) and the picture side of the kept-then-noticed fixture of VER-024 (a withdrawn Confirm's picture set-aside kept until 7 days after the resume, Q-174); with a made-up picture stop set and the picture budget full, check a new plan still starts, sets aside nothing for pictures and never gets pictures, while plans started before the stop keep their set-aside amounts (FR-025, review F-071); with made-up picture costs above their picture holds while the free room is too small (Q-216), check recorded cost plus set-aside amounts passes the budget only by those pictures' cost above their picture holds, the pass is recorded and alerts komy, and from then no picture request starts (a confirmed plan's first picture, a retry, a remade step 2's picture) and a new step 1 gets the pause message, until a release brings recorded cost plus set-aside amounts back within the budget, and separately until the month changes; in that state, check that a remade step 2 with changed house details removes the old pictures and shows the fixed line, and that a confirmed plan blocked in that state is shown step 2 at once with the exact drawing and the "could not be made now" line and gets its pictures with no visit once a release brings the total back within the budget, and separately at the month change (Q-217; review requirements-035 F-110); run **the heavier-picture fixture** (review requirements-035 F-108, F-109; made-up, requests made one after another, free room ample): per-plan set-aside KES 30, picture hold KES 10; pictures 1 and 2 are made and cost KES 14 each, and picture 3 is not started because its KES 10 hold does not fit in what is left: check KES 28 is recorded, each KES 4 above the hold is taken from the plan's set-aside rest, leaving KES 2, and no request for picture 3 is made from that rest, that the KES 2 is released at once, that step 2 shows the "could not be made now" line, and that at the next counted visit picture 3 is requested from the month's free room, and with the free room made smaller than a hold, not requested (Q-218); with an automatic attempt made to fail, check the picture is then retried at counted visits, and that a plan whose rest was released under Q-222 gets no automatic attempt (analyst readings, FR-025); check by inspection of the money settings that the per-plan limit komy confirmed is at least 3 times the picture hold he confirmed with it (Q-220); show a first step 2 with all 3 pictures (rest released), remake step 2 with changed house details, make one new picture fail, and check the "could not be made now" line is shown and the picture is requested again at the next counted visit when the free room covers a hold, and not when it is made smaller than a hold (Q-221); with made-up costs leaving a plan's rest at KES 2, below a KES 6 hold, when a new picture of its remade step 2 has failed, check the KES 2 is released to the month at once, the line is shown, and the picture is requested at the next counted visit from the free room only when the free room covers a hold; check that what is left of a hold taken from the free room goes back to the free room, and of one taken from the rest goes back to the rest; with a made-up failed request that the stand-in bills, check its charge is recorded as its real cost and settled like any picture (Q-222; review requirements-038 F-117, F-118) (review requirements-036 F-112, F-113, F-114)
Environment: test copy with made-up data
Evidence-owner: tester (building team)

## VER-038 - Nothing real reaches the picture company from the hosted test copy before LP-P8
Owning-gate: 2
Method: on the hosted test copy before LP-P8's records exist (komy's acceptance of RISK-017 and the lawyer's written view, whatever it concludes, Q-152): a visitor-style confirmed plan makes no request to the picture company, checked at the copy's outbound record or picture stand-in; a tester's made-up fixture may; a requested but not yet given lawyer's view keeps the rule in force; inspection of the copy's settings for the picture service; repeated after each deploy to that copy until the records exist; once they exist, the date of the first visitor request reaching the picture company from this copy is recorded (Q-157); from the deadline (komy's date, or 3 months after the earlier of launch and that first real sending if that is earlier), the same outbound check on this copy if the three privacy steps are not all done, the exception counting only with the lawyer's written finding that it is adequate (Q-153, Q-157, Q-159)
Environment: hosted test copy with made-up data only from the tester
Evidence-owner: tester (building team); inspection by data-owner

## VER-039 - Share of real Claude replies refused, measured before launch
Owning-gate: 2
Method: before the planner goes public (LP-P5), and again after any change to the check, the AI instructions or the slot list made before launch: the planner's real Claude requests are made for every made-up fixture of VER-002 (step 1) and VER-005 (step 2), in English and in Swahili, and each reply goes through the FR-003 check; the report gives, per language and per step, the number of replies and the share refused, with each refused reply's reason, one category for each FR-003 refusal rule: layout; a slot not on the slot list; a number outside a slot; an ordinal, split into (a) not next to an approved time word and not in a listed phrase or step opener, (b) carrying an amount or a count (Q-199), (c) a timing in a sentence with a health, money or restocking trigger word or a money slot (Q-200, Q-204, Q-206), (d) a laying-end timing (Q-205), (e) any timing while that language's trigger list lacks an approved entry in one of its four groups (Q-207); an entry of a reviewed list broken across a line (Q-202); a promise of profit, income or price, including one next to a safe phrase; a single money figure or lone case value; a payback, dip, restock, profit-start or laying-period claim; structural detail; siting distance; warmth method; medicine, vaccine product, dose, schedule or diagnosis; a banned payment or messaging-app term; for each refusal under (a), the report names the ordinal and the word or phrase next to it that a time-word or ordinal-phrase entry would have let through, so that komy can see which entries would help (review requirements-029 F-095). The report also counts, per language and step, the shown replies that hold an ordinal timing next to an approved time word, naming each one's ordinal and time word and saying whether it matches the tables' timing for the event the sentence names (sale, first eggs, arrival) in that fixture, or "no matching table timing" where the tables give none, and marking each one whose sentence the tester reads as about health, money or the end of laying although no listed word caught it, with the words a trigger entry could catch, so that komy can see the list's gaps (review requirements-029 F-094; review requirements-030 F-100; Q-208; RISK-003). That marking is the tester's reading for komy, not a pass mark. Only the rule, the matched words and the counts are recorded, never the reply text. Each fixture is sent once per language and step, and the fixtures are those of VER-002 and VER-005, chosen for money edge cases rather than typical requests, so the shares are an early indication on a small sample, not the real share farmers will meet (review requirements-029 F-096). The report is given to komy, who records that he has seen it, dated (Q-186, "Yes, test before launch"). No pass mark is set (Q-186 sets none, and Q-203 "No target" confirms it); komy decides from the report whether launch goes ahead (analyst reading). No refused reply is shown to anyone as a plan
Environment: a test copy with made-up farms only, connected to Anthropic's Claude (CON-003, CON-004); no farmer data
Evidence-owner: tester (building team); report to product-owner and risk-owner

## Open questions
Proposed in this rework, ranked by how much later work each answer
unblocks. The lead records them as Q- rows through `pex.sh` and asks komy.
Resolution owner for each: the lead. Recorded open questions not repeated
here: Q-014, Q-018, Q-025, Q-026, Q-027 (non-blocking), Q-062 (Gate 3).
Q-111 to Q-114 (the v014 FR-009 wordings, recorded from PQ-111 to PQ-115)
are answered: Q-111's message shape (a heading line, one line per wrong
answer, the number not repeated) still holds in FR-009; Q-112 (band
removed) and Q-113 ("Budget: choose one of the listed budgets.") lapse
with the bands, an old band value now being named under FR-009 (d); Q-114
(land-size line) lapses with the land refusal.

### Proposed in the twenty-sixth pass (since answered as Q-220; kept for the record)
Answered by komy on 2026-12-21 (MANIFEST.md Questions): Q-220 (a), "Re-confirm KES 20 (Recommended)" (user-turn:2026-12-21). The question komy saw, as the lead put it, named the amount: "Each plan keeps KES 20 aside for its 3 pictures", and the option read "When you confirm the per-picture amount, you also confirm the KES 20, raised if needed so 3 pictures always fit. If raised, fewer plans fit in KES 10,000 a month." The PQ text below is kept as proposed (review requirements-037 F-116).

### PQ-220 - Must each plan's picture money always cover 3 pictures?
Class: blocking. Gate: 2. Answer owner: sponsor (komy). Due: before the requirements freeze of this reopen.
Question (plain words): Each plan keeps a fixed amount for its pictures (the per-plan limit), and each picture holds a fixed amount when it starts (the picture hold, which you confirm after SPIKE-012 as its highest measured cost plus 10 per cent, Q-219). Nothing yet says the plan's amount covers 3 holds. If it does not, the third picture can never start even though the pictures were not dearer than expected: for example a KES 25 limit and a KES 10 hold, two pictures costing KES 8 each, KES 9 left, too little for the third hold. That KES 9 would stay held until the plan is deleted, and the farmer would be told the picture will be tried again when it never can. What should the rule be?
Why it matters: FR-023 and FR-025 promise up to 3 pictures, and the builders must not choose how the two amounts relate (review requirements-036 F-112).
Example answers: (a) the per-plan limit is always at least 3 picture holds: when you confirm the hold after SPIKE-012 you also confirm the limit again, raised if needed, which means fewer plans fit in the monthly picture budget; (b) keep the two amounts apart and widen your Q-218 answer: whenever what is left cannot cover a hold, for any reason, it is released and the missing picture is tried from the month's free room; (c) fewer pictures: a plan gets only as many pictures as whole holds fit in its limit, and step 2 shows those without a "could not be made now" line for the rest.
Recommended: (a). Every plan can then always pay for its 3 pictures, no money is stuck, and the line the farmer sees stays true; the cost is a larger amount kept per plan, which you see and confirm at the same moment as the hold.

### Proposed in the twenty-fifth pass (since answered as Q-217 to Q-219; kept for the record)
Review requirements-035 F-108 to F-110, after komy's answer Q-216 (A). Answered by komy on 2026-12-21 (MANIFEST.md Questions; the lead recorded them with reworded options, and the answers as recorded are written in): Q-217 (A), "Retry later (Recommended)"; Q-218 (A), "Use month's spare (Recommended)"; Q-219, "I confirm it" (all user-turn:2026-12-21). The picture model has no fixed cost per picture, so a picture can cost more than the amount held for it.

### PQ-217 - What a farmer who confirmed in time sees while pictures are stopped because the month is over its picture budget
Class: blocking. Gate: 2. Answer owner: product-owner (komy). Due: before the requirements freeze of this reopen.
Question (plain words): You chose that when pictures already being made push the month over the KES 10,000 picture budget, no new picture starts until the month is back under it or a new month begins (Q-216 (A)). A farmer who confirmed his plan in time can be caught by that stop. What should he see, and does he get his pictures later?
Why it matters: FR-023, FR-025, NFR-007 and VER-037 cannot say what this farmer sees, or whether he gets pictures later, until you choose. The builders must not choose for you (review requirements-035 F-110).
Example answers: (a) step 2 shows at once with our drawing, without the stopped pictures, and with the line we already use, "The pictures could not be made now; use the measured drawing."; his picture money stays kept for him, and his pictures are tried again at his next visit after the month is back under its budget, just like a picture that failed; (b) step 2 shows at once with our drawing and the "use the measured drawing" line, his picture money is let go, and he never gets AI pictures, like a farmer who confirmed late when there was no room; (c) step 2 waits, showing "being made", until pictures can be made again, which may take days.
Recommended: (a). It keeps the promise that farmers who confirm in time get their pictures, it uses a line and a retry rule that already exist, and the stop still holds because nothing starts until the month is back under its budget. With (b) the promise in NFR-007 changes and RISK-020 would say so; (c) holds back the plan itself, which no other rule does.

### PQ-218 - A plan whose own pictures cost more than expected, so its picture money left is too little for its missing picture
Class: blocking. Gate: 2. Answer owner: product-owner (komy); sponsor (komy) for the use of the month's free room. Due: before the requirements freeze of this reopen.
Question (plain words): Each plan keeps picture money for its 3 pictures. Because a picture can now cost more than the amount held for it, the first pictures can use up so much that too little is left for a missing picture to try again (for example KES 30 kept, two pictures cost KES 14 each, KES 2 left, the third failed). Today the KES 2 would stay held until the plan is deleted, and the farmer's line promises a retry that can never start. What should happen?
Why it matters: Leftover amounts held by such plans add up and can pause new plans, and the farmer would be told something untrue. The builders must not choose this (review requirements-035 F-109).
Example answers: (a) the leftover is let go at once, and the missing picture is tried again at his next visits, paid from the month's free picture room whenever there is room for it, as a remade step 2's pictures are; the line "The pictures could not be made now; use the measured drawing." stays true; (b) the leftover is let go at once and the missing picture is never tried again; step 2 keeps a fixed line that promises no retry (new wording for the translator and the lawyer, for example "This picture could not be made; use the measured drawing.").
Recommended: (a). The farmer still gets his picture when the month has room, nothing stays held for nothing, and every retry still passes the budget check.

### PQ-219 - Do you confirm the amount held for each picture?
Class: non-blocking. Gate: 2 (answer needed before design approval). Answer owner: sponsor (komy). Due: before the design is approved.
Question (plain words): When a picture starts, a fixed amount is held for it, the "picture hold". The draft says the designer sets it, like the monthly picture budget. You confirm the per-plan picture limit yourself (Q-135, Q-139). Do you also want to confirm the picture hold?
Why it matters: A larger hold makes it rarer for the budget to be passed but lets each plan's money pay for fewer pictures; a smaller one does the opposite (review requirements-035 F-108).
Example answers: (a) yes, I confirm it at design, as I do the per-plan limit; (b) no, the designer sets it and tells me.
Recommended: (a). It is your money, and the hold and the per-plan limit work together.

### Answered since the first pass of this rework
Proposed as PQ-141 to PQ-146 and recorded by the lead under the same
numbers (MANIFEST.md Questions; every receipt user-turn:2026-12-11, label
shown). Each answer is now written into the requirements named.

| Id | Question (short) | komy's answer | Recommended? | Receipt label | Written into |
| --- | --- | --- | --- | --- | --- |
| Q-141 | Flock start and experience choices for broilers, kienyeji and mixes | Flock start asked per bird type; broilers day-old chicks only; experience: first time, a few home chickens, kept chickens as a business before | yes | Start choices: Per-type start (Recommended) | FR-001, FR-016, VER-001, VER-027 |
| Q-142 | Some but not all birds fit: plan for what fits or for all asked? | Plan for the birds that fit, say why and about how much more the full number would need; in a mix each type cut by the same share | yes | Part fits: Plan for 300 (Recommended) | "How much fits", BR-013, FR-015, FR-019, VER-025, VER-031 |
| Q-143 | What must "enough money" pay for; how is profit shown? | Building, equipment and running costs until first sales; profit per month once producing plus a first-year total; "about X more" as a range | yes | Enough money: Build + run to first sale (Recommended) | "How much fits", BR-010, FR-002, FR-005, FR-019, FR-020, VER-002, VER-005 |
| Q-144 | Pictures on remade plans; failed pictures | New pictures only if house details changed and the picture budget has room, otherwise no pictures; a failed picture never holds up the plan, a line says use the measured drawing | yes | Remakes: New only if house changed (Recommended) | BR-011, FR-014, FR-023, FR-025, VER-024, VER-035, VER-037 |
| Q-145 | Line for non-money numbers not yet checked; materials label | One "not yet checked by a vet or fundi" line on every result, translated and lawyer-checked; materials list says "approximate; confirm with your fundi" | yes | Unchecked: Warning line + fundi note (Recommended) | BR-002, FR-002, FR-005, LP-P3, LP-P4, VER-017 |
| Q-146 | When are the vet and fundi added, and what changes then? | Within 3 months after launch; afterwards changes to a table they checked need their re-check, and the not-yet-checked lines come off | no (recommended: within 6 months) | Checkers by: Within 3 months | "Later checks", BR-002, FR-014, FR-017, VER-016, VER-029 |

### Answered in the third and fourth passes
Proposed as PQ-148 to PQ-156 and recorded by the lead under the same
numbers (MANIFEST.md Questions; every receipt user-turn:2026-12-11, label
shown). Each answer is now written into the requirements named; no
requirement depends on them any longer as open questions.

| Id | Question (short) | komy's answer | Recommended? | Receipt label | Written into |
| --- | --- | --- | --- | --- | --- |
| Q-148 | How are the money ranges worked out? | Bad, typical and good cases; the bad case uses high costs, low prices and poor results so it can show a loss, with a "You could lose money" line | yes | Money cases: Bad / typical / good (Recommended) | "How money ranges are built", "Kinds of number", BR-010, FR-002, FR-003, FR-005, FR-020, FR-021, RISK-016, VER-002, VER-005, VER-017, VER-032, VER-033 |
| Q-149 | Is the money enough between the low and high cost? | Judged at the high end: enough only if the budget covers the high end; otherwise plan for the birds the money covers at high prices | yes | Enough when: Judge at high cost (Recommended) | "How much fits", BR-010, BR-013, FR-002, FR-015, FR-019, RISK-016, RISK-019, VER-002, VER-025, VER-031 |
| Q-150 | First-year figure after setup? Show payback? | Yes: first-year figure after setup costs, plus when the setup money comes back as a range of months or "not within 3 years" | yes | Payback: Yes, show payback (Recommended) | "How money ranges are built", BR-010, FR-002, FR-005, FR-020, RISK-016, VER-002, VER-005 |
| Q-151 | Which number when sources disagree? | Money and bird results range over all sources; birds per square metre, warmth and air use the safer number; seller-only or excerpt-only figures only if komy writes down why; each value records source and trust | yes | Conflicts: Safer number (Recommended) | "Kinds of number", BR-002, FR-017, RISK-002, RISK-013, RISK-016, VER-016 |
| Q-152 | What if the Kenyan lawyer advises against sending to the picture company? | **Send anyway**: details go to the picture company even if the lawyer advises against it; komy was told this is a serious legal risk | **no** (recommended: no AI pictures, our drawing only, until the terms and exception are in place) | Lawyer says no: Send anyway | "The picture company's copy", "Where planner data may sit", BR-009, BR-012, FR-026, LP-P4, LP-P8, RISK-017, VER-028, VER-038; "Approval preconditions" point 5 |
| Q-153 | Latest date for the picture company's privacy steps; what if missed? | No later than 3 months after launch; if not done by then, AI pictures stop until they are | yes | Deadline: 3 months after launch (Recommended) | "The picture company's copy", "Exceptions", BR-012, FR-023, FR-026, LP-P8, RISK-017, VER-028, VER-035, VER-038 |
| Q-154 | Bird number limits; several houses per type? | 20 to 5,000 birds of each type; several houses when one house of the largest allowed size cannot hold them | yes | Bird limits: 20-5,000 per type (Recommended) | "Target process", "Exceptions", "Kinds of number", BR-014, FR-001, FR-009, FR-022, RISK-020, VER-001, VER-009, VER-034 |
| Q-155 | Farmer read-through before launch? | Yes: about 5 farmers see a made-up plan and a not-enough plan; what they understood is recorded; a launch condition (LP-P10); it tests A-004 and A-006 | yes | Farmer test: Yes, before launch (Recommended) | LP-P10, BR-009, BR-010, BR-013, FR-019, FR-020, RISK-016, RISK-019, VER-028 |
| Q-156 | What are the "strong warnings" on a not-enough plan? | Two fixed lines: on the drawing "This drawing is for the birds you asked for. It does not fit your land."; on the money "These costs are for the birds you asked for. Your money does not cover them."; plus the top line and the standard warnings | yes | Warnings: Two fixed lines (Recommended) | BR-013, FR-019, FR-022, RISK-019, VER-017, VER-031, VER-034 |

### Answered in the fifth pass
Recorded by the lead (MANIFEST.md Questions; every receipt
user-turn:2026-12-11, label shown). Each answer is now written into the
requirements named. No question proposed by the analyst is open, and no
new question is proposed in this pass: the points of review
requirements-016 F-067, F-069, F-070 and F-071 are settled as analyst
readings for komy to confirm at approval ("Notes for the lead", readings
30 to 37).

| Id | Question (short) | komy's answer | Recommended? | Receipt label | Written into |
| --- | --- | --- | --- | --- | --- |
| Q-147 | The 3 months pass without a vet or fundi in place | Keep running with the not-yet-checked lines; komy records why it is late and sets a new date at most 3 months later | yes | No checker: Keep running, new date (Recommended) | "Later checks", BR-002, FR-017, VER-016 |
| Q-157 | Does the 3-month privacy limit count from launch or from the first real sending? | Whichever comes first: launch or the first real sending | yes | Count from: Whichever comes first (Recommended) | "How Q-140, Q-152 and Q-153 fit together", "Where planner data may sit", "Exceptions", LP-P8, BR-012, FR-023, FR-026, RISK-017, VER-028, VER-038 |
| Q-158 | Farmers misread the plans in the read-through | Change the wording and show it to farmers again before launch | yes | Misread: Fix and re-test (Recommended) | LP-P10, BR-009, RISK-016, RISK-019, VER-028 |
| Q-159 | Does the lawyer-checked exception step count as done only if the lawyer's written check finds it adequate? (proposed by the lead from review F-068, blocking) | Yes: only if the lawyer's written check finds it adequate; otherwise AI pictures stay stopped after the 3-month limit | yes | Lawyer check: Only if lawyer finds it OK (Recommended) | "How Q-140, Q-152 and Q-153 fit together", "Where planner data may sit", "Exceptions", LP-P8, BR-012, FR-023, RISK-017, VER-028, VER-038 |

### Answered in the seventh pass
Proposed by the lead from review requirements-018 F-077 and recorded as
Q-160 (MANIFEST.md Questions, blocking, receipt user-turn:2026-12-11,
label shown). Its answer is now written into the requirements named.

| Id | Question (short) | komy's answer | Recommended? | Receipt label | Written into |
| --- | --- | --- | --- | --- | --- |
| Q-160 | Over the 3-year money view, what happens to layers when they stop laying? | At about 18 months the spent hens are sold, their income counted, and a new flock is reared, about 5 months with no eggs, new chick and feed costs counted | yes | Layer cycle: Sell spent hens, new flock (Recommended) | "How money ranges are built" ("The flock cycle"), "The first-year figure and when the setup money comes back", "Kinds of number", BR-010, FR-002, FR-003, FR-005, FR-020, FR-021, NFR-006, RISK-016, VER-002, VER-005, VER-032, VER-033 |

### Answered in the eighth pass
Proposed as PQ-161 in the seventh pass and recorded by the lead as Q-161
(MANIFEST.md Questions, blocking, receipt user-turn:2026-12-11, label
shown). Its answer is now written into the requirements named; no
requirement depends on it any longer as an open question.

| Id | Question (short) | komy's answer | Recommended? | Receipt label | Written into |
| --- | --- | --- | --- | --- | --- |
| Q-161 | How are improved kienyeji treated over the 3-year money view when no source gives laying length or old-hen price? | Like layers: kienyeji use the layer cycle figures, marked low confidence, until a better source is found | yes | Kienyeji: Like layers, marked low (Recommended) | "How money ranges are built" ("The flock cycle"), "Kinds of number in a plan", "Approval preconditions" point 4, VER-002, VER-005, VER-032; readings (48) and (49) |

### Answered in the ninth pass
Proposed by the lead from review requirements-019 F-079 and recorded as
Q-162 and Q-163 (MANIFEST.md Questions, blocking, receipts
user-turn:2026-12-11, labels shown). Their answers are now written into
the requirements named; no requirement depends on them any longer as open
questions.

| Id | Question (short) | komy's answer | Recommended? | Receipt label | Written into |
| --- | --- | --- | --- | --- | --- |
| Q-162 | When does setup money count as come back when the running total dips during rearing gaps? | From the month it stays at or above the setup cost through month 36; if it comes back and then dips, the plan says so plainly | yes | Payback: When it stays back (Recommended) | "The first-year figure and when the setup money comes back", "How money ranges are built", "Kinds of number", BR-010, FR-002, FR-003, FR-005, FR-020, FR-021, NFR-006, RISK-016, VER-002, VER-005, VER-032, VER-033; reading (52) |
| Q-163 | Does the plan tell the farmer about the money needed to restock? | Yes: "At about month X you will need about KES A to B for new chicks and feed", a range, not counted in the "enough" check | yes | Restock: Yes, show restock money (Recommended) | "The first-year figure and when the setup money comes back", "How money ranges are built", "Kinds of number", BR-010, FR-002, FR-003, FR-005, FR-020, NFR-006, RISK-016, VER-002, VER-005, VER-032; reading (53) |

### Answered and written in at the eleventh pass (small Gate 2 reopen)
Recorded by the lead (MANIFEST.md Questions, receipts
user-turn:2026-12-11, labels shown). Q-168 had deferred Q-165 (a) to a
later reopen; komy brought it into this one. Their answers are now
written into the requirements named.

| Id | Question (short) | komy's answer | Recommended? | Receipt label | Written into |
| --- | --- | --- | --- | --- | --- |
| Q-165 | Name the dipping case and put the back-to-stay months first; make the restock line a deadline? | Yes to both: name the dipping case and put back-to-stay months first; the restock line reads "By about month X (counted from when your first birds arrive) you will need about KES A to B" | yes | Wording: Yes to both (Recommended) | (a): "The first-year figure and when the setup money comes back", "Kinds of number", BR-010, FR-003, NFR-006, VER-002, VER-005, VER-032; (b): FR-003, NFR-006 (sample text); reading (57) |
| Q-169 | A full picture budget pauses all new plans for about a month because unconfirmed plans hold their picture money | Free after 7 days: release the picture money if the farmer has not confirmed within 7 days; a later confirmation gets pictures only if the budget is free | yes | Budget pause: Free after 7 days (Recommended) | BR-011, FR-023, FR-025, NFR-007, RISK-020, VER-037, "Exceptions"; reading (56) |
| Q-170 | Do the 7 days keep counting in a harm pause; when is room judged for a late confirmation? | Keep counting from the plan's start regardless of a harm pause; room checked once, when the farmer confirms | yes | 7-day rule: Keep counting, judge at confirm (Recommended) | BR-011, FR-023, FR-025, NFR-007, RISK-020, VER-037, "Exceptions"; reading (56) |

### Answered and written in at the twelfth pass (Gate 2 reopen widened)
Recorded by the lead (MANIFEST.md Questions, receipts
user-turn:2026-12-11, labels shown; Invalidations row
2026-12-11T15:08:23Z).

| Id | Question (short) | komy's answer | Recommended? | Receipt label | Written into |
| --- | --- | --- | --- | --- | --- |
| Q-171 | Review F-082: when does a Confirm pressed during a harm pause count for the 7-day picture rule? | Counts when pressed: the picture money is kept from the moment the farmer pressed, and the room check happens then | yes | Pause press: Counts when pressed (Recommended) | FR-014, FR-025, FR-008, BR-006, NFR-005, VER-024, VER-037 (pause-press case), VER-008, "Exceptions"; reading (56) (b) |
| Q-172 | Apply the same 7-day release to the Claude step 2 set-aside? | Yes, same 7 days: an unconfirmed plan's Claude step 2 set-aside is released 7 days after the plan's start, like the picture money | yes | Claude money: Yes, same 7 days (Recommended) | BR-006, FR-008, FR-025, NFR-005, RISK-006, VER-008 (Claude 7-day fixture), VER-024, "Exceptions"; reading (59) |

### Answered and written in at the thirteenth pass
Recorded by the lead (MANIFEST.md Questions, receipt
user-turn:2026-12-11, label shown).

| Id | Question (short) | komy's answer | Recommended? | Receipt label | Written into |
| --- | --- | --- | --- | --- | --- |
| Q-173 | Review F-083: does a held step 1 result (farmer cannot press Confirm during a harm pause) lose its set-asides at day 7? | Keep their money: a held step 1 result keeps both set-asides until the harm pause ends plus 7 days | yes | Held farmer: Keep their money (Recommended) | FR-014, FR-008, FR-025, BR-006, BR-011, NFR-005, NFR-007, VER-024 (held-result fixture), VER-008, VER-037, "Exceptions"; readings (61) and (62) |

### Answered and written in at the fourteenth pass (small Gate 2 reopen of v025)
Recorded by the lead (MANIFEST.md Questions, receipt
user-turn:2026-12-11, label shown; Invalidations row
2026-12-11T17:17:26Z).

| Id | Question (short) | komy's answer | Recommended? | Receipt label | Written into |
| --- | --- | --- | --- | --- | --- |
| Q-174 | Design review F-069: a Confirm kept during a harm pause, when the farmer's step 1 used a table version komy's finding names and must be remade, does the Confirm carry over the remake or must the farmer confirm again? | Confirm again: remake step 1 first, the farmer sees the corrected figures and confirms again; the kept money stays reserved for 7 days after the pause ends, then is released if not confirmed | yes | Kept Confirm: Confirm again (Recommended) | FR-014, FR-008, FR-025, BR-006, BR-011, NFR-005, NFR-007, VER-024 (kept-then-noticed fixture), VER-008, VER-037, "Exceptions"; readings (56) (b), (59) (a), (61), (64) |

### Answered and written in at the fifteenth pass (small Gate 2 reopen of v026)
Recorded by the lead (MANIFEST.md Questions, receipt
user-turn:2026-12-12, label shown; Invalidations row
2026-12-12T18:14:32Z).

| Id | Question (short) | komy's answer | Recommended? | Receipt label | Written into |
| --- | --- | --- | --- | --- | --- |
| Q-180 | FR-003 and NFR-006 allow correct numbers written in words in the AI text, but DEC-033 refuses any number outside a slot: update the wording, packet only SPIKE-010 until then, or change DEC-033? | Update the requirement wording; DEC-033 holds | yes | Update the requirement wording (Recommended) | FR-003, NFR-006, VER-003; reading (65) |
| Q-181 | PQ-181: write komy's 2026-12-12 label-month ruling into the requirements (kienyeji label month 6, the month first sales fall in)? | Yes, write my ruling in | yes | Yes, write my ruling in (Recommended) | "A mixed plan", "The flock cycle"; reading (65) (d) |
| Q-182 | PQ-182: write komy's confirmed end-list readings in (FR-020 top line without a month, the month in the budget check; NFR-002 timing includes cut-plan submits)? | Yes, write them in | yes | Yes, write them in (Recommended) | FR-020, VER-032, NFR-002; reading (65) (e) |
| Q-183 | Review F-085: on step 2 and in print, where does the not-enough box's money range show its month and the old-figure flag, with no budget check there? | Next to the range on step 2: step 1 stays as now; on step 2 and in print the range carries "Last checked in [month]" and the old-figure flag when older than 6 months | yes | Next to the range on step 2 | FR-020, FR-019, VER-032 (sixteenth pass) |
| Q-184 | Review F-086: under no number outside a slot, do ordinals (first, fifth week, kwanza, mwezi wa tano) count as numbers? | Yes: ordinals are refused unless the planner wrote them; idioms such as "mara moja" stay allowed (Q-106) | yes | Yes, count them as numbers | FR-003, NFR-006, VER-003 (sixteenth pass) |
| Q-185 | Review F-087: are ordinals such as first or kwanza refused even when they state no amount or timing (first of all, kwanza safisha banda, first aid)? | Refuse in any sense | yes | Refuse in any sense | FR-003, NFR-006, VER-003 (seventeenth pass); reading (66) (b) |
| Q-186 | Review F-088: add a pre-launch check of the share of real Claude replies refused, or rely on the FR-012 alert only? | Yes, test before launch: real Claude replies for made-up farms, the refused share reported to komy | yes | Yes, test before launch | VER-039 (new), NFR-006, LP-P5 (seventeenth pass); reading (66) (e) |

### Re-answered and written in at the eighteenth pass (Gate 2 reopen of v029)
Recorded by the lead (MANIFEST.md Questions, receipts user-turn:2026-12-18;
Invalidations row 2026-12-18T10:04:08Z). The rows above keep the
2026-12-12 answers as history; these replace them.

| Id | Question (short) | komy's answer (2026-12-18) | Recommended? | Receipt label | Written into |
| --- | --- | --- | --- | --- | --- |
| Q-184 | Under no number outside a slot, do ordinals such as first, fifth week, kwanza, mwezi wa tano count as numbers? | No, allow them: ordinals that give a time or an order outside a slot are no longer refused as numbers; confirmed after being told Claude could then write unchecked timings that farmers would see | not stated in the record | No, allow them + Yes, allow them | FR-003, NFR-006, VER-003, BR-002, "Kinds of number", RISK-003, RISK-012 |
| Q-185 | Are ordinals refused even when they state no amount or timing (first of all, kwanza safisha banda, first aid)? | Allow a reviewed list: ordinals stay refused except inside fixed phrases on a list komy approves one by one, for example "first aid" and "huduma ya kwanza" | yes | Allow a reviewed list (Recommended) | FR-003, NFR-006, VER-003, RISK-012 |

### Proposed in the eighteenth pass (since answered as Q-198 to Q-203; kept for the record)
Recorded by the lead under the same numbers (MANIFEST.md Questions,
receipts user-turn:2026-12-18, label shown) and written in. The text
below is as proposed.

| Id | komy's answer | Recommended? | Receipt label | Written into |
| --- | --- | --- | --- | --- |
| Q-198 | Block unclear: an ordinal passes as a timing only next to a time word komy approves; an ordinal whose sense the words do not show is withheld | yes | Block unclear (Recommended) | FR-003, NFR-006, VER-003, BR-002, "Kinds of number", RISK-003, RISK-012 |
| Q-199 | Yes, keep blocked: ordinals carrying an amount or a count (shares, counts of things, intervals, figures with an ending) stay withheld | yes | Q-199 Yes, keep blocked (Recommended) | FR-003, NFR-006, VER-003, BR-002, "Kinds of number", RISK-003 |
| Q-200 | Yes, keep blocked: ordinal timings about vaccination, medicine or money stay withheld | yes | Q-200 Yes, keep blocked (Recommended) | FR-003, NFR-006, VER-003, BR-002, "Kinds of number", RISK-003 |
| Q-201 | Approve one by one: step openers such as "First," and "Kwanza," pass only as list entries komy approves | yes | Approve one by one (Recommended) | FR-003, NFR-006, VER-003, RISK-012 |
| Q-202 | Yes: the one-line rule applies to the safe-phrase and ordinal-phrase lists too | yes | Q-202 Yes (Recommended) | FR-003, NFR-006, VER-003 |
| Q-203 | No target: keep Q-186, no shown-share target; komy decides from the VER-039 report | yes | No target (Recommended) | RISK-012; reading (67) (e); no node changes |

### PQ-198 - When the words alone do not show whether an ordinal gives a time, which way does the check lean?
Class: blocking. Gate: 2. Answer owner: product-owner (komy). Due: before requirements freeze of this reopen.
Question (plain words): The check reads words, not meaning. "The third week is the busiest" gives a time (allowed now, Q-184); "Do not share it with any third party" does not (refused unless on your list, Q-185); "Add a third drinker" hides a count. Often the same word, "third", is in all three. When the check cannot tell, should it lean to refuse or to let through?
Why it matters: Leaning to refuse keeps your list (Q-185) and the ban on counts meaningful, but some harmless timings are refused until they are added. Leaning to let through refuses fewer plans, but then almost every ordinal passes, your Q-185 list changes nothing in practice, and hidden counts get through. It decides how RISK-003 and RISK-012 move.
Example answers: (a) lean to refuse: an ordinal passes as a timing only when it stands with a time word on a reviewed list you approve (for example week, month, day, batch; wiki, mwezi, siku), everything else needs your Q-185 list; (b) lean to let through: every ordinal word passes except forms named as refused (PQ-199); (c) something else you name.
Recommended: (a). It keeps both of your answers working and stays on the safe side; the VER-039 report then shows whether too many harmless timings are refused, and the time-word list can grow entry by entry, as the allow-list did in T-069.

### PQ-199 - Are ordinals that carry an amount or a count still refused?
Class: blocking. Gate: 2. Answer owner: product-owner (komy). Due: before requirements freeze of this reopen.
Question (plain words): Q-184 lets through ordinals that give a time or an order. Some ordinals give an amount instead: a share ("a third of the floor"), a count of things ("add a second drinker", "build a third house"), how often ("every second day", "kila wiki ya pili"), or a figure with an ending ("the 5th week", "21st day"). Are these still refused?
Why it matters: The planner, not Claude, sets every amount and count (DEC-033, BR-002). If these pass, Claude could add equipment or set feeding or cleaning intervals the tables did not give.
Example answers: (a) yes, all four kinds stay refused; (b) refuse shares, counts of things and intervals, but let "5th week" pass as a timing; (c) let them all pass.
Recommended: (a). A share, a count of things and an interval are amounts; "5th week" is a figure, and Claude writes no figures (DEC-033).

### PQ-200 - Do timings for vaccination, medicine and money stay refused?
Class: blocking. Gate: 2. Answer owner: risk-owner (komy). Due: before requirements freeze of this reopen.
Question (plain words): You allowed ordinal timings knowing Claude could write ones the tables did not give, for example a sale week. Some timings carry more harm: "vaccinate the chicks in the second week", "chanja vifaranga wiki ya pili", "give the dewormer in the third month", or money timings such as "your setup money comes back in the second year" or "you will need new chicks in the fifth month". Today the health rule refuses any vaccine or medicine schedule, and money timings come only from the tables (payback, restock). Should these stay refused even though other ordinal timings now pass?
Why it matters: A wrong vaccination time can harm birds (RISK-007); a wrong payback or restock time can lead a farmer to borrow or spend wrongly (RISK-016, BR-010). If they pass, both risks change and need your acceptance again. Sale and laying timings are not asked again: you chose them in Q-184.
Example answers: (a) yes, health and money timings stay refused, other ordinal timings pass; (b) health timings stay refused, money timings pass; (c) all pass.
Recommended: (a). It keeps the health-tips rule (Q-011, Q-035) and the money rules as they are, and touches only the timings you were asked about.

### PQ-201 - Step openers such as "First," and "Kwanza,": allowed as order, or only through your list?
Class: blocking. Gate: 2. Answer owner: product-owner (komy). Due: before requirements freeze of this reopen.
Question (plain words): Q-184 lets through ordinals that give an order. Q-185 was asked about "first of all" and "Kwanza, safisha banda", and you answered: refused unless on your list. So "First, clean the house", "Secondly, check the water", "Kwanza, safisha banda", "Jambo la kwanza ni usafi", "at first" and "mara ya kwanza" fall under both answers. Which one governs?
Why it matters: These words are common in Claude's step-by-step advice, especially in Swahili, so the choice changes how many plans are refused (RISK-012). They state no amount, so the safety cost is low either way.
Example answers: (a) Q-185 governs: these are refused until you approve each phrase for the list (for example "Kwanza," as an opener); (b) Q-184 governs: step openers pass as order, and only fixed phrases such as "first of all" or "at first" need the list; (c) all of them pass.
Recommended: (a). You answered Q-185 about these exact words, and the list keeps the choice with you, one entry at a time; you can approve the common openers at once if you wish.

### PQ-202 - Should the one-line rule apply to the other reviewed lists too?
Class: non-blocking. Gate: 2. Answer owner: product-owner (komy). Due: before the design for this reopen is frozen.
Question (plain words): For T-069 you chose that an allow-list entry never runs across a line break ("Close the gap"), so a count word cannot hide inside it. The safe-phrase list (T-067) still matches across a line break, and the new ordinal-phrase list (Q-185) has no rule yet. Should both follow the same one-line rule?
Why it matters: Each of these lists takes words out before a search. Across a line break, an entry could swallow a word that should have been caught. The danger is small for safe phrases, which hold their own "no", but one rule for all lists is easier to check.
Example answers: (a) yes, every reviewed list matches within one line only; (b) only the ordinal-phrase list; (c) no change.
Recommended: (a).

### PQ-203 - Is there a target for the share of replies shown?
Class: non-blocking. Gate: 2. Answer owner: product-owner (komy). Due: before the VER-039 report.
Question (plain words): The building team's trials measure "95 of 100 replies shown in time". No requirement sets that share: NFR-002 asks that 95 percent of results and step 2 texts are shown within 60 seconds, which is a timing measure, and VER-039 reports the refused share with no pass mark, because you set none (Q-186). Earlier task specs cited the cost cap (BR-006, NFR-005) for it, which was wrong. Should a share of replies shown become a requirement?
Why it matters: Without a target, the trials' "NO" is a finding for you to weigh, not a failed requirement, and launch rests on your reading of the VER-039 report.
Example answers: (a) no target; keep Q-186 as it is and decide from the report; (b) add a target, for example at least 9 of 10 replies shown per language and step; (c) read NFR-002's 95 percent as counting refused replies as not shown.
Recommended: (a). It matches your Q-186 answer, and a number set now would rest on trials made before the T-067, T-069 and Q-184 changes.

### Proposed in the seventeenth pass (open; for the lead to record and ask)

### PQ-187 - Does RISK-012's likelihood still hold under the number and ordinal rule as it now stands?
Reworded in the nineteenth pass (review requirements-029 F-096): the first wording described "refuse in any sense", which komy replaced on 2026-12-18. The MANIFEST.md Q-187 row still has the old wording; the lead decides whether a fresh question row is needed.
Class: non-blocking. Gate: 2. Answer owner: risk-owner (komy). Due: before launch, when the VER-039 report is in (or at requirements approval if komy prefers to decide now).
Question (plain words): RISK-012 is the risk that the text check refuses so many plans that farmers mostly see "The planner is busy". You accepted it as "medium" likelihood. Claude may still write no number outside a slot (DEC-033). Ordinals now pass only next to a time word you approve, or inside a phrase or step opener you approve; every other ordinal is refused, and both lists start empty (Q-184, Q-185, Q-198 to Q-201). So refusals fall only as far as you add entries. Should RISK-012 stay "medium", be raised now, or be looked at again when the VER-039 report is in?
Why it matters: A changed likelihood changes RISK-012's wording, so your earlier acceptance would no longer cover it and you would accept it again. Leaving it unchanged keeps your acceptance but may understate the risk. The VER-039 report is only an early indication: one real reply per made-up farm, language and step, and those farms were chosen as money edge cases, not typical requests.
Example answers: (a) keep "medium" and look again when the VER-039 report is in; (b) raise it to "high" now and accept it again; (c) keep "medium" with no later look.
Recommended: (a). The report is a small early sign, not the real share, but it is the only evidence before launch, and the FR-012 count and alert keep watching after launch.

### Proposed in the twentieth pass (since answered as Q-206 to Q-208; kept for the record)
Recorded by the lead under the same numbers (MANIFEST.md Questions) and
written into FR-003, NFR-006, VER-003, VER-039, RISK-003, BR-002,
"Kinds of number" and "Approval preconditions" points 4 and 5. The text
below is as proposed.

| Id | komy's answer | Recommended? | Receipt label | Written into |
| --- | --- | --- | --- | --- |
| Q-206 | Yes, any price: a sentence holding any money slot counts as a money sentence | yes | Yes, any price (Recommended) | FR-003, NFR-006, VER-003, VER-039, RISK-003 |
| Q-207 | As recommended: sentence ends, line break as a space, whole words in any case, word-part entries for Swahili, list starts empty, no time word works until the list has an approved word in all four groups for that language | yes | Q-207 As recommended | FR-003, NFR-006, VER-003, VER-039, RISK-003 |
| Q-208 | Accept and grow list: timings worded without a listed word pass; stated plainly, flagged in VER-039, list grown entry by entry | yes | Accept and grow list (Recommended) | FR-003, VER-003, VER-039, RISK-003, point 5 |

### PQ-207 - How the word list matches, and when time words start working
Class: blocking. Gate: 2. Answer owner: risk-owner (komy). Due: before requirements freeze of this reopen.
Question (plain words): You chose a word list you approve to spot health, money, restocking and laying-end sentences (Q-204, Q-205). Three things about how it works are still open. (1) Where a sentence ends. (2) How a listed word is found: Swahili adds pieces to the front of verbs ("kutaga", "wachanje"), so a whole-word entry "taga hadi" misses "kutaga hadi", while matching inside any word would make "KES" catch "takes". (3) Whether time words can work before this list has entries: the time-word list and this list both start empty, and if you approve "week" first, "Vaccinate the chicks in the second week" would pass.
Why it matters: Each choice moves the line between health or money timings leaking to farmers (RISK-007, RISK-016) and harmless plans being refused (RISK-012). The builders should not choose it for you.
Example answers: (a) a sentence ends at a full stop, question mark or exclamation mark, or a blank line, and a single line break counts as a space, so a split phrase is still found; short forms you approve ("e.g.", "k.m.") do not end a sentence; entries match whole words, upper and lower case alike, and an entry you mark as a word part ("-taga", "-chanj") also matches inside a longer word; the list starts empty with the example words offered to you first, and no time word works in a language until this list has at least one approved word in each of its four groups for that language; (b) the same, but every word form must be listed one by one (no word parts); (c) time words may work before the trigger list has entries.
Recommended: (a). It catches Swahili verb forms without catching "takes", finds split phrases, and fails safe: no timing passes until the list can stop health and money timings. Risk effect: (b) leaves more Swahili forms leaking until listed (RISK-007, RISK-016); (c) lets every health and money timing through until entries are added, which would change RISK-007 and RISK-016 and need your acceptance again.

### PQ-206 - Does a money slot make a sentence a money sentence?
Class: blocking. Gate: 2. Answer owner: risk-owner (komy). Due: before requirements freeze of this reopen.
Question (plain words): Claude writes a slot wherever it means a figure, and the planner fills it, for example with a price. "Sell the broilers in the fourth week for the best price" is refused because of the word "price". But "Sell your eggs in the fifth month at [egg-price slot]" has no listed word, so it would pass and the farmer would read "in the fifth month at about KES 12 to 15 each", a stronger money timing. The planner knows which slots hold money. Should a sentence holding a money slot (price, cost, income, profit, payback, restock, money still needed) count as a money sentence?
Why it matters: Q-200 keeps money timings refused, and RISK-016 rests on it. The restock case matters most: the planner's restock line names its own month, and Claude's ordinal could contradict it next to the same money figure.
Example answers: (a) yes, any money slot; (b) only restock and payback slots; (c) no, words only.
Recommended: (a). The planner already knows these slots, so this is exact, and it closes the gap where the stronger form passes. Risk effect: (b) or (c) lets money timings next to filled figures through, so RISK-016 changes and needs your acceptance again; (a) refuses a few more replies (RISK-012).

### PQ-208 - Health, money or laying-end timings worded without a listed word: accept that they pass, or go further?
Class: blocking. Gate: 2. Answer owner: risk-owner (komy). Due: before requirements freeze of this reopen.
Question (plain words): The word list stops only what it lists. "In the fifth month the eggs will cover your feed bill" or "Your hens give eggs right up to the ninetieth week" holds no listed word, so with "month" or "week" approved it passes, unchecked. Do you accept that, or want the check to go further?
Why it matters: Your earlier acceptances of RISK-007 (medicine and vaccine advice) and RISK-016 (money estimates acted on) assumed these timings stay refused. With a list, that holds only as far as the list reaches.
Example answers: (a) accept it: say so plainly in RISK-003, have the VER-039 report show every shown timing and its words so you can add missing words, and grow the list; (b) refuse every ordinal timing in a sentence about eggs, laying or feed as well, so fewer timings ever pass; (c) refuse all ordinal timings again (undoing Q-184 in practice).
Recommended: (a). It keeps your Q-184 choice, makes the gap visible, and lets you close it word by word. Risk effect: with (a), RISK-003 carries this residual and you accept it again; the lead may also ask you to accept RISK-007 and RISK-016 again. (b) and (c) refuse more plans (RISK-012).

### Proposed in the nineteenth pass (since answered as Q-204 and Q-205; kept for the record)
Recorded by the lead under the same numbers (MANIFEST.md Questions) and
written into FR-003, NFR-006, VER-003, VER-039, RISK-003, BR-002 and
"Kinds of number". The text below is as proposed.

| Id | komy's answer | Recommended? | Receipt label | Written into |
| --- | --- | --- | --- | --- |
| Q-204 | Word list you approve: a trigger-word list komy approves word by word (health, money, restocking groups), checked sentence by sentence | yes | Word list you approve (Recommended) | FR-003, NFR-006, VER-003, VER-039, RISK-003, BR-002, "Kinds of number" |
| Q-205 | Block it: ordinal timings for the end of laying are refused through laying-end words, with no comparison to the tables | yes | Block it (Recommended) | FR-003, NFR-006, VER-003, VER-039, RISK-003, BR-002, "Kinds of number" |

### PQ-204 - How does the check tell a vaccination, medicine or money sentence from a sale sentence?
Class: blocking. Gate: 2. Answer owner: risk-owner (komy). Due: before requirements freeze of this reopen.
Question (plain words): You chose that timings like "fifth week" may pass, but that vaccination, medicine and money timings stay refused (Q-200), and your record says sale timings pass. The check reads words, not meaning. Recommended: it looks for trigger words in the same sentence (a sentence ends at a full stop, question mark, exclamation mark or line break). The trigger words are on a list you approve word by word, in three groups: health (vaccine, vaccinate, medicine, dewormer, dose; chanjo, chanja, dawa), money (KES, shillings, money, price, cost, profit, income, pay, loan; pesa, bei, gharama, faida, mkopo) and restocking (new chicks, new flock; vifaranga wapya), restocking counting as money because the restock line is a money figure. Then "Sell your broilers in the fourth week" passes, but "Sell the broilers in the fourth week for the best price", "Uza mayai mwezi wa tano upate pesa" and "Order new chicks in the fifth month" are refused.
Why it matters: Without a rule the builders would draw this line themselves, and it is a safety and money choice. A wider list refuses more harmless timings (RISK-012); a narrower one lets health or money timings through, which changes RISK-007 or RISK-016 and needs your acceptance again.
Example answers: (a) a trigger-word list you approve, three groups, sentence by sentence, as above; (b) the same without the restocking group, so restock timings like "Order new chicks in the fifth month" pass; (c) refuse every ordinal timing in a sentence that names a sale, purchase or restock too, so only laying, arrival and cleaning timings pass.
Recommended: (a). It keeps your Q-200 answer and your sale choice both true, and the list grows or shrinks entry by entry, as the allow-list does. Risk effect: with (a), RISK-007 and RISK-016 stay unchanged; with (b), RISK-016 changes; with (c), more replies are refused (RISK-012).

### PQ-205 - When Claude writes how long hens keep laying, which rule wins?
Class: blocking. Gate: 2. Answer owner: risk-owner (komy). Due: before requirements freeze of this reopen.
Question (plain words): An approved time word lets a timing pass unchecked (Q-184). But an older rule refuses any text saying hens lay longer than the tables' laying period (review requirements-018 F-077). A sentence like "Your hens will keep laying until the ninetieth week", when the tables say about 72 to 80 weeks, falls under both. Which wins?
Why it matters: How long hens lay drives the flock cycle and the money in the plan. If the timing passes, a farmer may expect eggs, and income, for months the tables do not give (RISK-016 changes and needs your acceptance again). If the check must compare it with the tables, the check grows harder.
Example answers: (a) refuse every ordinal timing about when hens stop laying, using laying-end words on the same approved list (keep laying, lay until, stop laying, spent hens; taga hadi, acha kutaga), with no comparison, while laying-start timings ("start laying in the fifth month") still pass; (b) the check compares such timings with the tables' laying period and refuses only those beyond it; (c) let them pass under Q-184.
Recommended: (a). It keeps the older safety rule true without making the check compare timings, and it treats the end of laying like a money timing. Risk effect: with (a) or (b), RISK-016 is unchanged; with (c), RISK-016 and RISK-003 change and need your acceptance again.

### Proposed in the fifteenth pass (since answered as Q-181 and Q-182; kept for the record)
The text below is as proposed.

### PQ-181 - Which month a profit label starts from (komy's TASK-018 ruling, 2026-12-12)
Class: blocking. Gate: 2. Answer owner: product-owner (komy). Due: before requirements approval of this reopen (before the SLICE-010 packet).
Question (plain words): Each "profit per month" line says from which month it applies, for example "from about month 5, when the layers start laying". These requirements work out that month by rounding the typical time to the first sales to the nearest whole month, which gives kienyeji month 5 and, for layers at a typical 19 weeks, month 4, although the layers example says month 5. On 2026-12-12, while the money count was built, you ruled that the month is the month in which the first sales actually fall: layers month 5, kienyeji month 6, broilers week 6, and the whole-plan line from the month the last type starts selling. The built planner already does this. Should the requirements say the same?
Why it matters: The SLICE-010 packet will be checked against these requirements. If they keep the old rounding rule and the kienyeji example "month 5", the requirement and the built planner disagree again, as they did for Q-180, and a label could name a month before any eggs are sold.
Example answers: (a) yes: write your ruling into "A mixed plan" and "The flock cycle" (the month the first sales fall in; kienyeji example "from about month 6"), wording only elsewhere; (b) no: keep the rounding rule and change the built planner back (kienyeji month 5, layers month 4).
Recommended: (a). It is your own ruling, it never names a month before the first sales, and the planner already follows it.

### PQ-182 - Write komy's confirmed end-list readings into the requirements?
Class: non-blocking. Gate: 2. Answer owner: product-owner (komy). Due: before the SLICE-010 packet is approved.
Question (plain words): On 2026-12-12 you confirmed the lead's readings of two requirements while step 1 was built: the money range on the top line shows no month, while the same range's month shows in the budget check (FR-020); and the step 1 timing check (NFR-002, 100 timed submits) includes cut plans, which run a second money count. Should the requirements say these in their own words, or stay as they are with the readings recorded in the building team's files?
Why it matters: Later builders and reviewers read the requirements, not the task files; an unwritten reading can be raised again as a gap, as happened with Q-180. Neither reading changes what farmers see.
Example answers: (a) write both into FR-020 and NFR-002 at the next requirements reopen; (b) write them now, in this reopen; (c) leave them as recorded readings.
Recommended: (a). They are settled and harmless, so they need not hold up this reopen, but they should not be lost.

### Proposed in the seventh pass (since answered as Q-161; kept for the record)
The text below is as proposed; komy chose (a).

### PQ-161 - How improved kienyeji are kept over the 3-year money view (review requirements-018 F-077)
Class: blocking. Gate: 2. Answer owner: product-owner (komy). Due: before requirements approval.
Question (plain words): For layers you chose that at about 18 months the old hens are sold and a new flock is reared (Q-160). For improved kienyeji, no published source we found says how long the hens are kept laying or what an old kienyeji hen sells for. How should the money figures treat kienyeji over the 3 years?
Why it matters: The payback line, the first-year figure and which "You could lose money" lines a farmer sees for kienyeji depend on it. Without an answer the builder would have to invent it, which can show a plan as paying back when it does not. Today the planner asks kienyeji farmers the same flock-start question as layer farmers ("birds ready to lay"), so it treats kienyeji as kept for eggs.
Example answers: (a) like layers: kept for eggs, old hens sold and a new flock reared with about 5 months without eggs; the layer laying period (about 72 to 80 weeks of age) is used for kienyeji as a stand-in, marked low confidence, until a kienyeji source or the vet's check (LC-1), and old hens priced from the kienyeji mature-bird price (about KES 800 to 1,000, SRC-059, low); (b) like layers, but with no stand-in: until a kienyeji source is found, kienyeji plans show no payback number and the "no reliable published figure" line; (c) kept for meat instead: sold at about 16 to 20 weeks, 2 to 3 batches a year (SRC-061, low), like broilers.
Recommended: (a). It matches your layer answer and the way the form already asks about kienyeji, gives farmers a figure, and says plainly that it is borrowed from layers.

### Q-147 - If the 3 months pass without a vet or fundi in place
Recorded from PQ-147 as Q-147 (MANIFEST.md Questions), non-blocking;
answered in the fifth pass (table above). Kept for the record; the text
below is as proposed.
Class: non-blocking. Gate: 2. Answer owner: product-owner and risk-owner (komy). Due: before design approval.
Question (plain words): You chose to add the vet and the fundi as checkers within 3 months after launch (Q-146). If the 3 months pass and one of them is not yet in place, what should happen to the planner?
Why it matters: Without an answer the 3-month date has no effect: nothing in the planner or the records changes when it is missed, and nobody is told. The answer decides whether the launch records need a reminder, a new date or a pause.
Example answers: (a) the planner keeps running with the "not yet checked" lines; on the date you are reminded, you record why it is late and set a new date, at most 3 months later; (b) from that date new full plans (step 2) pause until the missing checker is in place; quick results (step 1) carry on; (c) nothing changes; the lines simply stay until the checkers are in place.
Recommended: (a). Farmers keep getting honest, clearly labelled plans, and the missed date is recorded and moved on purpose rather than forgotten.

### Proposed in the fourth pass (since answered as Q-157 and Q-158; kept for the record)
Both were non-blocking. komy chose the recommended (a) for each (table
"Answered in the fifth pass"); the text below is as proposed.

### PQ-157 - When the 3-month limit for the picture company starts if the test copy sends first
Class: non-blocking. Gate: 2. Answer owner: data-owner and risk-owner (komy). Due: before design approval (the date itself is set at design, Q-136).
Question (plain words): You chose that the picture company's privacy steps must be done within 3 months after launch, or the AI pictures stop (Q-153). But the hosted test copy, where strangers can type real answers, may start sending real details to the picture company as soon as your risk acceptance and the lawyer's view are recorded, which could be well before launch. Should the 3 months count from launch, or from the first day real details are sent from any copy?
Why it matters: If the test copy starts sending months before launch, counting from launch would let real details go to a company with unknown keeping, possibly against the lawyer's advice (Q-152), for much longer than 3 months.
Example answers: (a) from whichever comes first, launch or the first real sending from any copy; (b) from launch only, as now; (c) the test copy sends nothing real at all until the privacy steps are done.
Recommended: (a). It keeps the time farmers' details sit with an unchecked company to 3 months at most, as you intended, without changing anything else.

### PQ-158 - What happens if farmers misread the plans in the read-through
Class: non-blocking. Gate: 2. Answer owner: product-owner and risk-owner (komy). Due: before design approval (the wording of plans is settled at design).
Question (plain words): Before launch about 5 farmers will see a made-up plan and a made-up "not enough" plan, and what they understood is written down (Q-155). If some of them read the money as a promise, or would build or borrow on the "not enough" plan, what should happen before launch?
Why it matters: Without an answer, the read-through is met as soon as it is written down, even if it shows the warnings do not work (A-004, A-006); the risks RISK-016 and RISK-019 rely on them.
Example answers: (a) the wording is changed and shown again to a few farmers until most understand it, then launch; (b) you read the record and decide, writing down your reason; (c) launch anyway; the record is kept.
Recommended: (a). The read-through only protects farmers if a misunderstanding found there is fixed before real farmers act on the plans.

### Proposed in the third pass (since answered as Q-148 to Q-156; kept for the record)
The proposals below are kept word for word as they were put to komy; his
answers are in "Answered in the third and fourth passes" above and govern.
For PQ-152 komy chose "Send anyway" (MANIFEST.md Q-152), not the recommended (a). They were
ranked by how much later work each answer unblocked; all were blocking
for requirements approval and all are now answered.

### PQ-148 - How the money ranges are worked out (review F-054)
Class: blocking. Gate: 2. Answer owner: product-owner (komy). Due: before requirements approval.
Question (plain words): Every cost and profit is shown as a range. Prices, laying rates, bird deaths and selling prices each have a low and a high value. How should they be put together, so that the farmer also sees the bad case, and a possible loss?
Why it matters: The evidence shows that losses are common (one bad broiler batch, or 100 hens laying 65 per cent, can mean no profit or a loss). If the ranges are worked out from typical or optimistic values, the plan may never show a loss. Farmers, families and lenders act on these figures.
Example answers: (a) show three cases, bad, typical and good: the bad case uses the high prices for what he buys, the low prices for what he sells and the poor results the sources report (for example 15 per cent of broilers dying), and it may show a loss; (b) one range: its low end uses the worst value of everything, its high end the best; (c) one range from typical values only.
Recommended: (a). It is what the researcher advises (SRC-061), it is easiest for a farmer to read, and it shows the loss plainly. With any answer, a figure below zero carries a line saying he could lose money, and a figure that needs a price with no source shows no number.

### PQ-149 - Which end of the cost range decides if the money is "enough" (review F-055)
Class: blocking. Gate: 2. Answer owner: product-owner and risk-owner (komy). Due: before requirements approval.
Question (plain words): The money a farm needs is a range, for example KES 300,000 to 360,000. If the farmer has KES 330,000, is his money enough?
Why it matters: This decides whether he is told his money is enough, whether his plan is cut to fewer birds, and when the "not enough" top line appears. If "enough" is judged at the low end, the planner may say his money is enough when at normal prices it is not.
Example answers: (a) judged at the high end: only KES 360,000 or more is "enough"; with less, the plan is for the birds the money covers at high prices, and says about how much more the full number would need; (b) judged at the low end: KES 330,000 is "enough", with a line "you may need up to about KES 30,000 more"; (c) a third state between the two ends: the plan is for all the birds, headed "your money may not be enough if prices are high; you may need up to about KES 30,000 more".
Recommended: (a). It is the safe choice for farmers who may borrow: the planner never says the money is enough when ordinary prices would leave him short.

### PQ-150 - The first-year figure and when the setup money comes back (review F-056)
Class: blocking. Gate: 2. Answer owner: product-owner (komy). Due: before requirements approval.
Question (plain words): You chose "profit per month once birds produce plus a first-year total" (Q-143). Should the first-year total take away the money spent on building and equipment? And should the plan say when that setup money comes back?
Why it matters: A farmer who borrows to build may read "first-year profit" as the money he has after a year, even though he has not yet earned back what he spent on building.
Example answers: (a) the first-year figure takes away the setup money, and the plan says when the setup money comes back, as a range ("in about 14 to 30 months") or "not within 3 years" when it does not come back by then; (b) the first-year figure does not take away the setup money, its label says so plainly, and the plan also says when the setup money comes back as in (a); (c) as now: the first-year figure does not take away the setup money, its label says so plainly, and no setup-money-back figure.
Recommended: (a). The farmer sees in one figure what he has after a year, and plainly when, or whether, his building money comes back. With any answer, each profit label says plainly what is and is not taken away.

### PQ-151 - Which number to use when the published sources disagree (review F-057)
Class: blocking. Gate: 2. Answer owner: product-owner and risk-owner (komy). Due: before requirements approval.
Question (plain words): Published sources sometimes disagree, for example about 5 layers per square metre in Kenyan sources against 3 in FAO's, and one charcoal jiko per 10 chicks against a seller's one per 300. Some figures come only from a seller or from a search excerpt. Which number should the planner's tables use?
Why it matters: Birds per square metre, warmth and air are where birds die. Sellers of chicks and feed have a reason to publish optimistic figures. The farmer is told the numbers come from published sources, not which source.
Example answers: (a) for money and bird results, the range covers all the sources; for birds per square metre, warmth and air, the safer number for the birds is used; a figure that comes only from a seller or a search excerpt is not used for those three unless you write down why; each value records its source and how much it can be trusted; (b) you pick each value yourself and write down the reason; (c) any one recorded source is enough, as now.
Recommended: (a). It is the more careful value, and it is written down where each value comes from and how far it can be trusted, so you and the later checkers can see it.

### PQ-152 - What if the Kenyan lawyer advises against sending details to the picture company (review F-059)
Class: blocking. Gate: 2. Answer owner: data-owner and risk-owner (komy). Due: before requirements approval.
Question (plain words): Before real farmers' details go to the picture company, the Kenyan lawyer gives a view. What must that view say for sending to go ahead, and what happens if the lawyer says it is against the law before the company's terms are in place?
Why it matters: Today any written view, even a negative one, would count. Going public first was your choice knowing the risk; going ahead against legal advice was not part of that choice and is best decided now.
Example answers: (a) sending goes ahead only if the lawyer's view is favourable, or names conditions and they are met; otherwise the planner makes no AI pictures (our drawing only) until the company's terms and the exception are in place; (b) if the view is against, send the same details without the county; (c) go ahead anyway, and you record a further, separate risk acceptance.
Recommended: (a). Farmers still get the measured drawing to build from, and nothing is sent against legal advice.

### PQ-153 - The latest date for the picture company's privacy steps, and what happens if it is missed (review F-059)
Class: blocking. Gate: 2. Answer owner: data-owner and risk-owner (komy). Due: before requirements approval.
Question (plain words): You will set at the design stage a date by which the picture company's keeping terms, accepted terms and lawyer-checked exception are done (Q-136). What is the latest that date may be, and what happens if it passes without them?
Why it matters: Without a limit, the date could be set far away; without a consequence, missing it changes nothing, and farmers' details keep going to a company whose keeping is unknown.
Example answers: (a) no later than 3 months after launch; if the steps are not done by then, AI pictures stop (our drawing only) until they are; (b) no later than 6 months after launch, with the same stop; (c) no fixed limit; if the date is missed you record why and set a new one.
Recommended: (a). It keeps the unknown keeping short, matches the 3 months you chose for the vet and fundi, and farmers still get the measured drawing.

### PQ-154 - Limits on bird numbers, and more than one house per bird type (review F-060)
Class: blocking. Gate: 2. Answer owner: product-owner (komy). Due: before requirements approval.
Question (plain words): You freed land length, width and budget (Q-115), but bird numbers were not asked. Should there be a smallest and largest number of birds per type? And when one house cannot hold all the birds of a type, may the plan show several houses for that type?
Why it matters: Published sources say naturally ventilated houses should be no more than about 8 m wide, so 5,000 layers in one house would mean a house about 125 m long, which no fundi should build. Without a limit, a request for 200,000 broilers would get a full plan and paid pictures.
Example answers: (a) both: from 20 to 5,000 birds of each type (a number outside is named with the allowed range, like other unreadable answers), and a type gets several houses when one house of the largest size the tables allow cannot hold its birds; (b) no limit, several houses per type; (c) a limit, one house per type, no house beyond the largest size.
Recommended: (a). Every plan stays buildable, picture money is not spent on very large plans, and a larger farm is shown as several sensible houses.

### PQ-155 - Checking with a few farmers before launch that the warnings are understood (review F-062)
Class: blocking. Gate: 2. Answer owner: product-owner and risk-owner (komy). Due: before requirements approval.
Question (plain words): Two protections depend on how farmers read the plan: that they see the money ranges as estimates (PA-04, now A-004), and that they do not build or borrow on a plan headed "not enough" (PA-06, now A-006). Should you show a made-up plan and a made-up "not enough" plan to a few farmers before launch and write down what they understood?
Why it matters: These are the only protections for two high risks you accepted against the recommendation (RISK-016, RISK-019). If farmers misread the plans, nothing in the planner would notice.
Example answers: (a) yes, before launch, with about 5 farmers, recorded as a launch step; (b) yes, but within the first 3 months after launch; (c) no, you accept these two assumptions without a check.
Recommended: (a). It is short and cheap, and a wording problem is found before real farmers act on it.

### PQ-156 - What the "strong warnings" are on a "not enough" plan (review F-062)
Class: blocking. Gate: 2. Answer owner: product-owner (komy). Due: before requirements approval.
Question (plain words): For land or money far too small you chose "full plan anyway, with strong warnings" (Q-120). The draft reads the strong warnings as the "not enough" top line plus the warnings every plan carries. Should the drawing and the money section also carry their own line?
Why it matters: A drawing or a profit range printed or shared on its own carries nothing that says it assumes land or money the farmer does not have.
Example answers: (a) yes: on the drawing "This drawing is for the birds you asked for. It does not fit your land." and on the money section "These costs are for the birds you asked for. Your money does not cover them." (final words with the translator and lawyer); (b) the top line, the warning and the money warning are enough; (c) other wording.
Recommended: (a). The warning goes wherever the drawing or the money figures go.

## Notes for the lead (outside the drafts)
- **Brief and stakeholder cross-references.** At the lead's request,
  `00-brief.md` and `01-stakeholders.md` got wording-only updates: they no
  longer call Q-139 and Q-140 open, and cite komy's answers; in the third
  pass (review F-066) their stale lines were corrected (requirements now
  reworked and governing where they differ; launch preconditions LP-P3 to
  LP-P10 including LP-P8; materials label kept, Q-145; brooding from the
  fixed tables; Q-146 and the full list of answers against or without a
  recommendation). The framing's meaning is unchanged.
- **Readings from Q-141 to Q-146 for komy's approval brief** (to confirm
  or change): (A) where "some fit" ends and "far too small" begins: for a
  single bird type, as Q-138 says (even the smallest house does not fit);
  for a mix, when the same-share cut would push any type below its smallest
  house, the plan is for the number asked under the "not enough" top line
  ("How much fits", FR-015, FR-019); a mix is otherwise cut by the same
  share, rounded down to whole birds. (B) In a mix, "running costs until
  the first sales" counts each type until its own first sales. (C) Money
  "about X more" runs from (good-case money needed minus budget, never
  below zero) to (bad-case money needed minus budget), shown as one
  two-ended range, not three cases; when the low end is zero the line
  reads "up to about KES ... more"; such a budget is not "enough" (Q-149;
  the two-ended form is restated as reading (30)). (D) Withdrawn as a reading: what the
  first-year total takes away is answered by Q-150 (after setup costs). (E) Experience is asked once per plan; flock start once per
  layer or kienyeji type. (F) A remade step 2 whose house details did not
  change keeps its old pictures ("otherwise no pictures" read as "no new
  pictures"); its new pictures, when the house changed, may use what is
  left of its set-aside amount as well as the free room. (G) The retry of a
  failed picture at the next visit is taken from the option komy chose
  (PQ-144 (a)); the recorded short answer does not mention it, and a step 2
  with a missing picture keeps the rest of its set-aside for that retry
  (FR-025). (H) The estimate line comes off only when both the vet's and
  the fundi's checks are done; the materials label once the fundi's is
  done; the estimate line also sits on our drawing (part of every step 2
  result). (I) The estimate line wording proposed is the one in the option
  komy chose; he approves the final words with the translator and lawyer.
- **For komy's approval brief, analyst readings to confirm or change:**
  (1) LP-P8: production waits for his formal acceptance of RISK-017 and the
  lawyer's view, as the test copy does under Q-140 (Q-136 put unchecked
  sending after launch, with the risk accepted; the lawyer checks the data
  handling before launch, Q-016, Q-118). (2) "Rough money ranges" in step 1
  are totals only (setup, monthly running, profit); item-by-item money is in
  step 2. (3) No number without a recorded source: a figure with no source
  shows a fixed "no reliable published figure" line. (4) The money warning's
  [month] is the oldest month among the figures shown. (5) A range is "more
  than 6 months old" when its month last checked is more than 6 whole
  months before the current month, Kenya time. (6) No promise of profit in
  AI text (FR-003), from the money warning. (7) "Overall sizes" on our
  drawing include each named part's overall size (for example the dwarf
  wall's height) but never a structural figure. (8) LP-P5: komy reviews the
  text-check test set before launch; the vet's review of medicine and dose
  texts moves to LC-1. (9) LP-P9: no price range more than 6 months old at
  launch. (10) The picture company never receives text Claude wrote, money
  figures or the four extra answers (FR-024). (11) The FR-009 heading line
  changes to "Some answers are missing or cannot be read ...", for his
  fixed-wording list. (12) Q-113's old-band line lapses; an old band value
  is named as a choice not on the list. (13) Free entry (Q-115) still needs
  a number greater than zero for length, width and budget, and a whole
  number greater than zero for each bird type chosen; zero or less is named
  as unreadable (FR-009), not refused as too small. Bird number limits
  are answered by Q-154 (20 to 5,000). Third-pass readings (review
  requirements-015): (14) "About X more" land is the land area including
  the other places, or the side needed when one side is the limit (F-063;
  Q-138 gave the wording, not what X measures). (15) The only single
  money figures allowed are the typed budget repeated back and "up to
  about KES N more", read as 0 to N (F-064). (16) Our drawing always marks
  the farmer's land outline, so a far-too-small plan shows the houses
  running past it (F-065). (17) A profit that can go below zero carries a
  fixed loss line; a derived figure needing an unsourced value shows no
  number; every profit label says what is and is not taken away (F-054,
  F-056). (18) Each table value records its source's confidence, full page
  or excerpt, and whether the source sells what it gives figures for
  (F-057). (19) The farmer's browser never contacts the picture company;
  the planner fetches and shows pictures from the platform (F-058; follows
  from Q-126 and FR-024). (20) "Strong warnings" (Q-120) were read in v016
  as the top line plus the two warnings on every page; komy answered it in
  Q-156 (two fixed lines added). Fourth-pass readings, joining komy's
  answers Q-148 to Q-156 to the rest: (21) the typical case uses each
  table value's typical value, recorded from its sources, or the middle of
  its low and high ends where the sources give none (Q-148). (22) A case
  value counts as a range only when all three cases appear together; a
  case value alone fails the text check (Q-148 with Q-116, FR-003). (23)
  The payback range runs from the good case's months to the bad case's;
  "not within 3 years" replaces the bad end, or the whole line, when the
  money does not come back within 36 months (Q-148 with Q-150). (24) The
  first-year figure covers the 12 months from the arrival of the first
  birds (Q-150). (25) The "only if komy writes down why" rule for
  seller-only or excerpt-only figures applies to birds per square metre,
  warmth and air, as in the option komy chose; the recorded short answer
  does not repeat "for those three" (Q-151). (26) "AI pictures stop"
  covers every copy, the hosted test copy included, and a stopped picture
  is handled like a failed one: the "use the measured drawing" line, the
  set-aside kept, a retry after the stop ends, for plans started before
  the stop (Q-153, FR-023; plans started during it, reading (35)). (27) Each
  Q-156 fixed line appears where its own shortfall applies: the drawing
  line when the land is short, the money line when the money is short
  (FR-019). (28) LP-P10 records no farmer's name or phone number. (29)
  "Launch" for the 3 months of Q-153 is when the planner first becomes
  reachable by the public in production; komy answered Q-157 that the 3
  months count from launch or the first real sending, whichever comes
  first. Fifth-pass readings (review requirements-016), for komy to
  confirm or change: (30) **One display rule for money** (F-067):
  every derived money figure is worked out as bad, typical and good
  cases; costs, income, profit per month, the first-year figure and the
  rent versus lease versus build figures are shown as the three cases;
  "about X more" for money and the payback line were the only two shown (the restock line joined them in the ninth pass, reading 53)
  as one two-ended range from the good case to the bad case, matching
  the forms komy chose in Q-143 ("about X more" as a range) and Q-150
  ("in about 14 to 30 months"); their typical case is worked out but not
  shown. (31) **Payback starts counting at the arrival of the first
  birds**, the same start as the first-year figure, and counts rearing
  months, so the two figures never disagree (F-067; under the flock
  cycle this claim no longer held and is restated in reading (52)). (32) **A mixed
  plan shows the first-year figure and the payback line once, for the
  whole plan**, counted from the arrival of the first birds of any type,
  because the shared places cannot be split between types; every other
  figure is per type and in total (F-067). (33) **The loss line is for a
  running loss only**: beside a case of profit per month, or of a way's
  profit in the comparison, that goes below zero; a first-year case below
  zero whose monthly profit is not gets a separate fixed
  setup-not-yet-back line pointing to the payback line (proposed: "Below
  zero because your setup money has not yet come back in the first year.
  See when it comes back below."), so the loss line does not appear on
  almost every layer plan (F-069). (34) **No plan is for fewer than 20
  birds of a type**: a cut that would leave a type below 20 sends the
  plan to the far-too-small route, for the number asked under the top
  line, as a cut below the smallest house already does; dropping the type
  would break Q-142's same share (F-070). (35) **No picture set-aside
  while AI pictures are stopped**: a new plan then skips the picture
  budget check, sets nothing aside and never gets AI pictures, even if
  the stop ends while it is kept; plans started before the stop keep
  their set-aside and get their pictures if the stop ends in time
  (F-071). (36) **The Q-157 deadline** is komy's date, brought forward
  to 3 months after the first real sending when that comes before
  launch; a real sending is a visitor's request reaching the picture
  company, never a tester's made-up fixture, and its date is recorded.
  (37) **Q-158's "until most understand it"** (from the option komy
  chose) is read as more than half of the farmers in the latest
  read-through, which must use the wording that goes live; a misread
  fixed text is translated and lawyer-checked again. Sixth-pass readings
  (review requirements-017), for komy to confirm or change: (38) **Setup
  money that may not come back is shown as a possible loss** (F-073,
  refining reading 33): wherever a case's setup money does not come back
  within 36 months, a fixed line beginning with his words "You could
  lose money" is shown (proposed: "You could lose money: your setup
  money may not come back within 3 years."; the setup-loss line), beside
  the payback line whenever it says "not within 3 years" and beside that
  case's first-year figure; the setup-not-yet-back line ("Below zero
  because your setup money has not yet come back in the first year. See
  when it comes back below.") is shown only for a case that does pay
  back within 36 months; AI text may not say the setup money will come
  back for a case that does not (FR-003). Example to show komy: a layer
  plan earning a little each month in a bad case, but not paying back
  its setup in 3 years, gets "You could lose money" beside its bad-case
  first-year figure and its payback line. (39) **In a mix, the whole
  plan's total profit per month decides that line** beside the
  whole-plan first-year figure, and the whole-plan payback decides
  whether the setup comes back; the total is the sum of each type's
  monthly profit once it produces, each an average over that type's
  cycle (reading (42)), so it is an average per month over the flock
  cycle that applies from the month every type sells (the first sales
  of the type that sells last, for example the layers' first eggs), and
  its label says so (reading (43)); the earlier months are
  counted month by month in the first-year figure and payback, from the
  arrival of the first birds; a type that loses money each month still
  shows its own "You could lose money" line (F-074). The lead's dispatch
  offered "from the first type's first sales" as an example start; the
  analyst chose "once every type produces" because before then the
  total would mix one type's sales with another's rearing costs and
  would not be one average a farmer can check against each type's own
  figure (review requirements-018 F-077: under the flock cycle no
  monthly figure is steady month by month, since a layer flock has
  months with no eggs while a new flock is reared; it is an average per
  month over the flock cycle); the early months are not lost,
  since the first-year figure and payback count them. (40) **Each way's
  profit in the rent versus lease versus build comparison is per month
  once the birds produce, rent or lease included, setup not taken
  away**, labelled so; the loss line when it is below zero, and the
  setup-loss line when that way's setup does not come back within 36
  months in that case (worked out for this test, not shown as a figure)
  (F-074). (41) **Only the Kenyan lawyer's written check of the
  exception decides whether the picture stop lifts** (Q-159): his
  earlier view on the sending (LP-P4, LP-P8 (2)), even if against it,
  is recorded (Q-152) and does not by itself keep the stop in place,
  though it makes a later adequate finding less likely; this is a
  wording correction in point 3 of "How Q-140, Q-152 and Q-153 fit
  together" and RISK-017's treatment, matching Q-159 (F-075). The
  stakeholder map's legal reviewer row now matches RISK-017: the sending
  can start on the hosted test copy before launch and runs at most 3
  months from launch or the first real sending, whichever comes first
  (F-076, wording only). Seventh-pass readings (review
  requirements-018; Q-160): (42) **The flock cycle and what profit per
  month means** (F-077): layers are spent and sold at about 72 to 80
  weeks of age (about 17 to 18.5 months from day-old chicks; SRC-061,
  medium-low, no Kenyan rule), the hens still alive sold at KES 380 to
  400 each (2022 only, low), then a new flock from day-old chicks with
  no eggs for about 19 to 22 weeks (time to first egg plus 7 to 14 days
  empty after cleaning, the cleaning time borrowed from broiler houses,
  low), its costs counted, repeating to month 36; the bad case takes 72
  weeks, the low price and the longer gap, the good case the other
  ends; broilers need nothing more, since batches a year already hold
  the empty weeks. "Profit per month once the birds produce" is the
  average per month over one whole cycle from the first sales (for
  layers including the months rearing the next flock), so the loss line
  looks at the whole cycle. **Effect** (direction only; no figure is
  claimed): the layer monthly figure is lower than a laying-months-only
  figure, so more cases may carry "You could lose money"; the
  first-year figure changes only for flocks started as birds ready to
  lay (their hens can be sold within the first 12 months); the payback
  comes later than "hens lay for 3 years" would give whenever it falls
  after the first flock ends (about month 17 onward), so some bad cases
  move to "not within 3 years" with the setup-loss line. The new
  flock's chicks and rearing at about month 18 are not in the budget
  check, which covers costs until the first sales (Q-143); they are in
  the first-year figure and payback, and, since Q-163, in the restock
  line (reading 53). (43) **The mix total's label
  names its start** (F-078), for example "Whole plan, per month from
  about month 5, when the layers start laying: the average over each
  type's cycle"; each type's own label names its own start too; VER-005
  checks this on the page and NFR-006 holds a bad text giving the total
  from the first broiler sale; FR-003 refuses text that presents a
  monthly profit as starting earlier than its label, as what every
  month earns, or the hens as laying past the tables' laying period.
  (44) **A new flock is always reared from day-old chicks**, even when
  the first flock started as birds ready to lay or young growing birds
  (Q-160's "about 5 months with no eggs"); buying ready-to-lay
  replacements would shorten the gap and is not assumed. (45) **The
  stronger setup-loss line when even the good case does not pay back**
  (review observation): "You could lose money: on these figures your
  setup money does not come back within 3 years, even in a good case."
  Example to show komy: a plan whose payback line says just "not
  within 3 years". (46) **Shared running costs in a mix** (review
  observation): the tables hold running costs per bird type; one that
  can only be sourced for the whole farm is shown as a "shared" line in
  the whole-plan figures, never split by an invented rule, and each
  type's monthly profit is then labelled "before shared costs"; a split
  rule would be komy's choice. (47) **The mixed fixture is in VER-002 as
  well as VER-005** (review observation), and the late-payback fixture
  is in VER-002, VER-005 and VER-032. (48) **Old kienyeji hens' price**
  (Q-161): the recorded short answer says "the layer cycle figures" and
  does not name a price; PQ-161 option (a), which komy chose, priced old
  hens from the kienyeji mature-bird price (about KES 800 to 1,000,
  SRC-059, low), and that is what this draft uses. SRC-061 also quotes
  a kienyeji hen at "Sh600" (one farmer's records), so a lower bad-case
  end is possible; komy confirms the range at approval. (49) **The
  borrowed-from-layers line** (Q-161, "marked low"): proposed English
  wording "No published figure for how long improved kienyeji lay was
  found. These figures are borrowed from layers and may be wrong for
  your birds."; on every kienyeji plan and every mix with kienyeji;
  final words with the translator; joins the Q-070 list. **Consequence
  to show komy** (not
  a reading): the spent-hen price is the only one from 2022 and is
  marked "placeholder, please check locally" (SRC-060); unless a newer
  price is recorded before launch, every layer plan relies on it and,
  depending on how "last checked" is recorded, may carry the old-figure
  flag and an old month in the money warning. Improved kienyeji now
  follow the layer cycle, borrowed and marked low (Q-161; readings 48
  and 49). Ninth-pass readings (review requirements-019; Q-162, Q-163),
  for komy to confirm or change: (50) **One kienyeji time to first egg**
  (review observation): SRC-061 gives 3 months (one source), 4.5 months
  (KARI, as summarised) and 5 months (a brochure), all low. The draft
  had borrowed the layers' 18 to 20 weeks. Now one value, the later end,
  about 5 months (about 22 weeks), is used for kienyeji everywhere: the
  budget check (costs until the first sales), the label's start month
  and the month-by-month count in every case, for every flock. Why the
  later end: the budget check is judged at the high end of the money
  needed (Q-149), which a later first egg gives; Q-151 takes the safer
  number where sources disagree; and a later first egg never makes a
  plan look better than its sources. Strictly, Q-151 ranges bird results
  over all sources, which would give 3 to 5 months across the cases; if
  komy prefers that, the budget check and the label still use 5 months
  and only the good and typical counts change. The kienyeji gap between
  flocks becomes about 23 to 24 weeks. (51) **"About 18 months" is the
  hens' age** (review observation): the spent point is read as 72 to 80
  weeks of age, which is about 18 months for chicks bought day-old.
  Example to show komy: hens bought ready to lay at about 18 to 20 weeks
  of age are sold about 12 to 14 months after they arrive (about month
  12 to 14 of the plan), not at month 18; the new flock lays from about
  month 17 to 19 and is sold in its turn at about month 29 to 33. If
  komy meant 18 months after the birds arrive, ready-to-lay flocks would
  lay about 4 to 6 months longer and the tables change. (52) **Payback
  is when the money is back to stay** (Q-162; F-079): the earliest month
  from which the running total stays at or above the setup cost through
  month 36; a case below it at month 36 gets "not within 3 years" and the
  setup-loss line even if it reached the setup cost earlier, so the
  setup-not-yet-back line now appears only for cases back to stay by
  month 36. When a case dips, the payback line starts with a dip
  sentence ("Your setup money may come back around month R but drop
  below again while you raise new birds; it is back to stay in about N to
  M months.", or "... it is not back to stay within 3 years."), R being
  the earliest first-reach month of the cases that dip, with "In a bad
  case," at the start when only the bad case dips. A first-year case
  below zero whose total came back within the first year and dropped
  again gets a new setup-dipped line ("Below zero because your setup
  money came back but dropped again while you raise new birds. See when
  it is back to stay below."), since "has not yet come back" would not
  be true there. The old claim that the first-year figure and payback
  "never disagree" is replaced by what holds: payback by month 12 means a
  first-year figure of zero or more; a first-year figure of zero or more
  with a later payback means the case came back and dipped, which the
  dip sentence says. Examples to show komy: the dip fixture (good case
  back around month 18, below in months 22 to 24 while new hens are
  raised, back to stay from month 25; payback line "about 25 to 32
  months") and the ready-to-lay gap fixture (bad case back around month
  30 at its second hen sale, below again at month 36 while the new flock
  has only just started laying; "about 23 to 27 months, or not within 3
  years in a bad case"), each with a month-by-month table under "The
  first-year figure and when the setup money comes back" (reworked after
  review requirements-020 F-080 so that every month follows "The flock
  cycle"). The dip sentence and the setup-dipped line now say "raise new
  birds", not "raise new hens", because a broiler plan's total also
  falls between batch sales (the setup-dipped check is a broiler case). (53) **The restock line** (Q-163): "At about
  month X you will need about KES A to B for new chicks and feed." X is
  the month the new chicks arrive in the earliest case (the bad case,
  spent at 72 weeks), rounded down, so the farmer is warned early
  enough; A to B is the new flock's chicks, feed and other running costs
  until its first egg, good case to bad case; the money from selling the
  old hens is **not** taken off (the farmer needs the money when the
  chicks arrive, and the sale is already in the profit figures), and the
  label says so; if komy prefers the amount after the hen sale, only the
  line's figures change. One line per restock within the 36 months, per
  layer or kienyeji type; none for broilers; never part of the budget
  check, and it says nothing about whether the money is enough. It is a
  third two-ended range besides "about X more" and the payback line.
  (54) **Traceability** (review observation): the kienyeji fixture is
  now in the checkable-rule list and in the FR-002, FR-005 and FR-020
  oracles as well as VER-002, VER-005 and VER-032; FR-005's Source line
  cites Q-160 to Q-163. (55) **Tenth pass readings** (review requirements-020;
  analyst readings and proposals, for komy to confirm): the fixtures'
  month rule (month 1 from the first birds' arrival, a month of 365/12
  days, part months split by days; the exact part-month rule at Gate 4);
  months after month 36 are not counted in the first-year figure,
  payback or profit figures, while a restock line whose new flock first
  lays after month 36 still shows the full amount to the first egg and
  says it runs past the 3 years ("this includes months after the 3 years
  shown above"); the dip sentence and the setup-dipped line say "raise
  new birds" instead of "raise new hens", since broiler totals also dip
  between batch sales; Gate 4 tests on the approved tables that the
  good case is back to stay no later than the typical, and the typical
  no later than the bad, and if this ever fails the planner shows no
  payback line for that plan and treats it as a table error for komy. **Consequence to show
  komy** (not a reading): under Q-151 the safer number for layers is about
  3 rather than 5 birds per square metre where FAO and Kenyan sources
  disagree (SRC-063), so houses, materials and setup costs in plans are
  larger than at 5, and fewer birds fit a given plot or budget.
- **Answers chosen against or without a recommendation** (review F-066),
  each with its risk, for komy's approval brief: Q-120 (full plan anyway;
  RISK-019), Q-121 (all three ways; least reliable rent figures,
  RISK-016), Q-123 (mixes; harder plans), Q-125 (3 pictures; picture cost,
  RISK-020), Q-126 (county sent; RISK-017), Q-131 and Q-136 (lighter
  picture privacy, no recommendation for Q-136; RISK-017), Q-135 (separate
  picture budget; total spending no longer held to KES 25,000, RISK-020),
  Q-138 (no recommendation; RISK-019), Q-146 (3 months over the
  recommended 6; Q-147), **Q-152** (send to the picture company even if
  the Kenyan lawyer advises against it, over the recommended "no AI
  pictures until the terms and exception are in place"; a serious legal,
  data protection, risk; RISK-017). From the session record, as the lead
  reports it: **Q-030 and Q-075** (re-answered) were chosen against the
  lead's recommendation "Qualified person"; komy declined it in favour of
  "Sources + warning for now" (RISK-002, RISK-008, RISK-013; the largest
  safety change in this rework). **Q-006** (re-answered, bird types) and
  **Q-117** (AI picture) were asked in the first and second rounds with
  options and no "Recommended" label, so they were chosen without a
  recommendation (Q-006 triples the tables; Q-117 brings in the picture
  company, RISK-017, RISK-018). MANIFEST.md labels for these four carry no
  "(Recommended)", which agrees with this.
- **Assumptions** (review F-062): PA-04, PA-05 and PA-06 are recorded as
  A-004, A-005 and A-006 (MANIFEST.md Assumptions, open), and the drafts
  cite those ids. RISK-016 and RISK-019 rest on A-004 and A-006, which the
  farmer read-through tests before launch (LP-P10, Q-155).
- **Approved readings carried unchanged** from the v012 and v014 approvals:
  FR-008's set-aside, failed-start, rate-change and remake rules; FR-014's
  held-result, notice and remake rules, with komy in place of the rule
  checker (Q-129); FR-018's failed-start counting.
- **Gate 3 consequences.** The proposed design-stage answer-limits decision
  (the separate answer-limits validator) loses its purpose: FR-009 no longer refuses ranges. CON-003 and
  FR-024 need the picture-company comparison (Q-124) and a recorded
  component exception or failing component in the platform check (SRC-032).
  NFR-001's per-picture weight, the picture budget amount and the per-plan
  limit (Q-135, Q-139) and the date for the picture company's full privacy
  steps (Q-136) are set at design with komy.
- **Later drafts.** `04-system-design.md` to `07-execution-handoff.md` are
  invalidated and still describe v014 (bands, refusals, layers only, the
  validator). They pass the trace only because every id they link to is
  kept here; their content must be reworked after these requirements are
  approved.
- **Risk acceptance** (review F-061). Earlier acceptances do not carry over
  to changed wording. At approval komy needs to accept, as risk-owner:
  RISK-016 to RISK-020 (new); RISK-001 to RISK-011, RISK-013 and RISK-015
  (changed since accepted on 2026-12-01; RISK-002, RISK-008 and RISK-013
  with weaker treatments); and RISK-012 and RISK-014 only if `pex.sh` finds
  their restored v014 text differs from the accepted wording. The
  treatments now reflect the answers to Q-148 to Q-156, so the wording is
  ready for acceptance once frozen. **RISK-017 should be put to komy on its
  own**: its wording now includes sending farm details to the picture
  company even if the Kenyan lawyer advises against it (Q-152, against the
  recommendation), and its likelihood is now proposed as high; his
  acceptance must be for that wording, knowingly. In the fifth pass its
  wording changed again for Q-157 and Q-159: the exposure now lasts at
  most 3 months from launch or the first real sending, whichever comes
  first, and the stop holds after that unless the lawyer finds the
  exception adequate, so "at most 3 months" is now secured by the rules
  (review F-068). komy accepts it once, for the frozen wording. komy's "I accept the
  risk" in Q-030, Q-075, Q-136 and his Q-152 choice are recorded choices,
  not formal acceptances.
- **Specialist consultations** (MANIFEST.md, table empty): the translator
  and the lawyer are still before launch (LP-P3, LP-P4); the vet and fundi
  are later checkers (LC-1, LC-2). Recording them with `pex.sh specialist
  require` is a lead action.
- **Review requirements-014 F-051 to F-053** (low, accepted at the v014
  approval) concerned the range and land lines of FR-009 and the PQ-115
  citation; they lapse with the range refusals.
- **Eleventh-pass readings (small Gate 2 reopen; Q-165, Q-169, Q-170)**,
  for komy to confirm or change:
  (56) **The 7-day picture release** (Q-169, Q-170): (a) the 7 days run
  from the plan's first step 1 start; a remade step 1 (FR-014) does not
  restart them, and no visit moves them, which is what closes design-011
  F-063. (b) "Confirms" means the farmer's first Confirm press that is let
  through to step 2 or, during a harm pause, kept waiting for the resume;
  a press during a harm pause counts at the moment it is pressed (komy's
  Q-171, twelfth pass, replacing the eleventh pass's reading that such a
  press did not count): the set-aside is kept from that press, or, if
  already released, the one-time room check is made at that press.
  (Fourteenth pass: a kept press is withdrawn when komy's recorded
  finding names a table version its step 1 used, and the farmer's
  confirmation is then his press on the remade step 1; komy's Q-174,
  reading 64.)
  (c) The release happens no later than 1 hour after the 7 days end (an
  analyst proposal that fits the design's hourly sweep); a farmer who
  confirms in that hour, before the release, still has his pictures paid
  from his set-aside. (d) "Judged once" is read as final: a late
  confirmation that finds no room gives a plan that never gets AI
  pictures, also at later visits and at a remade step 2 whose house
  changed (Q-144's remake rule is not a second chance). If komy wants a
  remade step 2 to try again, only FR-023 and FR-025 change. (e) A late
  confirmation while AI pictures are stopped sets nothing aside and gets
  no pictures, as for a plan started during the stop (reading 35). (f)
  Only picture money is released; the Claude set-aside for step 2
  (FR-008) still lasts until step 2 or deletion. (Superseded in the
  twelfth pass by komy's Q-172: the Claude step 2 set-aside is released
  after the same 7 days; reading 59.) (g) A late confirmer
  with no room sees the same fixed line as a failed picture ("The
  pictures could not be made now; use the measured drawing."); its "now"
  stays true, though no retry follows; komy may want his own line for
  this case on the Q-070 list. (h) The pause message: proposed "New plans
  are paused for now. Please try again in a few days." It names no end,
  because a pause caused by unconfirmed plans ends within about 7 days,
  but one caused by pictures already made lasts to the month change; "in
  a few days" is advice, not a promise. **Consequence to show komy** (not a
  reading): with the 7-day release, misuse can still fill the budget
  again each time room comes back, and farmers who confirm after day 7
  in a busy month may get no pictures; RISK-020 now says both.
  (57) **Q-165 wording** (a): the payback line gives the back-to-stay
  months first, then the dip sentence; when only one case dips it is
  named ("In a good case, ...", "In a typical case, ...", "In a bad case,
  ..."); when two or three cases dip, no case is named and R is the
  earliest of their first-reach months, since Q-165 (a) speaks only of one
  case. No fixture has a typical-only or a two-case dip; Gate 4 may add
  made-up checks for them. (Twelfth pass: the two-dip variant, fixture
  (iv), now covers a two-case dip; a typical-only dip is still left to
  Gate 4.) (b): only NFR-006's sample restock text and
  FR-003's accepted forms use "By about month X (counted from when your
  first birds arrive) ..."; "The restock line" and "Kinds of number" keep
  the v022 proposed wording "At about month X ...", which v022 already
  leaves to the final words with the translator and lawyer. (Twelfth
  pass: "The restock line" and the "Kinds of number" restock row now give
  the Q-165 (b) deadline wording too.) Readings (52)
  and (53) above describe the v022 forms and are kept as written; this
  reading supersedes them where they differ.
  (58) **Risk acceptance and design**: RISK-020's statement and treatment
  change, so komy's acceptance of its v022 wording (MANIFEST.md, 2026-12-11)
  does not carry over; he needs to accept the new wording as risk-owner
  after the freeze. The design's dormant Q-169 setting and RISK-225
  ("up to about a month") and the Q-165 (a) wording-list guard can be
  aligned once this version is approved (design-011 F-063 and the
  "Items for the lead"). "Approval preconditions" point 5 is v022 text
  and was not edited in this pass. (Twelfth pass: points 4 and 5 are now
  updated; point 5 names RISK-020 and RISK-006 as needing acceptance
  again.)
- **Twelfth-pass readings (Gate 2 reopen widened; Q-171, Q-172; review
  requirements-022 F-082)**, for komy to confirm or change:
  (59) **The 7-day release of the Claude step 2 money** (Q-172): (a) the
  same clock as the picture money: 7 days from the plan's first step 1
  start, running through any harm pause, not moved by visits, "Open my
  plan" presses or a remade step 1; released no later than 1 hour after
  the 7 days end; a press during a harm pause counts when pressed (Q-171).
  (Fourteenth pass: unless komy's finding withdraws it, when its step 2
  set-aside is kept until 7 days after the resume; Q-174, reading 64.)
  (b) **What a late confirmer without room sees** (the analyst's choice,
  for komy): no request is made, nothing is set aside, and he sees a
  polite fixed message, proposed "Your full plan cannot be made just now.
  Please press Confirm again in a few days."; his step 1 result and link
  stay under the 30-day rule, and **each later Confirm press is a new room
  check**. Unlike the pictures, "only if there is room at confirm" is not
  read as final, because step 2 is the plan he asked for, not an
  illustration; a farmer could otherwise lose his full plan for good by
  confirming one busy day late. If komy wants it final (no step 2 ever
  after a failed late check), only FR-008, BR-006 and VER-008 change.
  (c) A late press that fails the Claude check is not a confirmation for
  the pictures either: no picture room check is made and nothing is set
  aside for pictures; the picture check is made at the press that passes
  the Claude check. (d) Because a Claude pause can now end within days
  (at a release), the Claude pause message no longer says "until the next
  month" and is the same message as the picture pause (FR-008; the same
  reason as design-010 F-056). `01-stakeholders.md` (glossary "Monthly
  cap": "pauses until next month") is outside this reopen and was not
  edited; the lead may want it aligned. (e) A remade step 1 whose step 2
  set-aside was already released does not set it aside again; that
  happens only at a confirmation whose room check passes.
  (60) **Q-171 in FR-014's example**: farmer A's plan is given a start
  date (18 June) and is made a broiler plan that used no value found
  wrong, so that the example shows only the kept set-asides.
  **Consequence to show komy** (not a reading): misuse can still fill the
  Claude cap with unconfirmed plans for up to about 7 days at a time and
  start a new such pause each time room comes back; RISK-006 now says so.
- **Impact set (twelfth pass), for the lead.** The Invalidations rows name
  BR-010, BR-011, FR-003, FR-023, FR-025, NFR-006, NFR-007, VER-002,
  VER-005, VER-032, VER-037, RISK-020 (14:55:20Z) and BR-006, RISK-006,
  FR-014, VER-024 (15:08:23Z). This pass also changes **FR-008, NFR-005
  and VER-008**, which carry the Claude cap's rule that Q-172 changes;
  BR-006 cannot change without them. The lead may want the reopen's
  record to name them. Nothing else outside the named ids changed apart
  from the sections listed in the change table. (Thirteenth pass: the
  Invalidations row 2026-12-11T15:15:42Z names FR-008, NFR-005 and
  VER-008, so the record is complete; the sentence above is out of date.)
- **Thirteenth-pass readings (review requirements-023 F-083, F-084; Q-173)**,
  for komy to confirm or change:
  (61) **The held step 1 result** (Q-173): "until the harm pause ends plus
  7 days" is read as 7 days from komy's resume, with the same release
  sweep (no later than 1 hour after); since the held request started
  before the harm report, this date is always later than the plan's own
  day 7. It applies to both set-asides alike, so they never part. After
  the resume the farmer sees his result (or, if a table version it used
  was replaced, gets it remade at his next visit) and may confirm before
  that date as usual; a remade step 1 does not move the date. If a second
  harm pause starts before that date, the date is not moved again: his
  result is shown by then, so he can press Confirm during the second
  pause and Q-171 keeps his money (analyst reading). A held result that
  is removed and waits for a remade step 1 during a second pause could
  still lose its set-asides; this is a rare case and is left as is.
  (Fourteenth pass: a Confirm kept during a harm pause and then withdrawn
  by komy's finding is a second case with the same date, 7 days from the
  resume, and the same release sweep; Q-174, reading 64.)
  (62) **Impact and risks**: the rule touches only results already
  running at the moment of a harm report, so it cannot be used to hold
  the cap or the picture budget at will; RISK-006 and RISK-020 are
  therefore not changed, and their need for komy's acceptance again
  (point 5) is as before. BR-006 and BR-011 name the exception in a
  bracket, and NFR-005 and NFR-007 in their measures, so that no part
  says "through any harm pause" without it. All the changed ids are in
  the Invalidations rows already recorded for this reopen. **Consequence
  to show komy** (from the review's observations, not a reading): a
  farmer whose shown step 1 result carries the "figure since corrected"
  notice cannot confirm until it is remade after the resume (FR-014),
  while its 7 days keep running, so he too can lose his guaranteed step
  2 without any act of his own; Q-173 does not cover him, and he can
  still press Confirm later under Q-172's room check. If komy wants him
  covered too, only FR-008, FR-014 and FR-025 change.
  (63) **The pause messages** (review observations): the proposed pause
  message, shared by the Claude cap and the picture budget, is now "New
  plans are paused for now. Please try again in a few days; if they are
  still paused then, please try again early next month.", and the late
  confirmer's message "Your full plan cannot be made just now. Please
  press Confirm again in a few days; if it still cannot be made, press it
  again early next month." Both stay true as advice whether room comes
  back at a 7-day release or only at the month change. They replace the
  wordings quoted in readings (56) (h) and (59) (b); final words remain
  with the translator and the lawyer (Q-070). F-084: the opening lines of
  FR-008 and FR-014 now say what changed; the readings in FR-008 not yet
  confirmed by komy are 59 (b) and (d).
- **Fourteenth-pass reading (small Gate 2 reopen of v025; Q-174; review
  design-012 F-069)**, for komy to confirm or change:
  (64) **The withdrawn Confirm** (Q-174): (a) "until 7 days after the
  pause ends" is read as 7 days from komy's resume, with the same release
  sweep as Q-173 (no later than 1 hour after); since the press was made
  during the pause, this date is always later than the plan's own day 7.
  It applies to both set-asides alike. (b) The Confirm is withdrawn from
  komy's record of the finding, the moment the "figure since corrected"
  notice appears; from then it does not count, and at the resume no step
  2 or picture request is made for it. A farmer who had not pressed
  Confirm before that record cannot press it on the noticed result
  (v025), so Q-174 covers only presses kept before the record. (c)
  "Confirm again" before the release is paid from the kept amounts with
  no room check; after the release a press is a confirmation after the
  release: the Claude room check at each press (reading 59 (b)) and the
  picture check judged once at the press that passes it. (d) Neither a
  remade step 1 that fails or does not fit the cap, nor a second harm
  pause starting before that date, moves the date (as reading 61); a
  farmer who does not visit before it loses the kept amounts and can
  still press Confirm later under the room checks. (e) A farmer whose
  noticed result had no kept press is not covered by Q-174; reading 62's
  consequence still applies to him. (f) **Impact and risks**: the rule
  holds money longer only for plans with a kept press at the moment komy
  records a finding, and at most 7 days past the resume, so it cannot be
  used to hold the cap or the picture budget at will; RISK-006 and
  RISK-020 are therefore not changed (analyst reading). The changed ids
  are those listed in the design's "Notes for the lead" for Q-174 and in
  the change table.
- **Fifteenth-pass reading (small Gate 2 reopen of v026; Q-180; DEC-033)**,
  for komy to confirm or change:
  (65) **No number outside a slot.** (a) DEC-033's Option A ("the planner
  shows every number itself") is read to cover step numbers and the
  farmer's answers repeated back too: they are laid out by the planner or
  filled into slots, never written by Claude; this matches design ADR-004
  (3) (only "a step number the layout itself writes" is excepted) and the
  built TASK-021. (b) **NFR-006's good texts "with numbers in words or
  mixed forms"** cannot exist under DEC-033, so the Measure's 10 good
  texts per language become texts with words that look like number words
  but state no amount ("no one", "every one of the feeders", and their
  Swahili counterparts), which the number reader must leave alone. This is
  the reading the lead adopted for TASK-021 under komy's standing approval
  of 2026-12-12 (task T-040), recorded here so the requirement says it;
  the count of 10 is kept, not new. The example texts NFR-006 quotes keep
  their figures as the farmer reads them; in the set, each good text and
  each bad text whose fault is its meaning writes those figures as slots.
  (c) **Nodes left unchanged on purpose in the fifteenth pass:** BR-002
  (every number in the shown result comes from the tables, "the AI only
  explains"; still true; its Statement later gained a pointer to FR-003
  in the sixteenth pass, wording only, so it is no longer unchanged),
  BR-010, FR-020 and VER-032 (their "two FR-003 allows" still points to
  FR-003's kept exceptions, now applied to slot values; FR-020 and VER-032
  change only for Q-182), VER-023 (runs the
  set; its wording does not repeat the rule), RISK-003 and RISK-012 (their
  wording stays, so komy's v022 acceptances are not made stale);
  "Kinds of number in a plan" keeps listing the kinds the planner may show,
  in figures or words, because it governs the planner's own layout and the
  slot values. (d) **The kienyeji label example.** v026 said the kienyeji
  profit label starts "from about month 5" for day-old chicks, following
  its rule "the tables' typical time to first sales, rounded to whole
  months" (22 weeks is about 5.06 months, so 5), so it was not a wording
  slip of the Q-180 kind and was first proposed as PQ-181. komy answered
  it as Q-181 ("Yes, write my ruling in", user-turn:2026-12-12): the
  label's month is the month in which the first sales fall, counted from
  the arrival of the first birds (his TASK-018 ruling, task T-037), so
  kienyeji month 6, layers month 5, broilers week 6; "A mixed plan" and
  "The flock cycle" now say so. Reading: "the month in which the first
  sales fall" is read with month 1 starting at the arrival of the first
  birds, so 22 weeks falls in month 6. This differs **on purpose** from
  the restock line's month X, which is the elapsed months rounded down
  ("The first-year figure and when the setup money comes back"): both
  lean to the safe side, since no profit label starts before the first
  sales and the restock warning comes early, and Gate 4 keeps the two
  rules apart (corrected in the sixteenth pass; review requirements-026
  observation: the earlier text wrongly said the label count was "as in"
  that section). (e) **Q-182** ("Yes, write
  them in", user-turn:2026-12-12): FR-020 and VER-032 now say the "not
  enough" top line's money range carries no month and its month shows
  with the same range in the budget check; NFR-002's timed step 1 submits
  include submits whose plan is cut to the birds that fit. PQ-182 had
  recommended writing these at the next reopen; komy's recorded answer
  has them written now, in this reopen.
- **Sixteenth- and seventeenth-pass readings (Q-183 to Q-186; reviews
  requirements-026 and requirements-027)**, for komy to confirm or
  change (moved here from the preamble, review requirements-027
  observation):
  (66) (a) **Printed step 1** keeps step 1's rule, because it prints the
  budget check with it ("Step 1 stays as now", Q-183); "in print" in
  Q-183 is read as the printed step 2 plan. (b) **"kwanza" in any
  sense** was a sixteenth-pass reading and is now komy's answer Q-185
  ("Refuse in any sense"), written in FR-003; it is no longer a reading.
  Q-106 ("eleventh-hour" is an expression, not 11) was a ruling on the
  number reader's own test set at Gate 6; for Claude's text, Q-185 now
  refuses expressions built on an ordinal, so "eleventh-hour" is a bad
  text, while "mara moja" stays allowed as Q-184 says. (c) **"At least one
  of each kind per language"** inside NFR-006's existing counts of 10 (a
  wrong ordinal, one equal to the tables, one stating no amount or
  timing, and a fixed expression such as "mara moja") is an analyst
  proposal; no count is new. (d) **The step 1 old-figure flag** (review
  requirements-027 F-089): "Step 1 stays as now" (Q-183) is read as the
  top-line range on step 1 carrying neither month nor flag, both showing
  with the same range in the budget check, so FR-020's and VER-032's
  "exactly" count that range once. (e) **VER-039** (Q-186): the made-up
  fixtures used are those of VER-002 and VER-005, so no new count is set;
  refused replies are reported with their reason; no pass mark is set,
  because Q-186 sets none, and komy decides from the report; the check is
  linked to LP-P5 (komy's review of the text check), so BR-009 and VER-028
  keep LP-P3 to LP-P10. **RISK-012** keeps its wording and komy's
  acceptance; PQ-187 asks whether its likelihood still holds.
- **Eighteenth-pass readings (komy's 2026-12-18 re-answers to Q-184 and
  Q-185; Q-197; T-067, T-068, T-069)**, for komy to confirm or change:
  (67) (a) **How the answers fit.** Q-184 governs ordinals that give a
  time, narrowed by Q-198 to those next to a time word komy approves;
  Q-185 governs ordinals in fixed phrases, and Q-201 puts step openers
  there too; Q-199 and Q-200 keep amounts and health and money timings
  withheld; every other ordinal stays a number. komy should still see one
  result plainly: an approved time word lets an unchecked, possibly wrong
  timing pass ("sell in the fourth week"), while a harmless phrase
  ("first aid") needs its own entry. Reading: the time-word list, like
  the ordinal-phrase list, starts empty, and komy's examples (week,
  month, wiki, mwezi) join only with his word, so until he approves
  entries no ordinal passes outside a slot. The time-word list follows
  the one-line rule too (Q-202 named the other two lists; this one came
  from Q-198 afterwards). The reopen's own summary ("allow ordinals inside named fixed expressions that state no
  amount or timing", option D of T-068) matches Q-185; Q-184's answer goes
  further than option D, because it also lets timings through. (b)
  **"First aid" and "huduma ya kwanza"** are read as komy's examples of
  the kind of phrase he would list, not as entries already approved;
  each joins the list with his own word, as T-069's allow-list entries
  did. (c) **NFR-006's ordinal-timing texts.** The bad texts of the
  sixteenth pass with ordinal timings next to a time word ("sell your
  broilers in the fourth week", "uza kuku wa nyama wiki ya sita") can no
  longer be withheld once that time word is approved, so they move to the
  side the check must show; they are wrong on purpose and are kept as
  texts that must be shown, not as correct texts. "The first eggs come
  in the fifth month" keeps one withheld ordinal ("first" with "eggs" is
  not next to a time word, Q-198) unless komy lists it. This is the
  one place where the set loses bad texts; T-067 and T-069 only added
  texts. (d) **Q-197.** The requirement side of T-067 (safe phrases set
  aside before the promise search only, with a promise next to them still
  withheld) and of T-069 (the 13 approved allow-list entries, matched
  within one line) is written into FR-003 and NFR-006. The ADR-004 (3),
  (3a) and (4) wording is a design record and stays with the architect at
  Gate 4; Q-197 stays open until then. T-067's report says "61 texts (49
  bad, 12 good)"; its tester counted 66 (54 bad, 12 good), and the
  requirements cite 54 and 12. (e) **Carried correction.** The T-066 spec
  cited BR-006 and NFR-005 for the "95 of 100" share; those are the
  Claude cost cap. The nearest requirement text is NFR-002's Measure line
  (v029 line 2486: 95 percent of step 1 results and step 2 texts shown
  within 60 seconds, and pictures within 120 seconds), a timing measure,
  not a share of replies shown; the trials' 90 seconds is a design
  figure. No requirement sets a shown share: Q-186 sets no pass mark,
  and komy confirmed in Q-203 ("No target") that none is added. NFR-002
  itself is not changed. (f)
  **For the design stage, not decided here:** DEC-033 (decided, Gate 3)
  says nearly any number written outside a slot is wrong; Q-184 is a
  narrow exception to it, and whether that needs a new decision record is
  for the lead and the architect. The T-069 instruction passage now in
  the release tells Claude not to write "first aid", "kwanza" as an
  opener or ordinals for order; with Q-198 to Q-202 now answered, that
  text, the check's three lists and the number reader, which reads English ordinals and Swahili
  ordinal forms as numbers, will need to follow (T-068 report, option D).
  (g) **Q-194** (FR-024's Example, due at the next requirements reopen)
  is not done in this pass: the dispatch kept every other requirement
  unchanged. The lead decides whether it joins this reopen.
- **Twenty-first- and twenty-second-pass readings**, for komy to confirm
  or change: (68) **The four-group gate holds at all times** (review
  requirements-032 observation): Q-207 says no time word works in a
  language until the trigger list has an approved entry in each of its
  four groups (health, money, restocking, laying-end). This is read as
  holding at all times, not only at the start: if komy later strikes the
  last entry of a group, time words stop working in that language again
  until the group has an entry. It is the stricter reading; the other
  reading (checked once, at the start) would let health or money timings
  through after such a strike. (69) **The proposed first entries** in
  FR-003 are the analyst's proposal and are never complete (Q-209,
  "Fix once, then stop (Recommended)", user-turn:2026-12-18): in both
  languages some words and forms will always be missing, and those pass,
  as komy accepted in Q-208; VER-039 flags the shown timings they let
  through so that he grows the list. Each entry is approved or struck by
  komy (Q-207), and the known refusal cost of each broad entry is named
  with the list.
