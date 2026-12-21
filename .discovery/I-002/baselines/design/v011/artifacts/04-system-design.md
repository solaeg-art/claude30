# System design

> Author: system designer. **Gate 4 for the reworked planner**, pass 011:
> the rework of pass 010 (design v010) after review design-010
> (CHANGES_REQUESTED, F-053 to F-062), against the same approved
> requirements v022. Pass 010 was the first pass after komy reopened Gate 1
> on 2026-12-11. It replaces design v009, which was invalidated by that
> reopen and stays frozen in `baselines/design/v009/` for reference; parts of
> v009 that still hold are restated here, not referenced, so this file
> stands alone. Each finding's resolution is in "Review design-010
> findings" near the end.
>
> **Inputs.** Approved requirements v022
> (sha256:504faf231a070d09ade89d453f5d87929e67ee7489988cc76be7d869ed39c45b,
> `baselines/requirements/v022/`, approved by komy 2026-12-11 "including
> the analyst readings"); review requirements-021 (PASS) and its Gate 4
> observations; evidence SRC-001 to SRC-066 (SRC-065: picture-company facts;
> SRC-066: SPIKE-009 pictures). Decided records that govern this design:
> DEC-002, DEC-003, DEC-007, DEC-008, DEC-010, DEC-011, DEC-012, DEC-014,
> DEC-015, DEC-016, DEC-017 (earlier, still valid) and DEC-035 (OpenAI
> gpt-image), DEC-020 (picture budget about KES 6,000 a month, KES 20 per
> plan), DEC-036 (privacy steps 1 month after the start), DEC-022 (one
> month-by-month money count), DEC-024 (site plan and 3D-style house view
> drawn by the planner), DEC-025 (keep the privacy plumbing, rewrite the
> rest), DEC-037 (tables as files with a chat refresh), DEC-031 (plain form
> checks), DEC-032 (the background worker makes pictures), DEC-033 (the
> planner writes every number), DEC-038 (one shared picture-company status
> record) and DEC-039 (no backup picture company, Option A, decided by komy
> on 2026-12-11). DEC-035, DEC-036, DEC-037 and DEC-038 are word-for-word
> reissues, with only the launch-condition labels removed from `Links:`, of
> records komy decided on 2026-12-11. The earlier tables-sign-off record and
> the separate-validator decision of 2026-12-10 are superseded (their
> current successors are DEC-037 and DEC-031) and govern nothing here;
> superseded records are not cited by id, because the design bundle
> snapshots every record it cites. komy's answers Q-164 to Q-167 and Q-169
> (sponsor, the picture-pot pause) are used as recorded in MANIFEST.md. This
> design fills no human decision.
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
> KES 6,000 picture budget. A *hold* is the most a request can cost, taken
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

Money: Claude stays inside KES 25,000 a month and pictures inside about KES
6,000 a month, each kept exact the same way: every new plan keeps back the
most its step 2 text and its pictures can cost, so a farmer who got step 1
can always get step 2. If the Claude pot is full, new plans pause until
next month. The picture pot is different: under the rules you approved, the
picture money of a farmer who never confirms stays kept back until his plan
is deleted, 30 days after his last visit. So if many farmers start and few
confirm, the picture pot can stay full, and new plans stay paused, for
about a month, even across the month change. You answered this (Q-169):
free the picture money after 7 days without a yes, and a farmer who says
yes later gets pictures only if there is room then. That changes rules you
approved, so the design is ready for it but keeps it switched off until the
lead reopens those few requirements and you approve them. Your page shows
how many plans hold picture money and when the oldest is freed.

The picture company: OpenAI receives only house sizes, bird types and
numbers, part names and the county. The test copies never send it anything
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
the review's budget question (Q-169). Two answers change rules you
approved in the requirements: naming the good case in the "money comes
back" sentence with the months first (Q-165 (a)), and freeing picture
money after 7 days (Q-169). The lead will ask you to reopen those small
parts; until you approve them, the planner keeps the approved rules. Each
risk the design adds is listed in
`05-data-and-risk.md`; you decide, as risk-owner, whether to accept what is
left.

## How the decisions and observations land
| Input | Where it lands |
| --- | --- |
| DEC-035 OpenAI gpt-image (SRC-066: about USD 0.04 a medium picture, about 33 s, labels spelled right, 37 of 40 placed right) | ADR-022; "Integrations and public contracts" (picture request); "Capacity"; RISK-216, RISK-218 |
| DEC-020 about 300 starts a month: KES 6,000 a month, KES 20 a plan | ADR-019; "Money rules"; "Capacity"; RISK-217 |
| DEC-036 1 month after the start | ADR-021; flow 12; VER-217 |
| DEC-022 one month-by-month count | ADR-017; "Money rules"; flows 2 and 4; VER-214, VER-215 |
| DEC-024 site plan and 3D-style view drawn by the planner | ADR-011; flow 4; SPIKE-010; VER-034 |
| DEC-025 keep privacy plumbing, rewrite the rest | ADR-018 (kept, rewritten, added and retired parts); "Rollout"; VER-219 |
| DEC-037 tables as files with a chat refresh | ADR-003; flow 15; VER-029, VER-204 |
| DEC-031 plain form checks | ADR-016; flow 2a; VER-009 |
| DEC-032 the worker makes pictures | ADR-020; flow 11; VER-216 |
| DEC-033 the planner writes every number | ADR-023, ADR-004; flows 2 and 4; VER-023 |
| DEC-038 one shared status record | ADR-021; flow 12; ADR-010; VER-217 |
| DEC-039 no backup picture company (Option A, decided) | ADR-022 (5), ADR-020; failed pictures show the fixed line and retry at counted visits |
| Q-169 (sponsor) free unconfirmed picture money after 7 days | ADR-019 (dormant money setting until a Gate 2 reopen); flow 7; RISK-225; "Notes for the lead" |
| Observation: ready-to-lay first egg | ADR-017 (5); Q-164 (a) |
| Observation: restock month as a deadline | ADR-017 (9); Q-165 (b) |
| Observation: restock past month 36 label, and the A end for a restock the good case does not reach | ADR-017 (9); VER-214 (pinned expected lines) |
| Observation: dip sentence names the case | ADR-017 (8), ADR-023 (qualifier slot); Q-165 (a), which needs a Gate 2 reopen ("Notes for the lead") |
| Observation: case-order failure path | ADR-017 (10); flow 2; VER-215 |
| Observation: the broiler setup-dipped check is a rule check, not a full fixture | ADR-017 (11); VER-214 |
| Earlier observations: VER-028's deadline check timing and owner; LP-P10's minimum farmers and languages | VER-217; Q-166; "Operational ownership" |

## Requirement trace
Every approved requirement and requirement-stage risk, with the design
element that answers it and the check that proves it. VER-2xx ids are
design-stage checks in `05-data-and-risk.md`.

| Requirement | Design answer | ADR | Verification |
| --- | --- | --- | --- |
| OUTCOME-001 20 step 2 plans a month; harm guardrail | FR-010 count; harm pause over new plans, step 2 and pictures | ADR-012 | VER-018, VER-024 |
| BR-001 warning everywhere | Fixed warning on step 1, step 2, drawing, every picture block and the print layout, from the approved texts, never AI text | ADR-023, ADR-011 | VER-002, VER-005, VER-017, VER-034 |
| BR-002 tables set every number | Engine and money count over approved table versions; Claude writes slots only; estimate line and materials label shown while LC-1, LC-2 records are absent | ADR-003, ADR-017, ADR-023, ADR-024 | VER-002, VER-016, VER-029, VER-214 |
| BR-003 parts and overall sizes only | Tables hold no structural value; the drawing code has no input for one; structure note fixed | ADR-011 | VER-034 |
| BR-004 step 2 only after yes | Plan states; pictures queued only by a step 2 admission | ADR-020, ADR-012 | VER-005, VER-035 |
| BR-005 nothing identifying; deletion; no platform copy after 31 days | Unchanged privacy plumbing; pictures in the planner database, deleted with the plan; picture addresses always 200 | ADR-001, ADR-002, ADR-005, ADR-020 | VER-004, VER-006, VER-019, VER-022, VER-201 |
| BR-006 Claude cap exact | Claude pot: one locked check, holds, set-asides, re-valuation | ADR-007 | VER-008 |
| BR-007 privacy rules, exception, terms | Notice, rights section, inventory exception, LP-P7 record | ADR-008, ADR-009, ADR-010 | VER-020, VER-028 |
| BR-008 county note, no siting | County note fixed on every page and the drawing; siting word list | ADR-004, ADR-023 | VER-017, VER-026 |
| BR-009 public only after LP-P3 to LP-P10 | Production switch; startup checks; status record gate | ADR-014, ADR-021 | VER-028, VER-204 |
| BR-010 money as dated ranges, cases, cycle, payback, restock | The money count and its readers; fixed lines laid out by the planner | ADR-017, ADR-023 | VER-032, VER-214, VER-215 |
| BR-011 picture budget like the cap | Picture pot under the same month-row lock | ADR-019 | VER-037 |
| BR-012 picture company gets only allowed details; lighter treatment until a deadline | Picture request builder; status record; automatic stop | ADR-022, ADR-021 | VER-036, VER-038, VER-217 |
| BR-013 honest advice instead of refusals | Form never refuses land or money; how-much-fits cases | ADR-016, ADR-024 | VER-025, VER-031 |
| BR-014 three types and mixes, several houses | Engine per type; one house per type or several of the largest size | ADR-024 | VER-027, VER-034 |
| BR-015 build from our drawing; pictures illustration only | Drawing says "build from this"; picture line under every picture | ADR-011, ADR-020 | VER-034, VER-035 |
| FR-001 form | New form: free length, width, budget; types and numbers; per-type flock start | ADR-016, ADR-018 | VER-001 |
| FR-002 step 1 | Flow 2 | ADR-017, ADR-023, ADR-024 | VER-002 |
| FR-003 AI text checked | The check with slots, number reader, word and phrase lists | ADR-004, ADR-023 | VER-003, VER-023 |
| FR-004 private link and visits | Light page; "Open my plan" and "Confirm" move the clock; picture fetches do not | ADR-005 | VER-004, VER-012 |
| FR-005 step 2 | Flow 4 | ADR-017, ADR-023, ADR-011, ADR-020 | VER-005 |
| FR-006 deletion | Hourly sweep deletes plans with their pictures; releases both set-asides | ADR-002, ADR-007, ADR-019 | VER-006, VER-019 |
| FR-007 only allowed fields to Claude | Request builder over the new input set and table outputs | ADR-006 | VER-007 |
| FR-008 Claude pause and set-asides | Claude pot | ADR-007 | VER-008, VER-206, VER-210 |
| FR-009 missing or unreadable answers | Plain form checks; bird range read from the bird table | ADR-016 | VER-009 |
| FR-010 monthly step 2 count | Counter raised once per plan | ADR-012 | VER-018 |
| FR-011 notice before submit | Notice block with the Anthropic sentence (arrangement) and the picture-company line (status record) | ADR-008, ADR-021 | VER-020 |
| FR-012 counts and alerts | Outcome counts and alerts (a) to (c), unchanged rules | ADR-006 | VER-021 |
| FR-013 no identity; counts only | Unchanged; komy's page shows counts, picture counts and pot totals only | ADR-001 | VER-022, VER-209 |
| FR-014 harm pause, held results, notices, remakes | Flows 9, 13, 14 with pictures | ADR-012 | VER-024, VER-207, VER-208 |
| FR-015 some fit; water or power none | Same-share cut; storage and no-power rows | ADR-024 | VER-025 |
| FR-016 four extra answers | Table rows per answer and type | ADR-024 | VER-027 |
| FR-017 table versions with komy's record | Per-value source record and approval; startup refusal | ADR-003 | VER-016, VER-029 |
| FR-018 daily limits | Unchanged | ADR-013 | VER-030, VER-203 |
| FR-019 far too small | Case 3 of how-much-fits; top line and the two fixed lines | ADR-024, ADR-023, ADR-011 | VER-031 |
| FR-020 dated money ranges, old flag, no-figure line | Count carries the oldest month per figure; flag computed at view time | ADR-017, ADR-023 | VER-032 |
| FR-021 rent, lease, build | Three ways from the same count | ADR-017 | VER-033 |
| FR-022 our drawing | Site plan and 3D-style views | ADR-011 | VER-034 |
| FR-023 up to 3 pictures | Worker picture job; retries at counted visits; stop handling | ADR-020, ADR-021 | VER-035 |
| FR-024 only allowed fields to the picture company; browser never contacts it | Request builder; pictures served from the platform | ADR-022, ADR-020 | VER-036 |
| FR-025 picture budget pause | Picture pot; pause length shown honestly and signalled on komy's page; Q-169 release dormant until its reopen | ADR-019 | VER-037, VER-220 |
| FR-026 hosted test copy sends nothing real | Test copies hold no picture key; stand-in only off production, never in production | ADR-022, ADR-021 | VER-038, VER-217 |
| NFR-001 light pages | Server pages without script; drawing as inline SVG; pictures compressed | ADR-011, ADR-020 | VER-010 |
| NFR-002 result time | 90-second Claude budget; pictures in parallel in the worker; the Confirm request waits up to 110 seconds after the press for its pictures; measured as pages sent with all pictures | ADR-006, ADR-020 | VER-011, VER-216 |
| NFR-003 deletion on time | Hourly sweep in every switch state | ADR-002, ADR-014 | VER-006 |
| NFR-004 links not guessable | 256-bit token, hash stored; picture keys 128-bit, hash stored | ADR-005 | VER-012 |
| NFR-005 Claude spend within the cap | Claude pot | ADR-007 | VER-008 |
| NFR-006 check accuracy | Fixed test set in the build | ADR-004 | VER-023 |
| NFR-007 picture spend within the budget | Picture pot | ADR-019 | VER-037, VER-220 |
| CON-001 platform unchanged | Shared-file edits listed in "Order of edits to shared files"; planner tests changed only as packets name them | ADR-015, ADR-018 | VER-013, VER-211, VER-219 |
| CON-002 no banned integrations | Fixed cost lines pass the build checks; no new dependency | ADR-004, ADR-022 | VER-013 |
| CON-003 Claude plus one picture company | Two clients only; the picture client calls one configured company | ADR-006, ADR-022 | VER-007, VER-036 |
| CON-004 made-up data outside production | Test copies use both stand-ins | ADR-006, ADR-022 | VER-014, VER-205 |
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
  WK -->|house sizes, types, numbers, part names, county; production only| O[OpenAI image API]
  P -.->|alerts, counts only| KM[komy]
  BT[Building team, no production access] -->|prepares releases| KM
  KM -->|approves and puts live| P
```

## Containers and boundaries
No new deployable unit and no new process (DEC-002, DEC-012, DEC-032).

| Unit | Responsibility in this design | Owner |
| --- | --- | --- |
| Planner module (`apps/planner`, ADR-001) | Form and checks (ADR-016), engine and how-much-fits (ADR-024), money count (ADR-017), page layouts with fixed lines and slots (ADR-023), the check (ADR-004), Claude client (ADR-006), picture client and job (ADR-020, ADR-022), status-record gate (ADR-021), drawing (ADR-011), plan pages, rights, harm pause and remakes (ADR-012), sweeps, counts, komy's planner page | Building team builds; komy operates |
| Planner database (ADR-002) | Plans: inputs, engine and count outputs, results with versions used, held results, pictures and their keys, token hash, states, last visit, set-aside references; the one-row launch record (second copy of the launch time and the first real sending time, ADR-021 (2), (8)) | komy as data-owner |
| Platform database | Counters, month rows (Claude and picture amounts), the ledger of holds and set-asides for both pots, cost entries for both, exchange rate, money settings, harm pause and findings, the arrangement record, the planner's launch time and first real sending time, the 3 picture-call leases | komy |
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
| Reply layout (DEC-033) | Named explanation sections; every number as a named slot from the plan's slot list; anything else withheld (ADR-023, ADR-004) | Building team | Changes rerun the NFR-006 set |
| OpenAI image request (DEC-035) | POST to the configured images endpoint: a pinned gpt-image-2 model, `n` = 1, medium quality, landscape size, a compressed output format, and a prompt made only from the planner's fixed instructions plus house sizes, bird types and numbers, part names and county; no `user` field, no file, no other answer (ADR-022) | Building team; OpenAI | Pinned model id; a model, size or quality change is a money-settings change and reruns SPIKE-012's checks |
| Fixed tables and records (DEC-037) | CSV table files, each with name and version; beside each version a source record (per value: source id, confidence, full page or excerpt, seller or not, month last checked; feed bag size; for density, warmth and air the sources set aside and komy's reason where a seller or excerpt is the only source) and komy's dated approval naming the version's fingerprint; later checker re-checks added to the same record (ADR-003) | product-owner approves; building team files | Every change is a new version and a new approval |
| Status record (DEC-038) | A code-held record: company, RISK-017 acceptance reference, lawyer's written view reference, komy's rule (1 month after the start), and the three step references with the lawyer's finding; the launch time and first real sending time, copied in by the first release after each happens; the start is the earliest launch time held in the record or either database (ADR-021 (2)) | data-owner records through the planning team | A change is a release; the launch time is written by production itself and can never move later |
| Wording list (Q-070) | Every fixed farmer-facing line other than the translator and lawyer texts: FR-009 lines, busy and pause messages, loss and setup lines, top line and the two "not enough" lines, restock, dip and payback templates with named slots, labels, the illustration-only and failed-picture lines, the borrowed-from-layers line, the no-figure line and the old-range flag; fingerprint with komy's approval (ADR-023); an entry that changes an approved requirement rule is marked with the reopen it waits for (ADR-023 (6)) | product-owner approves | Changed entry, new fingerprint, new approval; a marked entry also needs the approved requirements version that contains its reopen |
| Alerts | `alerts.send(kind, message)`, counts only: (a), (b), (c), harm pause, resume refused or unfinished, rate unset, front-door address missing, job heartbeat, picture loop stalled, picture lasting refusal, table approval missing, case-order failure, status deadline in 7 days and stop in force, launch time not yet in the status record (daily) | Building team; komy receives | Existing function |
| Visitor address | Rightmost `X-Forwarded-For` from the trusted front door only (ADR-013) | Building team | Re-checked on the production front door (SPIKE-006) |
| Money settings | Claude model, prices and step limits; picture model, size, quality and per-picture price; "release unconfirmed picture money after N days" ("never" under v022, ADR-019); fingerprint recorded in the platform database; a change runs the re-sizing step (flow 17) | Building team; sponsor | A change is a release with the step |

## Deployment
Same image and process layout on every copy; additive migrations run as
the schema owner (existing step).

- **Planner database.** Production: its own PostgreSQL 16 server in Kenya
  with no backup, recovery archive or snapshot (DEC-003, ADR-002). Test
  copies: a second database in the existing database container. Pictures
  are rows in it (ADR-020).
- **Web process.** 2 workers with threads and a 120-second timeout from the
  environment (DEC-012); SPIKE-004 passed in SLICE-001.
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
  (VER-205).
- **Logs.** Unchanged: journal kept 5 days, no access log, redaction filter
  on Django's request and security loggers in every switch state; picture
  addresses always answer 200; the OpenAI call logs only error class,
  status and code.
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
  a different one; the picture stand-in is off; no wording entry or money
  setting waiting for a requirements reopen is in use unless its approval
  names the approved requirements version containing that reopen (ADR-023
  (6), ADR-019). A failed check keeps the planner closed.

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
  W -->|production only| AN[Anthropic API]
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
| TB-5 Platform to Anthropic | Web process | Workspace key, production only | Allowed fields only (FR-007); lasting refusals alert |
| TB-6 Claude's reply to the screen | Untrusted text | none | Layout parse, slot fill, number reader, word and phrase lists; escaped; failing text never shown |
| TB-10 Worker to OpenAI | Worker picture loop | OpenAI key with image rights, production only | Allowed fields only (FR-024); status-record gate before every request; pot check; no `user` field; TLS |
| TB-11 OpenAI's picture to the screen | Untrusted image bytes | none | Accepted only if its first bytes match the requested image format and its size is within 2 MB; stored and served as that image type with `nosniff`; never shown as HTML; the illustration-only line beside it |
| TB-7 Planner module to planner database | Server code | Planner credentials; guarded manager | No other module lists plans |
| TB-8 Platform to host | Disks and network | Host's own | No backup, archive or snapshot for the planner database (SPIKE-006) |
| TB-9 Release to production | Building team via komy | Existing release path | Startup refuses an unapproved table version, an unapproved wording list, a malformed status record, a launch-time mismatch, the picture stand-in switched on, and a wording entry or money setting waiting for a reopen that is not yet approved |

## Money rules
Two pots, one lock: both are decided in the platform database under a lock
on the current EAT month row, so a new step 1 checks both pots in one
transaction (FR-008, FR-025).

**Claude pot (DEC-017, ADR-007), unchanged rules in new names.** The month
row holds the recorded KES cost; the ledger holds holds and set-asides in US
dollars under random references, converted at komy's current rate at every
check (DEC-017 Record 2). Admission of every Claude request, in order: (0)
money-settings fingerprint equals the recorded one; (1) no harm pause open
or resuming; (2) for a new step 1, the day's overall count below 60; (3)
recorded KES + open Claude amounts x rate + new amounts x rate within KES
25,000; then write the entries and raise the day's count. Per kind: a new
step 1 holds its most-cost and sets aside step 2's most-cost; a step 2
attempt draws from what is left of its set-aside plus free room; a remade
step 1 takes only a hold; a remade shown step 2 draws wholly on free room.
Settle records the actual cost (most-cost if no reply), releases the hold,
gives back to a still-open set-aside what a failed or held step 2 drew
beyond the actual cost. A step 1 start that shows nothing releases its
set-aside at once. A set-aside is released when step 2 is shown or the plan
is deleted. Rate changes re-value at once; money-settings changes re-size
untouched set-asides or wait (flow 17). Backstop: a workspace spend limit
about a quarter above the cap.

**Picture pot (DEC-020, ADR-019).** The month row also holds the recorded
picture cost in KES and the picture budget, KES 6,000. Picture set-asides
and holds are ledger entries in KES (not dollars), so the budget, the
per-plan limit and the recorded cost are all in the unit komy set; each
picture's most-cost is converted from dollars at komy's current rate when
its hold is taken. Rules:
- **New step 1 (same transaction as the Claude check).** If the gate
  (ADR-021 (4)) says *no key*, *not yet allowed* or *stopped*, no picture
  check is made and nothing is set aside; the plan is marked "no pictures"
  for good. Otherwise (*allowed* in production, *stand-in* off it): recorded picture KES + open picture
  amounts + KES 20 within KES 6,000, else the polite pause message and no
  request of any kind; on success a KES 20 picture set-aside is written.
- **First pictures and retries.** A picture request starts only if its
  most-cost at the current rate fits in what is left of the plan's
  set-aside; the hold is drawn from the set-aside; settle records the
  actual cost and returns the rest of the hold to the set-aside if it is
  still open. If the rate or price rose so far that a picture no longer
  fits, it is not requested and counts as a failed picture (RISK-217).
- **Remade step 2 with changed house details.** Each picture request starts
  only if its most-cost fits in the set-aside's rest plus the free room
  (budget less recorded less every open picture amount); otherwise no
  request and the remade step 2 shows no pictures.
- **Release.** What is left is released when step 2 is shown with all its
  pictures, when the plan is deleted, or at once for a step 1 start that
  shows nothing. A step 2 shown with a missing picture keeps the rest for
  the retry. Set-asides carry into the next month (FR-025).
- **How long a full picture pot pauses new plans (design-010 F-056).**
  Under the approved v022 rule, the set-aside of a plan never confirmed is
  released only when the plan is deleted, 30 days after its last visit (31
  at most). When open set-asides fill the pot, new plans stay paused until
  enough of those plans expire: up to about a month, crossing the month
  change, and the approved pause message "until the next month" is then
  often untrue (RISK-225). Only a pot filled by recorded cost (pictures
  made) ends its pause at the month change.
- **Q-169, built but switched off until its Gate 2 reopen.** komy (sponsor)
  chose to release the picture set-aside of a plan not confirmed within 7
  days of its start; a farmer who confirms later gets pictures only if the
  budget then has room. It is the money setting "release unconfirmed
  picture money after N days", "never" under v022; startup refuses any
  other value until the approved requirements contain the reopen (ADR-019,
  ADR-023 (6)). Set to 7: the hourly sweep releases the set-aside of every
  plan still in step 1 or held step 1 7 days after its start and marks it
  "picture money released"; at that plan's first step 2 admission, under
  the same lock, a new KES 20 set-aside is written if the gate says
  *allowed* and it fits (recorded picture KES plus open picture amounts
  plus KES 20 within the budget), and its pictures are wanted as usual;
  otherwise the plan is marked "no pictures" for good and step 2 shows the
  fixed line. The pause then lasts at most about 7 days and 1 hour from the
  oldest open unconfirmed set-aside.
- **Unknown cost.** A request with no answer records its most-cost (safe
  side); an error answer from OpenAI with no picture records nothing (no
  picture is billed), and its hold is released.
- **Backstop.** A monthly usage limit on the OpenAI project set about a
  quarter above the budget at komy's rate; a refusal for it is a lasting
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
   sets the last visit, clears a stopped attempt, then shows the plan (with
   any notice, flow 13), or the pause message in place of a held result, or
   starts a due remake (flow 14). At a counted visit to a step 2 plan with a
   missing picture, the picture is queued again once for this visit if its
   set-aside rest covers it, no harm pause holds and the gate says
   *allowed* (FR-023). A confirming or step 2 plan with a picture
   set-aside and no picture rows (a lost "wanted" write, flow 4) has all 3
   pictures treated as missing.
4. **Confirm and step 2.** "Confirm" (POST) counts as a visit. Under a lock
   on the plan row: a running attempt gives the busy message; a noticed
   step 1 is remade first (flow 14). Otherwise the step 2 attempt passes
   the locked step (its Claude set-aside plus free room; pause re-checked;
   under Q-169 once switched on, a new picture set-aside for a plan whose
   picture money was released, Money rules). **Order across the two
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
   lines, the comparison (FR-021), the roadmap, our drawing (ADR-011), the
   picture blocks, the fixed lines and notes, and the materials label while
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
   set-asides without a live plan after 2 hours, only when the planner
   database answers; set-asides of plans whose step 2 is shown with all
   pictures; under Q-169 once switched on, picture set-asides of plans
   still unconfirmed 7 days after their start); delete released ledger
   entries.
8. **komy's planner page.** Counts by day and month (requested, withheld,
   not made, remakes, turned away by each reason, invalid inputs, step 2
   plans, reports, pictures requested, made, not made, oversize), both
   pots (recorded, open set-asides and holds, budget), for the picture pot
   also the number of open picture set-asides (unconfirmed plans, and
   confirmed plans keeping a rest for a missing picture) and the date the
   oldest unconfirmed set-aside will be released (design-010 F-056), the
   rate and its history, the harm pause and finding, the gate's state and
   deadline, the launch time, the first real sending time and the status
   record's fingerprint (design-010 F-059); buttons for reports, finding, resume,
   finish resume and the rate. No plan is listed or opened (FR-013).
9. **Harm pause, finding and resume.** As FR-014: recording a harm report
   under the month-row lock stops every Claude and picture admission; komy
   records the finding (no table wrong, or the table versions found wrong);
   the resume is refused while a version recorded wrong is still loaded
   with no newer approved version (and, for a table a later checker has
   checked, that checker's re-check, ADR-003); the resume's three steps
   (admit and record the loaded versions; remove held results whose
   versions changed, marking remakes due; end the pause only if nothing
   changed in between) are idempotent and retried hourly. Picture jobs
   check the pause before each request; a picture running when the report
   is recorded finishes and is kept (pictures are not results the check
   reads; they are shown only with a step 2 that is shown).
10. **Month change and rate.** The first check after 00:00 EAT on the 1st
    makes the new month row for both pots; open amounts carry. A daily job,
    on the 1st, sends komy last month's counts and costs and a reminder to
    check both bills against his rate. A new rate re-values open Claude
    amounts at once; picture amounts are KES and do not change.
11. **Picture job (ADR-020).** The worker's picture loop wakes every 3
    seconds; it takes up to 3 wanted pictures at once (at most 3 calls to
    OpenAI at a time across the site, held as lease rows that expire after
    5 minutes and are freed when the worker starts). Once a minute it also
    marks wanted the pictures of any confirming or step 2 plan that has a
    picture set-aside and no picture rows (flow 4). For each: lock the plan row and mark
    the picture running with its start time; under the month-row lock, read
    the status record gate, the harm pause and the pot rule, and take the
    hold; build the request from the allowed fields only (ADR-022); call
    with a 150-second limit, no automatic retry; check the bytes (TB-11);
    store the picture with a fresh picture key if the plan still exists and
    the attempt is still current; settle; count made or not made. A lasting
    refusal (key, billing, usage limit, permission, account) alerts komy at
    once; a content refusal or a short failure marks the picture failed.
    A failed picture is retried only at a counted visit (flow 3). A loop
    with no heartbeat for 2 minutes is replaced by a new loop generation;
    the hung one exits if it ever wakes, and its stopped attempt is never
    stored or paid twice (ADR-020 (1)).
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
    no request, the fixed "use the measured drawing" line. The start is the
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
    under corrected figures".
14. **Remakes.** After a resume, a remake is due for a held result whose
    versions changed and for a noticed shown result. Only "Open my plan"
    starts one: one per press, none while one runs, at most 3 per plan per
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
    prices or step limits, or the picture model, size, quality or price,
    runs the re-sizing step before the new web process starts: Claude
    set-asides not yet drawn on are re-sized to the new step 2 most-cost,
    and refused if the total would not fit; picture set-asides stay at KES
    20 (the decided per-plan limit), and the step records the new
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
  remake_due --> writing_remake: Open my plan
  writing_remake --> step1: remake passes
  writing_remake --> remake_due: remake fails or stops
  step1 --> confirming: Confirm
  confirming --> step1: refused, failed or stopped
  confirming --> step2: passes, no pause
  confirming --> held_step2: passes, pause open at settle
  held_step2 --> step2: first opening after resume, versions unchanged
  held_step2 --> step1: resume, a version changed (step 2 remake due)
  step1 --> [*]: 30 days after last visit, or Delete
  step2 --> [*]: 30 days after last visit, or Delete
```

Each picture has its own small state: none (plan has no picture
set-aside), wanted, running, made, failed; "wanted" is set only by a step 2
admission, a counted visit's retry or a remade step 2 with changed house
details.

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
| Picture request | No answer within 150 s | Picture failed; most-cost recorded; retried only at a counted visit |
| Picture request | HTTP 429 with retry advice, 500, 502, 503, 504 | Picture failed; nothing recorded unless a picture came back; counted not made; retried only at a counted visit |
| Picture request | 401, 403, billing or quota refusal, usage limit, unknown status | Picture failed; alert to komy at once per form, then at most once in 6 hours; no further picture admissions for 15 minutes so a lasting refusal is not hammered |
| Picture request | Content refusal | Picture failed; counted separately; no alert unless more than 1 in 4 pictures in a day |
| Picture request | Bytes not an image of the requested format, or over 2 MB | Picture discarded; counted not made; cost recorded as billed |
| Picture request | Plan deleted or attempt cleared while it runs | Settle records the cost; the picture is never stored |
| Picture loop | Thread dies | The job-list entry restarts it within a minute; stopped picture attempts cleared after 5 minutes |
| Picture loop | Thread hangs (alive, no heartbeat) | A hung thread cannot be restarted or killed: after 2 minutes without a heartbeat the job entry starts a replacement loop generation, and the hung loop exits if it wakes; its attempt is stopped after 5 minutes (failed, hold at most-cost, never stored or paid twice) and its call lease expires with it; if no heartbeat comes for 10 minutes, alert "picture loop stalled" and komy restarts the worker, same day (RISK-213), which frees every lease of the earlier start |
| Picture call leases | A hung call or killed worker keeps a slot | Leases expire after 5 minutes with the stopped-attempt rule and are freed on worker start |
| Confirm | "Wanted" write lost after the admission committed | Plan has a picture set-aside and no picture rows: the loop's minute check and the next counted visit mark its 3 pictures wanted |
| Worker | Process down | Step 2 shows "being made" then the failed-picture line at the next visit after 5 minutes; heartbeat alert after 3 hours for the sweep |
| Status record | Deadline passes during a running picture | The admission already passed; that picture finishes; no new admission after the deadline |
| Locked step | Many requests, a harm report, a rate change at once | One month-row lock serialises every admission and writer of both pots |
| Any attempt | Process dies after its running attempt is set | Stopped after 5 minutes; cleared at the next press or by the sweep; hold recorded at most-cost |
| Delete | During a running request or picture | Plan and pictures gone at once; set-asides released; late results discarded |
| Platform database | Restored | Restore runbook planner steps ("Rollback"); the launch time and first real sending time come back from the planner database's launch record or the status record, never a new later time (ADR-014) |
| Planner database | Lost | Recreated empty the same day; set-asides of lost plans released within about 3 hours after recreation; pictures lost with their plans |
| Month row | First request of a month races | Unique key; the loser re-reads |
| Exchange rate | Unset | No plan starts; busy; daily alert |

Consistency model: two databases, no cross-database transaction. Money,
the harm pause, the day count and both pots are decided in the platform
database under one lock. Each step claims the plan row first, money second,
writes the result last and only if its attempt is still the plan's. Where
one step touches both databases (a step 2 admission and its pictures), the
platform commit comes first, under the plan-row lock, and a lost planner
write is repaired on the safe side (flow 4). A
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
| Claude pot: recorded, open holds and set-asides at the rate | FR-008, NFR-005 | komy | Monthly summary; warning when a rate change leaves open amounts over the cap |
| Picture pot: recorded, open, budget; open picture set-asides (unconfirmed and confirmed-with-missing); the date the oldest unconfirmed set-aside is released | FR-025, NFR-007, RISK-020, RISK-225 | komy | Warning on the page when free room is under KES 600 (30 starts) |
| Gate state and deadline; launch time; first real sending time; status record fingerprint | BR-012, LP-P8, RISK-017, RISK-222 | komy as data-owner | 7 days before the deadline; when a stop begins; when the status record is malformed; daily while the launch time is not in the status record |
| Table records: loaded versions, approvals, oldest price month | FR-017, FR-020, LP-P9 | komy | 30 days before any loaded price passes 6 months (a reminder to refresh) |
| Case-order failures and table gaps at run time | RISK-219, RISK-220 | komy; building team | At once, at most once a day |
| Sweep runs (deleted, cleared, released) | NFR-003, FR-006 | building team; komy | Heartbeat after 3 hours |
| Picture size histogram, no plan id | NFR-001 | building team | None; reviewed against 300 KB |
| NFR-002 picture measure: for each first step 2 page after a Confirm press, the time from press to page sent and whether all its pictures were on it (any picture being made or failed is a miss); plans marked "no pictures" left out; no plan id | NFR-002 | building team | None; reviewed against 95 per cent within 120 s |
| Plan time (submit to page) histogram | NFR-002 | building team | None |
| NFR-006 set result | NFR-006 | risk-owner | Fails the build |
| Journal oldest-entry age | BR-005 | komy | I-001's daily job |

No signal holds an input, plan text, token, picture key or address.

## Capacity
Target 20 step 2 plans a month within 3 months (OUTCOME-001); no demand
baseline (A-002). Upper bound from FR-018: 60 new step 1 plans a day, about
1,800 a month.

- **Claude cost (estimate; SPIKE-011 replaces it).** With the planner
  writing every number (DEC-033) Claude writes shorter explanations. At
  about USD 2 per million word-pieces read and USD 10 written (SRC-038,
  Sonnet-class) and about KES 130 a dollar (designer assumption; komy's
  rate replaces it): step 1 about 4,000 read and 1,500 written, USD 0.023
  (KES 3); step 2 about 8,000 read and 3,000 written, USD 0.046 (KES 6).
  Most-costs at the step limits (step 1: 6,000 read, 2,500 written; step 2:
  10,000 read, 5,000 written): USD 0.037 (KES 5) and USD 0.07 (KES 9).
  Waiting plans hold KES 9 each. At the full daily limit with nothing
  confirmed, about 1,800 waiting plans hold KES 16,200 and the month
  records about KES 5,400, so new plans would pause in the last days of
  such a month (RISK-006); at the target, under KES 1,000 is held.
- **Picture cost (SRC-066).** gpt-image-2, medium, 1536 by 1024: 1,372
  image output tokens and about 150 input tokens per picture, about USD
  0.041 at USD 30 per million output tokens (SRC-066; SRC-065 Q2 also
  shows USD 15, so the real price may be half). Most-cost per picture at
  the money settings: USD 0.043 (KES 5.6); three pictures KES 16.8, inside
  the KES 20 per-plan limit up to a rate of about KES 155 a dollar
  (RISK-217). At the target, about KES 340 a month.
- **Picture pot (design-010 F-056).** KES 6,000 / KES 20 = 300 open
  picture set-asides. Plans confirmed with all pictures release their rest
  at once; under the approved v022 rule a plan never confirmed keeps its
  KES 20 until it is deleted, 30 days after its last visit (31 at most).
  So the pot fills whenever about 300 unconfirmed starts fall within any
  rolling 30 or so days: at the full daily limit (60 a day) after about 5
  days, and in ordinary use at DEC-020's own planning figure of about 300
  starts a month with few confirmations (the target is 20 step 2 plans a
  month). The pause then lasts until enough of those plans expire, up to
  about a month and across the month change, for all new plans, text
  included (RISK-020, RISK-225); the approved pause message "until the next
  month" is then often untrue. Recovery: plans expiring about 30 days after
  their last visits, or komy raising the budget or lowering the per-plan
  limit by a small release (a sponsor choice, DEC-020). With Q-169 switched
  on after its reopen, unconfirmed set-asides last at most 7 days and 1
  hour, so a set-aside-filled pot frees within about 7 days of its oldest
  open set-aside; only a pot filled by recorded cost (about 357 plans'
  worth of pictures made in a month at KES 16.8 a plan) pauses to the
  month end, as RISK-020 says.
- **Time (NFR-002).** Step 1 and step 2 texts: 90-second budget each,
  95 per cent within 60 seconds to be confirmed by SPIKE-011. Pictures:
  the loop picks up within 3 seconds; a plan's 3 pictures run at once,
  about 33 seconds each (SRC-066; up to 78 s at high quality, not used),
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
  in 20; the picture pot pausing new plans on any day; the Claude pot
  pausing before day 25 of a month; the overall limit reached on 3 days in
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
   Claude pot (DEC-017 ledger, not yet built).
3. **Step 2 and drawing:** confirm, step 2 layout, comparison, roadmap,
   rights and delete, the site plan and 3D-style views.
4. **Pictures:** picture stand-in, picture job, picture pot, picture
   addresses, status record and gate, the inventory check's exception and
   interim states.
5. **Harm pause and remakes**, with pictures.
6. **Launch readiness:** real tables with source records and approval,
   the wording list, translator and lawyer texts, the NFR-006 set, the
   production host (SPIKE-006), LP-P10 read-through material, OpenAI and
   Anthropic accounts and backstops.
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
| `config/settings/base.py` | Settings names for the picture key and the picture stand-in switch, with defaults needing no value in the build |
| Planner tests at the base | Removed or changed only as named in a packet with the sponsor's allowance (DEC-025, ADR-018) |

No template, style, URL or deploy file outside the planner changes.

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
in order: (1) keep the switch off; (2) re-create the Claude and picture
set-asides of every live plan whose entry is missing, and clear every
running text and picture attempt; (3) komy reads Anthropic's and OpenAI's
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
at most KES 25,000 a month for Claude and KES 6,000 for pictures, plus the
planner database server.

| Production step | Needs | Performed by | Response |
| --- | --- | --- | --- |
| Switch off (first rollback step) | Environment setting | komy, guided | same day |
| Clear the OpenAI key to stop pictures (gate *no key*: fixed line, no set-aside for new plans, never the stand-in) | Environment setting | komy, guided | same day |
| Release copying the launch time into the status record | Planning team session, release | building team prepares; komy approves and puts live | within 7 days of launch |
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
| SPIKE-010 | Can the planner draw a labelled 3D-style house view in SVG from overall sizes, under 300 KB, with no overlapping labels at 360 pixels, for the smallest and largest house, and does komy find it appealing enough? (2 days) | Before slice 3 | ADR-011 | Simplify the view (fewer labels, a callout list); if komy still finds it not good enough, back to DEC-024 |
| SPIKE-011 | Does a step 2 reply in the slot layout finish within 90 seconds in 95 of 100 made-up runs, and what does it cost at most? (1 day, real Claude, made-up inputs, spike key) | Before slice 2's money settings are fixed; needs komy's Anthropic organization | ADR-006, ADR-007, "Capacity" | Split step 2's explanations into two requests within the same budget, or raise the timeout with SPIKE-004's limits; most-costs change |
| SPIKE-012 | With 5 made-up fixtures (each type, a mix, a large flock), in English and Swahili: does gpt-image-2 medium return a compressed picture at most 300 KB, are Swahili labels spelled right in at least 4 of 5, how long does each take, and does the usage field give the cost? (1 day, under USD 3) | Before slice 4 | ADR-020, ADR-022, Q-167 | Over 300 KB: lower size or compression, or a pinned image library to recompress under a packet that names it; Swahili labels misspelled in more than 1 picture in 5: English labels (Q-167) |
| SPIKE-006 | Production host: snapshots off, planner database server, front door, tablet console (from v009) | When the host is chosen (LP-1) | ADR-002, ADR-013 | Another host |
| SPIKE-005 | Log inventory, repeated with picture addresses (from v009) | Slice 4 on the hosted test copy | ADR-005, VER-201 | Add the missing redaction before slice 4 is accepted |

## Delegated to implementation
Delegated by komy as architect through DEC-002, DEC-012, DEC-022, DEC-024,
DEC-025, DEC-031, DEC-032 and DEC-033, as product-owner through DEC-037, and
as sponsor through DEC-017 and DEC-020, to the building team, within the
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
- SVG style, label placement and print CSS within ADR-011 and NFR-001.
- The three picture subjects and the fixed picture instructions, within
  ADR-022's allowed fields and CON-005.
- The picture output format and compression value, within SPIKE-012's
  result.
- The loop's wake interval (at most 5 seconds) and thread mechanics.
- Slot names, reply markers and prompt wording, as long as the NFR-006 set
  passes and only allowed fields are sent.
- Table column layout and the record file format within ADR-003's content.
- Alert de-duplication windows within "Observability".
- Back-office labels; farmer-facing words come from the wording list.

## Questions for komy
No question is open for this design. The four questions it raised are
answered by komy and recorded in MANIFEST.md as Q-164 to Q-167, and the
review's budget question as Q-169:

- **Q-164 (ready-to-lay first egg): (a) from the day they arrive, in every
  case.** The tables hold a ready-to-lay lag of 0 weeks for every type and
  case; a bought flock lays from arrival (ADR-017 (5), VER-214).
- **Q-165 (money-line wording): yes to both.** (a) When only one case dips,
  the dip sentence names it ("In a good case, ..." or "In a bad case, ..."),
  and the back-to-stay months come first, the dip sentence after them; (b)
  the restock line reads "By about month X (counted from when your first
  birds arrive) you will need about KES A to B for new chicks and feed."
  Both are wording-list entries (ADR-017 (8), (9); ADR-023). See "Notes for
  the lead" on whether (a) fits the approved requirements.
