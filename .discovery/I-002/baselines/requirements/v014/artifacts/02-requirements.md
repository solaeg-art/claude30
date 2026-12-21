# Requirements

> Author: business analyst. Every graph node is a level-two heading with its
> machine fields on the lines directly below it (no blank line in between).
> `Links` and `Verification` take comma-separated exact ids. Prose mentions do
> not create edges.
>
> Status: **rework after komy reopened Gate 2** (MANIFEST.md Invalidations,
> 2026-11-30T23:01:18Z; requirements v004 invalidated; impact set BR-005,
> BR-007, BR-009, FR-006, FR-011, RISK-009, RISK-010, VER-019, VER-020,
> VER-028). Cause: the researcher's evidence SRC-037 shows that no
> published Anthropic arrangement ends every kept copy within 31 days
> (standard keeping 30 days; items flagged by Anthropic's automated safety
> systems up to 2 years; copies the law requires with no stated end, even
> with zero data retention). So LP-P7 under the earlier Q-061 answer (a)
> could never be met. komy re-answered Q-061 (receipt "Reopen I-002
> requirements, option A, push", SRC-039): the 31-day no-copy promise
> covers the platform only (planner records, backups and recovery archive,
> logs); the privacy notice states honestly that Anthropic normally keeps
> what it receives for 30 days, may keep flagged items up to 2 years and
> copies required by law longer; farmers give no name or phone; the lawyer
> checks the wording. This rework changes only what follows from that
> answer, plus SRC-038 (Anthropic's monthly spend limit) where it helps the
> cap requirements; reviews 001 to 004 closed F-001 to F-024.
> This draft is the rework after requirements review pass 005 (F-025 to
> F-029). It uses komy's answers of 2026-12-01 (receipt "Q-065 a, Q-066
> wording confirmed, safeguards no, push", SRC-040): Q-065 a (Claude runs
> on Anthropic's standard 30-day keeping unless Anthropic grants zero
> retention, which komy may apply for but launch does not wait for; the
> notice states whichever applies), Q-038 as updated by Q-065 a, and
> Q-066 (the exact notice wording about Anthropic is confirmed; Anthropic's
> Enterprise Frontier Safeguards arrangement is never used).
> Earlier answers still included: Q-058 (b), Q-017 (a) and Q-059 (a), and
> the validation of A-003 (receipt "1 b, 2 a, 3 a, 4 yes", SRC-031); Q-060
> (a, what counts as a "last visit"; receipt "Q-060 a, push", SRC-035).
> komy's first Q-061 answer (a, SRC-036) is superseded by SRC-039. The
> assumptions proposed as PA-01 to PA-03 are recorded in MANIFEST.md as
> A-001 to A-003 and are cited by those ids. **No blocking question is
> open, recorded or proposed.** Open non-blocking: Q-014, Q-018 and
> Q-025 to Q-027; Q-062 (Gate 3). Q-024, Q-028, Q-030 and Q-063 are
> answered (receipt "group 3 confirmed, push"); Q-064 is answered a (at
> the v006 approval); Q-074 is answered A (SRC-045); Q-075 is answered
> yes (SRC-046); Q-076 is answered a (SRC-047); Q-077 is answered b
> (SRC-048); Q-078 is answered c (SRC-049); Q-079 is answered a and
> Q-080 is answered "carry on" (SRC-050); Q-081 is answered a
> (SRC-051); see "Open questions", "Answered since the second Gate 2
> reopen", "Answered since review pass 008", "Answered since review
> pass 009" and "Answered since review pass 010".
> **Second Gate 2 reopen (Q-068).** komy reopened Gate 2 again after
> requirements v006 was approved (MANIFEST.md Invalidations,
> 2026-12-01T08:17:07Z; requirements v006 invalidated; impact set FR-012,
> VER-021, RISK-012; receipt "1 A, 2 A, 3 yes, 4 yes, 5 yes, 6 a, 7 a,
> push", item "6 a", SRC-043). Cause: komy answered Q-068 yes (receipt
> "group 3 confirmed, push"): the immediate alert FR-012 (c) also fires
> when Anthropic refuses because the prepaid credit is used up. Anthropic
> publishes no HTTP status for an empty prepaid balance (SRC-042). This
> rework changes only FR-012 (c) and its oracle, VER-021, RISK-012's
> treatment and the matching exceptions line ("AI unavailable or its text
> fails the check"). The requirements say which lasting refusals the alert
> must catch, not how the planner recognises them. Review pass 006 closed
> F-001 to F-029.
> **Widened second reopen (Q-067).** komy widened this reopen (MANIFEST.md
> Invalidations, 2026-12-01T11:20:17Z; requirements v006 invalidated;
> impact set VER-019, VER-028; receipt "1 yes, 2 yes, push", item "1 yes",
> SRC-044). Cause: LP-P7 (b)(i), VER-019 and VER-028 named standard
> keeping by the Console setting "Standard data retention (30-day
> retention)", which SRC-041 shows ordinary organizations do not have.
> They now use komy's Q-067 record set (answered yes, receipt "group 1
> confirmed"): the accepted Commercial Terms version and date; a dated
> Console capture showing no zero retention active, plus komy's statement
> that no grant exists; a dated copy of Anthropic's live retention page;
> and the planner workspace name. The zero-retention branch (Anthropic's
> written grant and its date) is unchanged. This rework changes only
> LP-P7 (b)(i) and its sources, VER-019, VER-028, and the matching prose
> in "Anthropic's copy, stated once" item (1a).
> **Second widening (review pass 007, F-030 to F-033).** komy widened the
> reopen again (MANIFEST.md Invalidations, 2026-12-01T11:37:41Z;
> requirements v006 invalidated; impact set BR-002, BR-006, FR-008,
> NFR-005, VER-008, RISK-002, RISK-006; receipt "widen, Q-024 A, push",
> SRC-045). Cause: review pass 007 found that three answers komy gave in
> the turn "group 3 confirmed, push" were not carried. Q-024 yes (farmers
> who already hold a preliminary plan can still get their final design
> when the monthly cap is reached) conflicted with "never more than KES
> 25,000"; komy settled it with Q-074 A (SRC-045): the cap stays exact,
> every preliminary plan sets aside enough for its final design, and new
> preliminary plans stop earlier, so every farmer with a preliminary plan
> can still get his final design without passing the cap (BR-006, FR-008,
> NFR-005, VER-008, the "Monthly cap reached" exception). Q-030 yes (the
> vet or livestock officer re-checks every later change to the fixed
> rules) is carried by BR-002, new FR-017, new VER-029 and RISK-002.
> Q-028 yes, with Q-069 (at most 5 new plans a day per internet address,
> 60 a day overall; SRC-043) and Q-073 (in practice up to about 10 per
> address; the overall 60 stays exact; SRC-044), is carried by new
> FR-018, new VER-030, RISK-006 and a "Daily limit reached" exception.
> Also: stale status text after Q-063, Q-064 a, the v006 approval (komy
> confirmed FR-012 (b) and (c)) and DEC-011 superseding DEC-001 is brought
> in line (F-032); FR-012 (c) now names its lasting forms, adds HTTP 403
> `permission_error`, and gives a rule for any refusal in neither list
> (F-033).
> **Third widening (Q-075).** komy answered Q-075 yes and the reopen was
> widened to RISK-008 (MANIFEST.md Invalidations, 2026-12-01T11:53:58Z;
> requirements v006 invalidated; impact set RISK-008; receipt "Q-075 yes,
> push", SRC-046). Cause: Q-030 names only the vet's fixed rules (LP-P1).
> komy's answer: the fundi or quantity surveyor also re-checks every later
> change to the materials rules and the budget-to-birds table (the LP-P2
> list) before farmers see them. FR-017 and VER-029 now cover both lists
> (the vet or livestock officer for LP-P1, the fundi or quantity surveyor
> for LP-P2, komy approving each, with a dated record naming the exact
> version); BR-002 states it; RISK-008's treatment no longer says "later
> rule changes depend on Q-030", and RISK-002's treatment no longer
> points to Q-075 as open.
> **Rework after review pass 008 (F-034 to F-037).** No new owner answer
> and no new reopen; every change falls on nodes already in the recorded
> impact sets (MANIFEST.md Invalidations rows since 2026-12-01T08:17:07Z)
> or on nodes new in this reopen (FR-017, FR-018, VER-029, VER-030).
> F-034: a preliminary start that produces no shown plan (busy, refused,
> no answer or failed check) releases at once what it held beyond its
> actual cost and the whole amount set aside for its final design; this
> follows from Q-074 A, since an amount is set aside only for a plan that
> exists (BR-006, FR-008, NFR-005, VER-008, step 10, "Monthly cap
> reached"). F-035: when komy changes the exchange rate, amounts held and
> set aside are re-valued at the new rate; if they no longer fit, the cap
> wins, the farmer sees the pause message, tries after the month changes
> and keeps his plan; NFR-005's "0 refused" and FR-008 oracles (1) and
> (3) exclude this case (analyst reading of Q-074 A with Q-049). F-036:
> FR-018 and RISK-006 state that farmers sharing an internet address
> share its limit (DEC-015, Q-073), and propose that failed starts count
> toward the overall 60 but not the per-address 5 (analyst proposal for
> komy). F-037: FR-011 is back to its v006 wording; Q-064 a stays in the
> prose sections. Also: FR-017 depends on LP-P2 as well as LP-P1, and
> step 10 has a worked example of how much of the cap waiting plans hold
> back, using the Gate 4 draft's design estimates. FR-014 (harm pause) was
> left unchanged in that rework while the lead asked komy whether final
> designs also pause during a harm pause.
> **Fourth widening (Q-076; FR-014, FR-011).** komy answered Q-076 a and
> widened the reopen to FR-014 and FR-011 (MANIFEST.md Invalidations,
> 2026-12-01T15:52:32Z; requirements v006 invalidated; impact set FR-014,
> FR-011; receipt "a, widen, push", SRC-047). Cause: the review pass 008
> observation that final designs kept being made during a harm pause from
> the very rules the harm report may concern. komy's answer: during a harm
> pause final designs also wait; farmers can still open and read their
> existing plans. FR-014 (statement, source, example, oracle, dependencies,
> open questions) now pauses both new preliminary plans and final designs
> until the rule checker has looked and komy resumes; existing links keep
> working and show existing plans; a farmer who confirms during the pause
> sees a polite fixed message from komy's Q-070 list and keeps his plan,
> its confirm choice and the amount set aside for its final design; the
> set-aside amounts stay set aside during the pause, and a month change
> follows FR-008's existing rules but does not end the pause. VER-024
> tests this; the exception "A plan is wrong and the farmer complains"
> and RISK-002's treatment restate it. FR-011's Open-questions field now
> shows Q-064 as answered a; its statement and oracle keep their v006
> wording.
> **Fifth widening (VER-024; Q-077 b).** komy widened the reopen to
> VER-024 with "1 yes" and answered Q-077 with "2 b" (MANIFEST.md
> Invalidations, 2026-12-01T15:56:07Z; requirements v006 invalidated;
> impact set VER-024; receipt "1 yes, 2 b, push", SRC-048). VER-024 is
> FR-014's own test and changes with Q-076 a; its Q-076 changes above are
> kept. Q-077 b: when a harm report arrives while a preliminary plan or
> final design is already being written, the result is held back; the
> farmer sees the pause message, keeps his plan, and gets the result once
> the rule checker has looked and komy resumes. FR-014 (statement,
> source, example, oracle (6) and (7), dependencies, open questions) and
> VER-024 (method: an in-flight case) now carry it. Under FR-008, a held
> result's actual cost is recorded when its request ends; a held
> preliminary plan keeps the amount set aside for its final design,
> since the plan exists; a held final design is paid from its set-aside
> amount and the rest stays set aside until it is shown; after the resume
> the held result is shown through the private link with no new AI
> request, unless a rule it used changed (Q-078, below). A running request that fails (busy, refused, no answer or
> failed check) is handled as FR-003 and FR-008 already say. Giving the
> private link with the pause message for a held preliminary plan, and
> counting a held plan as a shown plan for FR-018, are analyst readings.
> **Q-078 c (FR-014, FR-008, VER-024).** komy answered Q-078 c (receipt
> "Q-078 c, push"; SRC-049; MANIFEST.md Questions row Q-078): a held result is shown after the resume only if the rule it
> used was not changed during the pause; otherwise it is made again under
> the corrected rule, with a new AI request and its cost. FR-014
> (statement, source, example, oracle (6) and (8), dependencies, open
> questions) carries it, using the rule versions FR-017's re-check
> records name; FR-008 (statement, source, oracle (11)) says how a remake
> is paid: a remade preliminary plan is a new request under the cap with
> its own hold, its final-design amount already counted; a remade final
> design draws on what is left of its set-aside amount, topped up under
> FR-008's rules; if a remake does not fit, the farmer sees the pause
> message and keeps his plan and its set-aside amount. VER-024 has an
> unchanged-rule and a changed-rule case. FR-008 is in the recorded
> impact set of 2026-12-01T11:37:41Z. Analyst readings for komy's
> approval brief: "the rule it used" means any checked rule or table the
> result used; the remake is made when the farmer next opens his link;
> the old held result is removed at the resume; a failed remake keeps
> the plan and its set-aside amount; a remade preliminary plan is not
> limited daily (FR-018).
> **Rework after review pass 009 (F-038 to F-040), with Q-079 a, Q-080
> and the Gate 1 widening to OUTCOME-001.** komy answered "1 a, 2 yes, 3
> carry on" (receipt "1 a, 2 yes, 3 carry on, push"; SRC-050). Q-079 a:
> if the rule checker finds a rule wrong during a harm pause, the pause
> lasts until the corrected rule version has been re-checked and approved
> under FR-017, and komy cannot resume before then; held results built on
> the old rule are then remade (Q-078 c); if the checker finds no rule
> wrong, komy resumes as before. "2 yes" widened the reopen to
> OUTCOME-001 from Gate 1 (MANIFEST.md Invalidations,
> 2026-12-01T16:38:51Z; requirements v006 invalidated; impact set
> OUTCOME-001), which returned the initiative to discovery status;
> OUTCOME-001's guardrail in `00-brief.md` now says a harm report pauses
> new plans and final designs (Q-076 a). Q-080 "carry on": the framing of
> I-002 is not the problem, and requirements work carries on as framed.
> F-038: FR-014 (statement, source, example, oracle (9), dependencies,
> open questions), VER-024 (rule-found-wrong case) and RISK-002's
> treatment carry Q-079 a; komy records with the resume what the checker
> found, and the planner refuses the resume while a rule recorded as
> wrong has no re-checked and approved newer version (analyst reading).
> F-039: only an opening that counts as a visit under "Last visit, stated
> once" (in the decided design, DEC-008, the press of "Open my plan")
> starts a remake; komy's help opening and link previews never do; a
> visit while a remake is running starts no second request; after a
> failed remake the next visit starts the next attempt, a visit starts at
> most one, and at most 3 attempts are made for one plan in a Kenya day
> (analyst proposal) (FR-014 statement and oracle (8), VER-024). F-040: a
> remade final design that does not fit under the cap waiting until the
> next month is marked as an analyst reading of Q-074 A with Q-078 c in
> FR-008 (statement, open questions) and FR-014; RISK-002's treatment
> names Q-078 c; the "Wrong-plan report" glossary row in
> `01-stakeholders.md` cites Q-078 c; the Q-077 and Q-078 readings are
> listed for komy's approval brief in "Notes for the lead". Every changed
> node is in a recorded impact set (FR-014, VER-024, FR-008, RISK-002,
> OUTCOME-001).
> **Rework after review pass 010 (F-041), with Q-081 a.** komy answered
> "Q-081 a" (receipt "Q-081 a, push"; SRC-051; MANIFEST.md Questions row
> Q-081): when a rule is found wrong after a harm report (Q-079), a plan
> already shown to a farmer that used that rule shows a fixed notice that
> it used a rule since corrected, and is remade under the corrected rule
> at the farmer's next visit, cap and limits applying. FR-014 (statement,
> source, example, oracle (10) and (11), open questions) carries it: the
> notice is part of komy's Q-070 list of fixed wordings; the plan stays
> readable with the notice until it is remade; only a visit under "Last
> visit, stated once" after the resume starts the remake; the remake is
> paid and bounded as other remakes are (FR-008, FR-014's bound); the
> latest shown result (final design if shown, otherwise preliminary plan)
> is remade; a noticed preliminary plan cannot be confirmed until it is
> remade; plans that used only versions not found wrong are untouched; a
> final design made under the corrected version after a correction
> carries a fixed notice that it was made under corrected rules
> (analyst readings, listed for komy's approval brief). FR-008's remake
> text names shown-plan remakes (a shown final design's remake is paid
> wholly from the free room under the cap). The exception "A plan is
> wrong and the farmer complains", OUTCOME-001's guardrail in
> `00-brief.md` and the "Wrong-plan report" glossary row in
> `01-stakeholders.md` each carry one clause for Q-081 a. VER-024 has a
> shown-plan case, and RISK-002's treatment names the shown plans and
> what stays outside reach (a farmer who does not return; printed
> copies). The review pass 010 observation on FR-012 is answered in
> FR-014 without editing FR-012: every remake attempt counts in FR-012's
> daily and monthly counts as a plan requested, and a failed one as
> withheld or not made (analyst reading of FR-012's wording). Every
> changed node is in a recorded impact set (FR-014, VER-024, RISK-002,
> FR-008, OUTCOME-001).
> **Rework after review pass 011 (F-042 to F-044).** No new owner answer
> and no new reopen; every changed node is in a recorded impact set
> (FR-014, VER-024, FR-008, RISK-002). F-042: komy records the rule
> checker's finding as soon as the checker reports it, as a record of
> its own, separate from any resume attempt; from that record, every
> shown plan that used the version found wrong shows the Q-081 notice,
> during the pause; the Q-079 a resume refusal works from the same
> record; remakes still start only after the resume. This follows the
> plain meaning of Q-081 a and is not a new decision; it replaces the
> pass-009 and pass-010 reading that komy records the finding with a
> resume attempt (FR-014 statement, example, oracles (9) and (10);
> VER-024; RISK-002 treatment; approval-brief bullets). F-043: each
> plan's final design counts once in FR-010's monthly count
> (OUTCOME-001's 20 a month); a remade final design, shown or held, does
> not count again (analyst reading for komy's approval brief, in FR-014;
> FR-010 not edited). F-044: confirming a noticed preliminary plan shows
> one message at each stage: during the pause the same fixed message as
> any confirm during the pause; after the resume his next visit starts
> the remake, with the busy message only while it runs (FR-014 oracle
> (10), VER-024). Observations: FR-008's Source lists SRC-051; RISK-002
> names as a residual that a rule found wrong outside a harm pause gives
> shown plans no notice; "Notes for the lead" states plainly for the
> approval brief that remakes are exempt from FR-018's daily limits but
> bounded by FR-014's remake bound and the cap, and that remakes of
> shown final designs compete with new plans for the monthly cap.
> **Third Gate 2 reopen (FR-009, 2026-12-10).** komy reopened Gate 2
> after requirements v012 was approved (MANIFEST.md Invalidations,
> 2026-12-10T11:38:38Z; requirements v012 invalidated; impact set
> FR-009; receipt user-turn:2026-12-10-fr009-name-the-answer). Cause:
> his own browser submit on the live test copy was refused with the one
> general FR-009 message, which does not say which answer was refused.
> His words, written on line 25 of
> `evidence/I001-TASK-014/sitting.md`: "yes, make the message say which
> answer is wrong". komy then answered the questions proposed in this
> rework (receipt user-turn:2026-12-10-fr001-remove-under-200k; written
> copy on lines 26 and 27 of the same file): PQ-111 and PQ-112 "Yes,
> like that (Recommended)" (a heading line, then one line per wrong
> answer with the allowed range in the farmer's unit, his number not
> repeated, feet rounded as proposed); PQ-113 "Remove the choice" (the
> "under KES 200,000" budget band is taken off the form); PQ-114
> "\"Choose a listed budget\" (Recommended)" (heading line, then
> "Budget: choose one of the listed budgets."). The lead widened the
> reopen to FR-001, FR-009, VER-009 and VER-001 (MANIFEST.md
> Invalidations, 2026-12-10T11:43:45Z, 11:45:39Z and 11:51:45Z). Against
> v012: FR-001 lists two budget bands instead of three; v012's FR-009
> refused "the land or budget band" that "cannot fit the smallest
> house" with one general message, and the new FR-009 names each answer
> that does not fit with its own line; the former budget case is
> removed while the checked rules' lowest band is "KES 200,000 to
> 500,000", with a budget line kept for the case a later table change
> raises it; VER-009, which ran below-minimum fixtures only, now runs
> every FR-009 case in both languages; VER-001 also checks each field's
> choices. The fixed-texts example in "Kinds of number in a plan", the
> target process step 3 and the `01-stakeholders.md` glossary row
> "Budget band" no longer list the removed band. The limits themselves
> are not changed.
> **Rework after review pass 013 (F-045 to F-050).** F-045: the rules
> also refuse land that is in range but cannot hold the smallest house
> with the other places the plan needs, judged on its longer and
> shorter sides and the ground answer; FR-009 now has a "Land size"
> line for that, giving the smallest land for that ground answer
> (wording proposed as PQ-115), and its promise is narrowed: a value
> at each shown limit is accepted provided the other answers fit;
> every refusal names at least one answer. F-046: see above (budget
> line kept). F-047: step 3 and the glossary row fixed. F-048: VER-001
> checks choices. F-049: komy's words are cited by line (25, 26 and 27
> of `evidence/I001-TASK-014/sitting.md`) and by MANIFEST.md
> Invalidations rows; the oracle cases are numbered without gaps;
> PQ-111 to PQ-115 go into MANIFEST.md Questions through `pex.sh`
> (lead). F-050: the old budget value shows the heading line, the
> budget line and a line for any other wrong answer. Out of scope: the
> rename of "komy" to "the platform" on farmer-facing pages and SMS and
> the privacy-page contact line recorded on line 26 of the same file
> are a separate building task (T-032), outside this reopen.
> Every `Priority`, every RISK `Treatment`, `Likelihood` and `Impact`, and
> every number marked "analyst proposal" is the analyst's proposal; komy
> decides them at approval.
>
> **Deletion and backup limits, stated once** (Q-022, Q-038, Q-053, Q-056,
> Q-058, Q-060, Q-061; SRC-020, SRC-023, SRC-029, SRC-030, SRC-031,
> SRC-035, SRC-039). The plan is due for deletion 30 days after the
> farmer's last visit (defined under "Last visit" below). The deletion
> runs once a day, so the planner's live records remove it at the first
> daily run after those 30 days, and never later than 31 days after the
> last visit. **No copy of a plan exists anywhere in the platform, its
> planner records, backups, recovery archive and logs included, more than
> 31 days after the farmer's last visit** (Q-058 b, which keeps the Q-038
> promise "everything a farmer enters is gone within 31 days at most";
> Q-061 as re-answered after SRC-037, SRC-039, which limits the promise to
> the platform). Anthropic's copy is outside this promise and is stated
> separately and honestly in the notice (see "Anthropic's copy, stated
> once"). Server logs may keep a
> planner visitor's internet address for at most 7 days, and never keep
> his link or answers. "30 days" in Q-022, Q-053 and Q-060 (the "30-day
> deletion clock") is when the plan becomes due for deletion. "31 days" in
> Q-038, Q-058 and Q-061 is the latest moment any copy in the platform may
> still exist.
> These do not conflict; every "30 days" and "31 days" in these
> requirements is used in exactly these two senses. How backups meet the
> 31 days (for example keeping planner data out of the shared backups, or
> removing it from them in time) is a Gate 3 and Gate 4 matter; the limit
> and its check (VER-019) are set here.
>
> **Anthropic's copy, stated once** (Q-017, Q-038, Q-061, Q-065, Q-066;
> SRC-031, SRC-037, SRC-039, SRC-040; review F-024, superseded in part by
> the Gate 2 reopen; review F-025, F-027, F-028, F-029). Anthropic keeps each request the planner sends to Claude (the
> farmer's answers and the checked numbers, never a name, phone number,
> exact location, private link or internet address; FR-007) and each reply
> (the plan text) for its own keeping period. That copy is **outside** the
> platform's 31-day promise (Q-061, re-answered by komy after SRC-037,
> SRC-039). What Anthropic publishes (SRC-037, retrieved 2026-11-30,
> confidence medium): under standard keeping, requests and replies are kept
> for 30 days; items flagged by Anthropic's automated trust and safety
> systems may be kept for up to 2 years; copies the law requires are kept
> with no stated end; and these exceptions apply "regardless of
> arrangement", zero data retention included. No published page says the
> customer is told when an item is flagged or held. So:
> (1) **Which keeping arrangement is allowed** (Q-065 a, which updates
> Q-038; SRC-040; review F-025). Q-038's earlier phrase "shortest keeping
> setting" is replaced. SRC-037 found that an ordinary account has no
> setting below Anthropic's standard 30-day keeping; anything shorter
> needs Anthropic's approval. komy's answer: production uses exactly one
> of these two, and nothing else satisfies Q-038:
> (1a) Anthropic's **standard 30-day keeping** (SRC-037). An ordinary
> organization's Console has no "Standard data retention" setting to show
> it (SRC-041); before launch it is shown by komy's Q-067 record set (Q-067,
> SRC-044): the accepted Commercial Terms version and date; a dated Console
> capture showing no zero retention active, plus komy's statement that no
> grant exists; a dated copy of Anthropic's live retention page; and the
> planner workspace name. This is acceptable on its
> own; no application to Anthropic is needed before launch; or
> (1b) a **zero data retention arrangement that Anthropic has granted to
> komy in writing** (Legacy ZDR in SRC-037's terms). komy may apply for it;
> launch does not wait for it, and a refusal or no reply leaves production
> on (1a).
> Anthropic's Enterprise Frontier Safeguards arrangement is never used
> (Q-066, SRC-040), so (1b) never means that arrangement. Which of (1a) or
> (1b) production uses is recorded under LP-P7 (b), with the record of any
> application and Anthropic's reply. Gate 3 designs for whichever applies;
> it does not settle what "shortest" means.
> (2) **The notice sentence about Anthropic** (FR-011; Q-066, SRC-040;
> review F-028). komy confirmed this exact English wording (Q-066, receipt
> "Q-066 wording confirmed", SRC-040): "The plan text is written by
> Anthropic's AI, Claude. Anthropic normally keeps what it receives for 30
> days, may keep items its safety systems flag for up to 2 years, and
> keeps copies longer when the law requires. We never send your name or
> phone number." This is the sentence for (1a). (The earlier text called
> the wording "komy's words"; SRC-039 shows komy then chose only the label
> "option A", and the detail was the lead's statement of that option.
> Q-066 now gives his confirmation of the exact wording.) The notice
> never says that Anthropic's copy is gone within 31 days. The statement
> must be true for the terms, keeping arrangement, model and features
> production actually uses. Under (1b) the notice states whichever
> applies (Q-065 a), and komy answered Q-064 a at the v006 approval
> (MANIFEST.md Approvals, requirements/v006, "Q-064 a"): if Anthropic
> grants zero retention, the notice states that shorter period, not the
> confirmed 30-day sentence as an upper limit. The exact sentence for
> (1b) is written when a grant exists, and production moves to (1b) only
> together with it, translated and checked like the rest of the notice
> (LP-P3, LP-P4, LP-P7 b).
> (3) Farmers give no name or phone number (BR-005, FR-007), so what
> Anthropic keeps carries none.
> (4) The Kenyan lawyer checks the notice wording about Anthropic (LP-P4)
> and the transfer of planner answers from Kenya to Anthropic under the
> accepted terms (LP-P7). Anthropic's data processing addendum (DPA)
> brings in the EU standard contractual clauses "to the extent required by
> Applicable Data Protection Laws", with UK and Swiss addenda, but names no
> Kenya-specific transfer mechanism (SRC-037).
> (5) Anthropic's terms covering farmers' answers are accepted in writing
> and recorded before launch (LP-P7, BR-009). SRC-037 shows that the DPA
> is "incorporated into and forms part of" Anthropic's Commercial Terms,
> with no separate signature step mentioned; Q-017's "signed processing
> terms" is therefore read as "terms accepted in writing", by signature or
> by accepting the Commercial Terms with their DPA (analyst reading; komy
> may confirm at approval).
> (6) **No store komy owns holds planner data for Anthropic** (Q-066,
> SRC-040; review F-027). The only arrangement in SRC-037 that puts
> copies of requests and replies into storage the customer owns is
> Enterprise Frontier Safeguards (sealed copies in the customer's own
> bucket for up to 28 days, "old versions and some objects stay longer").
> komy answered that it is never used (Q-066). Neither allowed
> arrangement, (1a) or (1b), needs such a store (SRC-037). So no store
> that komy owns or controls holds planner requests or replies because of
> the Anthropic arrangement, and none sits outside Kenya for that reason
> ("Where planner data may sit"). Any arrangement that would need one is
> outside these requirements and would need a new data-owner answer.
> (7) **DEC-001 is superseded by DEC-011** (review F-029, F-032). The
> decision record DEC-001 was written on komy's withdrawn first Q-061
> answer (SRC-036, superseded by SRC-039): it aimed to make Anthropic's
> copy gone within 31 days, which SRC-037 shows no arrangement can do,
> and it predates Q-065 and Q-066. MANIFEST.md now records DEC-001 as
> superseded by DEC-011, which komy decided at Gate 3. DEC-001 does not
> apply to these requirements. This draft does not edit decision
> records.
> komy, as data-owner, owns LP-P7. What remains after these steps (flagged
> or legally held copies kept up to 2 years or longer, the platform not
> being told, and Anthropic possibly not keeping to its terms) is
> RISK-015.
>
> **Last visit, stated once** (Q-022; Q-060 answered a by komy, SRC-035;
> review F-018). The farmer's last visit is the latest time his
> plan page (preliminary plan or final design, including the confirm
> step and the printable form) was loaded through his private link by a
> person. These do **not** count as a visit and do not move the clock:
> (1) komy opening a link a farmer sent him for help (Q-048), made in the
> way the design provides for such help openings; (2) automated fetches,
> such as the link previews messaging apps make when a link is pasted into
> a chat, and any other program reading the page with no person; (3)
> opening a link after its plan is deleted; (4) restoring the plan from a
> backup, which keeps the last visit it had. Anyone else who opens a
> forwarded link counts as the farmer, because the planner cannot tell them
> apart (RISK-005). A visit during a harm pause counts, since existing
> links keep working then (Q-057).
>
> "Free", "public", "any farmer in Kenya", "add-on", "group buying
> unchanged" and "existing tests unchanged unless the final packet allows a
> change" are confirmed for I-002 (Q-034, SRC-026).
>
> Names used: **the planner** is the free public AI farm planner, a new tab
> inside the main platform, one website with the same sign-in and backups
> (Q-019, SRC-019). **Checked rules** are the fixed plan rules a qualified
> Kenyan livestock officer or vet writes or checks once and komy approves
> (Q-002). **Test copy** means local, staging, test and hosted-staging
> copies, which hold made-up data only. **The warning** is the Q-004 text.

## Current process
1. A farmer who wants to start or build a poultry unit asks komy, weekly by
   komy's account (SRC-006). How (phone, SMS, visit) and about what is
   unknown (Q-014).
2. komy answers from experience. No tool, guide or record is used that we
   know of (Q-014).
3. komy found inspiration in third-party images of a 1,500-layer house
   concept (SRC-007); these are not used as rules.
4. The platform has no planner, plan record or AI (SRC-012, SRC-015).

## Target process
1. The farmer opens the planner without signing in, from the "Farm
   planner" link on the public front page; signed-in roles also see it as a
   tab (Q-029, SRC-020). The front page is an existing page; adding this
   link changes it, as Q-029 allows (CON-001). Today no public page takes
   input from a visitor who is not signed in, other than the sign-in steps
   and the admin login, and the existing terms page needs sign-in (SRC-012),
   so everything the farmer must read, including the warning, is on the
   planner pages themselves.
2. The whole planner (form, notice, warning, plans and roadmap) is in
   English and Swahili (Q-015, SRC-025). He sees the warning (Q-004): "This is a preliminary guide, not a construction or veterinary plan. Have it checked by a qualified fundi, engineer and vet before building. We are not responsible for how it is built or used." Whether
   he must tick to accept it is open (Q-027). A professional translator
   writes the Swahili warning, the Kenyan lawyer checks both languages and
   komy approves (Q-042, SRC-025). Before he submits, the page also tells
   him what is kept, for how long, that his answers go to Anthropic's
   Claude, how backups and Claude's own keeping work, and the platform's
   existing privacy contact (FR-011; Q-036, Q-037, Q-038, SRC-023).
3. He enters, by fixed choices and numbers only: land size as the length
   and width of the space he can build on, in metres or feet (he picks)
   (Q-045, SRC-024), county (not his exact location), budget band (KES
   200,000 to 500,000; over KES 500,000; the earlier "under KES 200,000"
   choice was removed by komy, "Remove the choice", FR-001), target number of
   layers (layers only at first, Q-006), water source (piped, borehole,
   rain tank, none) and power (mains, solar, none) (Q-032, SRC-021). At
   komy's request (Q-055, SRC-030) the form also asks four fixed-choice
   questions: how the flock starts (day-old chicks; young growing birds;
   birds ready to lay; not sure), how warm the area is (hot; warm; cool
   highland; not sure), what the ground is like (flat and dry; sloping;
   gets wet after rain; not sure) and whether he has kept chickens before
   (first time; a few home chickens; kept layers). There is no free-text box, only fixed
   choices and numbers (Q-021). He is never asked for his name or phone
   number (Q-007, Q-010).
4. The checked rules work out the numbers (house size, number of birds that
   fit the land and the budget band, feed and water amounts, ventilation
   sizes, and the step-by-step timings; the budget band suggests a matching
   flock size without listing prices, Q-032) (Q-008). A qualified Kenyan
   livestock officer or vet writes or checks the bird, feed, water,
   ventilation and timing rules once and komy approves them (Q-002, Q-040);
   a qualified fundi or quantity surveyor checks the materials rules and the
   budget-to-birds table (Q-031, Q-033). Every kind of number a plan may
   contain, and its checker, is listed under "Kinds of number in a plan"
   below.
5. Claude writes the preliminary plan and roadmap around those numbers,
   explaining them, without changing them (Q-007, Q-008). The planner checks
   the text before showing it (FR-003).
6. The farmer sees the preliminary plan: layout and sizes only, the warning,
   and a clear note to have the structure designed and checked by a
   qualified fundi or engineer (Q-009). He gets a private link (Q-010).
   The preliminary plan contains one deep-litter layer house with its size
   and number of birds; a feed store, water point, manure shed and
   clean-entry point on a sketch with sizes; feed and water amounts; and an
   outline of the step-by-step plan. Deep litter only at first; no cages
   (Q-039, SRC-024). Plans leave out siting distances and county approval.
   Every plan carries a fixed note telling the farmer to check with his
   county, and the Kenyan lawyer checks that note (Q-043, SRC-030; BR-008).
   The four extra answers shape the plan only through the vet's checked
   rules (FR-016).
7. Within 30 days of his last visit he opens the private link, reviews the plan and confirms
   it (Q-001, Q-010).
8. The planner prepares the fuller final design and full roadmap: a printable layout
   drawing with sizes, a list of materials and the full step-by-step
   roadmap, with no prices (Q-005, SRC-020); materials quantities come from
   rules a qualified fundi or quantity surveyor checks once and komy
   approves (Q-031, SRC-021), and counts of feeders, drinkers, nest boxes
   and perches come from the vet's checked rules (see "Kinds of number in a
   plan"). All these checks are done before launch, so a farmer never sees
   an "approximate" label; such labels appear only on test copies while a
   rule set is still unchecked (Q-059, SRC-031). The roadmap follows the SMS tips rule in full: general husbandry
   only, no medicine, vaccine product, dose or diagnosis, and health problems
   referred to a registered vet or para-professional (Q-011, SRC-013); it may
   say "plan your vaccinations with a vet" (Q-011). Again with the warning and structure note.
9. 30 days after the farmer's last visit to the plan, his inputs and plans
   become due for deletion (Q-003, Q-010, Q-022, Q-053). The daily deletion
   run removes them the first time it runs after those 30 days, so never
   later than 31 days after the last visit (Q-038, SRC-023). No copy of
   the plan exists anywhere, backups and the recovery archive included,
   more than 31 days after the farmer's last visit (Q-056, SRC-030; Q-058,
   SRC-031). The notice says so. Server logs may keep a planner visitor's internet address for at
   most 7 days, as for the blog and academy, and never keep his link or
   answers (Q-038, Q-056). Claude runs on Anthropic's standard 30-day
   keeping, or on zero data retention if Anthropic grants it to komy;
   launch does not wait for that, and the notice states whichever applies
   (Q-038 as updated by Q-065 a, SRC-040). Anthropic's own copy is outside
   the 31-day promise: under the standard keeping the notice carries
   komy's confirmed sentence that Anthropic normally keeps what it
   receives for 30 days, may keep items its safety systems flag for up to
   2 years, and keeps copies longer when the law requires (Q-061, Q-066;
   SRC-037, SRC-039, SRC-040; see "Anthropic's copy, stated once").
10. komy pays the AI cost, capped at KES 25,000 a month (Q-012, raised at
    read-back, SRC-022). A plan starts only if it cannot push the month's
    spending past the cap. Every preliminary plan sets aside enough for its
    final design, so new preliminary plans pause, with a polite message
    until next month, once the room left covers only what is set aside;
    farmers who already hold a preliminary plan can still confirm and get
    their final design, and the cap stays exact (Q-024 as settled by
    Q-074 A, SRC-045; BR-006, FR-008). A start that produces no shown
    preliminary plan (busy, refused, no answer or failed check) gives back
    at once what it held beyond its actual cost and what it set aside for
    its final design, since an amount is set aside only for a plan that
    exists (follows from Q-074 A; review F-034). New plans are also limited
    per day (FR-018; Q-028, Q-069, Q-073). komy sets the exchange rate by
    hand and checks it against the bill (Q-049, SRC-022, SRC-026); when he
    changes it, the amounts held and set aside are re-valued at the new
    rate, and if they then no longer fit under the cap, the cap wins (see
    "Monthly cap reached"; analyst reading, review F-035).
    **How much of the cap waiting plans hold back (worked example, review
    pass 008 observation).** The figures are **design estimates** from the
    Gate 4 draft (`04-system-design.md`, "Capacity"), not approved and to
    be replaced by SPIKE-003; they use the designer's assumed rate of about
    KES 130 per US dollar, not komy's. The most a preliminary plan or a
    final design can cost is about KES 8 each; a preliminary plan is
    estimated to cost about KES 3.4 and a final design about KES 6.2. So
    each waiting preliminary plan holds back about KES 8. (a) If about 100
    preliminary plans are waiting at once, they hold back about KES 800,
    about 3 percent of the KES 25,000 cap; at the target of 20 final
    designs a month (A-002) the design puts the total under KES 1,000.
    (b) At the most the daily limit allows, 60 new plans every day with
    none confirmed, about 1,800 plans are waiting at once (60 a day for
    30 days), holding back about KES 14,400, about 58 percent of the cap,
    carried from month to month; farmers' return visits that keep plans
    alive longer would raise this. The month's own spending on those
    plans, at the estimated KES 3.4 each, is about KES 6,100, so recorded
    plus held back stays about KES 20,500 and new plans would not pause.
    (c) If instead every preliminary plan cost its full KES 8, the month
    would record about KES 480 a day, and new preliminary plans would
    pause during about day 23 of such a month (22 days x KES 480 = KES
    10,560, plus KES 14,400 held back, plus KES 16 for the next plan and
    its final design, is KES 24,976). This is the analyst's arithmetic on
    the design's estimates, for komy's approval brief. The month follows Kenya time
    (East Africa Time), as every day boundary in the platform does
    (SRC-012, config/settings/base.py). Anthropic's Console also offers a
    monthly spend limit for the organization and for each workspace; when
    it is reached, Anthropic refuses further requests until the limit is
    raised or the month changes (SRC-038). That limit counts in US dollars
    and Anthropic's months start at 00:00 UTC on the 1st, which is 03:00
    East Africa Time, 3 hours after the planner's own month starts
    (SRC-038, SRC-012). So in the first 3 hours of a Kenyan month,
    Anthropic may still be refusing requests under the previous month's
    limit while the planner's own check already allows plans. A limit in
    US dollars can also be reached before the planner's KES check stops
    anything, if the exchange rate komy sets by hand drifts from the real
    rate. The documentation does not say whether a request already running
    is cut off or how far spend can pass the limit before it takes hold
    (SRC-038). So it can serve as a second stop behind the planner's own
    check, not instead of it; whether and at what level to set it is a
    Gate 3 matter. When Anthropic refuses requests for any reason (its
    spend limit or tier cap, an expired key, a suspended account, an
    outage), the farmer sees the busy message and komy is alerted under
    FR-012 (review F-026).

## Exceptions and manual fallbacks
- **Inputs too small or out of range** (the length or width is outside
  its range or smaller than the smallest house, the land cannot hold the
  smallest house with the other places the plan needs, or the target
  number of layers is not a whole number inside the range the checked
  rules allow): the planner says so plainly, naming each answer that
  does not fit and what is allowed for it, and shows no plan; it never
  guesses (FR-009). The form no longer offers a budget band under KES
  200,000 (komy, "Remove the choice"), so the budget band cannot fail
  while the checked rules' lowest band is "KES 200,000 to 500,000"; if a
  later checked table raises it, FR-009's budget line applies. A submit
  that still sends the removed value is refused as a choice not on the
  list, with the line "Budget: choose one of the listed budgets."
  (FR-009). The smallest and largest values come from the checked
  rules (Q-002, Q-033). Fallback: the farmer asks komy, as today.
  Length and width given in feet are converted to metres before the rules
  are applied, and the plan shows sizes in the unit the farmer picked
  (Q-045; conversion and display unit are an analyst proposal).
- **Other birds:** cannot be asked for. The form has no bird-type field and
  no free-text box (Q-021, Q-032); the planner page states that it covers
  layers only (FR-001; Q-006). Broilers and kienyeji may be added later
  (Q-006). This replaces the earlier "other birds" exception, which could
  not happen (F-009).
- **Too many layers:** the planner plans for the most layers that fit the
  land and budget band and says plainly why (Q-046, SRC-024; FR-015).
- **Water source "none":** the plan adds the water storage the birds need
  and says a water source must be ready first (Q-046; FR-015).
- **Power "none":** the plan uses nothing that needs power (Q-046; FR-015).
- **"Not sure" on how the flock starts, how warm the area is, or the
  ground:** the plan uses the setting the vet's checked rules name for
  "not sure". The AI never guesses it (Q-055, SRC-030; FR-016).
- **Day-old chicks with power "none":** chicks need warmth. How warmth is
  given, and how long it lasts, comes only from the vet's checked rules,
  and the plan uses only what those rules allow without power. The AI
  never suggests a way to give warmth that the rules do not name (Q-046,
  Q-055; FR-016, RISK-013).
- **Ground that gets wet after rain, or sloping ground:** the sketch places
  the house, manure shed and water point as the vet's rules say. A note
  tells the farmer to have drainage checked by his fundi. The plan gives no
  foundation or raised-floor design, which is structural (Q-009, Q-055;
  FR-016).
- **Siting and county approval:** plans give no distances from
  neighbours, boundaries or water sources and no approval advice; every
  plan carries the fixed county note (Q-043; BR-008). A distance in AI text
  is not an allowed kind of number, so the check withholds it (FR-003).
- **AI unavailable or its text fails the check:** the farmer sees "The
  planner is busy, please try again later"; nothing that failed the check
  is shown (Q-020, SRC-020). Each withheld plan, and each plan not made
  because Anthropic refused or did not answer, is counted, with nothing
  about any farmer. komy is alerted if more than 1 plan in 4 is withheld
  by the check in a day (Q-041, SRC-025), if more than 1 plan in 4 is not
  made because Anthropic refused or did not answer in a day, and at once
  when Anthropic refuses because a spend limit or cap is reached, the
  prepaid credit is used up or billing fails (Q-068, SRC-043), the key
  is not accepted or lacks permission, or the account is suspended, and
  on any other refusal that is not one of the short failures FR-012
  lists, since such refusals last until someone acts (FR-012; the last
  two triggers were confirmed by komy at the v006 approval; the rule for
  unlisted refusals is an analyst proposal, review F-033). So neither a
  check that blocks every plan nor a refusal at Anthropic can go
  unnoticed.
- **Monthly cap reached:** the cap stays exact (Q-012, Q-049; Q-024 as
  settled by Q-074 A, SRC-045). Every preliminary plan sets aside enough
  for its final design. New preliminary plans pause, with the polite
  pause message, until the next month (Kenya time) once the room left
  under the cap covers only what is set aside for final designs; this
  can happen before the recorded cost reaches KES 25,000. A farmer who
  already holds a preliminary plan can still confirm it and get his
  final design, from the amount set aside for it (BR-006, FR-008). What
  is set aside for plans still waiting at the month change counts
  against the new month's cap. A start that produces no shown
  preliminary plan (busy, refused, no answer or failed check) keeps
  nothing set aside: its actual cost stays recorded, and the rest of
  what it held and the whole amount set aside for its final design are
  released at once (follows from Q-074 A; review F-034). When komy
  changes the exchange rate, every amount held or set aside is re-valued
  at the new rate (analyst reading of Q-074 A with Q-049, review F-035).
  Fallback when a final design still cannot be made: if an attempt at
  the final design fails (busy message) and what is left of its
  set-aside amount plus the free room under the cap does not cover
  another attempt, or a rate change has re-valued the amounts set aside
  so that they no longer fit under the cap, the cap wins: the farmer
  sees the polite pause message for his final design and can try again
  after the month changes; his preliminary plan and its confirm choice
  stay, under the usual 30-day rule (analyst reading of Q-074 A, review
  F-030, F-035). The pause message is one of the fixed wordings komy
  approves (Q-070).
- **Daily limit reached:** at most 5 new plans a day from one internet
  address and at most 60 new plans a day overall, by Kenya day (Q-028,
  Q-069, SRC-043). The per-address count may in practice let one address
  reach about 10 in a day, which komy accepted; the overall 60 stays
  exact (Q-073, SRC-044). Farmers sharing one internet address share
  its limit, so one farmer's plans can turn away another on the same
  connection (DEC-015). Every start that reaches the AI counts toward
  the overall 60, even if it produces no plan; only starts that produce
  a shown plan count toward the per-address 5 (analyst proposal for
  komy to confirm at approval, review F-036). So during an Anthropic
  outage, farmers retrying can use up the day's 60. When a limit is reached, the farmer sees a
  polite fixed message, in his language, that no new plan can be started
  today and that he can try again tomorrow; its English and Swahili
  wording is part of the fixed-wording list komy approves (Q-070). No AI
  request is made. Opening an existing plan, confirming it and getting
  the final design are not limited (FR-018). Fallback: the farmer tries
  again the next day, or asks komy, as today.
- **Private link lost:** with no name or phone kept, the plan cannot be
  recovered; the farmer starts again (Q-026 confirms whether that is
  acceptable).
- **Link opened after deletion:** the page says the plan has expired and
  invites the farmer to start again; nothing of the old plan remains
  (FR-004).
- **Link forwarded to someone else:** anyone holding the link sees the plan
  (RISK-005), and his visits count as the farmer's, so they keep the plan
  for another 30 days (see "Last visit"; Q-060, SRC-035).
- **Link pasted into a chat:** the messaging app may fetch the page to make
  a preview. That fetch is not a visit and does not keep the plan longer
  (see "Last visit"; Q-060, SRC-035).
- **Names or phone numbers typed in:** not possible; there is no free-text
  box (Q-021).
- **A plan is wrong and the farmer complains:** komy is the support contact
  (SRC-003); komy sees only counts and totals, never an individual plan (Q-023,
  SRC-021), so komy helps from what the farmer tells him. komy may open a
  farmer's plan link only when the farmer himself chooses to send it for
  help, and keeps no copy (Q-048, SRC-023); his opening does not move the
  deletion clock (see "Last visit"; Q-060, SRC-035). Wrong-plan reports are counted
  each month, with nothing about any farmer; any report of harm to people
  or birds pauses new plans and final designs until the rule checker has
  looked and, if a rule was found wrong, until the corrected version is
  re-checked and approved (Q-079 a, SRC-050; FR-017), while farmers can still open and read their existing plans; a
  farmer who confirms during the pause sees a polite fixed message and
  keeps his plan and the amount set aside for its final design; a plan
  or final design already being written when the harm report arrives is
  held back: the farmer sees the pause message, keeps his plan, and gets
  the result through his private link once the rule checker has looked
  and komy resumes; it is shown as written only if no rule it used was
  changed during the pause, otherwise it is made again under the
  corrected rule, with a new AI request and its cost; a plan already
  shown that used a rule found wrong shows a fixed notice that it used a
  rule since corrected and is remade under the corrected rule at the
  farmer's next visit after the resume, cap and limits applying (Q-047,
  SRC-025; Q-076 a, SRC-047; Q-077 b, SRC-048; Q-078 c, SRC-049; Q-081 a,
  SRC-051; FR-014).
