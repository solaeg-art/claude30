# Options analysis

> Author: system designer. Decision drivers come first, technologies second.
> Each material choice is a `decisions/DEC-NNN.md` record, proposed with
> `pex.sh propose`. Once proposed, a decision record is append-only: a
> revision is a new DEC that names the one it supersedes.
>
> **Gate 3 for the reworked planner (2026-12-11).** Inputs: approved
> requirements v022
> (sha256:504faf231a070d09ade89d453f5d87929e67ee7489988cc76be7d869ed39c45b,
> `baselines/requirements/v022/`), its evidence SRC-001 to SRC-064, komy's
> answers Q-115 to Q-163 in MANIFEST.md, the decided records DEC-002, DEC-003,
> DEC-006 to DEC-008, DEC-010 to DEC-012, DEC-014 to DEC-018, and the execution
> repository read by the designer with `git show` and `git log` at base
> 1756d3c5e3c9eb47913f6513d4eab1c386cfd8ad. The earlier Gate 3 analysis
> (against requirements v006 and v012) is frozen in
> `baselines/design/v009/artifacts/03-options.md` and is not repeated here.
> No decision is taken here: every `Human decision` field is empty. Profile
> sensitive; `sensitive_workflows=fail-closed`.
>
> **Earlier decided records, read against v022.** Still fit and govern Gate 4
> unchanged: DEC-002 (planner module inside the platform), DEC-003 (separate
> planner database with no backups; now also holds drawings' inputs and the AI
> pictures, DEC-027), DEC-007 (rule-based text check; its scope is set by
> DEC-028), DEC-008 (the "Open my plan" visit page), DEC-010 (exception path
> in the component check; extended by DEC-029), DEC-011 (Anthropic standard
> keeping, zero-retention application), DEC-012 (Claude in the page request;
> step 2's longer text is timed by SPIKE-011), DEC-014 (privacy rights through
> the link), DEC-015 (daily limits), DEC-016 (production switch), DEC-017
> (Claude cap ledger; the picture budget follows the same pattern as a
> separate pot, a Gate 4 matter under DEC-020). No longer fit: **DEC-006**
> (its sign-off record names a vet or fundi before use; Q-030, Q-075, Q-118
> changed that) is superseded by DEC-023; **DEC-018** (separate validator with
> its own copy of limits that Q-115 removed) is superseded by DEC-026. DEC-018
> is recorded as decided (Record 2, 2026-12-10, Option B), not merely
> proposed; once DEC-026 is proposed, komy as architect runs the
> supersession.

## Decision drivers
Grouped by the choice they decide. Ids are from requirements v022.