- **Q-166 (farmer read-through, LP-P10):** at least 5 farmers, at least 2
  reading Swahili and 2 reading English, the language each read recorded;
  "most understood" means more than half overall and at least one in each
  language. The read-through record holds these fields (VER-028 inspects
  them).
- **Q-167 (labels inside AI pictures):** the farmer's language, switching to
  English labels if SPIKE-012 finds Swahili labels misspelled in more than
  1 picture in 5. The illustration-only line is always in the farmer's
  language (ADR-022).
- **Q-169 (picture-pot pause, sponsor): free after 7 days.** The picture
  money of a plan not confirmed within 7 days is released; a farmer who
  confirms later gets pictures only if the budget then has room. Built as
  a money setting that stays "never" until the Gate 2 reopen it needs is
  approved (ADR-019; see "Notes for the lead").

## Notes for the lead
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
  the Claude pot in dollars (DEC-017 Record 2), because DEC-020 set the
  picture amounts in KES. (5) Walled sections: every type gets its own
  house in this design (allowed by Q-137, "house or section"); walled
  sections need sourced values for shared walls and are not planned.
- **Backup picture company: DEC-039 is decided, Option A (no backup).**
  komy decided it as product-owner on 2026-12-11 (Record 2). A failed or
  refused OpenAI picture shows the fixed "use the measured drawing" line
  and is retried at the next counted visit (FR-023, ADR-020). Google
  appears only as a possible later replacement after a requirements reopen
  (ADR-022 (5)), never as a live fallback. DEC-039 is listed among the
  governing records in the header.