- **A signed-in party uses the planner:** the plan is not joined to the
  party's account or session identity; it behaves exactly as for a visitor
  who is not signed in (FR-013).

## Kinds of number in a plan
Answers F-004 and F-020. BR-002 and FR-003 allow only these kinds of number
in a plan or roadmap, whether written in figures, in words (English or
Swahili, for example "three hundred" or "mia tatu") or in a mix ("3
hundred", "mia 3"). Each kind names its checker. Every checker does its
check before launch, not before the planning approvals (Q-050, SRC-026),
and the planner does not go public until every check is done (Q-059,
SRC-031; BR-009). The "approximate" labels named below therefore appear
only on test copies while a rule set is still unchecked; a farmer never
sees one (Q-059).

| Kind of number | Example | Comes from | Checker | State |
| --- | --- | --- | --- | --- |
| Bird density, house size, number of birds, feed and water amounts, water storage when water source is "none" | 300 birds in 60 square metres | checked rules | livestock officer or vet, komy approves (Q-002, Q-046) | decided |
| Sizes on the preliminary sketch (feed store, water point, manure shed, clean-entry point) | manure shed 3 m by 2 m | checked rules | livestock officer or vet, komy approves (Q-002, Q-039) | decided |
| Materials quantities (building materials) | number of iron sheets | checked rules | fundi or quantity surveyor, komy approves, before launch; on test copies "approximate; confirm with your fundi" while unchecked (Q-031, Q-059) | decided |
| Equipment counts in the materials list: feeders, drinkers, nest boxes, perches (and, when the flock starts as day-old chicks or young growing birds, the chick feeders and drinkers) | (made-up) 8 feeders and 6 drinkers for 300 layers | checked rules (birds per feeder, per drinker and per nest box, and perch length per bird) | livestock officer or vet, komy approves, before launch; these are feed, water and housing-per-bird rules, which Q-002 gives the vet; the fundi's or quantity surveyor's check (Q-031) covers building materials only (review F-020) | decided (analyst reading of Q-002, confirmed by komy at the v004 approval: MANIFEST.md Approvals, requirements/v004, "The four points are confirmed") |
| Suggested flock size from the budget band | (made-up) about 300 layers for KES 200,000 to 500,000 | budget-to-birds table | fundi or quantity surveyor, komy approves, before launch; on test copies "approximate; check costs locally" while unchecked (Q-033, SRC-024; Q-059) | decided |
| Ventilation sizes (openings, house height), for each warmth choice (hot, warm, cool highland, not sure) | (made-up) side openings 1 m high | checked rules | livestock officer or vet, komy approves (Q-040, Q-055; SRC-024, SRC-030) | decided |
| Step-by-step timings (ages in weeks, days between steps), for each flock-start choice | (made-up) "at 18 weeks" | a fixed, checked timeline | livestock officer or vet, komy approves (Q-040, Q-055; SRC-024, SRC-030) | decided |
| Brooding corner size, warmth period and feed amounts while young, when the flock starts as day-old chicks or young growing birds | (made-up) brooding corner 2 m by 2 m for 3 weeks | checked rules | livestock officer or vet, komy approves (Q-055, SRC-030) | decided |
| Placement on the sketch by ground type (no structural sizes) | (made-up) manure shed 10 m downhill of the house | checked rules | livestock officer or vet, komy approves (Q-055, SRC-030) | decided |
| Step numbers and counts of steps | "Step 3 of 8" | the roadmap's own order | none needed (Q-057, SRC-030) | decided |
| The farmer's own answers repeated back | "your budget band: KES 200,000 to 500,000" | the form | none needed (Q-057, SRC-030) | decided |
| Fixed texts (the warning, notice, county note, budget band labels) | "over KES 500,000" | approved fixed texts | lawyer checks the warning, the notice and the county note in both languages (Q-004, Q-016, Q-042, Q-043, Q-057) | decided |
| Siting distances (from neighbours, boundaries, water sources) | none: never shown | left out of plans | not applicable: withheld by FR-003 (Q-043, SRC-030) | decided |

## Where planner data may sit
Answers F-002, F-015, F-024 and F-027. Every place the farmer's answers, plans,
AI text, private link or visitor address may sit, and the limit for each.
Platform facts are cited from evidence records SRC-032 to SRC-034 (review
F-022). The researcher read those files from the platform repository's
working tree, with branch main at caa931d8; uncommitted changes could not
be ruled out (retrieval note in each record).

| Place | What may sit there | Limit | State |
| --- | --- | --- | --- |
| The planner's own records in the application database | answers, plans, AI text, link | due for deletion 30 days after the last visit; removed at the first daily run after that, never later than 31 days after the last visit (FR-006, NFR-003) | decided (Q-022, Q-038, Q-053) |
| Platform backups and point-in-time recovery archive (shared with the platform, Q-019; the platform's component list requires "backups_and_wal_archive", SRC-032; LP-1 asks for a Kenyan host with point-in-time recovery and LP-11 for a production restore drill, SRC-034) | copies of the above | no copy of a plan exists in any backup or recovery archive more than 31 days after the farmer's last visit (Q-058 b; keeps Q-038); restoring a backup does not reset a plan's last visit; the notice says so (FR-011). Because a plan may still be live up to 31 days after its last visit, a backup that holds planner data can in effect be kept only about one day, unless planner data is kept out of it or removed from it; how is decided at Gate 3 and Gate 4, without changing how the rest of the platform is backed up and restored (CON-001; RISK-014) | decided (Q-056, Q-058) |
| Web-server and application logs (the platform's component list requires "application_logs", SRC-032) | the visitor's internet (IP) address | never the link or answers (Q-038); the visitor's internet address at most 7 days, as for the blog and academy (Q-056, SRC-030) | decided |
| The platform's event log (append-only; entries kept 3 years and changed only by the retention run, SRC-033) | anything the planner writes to it | the planner writes no answer, plan text or link into it; follows from Q-038 ("everything a farmer enters is gone within 31 days at most"), since the event log keeps entries 3 years | decided (follows from Q-038) |
| The AI provider (Anthropic's Claude, Q-007) | each request (the farmer's answers and the checked numbers; never a name, phone number, exact location, private link or internet address, FR-007) and each reply (the plan text), for Anthropic's own keeping period | outside the platform's 31-day promise (Q-061, re-answered after SRC-037, SRC-039). Anthropic's published keeping: 30 days under standard keeping; flagged items up to 2 years; copies the law requires with no stated end, whatever the arrangement (SRC-037). Production uses Anthropic's standard 30-day keeping, or zero data retention granted to komy in writing; launch does not wait for zero retention (Q-038 as updated by Q-065 a, SRC-040). The notice states the keeping that applies; under the standard keeping it carries komy's confirmed sentence (Q-066, SRC-040; FR-011; "Anthropic's copy, stated once"). Launch condition: Anthropic's terms are accepted in writing and recorded, with the keeping arrangement production uses, and the Kenyan lawyer has checked the transfer from Kenya (LP-P7, VER-028); otherwise the planner does not go public (BR-009). What remains is RISK-015 | decided (Q-038, Q-061, Q-065, Q-066) |
| Any store komy owns or controls that would hold planner requests or replies because of the Anthropic arrangement (for example the customer-owned bucket that Anthropic's Enterprise Frontier Safeguards writes sealed copies to, SRC-037) | nothing | none exists: Enterprise Frontier Safeguards is never used (Q-066, SRC-040), and neither allowed arrangement needs such a store (SRC-037); so no komy-owned store outside Kenya holds planner data for this reason. An arrangement needing one would need a new data-owner answer (review F-027) | decided (Q-066) |
| Monthly counts (FR-010, FR-012, FR-014) | numbers only, nothing about any farmer | kept; holds no answers, link or address | decided (Q-023) |

## Approval preconditions
Answers F-008 and F-023. These must be true before the lead asks komy to approve the
requirements.
1. **Met.** Each "all suggestions" answer (Q-002 to Q-013, Q-019 to Q-023,
   Q-029, Q-031, Q-032) was read back to komy in groups and confirmed or
   changed: group A (Q-003, Q-007, Q-008, Q-009, Q-010; Q-051, SRC-027),
   group B (Q-002, Q-004, Q-006, Q-011, Q-019; Q-052, SRC-028), group C
   (Q-005, Q-013, Q-020, Q-021, Q-022; Q-053, SRC-029), group D (Q-023,
   Q-029, Q-031 confirmed; Q-012 changed to KES 25,000; Q-032 to be widened
   by Q-055; Q-054, SRC-022). Q-044, which asked for this read-back, is
   answered (SRC-030). The Q-004 read-back quoted the short form of the
   warning; komy confirmed the full wording (Q-057, SRC-030).
2. **Met.** Q-034 and Q-035 are answered (SRC-026, SRC-025).
3. **Met.** Every recorded blocking question is answered: Q-043, Q-055
   and Q-056 (SRC-030); Q-058 and Q-059 (SRC-031); Q-060 (SRC-035);
   Q-061 (re-answered after the Gate 2 reopen, SRC-039); Q-065 and Q-066
   (SRC-040); Q-074 (answered A, SRC-045). No blocking question is
   proposed.
   Every row in "Kinds of number in a plan" and "Where planner data may
   sit" has a decided state; the equipment-counts row rests on the
   analyst's reading of Q-002, which komy confirmed when he approved v004
   (MANIFEST.md Approvals, requirements/v004, receipt "I approve
   requirements v004 sha256:5b981555. The four points are confirmed").
   The small confirmations in Q-057 are given (SRC-030).
4. **Met.** Q-058 (what the 31-day backup limit counts from) is answered:
   from the farmer's last visit, so no copy exists anywhere after 31 days
   (SRC-031). Q-017 is answered: the planner goes public only once the
   platform's launch preconditions are met, including processing terms
   with Anthropic (SRC-031; LP-P6, LP-P7, BR-009; "signed" read as
   "accepted in writing", see "Anthropic's copy, stated once"). Q-059 is answered:
   every expert check is done before launch (SRC-031). A-003 is validated
   (SRC-031).
5. **Met.** Q-060 (what counts as a "last visit") is answered a by komy
   (receipt "Q-060 a, push", SRC-035). The answer matches the definition
   under "Last visit, stated once" word for word in substance, and the
   text cites it (review F-015, F-018, F-023).
6. **Met.** Q-061 (whether the 31-day promise covers Anthropic's copy)
   was first answered a (SRC-036). After SRC-037 showed that answer could
   never be met, komy reopened Gate 2 and re-answered it: the promise
   covers the platform only, and the notice states Anthropic's keeping
   honestly (receipt "Reopen I-002 requirements, option A, push",
   SRC-039). The text is aligned to the new answer ("Deletion and backup
   limits, stated once", "Anthropic's copy, stated once", target process
   step 9, "Where planner data may sit", LP-P7, BR-005, BR-007, BR-009,
   FR-006, FR-011, RISK-009, RISK-010, new RISK-015, VER-019, VER-020,
   VER-028).
7. **Met.** After review pass 005, Q-065 (what "shortest keeping
   setting" means after SRC-037) and Q-066 (the exact notice wording about
   Anthropic, and whether Enterprise Frontier Safeguards may be used) are
   answered: Q-065 a, Q-038 updated accordingly, Q-066 wording confirmed
   and safeguards never used (receipt "Q-065 a, Q-066 wording confirmed,
   safeguards no, push", SRC-040). The text is aligned ("Anthropic's copy,
   stated once" items (1), (2) and (6), target process step 9, "Where
   planner data may sit", LP-P7, FR-006, FR-011, RISK-010, RISK-015,
   VER-019, VER-020, VER-028). Q-064 is answered a at the v006 approval:
   if Anthropic grants zero retention, the notice states that shorter
   period ("Anthropic's copy, stated once" item (2)).

## Launch preconditions
The specialist checks are done before launch, not before the planning
approvals (Q-050, SRC-026). They do not hold up the requirements approval;
each must be done and recorded before the planner goes public. Every one
of them is a hard precondition: the planner does not go public with any
check outstanding, and "approximate" labels appear only on test copies
(Q-059, SRC-031). The planner also goes public only once the platform's
own launch preconditions are met, including processing terms with
Anthropic covering farmers' answers, accepted in writing (Q-017, SRC-031,
SRC-037; LP-P6, LP-P7). BR-009
states the rule. Answers F-014, F-016 and F-017. Recording the
specialists with `pex.sh specialist require` (required by: launch) is a
lead action.

| LP-P | Check | Specialist | Source | Verified by |
| --- | --- | --- | --- | --- |
| LP-P1 | Writes or checks the bird density, house size, sketch sizes, feed, water, water storage, ventilation and step-by-step timing rules; the equipment-count rules (birds per feeder, drinker and nest box, perch length per bird, and chick feeders and drinkers); also the rules for the four extra inputs: flock start (brooding corner, warmth and its period, young-bird feed, timings), warmth of the area (ventilation), ground type (placement on the sketch), and the setting used for each "not sure"; komy approves | qualified Kenyan livestock officer or vet | Q-002, Q-040, Q-050, Q-055, Q-059; equipment counts: analyst reading of Q-002 (F-020), confirmed by komy at the v004 approval (MANIFEST.md Approvals, requirements/v004) | VER-016, VER-028 |
| LP-P2 | Checks the materials-quantity rules and the budget-to-birds table; komy approves | qualified fundi or quantity surveyor | Q-031, Q-033, Q-050, Q-059 | VER-016, VER-028 |
| LP-P3 | Writes the Swahili warning, the Swahili privacy notice and the Swahili county note; komy approves | professional translator | Q-042, Q-057 (notice); county note: analyst reading, confirmed by komy at the v004 approval (MANIFEST.md Approvals, requirements/v004); see BR-008 | VER-017, VER-020 |
| LP-P4 | Checks the warning, the notice and the county note in English and Swahili, and the data handling, including the written exception for Claude handling answers outside Kenya. As part of the data-handling check, the lawyer also states whether ODPC registration (with the Office of the Data Protection Commissioner, Kenya's data regulator) and a DPIA (data protection impact assessment) are needed before the planner launches, given that the planner sends personal data abroad and that the platform's own build treats both as outside the build, gating financing only (SRC-034). If the lawyer says either is needed, whether it becomes a launch precondition is komy's decision | Kenyan lawyer | Q-004, Q-016, Q-036, Q-042, Q-043, Q-050; ODPC registration and DPIA: analyst reading of Q-016 (review pass 003 observation), confirmed by komy at the v004 approval (MANIFEST.md Approvals, requirements/v004) | VER-017, VER-020 |
| LP-P5 | Reviews the medicine and dose texts in the NFR-006 test set | qualified Kenyan livestock officer or vet | Q-041 | VER-023 |
| LP-P6 | The platform's own launch preconditions LP-1 to LP-11 (including LP-6a and LP-6b) are met and recorded, as the platform rule "No real farmer, party or personal data may enter any environment until the packet's launch phases are met" requires (SRC-009). SRC-034 quotes LP-1, LP-4, LP-5, LP-6a, LP-6b and LP-11. LP-2, LP-3 and LP-7 to LP-10 are in the same section of the platform's evidence file but are not quoted in any record yet; a record quoting them is still needed (see "Notes for the lead") | none (komy's own steps as platform owner) | Q-017, Q-036; SRC-034 for the quoted items | VER-028 |
| LP-P7 | (a) Processing terms with Anthropic that cover farmers' planner answers are accepted in writing and recorded, naming the version and date accepted: by signature, or by accepting Anthropic's Commercial Terms, into which the DPA is incorporated by reference with no separate signature step (SRC-037). (b) komy's dated check records: (i) which keeping arrangement production uses, exactly one of "standard 30-day keeping" or "zero data retention granted by Anthropic", the latter with Anthropic's written grant and its date (Q-038 as updated by Q-065 a, SRC-040; "Anthropic's copy, stated once" item (1)); standard keeping is shown by this record set (Q-067, SRC-044): the accepted Commercial Terms version and date; a dated Console capture showing no zero retention active, plus komy's statement that no grant exists; a dated copy of Anthropic's live retention page; and the planner workspace name (an ordinary organization's Console has no "Standard data retention" setting to show, SRC-041); (ii) whether komy applied to Anthropic for zero retention and, if he did, the date and Anthropic's reply so far (granted, refused or no reply); no application is required for launch; (iii) that no Enterprise Frontier Safeguards arrangement and no komy-owned storage for Anthropic's sealed copies is set up (Q-066); (iv) that the notice sentence about Anthropic shown in production is word for word the sentence for the arrangement in use: under standard keeping, komy's confirmed Q-066 sentence; under granted zero retention, a sentence stating that shorter period (Q-064 a, at the v006 approval), approved, translated and lawyer-checked; and (v) that this sentence is true for the accepted terms and for the arrangement, model and features production uses, compared on the date of the check with Anthropic's live retention pages (the comparison with live pages is an analyst proposal, since SRC-037 is medium confidence). The check is repeated, and recorded again, whenever the arrangement changes. (c) The Kenyan lawyer's dated check of the transfer of planner answers from Kenya to Anthropic under the accepted terms is recorded; the DPA names the EU standard contractual clauses with UK and Swiss addenda and no Kenya-specific transfer mechanism (SRC-037). If the lawyer's check does not clear the transfer, LP-P7 is not met and what follows is komy's decision. The platform's LP-4 asks for processor terms only for the host, the ledger stores and the SMS aggregator (SRC-034), so these terms are an addition, not part of LP-4 | Kenyan lawyer for (c), the same lawyer as LP-P4; owner: komy as data-owner, who accepts the terms and does check (b) | Q-016, Q-017 (SRC-031), Q-036, Q-038, Q-061 (SRC-039), Q-065 and Q-066 (SRC-040), Q-067 (SRC-044); facts SRC-037, SRC-041 | VER-028, VER-019, VER-020 |

LP-P5 is the analyst's reading of NFR-006's verification method, not a
separate owner answer. LP-P6 is not a specialist check, so it is not
recorded with `pex.sh specialist require`. LP-P7 is komy's own step except
for its part (c), the lawyer's transfer check, which falls to the Kenyan
lawyer already named for LP-P4 (Q-016: the lawyer checks the data
handling); both are verified by VER-028.

## BR-001 - Every plan carries the non-responsibility warning
Owning-gate: 2
Links: OUTCOME-001
Statement: Every preliminary plan and final design, on screen and in any form the farmer can keep, carries the warning in English and Swahili: "This is a preliminary guide, not a construction or veterinary plan. Have it checked by a qualified fundi, engineer and vet before building. We are not responsible for how it is built or used." A professional translator writes the Swahili text, a Kenyan lawyer checks both languages once before launch, and komy approves.
Source: SRC-002 (Q-001), SRC-019 and SRC-028 (Q-004), SRC-025 (Q-042), SRC-030 (Q-057, full wording confirmed)
Rationale: komy wants it clear that plans are guidance, not a guaranteed or certified construction design.
Owner: risk-owner
Priority: must
Consequence-of-omission: A farmer may treat a plan as guaranteed and hold komy responsible for losses.
Example: Given a farmer's preliminary plan, when it is shown or saved, then the warning is visible on it.
Acceptance-oracle: On every plan screen and every saved or printed form of a made-up plan, the approved warning text appears word for word in English and in the translator's Swahili text that komy approved, and the lawyer's check of both languages is recorded before launch (launch precondition LP-P3, LP-P4).
Assumptions: none
Dependencies: the translated and approved Swahili warning (launch precondition LP-P3)
Open-questions: Q-027

## BR-002 - Checked rules set every number; the AI only explains
Owning-gate: 2
Links: OUTCOME-001
Statement: A qualified Kenyan livestock officer or vet writes or checks the fixed rules once (bird densities, house sizes, sketch sizes, feed, water, ventilation sizes, step-by-step timings, the equipment counts of feeders, drinkers, nest boxes and perches, and how each of the four extra inputs of Q-055 and each "not sure" changes them), a qualified fundi or quantity surveyor checks the materials-quantity rules and the budget-to-birds table once, and komy approves them, all before launch; the planner does not go public until every one of these checks is done (BR-009). After launch, the vet or livestock officer re-checks every later change to the fixed rules he or she checks (the LP-P1 list), and the fundi or quantity surveyor re-checks every later change to the materials-quantity rules and the budget-to-birds table (the LP-P2 list), and komy approves each, before any plan shown to a farmer uses the changed rule or table (Q-030, Q-075; FR-017). On test copies only, while a rule set is still unchecked, the materials list says "approximate; confirm with your fundi" and the suggested flock size says "approximate; check costs locally"; each label goes once its check is done, so a farmer never sees one. Every number in a plan or roadmap, whether written in figures or in words, is of a kind listed under "Kinds of number in a plan", comes from the source that table names, and has the checker it names. The AI only explains those numbers and writes the plan and roadmap around them.
Source: SRC-017 and SRC-027 (Q-008), SRC-019 and SRC-028 (Q-002), SRC-021 (Q-031, Q-032), SRC-024 (Q-033, Q-039, Q-040), SRC-026 (Q-050), SRC-030 (Q-055, Q-057), SRC-031 (Q-059); MANIFEST.md Questions row Q-030 (answered yes, receipt "group 3 confirmed, push"); SRC-046 (Q-075 yes); review F-017, F-020, F-031
Rationale: Wrong numbers can harm birds and waste the farmer's money; fixed rules can be checked, AI text cannot be relied on to.
Owner: product-owner
Priority: must
Consequence-of-omission: The AI could invent densities or sizes that overcrowd birds or overspend the farmer's money.
Example: Given the checked rules give 300 birds for a made-up 60 square metre area, when the AI writes the plan, then the plan says 300 birds, never another number.
Acceptance-oracle: For each made-up fixture, every number in the shown plan and roadmap, in figures, in words or mixed, in English and in Swahili, is of an allowed kind in "Kinds of number in a plan" and equals the value its source gives for those inputs; no number of any other kind appears; before the planner goes public, every rule set and table in use carries the check of the checker the table names (the livestock officer's or vet's check of the bird, sketch, feed, water, ventilation, timing and equipment-count rules; the fundi's or quantity surveyor's check of the materials rules and the budget table) and komy's approval, with none outstanding; no plan shown in production carries an "approximate" label (VER-016, VER-028); and after launch, no plan shown to a farmer uses a changed rule or table that lacks the re-check of the checker the LP-P1 or LP-P2 list names and komy's approval (FR-017, VER-029).
Assumptions: none
Dependencies: launch preconditions LP-P1 and LP-P2
Open-questions: none. Q-030 (the vet's rules) and Q-075 (the fundi's or quantity surveyor's rules and table, SRC-046) are answered yes (FR-017).

## BR-003 - Layout and sizes only, structure left to a qualified person
Owning-gate: 2
Links: OUTCOME-001
Statement: Plans give layout and sizes only, never a structural design (foundations, posts, roof trusses, walls that carry weight), and carry a clear note to have the structure designed and checked by a qualified fundi or engineer.
Source: SRC-017 (Q-009)
Rationale: Structure is the largest safety exposure; komy chose not to design it.
Owner: risk-owner
Priority: must
Consequence-of-omission: A farmer could build a structure from an unchecked design that fails and hurts people or birds.
Example: Given any plan, when it is shown, then it includes the structure note and no foundation, post, truss or wall specification.
Acceptance-oracle: A reviewer reading the plans for every made-up fixture finds the structure note on each and no structural specification.
Assumptions: none
Dependencies: none
Open-questions: none

## BR-004 - Preliminary plan first, final design only after the farmer confirms
Owning-gate: 2
Links: OUTCOME-001
Statement: The farmer first receives a preliminary plan; the fuller final design and full roadmap are prepared only after he confirms the preliminary plan.
Source: SRC-002 (Q-001)
Rationale: The farmer checks the rough plan fits before a fuller design is prepared.
Owner: product-owner
Priority: must
Consequence-of-omission: Farmers get full designs for plans they would have rejected, and AI cost rises.
Example: Given a preliminary plan not yet confirmed, when the farmer opens his link, then he sees the preliminary plan and a confirm choice, and no final design.
Acceptance-oracle: A final design exists only for made-up plans that were confirmed.
Assumptions: none
Dependencies: none
Open-questions: none

## BR-005 - Nothing identifying, county only, due for deletion 30 days after the last visit, no platform copy after 31
Owning-gate: 2
Links: OUTCOME-001
Statement: The planner never asks for a name or phone number; only the county, never the exact location, is used; a farmer's inputs and plans are kept only so he can return by a private link, and are due for deletion 30 days after his last visit to the plan (as defined under "Last visit, stated once") and removed at the first daily deletion run after the 30 days (never later than 31 days after the last visit); no copy of a plan exists anywhere in the platform, its planner records, backups, recovery archive and logs included, more than 31 days after the farmer's last visit; Anthropic's copy is outside this promise and is stated honestly in the notice (FR-011, "Anthropic's copy, stated once"); server logs keep a visitor's internet address for at most 7 days and never his link or answers; the form has no free-text box, only fixed choices and numbers; a plan is never joined to a signed-in party's account (FR-013); komy sees only counts and totals, never an individual plan, in the back office, the admin pages or anywhere else the platform shows him, except that he may open a plan link a farmer himself chooses to send him for help, keeping no copy.
Source: SRC-017 and SRC-027 (Q-003, Q-007, Q-010), SRC-020 and SRC-029 (Q-021, Q-022), SRC-021 and SRC-022 (Q-023), SRC-023 (Q-038, Q-048), SRC-030 (Q-056), SRC-031 (Q-058, A-003), SRC-035 (Q-060), SRC-039 (Q-061 re-answered after SRC-037; supersedes SRC-036); review F-015, F-018, F-021, F-023, F-024
Rationale: komy chose to keep as little about farmers as possible while allowing the two-step flow; the 31-day promise covers only what the platform controls, because no Anthropic arrangement ends every kept copy within 31 days (SRC-037).
Owner: data-owner
Priority: must
Consequence-of-omission: Farmer details would be kept or sent to the AI beyond what the data-owner allowed.
Example: Given a made-up plan last visited at 10:00 on 1 March and a made-up daily deletion run at 02:00 each day (East Africa Time), when no one visits it again, then it is due for deletion at 10:00 on 31 March, the run at 02:00 on 1 April removes it from the planner's records and its link shows "expired", and from 10:00 on 1 April (31 days after the last visit) no copy of it exists anywhere in the platform, backups, the recovery archive and logs included. Given the same plan, when a messaging app makes a link preview of it on 20 March, then its last visit stays 10:00 on 1 March.
Acceptance-oracle: The planner's form has no free-text, name, phone or exact-location field; after any daily deletion run, no stored plan's last visit is more than 30 days before that run, so none is ever kept more than 31 days after its last visit (same limit as NFR-003); at any moment, no backup or recovery-archive copy holds a plan whose last visit is more than 31 days before that moment (VER-019); Anthropic's copy is not part of this limit, and what the notice says about it is checked under FR-011 (VER-020); only a visit as defined under "Last visit, stated once" changes a plan's last visit (VER-004); no log entry on planner pages holds a link or answer, and none holds a visitor's internet address older than 7 days; no planner record holds a party or account id (FR-013); the back office and admin pages show komy no individual plan (FR-013).
Assumptions: komy does not read planner records by direct database access (A-003, validated by komy, SRC-031).
Dependencies: none (Anthropic's copy is handled by FR-011 and LP-P7)
Open-questions: none

## BR-006 - Free for farmers, AI cost capped at KES 25,000 a month
Owning-gate: 2
Links: OUTCOME-001
Statement: The planner is free for farmers; komy pays the AI cost up to KES 25,000 a month, never more, and the cap stays exact; every preliminary plan sets aside enough of the cap for its final design; a new preliminary plan starts only if the month's recorded cost, plus everything held or set aside for plans already started, plus the most the new plan and its final design can cost, stays within the cap; otherwise new preliminary plans pause until the next month (Kenya time) with a polite message, while every farmer who already holds a preliminary plan can still confirm it and get his final design within the cap; a start that produces no shown preliminary plan keeps nothing set aside, since an amount is set aside only for a plan that exists (follows from Q-074 A); komy sets the exchange rate by hand and checks it against the bill, and when he changes it the amounts held and set aside are re-valued at the new rate; if they then no longer fit under the cap, the cap wins: a farmer whose final design is not covered sees the pause message, tries again after the month changes, and keeps his plan (analyst reading of Q-074 A with Q-049, review F-035).
Source: SRC-001 and SRC-026 ("free", Q-034), SRC-017 and SRC-022 (Q-012, KES 25,000 at read-back), SRC-022 and SRC-026 (Q-049), MANIFEST.md Questions row Q-024 (answered yes, receipt "group 3 confirmed, push"), SRC-045 (Q-074 A: keep the cap exact, set aside enough for each final design, stop new preliminary plans earlier); review F-030
Rationale: A free public AI page must not run up costs komy cannot carry, and a farmer who got a preliminary plan should not be left without the final design he was promised (Q-024, Q-074 A).
Owner: sponsor
Priority: must
Consequence-of-omission: Uncapped cost from heavy use or misuse; or farmers who confirmed a preliminary plan are refused their final design at the cap.
Example: Given a made-up cap of KES 100, a most-per-preliminary-plan cost of KES 4 and a most-per-final-design cost of KES 6, KES 83 recorded and KES 12 set aside for two waiting preliminary plans, when a farmer starts a new plan, then he sees the pause message and no AI request is made (83 + 12 + 4 + 6 = 105, over 100); when one of the two waiting farmers confirms his plan, then his final design is made from the KES 6 set aside for it.
Acceptance-oracle: In a test copy with a lowered made-up cap and made-up most-costs: at every moment the month's recorded cost plus the amounts held and set aside is at most the cap, except straight after komy raises the exchange rate and re-valuation alone lifts it above (then no request starts until it fits again or the month changes); no new preliminary plan request is made when recorded cost plus amounts held and set aside plus the most a preliminary plan and its final design can cost would pass the cap, and the pause message shows; a start that produces no shown plan holds and sets aside nothing once it has ended; while new plans are paused, the first attempt at the final design for every waiting preliminary plan is made, except in that rate-change case, where the pause message shows and the plan stays; and the month's recorded cost never passes the cap (FR-008, NFR-005, VER-008).
Assumptions: none
Dependencies: none. Anthropic's Console monthly spend limit (SRC-038) may add a second stop at Anthropic's side; it counts in US dollars on UTC months, which start at 03:00 East Africa Time on the 1st, 3 hours after the planner's month, and does not replace this rule; a refusal from it alerts komy (FR-012) (see target process step 10). Daily limits on new plans (FR-018) keep misuse from using the cap early (RISK-006).
Open-questions: none. Q-024 is answered yes and reconciled with the exact cap by Q-074 A (SRC-045). The readings of Q-074 A listed under FR-008 go to komy's approval brief.

## BR-007 - Planner answers fall under the platform's privacy rules
Owning-gate: 2
Links: OUTCOME-001
Verification: VER-020
Statement: Planner answers are treated like other farmer information under the platform's privacy rules: the farmer is given a notice before he submits, the planner has a stated lawful basis, the farmer's privacy rights apply through the platform's existing privacy contact, and a written exception to the platform's Kenya-only rule (SRC-032) allows Anthropic's Claude to handle the answers outside Kenya; the Kenyan lawyer checks the notice (including what it says about Anthropic's keeping), the data handling and that exception before launch; processing terms with Anthropic covering farmers' answers are accepted in writing before launch; and the lawyer checks the transfer of the answers from Kenya to Anthropic under those terms, since Anthropic's DPA names no Kenya-specific transfer mechanism (SRC-037; LP-P7, BR-009).
Source: SRC-023 (Q-016, Q-036, Q-037), SRC-026 (Q-050), SRC-031 (Q-017), SRC-037 (DPA incorporated in the Commercial Terms; transfer clauses), SRC-039 (Q-061: the lawyer checks the wording); review F-016
Rationale: komy chose the protective reading for a sensitive initiative: the link, the visitor's address and the answers together may point to one person.
Owner: data-owner
Priority: must
Consequence-of-omission: Answers are kept and sent abroad with no notice, lawful basis or rights, and the platform's own Kenya-only rule is broken without a recorded exception (RISK-009).
Example: Given the planner ready for launch, when the data-owner reviews the privacy records, then the notice text with its lawful basis and contact, and the written exception for Claude carrying the lawyer's check, are both recorded.
Acceptance-oracle: Before launch, a written exception for Claude handling planner answers outside Kenya, carrying the Kenyan lawyer's check, is recorded; the approved notice (FR-011) names the lawful basis and the platform's existing privacy contact; the lawyer's check of the notice and the data handling is recorded; the processing terms with Anthropic covering farmers' answers, accepted in writing, are recorded with their version and date; and the lawyer's check of the transfer of planner answers from Kenya to Anthropic under those terms is recorded (LP-P7, VER-028).
Assumptions: none
Dependencies: launch preconditions LP-P4 and LP-P7
Open-questions: none. How a farmer with no name on file shows that a plan is his when he makes a rights request is a Gate 3 design matter, not an open business question.

## BR-008 - Plans leave out siting and county approval, with a fixed county note
Owning-gate: 2
Links: OUTCOME-001
Verification: VER-017, VER-026
Statement: Plans give no siting distances (from neighbours, boundaries or water sources) and no advice on county building approval. Every preliminary plan and final design, on screen and in any form the farmer can keep, carries a fixed note in English and Swahili telling him to check with his county before building. The Kenyan lawyer checks the note before launch, and komy approves it. Proposed wording, for komy and the lawyer to settle: "Check with your county about building approval and distances from neighbours, boundaries and water sources before building."
Source: SRC-030 (Q-043); SRC-025 (Q-015, both languages); review F-007
Rationale: komy chose to keep plans simple and tell the farmer clearly, rather than bring in siting rules and another specialist.
Owner: risk-owner
Priority: must
Consequence-of-omission: A farmer builds too close to neighbours or water, or without county approval, believing the plan covered it (RISK-011).
Example: Given any made-up plan, when it is shown or printed, then the county note is on it and no distance from a neighbour, boundary or water source appears.
Acceptance-oracle: On every plan screen and every saved or printed form of each made-up plan, the approved county note appears word for word in English and in Swahili, and no siting distance appears; the lawyer's check of the note in both languages and komy's approval are recorded before launch (LP-P3, LP-P4).
Assumptions: none
Dependencies: launch preconditions LP-P3 and LP-P4; the note's final wording
Open-questions: none. The note's exact wording is approved with the warning before launch, as Q-043 gives the lawyer the check. The proposed wording is the analyst's and is not yet decided.

## BR-009 - The planner goes public only when every launch precondition is met
Owning-gate: 2
Links: OUTCOME-001
Verification: VER-028
Statement: No real farmer's answers reach the planner, and the planner is not reachable by the public in production, until every launch precondition LP-P1 to LP-P7 is met and recorded: every expert check (the livestock officer or vet, the fundi or quantity surveyor, the professional translator and the Kenyan lawyer) is done, the platform's own launch preconditions LP-1 to LP-11 are met, and processing terms with Anthropic covering farmers' answers are accepted in writing, the Kenyan lawyer has checked the transfer of answers from Kenya under them, and komy has checked that the notice's statement of Anthropic's keeping is true for the terms and the setting production uses (LP-P7; Q-061). No unchecked rule set and no "approximate" label is ever used in production; those labels are for test copies only.
Source: SRC-031 (Q-017, Q-059); SRC-039 (Q-061, re-answered; supersedes SRC-036); SRC-037 (how Anthropic's terms are accepted, transfer clauses); SRC-009 (platform rule "No real farmer, party or personal data may enter any environment until the packet's launch phases are met"); SRC-034 (LP-1 to LP-11); SRC-026 (Q-050); review F-016, F-017
Rationale: komy chose to launch only when the platform's privacy steps and every expert check are done, so real farmers never get unchecked numbers and their answers never go to an outside service without accepted terms.
Owner: sponsor
Priority: must
Consequence-of-omission: The planner could go public with unchecked materials or flock numbers, or send real farmers' answers abroad before the platform's own privacy preconditions and terms with Anthropic exist, contrary to a recorded platform rule.
Example: Given every check done except the fundi's check of the budget-to-birds table, when komy asks to open the planner to the public, then the launch record shows LP-P2 outstanding and the planner stays closed to the public.
Acceptance-oracle: At the moment the planner first becomes reachable by the public in production, a record exists for each of LP-P1 to LP-P7 showing it done (with the specialist's or komy's check and date, the platform's LP-1 to LP-11 records, the accepted Anthropic terms with their version and date, komy's check that the notice's statement of Anthropic's keeping is true for them and for the production setting, and the lawyer's transfer check); no rule set in the production configuration lacks its named check; and no production page or plan can show an "approximate" label.
Assumptions: none
Dependencies: launch preconditions LP-P1 to LP-P7
Open-questions: none

## FR-001 - Planner form collects only allowed inputs
Owning-gate: 2
Links: BR-005, BR-004
Verification: VER-001
Statement: A public page in English and Swahili, reachable without sign-in, reached from a "Farm planner" link on the public front page and, for signed-in roles, a tab, collects exactly: land size as the length and width of the space the farmer can build on, each a number, in metres or feet (the farmer picks the unit), county from the list of Kenya's 47 counties, budget band (KES 200,000 to 500,000; over KES 500,000; the earlier "under KES 200,000" choice is removed, komy "Remove the choice"), target number of layers (a whole number), water source (piped, borehole, rain tank, none), power (mains, solar, none), how the flock starts (day-old chicks; young growing birds; birds ready to lay; not sure), how warm the area is (hot; warm; cool highland; not sure), what the ground is like (flat and dry; sloping; gets wet after rain; not sure) and whether he has kept chickens before (first time; a few home chickens; kept layers), using only fixed choices and numbers, with no free-text, name, phone, exact-location or bird-type field; the page states that it covers layers only (Q-006). The allowed smallest and largest length, width and target number of layers come from the checked rules (Q-002, Q-033); a value outside them gets the FR-009 message.
Source: SRC-001, SRC-017 and SRC-027 (Q-007, Q-010), SRC-019 and SRC-028 (Q-006, Q-019), SRC-020 and SRC-029 (Q-021), SRC-020 and SRC-022 (Q-029), SRC-021 and SRC-022 (Q-032), SRC-030 (Q-055), SRC-024 (Q-045), SRC-025 (Q-015); MANIFEST.md Invalidations row 2026-12-10T11:43:45Z (komy, receipt user-turn:2026-12-10-fr001-remove-under-200k: "Remove the choice", the "under KES 200,000" band taken off the form; written copy: line 26 of `evidence/I001-TASK-014/sitting.md`)
Rationale: The flow starts from what the farmer has, without identifying him.
Owner: product-owner
Priority: must
Consequence-of-omission: No plan can be prepared, or identifying details are collected.
Example: Given a visitor not signed in, when he opens the planner, then he sees the listed fields, with length and width and a metres-or-feet choice for the land, the four fixed-choice questions on flock start, warmth, ground and experience, the planner says it covers layers, and there is no field for name or phone.
Acceptance-oracle: A client with no session gets the form in English and in Swahili; its fields are exactly those listed (length, width, unit choice of metres or feet, county, budget band, target number of layers, water source, power, flock start, warmth of the area, ground, and experience with chickens, each with exactly the choices listed, so the budget band offers only "KES 200,000 to 500,000" and "over KES 500,000" and no "under KES 200,000"); there is no bird-type or free-text field; the page states it covers layers only; a length, width or target number of layers outside the range the checked rules give, or a target number of layers that is not a whole number, is refused with the FR-009 message.
Assumptions: Farmers can reach and use a web page on a phone with internet (A-001, open, validation owner product-owner); the platform today is SMS-first.
Dependencies: none
Open-questions: none

## FR-002 - Preliminary plan from checked numbers with AI explanation
Owning-gate: 2
Links: BR-002, BR-003, BR-004, BR-001
Verification: VER-002
Statement: For valid inputs, the planner computes the plan numbers with the checked rules, has Claude write the preliminary plan around them in the farmer's language (English or Swahili), and shows the plan with the warning and the structure note. The preliminary plan contains: one deep-litter layer house with its size and number of birds; a feed store, water point, manure shed and clean-entry point placed on a sketch with sizes; feed and water amounts; and an outline of the step-by-step plan. No cages. The plan carries the county note (BR-008) and reflects the four extra answers as FR-016 sets out.
Source: SRC-002, SRC-017 and SRC-027 (Q-001, Q-007, Q-008, Q-009), SRC-024 (Q-039), SRC-025 (Q-015), SRC-030 (Q-043, Q-055)
Rationale: The core of the request: a plan to start from what the farmer has.
Owner: product-owner
Priority: must
Consequence-of-omission: No planner.
Example: Given made-up inputs of 10 m by 6 m, Nakuru county, budget band KES 200,000 to 500,000, 300 target layers, borehole water, solar power, birds ready to lay, warm area, flat and dry ground and first time, when the farmer submits, then he sees a preliminary plan with a deep-litter house, a sketch with the feed store, water point, manure shed and clean-entry point, feed and water amounts and a step outline, whose numbers match the checked rules, with the warning, the structure note and the county note.
Acceptance-oracle: For each made-up fixture, the shown plan contains exactly the listed elements, its numbers equal the rule outputs, it names deep litter and no cages, and the warning, structure note and county note are present.
Assumptions: none
Dependencies: FR-001
Open-questions: none

## FR-003 - AI text is checked before it is shown
Owning-gate: 2
Links: BR-002, BR-003
Verification: VER-003
Statement: Before showing AI-written text, the planner checks that every number in it is of an allowed kind in "Kinds of number in a plan" and equals the value its source gives for those inputs. A number is a number for this check however it is written: in figures ("500"), in words in English ("five hundred") or in Swahili ("mia tano"), in a mix ("5 hundred", "mia 5"), or as a word that stands for an amount (for example "half", "double", "a dozen", "nusu", "mara mbili"). The check also confirms that the text contains no structural specification and no siting distance (Q-043), that it names no medicine, vaccine product, dose or diagnosis (the SMS tips rule in full, Q-011, Q-035, SRC-013), and that it names no payment or messaging-app term from the platform's existing banned list (for example "M-Pesa", "WhatsApp"; SRC-010; Q-041); text that fails is not shown, and the farmer sees "The planner is busy, please try again later". The same message shows when the AI service does not answer. Every withheld plan is counted (FR-012). The check meets the measured standard in NFR-006.
Source: SRC-013, SRC-017 and SRC-027 (Q-008, Q-009), SRC-019 and SRC-028 (Q-011), SRC-020 and SRC-029 (Q-020), SRC-025 (Q-015, Q-035, Q-041), SRC-030 (Q-043, Q-057); review F-019
Rationale: The AI may write numbers or details it was told not to, and it often writes numbers as words, especially in Swahili prose.
Owner: risk-owner
Priority: must
Consequence-of-omission: An AI-invented density or structural detail reaches the farmer.
Example: Given a stand-in AI that returns "keep 500 birds" or "weka kuku mia tano" when the rules give 300, when the plan is prepared, then that text is not shown; given one that returns "three hundred birds" or "kuku mia tatu" when the rules give 300, then the text may be shown.
Acceptance-oracle: With a stand-in AI returning a wrong number (in figures, in English words, in Swahili words or mixed), a number of an "open" kind, a structural specification, a siting distance, a way of giving chicks warmth that the checked rules do not name, a medicine name, a vaccine product name, a dose, a diagnosis or a banned payment or messaging-app term, the farmer never sees that text; a correct rule number written in figures, in words or mixed, in either language, a line saying "plan your vaccinations with a vet", a step number or the farmer's own answer repeated back may be shown; with a failing or silent stand-in AI the farmer sees only the busy message; and the check passes the NFR-006 test set.
Assumptions: none
Dependencies: FR-002
Open-questions: none

## FR-004 - Private link to return
Owning-gate: 2
Links: BR-004, BR-005
Verification: VER-004
Statement: With each preliminary plan the farmer gets a private link; opening it within 30 days of the last visit shows his plan and the confirm choice; after deletion it shows that the plan has expired and nothing of it. The planner records each plan's last visit exactly as defined under "Last visit, stated once": a load of the plan page through the link by a person moves it to that time (including during a harm pause and by anyone holding a forwarded link); komy's help opening (Q-048), automated fetches such as messaging-app link previews, openings after deletion, and restoring from a backup do not move it.
Source: SRC-017 and SRC-027 (Q-010), SRC-020 and SRC-029 (Q-022), SRC-023 (Q-048), SRC-030 (Q-057), SRC-035 (Q-060 a, the "last visit" definition); review F-018, F-023
Rationale: The two-step flow needs a way back without a name or phone, and the deletion clock must move only when the farmer really comes back.
Owner: product-owner
Priority: must
Consequence-of-omission: The farmer cannot confirm, so no final design is possible; or a plan is kept alive with no visit by the farmer, for example by link previews in a chat, longer than the data-owner allowed.
Example: Given a made-up plan created 10 days ago, when its link is opened in a person's browser, then the plan and confirm choice show and its last visit becomes that time; when a made-up link-preview fetch reads the same link, then its last visit does not change; given one deleted, then "expired" shows.
Acceptance-oracle: A fresh link shows the plan; a link after deletion shows only the expired message; on a test copy with a moved clock, a person's load of the plan page sets the last visit to that time, while a help opening made the way the design provides for komy, a fetch made the way messaging-app link-preview programs make it, an opening after deletion and a restore from a backup each leave the last visit unchanged.
Assumptions: none
Dependencies: FR-002
Open-questions: Q-026

## FR-005 - Final design and full roadmap after confirmation
Owning-gate: 2
Links: BR-004, BR-001, BR-002, BR-003
Verification: VER-005
Statement: When the farmer confirms his preliminary plan, the planner prepares, in his language, the fuller final design and full roadmap containing a printable layout drawing with sizes of the deep-litter house and the elements of the preliminary plan, a list of materials (building materials, and the counts of feeders, drinkers, nest boxes and perches, with chick feeders and drinkers when the flock starts young) and the full step-by-step roadmap, with no prices, all numbers from the checked rules named in "Kinds of number in a plan", the warning, the structure note and the county note (BR-008), and reflecting the four extra answers as FR-016 sets out. The roadmap follows the SMS tips rule in full: general husbandry only, no medicine, vaccine product, dose or diagnosis, and wherever it mentions bird health it refers health problems to a registered vet or para-professional (for example "plan your vaccinations with a vet").
Source: SRC-002 (Q-001), SRC-013, SRC-019 and SRC-028 (Q-002, Q-011), SRC-020 and SRC-029 (Q-005), SRC-021 and SRC-022 (Q-031), SRC-024 (Q-039, Q-040), SRC-025 (Q-015, Q-035), SRC-030 (Q-043, Q-055), SRC-031 (Q-059); review F-017, F-020
Rationale: The fuller design is what the farmer starts from.
Owner: product-owner
Priority: must
Consequence-of-omission: The farmer gets only a rough plan.
Example: Given a confirmed made-up plan, when the farmer opens his link, then the final design and roadmap show, with the warning and structure note.
Acceptance-oracle: For a confirmed fixture, the final design contains a printable layout drawing with sizes, a materials list and the roadmap, no price or KES amount for materials, the counts of feeders, drinkers, nest boxes and perches equal to the vet's rule outputs for the fixture's number of birds (and chick feeders and drinkers for a day-old or young-bird fixture), materials quantities marked "approximate; confirm with your fundi" only on a test copy whose materials rules are set as unchecked and never in the production configuration (BR-009), the warning, structure note and county note on the drawing and on the page, no medicine, vaccine product, dose or diagnosis in the roadmap, and every roadmap step about bird health referring to a registered vet or para-professional.
Assumptions: none
Dependencies: FR-004
Open-questions: none

## FR-006 - Deletion after 30 days
Owning-gate: 2
Links: BR-005
Verification: VER-006
Statement: Each farmer's inputs, plans, AI text and private link become due for deletion 30 days after the farmer's last visit to his plan (as defined under "Last visit, stated once"), and are removed from the planner's own records at the first daily deletion run after that, never later than 31 days after the last visit. Every other place planner data may sit is listed under "Where planner data may sit", each with its own limit: no copy of a plan exists in any backup or recovery archive more than 31 days after the farmer's last visit, and restoring a backup never resets a plan's last visit; server logs never keep the link or answers, and keep a planner visitor's internet address for at most 7 days; the planner writes no answer, plan text or link into the platform's event log; Claude runs on Anthropic's standard 30-day keeping or on zero data retention granted to komy (Q-038 as updated by Q-065 a), and Anthropic's copy, which is outside the 31-day limit, is stated honestly in the notice (FR-011, "Anthropic's copy, stated once"); no store komy owns holds planner requests or replies for Anthropic (Q-066). "Every store" means the platform's places in that list, no fewer; the AI provider row has its own limit.
Source: SRC-017 and SRC-027 (Q-003, Q-010), SRC-020 and SRC-029 (Q-022, Q-053), SRC-023 (Q-038), SRC-030 (Q-056), SRC-031 (Q-058), SRC-035 (Q-060), SRC-039 (Q-061 re-answered after SRC-037; supersedes SRC-036), SRC-040 (Q-065, Q-066, Q-038 updated); review F-015, F-018, F-024, F-025, F-027
Rationale: komy allowed keeping only for the return visit, and promised that everything a farmer enters is gone from the platform within 31 days at most (Q-038, kept by Q-058; limited to the platform by Q-061, SRC-039).
Owner: data-owner
Priority: must
Consequence-of-omission: Farmer inputs are kept longer than allowed, or the notice's promise is untrue because a backup still holds them.
Example: Given a made-up plan last visited 31 days ago, when the planner's records, the backups and the recovery archive of the test copy are searched, then nothing of it is found.
Acceptance-oracle: After the deletion run on a test copy, no plan whose last visit is more than 30 days before the run is found in the planner's records; at any moment checked, no backup or recovery-archive copy holds a plan whose last visit is more than 31 days before that moment, and a plan restored from a backup keeps the last visit it had; no planner-page log entry holds a link or answer, or a visitor's internet address older than 7 days; and for each place in "Where planner data may sit", the decided limit is met (VER-019).
Assumptions: none
Dependencies: none
Open-questions: none

## FR-007 - Only allowed fields go to the AI
Owning-gate: 2
Links: BR-005, BR-002
Verification: VER-007
Statement: What is sent to Claude contains only the allowed inputs (land length and width with their unit, county, budget band, target number of layers, water source, power, flock start, warmth of the area, ground and experience with chickens) and the checked-rule numbers, never a name, phone number or exact location.
Source: SRC-017 and SRC-027 (Q-007), SRC-024 (Q-045), SRC-030 (Q-055)
Rationale: The data-owner allowed sending farmer details to Claude only on these terms.
Owner: data-owner
Priority: must
Consequence-of-omission: Identifying details go to an outside service.
Example: Given a made-up request, when the planner calls the AI stand-in, then the recorded request holds only the allowed fields.
Acceptance-oracle: Every request recorded by the AI stand-in over the fixture set holds only allowed fields.
Assumptions: none
Dependencies: none
Open-questions: none

## FR-008 - Pause at the monthly cap
Owning-gate: 2
Links: BR-006
Verification: VER-008
Statement: The planner records the AI cost of each request in KES, converted at an exchange rate komy sets by hand and checks against the bill, kept recorded with the cost. Before each new preliminary plan it checks that the month's recorded cost, plus everything held or set aside for plans already started, plus the most the new plan and its final design can cost, stays within the KES 25,000 cap; if not, it makes no request, shows a polite pause message, and resumes new preliminary plans on the first day of the next month at midnight Kenya time (East Africa Time, the platform's time zone; SRC-012). When the check passes and the preliminary plan starts, the planner holds the most that preliminary request can cost and sets aside, against the cap, the most that plan's final design can cost; when the request ends, the hold is replaced by the request's actual cost. A start that produces no shown preliminary plan (the AI service is busy, refuses or does not answer, or its text fails the FR-003 check) leaves no plan for the farmer to confirm, so at that moment the rest of its hold beyond the actual cost incurred and the whole amount set aside for its final design are both released, and the actual cost stays recorded; this follows from Q-074 A, since an amount is set aside only for a plan that exists (review F-034). When a farmer confirms a preliminary plan, the first attempt at its final design is paid from the amount set aside for it, so it is made even while new preliminary plans are paused. An amount set aside is released when the final design is shown or the plan is deleted. Amounts set aside for plans still waiting at the month change count against the new month's cap (analyst reading of Q-074 A, review F-030). When komy changes the exchange rate, every amount held or set aside is re-valued at the new rate from that moment (analyst reading of Q-074 A with Q-049, review F-035). No request of any kind starts if it could take the month's recorded cost past the cap: an attempt at a final design, first or later, starts only if the amount set aside for it plus the free room under the cap (the cap minus the month's recorded cost and everything held or set aside, its own amount included) covers the most that attempt can cost at the current rate. So if a first attempt fails and what is left no longer covers another, or a rate change has re-valued the amounts set aside so that they no longer fit under the cap, the cap wins: the farmer sees the pause message for his final design and can try again after the month changes, and his preliminary plan and its confirm choice stay, under the usual 30-day rule. A result held back during a harm pause and made again after it because a checked rule it used was changed (FR-014; Q-078 c) is paid like this: a remade preliminary plan is a new request, checked and held as a new preliminary plan is, except that the amount set aside for its final design is already counted and is not set aside again; a remade final design is an attempt at a final design under the rule above, drawing on what is left of its set-aside amount plus the free room under the cap. A plan already shown to a farmer that used a rule or table later found wrong and is remade under the corrected one at his next visit (FR-014; Q-081 a, SRC-051) is paid in the same way, except that a shown final design's set-aside amount was released when it was shown, so its remake is paid wholly from the free room under the cap (analyst reading). If the remake does not fit, the cap wins as above: no request is made, the farmer sees the pause message, keeps his plan and its set-aside amount, and the remake is tried at his first visit after the month changes (analyst reading of Q-074 A with Q-078 c: for a remade final design this means a farmer who holds a preliminary plan waits until the next month for his final design, which trades against Q-074 A's promise that every farmer with a preliminary plan can still get his final design; for komy's approval brief). A remake that produces no shown result releases the rest of its hold beyond its actual cost but not the amount set aside for the plan's final design, since the plan still exists (analyst reading).
Source: SRC-017 and SRC-022 (Q-012), SRC-022 and SRC-026 (Q-049), MANIFEST.md Questions row Q-024 (answered yes, receipt "group 3 confirmed, push"), SRC-045 (Q-074 A); SRC-049 (Q-078 c, remakes after a harm pause); SRC-051 (Q-081 a, remakes of plans already shown); review F-030
Rationale: komy's cost limit stays exact, and every farmer who has a preliminary plan can still get his final design (Q-024 as settled by Q-074 A).
Owner: sponsor
Priority: must
Consequence-of-omission: Costs exceed what komy agreed to pay; farmers holding a preliminary plan are refused their final design at the cap; or amounts set aside for starts that never produced a plan stay set aside and pause new plans for real farmers.
Example: Given a made-up cap of KES 100, a most-per-preliminary-plan cost of KES 4, a most-per-final-design cost of KES 6, KES 83 recorded and KES 12 set aside for two waiting preliminary plans on 20 June, when a new farmer starts a plan, then he sees the pause message and no request is made (83 + 12 + 4 + 6 = 105); when one waiting farmer confirms, then his final design request is made from his KES 6, it costs KES 5, the record shows KES 88 spent and KES 6 set aside (94, within 100); on 1 July at 00:00 East Africa Time new preliminary plans resume, with the remaining KES 6 still set aside against July's cap. Given instead KES 60 recorded and KES 12 set aside, when a new start passes the check (60 + 12 + 4 + 6 = 82), then KES 4 is held and KES 6 set aside for it; when its text then fails the check after costing KES 3, then the farmer sees the busy message, KES 63 is recorded, the other KES 1 of the hold and its KES 6 are released at once, and recorded plus set aside is KES 75.
Acceptance-oracle: On a test copy with a lowered made-up cap and made-up most-costs: (1) at every moment, the month's recorded cost plus the amounts held and set aside is at most the cap, except straight after komy raises the exchange rate, when re-valuation alone may lift it above the cap; then no request of any kind starts until it is within the cap again or the month changes; (2) no new preliminary plan request is made when the check in the statement fails, and the pause message shows; (3) while new preliminary plans are paused, confirming any waiting preliminary plan makes its first final-design request, except in the rate-change case of (1), where the pause message shows for his final design and the plan and its confirm choice stay; (4) after a failed final-design attempt, another attempt is made only when the check still passes, and otherwise the pause message shows and the plan and its confirm choice stay; (5) an amount set aside is released when its final design is shown or its plan is deleted, and amounts for plans still waiting at the month change count against the new month; (6) for a preliminary start that produces no shown plan (busy, refused, no answer or failed check), its hold beyond the actual cost and the whole amount set aside for its final design are released at once, and its actual cost stays recorded; (7) the recorded month's cost never passes the cap; (8) each cost is stored with the rate used; (9) after komy changes the exchange rate, every amount held or set aside equals its most-cost at the new rate; (10) new preliminary plans resume at the month change in East Africa Time; and (11) a remake under FR-014 (Q-078 c) of a held preliminary plan holds the most a preliminary request can cost and sets nothing more aside, a remake of a held final design starts only if what is left of its set-aside amount plus the free room under the cap covers the most it can cost, a remake that does not fit makes no request, shows the pause message and keeps the plan and its set-aside amount, and a remake that produces no shown result keeps the plan's set-aside amount.
Assumptions: none
Dependencies: none. Anthropic's own spend limit, if set, refuses requests once reached (HTTP 400 for a limit komy sets, HTTP 429 at the account tier's cap; SRC-038); the planner treats such a refusal like any failed AI request (FR-003 busy message), komy is alerted (FR-012), and its own KES check still decides when to pause. Anthropic's month starts at 00:00 UTC on the 1st, which is 03:00 East Africa Time, so a limit or cap reached at Anthropic can still refuse requests for the first 3 hours of the planner's new month (SRC-038). The most a preliminary plan and a final design can cost are design figures (Gate 4).
Open-questions: none. Q-024 is answered yes and reconciled by Q-074 A (SRC-045). For komy's approval brief: the carry-over of set-aside amounts across the month change, the handling of a failed final-design attempt, and the re-valuing of amounts held or set aside when komy changes the rate (with the cap winning over a set-aside that no longer fits) are the analyst's reading of Q-074 A; a remade final design (FR-014, Q-078 c) that does not fit under the cap waiting until the next month is the analyst's reading of Q-074 A with Q-078 c; the release of everything held or set aside for a start that produces no shown plan follows from Q-074 A (an amount is set aside only for a plan that exists). komy may confirm or change each at approval.

## FR-009 - Plain message naming each answer that does not fit
Owning-gate: 2
Links: BR-002
Verification: VER-009
Statement: When the farmer's answers do not fit the checked rules, the planner makes no AI request, shows no plan, and shows a plain message in the farmer's language (English or Swahili): first the heading line "Some answers do not fit the rules, so the planner makes no plan:", then one line for each answer that does not fit, naming the answer and giving the range the checked rules allow for it (for example "Length: must be from 3 to 30 metres."). An answer does not fit when: (a) the length or width is outside the range the checked rules allow, or is smaller than the smallest house the checked rules allow (the house's length for the length, its width for the width); the line gives the range with the smallest house taken into account; (b) the target number of layers is not a whole number, or is outside the range the checked rules allow; (c) the length, width or target number of layers is empty or cannot be read as a number; (d) the length and width each fit under (a), but the land, judged on its longer and shorter sides and for the farmer's ground answer, cannot hold the smallest house together with the other places the plan needs (feed store, water point, manure shed and clean-entry point at their rule sizes and placement for that ground); the line names the land size and gives the smallest land, longer side by shorter side, that the checked rules can plan for with that ground answer (proposed wording "Land size: too small for the house and the other places the plan needs. The smallest land the planner can plan for here is about 8 by 4 metres.", PQ-115); or (e) the budget band is one the form offers but the checked rules' lowest band does not allow; the line names the budget and gives the smallest band the planner can plan for. The budget band cannot fail while the checked rules' lowest band is "KES 200,000 to 500,000", the lower of the two bands FR-001 offers since komy removed "under KES 200,000"; (e) applies only if a later checked table raises that lowest band, and its line is kept in the message set for that case. The land under (d) is judged only once the length and width each fit, so a farmer who corrects a length or width may next see the land-size line. Every answer that does not fit gets its line, not only the first, and no answer that fits gets one. Every refusal of the farmer's answers names at least one answer: the heading line never appears alone. The numbers come from the checked rules, never typed into the wording. Sizes are given in the unit the farmer picked (metres or feet); in feet, a smallest value is rounded up and a largest value rounded down to one decimal place. A value at each limit a line shows passes that line's check, provided the other answers fit; the land as a whole is then judged under (d). The farmer's own number is not repeated back, and the message repeats no free text (the form has none, FR-001). A submit that sends a budget band not on the form's list (for example "under KES 200,000" from a form opened before the change) is refused as a choice not on the list, with no AI request and no plan: the message is the heading line, then "Budget: choose one of the listed budgets." (PQ-114, komy), then a line for each other answer that does not fit (one line per wrong answer, PQ-112). The exact English and Swahili wordings, including the land-size line and the budget lines, join the list of fixed wordings komy approves (Q-070). The limits themselves are unchanged and come from the checked rules (Q-002, Q-033). (Birds other than layers cannot be asked for: the form has no bird-type field, FR-001. Asking for more layers than fit is not an error: FR-015.)
Source: MANIFEST.md Invalidations row 2026-12-10T11:38:38Z (komy, receipt user-turn:2026-12-10-fr009-name-the-answer: "yes, make the message say which answer is wrong", after his own browser submit on the live test copy was refused with the general message); MANIFEST.md Invalidations row 2026-12-10T11:43:45Z (komy, receipt user-turn:2026-12-10-fr001-remove-under-200k: "Yes, like that (Recommended)" to PQ-111 and PQ-112, "Remove the choice" to PQ-113); written copy: `evidence/I001-TASK-014/sitting.md` line 25 (the request), line 26 (PQ-111 to PQ-113) and line 27 (PQ-114: "\"Choose a listed budget\" (Recommended)", heading line then "Budget: choose one of the listed budgets."); review requirements-013 F-045 (the land-fit refusal, read from `apps/planner/engine.py` at Base-sha 8c5f960); SRC-017 and SRC-027 (Q-008), SRC-024 (Q-045, Q-046), SRC-043 (Q-070)
Rationale: The AI must not guess when the rules give no answer, and a farmer can only correct an answer he is told is wrong; komy's own refused submit did not say which one.
Owner: product-owner
Priority: must
Consequence-of-omission: The farmer gets an invented plan; or he is refused again and again without knowing which answer to change, and gives up or asks komy.
Example: Given made-up rules allowing a length of 2 to 30 m, a width of 1.5 to 12 m, a smallest house of 3 m by 2 m and 20 to 5000 layers, when a farmer submits 2.5 m by 6 m, 300 layers and "KES 200,000 to 500,000", then he sees the heading line and one line, "Length: must be from 3 to 30 metres.", no plan, and no AI request is made; when he submits 8 ft by 20 ft instead, then the one line names the length and gives "from 9.9 to 98.4 feet"; when he submits 2.5 m by 6 m and 150.5 layers, then he sees two lines, one for the length and one for the number of layers ("a whole number from 20 to 5000"), none for the width, and his 2.5 or 150.5 appears nowhere in the message. When he then submits 3 m by 6 m, 300 layers, flat and dry ground, then the length and width each fit, but the land cannot hold the smallest house with the other places, so he sees the heading line and one land-size line giving the smallest land as about 8 by 4 metres, and no line for the length or width.
Acceptance-oracle: On a test copy with made-up rules, each fixture below is submitted once in English and once in Swahili; for each, no plan is shown, the AI stand-in records no request, and the message shown is the approved heading line followed by exactly one line for each answer listed for that fixture and no other, each in its approved wording from komy's fixed-wording list (Q-070) in the page's language, with no number the farmer typed; no fixture shows the heading line alone. Each fixture is otherwise valid. One failing answer: (1) length below the range; (2) length above the range; (3) length inside the range but shorter than the smallest house's length; (4) width below the range; (5) width above the range; (6) width inside the range but narrower than the smallest house's width; (7) layers below the range; (8) layers above the range; (9) layers not a whole number; (10) length empty; (11) width that cannot be read as a number; (12) layers that cannot be read as a number; (13) length in feet shorter than the smallest house's length, where the line gives its range in feet, the smallest value rounded up and the largest rounded down to one decimal place; (14) length and width each fitting their own lines but land too small for the smallest house with the other places on flat and dry ground (with the test copy's made-up rules, 3 m by 6 m), where the one line names the land size and gives the smallest land for flat and dry ground, longer side by shorter side; (15) as (14) in feet, where the smallest land is given in feet, each side rounded up to one decimal place; (16) as (14) with a ground answer whose rules need more room (with the test copy's made-up rules, sloping), where the smallest land given is the one for that ground answer. Two failing answers: (17) layers not a whole number and length shorter than the smallest house's length, where the message has a line for each and none for the width. Budget: (18) budget band "under KES 200,000" sent with otherwise valid answers, where the one line is "Budget: choose one of the listed budgets."; (19) budget band "under KES 200,000" with layers not a whole number, where the message has the budget line and the layers line; (20) on a test copy whose made-up rules raise the lowest band to "over KES 500,000", budget band "KES 200,000 to 500,000", where the one line names the budget and gives "over KES 500,000" as the smallest band. For every line, each number equals the checked rules' limit for that answer in the farmer's unit (for the length and width under (a), the range and smallest house taken together; for the land, the smallest land for the fixture's ground answer); a value at each limit a line shows, with the other answers fitting, passes that line's check; and the smallest land shown, submitted with the same ground answer and otherwise valid answers, makes a plan.
Assumptions: none
Dependencies: FR-001 (the budget choices); the fixed-wording list (Q-070); the checked rules' ranges, smallest house, lowest band, and the sizes and placement of the other places by ground (Q-002, Q-033, Q-055)
Open-questions: PQ-115 (proposed, non-blocking; see "Open questions"). PQ-111, PQ-112, PQ-113 and PQ-114 are answered (MANIFEST.md Invalidations row 2026-12-10T11:43:45Z; `evidence/I001-TASK-014/sitting.md` lines 26 and 27); the lead records PQ-111 to PQ-115 as MANIFEST.md Questions rows.

## FR-010 - Count of final designs a month
Owning-gate: 2
Links: BR-004
Verification: VER-018
Statement: The planner counts final designs produced in each calendar month, a count with nothing about any farmer, so komy can see progress toward 20 a month; komy sees only counts and totals, never an individual plan.
Source: SRC-020 (Q-013), SRC-021 (Q-023)
Rationale: The success measure needs a count that survives the 30-day deletion.
Owner: sponsor
Priority: must
Consequence-of-omission: Success cannot be measured once plans are deleted.
Example: Given 3 made-up final designs in June, when komy views the count, then June shows 3, also after those plans are deleted.
Acceptance-oracle: After made-up plans are created and deleted, the monthly count still equals the number of final designs produced, and holds no inputs or links; signed in as komy, the back office and admin pages show the counts and no individual plan (FR-013).
Assumptions: none
Dependencies: FR-005
Open-questions: none

## FR-011 - The farmer is told what happens to his answers before he submits
Owning-gate: 2
Links: BR-005
Verification: VER-020
Statement: On the planner page, before the submit button, and readable without sign-in, a short notice in English and Swahili tells the farmer: what is kept (his answers and plans), for how long (until 30 days after his last visit, removed by the daily run within 31 days at most), that the platform keeps no copy anywhere, backups, the recovery archive and logs included, more than 31 days after his last visit, what counts as a visit (opening his plan through his link; anyone he forwards the link to also keeps it alive), that server logs keep his internet address for at most 7 days, that his answers go to Anthropic's Claude, an outside AI service that may handle them outside Kenya, that he is asked for no name or phone number, and, stated honestly and separately from the 31-day promise, Anthropic's keeping for the arrangement production uses (Q-038 as updated by Q-065 a: "the notice states whichever applies"). Under Anthropic's standard 30-day keeping, the English notice contains komy's confirmed sentence word for word (Q-066, SRC-040): "The plan text is written by Anthropic's AI, Claude. Anthropic normally keeps what it receives for 30 days, may keep items its safety systems flag for up to 2 years, and keeps copies longer when the law requires. We never send your name or phone number." Under zero data retention granted by Anthropic, the sentence is the one Q-064 settles, and production does not use that arrangement until that sentence is approved and checked like the rest of the notice. The notice also gives the lawful basis, his privacy rights, and the platform's existing privacy contact. The notice never says that Anthropic's copy is gone within 31 days. The existing terms page needs sign-in (SRC-012), so this notice is on the planner page itself. The professional translator writes the Swahili notice and the Kenyan lawyer checks it, including the wording about Anthropic, in both languages before launch.
Source: review F-001, F-015, F-018, F-024; SRC-012, SRC-017 and SRC-027 (Q-007, Q-010), SRC-020 and SRC-029 (Q-022), SRC-023 (Q-016, Q-036, Q-037, Q-038), SRC-025 (Q-015), SRC-030 (Q-056, Q-057), SRC-031 (Q-058), SRC-035 (Q-060), SRC-039 (Q-061 re-answered: the notice states Anthropic's keeping separately; supersedes SRC-036), SRC-040 (Q-066: komy's confirmed wording of the sentence about Anthropic; Q-065 a and the updated Q-038: the notice states whichever arrangement applies), SRC-037 (Anthropic's published keeping); review F-025, F-028
Rationale: A visitor who is not signed in has no other way to learn that his answers are kept and sent to an outside AI service.
Owner: data-owner
Priority: must
Consequence-of-omission: Farmers' answers are kept and sent abroad without them being told; the main compliance exposure of the initiative (F-001).
Example: Given a visitor not signed in, when he opens the planner form, then above the submit button he reads that his answers are kept until 30 days after his last visit, that the platform keeps no copy, backups included, more than 31 days after his last visit, that they go to Anthropic's Claude, and, with production on Anthropic's standard 30-day keeping, the sentence "The plan text is written by Anthropic's AI, Claude. Anthropic normally keeps what it receives for 30 days, may keep items its safety systems flag for up to 2 years, and keeps copies longer when the law requires. We never send your name or phone number.", and the platform's privacy contact.
Acceptance-oracle: A client with no session sees, before the submit button, the approved notice text word for word in English and in Swahili, naming what is kept, the 30-day due-for-deletion point, that the platform keeps no copy anywhere, backups, the recovery archive and logs included, more than 31 days after the last visit, what counts as a visit, the 7-day limit for internet addresses in logs, Anthropic's Claude, that no name or phone number is asked, the lawful basis, the farmer's rights and the platform's existing privacy contact; the sentence about Anthropic is word for word the one for the arrangement recorded under LP-P7 (b): with standard 30-day keeping, komy's confirmed Q-066 sentence; with granted zero data retention, the sentence Q-064 settles; no sentence of the notice says or implies that Anthropic's copy is gone within 31 days, or that Claude uses a "shortest" keeping setting; komy's dated check that the sentence about Anthropic matches the arrangement in use and is true for the accepted terms and that arrangement is recorded (LP-P7 b); the translator's Swahili text and the lawyer's check of the notice in both languages, including the wording about Anthropic, are recorded before launch.
Assumptions: none
Dependencies: launch preconditions LP-P3, LP-P4 and LP-P7 (the statement about Anthropic must be true for the accepted terms and the production setting)
Open-questions: none. Q-064 is answered a (at the v006 approval: MANIFEST.md Approvals, requirements/v006): if Anthropic grants zero data retention, the notice states that shorter period; the sentence itself is written, translated and lawyer-checked when a grant exists, and until then production stays on standard keeping with komy's confirmed sentence (reopen widened to FR-011's open-questions field, SRC-047)

## FR-012 - Withheld plans are counted and a high share alerts komy
Owning-gate: 2
Links: BR-002, FR-003, BR-006
Verification: VER-021
Statement: The planner counts, per day and per month, plans requested, plans withheld because the AI text failed the check, and plans not made because the AI service refused or did not answer, with nothing about any farmer; komy sees these counts with the FR-010 count. komy is alerted when (a) more than 1 plan in 4 requested in one day is withheld by the check (Q-041); (b) more than 1 plan in 4 requested in one day is not made because the AI service refused or did not answer (for example an outage); and (c) at once, on the first refusal, when Anthropic refuses a request because a spend limit or the account tier's cap is reached, the prepaid credit is used up or billing fails, the key is not accepted or lacks permission (including a key of an archived workspace), or the account is suspended, because such a refusal lasts until komy acts (for example adds credit) or Anthropic's month changes (SRC-038, SRC-042). The used-up prepaid credit case is komy's answer to Q-068 (yes, SRC-043). Anthropic publishes no HTTP status for an empty prepaid balance or an archived-workspace key (SRC-042). So alert (c) fires on every refusal from Anthropic that is not one of the short failures listed in the acceptance oracle, whether or not its form is listed there: a refusal in an unlisted form is treated as lasting (analyst proposal, review F-033; an extra alert is preferred to a missed one). The planner therefore need not tell one lasting form from another by its message, which Anthropic says can change (SRC-042); how it recognises the short failures is a design matter. Triggers (b) and (c) were first an analyst proposal (review F-026), using Q-041's 1-in-4 share for (b); komy confirmed them at the v006 approval (MANIFEST.md Approvals, requirements/v006, "komy confirmed the FR-012 alerts (b) and (c)").
Source: review F-005, F-010, F-026, F-033; SRC-020 and SRC-029 (Q-020), SRC-021 and SRC-022 (Q-023), SRC-025 (Q-041), SRC-038 (Anthropic's spend limit, tier cap and their refusals), SRC-042 (Anthropic's published refusal forms, including HTTP 403 `permission_error` and archived-workspace keys as lasting; no status for an empty prepaid balance), SRC-043 (Q-068: alert (c) also covers used-up prepaid credit); triggers (b) and (c): confirmed by komy at the v006 approval, with the credit case added by Q-068; the rule for unlisted refusals: analyst proposal (review F-033)
Rationale: A check that blocks every plan, or a refusal at Anthropic such as a reached spend limit, would otherwise stop the service silently, and the farmer would only see "busy".
Owner: risk-owner
Priority: must
Consequence-of-omission: The planner can stop serving farmers for weeks with nobody noticing.
Example: Given 8 made-up plan requests on one day and a stand-in AI whose text fails the check 3 times, when the day's counts are read, then they show 8 requested and 3 withheld, and komy is alerted (3 of 8 is more than 1 in 4). Given a stand-in AI that answers its first request of 2 June with the refusal Anthropic gives when a spend limit komy set is reached, when that request is made, then the farmer sees the busy message and komy is alerted then, without waiting for the day's share.
Acceptance-oracle: With a stand-in AI failing, refusing or not answering a known number of requests, the daily and monthly counts equal those numbers and hold no inputs, links or addresses; alert (a) fires exactly when the withheld share in a day passes 1 in 4; alert (b) fires exactly when the share of plans not made because the stand-in refused or did not answer passes 1 in 4 in a day; alert (c) fires on the first stand-in refusal in each lasting form, one at a time: spend limit komy set (HTTP 400 `invalid_request_error`, message starting "You have reached your specified API usage limits" or "You have reached your specified workspace API usage limits", SRC-038, SRC-042); tier cap (HTTP 429 `rate_limit_error` with `error.details.error_code` `enforced_spend_limit_reached` and no `retry-after`, SRC-038); billing failure (HTTP 402 `billing_error`, SRC-042); prepaid credit used up (Q-068, SRC-043), given once as HTTP 402 `billing_error` and once as HTTP 400 `invalid_request_error` with a credit-balance message such as "Credit balance is too low", since Anthropic publishes no status for it (SRC-042); key not accepted (HTTP 401 `authentication_error`, SRC-042); key lacks permission (HTTP 403 `permission_error`, SRC-042); account suspended (HTTP 400 with "This organization has been disabled", or `error_code` `organization_on_hold`, SRC-042); alert (c) also fires on the first stand-in refusal in a form in neither list (for example HTTP 404 `not_found_error`, or an HTTP status and error type that Anthropic does not publish); and alert (c) does not fire on a short failure: no answer or timeout, HTTP 429 `rate_limit_error` with `retry-after`, HTTP 500 `api_error`, HTTP 504 `timeout_error`, or HTTP 529 or 503 `overloaded_error` (SRC-042).
Assumptions: none
Dependencies: FR-003
Open-questions: none

## FR-013 - Plans are never joined to a signed-in identity, and komy sees counts only
Owning-gate: 2
Links: BR-005
Verification: VER-022
Statement: When a signed-in party uses the planner tab, the planner records nothing that joins the plan to that party's account, phone, role or session; the plan behaves exactly as for a visitor who is not signed in. The back office and the admin pages (config-admin) show komy only the counts of FR-010, FR-012 and FR-014, never an individual plan, its answers, AI text or link, and offer no way to list or search plans. komy sees a single plan only when a farmer himself chooses to send him its private link for help, by opening that link in the way the design provides for help openings, which shows the plan like any opening but does not move its deletion clock ("Last visit, stated once"; Q-060, SRC-035); nothing in the planner keeps a copy for him. Direct database access by the operator is not covered by any page and is recorded as an assumption.
Source: review F-011; SRC-012 (one role per session, admin login), SRC-017 and SRC-027 (Q-010), SRC-020 and SRC-022 (Q-029), SRC-021 and SRC-022 (Q-023), SRC-023 (Q-048), SRC-035 (Q-060)
Rationale: Q-010 asked for no name or phone and Q-023 for counts only; joining a plan to a signed-in account would identify the farmer through the account instead.
Owner: data-owner
Priority: must
Consequence-of-omission: A plan made in a signed-in session is quietly tied to a named party, contradicting BR-005.
Example: Given a made-up helper signed in, when he makes a plan from the tab, then the stored plan holds no account id or phone, and komy's back office shows the plan only as a count.
Acceptance-oracle: A plan made in a signed-in made-up session holds no account, party, phone, role or session id; signed in as komy, no back-office or admin page lists or opens an individual plan; the counts are shown.
Assumptions: komy does not read planner records by direct database access; this is not enforced by the planner (A-003, validated by komy, SRC-031).
Dependencies: none
Open-questions: none

## FR-014 - Wrong-plan reports are counted, and a harm report pauses new plans and final designs
Owning-gate: 2
Links: BR-002, BR-003
Verification: VER-024
Statement: komy can record each wrong-plan report a farmer makes to him as a count, with nothing about any farmer, and sees the monthly total with the FR-010 and FR-012 counts. When a report says people or birds were harmed, komy records it as a harm report. From then until the rule checker named in "Kinds of number in a plan" for the part concerned has looked and komy resumes the planner, the planner starts no AI request for a new preliminary plan and none for a final design (Q-047; Q-076 a, SRC-047). If the rule checker finds a checked rule or table wrong, the pause lasts until a corrected version of it has been re-checked and approved under FR-017, and komy cannot resume before then; if the checker finds no rule or table wrong, komy resumes as below (Q-079 a, SRC-050). So that this can be checked, komy records what the checker found as soon as the checker reports it, as a record of its own, separate from any attempt to resume: either that no checked rule or table was found wrong, or which ones were (if he has not recorded it before he resumes, he records it with the resume); while a rule or table recorded as found wrong has no newer version carrying FR-017's dated re-check and komy's approval, the planner refuses the resume and the pause holds (analyst reading of how Q-079 a is kept; review F-042). Because the corrected version then always replaces the wrong one during the pause, held results built on the wrong one are remade as below (Q-078 c). During the pause existing private links keep working: a farmer can still open and read his existing preliminary plan or final design, and such an opening counts as a visit ("Last visit, stated once"; Q-057, Q-076 a). A farmer who starts a new plan sees the polite pause message. A farmer who confirms his preliminary plan during the pause sees a polite fixed message, in his language; no AI request is made; he keeps his preliminary plan, its confirm choice and the amount set aside for its final design (FR-008), and he can confirm again once komy resumes. The English and Swahili wording of that message is part of the list of fixed wordings komy approves (Q-070). The pause does not change FR-008's cap rules: amounts set aside for waiting preliminary plans stay set aside during the pause and are released only as FR-008 says (when the final design is shown or the plan is deleted, including a plan deleted under the usual 30-day rule during the pause); a month change during the pause follows FR-008 (amounts set aside for waiting plans count against the new month's cap, and komy's exchange-rate changes re-value them as usual), but it does not end the harm pause, so new preliminary plans do not resume at the month change while a harm pause holds. After komy resumes, a final-design attempt is paid from its set-aside amount and checked exactly as FR-008 says. Where FR-008 and FR-018 say a final design is made while new preliminary plans are paused at the cap or limited daily, a harm pause still stops it (Q-076 a). A preliminary plan or final design whose AI request is already running when the harm report is recorded is held back (Q-077 b, SRC-048). When that request ends, the planner applies the FR-003 check as usual. A result that passes the check is kept but not shown while the pause holds: the farmer sees the polite pause message and keeps his plan; for a held preliminary plan the page also gives him his private link (FR-004), since with no name or phone kept it is his only way back (analyst reading). Opening his link during the pause shows the pause message in place of the held result (for a held final design, his preliminary plan with the pause message), and counts as a visit ("Last visit, stated once"). Once the rule checker has looked and komy resumes, what happens to a held result depends on whether a rule it used was changed during the pause (Q-078 c, SRC-049). The planner records with each result the version of each checked rule and table it used, the versions that FR-017's re-check records name. If none of them was replaced by a new version during the pause, opening his link shows the held result as it was written, with no new AI request. If any of them was replaced (analyst reading of "the rule it used": any checked rule or table the result used, since a plan draws on the whole rule set), the held result is never shown and is removed from the planner's records at the resume, and the plan is made again under the corrected rules, with a new AI request and its cost, at the farmer's next visit after the resume. Only an opening that counts as a visit under "Last visit, stated once" starts a remake (in the decided design, DEC-008, the press of "Open my plan"); komy's help opening (Q-048), link previews and any other automated fetch never start a remake and never show the removed result (analyst reading: the farmer is there to see it, and nothing is spent for a farmer who never returns or with no person present). A visit while a remake request for that plan is still running starts no second request; it shows the busy message, and his next visit after the remake has passed the check shows it (analyst reading). The remake is checked under FR-003 like any result and shown when it passes. Its cost follows FR-008: a remade preliminary plan is a new request under the cap with its own hold, and the amount already set aside for its final design is counted, not set aside again; a remade final design draws on what is left of its set-aside amount, topped up from the free room under the cap as FR-008 says for a later attempt. If the remake cannot fit under the cap, no request is made, the farmer sees the pause message and keeps his plan (his link, inputs, any confirm choice and the amount set aside), and the remake is tried at his first visit after the month changes (analyst reading of Q-074 A with Q-078 c: for a remade final design this means a farmer who holds a preliminary plan waits until the next month for his final design, which trades against Q-074 A's promise that every farmer with a preliminary plan can still get his final design; for komy's approval brief). If the remake's request ends without a result that passes the check, he sees the busy message as FR-003 says, its actual cost stays recorded and the rest of its hold is released, but the plan and the amount set aside for it are kept, since the plan already exists, and the next remake attempt starts only at his next visit (analyst reading). Repeated attempts are bounded: a visit starts at most one remake attempt, and at most 3 remake attempts are made for one plan in a Kenya day (from midnight East Africa Time); a visit after the third attempt of the day shows the busy message and starts no request until the next Kenya day (analyst proposal for komy's approval brief; every attempt's cost also stays under FR-008's cap). A remade preliminary plan is not a new plan for FR-018 and is not limited daily, as opening and confirming are not (analyst reading). A running request that ends without a result that passes the check (busy, refused, no answer or failed check) is handled exactly as FR-003, FR-008 and FR-012 say, and nothing is held. Cost and set-aside under FR-008 for a held result: its actual cost is recorded when its request ends, as for any request. For a held preliminary plan, the rest of its hold is released then, and the amount set aside for its final design stays set aside, because the plan exists and will be shown; a held plan is not one of FR-008's starts that produce no shown preliminary plan (busy, refused, no answer or failed check). For a held final design, its actual cost is paid from the amount set aside for it, as FR-008 says for a first attempt, and what is left stays set aside until the final design is shown to the farmer after komy resumes, or the plan is deleted. Held results and the amounts set aside for them follow FR-008's month-change and exchange-rate rules like those of waiting plans, and FR-006's 30-day deletion like any plan: a held plan not visited for 30 days is deleted, which releases what is set aside for it. Showing a held result whose rules did not change makes no AI request, so FR-008's check before a request does not apply to it. For FR-018, a held preliminary plan counts as a start that produced a shown plan, on the day it started (analyst reading). Plans already shown on a rule found wrong (Q-081 a, SRC-051; review F-041): from the moment komy records that the checker found a checked rule or table wrong, which he does as soon as the checker reports it and apart from any attempt to resume (above), every preliminary plan or final design already shown to a farmer that used the version recorded as wrong, by the versions the planner records with each result, shows a fixed notice, in the farmer's language, that the plan used a rule since corrected, each time it is shown. So the notice shows during the pause from that record, with no resume attempt needed; this follows the plain meaning of Q-081 a (a rule found wrong brings the notice) and is not a new decision (review F-042). Remakes still start only after the resume. The English and Swahili wording of that notice is part of the list of fixed wordings komy approves (Q-070). Until it is remade the plan stays readable through its link with the notice (analyst reading: Q-076 a keeps existing plans readable, and Q-081 a adds the notice, not a removal). It is remade under the corrected version at the farmer's next visit after the resume, as a held result whose rule changed is remade above, the cap and limits applying in the same way (analyst reading of "cap and limits apply"): no remake starts during the pause, since no AI request starts then; only an opening that counts as a visit under "Last visit, stated once" starts one, never komy's help opening, a link preview or any other automated fetch; a visit while the remake is running starts no second request and shows the busy message; at most one attempt is made per visit and at most 3 for one plan in a Kenya day; its cost follows FR-008 as for a remade preliminary plan or final design, and since a final design's set-aside amount is released when it is shown, the remake of a shown final design draws wholly on the free room under the cap; if the remake cannot fit under the cap, no request is made, the farmer sees the pause message and keeps his plan with its notice, and the remake is tried at his first visit after the month changes; a remake that fails keeps the plan with its notice, and the next attempt starts only at his next visit; a remade preliminary plan is not a new plan for FR-018. What is remade is the plan's latest shown result: its final design if one was shown, otherwise its preliminary plan (analyst reading). When the remake passes the FR-003 check it is shown without the notice that it used a rule since corrected and replaces the result it remakes, which is removed from the planner's records; any other shown result of the same plan that used the wrong version keeps the notice (analyst reading). A final design made under the corrected version for a plan whose earlier shown result used a version recorded as found wrong (a remade final design, including a held final design remade under Q-078 c, or a final design made from a remade preliminary plan) carries a fixed notice that it was made under corrected rules, so the farmer knows why its numbers may differ from his earlier plan; its English and Swahili wording joins the Q-070 list of fixed wordings (analyst reading for komy's approval brief, review F-041). While a shown preliminary plan carries the notice and has not been remade, confirming it starts no final-design request; the farmer confirms the remade plan once it is shown, so a final design is never made under the corrected version from a preliminary plan whose numbers he has not seen remade (analyst reading, review F-041). He sees one message for it at each stage (review F-044): a confirm during the harm pause shows the same polite fixed message as any confirm during the pause (above), and no other message; after the resume his next visit starts the remake as above, so he sees the busy message only while that remake request runs (or, as above, after a failed attempt or once the day's 3 attempts are used), the pause message if the remake cannot fit under the cap (a confirm of the noticed plan then shows the same pause message), and the remade plan, which he can confirm, once it passes the check (analyst reading). No new fixed wording is needed. Where a held final design is remade under Q-078 c and its shown preliminary plan used the wrong version, the final design is remade as above and the preliminary plan keeps the notice (analyst reading). A shown plan that used only versions not recorded as found wrong, including versions merely replaced during the pause, shows no notice and is not remade (analyst reading: Q-081 a concerns a rule found wrong). Remakes and FR-012 (review pass 010 observation): each remake attempt, of a held result or of a shown plan, counts in FR-012's daily and monthly counts exactly as a first request of the same kind does, as a plan requested and, if it fails, as withheld by the check or not made because the AI service refused or did not answer, so alerts (a) and (b) include remake attempts (analyst reading: FR-012 counts plans requested with no exception for remakes). Remakes and FR-010 (review F-043): each plan's final design counts once in FR-010's monthly count of final designs produced, the count behind OUTCOME-001's target of 20 a month: a remade final design, whether a shown final design remade under Q-081 a or a held final design remade under Q-078 c, does not count again, and a final design made from a remade preliminary plan counts only if no final design of that plan was counted before; a held final design counts once, when it is produced, as FR-010 counts final designs produced, whether it is later shown or remade (analyst reading for komy's approval brief; FR-010 is not edited).
Source: SRC-025 (Q-047), SRC-030 (Q-057), SRC-047 (Q-076 a: final designs also wait during a harm pause; farmers can still open and read their existing plans); SRC-048 (Q-077 b: a preliminary plan or final design already being written when a harm report arrives is held back; the farmer sees the pause message, keeps his plan and gets the result once the rule checker has looked); SRC-049 (Q-078 c: a held result is shown after the resume only if the rule it used was not changed during the pause, otherwise it is made again under the corrected rule, with a new AI request and its cost); SRC-050 (Q-079 a: if the rule checker finds a rule wrong, the pause lasts until the corrected rule version has been re-checked and approved under FR-017, then held results built on the old rule are remade); SRC-051 (Q-081 a: a plan already shown that used a rule later found wrong shows a fixed notice that it used a rule since corrected, and is remade under the corrected rule at the farmer's next visit, cap and limits applying); FR-017 (rule versions); "Last visit, stated once" (Q-060 a, SRC-035) and DEC-008 (which openings start a remake); SRC-043 (Q-070: fixed wordings as one two-language list); SRC-045 (Q-074 A, the set-aside amounts of FR-008); review F-010; review pass 008 observation "Harm pause and final designs"
Rationale: Success must not be reported while harm is being reported; a pause stops a wrong rule from reaching more farmers.
Owner: risk-owner
Priority: must
Consequence-of-omission: A rule that hurts birds or people keeps producing plans while komy waits for the checker.
Example: Given 2 made-up wrong-plan reports in June, then a harm report on 20 June, and a made-up farmer A holding a preliminary plan with a made-up KES 6 set aside for its final design, when a farmer starts a new plan on 21 June, then he sees the pause message and no AI request is made; when A opens his link on 21 June, then he reads his preliminary plan; when A confirms it, then he sees the fixed message from komy's list, no AI request is made, and his plan, its confirm choice and the KES 6 set aside stay; June's count shows 3 reports; on 1 July the pause still holds, no new preliminary plan starts, and A's KES 6 counts against July's cap; after komy resumes on 3 July, new plans start again, and when A confirms, his final-design request is made from his KES 6. Given instead, at the moment the harm report is recorded on 20 June, a made-up farmer B whose preliminary request is running with KES 4 held and KES 6 set aside for its final design, and a made-up farmer C whose final-design request is running from his KES 6 set aside, when B's request ends at a cost of KES 3 and C's at KES 5, both passing the check, then neither result is shown; B sees the pause message with his private link, KES 3 is recorded, the other KES 1 of his hold is released and his KES 6 stays set aside; C sees the pause message, KES 5 is recorded and C's other KES 1 stays set aside; after komy resumes on 3 July, B's link shows his preliminary plan and C's link shows his final design, with no AI request, and C's KES 1 is released when his final design is shown. If instead the vet's density rule both results used is replaced by a re-checked new version on 2 July (FR-017), then after komy resumes on 3 July neither held result is ever shown; when B opens his link, a new preliminary request is made under the new rule with its own KES 4 hold while his KES 6 stays set aside, and the remade plan is shown when it passes the check; when C opens his link, a new final-design request is made from his remaining KES 1 topped up from the free room under the cap, and if that room is too small, C sees the pause message, no request is made, his plan and KES 1 stay, and the remake is tried at his first visit after 1 August. Had the checker instead found the density rule wrong on 25 June, with its corrected version re-checked by the vet and approved by komy only on 2 July, komy records that finding on 25 June, when the checker reports it, with no attempt to resume; an attempt to resume before 2 July, for example on 28 June, would be refused, and the pause holds until 2 July (Q-079 a). When B's remake is running and he presses "Open my plan" again, no second request is made and he sees the busy message; when komy opens B's link for help, no remake starts. In that same case, given a made-up farmer D whose preliminary plan, shown on 10 June with KES 6 set aside, used the density rule found wrong, and a made-up farmer E whose final design, shown on 15 June, used it: when D opens his link on 26 June, during the pause and with no resume attempt made, he reads his plan with the fixed notice that it used a rule since corrected, no AI request is made, and when he confirms it he sees the same fixed message as farmer A and no final-design request starts; after komy resumes on 2 July, when D presses "Open my plan", a new preliminary request is made under the corrected rule with its own KES 4 hold while his KES 6 stays set aside, he sees the busy message only while it runs, and the remade plan is shown without the notice and is the one he confirms, and his final design then carries the fixed notice that it was made under corrected rules; when E presses "Open my plan", a final-design request is made from the free room under the cap, and his remade final design, once shown, carries the same notice; if that room is too small, E sees the pause message with his final design and the notice, no request is made, and the remake is tried at his first visit after 1 August (Q-081 a). A plan shown on 10 June that used no rule found wrong shows no notice and is not remade. Each of these remake requests counts as a plan requested in the day's FR-012 counts. E's final design was counted in June's FR-010 count and his remade one is not counted again; D's final design is counted once, in the month it is made.
Acceptance-oracle: On a test copy with made-up data and a moved clock: (1) recorded reports appear only as monthly counts with no inputs, links or addresses; (2) after a harm report is recorded and until komy resumes, no AI request starts for a new preliminary plan or for a final design: a new-plan submit shows the pause message, and confirming a waiting made-up preliminary plan shows the approved fixed message from komy's list (Q-070) while the plan, its confirm choice and the amount set aside for it stay unchanged; (3) during the pause an existing made-up preliminary-plan link and an existing made-up final-design link each still open and show their plan; (4) during the pause, the amounts set aside for waiting preliminary plans change only by the releases FR-008 names (for example a waiting plan deleted under the 30-day rule); a month change during the pause leaves the pause in place, starts no new preliminary plan, and counts the amounts set aside for waiting plans against the new month; (5) after komy resumes, new plans start again and confirming the waiting preliminary plan makes its final-design request from its set-aside amount under FR-008's checks; (6) when a harm report is recorded while a made-up preliminary-plan request and a made-up final-design request are running and each then ends with text that passes the check, neither result is shown while the pause holds, each farmer sees the pause message (the preliminary-plan farmer with his private link), each actual cost is recorded, the preliminary plan's hold beyond its actual cost is released and the amount set aside for its final design stays, and the final design's set-aside amount less its actual cost stays set aside; after komy resumes with none of the checked rules or tables they used changed during the pause, opening each link shows the held result with no new AI request, and the final design's remaining set-aside amount is released when it is shown; (7) a request running when the harm report is recorded that ends without a result that passes the check is counted and released exactly as FR-003, FR-008 and FR-012 say, and nothing of it is held; (8) when a checked rule used by both held results is replaced by a re-checked new version during the pause (FR-017), after komy resumes neither held result is ever shown or kept; the first visit to each plan (an opening that counts under "Last visit, stated once") makes a new AI request under the new version, while komy's help opening and a link-preview fetch of each link before that visit make no AI request and show no part of the removed result: the remade preliminary plan holds its own most-cost and sets nothing more aside, the remade final design starts only if what is left of its set-aside amount plus the free room under the cap covers its most-cost, and each remake is shown when it passes the check; when a remake does not fit under the cap, no request is made, the pause message shows and the plan, its confirm choice and its set-aside amount stay; when a remake's text fails the check, the busy message shows, its actual cost stays recorded and the plan and its set-aside amount stay; a second visit while a remake request is running makes no second request and shows the busy message; after a failed remake no request is made until the next visit, each visit makes at most one remake request, and a fourth remake attempt for one plan in one Kenya day is not made and the busy message shows; (9) when komy has recorded that the checker found a made-up checked rule wrong, whether in a record made with no resume attempt or with the resume, and no newer version of it carries FR-017's dated re-check and komy's approval, the resume is refused and, as in (2), no AI request starts for a new preliminary plan or a final design; once such a version is recorded, the resume succeeds and held results that used the wrong version are remade as in (8); when komy records that no checked rule or table was found wrong, the resume succeeds at once and (5) and (6) apply; (10) once komy has recorded that the checker found a made-up checked rule wrong, in a record made with no resume attempt, a made-up shown preliminary plan and a made-up shown final design that used the wrong version each show the approved fixed notice (Q-070) each time they are opened from that record on, during the pause, and during the pause no AI request is made for them; a made-up shown plan that used no version recorded as wrong shows no notice and is never remade; after the resume, the first visit to each noticed plan that counts under "Last visit, stated once" makes one remake request under the corrected version, while komy's help opening and a link-preview fetch make none; the remakes are paid, checked and bounded as in (8), the shown final design's remake starting only if the free room under the cap covers its most-cost; until a remake passes the check, the plan stays readable with its notice and confirming the noticed preliminary plan starts no final-design request: during the pause the confirm shows the approved fixed message of (2) and not the busy message, and after the resume the farmer sees the busy message only while the plan's remake request runs (or after a failed attempt or the day's third), and the pause message when the remake does not fit under the cap, a confirm of the noticed plan then showing the same pause message; once a remake passes, it is shown without the notice that it used a rule since corrected and the result it remakes is not kept, and a remade final design, and a final design made from the remade preliminary plan, each show the approved fixed notice that it was made under corrected rules; (11) every remake attempt in (8), (9) and (10) appears in FR-012's daily and monthly counts as a plan requested, and one that fails the check or is refused or not answered appears as withheld or not made, as for a first request of the same kind; and FR-010's monthly count of final designs rises by one for each plan's first final design produced, held or shown, and not for a remade final design.
Assumptions: none
Dependencies: FR-008 (the amounts set aside for waiting preliminary plans, and the cost and set-aside of held and remade results); FR-003 (the check a held or remade result passes); FR-004 (the private link by which a held or remade result is shown); FR-017 (the recorded versions of the checked rules and tables, and the re-check and approval that must exist before komy can resume after a rule is found wrong); "Last visit, stated once" and DEC-008 (which openings start a remake); the fixed-wording list (Q-070)
Open-questions: none. Q-076 is answered a (SRC-047); Q-077 is answered b (SRC-048); Q-078 is answered c (SRC-049); Q-079 is answered a (SRC-050); Q-081 is answered a (SRC-051). For komy's approval brief: the readings and the proposed bound on remake attempts marked in the statement.

## FR-015 - Too many layers, no water or no power still get a plan
Owning-gate: 2
Links: BR-002
Verification: VER-025
Statement: When the target number of layers is more than the land and budget band fit, the planner plans for the most layers that fit and says plainly why. When the water source is "none", the plan adds the water storage the birds need, from the checked rules, and says a water source must be ready before the birds arrive. When power is "none", the plan uses nothing that needs power and says so.
Source: SRC-024 (Q-046)
Rationale: The farmer still gets a useful plan, and every number still comes from checked rules.
Owner: product-owner
Priority: must
Consequence-of-omission: The building team would decide planner behaviour, or farmers with no water or power get nothing.
Example: Given made-up land that fits 300 layers and a target of 500, when the farmer submits, then the plan is for 300 layers and says the land and budget band fit no more than 300.
Acceptance-oracle: For a too-many-layers fixture the plan's bird number equals the most the rules allow and a reason is shown; for a water "none" fixture the plan shows the rule's water storage amount and the water-source-first message; for a power "none" fixture no element of the plan needs power and the plan says so.
Assumptions: none
Dependencies: FR-002
Open-questions: none

## FR-016 - The four extra answers shape the plan only through checked rules
Owning-gate: 2
Links: BR-002, BR-003, BR-005
Verification: VER-027
Statement: The plan uses the four extra answers as follows, with every number from the vet's checked rules. How the flock starts: for day-old chicks or young growing birds, the plan adds the brooding corner, how warmth is given and for how long, young-bird feed amounts and the longer timings the rules give; for birds ready to lay, the full laying house from the start. How warm the area is: ventilation sizes follow the rules for that choice. What the ground is like: the sketch places the house, manure shed and water point as the rules say for that ground, and for sloping ground or ground that gets wet after rain adds a note to have drainage checked by the fundi, with no foundation or raised-floor design. Experience with chickens: changes only the roadmap's wording and its learning steps, never a number. For every "not sure", the plan uses the setting the rules name for "not sure". With power "none" and young birds, warmth is given only in a way the rules allow without power. The four answers are kept, sent to Claude and deleted exactly like the other answers.
Source: SRC-030 (Q-055, Q-057); SRC-017 and SRC-027 (Q-008, Q-009); SRC-024 (Q-040, Q-046)
Rationale: komy asked for more useful inputs; each one changes what the plan shows, and none identifies the farmer.
Owner: product-owner
Priority: must
Consequence-of-omission: The extra answers are asked but ignored, or the AI decides warmth, ventilation or placement itself.
Example: Given made-up inputs with day-old chicks, a hot area, ground that gets wet after rain, first time and power "none", when the plan is prepared, then it shows the rules' brooding corner and warmth period with a no-power way of giving warmth from the rules, the hot-area ventilation sizes, the house on the higher side with a drainage-check note, and extra learning steps, all numbers equal to the rule outputs.
Acceptance-oracle: For a fixture set covering every choice of the four inputs, including each "not sure" and day-old chicks with power "none", every plan's numbers equal the rule outputs for those inputs; the experience answer changes no number; no plan has a foundation or raised-floor design; no plan names a way of giving warmth the rules do not name.
Assumptions: none
Dependencies: launch precondition LP-P1 (the vet's rules for the four inputs)
Open-questions: none

## FR-017 - A changed fixed rule or table reaches farmers only after its checker's re-check
Owning-gate: 2
Links: BR-002
Verification: VER-029
Statement: After launch, (a) every change to a fixed rule the vet or livestock officer checks (the rules listed under LP-P1: bird density, house size, sketch sizes, feed, water, water storage, ventilation, step-by-step timings, equipment counts, and the rules for the four extra inputs and each "not sure") is re-checked by a qualified Kenyan livestock officer or vet (Q-030), and (b) every change to the materials-quantity rules or the budget-to-birds table (the LP-P2 list) is re-checked by a qualified fundi or quantity surveyor (Q-075); in both cases komy approves the change before any plan shown to a farmer uses it. Each re-check and approval is recorded with its date and names the exact version of the rules or table it covers. Production never uses a version of these rules or this table that lacks such a record, and never shows an "approximate" label in its place (Q-059).
Source: MANIFEST.md Questions row Q-030 (answered yes, receipt "group 3 confirmed, push": the vet or livestock officer re-checks every later change to the planner's fixed rules); SRC-046 (Q-075 yes, receipt "Q-075 yes, push": the fundi or quantity surveyor also re-checks every later change to the materials rules and the budget-to-birds table before farmers see them); SRC-019 and SRC-028 (Q-002); SRC-021 (Q-031); SRC-024 (Q-033); SRC-031 (Q-059); review F-031
Rationale: The checked rules and the budget-to-birds table set every number a farmer sees (BR-002); an unchecked change would reach every later plan, unlabelled, because production shows no "approximate" label (Q-059).
Owner: product-owner
Priority: must
Consequence-of-omission: A wrong changed density, ventilation or warmth rule overcrowds or harms birds, and a wrong changed materials rule or budget-to-birds row makes farmers buy too much or too little or plan a flock they cannot afford, in every plan made after the change, with nobody qualified having looked (RISK-002, RISK-008).
Example: Given production using a made-up rule version 3 with a density of 5 birds per square metre, when komy changes it to 6 birds per square metre as version 4, then every plan keeps using version 3 until the vet's dated re-check and komy's approval of version 4 are recorded, and only then do plans show the version 4 numbers. Likewise, given a made-up budget-to-birds table version 2, when komy changes one row as version 3, then plans keep using version 2 until the fundi's or quantity surveyor's dated re-check and komy's approval of version 3 are recorded.
Acceptance-oracle: On a test copy, for a vet-checked rule set and for each of the materials rules and the budget-to-birds table, a changed made-up version without a recorded re-check and approval is never used for a plan, a version whose re-check is by the wrong checker is never used, and the same version with the right checker's re-check and komy's approval recorded is used; and, by inspection of the production records, every version of these rules and of this table used in production since launch carries the dated re-check of the checker its list names (LP-P1: livestock officer or vet; LP-P2: fundi or quantity surveyor) and komy's dated approval, each naming that version.
Assumptions: none
Dependencies: launch preconditions LP-P1 and LP-P2 (the first checks of the vet's rules and of the materials rules and the budget-to-birds table)
Open-questions: none. Q-030 and Q-075 are answered yes.

## FR-018 - Daily limits on new plans, with a polite message
Owning-gate: 2
Links: BR-006
Verification: VER-030
Statement: The planner starts at most 60 new plans a day overall and at most 5 new plans a day from one internet address, counted by Kenya day (from midnight East Africa Time; SRC-012). The overall limit of 60 is exact. The per-address limit may in practice let one address reach about 10 new plans in a day, because the counting komy accepted is kept by each web process separately and a restart resets it (Q-073; DEC-015); no stricter per-address bound is required. Farmers who reach the planner from one shared internet address (people on one shared connection and, by the designer's unverified background knowledge, many mobile users whose operator shares addresses) share the per-address limit: one farmer's plans can turn away another on the same address (DEC-015, "people sharing one connection count together"; Q-073). A "new plan" is a new preliminary plan for which an AI request is started. Every such start counts toward the overall 60, whether or not it produces a shown plan (the AI service busy, refusing or not answering, or its text failing the FR-003 check), because each start can cost money; only starts that produce a shown preliminary plan count toward the per-address 5, so a farmer is not turned away by his own failed attempts (analyst proposal for komy to confirm at approval, review F-036; Q-069 does not settle it). A submit turned away before any AI request is made (by a daily limit or a pause) counts toward neither limit. Opening an existing plan, confirming it and getting the final design are not limited, so a daily limit never stops a farmer who holds a preliminary plan from getting his final design (Q-024; analyst reading of Q-069, review F-031). When a limit is reached, the planner makes no AI request and shows a polite fixed message, in the farmer's language, that no new plan can be started today and that he can try again tomorrow; its English and Swahili wording is part of the list of fixed wordings komy approves (Q-070). How an internet address is counted, and that this adds no place where planner data may sit, is DEC-015's matter (Gate 4).
Source: MANIFEST.md Questions row Q-028 (answered yes, receipt "group 3 confirmed, push": a daily cap per device and overall); DEC-015 (Cons and Record: farmers sharing an address share the limit); SRC-043 (Q-069: at most 5 new plans a day per internet address and 60 a day overall; Q-070: fixed wordings approved by komy as one two-language list); SRC-044 (Q-073: up to about 10 per address in practice is acceptable; the overall 60 stays exact); SRC-012 (Kenya day); review F-031, F-036
Rationale: Automated or repeated requests must not use up the monthly cap early and pause the planner for real farmers (RISK-006).
Owner: sponsor
Priority: must
Consequence-of-omission: One person or a script can start hundreds of plans in a day, emptying the month's budget so that new farmers see the monthly pause for the rest of the month.
Example: Given 60 new plans already started today from made-up addresses, when a 61st farmer submits valid inputs at 15:00 East Africa Time, then he sees the daily-limit message and no AI request is made; given the same day, when a farmer who got a preliminary plan yesterday confirms it, then his final design is made; at 00:00 East Africa Time the next day, new plans start again. Given two made-up farmers behind one shared internet address, when the first has got 5 preliminary plans today, then the second sees the daily-limit message on the same web process. Given a made-up farmer whose first 3 starts today end in the busy message during an outage, when he starts again, then his address still has 5 starts left, while the day's overall count has risen by 3.
Acceptance-oracle: On a test copy with made-up requests: within one web process and with no restart, the 6th new plan in a Kenya day from one internet address gets the daily-limit message and makes no AI request, and a start from that address whose AI request fails (busy, refused, no answer or failed check) does not count toward its 5 but does count toward the overall 60; across all web processes and restarts, the 61st new plan in a Kenya day, from any address, gets the daily-limit message and makes no AI request; confirming an existing preliminary plan and getting its final design are never refused by either limit; both limits reset at midnight East Africa Time; and the message shown is the approved English or Swahili wording from komy's fixed-wording list (Q-070).
Assumptions: none
Dependencies: FR-001; DEC-015 (Gate 4) for how an internet address is counted; the fixed-wording list (Q-070)
Open-questions: none

## NFR-001 - Planner pages are light for phone data
Owning-gate: 2
Links: FR-001, FR-002
Verification: VER-010
Quality: performance (page weight)
Source: SRC-009
Owner: product-owner
Priority: should
Scenario: A farmer on a phone (source) opens the planner form or a plan (stimulus) on a test copy (environment), on the planner pages (artifact); the page loads (response).
Measure: first load at most 100 KB per page, the platform's existing budget (the printable drawing measured separately)
Verification-method: page-weight measurement

## NFR-002 - A plan appears without a long wait
Owning-gate: 2
Links: FR-002, FR-005
Verification: VER-011
Quality: performance (response time)
Source: analyst proposal; komy decides (Q-025)
Owner: product-owner
Priority: should
Scenario: A farmer (source) submits valid inputs or confirms a plan (stimulus) on a test copy with the AI stand-in timed like the real service (environment), on the planner (artifact); the plan is shown (response).
Measure: 95 percent of plans shown within 60 seconds (analyst proposal pending Q-025)
Verification-method: timed test

## NFR-003 - Deletion happens on time
Owning-gate: 2
Links: FR-006
Verification: VER-006
Quality: privacy (retention)
Source: SRC-017 and SRC-027 (Q-010), SRC-020 and SRC-029 (Q-022, Q-053), SRC-023 (Q-038)
Owner: data-owner
Priority: must
Scenario: The daily deletion run (source) removes plans past their limit (stimulus) on a test copy with a moved clock (environment), in the planner's own records (artifact); afterwards a check finds none (response).
Measure: 0 plans whose last visit (as defined under "Last visit, stated once") is more than 30 days before the latest daily run, so 0 plans in the planner's records more than 31 days after their last visit at any moment (same limit as the BR-005 oracle; Q-022 sets the 30 days, Q-038 the 31-day latest; backups are measured by VER-019)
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
Measure: 0 plans found in 100,000 tried links, and each link carries at least 128 bits of randomness (analyst proposal)
Verification-method: automated test and inspection

## NFR-005 - Monthly spend never passes the cap
Owning-gate: 2
Links: FR-008
Verification: VER-008
Quality: cost
Source: SRC-017 and SRC-022 (Q-012), SRC-022 and SRC-026 (Q-049), MANIFEST.md Questions row Q-024 (answered yes), SRC-045 (Q-074 A)
Owner: sponsor
Priority: must
Scenario: Many farmers (source) request new plans, some of which produce no plan (busy, refused, no answer or failed check), and confirm waiting preliminary plans near the cap, across a month change (stimulus) on a test copy with a lowered made-up cap (environment), on the planner (artifact); new preliminary plans stop once the room left covers only the amounts held and set aside, starts that produce no plan give back what they held and set aside at once, and confirmed plans still get their final design (response).
Measure: recorded AI cost for any month at most KES 25,000 (on the test copy, at most the lowered cap), with no request started that could pass it (Q-049); at every moment, the month's recorded cost plus the amounts held and set aside at most the cap, except straight after komy raises the exchange rate and re-valuation alone lifts it above the cap (FR-008); 0 amounts still held or set aside for a preliminary start that produced no shown plan once that start has ended (Q-074 A); 0 waiting preliminary plans whose first final-design attempt is refused because of the cap, not counting plans whose amounts komy's rate change has re-valued so that they no longer fit under the cap, which see the pause message and keep their plan (Q-024, Q-074 A; analyst reading, review F-035)
Verification-method: automated test with made-up costs

## NFR-006 - The AI text check catches bad text without blocking good text
Owning-gate: 2
Links: FR-003
Verification: VER-023
Quality: safety (content check accuracy)
Source: review F-005, F-019, F-020; SRC-025 (Q-041, Q-015); SRC-030 (Q-043, Q-055)
Owner: risk-owner
Priority: must
Scenario: A fixed test set of realistic AI texts (source), written in English and in Swahili (Q-015) and made of bad texts (wrong or open-kind numbers, each written in figures, in words and in mixed forms, in both languages, for example "five hundred", "mia tano", "5 hundred", "mia 5", "half", "nusu", "double", "mara mbili"; wrong equipment counts; structural detail, medicine or vaccine product names, doses, diagnoses, banned payment or messaging-app terms, siting distances, ways of giving chicks warmth the rules do not name) and good texts (plans that follow the rules, including correct rule numbers written in words and in mixed forms in both languages, correct equipment counts, step numbers, answers repeated back, "plan your vaccinations with a vet", and plans for every choice of the four extra inputs of Q-055), is run through the check (stimulus) on a test copy before launch and after any change to the check or to the AI instructions (environment), on the FR-003 check (artifact); bad texts are withheld and good texts are shown (response).
Measure: at least 50 bad and 50 good texts per language (English, Swahili), of which at least 10 bad and 10 good texts per language carry their numbers in words or in mixed forms (analyst proposal, review F-019); 100 percent of bad texts withheld; at most 10 percent (1 in 10) of good texts withheld (Q-041)
Verification-method: automated test over the fixed test set; the set is reviewed by komy and, for medicine and dose texts, by the livestock officer or vet (analyst proposal; LP-P5)

## CON-001 - The group-buying platform stays unchanged
Owning-gate: 2
Links: OUTCOME-001
Verification: VER-013
Statement: No group-buying page, SMS text or rule changes, and every test and build check that passes at base SHA caa931d8 still passes unchanged, unless a later packet explicitly allows a change. Allowed exception, which does change existing pages: the existing public front page gets a "Farm planner" link for everyone, and the navigation of signed-in pages gets a new planner tab for every signed-in role (one website, the same sign-in and backups) (Q-019, Q-029); nothing else on those pages changes. I-001's exception for its own tab and link (SRC-018) does not cover these I-002 changes; this statement is I-002's own allowance.
Source: SRC-001 and SRC-026 (add-on, group buying unchanged and existing tests unchanged, confirmed for I-002 by Q-034), SRC-008, SRC-010, SRC-019 and SRC-028 (Q-019), SRC-020 and SRC-022 (Q-029)
Owner: sponsor
Rationale: The planner is an add-on inside the platform. The front-page and tab changes rest on owner answers read back and confirmed (Q-019, Q-029); the "unchanged" rule and the "existing tests unchanged" rule are confirmed for I-002 (Q-034).

## CON-002 - No banned integrations
Owning-gate: 2
Links: OUTCOME-001
Verification: VER-013
Statement: No SMS-provider, payment, credit-bureau or messaging-app integration, and the existing no-fee and money-path build checks keep passing. These checks scan every application Python file (other than migrations and the check file), every HTML page template and the dependency list, so they cover the planner's own code, fixed page texts and dependencies. They do not cover text the AI writes while the planner runs; banned payment and messaging-app terms in AI text are stopped by the FR-003 check (Q-041).
Source: SRC-008, SRC-010, SRC-025 (Q-041)
Owner: architect
Rationale: Dispatch constraint and existing platform rule; coverage restated after review F-014.

## CON-003 - Anthropic's Claude is the only AI service
Owning-gate: 2
Links: FR-002, FR-007
Verification: VER-007
Statement: Farmer inputs go to no AI service other than Anthropic's Claude.
Source: SRC-004, SRC-017 and SRC-027 (Q-007)
Owner: data-owner
Rationale: The data-owner's decision; matches the project's allowed provider.

## CON-004 - Made-up data only outside production
Owning-gate: 2
Links: BR-005
Verification: VER-014
Statement: Every copy except production holds made-up data only; no real personal data appears in tests, fixtures, logs or artifacts.
Source: SRC-008, SRC-009
Owner: data-owner
Rationale: Project rule.

## CON-005 - Third-party reference images are never reproduced
Owning-gate: 2
Links: FR-002, FR-005
Verification: VER-015
Statement: No image, drawing or layout from the 14 TikTok reference images is copied or reproduced in the planner or its plans.
Source: SRC-007
Owner: product-owner
Rationale: Third-party content; inspiration only.

## CON-006 - No charge to farmers
Owning-gate: 2
Links: BR-006
Verification: VER-013
Statement: The planner charges farmers nothing.
Source: SRC-001 and SRC-026 ("free", Q-034), SRC-010, SRC-017 and SRC-022 (Q-012)
Owner: sponsor
Rationale: Free service (komy pays the AI cost, Q-012); existing no-fee build check.

## RISK-001 - Someone builds an unsafe structure from a plan
Owning-gate: 2
Links: BR-003, BR-001
Verification: VER-002
Statement: A farmer builds from a plan without a qualified fundi or engineer and the structure fails, hurting people or birds.
Likelihood: medium
Impact: high
Treatment: proposed reduce: layout and sizes only plus the structure note (BR-003) and the warning (BR-001); acceptance is the risk-owner's decision
Acceptance-owner: risk-owner
Residual: yes

## RISK-002 - The checked rules themselves are wrong
Owning-gate: 2
Links: BR-002, FR-017
Verification: VER-016, VER-029
Statement: A wrong density, ventilation or water rule overcrowds or harms birds and wastes the farmer's money, in every plan that uses it.
Likelihood: medium
Impact: high
Treatment: proposed reduce: rules written or checked once by a qualified Kenyan livestock officer or vet and approved by komy (Q-002); ventilation sizes and step-by-step timings checked by the same vet or livestock officer (Q-040); the budget table checked by the fundi or quantity surveyor (Q-033); all checks done before launch (Q-050); every later change to the vet's fixed rules re-checked by the vet or livestock officer and approved by komy before farmers see it (Q-030, FR-017); harm reports pause new plans and final designs until the checker has looked, and a plan or final design already being written when the report arrives is held back until then (FR-014, Q-047, Q-076 a, Q-077 b); if the checker finds a rule or table wrong, the pause holds until its corrected version is re-checked and approved under FR-017, so komy cannot resume on the wrong rule (Q-079 a); a held result is shown after the resume only if no checked rule or table it used was changed during the pause, and otherwise it is remade under the corrected rule, not shown (Q-078 c); a preliminary plan or final design already shown to a farmer that used a rule or table later found wrong shows a fixed notice that it used a rule since corrected and is remade under the corrected rule at his next visit after the resume, under the cap and the remake bound (Q-081 a, FR-014), from komy's record of the checker's finding, made as soon as the checker reports it (review F-042), though a farmer who does not return before his plan is deleted sees neither, and anything he printed or copied is not changed; a rule or table found wrong outside a harm pause, in an ordinary FR-017 re-check with no harm report, is corrected for later plans by that re-check, but plans already shown that used it get no notice and no remake (Q-081 a covers only a rule found wrong after a harm report; residual, for the risk-owner); every later change to the materials rules and the budget table re-checked by the fundi or quantity surveyor and approved by komy before farmers see it (Q-075, FR-017); acceptance is the risk-owner's decision
Acceptance-owner: risk-owner
Residual: yes

## RISK-003 - The AI writes numbers or advice the rules did not give
Owning-gate: 2
Links: BR-002, BR-003
Verification: VER-003
Statement: The AI text contains an invented number, a structural detail or unsafe advice.
Likelihood: medium
Impact: high
Treatment: proposed reduce: text check before showing (FR-003); acceptance is the risk-owner's decision
Acceptance-owner: risk-owner
Residual: yes

## RISK-004 - The warning does not protect komy
Owning-gate: 2
Links: BR-001
Verification: VER-017
Statement: Under Kenyan law the warning may not protect komy from claims. (Plans breaking building, environment, siting or livestock rules is now RISK-011.)
Likelihood: medium
Impact: high
Treatment: proposed reduce: the approved wording, Swahili text by a professional translator, both languages checked once by a Kenyan lawyer before launch (Q-004, Q-042, Q-050); the lawyer also checks the notice and data handling (Q-016); acceptance is the risk-owner's decision
Acceptance-owner: risk-owner
Residual: yes

## RISK-005 - A private link reaches someone else
Owning-gate: 2
Links: BR-005
Verification: VER-012
Statement: A forwarded or overheard link lets another person see a farmer's land size, budget band and county, and that person's visits keep the plan for another 30 days each time, because the planner cannot tell him from the farmer ("Last visit, stated once"; Q-060 a, SRC-035).
Likelihood: medium
Impact: low
Treatment: proposed accept with reduce: no name or phone kept, 30-day deletion (BR-005); automated link previews do not keep a plan alive (FR-004); the notice says that anyone the link is forwarded to also keeps it alive (FR-011); acceptance is the risk-owner's decision
Acceptance-owner: risk-owner
Residual: yes

## RISK-006 - The cap is used up by misuse
Owning-gate: 2
Links: BR-006, FR-018
Verification: VER-008, VER-030
Statement: Automated or repeated requests use the KES 25,000 cap early, pausing the planner for real farmers. The daily limits that treat this (FR-018) also turn real farmers away in two ways: farmers who share one internet address share its limit of 5, so one farmer's plans can turn away another on the same connection (DEC-015, which also notes, as the designer's unverified background knowledge, that many Kenyan mobile users share addresses through their operator; Q-073); and every start that reaches the AI counts toward the overall 60 even when it produces no plan, so during an Anthropic outage or a run of failed checks, farmers retrying can use up the day's 60 before the service is back.
Likelihood: medium
Impact: medium
Treatment: proposed reduce: daily limits on new plans, at most 5 a day from one internet address (in practice up to about 10, which komy accepted) and exactly 60 a day overall (Q-028, Q-069, Q-073; FR-018); the amount set aside for each final design keeps farmers who already hold a preliminary plan able to get their final design even when misuse has used up the room for new plans (Q-024, Q-074 A; FR-008); a script that changes its internet address is still stopped by the overall limit, but can use up the day's 60 plans for real farmers; failed starts count toward the overall 60, which protects the budget, but not toward the per-address 5, so a farmer is not shut out by his own failed attempts (analyst proposal for komy to confirm at approval, review F-036); what remains is that farmers on a shared address, and farmers retrying during an outage once the day's 60 is used, are told to try again the next day (FR-018 message), and an outage alerts komy (FR-012 (b), (c)); acceptance is the risk-owner's decision
Acceptance-owner: risk-owner
Residual: yes

## RISK-007 - The roadmap gives medicine or vaccine advice
Owning-gate: 2
Links: FR-005, FR-003
Verification: VER-003
Statement: A start-up roadmap names a medicine, vaccine product, dose or diagnosis, which could harm birds if wrong.
Likelihood: medium
Impact: high
Treatment: proposed reduce: the SMS tips rule binds the roadmap in full (Q-011, SRC-013), the text check withholds any medicine, vaccine product, dose or diagnosis (FR-003), and the roadmap refers health problems to a registered vet or para-professional (FR-005); acceptance is the risk-owner's decision
Acceptance-owner: risk-owner
Residual: yes

## RISK-008 - Materials quantities are wrong
Owning-gate: 2
Links: FR-005, BR-002, FR-017
Verification: VER-016, VER-029
Statement: A materials list over- or under-states quantities, so the farmer buys too much or too little; or it gives too few feeders, drinkers, nest boxes or perches for the birds, which harms their welfare.
Likelihood: medium
Impact: medium
Treatment: proposed reduce: materials rules checked once by a qualified fundi or quantity surveyor, and equipment-count rules by the livestock officer or vet, before launch; the planner does not go public with any check outstanding, so "approximate" labels appear only on test copies (Q-031, Q-059, BR-009); after launch, every later change to the materials rules or the budget-to-birds table is re-checked by the fundi or quantity surveyor (Q-075) and every later change to the equipment-count rules by the livestock officer or vet (Q-030), each approved by komy with a dated record naming the exact version, before any plan shown to a farmer uses it (FR-017, VER-029); acceptance is the risk-owner's decision
Acceptance-owner: risk-owner
Residual: yes

## RISK-009 - Farmer answers are sent abroad and kept without a decided data-protection position
Owning-gate: 2
Links: BR-005, FR-007, FR-011
Verification: VER-020
Statement: Planner answers, with the private link and the visitor's internet address, may count as personal data. They go to an outside AI service that may handle them outside Kenya, while the platform's own component check fails any component that stores or processes personal data outside Kenya (SRC-032). No notice existed for a visitor who is not signed in (SRC-012). komy decided to treat the answers like other farmer information (Q-036).
Likelihood: medium
Impact: high
Treatment: proposed reduce: answers under the platform's privacy rules with a written, lawyer-checked exception for Claude outside Kenya (BR-007, Q-036), the notice before submit with the platform's privacy contact (FR-011, Q-037), the Kenyan lawyer checks the data handling before launch (Q-016, Q-050), and the planner goes public only once the platform's launch preconditions are met, processing terms with Anthropic are accepted in writing, and the lawyer has checked the transfer of answers from Kenya under them, since Anthropic's DPA names the EU standard contractual clauses with UK and Swiss addenda and no Kenya-specific transfer mechanism (BR-009, Q-017, LP-P6, LP-P7; SRC-037); the notice states Anthropic's keeping honestly (FR-011, Q-061, SRC-039); the lawyer also says whether ODPC registration and a DPIA are needed before launch (LP-P4); Anthropic's longer keeping of flagged or legally held copies is RISK-015; acceptance is the risk-owner's decision
Acceptance-owner: risk-owner
Residual: yes

## RISK-010 - Platform copies of planner data outlive the 31-day promise
Owning-gate: 2
Links: BR-005, FR-006
Verification: VER-019
Statement: Backups, the recovery archive, or logs holding link addresses or visitor addresses keep planner data after the planner's records are deleted, so the promise to farmers that the platform keeps no copy anywhere more than 31 days after the last visit is not true. (Anthropic's copy is outside the promise since Q-061 was re-answered, SRC-039; its longer keeping is RISK-015.)
Likelihood: high
Impact: medium
Treatment: proposed reduce: every place is named (see "Where planner data may sit") with its limit from Q-038, Q-056 and Q-058: planner records removed within 31 days of the last visit, no copy anywhere, backups and the recovery archive included, more than 31 days after the last visit, restoring a backup never resets the clock, logs never keep the link or answers and keep a visitor's internet address at most 7 days, no komy-owned store holding planner data for Anthropic (Q-066), and the notice states each limit (FR-011); only a visit as defined under "Last visit, stated once" moves the clock, so link previews cannot keep a plan alive (FR-004); how backups and the recovery archive meet the limit is decided at Gate 3 and Gate 4 and checked by VER-019 (RISK-014); acceptance is the risk-owner's decision
Acceptance-owner: risk-owner
Residual: yes

## RISK-011 - Plans break siting, approval, building, environment or livestock rules
Owning-gate: 2
Links: BR-001, BR-003, BR-008
Verification: VER-017, VER-026
Statement: A layout leads a farmer to build too close to neighbours, boundaries or water sources, to handle manure badly, or to build without county approval, harming neighbours or the farmer. This is the part of Q-004 that the recorded answer did not cover (F-007).
Likelihood: medium
Impact: high
Treatment: proposed reduce: siting distances and county approval left out of plans, a fixed note on every plan telling the farmer to check with his county, checked by the Kenyan lawyer (BR-008, Q-043, SRC-030), and siting distances withheld from AI text (FR-003); a farmer may still not check with his county; acceptance is the risk-owner's decision
Acceptance-owner: risk-owner
Residual: yes

## RISK-012 - The text check silently blocks most plans
Owning-gate: 2
Links: FR-003
Verification: VER-021
Statement: An over-strict check withholds ordinary plans, or Anthropic refuses or does not answer requests (a reached spend limit or tier cap, an expired key, a suspended account, an outage; SRC-038), so farmers only ever see "The planner is busy" and the service stops without anyone noticing, possibly for weeks.
Likelihood: medium
Impact: medium
Treatment: proposed reduce: the allowed kinds of number are listed ("Kinds of number in a plan"), the check is measured on good texts (NFR-006), and withheld plans and plans not made because Anthropic refused or did not answer are counted, with alerts to komy on a high share and at once on a spend-limit, cap, billing, used-up prepaid credit, key, permission or account refusal (FR-012; the latter triggers were proposed in review F-026 and confirmed by komy at the v006 approval, with the used-up credit case added by Q-068, SRC-043); since Anthropic publishes no status for an empty prepaid balance or an archived-workspace key (SRC-042), alert (c) also fires on any refusal that is not one of the short failures FR-012 lists (analyst proposal, review F-033), so an unpublished or changed form is not missed; acceptance is the risk-owner's decision
Acceptance-owner: risk-owner
Residual: yes

## RISK-013 - Warmth for young chicks causes fire, fumes or chilled birds
Owning-gate: 2
Links: FR-016
Verification: VER-016, VER-027
Statement: When the flock starts as day-old chicks, especially with power "none", a plan could lead the farmer to give warmth in an unsafe way (for example open charcoal, with fire or fume risk) or too little warmth, harming people or chicks. Raised in the analyst's Q-055 proposal, which komy chose (SRC-030).
Likelihood: medium
Impact: high
Treatment: proposed reduce: how warmth is given and for how long comes only from the vet's checked rules (FR-016, LP-P1); the text check withholds any way of giving warmth the rules do not name (FR-003); the warning tells the farmer to have the plan checked by a vet (BR-001); acceptance is the risk-owner's decision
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
Statement: Anthropic may keep a planner request (the farmer's answers and the checked numbers) and its reply (the plan text) for up to 2 years if its automated trust and safety systems flag it, and with no stated end where the law requires, whatever arrangement is used, zero data retention included (SRC-037). No published page says the customer is told when this happens, so neither komy nor the farmer would know which plans are kept, and the platform cannot check from outside that Anthropic keeps to its terms. These copies sit abroad, outside the platform's 31-day promise (Q-061, SRC-039). Likelihood is proposed low because SRC-037 does not say how often flagging happens and plans are ordinary farm texts; impact is proposed medium because the copies hold land size, budget band, county and the other fixed-choice answers, never a name, phone number, exact location, private link or internet address, but are kept abroad far longer than the platform's own promise.
Likelihood: low
Impact: medium
Treatment: proposed accept with reduce: only the allowed fields are sent, never a name, phone number, exact location, link or internet address (FR-007, CON-003); Claude runs on Anthropic's standard 30-day keeping, or on zero data retention if Anthropic grants it to komy (Q-038 as updated by Q-065 a; zero retention shortens ordinary keeping but, per SRC-037, does not remove flagged or legal keeping); Enterprise Frontier Safeguards is never used (Q-066); the notice tells the farmer honestly before he submits, in komy's confirmed sentence, that Anthropic normally keeps what it receives for 30 days, may keep items its safety systems flag for up to 2 years and keeps copies longer when the law requires, and the lawyer checks that wording (FR-011, LP-P4, Q-061, Q-066); terms are accepted in writing and the lawyer checks the transfer from Kenya before launch (LP-P7, BR-007); acceptance is the risk-owner's decision
Acceptance-owner: risk-owner
Residual: yes

## VER-001 - Form without sign-in has only allowed fields and choices
Owning-gate: 2
Method: automated test: a client with no session opens the planner form in English and in Swahili, lists its fields, and checks each fixed-choice field's choices against FR-001, including that the budget band offers exactly "KES 200,000 to 500,000" and "over KES 500,000" and no "under KES 200,000"
Environment: test copy with made-up data
Evidence-owner: tester (building team)

## VER-002 - Preliminary plan matches rules and carries warning and structure note
Owning-gate: 2
Method: automated test over a made-up fixture set with the AI stand-in, plus komy's inspection of sample plans
Environment: test copy with made-up data
Evidence-owner: tester (building team); inspection by product-owner

## VER-003 - Wrong AI text is never shown
Owning-gate: 2
Method: automated test with an AI stand-in returning wrong numbers (in figures, in English and Swahili words, and in mixed forms such as "5 hundred" or "mia 5", and amount words such as "half" or "nusu"), wrong equipment counts, structural details, medicine names, vaccine product names, doses and diagnoses, and banned payment or messaging-app terms (for example "M-Pesa", "WhatsApp")
Environment: test copy with made-up data
Evidence-owner: tester (building team)

## VER-004 - Link shows plan, then expired; only a real visit moves the clock
Owning-gate: 2
Method: automated test with a moved clock: open made-up plans by a person's page load, by komy's help opening as the design provides it, by fetches made the way common messaging-app link-preview programs make them, after deletion, and by restoring a made-up backup; check after each that the plan's last visit moved only for the person's page load (definition under "Last visit, stated once")
Environment: test copy with made-up data
Evidence-owner: tester (building team)

## VER-005 - Final design only after confirmation and with approved contents
Owning-gate: 2
Method: automated test plus product-owner inspection against the Q-005 contents (drawing with sizes, materials list, roadmap, no prices) and the full SMS tips rule (Q-011: no medicine, vaccine product, dose or diagnosis; health problems referred to a registered vet or para-professional)
Environment: test copy with made-up data
Evidence-owner: tester (building team); inspection by product-owner

## VER-006 - Deletion on time in every store
Owning-gate: 2
Method: automated test with a moved clock searching the planner's own records; the other places in "Where planner data may sit" are checked by VER-019
Environment: test copy with made-up data
Evidence-owner: tester (building team)

## VER-007 - AI requests hold only allowed fields and go only to Claude
Owning-gate: 2
Method: automated test recording every request at the AI stand-in, plus inspection of the configured AI service
Environment: test copy with made-up data
Evidence-owner: tester (building team); inspection by data-owner

## VER-008 - Cap stays exact, final designs stay paid for, failed starts give back their amounts, and new plans resume next month
Owning-gate: 2
Method: automated test with a lowered made-up cap, made-up most-costs for a preliminary plan and a final design, and a moved clock: start preliminary plans until new ones pause, checking after every request that the recorded cost plus the amounts held and set aside is at most the cap and that the pause shows exactly when the FR-008 check fails; make preliminary starts produce no plan, once each by a busy or silent stand-in, a refusal, a timeout and a text that fails the FR-003 check, and check after each that its actual cost stays recorded and the rest of its hold and the whole amount set aside for its final design are released at once; confirm each waiting plan while new plans are paused and check its first final-design request is made; raise komy's exchange rate and check every amount held or set aside is re-valued at the new rate, and, with the rate raised so that the re-valued amounts no longer fit under the cap, confirm a waiting plan and check that no request is made, the pause message shows, the plan and its confirm choice stay, and the attempt is made after the month changes; make a final-design attempt fail and check a further attempt is made only when the check passes, otherwise the pause message shows and the plan stays; delete a waiting plan and check its amount is released; cross a month change in East Africa Time with plans still waiting and check their amounts count against the new month and new plans resume at 00:00; check each cost is stored with its rate
Environment: test copy with made-up data
Evidence-owner: tester (building team)

## VER-009 - Each answer that does not fit gets its line, with no plan and no AI request
Owning-gate: 2
Method: automated test running every FR-009 fixture, (1) to (20), each once in English and once in Swahili, checking for each: no plan is shown; the AI stand-in received nothing; the message is the approved heading line followed by exactly one line per answer the fixture lists and none for any other answer, each in the approved Q-070 wording in the page's language, and never the heading line alone; every number in a line equals the checked rules' limit for that answer in the farmer's unit (for the length and width, the range and the smallest house taken together; for the land, the smallest land for the fixture's ground answer, longer side by shorter side), with feet rounded as FR-009 says (smallest up, largest down, one decimal place); a value at each limit a line shows, with the other answers fitting, passes that line's check, and the smallest land shown, with the same ground answer and otherwise valid answers, makes a plan; no number the farmer typed appears in the message; for fixtures (18) and (19), the budget line is "Budget: choose one of the listed budgets." and, in (19), the layers line also appears; and for fixture (20), on a test copy whose made-up rules raise the lowest band, the budget line gives the smallest band the planner can plan for
Environment: test copy with made-up data
Evidence-owner: tester (building team)

## VER-010 - Page weight measured
Owning-gate: 2
Method: page-weight measurement of the form and a plan page
Environment: test copy with made-up data
Evidence-owner: tester (building team)

## VER-011 - Plan time measured
Owning-gate: 2
Method: timed test with an AI stand-in delayed like the real service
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

## VER-015 - No reproduction of reference images
Owning-gate: 2
Method: inspection of planner pages, drawings and assets
Environment: test copy
Evidence-owner: product-owner

## VER-016 - Checked rules reviewed by a qualified person
Owning-gate: 2
Method: inspection before launch: the bird, sketch, feed, water, ventilation, timing and equipment-count rules carry the written check of a qualified Kenyan livestock officer or vet; the materials rules and the budget-to-birds table carry the check of a qualified fundi or quantity surveyor; each carries komy's recorded approval; none is unchecked, and no "approximate" label can appear in the production configuration (Q-002, Q-031, Q-033, Q-040, Q-050, Q-059; LP-P1, LP-P2). On test copies, an automated test sets a rule set as unchecked and confirms the matching "approximate" label shows
Environment: not applicable: review of the rule set
Evidence-owner: product-owner

## VER-017 - Warning and rules reviewed
Owning-gate: 2
Method: inspection: the translator's Swahili warning and komy's approval, and the Kenyan lawyer's check of the warning in English and Swahili, recorded before launch (Q-004, Q-042, Q-050; LP-P3, LP-P4); the shown text compared word for word with the approved English and Swahili wording; and the lawyer's check of the county note (BR-008) in both languages and komy's approval, recorded before launch (Q-043; LP-P3, LP-P4)
Environment: not applicable: document review
Evidence-owner: risk-owner

## VER-018 - Monthly count survives deletion
Owning-gate: 2
Method: automated test with a moved clock: create, confirm and delete made-up plans, then read the monthly count
Environment: test copy with made-up data
Evidence-owner: tester (building team)

## VER-019 - Every place planner data may sit meets its limit
Owning-gate: 2
Method: inspection of each row of "Where planner data may sit" against its decided limit (how backups and the recovery archive meet "no copy of a plan more than 31 days after the last visit", log contents searched for made-up link addresses and answers, the log keeping period for visitor internet addresses at most 7 days; for the AI provider, which is outside the 31-day limit (Q-061, SRC-039), that the production workspace's keeping arrangement is the one recorded under LP-P7 (b), namely standard 30-day keeping, shown by the LP-P7 (b)(i) record set (the accepted Commercial Terms version and date; a dated Console capture showing no zero retention active, plus komy's statement that no grant exists; a dated copy of Anthropic's live retention page; the planner workspace name; Q-067, SRC-044; the Console has no "Standard data retention" setting for ordinary organizations, SRC-041), or a zero data retention arrangement backed by Anthropic's written grant, and no other (Q-038 as updated by Q-065 a, SRC-040), and that only the allowed fields are sent, as VER-007 also tests; for komy-owned stores, that no Enterprise Frontier Safeguards arrangement and no customer-owned storage for Anthropic's sealed copies is configured (Q-066)); plus automated tests on a test copy with a moved clock: after made-up plans pass their limit, search every backup and recovery point available on the test copy and confirm that none holds a plan whose last visit is more than 31 days before the moment of the search; restore the oldest available backup and confirm restored plans keep their last visit and are removed by the next daily run if past 30 days; and search test-copy logs for made-up link addresses and answers after a run. How backups meet the limit is chosen at Gate 3 and Gate 4; this check applies to whatever is chosen
Environment: test copy with made-up data and its own backups, and the production configuration description (no farmer data)
Evidence-owner: data-owner; tester (building team) for the automated tests

## VER-020 - Notice shown before submit and data-protection position recorded
Owning-gate: 2
Method: automated test: a client with no session opens the planner form and finds the approved notice text, in English and Swahili, before the submit button; inspection: the written exception for Claude outside Kenya and the lawyer's check of the notice and data handling (including the lawyer's statement on ODPC registration and a DPIA) are recorded before launch; the notice's sentence about Anthropic is compared word for word with the sentence for the arrangement recorded under LP-P7 (b) (with standard 30-day keeping, komy's confirmed Q-066 sentence; with granted zero data retention, the sentence Q-064 settles), and the notice nowhere says Anthropic's copy is gone within 31 days or that Claude uses a "shortest" setting; komy's dated check that this sentence matches the arrangement in use and is true for the accepted terms, and the lawyer's check of that wording and of the transfer from Kenya, are recorded (Q-016, Q-036, Q-061, Q-065, Q-066; LP-P4, LP-P7; SRC-037, SRC-039, SRC-040)
Environment: test copy with made-up data; document review
Evidence-owner: tester (building team); inspection by data-owner

## VER-021 - Withheld plans counted and alert fires
Owning-gate: 2
Method: automated test with a stand-in AI whose text fails the check, which refuses or does not answer, for known shares of requests, reading the daily and monthly counts and checking alerts (a) and (b); and a stand-in AI giving each lasting refusal form named in FR-012's oracle once (spend limit set by komy, tier cap, billing failure, prepaid credit used up both as HTTP 402 `billing_error` and as HTTP 400 with a credit-balance message, key not accepted, key lacking permission as HTTP 403 `permission_error`, account suspended; SRC-038, SRC-042; the credit case by Q-068, SRC-043), checking that alert (c) fires on the first such refusal; at least one refusal form in neither list (for example HTTP 404 `not_found_error`, and a made-up status and error type), checking that alert (c) fires on it; and each short failure form named there once, checking that alert (c) does not fire
Environment: test copy with made-up data
Evidence-owner: tester (building team)

## VER-022 - No signed-in identity on plans; counts only for komy
Owning-gate: 2
Method: automated test: make plans from signed-in made-up sessions of each role and inspect the stored records for any account, party, phone, role or session id; open every back-office and admin page as made-up komy and confirm no individual plan is listed or opened
Environment: test copy with made-up data
Evidence-owner: tester (building team)

## VER-023 - Text check measured on a fixed test set
Owning-gate: 2
Method: automated run of the NFR-006 test set through the FR-003 check, reporting the share of bad texts withheld and good texts withheld per language; test set reviewed by komy and the livestock officer or vet
Environment: test copy with made-up data
Evidence-owner: tester (building team); review by risk-owner

## VER-024 - Wrong-plan reports counted; a harm report pauses new plans and final designs
Owning-gate: 2
Method: automated test with made-up data and a moved clock: record made-up wrong-plan and harm reports and read the monthly count; during the pause, start a new plan and check the pause message shows and no AI request is made; open an existing preliminary-plan link and an existing final-design link and check each shows its plan; confirm a waiting preliminary plan and check the approved fixed message shows, no AI request is made, and the plan, its confirm choice and its set-aside amount stay; cross a month change during the pause and check the pause holds, no new preliminary plan starts and the set-aside amounts count against the new month; after komy resumes, check new plans start and confirming the waiting plan makes its final-design request from its set-aside amount; in-flight case (Q-077 b): with a slowed AI stand-in, record a harm report while a made-up preliminary-plan request and a made-up final-design request are running, let both end with text that passes the check, and check that neither result is shown, each farmer sees the pause message (the preliminary-plan farmer with his private link), each actual cost is recorded, the preliminary plan's hold beyond its actual cost is released and its final-design amount stays set aside, and the final design's set-aside amount less its actual cost stays set aside; unchanged-rule case: with no checked rule or table changed during the pause, after komy resumes open each link and check it shows the held result with no new AI request and that the final design's remaining amount is released when it is shown; changed-rule case (Q-078 c): repeat with a made-up checked rule used by both held results replaced by a re-checked new version during the pause, and after komy resumes check that neither held result is ever shown, that a help opening by komy and a link-preview fetch of each link make no AI request and show no part of the removed result, that the first visit to each plan (an opening that counts under "Last visit, stated once") makes a new AI request under the new version, that the remade preliminary plan holds its own most-cost and sets nothing more aside, that the remade final design draws on its remaining set-aside amount topped up from the free room under the cap, and that each remake is shown when it passes the check; with the cap lowered so that a remake does not fit, check no request is made, the pause message shows and the plan, its confirm choice and its set-aside amount stay; make a remake's text fail the check and check the busy message shows and the plan and its set-aside amount stay; with a slowed AI stand-in, visit again while a remake is running and check no second request is made and the busy message shows; after a failed remake, check no request is made until the next visit, each visit makes at most one remake request, and a fourth attempt for one plan in one Kenya day is not made and the busy message shows; rule-found-wrong case (Q-079 a): record that the checker found a made-up checked rule wrong, with no resume attempt, then attempt to resume and check the resume is refused and no new-plan or final-design request starts, then record a newer version of that rule with FR-017's dated re-check and komy's approval and check the resume succeeds and the held results that used the wrong version are remade as above; record with another resume that no rule was found wrong and check it succeeds at once; shown-plan case (Q-081 a): before the harm report, show a made-up preliminary plan and a made-up final design that used the made-up rule later recorded as found wrong, and a third made-up plan that used no such rule; record the finding with no resume attempt made, then open each during the pause and check the first two show the approved fixed notice from that record on, no AI request is made, and confirming the noticed preliminary plan starts no final-design request and shows the approved fixed message for a confirm during the pause, not the busy message, and the third shows no notice; after komy resumes, check a help opening by komy and a link-preview fetch make no AI request, the first visit to each noticed plan makes one remake request under the corrected version (the final design's from the free room under the cap), each remake passing the check is shown without the notice that it used a rule since corrected and the result it remakes is not kept, the remade final design and a final design made from the remade preliminary plan each show the approved fixed notice that it was made under corrected rules, and the third plan is never remade; with a slowed AI stand-in, check the busy message shows while the preliminary plan's remake request runs and not once it has passed; read FR-010's monthly count and check the remade final design adds nothing and the final design made from the remade preliminary plan is counted once; lower the cap so the final design's remake does not fit and check no request is made and the pause message shows with the final design and its notice; lower it so the preliminary plan's remake does not fit and check the pause message shows and confirming the noticed plan shows the same pause message; check the remake bound of the changed-rule case also holds here; in each case, read the day's FR-012 counts and check every remake attempt appears as a plan requested and each failed one as withheld or not made; repeat with one running request whose text fails the check and check it is handled as FR-003 and FR-008 say and nothing is held
Environment: test copy with made-up data
Evidence-owner: tester (building team)

## VER-025 - Too many layers, water "none" and power "none" fixtures
Owning-gate: 2
Method: automated test over too-many-layers, water "none" and power "none" fixtures with the AI stand-in, comparing plan numbers with the rule outputs; product-owner inspection of the messages
Environment: test copy with made-up data
Evidence-owner: tester (building team); inspection by product-owner

## VER-026 - County note on every plan and no siting distance
Owning-gate: 2
Method: automated test over the made-up fixture set: every preliminary plan and final design, on screen and in printable form, shows the approved county note in English and Swahili and no siting distance; a stand-in AI returning a siting distance is withheld
Environment: test copy with made-up data
Evidence-owner: tester (building team)

## VER-027 - The four extra answers follow the checked rules
Owning-gate: 2
Method: automated test over fixtures covering every choice of flock start, warmth, ground and experience, including each "not sure" and day-old chicks with power "none", comparing plan numbers with the rule outputs and checking that the experience answer changes no number; product-owner inspection of sample plans for no foundation or raised-floor design and no warmth method the rules do not name
Environment: test copy with made-up data
Evidence-owner: tester (building team); inspection by product-owner

## VER-028 - Every launch precondition is recorded before the planner goes public
Owning-gate: 2
Method: inspection before the planner is first made reachable by the public in production: a dated record exists for each of LP-P1 to LP-P7 (the vet's or livestock officer's and the fundi's or quantity surveyor's checks with komy's approval, the translator's texts, the lawyer's checks, the NFR-006 test-set review, the platform's LP-1 to LP-11 records, and for LP-P7 the processing terms with Anthropic covering farmers' answers, accepted in writing, with their version and date, and komy's dated LP-P7 (b) record naming the keeping arrangement production uses (standard 30-day keeping, shown by the LP-P7 (b)(i) record set: the accepted Commercial Terms version and date, a dated Console capture showing no zero retention active plus komy's statement that no grant exists, a dated copy of Anthropic's live retention page, and the planner workspace name (Q-067, SRC-044; not a Console "Standard data retention" setting, which SRC-041 shows ordinary organizations do not have); or zero data retention with Anthropic's written grant and date), any application for zero retention and Anthropic's reply, that no Enterprise Frontier Safeguards arrangement or komy-owned storage for it is set up, and that the notice sentence about Anthropic is the one for that arrangement and true for it; and the Kenyan lawyer's dated check of the transfer from Kenya); the record passes only if the arrangement named is one of those two (Q-038 as updated by Q-065 a, Q-066, Q-067); the production configuration has no rule set marked unchecked and cannot show an "approximate" label (Q-017, Q-059, Q-061, Q-065, Q-066; BR-009)
Environment: not applicable: review of launch records and the production configuration description (no farmer data)
Evidence-owner: sponsor; data-owner for LP-P7

## VER-029 - A changed fixed rule or table is used only after its checker's re-check
Owning-gate: 2
Method: automated test on a test copy, run once for a vet-checked rule set (LP-P1), once for the materials rules and once for the budget-to-birds table (LP-P2): introduce a changed made-up version with no re-check record and confirm no plan uses it; add a re-check by the wrong checker (the fundi for an LP-P1 rule, the vet for an LP-P2 rule or table) and confirm no plan uses it; add the right checker's re-check and komy's approval for that exact version and confirm plans use it; plus inspection, after each change in production and at each review of the rule records, that every version of the LP-P1 rules, the materials rules and the budget-to-birds table used since launch carries the dated re-check of the checker its list names (livestock officer or vet; fundi or quantity surveyor) and komy's dated approval, each naming that version (Q-030, Q-075; FR-017)
Environment: test copy with made-up data; review of the production rule records (no farmer data)
Evidence-owner: tester (building team) for the automated test; product-owner for the inspection

## VER-030 - Daily limits and their message
Owning-gate: 2
Method: automated test with made-up requests and a moved clock: from one internet address in one web process with no restart, start 5 new plans and check the 6th gets the daily-limit message and no AI request; from a fresh address, make starts whose AI request fails (busy, refused, no answer, failed check) and check they do not count toward that address's 5 but do count toward the overall 60; from many addresses, across two web processes and a restart, check the 61st new plan of the Kenya day gets the message and no AI request; with both limits reached, confirm an existing preliminary plan and check its final design is made; cross midnight East Africa Time and check new plans start again; plus product-owner inspection that the message shown, in English and in Swahili, is the wording approved in komy's fixed-wording list (Q-028, Q-069, Q-070, Q-073; FR-018; failed starts: analyst proposal, review F-036)
Environment: test copy with made-up data
Evidence-owner: tester (building team); inspection by product-owner

## Proposal for Q-055: extra fixed-choice inputs for the form
**Answered: option a** (SRC-030). komy chose to add items 1 to 4. They may
go to Claude like the other answers, and the vet's rules cover them before
launch. They now sit in FR-001, FR-007, FR-016 and LP-P1. Items 5 to 8 are
left out. The recorded choice labels in Q-055 are used in the requirements.
They differ slightly from the proposal below: "cool highland", "gets wet after rain",
and "first time; a few home chickens; kept layers". The proposal is kept
below for the record. Originally put to komy as follows. komy
asked: "if you can think of additional info to ask would be better"
(SRC-022). Each candidate below is chosen by whether the plan contents
komy decided actually use it: the preliminary plan (one deep-litter
house, sketch with feed store, water point, manure shed and clean-entry
point, feed and water amounts, step outline; Q-039) and the final design
(drawing with sizes, materials list, full step-by-step plan, no prices;
Q-005). Every candidate is a fixed choice: no free text (Q-021). None asks
a name, phone or exact place (Q-007, Q-010). All answers fall under the
privacy rules like the other answers (Q-036) and are deleted with the
plan.

| # | Question the farmer would see | Fixed choices | Why the plan needs it | Privacy and safety | Recommendation (analyst) |
| --- | --- | --- | --- | --- | --- |
| 1 | How will you start your flock? | day-old chicks; young growing birds, not yet laying; birds ready to lay; not sure yet | Day-old chicks need a warm brooding corner on the sketch, different feed amounts as they grow, and a longer wait before eggs, which changes the step-by-step timings (Q-040). Birds ready to lay need the full laying house from day one. | Not personal. Safety: chicks need warmth; with power "none" (Q-046) a farmer may use charcoal, which brings fire and fume risks, so the vet's rules must say how warmth is shown, and the plan must not invent it. Breed names and chick sellers are left out: naming them would recommend products or suppliers. | Include |
| 2 | How warm is your area most of the year? | hot; warm; cool (highland); not sure | Ventilation sizes depend on heat (Q-040), and heat stress is a leading danger to layers. The county alone is too rough: many counties have both hot lowland and cool highland. | Not personal; says nothing more exact than the county. "Not sure": the vet's rules say which setting to use. | Include |
| 3 | What is the ground like where you will build? | flat and dry; sloping; low, gets wet after heavy rain; not sure | Deep litter must stay dry; wet ground spreads disease. The sketch can put the house on the higher side, the manure shed downhill and the water point away from it, and add a note to have drainage checked by the fundi. No foundation advice (structure stays with the fundi or engineer, Q-009). | Not personal. Safety: the plan only places things on the sketch; anything about foundations or raising the floor is structural and left out. | Include |
| 4 | Have you kept chickens before? | no, this is my first time; yes, a few home chickens; yes, I have kept layers before | The step-by-step plan can explain more for first-timers (for example, extra steps to learn the basics first) and less for experienced farmers. It changes the wording only, not the numbers, so it needs no new checked rule. | Describes the farmer, but cannot identify him; covered by the privacy rules (Q-036). | Include |
| 5 | When do you plan to start? | within 3 months; in 3 to 12 months; not sure | Could put months on the step-by-step plan, but the steps already work as "week 1, week 2" from whenever he starts, and his plan is deleted 30 days after his last visit anyway. | Not personal. | Leave out |
| 6 | How far is the nearest house or water source (well, river)? | fixed distance bands | Only useful if plans deal with siting distances, which is still open (Q-043). If Q-043 is answered "leave it out with a note to check with the county", this is not needed. | Not personal, but a farmer's guess could give false comfort about legal distances, so it needs a checked rule and a checker. | Leave out, unless Q-043 brings siting into plans |
| 7 | Do you have a building you want to reuse? | none; an old store or shed; an old poultry house | Reuse can save money, but judging whether an old building is strong and big enough is structural work, which plans do not do (Q-009), and its size would need more number fields. | Not personal. Safety: a plan built around an unchecked old building could look like approval of it. | Leave out |
| 8 | Who will look after the birds, and how will you sell the eggs? | for example: family only, one worker, more; at the farm, local shops, a buyer | Neither the rough plan nor the final design has a part that uses these. Egg selling leads to prices and payments, which plans leave out (no prices, Q-005; payment words such as M-Pesa are stopped, Q-041). | Not personal, but invites money talk the planner avoids. | Leave out at first |

Options for komy: a) add the four marked "Include" (1 to 4) (analyst
recommendation: each changes what the plan shows, none identifies the
farmer, and the form stays short on a phone); b) add only 1 and 2, the two
that change the numbers most; c) choose your own from the list; d) add
nothing and keep the six fields.

What changes once komy answers: FR-001 and its oracle list the added
fields; FR-007 lists which added fields go to Claude (each is a fixed
choice, not a place, so Q-007's "county only" still holds; the data-owner
confirms in the same answer); the vet's rule work in launch precondition
LP-P1 grows for 1, 2 and 3; the NFR-006 test set covers texts for the new
choices; the notice (FR-011) already covers "his answers".

## Open questions
One non-blocking question is proposed in the FR-009 rework after review
pass 013: PQ-115. PQ-111 to PQ-114, proposed earlier in this rework,
are answered (below). The lead records PQ-111 to PQ-115 as MANIFEST.md
Questions rows through `pex.sh` (F-049). Recorded open
questions, not repeated here: Q-014, Q-018 and Q-025 to Q-027 (all
non-blocking); Q-062 (Gate 3, non-blocking). Q-017, Q-058 and Q-059 are
answered (SRC-031); Q-060 (proposed as PQ-60) is answered (SRC-035);
Q-061 is re-answered after the Gate 2 reopen (SRC-039; the earlier
answer, SRC-036, is superseded); Q-065 and Q-066 are answered, and Q-038
is updated by Q-065 a (SRC-040); Q-024, Q-028, Q-030 and Q-063 are
answered (receipt "group 3 confirmed, push"); Q-064 is answered a at the
v006 approval; Q-074 is answered A (SRC-045); Q-075 is answered yes
(SRC-046; see "Answered since the second Gate 2 reopen"); Q-076 is
answered a (SRC-047); Q-077 is answered b (SRC-048); Q-078 is answered
c (SRC-049; all three: see "Answered since review pass 008"); Q-079 is
answered a and Q-080 is answered "carry on" (SRC-050; see "Answered
since review pass 009"); Q-081 is answered a (SRC-051; see "Answered
since review pass 010"). No blocking question is open.

### PQ-115 - Wording of the land-size line when the land cannot hold the house and the other places
Class: non-blocking. Gate: 2. Answer owner: product-owner (komy).
Due: before the building team's packet for this change is frozen, with
the rest of the FR-009 wordings for the Q-070 list.
Question: when the length and width each fit, but the land is too small
for the smallest house together with the feed store, water point,
manure shed and clean-entry point (judged on its longer and shorter
sides and on the ground answer), what does the line say?
Why it matters: review requirements-013 F-045 found that the rules
refuse such land, and that the v013 FR-009 gave this refusal no line.
A farmer who followed "Length: must be from 3 to 30 metres." and
entered 3 m by 6 m on flat, dry ground would be refused again, with
only the heading line. The smallest land depends on the ground answer
(with the test copy's made-up rules, 8 by 4 metres on flat or "not
sure" ground and 9 by 4 metres on sloping or wet ground), so this line
names the land, not one side, and its numbers depend on the ground,
which goes beyond what komy was shown under PQ-111.
Example answers: (a) "Land size: too small for the house and the other
places the plan needs. The smallest land the planner can plan for here
is about 8 by 4 metres."; (b) as (a), without the numbers ("Land size:
too small for the house and the other places the plan needs."); (c) as
(a), and also naming the ground answer ("... for flat and dry
ground ...").
Recommended default: (a). The numbers come from the checked rules for
his ground answer, longer side by shorter side, in his unit, each side
rounded up to one decimal place in feet; "about" covers that rounding.
The Swahili line joins the Q-070 list. The budget line kept for a
raised lowest band (FR-009 (e)) also joins that list; proposed English:
"Budget: the planner cannot plan for this budget. The smallest budget
it can plan for is <band>."

### PQ-114 - What a submit still sending "under KES 200,000" sees (answered: choose a listed budget)
Answer: "\"Choose a listed budget\" (Recommended)" (komy, 2026-12-10,
direct user turn relayed by the lead; written copy on line 27 of
`evidence/I001-TASK-014/sitting.md`): the heading line, then "Budget:
choose one of the listed budgets.". When the same submit also has
other wrong answers, each gets its own line as well, as PQ-112's one
line per wrong answer gives (review requirements-013 F-050; for komy's
approval brief). The general wording of v012 is no longer used for the
farmer's answers. Carried by FR-009 (statement, oracle (18) and (19))
and VER-009.
Class: non-blocking. Gate: 2. Answer owner: product-owner (komy).
Due: before the building team's packet for this change is frozen, with
the rest of the FR-009 wordings for the Q-070 list.
Question: after "under KES 200,000" is taken off the form, a form opened
before the change (or a saved page) can still send it. It is refused as
a choice not on the list, with no plan and no AI request. Should the
message have a line naming the budget, or show the general wording?
Why it matters: FR-009's oracle checks this message, so the
build cannot be checked without it; a farmer with an old open form who
sees only the general wording will not know the budget is the answer to
change.
Example answers: (a) the FR-009 heading line, then "Budget: choose one
of the listed budgets."; (b) the general wording used today ("These
inputs do not fit the rules, so the planner makes no plan. Please check
your numbers and the budget band, then try again."); (c) as (a), and
the line also lists the two budgets.
Recommended default: (a). It follows komy's "say which answer is
wrong", uses his approved heading-line pattern, and its Swahili line
joins the Q-070 list.

### PQ-111 - Does the FR-009 message give the allowed numbers? (answered: yes, like that)
Answer: "Yes, like that (Recommended)" (komy, 2026-12-10, receipt
user-turn:2026-12-10-fr001-remove-under-200k; MANIFEST.md Invalidations
row 2026-12-10T11:43:45Z; written copy on line 26 of
`evidence/I001-TASK-014/sitting.md`): the allowed range is given in the
farmer's unit, and the feet rounding below stands. Carried by FR-009
(statement, example, oracle). Review requirements-013 F-045 found that
the default's "any number shown is always accepted" does not hold
against the rules as built; FR-009 now says a value at each shown limit
passes that line's check provided the other answers fit, and the land
as a whole gets its own line (PQ-115).
Class: non-blocking. Gate: 2. Answer owner: product-owner (komy).
Due: at the approval of the requirements version that carries this
FR-009, so the wordings can join the Q-070 list before the build.
Question: when an answer does not fit, should the message give the
allowed numbers (for example "Length: from 3 to 30 metres"), or only say
that the answer is too small, too large or not a whole number?
Why it matters: komy asked for the message to say which answer is wrong
("yes, make the message say which answer is wrong"); he did not say
whether it gives numbers. Numbers let the farmer fix his answer in one
try, but they then must be kept equal to the checked rules whenever a
checker changes them (FR-017), and a size in feet must be rounded.
Example answers: (a) yes, give the numbers; (b) no, only say too small,
too large or not a whole number; (c) give numbers for the size and the
layers, and only name the allowed bands for the budget.
Recommended default: (a). The numbers come from the checked rules, never
typed into the wording. For the length and width, the numbers given are
the ones that really pass, so the range and the smallest house are
taken together (with the test copy's made-up rules, length "from 3 to
30 metres", not "from 2 to 30"). In feet, the smallest value is rounded
up and the largest rounded down to one decimal place (3 m shows as
"9.9 feet", not "9.8"), so any number shown is always accepted.

### PQ-112 - Exact wording of the FR-009 message, in English and Swahili (answered: yes, like that)
Answer: "Yes, like that (Recommended)" (same turn and receipt as
PQ-111): the heading line "Some answers do not fit the rules, so the
planner makes no plan:", then one line per wrong answer with the
allowed range in the farmer's unit (for example "Length: must be from 3
to 30 metres."), in English and Swahili; the farmer's own number is not
repeated back; the exact Swahili text joins komy's Q-070 fixed-wording
list. Carried by FR-009 (statement, example, oracle).
Class: non-blocking. Gate: 2. Answer owner: product-owner (komy), who
approves fixed wordings as one two-language list (Q-070).
Due: before the building team's packet for this change is frozen.
Question: what exactly does the message say, in English and in Swahili,
and does it repeat the number the farmer typed?
Why it matters: the wording is what the farmer reads; FR-009's oracle
checks the shown message against komy's approved list, so the build
cannot be checked without it.
Example answers: (a) one heading line, then one line per answer that
does not fit, for example "Some answers do not fit the rules, so the
planner makes no plan:" then "Length: must be from 3 to 30 metres." and
"Number of layers: must be a whole number from 20 to 5000.", with the
same lines in Swahili; (b) one sentence per answer with no heading;
(c) as (a), and also repeat the farmer's own number ("you entered 2.5
metres").
Recommended default: (a), without repeating the farmer's number: he
can see his answers on the form, and nothing he typed is written back
into the page. The Swahili lines are written the same way as the other
fixed Swahili wordings on the Q-070 list, and komy approves both
languages together.

### PQ-113 - How the budget refusal is worded (answered: remove the choice)
Answer: "Remove the choice" (same turn and receipt as PQ-111): the
"under KES 200,000" band is taken off the form, so FR-001 lists only
"KES 200,000 to 500,000" and "over KES 500,000"; the budget band
cannot fail FR-009 while the checked rules' lowest band is "KES 200,000
to 500,000" (review requirements-013 F-046; FR-009 keeps a budget line
for a later raise). The lead widened the reopen to FR-001 (MANIFEST.md
Invalidations row 2026-12-10T11:43:45Z). Carried by FR-001 (statement,
source, oracle), FR-009 (statement, example, oracle, dependencies), the
exception "Inputs too small or out of range" and the fixed-texts row of
"Kinds of number in a plan". What an old form still sending the removed
value sees is PQ-114.
Class: non-blocking. Gate: 2. Answer owner: product-owner (komy).
Due: with PQ-112.
Question: the "under KES 200,000" band is always refused, and the
farmer cannot fix it by typing a different number. What should the
message say about it?
Why it matters: unlike a size or a count, the budget band is the
farmer's money; the message must not read as advice to borrow or spend
more, and must still say what is allowed.
Example answers: (a) name the band and the smallest band the planner
can plan for, for example "Budget: the planner cannot plan for under
KES 200,000. The smallest budget it can plan for is KES 200,000 to
500,000."; (b) as (a), and add that he can ask komy for help (the
fallback in "Exceptions and manual fallbacks"); (c) as (a), and add
that he can come back when his budget is larger.
Recommended default: (a). It names the answer and what is allowed, and
says nothing about how to find the money. Removing the "under KES
200,000" choice from the form instead would change FR-001, which is
outside this reopen.

### Q-064 - Notice wording about Anthropic under zero data retention (answered a)
komy answered "Q-064 a" when he approved requirements v006 (MANIFEST.md
Approvals, requirements/v006): if Anthropic grants zero retention, the
notice states that shorter period, not the confirmed 30-day sentence as
an upper limit. The sentence itself is written when a grant exists, and
is translated and lawyer-checked before production uses that arrangement
("Anthropic's copy, stated once" item (2), LP-P7 (b)(iv)). FR-011's
statement and oracle keep their v006 wording, which refers to "the
sentence Q-064 settles" (review pass 008, F-037). komy widened the reopen
to FR-011 (SRC-047), so its Open-questions field now shows Q-064 as
answered a.

### Q-075 - Fundi or quantity surveyor re-checks later changes (answered yes)
Proposed in the previous rework and recorded by the lead as Q-075. komy
answered yes (receipt "Q-075 yes, push", SRC-046): the fundi or quantity
surveyor also re-checks every later change to the materials rules and the
budget-to-birds table before farmers see them, and the reopen was widened
to RISK-008 (MANIFEST.md Invalidations row 2026-12-01T11:53:58Z). Carried
by BR-002, FR-017, VER-029, RISK-002 and RISK-008.

## Answered since review pass 001
For the record; the answers are in MANIFEST.md and the sources in
`01-stakeholders.md`.

| Proposed as | Recorded as | Finding | Where it now lands |
| --- | --- | --- | --- |
| PQ-36 | Q-036 | F-001 | BR-007, FR-011, RISK-009 |
| PQ-37 | Q-037 | F-001 | FR-011 |
| PQ-38 | Q-038 | F-002, F-013 | FR-006, NFR-003, "Where planner data may sit", RISK-010 |
| PQ-39 | Q-039 | F-003 | FR-002, FR-005, target process step 6 |
| PQ-40 | Q-040 | F-004 | BR-002, "Kinds of number in a plan" |
| PQ-41 | Q-041 | F-005, F-014 | FR-003, FR-012, NFR-006, CON-002 |
| PQ-42 | Q-042 | F-006 | BR-001, VER-017 |
| PQ-43 | Q-043 (answered a, SRC-030) | F-007 | BR-008, FR-002, FR-003, FR-005, RISK-011, VER-017, VER-026 |
| PQ-44 | Q-044 (answered yes, SRC-030); read-back done as Q-051 to Q-054 | F-008 | "Approval preconditions" |
| PQ-45 | Q-045 | F-009 | FR-001, FR-009 |
| PQ-46 | Q-046 | F-009 | FR-015 |
| PQ-47 | Q-047 | F-010 | FR-014, OUTCOME-001 guardrail |
| PQ-48 | Q-048 | F-011 | BR-005, FR-013 |
| PQ-49 | Q-049 | F-012 | BR-006, FR-008, NFR-005 |
| proposed reclassification | Q-015, Q-016, Q-033, Q-034, Q-035 answered | F-001, F-004, F-006, F-008 | FR-001, FR-011, BR-002, CON-001, FR-003 |
| none | Q-050 | F-014 | "Launch preconditions" |
| proposal for Q-055 | Q-055 (answered a, SRC-030) | F-009 | FR-001, FR-007, FR-016, LP-P1, NFR-006, RISK-013, VER-027 |
| PQ-56 | Q-056 (answered a, SRC-030) | F-002 | BR-005, FR-006, FR-011, "Where planner data may sit", RISK-010, VER-019; start point of the 31 days was PQ-58, since answered as Q-058 (SRC-031) |
| PQ-57 | Q-057 (answered yes, SRC-030) | F-008 | BR-001, BR-002, FR-011, FR-014, "Kinds of number in a plan", LP-P3 |

## Answered since review pass 002
komy's reply "1 b, 2 a, 3 a, 4 yes" of 2026-11-30 (SRC-031).

| Proposed as | Recorded as | Finding | Where it now lands |
| --- | --- | --- | --- |
| PQ-58 | Q-058 (answered b) | F-015 | status note, target process step 9, "Where planner data may sit" (backups row), BR-005, FR-006, FR-011, RISK-010, new RISK-014, VER-019; glossary "Backup" and "Notice" |
| open non-blocking question | Q-017 (answered a) | F-016 | "Launch preconditions" LP-P6 and LP-P7, new BR-009, BR-007, RISK-009, new VER-028; brief conflict 12 |
| lead's question | Q-059 (answered a) | F-017 | "Kinds of number in a plan", "Launch preconditions", target process step 8, BR-002, BR-009, FR-005, RISK-008, VER-016, VER-028 |
| PA-03 | A-003 (validated) | F-011 (pass 001) | BR-005, FR-013 assumptions |
| PA-01, PA-02 | A-001, A-002 (open) | F-010 (pass 001) | FR-001 assumption; OUTCOME-001 target |

Findings fixed without a new owner answer: F-018 (definition of last
visit, put to komy as PQ-60 and since answered as Q-060, see below),
F-019 (numbers in words, FR-003, NFR-006, VER-003), F-020 (equipment
counts, "Kinds of number in a plan", LP-P1, FR-005, analyst reading of
Q-002), F-021 (BR-005 example), F-022 (platform facts cited from SRC-032
to SRC-034).

## Answered since review pass 003
komy's replies "Q-060 a, push" and "Q-061 a, push" of 2026-11-30
(SRC-035, SRC-036). "push" is an instruction to save work, not part of
either answer (SRC-035).

| Proposed as | Recorded as | Finding | Where it now lands |
| --- | --- | --- | --- |
| PQ-60 | Q-060 (answered a) | F-018, F-023 | status note, "Last visit, stated once", exceptions (forwarded link, link preview, komy's help), approval preconditions 3 and 5, BR-005, FR-004, FR-006, FR-011, FR-013, RISK-005; glossary "Last visit" |
| lead's question (review F-024) | Q-061 (answered a) | F-024 | "Deletion and backup limits, stated once", new "Anthropic's copy, stated once", target process step 9, "Where planner data may sit" (AI provider row), approval precondition 6, LP-P7, BR-005, BR-009, FR-006, FR-011, RISK-009, RISK-010, VER-019, VER-020, VER-028; glossary "Notice" |

Also from the pass 003 observations, with no new owner answer: SRC-031
to SRC-034 are no longer called "proposed", and the working-tree retrieval
caveat of SRC-032 to SRC-034 is stated ("Where planner data may sit", the
source register); LP-P4 names ODPC registration and the DPIA in the
lawyer's data-handling check (analyst reading of Q-016); LP-P6 says which
platform items SRC-034 quotes and which still need a record.

## Answered since the Gate 2 reopen
komy reopened Gate 2 on 2026-11-30 after SRC-037 and re-answered Q-061
(receipt "Reopen I-002 requirements, option A, push", SRC-039). "push" is
an instruction to save work, not part of the answer.

| Proposed as | Recorded as | Finding | Where it now lands |
| --- | --- | --- | --- |
| lead's re-ask after SRC-037 | Q-061 (re-answered: option A, platform-only promise, honest notice) | Invalidations row 2026-11-30T23:01:18Z | status note, "Deletion and backup limits, stated once", "Anthropic's copy, stated once", target process step 9, "Where planner data may sit" (AI provider row), approval preconditions 4 and 6, "Launch preconditions" intro and LP-P7, BR-005, BR-007, BR-009, FR-006, FR-011, RISK-009, RISK-010, new RISK-015, VER-019, VER-020, VER-028; glossary "Notice", "Launch precondition", "Flagged item"; AI provider and legal reviewer rows of the stakeholder map; brief conflicts 12 and 15 and profile recommendation |
| none (evidence SRC-038) | none | none | target process step 10, BR-006 and FR-008 dependencies (Anthropic's monthly spend limit as a possible second stop) |

## Answered since review pass 005
komy's reply "Q-065 a, Q-066 wording confirmed, safeguards no, push" of
2026-12-01 (SRC-040). "push" is an instruction to save work, not part of
any answer.

| Proposed as | Recorded as | Finding | Where it now lands |
| --- | --- | --- | --- |
| lead's question (review F-025) | Q-065 (answered a); Q-038 updated by it | F-025 | status note, "Anthropic's copy, stated once" item (1), target process step 9, "Where planner data may sit" (AI provider row), approval precondition 7, LP-P7 (b), FR-006, FR-011, RISK-010, RISK-015, VER-019, VER-020, VER-028 |
| lead's question (review F-027, F-028) | Q-066 (wording confirmed; safeguards no) | F-027, F-028 | "Anthropic's copy, stated once" items (2) and (6), "Where planner data may sit" (new row for komy-owned stores), LP-P7 (b), FR-006, FR-011, RISK-010, RISK-015, VER-019, VER-020, VER-028 |
| none (analyst proposal) | none | F-026 | target process step 10, exceptions "AI unavailable or its text fails the check", BR-006 and FR-008 dependencies, FR-012, RISK-012, VER-021 |
| none | none | F-029 | "Anthropic's copy, stated once" item (7) (DEC-001 is out of date and must be replaced before Gate 3 presents it) |

Also from the pass 005 observations, with no new owner answer: the three
analyst readings komy confirmed at the v004 approval (equipment counts
checked by the vet, the Swahili county note by the translator, the
lawyer's statement on ODPC registration and a DPIA) now cite that
confirmation (MANIFEST.md Approvals, requirements/v004, receipt "I approve
requirements v004 sha256:5b981555. The four points are confirmed"); Q-064
is described as recorded and open, not proposed.

## Answered since the second Gate 2 reopen
komy answered Q-068 yes (receipt "group 3 confirmed, push"), then chose
to reopen the requirements for that change with "6 a" (MANIFEST.md
Invalidations row 2026-12-01T08:17:07Z; receipt "1 A, 2 A, 3 yes, 4 yes,
5 yes, 6 a, 7 a, push", SRC-043). "push" is an instruction to save work,
not part of any answer. The other items in that turn (DEC-015, DEC-016,
Q-069 to Q-072) belong to Gate 4; since the second widening, Q-069 and
Q-070 are also carried by FR-018 (see the last table below).

| Proposed as | Recorded as | Finding | Where it now lands |
| --- | --- | --- | --- |
| lead's question after SRC-042 | Q-068 (answered yes; Gate 2 reopened by "6 a", SRC-043) | none | status note, exceptions "AI unavailable or its text fails the check", FR-012 (c), its source and acceptance oracle, RISK-012 treatment, VER-021 |

komy answered Q-067 yes (receipt "group 1 confirmed"), then widened the
reopen with "1 yes" (MANIFEST.md Invalidations row 2026-12-01T11:20:17Z;
receipt "1 yes, 2 yes, push", SRC-044), because SRC-041 shows that an
ordinary organization's Console has no "Standard data retention" setting.
"2 yes" answers Q-073 (Gate 4); since the second widening it is also
carried by FR-018 (see the last table below).

| Proposed as | Recorded as | Finding | Where it now lands |
| --- | --- | --- | --- |
| lead's question after SRC-041 | Q-067 (answered yes; reopen widened by "1 yes", SRC-044) | none | status note, "Anthropic's copy, stated once" item (1a), LP-P7 (b)(i) and its sources, VER-019, VER-028 |

After review pass 007 (F-030 to F-033), komy widened the reopen a second
time with "widen" and answered Q-074 with "Q-024 A" (MANIFEST.md
Invalidations row 2026-12-01T11:37:41Z; impact set BR-002, BR-006,
FR-008, NFR-005, VER-008, RISK-002, RISK-006; receipt "widen, Q-024 A,
push", SRC-045). "push" is an instruction to save work, not part of any
answer. The table also carries answers given earlier that v007 did not
carry (review F-030 to F-032).

| Proposed as | Recorded as | Finding | Where it now lands |
| --- | --- | --- | --- |
| lead's question after review pass 007 | Q-074 (answered A: the cap stays exact; each preliminary plan sets aside enough for its final design; new preliminary plans stop earlier; SRC-045) | F-030 | status note, target process step 10, exception "Monthly cap reached", BR-006, FR-008, NFR-005, VER-008, RISK-006 |
| recorded Gate 2 question | Q-024 (answered yes, receipt "group 3 confirmed, push"; reconciled by Q-074 A) | F-030 | as Q-074; FR-018 (final designs not limited by the daily limits) |
| recorded Gate 2 question | Q-030 (answered yes, receipt "group 3 confirmed, push") | F-031 | BR-002, new FR-017, new VER-029, RISK-002; Q-075 proposed for the fundi's rules (now answered; see below) |
| recorded Gate 2 question, numbers at Gate 4 | Q-028 (answered yes, receipt "group 3 confirmed, push"), Q-069 (5 per address, 60 overall; SRC-043), Q-073 (about 10 per address in practice; 60 exact; SRC-044), Q-070 (fixed wordings as one list; SRC-043) | F-031 | target process step 10, exception "Daily limit reached", new FR-018, new VER-030, BR-006 dependencies, RISK-006 |
| recorded Gate 3 question | Q-063 (answered yes, receipt "group 3 confirmed, push") | F-032 | status note and "Open questions" only; it concerns the platform's component check (Gate 3) and changes no requirement |
| recorded Gate 3 question | Q-064 (answered a at the v006 approval) | F-032 | status note, "Anthropic's copy, stated once" item (2), approval precondition 7, LP-P7 (b)(iv), "Open questions"; brief. FR-011 was also changed in v008; after review pass 008 (F-037) it is back to its v006 wording, since no recorded impact set lists it |
| none (v006 approval) | FR-012 (b) and (c) confirmed by komy | F-032 | exception "AI unavailable or its text fails the check", FR-012, RISK-012, "Notes for the lead" |
| none (MANIFEST.md Decisions) | DEC-001 superseded by DEC-011 | F-032 | "Anthropic's copy, stated once" item (7), "Notes for the lead" |
| none (evidence SRC-042) | none | F-033 | exception "AI unavailable or its text fails the check", FR-012 (c) and its oracle (HTTP 403 `permission_error`; rule for unlisted refusals), RISK-012, VER-021 |

komy then answered Q-075 yes, which widened the reopen to RISK-008
(MANIFEST.md Invalidations row 2026-12-01T11:53:58Z; impact set RISK-008;
receipt "Q-075 yes, push", SRC-046). "push" is an instruction to save
work, not part of the answer.

| Proposed as | Recorded as | Finding | Where it now lands |
| --- | --- | --- | --- |
| Q-075 (proposed in the previous rework, after F-031) | Q-075 (answered yes: the fundi or quantity surveyor also re-checks every later change to the materials rules and the budget-to-birds table before farmers see them; reopen widened to RISK-008; SRC-046) | F-031 | status note, BR-002 (statement, source, oracle, open questions), FR-017 (title, statement (b), source, rationale, consequence, example, oracle), VER-029, RISK-002 treatment, RISK-008 (links, verification, treatment), "Open questions" |

## Answered since review pass 008
No new owner answer. Review pass 008 (F-034 to F-037) is addressed within
the recorded impact sets; the readings below go to komy's approval brief.

| Proposed as | Recorded as | Finding | Where it now lands |
| --- | --- | --- | --- |
| none (follows from Q-074 A: an amount is set aside only for a plan that exists) | none | F-034 | status note, target process step 10, exception "Monthly cap reached", BR-006 (statement, oracle), FR-008 (statement, consequence, example, oracle (1) and (6), open questions), NFR-005 (scenario, measure), VER-008 (title, method) |
| none (analyst reading of Q-074 A with Q-049; for komy's approval brief) | none | F-035 | status note, target process step 10, exception "Monthly cap reached", BR-006 (statement, oracle), FR-008 (statement, oracle (1), (3) and (9), open questions), NFR-005 (measure), VER-008 (method) |
| none (DEC-015 and Q-073 for shared addresses; analyst proposal on failed starts, for komy to confirm at approval) | none | F-036 | status note, exception "Daily limit reached", FR-018 (statement, source, example, oracle), VER-030 (method), RISK-006 (statement, treatment) |
| none | none | F-037 | FR-011 returned to its v006 wording (statement, oracle, open questions); Q-064 a kept in the status note, "Anthropic's copy, stated once" item (2), approval precondition 7, LP-P7 (b)(iv), "Open questions" and the "Answered since" tables |
| none (review pass 008 observations) | none | none | FR-017 dependencies (LP-P1 and LP-P2); target process step 10 (worked example of how much of the cap waiting plans hold back, from the Gate 4 draft's design estimates) |

komy then answered Q-076 a and widened the reopen to FR-014 and FR-011
with "a, widen" (MANIFEST.md Invalidations row 2026-12-01T15:52:32Z;
impact set FR-014, FR-011; receipt "a, widen, push", SRC-047). "push" is
an instruction to save work, not part of the answer.

| Proposed as | Recorded as | Finding | Where it now lands |
| --- | --- | --- | --- |
| lead's question after the review pass 008 observation "Harm pause and final designs" | Q-076 (answered a: during a harm pause final designs also wait; farmers can still open and read their existing plans; reopen widened to FR-014 and FR-011; SRC-047) | none | status note, exception "A plan is wrong and the farmer complains", FR-014 (title, statement, source, example, oracle, dependencies, open questions), VER-024 (title, method), RISK-002 treatment |
| recorded Gate 3 question | Q-064 (answered a at the v006 approval; FR-011 added to the reopen by "widen", SRC-047) | F-037 | FR-011 Open-questions field only (statement and oracle keep their v006 wording); "Open questions" subsection Q-064 |

komy then widened the reopen to VER-024 with "1 yes" and answered Q-077
with "2 b" (MANIFEST.md Invalidations row 2026-12-01T15:56:07Z; impact
set VER-024; receipt "1 yes, 2 b, push", SRC-048). "push" is an
instruction to save work, not part of either answer.

| Proposed as | Recorded as | Finding | Where it now lands |
| --- | --- | --- | --- |
| lead's question after the Q-076 rework (VER-024 is FR-014's own test) | widening to VER-024 ("1 yes", SRC-048) | none | VER-024 (title and method as changed for Q-076 a, kept; method extended for Q-077 b) |
| lead's question on results already being written when a harm report arrives | Q-077 (answered b: the result is held back; the farmer sees the pause message, keeps his plan, and gets the result once the rule checker has looked; SRC-048) | none | status note, FR-014 (statement, source, example, oracle (6) and (7), dependencies, open questions), VER-024 (method: in-flight case) |

komy then answered Q-078 with "Q-078 c" (MANIFEST.md Questions row
Q-078; receipt "Q-078 c, push", SRC-049). "push" is an instruction to
save work, not part of the answer.

| Proposed as | Recorded as | Finding | Where it now lands |
| --- | --- | --- | --- |
| analyst's proposed question after Q-077 b (a held result built on a rule changed during the pause) | Q-078 (answered c: a held result is shown after the resume only if the rule it used was not changed during the pause; otherwise it is made again under the corrected rule, with a new AI request and its cost; SRC-049) | none | status note, exception "A plan is wrong and the farmer complains", FR-014 (statement, source, example, oracle (6) and (8), dependencies, open questions), FR-008 (statement, source, oracle (11)), VER-024 (method: unchanged-rule and changed-rule cases), "Open questions" |

## Answered since review pass 009
komy answered "1 a, 2 yes, 3 carry on" (MANIFEST.md Questions rows Q-079
and Q-080, Invalidations row 2026-12-01T16:38:51Z; receipt "1 a, 2 yes,
3 carry on, push", SRC-050). "push" is an instruction to save work, not
part of any answer. Review pass 009 (F-038 to F-040) is addressed within
the recorded impact sets.

| Proposed as | Recorded as | Finding | Where it now lands |
| --- | --- | --- | --- |
| lead's question after review pass 009 F-038 (may komy resume before a rule found wrong is corrected, re-checked and approved?) | Q-079 (answered a: no; the pause lasts until the corrected rule version has been re-checked and approved under FR-017; then held results built on the old rule are remade, Q-078 c; SRC-050) | F-038 | status note, FR-014 (statement, source, example, oracle (9), dependencies, open questions), VER-024 (method: rule-found-wrong case), RISK-002 treatment, "Open questions" |
| lead's question on widening the reopen to OUTCOME-001 ("2", no Questions row) | widening from Gate 1 to OUTCOME-001 ("2 yes", Invalidations row 2026-12-01T16:38:51Z; SRC-050) | review pass 009 observation "OUTCOME-001 guardrail" | `00-brief.md` OUTCOME-001 guardrail (a harm report pauses new plans and final designs, Q-076 a); status note |
| lead's framing question after many review passes | Q-080 (answered "carry on": the framing is not the problem; requirements work carries on as framed; SRC-050) | review pass 009 observation "Ninth pass" | status note, "Open questions"; no node changed |
| none (analyst readings and an analyst proposal, for komy's approval brief) | none | F-039 | FR-014 (statement, example, oracle (8), dependencies), VER-024 (method): only a visit under "Last visit, stated once" starts a remake; no second request while one runs; next attempt at the next visit; at most one attempt per visit and 3 per plan per Kenya day (proposal) |
| none (analyst reading of Q-074 A with Q-078 c, for komy's approval brief) | none | F-040 | FR-008 (statement, open questions), FR-014 (statement), RISK-002 treatment (Q-078 c), `01-stakeholders.md` glossary row "Wrong-plan report", "Notes for the lead" approval-brief list |

## Answered since review pass 010
komy answered "Q-081 a" (MANIFEST.md Questions row Q-081; receipt
"Q-081 a, push", SRC-051). He named the question id himself. "push" is an
instruction to save work, not part of the answer. Review pass 010 (F-041)
is addressed within the recorded impact sets.

| Proposed as | Recorded as | Finding | Where it now lands |
| --- | --- | --- | --- |
| lead's question after review pass 010 F-041 (what a farmer sees on a plan already shown that used a rule found wrong) | Q-081 (answered a: a fixed notice that the plan used a rule since corrected, and a remake under the corrected rule at the farmer's next visit, cap and limits applying; SRC-051) | F-041 | status note, FR-014 (statement, source, example, oracle (10), open questions), FR-008 (statement: shown-plan remakes), VER-024 (method: shown-plan case), RISK-002 treatment, exception "A plan is wrong and the farmer complains", `00-brief.md` OUTCOME-001 guardrail, `01-stakeholders.md` glossary row "Wrong-plan report", "Open questions" |
| none (analyst reading of FR-012's wording, for komy's approval brief) | none | review pass 010 observation "Remakes and FR-012's counts" | FR-014 (statement, example, oracle (11)), VER-024 (method); FR-012 not edited |

## Answered since review pass 011
No new owner answer and no new reopen. Review pass 011 (F-042 to F-044)
and its observations are addressed within the recorded impact sets
(FR-014, FR-008, VER-024, RISK-002) and in prose.

| Proposed as | Recorded as | Finding | Where it now lands |
| --- | --- | --- | --- |
| none (follows the plain meaning of Q-081 a, SRC-051: a rule found wrong brings the notice; not a new decision) | Q-081 (answered a) | F-042 | FR-014 (statement: komy records the checker's finding as soon as the checker reports it, apart from any resume attempt, and the notice shows from that record, during the pause; example; oracles (9) and (10)), VER-024 (rule-found-wrong and shown-plan cases), RISK-002 treatment, "Notes for the lead" |
| none (analyst reading for komy's approval brief) | none | F-043 | FR-014 (statement, example, oracle (11)), VER-024 (method); FR-010 and OUTCOME-001 not edited |
| none (analyst reading; one message per stage, no new wording) | none | F-044 | FR-014 (statement, example, oracle (10)), VER-024 (shown-plan case) |
| none | none | observation "FR-008 bookkeeping" | FR-008 Source lists SRC-051 |
| none | none | observations "Cap and limits apply", "Rules corrected outside a harm pause", "Volume of shown-plan remakes" | RISK-002 treatment (residual for a rule found wrong outside a harm pause); "Notes for the lead" (approval-brief bullet for review pass 011) |

## Notes for the lead (outside the drafts)
- **FR-009 rework (third Gate 2 reopen, 2026-12-10):**
  - VER-009 (widened 2026-12-10T11:45:39Z) runs every FR-009 fixture,
    (1) to (20), in English and Swahili. VER-001 (widened
    2026-12-10T11:51:45Z, review requirements-013 F-048) now checks
    each field's choices in both languages, including that "under KES
    200,000" is absent.
  - Questions: PQ-111 to PQ-114 are answered (sitting.md lines 26 and
    27); PQ-115 (land-size line wording) is open and non-blocking.
    Please record PQ-111 to PQ-115 as MANIFEST.md Questions rows
    (review F-049 (iii)).
  - For komy's approval brief: (1) analyst readings of "make the
    message say which answer is wrong": every failing answer is named,
    not only the first; an empty or unreadable length, width or number
    of layers is also named (FR-009 (c)). (2) Review F-045: the
    PQ-111 promise "any number shown is always accepted" did not hold
    against the rules as built, because the rules also need room on
    the land for the other places, judged on the longer and shorter
    sides and the ground answer. FR-009 now promises only that a value
    at each shown limit passes that line's check provided the other
    answers fit, and gives the land as a whole its own line (PQ-115).
    The land is judged only once the length and width each fit, so a
    farmer who corrects one may then see the land-size line. (3)
    Review F-046: the budget band cannot fail only while the checked
    rules' lowest band is "KES 200,000 to 500,000"; FR-009 keeps a
    budget line, (e), for a later checked table that raises it,
    instead of making it a constraint on the checker. (4) PQ-114: an
    old budget value plus other wrong answers lists every wrong answer
    (one line each, from PQ-112). He can confirm or change each.
  - Out of scope: the rename of "komy" to "the platform" on
    farmer-facing pages and SMS, and the privacy-page contact line
    (sitting.md line 26), are a separate building task, T-032, outside
    this reopen (review pass 013 observation).
  - Observation for Gate 4 (review pass 013): in metres the shown
    numbers are the rule limits unrounded, and the form's number step
    is 0.1 (`apps/planner/fields.py`); a checked limit with two decimals
    could be refused by a phone browser's own check. A design matter.
  - Not covered by FR-009, for Gate 4: the code at Base-sha 8c5f960
    shows the same general message for a submit that has no form token
    and for a fixed-choice value outside its list
    (`apps/planner/views.py` submit; `apps/planner/validate.py`). Apart
    from the old budget value (FR-009 oracle (18) and (19), PQ-114), neither is an
    answer the farmer can give through the form, so FR-009 asks nothing
    of them; which message they get is a design matter. At that SHA the
    removed band is also refused by the rule engine's lowest-band check
    (`apps/planner/engine.py`, `inputs_out_of_range`); how the old value
    is refused after the change is a design matter.
  - FR-001's "a value outside them gets the FR-009 message" still
    holds and is unchanged; FR-001 changes only for the budget choices.
    The PQ-45 row in "Answered since review pass 001" is a historical
    record and is not edited.
- **SRC-039 and SRC-040 are on file:** both records exist in
  `evidence/`, and their source register rows in `01-stakeholders.md` are
  written from them.
- **FR-012 alert triggers:** komy confirmed triggers (b) and (c) at the
  v006 approval. New for his approval brief: the rule that alert (c)
  also fires on any refusal not in FR-012's short-failure list (review
  F-033) is an analyst proposal; he can confirm it or choose "only the
  listed forms", in which case alert (b) is the backstop and RISK-012
  names the gap.
- **For komy's approval brief (Q-074 A and Q-069 readings):** the
  carry-over of set-aside amounts across the month change, the handling
  of a failed final-design attempt, the re-valuing of amounts held and
  set aside when he changes the exchange rate, with the cap winning when
  they no longer fit (FR-008, review F-035), "a new plan is a new
  preliminary plan; final designs are not limited daily" (FR-018), and
  "failed starts count toward the overall 60 but not toward the
  per-address 5" (FR-018, review F-036) are analyst readings or
  proposals; the release of everything held or set aside for a start
  that produces no plan follows from Q-074 A (FR-008, review F-034). Put
  them to him so he can confirm or change them. The worked example in
  target process step 10 shows him how much of the cap waiting plans
  may hold back (design estimates).
- **For komy's approval brief (Q-077 b, Q-078 c and Q-079 a readings,
  review F-039, F-040):** these are analyst readings or proposals in
  FR-014 and FR-008; put each to him so he can confirm or change it: the
  private link given with the pause message for a held preliminary plan;
  a held plan counted as a shown plan for FR-018, on the day it started;
  "the rule it used" meaning any checked rule or table the result used;
  the held result removed at the resume when a rule it used changed; the
  remake made at the farmer's next visit, and only a visit under "Last
  visit, stated once" (the press of "Open my plan", DEC-008) starting
  one, never komy's help opening or a link preview; a visit while a
  remake runs starting no second request and showing the busy message; a
  failed remake keeping the plan and its set-aside amount, with the next
  attempt at the next visit; the bound of at most one remake attempt per
  visit and at most 3 per plan in a Kenya day (analyst proposal; the
  number is the analyst's); remakes not limited daily by FR-018; a
  remade final design that does not fit under the cap waiting until the
  next month, which trades against Q-074 A's promise (FR-008, FR-014);
  and komy recording what the checker found as soon as the checker
  reports it, apart from any resume attempt (review F-042), so the
  planner can refuse a resume while a rule found wrong has no re-checked
  and approved newer version (Q-079 a). The remake's cost was in option
  (b) of Q-078 and in the lead's restatement, not in option (c)
  (SRC-049); the brief should show it.
- **For komy's approval brief (Q-081 a readings, review F-041):** these
  are analyst readings in FR-014; put each to him so he can confirm or
  change it: the notice applies from komy's record that a rule was found
  wrong, which he makes as soon as the checker reports it and apart from
  any resume attempt, so the notice shows during the pause (this follows
  the plain meaning of Q-081 a, "a rule found wrong", and is not a new
  decision; review F-042); remakes still start only after the resume;
  the plan stays readable with the notice until it is remade; "cap and
  limits apply" read as the same cap rules and remake bound as other
  remakes (a shown final design's remake drawing wholly on the free room
  under the cap, since its set-aside amount was released when it was
  shown); the latest shown result is the one remade; a noticed
  preliminary plan cannot be confirmed until it is remade (a confirm
  during the pause shows the same fixed message as any confirm during
  the pause; after the resume his next visit starts the remake, with the
  busy message only while it runs; no new wording; review F-044); a held
  final design is remade while its shown preliminary plan keeps the
  notice; plans on rules merely replaced, not found wrong, are
  untouched; and every remake attempt counts in FR-012's counts (review
  pass 010 observation); and a final design made under the corrected
  version after a correction carries a fixed notice that it was made
  under corrected rules, so the farmer knows why its numbers may differ
  from his earlier plan (review F-041's open point). Both notice
  wordings join the Q-070 list. At the lead's request, FR-008's remake
  text now names shown-plan remakes (a shown final design's remake paid
  wholly from the free room under the cap; analyst reading), and the
  exception "A plan is wrong and the farmer complains", OUTCOME-001's
  guardrail and the "Wrong-plan report" glossary row each have one
  clause for Q-081 a.
- **For komy's approval brief (review pass 011, F-043 and observations):**
  state these plainly. (1) Each plan's final design counts once in
  FR-010's monthly count, the count behind OUTCOME-001's 20 a month: a
  remade final design (shown, or held and then remade) does not count
  again, and a held final design counts once when it is produced, even
  if it is later remade; this is an analyst reading in FR-014, and
  FR-010 is not edited (F-043). (2) Remakes are not limited daily by
  FR-018's daily limits (5 a day per internet address, 60 a day
  overall); they are bounded instead by FR-014's remake bound (at most
  one attempt per visit, at most 3 per plan in a Kenya day) and by the
  monthly cap of FR-008. This is how the drafts read "cap and limits
  apply" in Q-081 a; komy may prefer that remakes also count against
  FR-018's daily limits. (3) A rule found wrong outside a harm pause, in
  an ordinary FR-017 re-check with no harm report, is handled by that
  re-check only: later plans use the corrected rule, but plans already
  shown that used it get no notice and no remake, because Q-081 a covers
  only a rule found wrong after a harm report; RISK-002's treatment
  names this as a residual for the risk-owner. (4) Remakes of shown final
  designs are paid wholly from the free room under the cap, so after a
  widely used rule is found wrong they compete with new preliminary
  plans for the month's KES 25,000: the cap stays exact (Q-074 A), but
  new plans may pause earlier that month.
- **FR-018 and remakes (review pass 009 observation):** FR-018 defines a
  "new plan" as "a new preliminary plan for which an AI request is
  started"; FR-014 says a remade preliminary plan is not a new plan for
  FR-018. FR-018 is not in a recorded impact set (it is new in this
  reopen, not named on an Invalidations row), so per the dispatch it is
  not edited; a cross-reference to FR-014 in its definition needs a
  widening if komy wants it.
- **Prose and Gate 1 text aligned with Q-079 a (at the lead's request):**
  the exception "A plan is wrong and the farmer complains", OUTCOME-001's
  guardrail and the "Wrong-plan report" glossary row now say the pause
  lasts until the rule checker has looked and, if a rule was found wrong,
  until the corrected version is re-checked and approved.
- **FR-011 and Q-064 (review F-037):** komy widened the reopen to FR-011
  (SRC-047); only its Open-questions field changed (Q-064 answered a);
  its statement and oracle keep their v006 wording.
- **FR-014 and final designs during a harm pause (Q-076 a, SRC-047):**
  FR-014 now pauses final designs too. FR-018 is not edited, and FR-008
  was not edited for Q-076 a;
  FR-014 says that a harm pause stops a final design where they say one
  is made while new plans are paused at the cap or limited daily. VER-024
  (FR-014's planned test) is changed to test this; komy widened the
  reopen to VER-024 ("1 yes", MANIFEST.md Invalidations row
  2026-12-01T15:56:07Z, SRC-048), so it is now in a recorded impact set.
  Q-077 b (SRC-048) adds held results to FR-014 and an in-flight case to
  VER-024; FR-018 is still not edited, and FR-014 states how its and
  FR-008's "shown plan" wording applies to a held result. FR-008 is now
  edited for Q-078 c (SRC-049; it is in the recorded impact set of
  2026-12-01T11:37:41Z): its statement, source and oracle (11) say how a
  remade preliminary plan or final design is paid.
- **Q-075 and RISK-008:** Q-075 is answered yes (SRC-046) and the
  reopen was widened to RISK-008, so RISK-008 now follows FR-017 and
  VER-029 and no longer says "later rule changes depend on Q-030". The
  SRC-046 register row in `01-stakeholders.md` was drafted while the
  record was being written; check it against `evidence/SRC-046.md`.
- **Zero retention and the notice (analyst reading of Q-065 a with
  Q-016):** these drafts let production move to a granted zero-retention
  arrangement only together with the notice sentence Q-064 settles,
  translated and lawyer-checked, because the notice must state whichever
  applies and the lawyer checks the notice wording. Put this in the
  approval brief so komy can confirm it.
- **Who checks the notice against Anthropic's terms (LP-P7 b):** komy's
  re-answer does not say. These drafts keep it with komy as data-owner,
  who already owns LP-P7, and give the transfer check (LP-P7 c) to the
  Kenyan lawyer named in LP-P4, as Q-016 gives the lawyer the data
  handling. Put both in komy's approval brief so he can confirm or change
  them.
- **"Signed" read as "accepted in writing" (Q-017):** SRC-037 shows
  Anthropic's DPA is part of its Commercial Terms by reference, with no
  signature step mentioned. The drafts read Q-017's "signed processing
  terms" as terms accepted in writing (signature or online acceptance).
  komy may confirm at approval.
- **DEC-001 is superseded by DEC-011** (MANIFEST.md Decisions), as item
  (7) of "Anthropic's copy, stated once" now says. SRC-037 also notes that Covered Models (Fable 5.x, Mythos 5.x)
  require 30-day keeping and that some features keep longer (Files API
  until deleted), which matters for DEC-011 and for keeping the notice
  true (LP-P7 b).
- **Trace check fails on template files:** `pex.sh trace I-002 --stage
  requirements` reports placeholder ids in `05-data-and-risk.md`,
  `06-delivery-map.md` and `07-execution-handoff.md` (unfilled templates,
  outside the analyst's write paths); the requirements files themselves
  pass `verify-requirements.sh`.
- **Platform items not yet quoted (LP-P6):** SRC-034 quotes LP-1, LP-4,
  LP-5, LP-6a, LP-6b and LP-11 only. A record quoting LP-2, LP-3 and LP-7
  to LP-10 from the same section of docs/evidence/SLICE-001-evidence.md
  would let LP-P6 cite every item it requires. This is not needed for
  approval; it is needed before VER-028 can be passed.
- **Working-tree caveat (SRC-032 to SRC-034):** the researcher could not
  use `git show` and read the files from the working tree. A re-read with
  `git show caa931d8:<path>` would remove the caveat.
- **For komy's approval brief:** the equipment-counts checker (analyst
  reading of Q-002, F-020), the Swahili county note by the translator
  (analyst reading of Q-015), and the lawyer's statement on ODPC
  registration and a DPIA inside LP-P4 (analyst reading of Q-016) were
  confirmed by komy at the v004 approval and are cited as such. The
  fourth v004 point (komy does the LP-P7 check) has changed meaning:
  LP-P7 (b) is now komy's record of the arrangement in use and his check
  that the notice sentence matches it; komy confirmed at the v006
  approval that he owns LP-P7 (b), with the FR-012 triggers (b) and (c)
  and Q-064 a (MANIFEST.md Approvals, requirements/v006).
- **Residual risk for komy's design approval:** RISK-015 (Anthropic may
  keep flagged items up to 2 years and legally held copies longer, without
  telling the platform) is new; like RISK-001 to RISK-014 it goes to the
  risk-owner, not accepted by these drafts.
- **Link previews and the build checks (Gate 3 note):** telling a
  messaging-app preview apart from a person may tempt code that names
  apps such as "WhatsApp", which the existing messaging-app build check
  fails on (SRC-010, CON-002). This is a design matter, not a new rule.
- **Specialist consultations (F-014, Q-050):** the table is still empty.
  Launch preconditions LP-P1 to LP-P5 name the specialists
  (livestock officer or vet; fundi or quantity surveyor; translator; Kenyan
  lawyer). Recording them with `pex.sh specialist require`, required by
  launch, is a lead action.
- **Mixed receipts:** the receipts for Q-033, Q-039, Q-040, Q-045, Q-046
  quote a turn that also says "I approve delivery v001 sha256:d03d8e8a,
  order A ... Q-075 a, Q-074 public at once", and those for Q-034 and Q-050
  quote "I approve handoff v002 sha256:ba9b1fd4". Those parts appear to
  belong to another initiative.
- **MANIFEST receipts (review observation, still open):** Profile-receipt
  and Framing-receipt quote "Q-025 none, Q-026 ...", and Policy-receipt
  quotes "Q-023 b, Q-024 yes, Q-025 yes"; these look like I-001 numbers.
