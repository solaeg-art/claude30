# Options analysis

> Author: system designer. Decision drivers come first, technologies second.
> Each material choice is a `decisions/DEC-NNN.md` record, proposed with
> `pex.sh propose`. Once proposed, a decision record is append-only: a
> revision is a new DEC that names the one it supersedes.
>
> **Gate 3 for the reworked planner (2026-12-11).** Inputs: approved
> requirements v022
> (sha256:504faf231a070d09ade89d453f5d87929e67ee7489988cc76be7d869ed39c45b,
> `baselines/requirements/v022/`), its evidence SRC-001 to SRC-064 (and, after
> the research request and the picture spike, SRC-065 and SRC-066), komy's
> answers Q-115 to Q-163 in MANIFEST.md, the earlier decided records, and the
> execution repository read by the designer with `git show` and `git log` at
> base 1756d3c5e3c9eb47913f6513d4eab1c386cfd8ad. The earlier Gate 3 analysis
> (against requirements v006 and v012) is frozen in
> `baselines/design/v009/artifacts/03-options.md` and is not repeated here.
> No decision is taken here: every `Human decision` field is empty. Profile
> sensitive.
>
> **Ids used in this file (Gate 4 pass 010).** Five records of this gate
> were reissued word for word with headings free of semicolons, so that
> `pex.sh decide` could take them; komy decided the reissues. This file uses
> only the reissued ids: DEC-037 (tables), DEC-031 (form checks), DEC-032
> (pictures by the worker), DEC-033 (the planner writes every number) and
> DEC-038 (one shared status record). Later, four decided records were
> reissued word for word again with only the launch-condition labels
> (LP-P...) removed from their `Links:` field, which the trace check cannot
> read: DEC-035 (picture company), DEC-036 (privacy date), DEC-037 (tables)
> and DEC-038 (one shared status record); this file cites those. The first
> issues and their supersession are recorded in MANIFEST.md "Decisions";
> they are not cited here because the design bundle snapshots every record
> it cites, and some of them carry links the trace check cannot read.
>
> **Earlier decided records, read against v022.** Still fit and govern Gate 4
> unchanged: DEC-002 (planner module inside the platform), DEC-003 (separate
> planner database with no backups; now also holds the AI pictures, DEC-032),
> DEC-007 (rule-based text check; its scope is set by DEC-033), DEC-008 (the
> "Open my plan" visit page), DEC-010 (exception path in the component check;
> extended by DEC-038), DEC-011 (Anthropic standard keeping, zero-retention
> application), DEC-012 (Claude in the page request; step 2's text is timed
> by SPIKE-011), DEC-014 (privacy rights through the link), DEC-015 (daily
> limits), DEC-016 (production switch), DEC-017 (Claude cap ledger; the
> picture budget follows the same pattern as a separate pot, sized under
> DEC-041).
> No longer fit: the earlier tables-sign-off record (its sign-off record
> names a vet or fundi before use; Q-030, Q-075, Q-118 changed that), now
> superseded, with DEC-037 governing the tables; and the separate-validator
> decision of 2026-12-10 (Option B, a copy of limits that Q-115 removed),
> now superseded, with DEC-031 governing FR-009. Superseded records are
> named in MANIFEST.md "Decisions" and are not cited here by id.
>
> **Latest check (2026-12-18): requirements v035.** Approved by komy
> (sha256:9b298bf9706d7e735ad5d31a3a38c9ebef3176169df96aaea1d02bff123f86b1,
> `baselines/requirements/v035/`). Every decided record was read against it
> in "Gate 3 check against requirements v035" at the end of this file.
> DEC-033's main choice still holds, but its recorded consequence and
> reason no longer fit komy's re-answered Q-184 and Q-185, and one new
> choice follows (what Claude is told about ordinals); both are put to
> komy as architect in **DEC-045**, which supersedes DEC-033; komy decided
> Option A on 2026-12-18 (user-turn:2026-12-18/Option A (Recommended)). The
> drivers below are unchanged; v035 adds to driver 4 the reviewed lists
> (time words, ordinal phrases, trigger and laying-end words, safe
> phrases) and the RISK-003 leak komy accepted (Q-208).
>
> **Earlier check (2026-12-12): requirements v029.** Approved by komy
> (sha256:8eea7fa145243e8878a57036c83ae48b3603c72113fb0eb796d5694b79ce664f,
> `baselines/requirements/v029/`). Every decided record was read against it
> in "Gate 3 check against requirements v029" at the end of this file. No
> decided option becomes wrong; VER-039 opens one new choice, proposed as
> **DEC-042**. The drivers below are kept as written for v022; v029 adds
> VER-039 and LP-P5's report to driver 4 and changes nothing else in them.

