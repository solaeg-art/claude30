# System design

> Author: system designer. **Gate 4 for the reworked planner**, pass 041
> (2026-12-30): the rework of pass 040 after review design-038 (F-097),
> changing only ADR-025 ((2a), Consequences), the alerts row, the NFR-002
> trace row, "Web process" and "Mail time limit" in "Deployment", the
> "Alert email" failure row, "Change-control Q-228", one "Delegated to
> implementation" line, the F-094 row of "Review design-037 findings", a
> new "Review design-038 findings", "Questions for komy", the readiness
> text and this header, and in `05` one failure-mode row, RISK-229 and
> VER-221. Requirements v041 unchanged. Pass 040
> (2026-12-30): the rework of pass 039 after review design-037 (F-094 to
> F-096 and two observations), changing only ADR-025 ((2a) new, (4),
> Context, Consequences), the alerts row, "Mail time limit" in
> "Deployment", the "Alert email" failure row, the FR-012, FR-018, NFR-002
> and CON-001 trace rows, "Order of edits to shared files" (table joined,
> the two `config/settings/base.py` rows made one), "Change-control
> Q-228", one "Delegated to implementation" line, "What pass 039
> changes", "Questions for komy", a new "Review design-037 findings", the
> readiness text and this header, and in `05` one failure-mode row,
> RISK-229 and VER-221. Requirements v041 unchanged. Pass 039
> (2026-12-30): komy's answer to Q-228 ("Build them in now", gate 4
> reopened by komy), changing only ADR-014 (three new production
> refusals), the new ADR-025 (a time limit on sending alert mail), the
> alerts row of "Integrations and public contracts", "Startup checks in
> production" in "Deployment", two rows of the failure table, "Order of
> edits to shared files" (one new row), one "Delegated to implementation"
> line, a new "Change-control Q-228" section, "In plain words",
> "Questions for komy", the readiness text and this header, and in `05`
> two failure-mode rows, the new RISK-229 and RISK-230, VER-204 and the
> new VER-221. Q-229 (a): runbook lines that say "ask the lead" stay as
> they are; nothing here changes a runbook. Requirements v041 unchanged.
> Pass 038
> (2026-12-25): the change-control return from execution T-084 (TASK-054;
> gate 4 reopened by komy), changing only ADR-005 (front door), a new
> "Front-door logs (T-084)" section, "Order of edits to shared files", the
> SPIKE-005 and SPIKE-006 rows, a new "Change-control T-084" section and
> this header, and in `05` the Logs row, RISK-201 and VER-201. Requirements
> v041 unchanged. Pass 037
> (2026-12-21): the rework of pass 036 after review design-034 (F-093),
> changing only four picture-request rows of the failure table, "Review
> design-034 findings" and this header. Pass 036
> (2026-12-21): the rework of pass 035 after review design-033 (F-090 to
> F-092) with a full sweep of every design file for picture money terms
> (see "Review design-033 findings"), changing only, in this file, the
> money paragraph of the summary for komy, the FR-023, FR-025 and NFR-007
> trace rows, the picture-pot observability row,
> flows 3 and 11, the picture state list, the no-answer failure row, and
> this header, findings and readiness; ADR-019 (5), (6) and Consequences;
> and in `05` the rows its header names. Pass 035
> (2026-12-21): the rework of pass 034 after review design-032 (F-087 to
> F-089), changing only the alerts and "Money settings" rows, the opening
> and three rules of "Picture pot", flows 10 and 17, "Review design-032
> findings", the readiness text, ADR-020 (3), and in `05` RISK-217 and
> VER-216. Pass 034
> (2026-12-21): carries approved requirements v041 (komy's answers Q-216
> (A) to Q-222 and FR-025's failed-request assumption) into pass 033's
> F-085 and F-086 fixes, changing only the alerts row, the "Picture pot"
> rules, two picture rows of the failure table, the most-cost sentence of
> "Capacity", the SPIKE-012 row, "Questions for komy", "Review design-031
> findings", the readiness text, ADR-022 (4) and its consequences, and in
> `05` RISK-217, RISK-228 and VER-216. Pass 033
> (2026-12-21): the rework of pass 032 after review design-031 (F-085,
> F-086), changing only the alerts row of "Integrations and public
> contracts", the "Picture pot" rules in "Money rules", two picture rows of
> the failure table, the most-cost sentence of "Capacity", the SPIKE-012
> row, ADR-022 (3), (4) and its consequences, "Questions for komy" (new
> Q-216), the readiness text, and in `05` RISK-217, RISK-228 and VER-216
> (see "Review design-031 findings"). Pass 032
> (2026-12-21): DEC-046 Option A (picture model gpt-image-2.6-flare, an
> unpinned alias, superseding DEC-035's model choice only), Q-214
> (`complexity` medium) and Q-215 (one sunburst comparison picture in
> SPIKE-012), changing only ADR-022, the OpenAI image request, alerts and
> money settings rows of "Integrations and public contracts", the picture
> cost and time bullets of "Capacity", the SPIKE-012 row and a new
> comparison row in "Spikes placed", the readiness text, and in `05` this
> header's twin and the new RISK-228. Pass 031
> (2026-12-18) was the rework of pass 030 after review design-029 (F-084 and
> two notes), changing only ADR-004 (3.0) "Case" and "Numbers in letters"
> (ii) (c), (d), its cost and test texts, and the RISK-003 and RISK-012
> rows (see "Review design-029 findings"). Pass 030 was the rework of
> pass 029 after review design-028 (F-082,
> F-083), changing only ADR-004 (3.0) ("Figures", new "Numbers in letters
> that are not number words") and its test texts, the RISK-003 and
> RISK-012 rows in `05` and the readiness text (see "Review design-028
> findings"). Pass 029 was the rework of pass 028 after review design-027 (F-081,
> low, and two observations) and a designer's hunt through ADR-004 (3.0)
> to (4) for unclear rules that could let text through, each closed in
> the withholding direction or named in RISK-003; only ADR-004, the
> RISK-003 row, "Delegated to implementation" and the readiness text
> change (see "Review design-027 findings"). Pass 028 was the rework of
> pass 027 after review design-026 (F-080,
> low, and two observations), changing only ADR-004 ((3.0) new: one
> matching rule for case, words, apostrophes, hyphens, gaps, punctuation,
> slots and sections; (3.3) (b), (3.4), the (a) reporting note, the
> NFR-006 and VER-003 texts), the VER-039 run in "Deployment" and the
> RISK-003 row in `05` (see "Review design-026 findings"). Pass 027 was
> the rework of pass 026 after review design-025 (F-079,
> low, and two observations), changing only ADR-004 (3.2), (3.3) (b), its
> reason order and NFR-006 paragraph, and the VER-039 category list in
> "Deployment" (see "Review design-025 findings"). Pass 026 was the
> rework of pass 025 after review design-024
> (CHANGES_REQUESTED, F-076 to F-078), changing only ADR-004 (3.2), (3.3)
> (b), "Outcome and reasons" and its NFR-006 paragraph, the VER-039 run in
> "Deployment", and "Readiness for design review" (see "Review design-024
> findings"). Pass 025 was the candidate for design v025: approved design v024 changed
> only where approved requirements v035
> (sha256:9b298bf9706d7e735ad5d31a3a38c9ebef3176169df96aaea1d02bff123f86b1,
> `baselines/requirements/v035/`, approved by komy as product-owner on
> 2026-12-18) require it. Impact set: FR-003, NFR-006, VER-003, VER-039,
> BR-002, RISK-003, RISK-012, ADR-004 and DEC-033. What changes: the
> ordinal rule of komy's re-answered Q-184 and Q-185 with Q-198 to Q-210
> (the time-word list, the ordinal-phrase list, the trigger and laying-end
> list in four groups, starting empty, with its four-group gate, whole-word
> and marked word-part matching, a line break read as a space, and short
> forms); the one-line rule for every reviewed list that lets words
> through (Q-202); the ADR-004 (4) amendment for T-067's safe-phrase
> exception (Q-197); VER-039's report; the NFR-006 set; the RISK-003 and
> RISK-012 rows. DEC-033's main choice held, but its record no longer
> fitted, so DEC-045 reissued it with the question of what Claude is told
> about ordinals; komy decided DEC-045 Option A as architect on
> 2026-12-18 (receipt user-turn:2026-12-18/Option A (Recommended)), and
> DEC-033 is superseded by it: the planner writes every number and the
> instructions still ask for no ordinals (ADR-023, now governed by
> DEC-045, and ADR-006). komy also answered Q-211 (the count and share
> markers are a fixed, add-only refusing set) and Q-212 (trigger words of
> both languages are read in every sentence), both built in ADR-004 (3).
> Every other line
> of v024 is unchanged, and where this header or the inputs below say
> v029, read v035 for the impact set only (v035 is v029 word for word
> outside it). See "Changes in pass 025". Design-time base for the check:
> the execution repository at 5703c28 (T-069 merged, after T-067's merge
> 2b70b12), read with `git show`; the recorded base 6e2c3a8 is not in the
> local clone, so nothing here rests on it.
> Pass 023 was:
> design v022 with one small addition for Q-175 "Housekeeping" (answered
> by komy as product-owner on 2026-12-11, "Yes to both (Recommended)";
> Gate 4 reopened by komy on 2026-12-15, receipt user-turn:2026-12-15/Yes,
> reopen for it (Recommended)): the restore runbook joins the list of
> shared files with the planner's restore steps (ADR-018, "Deployment",
> "Order of edits to shared files", "Rollback"), and "Notes for the lead"
> records komy's confirmation of readings 59 (b), 59 (d) and 64 (a) to
> (f). Reworked after review design-022 (F-075): the planner block sits
> before the runbook step that starts the worker and the web process, and
> its first line turns the switch off or confirms it off.
> Everything else is v022 word for word (see "Changes in pass 023").
> Pass 022 was:
> the rework of pass 021 for komy's two answers of 2026-12-14: Q-193
> answered as risk-owner with Ruling B, "No sizes, no post rows" (receipt
> user-turn:2026-12-14/No sizes, no post rows (Recommended)), and the
> SPIKE-013 re-sample, shown to komy, answered "Looks right"; only ADR-022
> (6) and the lines that depended on the ruling changed (see "Changes in
> pass 022").
> Pass 021 was design v020 amended for DEC-044 Option A (decided by komy as
> product-owner on 2026-12-14, receipt user-turn:2026-12-14/A: per-plan AI
> pictures sooner), which superseded DEC-043, the earlier drawing-look record, after
> komy found SPIKE-013's sample not appealing enough. Only ADR-011 (the
> exact drawing's look), ADR-022 (2) and (6) (feeders, drinkers and birds;
> the Q-193 rulings, since narrowed to Ruling B), the step 2 layout (ADR-020 (5), ADR-023 (1), flow
> 4), the wording list, their trace and risk rows and the spike rows
> changed; see "Changes in pass 021". Everything else is v020 word for
> word.
> Pass 020 was the rework of pass 019 after review design-019 (CHANGES_REQUESTED, F-074
> low, and wording observations): the no-source placeholder in ADR-011
> (3a) now sits between its stored neighbours; see "Changes in pass 020".
> Pass 019 was the rework of pass 018 after review design-018 (F-073),
> with komy's answer Q-192 ("Draw it, mark it not to scale", recorded
> with receipt user-turn:2026-12-13/Draw it, mark it not to scale).
> Pass 018 was a Gate 4 reopen after the building team's stop S9 on
> TASK-025 (the house view's part sizes were not stored engine outputs
> at base 4aedfda); komy chose on 2026-12-13 to add them to the tables
> properly (Q-191, recorded with receipt user-turn:2026-12-13/Add them to
> the tables properly); in pass 018 only ADR-003 (9), ADR-024 (1a), (8),
> ADR-011 and their trace and data rows changed ("Changes in pass 018").
> Pass 017 was the rework of pass 016 after review design-016 (CHANGES_REQUESTED, F-072
> low, and four wording observations). Pass 016 updated design v015 for
> approved requirements v029 and DEC-042 (decided
> by komy as data-owner on 2026-12-12, Option A), applying exactly the
> seven points of `03-options.md`, "Gate 3 check against requirements
> v029"; nothing else changed. What changed and where is in "Changes in
> pass 017" below. Pass 015 was a one-item Gate 4 reopen by komy after readiness review readiness-030
> F-097: only the `"<svg" in opened` assertion of
> `tests/test_planner_link.py` (line 200 at base 1756d3c) may change, since
> the new step 1 page has no drawing; every other kept privacy test stays
> byte-identical (VER-219, RISK-223, ADR-018, "Order of edits to shared
> files"). Nothing else changed. Pass 014 was the rework of pass 013 after
> review design-013 (CHANGES_REQUESTED, F-071: the finding step's scope).
> Pass 013 was the rework of pass 012 (design
> v012) after review design-012 (CHANGES_REQUESTED, F-069 and F-070), with
> komy's answer Q-174 built in,
> now against approved requirements v026, which adds Q-174 to v025
> exactly as this pass builds it. Pass 012 was the rework of pass 011
> after review design-011 (CHANGES_REQUESTED, F-063 to F-068), against
> requirements v025, the small Gate 2 reopen of v022 that komy approved on
> 2026-12-11 (Q-165 (a), Q-169 to Q-173, the Q-165 (b) wording). The
> rules v011 built "switched off" until that reopen (the 7-day release and
> the payback-line form) are now built as the approved rules, the Claude
> step 2 set-aside gets the same 7-day release, and the pause-press and
> held-result rules are added. Pass 010 was the first pass after komy
> reopened Gate 1 on 2026-12-11. It replaces design v009, which stays
> frozen in `baselines/design/v009/` for reference; parts of v009 that
> still hold are restated here, not referenced, so this file stands alone.
> Each finding's resolution is in "Review design-013 findings" near the
> end; design-010's to design-012's are kept above it.
>
> **Inputs.** Approved requirements v029
> (sha256:8eea7fa145243e8878a57036c83ae48b3603c72113fb0eb796d5694b79ce664f,
> `baselines/requirements/v029/`, approved by komy as product-owner on
> 2026-12-12; v026 word for word outside the fifteenth to seventeenth
> passes: Q-180 to Q-186, F-089, VER-039 new; v026 was v022 word for word
> outside Q-165 (a), Q-169 to Q-174); review requirements-021 (PASS)
> and its Gate 4 observations; requirements readings (56) to (63) on the
> reopen; evidence SRC-001 to SRC-066 (SRC-065: picture-company facts;
> SRC-066: SPIKE-009 pictures). Decided records that govern this design:
> DEC-002, DEC-003, DEC-007, DEC-008, DEC-010, DEC-011, DEC-012, DEC-014,
> DEC-015, DEC-016, DEC-017 (earlier, still valid) and DEC-035 (OpenAI
> gpt-image), DEC-041 (the picture budget re-sized for the 7-day release,
> text matched to v026: Option C, KES 10,000 a month, KES 20 per plan,
> decided by komy as sponsor on 2026-12-11, Record 2), DEC-036 (privacy steps 1 month after the start), DEC-022 (one
> month-by-month money count), DEC-024 (site plan and 3D-style house view
> drawn by the planner), DEC-025 (keep the privacy plumbing, rewrite the
> rest), DEC-037 (tables as files with a chat refresh), DEC-031 (plain form
> checks), DEC-032 (the background worker makes pictures), DEC-045 (the
> planner writes every number and Claude is told to write no ordinal,
> Option A, decided by komy as architect on 2026-12-18; it supersedes the
> earlier record of the same choice, which v024 cited), DEC-038 (one shared picture-company status
> record), DEC-039 (no backup picture company, Option A, decided by komy
> on 2026-12-11) and DEC-042 (the VER-039 run: a closed test copy with a
> separate test workspace and key given per run and removed afterwards,
> Option A, decided by komy as data-owner on 2026-12-12, Record 2). DEC-035, DEC-036, DEC-037 and DEC-038 are word-for-word
> reissues, with only the launch-condition labels removed from `Links:`, of
> records komy decided on 2026-12-11. The earlier tables-sign-off record and
> the separate-validator decision of 2026-12-10 are superseded (their
> current successors are DEC-037 and DEC-031) and govern nothing here;
> superseded records are not cited by id, because the design bundle
> snapshots every record it cites. komy's answers Q-164 to Q-167 are used
> as recorded in MANIFEST.md; Q-165 (a) and Q-169 to Q-174 as written into
> requirements v026, and Q-180 to Q-186 as written into v029. The Gate 3
> check against v026 found no decided record made wrong,
> but the picture budget's sizing rested on the removed rule, so komy
> re-decided it as Option C; DEC-041, the record with its text corrected
> for v026, is decided (`03-options.md`, "Gate 3 check against
> requirements v026"). The Gate 3 check against v029 found no decided
> record made wrong and one new choice, the VER-039 run's copy and key,
> decided as DEC-042 (`03-options.md`, "Gate 3 check against requirements
> v029").
> This design fills no human decision.
>
> **Repository.** The execution repository read with `git show` and `git
> log` at base 1756d3c5e3c9eb47913f6513d4eab1c386cfd8ad ("designer read at
> 1756d3c"): `apps/planner` is a layers-only planner of about 4,200 lines
> with the planner database and router, the plan row keyed by the link
> hash, the hourly sweep, log redaction, the four-call limit and outcome
> counts, the stand-in Claude client (`LIVE = False`), the slot-based check
> with its word lists, the two-language wording list, the versioned CSV
> loader and the site sketch; and the v009 refusal machinery (budget bands,
> `validator.py`, `limitsgate.py`, `driftcheck.py`, `refusals.py`,
> `answer_limits/`). Not built at the base: step 2, the confirm step, the
> Claude money ledger (DEC-017), the harm pause, remakes, pictures, money
> arithmetic. The worker runs `jobs.run_due()` every 20 seconds
> (`apps/core/management/commands/worker.py`); the front-page link, the
> planner tab and ADR-015's fit blocks are merged.
>
> Diagrams: mermaid. ADRs are in `adr/` beside this file. Data and risk are
> in `05-data-and-risk.md`. Profile `sensitive`.
>
> **Names.** *Step 1* is the quick result, *step 2* the full mini business
> plan. *Planner database* is the separate no-backup store (DEC-003);
> *platform database* the existing one. *Plan link* is the farmer's private
> link; *token* its secret. *Fixed tables* are the versioned table files
> (DEC-037). *The money count* is the month-by-month count (DEC-022, ADR-017).
> *The check* is the AI text check (DEC-007, ADR-004). *Claude pot* and
> *picture pot* are the two money limits: the KES 25,000 Claude cap and the
> KES 10,000 monthly picture budget (DEC-041). A *hold* is the most a request can cost, taken
> before it starts; a *set-aside* is money kept for a plan's later step 2
> text or pictures. *Status record* is the picture company's interim status
> (DEC-038, ADR-021). *The wording list* is komy's two-language list of
> fixed wordings (Q-070).

## In plain words, for komy
The planner stays a part of your website. The privacy parts that already
work on the test copy stay as they are: plans in their own database that is
never backed up, deleted 30 days after the farmer's last visit, nothing in
the logs, no cookies, no name or phone. What changes is everything the
farmer sees and the arithmetic behind it.

The farmer types his land size and his budget freely, picks one, two or
three bird types (layers, broilers, improved kienyeji) and how many of each
(20 to 5,000), and answers a few fixed questions. Only an empty or
unreadable answer, or a bird number outside 20 to 5,000, is named back to
him. Everything else gets an honest answer instead of a refusal.

The planner works out every number itself from your approved tables: the
houses, the other places, whether they fit his land, whether his money is
enough at the high end of the costs, and the money figures. All money
figures come from one month-by-month count for 36 months, in a bad, a
typical and a good case, following the flock cycle you chose (spent hens
sold, about 5 months with no eggs, new chicks). Because every figure is read
from that one count, the first-year figure, when the setup money comes
back, the restock line and the profit per month can never disagree. Claude
only writes the explaining words around those numbers; it never writes a
number itself, and the check stops any text where it tries.

Step 1 is quick. If the farmer confirms, step 2 shows the full plan, the
rent, lease or build comparison, the roadmap, our own exact drawing (a
plan of his land to scale and a 3D-style view of each house with the parts
named and their overall sizes), and up to 3 pictures from OpenAI. The
pictures are made by the background worker so the farmer's page never
waits for them; they are kept with his plan, shown from your website (his
phone never talks to OpenAI) and deleted with the plan.

Money: Claude stays inside KES 25,000 a month and pictures inside the
picture budget you set, KES 10,000 a month (DEC-041), each kept exact the same way: every new plan keeps back the
most its step 2 text and its pictures can cost, so a farmer who says yes
within 7 days of starting always gets step 2 and its pictures (as you
chose, Q-216 to Q-222: a picture can cost more than the amount held for
it, so pictures already being made can pass the picture budget by that
extra; then no picture starts until the month is back under it, and the
waiting pictures are made automatically; a plan whose own money falls
short gets its missing picture from the month's spare room). As you
approved (Q-169 to Q-173): money kept back for a farmer who has not said
yes within 7 days is freed, whatever visits he makes, so plans nobody
confirms can fill a pot for about 7 days at most; a farmer who says yes
later gets his full plan only if there is room at that moment (if not, he
is asked to press again later) and his pictures only if there is room then,
checked once. A farmer who presses yes during a harm pause keeps his money
from that press, and a farmer whose quick result was held back by a harm
pause keeps his money until 7 days after you resume. The pause message
no longer promises "until the next month". Your page shows how many plans
hold money, when the next is freed, and warns you if a pot keeps filling
again day after day.

The picture company: OpenAI receives only bird types and numbers (and so
how many houses), part names and the county; no house sizes (Q-193). The test copies never send it anything
real; they use a stand-in picture. One recorded status (DEC-038) holds your
risk acceptance, the lawyer's view and the three privacy steps; pictures
start in production only when your acceptance and the lawyer's written view
are recorded, and stop by themselves 1 month after launch (DEC-036) unless
all three steps are done. The launch moment is written by production
itself, kept in two databases and then in the status record, so no
restore or switching off and on can move the stop later. If you clear the
OpenAI key to stop pictures, farmers see "use the measured drawing" and no
picture money is kept back; the made-up test picture only ever appears on
test copies.

You answered the four questions this design raised (Q-164 to Q-167) and
approved the small reopen of the requirements (v026), so the "money comes
back" sentence now gives the months first and names the one case that
dips, and the 7-day rules above are built as approved. You also re-set
the picture budget for the 7-day rule (DEC-041): KES 10,000 a month, so
plans that are started and abandoned cannot fill it on their own; on most
misuse days the daily limit of 60 is what turns people away. But once
pictures for about 24 to 95 plans have been made in a month (about the
number you are aiming for), someone timing a flood of abandoned plans can
still pause new plans for a few days at a time (RISK-020). What you really spend stays about KES
340 a month at the target; KES 10,000 is the most any month can cost.
Each risk the design adds is listed in
`05-data-and-risk.md`; you decide, as risk-owner, whether to accept what is
left. The picture-pot risk this design added last time (RISK-225, a pause
of about a month) is gone: your 7-day rule removed its cause.

What changed in this pass, for your v029 answers and DEC-042: the text
check now refuses any number in Claude's words, "first", "kwanza", "first
aid" and "eleventh-hour" included, while "mara moja" still passes, and
Claude is told not to use such words at all; a profit label names the
month the first sales fall in (kienyeji month 6); the "not enough" money
range shows its month in the budget check on step 1 and beside the range
on step 2; and before launch the building team runs the real Claude test
on a closed copy no stranger can reach, with a test key you create and
delete each time, and gives you the report. Because RISK-208's treatment
now also covers that test key, you would need to accept RISK-208 again.

**What pass 025 changes (your answers of 2026-12-18 on ordinals).** The
text check now lets an ordinal such as "fifth" stand in Claude's words in
two cases only: next to a time word you approve ("the fifth week", "mwezi
wa tano"), and inside a phrase or step opener you approve ("first aid",
"Kwanza,"). Such a timing is not compared with your tables, so a farmer
may read a timing they did not give, as you accepted. Everything else
with an ordinal is still stopped: unclear ones, ones that count or share
("a second drinker", "every second day"), and timings in a sentence about
vaccination, medicine, money, new chicks or the end of laying, which the
check recognises from a word list you approve word by word, or from any
money figure in the sentence. All three new lists start empty, so nothing
changes for farmers until you approve words, and no time word works in a
language until the word list has at least one approved word in each of
its four groups. Each list match stays on one line, so a word cannot hide
across a line break. The "no profit is guaranteed" phrases you approved in
T-067 are set aside only when looking for promises of profit. Before
launch, the real Claude test report names each stopped ordinal with the
word next to it, and counts the shown timings and whether they match your
tables. As you chose (DEC-045, Option A), Claude is still told never to
write ordinals, so the new rules only rescue its slips. As you answered,
the small words that turn an ordinal into an amount ("a", "every",
"kila" and the like) are a fixed set the builders may only add to
(Q-211), and the trigger words of both languages are looked for in every
sentence (Q-212). What is left for you on this pass is to approve the
design itself, with the wording of the "no profit is guaranteed" rule
(Q-197), and to accept RISK-003 and RISK-012 as the design now treats them.

**What pass 021 changes (your choice DEC-044 Option A).** The exact
drawing keeps every size and label it has today and gets the look you saw
in the sample, made bigger and bolder: coloured faces (the sample's
colours were hidden by a mistake in its style rules, now fixed and
tested), an iron-sheet roof, mesh, a block wall, timber only at the
corners, door, eave and ridge, a water tank and feed bags marked "Symbol
only, not to scale", the line "Textures show the material only, not sizes
or counts", larger and bolder labels, and no birds. Above it, the first AI
picture of the farmer's own house is shown large, with birds, feeders and
drinkers, under a bold band saying "Picture only: not your size or
number of birds. Build from the measured drawing below." As you chose for
Q-193 ("No sizes, no post rows"), the picture request sends no house
sizes and asks for no numbers and no rows of evenly spaced posts. You saw
the new sample and said "Looks right". Three new lines are for your
reading (below). The pictures still never appear on
test copies, and in production only after your RISK-017 acceptance and
the lawyer's written view, so at launch farmers may see only the drawing.

**What pass 039 changes (your answer to Q-228, "Build them in now").**
Two launch safeguards become part of the design, so a slice can build them
before SLICE-015's packet and nothing is left to a hand check on launch
day. First, sending you an alert email now has a time limit of 10
seconds: if the mail server does not answer, the website gives up on that
email instead of making the farmer's page (or the background jobs) wait
with it. This is one added line in a shared settings file, so it applies
to every email the website sends you, the group-buying ones too; nothing
else in group-buying changes. Second, the live website will not open the
planner if the Claude key, the Claude model setting or the front-door
setting is missing; your planner page then names which one ("Claude key
missing", "Claude model missing", "front-door setting missing"), never
its value, and the rest of the website runs as usual. Without the
front-door setting every visitor would share one count of 5 plans a day.
What is left for you: accept two new small risks (RISK-229, RISK-230): when
the time limit cuts an email off, that alert's text message is not sent
either (the website's alert sender sends the email first), and the
planner's alerts are tried again the next time the same problem happens;
and a setting that is present but wrong is not caught at start, only by
the alerts you already get. Your answer to Q-229 stands: the restore
guide's "ask the lead" lines stay as they are. (Pass 040, after review
design-037.) If the mail server stays silent while a problem keeps
happening, the website tries that alert's email at most once every 15
minutes, so farmers' pages and the rest of the website do not queue up
behind it; the alert then reaches you up to about 15 minutes after the
mail server works again. Rarely, an email cut off this way had in fact
gone through, and you get it twice. Before the planner first opens on the
live website, the tester checks, with you, that the live website really
uses the mail sender the time limit applies to.

## How the decisions and observations land
| Input | Where it lands |
| --- | --- |
| DEC-035 OpenAI gpt-image (SRC-066: about USD 0.04 a medium picture, about 33 s, labels spelled right, 37 of 40 placed right) | ADR-022; "Integrations and public contracts" (picture request); "Capacity"; RISK-216, RISK-218 |
| DEC-041 (decided, Option C) picture budget re-sized for the 7-day release: KES 10,000 a month, about 500 set-asides of KES 20 | ADR-019; "Money rules"; "Capacity"; "Observability"; RISK-217, RISK-020, RISK-226 |
| DEC-036 1 month after the start | ADR-021; flow 12; VER-217 |
| DEC-022 one month-by-month count | ADR-017; "Money rules"; flows 2 and 4; VER-214, VER-215 |
| DEC-024 site plan and 3D-style view drawn by the planner | ADR-011; flow 4; SPIKE-010; VER-034 |
| DEC-044 (decided, Option A) per-plan AI pictures sooner, the first shown big above the exact drawing; the exact drawing restyled, bigger and bolder | ADR-011 (8), (7) (iv) to (xiv), (6) SPIKE-013 re-sample; ADR-022 (2), (6); ADR-020 (5); ADR-023 (1); flow 4; wording list; SPIKE-012; RISK-018, RISK-227; Q-193; delivery note in "Changes in pass 021" |
| DEC-025 keep privacy plumbing, rewrite the rest | ADR-018 (kept, rewritten, added and retired parts); "Rollout"; VER-219 |
| DEC-037 tables as files with a chat refresh | ADR-003; flow 15; VER-029, VER-204 |
| DEC-031 plain form checks | ADR-016; flow 2a; VER-009 |
| DEC-032 the worker makes pictures | ADR-020; flow 11; VER-216 |
| DEC-045 (decided, Option A, 2026-12-18; supersedes the earlier record of the same choice) the planner writes every number and Claude is still told to write no ordinal | ADR-023 (governing decision), ADR-004; ADR-006; flows 2 and 4; VER-023; `03-options.md` "Gate 3 check against requirements v035" |
| Q-211 (product-owner, answered "Fixed, add-only (Recommended)", user-turn:2026-12-18) the count and share markers | ADR-004 (3.3) (b); "Delegated to implementation" |
| Q-212 (risk-owner, answered "Yes, both (Recommended)", user-turn:2026-12-18) trigger words of both languages read in every sentence | ADR-004 (3.4) |
| Requirements v035: Q-184, Q-185 re-answered, Q-198 to Q-201: ordinals pass outside a slot only next to an approved time word or inside an approved phrase or step opener; unclear, amount and health or money timings withheld | ADR-004 (3), (3.3), (3b); reasons (a), (b), (c); NFR-006 set; VER-003 tests |
| Requirements v035: Q-204 to Q-207, Q-210: the trigger and laying-end list in four groups, starting empty; four-group gate per language, at all times; whole-word and marked word-part matching; a line break read as a space; short forms; any money slot makes a money sentence | ADR-004 (2) money mark, (3.1), (3.3) (c) to (e), (3.4), (3b); slot-list contract; VER-003 tests with a made-up test list |
| Requirements v035: Q-208, Q-209 the stated reach of the lists accepted; starter lists never complete | ADR-004 Consequences; VER-039 shown-timing marking; 05 RISK-003 row |
| Requirements v035: Q-202 every reviewed list that lets words through matches within one line | ADR-004 (3.2), (3b), (4); the safe-phrase match changes from the release at 5703c28; reason "entry across a line" |
| Requirements v035: Q-197, T-067 safe phrases set aside before the promise search only | ADR-004 (4) amended; NFR-006 guard texts kept |
| Requirements v035: VER-039 ordinal sub-reasons, words next to refused ordinals, shown ordinal timings against the tables | ADR-004 "Outcome and reasons"; "Deployment" (the VER-039 run) |
| Requirements v035: Q-203 no shown-share target | No pass mark in the VER-039 report; komy decides from it (unchanged) |
| DEC-038 one shared status record | ADR-021; flow 12; ADR-010; VER-217 |
| DEC-039 no backup picture company (Option A, decided) | ADR-022 (5), ADR-020; failed pictures show the fixed line and retry at counted visits |
| Requirements v026: Q-169, Q-170 picture money released 7 days after the start, late confirmation judged once | ADR-019 (3), (4); ADR-007 (2); "Money rules"; flows 4, 7; VER-220 |
| Requirements v026: Q-172 Claude step 2 money on the same 7 days, late confirmer checked at each press | ADR-007 (2), (5); "Money rules"; flow 4; VER-220 |
| Requirements v026: Q-171 a Confirm during a harm pause counts when pressed | ADR-007 (3), ADR-012 (3); flows 4, 9; VER-220 |
| Requirements v026: Q-173 a held step 1 result keeps both set-asides until 7 days after the resume | ADR-007 (4), ADR-012 (3a); flow 9; VER-220 |
| Requirements v026: shared pause message and late-confirmer message, no end date | ADR-023 (6); flows 1, 4 |
| Observation: ready-to-lay first egg | ADR-017 (5); Q-164 (a) |
| Observation: restock month as a deadline | ADR-017 (9); Q-165 (b) |
| Observation: restock past month 36 label, and the A end for a restock the good case does not reach | ADR-017 (9); VER-214 (pinned expected lines) |
| Observation: dip sentence names the case | ADR-017 (8), ADR-023 (qualifier slot); Q-165 (a) as approved in v026: months first, one dipping case named, none when two or three dip; VER-214 (1), (2) with the two-dip fixture (iv) and a typical-only check (reading 57) |
| Observation: case-order failure path | ADR-017 (10); flow 2; VER-215 |
| Observation: the broiler setup-dipped check is a rule check, not a full fixture | ADR-017 (11); VER-214 |
| Earlier observations: VER-028's deadline check timing and owner; LP-P10's minimum farmers and languages | VER-217; Q-166; "Operational ownership" |
| Requirements v029: Q-180, Q-184, Q-185 no number of any kind outside a slot; ordinals refused in any sense, "eleventh-hour" refused, "mara moja" allowed; NFR-006 set rebuilt | ADR-004 (3), (3a) and the NFR-006 set; ADR-023 (2) and ADR-006 (instructions avoid ordinals); VER-023 |
| Requirements v029: Q-181 a profit label names the month in which the typical first sales fall; Q-188 week 1 and month 1 count days 1 to 7 and 1 to 365/12 (day 42 is week 6) | ADR-017 (13); VER-214 (7) |
| Requirements v029: Q-182, Q-183, F-089 the "not enough" top line's money month and flag (step 1 in the budget check, step 2 beside the range, shown and printed) | ADR-023 (1), (5) |
| Requirements v029: Q-182 step 1 timing includes cut-plan submits | NFR-002 trace row; "Observability" (plan time); SPIKE-011 |
| Requirements v029: Q-186 VER-039 real Claude replies for the made-up fixtures checked before launch | DEC-042; "Deployment" (Keys); TB-5; "Capacity"; "Rollout" step 6; ADR-006; 05 VER-205, RISK-208, retention row |
| DEC-042 (decided, Option A) closed test copy, separate test workspace and key per run, removed afterwards | "Deployment" (Keys); ADR-006; VER-205; RISK-208 |

## Requirement trace
Every approved requirement and requirement-stage risk, with the design
element that answers it and the check that proves it. VER-2xx ids are
design-stage checks in `05-data-and-risk.md`.

| Requirement | Design answer | ADR | Verification |
| --- | --- | --- | --- |
| OUTCOME-001 20 step 2 plans a month; harm guardrail | FR-010 count; harm pause over new plans, step 2 and pictures | ADR-012 | VER-018, VER-024 |
| BR-001 warning everywhere | Fixed warning on step 1, step 2, drawing, every picture block and the print layout, from the approved texts, never AI text | ADR-023, ADR-011 | VER-002, VER-005, VER-017, VER-034 |
| BR-002 tables set every number | Engine and money count over approved table versions; Claude writes slots only; estimate line and materials label shown while LC-1, LC-2 records are absent | ADR-003, ADR-017, ADR-023, ADR-024 | VER-002, VER-016, VER-029, VER-214 |
| BR-003 parts and overall sizes only | Tables hold no structural value (the house-parts table's items are a fixed list of overall sizes, any other refused by the loader); the drawing code has no input for one; structure note fixed; the drawing's timber only at corners, door, eave and ridge, textures and symbols with no size (pass 021); on the AI picture no sizes are sent, no numbers or post rows are asked for and the band says "not your size" (Q-193 Ruling B, ADR-022 (6)) | ADR-011, ADR-003, ADR-022 | VER-034 |
| BR-004 step 2 only after yes | Plan states; pictures queued only by a step 2 admission | ADR-020, ADR-012 | VER-005, VER-035 |
| BR-005 nothing identifying; deletion; no platform copy after 31 days | Unchanged privacy plumbing; pictures in the planner database, deleted with the plan; picture addresses always 200 | ADR-001, ADR-002, ADR-005, ADR-020 | VER-004, VER-006, VER-019, VER-022, VER-201 |
| BR-006 Claude cap exact; 7-day release | Claude pot: one locked check, holds, set-asides with a release time, kept at confirmation, re-valuation, late check at each press | ADR-007 | VER-008, VER-220 |
| BR-007 privacy rules, exception, terms | Notice, rights section, inventory exception, LP-P7 record | ADR-008, ADR-009, ADR-010 | VER-020, VER-028 |
| BR-008 county note, no siting | County note fixed on every page and the drawing; siting word list | ADR-004, ADR-023 | VER-017, VER-026 |
| BR-009 public only after LP-P3 to LP-P10 | Production switch; startup checks; status record gate | ADR-014, ADR-021 | VER-028, VER-204 |
| BR-010 money as dated ranges, cases, cycle, payback, restock | The money count and its readers; fixed lines laid out by the planner | ADR-017, ADR-023 | VER-032, VER-214, VER-215 |
| BR-011 picture budget like the cap; 7-day release | Picture pot under the same month-row lock, released with the Claude set-aside; late confirmation judged once | ADR-019 | VER-037, VER-220 |
| BR-012 picture company gets only allowed details; lighter treatment until a deadline | Picture request builder; status record; automatic stop | ADR-022, ADR-021 | VER-036, VER-038, VER-217 |
| BR-013 honest advice instead of refusals | Form never refuses land or money; how-much-fits cases | ADR-016, ADR-024 | VER-025, VER-031 |
| BR-014 three types and mixes, several houses | Engine per type; one house per type or several of the largest size | ADR-024 | VER-027, VER-034 |
| BR-015 build from our drawing; pictures illustration only | Drawing says "build from this"; picture line under every picture; the big first picture also under a bold illustration-only band (pass 021) | ADR-011, ADR-020 | VER-034, VER-035 |
| FR-001 form | New form: free length, width, budget; types and numbers; per-type flock start | ADR-016, ADR-018 | VER-001 |
| FR-002 step 1 | Flow 2 | ADR-017, ADR-023, ADR-024 | VER-002 |
| FR-003 AI text checked | The check with slots (money-marked), number reader, the v035 ordinal rule (approved time words and ordinal phrases only; amount, unclear, health, money, restocking and laying-end timings withheld; four-group gate), reviewed allow-list, time-word, ordinal-phrase, trigger and safe-phrase lists, each entry with komy's approval, letting-through lists matched within one line; word and phrase lists; instructions per DEC-045 | ADR-004, ADR-023, ADR-006 | VER-003, VER-023, VER-039 |
| FR-004 private link and visits | Light page; "Open my plan" and "Confirm" move the clock; picture fetches do not | ADR-005 | VER-004, VER-012 |
| FR-005 step 2 | Flow 4 | ADR-017, ADR-023, ADR-011, ADR-020 | VER-005 |
| FR-006 deletion | Hourly sweep deletes plans with their pictures; releases both set-asides | ADR-002, ADR-007, ADR-019 | VER-006, VER-019 |
| FR-007 only allowed fields to Claude | Request builder over the new input set and table outputs | ADR-006 | VER-007 |
| FR-008 Claude pause and set-asides | Claude pot; 7-day release time on each set-aside; kept at the counted confirmation; held until resume; late check at each press with its fixed message; shared pause message | ADR-007, ADR-023 | VER-008, VER-206, VER-210, VER-220 |
| FR-009 missing or unreadable answers | Plain form checks; bird range read from the bird table | ADR-016 | VER-009 |
| FR-010 monthly step 2 count | Counter raised once per plan | ADR-012 | VER-018 |
| FR-011 notice before submit | Notice block with the Anthropic sentence (arrangement) and the picture-company line (status record) | ADR-008, ADR-021 | VER-020 |
| FR-012 counts and alerts | Outcome counts and alerts (a) to (c), unchanged rules; (pass 039, 040) a missing Claude key or model refuses the production switch instead of ending every plan as "no answer" with no alert (c); alert email bounded by the 10-second mail limit, alert (c) whole or nothing with the 15-minute hold | ADR-006, ADR-014, ADR-025 | VER-021, VER-204, VER-221 |
| FR-013 no identity; counts only | Unchanged; komy's page shows counts, picture counts and pot totals only | ADR-001 | VER-022, VER-209 |
| FR-014 harm pause, held results, notices, remakes; press during a pause; held step 1 keeps both set-asides | Flows 4, 9, 13, 14 with pictures | ADR-012, ADR-007 | VER-024, VER-207, VER-208, VER-220 |
| FR-015 some fit; water or power none | Same-share cut; storage and no-power rows | ADR-024 | VER-025 |
| FR-016 four extra answers | Table rows per answer and type | ADR-024 | VER-027 |
| FR-017 table versions with komy's record | Per-value source record and approval; startup refusal | ADR-003 | VER-016, VER-029 |
| FR-018 daily limits | Unchanged rules; (pass 039, 040) a missing front-door setting refuses the production switch, so visitors do not share one count of 5; the two front-door alerts bounded by the mail limit, whole or nothing with the 15-minute hold | ADR-013, ADR-014, ADR-025 | VER-030, VER-203, VER-204, VER-221 |
| FR-019 far too small | Case 3 of how-much-fits; top line and the two fixed lines; the top line's money month on step 1 through the budget check, on step 2 "Last checked in [month]" and the flag beside it, shown and printed (Q-182, Q-183) | ADR-024, ADR-023, ADR-011 | VER-031 |
| FR-020 dated money ranges, old flag, no-figure line | Count carries the oldest month per figure; flag computed at view time; the step 1 top-line range carries neither, both shown once with the same range in the budget check (F-089) | ADR-017, ADR-023 | VER-032 |
| FR-021 rent, lease, build | Three ways from the same count | ADR-017 | VER-033 |
| FR-022 our drawing | Site plan and 3D-style views, drawn only from stored engine outputs; the house view's eave, ridge, dwarf-wall, door and footbath sizes from the house-parts table through the engine (pass 018, Q-191); a part with no source drawn dashed, with no size, labelled not to scale (pass 019, Q-192); the appealing look as coloured, textured, bigger and bolder faces with size-less tank and feed-bag symbols (pass 021, DEC-044) | ADR-011, ADR-024, ADR-003 | VER-034 |
| FR-023 up to 3 pictures | Worker picture job; retries at counted visits, from free room under the one rule (Q-222); "over budget" pictures made automatically (Q-217); stop handling (refused admissions fail at once); late confirmer with no room never gets pictures; picture 1 large above the drawing with a bold band, pictures 2 and 3 below it (pass 021) | ADR-020, ADR-021, ADR-019, ADR-023 | VER-035, VER-037 |
| FR-024 only allowed fields to the picture company; browser never contacts it | Request builder; pictures served from the platform | ADR-022, ADR-020 | VER-036 |
| FR-025 picture budget pause | Picture pot; 7-day release, pause press and held result as for the Claude pot; late confirmation judged once; shared pause message; pot state and refilling signalled on komy's page; KES picture hold confirmed with the per-plan limit; excess, pass, stop-all and one rule ("Money rules", Q-216 to Q-222) | ADR-019, ADR-007, ADR-020 | VER-037, VER-216, VER-220 |
| FR-026 hosted test copy sends nothing real | Test copies hold no picture key; stand-in only off production, never in production | ADR-022, ADR-021 | VER-038, VER-217 |
| NFR-001 light pages | Server pages without script; drawing as inline SVG; pictures compressed; the big first picture is the same file, at most 300 KB; pictures 2 and 3 lazy-loaded (pass 021) | ADR-011, ADR-020 | VER-010 |
| NFR-002 result time | 90-second Claude budget; pictures in parallel in the worker; the Confirm request waits up to 110 seconds after the press for its pictures; measured as pages sent with all pictures; step 1 timing includes cut-plan submits (Q-182); (pass 039, 040) an alert email waits at most 10 silent seconds a step, and at most once per alert kind per web worker in 15 minutes (twice site-wide with 2 workers; pass 041), so a silent mail server neither holds every submit nor stalls other pages, with 8 threads per worker (ADR-025 (2a)) | ADR-006, ADR-020, ADR-025 | VER-011, VER-216, VER-202, VER-221 |
| NFR-003 deletion on time | Hourly sweep in every switch state | ADR-002, ADR-014 | VER-006 |
| NFR-004 links not guessable | 256-bit token, hash stored; picture keys 128-bit, hash stored | ADR-005 | VER-012 |
| NFR-005 Claude spend within the cap | Claude pot with the 7-day release | ADR-007 | VER-008, VER-220 |
| NFR-006 check accuracy | Fixed test set in the build, built to v035 (ordinal-timing texts moved to the must-show side once their time word is approved; texts needing an unapproved entry join on approval; rerun on any list change); before launch, the refused share of real Claude replies for the made-up fixtures on a closed test copy (DEC-042) | ADR-004 | VER-023, VER-039 |
| NFR-007 picture spend passes the budget only by pictures already running | Picture pot; recorded and alerted pass; stop-all (Q-216 (A)) | ADR-019 | VER-037, VER-216, VER-220 |
| CON-001 platform unchanged | Shared-file edits listed in "Order of edits to shared files", including (pass 039) the one `EMAIL_TIMEOUT` line in `config/settings/base.py` with the sponsor's allowance; planner tests changed only as packets name them | ADR-015, ADR-018, ADR-025 | VER-013, VER-211, VER-219, VER-221 |
| CON-002 no banned integrations | Fixed cost lines pass the build checks; no new dependency | ADR-004, ADR-022 | VER-013 |
| CON-003 Claude plus one picture company | Two clients only; the picture client calls one configured company | ADR-006, ADR-022 | VER-007, VER-036 |
| CON-004 made-up data outside production | Test copies use both stand-ins; the VER-039 run sends only the made-up fixtures from a closed test copy with a per-run test key (DEC-042) | ADR-006, ADR-022 | VER-014, VER-205 |
| CON-005 no reference reproduced | Drawing from numbers; fixed picture instructions written by us | ADR-011, ADR-022 | VER-015 |
| CON-006 no charge | No payment path | ADR-001 | VER-013 |
| CON-007 KES; metres or feet | Form and every figure | ADR-016, ADR-011 | VER-001, VER-032 |
| RISK-001 to RISK-020 | Design treatments and what remains: `05-data-and-risk.md`, "Requirement risks after design" | various | as listed there |

## System context
Actors: farmers in Kenya who are not signed in (mostly on phones); signed-in
parties, treated exactly like visitors (FR-013); komy (operator, the only
person who acts in production, Q-082; records reports and findings, sets
the exchange rate, resumes, approves table versions); programs that fetch
links (chat previews, robots). External systems: Anthropic's Claude API
(text, outside Kenya); OpenAI's image API (pictures, outside Kenya,
DEC-035); the existing alert channels (email and SMS to komy); the hosting
company (production host not chosen, LP-1); the building team (AI sessions
with no production access), which prepares releases such as a quarterly
price refresh (DEC-037) that komy approves and puts live. The boundary is
the existing platform: one website, one image, the existing web and worker
processes (DEC-002), the planner database (DEC-003).

```mermaid
flowchart LR
  F[Farmer, not signed in, on a phone] -->|HTTPS, no cookie| P
  S[Signed-in party] -->|HTTPS; planner reads nothing of the session| P
  K[komy on tablet] -->|back-office sign-in| P
  B[Chat preview or robot] -->|fetches the address only| P
  subgraph P[Existing platform - one website]
    PP[Planner pages and picture addresses]
    KB[komy planner page: counts, pots, rate, reports, findings, resume]
    WK[Worker: sweeps, picture job]
    EX[Existing pages - unchanged]
    DB[(Platform database: counts, month rows, two pots, ledger, rate, pause, status dates)]
    PDB[(Planner database: plans, results, pictures; no backup)]
    PP --> PDB
    PP --> DB
    WK --> PDB
    WK --> DB
    KB --> DB
  end
  PP -->|allowed fields and table numbers; workspace key; production only| A[Anthropic Claude API]
  WK -->|house counts, types, numbers, part names, county; no sizes; production only| O[OpenAI image API]
  P -.->|alerts, counts only| KM[komy]
  BT[Building team, no production access] -->|prepares releases| KM
  KM -->|approves and puts live| P
```

## Containers and boundaries
No new deployable unit and no new process (DEC-002, DEC-012, DEC-032).

| Unit | Responsibility in this design | Owner |
| --- | --- | --- |
| Planner module (`apps/planner`, ADR-001) | Form and checks (ADR-016), engine and how-much-fits (ADR-024), money count (ADR-017), page layouts with fixed lines and slots (ADR-023), the check (ADR-004), Claude client (ADR-006), picture client and job (ADR-020, ADR-022), status-record gate (ADR-021), drawing (ADR-011), plan pages, rights, harm pause and remakes (ADR-012), sweeps, counts, komy's planner page | Building team builds; komy operates |
| Planner database (ADR-002) | Plans: inputs, engine and count outputs, results with versions used, held results, pictures and their keys, token hash, states, last visit, set-aside references with a copy of their release facts (first step 1 start, confirm kept time, held-until-resume mark and its release date); the one-row launch record (second copy of the launch time and the first real sending time, ADR-021 (2), (8)) | komy as data-owner |
| Platform database | Counters, month rows (Claude and picture amounts), the ledger of holds and set-asides for both pots (each set-aside with its release time, or kept, or held until resume), cost entries for both, exchange rate, money settings, harm pause and findings, the arrangement record, the planner's launch time and first real sending time, the 3 picture-call leases | komy |
| Web process | Planner pages; Claude in the page request (DEC-012); per-address counts in memory (DEC-015) | Building team |
| Worker process | Hourly planner sweep; the picture job's loop (ADR-020); daily retention and summary | Building team |
| Ops module (`apps/ops/inventory.py`) | Exception path for Claude (DEC-010) and the picture company's interim state (DEC-038) | Building team |
| Anthropic organization | Planner workspace, key, backstop spend limit (DEC-011, DEC-017) | komy |
| OpenAI organization | One project for the planner, one key with image rights only, a monthly usage limit as a backstop, no data-sharing opt-in (ADR-022) | komy |

The planner module uses only the shared pieces it uses today (base layout,
menu include, catalogue pattern, alerts, clock, job list, guarded manager,
`policy.system_scope`, the money-path pattern of the build checks) and
imports no group-buying, farmer, party, order, SMS-content or rights module.

## Integrations and public contracts
| Contract | Shape | Owner | Versioning |
| --- | --- | --- | --- |
| Planner addresses | `/planner/sw/` and `/planner/en/` (form and notice); plan link `/planner/<lang>/p/<token>/` (GET, light page); fixed POST addresses for submit, open, help, confirm, delete and "show pictures", token in the body; picture address `/planner/pic/<picture-key>/` (GET); a last catch-all answers every other path under `/planner/` with the 200 "expired" page (ADR-005) | Building team | Public; a change keeps redirects |
| Claude Messages API | One non-streaming request per step or remake, planner workspace key, model not a Covered Model, no user id, no metadata, no Files, Batch or Safeguards; library retries off (ADR-006) | Building team; Anthropic | Pinned library; a model change reruns NFR-006 and LP-P7's truth check and the money-settings step |
| Reply layout (DEC-045) | Named explanation sections; every number as a named slot from the plan's slot list, each slot marked money or not (Q-206); outside slots only the ordinal timings and phrases the reviewed lists let through; anything else withheld (ADR-023, ADR-004) | Building team | Changes rerun the NFR-006 set |
| Reviewed word lists (v035 FR-003; ADR-004 (3b)) | Data files beside the check: allow-list, time-word list, ordinal-phrase list, trigger list (health, money, restocking, laying-end groups and short forms), safe-phrase list; each entry with its words, language, group, match kind (whole word or word part) and komy's approval reference; the time-word, ordinal-phrase and trigger lists ship empty | product-owner approves each entry (risk-owner for the trigger groups, Q-204, Q-207); building team files | Each change a new fingerprint; the build refuses an entry without an approval reference; any change reruns the NFR-006 set, and VER-039 before launch |
| OpenAI image request (DEC-035, DEC-046) | POST to the configured images endpoint: the gpt-image-2.6-flare model alias (not pinned; OpenAI offers no dated version), `complexity` medium on every request (Q-214), `n` = 1, medium quality, landscape size, a compressed output format, and a prompt made only from the planner's fixed instructions plus the number of houses of each type, bird types and numbers, part names and county; no house length, width or height (Q-193 Ruling B), no `user` or `safety_identifier` field, no file, no other answer; the answer's `model` and `usage` are recorded per picture (ADR-022) | Building team; OpenAI | Model alias, not pinned: a returned `model` that differs from the last recorded one alerts komy (RISK-228); a model, `complexity`, size or quality change is a money-settings change and reruns SPIKE-012's checks |
| Fixed tables and records (DEC-037) | CSV table files, each with name and version; beside each version a source record (per value: source id, confidence, full page or excerpt, seller or not, month last checked; feed bag size; for density, warmth and air the sources set aside and komy's reason where a seller or excerpt is the only source) and komy's dated approval naming the version's fingerprint; later checker re-checks added to the same record (ADR-003) | product-owner approves; building team files | Every change is a new version and a new approval |
| Status record (DEC-038) | A code-held record: company, RISK-017 acceptance reference, lawyer's written view reference, komy's rule (1 month after the start), and the three step references with the lawyer's finding; the launch time and first real sending time, copied in by the first release after each happens; the start is the earliest launch time held in the record or either database (ADR-021 (2)) | data-owner records through the planning team | A change is a release; the launch time is written by production itself and can never move later |
| Wording list (Q-070) | Every fixed farmer-facing line other than the translator and lawyer texts: FR-009 lines, busy and pause messages, loss and setup lines, top line and the two "not enough" lines, restock, dip and payback templates with named slots, labels, the illustration-only and failed-picture lines, the borrowed-from-layers line, the no-figure line and the old-range flag; the shared pause message and the late-confirmer message (no end date, ADR-023 (6)); the drawing's label for a house part with no source, `drawing.part_not_to_scale` (Q-192, ADR-011 (3a)); the drawing's texture line `drawing.textures_material_only` and symbol line `drawing.symbol_not_to_scale` (pass 021, ADR-011 (8b), (8f)); the feeders, drinkers and bird names per type for the picture request (ADR-022 (2)); the band line `picture.band_not_your_size` (Q-193 Ruling B, ADR-022 (6) (B3)); fingerprint with komy's approval (ADR-023) | product-owner approves | Changed entry, new fingerprint, new approval; the build's pinned fixture lines (VER-214) stop an entry that would change a rule |
| Alerts | `alerts.send(kind, message)`, counts only: (a), (b), (c), harm pause, resume refused or unfinished, rate unset, front-door address missing, job heartbeat, picture loop stalled, picture lasting refusal, picture model version changed, picture cost above most-cost, picture usage missing (ADR-022 (4)), picture budget passed (Q-216), picture hold below cost at this rate (design-032 F-089), table approval missing, case-order failure, status deadline in 7 days and stop in force, launch time not yet in the status record (daily) | Building team; komy receives | Existing function, unchanged; from pass 039 every email it sends gives up after ADR-025's 10-second mail time limit, and a planner alert sent inside a farmer's request (alert (c), front-door address missing, front-door not found) is whole or nothing, as TASK-058's alert (c) already is: a send that fails or passes the limit leaves no alert record that would hold back the next try, and each web worker then holds that kind back for 15 minutes and never runs two sends of one kind at once (per worker, so twice site-wide with 2 workers; pass 041), so a lasting fault cannot make every submit wait on mail (ADR-025 (2), (2a)) |
| Visitor address | Rightmost `X-Forwarded-For` from the trusted front door only (ADR-013) | Building team | Re-checked on the production front door (SPIKE-006) |
| Money settings | Claude model, prices and step limits; picture model alias and the version SPIKE-012 recorded, `complexity`, size, quality and per-picture price, the picture hold in KES (Q-219) and the per-plan picture limit in KES (Q-220), checked as 3 holds at most the limit (the 7-day release is a requirement rule in code, not a setting); fingerprint recorded in the platform database; a change runs the re-sizing step (flow 17) | Building team; sponsor | A change is a release with the step |

## Deployment
Same image and process layout on every copy; additive migrations run as
the schema owner (existing step).

- **Planner database.** Production: its own PostgreSQL 16 server in Kenya
  with no backup, recovery archive or snapshot (DEC-003, ADR-002). Test
  copies: a second database in the existing database container. Pictures
  are rows in it (ADR-020).
- **Web process.** 2 workers with threads and a 120-second timeout from the
  environment (DEC-012); SPIKE-004 passed in SLICE-001. (Pass 041,
  design-038 F-097, read at c95909a.) Each worker is a separate gunicorn
  process with its own memory. The command `gunicorn config.wsgi --bind
  0.0.0.0:8000 --workers 2` (`deploy/server/compose.yaml`, the
  `Dockerfile`, the hosted runbook) sets only the worker count, and a kept
  test forbids `--threads`, `--timeout` and `GUNICORN_CMD_ARGS` in the
  compose file; the thread and timeout values come from the environment's
  `GUNICORN_CMD_ARGS`, which no deploy file in the repository sets. The
  repository's value is `--threads 8 --timeout 120` (`ENV_VALUES` in
  `tests/test_planner_threads.py`, the value SPIKE-004's and the timed
  runs' servers use): 8 threads per worker, 16 web threads site-wide.
  VER-221's launch inspection records production's values.
- **Worker process.** Unchanged command and service. One new entry in the
  job list keeps the planner picture loop running inside the worker
  process (ADR-020); the hourly planner sweep stays.
- **Keys.** Only production holds the Claude workspace key and the OpenAI
  key. Every test copy, the hosted test copy included, uses the Claude
  stand-in and the picture stand-in, which returns a fixed made-up "test
  picture" (CON-004, FR-026). Production never runs the picture stand-in:
  startup refuses the stand-in switch there, and production with no OpenAI
  key makes no pictures at all (gate *no key*, ADR-021 (4)). Spike runs
  with made-up fixtures use a spike key on a spike copy, removed afterwards
  (VER-205). **The VER-039 run (DEC-042 Option A)** follows the same
  pattern: the building team starts a closed test copy that no stranger
  can reach (no public address), from the release image under test,
  holding only the VER-002 and VER-005 fixture files; komy creates a key
  in a separate test workspace of his Anthropic organization (spend limit
  about USD 20, standard keeping, the same model as the release) from his
  tablet and hands it to that copy as a hidden setting, never through chat,
  a file or a log; the run sends each fixture, in English and Swahili, for
  step 1 and step 2, through the release's own request builder,
  instructions, slot list and check (ADR-006, ADR-004), and writes the
  report VER-039 names (release fingerprint and model, and the
  fingerprint of each reviewed list; per language and step the number of
  replies, the share refused and each refusal's reason in ADR-004's order,
  one category for each FR-003 rule (layout; unlisted slot; ordinal (a)
  to (e); entry across a line; number outside a slot; promise; payback,
  dip, restock, profit-start or laying-period claim; structural detail;
  siting distance; warmth method; medicine, vaccine product, dose,
  schedule or diagnosis; banned payment or messaging-app term; and last,
  single money figure or lone case value, shown as 0 because it cannot
  arise under slots and a money amount Claude writes counts as a number;
  design-024 F-077),
  ordinals split into (a) to (e) and the line-break reason; for each (a)
  refusal the ordinal and the word next to it, with the tester's mark
  "counts things or a share (Q-199), not an entry" or "could be a time
  word or fixed phrase", only the second offered to komy as a possible
  entry (ADR-004, design-026 observation); and, among shown replies,
  each ordinal timing with its time word, the event its sentence names
  (sale, first eggs, arrival) and whether it matches that fixture's table
  timing, or "no matching table timing"). The tester reads each shown
  timing's sentence on the closed copy during the run and marks any that
  is about health, money or the end of laying although no listed word
  caught it, with the words a trigger entry could catch; that marking is
  the tester's reading for komy, not a pass mark (VER-039; Q-208). Only
  the rule, the matched words, the marks and the counts go into the
  report, never a reply's text; no refused reply is shown as a plan; the
  report and the run's output hold no key. komy deletes the key in the console after each run
  and its removal is recorded (VER-205); a rerun gets a fresh key. If a
  run reaches the test workspace's spend limit, its requests return an
  error and the run is reported incomplete; a partial report never counts
  for LP-P5. **Fixtures with no usable reply (design-016 F-072).** Each
  request follows ADR-006's rules (90-second budget, at most one retry for
  a short failure). Every fixture, per language and step, ends in exactly
  one outcome: *shown* (passed the check), *refused* (with the check's
  reason, ADR-004, the unparsed layout included) or *no reply*, with its
  class: time budget used up, short failure after its retry, lasting
  refusal (FR-012's rule), or spend limit. No fixture is ever dropped: the
  report lists each *no reply* fixture by name with its class, counts them
  separately as "no reply" per language and step, and keeps them out of
  the refused share, which is refused replies over replies received. For
  each language and step the report shows the fixture total and that it
  equals shown plus refused plus no reply. The run sends each *no reply*
  fixture with a time-budget or short-failure class once more at the end
  of the run; a lasting refusal or the spend limit stops the run at once
  (komy acts in the console). A run whose report still holds any *no
  reply* fixture is incomplete and never counts for LP-P5; it is rerun in
  full on the same release with a fresh key. If the same fixture again
  gets no reply, the report goes to komy with it named and the lead
  routes it as a defect against NFR-002 or ADR-006 before launch; the
  share refused is never computed by leaving such fixtures out. The hosted test copy and every other test copy never hold
  this key; the live planner's workspace, key and backstop are untouched
  (DEC-011, DEC-017), and the test spend is outside the Claude pot.
- **Logs.** Unchanged: journal kept 5 days, no access log, redaction filter
  on Django's request and security loggers in every switch state; picture
  addresses always answer 200; the OpenAI call logs only error class,
  status and code.
- **Restore runbook (shared file; Q-088 A, Q-175).** The platform's
  restore runbook `docs/runbooks/restore.md` is a shared file that I-001
  also changes (its reader hold and re-application steps, I-001 ADR-012).
  I-002 adds the planner's restore steps of "Rollback" to it as its own
  added lines only, in the order stated there ("Order of edits to shared
  files", ADR-018); nothing else in the runbook changes.
- **Production switch (DEC-016, ADR-014).** Off by default; with it off every
  planner address answers the same 200 "not available" page; jobs, the
  picture loop's sweeps of stopped attempts and the heartbeat run in every
  state. The first time production serves with the switch on, and only if
  no launch time is held anywhere, it writes the launch time into the
  platform database and the planner database's launch record; when either
  database or the status record already holds one, it copies the earliest
  into the other places and never writes a new one (ADR-014, ADR-021 (2)).
  The first release after launch copies the launch time into the status
  record, within 7 days.
- **Startup checks in production (ADR-014).** Every table version loaded
  carries komy's approval record for its fingerprint and every value a
  source record (ADR-003); the case-order test passed for the loaded set
  (ADR-017 (10)); every price month is within 6 months on the day the
  switch is first turned on (LP-P9); the wording list is approved; the
  arrangement and its notice sentence match (ADR-008); no Covered Model;
  the planner database reports `archive_mode` off; the status record is
  well-formed (ADR-021) and, when it holds a launch time, no database holds
  a different one, and its launch time is in whole seconds UTC (ADR-014,
  design-011 F-068); the picture stand-in is off; the real gate provider
  is in place, not the test seam (ADR-021 (9)); and (pass 039, Q-228)
  the Claude key, the Claude model setting and the trusted front-door
  setting each hold a value ("Claude key missing", "Claude model
  missing", "front-door setting missing", ADR-014). A failed check keeps the
  planner closed and names itself on komy's page.
- **Mail time limit (pass 039, ADR-025).** Every email the platform
  sends, alerts to komy included, gives up after 10 seconds of silence
  from the mail server at any step, on every copy that uses the SMTP
  mail sender; the alert's text message is only queued in the request and
  sent by the worker, as at the base. Production's mail sender is read
  from its environment (`NAKURU_EMAIL_BACKEND`, SMTP when unset); VER-221's
  launch inspection checks that value on production before the switch is
  first turned on (ADR-025 (4)). A request-path planner alert whose send
  fails is held back 15 minutes in that web worker, with at most one
  send of a kind at a time in it (ADR-025 (2a)); the 2 workers keep
  their own holds, so site-wide each kind is tried at most twice in 15
  minutes (pass 041).

```mermaid
flowchart TB
  subgraph KE[Hosting in Kenya]
    C[Front door] --> W[web: planner pages, Claude calls]
    WK[worker: job list, sweeps, picture loop]
    W --> PDB[(Planner database: no backup)]
    WK --> PDB
    W --> DB[(Platform database: existing recovery)]
    WK --> DB
  end
  W -->|production only; VER-039 runs from a closed test copy, DEC-042| AN[Anthropic API]
  WK -->|production only| OA[OpenAI image API]
  WK -->|alerts| KM[komy]
```

## Trust boundaries
| Crossing | Who crosses | Authentication | Control |
| --- | --- | --- | --- |
| TB-0 Front door to web | Every visitor, relayed | Forwarded address trusted only from the front door (ADR-013) | Web port not published; forged headers ignored |
| TB-1 Internet to form and submit | Anyone | None | Fixed choices and typed numbers only; server-side checks (ADR-016); numbers bounded for storage only; form token claimed once; daily limits; no cookie; nothing the farmer typed is echoed in a refusal |
| TB-2 Internet to plan link and buttons | Link holder | The 256-bit token | Light page; POST with token in the body; uniform 200 "expired" page |
| TB-2p Internet to picture address | Anyone holding a picture key (only pages behind the token show it) | 128-bit random picture key, hash stored | Always 200 (picture or a fixed placeholder); `Content-Type` fixed by the stored format; `nosniff`; private caching; deleted with the plan |
| TB-3 Signed-in session to planner | Signed-in party | Session present, never read | Planner code never reads user, session or role (ADR-001) |
| TB-4 komy to komy's planner page | komy | Back-office sign-in, second factor, komy check | Every action a POST under the platform's form protection; counts and totals only |
| TB-5 Platform to Anthropic | Web process; for VER-039 only, the run on the closed test copy (DEC-042) | Workspace key, production only; the VER-039 test-workspace key, per run, removed afterwards | Allowed fields only (FR-007); lasting refusals alert; the VER-039 run sends only the made-up fixture files |
| TB-6 Claude's reply to the screen | Untrusted text | none | Layout parse, slot fill, number reader, word and phrase lists; escaped; failing text never shown |
| TB-10 Worker to OpenAI | Worker picture loop | OpenAI key with image rights, production only | Allowed fields only (FR-024); status-record gate before every request; pot check; no `user` field; TLS |
| TB-11 OpenAI's picture to the screen | Untrusted image bytes | none | Accepted only if its first bytes match the requested image format and its size is within 2 MB; stored and served as that image type with `nosniff`; never shown as HTML; the illustration-only line beside it |
| TB-7 Planner module to planner database | Server code | Planner credentials; guarded manager | No other module lists plans |
| TB-8 Platform to host | Disks and network | Host's own | No backup, archive or snapshot for the planner database (SPIKE-006) |
| TB-9 Release to production | Building team via komy | Existing release path | Startup refuses an unapproved table version, an unapproved wording list, a malformed status record, a launch-time mismatch or a launch time not in whole seconds UTC, the picture stand-in switched on, and a gate provider other than the real one |

## Money rules
Two pots, one lock: both are decided in the platform database under a lock
on the current EAT month row, so a new step 1 checks both pots in one
transaction (FR-008, FR-025).

**Claude pot (DEC-017, ADR-007).** The month row holds the recorded KES
cost; the ledger holds holds and set-asides in US dollars under random
references, converted at komy's current rate at every check (DEC-017
Record 2). Admission of every Claude request, in order: (0) release every
open set-aside of either pot whose release time has passed; (1)
money-settings fingerprint equals the recorded one; (2) no harm pause open
or resuming; (3) for a new step 1, the day's overall count below 60; (4)
recorded KES + open Claude amounts x rate + new amounts x rate within KES
25,000; then write the entries and raise the day's count. Per kind: a new
step 1 holds its most-cost and sets aside step 2's most-cost; a step 2
attempt draws from what is left of its set-aside plus free room; a remade
step 1 takes only a hold (and never sets aside again, reading 59 (e)); a
remade shown step 2 draws wholly on free room. Settle records the actual
cost (most-cost if no reply), releases the hold, gives back to a
still-open set-aside what a failed or held step 2 drew beyond the actual
cost. A step 1 start that shows nothing releases its set-aside at once. A
set-aside is released when step 2 is shown, when the plan is deleted, or
at its release time (below). Rate changes re-value at once; money-settings
changes re-size untouched set-asides or wait (flow 17). Backstop: a
workspace spend limit about a quarter above the cap.

**The 7-day release, the same for both pots (requirements v026: Q-169 to
Q-173; ADR-007 (2) to (5), ADR-019 (3), (4)).** One clock per plan, held on
its ledger entries, never on its state:
- **Release time.** A new step 1's Claude and picture set-asides both carry
  the release time "first step 1 start + 7 days". Due entries are released
  at step (0) of every locked step and by the hourly sweep, so each goes no
  later than 1 hour after its time, whatever the plan's state (step 1,
  held step 1, remake due, writing a remake, a refused or failed confirm),
  however often it was opened, through any harm pause, and whatever a
  remade step 1 did. The two set-asides of a plan never part.
- **Kept.** The first Confirm press let through to a step 2 attempt, or
  pressed during a harm pause (Q-171), clears the release time of the
  plan's open entries in the same transaction; kept entries go only when
  step 2 is shown (with all pictures, for the picture one), the plan is
  deleted, or (next bullet) the finding withdraws the confirmation. A
  counted visit after the resume makes a kept plan's step 2, so revisits
  draw on kept money and never keep it alive.
- **Held until resume (Q-173, Q-174).** A plan's first step 1 settle that
  finds a harm pause open holds the result and marks its entries "held
  until resume". The finding step marks the same way the kept entries of
  every plan whose Confirm was kept during a harm pause (this one or an
  earlier one) and whose step 2 has not been made, and whose step 1 used a
  version the finding names, and withdraws that confirmation (Q-174,
  design-012 F-069, design-013 F-071). The transaction that ends the pause gives every
  marked entry the release time "pause end + 7 days"; it is released then
  unless the farmer has confirmed. A remade step 1's settle never sets or
  moves the mark, so a later harm pause or a remade step 1 does not move
  the date (design-012 observation).
- **Late confirmation.** A Confirm press on a plan whose set-asides were
  released makes the Claude room check at that press (recorded + open
  Claude amounts + step 2 most-cost within the cap). Passing: a new kept
  Claude set-aside, then, in the same transaction and only then, the one
  picture check (the plan not marked "no pictures", the gate *allowed* in
  production or *stand-in* off it, recorded picture KES + open picture
  amounts + KES 20 within the budget): passing writes a new kept KES 20
  set-aside, failing marks the plan "no pictures" for good. Failing the
  Claude check: nothing written, no picture check, not a confirmation, the
  late-confirmer message; each later press is a new check. During a harm
  pause the same checks run at the press and the step 2 waits for the
  resume.
- **Write order.** Under the plan-row lock the platform transaction commits
  first; then the plan row records a copy of the facts (first start, kept
  time, held mark and its date) for the restore runbook; the ledger is the
  source of truth for money, and the hourly tidy-up copies a missing kept
  time back to its plan.
- **Effect.** A pot filled by unconfirmed plans' set-asides frees within
  about 7 days and 1 hour of its oldest open one, and revisits cannot
  extend it (design-011 F-063); only recorded cost can pause new plans to
  the month change. Both pots show the same pause message, which names no
  end date.

**Picture pot (DEC-041, ADR-019).** The month row also holds the recorded
picture cost in KES and the picture budget, KES 10,000 (DEC-041 Option C,
a production setting changed by a small release). Picture set-asides
and holds are ledger entries in KES (not dollars), so the budget, the
per-plan limit and the recorded cost are all in the unit komy set; the
picture hold is held in KES (pass 035, design-032 F-089), and only the
real cost from `usage` is converted from dollars at komy's current rate.
Rules:
- **Most-cost is a ceiling (pass 033, design-031 F-085).** The picture
  most-cost in the money settings is SPIKE-012's highest per-picture cost
  measured by `usage` over its flare runs (sunburst comparison left out),
  plus 10 per cent, at the higher Standard price, rounded up to the next
  tenth of a US cent (FR-025's 10 per cent; at gpt-image-2's 1,372 tokens
  it gives about USD 0.046, KES 6.0, three pictures KES 18). This
  most-cost is FR-025's **picture hold**: one fixed amount per picture,
  which komy confirms himself after SPIKE-012 (Q-219), and with it he
  confirms the KES 20 per-plan limit again, raised if needed so that 3
  holds always fit (Q-220); a raised limit is a money-settings change, and
  "KES 20" in these rules means the limit komy confirmed. Before SPIKE-012
  the setting holds USD 0.043 ("Capacity"; KES 6 as the KES hold at KES 130 a dollar), used only by test copies and
  the stand-in; the release that makes the first real sending (ADR-021
  (4), *allowed*) carries the hold and limit komy confirmed. Wherever this
  design or ADR-020 says a picture's most-cost for admission, hold, "no
  answer" or a stopped attempt, it means this hold; it
  changes only by a money-settings change komy confirms, never by itself
  after a heavier picture (pass 034 replaces pass 033's "effective
  most-cost").
- **3 holds fit at every rate (pass 035, design-032 F-089).** komy
  confirms the hold in KES: the dollar figure above at his rate on the
  day he confirms, rounded up to the next shilling; the Q-220 check (3
  holds at most the per-plan limit) is made on these two KES figures, so a
  rate change cannot break it, and the re-sizing step (flow 17) refuses a
  money-settings fingerprint in which 3 holds exceed the limit (the web
  process does not start). A rate komy enters at which the KES hold is
  below the dollar figure at the new rate shows a warning on his planner
  page before saving and alerts "picture hold below cost at this rate"
  (once per rate), prompting him to confirm the hold and the limit again
  (Q-219, Q-220); meanwhile the rate is saved (the Claude pot needs it),
  and pictures costing more than their hold fall under the excess and
  one rules below (RISK-217).
- **Cost above the hold (pass 033).** Settle always records the real cost
  from `usage`. When it is above the hold, the excess is taken from the
  plan's set-aside rest, then from free room (budget less recorded less
  every open picture amount); when neither covers it, the rest is an
  overrun and recorded plus open amounts pass the budget by it; each such
  pass is recorded on the month row (amount and time) and alerts komy
  "picture budget passed" (FR-025, Q-216). A real
  cost above the money-settings most-cost alerts komy "picture cost above
  most-cost" (ADR-022 (4)) whatever the `model` value, and komy decides on
  a SPIKE-012 rerun as for a model change. An overrun can come only from
  pictures already running (at most 3 calls at once) when free room ran
  out; OpenAI's project usage limit stays the last stop (Backstop below).
- **Over the budget: stop all (komy's answer Q-216 (A), Q-217 (A); FR-025,
  FR-023).** While recorded plus open picture amounts pass the budget, no
  picture request starts at all: a confirmed plan's first pictures and
  retries are each failed "over budget" at admission with no request and
  the plan's set-aside rest kept for them; a remade step 2 with changed
  house details is handled as with no room (old pictures removed, the
  fixed line); new plans get the shared pause message as FR-025's step 1
  check already gives. The farmer's step 2 shows at once with the exact
  drawing and the "could not be made now" line. Once releases or the month
  change bring recorded plus open amounts back within the budget, the
  picture loop's minute check marks every "over budget" picture of a plan
  that still holds a rest wanted and makes it in the background, with no
  visit (Q-217, "automatically"), each through the admission check again;
  an automatic attempt that fails leaves a failed picture retried at
  counted visits, and a plan whose rest was released under the one rule
  below gets no automatic attempt and waits for a counted visit when free
  room covers a hold (FR-025's analyst readings).
- **New step 1 (same transaction as the Claude check).** If the gate
  (ADR-021 (4)) says *no key*, *not yet allowed* or *stopped*, no picture
  check is made and nothing is set aside; the plan is marked "no pictures"
  for good. Otherwise (*allowed* in production, *stand-in* off it): recorded picture KES + open picture
  amounts + KES 20 within the budget, else the shared pause message and no
  request of any kind; on success a KES 20 picture set-aside is written
  with the plan's release time.
- **First pictures and retries.** A picture request starts only if its
  most-cost fits in what is left of the plan's
  set-aside; the hold is drawn from the set-aside; settle records the
  actual cost and returns the rest of the hold to the set-aside if it is
  still open. If the rest no longer covers a hold, the picture is not requested and is marked failed "did not fit" at once
  (RISK-217), under the one rule below; a picture admission refused by the gate or a harm pause is
  marked failed "stopped" or "paused" at once (ADR-020 (3), design-011
  F-064).
- **One rule when the rest falls short (komy's answer Q-222; FR-025,
  FR-023).** Whenever a picture is to be made or retried and the plan's
  set-aside rest cannot cover its hold, for any reason (a heavier
  picture, a charged failure, a remade step 2's spending, a rate rise),
  the rest is released to the month at once, the picture is failed "did
  not fit" with no request, and it is retried at the counted visits
  FR-023 allows, with its hold taken from the free room only when the
  free room covers a hold. A hold is taken from the rest first, then from
  free room; at settle what is left of it goes back where it came from,
  the plan's part first. Unused picture money always ends in the month.
- **Remade step 2 with changed house details.** Each picture request starts
  only if its most-cost fits in the set-aside's rest plus the free room
  (budget less recorded less every open picture amount); otherwise no
  request and the remade step 2 shows no pictures; a failed new picture
  of it is retried under the one rule above (Q-221, Q-222).
- **Release.** What is left is released when step 2 is shown with all its
  pictures, when the plan is deleted, at once for a step 1 start that
  shows nothing, at once under the one rule above, or at the plan's
  release time if not kept (above). A step 2 shown with a missing picture
  otherwise keeps the rest for the retry. Set-asides carry into the next
  month (FR-025).
- **Late confirmation, judged once.** As above: a late confirmer with no
  picture room, or confirming while the gate is not *allowed* (production)
  or *stand-in* (off it), never gets AI pictures for that plan, at a later
  visit or a remade step 2 (FR-023, reading 56 (d)); step 2 shows the fixed
  "use the measured drawing" line.
- **Unknown cost.** A request with no answer records its most-cost (safe
  side); an error answer from OpenAI with no picture records nothing (no
  picture is billed), and its hold is released, unless its `usage` shows
  a charge, which is recorded as its real cost and settled like any
  picture (FR-025's assumption that a failed request is charged only what
  OpenAI bills; SPIKE-012 records whether failed or refused requests are
  billed). An answer that carries a
  picture but no readable `usage` (pass 033) is stored and shown, its hold
  is recorded as its cost marked estimated (shown as a count on komy's
  page), and komy is alerted "picture usage missing"; such a cost may be
  below the real one, so komy's monthly look at OpenAI's usage page is
  the check (RISK-228). An answer with no `model` is recorded as "none"
  and alerts as a model change (ADR-022 (4)).
- **Backstop.** A monthly usage limit on the OpenAI project set about a
  quarter above the budget at komy's rate (about KES 12,500, about USD 96
  at KES 130 a dollar); a refusal for it is a lasting
  refusal that alerts komy.

## Runtime flows
1. **Form.** GET `/planner/sw/` (or `/en/`): the form (ADR-016), the
   statement that it covers layers, broilers and improved kienyeji on deep
   litter only, the warning, the money warning and the notice (FR-011) above
   submit, and a fresh 256-bit form token. Nothing is stored. While a harm
   pause or a pot is full, the matching fixed message replaces submit.
2. **Submit and step 1.**
   a. *Checks* (ADR-016), before anything is stored or sent: each answer
      present and readable, at least one bird type, each bird number a
      whole number from 20 to 5,000 read from the bird table, fixed choices
      on their lists. Failing answers get the heading line and one line each
      (FR-009); one invalid-input count; nothing else.
   b. *Engine and count* (ADR-024, ADR-017): convert feet to metres; for
      each type, houses and places from the tables; how-much-fits (case 1,
      2 or 3); the money count for the plan's birds (the asked birds in
      case 3) in three cases; the figures, lines and labels step 1 shows.
      A table gap or a case-order failure for this plan follows ADR-017
      (10): a gap keeps the neutral "not planned" message with no plan row;
      a case-order failure shows the plan with the no-figure line in place
      of the payback line, counted and alerted as a table error.
   c. *Claim the token*: insert the plan "writing" with fresh references and
      a running attempt; a repeat tap meets the existing plan (busy message
      or the plan) and touches no money and no count.
   d. *Fast turn-aways*: harm pause, overall 60, per-address 5, four calls.
   e. *The locked step* (Money rules): both pots, the pause and the day
      count; on refusal, its message and the plan row deleted.
   f. *Claude* with the allowed fields, the table numbers and the plan's
      slot list (FR-007, ADR-023), within the 90-second budget.
   g. *The check* (ADR-004) on the reply.
   h. *Settle* both holds; a start that shows nothing releases both
      set-asides at once.
   i. *Show* step 1, laid out by the planner (ADR-023): space check, budget
      check, the rough money figures, the fixed lines, Claude's explaining
      sections with filled slots, the warning, money warning, estimate line,
      structure note, county note, the top line first when case 3 applies,
      the private link and "Confirm". No drawing or picture.
3. **Open the link.** GET: light page with "Open my plan" and "Open for
   help"; unknown or deleted: the 200 "expired" page. "Open my plan" (POST)
   sets the last visit, clears a stopped attempt, then does the first that
   applies, in this order (design-012 F-069): during a pause, the pause
   message in place of a held result, or the plan with any notice (flow
   13); after a resume, **a due remake first** (flow 14), for a held result
   whose versions changed or a noticed step 1, including a plan whose
   kept Confirm the finding withdrew (Q-174: the farmer then sees the
   remade step 1 and must press Confirm again); otherwise, for a plan whose
   Confirm was kept during a harm pause and not withdrawn, its step 2 from
   the kept amounts
   (flow 4); otherwise the plan. At a counted visit to a step 2 plan with a
   missing picture, the picture is queued again once for this visit if its
   set-aside rest covers its hold, or, under the one rule, the free room
   covers a hold (Q-222, "Money rules"), no harm pause holds and the gate says
   *allowed* (*stand-in* off production) (FR-023); a plan marked "no
   pictures" is never queued. A confirming or step 2 plan with a picture
   set-aside and no picture rows (a lost "wanted" write, flow 4) has all 3
   pictures treated as missing.
4. **Confirm and step 2.** "Confirm" (POST) counts as a visit. Under a lock
   on the plan row: a running attempt gives the busy message; on a noticed
   or remake-due step 1 the press starts the remake (flow 14; after a
   resume, during a pause it only shows the notice) and keeps nothing: it
   is not a confirmation, and the farmer confirms with a later press on
   the remade step 1. Otherwise,
   under the month-row lock (Money rules, "The 7-day release"): due
   set-asides are released first; if the plan's set-asides are still open,
   they are kept from this press; if they were released, the late Claude
   check runs (failing: the late-confirmer message, nothing kept, the plan
   stays in step 1 and a later press checks again) and, if it passes, the
   one picture check. **During a harm pause** that is all: no request, the
   fixed pause confirm message, the confirm choice and its kept time
   recorded on the plan; its step 2 is made at the first counted visit
   after the resume (flow 3). **Otherwise** the step 2 attempt passes the
   locked step in the same transaction (its Claude set-aside plus free
   room). If the gate then says anything other than *allowed* or
   *stand-in*, the plan's pictures are written failed "stopped" rather than
   wanted (ADR-020 (2), design-011 F-064). **Order across the two
   databases (design-010 F-057):** still holding the plan-row lock in the
   planner database, the admission is committed in the platform database
   first; then the plan's 3 pictures are marked "wanted" in the planner
   database, unless the plan is marked "no pictures"; then the plan-row
   lock is released. A refused admission never marks pictures wanted. A
   lost "wanted" write leaves a plan with a set-aside and no picture rows,
   which the picture loop's minute check and the next counted visit treat
   as 3 missing pictures (ADR-020 (2)). Claude writes the step 2 explanations (roadmap per
   type, the comparison, what the money means) into slots; the check runs;
   settle; the planner lays out step 2 (ADR-023): setup and running costs
   item by item, income and profit per month per type and in total, the
   first-year figure and the payback line for the whole plan, restock
   lines, the comparison (FR-021), the roadmap, the first picture large
   with its bold band directly above our drawing (ADR-011), the other
   picture blocks below it (ADR-020 (5), pass 021), the fixed lines and notes, and the materials label while
   LC-2 is absent. Step 2 is counted once (FR-010). **Waiting for the
   pictures (design-010 F-060):** pages have no script, so after the text
   is checked and settled the Confirm request itself waits while any
   picture is wanted or running, re-reading every 2 seconds, until all are
   made or failed or 110 seconds have passed since the press, keeping its
   place in the four-call limit (ADR-020 (5)); the wait is part of the one
   press and moves the clock once. Pictures made are shown; a picture
   still being made when the wait ends shows "being made" with a "Show
   pictures" button (POST, token in body; a person's tap, so it counts as a
   visit; it does not wait), and a failed one the fixed "use the measured
   drawing" line. The Claude
   set-aside's rest is released after step 2 is written as shown; the
   picture set-aside's rest when all pictures are present.
5. **Help opening.** "Open for help" shows what the farmer would see,
   pictures included, and changes nothing: no visit, no queueing, no remake.
6. **Rights and delete.** "What we keep" lists answers, plans, drawing and
   pictures, the deletion date, the 31-day promise, the Anthropic sentence
   and the picture-company line; "Delete my plan now" deletes the plan and
   its pictures at once and releases both set-asides; a request still
   running settles its own hold and discards its result.
7. **Hourly sweep.** In every switch state: delete plans (and pictures) 30
   days after the last visit; clear stopped text attempts (5 minutes) and
   stopped picture attempts (5 minutes); finish an unfinished resume;
   money tidy-up for both pots (holds past their budget plus 10 minutes;
   set-asides whose release time has passed, Claude and picture alike,
   whatever their plan's state, needing no planner database read;
   set-asides without a live plan after 2 hours, only when the planner
   database answers; set-asides of plans whose step 2 is shown with all
   pictures; a kept time missing on a plan copied back from its ledger
   entry); delete released ledger entries.
8. **komy's planner page.** Counts by day and month (requested, withheld,
   not made, remakes, turned away by each reason, invalid inputs, step 2
   plans, reports, pictures requested, made, not made, oversize), both
   pots (recorded, open set-asides and holds, budget), for each pot the
   open set-asides split into unconfirmed (with a release time), kept,
   held until resume and (pictures) confirmed keeping a rest for a missing
   picture, and the next release time; late confirmations by outcome (step
   2 and pictures, step 2 without pictures, turned away by the Claude
   check); the number of days in the last 7 on which each pot paused new
   plans, with a warning at 3 or more (design-011 F-063: a pot filled again
   each time room comes back), the
   rate and its history, the harm pause and finding, the gate's state and
   deadline, the launch time, the first real sending time and the status
   record's fingerprint (design-010 F-059); buttons for reports, finding, resume,
   finish resume and the rate. No plan is listed or opened (FR-013).
9. **Harm pause, finding and resume.** As FR-014: recording a harm report
   under the month-row lock stops every Claude and picture admission; komy
   records the finding (no table wrong, or the table versions found wrong);
   a finding naming versions runs the **finding step** (idempotent, retried
   hourly; Q-174, design-012 F-069): for each plan whose Confirm was kept
   during a harm pause (this one or an earlier one) and whose step 2 has
   not been made (design-013 F-071), and whose shown step 1 used a named
   version, it marks
   the plan's kept entries "held until resume" under the month-row lock,
   then clears the plan's confirm choice and records "confirm withdrawn by
   finding"; the resume cannot end the pause until the finding step has
   finished for the latest finding; the resume is refused while a version recorded wrong is still loaded
   with no newer approved version (and, for a table a later checker has
   checked, that checker's re-check, ADR-003); the resume's three steps
   (admit and record the loaded versions; remove held results whose
   versions changed, marking remakes due; end the pause only if nothing
   changed in between) are idempotent and retried hourly. The transaction
   that ends the pause also gives every set-aside marked "held until
   resume" the release time "pause end + 7 days" (Q-173), so those 7 days
   never start while the farmer still cannot see his result. Through the
   pause, unconfirmed plans' set-asides
   keep reaching their release times; Confirm presses during it are
   handled as in flow 4 (Q-171). Picture jobs
   check the pause before each request; a picture running when the report
   is recorded finishes and is kept (pictures are not results the check
   reads; they are shown only with a step 2 that is shown).
10. **Month change and rate.** The first check after 00:00 EAT on the 1st
    makes the new month row for both pots; open amounts carry. A daily job,
    on the 1st, sends komy last month's counts and costs and a reminder to
    check both bills against his rate. A new rate re-values open Claude
    amounts at once; picture amounts are KES and do not change; a rate
    at which the KES picture hold falls below its dollar figure warns and
    alerts komy as in "Money rules" (design-032 F-089).
11. **Picture job (ADR-020).** The worker's picture loop wakes every 3
    seconds; it takes up to 3 wanted pictures at once (at most 3 calls to
    OpenAI at a time across the site, held as lease rows that expire after
    5 minutes and are freed when the worker starts). Once a minute it also
    marks wanted the pictures of any confirming or step 2 plan that has a
    picture set-aside and no picture rows (flow 4), and, once recorded plus
    open picture amounts are back within the budget or the month changed,
    the "over budget" pictures of plans still holding a rest (Q-217 (A),
    "Money rules"). For each: lock the plan row and mark
    the picture running with its start time; under the month-row lock, read
    the status record gate, the harm pause and the pot rule, and take the
    hold; if any of them refuses, mark the picture failed at once with the
    reason ("stopped", "paused", "did not fit" or "over budget"), take no hold and record
    nothing, so a waiting Confirm request lays out its page without waiting
    (design-011 F-064). An admitted picture is handed to one of at most 3
    call threads; the loop thread itself never makes or waits on a call and
    writes its heartbeat at every wake (design-011 F-067). The call thread
    builds the request from the allowed fields only (ADR-022); calls
    with a 150-second limit, no automatic retry; checks the bytes (TB-11);
    stores the picture with a fresh picture key if the plan still exists and
    the attempt is still current; settles; counts made or not made. A lasting
    refusal (key, billing, usage limit, permission, account) alerts komy at
    once; a content refusal or a short failure marks the picture failed.
    A failed picture is retried only at a counted visit (flow 3), a
    "stopped" one only once the gate allows again, except an "over budget"
    one, made by the minute check above with no visit (a failed automatic
    attempt then waits for counted visits); retries follow "Money rules"
    (one rule, Q-222). A loop thread with no
    heartbeat for 2 minutes is replaced by a new loop generation; the hung
    one exits if it ever wakes; call threads it started finish normally,
    and a picture returned before its attempt is stopped (5 minutes) is
    still stored and settled, one returned later is never stored or paid
    twice (ADR-020 (1)).
12. **Status record gate (ADR-021 (4)).** Before every picture admission,
    and at every new step 1, the planner works out, **off production**:
    *stand-in* only, always. **In production** (never the stand-in): no
    OpenAI key: *no key*; RISK-017 acceptance or the lawyer's written view
    missing: *not yet allowed* (FR-026, LP-P8); all three steps recorded
    with the lawyer's finding "adequate": *allowed*; otherwise *allowed*
    until the deadline (komy's rule: the same day of the next calendar
    month after the start, 00:00 EAT, or the last day of that month when it
    has no such day; never later than 3 months after the start), and
    *stopped* from the deadline. *No key*, *not yet allowed* and *stopped*
    all act the same for farmers: no set-aside for new plans, "no pictures",
    no request, the fixed "use the measured drawing" line; a plan that holds
    a set-aside and is admitted to step 2 meanwhile gets its pictures
    written failed "stopped", so its Confirm page does not wait (design-011
    F-064). **Tests** reach the production states through the test seam
    only (ADR-021 (9), design-011 F-066). The start is the
    earliest launch time held in the platform database, the planner
    database's launch record or the status record, so it can never move
    later (ADR-014, ADR-021 (2); test copies never send real details, so the
    first real sending can never come before launch). Production records
    the first real sending time once (ADR-021 (8)). komy is alerted 7 days
    before the deadline, when a stop begins, and daily while the launch
    time is not yet in the status record.
13. **Notices on shown plans.** From a finding naming a version wrong,
    every shown plan that used it shows the "used a figure since
    corrected" notice; a step 2 remade under corrected versions shows "made
    under corrected figures". A plan whose kept Confirm the finding
    withdrew shows the notice too, and, until it is remade, no Confirm.
14. **Remakes.** After a resume, a remake is due for a held result whose
    versions changed and for a noticed shown result. A counted visit starts
    one, "Open my plan" or "Confirm" (FR-014: "an opening that counts as a
    visit"; design-012 observation), and it comes before anything else
    that visit would do (flow 3); never komy's help opening or a link
    preview. A remade step 1 always clears any confirm choice left on the
    plan, so its farmer confirms only by pressing Confirm on the remade
    result. One per press, none while one runs, at most 3 per plan per
    EAT day, through the locked step; remakes count as requested (FR-012)
    and not again in FR-010. A remade step 2 recomputes the house details
    sent to the picture company; if they changed, the old pictures are
    deleted and new ones wanted under the remake rule of the picture pot;
    if not, the old pictures stay and nothing is requested (FR-023).
15. **Table refresh (DEC-037).** komy sends the new price ranges and their
    sources in a Claude app session; the building team prepares the new
    version, its source record and the summary of changed values; the build
    runs every fixture, the case-order test and the 6-month flag test; komy
    approves the exact fingerprint; komy puts the release live. Plans keep
    the versions they used. A replacement after a harm pause is the same
    path.
16. **Stopped attempts.** A text attempt older than 5 minutes is stopped:
    cleared at the next press or by the sweep to its starting state, its
    hold recorded at its most-cost, counted once as not made. A picture
    attempt older than 5 minutes is stopped the same way: marked failed,
    its hold recorded at most-cost and released, never paid twice.
17. **Money-settings change.** A release that changes the Claude model,
    prices or step limits, or the picture model, `complexity`, size,
    quality, price, picture hold or per-plan picture limit,
    runs the re-sizing step before the new web process starts: Claude
    set-asides not yet drawn on are re-sized to the new step 2 most-cost,
    and refused if the total would not fit; the step refuses settings in
    which 3 picture holds exceed the per-plan limit (design-032 F-089);
    open picture set-asides keep their amount, new set-asides take the
    confirmed limit, holds already taken settle as before and new holds use
    the new hold, and a rest left short of a new hold falls under the one
    rule (Q-222) (design-032 F-088); the step records the new
    fingerprint.

```mermaid
sequenceDiagram
  participant F as Farmer's phone
  participant W as web
  participant DB as Platform database
  participant PDB as Planner database
  participant A as Anthropic
  participant K as worker picture loop
  participant O as OpenAI
  F->>W: POST submit
  W->>W: form checks; engine; how much fits; money count
  W->>PDB: claim token (plan "writing")
  W->>DB: lock month row; pause, day count, Claude pot, picture pot
  W->>A: allowed fields, numbers, slot list
  A-->>W: explanations with slots
  W->>W: check
  W->>DB: settle
  W->>PDB: store step 1 with versions
  W-->>F: step 1 page, link, Confirm
  F->>W: POST confirm
  W->>PDB: lock plan row
  W->>DB: lock month row, admit step 2 attempt, commit
  W->>PDB: mark 3 pictures wanted, release plan row
  W->>A: step 2 explanations
  K->>PDB: take wanted pictures
  K->>DB: gate, pause, picture hold
  K->>O: allowed fields only
  O-->>K: picture bytes
  K->>PDB: store picture with key
  K->>DB: settle picture cost
  W->>PDB: wait for pictures, at most 110 s after the press
  W-->>F: step 2 page with pictures, or "being made"
```

```mermaid
stateDiagram-v2
  [*] --> writing: submit claims token
  writing --> [*]: refused, failed or stopped (row deleted, set-asides released)
  writing --> step1: passes, no pause
  writing --> held_step1: passes, pause open at settle
  held_step1 --> step1: first opening after resume, versions unchanged
  held_step1 --> remake_due: resume, a version changed
  remake_due --> writing_remake: counted visit (Open my plan or Confirm)
  writing_remake --> step1: remake passes
  writing_remake --> remake_due: remake fails or stops
  step1 --> step1: Confirm during a harm pause (kept, waits for the resume), or late check fails
  step1 --> confirming: Confirm, no pause, set-asides open or late check passes
  step1 --> confirming: first counted visit after the resume, Confirm kept during a harm pause and not withdrawn by a finding
  step1 --> remake_due: resume, after a finding named a version step 1 used (a Confirm kept during this or an earlier harm pause with step 2 not made is withdrawn, its money held until pause end plus 7 days)
  confirming --> step1: refused (nothing kept), or failed or stopped (set-asides stay kept)
  confirming --> step2: passes, no pause
  confirming --> held_step2: passes, pause open at settle
  held_step2 --> step2: first opening after resume, versions unchanged
  held_step2 --> step1: resume, a version changed (step 2 remake due)
  step1 --> [*]: 30 days after last visit, or Delete
  step2 --> [*]: 30 days after last visit, or Delete
```

The 7-day release is not a state transition: the release time sits on the
plan's ledger entries, so it runs in every state above before a counted
confirmation (step 1, held step 1, remake due, writing a remake, a refused
or failed confirm) and is cleared only by that confirmation (design-011
F-065). A plan's step 1 deletion at 30 days after the last visit also
releases anything still open.

Each picture has its own small state: none (plan has no picture
set-aside), wanted, running, made, failed (with its reason: short,
lasting, content, no answer, oversize, stopped, paused, did not fit,
over budget);
"wanted" is set only by a step 2
admission, a counted visit's retry, a remade step 2 with changed house
details, or the picture loop's minute check (a lost "wanted" write, and
"over budget" pictures once room returns, Q-217; flow 11).

## Failure, retry, idempotency and consistency
| Flow | Failure | Behaviour |
| --- | --- | --- |
| Submit | Repeat tap, refresh, lost reply | Token hash unique; the claim comes before money; the second request touches nothing |
| Submit | Unreadable or missing answer | FR-009 lines; one count; nothing stored or sent |
| Submit | Table gap for these answers | Neutral "not planned" message; no plan row; counted and alerted as a table error |
| Submit | Case order fails for this plan | Plan shown; no-figure line in place of the payback line; counted and alerted (ADR-017 (10)) |
| Any Claude request | Short failure (FR-012's list) | One retry if 25 seconds remain; then busy; counts toward (b) |
| Any Claude request | Any other refusal | No retry; busy; alert (c) at once per form |
| Any Claude request | Check withholds | Busy; counted withheld; alert (a) by share |
| Picture request | No answer within 150 s | Picture failed; its hold recorded (estimated); retried only at a counted visit, under the one rule if the rest is short (Q-222) |
| Picture request | HTTP 429 with retry advice, 500, 502, 503, 504 | Picture failed; nothing recorded unless the answer's `usage` shows a charge, which is recorded as its real cost and settled like any picture, under the one rule if the rest falls short (FR-025's assumption; "Money rules", "Unknown cost"; design-034 F-093); counted not made; retried only at a counted visit |
| Picture request | 401, 403, billing or quota refusal, usage limit, unknown status | Picture failed; nothing recorded unless the answer's `usage` shows a charge, which is recorded as its real cost and settled like any picture, under the one rule if the rest falls short (FR-025's assumption; "Money rules", "Unknown cost"; design-034 F-093); alert to komy at once per form, then at most once in 6 hours; no further picture admissions for 15 minutes so a lasting refusal is not hammered |
| Picture request | Content refusal | Picture failed; nothing recorded unless the answer's `usage` shows a charge, which is recorded as its real cost and settled like any picture, under the one rule if the rest falls short (FR-025's assumption; "Money rules", "Unknown cost"; design-034 F-093); counted separately; no alert unless more than 1 in 4 pictures in a day |
| Picture request | Bytes not an image of the requested format, or over 2 MB | Picture discarded; counted not made; cost recorded as billed (from `usage`) and settled like any picture, under the one rule if the rest falls short |
| Picture request | Plan deleted or attempt cleared while it runs | Settle records the cost; the picture is never stored |
| Picture answer | Real cost by `usage` above the hold, or a picture with no readable `usage` (pass 033) | Real cost recorded, excess from the set-aside rest then free room, any remainder an overrun recorded with an alert "picture budget passed" (Q-216); alert "picture cost above most-cost" when above the money-settings most-cost; with no `usage`, picture stored, hold recorded as an estimated cost, alert "picture usage missing" at once, then at most once in 6 hours ("Money rules") |
| Picture loop | Thread dies | The job-list entry restarts it within a minute; stopped picture attempts cleared after 5 minutes |
| Picture admission | Gate not *allowed* or *stand-in*, harm pause open, the picture hold not fitting the set-aside's rest, or recorded plus open picture amounts over the budget (pass 034) | Picture failed at once with its reason ("stopped", "paused", "did not fit", "over budget"); no hold, nothing recorded; a waiting Confirm request lays out its page at once with the fixed line; "stopped" retried at a counted visit only once the gate allows, "paused" only after the resume (design-011 F-064); "did not fit" releases the rest and is retried from free room under the one rule (Q-222); "over budget" made automatically once back within the budget (Q-217) ("Money rules") |
| Picture loop | Loop thread hangs (alive, no heartbeat) | The loop thread never makes or waits on a call, so a slow call never stops its heartbeat (design-011 F-067). A hung thread cannot be restarted or killed: after 2 minutes without a heartbeat the job entry starts a replacement loop generation, and the hung loop exits if it wakes; call threads it started run on, and a picture returned within 5 minutes of its start is stored and settled as usual; an attempt still running at 5 minutes is stopped (failed, hold at most-cost, a later return never stored or paid twice) and its call lease expires with it; if no heartbeat comes for 10 minutes, alert "picture loop stalled" and komy restarts the worker, same day (RISK-213), which frees every lease of the earlier start |
| Picture call leases | A hung call or killed worker keeps a slot | Leases expire after 5 minutes with the stopped-attempt rule and are freed on worker start |
| Confirm | "Wanted" write lost after the admission committed | Plan has a picture set-aside and no picture rows: the loop's minute check and the next counted visit mark its 3 pictures wanted |
| Worker | Process down | Step 2 shows "being made" then the failed-picture line at the next visit after 5 minutes; heartbeat alert after 3 hours for the sweep |
| Status record | Deadline passes during a running picture | The admission already passed; that picture finishes; no new admission after the deadline |
| Locked step | Many requests, a harm report, a rate change at once | One month-row lock serialises every admission and writer of both pots |
| Any attempt | Process dies after its running attempt is set | Stopped after 5 minutes; cleared at the next press or by the sweep; hold recorded at most-cost |
| Delete | During a running request or picture | Plan and pictures gone at once; set-asides released; late results discarded |
| 7-day release | Release time passes while the farmer is pressing Confirm | One month-row lock orders them: the locked step releases due entries first, so a press after the release time is a late confirmation (its room checks), a press before it keeps the entries; no press is ever both |
| 7-day release | Sweep missed (worker down) | Due entries are still released at the next locked step of any request, so no room check counts them; komy's page shows the next release time; the sweep heartbeat alerts after 3 hours |
| Confirm kept | Plan-row write of the kept time lost after the platform commit | The ledger keeps the entries kept (source of truth); the plan shows step 1 and the next press finds them kept and continues as a confirmation; the hourly tidy-up copies the kept time back |
| Resume | Ending the pause fails after the held marks were read | The held marks and the pause end are one platform transaction: either both happen or neither; the hourly retry repeats it |
| Finding step | Stops after marking some plans' kept entries (Confirms kept during any harm pause, step 2 not made), before clearing their confirm choices | The marks are in the platform database first, so no kept plan of a named version can draw on its money as a confirmation; the hourly retry finishes the plan-row writes; the pause cannot end until it has finished; a remade step 1 clears any confirm choice still left (Q-174) |
| Kept and noticed | First counted visit after the resume to a plan whose Confirm, kept during this or an earlier harm pause with step 2 not made, the finding withdrew | The step 1 is remade first; no step 2 is made from the old step 1; the farmer sees the remade step 1 and must press Confirm again; his set-asides are released at pause end + 7 days unless he has confirmed (design-012 F-069, design-013 F-071) |
| Kept in one pause, noticed in the next | A Confirm kept in harm pause 1, no visit after resume 1, then a finding in pause 2 names its version | The finding step's scope is "kept during a harm pause and step 2 not made", so the plan is marked and withdrawn like one kept in pause 2; its money goes at pause-2 end + 7 days unless reconfirmed, whatever the visits (design-013 F-071) |
| Launch time | Status record value in another form, or differing from a database's | Startup refuses the switch, names the refusal and shows the database value on komy's page; recovery is a corrected release, same day (ADR-014, design-011 F-068) |
| Platform database | Restored | Restore runbook planner steps ("Rollback"); the launch time and first real sending time come back from the planner database's launch record or the status record, never a new later time (ADR-014) |
| Planner database | Lost | Recreated empty the same day; set-asides of lost plans released within about 3 hours after recreation; pictures lost with their plans |
| Month row | First request of a month races | Unique key; the loser re-reads |
| Exchange rate | Unset | No plan starts; busy; daily alert |
| Alert email (pass 039) | Mail server silent at a step, or refusing | The send gives up after 10 seconds of silence at that step (ADR-025) and raises an error the caller already handles: the farmer's page is the one it would be without the alert, a job is recorded failed and retried at its next slot; the alert's text message is not queued, because the alert function sends the email first; a planner alert sent inside a farmer's request leaves no alert record, and its web worker skips that kind for 15 minutes and while one send of it is running in that worker (twice site-wide per 15 minutes with 2 workers; pass 041), so the first occurrence after the hold sends it again and repeated submits do not each wait (ADR-025 (2a), RISK-229) |
| Production start (pass 039) | Claude key, Claude model setting or trusted front-door setting empty or unset | Startup refuses the switch: the planner stays closed, the rest of the platform and the planner's deletion keep running, and komy's page names the refusal and the setting's name, never a value (ADR-014); recovery is setting the value and restarting, no release needed (RISK-230) |

Consistency model: two databases, no cross-database transaction. Money,
the harm pause, the day count and both pots are decided in the platform
database under one lock. Each step claims the plan row first, money second,
writes the result last and only if its attempt is still the plan's. Where
one step touches both databases (a step 2 admission and its pictures, a
Confirm kept during a pause, a late confirmation), the platform commit
comes first, under the plan-row lock, and a lost planner write is repaired
on the safe side (flow 4). Release times, kept and held marks live on the
ledger entries in the platform database, so every money release is
decided in one database under the one lock. A
picture is stored only if its plan exists and its picture attempt is
current. Windows of inconsistency (money kept for a plan that is gone; a
picture attempt left running) are repaired by the hourly sweep on the safe
side. A farmer never sees a result or picture that must not be shown.

Refusal classes for Claude are FR-012's, unchanged (short list exactly;
everything else lasting, alert (c)). Picture refusals never feed alerts (a)
to (c): they have their own alerts above.

## Observability
| Signal | Tied to | Owner | Alert |
| --- | --- | --- | --- |
| Daily and monthly outcome counts (requested, withheld, not made, remakes, turned away by reason, invalid inputs, step 2 plans) | FR-010, FR-012, FR-014, FR-018, OUTCOME-001 | komy | (a), (b) by share; (c) at once |
| Picture counts: requested, made, not made by reason (short, lasting, content, oversize, no answer), stopped plans started | FR-023, NFR-002, RISK-216 | komy | Lasting refusal at once; content refusals over 1 in 4 a day; loop stalled |
| Claude pot: recorded, open holds and set-asides at the rate, split into unconfirmed, kept and held until resume; the next release time; late confirmations passed and turned away | FR-008, NFR-005, RISK-006 | komy | Monthly summary; warning when a rate change leaves open amounts over the cap |
| Picture pot: recorded, open, budget; open picture set-asides (unconfirmed, kept, held until resume, confirmed-with-missing); the next release time; late confirmations with and without pictures; budget passes (amount, time) and "over budget" pictures waiting; the KES picture hold and per-plan limit | FR-025, NFR-007, RISK-020 | komy | Warning on the page when free room is under KES 1,000 (50 starts), and when a rate leaves the hold below its dollar figure; alert "picture budget passed" (Q-216) |
| Pause days: for each pot, the days in the last 7 on which it paused new plans, and whether by set-asides or by recorded cost | FR-008, FR-025, RISK-006, RISK-020 | komy | Warning at 3 or more of 7 days: a pot filled again each time room comes back (design-011 F-063); runbook response in "Operational ownership" |
| 7-day releases: set-asides released by the locked step and by the sweep, and the latest lateness past a release time | NFR-005, NFR-007 | building team | None; reviewed against 1 hour |
| Gate state and deadline; launch time; first real sending time; status record fingerprint | BR-012, LP-P8, RISK-017, RISK-222 | komy as data-owner | 7 days before the deadline; when a stop begins; when the status record is malformed; daily while the launch time is not in the status record |
| Table records: loaded versions, approvals, oldest price month | FR-017, FR-020, LP-P9 | komy | 30 days before any loaded price passes 6 months (a reminder to refresh) |
| Case-order failures and table gaps at run time | RISK-219, RISK-220 | komy; building team | At once, at most once a day |
| Sweep runs (deleted, cleared, released) | NFR-003, FR-006 | building team; komy | Heartbeat after 3 hours |
| Picture size histogram, no plan id | NFR-001 | building team | None; reviewed against 300 KB |
| NFR-002 picture measure: for each first step 2 page after a Confirm press, the time from press to page sent and whether all its pictures were on it (any picture being made or failed is a miss); plans marked "no pictures" left out; no plan id | NFR-002 | building team | None; reviewed against 95 per cent within 120 s |
| Plan time (submit to page) histogram, step 1 submits cut to the birds that fit included (Q-182) | NFR-002 | building team | None |
| NFR-006 set result | NFR-006 | risk-owner | Fails the build |
| Journal oldest-entry age | BR-005 | komy | I-001's daily job |

No signal holds an input, plan text, token, picture key or address.

## Capacity
Target 20 step 2 plans a month within 3 months (OUTCOME-001); no demand
baseline (A-002). Upper bound from FR-018: 60 new step 1 plans a day, about
1,800 a month.

- **Claude cost (estimate; SPIKE-011 replaces it).** With the planner
  writing every number (DEC-045) Claude writes shorter explanations. At
  about USD 2 per million word-pieces read and USD 10 written (SRC-038,
  Sonnet-class) and about KES 130 a dollar (designer assumption; komy's
  rate replaces it): step 1 about 4,000 read and 1,500 written, USD 0.023
  (KES 3); step 2 about 8,000 read and 3,000 written, USD 0.046 (KES 6).
  Most-costs at the step limits (step 1: 6,000 read, 2,500 written; step 2:
  10,000 read, 5,000 written): USD 0.037 (KES 5) and USD 0.07 (KES 9).
  Waiting plans hold KES 9 each, for at most 7 days and 1 hour unless
  confirmed (Q-172). At the full daily limit with nothing confirmed, at
  most about 7 days of starts (about 420 plans) are waiting at once,
  holding about KES 3,800, and the month records about KES 5,400, so
  set-asides alone no longer pause new plans (RISK-006 names what misuse
  can still do); a Claude pause now comes only from recorded cost, which
  at the estimate would need about 1,800 confirmed plans in a month (about
  KES 16,200), so it is unlikely before SPIKE-011 changes the figures; at
  the target, under KES 300 is held.
- **VER-039 test cost (DEC-042, designer estimate).** At the most-costs
  above (KES 5 a step 1 request, KES 9 a step 2 request), a few dozen
  fixtures in two languages make one full run at most about KES 1,200;
  perhaps five runs before launch, under about KES 6,000 in total (the
  tester's fixture list and SPIKE-011 replace the estimate). It is on
  komy's Anthropic bill in the separate test workspace, stopped by that
  workspace's spend limit of about USD 20 (about KES 2,600 at KES 130),
  and is not counted in the Claude pot, which lives in production and
  counts live use.
- **Picture cost (SRC-066, SRC-067; DEC-046).** gpt-image-2.6-flare,
  medium, `complexity` medium, 1536 by 1024, at the same Standard token
  prices as gpt-image-2: USD 30 per million picture output tokens, USD 5
  per million text input tokens (SRC-067 Q5). The 2.6 models have no
  Batch tier, so SRC-065 Q2's USD 15 cannot lower the cost: plan on USD
  30. Flare's tokens per picture are not measured; until SPIKE-012 reads
  them from `usage`, these figures keep gpt-image-2's measured 1,372
  image output tokens and about 150 input tokens per picture (SRC-066),
  about USD 0.041. Most-cost per picture at the money settings: USD 0.043
  (KES 5.6); three pictures KES 16.8, inside the KES 20 per-plan limit up
  to a rate of about KES 155 a dollar (RISK-217). At KES 130 a dollar,
  three pictures stay inside KES 20 only while a medium picture uses at
  most about 1,650 picture output tokens; above that the sponsor looks
  again at the per-plan limit and the KES 10,000 budget (DEC-041), or
  quality, size or `complexity` is lowered. SPIKE-012's measured tokens
  replace these figures: the most-cost becomes the picture hold, its
  highest measured cost plus 10 per cent, a ceiling for admission only,
  since no request field caps a picture's tokens, which komy confirms with
  the per-plan limit, raised if needed so 3 holds fit (Q-219, Q-220;
  "Money rules", pass 034); with that margin three pictures fit KES 20 at
  KES 130 a dollar while the highest measured picture uses at most about
  1,500 picture output tokens. At the target, about KES 340 a month.
- **Picture pot (design-010 F-056, design-011 F-063, requirements v026).**
  KES 10,000 / KES 20 = 500 open picture set-asides (DEC-041 Option C).
  Plans confirmed with all pictures release their rest at once; a plan not
  confirmed within 7 days has its KES 20 released at the next locked step
  after its release time (and by the sweep within the hour), however often
  it is opened. Under the daily limit of 60, any 7 days hold at most about
  420 starts in steady use, and about 480 if starts are bunched at the
  ends of the window (parts of 8 calendar days), KES 8,400 to 9,600 of
  set-asides. So unconfirmed starts alone, including a script running at
  the full daily limit, cannot fill the pot: the daily limit turns people
  away first, as it does for the Claude cap. In ordinary use (the target
  is 20 step 2 plans a month) less than KES 1,000 is ever open. The pot
  can pause new plans only (a) by recorded cost, at about 595 plans' worth
  of pictures made in a month at KES 16.8 a plan, until the month end;
  (b) when a script at the full limit coincides with pictures already
  made that month for about 24 plans (starts bunched at the two ends of
  the 7-day window: 480 set-asides, KES 400 of room) to about 95 plans
  (steady starts: 420 set-asides, KES 1,600 of room), so at about the
  target volume a script timing its starts across the EAT day change can
  briefly pause new plans, text included, each such pause lasting at most
  about 7 days from its oldest open set-aside (RISK-020, design-012
  F-070); or (c) after a harm pause, when kept presses never drawn on (about
  KES 8,400 to 9,600 at most, held until those plans are deleted, at most about a
  month after the pause ends) and that month's made pictures together
  pass the budget (RISK-226). Recovery and response: the
  7-day releases themselves; the free-room and pause-days warnings on
  komy's page; komy raising the budget or lowering the per-plan limit by
  a small release (a sponsor choice under DEC-041), or switching the
  planner off during a clear attack (ADR-014). The free-room warning is at
  KES 1,000 (50 starts). Worst picture month: KES 10,000; OpenAI's project
  usage limit (the backstop) is set at about KES 12,500 at komy's rate.
- **Time (NFR-002).** Step 1 and step 2 texts: 90-second budget each,
  95 per cent within 60 seconds to be confirmed by SPIKE-011; the timed
  step 1 submits include submits cut to the birds that fit (Q-182), which
  add only in-process arithmetic before the same single request. Pictures:
  the loop picks up within 3 seconds; a plan's 3 pictures run at once,
  about 33 seconds each (SRC-066, gpt-image-2; flare's time is measured by
  SPIKE-012; up to 78 s at high quality, not used),
  so all three are usually stored about 40 seconds after confirm, about
  when step 2's text (30 to 60 seconds) is done; the Confirm request waits
  up to 110 seconds after the press for any still running, so the page
  usually arrives with all pictures within 120 seconds (ADR-020 (5)); at
  most 3 picture calls run site-wide, so a second plan confirming at the
  same moment waits about 35 seconds more, still inside the wait. A waiting
  Confirm keeps one of the 4 planner slots: at the target volume that is
  rarely more than one at a time.
- **Storage.** Planner database: a plan row with inputs, outputs, two texts
  and a held text under 120 KB; pictures at most 300 KB each target, 2 MB
  accepted. At 1,800 live plans with 3 pictures of 300 KB: about 1.8 GB;
  at the target: about 25 MB. Platform database: one cost row per Claude
  request and per picture, one ledger row per open amount, counters; under
  60,000 rows a year, kept 3 years (Q-083 a).
- **Worker.** The picture loop adds one thread and at most 3 outside calls
  to the existing worker; the job list keeps running in the main thread.
- **Scaling triggers.** Step 2 picture time over 120 s for more than 1 plan
  in 20; the picture pot pausing new plans on 3 days in any 7; the Claude
  pot pausing at all; the overall limit reached on 3 days in
  a month: revisit the per-plan limit, the budget, the model or DEC-032.

## Rollout
Slices are the slicer's at Gate 5; this is the order the design needs,
each releasable alone on the test copies with made-up data and both
stand-ins, production switch off (DEC-016).
0. **Spikes:** SPIKE-010 (drawing sample shown to komy), SPIKE-011 (Claude
   step 2 time and cost; needs komy's Anthropic organization), SPIKE-012
   (picture size, format, Swahili labels; spike key, made-up fixtures).
1. **New form and engine:** retire the refusal machinery (ADR-018), the new
   form and checks (ADR-016), the engine for three types, several houses,
   how-much-fits and the same-share cut (ADR-024), made-up tables in the
   new record format (ADR-003); existing plans on test copies are deleted
   by the release (they hold the old answer shape).
2. **Money count and step 1:** the money count with every fixture of the
   requirements and VER-214, the case-order test, the step 1 layout with
   fixed lines and slots, the check's new slots and phrase lists, the
   Claude pot (DEC-017 ledger, not yet built) with release times on its
   set-asides, the 7-day release and the late confirmation's checks, and
   the shared pause and late-confirmer messages.
3. **Step 2 and drawing:** confirm, step 2 layout, comparison, roadmap,
   rights and delete, the site plan and 3D-style views.
4. **Pictures:** picture stand-in, picture job, picture pot with its
   7-day release and the late confirmation judged once, picture
   addresses, status record and gate with its test seam, the inventory
   check's exception and interim states.
5. **Harm pause and remakes**, with pictures, the Confirm kept during a
   pause and the held step 1 result's release at pause end plus 7 days.
6. **Launch readiness:** real tables with source records and approval,
   the wording list, translator and lawyer texts, the NFR-006 set, the
   production host (SPIKE-006), LP-P10 read-through material, OpenAI and
   Anthropic accounts and backstops; then **the VER-039 run** on a closed
   test copy with a per-run test key (DEC-042 Option A, "Deployment"
   Keys), once the check, its allow-list, the AI instructions and the slot
   list are those of the launch release, and again after any later
   pre-launch change to them; komy creates and deletes the key each time
   (VER-205), reads the report and records, dated, that he has seen it
   (LP-P5, recorded under VER-028).
Launch: after VER-028 records LP-P3 to LP-P10, komy turns the switch on;
production records the launch time in both databases, which starts the
picture deadline. Within 7 days of launch, a small release copies the
launch time (and the first real sending time, if it has happened) into
the status record (ADR-021 (2)).

## Order of edits to shared files
ADR-015's file-by-file rules (merged at the base) stand. This rework adds,
as added lines only:

| File | I-002's change |
| --- | --- |
| `apps/core/jobs.py` | One job-list entry, `planner_pictures` (every minute), which keeps the picture loop alive (ADR-020); the existing `planner_sweep` entry stays |
| `apps/ops/inventory.py` | The exception field and "allowed by exception" (DEC-010, ADR-010) and the interim state "allowed by accepted risk until <deadline>" read from the status record (DEC-038, ADR-021); needs the sponsor's allowance in the packet (CON-001) |
| `config/settings/base.py` | (1) Settings names for the picture key and the picture stand-in switch, with defaults needing no value in the build. (2) (pass 039, ADR-025, Q-228) One added settings line giving Django's SMTP mail sender a time limit of 10 seconds (`EMAIL_TIMEOUT`), with at most one added comment line, placed at the end of the file after every line it then holds, I-002's own picture-key and stand-in lines (1) included (they are already the file's last lines at c95909a), making the mail line the file's new last line, so the kept test `tests/test_planner_task048_inventory.py::test_ac6_the_two_shared_files_only_add_lines_to_their_base` (the file must start with its Base-sha text) and `tests/test_log_limits_deploy.py` (it reads `LOGGING` from this file) pass unchanged. Why this file: the hang is in the platform's alert function `apps/core/alerts.py`, which calls Django's `send_mail` with no time limit (read at c95909a), and the only places to bound it are this setting or a change to existing lines of that function; the setting is an added line in a file I-002 already changes, while `apps/core/alerts.py` would need existing lines changed, which ADR-015 does not allow, so `apps/core/alerts.py` stays unchanged. It changes I-001's mail too (the daily refused-attempt list, the weekly digest and every platform alert give up after 10 silent seconds instead of waiting without end), so the packet names the sponsor's allowance (CON-001 "unless a later packet explicitly allows"). No other `config/` file changes: `production.py`, `hosted_staging.py` and the test settings inherit or override it as they do today, and the three new refusals of ADR-014 need no shared file: the checks read the Claude key and model exactly where the real Claude path reads them, in the planner's own code, with no line in any settings file (the kept test `tests/test_planner_client.py::test_ac4_no_covered_model_is_configured_in_any_settings_module` forbids `PLANNER_MODEL` there) |
| Planner tests at the base | Removed or changed only as named in a packet with the sponsor's allowance (DEC-025, ADR-018); kept privacy tests stay byte-identical except the one `"<svg" in opened` assertion in `tests/test_planner_link.py` (readiness-030 F-097, VER-219) |
| `docs/runbooks/restore.md` | The planner's restore steps of "Rollback", as one added block of I-002's own lines inside the runbook's "## Restore" list, after step 4 and before step 5 (which starts the worker and the web process), its first line turning the planner switch off or confirming it off (design-022 F-075), placed and ordered as "Rollback" states; no existing or I-001 line removed, changed or moved (Q-088 A, Q-175, ADR-018) |
| `deploy/server/Caddyfile` (T-084, ADR-005 "Front door") | Exactly these added lines inside the global options block, directly after the `{$CADDY_GLOBAL}` line, with at most one added comment line above them: `log default {`, `exclude http.log.error http.handlers`, `}` (tab-indented as the file is). No other line added, changed, removed or moved; `git diff <Base-sha>` of the file shows added lines only |
| `tests/test_log_limits_deploy.py` (I-001 TASK-011's test) | Only the `"deploy/server/Caddyfile": "<sha256>"` value in `BASE_SHA256` changes, to the digest of the changed Caddyfile; every other line, including `test_no_access_log_or_client_address_field_in_the_five_places`, stays byte-identical and still passes (the added text contains none of its banned words: `log default {` does not match its `log {` pattern). Needs the sponsor's allowance in the packet (CON-001) |

No template, style, URL or deploy file outside the planner changes, except
the Caddyfile lines above; `compose.yaml` (its `caddy:2` image tag
included), `setup.sh`, `update.sh` and `host/` stay unchanged.

## Front-door logs (T-084)
**Finding (execution, T-084 open question 4; local reproduction in
`evidence/I002-TASK-032/guide.md` K39 to K41, markers M12 and M13).** With
the web process stopped (every deploy, restart and the TASK-054 AC4
restarts), Caddy cannot pass a request on and writes one error line per
request to its container journal holding the full request URI (plan-link
token, picture key) and the client address. Kept 5 days in the journal, so
the address is within BR-005's 7 days, but the link is not allowed at all
(BR-005, RISK-201).

**Source check (Caddy source from the Go module proxy, `caddy:2` resolving
to v2.11.9 of 2026-11-04 at this pass; compared with v2.4.6; research
content treated as untrusted, claims read from code).** `compose.yaml`
pins only `caddy:2`, so the running 2.x on the copy is whatever was pulled
at setup; it is read and recorded in the test. (1) A handler error
(upstream dial refused or name not found) is logged by the logger
`http.log.error` with a `request` object holding `remote_ip`,
`client_ip`, `uri` and headers, at ERROR for status 500 or more when no
`handle_errors` route exists (`modules/caddyhttp/server.go`,
`ServeHTTP`; `marshalers.go`). (2) When a `handle_errors` route answers,
v2.11.9 lowers that line to DEBUG (not written at the default INFO level),
but v2.4.6 still writes it at ERROR: the effect depends on the version.
(3) `reverse_proxy` writes a WARN line "aborting with incomplete
response" with the same `request` object when the upstream dies
mid-answer (`reverseproxy.go`), under `http.handlers.reverse_proxy`. (4)
Every log call that carries the request object sits under `http.log.error`
or `http.handlers.*` in v2.11.9. (5) The global `log [default] { exclude
<namespaces> }` option exists in both versions; exclusion is by name
prefix, so `http.handlers` covers every handler's logger; certificate
lines (`tls.*`) and the server's own start lines stay. (6) No access log
is written without a `log` directive in the site block (unchanged; I-001
TASK-011's test bans one).

**Alternatives compared (governing decision DEC-008, through ADR-005;
drivers BR-005, NFR-004, CON-001, RISK-201, I-001's 7-day address rule).**

| Option | Covers | Hosted copy and production | How a test proves it | Cons | Exit cost |
| --- | --- | --- | --- | --- | --- |
| A. Exclude `http.log.error` and `http.handlers` from the default log (recommended) | (1) and (3), every 2.x checked; address and URI both gone | Same Caddyfile on the copy; production's front door must meet the same rule (SPIKE-006) | Local compose run with the web stopped: marker requests, 0 matches in Caddy's output, and the same run without the block finds the markers; `caddy adapt` shows the exclusion; hosted K39 to K41 then expect 0 | The front door no longer records failed requests; an outage shows instead in `docker compose ps` and the web journal | Remove 3 lines; minutes |
| B. Static answer (`handle_errors` with a fixed page) | (1) only, and only on versions that lower handled errors to DEBUG (not v2.4.6); not (3) | As A; visitors and platform pages see a fixed page instead of an empty 502 (a visible platform change) | As A, plus the version recorded | Version-dependent; mid-answer aborts still leak; new wording for both languages and the platform | Remove the block; minutes |
| C. Filter encoder deleting `request>uri`, `request>remote_ip`, `request>client_ip` and headers | (1) and (3) while the field names hold | As A | As A | Needs the words `remote_ip` and `client_ip` in the Caddyfile, which I-001's test bans, so a second I-001 test line changes; must also re-choose the log format | Remove the block and restore the test line |
| D. Drop all front-door output (`exclude http` or a discard writer) | Everything under `http` | As A | As A | Loses TLS handshake and server lines too; more than needed | Minutes |
| Status quo with an accepted risk | Nothing | Links leak at every restart on the copy and in production | n/a | Breaks BR-005's "logs never keep the link", a requirement, which a risk acceptance cannot waive; komy already chose to fix (2026-12-25) | n/a |

Recommendation: A (confidence high for v2.4.6 to v2.11.9; medium for
later 2.x, which the test re-checks). A later `caddy:2` that adds a
request-carrying line outside the two names is caught only by VER-201's
repeats; that stays in RISK-201's residual. Pinning the image tag would
narrow it but changes `compose.yaml`, which this small change leaves
alone (reversible later).

## Change-control T-084
Addressed: execution finding T-084 open question 4 (AC2 of TASK-054 and
VER-201 could not pass while the front door logged stopped-web requests).
Changed: ADR-005 (front door), "Front-door logs (T-084)", "Order of edits
to shared files" (two rows), SPIKE-005 and SPIKE-006 rows; in `05` the
Logs row, RISK-201 treatment and VER-201. For the slicer: the delivery map
and packet need one building task for the Caddyfile and test-line change,
merged and deployed before TASK-032 and TASK-054's sitting, and
`deploy/server/Caddyfile` plus the one test line become allowed shared
paths with exactly the change above; the guide's K39 to K41 then expect 0
matches.

## Change-control Q-228
Addressed: komy's answer to Q-228 (delivery draft v021 question 2;
MANIFEST.md gate 4 reopen of 2026-12-30T00:04:45Z, receipt
user-turn:2026-12-30/Build them in now), carrying T-088's lead carry (an
alert email that hangs holds the farmer's request; TASK-057's front-door
alerts too), T-088's lead reading of FR-012 (a missing key or model on
the real path ends every plan as "no answer" with no alert (c)) and
T-087's production front-door note (unset, every visitor shares the front
door's own count of 5).
Changed: ADR-014 (three production refusals), new ADR-025 (mail time
limit, request-path planner alerts whole or nothing), the alerts row,
"Startup checks in production" and "Mail time limit" in "Deployment",
two failure rows, one "Order of edits to shared files" row, one
delegated line; in `05` two failure-mode rows, RISK-229, RISK-230,
VER-204 and VER-221.
Read at c95909a (read-only): `apps/core/alerts.py` records the alert,
calls Django's `send_mail` with no time limit, then only queues the text
message (the worker sends it), so only the email can hold a request; no
`config/settings/*.py` sets `EMAIL_TIMEOUT`, and production's mail
sender defaults to SMTP; `apps/planner/claude_alerts.py` already sends
alert (c) whole or nothing, `apps/planner/address_limit.py` sends the two
front-door alerts outside a transaction (a failed send leaves a record
that holds the next try back 24 hours), and `apps/planner/views.py` calls
it before `_make_plan` takes one of the 4 planner slots, so those two
alerts are sent outside the admission limit (pass 040, design-037 F-094);
production's mail sender is read from `NAKURU_EMAIL_BACKEND` in
`config/settings/production.py`, SMTP when unset; `PLANNER_AI_CREDENTIAL` and
`PLANNER_MODEL` are read by `apps/planner/client.py` and set in no
settings file; the front-door setting is `NAKURU_PLANNER_FRONT_DOOR`
(settings name `PLANNER_FRONT_DOOR`); the platform's job runner and every
planner request-path caller already catch an error from the alert
function.
Why 10 seconds: the Claude budget is 90 seconds inside the web process's
120-second timeout (DEC-012), so a request whose Claude call used its
whole budget and then meets a silent mail server still ends by about 100
seconds; a working mail server answers each step in well under a second.
The limit bounds each wait, not the whole send: a server that answers
every step just inside 10 seconds could hold a request longer (named in
RISK-229).
Repeated faults (pass 040, design-037 F-094): whole or nothing alone would
let a lasting trigger (a front door that stops forwarding the address, or
whose name does not resolve, which can pass startup, RISK-230; or a lasting
Claude refusal) send the alert on every submit while mail is silent, each
submit waiting at least 10 seconds, and the front-door ones outside the
admission limit. ADR-025 (2a) bounds this in each web worker (each of
the 2 gunicorn workers has its own memory, so the rules are per worker;
pass 041, design-038 F-097): one send of a kind at a time (others skip
it at once) and a 15-minute hold of that kind after a failed send. While
mail is silent, each worker then has at most 2 threads outside admission
waiting on mail at any moment and each front-door kind at most once in
15 minutes; site-wide that is at most 4 threads outside admission and
each front-door kind at most twice in 15 minutes. Alert (c) runs one at
a time across the site (its site-wide try-lock) and is tried at most
twice in 15 minutes site-wide, each try holding one of the 4 planner
slots. With 8 threads per worker (`GUNICORN_CMD_ARGS="--threads 8
--timeout 120"`, see "Web process" in "Deployment"), the worst case is
the 4 planner slots and 2 mail waits in one worker, 6 of its 8 threads,
so both workers keep threads for other pages; site-wide at most 8 of 16
threads wait. The claim rests on that thread count. Why 15 minutes:
short enough that an alert reaches komy soon after the mail server
recovers, long enough that the site's waits on a silent server are a few
per hour, not one per submit. VER-221 sends repeated submits against the
silent server on a server with production's 2 workers and 8 threads,
also while VER-202's 4 planner requests are held, and measures platform
pages with VER-202's 2-second bound; its launch inspection records
production's worker and thread values.
Shared files: `config/settings/base.py` only, one added line at the end
(why not `apps/core/alerts.py`: see "Order of edits to shared files");
no other `config/` file, no `deploy/` file, no runbook. The ADR-014
refusals and the whole-or-nothing rule are planner-only code.
For the slicer: SLICE-015 (or an earlier slice) builds ADR-025 and the
three refusals with VER-204's added cases and VER-221; its packet names
`config/settings/base.py` with exactly the line above as an allowed
shared path with the sponsor's allowance (CON-001, ADR-015), so SLICE-015's
"no shared file is edited" lines for ADR-015, RISK-207 and RISK-203 change;
SLICE-016's guided checks of the key and model settings and of the mail
time limit's value are then covered by these (the slicer's to record),
except one step that stays in SLICE-016 (pass 040, design-037 F-096):
VER-221's launch inspection that production's environment leaves
`NAKURU_EMAIL_BACKEND` unset or set to Django's SMTP sender (or, if not,
shows the named sender's own limit of at most 10 seconds), done by the
tester with komy as architect before the switch is first turned on, and
in the same step (pass 041, design-038 F-097) the record of production's
web worker count and `GUNICORN_CMD_ARGS` thread and timeout numbers;
VER-203's production front-door re-check (the value right, not only
present) also stays in SLICE-016. The production environment must hold the front-door value
before the switch can turn on (TASK-060 set it on the hosted test copy).

## Rollback
Code: redeploy the previous image; the switch off hides the planner at once
without a release. Schema: additive migrations; a picture table dropped
loses pictures only. Planner database: dropping it loses live plans and
pictures (RISK-014). A release that removed the refusal machinery is not
rolled back on its own: rolling back to v009's form brings back refusals
komy no longer wants; roll forward instead. Pictures can be switched off
without a release by clearing the OpenAI key from production's environment:
the gate then says *no key* (ADR-021 (4)), never *stand-in*: no picture
request is made, new plans set aside nothing for pictures and are marked
"no pictures", step 2 shows the fixed "use the measured drawing" line, and
the stand-in picture never appears. Plans that already hold a picture
set-aside keep it, and their missing pictures are retried at counted
visits once the key is set again. Time to roll back code: under 1 hour, by
komy, guided.

After a platform database restore, the restore runbook's planner steps run
in order: (1) turn the switch off, or confirm it is off, before the
worker and the web process are started again, and keep it off (design-022
F-075); (2) reconcile both pots' set-asides with
the live plans from the release facts each plan row holds (first start,
kept time, held mark and its date): re-create a missing entry for a plan
that is kept, held, or still inside its release time; give a restored
entry the plan's kept or held state if the restore point lost it; release
an entry whose plan's release time has passed and which the plan does not
show as kept; and clear every running text and picture attempt; (3) komy reads Anthropic's and OpenAI's
usage pages for every UTC day from the restore point's day and enters each
in full as a "restore correction" cost entry in its pot (the safe side);
(4) set the day's overall count to 60 when the restore point is today; (5)
komy re-records any harm report, finding, rate change made since; (6)
check on komy's page that the launch time and first real sending time
shown equal his launch record: production copies them back from the
planner database's launch record or the status record and never writes a
new later time (ADR-014); if both databases and the status record have
lost the launch time, the switch stays off and the lead is told before
anything else (RISK-222); (7) komy turns the switch on.

**Where these steps are written (Q-088 A, Q-175 "Housekeeping").** Steps
(1) to (7) go into the platform's shared restore runbook,
`docs/runbooks/restore.md`, which I-001 also changes: I-001 ADR-012 adds
its reader hold (switched on in the runbook's shell step, before the web
process starts) and its re-application steps. The design states the order
here, so no packet decides it by its own reading of ADR-015:
- **Lines.** I-002 adds one block of its own lines, headed as the
  planner's steps, and removes, changes or moves no existing line and no
  I-001 line. `git diff <Base-sha>` of the file shows added lines only,
  all inside that one block.
- **Place in the file (design-022 F-075).** The runbook's "## Restore"
  list (SRC-055) is: 1 scale web and worker to zero; 2 restore the
  database; 3 replay the ledger; 4 record the audit gap; 5 "start the
  worker, then the web process"; 6 inbound recovery. The one block goes
  inside that list, after step 4 and directly before step 5's line,
  without renumbering any existing step. When I-001 has lines at that
  point at the packet's Base-sha, the block comes after them; when it does
  not, whichever initiative merges second keeps the other's lines
  unchanged (ADR-015's rule, applied here by the design). The file order of
  I-001's lines and the planner block does not matter, as long as the
  planner block stays before step 5's line. The block's first line is planner
  step (1), written as an act: before step 5, turn the planner switch off,
  or confirm it is off (ADR-014: komy turns it off at once, without a
  release), and leave it off until planner step (7), whatever the reader
  hold's state. Its next line says planner steps (2) to (7) are done once
  the runbook's step 5 has started the worker and the web process.
- **Order in a restore.** Runbook steps 1 to 4 (with I-001's reader hold,
  as I-001 places it before the web process starts); then planner step
  (1), the switch off or confirmed off, after the database restore and
  before runbook step 5; then runbook step 5 starts the worker and the web
  process with the planner closed; then planner steps (2) to (7), beside
  runbook step 6 and I-001's re-application, which work on different
  records and may run in either order; releasing I-001's hold and planner
  step (7) are separate acts by komy. The switch off closes the planner's
  pages and stops new admissions and step 2 requests; it does not stop the
  background jobs: from step 5 the worker runs the sweeps, the hourly
  tidy-up and the picture loop's clearing in every switch state
  (ADR-014), against the restored database before step (2) reconciles the
  pots. Step (2) is written to repair whatever state it then finds (it
  rebuilds set-asides from each plan row's release facts and clears every
  running attempt), so nothing in this order relies on the switch to stop
  a job.
- **Proof.** The packet that writes the block names this allowance and
  this order. Its check: `git diff <Base-sha>` of the file shows added
  lines only, all inside the one block; the block sits in the "## Restore"
  list after step 4 and before the line of step 5 ("start the worker, then
  the web process"); its first line is the switch-off-or-confirm-off act;
  and every existing step keeps its number. The steps' content is the
  list above; only step (1) changed in pass 023, from "keep the switch
  off" to the act and its point (design-022 F-075).

**Launch-time refusal (design-011 F-068).** If startup refuses the switch
because the status record's launch time differs from a database's, or is
not in whole seconds UTC, the planner stays closed (deletion keeps
running) and komy's page shows the refusal and the database value. The
recovery is a corrected release: a building-team session copies the value
exactly as komy's page shows it into the record, komy approves and puts it
live, same day. No database launch time is edited by hand.

## Operational ownership
komy (operator, sponsor, data-owner, risk-owner) performs every production
step, the same day, from his tablet in the host's browser console, guided
by a building-team session (Q-082; host requirement H-CONSOLE, checked by
SPIKE-006; rehearsed by VER-213). He: keeps the Anthropic and OpenAI
accounts, keys and backstops; records LP-P7 and LP-P8 (RISK-017 acceptance
is recorded; the lawyer's written view, the three privacy steps, the
launch time copied into his launch record from his page, and checked
against the status record after the release that carries it); applies for zero
retention at Anthropic (DEC-011) and may ask OpenAI for zero data retention
(gpt-image-2 is listed as eligible, approval needed, SRC-065 Q4 to Q6);
sets and checks the rate against both bills monthly; refreshes prices every
3 months through a Claude app session (DEC-037); approves every table
version and the wording list; records reports, findings and resumes; runs
the LP-P10 farmer read-through; adds the later checkers within 3 months of
launch or records why not (Q-146, Q-147); turns the switch on after
VER-028. The building team owns code, tests, table files and records as
komy dictates them, the NFR-006 set, runbooks and releases. Specialists:
translator (LP-P3), Kenyan lawyer (LP-P4, LP-P7, LP-P8 view, the picture
exception), later the vet and the fundi (LC-1, LC-2). Cost owner: sponsor,
at most KES 25,000 a month for Claude and the picture budget komy sets in
DEC-041, KES 10,000 a month, plus the
planner database server.

| Production step | Needs | Performed by | Response |
| --- | --- | --- | --- |
| Switch off (first rollback step) | Environment setting | komy, guided | same day |
| Clear the OpenAI key to stop pictures (gate *no key*: fixed line, no set-aside for new plans, never the stand-in) | Environment setting | komy, guided | same day |
| Release copying the launch time into the status record (whole seconds UTC, exactly as komy's page shows it) | Planning team session, release | building team prepares; komy approves and puts live | within 7 days of launch |
| Corrected release after a launch-time refusal | Planning team session, release | building team prepares; komy approves and puts live | same day |
| A pot paused new plans on 3 or more of the last 7 days (page warning) | komy's page; counts | komy reads whether set-asides or recorded cost fill it and how many starts are unconfirmed; if it looks like misuse, he may switch the planner off for the day or raise the budget by a release (sponsor, DEC-041); if it is real demand, he raises the budget; the 7-day rule itself is a requirement and changes only by a requirements reopen | same day |
| Recreate an empty planner database | Host console | komy, guided | same day |
| Platform restore planner steps | Console, both providers' usage pages, back office | komy, guided | same day |
| Quarterly price refresh, or a replacement during a harm pause | Claude app session, approval, release | building team prepares; komy approves and puts live | within the quarter; same day as approval |
| Record the lawyer's view, the three steps, the finding of adequacy | Planning team session, release | komy, guided | as they arrive; before the deadline |
| Act on a picture lasting-refusal alert | OpenAI console | komy | same day |
| Re-sizing step | Release | komy, guided | with the release |

## Stack selection
The platform stack is fixed and reused: Django 5.2, PostgreSQL 16,
gunicorn, server-rendered pages without script (governing DEC-002, which
compared a separate service). The open choices, each compared with an
alternative:

**Picture client (governing DEC-035, DEC-032).**

| Criterion | A small connector over the Python standard library's HTTPS client (chosen) | OpenAI's Python library (alternative) |
| --- | --- | --- |
| Requirements fit | One POST, base64 picture back (SRC-065 Q12); full control that no `user` field or extra data is sent (FR-024) | Same, with typed errors |
| Organizational capability | Plain code, testable against the stand-in | Documented, common |
| Operability | No new dependency for the build's dependency checks (CON-002) | One new pinned dependency |
| Support horizon | Ours; the API shape is stable | Maintained by OpenAI |
| Lock-in | Behind one planner connector; DEC-035 names Google as a later backup | Same |
| Cost | About a day more own code | Free |
| Exit path | Exit cost: one new connector for another company (about two days) plus a new notice line and the lawyer's check (ADR-022) | Same |

**Picture making (governing DEC-032).** The loop runs as a thread inside the
existing worker process (chosen), against the alternative of an ordinary
one-minute job doing the calls in the job list's own thread (pickup up to
80 seconds and the SMS outbox held up for about 40 seconds per plan) and the
alternative of a new worker service (a deploy-file change CON-001 excludes).
Exit cost of moving to a separate service later: a new service entry and a
sponsor allowance; the job body is unchanged.

**Picture storage (governing DEC-032, DEC-003).** Rows in the planner
database (chosen) against the alternative of files on the server's disk,
left out because the disk would need its own no-backup proof and deletion.
Migration cost: a one-off copy of at most 31 days of pictures.

**Money count (governing DEC-022).** Own code with exact decimals (chosen)
against the alternative of a spreadsheet master run by a formula library
(DEC-022 Option B). Exit cost: rewriting the count elsewhere and re-proving
every fixture, about a release.

**Drawing (governing DEC-024).** Inline SVG drawn by planner code (chosen)
against the alternative of a server-side PDF library (DEC-024 Option C).
Exit cost: a PDF later from the same drawing model, a few days.

**Claude client (governing DEC-012, DEC-011).** Anthropic's library already
in use (chosen) against the alternative of direct calls; exit cost about a
day.

**Table format (governing DEC-037).** CSV with the standard library
(chosen) against the alternatives JSON and YAML; migration cost a one-off
conversion re-approved as a new version.

## Spikes placed
| Spike | Question (falsifiable) | When | Governs | If it fails |
| --- | --- | --- | --- | --- |
| SPIKE-010 | Can the planner draw a labelled 3D-style house view in SVG from overall sizes, under 300 KB, with no overlapping labels at 360 pixels, for the smallest and largest house, and does komy find it appealing enough? Note for the slicer (pass 019): the no-overlap and size proof uses the full set of seven size labels (eave, ridge and dwarf-wall heights, door width and height, footbath length and width) on the smallest house, and one view with a dashed not-to-scale part (ADR-011 (3a)). (2 days) | Before slice 3 | ADR-011 | Simplify the view (fewer labels, a callout list); if komy still finds it not good enough, back to DEC-024 |
| SPIKE-011 | Does a step 2 reply in the slot layout finish within 90 seconds in 95 of 100 made-up runs, and what does it cost at most? It also times step 1, its step 1 runs including submits cut to the birds that fit (NFR-002, Q-182). (1 day, real Claude, made-up inputs, spike key) | Before slice 2's money settings are fixed; needs komy's Anthropic organization | ADR-006, ADR-007, "Capacity" | Split step 2's explanations into two requests within the same budget, or raise the timeout with SPIKE-004's limits; most-costs change |
| SPIKE-012 | With 5 made-up fixtures (each type, a mix, a large flock), in English and Swahili: does gpt-image-2.6-flare at medium quality and `complexity` medium (DEC-046, Q-214) return a compressed picture at most 300 KB, are Swahili labels spelled right in at least 4 of 5, how long does each take, how many image output tokens and how much cost does each picture use by its `usage` field, against the about 1,650-token line (RISK-217), and which `model` value does every answer return (recorded as the measured version, ADR-022 (4), RISK-228)? Its highest measured flare cost plus 10 per cent becomes the money-settings most-cost, the picture hold komy confirms with the per-plan limit (Q-219, Q-220; "Money rules", pass 034); it also records whether its failed or refused requests are billed, by their `usage` and OpenAI's usage page (FR-025's assumption). (1 day, under USD 3; the USD 2.60 stop counts real `usage`) | Before slice 4 | ADR-020, ADR-022, Q-167, "Capacity" | Over 300 KB: lower size or compression, or a pinned image library to recompress under a packet that names it; Swahili labels misspelled in more than 1 picture in 5: English labels (Q-167); over about 1,650 image output tokens a picture: back to the sponsor for the per-plan limit and budget (DEC-041), or lower quality, size or `complexity` by a money-settings change |
| SPIKE-012, sunburst comparison (Q-215, pass 032) | Beside the first flare picture, one gpt-image-2.6-sunburst picture from the same fixture and the same request, only the model differing: does it differ from the flare picture in labels, Ruling B (numbers, sizes, post or rafter rows), size, time or tokens and cost by `usage`? About USD 0.05, inside the USD 3 limit and the USD 2.60 stop; reported to komy separately and never counted in flare's measures | Before slice 4, in the same run | DEC-046 (comparison only) | Not a pass or fail: it informs komy; moving to sunburst needs komy's decision as architect, then a money-settings change and a SPIKE-012 rerun on sunburst |
| SPIKE-012, added in pass 021 | Run with the pass-021 instructions (feeders, drinkers, birds, photo-like, wooden frame; ADR-022 (2)) and the Ruling B request (no sizes; no numbers, no regular post or rafter row; ADR-022 (6)): is each picture still at most 300 KB and how long does it take; in what share of pictures do a number, a size or a regular row of posts or rafters appear? Reported to the risk-owner | Before slice 4, at SLICE-012's start | ADR-022, ADR-020 (5) | Over 300 KB: as above; numbers or bays above the risk-owner's tolerance: back to the risk-owner (RISK-227) |
| SPIKE-013 (first sample and re-sample done 2026-12-14) | First sample of the restyled exact drawing: about 14 KB a house view, shown to komy, "not appealing enough" (DEC-044); faces hidden by the `.ol{fill:none}` stylesheet rule. Re-sample, bigger and bolder with face fills visible, under a stand-in picture placed as ADR-020 (5) (`docs/previews/spike-013/5-page-sample-english.png`, `6-page-sample-swahili.png`; layers house view about 14.8 KB English, 15.3 KB Swahili): shown to komy, "Looks right" (2026-12-14), so the look condition of ADR-011 (6) is passed. Still to show: the measured conditions of ADR-011 (6) (each drawing at most 300 KB and no label overlap at 360 pixels on the full fixture set, the grey printout, checks (7) (viii) to (xiv)) | Look: passed. Measured conditions: before design approval | ADR-011 (6), (8) | Back to Gate 3 (for example illustrator artwork on the exact geometry) |
| SPIKE-006 | Production host: snapshots off, planner database server, front door (including: with the web process stopped, the front door writes no request address, plan link or picture key; ADR-005 "Front door"), tablet console (from v009) | When the host is chosen (LP-1) | ADR-002, ADR-005, ADR-013 | Another host, or the same exclusion on its front door |
| SPIKE-005 | Log inventory, repeated with picture addresses (from v009), including requests made while the web process is stopped (T-084) | Slice 4 on the hosted test copy | ADR-005, VER-201 | Add the missing redaction before slice 4 is accepted |

## Delegated to implementation
Delegated by komy as architect through DEC-002, DEC-012, DEC-022, DEC-024,
DEC-025, DEC-031, DEC-032 and DEC-045, as product-owner through DEC-037 and Q-211, and
as sponsor through DEC-017 and DEC-041, to the building team, within the
ADRs:
- Module, model, field, template and URL-name details; migration layout.
- The search method for the same-share cut and the land layout code, as
  long as the results equal ADR-024's rules (largest fitting share; the
  stated layout).
- The count's internal data shapes and how many months it stores with the
  plan, as long as every shown figure is read from it and ADR-017's rules
  hold exactly.
- Display rounding within ADR-017 (12): whole KES 100 for money, whole
  months, whole square metres or square feet, one decimal for metres and
  feet.
- SVG style, label placement and print CSS within ADR-011 and NFR-001;
  since pass 021 the exact colours, shading and pattern drawing within
  ADR-011 (8) and the checks of (7) (iv) to (xiv).
- The three picture subjects and the fixed picture instructions' final
  wording, within ADR-022's allowed fields, its fixed per-type feeders,
  drinkers and birds (2), Q-193 Ruling B (6) and CON-005.
- The picture output format and compression value, within SPIKE-012's
  result.
- The loop's wake interval (at most 5 seconds) and thread mechanics, as
  long as the loop thread never makes or waits on a picture call and
  writes its heartbeat at every wake (ADR-020 (1)).
- How the test seam's provider is replaced inside the test runner, as long
  as nothing outside the test process can select it (ADR-021 (9)).
- Slot names, reply markers and prompt wording, as long as the NFR-006 set
  passes and only allowed fields are sent, and the instructions ask for no
  ordinal in any sense (DEC-045 Option A, ADR-023 (2)).
- The reviewed lists' file format and how the approval reference is
  written, within ADR-004 (3b); adding words to ADR-004 (3.3)'s fixed
  count and share markers, never removing one (Q-211, "Fixed, add-only"),
  and to its ordinal list, never removing one.
- How a span found on the NFC copy is removed from the NFKC copy (ADR-004
  (3.0)), as long as exactly the matched characters are removed and a
  word gap is left.
- Table column layout and the record file format within ADR-003's content.
- Alert de-duplication windows within "Observability".
- (pass 039) Where the three new startup refusals of ADR-014 sit in the
  planner's own code and how production supplies the Claude key and model
  values, as long as the checks read exactly the values the real Claude
  path and the address rule use, no settings file holds `PLANNER_MODEL`
  (kept test `test_ac4_no_covered_model_is_configured_in_any_settings_module`),
  and komy's page shows the refusal and the setting's name, never a value;
  how the request-path planner alerts are made whole or nothing (ADR-025);
  (pass 040) how the per-worker, per-kind "one send at a time" and the
  15-minute hold of ADR-025 (2a) are kept in memory and how a test moves
  their clock, as long as they hold no farmer data or address and a skip
  never waits.
- Back-office labels; farmer-facing words come from the wording list.

## Questions for komy
**Pass 041.** No new question. The per-worker unit and the site-wide
numbers follow from production's 2 workers; the 8 threads per worker
are the value already set through the environment (DEC-012, SPIKE-004).

**Pass 040.** No new question. The 15-minute hold of ADR-025 (2a) is the
designer's value, approved or changed with the design, like the
10-second limit.

**Pass 039.** No new question. Q-228 is answered ("Build them in now",
user-turn:2026-12-30/Build them in now) and built into ADR-014 and
ADR-025; Q-229 is answered (a), so no runbook line changes. The 10-second
mail time limit is the designer's value ("Change-control Q-228"), approved
or changed with the design.

**Pass 034.** No new question. Q-216 below is answered: komy chose (A)
"Stop all pictures" (user-turn:2026-12-21/Change my answer), and
requirements v041 carries it with his answers Q-217 (A) (pictures made
automatically once room returns), Q-218 and Q-221 (generalised by Q-222,
one rule for a short rest), Q-219 (komy confirms the picture hold after
SPIKE-012) and Q-220 (a) (he re-confirms KES 20 with it, raised if needed
so 3 holds fit); "Money rules" applies them. The pass-033 text below is
kept for the record; its "holds back the higher figure" no longer
applies, since the hold is fixed by komy (Q-219).

**Pass 033.** One new question, raised by design-031 F-085; the design
keeps the safe-side rule in "Money rules" until it is answered:

- **Q-216 (sponsor, blocking, gate 4): how far may the picture month go
  over KES 10,000 when OpenAI bills pictures more than expected?** The new
  picture model has no fixed cost per picture and no setting that caps
  it, so a picture can cost more than the amount held back for it. After
  the first such picture the planner holds back the higher figure for
  every later one, so only pictures already being drawn at that moment
  can overspend; the question is what happens once the month's picture
  money has passed KES 10,000. Example answers:
  - (A) "Stop all pictures": no picture is drawn, not even for farmers who
    already confirmed and have money set aside, until the total is back
    under KES 10,000 (releases or the new month); the overspend is only
    what was already being drawn, usually a few shillings. This is the
    rule the design uses meanwhile (agent's recommendation, medium
    confidence: it keeps your budget promise as close as the model
    allows).
  - (B) "A small overspend is fine": farmers who already confirmed still
    get their pictures until the month is, say, KES 500 over; then stop as
    in (A).
  - (C) "Up to OpenAI's own limit": confirmed farmers' pictures go on
    until OpenAI's project limit (about KES 12,500) refuses them.
  Whatever the answer, FR-025 says "picture spending stays within its
  budget" and its check says recorded cost plus set-asides never passes
  it; with no cap on a picture's cost that cannot be promised in every
  case, so the lead may need a requirements reopen of FR-025 and VER-037
  to write the overrun rule in (see "Review design-031 findings").

**Pass 025.** The decision and both questions this pass raised are
answered; one question is answered with the design itself:

- **DEC-045 (architect): Option A.** komy (architect,
  user-turn:2026-12-18/Option A (Recommended); DEC-045 Record 2) chose
  that the planner writes every number and Claude is still told to write
  no ordinal, so the listed exceptions only catch its slips; DEC-033 is
  superseded by DEC-045. Built in ADR-023 (2), governed by DEC-045, and
  ADR-006.
- **Q-211 (product-owner): "Fixed, add-only (Recommended)".** komy
  (user-turn:2026-12-18/Fixed, add-only (Recommended)) chose that ADR-004
  (3.3)'s count and share markers ("a", "an", "another", "every", "each",
  "per", "kila", and "of" after an ordinal) are a fixed refusing set the
  building team may only add to. Built in ADR-004 (3.3) (b) and
  "Delegated to implementation".
- **Q-212 (risk-owner): "Yes, both (Recommended)".** komy
  (user-turn:2026-12-18/Yes, both (Recommended)) chose that trigger words
  of both languages are read in every sentence, whichever language the
  reply is in. Built in ADR-004 (3.4).
- **Q-197 (architect, open, non-blocking): answered with the design.** The
  ADR-004 (4) amendment for T-067's safe-phrase exception is written and
  ready; komy answers Q-197 by approving or changing that wording when he
  approves the design.

Q-187 (risk-owner, non-blocking) stays open until the VER-039 report.

**Pass 022.** Q-193 is answered and no new question blocks design
approval:

- **Q-193 (risk-owner, blocking, gate 4): Ruling B, "No sizes, no post
  rows".** komy (risk-owner, user-turn:2026-12-14/No sizes, no post rows
  (Recommended)) chose that the picture never shows sizes or numbers and
  shows timber only at the corners, the door and the roof edges, with the
  band line below. Built in ADR-022 (6), with ADR-020 (5), RISK-227 and
  VER-216 (5) following it; Ruling A is removed.
- **FR-024 (designer's judgement, pass 022):** no requirements change is
  needed. FR-024's statement ("contains only" the listed fields) and
  VER-036's method ("only" those fields) are ceilings, and the request
  now sends fewer of them (no house length, width or height; the number
  of houses follows from bird type and number). The one stale phrase is
  FR-024's Example, "it holds the sizes"; the design does not meet that
  phrase literally. Proposed non-blocking question for the data-owner
  (FR-024's owner), through the lead: correct the Example to "holds the
  bird type, number, part names and Nakuru" at the next requirements
  reopen, with VER-036's oracle unchanged. Until then the statement
  governs, and VER-216 (5) checks that no request holds a house size.

Three new fixed lines are for komy's reading (English proposed here;
Swahili by the translator, checked by the lawyer):

- `drawing.textures_material_only`: "Textures show the material only, not
  sizes or counts." (ADR-011 (8b))
- `drawing.symbol_not_to_scale`: "Symbol only, not to scale." (ADR-011
  (8f))
- `picture.band_not_your_size`: "Picture only: not your size or number of
  birds. Build from the measured drawing below." (in the bold band above
  picture 1; ADR-022 (6) (B3), ADR-020 (5)); komy read this English in
  Q-193's answer, and it is approved with the wording list.

The feeders, drinkers and bird names of ADR-022 (2) are labels, read with
the rest of the wording list.

Pass 016 raised none: DEC-042 is decided (Option A) and Q-180 to Q-186
are written into v029. Pass 017's one question, from review design-016's
observation, is answered:

- **Q-188 (broiler label at a whole week): "about week 6".** komy
  (product-owner, user-turn:2026-12-12/about week 6) chose to count week 1
  as days 1 to 7 after the arrival, so a first sale on day 42 is labelled
  week 6; months are counted the same way (month 1 is days 1 to 365/12),
  and a sale on day 0 falls in week 1 and month 1. Built in ADR-017 (13)
  and pinned by VER-214 (7); the count's event months, the payback, the
  dip sentence and the restock X are unchanged.

Apart from the non-blocking FR-024 Example point (pass 022, above), no question is open for this design. Q-187
(risk-owner, non-blocking: whether RISK-012's likelihood still holds once
the VER-039 report is in) stays with komy and blocks no design step.
komy decided DEC-041 as sponsor
(Option C, KES 10,000 a month, KES 20 a plan), the picture-budget record
with its text corrected for v026 and review design-012. komy answered review design-012 F-069 as Q-174 (a kept
Confirm whose step 1 a finding names does not carry over; remake first,
confirm again, money reserved until 7 days after the pause ends), now
written into requirements v026 and built here. The four questions this
design raised are answered by komy and recorded in MANIFEST.md as Q-164
to Q-167; the review's budget question and the reopen's questions are
answered as Q-169 to Q-174 and written into requirements v026:

- **Q-164 (ready-to-lay first egg): (a) from the day they arrive, in every
  case.** The tables hold a ready-to-lay lag of 0 weeks for every type and
  case; a bought flock lays from arrival (ADR-017 (5), VER-214).
- **Q-165 (money-line wording): yes to both.** (a) When only one case dips,
  the dip sentence names it ("In a good case, ..." or "In a bad case, ..."),
  and the back-to-stay months come first, the dip sentence after them; (b)
  the restock line reads "By about month X (counted from when your first
  birds arrive) you will need about KES A to B for new chicks and feed."
  Both are approved in requirements v026 (with "In a typical case" too, and
  no case named when two or three dip) and built as wording-list entries
  over the count's dipping cases (ADR-017 (8), (9); ADR-023).
- **Q-166 (farmer read-through, LP-P10):** at least 5 farmers, at least 2
  reading Swahili and 2 reading English, the language each read recorded;
  "most understood" means more than half overall and at least one in each
  language. The read-through record holds these fields (VER-028 inspects
  them).
- **Q-167 (labels inside AI pictures):** the farmer's language, switching to
  English labels if SPIKE-012 finds Swahili labels misspelled in more than
  1 picture in 5. The illustration-only line is always in the farmer's
  language (ADR-022).
- **Q-169 to Q-173 (as approved in v026).** Unconfirmed plans' picture
  and Claude step 2 money released 7 days after the start, the 7 days
  running through a harm pause and not moved by visits; a late
  confirmation gets pictures only with room then, judged once, and step 2
  only with room at that press, pressed again if not; a Confirm during a
  harm pause counts when pressed; a held step 1 result keeps both until 7
  days after the resume. Built as the approved rules (ADR-007, ADR-019,
  ADR-012; "Money rules").
- **Analyst readings, confirmed by komy on 2026-12-15** (Q-196 for 59 (b)
  and 59 (d), Q-195 for 64 (a) to (f); requirements v026, not new design
  questions): 59 (b) (a late confirmer may press again, each
  press a new check, with its own message) and 59 (d) (one shared pause
  message); and 64 (a) to (f) on the withdrawn Confirm (Q-174): (a) the
  date is read as 7 days from komy's resume, released within the hour
  after, for both set-asides; (b) the Confirm is withdrawn at the moment of
  komy's record of the finding, so Q-174 covers only presses kept before
  that record; (c) a Confirm again before the release is paid from the kept
  amounts with no room check, and after it the late checks apply; (d)
  neither a failed or non-fitting remade step 1 nor a second harm pause
  moves the date; (e) a noticed farmer with no kept press is not covered
  (reading 62 still applies); (f) the rule cannot be used to hold the
  pots at will, so RISK-006 and RISK-020 are unchanged. The design builds
  all of them as written; if komy changes one, only the late check's
  outcome, a wording entry, or the finding step's date or scope changes.

## Notes for the lead
- **Readings confirmed (pass 023).** On 2026-12-15 komy, as
  product-owner, confirmed readings 59 (b) and 59 (d) (Q-196, "Confirm
  both (Recommended)", receipt user-turn:2026-12-15/Confirm both
  (Recommended)) and readings 64 (a) to (f) (Q-195, "Confirm all six
  (Recommended)", receipt user-turn:2026-12-15/Confirm all six
  (Recommended)), each as written in "Questions for komy". The design
  already builds them as written, so nothing else changes; "Questions for
  komy" and "Readiness for design review" now say they are confirmed.
- **Restore runbook (pass 023, Q-175).** `docs/runbooks/restore.md` is now
  on the shared-files list with the planner's steps and their order
  ("Rollback"), so SLICE-011's packet takes the order from the design and
  never from its own reading of ADR-015. The designer did not reread the
  runbook at the current main; the packet's Base-sha decides whether
  I-001's restore lines are already in it, and "Rollback" covers both
  cases.
- **Design choices worth the reviewer's attention.** (1) Test copies,
  the hosted test copy included, never hold an OpenAI key: they use a
  picture stand-in, which FR-026 allows ("or make no pictures at all"). So
  the picture deadline always starts at launch, and the status record needs
  no cross-copy start date. If komy wants real pictures on the hosted test
  copy, that is a design change with RISK-017's exposure starting earlier.
  (2) Pictures have their own limit of 3 calls at once in the worker; the
  four-call limit stays for Claude in the web process (DEC-032's "How"
  mentioned the four-call limit; it guards web threads, which the worker
  does not use). (3) Pictures are queued at the first step 2 admission,
  before Claude's step 2 text, so they are usually ready when the step 2
  page appears; pictures made for a plan whose step 2 text then fails stay
  with the plan for the next attempt. (4) The picture pot is kept in KES,
  the Claude pot in dollars (DEC-017 Record 2), because komy set the
  picture amounts in KES (DEC-041 keeps them in KES). (5) Walled sections: every type gets its own
  house in this design (allowed by Q-137, "house or section"); walled
  sections need sourced values for shared walls and are not planned.
- **Backup picture company: DEC-039 is decided, Option A (no backup).**
  komy decided it as product-owner on 2026-12-11 (Record 2). A failed or
  refused OpenAI picture shows the fixed "use the measured drawing" line
  and is retried at the next counted visit (FR-023, ADR-020). Google
  appears only as a possible later replacement after a requirements reopen
  (ADR-022 (5)), never as a live fallback. DEC-039 is listed among the
  governing records in the header.
- **Requirements v025 and v026 and what changed from v011.** Both Gate 2
  reopens are approved (v025, then v026 adding Q-174), so nothing in this
  design waits for one any more:
  - The Q-169 money setting and its startup guard are removed; the 7-day
    release is built as the approved rule, for the picture money and, by
    Q-172, the Claude step 2 money on the same clock (ADR-007, ADR-019).
    The release time sits on each ledger entry, so every unconfirmed
    state is covered (design-011 F-065) and a revisit cannot extend it
    (design-011 F-063).
  - Q-171 (a Confirm during a harm pause counts when pressed) and Q-173 (a
    held step 1 result keeps both set-asides until the pause ends plus 7
    days) are built in ADR-007 (3), (4) and ADR-012 (3), (3a). The held
    result's 7 days start in the same transaction that ends the pause.
  - The Q-165 (a) payback-line form is built as approved (ADR-017 (8)); its
    wording-list guard is retired (ADR-023 (6)), the build's pinned
    fixture lines doing that job.
  - **RISK-225 is retired.** Its cause, picture set-asides held until
    deletion 30 days after the last visit, is gone in v026. What remains
    (a pause of up to about 7 days at a time, started again by misuse each
    time room comes back; late confirmers without pictures or pressing
    again) is stated by the requirement risks RISK-020 and RISK-006 in
    v026's own words. Those two need komy's acceptance again as risk-owner,
    because their statements changed in the reopen (v026 "Approval
    preconditions" point 5); nothing design-specific is added to them
    beyond the treatments in `05`.
  - The pause message no longer says "until the next month"; one shared
    message serves both pots, and the late confirmer has his own message
    (ADR-023 (6)).
  - VER-220 now tests the design's release mechanics rather than a
    dormant setting.
- **Gate 3 check and DEC-041.** No decided option is made wrong by v026
  (`03-options.md`, "Gate 3 check against requirements v026"), but the
  picture budget was sized for set-asides held up to 31 days, so DEC-041
  (sponsor) put the amount to komy again: he chose Option C, KES 10,000 a
  month, about 500 set-asides of KES 20, sized so unconfirmed starts alone
  cannot fill the pot. DEC-041 is that record reissued with its text
  corrected for v026 and review design-012 (the kept-money bound is about
  a month after the pause ends, not after the press; a hold is about 420
  to 480 plans; a timed script can still briefly pause new plans), with
  the same options and amounts; komy decided it (Option C). The design
  cites only DEC-041. The worked figures, the free-room warning
  (KES 1,000), the OpenAI usage limit (about KES 12,500) and "Capacity"
  follow Option C. DEC-017's fixed list does not name the 7-day release;
  its choice of one ledger is unchanged, and the requirements govern the
  release list.
- **Q-174 is in requirements v026.** komy's answer to design-012 F-069 (a
  kept Confirm whose step 1 the finding names does not carry over; the
  step 1 is remade first, the farmer confirms again, and the money is
  reserved until 7 days after the pause ends) is written into v026 exactly
  as this pass builds it (ADR-007 (3a), ADR-012 (3b)). Its scope is every
  Confirm kept during a harm pause, this one or an earlier one, whose step
  2 has not been made (v026 FR-008, reading 64 (b); design-013 F-071).
- **Which rule a Confirm let through outside a pause follows when its step
  2 then failed** (design-013 observation). v026 already governs it, so
  there is no open question: the press is a confirmation (FR-025's
  "Confirms": the first press let through to step 2), so its set-asides
  are kept and released only when step 2 is shown or the plan is deleted
  (FR-008, FR-025), with another step 2 attempt at a later Confirm press
  (FR-008 oracle (4)). Q-174 covers only Confirms kept during a harm pause
  (reading 64 (b)), so a later finding does not withdraw it; FR-014 makes
  its noticed step 1 remade first, and the farmer's next Confirm on the
  remade step 1 draws on the kept amounts with no room check. Like any
  confirmed plan whose step 2 failed, revisits without a Confirm keep it
  until deletion; that is v026's rule for confirmed plans and is bounded
  by a real Claude attempt per plan, which a script cannot make fail at
  will.
- **A requirements consequence the design cannot remove** (v026 reading 62,
  for the lead): a farmer whose shown step 1 carries the "figure since
  corrected" notice cannot confirm until it is remade after the resume,
  while his 7 days keep running, so he can lose his guaranteed step 2 and
  pictures without any act of his own and then depends on the late
  checks. The design builds v026 as written; covering him would change
  FR-008, FR-014 and FR-025.
- **For the slicer:** the 7-day release belongs with the pots (slices 2
  and 4), the pause press and held result with the harm pause (slice 5);
  the VER-008, VER-024 and VER-037 fixtures need all three.
- **Lapsed with DEC-031:** v009's ADR-016 (rewritten here under the same
  id for FR-009's new checks), RISK-215 and VER-212 (not carried; komy's
  acceptance of RISK-215 has nothing left to cover).
- **Carried from v009 unchanged in meaning:** ADR-001, ADR-006 (updated
  names), ADR-008 to ADR-010, ADR-013, ADR-015; RISK-201 to RISK-213 and
  VER-201 to VER-211 and VER-213 (some reworded for pictures in `05`).
  Risks whose wording changed need komy's acceptance again for the new
  wording; the list is in `05` "Requirement risks after design" and the
  RISK nodes.
- **Q-164, Q-166 and Q-167 fit the requirements without a reopen.** Q-164
  (a) matches the approved ready-to-lay gap fixture. Q-166 makes LP-P10's
  "about 5" and "most" precise without changing them. Q-167 covers labels
  inside AI pictures, which the requirements do not fix.
- **Trace check, pass 012.** `pex.sh trace I-002 --stage design` was run
  after this rework (results in the designer's reply to the lead). Any
  problems in the stale `06-delivery-map.md` and `07-execution-handoff.md`
  drafts (RISK-215, VER-212) and in superseded decision records this
  design does not cite (lapsed RISK-215, `LP-P` labels in `Links:`) are
  the pre-existing ones; 03, 04, 05 and the ADRs are meant to raise none.
- **Freeze blocker found by `pex.sh trace I-002 --stage design` in pass
  010, and how it was cleared.** The design's own nodes (03, 04, 05, the
  ADRs) raise no trace error. But four decided records this design cited carried
  launch-precondition labels (`LP-P4`, `LP-P6`, `LP-P8`, `LP-P9`) in their
  `Links:` field, which the trace check rejects as invalid ids, and
  `pex.sh freeze` snapshots every cited record and runs the trace. The
  records are immutable, so the lead chose a word-for-word reissue with
  only the `LP-P` labels removed from `Links:` (they stay in the text):
  DEC-035 (picture company), DEC-036 (privacy date), DEC-037 (tables) and
  DEC-038 (one shared status record), each superseding the record it
  reissues; komy has decided them. This design now cites only
  those reissues. Superseded first issues and earlier issues, and the
  separate-validator record, are not cited here, because one of them
  links the lapsed RISK-215 and others carry the same labels. The stale
  `06-delivery-map.md` and `07-execution-handoff.md` drafts also link
  RISK-215 and VER-212; they are the slicer's to rewrite and are not part
  of the design freeze.
- The designer could not run `verify-design.sh` itself: the guard refuses
  any command naming `.discovery` other than `pex.sh`; `pex.sh trace` was
  the available check.

## Review design-010 findings
Each finding of review design-010 (on design v010), by number, with where
it is resolved. No finding is disputed.

| Finding | Resolution | Where |
| --- | --- | --- |
| F-053 (medium) launch time could move later after a restore | The launch time is held in the platform database, the planner database's launch record (never backed up, so never rolled back) and, from the first release after launch (within 7 days, alerted daily until done), the status record; the gate uses the earliest; production never writes a new one while any copy exists and copies the earliest back; startup refuses a mismatch with the record. The one remaining path (platform restored to before launch and planner database lost, both before that release) is named in RISK-222 | ADR-014, ADR-021 (2), ADR-002; "Deployment"; "Rollback" step (6); RISK-222; VER-217 (6), (7) |
| F-054 (medium) cleared key gave the stand-in in production | Gate split: *stand-in* only off production; production has *no key*, acting like *stopped* for new plans (no set-aside, "no pictures", fixed line, no request); plans holding set-asides keep them and retry once the key is back; startup refuses the stand-in switch in production | ADR-021 (4), ADR-019, ADR-022 (3); flow 12; "Money rules"; "Rollback"; ownership row; VER-213 (2); VER-217 (8) |
| F-055 (medium) money needed could leave out the birds bought | Money needed is every outflow from day 0 up to and including each type's first sales: setup, the day-0 purchase of birds or chicks, and daily running costs; the purchase counts when first sales are on day 0; no income netted; restocks excluded | ADR-017 (14); VER-214 (6) |
| F-056 (medium) picture-pot pause longer than RISK-020 says | Real duration and cause stated (up to about a month, across the month change, under v022); new RISK-225 for komy's acceptance; komy's page shows open picture set-asides and the date the oldest is released; Q-169 built as a dormant setting with its requirements conflict flagged. Pass 012: the reopen is approved (v026), the release is built as the approved rule and RISK-225 is retired | ADR-019; "Money rules"; "Capacity"; flows 7, 8; 05 failure modes, abuse cases, RISK-020 row; VER-220 |
| F-057 (low) "same transaction" across two databases | Order fixed: under the plan-row lock, admit in the platform database first, then mark wanted; a lost "wanted" write is repaired by the loop's minute check and the next counted visit; wording corrected | ADR-020 (2); flows 3, 4, 11; sequence diagram; failure table; consistency model; VER-216 (6) |
| F-058 (low) part names could reveal water, power or warmth | Part-name lists fixed per bird type and standard house design, never from water, power, warmth, ground, flock-start or experience answers; picture 1 shows only places every plan has | ADR-022 (2), ADR-020 (4); VER-216 (5) |
| F-059 (low) first real sending not recorded | Production records it once in both databases, the next release copies it into the status record; komy's page shows it with the launch time and the record's fingerprint | ADR-021 (8); flow 8; VER-217 (9) |
| F-060 (low) NFR-002 measured differently and needed a tap | The Confirm request waits up to 110 seconds after the press for its pictures, keeping its planner slot; NFR-002 measured as pages sent with all pictures within 120 seconds | ADR-020 (5), (6), ADR-006; flow 4; "Observability"; "Capacity"; RISK-203; VER-216 (7), VER-202 |
| F-061 (low) hung loop not restarted, call slots without expiry | Failure row corrected; a hung loop is replaced by a new generation after 2 minutes, komy's worker restart as last resort after the 10-minute alert; call slots are leases expiring after 5 minutes and freed on worker start | ADR-020 (1); flow 11; failure table; RISK-216; VER-216 (2) |
| F-062 (low) guard for Q-165 (a) and stale text | Wording entries waiting for a reopen are marked and refused at startup unless the approval names the reopened requirements version (same guard for Q-169); VER-214 (2)'s branch marked dormant; DEC-039 shown as decided and listed in the header. Pass 012: with v026 nothing waits for a reopen, so the guard is retired and its job is done by the build's pinned fixture lines | ADR-023 (6), ADR-017 (8), ADR-014; VER-214 (2) |

## Review design-011 findings
Each finding of review design-011 (on design v011), by number, with where
it is resolved in this pass. No finding is disputed.

| Finding | Resolution | Where |
| --- | --- | --- |
| F-063 (medium) revisits kept unconfirmed set-asides alive, so a script could pause all new plans with no time limit | Closed by requirements v026 (Q-169, Q-170, Q-172): both set-asides of an unconfirmed plan are released 7 days after its first step 1 start, whatever visits it gets. The design puts the release time on each ledger entry, released at every locked step and by the hourly sweep, so no press can move it. RISK-225, whose stated bound was wrong, is retired with its cause; what remains (a pause of up to about 7 days, started again by misuse each time room comes back) is RISK-020 and RISK-006 in v026's words. komy's page gets the signal the review asked for: the next release time, open set-asides by kind, and a warning when a pot has paused new plans on 3 or more of the last 7 days; the runbook names komy's response | ADR-007 (2), ADR-019 (3), (7), (8); "Money rules"; flows 7, 8; "Capacity"; "Observability"; "Operational ownership"; 05 abuse cases, failure modes, RISK-006 and RISK-020 rows; VER-220 (1), (5) |
| F-064 (low) a picture admission refused by the gate or the harm pause had no stated outcome | A refused picture admission (gate not *allowed* or *stand-in*, harm pause, or not fitting the set-aside) marks the picture failed at once with its reason, takes no hold and records nothing, so a waiting Confirm lays out its page at once with the fixed line; a step 2 admission while the gate refuses writes the pictures failed "stopped" instead of wanted; "stopped" pictures retry at a counted visit only once the gate allows, "paused" ones only after the resume | ADR-020 (2), (3); ADR-019 (5); flows 4, 11, 12; failure table; VER-217 (3) |
| F-065 (low) the dormant late re-set-aside required *allowed* and missed the remake states | The late picture check uses the same gate condition as a new step 1 (*allowed* in production, *stand-in* off it), so it passes on a test copy; the release time sits on the ledger entries, not on the plan's state, so every unconfirmed state (step 1, held step 1, remake due, writing a remake, a refused or failed confirm) is released alike | ADR-019 (3), (4); ADR-007 (2); "Money rules"; note under the state diagram; VER-220 (2), (3) |
| F-066 (low) production gate states unreachable on a test copy with the stand-in | A test seam: the gate's "is production?" and connector come from one provider that only the automated test runner can replace in its own process; no environment variable, setting, database value or URL can select it; production startup checks the real provider is in place. Used by VER-035, VER-037, VER-217, VER-220 and the picture parts of VER-024; startup refusals are tested with the real provider | ADR-021 (9); ADR-014; flow 12; "Deployment"; TB-9; VER-217 Method and Environment, VER-204 |
| F-067 (low) the 2-minute heartbeat limit was shorter than the 150-second call | The loop thread never makes or waits on a call: calls run on up to 3 call threads, and the loop writes its heartbeat at every wake, so a slow call never looks like a hang. A call started by a replaced generation that returns before its attempt is stopped (5 minutes) is stored and settled; the "attempt still current" check prevents storing twice | ADR-020 (1); flow 11; failure table; "Delegated to implementation"; RISK-216; VER-216 (2) |
| F-068 (low) launch-time mismatch refusal had no precision and no recovery | Launch time and first real sending time written, shown, copied and compared in whole seconds UTC; any other form in the status record is malformed and refused with a named message; the recovery is a corrected release copying the value from komy's page, same day; a database launch time is never edited by hand | ADR-014; ADR-021 (2); "Deployment"; "Rollback"; "Operational ownership"; failure table; RISK-222; VER-217 (6) |

## Review design-012 findings
Each finding of review design-012 (on design v012), by number, with where
it is resolved in pass 013. No finding is disputed.

| Finding | Resolution | Where |
| --- | --- | --- |
| F-069 (medium) a Confirm kept during a harm pause whose step 1 is later noticed had no defined outcome | Built as komy's answer Q-174. The finding step marks the kept entries of every such plan "held until resume" (platform first), then withdraws its confirm choice; the pause cannot end before the step finishes. At the first counted visit after the resume the remake comes first; no step 2 is ever made from a step 1 that used a version found wrong; the farmer sees the remade step 1 and must press Confirm again; the money is released at pause end + 7 days unless he has confirmed, whatever the visits. Kept plans that are not noticed make step 2 at their first counted visit after the resume, so revisits draw on kept money and never keep it alive. Q-174 is now written into requirements v026 exactly as built | ADR-007 (3), (3a), (4); ADR-012 (3b), (3c); ADR-019 (3); "Money rules"; flows 3, 4, 9, 13, 14; state diagram; failure table; 05 RISK-226, abuse and failure rows; VER-220 (4) |
| F-070 (low) the "script plus pictures made" threshold used 420 set-asides, not 480 | Stated as a range: pictures already made for about 24 plans (starts bunched at the window's ends, 480 set-asides) to about 95 plans (steady starts, 420); at about the target volume a script timing its starts can briefly pause new plans, each pause bounded at about 7 days; the response and warnings are unchanged | 04 "Capacity" (b); ADR-019 (7) and Consequences; 05 first abuse row, failure row, RISK-020 row |
| Observations | Remake trigger: any counted visit ("Open my plan" or "Confirm") starts a due remake, before anything else that visit does (flows 3, 4, 14, state diagram, ADR-012 (3c)). ADR-007 (4): only a plan's first step 1 settle (or the finding step) sets "held until resume"; a remake's settle never touches the release time. A confirmed plan's picture rest that can never pay a retry ("did not fit" for every missing picture) is released at that visit's retry check and those pictures are not retried (ADR-019 (6)). RISK-226 now says "until the plans are deleted, at most about a month after the pause ends" (a visit after the resume makes step 2). The decided picture-budget record said "about a month after the press"; DEC-041 corrects the bound and is decided | as listed; DEC-041 |

## Review design-013 findings
Each finding of review design-013 (on design v013), by number, with where
it is resolved in pass 014. No finding is disputed.

| Finding | Resolution | Where |
| --- | --- | --- |
| F-071 (low) the finding step covered only Confirms kept during the current pause | One scope everywhere: every plan whose Confirm was kept during a harm pause (this one or an earlier one) and whose step 2 has not been made, at the moment komy records the finding (v026 FR-008, reading 64 (b)). This fits v026 and changes no rule. A plan kept in pause 1 and noticed in pause 2 is marked and withdrawn, and its money goes at pause-2 end + 7 days unless reconfirmed, whatever the visits. A Confirm let through outside a pause whose step 2 failed is outside Q-174 and follows v026's rule for confirmed plans ("Notes for the lead") | ADR-007 (3a); ADR-012 (3b); "Money rules"; flows 3, 9; state diagram; failure rows; 05 RISK-226, abuse and failure rows; VER-220 (4) |
| Observations | DEC-041 shown as decided in the header, "How the decisions and observations land", "Questions for komy", the Gate 3 note, "Readiness" and ADR-019 Context. The plain-words lines in 04 ("In plain words": the 24 to 95 range) and 05 (RISK-226: after the pause ends) are aligned. Readings 64 (a) to (f) are listed in "Questions for komy". ADR-019 (6)'s release of a rest that can never pay a retry is noted for komy beside RISK-217 | as listed |

## Review design-016 findings
Each finding of review design-016 (on design v016), by number, with where
it is resolved in pass 017. No finding is disputed.

| Finding | Resolution | Where |
| --- | --- | --- |
| F-072 (low) the VER-039 report had no outcome for layout refusals or for fixtures with no reply | Layout refusal has its own reason; every fixture ends shown, refused (with reason) or no reply (with class), none dropped; no-reply counted and reported separately, out of the refused share; incomplete-run and rerun rule; report totals checked per language and step | ADR-004; "Deployment" Keys; 05 VER-205 |
| Observations | Diagram label, RISK-012 "What remains", ADR-006 Links and the English allow-list fixed as wording; the broiler day-42 label put to komy and built as his answer Q-188 (day 42 is week 6); the closed copy's live-client mechanism and komy's key hand-over are left for the launch-readiness packet, as the review says | "Changes in pass 017"; "Questions for komy" |

## Review design-019 findings
Each finding of review design-019 (on design v019), by number, with where
it is resolved in pass 020. No finding is disputed.

| Finding | Resolution | Where |
| --- | --- | --- |
| F-074 (low) the no-source eave placeholder ignored the stored ridge, door and dwarf-wall heights | Every height placeholder is its default moved into [L + m, U − m] between its nearest drawn neighbours in the order dwarf wall, door top, eave, ridge (m = 0.05 W), the eave worked first from stored values only; widths cannot be contradicted; a version leaving no room, or with stored heights out of order, fails the build and is refused at startup, so the builder never chooses; fixtures at a type's narrowest (3 m) and widest (9 m) widths with a no-source eave, and a no-room variant | ADR-011 (3a), (7); ADR-003 (9) |
| Observations | 04 header reworded so the pass-018 line reads as history; a materials figure needing a no-source part shows the no-figure line, with a slicer note for a joint fixture; Q-191 and Q-192 cited with their receipts | 04 header; ADR-003 (9); ADR-011 Context |

## Review design-038 findings
| Finding | Resolution (pass 041) |
| --- | --- |
| F-097 (low) the mail-wait bound was stated per "web process" while web runs as 2 gunicorn workers; threads per worker not stated; VER-221's repeated-fault step not run with production's web settings or with the 4 planner slots full | ADR-025 (2a) now says the in-memory rules and their bounds are per web worker and gives the site-wide numbers for 2 workers: at most 4 threads outside admission waiting on mail, each front-door kind at most twice and alert (c) at most twice per 15 minutes (one at a time site-wide by its try-lock). The thread setting is stated from c95909a: 8 threads per worker through `GUNICORN_CMD_ARGS="--threads 8 --timeout 120"`, 16 site-wide, set in the environment and in no deploy file; the claim that other pages keep threads (worst case 6 of 8 in one worker) rests on it. VER-221's repeated-fault step now runs on a gunicorn server with the unchanged `--workers 2` command and that value, as VER-202 does, including cases with VER-202's 4 planner requests held, and its launch inspection records production's worker, thread and timeout values (switch stays off if they differ until the checks pass with them or the value is changed) | ADR-025 (2a), Consequences; alerts row; NFR-002 trace row; "Web process" and "Mail time limit" in "Deployment"; "Alert email" failure row; "Change-control Q-228"; "Delegated to implementation"; 05 failure-mode row, RISK-229 (5), VER-221 |

## Review design-037 findings
| Finding | Resolution (pass 040) |
| --- | --- |
| F-094 (medium) whole-or-nothing request-path alerts remove the one-per-day bound on mail waits | ADR-025 (2a): in each web process (each web worker, with site-wide numbers, from pass 041: see "Review design-038 findings"), per alert kind, one send at a time (others skip at once, no wait, no record) and a 15-minute hold after a failed send, in memory only. Placement stated from c95909a: the two front-door alerts are sent before the 4-slot admission (the submit view reads the address before `_make_plan`), alert (c) inside it; they stay there and the hold bounds them (at most 2 threads outside admission per web process waiting on mail, each kind once in 15 minutes). RISK-229 (5) names the residual waits and the up-to-15-minute delay; VER-221 adds repeated and simultaneous submits against the silent server, with platform pages within VER-202's 2 seconds | ADR-025; alerts row; "Mail time limit"; "Alert email" failure row; "Change-control Q-228"; "Delegated to implementation"; 05 failure-mode row, RISK-229, VER-221 |
| F-095 (low) trace rows did not carry the pass-039 additions | FR-012, FR-018, NFR-002 and CON-001 rows now name ADR-014 and ADR-025 where they apply, and VER-204, VER-221 and VER-202; the header lists the trace rows | requirement trace table; header |
| F-096 (low) the non-SMTP mail-sender launch check had no verification where it applies | ADR-025 (4) states that production's sender comes from `NAKURU_EMAIL_BACKEND` (SMTP when unset, c95909a) and makes VER-221's launch inspection on production's own environment the check, evidence owner the tester, inspected by komy as architect, before the switch is first turned on and in any release changing the sender; "Change-control Q-228" keeps that one step in SLICE-016 | ADR-025 (4); "Mail time limit"; "Change-control Q-228"; 05 RISK-229, VER-221 |
| Observation: split table and duplicate `config/settings/base.py` rows | The blank line removed so the whole table renders; the two rows made one with parts (1) and (2); "at the end" now says after I-002's own picture-key lines too | "Order of edits to shared files" |
| Observation: possible duplicate email | Named in RISK-229 (5) | 05 RISK-229 |
| Observations still standing from design-036 (T-084 evidence as SRC, reopen choices in a DEC, KES hold carried in the release, RISK-217 title, VER-003 note) | Not design edits in this pass: recording an SRC or a DEC and carrying komy's confirmed figures are the lead's; RISK-217's title is left so komy's pending decision is on unchanged wording | none |

## Review design-034 findings
| Finding | Resolution (pass 037) |
| --- | --- |
| F-093 (low) two failure-table rows record nothing for a failed request that may be billed | The 429/5xx row and the content-refusal row now carry the "Unknown cost" rule: nothing recorded unless the answer's `usage` shows a charge, recorded as its real cost and settled like any picture, under the one rule if the rest falls short (FR-025's assumption, ADR-019 (5), VER-216 (9)). Every other failure-table row re-checked: the lasting-refusal row gets the same clause, the bad-bytes row now says its billed cost is settled like any picture; the no-answer, deleted-or-cleared, picture-answer, admission, loop, lease and stopped-attempt rows already match "Money rules". |

## Review design-033 findings
| Finding | Resolution (pass 036) |
| --- | --- |
| F-090 (medium) ADR-019 and VER-220 (4) still state the replaced pot rules | ADR-019 (5) restated: the KES hold unmoved by a rate change, the free-room hold for a plan whose rest was released, "over budget" with the rest kept and the automatic attempt, the charged-failure settle, the hold's unused part returned where it came from and the excess and recorded pass; (6) "a rest that can never pay a retry ... for good" replaced by the one rule (Q-222), and its rate sentence by the pass-035 warning and alert; Consequences restated (no "unless the rate ... past the KES 20", no "exact"). VER-220 (4) restated to match VER-216 (9) and VER-037: the rest released and the picture retried from free room when it covers a hold. |
| F-091 (low) flow 11 and the picture-state list miss "over budget" and the automatic attempt | Flow 11 adds "over budget" to its refusal reasons, the minute check's automatic attempt (Q-217), and points retries to the one rule; the state list adds "over budget" and the minute check (lost "wanted" write and "over budget") to what sets "wanted"; flow 3's counted-visit retry adds the free-room hold (Q-222). |
| F-092 (low) VER and failure texts assume a rate rise blocks the third picture | VER-216 (3) restated as the pass-035 path (all 3 admitted at the KES hold, excess from the rest then free room, the warning and alert; a "did not fit" case only with one call slot, under the one rule); VER-210's picture part tests flow 17's rules; the 05 failure-mode row now detects by the rate warning and alerts and recovers by komy's Q-219/Q-220 re-confirmation. |
| Sweep (komy's request) | Every design file searched for hold, most-cost, set-aside, rest, KES 20, did not fit, retry, free room, rate, over budget and usage. Also brought into line: the summary for komy's money paragraph, the FR-023, FR-025 and NFR-007 trace rows, komy's picture-pot page row, the no-answer failure row; in 05 the plain-language note, the month-row and money-settings rows, the abuse rows on confirming and retries, the refused-admission failure row and the RISK-020 summary row. Checked and left unchanged as consistent: ADR-005, ADR-007, ADR-012, ADR-018, ADR-021, ADR-022, the late-confirmation and release rules, flows 4, 7, 10, 16, 17, the other failure rows, "Capacity", RISK-209, RISK-217, RISK-228, VER-206 and VER-216 (1), (2), (4) to (9). |

## Review design-032 findings
| Finding | Resolution (pass 035) |
| --- | --- |
| F-087 (low) ADR-020 still states the pre-v041 admission rules | ADR-020 (3) gains a pass-035 note deferring to 04 "Money rules" for admission and naming the free-room hold under Q-222 (also for retries of "stopped" and "paused" pictures of a plan with no rest), the fourth refusal "over budget" with the rest kept, the minute check's automatic attempt (Q-217), the remade step 2's hold from rest then free room, the return of an unused hold where it came from, and the excess and recorded pass. |
| F-088 (low) flow 17 and the "Money settings" contract miss the hold, the limit and `complexity` | The "Money settings" row lists the picture hold and the per-plan limit in KES, checked as 3 holds at most the limit; flow 17's triggers add `complexity`, the hold and the limit, and its picture sentence says open set-asides keep their amount, new ones take the confirmed limit, holds already taken settle as before, and a rest short of a new hold falls under the one rule (Q-222). |
| F-089 (low) a dollar hold against a KES limit breaks "3 holds always fit" on a rate rise | The hold is confirmed and held in KES (the dollar figure at komy's rate on the day he confirms), so the Q-220 check is made on two KES figures and no rate change breaks it; the re-sizing step refuses settings where 3 holds exceed the limit; a rate at which the KES hold is below its dollar figure warns komy on his page and alerts "picture hold below cost at this rate", prompting the Q-219/Q-220 re-confirmation, while heavier-than-hold costs fall under the excess and one rules. Flow 10, the alerts row, "Picture pot", RISK-217 and VER-216 (9) restated. No requirement is reread: "always" holds literally; no question for komy. |

## Review design-031 findings
| Finding | Resolution (pass 033; pass 034 carries requirements v041) |
| --- | --- |
| F-085 (medium) most-cost no longer a ceiling; no rule for a cost above the hold | "Money rules", "Picture pot": (1) the money-settings most-cost is FR-025's picture hold, SPIKE-012's highest measured flare cost plus 10 per cent, confirmed by komy after SPIKE-012 together with the KES 20 per-plan limit, raised if needed so 3 holds fit (Q-219, Q-220); USD 0.043 before SPIKE-012 for test copies only; the first real sending carries komy's confirmed values; the hold changes only by a money-settings change (pass 034 drops pass 033's "effective most-cost", which FR-025's one fixed hold does not allow); (2) settle records the real cost from `usage`, takes any excess from the set-aside rest, then free room, and any remainder passes the budget, recorded and alerted "picture budget passed"; while recorded plus open amounts pass the budget no picture starts, and blocked pictures of plans holding a rest are made automatically once back within the budget or at the month change (Q-216 (A), Q-217 (A)); whenever the rest cannot cover a hold, for any reason, it is released and the picture retried from free room at counted visits (Q-222); a failed request's billed charge is settled like any picture, SPIKE-012 recording whether failures are billed (FR-025's assumption); (3) an answer with a picture but no `usage` is stored, settled at its hold as an estimate and alerted "picture usage missing"; no `model` is recorded as "none" and alerts as a model change; (4) a real cost above the money-settings most-cost alerts "picture cost above most-cost" whatever the `model` value, with the same SPIKE-012 decision. ADR-022 (4) and its consequences, the alerts row, two failure-table rows, "Capacity", the SPIKE-012 row, RISK-217, RISK-228 and VER-216 (9) restated to match. The overrun rule and FR-025's wording were settled by komy's answers in requirements v041; no requirements note remains. |
| F-086 (low) no verification for the pass-032 connector rules and RISK-228 | VER-216 (a gate-4 design VER) gains (8) for `complexity` at the money-settings value, no `safety_identifier` or `user` field, `model` and `usage` recorded with nothing added, settle from `usage`, the first-answer comparison with SPIKE-012's version and the once-only "picture model version changed" alert (also for a missing `model`), and (9) for F-085's rules as carried to v041 in pass 034 (cost above the hold, the fixed hold, the recorded and alerted pass, the over-budget stop and automatic recovery, the one rule for a short rest, a charged failure, missing `usage`); VER-216 now links RISK-228, and RISK-228 names (8) and (9); the stand-in returns settable made-up `model` and `usage` (ADR-022 (3)). No requirements VER change is needed for F-086 itself. |

## Review design-029 findings
Each finding of review design-029 (on design v030), by number, with where
it is resolved in pass 031. No finding is disputed.

| Finding | Resolution | Where |
| --- | --- | --- |
| F-084 (low) the single-"I" rule refused first-person sentences after a comma, an unstated cost | Rule (ii) (c) applies only when the letter follows the time or count word with spaces or tabs only, no punctuation or line break; good texts "For a small flock, I suggest ..." and "Every few days, I would check ..."; bad texts "Sell in week V." and "Uza wiki X."; the remaining cost ("Every week I check ...", with no comma) stated in ADR-004 and the RISK-012 row; the narrowed reach ("week, V") named in the RISK-003 row | ADR-004 (3.0) (ii) (c), NFR-006 paragraph; 05 RISK-003, RISK-012 rows |
| Note: case wording | (3.0) "Case" names rules (ii) (a) and (b) as the one exception and says the exception list is matched after case folding ("Mix" counts as "mix") | ADR-004 (3.0) |
| Note: lettered lists | (ii) (d) says a list lettered a, b, c ... is refused once it reaches "i." or "v.", reported in VER-039 as a number refusal; also in the RISK-012 cost | ADR-004 (3.0) (ii) (d); 05 RISK-012 row |

## Review design-028 findings
Each finding of review design-028 (on design v029), by number, with where
it is resolved in pass 030. No finding is disputed.

| Finding | Resolution | Where |
| --- | --- | --- |
| F-082 (low) Roman-numeral characters became letters before the number read | The figure test looks at the reply as received, before any normalisation, and a character that was a number there stays a figure in every copy; VER-003 case "Sell in week Ⅻ." | ADR-004 (3.0) "Figures", NFR-006 paragraph |
| F-083 (low) Roman numerals in letters and run-together number words let through on an overstated cost | Both now refuse under (3.5): a word made wholly of two or more number words of one language; a standard-form Roman numeral of two or more letters in capitals, or in lower or mixed case unless on a fixed list of 26 everyday short words ("mix", "ml", "cm" ...), a single "I", "V" or "X" directly after a fixed time or count word, and any numeral used as a list label. The lone "I", single "L", "C", "D", "M" and the exception words stay safe. The real refusal cost is stated (capital acronyms such as "CV", "MD", "XL", "MIX"; lower-case "iv"; "(i)" labels; "step I"; "sitasita"; doubled numbers written as one word) in ADR-004 and in the RISK-012 row; the narrower forms still let through (non-standard numerals, exception words used as numerals, single "L", "C", "D", "M", run-together forms with a joining word) are named in the RISK-003 row. Test texts on both sides per language. A clean rule was possible, so no question for komy | ADR-004 (3.0); 05 RISK-003 and RISK-012 rows |
| Lead's request | The whole-reply refusals of pass 029 (letters from another alphabet; invisible formatting characters, the emoji joiner included) are in the RISK-012 row in plain words | 05 RISK-012 row |

## Review design-027 findings
Each finding of review design-027 (on design v028), by number, with where
it is resolved in pass 029. No finding is disputed.

| Finding | Resolution | Where |
| --- | --- | --- |
| F-081 (low) figures joined to letters were not stated to be numbers | Every character Unicode counts as a number (any script's digits, full-width and superscript digits, fractions, Roman-numeral characters) is a figure wherever it stands outside a slot, inside a word or joined to letters, units or currency marks ("KES5000", "Sh.200", "500kg", "x2"); digits with an ordinal ending stay under (3.3) (b); every other figure refuses under (3.5); bad texts per language in the NFR-006 set and VER-003 | ADR-004 (3.0) "Figures", (3.5), NFR-006 paragraph |
| Observation: the (3b) "matched on one line" sentence | Rewritten to name the lists: letting-through lists match within one line; withholding entries, (4) included, cross one line break; VER-003 case for a (4) phrase split across a line | ADR-004 (3b) |
| Observation: dashes, slashes, ellipses | A withholding gap is now any run of characters that are neither letters, digits nor a sentence end, with at most one line break, dashes, slashes, ellipses and markup included; an ellipsis never ends a sentence | ADR-004 (3.0), (3.1) |
| Designer's hunt through (3.0) to (4) for anything an unclear rule could let through (pass 029) | Closed by withholding only: control, format and direction characters and non-Latin letters refuse the reply as layout; withholding matches read an NFKC copy (full-width forms, ligatures, "…"); apostrophes end words and hyphenated compounds are also read joined ("vaccine's", "re-stock") for withholding matches; a closing quote after a full stop does not end a sentence; the money mark on slots derived by the build, unknown counting as money; the check's ordinal list a fixed add-only set; step-opener entries let through only at a sentence or line start; the build refuses an ordinal-phrase entry holding a time word; escaped display stated. Named in RISK-003 instead: Roman numerals in letters, run-together number words; misspellings stay under Q-208 | ADR-004 (2), (3.0), (3.1), (3.3), (3b), "Outcome and reasons"; 05 RISK-003 row; "Delegated to implementation" |

## Review design-026 findings
Each finding of review design-026 (on design v027), by number, with where
it is resolved in pass 028. No finding is disputed.

| Finding | Resolution | Where |
| --- | --- | --- |
| F-080 (low) case handling of the count and share markers was not stated | New ADR-004 (3.0) states one matching rule for all of (3) and (4): normalised text (NFC, straight apostrophes and quotes, Unicode spaces, zero-width characters and soft hyphens removed); every match ignores case by full case folding, markers, ordinals, time words, number words and short forms included; what a word is (apostrophes inside it); hyphens; the gap allowed between the words of one match (spaces or tabs for lists that let words through, Q-202; spaces, tabs, at most one line break and in-sentence punctuation for every match that withholds); punctuation inside and next to an entry; slots; no match across sections. Bad texts per language with a capitalised marker at a sentence start ("Every second week, clean the drinkers."; "Kila wiki ya pili, safisha vyombo.") and one VER-003 case per (3.0) rule | ADR-004 (3.0), (3.3) (b), (3.4), NFR-006 paragraph |
| Observation: counting ordinals with no marker | Withheld as (a), the outcome FR-003 requires; the check cannot tell a count of things from an unclear ordinal, so the VER-039 tester marks each (a) refusal "counts things or a share (Q-199), not an entry" ("bag") or "could be a time word or fixed phrase", and only the second is offered to komy as a possible entry | ADR-004 "Outcome and reasons"; "Deployment" (the VER-039 run) |
| Observation: a word between a marker and its ordinal | Stated in plain words in the RISK-003 row's "What remains" ("for a further second week", "every single second day", "every [slot] second week"), so komy sees it when he accepts the row | 05 RISK-003 row; ADR-004 (3.0) |

## Review design-025 findings
Each finding of review design-025 (on design v026), by number, with where
it is resolved in pass 027. No finding is disputed.

| Finding | Resolution | Where |
| --- | --- | --- |
| F-079 (low) the count and share markers were not tied to the ordinal they mark | A marker withholds only when directly next to the ordinal: in English directly before it, in Swahili "kila" directly before the time word the ordinal follows, or "of" directly after the ordinal, with only spaces, tabs or a single line break between, inside the sentence; a marker elsewhere in the sentence does not mark it. This follows every Q-199 example and keeps Q-184 working, so it is a reading of komy's answers, not a new choice. Good texts per language with a marker elsewhere ("Sell a batch of broilers in the sixth week"; "Kila siku safisha banda, uza mayai mwezi wa tano") and their bad pairs ("Sell every sixth week"; "Uza mayai kila mwezi wa tano") in the NFR-006 set and VER-003 once the time word is approved | ADR-004 (3.3) (b), NFR-006 paragraph |
| Observations | The lone-value reason moved to last in the reason order, matching the fill step (5) that alone can raise it, and VER-003 exercises it with a made-up slot list; the clause about a marker match across a removed entry's gap deleted | ADR-004 "Outcome and reasons", (3.2); "Deployment" (the VER-039 run) |

## Review design-024 findings
Each finding of review design-024 (on design v025), by number, with where
it is resolved in pass 026. No finding is disputed.

| Finding | Resolution | Where |
| --- | --- | --- |
| F-076 (medium) a line break between a count marker and an ordinal timing let a "how often" ordinal through | The count and share markers, and "of" after an ordinal, withhold, so they are matched within the sentence with a single line break read as a space, like trigger and laying-end words; a two-line bad text per language ("every" / "second week."; "kila" / "wiki ya pili.") in the NFR-006 set and VER-003 | ADR-004 (3.3) (b), NFR-006 set paragraph |
| F-077 (medium) the refusal reasons did not give v035 VER-039's categories | The check returns one reason per FR-003 rule, the (4) lists split into promise; payback, dip, restock, profit-start or laying-period claim; structural; siting; warmth; medicine, vaccine product, dose, schedule or diagnosis; banned term, in a fixed order; a single money figure or lone case value cannot arise under slots (no single-value slot, checked by the build; a figure Claude writes is a number) and is reported as its own category showing 0; VER-003 exercises every category | ADR-004 "Outcome and reasons"; "Deployment" (the VER-039 run) |
| F-078 (low) which rules still see allow-list and ordinal-phrase words was not stated | Those entries, and passed ordinal timings, are taken out for the ordinal judgement and number read only, each leaving a word gap; the markers, trigger and laying-end match, every (4) list and the promise search read the reply's own words, so no entry can hide a listed word; the build shows komy any listed word inside an offered entry; VER-003 holds a made-up entry with a dose word | ADR-004 (3.2), (3.3) |
| Observations | Section end read as the end of the text for sentences, so a trigger in one section never reaches a timing in another (ADR-004 (3.1), unchanged); readiness wording updated; list-entry approval capacity left for the lead to confirm when first entries are offered | "Readiness for design review" |

## Changes in pass 025
**Pass 025 (requirements v035; candidate for design v025).** Design v024
otherwise unchanged. Applies the eight points of `03-options.md`, "Gate 3
check against requirements v035". Pass 026 is the rework after review
design-024 (above); nothing else changed.

| Item | Change | Where |
| --- | --- | --- |
| Inputs | Requirements v035 for the impact set (FR-003, NFR-006, VER-003, VER-039, BR-002, RISK-003, RISK-012); DEC-045 decided; design-time read of the check at 5703c28 | 04 header; "How the decisions and observations land"; trace rows FR-003, NFR-006; 03 Gate 3 check |
| DEC-033 against Q-184, Q-185 | Main choice kept; record reissued as DEC-045 with the instruction choice; komy decided Option A (user-turn:2026-12-18/Option A (Recommended)) and DEC-033 is superseded; ADR-023's governing decision is DEC-045 | `decisions/DEC-045.md`; 03; ADR-023 Governing-decision, Context, (2); ADR-006 |
| Q-211, Q-212 | Count and share markers a fixed, add-only refusing set (Q-211, user-turn:2026-12-18/Fixed, add-only (Recommended)); trigger words of both languages read in every sentence (Q-212, user-turn:2026-12-18/Yes, both (Recommended)) | ADR-004 (3.3) (b), (3.4); "Delegated to implementation" |
| Ordinal rule (Q-184, Q-185, Q-198 to Q-201) | Approved time-word timings and approved ordinal phrases and step openers pass; every other ordinal refused, judged in a fixed order with sub-reasons (a) to (e); fixed count and share markers for (b) | ADR-004 (3.2), (3.3) |
| Trigger and laying-end list (Q-204 to Q-207, Q-210) | Four groups and short forms, starting empty; gate per language at every check; whole-word and marked word-part matching; a single line break read as a space; sentence splitting with approved short forms; any money-marked slot makes a money sentence | ADR-004 (2), (3.1), (3.3), (3.4), (3b); "Integrations and public contracts" (reply layout, reviewed word lists) |
| One-line rule (T-069, Q-202) | Every list that lets words through (allow-list, time word with its ordinal, ordinal phrases, safe phrases) matches within one line; the release's safe-phrase match must change to it; reason "entry across a line" for reporting | ADR-004 (3.2), (3b), (4), "Outcome and reasons" |
| Q-197 (T-067) | ADR-004 (4) amended: safe phrases set aside before the profit, income and price promise search only; no other rule uses them; a promise elsewhere still withheld | ADR-004 (4) |
| Reviewed lists as data | Per-entry approval reference, empty start, build refusal of an unapproved entry, fingerprint, NFR-006 rerun on any change, VER-039 rerun before launch | ADR-004 (3b); "Integrations and public contracts"; "Delegated to implementation"; 05 classification and lineage |
| VER-039 | Report adds list fingerprints, ordinal sub-reasons, the word next to each (a) refusal, shown ordinal timings with table match, and the tester's marking; still no reply text | "Deployment" (the VER-039 run); ADR-004 "Outcome and reasons" |
| NFR-006 set | Built to v035; ordinal-timing bad texts move to the must-show side on approval; texts needing an unapproved entry join on approval; VER-003 also runs a made-up test list of the proposed first entries | ADR-004; trace row NFR-006 |
| RISK-003, RISK-012 | Design rows follow the v035 wording; treatment and what remains changed, marked for komy's re-acceptance; new failure-mode row for a list entry without approval or an open gate | 05 "Requirement risks after design", "Failure modes" |
| Plain words and questions | Pass-025 paragraph for komy; DEC-045, Q-211 and Q-212 answered with receipts; Q-197 answered with the design | "In plain words, for komy"; "Questions for komy" |

## Changes in pass 023
**Pass 023 (Q-175 "Housekeeping" and komy's confirmations of
2026-12-15).** Pass 022 otherwise unchanged.

| Item | Change | Where |
| --- | --- | --- |
| Q-175 "Housekeeping" (with Q-088 A) | The restore runbook `docs/runbooks/restore.md`, which I-001 also changes, joins I-002's shared files; the planner's restore steps go into it as I-002's own added lines, with their place and order stated by the design | ADR-018; "Deployment"; "Order of edits to shared files"; "Rollback" |
| Q-195, Q-196 | komy's confirmation of readings 59 (b), 59 (d) and 64 (a) to (f) recorded; no design change | "Notes for the lead"; "Questions for komy"; "Readiness for design review" |
| design-022 F-075 (medium) | The planner block now sits in the runbook's "## Restore" list after step 4 and before step 5 (start the worker, then the web process); its first line turns the planner switch off or confirms it off there; restore step (1) is written as that act; "Order in a restore" names the point and says the switch does not stop the background jobs (step (2) repairs what they leave); the proof checks the block's place and first line. Still one block, added lines only | "Rollback"; "Order of edits to shared files"; ADR-018 |

## Review design-022 findings
Each finding of review design-022 (on design v023), by number. No finding
is disputed.

| Finding | Resolution | Where |
| --- | --- | --- |
| F-075 (medium) the runbook block turned the switch "off" only after the runbook had started the web process | The one block is placed in the runbook's "## Restore" list after step 4 and directly before step 5 ("start the worker, then the web process"), still added lines only and one block; its first line turns the planner switch off or confirms it off, after the database restore and before step 5, and keeps it off until planner step (7); planner steps (2) to (7) run after step 5 with the planner closed. "Order in a restore" names that point and does not rely on the switch to stop the background jobs, which run from step 5 in every switch state (ADR-014; step (2) repairs the state they leave). The proof checks the block's place before step 5's line and its first line. The observation on I-001's later merge is answered in "Place in the file": the file order of I-001's lines and the planner block does not matter while the planner block stays before step 5's line | "Rollback" ("Place in the file", "Order in a restore", "Proof", step (1)); "Order of edits to shared files"; ADR-018 |

## Changes in pass 022
**Pass 022 (komy's answers of 2026-12-14).** Pass 021 otherwise unchanged.

| Item | Change | Where |
| --- | --- | --- |
| Q-193, Ruling B | Ruling A removed; the request sends no house length, width or height (the number of houses per type stays), asks for no numbers and no regular post or rafter row; the band carries `picture.band_not_your_size`; VER-216 (5) checks no request holds a house size | ADR-022 Context, (2), (6), Consequences; ADR-020 (5); "Integrations and public contracts"; context diagram; BR-003 trace row; RISK-227; VER-216 (5); `05` privacy lines |
| FR-024 | Judged: no requirements change needed (the field list is a ceiling); the Example's "holds the sizes" is stale, proposed as a non-blocking correction for the data-owner | "Questions for komy" |
| Wording list | The third new line, `picture.band_not_your_size`, is now needed | Wording-list row; "Questions for komy" |
| SPIKE-013 | Re-sample shown to komy, "Looks right": the look condition passed; the measured conditions of ADR-011 (6) still to show before design approval | ADR-011 (6); "Spikes placed" |
| SPIKE-012 | Runs the Ruling B request only | "Spikes placed" |

## Changes in pass 021
**Pass 021 (DEC-044 Option A, decided by komy as product-owner on
2026-12-14; gate 3 reopened from the SLICE-010 sitting).** Design v020
otherwise unchanged.

| Item | Change | Where |
| --- | --- | --- |
| Exact drawing's look | The restyle komy saw in SPIKE-013, kept with all its fixed rules (colour and shading, corrugated roof, mesh, block wall, timber only at corners, door, eave and ridge, textures with no size and the texture line, no-source parts dashed with no fill, grey print, tank and feed bags as size-less symbols with the symbol line, no birds), made bigger and bolder (full width, outlines at least 2 px, timber at least 3 px, bold names, labels at least 13 px at 360 px); the "plainer" consequence revised | ADR-011 Context, (8), Consequences |
| Fill fault | SPIKE-013's `.ol{fill:none}` rule hid every face fill: fill rule (no outline or line style sets a fill) and a test of the fill in effect on every solid face | ADR-011 (8a), (7) (viii) |
| Tests | VER-034's test gains checks (iv) to (xiv): geometry unchanged by the look, added objects, fixed lines, no birds, face fills, grey values, frame without spacing, texture tile size, symbols, no-source parts, bigger and bolder | ADR-011 (7) |
| Sample before approval | SPIKE-013 re-sampled, bigger and bolder, under a stand-in picture placed as on step 2, shown to komy | ADR-011 (6); "Spikes placed" |
| Picture instructions | Fixed per-type feeders, drinkers and birds; photo-like view with wooden frame, floor not crowded; FR-024's field list and the byte-identical rule unchanged | ADR-022 (2) |
| Q-193 | Both rulings designed: A keeps sizes with the line and band; B sends no sizes, asks for no numbers and no regular post row, and a "not your size" band line | ADR-022 (6); "Questions for komy" |
| Step 2 layout | Picture 1 large directly above the drawing with a bold band carrying the illustration-only line, pictures 2 and 3 smaller below it, missing-picture notices below the drawing; same files at most 300 KB, pictures 2 and 3 lazy-loaded | ADR-020 (5); ADR-023 (1); flow 4 |
| Wording list | Two new drawing lines; per-type feeder, drinker and bird names; the Ruling B band line only if B | "Integrations and public contracts" wording-list row; "Questions for komy" |
| Risks | RISK-018 row treatment and remains updated; new RISK-227 (post spacing read from a sized picture), residual, risk-owner; RISK-001 row adds the drawing's frame and symbol rules | 05 |
| Spikes | SPIKE-012 extended for the new instructions and Ruling B; SPIKE-013 recorded and re-sampled | "Spikes placed" |

**Delivery note (no delivery edit here).** DEC-044 Option A moves SLICE-011
and SLICE-012 straight after SLICE-010's drawing work (they stay orders 11
and 12; SLICE-012 cannot skip SLICE-011, because the picture pot shares
its money lock); the restyle of ADR-011 (8) belongs to SLICE-010's
drawing work. The delivery map is changed
at its own gate.

## Changes in pass 020
**Pass 020 (review design-019).** Nothing else changed.

| Item | Change | Where |
| --- | --- | --- |
| F-074 placeholder bounds | Height order D < H < E < R; defaults as in pass 019; each placeholder moved into [L + m, U − m] (m = 0.05 W), L and U the nearest drawn values below and above, worked in the order E, R, H, D; one-sided bounds apply alone; door width 0.25 W and footbath (door width by 0.15 W) unchanged | ADR-011 (3a) |
| No room | The build works every placeholder for each type and width; stored heights out of order or an empty interval fail the build and are refused at startup | ADR-011 (3a); ADR-003 (9) |
| Fixtures | Layers at 3 m and 9 m, eave "no source", ridge, door and dwarf wall sourced: 1.5 raised to 2.15, 4.5 lowered to 3.55; a 3 m variant with ridge 2.2 refused | ADR-011 (7) |
| Header | Line 11 now reads as the pass-018 history | 04 header |
| Materials | A materials figure needing a no-source part shows the no-figure line; slicer note for a joint materials-and-drawing fixture | ADR-003 (9) |
| Receipts | Q-191 and Q-192 cited with their recorded receipts | 04 header; ADR-011 Context |

RISK-001: its pass-019 row wording ("drawn dashed with no size and
labelled not to scale"; "may still read a size off a dashed part") still
describes the result exactly, so it does not change in pass 020; it
still needs komy's re-acceptance in its pass-019 wording.

## Review design-018 findings
Each finding of review design-018 (on design v018), by number, with where
it is resolved in pass 019. No finding is disputed.

| Finding | Resolution | Where |
| --- | --- | --- |
| F-073 (low) how a "no source" house part is drawn was undefined, contradicted ADR-011 (7) and brought back the scale problem | Put to komy as product-owner and answered as Q-192 ("Draw it, mark it not to scale"). One fixed rule: dashed outline, no fill, every dependent edge dashed, no dimension line or size, label `drawing.part_not_to_scale` (new two-language line for komy's reading), placeholder extent fixed from the stored width and drawn values, never stored or shown as a number; ADR-011 (7) carries the exception and how VER-034 is met (no size of the part is shown); made-up fixture with a no-source layers ridge height; the RISK-001 row reworded and marked for re-acceptance | ADR-011 (3), (3a), (7); "Integrations" wording-list row; trace FR-022; 05 RISK-001 row |
| Observations | Materials quantities use the same stored house-parts values as the drawing; part sizes are kept out of the picture request and the house-details fingerprint; SPIKE-010 proves the seven labels on the smallest house (note for the slicer); Q-191 cited for the reopen choice | ADR-024 (1a); SPIKE-010 row; ADR-003 (9), ADR-011, ADR-024 |

## Changes in pass 019
**Pass 019 (review design-018; komy's Q-192, user-turn:2026-12-13/Draw
it, mark it not to scale; Q-191 cited for pass 018's choice).** Nothing
else changed.

| Item | Change | Where |
| --- | --- | --- |
| F-073 no-source part | Fixed rule in ADR-011 (3a): plain dashed outline, no fill, every edge depending on it dashed, no dimension line, no size; label = part name + `drawing.part_not_to_scale` (proposed English "No reliable published figure was found. Not to scale."; Swahili by the translator, lawyer-checked; joins the wording list for komy's approval); drawn extent fixed: eave 0.5 W, ridge max(0.75 W, drawn eave + 0.25 W), dwarf wall min(0.15 W, half the drawn eave), door 0.25 W wide by min(0.4 W, 0.9 x drawn eave) high, footbath 0.25 W by 0.15 W (W the stored house width); never stored, labelled or printed as a number | ADR-011 (3), (3a); "Integrations and public contracts" (wording list) |
| ADR-011 (7) and VER-034 | Exception: a no-source part shows no size, so "every size on the drawing equals the table outputs" holds; the test checks no number or dimension line, the label in the page's language, the dashed style and the fixed extent; made-up fixture: a test-only house-parts version with the layers ridge height "no source", a confirmed 300-layer plan, shown and printed, both languages | ADR-011 (7) |
| RISK-001 | The pass-018 note's claim ("every size a table output") no longer holds on this path; the 05 row's treatment and "What remains" are reworded; requirement node unchanged; marked for komy's re-acceptance as risk-owner | 05 "Requirement risks after design" |
| Observation: materials | Materials quantities that depend on the part heights or sizes use the plan's stored house-parts values, never their own | ADR-024 (1a) |
| Observation: pictures | Part sizes not added to the picture request or the house-details fingerprint (ADR-012 (5)), so a house-parts refresh makes no picture remake | ADR-024 (1a) |
| Observation: SPIKE-010 | Note for the slicer: the proof uses all seven size labels on the smallest house, plus one dashed not-to-scale part | "Spikes placed" |

## Changes in pass 018
**Pass 018 (stop S9 on TASK-025; komy's choice of 2026-12-13, "add them
to the tables properly").** At base 4aedfda the made-up house table
(`apps/planner/made_up_tables/house_sizes.csv`) and the plan row hold
only each type's width, smallest and largest length and step; the eave,
ridge and dwarf-wall heights and the door and footbath sizes that
ADR-011 (3) draws were in no table and no stored output (the designer
read the clone at 4aedfda). Nothing else changed.

| Item | Change | Where |
| --- | --- | --- |
| Table | A house-parts table linked to the house table, keyed by type and house width, holds eave height, ridge height, dwarf-wall height, door width and height, footbath length and width, each with low, typical and high ends and a `use` column; its own source and approval records, enforced as for every table; a fixed item list, any other item refused by the loader, so no beam or post size, post spacing, foundation depth or roof strength (Q-122); the build fails if any width the house table can give lacks a row for any item; made up and marked unchecked on test copies (CON-004), real values only with sources and komy's approval | ADR-003 (9); 05 "Data concepts", "Lineage and quality" |
| Engine | Each house design's overall length and width and these part sizes are stored in the engine's outputs, with the table versions used; a value recorded as "no source" is stored as such | ADR-024 (1a), (8); 05 "Data concepts" (Plan) |
| Drawing | ADR-011 reads the part sizes only from the stored outputs, never from a table; a "no source" part is drawn at a neutral proportion with its name and the no-figure line; its test compares every label and drawn height with the stored values and those with the table version the plan records (the way VER-034, a requirements check left unchanged, is met) | ADR-011 (1), (3), (7), Context; trace rows BR-003, FR-022 |

No RISK node's wording changes in pass 018: RISK-001's and RISK-008's
treatments (no structural input; every size a table output) already
cover the new values. (Corrected in pass 019, design-018 F-073: the
no-source path made that claim untrue for RISK-001, whose row is
reworded and marked for re-acceptance.) The one design addition beyond komy's three
points is the "no source" display of a part size, which follows ADR-003
(3) and BR-002 (no number without a source).

## Changes in pass 017
**Pass 017 (review design-016).** Nothing else changed.

| Item | Change | Where |
| --- | --- | --- |
| F-072 (low) layout refusals and no-reply fixtures | The check returns a reason for a reply whose layout does not parse, first in a fixed reason order; VER-039's reason list is read as not complete. The VER-039 run gives every fixture, per language and step, one outcome (shown, refused with reason, or no reply with its class: time budget used up, short failure after its retry, lasting refusal, spend limit); no-reply fixtures are named, counted separately as "no reply", kept out of the refused share and never dropped; time-budget and short-failure fixtures are sent once more at the end of the run; any fixture still without a reply makes the run incomplete, never counted for LP-P5, rerun in full with a fresh key; a fixture failing again goes to komy by name and the lead routes it as a defect against NFR-002 or ADR-006. The report shows, per language and step, the fixture total equal to shown plus refused plus no reply, which VER-205 inspects | ADR-004 Decision; "Deployment" Keys; 05 VER-205 |
| Observation: deployment diagram | The Anthropic arrow reads "production only; VER-039 runs from a closed test copy, DEC-042" | "Deployment" diagram |
| Observation: RISK-012 "What remains" | Names the larger v029 remainder: a higher share of good replies withheld than the fixed set shows, no pass mark, measured by VER-039 and judged by komy (Q-187), beside RISK-205 | 05 RISK-012 row |
| Observation: ADR-006 Links | RISK-208 and VER-039 added | ADR-006 |
| Observation: English allow-list | Whether "once" and "at once" state an amount or join the allow-list is decided in the allow-list review; the NFR-006 set then holds an English case of that decision | ADR-004 (3a) |
| Observation: broiler label at day 42 | Put to komy and answered as Q-188 ("about week 6"): labels count week 1 as days 1 to 7 after the arrival, and months alike (month 1 is days 1 to 365/12), with a day-0 sale in week 1 and month 1; a first sale on day 42 is week 6; labels only, so the count's event months, payback, dip sentence and restock X are unchanged | ADR-017 (13); 05 VER-214 (7); "Questions for komy" |

The RISK-012 row in `05` is a design treatment row; the requirement node
RISK-012 is unchanged. No RISK node's wording changed in pass 017;
RISK-208 keeps its pass-016 wording, still awaiting komy's acceptance.

**Pass 016.** Design v015 updated for requirements v029 and DEC-042, by the seven points
of `03-options.md`, "Gate 3 check against requirements v029". Nothing
else changed; historical notes about v026 and earlier passes stay as
written.

| Point | Change | Where |
| --- | --- | --- |
| 1 Inputs and traceability | Requirements v029 and DEC-042 in the header and inputs; rows for Q-180 to Q-186, F-089, VER-039 and DEC-042 in "How the decisions and observations land"; trace rows FR-003, FR-019, FR-020, NFR-002, NFR-006, CON-004; `05` header | 04 header, tables; 05 header |
| 2 ADR-004 (check) | Context restated for v029 FR-003; (3) refuses ordinals in English and Swahili in any sense and expressions built on one, with no step-number exception inside Claude's text; (3a) a reviewed allow-list for fixed expressions stating no amount and holding no ordinal ("mara moja") and number-looking words stating no amount; the check returns its refusal reason for VER-039; the NFR-006 set rebuilt for v029; the instructions ask for no ordinals (ADR-023 (2), ADR-006); `05` lineage line aligned | ADR-004, ADR-023 (2), ADR-006; 05 "Lineage and quality" |
| 3 ADR-023 (1), (5) | The "not enough" top line's money range: on step 1 no month or flag, both once with the same range in the budget check; on step 2, shown and printed, "Last checked in [month]" and the old-range flag beside it | ADR-023 (1), (5) |
| 4 ADR-017 (13) | Label month: the month (broilers: the week), counted from the first birds' arrival, in which the typical first sales fall (layers 5, kienyeji 6, broilers week 6); kept apart from the restock X; VER-214 (7) pins the labels | ADR-017 (13), Context; 05 VER-214 (7) |
| 5 NFR-002 | Step 1 timing and SPIKE-011's step 1 runs include cut-plan submits | trace row; "Observability"; "Capacity" (Time); SPIKE-011; ADR-006 |
| 6 VER-039 under DEC-042 Option A | "Deployment" Keys and ADR-006 extended to the VER-039 run; TB-5; test cost line in "Capacity"; the run in "Rollout" step 6; VER-205 extended; RISK-208's treatment adds the run and its leak case; a retention row and a threat row in `05` | 04 "Deployment", TB-5, "Capacity", "Rollout"; ADR-006; 05 VER-205, RISK-208, retention and threat tables |
| 7 RISK-012 | Requirement node unchanged; its row in `05` "Requirement risks after design" cites VER-039 as a pre-launch measurement; Q-187 stays with the risk-owner | 05 RISK-012 row |

**Residual risks whose treatment wording changed in this pass:** RISK-208
(design-stage node; treatment now covers the VER-039 run and a leaked
test key), acceptance owner risk-owner (komy); komy's earlier acceptance
of its v015 wording does not carry over. RISK-012's requirement node is
unchanged (komy's acceptance stands); only the design's treatment row
gains the VER-039 citation, which the lead may judge whether to put to
komy with RISK-208.

## Readiness for design review
Every approved requirement has a design answer and a check; the six Gate 4
observations from requirements-021 are answered; every decided Gate 3
record, DEC-039 included, has its ADR; the Gate 3 check against v026
led to komy's Option C choice for the picture budget (KES 10,000), which
ADR-019 and the figures follow, and DEC-041, its corrected record, is
decided; the questions raised are answered (Q-164 to Q-167, Q-169 to
Q-174), with readings 59 (b), (d) and 64 (a) to (f) confirmed by komy on
2026-12-15 (Q-196, Q-195); every finding of design-010 to design-013 has a resolution
above; the design is built against approved
requirements v029 with nothing held back for a reopen, and DEC-042,
decided, is built into "Deployment", VER-205 and RISK-208 (pass 016).
Before design approval komy, as
risk-owner, must accept the design risks, including those whose wording
changed (listed in `05` "Requirement risks after design" and the RISK
nodes; in pass 016, RISK-208), and RISK-006 and RISK-020 again for their
v026 wording, kept unchanged in v029.
Pass 021: DEC-044, decided, is built into ADR-011, ADR-020, ADR-022 and
ADR-023. Pass 022: komy answered Q-193 (Ruling B, kept in ADR-022 (6))
and found the SPIKE-013 re-sample's look right. Before design approval:
the measured conditions of ADR-011 (6) are shown as evidence, komy
approves the three new lines with the wording list, and komy, as
risk-owner, accepts RISK-018 and RISK-001 in their pass-021 row wording
and RISK-227 in its pass-022 wording.
Pass 025 (requirements v035): built for the ordinal rule, the reviewed
lists, the one-line rule, Q-197's ADR-004 (4) wording and VER-039's
report. DEC-045 is decided (Option A) and governs ADR-023; DEC-033 is
superseded; Q-211 and Q-212 are answered and built in ADR-004 (3). Pass
026 resolves review design-024 F-076 to F-078 ("Review design-024
findings"), pass 027 resolves design-025 F-079 ("Review design-025
findings"), pass 028 resolves design-026 F-080 with its two
observations ("Review design-026 findings") and pass 029 resolves
design-027 F-081 with its two observations ("Review design-027
findings"), pass 030 resolves design-028 F-082 and F-083 ("Review
design-028 findings"), and pass 031 resolves design-029 F-084 ("Review
design-029 findings"). From pass 025 on, the design is built against approved
requirements v035 for its impact set (v029 word for word elsewhere), and
every finding of design-010 to design-029 has a resolution above. Earlier
items already recorded in MANIFEST.md: RISK-001, RISK-018 and RISK-227
accepted (user-turn:2026-12-14/Accept all three (Recommended), with the
design v022 approval), and ADR-011 (6)'s measured conditions made
must-pass conditions of the building task in that approval. Before design
approval: komy answers Q-197 by approving or changing the ADR-004 (4)
wording; as risk-owner, accepts the RISK-012 row in its pass-031 wording
(which adds the whole-reply and number-in-letters refusals and their
cost) and the RISK-003 row in its pass-031 wording (which adds the
word-in-between leak and the narrow number-in-letters forms still let
through); and, unless the lead finds his record elsewhere,
approves the two drawing lines `drawing.textures_material_only` and
`drawing.symbol_not_to_scale` with the wording list (the band line was
read in his Q-193 answer). Pass 032: DEC-046 is decided (Option A,
gpt-image-2.6-flare) and governs ADR-022; DEC-035 is superseded for its
model choice only; Q-214 and Q-215 are answered and built into ADR-022
and "Spikes placed". Before design approval komy, as risk-owner, decides
on the new RISK-228 (Residual: yes). Pass 033 resolves design-031 F-085
and F-086 ("Review design-031 findings"); before design approval komy,
as sponsor, answers the blocking Q-216, and, as risk-owner, decides on
RISK-217 and RISK-228 in their pass-033 wording; the lead routes the
possible FR-025 and VER-037 reopen. Pass 034 carries approved
requirements v041 (Q-216 (A) to Q-222, FR-025's failed-request
assumption); Q-216 is answered and the reopen is done. Before design
approval komy, as risk-owner, decides on RISK-217 and RISK-228 in their
pass-034 wording; komy confirms the picture hold and the per-plan limit
after SPIKE-012 (Q-219, Q-220), before the first real sending. Pass 035
resolves design-032 F-087 to F-089 ("Review design-032 findings"); RISK-217
is reworded again, so komy's risk-owner decision is on its pass-035
wording. Pass 036 resolves design-033 F-090 to F-092 and sweeps every
design file ("Review design-033 findings"); RISK-217 and RISK-228 are
unchanged in this pass. Pass 039 builds komy's Q-228 answer (ADR-014's
three refusals, ADR-025) against approved requirements v041 unchanged;
before design approval komy, as risk-owner, decides on the new RISK-229
and RISK-230 (Residual: yes), and, as sponsor, the packet's allowance for
the one `config/settings/base.py` line follows CON-001. Pass 040 resolves
design-037 F-094 to F-096 and two observations ("Review design-037
findings") against requirements v041 unchanged; RISK-229 is reworded, so
komy's risk-owner decision is on its pass-040 wording, with RISK-230
unchanged. Pass 041 resolves design-038 F-097 ("Review design-038
findings") against requirements v041 unchanged; RISK-229 (5) is reworded
with the per-worker and site-wide numbers, so komy's risk-owner decision
is on its pass-041 wording, with RISK-230 unchanged. Ready to
freeze for architecture review once
the lead's structural check passes.
