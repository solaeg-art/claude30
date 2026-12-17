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

**Outcome (recorded 2026-12-11; added at Gate 4, pass 010).** komy decided:

| Id | Decided option | Governs at Gate 4 |
| --- | --- | --- |
| DEC-035 | A, OpenAI gpt-image | ADR-022 |
| DEC-041 | Proposed: the corrected reissue of the picture-budget record in which komy chose C, KES 10,000 a month, about 500 set-asides of KES 20, sized to the daily limit over any 7 days; same options, text matched to v026 | ADR-019 |
| DEC-036 | A, 1 month after the start | ADR-021 |
| DEC-022 | A, one month-by-month count | ADR-017 |
| DEC-024 | A, site plan and 3D-style view drawn by the planner | ADR-011 |
| DEC-025 | A, keep the privacy plumbing, rewrite the rest | ADR-018, ADR-024 |
| DEC-037 | A, tables as files, refresh as a small release | ADR-003, ADR-012 |
| DEC-031 | A, plain form checks | ADR-016 |
| DEC-032 | A, the worker makes the pictures | ADR-020 |
| DEC-033 | A, the planner writes every number | ADR-023 |
| DEC-038 | A, one shared status record | ADR-021 |
| DEC-039 | A, no backup picture company (decided 2026-12-11, Record 2) | ADR-022 (5), ADR-020 |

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
timed script can still briefly pause new plans), for komy's decision as
sponsor. Q-174 touches no other Gate 3 record: it changes when a
confirmation counts and when kept money is released, both inside the
DEC-017 ledger and the harm-pause design.

| Record | What v026 changes near it | Judgement |
| --- | --- | --- |
| DEC-017 (Claude cap ledger, Option A) | The step 2 set-aside of a plan not confirmed within 7 days is released (Q-172); a Confirm during a harm pause keeps it (Q-171); a held step 1 result keeps it until 7 days after the resume (Q-173); a late confirmer gets a room check at each press | Not affected. DEC-017 chose *where* holds and set-asides are recorded (one ledger in the platform database, under the month-row lock) against keeping them with each plan. The new rules add a release time to each set-aside and new moments to release or keep it. Under Option A they are one more field on the ledger entry and one more step inside the same locked transaction, which keeps the cap exact at every moment; under Option B they would add a third cross-database update and make the recount harder. So the new rules strengthen the reason for Option A rather than weaken it. The record's "fixed in both options" list names the releases v012 knew; the requirements, not the decision, govern that list, and ADR-007 states the v026 list |
| The picture budget (KES 6,000 a month, KES 20 a plan, chosen 2026-12-11 as room for about 300 starts a month) | Unconfirmed picture set-asides last at most 7 days, not up to 31 (Q-169, Q-170) | Re-proposed as **DEC-041**. The amounts are still implementable, but they were sized for set-asides held up to 31 days: "about 300 starts a month" now means about 300 starts in any 7 days (about 43 a day against the daily limit of 60), and sizing the pot so that unconfirmed plans can never stop new plans now costs about KES 10,000 a month, not KES 36,000. That is new information a sponsor could reasonably decide on differently. DEC-041 offers A keep KES 6,000, B lower to KES 3,000, C size to the daily limit over any 7 days at KES 10,000, and defer (equal to A with a stale reason). The KES 20 per-plan limit is unchanged in every option. komy chose Option C; DEC-041 is the corrected reissue |
| DEC-032 (the worker makes pictures) | Pictures of a plan confirmed during a harm pause are made after the resume; a late confirmer may get none | Not affected: who makes and keeps pictures is unchanged |
| DEC-033 (the planner writes every number) | The payback line puts the back-to-stay months first and names the one dipping case (Q-165 (a)); the restock deadline wording (Q-165 (b)) | Not affected: both are planner-laid fixed lines with slots, exactly the Option A pattern; Claude writes none of them |
| DEC-015 (daily limits), DEC-035, DEC-036, DEC-038, DEC-039, DEC-022, DEC-024, DEC-025, DEC-031, DEC-037 | Nothing in their subject | Not affected |

Point for the lead, not a decision: DEC-017's fixed list does not name the
7-day release; that does not change its decided option. The design's
worked figures, warnings and backstop follow Option C (KES 10,000 a
month, KES 20 a plan), the option komy chose and DEC-041 reissues.