## Decision drivers
Grouped by the choice they decide. Ids are from requirements v022.

1. **Picture company (DEC-035).** CON-003 (one picture company, chosen after
   2 or 3 are compared on cost per picture, label quality and data keeping;
   Q-124); BR-012 and FR-024 (only the allowed fields; the farmer's browser
   never contacts the company); RISK-017 (unknown keeping, no checked
   transfer, possibly against legal advice: the shorter and more controllable
   the company's keeping, the smaller the residual); BR-015 and RISK-018
   (labels can be wrong; komy wants labelled 3D-style pictures, SRC-064);
   BR-011 and NFR-007 (a known most cost per plan); NFR-001 (each picture at
   most 300 KB); NFR-002 (pictures within 120 seconds).
2. **Picture money (DEC-041).** BR-011, FR-025, NFR-007 (a separate monthly
   budget working like the Claude cap; set-aside per plan, released after 7
   days unconfirmed in v026); RISK-020 and RISK-226 (a low
   budget stops all new plans, text included); FR-018 (at most 60 new plans a
   day bounds the worst month at about 1,800 starts); CON-006 (free to
   farmers; komy pays); the 20-a-month target (A-002).
3. **Privacy deadline (DEC-036, DEC-038).** BR-012, FR-026, RISK-017 and the
   launch precondition on the picture company (the exposure period ends at
   komy's date or 3 months after the start, whichever is earlier); BR-009 and
   the platform's own launch checks, including the Kenya-only component check
   (SRC-032); CON-001 (existing platform files change only when a packet
   allows it).
4. **Money arithmetic and tables (DEC-022, DEC-037, DEC-033).** BR-002 (fixed
   tables set every number; the AI only explains); BR-010, FR-020, FR-021
   (three cases, two-ended exceptions, the flock cycle, payback back-to-stay,
   restock; the worked fixtures must match exactly); FR-017 (each table
   version with komy's source record and approval; prices refreshed every 3
   months, Q-130); FR-003, NFR-006, RISK-003, RISK-012, RISK-016 (no wrong
   money reaches a farmer; the text check stops all bad texts and few good
   ones).
5. **Drawing (DEC-024).** FR-022, BR-003, BR-014 (exact sizes from the tables,
   named parts with overall sizes only, several houses, land outline);
   FR-019 and RISK-019 (the drawing shows a shortfall); NFR-001; CON-005;
   RISK-001.
6. **Code base (DEC-025, DEC-031, DEC-032).** CON-001 and VER-013 (base tests
   unchanged unless a packet allows); BR-005, FR-006, NFR-003, RISK-010,
   RISK-014 (privacy rules unchanged from v014: deletion, logs, no backups);
   FR-001, FR-009, BR-013 (free entry, only missing or unreadable answers and
   20 to 5,000 birds named); FR-023 to FR-025, NFR-002 (pictures made, kept
   and shown by the platform).

## Paths considered
| Path | Considered? | Summary | Decision record |
| --- | --- | --- | --- |
| Do nothing | yes, out | The existing layers-only planner refuses free entry and has no money, step 2, drawing or pictures; it cannot meet v022 (Q-115, Q-123, Q-119). Kept only as the defer consequence in each record | DEC-025 |
| Process change | yes, in part | komy's quarterly price refresh is a process (Q-130) served by a small release rather than a new editor; the picture company's privacy steps are mostly account-opening and lawyer steps, not software | DEC-037, DEC-036 |
| Reuse existing | yes, in | The planner's privacy and platform plumbing at 1756d3c is kept; the table loader, sketch and text-check slots are extended; the worker runs pictures | DEC-025, DEC-024, DEC-032, DEC-033 |
| Buy | yes, in | The AI pictures are bought per picture from one company (CON-003); a spreadsheet-formula library for money was considered and not recommended | DEC-035, DEC-041, DEC-022 |
| Configure | yes, in | The picture company's no-training, region and zero-keeping settings; the budget amounts and the privacy date as recorded settings | DEC-035, DEC-041, DEC-036, DEC-038 |
| Build | yes, in | The money count, the drawing, the step 2 layout, the picture job and the interim-status gate are built in the planner | DEC-022, DEC-024, DEC-031, DEC-032, DEC-033, DEC-038 |

## Spikes
Each is timeboxed, uses made-up data only (CON-004), and tests a falsifiable
claim. None sends anything real to any outside company.

| Id | Question (falsifiable) | Timebox | Feeds | Needs |
| --- | --- | --- | --- | --- |
| RQ-005 | Research request: for OpenAI, Google and Amazon, record as dated sources the price per picture, training use, keeping and abuse logs, zero keeping and who can get it, regions, terms and transfer clauses, and whether Kenya can open a paid account | 1 day | DEC-035, DEC-041, DEC-036 | Done: SRC-065 (low confidence; pages read through search only) |
| SPIKE-009 | With made-up fixture houses, do the candidate companies' pictures carry the requested part labels correctly, and at what cost and time? | 2 days, under USD 3 | DEC-035, DEC-041 | Done: SRC-066 (komy approved sending made-up prompts to OpenAI and Google) |
| SPIKE-010 | Can the planner draw a labelled 3D-style house view in SVG from overall sizes, under 300 KB, with no overlapping labels on a 360-pixel screen, for the smallest and largest house? Shown to komy for "appealing enough" | 2 days | DEC-024 | none; placed in `04-system-design.md` |
| SPIKE-011 | Does a Claude step 2 reply in DEC-033's layout (explanations with slots) finish within the 90-second budget in 95 of 100 made-up runs, and what does it cost at the most? | 1 day | DEC-012 (unchanged), DEC-033, NFR-002, Claude cap sizing | komy's Anthropic organization; a local spike with made-up data |
| SPIKE-013 | Added at the 2026-12-14 reopen: does a restyled exact drawing stay at most 300 KB, readable at 360 pixels and in grey print, with no post spacing or size on textures or symbols, and does komy find it appealing enough? | 2 days | DEC-044 | Done: about 14 KB a house view, "not appealing enough"; re-sampled bigger and bolder in `04-system-design.md`, shown to komy 2026-12-14: "Looks right" (look passed; measured checks of ADR-011 (6) before design approval) |
| SPIKE-012 | Added at Gate 4: does gpt-image-2 at medium quality return a compressed picture of at most 300 KB, with Swahili labels spelled right in at least 4 of 5, and does its usage field give the cost? | 1 day, under USD 3 | DEC-035 (as decided), DEC-032 | a spike key and made-up fixtures; placed in `04-system-design.md` |

## Decision records
| Id | Owner | One line | Agent recommendation |
| --- | --- | --- | --- |
| DEC-035 | product-owner | Which AI picture company makes the up to 3 pictures (Q-124) | B, Google, at proposal (low); after SRC-065 and SRC-066 the recommendation moved to A, OpenAI |
| DEC-041 | sponsor | The monthly picture budget now that unconfirmed picture money is freed after 7 days; per-plan limit KES 20 (Q-135, Q-139, Q-169); supersedes the first picture-budget record | C, KES 10,000, sized to the daily limit over any 7 days (medium) |
| DEC-036 | data-owner | komy's date for the picture company's full privacy steps (Q-136) | A, 1 month after the start (medium) |
| DEC-022 | architect | How money figures and the flock-cycle month-by-month count are worked out | A, one month-by-month count in planner code (high) |
| DEC-024 | architect | How our exact labelled drawing is produced | A, planner-drawn SVG site plan and 3D-style house view (medium) |
| DEC-025 | architect | Reuse or replace the existing planner code | A, keep the privacy plumbing, rewrite what changed, retire the refusals (high) |
| DEC-037 | product-owner | Where the fixed tables live, how sources and approval are recorded, and the quarterly price refresh | A, files with the code, per-value source record, refresh as a small release (medium) |
| DEC-031 | architect | FR-009's answer checks | A, plain checks in the form, one bird range, separate validator retired (high) |
| DEC-032 | architect | How AI pictures are requested, kept and shown | A, the worker makes them, kept in the no-backup planner database (medium) |
| DEC-033 | architect | Who puts the numbers on the plan | A, planner-made tables and fixed lines, Claude's words around them with slots (medium) |
| DEC-038 | data-owner | The picture company's interim status, the component check and the automatic stop | A, one record read by the check and the planner (medium) |
| DEC-039 | product-owner | Whether the planner has a backup picture company when OpenAI fails or refuses (from SPIKE-009) | A, no backup: a failed picture shows the measured-drawing line, as CON-003 and FR-024 require (high) |
| DEC-042 | data-owner | Where and with which key VER-039's real Claude replies are made before launch (added for requirements v029) | A, a closed test copy run by the building team, a separate test workspace and key given per run and removed afterwards (medium) |
| DEC-044 | product-owner | How farmers get a photo-like, appealing picture of the house while the drawing to build from stays exact (gate 3 reopened 2026-12-14 from the SLICE-010 sitting; replaces the earlier drawing-look record) | B, a checked library of per-type pictures (medium); komy decided A, per-plan AI pictures sooner, the first shown big above the exact drawing, which is restyled bigger and bolder |
| DEC-045 | architect | Who puts the numbers on the plan under v035, now that listed ordinal timings and phrases may stand in Claude's text, and what Claude is told about them (supersedes DEC-033; added for requirements v035) | A, the planner writes every number and Claude is still told to write no ordinal, so the listed exceptions catch only slips (medium) |

**Outcome (recorded 2026-12-11; added at Gate 4, pass 010).** komy decided:

| Id | Decided option | Governs at Gate 4 |
| --- | --- | --- |
| DEC-035 | A, OpenAI gpt-image | ADR-022 |
| DEC-041 | C, KES 10,000 a month, about 500 set-asides of KES 20, sized to the daily limit over any 7 days (the picture-budget record with its text matched to v026; decided by komy as sponsor, Record 2) | ADR-019 |
| DEC-036 | A, 1 month after the start | ADR-021 |
| DEC-022 | A, one month-by-month count | ADR-017 |
| DEC-024 | A, site plan and 3D-style view drawn by the planner | ADR-011 |
| DEC-025 | A, keep the privacy plumbing, rewrite the rest | ADR-018, ADR-024 |
| DEC-037 | A, tables as files, refresh as a small release | ADR-003, ADR-012 |
| DEC-031 | A, plain form checks | ADR-016 |
| DEC-032 | A, the worker makes the pictures | ADR-020 |
| DEC-033 | A, the planner writes every number (superseded by DEC-045 on 2026-12-18) | ADR-023 until design v024 |
| DEC-045 | A, the planner writes every number and Claude is still told to write no ordinal (decided 2026-12-18, Record 2, user-turn:2026-12-18/Option A (Recommended); added at Gate 4 pass 025) | ADR-023 (governing), ADR-004, ADR-006 |
| DEC-038 | A, one shared status record | ADR-021 |
| DEC-039 | A, no backup picture company (decided 2026-12-11, Record 2) | ADR-022 (5), ADR-020 |
| DEC-044 | A, per-plan AI pictures sooner, the first big above the exact drawing; the exact drawing restyled, bigger and bolder (decided 2026-12-14, Record 2; added at Gate 4 pass 021) | ADR-011 (8), ADR-022 (2), (6), ADR-020 (5), ADR-023 (1) |

**Answer recorded after design review design-010 (Gate 4, pass 011).**
Q-169 (sponsor, answered by komy): release the picture set-aside of a plan
not confirmed within 7 days; a farmer who confirms later gets pictures only
if the picture budget then has room. komy approved it in the Gate 2
reopens now written into requirements v026; its effect on the budget's
sizing is taken up in DEC-041 (below).

## Gate 3 check against requirements v026 (Gate 4 passes 012 and 013)
Requirements v026 (sha256:18ebe37a26c54b3a94bb2d859ed63db6f924f6ca21620acf99e66bd90a15478c,
`baselines/requirements/v026/`, approved by komy) reopen v022 for Q-165
(a), Q-169 to Q-174 and the Q-165 (b) wording; v026 adds Q-174 (a kept
Confirm whose step 1 komy's finding names does not carry over, its money
reserved until 7 days after the resume). Everything else is v022 word for
word. Each decided direction record these answers touch was read against
the change. No decided option becomes wrong or unimplementable, but the
picture-budget sizing rested on a rule v026 removed, so it was put to komy
again: he chose Option C, KES 10,000 a month. **DEC-041** reissues that
record with the same options and headings and its text corrected for v026
and review design-012 (kept money held at most about a month after the
pause ends, not after the press; a hold of about 420 to 480 plans; a
timed script can still briefly pause new plans); komy decided it as
sponsor (Option C). Q-174 touches no other Gate 3 record: it changes when a
confirmation counts and when kept money is released, both inside the
DEC-017 ledger and the harm-pause design.

| Record | What v026 changes near it | Judgement |
| --- | --- | --- |
| DEC-017 (Claude cap ledger, Option A) | The step 2 set-aside of a plan not confirmed within 7 days is released (Q-172); a Confirm during a harm pause keeps it (Q-171); a held step 1 result keeps it until 7 days after the resume (Q-173); a late confirmer gets a room check at each press | Not affected. DEC-017 chose *where* holds and set-asides are recorded (one ledger in the platform database, under the month-row lock) against keeping them with each plan. The new rules add a release time to each set-aside and new moments to release or keep it. Under Option A they are one more field on the ledger entry and one more step inside the same locked transaction, which keeps the cap exact at every moment; under Option B they would add a third cross-database update and make the recount harder. So the new rules strengthen the reason for Option A rather than weaken it. The record's "fixed in both options" list names the releases v012 knew; the requirements, not the decision, govern that list, and ADR-007 states the v026 list |
| The picture budget (KES 6,000 a month, KES 20 a plan, chosen 2026-12-11 as room for about 300 starts a month) | Unconfirmed picture set-asides last at most 7 days, not up to 31 (Q-169, Q-170) | Re-proposed as **DEC-041**. The amounts are still implementable, but they were sized for set-asides held up to 31 days: "about 300 starts a month" now means about 300 starts in any 7 days (about 43 a day against the daily limit of 60), and sizing the pot so that unconfirmed plans can never stop new plans now costs about KES 10,000 a month, not KES 36,000. That is new information a sponsor could reasonably decide on differently. DEC-041 offers A keep KES 6,000, B lower to KES 3,000, C size to the daily limit over any 7 days at KES 10,000, and defer (equal to A with a stale reason). The KES 20 per-plan limit is unchanged in every option. komy chose Option C, and decided DEC-041, the corrected record |
| DEC-032 (the worker makes pictures) | Pictures of a plan confirmed during a harm pause are made after the resume; a late confirmer may get none | Not affected: who makes and keeps pictures is unchanged |
| DEC-033 (the planner writes every number) | The payback line puts the back-to-stay months first and names the one dipping case (Q-165 (a)); the restock deadline wording (Q-165 (b)) | Not affected: both are planner-laid fixed lines with slots, exactly the Option A pattern; Claude writes none of them |
| DEC-015 (daily limits), DEC-035, DEC-036, DEC-038, DEC-039, DEC-022, DEC-024, DEC-025, DEC-031, DEC-037 | Nothing in their subject | Not affected |

Point for the lead, not a decision: DEC-017's fixed list does not name the
7-day release; that does not change its decided option. The design's
worked figures, warnings and backstop follow Option C (KES 10,000 a
month, KES 20 a plan), decided in DEC-041.

## Gate 3 check against requirements v029 (2026-12-12)
Requirements v029 (sha256:8eea7fa145243e8878a57036c83ae48b3603c72113fb0eb796d5694b79ce664f,
`baselines/requirements/v029/`, approved by komy as product-owner on
2026-12-12) change v026 in the fifteenth to seventeenth passes listed in
its "Changes in this rework": Q-180, Q-184, Q-185 (FR-003, NFR-006,
VER-003: no number of any kind in Claude's text outside a slot, ordinals
refused in any sense, "eleventh-hour" refused, "mara moja" allowed); Q-181
(a profit label names the month in which the first sales fall, counted
from the first birds' arrival; kienyeji month 6); Q-182, Q-183 and F-089
(FR-019, FR-020, VER-032: the "not enough" top line's money range carries
no month or flag on step 1, where both show once with the same range in
the budget check, and carries "Last checked in [month]" and the old-figure
flag beside it on step 2, shown and printed); NFR-002 (timed step 1 submits
include cut plans); Q-186 (VER-039, new: real Claude replies for the
made-up fixtures checked before launch, the refused share reported to komy,
LP-P5). RISK-012 is unchanged; Q-187 (risk-owner, non-blocking) asks
whether its likelihood still holds once the VER-039 report is in.

Every decided record was read against these changes. **No decided option
becomes wrong or unimplementable.** One genuinely new choice opens:
VER-039 needs real Claude requests on a test copy, which the approved
design forbids (only production holds a Claude key; test copies use the
stand-in). It is proposed as **DEC-042** (data-owner): A, a closed test
copy run by the building team with a separate test workspace and key
given per run and removed afterwards; B, the hosted test copy with the key
given only to a one-off command komy runs from the host console; defer
blocks LP-P5 and so launch. Fixed in both: made-up fixtures only, a
separate test workspace with a spend limit of about USD 20 and standard
keeping, at most about KES 1,200 a full run (designer estimate), outside
the production KES 25,000 cap, the key never in any file, log or chat.
Recommended A (medium). No other v029 change opens a choice: Q-180 to
Q-185 and Q-181 are rules the decided directions already carry, and the
label-month, flag-placement and timing changes are design detail inside
ADR-017, ADR-023 and the NFR-002 measurement.

| Record | What v029 changes near it | Judgement |
| --- | --- | --- |
| DEC-033 (the planner writes every number, Option A) | Q-180: no number outside a slot, even one equal to the tables; Q-184, Q-185: ordinals are numbers and refused in any sense | Not affected; strengthened. Option A's reason was that "nearly any number written outside a slot is wrong"; v029 makes that "any". Option B (Claude writes the numbers) would now be forbidden by FR-003 outright. The added refusals may raise the share of withheld replies (RISK-012); that is measured by VER-039 and judged by komy under Q-187, not a reason to revisit the option |
| DEC-007 (fixed rule-based check, Option A) | The number reader must also find ordinals in both languages in any sense ("first aid", "Kwanza, safisha banda", "eleventh-hour") and refuse them; "mara moja" stays allowed; NFR-006 gains borderline bad texts per language | Not affected. Option A's text speaks of comparing each number with allowed values; under v029 every number outside a slot is refused, which makes the rule-based reader simpler, and a word-list reader is the natural place for ordinals. Option B's second Claude review could only add refusals and would not help. The requirements, not the record, govern the refused kinds, as noted for DEC-017 at the v026 check |
| DEC-022 (one month-by-month count, Option A) | Q-181: a profit label names the month in which the typical first sales fall, never earlier, instead of the rounded time to first sales | Not affected: the label reads the same count's first-sales month by a different rule. ADR-017 (13) changes (below) |
| DEC-012 (Claude in the page request, Option A) | NFR-002's timed step 1 submits include plans cut to the birds that fit | Not affected: a cut plan makes the same single request after in-process arithmetic; the 90-second budget and SPIKE-011 stand |
| DEC-011 (Anthropic standard keeping, planner workspace, Option A) | VER-039 sends made-up requests to Anthropic before launch | Not affected: DEC-011 governs the live planner's workspace. The VER-039 requests use a separate test workspace with made-up data only; where and with which key is DEC-042 |
| DEC-017 (Claude cap ledger, Option A) | VER-039's cost before launch | Not affected: the ledger lives in production and counts live use; DEC-042 keeps the test spend outside it, bounded by the test workspace's limit |
| DEC-024 (planner-drawn drawing) | FR-019 changes only where the money month and flag sit on step 2 | Not affected |
| DEC-037 (tables as files) | The kienyeji label example; no change to how tables, sources or approvals are kept | Not affected |
| DEC-002, DEC-003, DEC-008, DEC-010, DEC-014, DEC-015, DEC-016, DEC-025, DEC-031, DEC-032, DEC-035, DEC-036, DEC-038, DEC-039, DEC-041 | Nothing in their subject | Not affected |

**What the Gate 4 design (v015, invalidated) must change for v029.**
Points for the next design pass, not decisions:

1. **Inputs and traceability.** Requirements v026 becomes v029 throughout
   `04-system-design.md` and `05-data-and-risk.md`; new traceability rows for
   Q-180 to Q-186 and VER-039.
2. **ADR-004 (check).** Context restated for v029 FR-003 (no number of any
   kind outside a slot); decision (3) names ordinals in English and Swahili
   in any sense, and expressions built on an ordinal, as numbers the reader
   refuses, with "mara moja" and other fixed expressions stating no amount
   allowed through a reviewed allow-list; the NFR-006 set rebuilt for v029
   (borderline bad texts per language, good texts slot-only, number-looking
   words that state no amount). The Claude instructions (ADR-006, ADR-023
   (2)) tell Claude to avoid ordinals entirely.
3. **ADR-023 (1) and (5) (layouts, print).** The "not enough" top line's
   money range carries no month or flag on step 1, where its month and flag
   show once with the same range in the budget check; on step 2, shown and
   printed, it carries "Last checked in [month]" and the old-figure flag
   beside it (FR-019, FR-020, VER-032).
4. **ADR-017 (13) (labels).** "Rounded to whole months" becomes the month,
   counted from the first birds' arrival, in which the typical first sales
   fall (layers month 5, kienyeji month 6, broilers week 6, Q-181); VER-214's
   pinned label lines follow.
5. **NFR-002 measurement.** The timing check and SPIKE-011's step 1 runs
   include cut-plan submits.
6. **VER-039, per DEC-042 once decided.** "Deployment", Keys, VER-205 and
   RISK-208's treatment extended to the VER-039 run; the run added to the
   launch-readiness step of "Rollout" and, under Option B, to "Operational
   ownership"; the test-workspace cost line in "Capacity"; a coverage row
   in `05-data-and-risk.md`. Under Option B, RISK-208's wording changes, so
   komy's acceptance of it would be needed again.
7. **RISK-012.** Wording unchanged in v029; its treatment row in the design
   may cite VER-039 as a pre-launch measurement without changing the
   requirement node. Q-187 stays with the risk-owner.

## Gate 3 check against requirements v035 (2026-12-18)
Requirements v035 (sha256:9b298bf9706d7e735ad5d31a3a38c9ebef3176169df96aaea1d02bff123f86b1,
`baselines/requirements/v035/`, approved by komy as product-owner on
2026-12-18) change v029 in the eighteenth to twenty-third passes listed in
its "Changes in this rework". The impact set is FR-003, NFR-006, VER-003,
VER-039, BR-002, RISK-003 and RISK-012. In short: komy re-answered Q-184
and Q-185, so an ordinal outside a slot passes next to a time word he
approves (unchecked against the tables, Q-184, Q-198) or inside a phrase
or step opener he approves (Q-185, Q-201); unclear ordinals, ordinals
carrying an amount or count, and ordinal timings about vaccination,
medicine or money stay withheld (Q-198 to Q-200); a reviewed trigger list
in four groups (health, money, restocking, laying-end), starting empty,
with whole-word and marked word-part entries, a single line break read as
a space, approved short forms, and no time word working in a language
until all four groups hold an approved entry, tells those sentences apart
(Q-204, Q-205, Q-207, Q-210); any money slot makes a money sentence
(Q-206); what still passes is stated and accepted (Q-208, Q-209); every
reviewed list that lets words through matches within one line (T-069,
Q-202); reviewed safe phrases are set aside before the promise search
only (T-067, Q-197, ADR-004 (4) wording left to Gate 4); VER-039 reports
ordinal sub-reasons, the words next to refused ordinals and the shown
ordinal timings against the tables; no shown-share target (Q-203). komy
accepted RISK-003 and RISK-012 in their v035 wording.

| Record | What v035 changes near it | Judgement |
| --- | --- | --- |
| DEC-033 (the planner writes every number, Option A) | Q-184 and Q-185 re-answered: listed ordinal timings and phrases may stand in Claude's text outside a slot; requirements reading (67) (f) leaves "whether that needs a new decision record" to the lead and the architect | **Main choice still fits; the record does not.** Every money figure, size, amount and table timing stays the planner's, and Claude writing the numbers (Option B) is still forbidden by FR-003. But Record 2's acknowledged consequence, "Claude writes explanation only with marked slots", and the option's reason, "nearly any number written outside a slot is wrong", are no longer true, and a new choice opens that no requirement settles: whether Claude is still told to write no ordinal (the exceptions catching only its slips) or told it may use the listed timings and phrases. That choice moves exposure between RISK-003 (unchecked timings shown) and RISK-012 (good replies refused), both accepted by komy at v035 in wording that leaves the instruction open. Proposed as **DEC-045** (architect, supersedes DEC-033): A, keep "no ordinal" in the instructions; B, allow ordinal timings with approved time words and approved phrases outside health, money and laying-end sentences; defer keeps DEC-033 with its stale consequence. Recommended A (medium) |
| DEC-007 (fixed rule-based check, Option A) | The check gains three reviewed lists that let ordinals through (time words, ordinal phrases) or withhold their timings (trigger and laying-end words, short forms), a sentence splitter, word-part matching and a four-group gate; safe phrases set aside before the promise search only | Not affected. Every new rule is a fixed, reviewed word list read the same way each time, which is what Option A chose; Option B's second Claude review would add cost and its own errors without making the lists unnecessary. The requirements, not the record, govern what the lists hold |
| DEC-042 (VER-039 run on a closed test copy, Option A) | The VER-039 report gains ordinal sub-reasons (a) to (e), the line-break reason, the words next to each refused ordinal, and a count of shown ordinal timings with their match against the tables and the tester's marking; still no reply text kept | Not affected: where the run happens and with which key are unchanged; the report's content is design detail ("Deployment", ADR-004) |
| DEC-037 (tables as files, per-value source and approval) | The reviewed lists are not tables, but each entry now joins only with komy's own word | Not affected. The design files the lists as the check's word lists already are (reviewed files with a fingerprint) and adds a per-entry approval record by analogy with DEC-037's approval files; no new choice, since the requirements fix who approves and how (entry by entry) |
| DEC-012 (Claude in the page request), DEC-011, DEC-017 | Under DEC-045 Option B the instructions grow a little | Not affected: the 90-second budget and the cap stand; any change in request size is measured by SPIKE-011 and the money settings as before |
| DEC-002, DEC-003, DEC-008, DEC-010, DEC-014, DEC-015, DEC-016, DEC-022, DEC-024, DEC-025, DEC-031, DEC-032, DEC-035, DEC-036, DEC-038, DEC-039, DEC-041, DEC-044 | Nothing in their subject | Not affected |

**What the Gate 4 design (v024, invalidated) must change for v035.**
Points for the design pass, not decisions; they are applied in design
v025 ("Changes in pass 025" in `04-system-design.md`):

1. **Inputs and traceability.** Requirements v029 becomes v035 where the
   impact set is cited; trace rows for FR-003, NFR-006, VER-039; landing
   rows for Q-184, Q-185 (re-answered), Q-197 to Q-210 and DEC-045.
2. **ADR-004 (3).** Ordinals: refused outside a slot unless (i) next to an
   approved time word, the timing not refused by (b) to (e) below, or (ii)
   inside an approved ordinal phrase or step opener; the reviewed
   time-word, ordinal-phrase and trigger lists, their entry shapes, their
   empty start and per-entry approval record, sentence splitting,
   whole-word and word-part matching, the line break read as a space for
   triggers only, short forms and the four-group gate per language; any
   money slot makes a money sentence.
3. **ADR-004 (3a) and the one-line rule.** Every list that lets words
   through (allow-list, time words with their ordinal, ordinal phrases,
   safe phrases) matches within one line (Q-202); the release at 5703c28
   applies it to the allow-list only, so the safe-phrase match must change.
4. **ADR-004 (4) for Q-197.** The safe-phrase exception: reviewed safe
   phrases holding their own negation are set aside before the profit,
   income and price promise search only, within one line; every other
   rule reads the same words; a promise elsewhere is still withheld.
5. **Refusal reasons and VER-039.** Ordinal sub-reasons (a) to (e) and the
   "entry across a line" reason; for (a) the ordinal and its neighbouring
   word; the shown-timing count with time word, event, table match and
   the tester's marking; only rules, matched words and counts kept.
6. **NFR-006 set.** The v035 bad and good texts and per-language counts;
   the v029 bad texts with ordinal timings next to a time word move to the
   side the check must show once that time word is approved (reading (67)
   (c)); any list entry change reruns the set.
7. **Instructions (ADR-023 (2), ADR-006)** follow DEC-045 Option A,
   decided by komy on 2026-12-18: no ordinal in any sense; ADR-023's
   governing decision is DEC-045. komy's answers Q-211 (count and share
   markers a fixed, add-only refusing set) and Q-212 (trigger words of
   both languages read in every sentence), both user-turn:2026-12-18,
   are built in ADR-004 (3).
8. **Risk rows.** RISK-003 and RISK-012 rows follow their v035 wording
   (accepted by komy at v035); the design-stage treatment and what remains
   change, so the rows are marked for komy's re-acceptance as risk-owner
   with the design.