1. **Picture company (DEC-019).** CON-003 (one picture company, chosen after
   2 or 3 are compared on cost per picture, label quality and data keeping;
   Q-124); BR-012 and FR-024 (only the allowed fields; the farmer's browser
   never contacts the company); RISK-017 (unknown keeping, no checked
   transfer, possibly against legal advice: the shorter and more controllable
   the company's keeping, the smaller the residual); BR-015 and RISK-018
   (labels can be wrong; komy wants labelled 3D-style pictures, SRC-064);
   BR-011 and NFR-007 (a known most cost per plan); NFR-001 (each picture at
   most 300 KB); NFR-002 (pictures within 120 seconds).
2. **Picture money (DEC-020).** BR-011, FR-025, NFR-007 (a separate monthly
   budget working like the Claude cap; set-aside per plan); RISK-020 (a low
   budget stops all new plans, text included); FR-018 (at most 60 new plans a
   day bounds the worst month at about 1,800 starts); CON-006 (free to
   farmers; komy pays); the 20-a-month target (A-002).
3. **Privacy deadline (DEC-021, DEC-029).** BR-012, FR-026, LP-P8, RISK-017
   (the exposure period ends at komy's date or 3 months after the start,
   whichever is earlier); BR-009 and LP-P6 (the platform's own launch checks,
   including the Kenya-only component check, SRC-032); CON-001 (existing
   platform files change only when a packet allows it).
4. **Money arithmetic and tables (DEC-022, DEC-023, DEC-028).** BR-002 (fixed
   tables set every number; the AI only explains); BR-010, FR-020, FR-021
   (three cases, two-ended exceptions, the flock cycle, payback back-to-stay,
   restock; the worked fixtures must match exactly); FR-017, LP-P9 (each table
   version with komy's source record and approval; prices refreshed every 3
   months, Q-130); FR-003, NFR-006, RISK-003, RISK-012, RISK-016 (no wrong
   money reaches a farmer; the text check stops all bad texts and few good
   ones).
5. **Drawing (DEC-024).** FR-022, BR-003, BR-014 (exact sizes from the tables,
   named parts with overall sizes only, several houses, land outline);
   FR-019 and RISK-019 (the drawing shows a shortfall); NFR-001; CON-005;
   RISK-001.
6. **Code base (DEC-025, DEC-026, DEC-027).** CON-001 and VER-013 (base tests
   unchanged unless a packet allows); BR-005, FR-006, NFR-003, RISK-010,
   RISK-014 (privacy rules unchanged from v014: deletion, logs, no backups);
   FR-001, FR-009, BR-013 (free entry, only missing or unreadable answers and
   20 to 5,000 birds named); FR-023 to FR-025, NFR-002 (pictures made, kept
   and shown by the platform).

## Paths considered
| Path | Considered? | Summary | Decision record |
| --- | --- | --- | --- |
| Do nothing | yes, out | The existing layers-only planner refuses free entry and has no money, step 2, drawing or pictures; it cannot meet v022 (Q-115, Q-123, Q-119). Kept only as the defer consequence in each record | DEC-025 |
| Process change | yes, in part | komy's quarterly price refresh is a process (Q-130) served by a small release rather than a new editor; the picture company's privacy steps are mostly account-opening and lawyer steps, not software | DEC-023, DEC-021 |
| Reuse existing | yes, in | The planner's privacy and platform plumbing at 1756d3c is kept; the table loader, sketch and text-check slots are extended; the worker runs pictures | DEC-025, DEC-024, DEC-027, DEC-028 |
| Buy | yes, in | The AI pictures are bought per picture from one company (CON-003); a spreadsheet-formula library for money was considered and not recommended | DEC-019, DEC-020, DEC-022 |
| Configure | yes, in | The picture company's no-training, region and zero-keeping settings; the budget amounts and the privacy date as recorded settings | DEC-019, DEC-020, DEC-021, DEC-029 |
| Build | yes, in | The money count, the drawing, the step 2 layout, the picture job and the interim-status gate are built in the planner | DEC-022, DEC-024, DEC-026, DEC-027, DEC-028, DEC-029 |

## Spikes
Each is timeboxed, uses made-up data only (CON-004), and tests a falsifiable
claim. None sends anything real to any outside company.

| Id | Question (falsifiable) | Timebox | Feeds | Needs |
| --- | --- | --- | --- | --- |
| RQ-005 | Research request to the researcher, not a spike: for OpenAI (GPT Image), Google (Gemini image models on Vertex AI) and Amazon (Nova Canvas on Bedrock), record as dated SRC sources: price per picture at about 1 megapixel and the quality tiers; whether API data is used for training; keeping period and abuse-monitoring logs; whether zero keeping exists and whether a small account in Kenya can get it; where requests are handled and which regions offer the model; the data processing terms and transfer clauses; whether a paid account can be opened and billed from Kenya | 1 day | DEC-019, DEC-020, DEC-021 | The designer could not fetch these pages from this session (network refused); every such fact in DEC-019 is unverified |
| SPIKE-009 | With 5 made-up fixture plans (single types, a mix, a large flock), do the candidate companies' pictures carry the requested part labels correctly in at least 4 of 5 pictures, and is each picture at most 300 KB after compression? Count label mistakes per picture | 2 days, under KES 2,000 of picture costs | DEC-019 (company and tier), DEC-020 (per-plan limit) | komy's go-ahead to open trial accounts and send made-up fixtures (not farmer details) to 2 or 3 companies; the project's provider policy lists Anthropic only, so the lead should confirm this is allowed |
| SPIKE-010 | Can the planner draw a labelled 3D-style house view in SVG from overall sizes, under 300 KB, with no overlapping labels on a 360-pixel screen, for the smallest and largest house? Shown to komy for "appealing enough" | 2 days | DEC-024 | none |
| SPIKE-011 | Does a Claude step 2 reply in the DEC-028 Option A layout (explanations with slots) finish within the 90-second budget in 95 of 100 made-up runs, and what does it cost at the most? | 1 day | DEC-012 (unchanged), DEC-028, NFR-002, Claude cap sizing | the stand-in replaced by the real service only in a local spike with made-up data, as SPIKE-003 did for v009 |

## Decision records
| Id | Owner | One line | Agent recommendation |
| --- | --- | --- | --- |
| DEC-019 | product-owner | Which AI picture company makes the up to 3 pictures (Q-124) | B, Google Gemini image model on Vertex AI (low; confirm by RQ-005 and SPIKE-009) |
| DEC-020 | sponsor | The monthly picture budget and the per-plan picture limit (Q-135, Q-139) | B, room for about 300 starts: KES 20 and KES 6,000 (fast tier) or KES 70 and KES 21,000 (pro tier) (medium) |
| DEC-021 | data-owner | komy's date for the picture company's full privacy steps (Q-136) | A, 1 month after the start (medium) |
| DEC-022 | architect | How money figures and the flock-cycle month-by-month count are worked out | A, one month-by-month count in planner code (high) |
| DEC-023 | product-owner | Where the fixed tables live, how sources and approval are recorded, and the quarterly price refresh (supersedes DEC-006) | A, files with the code, per-value source record, refresh as a small release (medium) |
| DEC-024 | architect | How our exact labelled drawing is produced | A, planner-drawn SVG site plan and 3D-style house view (medium) |
| DEC-025 | architect | Reuse or replace the existing planner code | A, keep the privacy plumbing, rewrite what changed, retire the refusals (high) |
| DEC-026 | architect | FR-009's answer checks (supersedes DEC-018) | A, plain checks in the form, one bird range, separate validator retired (high) |
| DEC-027 | architect | How AI pictures are requested, kept and shown | A, the worker makes them, kept in the no-backup planner database (medium) |
| DEC-028 | architect | Who puts the numbers on the plan | A, planner-made tables and fixed lines, Claude's words around them with slots (medium) |
| DEC-029 | data-owner | The picture company's interim status, the component check and the automatic stop | A, one record read by the check and the planner (medium) |

Order for komy: DEC-019 after RQ-005 (and ideally SPIKE-009); DEC-020 after
DEC-019; DEC-021 and DEC-029 together; the architect records DEC-022 and
DEC-024 to DEC-028 can be decided now.