- **Q-169 conflicts with approved requirements v022. A small Gate 2 reopen
  is needed before it is used.** v022 does not leave the picture
  set-aside's release to the design. It lists when the set-aside is
  released and promises that every farmer holding a step 1 result gets his
  pictures from it. Q-169 adds a release at 7 days and lets a late
  confirmer go without pictures, so these approved items would change:
  - **BR-011** statement: "that amount is set aside for its pictures, so
    every farmer who holds a step 1 result can get his pictures within the
    budget".
  - **FR-025** statement: the release list ("released when step 2 is shown
    with all its pictures or the plan is deleted ... and a step 1 start
    that produces no shown result releases it at once"), "when the farmer
    confirms, his pictures are paid from it, so they are made even while
    new plans are paused", and the farmer's pause message "until the next
    month (East Africa Time)", which is untrue under v022 too when
    set-asides fill the pot (F-056), and under Q-169 when the pause ends
    within the month or runs up to 7 days into the next. Its
    acceptance-oracle ("a confirmed plan's pictures are made from its
    set-aside amount") changes with it.
  - **NFR-007** response ("confirmed plans still get their pictures") and
    measure ("0 confirmed plans refused their first step 2 pictures for
    the budget"): a plan confirmed after 7 days can be refused for the
    budget.
  - **VER-037** method ("confirm waiting plans while new plans are paused
    and check their pictures are made from their set-aside amounts"),
    which needs a 7-day case.
  - **RISK-020** statement ("stop all new plans for the rest of the
    month"): under Q-169 a set-aside-filled pause lasts at most about 7
    days and can run into the next month, and only a cost-filled pause
    runs to the month end.
  - The **"Picture budget reached"** edge case in "What happens when ..."
    ("new plans pause with the polite message until the next month, while
    farmers who hold a step 1 result still get their pictures from the
    amount set aside").
  - Possibly FR-023, where it ties a missing picture's retry to "the
    plan's picture set-aside", only to say a late confirmer with no room
    gets the fixed line.
  Two readings for komy in the same reopen: the 7 days count from the
  plan's start even while a harm pause holds the step 1 result (Q-169's
  words), and "the budget then has room" is judged once, at the first step
  2 admission. **Until the reopen is approved, the design builds the
  approved v022 rule** (the setting stays "never") and the longer pause it
  causes is named as RISK-225 for komy's acceptance. The lead could join
  this reopen with the Q-165 (a) one (Q-168). If the reopen is approved
  before design approval, RISK-225's wording shrinks to the 7-day bound;
  if not, komy accepts RISK-225 as written.
- **Lapsed with DEC-031:** v009's ADR-016 (rewritten here under the same
  id for FR-009's new checks), RISK-215 and VER-212 (not carried; komy's
  acceptance of RISK-215 has nothing left to cover).
- **Carried from v009 unchanged in meaning:** ADR-001, ADR-006 (updated
  names), ADR-008 to ADR-010, ADR-013, ADR-015; RISK-201 to RISK-213 and
  VER-201 to VER-211 and VER-213 (some reworded for pictures in `05`).
  Risks whose wording changed need komy's acceptance again for the new
  wording; the list is in `05` "Requirement risks after design" and the
  RISK nodes.
- **Q-165 (a) conflicts with approved requirements v022; a small Gate 2
  reopen is needed before the wording is used.** v022 does not leave the dip
  sentence's structure to the wording list. "The first-year figure and when
  the setup money comes back" fixes the rule as komy approved it with the
  readings: "the payback line starts with a dip sentence, then gives the
  payback months", and "when the bad case is the only case that dips, the
  sentence starts 'In a bad case' ..." (so no case is named when the good
  case alone dips). The dip fixture's expected line, "Your setup money may
  come back around month 18 but drop below again while you raise new birds;
  it is back to stay in about 25 to 32 months.", is quoted as an expected
  result, and so is the ready-to-lay gap fixture's line. VER-002, VER-005
  and VER-032 test "the payback line with its dip sentence ... set out" in
  that section, and NFR-006 lists both exact lines as good texts. Only the
  "final words" pass through the translator, lawyer and Q-070 list. Adding
  "In a good case" and moving the months first changes the approved rule
  and the expected results, not just the words. Impact set for the reopen:
  the dip-form paragraph and the two fixture expectations in that section,
  the "When the setup money comes back" row of "Kinds of number in a plan",
  BR-010, FR-003 (where it names the dip sentence), NFR-006, VER-002,
  VER-005 and VER-032. **Until the reopen is approved, the design builds
  the approved v022 form** ("In a bad case" only when the bad case alone
  dips; dip sentence first). Q-165 (a) then becomes a wording-list change
  with no code change (ADR-017 (8), ADR-023). **Guard (design-010
  F-062):** the Q-165 (a) entries are marked in the wording list as waiting
  for this reopen; komy's fingerprint approval alone cannot put them live,
  because production startup refuses a wording list holding a marked entry
  unless its approval record names the approved requirements version that
  contains the reopen (ADR-023 (6), ADR-014). VER-214 (2)'s Q-165 (a)
  branch is a dormant build test until then.
- **Q-165 (b) fits v022 without a reopen.** v022 gives "At about month X
  you will need about KES A to B for new chicks and feed." as "proposed
  English wording ... final words with the translator and the lawyer",
  and fixes only the meaning of X and A to B, which do not change. The
  lead may still update NFR-006's quoted good text ("At about month 12 ...")
  in the same reopen so the test set quotes the final wording. That is
  optional: the test set always uses the approved final wording.
- **Q-164, Q-166 and Q-167 fit v022 without a reopen.** Q-164 (a) matches
  the approved ready-to-lay gap fixture. Q-166 makes LP-P10's "about 5" and
  "most" precise without changing them. Q-167 covers labels inside AI
  pictures, which v022 does not fix.
- **Trace check, pass 011.** `pex.sh trace I-002 --stage design` was run
  after this rework. It reports 17 problems, none in 03, 04, 05 or the
  ADRs: 7 in the stale `06-delivery-map.md` and `07-execution-handoff.md`
  drafts (RISK-215, VER-212), and 10 in superseded decision records that
  this design does not cite (lapsed RISK-215, `LP-P` labels in `Links:`).
  The design's own nodes, including the new RISK-225, raise none.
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
| F-056 (medium) picture-pot pause longer than RISK-020 says | Real duration and cause stated (up to about a month, across the month change, under v022); new RISK-225 for komy's acceptance; komy's page shows open picture set-asides and the date the oldest is released; Q-169 built as a dormant setting with its requirements conflict flagged | ADR-019; "Money rules"; "Capacity"; flows 7, 8; 05 failure modes, abuse cases, RISK-020 row, RISK-225; VER-220; "Notes for the lead" |
| F-057 (low) "same transaction" across two databases | Order fixed: under the plan-row lock, admit in the platform database first, then mark wanted; a lost "wanted" write is repaired by the loop's minute check and the next counted visit; wording corrected | ADR-020 (2); flows 3, 4, 11; sequence diagram; failure table; consistency model; VER-216 (6) |
| F-058 (low) part names could reveal water, power or warmth | Part-name lists fixed per bird type and standard house design, never from water, power, warmth, ground, flock-start or experience answers; picture 1 shows only places every plan has | ADR-022 (2), ADR-020 (4); VER-216 (5) |
| F-059 (low) first real sending not recorded | Production records it once in both databases, the next release copies it into the status record; komy's page shows it with the launch time and the record's fingerprint | ADR-021 (8); flow 8; VER-217 (9) |
| F-060 (low) NFR-002 measured differently and needed a tap | The Confirm request waits up to 110 seconds after the press for its pictures, keeping its planner slot; NFR-002 measured as pages sent with all pictures within 120 seconds | ADR-020 (5), (6), ADR-006; flow 4; "Observability"; "Capacity"; RISK-203; VER-216 (7), VER-202 |
| F-061 (low) hung loop not restarted, call slots without expiry | Failure row corrected; a hung loop is replaced by a new generation after 2 minutes, komy's worker restart as last resort after the 10-minute alert; call slots are leases expiring after 5 minutes and freed on worker start | ADR-020 (1); flow 11; failure table; RISK-216; VER-216 (2) |
| F-062 (low) guard for Q-165 (a) and stale text | Wording entries waiting for a reopen are marked and refused at startup unless the approval names the reopened requirements version (same guard for Q-169); VER-214 (2)'s branch marked dormant; DEC-039 shown as decided and listed in the header | ADR-023 (6), ADR-017 (8), ADR-014; "Notes for the lead"; VER-214 (2) |

## Readiness for design review
Every approved requirement has a design answer and a check; the six Gate 4
observations from requirements-021 are answered; every decided Gate 3
record, DEC-039 included, has its ADR; the questions raised are answered
(Q-164 to Q-167, Q-169); every finding of design-010 has a resolution
above. Two open points are for the lead, and neither blocks the freeze,
because the design builds the approved v022 rules until they are
approved: Q-165 (a) and Q-169 each need a small Gate 2 reopen. Before
design approval komy, as risk-owner, must accept the design risks,
including those whose wording changed in this pass (listed in `05`
"Requirement risks after design" and the RISK nodes) and the new RISK-225.
Ready to freeze for architecture review once the lead's structural check
passes.
