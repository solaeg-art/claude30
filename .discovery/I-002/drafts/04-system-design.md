# System design

> Author: system designer. Design pass 009 for I-002 (Gate 4): the design
> approved as v002, the limited rework of ADR-015 after execution stop S4
> on TASK-009 (2026-12-07), the reworks after design reviews 003
> (`reviews/design-003.md`, F-019 to F-026) and 004 (`reviews/design-004.md`,
> F-027, F-028), the FR-001 and FR-009 rework after the third Gate 2
> reopen (2026-12-10; ADR-016, DEC-018 Option B), and the rework after
> design reviews 005 (F-029 to F-031), 006 (F-032 to F-036) and 007
> (`reviews/design-007.md`, F-037 to F-046) and 008
> (`reviews/design-008.md`, F-047 to F-049); closure by number under
> "Notes for the lead". Follows the approved requirements v014
> (sha256:0560ac34ce213424c23301fe14e88e0fa2f816980c39e395aa4d886d71038cc2)
> and the decided records DEC-002, DEC-003, DEC-006, DEC-007, DEC-008,
> DEC-010, DEC-011, DEC-012, DEC-014, DEC-015, DEC-016 and DEC-017 (all
> Option A, decided by komy), and DEC-018 (architect, Option B, decided by
> komy 2026-12-10, receipt user-turn:2026-12-10-dec018-option-b: a
> separate FR-009 validator with its own copy of the limits, the engine
> untouched). DEC-001, DEC-004, DEC-005, DEC-009 and DEC-013
> are superseded and not used; **DEC-017** (sponsor, Option A: one money
> ledger in the platform database) replaces DEC-013, which no longer fitted
> v012 (see `03-options.md`, "Re-check against v012"). This design never
> fills a human decision.
>
> Evidence: SRC-001 to SRC-057, and for the shared-style rework the
> register E-1 to E-5 under "Order of edits to shared files". Repository facts come from the execution
> repository read with `git show` at base SHA
> caa931d839459d1e98657627053669b0752766c0, labelled "designer read at
> caa931d8"; the FR-009 rework reads the planner code at base SHA
> 8c5f96020960c0ad9e9f309ce403512e22b3e5a1 ("designer read at 8c5f960").
> I-001's approved design v003 is reused where it applies and
> named each time; I-001's approved design v003 and approved handoff v002
> (SLICE-001, TASK-005) are the source for every statement about I-001's
> edits to shared files (ADR-015). Diagrams: mermaid. ADRs are in `adr/`
> beside this file.
> No production host is chosen yet (platform LP-1, SRC-034); the design states what
> any host must provide, including the tablet console H-CONSOLE
> ("Operational ownership").
>
> Names: **planner pages** are the new public pages; **planner database**
> is the separate store for plans (DEC-003); **platform database** is the
> existing application database; **plan link** is the farmer's private
> link; **rule tables** are the checked rules (DEC-006); **the check** is
> the AI text check (DEC-007); **hold** is the most a Claude request can
> cost, taken before it starts; **set-aside** is the most a plan's final
> design can cost, kept for it from its preliminary start (FR-008);
> **harm pause** is FR-014's pause; **finding** is komy's record of what the
> rule checker found; **remake** is a new Claude request that replaces a
> held or shown result (FR-014); **the wording list** is komy's
> two-language list of fixed wordings (Q-070).

## In plain words, for komy
The planner becomes a new part of the same website. A farmer fills a short
form (fixed choices and numbers only), the checked tables work out every
number, Claude writes the words around those numbers, and a strict
automatic check reads Claude's words before the farmer sees anything. Plans
live in their own small database that is never backed up, so no copy of a
plan can outlive your 31-day promise; your counts and money records live in
the main database and survive.

Money: before Claude is asked for a preliminary plan, the planner keeps
back the most that plan could cost **and** the most its final design could
cost, so a farmer who has a preliminary plan can always get his final
design without the month passing KES 25,000. New preliminary plans stop a
little earlier to make that possible. When you change the exchange rate,
all money kept back is re-valued at once. As you chose in DEC-017, that
kept-back money is written down in one money ledger in the main database,
under a random reference that says nothing about the farmer.

Limits: at most 60 new plans a day in total (exact) and 5 a day from one
internet address (the setting is 5; in practice one address can sometimes
reach about 10, which you accepted in Q-073).

Harm reports: when you record one, new plans and final designs stop;
farmers can still read their plans. Any plan that was being written at
that moment is kept back. When the rule checker reports, you record what
he found. If a rule was wrong, you cannot resume until a corrected,
re-checked table is in place: a building-team session prepares the
release and you put it live. If the corrected table changes a limit that
farmers are shown, the checker also re-checks the short list of limits
(DEC-018); if it changes none, his written check says so and no second
file is needed.
After you resume, kept-back plans are shown if their rules did not change,
or made again if they did; plans already shown that used a wrong rule
carry a notice and are made again when the farmer next opens them. When
you press "Resume", the planner first removes every kept-back plan that
must never be shown; the pause ends only when that is finished.

Answers that do not fit: as you chose in DEC-018, a separate checker with
its own short list of limits tells the farmer which answers do not fit,
and the existing planner code is not touched. The vet signs that list.
Each build, and each start of the live website, compares the list with the
tables: it tries every choice a farmer can make, and several land shapes
near each limit, with the real planner, and recomputes each number. If
the list fails that comparison, only new plans stop (the form shows the
busy message and you get an SMS and email); farmers can still open,
confirm and read their plans. These checks prove the list for every
choice and for land sizes on a fine grid, not for every possible number,
so on each refusal the planner also asks the real planner, one answer at
a time, which answers it refuses. The farmer is told exactly those
answers, each with a range the real planner has just accepted, and if
the list and the planner disagree you get an SMS and email. The tables
still decide whether a plan is made. He sees one line for each answer to
change, with the allowed range in his own unit (feet rounded so the shown
number is always accepted), in English or Swahili, built only from
wordings you approve; his own number is never written back, nothing is
kept, and Claude is not asked. The budget list shows only "KES 200,000 to
500,000" and "over KES 500,000"; an old form that still sends "under KES
200,000" gets "Budget: choose one of the listed budgets." As you accepted
with the requirements (F-051, F-052), a side entered at its shown lowest
value can still be refused by the land-size line, and the length and width
are judged by their labels.

If the server stops in the middle of writing a plan, the plan is not stuck:
after 5 minutes the planner treats that attempt as failed, gives back what
it can, and the farmer can press again. If the main database ever has to
be restored from its backup, new plans stop for the rest of that day, you
read the planner's Claude spending from Anthropic's website so it can be
written back, and you turn the planner on again yourself.

You told us that only you can log in to the live server and do repair
steps, and that you can act the same day (Q-082), and that the planner's
records in the main database are kept 3 years (Q-083 a). So every repair
step on the live server is yours, done the same day, with an AI building
session guiding you step by step from the written instructions. At design
approval you decide, as risk-owner, whether to accept the residual risks
listed in `05-data-and-risk.md`.

## How the answers since Gate 3 land
| Answer | Where it lands in this design |
| --- | --- |
| Q-024 with Q-074 A: the cap stays exact; every preliminary plan sets aside its final design's most-cost | Flows 2, 4 and 11, "Money rules", ADR-007 (DEC-017) |
| Q-028 with Q-069 and Q-073: 5 a day per internet address (configured; about 10 accepted in practice), 60 a day overall (exact) | Flow 2, "Capacity", ADR-013 (DEC-015) |
| Q-030 and Q-075: the vet re-checks the LP-P1 tables, the fundi or quantity surveyor the LP-P2 tables, komy approves each version | ADR-003: sign-off records name the version and the checker's capacity; production refuses a table signed by the wrong checker |
| Q-063: the Kenya-only check may be extended; the deploy-files test is not changed | ADR-010; "Deployment" |
| Q-064 a and Q-065 a, Q-066, Q-067 | ADR-008; "Operational ownership" (the Q-067 record set) |
| Q-068 (now in FR-012 c): credit used up raises alert (c); any refusal not in FR-012's short list is lasting | "Failure, retry, idempotency and consistency" (refusal classes), ADR-006 |
| Q-070: other fixed wordings approved by komy as one two-language list | "Integrations and public contracts" (wording list), ADR-014 (production refuses to turn the planner on with an unapproved entry) |
| Q-071: the "Farm planner" link and tab open the Swahili planner first | "Integrations and public contracts", "Order of edits to shared files" |
| Q-072 a: SPIKE-004 and SPIKE-002 are the building team's first job, with stop-and-return to planning if either fails | "Spikes placed", "Rollout" |
| Q-076 a, Q-077 b, Q-078 c, Q-079 a, Q-081 a: harm pause covers final designs, held results, remakes, findings and notices | Flows 9 and 12 to 14, ADR-012 |
| Q-080: the framing stands | no design change |
| Q-082: "only komy can log in to the live server and do repair steps; he can act the same day" (receipt user-turn:2026-12-01/Q-082 only me, same day, Q-083 a) | "Operational ownership" (komy performs every production step, same day, guided by a building-team session), "Rollback", 05 "Backup, restore and recovery", "Failure modes", RISK-014, RISK-210, RISK-213 |
| Q-083 a: "the planner's records in the main database (cost entries, harm-pause records, findings, rate changes) are kept 3 years, like the platform's event log" (same receipt) | 05 "Retention, residency and deletion" (deleted by the daily planner job after 3 years), "Capacity" |
| Q-111 to Q-114 (requirements v014, approved 2026-12-10, receipt user-turn:2026-12-10-approve-i002-req-v014): heading line, one line per wrong answer with the allowed range in the farmer's unit and his number not repeated (Q-111); "under KES 200,000" removed from the form (Q-112); "Budget: choose one of the listed budgets." for an old value (Q-113); the land-size line (Q-114); review 014 F-051 to F-053 accepted with the approval; DEC-018 Option B (komy, architect, user-turn:2026-12-10-dec018-option-b): a separate validator with its own signed copy of the limits, the engine untouched | ADR-016, ADR-003; flow 2a; "Integrations and public contracts" (wording list); 05 "Lineage and quality", RISK-215, VER-212 |
| Q-107 a: on phones up to 420 pixels, while the "Farm planner" link shows, the brand name and top links are slightly smaller, nothing hidden (receipt user-turn:2026-12-07/Slightly smaller text (Recommended)); widened to phones up to 479.98 pixels by komy's "Fix it first" (receipt user-turn:2026-12-07/Fix it first, E-7; confirmed in his design v006 approval, user-turn:2026-12-07/Yes, approve v006 (Recommended)) after the front-page overflow measured from 421 to 471 pixels (E-6, corrected in T-020.md) | ADR-015, "Order of edits to shared files", VER-211 |

## Requirement trace
Every approved requirement and requirement-stage risk, with the design
element that answers it and the verification that proves it. "VER-2xx" ids
are design-stage checks defined in `05-data-and-risk.md`.

| Requirement | Design answer | ADR / DEC | Verification |
| --- | --- | --- | --- |
| OUTCOME-001 20 final designs a month; harm guardrail | FR-010 count (each plan's first final design once); harm pause over new plans and final designs | ADR-012 | VER-018, VER-024 |
| BR-001 warning on every plan | Warning in both languages on every plan page, the printable drawing and the final design, from the approved catalogue; fixed text, never AI text | ADR-004, ADR-011 | VER-002, VER-005, VER-017 |
| BR-002 checked rules set every number; later changes re-checked | Rule engine over signed-off rule tables; sign-off names version and checker capacity; Claude writes numbers only as slots | ADR-003, ADR-004 | VER-002, VER-003, VER-016, VER-023, VER-029 |
| BR-003 layout and sizes only | Rule tables hold no structural values; structure note fixed on every plan; the check's structural word list | ADR-003, ADR-004 | VER-002, VER-003 |
| BR-004 preliminary first, final after confirm | Plan states (flow 4); confirm is a button on the plan page | ADR-012 | VER-005 |
| BR-005 nothing identifying, deletion, no platform copy after 31 days | No identity read; planner database with no backup; hourly deletion in every switch state; token never in logs, also with the switch off; counts only; released ledger entries deleted within about an hour | ADR-001, ADR-002, ADR-005, ADR-014 | VER-004, VER-006, VER-019, VER-022, VER-201, VER-204 |
| BR-006 free, exact KES 25,000 cap with set-asides | Money rules: hold, set-aside, settle, release, re-value, carry-over; daily limits; Anthropic backstop (DEC-017) | ADR-007, ADR-013 | VER-008, VER-030 |
| BR-007 privacy rules, exception, terms | Notice on the form; rights on the plan page; inventory exception; LP-P7 record | ADR-008, ADR-009, ADR-010 | VER-020, VER-028 |
| BR-008 county note, no siting | County note fixed on every plan; siting-distance list in the check | ADR-004 | VER-017, VER-026 |
| BR-009 public only after every launch precondition | Production switch off until VER-028 (DEC-016), which records LP-P1 to LP-P7 (LP-P6: platform LP-1 to LP-11, SRC-034, SRC-052); startup refusals | ADR-003, ADR-008, ADR-014 | VER-028, VER-204 |
| FR-001 form with allowed inputs only | Fixed-choice form, no free text; ranges from the rule tables; the form's offered budget choices are only "KES 200,000 to 500,000" and "over KES 500,000", the removed band's label deleted, while the engine's band order list stays unchanged; length and width accept any decimal so every shown limit can be typed | ADR-003, ADR-016 | VER-001, VER-212 |
| FR-002 preliminary plan | Flow 2 | ADR-003, ADR-004, ADR-006 | VER-002 |
| FR-003 AI text checked | The check (layout, slots, number reader, lists), also for every remake | ADR-004 | VER-003, VER-023 |
| FR-004 private link and visits | Light page with "Open my plan" and "Open for help"; only "Open my plan" and "Confirm" move the clock | ADR-005 | VER-004, VER-012 |
| FR-005 final design and roadmap | Flow 4; printable drawing generated from rule numbers | ADR-004, ADR-011 | VER-005 |
| FR-006 deletion | Hourly deletion job in the planner database, releasing set-asides (DEC-017); runs whatever the production switch state; a request still running for a deleted plan settles its money and discards its result | ADR-002, ADR-007, ADR-014 | VER-006, VER-019, VER-204, VER-206 |
| FR-007 only allowed fields to Claude | Request builder takes only the named inputs and rule outputs, also for remakes | ADR-006 | VER-007 |
| FR-008 exact cap, set-asides, releases, re-valuation, remakes | "Money rules" and flows 2, 4, 11, 13, 14, 16, 17 (DEC-017); recovery of stopped attempts; set-asides re-sized when the money settings change | ADR-007 | VER-008, VER-206, VER-207, VER-210 |
| FR-009 plain message naming each answer that does not fit | A separate validator reads its own signed copy of the answer limits (DEC-018 Option B); the untouched engine computes the plan once and decides whether a plan is made, and is asked one answer at a time which answers it refuses, the land included whenever length and width are accepted (with fit-set layers and budget if those are refused); the page writes the heading line and one line per answer the engine refuses, in fixed order, from approved wording entries filled only with numbers from the copy, or recomputed from the loaded tables, that the engine has just accepted (feet: smallest up, largest down, one decimal; land sides up); an off-list budget value is always refused with the budget-choice line; all before the token is claimed, so no AI request; build and startup drift checks sweep every fixed-choice value and land shapes near each limit and close new submits only when they fail. FR-009 exception, only on drift the checks did not catch and stated in RISK-215: a line may name its answer without a range when neither the copy's nor the recomputed range is accepted by the engine; every disagreement is counted and alerted to komy | ADR-016, ADR-003, DEC-018 | VER-009, VER-212 |
| FR-010 monthly count of final designs | Daily counter rows in the platform database (I-001 ADR-003 pattern); each plan's first final design counted once, at the moment it is produced (stored shown or held), in that moment's EAT month | ADR-002, ADR-012 | VER-018, VER-208 |
| FR-011 notice before submit | Notice block on the form from the approved catalogue; Anthropic sentence chosen by the recorded arrangement | ADR-008 | VER-020 |
| FR-012 counts and alerts | Outcome counters including remakes; alerts (a), (b), (c); short-failure list exactly as FR-012, everything else lasting | ADR-006 | VER-021 |
| FR-013 no signed-in identity; komy sees counts | Planner code never reads the session or account; komy's planner page shows counts only and keeps the platform's form protection and komy check | ADR-001, ADR-005 | VER-022, VER-209 |
| FR-014 reports, harm pause, held results, findings, notices, remakes | Flows 9, 12, 13, 14; harm pause checked inside the one locked step; resume refused while a table found wrong has no newer signed version; held results that must not be shown removed before the pause ends | ADR-012, ADR-003, ADR-007 | VER-024, VER-207, VER-208 |
| FR-015 too many layers, water or power none | Rule engine outputs and fixed reason texts | ADR-003 | VER-025 |
| FR-016 four extra answers | Rule tables per choice, including each "not sure" | ADR-003 | VER-027 |
| FR-017 a changed table used only after its checker's re-check | Version and checker capacity in every sign-off; production refuses an unsigned or wrongly signed version; plans record the versions they used | ADR-003 | VER-029 |
| FR-018 daily limits | Overall 60 checked and counted inside the one locked step in the platform database; per address 5 in web-process memory (DEC-015), keyed by the address the front door reports; only shown starts count toward 5; a double tap never counts twice; remakes, confirms and finals not limited | ADR-013, ADR-007 | VER-030, VER-203, VER-207 |
| NFR-001 light pages | Server-rendered pages without script; drawing as inline SVG measured separately | ADR-011 | VER-010 |
| NFR-002 plan within 60 seconds (95 percent) | Time budget per call; SPIKE-003 measures | ADR-006 | VER-011 |
| NFR-003 deletion on time | Hourly job, run whatever the production switch state; heartbeat alert after 3 hours | ADR-002, ADR-014 | VER-006, VER-204 |
| NFR-004 links cannot be guessed | 256-bit random token; only its hash stored | ADR-005 | VER-012 |
| NFR-005 spend never passes the cap | One locked check per request over recorded cost, holds and set-asides (DEC-017); set-asides not yet drawn on are re-sized when the model, price table or reply limit changes, and the change waits if they would not fit; corrective restore step | ADR-007 | VER-008, VER-206, VER-210 |
| NFR-006 check accuracy | Fixed test set in the build, rerun on every change | ADR-004 | VER-023 |
| CON-001 platform unchanged | Only the listed existing files change, each named under "Order of edits to shared files"; each initiative changes only its own lines, apart from the one Q-104 insertion on the section-bar line; existing tests and I-001's tests unchanged; the Caddy file unchanged. With the switch off every shared page looks as at the Base-sha. With the switch on, besides the link and tab, the look of existing tabs (every role, from 1152 pixels) and of the front-page top bar (brand name and section links, up to 479 pixels) changes within ADR-015's limits, under komy's recorded allowance (E-3), Q-107 (a) and its widening to 479 pixels (E-7), through CON-001's "unless a later packet explicitly allows a change" clause; the packet must name that allowance explicitly | ADR-001, ADR-010, ADR-015 | VER-013, VER-211 |
| CON-002 no banned integrations | Planner code reuses the money-path pattern by reference; no messaging-app names | ADR-004, ADR-005 | VER-013 |
| CON-003 Claude only | One AI client, Anthropic only, planner workspace | ADR-006, ADR-008 | VER-007 |
| CON-004 made-up data outside production | Test copies use the AI stand-in; real Claude only in production and in marked spike runs with made-up inputs | ADR-006 | VER-014, VER-205 |
| CON-005 no reference images | Drawing generated from numbers; no image assets from the references | ADR-011 | VER-015 |
| CON-006 no charge | No payment path exists; the no-fee check scans planner code | ADR-001 | VER-013 |
| RISK-001 to RISK-015 | Treatments and residual parts in `05-data-and-risk.md` ("Requirement risks after design") | various | as listed there |
## System context
Actors: farmers in Kenya who are not signed in (the main users, mostly on
phones); signed-in parties (helper, supplier, pickup agrovet), who see the
planner tab and are treated exactly like visitors (FR-013); komy (operator,
support contact, the only person who records reports and findings, sets
the exchange rate and resumes after a harm pause); programs that fetch
links (chat-app previews, robots). External systems: Anthropic's Claude API
(outside Kenya, the only AI service, CON-003); the existing alert channels
(email and the SMS outbox to komy's own number, unchanged); the hosting
company (not chosen, LP-1, SRC-034); the building team (AI sessions with
no production access and no alert channel), which prepares releases, for
example corrected rule tables after the checkers' re-checks (FR-017), that
komy puts live (Q-082). The boundary is the
existing platform: one website, one image, the existing web and worker
processes (DEC-002), plus one new data store, the planner database
(DEC-003).

```mermaid
flowchart LR
  F[Farmer, not signed in, on a phone] -->|HTTPS, no cookie set| P
  S[Signed-in party] -->|HTTPS, existing session; planner reads none of it| P
  K[komy on tablet] -->|existing back-office sign-in| P
  B[Chat-app preview or robot] -->|fetches the address only| P
  subgraph P[Existing platform - one website]
    PP[Planner pages /planner/sw/ and /planner/en/]
    KB[komy planner page: counts, rate, reports, findings, resume]
    EX[Existing pages, SMS, group buying - unchanged]
    DB[(Platform database: counts, money ledger, month rows, rate, harm pause, findings)]
    PDB[(Planner database: plans, held results, versions used; no backup)]
    PP --> PDB
    PP --> DB
    KB --> DB
    EX --> DB
  end
  PP -->|allowed fields and rule numbers only, planner workspace key| A[Anthropic Claude API, outside Kenya]
  P -.->|existing alert: email and SMS, counts only| KM[komy]
  BT[Building team, no production access] -->|prepares a release with re-checked, signed tables| KM
  KM -->|puts the release live from the tablet| P
  H[Hosting company in Kenya - not chosen] --- P
```

## Containers and boundaries
No new deployable unit and no new process (DEC-012; Q-063). One new data
store (DEC-003).

| Unit | New responsibility | Owner |
| --- | --- | --- |
| New planner module (a new Django app inside the platform, ADR-001) | Form, rule engine, rule-table loader and sign-off check, the FR-009 validator with its signed answer-limits copy and drift check (ADR-016, DEC-018), Claude client, the check, plan pages, held results and remakes, rights section, deletion and tidy-up job, counters, money rules, komy's planner page | Building team builds; komy operates |
| Planner database (new store, ADR-002) | Plans only: inputs, rule outputs, each result's text and the table versions it used, held results, token hash, state, last visit, confirm choice, set-aside reference and amount (DEC-017), remake attempts of the day | Building team builds; komy as data-owner; host runs it in Kenya |
| Platform database (existing) | New tables for counts, the money ledger and month rows (DEC-017), cost entries, the exchange rate, harm-pause records and findings, the arrangement record; nothing about any farmer | Building team; komy |
| Existing web process | Runs planner pages, including remakes started by "Open my plan", and komy's planner page (with the platform's existing form protection and komy check, ADR-005); gets threads and a longer timeout through its environment settings (ADR-006); holds the per-address day counts in memory (DEC-015), keyed by the visitor address the front door reports (ADR-013) | Building team; komy as operator |
| Existing worker process | Runs two new planner jobs from the job list: hourly (deletion, recovery of stopped attempts, finishing an unfinished resume, money tidy-up, deletion of released ledger entries) and daily (summary acting on the 1st; deletion of the planner's platform-database records older than 3 years, Q-083 a); both run whatever the production switch state (ADR-014) | Building team |
| Existing web app (front page and menu) | "Farm planner" link on the public front page, opening `/planner/sw/`; planner tab for every signed-in role (CON-001 allowance; Q-071) | Building team |
| Existing ops module (`apps/ops/inventory.py`) | Accepts a recorded exception for a component outside Kenya (ADR-010; Q-063) | Building team |
| Anthropic organization (external, configured) | A planner workspace with its own key and its own monthly spend limit as a backstop (DEC-011; DEC-013's backstop, kept by DEC-017) | komy sets it up and keeps the LP-P7 record |

The planner module may use only these shared pieces: the base page layout,
the menu include, I-001's two-language catalogue pattern, the alert
function (`apps.core.alerts.send`), the clock (`apps.core.clock`), the job
list, the guarded manager and `policy.system_scope`, and the money-path
pattern from the build checks. It imports no group-buying, farmer, party,
order, SMS-content or privacy-rights module (DEC-002 risk treatment).

## Integrations and public contracts
| Contract | Shape | Owner | Versioning |
| --- | --- | --- | --- |
| Planner addresses | `/planner/sw/` and `/planner/en/` roots (form, notice), the plan link `/planner/<lang>/p/<token>/` (GET only), and fixed POST addresses for submit, open, help, confirm and delete that carry the token in the form body, never in the address; a last catch-all route answers every other path under `/planner/` (a plan link with characters added after its last slash, an unknown language, any suffix) with the same 200 "expired, start again" page, or the "not available" page while the switch is off, so no planner path gets a 404 (ADR-005, design-003 F-023) | Building team | Public; a scheme change keeps redirects |
| Front page link and tab | "Farm planner" in the front page's section bar and a tab in every role's menu, opening `/planner/sw/` with a link to English on every page (Q-071) | Building team | Existing pages change only there (CON-001) |
| Claude Messages API | One non-streaming request per plan step or remake, to the planner workspace's key; model from an allowed list that excludes Covered Models; no Files, Batch or Safeguards features; no user identifier or metadata; reply size limit set per step; client retries switched off (ADR-006, ADR-008) | Building team; Anthropic owns the API | Pinned client library version; model change reruns NFR-006 and LP-P7 (b)(v) |
| Reply layout | Claude replies in a fixed sectioned layout with numbers written as named slots; anything else is withheld (ADR-004) | Building team | Changes rerun the NFR-006 set |
| Refusal classes | FR-012's short-failure list, exactly; every other refusal is lasting (table under "Failure, retry, idempotency and consistency") | Building team | Anthropic may add forms (SRC-042); a new form is lasting by default |
| Rule tables and sign-off records | Plain tables kept with the code; each table has a version number and fingerprint and belongs to the LP-P1 or LP-P2 list; each sign-off record names table, version, fingerprint, checker capacity, check date, written check reference and komy's approval date (ADR-003) | product-owner approves; building team files | Every change is a new version and a new sign-off (Q-030, Q-075, FR-017) |
| Answer-limits copy (ADR-016, DEC-018 Option B) | One file in the same table format, in its own folder beside the engine's rule tables and outside the folder the engine's loader reads; holds the length, width and layers ranges as shown, the smallest land for each ground answer (longer by shorter), and the lowest offered band key, in metres, plus the name, version and fingerprint of each engine table it was checked against; on the LP-P1 list, signed off like a rule table | product-owner approves; the vet or livestock officer checks; building team files | A new version only when a new version of the ranges table, `sketch_sizes`, `placement` or `house` changes one of its numbers, re-checked and approved with it; otherwise kept, with the checker's "copy unaffected" statement in that table's sign-off (ADR-016 (3)); when it disagrees with the loaded tables the build fails and production closes new submits only (ADR-016 (8)) |
| Word lists of the check | Medicine, vaccine product, dose, diagnosis, structural, siting-distance and warmth-method lists as data files, signed off like rule tables; the money-path pattern reused by reference (ADR-004) | risk-owner approves; vet reviews medicine and dose lists (LP-P5) | Same as rule tables |
| The wording list (Q-070) | One English and Swahili catalogue of the planner's other fixed wordings: busy, monthly pause, harm-pause new-plan and confirm messages, daily-limit message, expired page, the notice "used a rule since corrected", the notice "made under corrected rules", buttons and labels; FR-009's heading line and its lines for length, width and land size (each in a metres and a feet form), budget choice, budget band and layers, with named number or band slots only, one "no range" line per answer (length, width, land, budget band, layers) naming it without numbers, used only on drift the checks missed, and the "form could not be read" message (ADR-016); the general "inputs do not fit" message and the "under KES 200,000" label are removed; its fingerprint carries komy's approval record. The warning, the privacy notice and the county note stay with the translator and lawyer (LP-P3, LP-P4) | product-owner approves | A changed entry is a new fingerprint and a new approval |
| Inventory exception | A component outside Kenya passes only if it names an exception id found in the code-held exception list, which cites the lawyer-checked record; shown as "allowed by exception" (ADR-010) | data-owner | List changes need a release |
| Alerts | `alerts.send(kind, message)` with counts only; kinds for alerts (a), (b), (c), harm pause recorded, resume refused, resume not finished, a missing exchange rate, the visitor address missing from the front door, a stopped job (heartbeat), and "refusal disagreement" (the FR-009 validator and the engine disagreed on a submit, ADR-016), and "limits list check failed" (the answer-limits copy failed its sign-off or drift check, so new submits are closed); every kind reaches komy only, by email and the SMS outbox to his own number; the building team has no alert channel | Building team builds; komy receives | Existing function unchanged |
| Visitor address from the front door (ADR-013) | The planner reads the visitor's address from the rightmost entry of `X-Forwarded-For` only when the connection comes from a configured trusted front-door address (production and the hosted test copy: the Caddy container on the private compose network); otherwise it uses the connection's own address. The Caddyfile at caa931d8 is a bare `reverse_proxy web:8000` with no `trusted_proxies` (SRC-053), and Caddy 2's `reverse_proxy` by default sets or augments `X-Forwarded-For` and ignores incoming `X-Forwarded-*` values to prevent spoofing (SRC-056); no platform code reads `X-Forwarded-For` today (SRC-054). The rightmost-entry rule is correct whether Caddy replaces or appends. The Caddy file is not changed. Scope gap: SRC-053's Caddyfile and compose file are for the hosted test copy; the repository holds no production front-door file, so this rule is established only for the hosted test copy and is re-checked on the production front door when the production host is chosen (SPIKE-006, VER-203) | Building team; the host's front door at LP-1 if production does not use Caddy | A different front door at LP-1 names its header and trusted address in the same setting and reruns VER-203 |
| Money settings (ADR-007) | The model, the price per word-piece read and written, and the prompt and reply limits of each step, together with their fingerprint; the platform database records the fingerprint in force; a release that changes it carries the re-sizing step of flow 17 | Building team; sponsor's cap | A change is a release with the re-sizing step; refused while re-sized amounts would not fit |

## Deployment
Same image and process layout on every copy (local, staging, test, hosted
staging, production); new tables arrive by additive migrations run as the
schema owner (existing step).

- **Planner database.** Production: a separate PostgreSQL 16 server in
  Kenya, with no backup, no recovery archive and no disk snapshot (DEC-003,
  ADR-002); the host setting that prevents snapshots is named once the host
  is chosen (SPIKE-006). Test copies: a second database in the existing
  database container, created by a planner command run as the existing
  schema owner, so the compose file, the database-roles script and both
  deploy-file tests stay unchanged (designer read at caa931d8:
  `tests/test_server_deploy_files.py` fixes the services and the roles).
- **Web process settings.** Threads and a longer worker timeout are set
  through the process environment, not the compose file; values are fixed
  in "Capacity" and confirmed by SPIKE-004 (DEC-012), the building team's
  first job (Q-072 a).
- **Claude access.** Only production holds the planner workspace key.
  Every test copy uses the AI stand-in (CON-004, RISK-208). SPIKE-003 and
  the NFR-006 calibration run real Claude with made-up inputs only, on a
  test copy set up for that run, with a separate spike key, removed
  afterwards (VER-205).
- **Logs.** I-001's ADR-005 applies unchanged: every container logs to the
  host journal, kept 5 days, with an age signal; no access log in Caddy,
  gunicorn or Django. The planner adds its own rules in ADR-005. Production
  logging sends the root logger to the console at INFO and does not lower
  `django.request` (SRC-054), and Django 5.2 logs every 4xx and 5xx
  response to `django.request` as "<reason>: <path>" (SRC-057). Not
  established by the evidence: whether Caddy or gunicorn write access logs
  by default as the platform runs them; the "no access log" statement rests
  on I-001's ADR-005 and is checked by SPIKE-005's log inventory (RISK-201).
  Error emails (design-003 F-023): Django attaches `mail_admins` at ERROR
  when DEBUG is off (SRC-057). Public planner views catch every exception
  themselves (fixed message, redacted path, no request object, planner
  logger; busy page with 200), and the planner's redaction filter on the
  `django.request` and `django.security` loggers removes the request object
  and token-shaped path values from any record about a path under
  `/planner/` before any handler runs, so an error email, if the platform
  ever sets an admin address, carries no token, form body or answers.
  SPIKE-005's log inventory also records whether an admin address is set
  and checks the error-email path.
- **Production public switch (DEC-016, ADR-014).** A production setting,
  off by default, without which production serves no planner page, no
  front-page link and no tab; it can be on only when the startup checks
  pass, and is turned on as the operator step after VER-028 is recorded.
  Test copies run with it on. With the switch off (before launch, or after
  launch as the first rollback step), every planner address, GET or POST,
  answers status 200 with one fixed "the planner is not available now"
  page from the wording list, identical for every planner address and
  language; nothing is read from the request, nothing is counted, no
  request to Claude starts, and because the status is 200, Django writes
  no "not found" line carrying the address (Django 5.2 logs only 4xx and
  5xx responses to `django.request`, SRC-057; production does not lower
  that logger, SRC-054) (ADR-005, ADR-014). The planner's
  log redaction filter stays installed in every switch state. The hourly
  and daily planner jobs (deletion, recovery of stopped attempts, finishing
  a resume, money tidy-up, retention, monthly summary) and the heartbeat run
  whatever the switch state, so the 31-day promise and the release of
  set-asides hold while the planner is closed. komy's planner page stays
  available to komy (back-office sign-in) in every switch state; only its
  menu tab follows the switch.
- **Money settings at release (ADR-007, flow 17).** A release that changes
  the model, the price table or a step's prompt or reply limit runs the
  planner's re-sizing step as the schema owner before the new web process
  starts (beside the existing migration step); if the step refuses, the
  release is not rolled out and the running release continues. Production
  refuses to serve planner requests (busy message, alert) if the money
  settings' fingerprint differs from the one recorded in the platform
  database, so a release that skipped the step fails closed. The comparison
  is made at every admission inside the one locked step, not only at
  process start, so old web processes still running after the step has
  recorded the new fingerprint admit nothing (design-003 F-025).
- **Startup checks in production (ADR-003, ADR-008, ADR-014).** Production
  refuses to run the planner if any rule table or word list lacks a
  sign-off matching its version and fingerprint, or carries a sign-off by
  the wrong checker capacity for its list (FR-017); if the wording list
  lacks komy's approval; if the recorded Anthropic arrangement is not one
  of the two allowed or its notice sentence is not approved; if the
  configured model is a Covered Model; or if the planner database server
  reports its recovery archive on (`archive_mode`). Disk snapshots cannot
  be seen from inside and are inspected under VER-019 (VER-204). The FR-009
  answer-limits copy's checks (its sign-off and the drift checks, ADR-016
  (8)) are not among these: when they fail, the planner still starts and
  only new submits are closed (the form and the submit address show the
  busy message, counted as turned away under the reason "limits list check
  failed", no request). Plan links, "Open my
  plan", "Open for help", confirm, final designs, remakes, "Delete my plan
  now", komy's page and the jobs all keep working, because none of them
  reads the copy. komy gets an alert by SMS and email at startup and at
  most once a day while it lasts.
- **Releasing a corrected table during a harm pause.** A corrected table
  is an ordinary release that a building-team session prepares and komy
  puts live: new version file, the checker's sign-off and komy's approval
  filed with it, startup check passes. If the table is the ranges table,
  `sketch_sizes`, `placement` or `house`, the FR-009 copy is handled in the
  same release. If the drift checks show that none of its numbers changes,
  the checker's written check for the table states that the copy (by
  version) is unaffected, and the copy is kept with no second file or
  sign-off. If a number changes, a new copy version is checked by the same
  checker and approved by komy with the table (ADR-016 (3)). Even if the
  copy is late or wrong, only new submits stay closed. The release does not
  end the pause; only komy's resume does (flow 9).

```mermaid
flowchart TB
  subgraph KE[Hosting in Kenya]
    C[Caddy front door] --> W[web: gunicorn, threads, planner pages, per-address counts in memory]
    WK[worker: job list incl. planner deletion and tidy-up]
    W --> PDB[(Planner database server: no backup, no archive, no snapshot)]
    WK --> PDB
    W --> DB[(Platform database server: existing 30-day recovery, unchanged)]
    WK --> DB
  end
  W -->|HTTPS, planner workspace key, production only| AN[Anthropic API]
  WK -->|existing alert channel| KM[komy]
```

## Trust boundaries
| Crossing | Who crosses | Authentication and authorisation | Control |
| --- | --- | --- | --- |
| TB-0 Front door (Caddy) to web process | Every visitor's request, relayed | The web process trusts the forwarded visitor address only from the configured front-door address (ADR-013) | On the hosted test copy the web port is not published (`deploy/server/compose.yaml` publishes only Caddy's 80 and 443, SRC-053); production's front door is not in the repository yet and is re-checked under SPIKE-006; a visitor-supplied `X-Forwarded-For` is not trusted; HTTPS ends at Caddy, which already sets `X-Forwarded-Proto` (existing) |
| TB-1 Internet to planner form and submit | Anyone | None (FR-001) | Fixed fields validated server-side against the rule tables; refusal lines composed only from approved wordings and numbers from the signed answer-limits copy, never from a submitted value (ADR-016); no free text; form token claimed once (unique) for idempotency; daily limits (FR-018, DEC-015); concurrency limit; harm pause, overall daily limit and cap checked inside the one locked step before any call; no cookie set; form protection (CSRF) switched off only on the public planner POST addresses, because they carry no ambient credential |
| TB-2 Internet to plan link and its buttons | Whoever holds the link | The 256-bit token is the only authorisation (FR-004, NFR-004); the planner service enters `policy.system_scope` only after the token matches | GET shows only the light page; buttons POST the token in the body; unknown and deleted tokens get the same 200 "expired" page; no cookie; only "Open my plan" can start a remake |
| TB-3 Signed-in session to planner pages | Signed-in party | Existing session is present but never read by planner code | Planner code does not touch `request.user`, the session or the policy module's role checks (ADR-001) |
| TB-4 komy to komy's planner page | komy only | Existing back-office sign-in with its second factor and the policy module's komy check | Every action (record wrong-plan report, harm report, finding, resume, finish resume, set the exchange rate) is a POST that keeps the platform's existing form protection (CSRF), unchanged; the exemption of TB-1 never applies here; counts, rate, reports, finding, resume; resume refused by the planner while a table found wrong has no newer signed version; events with ids and counts only (VER-209) |
| TB-5 Platform to Anthropic | Server code | Planner workspace key held in the production environment only | Allowed fields only (FR-007); no token, address or identity; TLS; lasting refusals alert (FR-012 c) |
| TB-6 Anthropic reply to the farmer's screen | Claude's text (untrusted) | none | Layout parse, slot fill, number reader, word lists; failing text never shown (FR-003); text is HTML-escaped |
| TB-7 Planner module to planner database | Server code | Planner database credentials; guarded manager on planner models, reachable only through the planner service | No other module can list plans; komy has no page that lists plans (FR-013; A-003) |
| TB-8 Platform to hosting company | Network and disks | Host's own | Planner database host settings: no backup, archive or snapshot (SPIKE-006, VER-019) |
| TB-9 Building team release to production | Building team | Existing release path | Startup check refuses any rule table or word list without a matching sign-off by the right checker capacity and komy's approval (FR-017), and the planner does not start. The answer-limits copy is checked separately: when it is unsigned or disagrees with the loaded tables, the planner starts and only new submits close (ADR-016 (8), ADR-014) |

## Money rules
(DEC-017 Option A: one money ledger in the platform database)

- **Amounts.** A step's most-cost is its prompt and reply limits at the
  price table of the money settings, in US dollars: a preliminary plan
  step and a final design step each about $0.062 (KES 8 at the designer's
  assumed rate; "Capacity").
- **Ledger (platform database).** A hold entry and a set-aside entry carry
  a random reference (not the token, not the plan id), a dollar amount, an
  open or released state and dates. A hold for a final-design attempt also
  records how much of it was drawn from the plan's set-aside ("drawn",
  dollars only, no reference to the set-aside); a set-aside records whether
  it has been drawn on yet. The plan keeps its set-aside reference and the
  dollar amount set aside, and, while a request runs, that request's hold
  reference as its "running attempt" (flow 16). Cost entries hold the EAT
  date, step kind (preliminary, final, remake), model, word-pieces,
  dollars, the rate and KES; no plan reference and no time of day.
- **The one locked step (admission).** Every Claude request starts only
  inside one platform-database transaction that locks the current EAT
  month row. Inside it, in this order: (0) if the running process's
  money-settings fingerprint differs from the one recorded in the platform
  database, refuse (busy message, alert), so an old process left running
  after the re-sizing step of flow 17 starts nothing (design-003 F-025);
  (1) if a harm pause is open or
  resuming, refuse (pause message) for every kind; (2) for a new
  preliminary plan, if the day's overall start count has reached 60,
  refuse (daily-limit message); (3) the money check: month's recorded KES
  cost + (all open holds and set-asides in dollars) x current rate + (the
  new request's amounts) x current rate <= KES 25,000, else refuse
  (monthly pause message); (4) on success write the ledger entries and,
  for a new preliminary plan, add one to the day's overall start count,
  all in the same transaction. Every other writer of these facts takes the
  same month-row lock first: recording a harm report, recording a finding,
  the steps of a resume, a rate change, the money-settings re-sizing step,
  settle, releases and the tidy-up. So two submits at a count of 59 cannot
  both start, and no request is admitted after a harm report is recorded
  (F-002). The checks made earlier in a request (flow 2c) only turn people
  away faster; the locked step decides.
- **Per-kind amounts.** For a new preliminary plan the new amounts are its
  hold plus its set-aside. For a final-design attempt or a remake of a held
  final design, the request starts only if what is left of its own
  set-aside plus the free room covers its most-cost; the hold is the full
  most-cost, and "drawn" = the smaller of the set-aside left and the
  most-cost is moved out of the set-aside into the hold in the same
  transaction (the total open amount never falls). For a remade
  preliminary plan only a hold is taken. For a remade shown final design
  the whole hold comes from free room (drawn = 0).
- **Settle.** When the request ends, one transaction under the month-row
  lock: if its hold is still open, a cost entry records the actual cost
  (or the most-cost if no reply arrived) at the current rate and the hold
  is released; for a final-design attempt that produced no shown result
  (failed, or held during a harm pause), what was drawn beyond the actual
  cost (drawn minus actual, if positive) goes back to the set-aside, but
  only if that set-aside is still open; and the harm-pause state is read
  here to decide shown or held (flow 12). If the hold was already released
  (a stopped attempt cleared by flow 16 or the tidy-up), settle records
  nothing more: the most-cost is already recorded. The result is then
  written to the plan only if the plan still exists and its running
  attempt is still this request's hold reference; otherwise the result is
  discarded and never stored or shown (a deleted plan, or an attempt
  already cleared as stopped).
- **Release.** A preliminary start that shows no plan releases its
  set-aside at once (in its settle transaction). A set-aside is released
  when the final design is shown or the plan is deleted (deletion job,
  "Delete my plan now"), whether or not a request for the plan is still
  running. A held result keeps its set-aside until it is shown, remade or
  deleted. Order when a final design is shown (design-003 F-026): the plan
  is first written as final shown in the planner database, then the
  set-aside is released under the lock; a stop between the two leaves the
  set-aside open (safe side for the cap), and the tidy-up repairs it.
- **Rate change.** komy's new rate, recorded under the month-row lock,
  takes effect at the next check for every open amount, because amounts
  are kept in dollars and converted at komy's current rate at every check
  (DEC-017 Record 2); no stored amount is rewritten; recorded KES costs do
  not change. If the open amounts no longer fit, the check fails for every
  request until they fit or the month changes, and farmers see the pause
  message and keep their plans (FR-008 oracle (1), (3)).
- **Money settings change (flow 17).** When the model, the price table or
  a step's limits change, every open set-aside not yet drawn on is
  re-sized, under the month-row lock, to the final design's most-cost under
  the new settings, so the first final-design attempt of every waiting plan
  stays covered (NFR-005). The change is refused, and waits, while the
  re-sized total would not fit under the cap. Set-asides already drawn on
  and running holds keep their amounts.
- **Month change.** The first check after 00:00 EAT on the 1st creates the
  new month row with zero recorded cost; open amounts are not tied to a
  month, so they count against the new month by themselves.
- **Tidy-up.** The hourly job, under the month-row lock, releases open
  holds older than the time budget plus 10 minutes (recording their
  most-cost) and open set-asides older than 2 hours whose reference no live
  plan holds (a lost planner database, a crash between deleting a plan and
  releasing its set-aside), and every open set-aside whose live plan has its
  final design shown (a crash between showing and releasing, F-026). A
  set-aside counts as orphaned only when the planner database answers and
  holds no live plan with its reference. While the planner database cannot
  be reached (down, or lost and not yet recreated), the tidy-up releases no
  set-aside at all and records the failed reach in its run row; holds
  older than the time budget plus 10 minutes are still released, because
  they need no planner-database read. So a temporary outage never takes a
  waiting farmer's set-aside away (FR-008). After a lost planner database
  is recreated empty, the lost plans' set-asides are released by the first
  hourly run at which they are older than 2 hours, so within about 3
  hours after the recreation (design-005 F-031, design-006 F-034,
  design-007 F-044). It then deletes ledger entries that were
  released before the run, so a released entry lives in the live database
  for at most about an hour (backups keep it up to 30 days, 05 "Retention,
  residency and deletion").
- **Backstop.** A monthly spend limit on the planner workspace about a
  quarter above the cap at komy's rate (DEC-013's backstop, kept by
  DEC-017); reaching it raises alert (c).

## Runtime flows
1. **Form.** GET `/planner/sw/` (or `/en/`): the form with the twelve
   allowed fields, the "layers only" statement, the warning and the notice
   block above the submit button (FR-011), and a hidden fresh 256-bit form
   token that becomes the plan link's secret. Nothing is stored. If a harm
   pause or the monthly cap is in force, the form shows the matching fixed
   message from the wording list instead of the submit button; while the
   FR-009 answer-limits copy fails its sign-off or drift check, it shows
   the busy message instead (ADR-016 (8)).
2. **Submit and preliminary plan.** POST to the fixed submit address with
   the fields and the form token.
   a. Validate fields (FR-001, FR-009; ADR-016), before anything is stored,
      claimed, counted as a start or sent, so a refusal makes no Claude
      call and no plan. (i) A missing form token, or a fixed-choice answer
      other than the budget band that is not on its list (which the form
      cannot send), gets the fixed "form could not be read" message, never
      the heading line alone. While the answer-limits copy is failing its
      sign-off or drift checks, every submit gets the busy message here,
      counted as turned away under its own reason, "limits list check
      failed" (ADR-016 (8)). (ii) A budget value that is not
      one of the form's offered choices (the removed "under KES 200,000",
      or any other) is refused here by the form list itself, whatever the
      copy or the engine say: the message always carries the budget-choice
      line, and the other answers are still checked below, so each other
      wrong answer gets its line too (FR-009, Q-113; design-007 F-039).
      (iii) The separate validator (DEC-018 Option B) reads only its signed
      answer-limits copy and lists the answers it finds do not fit: (a)
      length or width unreadable, or outside its range as shown (the range
      taken together with the smallest house), by label; (b) and (c) layers
      unreadable, not whole, or outside its range; (d) only when length and
      width both fit, the land: its longer side below the copy's longer
      side for the ground answer, or its shorter side below the copy's
      shorter side; (e) an offered band below the copy's lowest band. (iv)
      The unchanged engine then computes the plan once, here, before the
      token is claimed: `rule_plan` on the submitted answers. Its result
      (the plan's numbers, or a refusal, or a table gap) is the submit's
      only plan computation; step d uses it, and the asks below never
      produce a plan. When it refuses, or when the validator
      listed anything, the engine is also asked one answer at a time which
      answers it refuses (ADR-016 (7)). For length, width, layers and an
      offered budget band, `inputs_out_of_range` runs with that one answer
      as submitted and every other answer replaced by the fit set (values
      the startup check proved the engine accepts, in the farmer's unit).
      The land is judged whenever these asks accept the length and the
      width, whatever the other answers (FR-009 (d); design-008 F-047). If
      `inputs_out_of_range` passes on the submitted answers, the single
      run's `RuleOutOfRange` means the land is refused. Otherwise a land ask
      runs `rule_plan` once more with the submitted unit, length, width,
      ground and other fixed-choice answers and fit-set layers and budget
      band; its `RuleOutOfRange` means the land is refused. So 3 m by 6 m on
      flat ground with 150.5 layers, or with "under KES 200,000", shows the
      land line beside the layers or budget-choice line, and counts no
      disagreement. A `RuleTableGap` in either run (impossible while the
      drift checks pass) gives the whole submit the neutral message. (v)
      Outcome. If the engine made a plan and no off-list budget was sent,
      the plan goes ahead even if the validator listed answers. Otherwise
      the page shows the heading line, the budget-choice line if (ii)
      applied, and one line for each answer the engine refuses, in the
      order length, width, land, budget, layers. Each line is its approved
      wording entry in the page's language, with the range from the copy
      (feet: smallest rounded up, largest rounded down, one decimal; land
      sides rounded up) when the engine accepts that range's shown
      limit(s) with the farmer's other answers. Otherwise the range is
      recomputed from the loaded engine tables by ADR-016 (2)'s definitions
      and used if the engine accepts it. Only if neither is accepted does
      the line name the answer without a range (the answer's "no range"
      entry). An answer the validator listed but the engine accepts gets no
      line. Any difference between the validator's list and the engine's,
      or any range taken from the recomputation or left out, adds one to
      the "validator and engine disagree" count. komy is alerted through
      the existing alert route (SMS to his number and email), at most once
      a day. Every refusal counts one invalid input and stores nothing
      else. A table gap keeps the neutral "not planned" message, uncounted,
      and creates no plan row.
   b. Claim the token: insert the plan in state "writing" in the planner
      database, with fresh random set-aside and hold references, the
      running attempt set to that hold reference, its start time, and last
      visit = now (the farmer's own submit is a visit by a person). The
      token hash is unique in the planner database. If the insert meets an
      existing plan with this hash (repeat tap, back button, lost reply, or
      two taps at the same moment), this request touches no money and no
      count: it shows that plan, or the busy message while its attempt is
      running, or, if that attempt has stopped (flow 16), clears it and
      shows the busy message. The second of two simultaneous taps
      therefore never holds money and never counts toward either limit
      (F-007).
   c. Fast turn-aways, in order, each turning the farmer away with its
      fixed message, a "turned away" count, no call, and deletion of the
      plan row of step b, counting toward neither daily limit: harm pause;
      overall daily limit (the day's start count has reached 60);
      per-address limit (this web process's memory shows 5 shown starts
      plus running starts for the address today, DEC-015); concurrency
      limit (4 calls running). These reads are not exact; step e decides.
   d. The plan numbers are the result of step a (iv)'s single engine run
      from the signed-off tables (FR-002, FR-015, FR-016), with each
      table's version and fingerprint. They are not recomputed, so no
      refusal or table gap can appear after the token is claimed
      (design-007 F-041).
   e. The one locked step (DEC-017, "Money rules"): lock the month row;
      re-check the harm pause and the day's overall count, then the money
      check; if any refuses, its message, a "turned away" count, the plan
      row deleted, no call; otherwise write the hold and set-aside entries
      under the plan's references and add one to the day's overall start
      count, in the same transaction; add one running start for the address
      in memory.
   f. Build the request from the allowed fields and rule outputs only
      (FR-007); call Claude within the time budget (ADR-006).
   g. Run the check (ADR-004) on the reply.
   h. Settle ("Money rules"): cost entry, hold released, harm pause read;
      for a reply that fails, a refusal or silence, the set-aside is released
      in the same transaction. Count the outcome (FR-012).
   i. Write the outcome to the plan, only if its running attempt is still
      this request's: pass, no harm pause at settle: store the text with the
      versions used, state "preliminary", clear the running attempt, show
      the plan with the plan link, the warning in both languages, the
      structure note and the county note; the address's shown count rises
      by one. Pass, harm pause open at settle: flow 12. Fail, refusal or
      silence: delete the plan row, show the busy message, count withheld
      or not made, evaluate alerts (FR-012); the address's running start
      ends without counting toward its 5. If the attempt is no longer the
      plan's (cleared as stopped) the result is discarded and the farmer
      sees the busy message.
3. **Open the link.** GET the plan link: a light page naming only the
   planner, with "Open my plan" and "Open for help" buttons; no plan
   content; nothing recorded. Unknown or deleted token: the same "this
   plan has expired, start again" page with status 200. Pressing "Open my
   plan" (POST, token in body) sets last visit to now (also during a harm
   pause), clears a stopped attempt (flow 16), and then: shows the plan (with the notice of flow 13 if it
   applies); or, during a harm pause, shows the pause message in place of a
   held result (flow 12); or, after a resume, starts a due remake (flow 14).
4. **Confirm and final design.** "Confirm this plan" (POST, token in body)
   counts as a visit. Under a lock on the plan row in the planner database:
   a stopped attempt is cleared first (flow 16); if a final exists, show
   it; if an attempt is running, the busy message. Otherwise the plan moves
   to "confirming" with a new running attempt (a fresh hold reference and
   its start time) before any money step, so a second press meets the
   running attempt and gets the busy message. If a harm pause holds, the fixed confirm-during-pause
   message, no call; plan, confirm choice and set-aside stay. If the
   preliminary plan carries the notice of flow 13 and has not been remade,
   no final-design request: the remake of flow 14 runs first. Otherwise the
   final-design attempt passes the one locked step (harm pause re-checked;
   its set-aside plus free room), calls Claude, checks, settles, stores the
   final with the versions used as shown, then releases what is left of
   the set-aside (in that order; "Money rules", Release), shows it with the
   printable drawing (ADR-011) and, if this is the
   plan's first final design, counts it (FR-010, flow 12's counting rule).
   If the locked step refuses, the plan returns to "preliminary" with the
   matching message and no call. A failure returns the plan to
   "preliminary" with the busy message and what is left of its set-aside;
   a further attempt runs only if the check still passes, otherwise the
   monthly pause message and the plan stays.
5. **Help opening.** "Open for help" (POST, token in body) shows what the
   farmer would see (a held result is never shown; a noticed plan shows its
   notice) and changes nothing: no visit, no count, no remake, no copy
   (Q-048, FR-013).
6. **Rights and delete.** The plan page carries a "What we keep" section:
   what is kept, until when, that no platform copy outlives 31 days, the
   Anthropic sentence for the recorded arrangement, and "Delete my plan
   now" with a confirm step; deletion removes the plan row at once and
   then releases its set-aside (DEC-014, ADR-009; release by DEC-017). If
   a request for the plan is still running, deletion does not wait for it:
   that request later settles its own hold (cost recorded, hold released),
   gives nothing back to the released set-aside, finds no plan to write to
   and discards its result, which is never stored or shown; a farmer still
   waiting on it sees the "expired" page.
7. **Deletion and tidy-up job.** Hourly worker job, run whatever the
   production switch state: delete every plan (held results included)
   whose last visit is more than 30 days ago and release their set-asides,
   running request or not (flow 6); clear every stopped attempt (flow 16);
   finish a resume left unfinished (flow 9); then the money tidy-up of
   "Money rules", including deletion of released ledger entries, which
   releases no set-aside as orphaned while the planner database cannot be
   reached; record the numbers deleted, cleared and released, and any
   failed reach of the planner database, in the job's run row. Hourly
   runs meet "first daily run, never later than 31 days" with about 23
   hours of margin; the heartbeat alerts after 3 hours without a completed
   run (NFR-003).
8. **komy's planner page.** Daily and monthly counts (requested, withheld,
   not made, remake attempts, turned away by each limit and pause, final
   designs, wrong-plan and harm reports), the month's recorded cost, the
   open holds and set-asides in KES at the current rate, the exchange rate
   with its history, the backstop value komy recorded, the harm-pause
   state with its finding, and the buttons "Record wrong-plan report",
   "Record harm report", "Record finding", "Resume" and, while a resume is
   unfinished, "Finish resume". Each button is a POST protected by the
   platform's existing form protection and komy check (TB-4). The page is
   available to komy in every production switch state. No plan, input,
   text or link is shown or searchable (FR-013).
9. **Harm pause, finding and resume.** "Record harm report" takes the
   month-row lock, opens a harm pause in the platform database, counts the
   report and alerts komy; from that commit no Claude request is admitted
   for a new preliminary plan, a final design or a remake (the locked step
   reads the pause); requests admitted before it end normally (flow 12);
   existing links keep opening plans. "Record finding" (as soon as the
   checker reports, apart from any resume) stores either "no table found
   wrong" or the tables found wrong, each with the version and fingerprint
   in use, chosen from the loaded tables. "Resume" first asks for a finding
   if none is recorded, then runs in three ordered steps (F-003):
   1. *Admit the resume* (platform database, month-row lock): refuse, with
      the reason shown and an alert, while any table recorded as found
      wrong is still loaded at that version or lower, that is, until a
      release brings a newer version with the right checker's sign-off and
      komy's approval (FR-017, Q-079 a). Otherwise record the pause as
      "resuming" with the set of loaded rule-table versions at that moment
      (the comparison set: the checked tables FR-014 and FR-017 name) and
      the loaded word-list versions (used only to notice a release during
      the resume; design-003 F-024). A "resuming" pause is still a pause: the locked step
      admits nothing, and openings show the pause message. A refusal
      happens here, before anything in the planner database is touched.
   2. *Remove what must never be shown* (planner database): for every plan
      holding a held result, compare the result's recorded rule-table
      versions with the recorded set; where any differs, delete the held
      text and mark a remake due (durable in the plan row); where all are
      equal, run the held text through the text check again with the word
      lists loaded now (no AI request, no cost): if it fails, delete it and
      mark a remake due, because nothing that failed the check is shown
      (Q-020); if it passes, leave it held. A changed word list alone
      therefore never forces a remake of a result that still passes,
      which is FR-014's oracle (6). Plans are processed in small batches, each its own
      transaction; re-running the step on a processed plan changes nothing,
      so the step is safe to repeat.
   3. *End the pause* (platform database, month-row lock): only if the
      loaded rule-table and word-list versions still equal those recorded
      in step 1 (no release in between) and a check of the planner database
      finds no held result whose rule-table versions differ from the set or
      that failed the re-check, record the resume. Otherwise go back to
      step 1.
   If step 2 or 3 fails (planner database down, a crash, a release in
   between), the pause stays "resuming": komy's page shows "resume not
   finished" with a "Finish resume" button that re-runs from step 1, an
   alert tells komy, and the hourly job retries from step 1 at each run.
   So a held result whose versions changed is removed before the pause
   ends and before any request can start again, which is "removed at the
   resume" (FR-014). After the resume, held results with unchanged versions
   are shown at the next opening (flow 12) and remakes become due (flows
   13, 14). A month change during the pause starts the new month row but
   does not end the pause.
10. **Month change.** The first check after 00:00 EAT on the 1st creates
    the new month row with the cap; open holds and set-asides carry
    (DEC-017). A daily job, acting on the 1st, sends komy the
    previous month's counts and cost and reminds him to check the rate
    against Anthropic's bill (Q-049).
11. **Exchange-rate change.** komy enters a new rate; it applies to every
    open amount at once (DEC-017); the page shows the open amounts
    at the new rate and warns if they no longer fit under the cap, in which
    case no request starts until they fit or the month changes.
12. **Held results (Q-077 b).** A request already admitted when a harm
    report is recorded ends normally: check, then settle. Its settle
    transaction reads the pause under the month-row lock, which is the
    moment that decides: a request whose settle comes after the report's
    commit is "still running when the report is recorded". If it fails, it
    is handled as in flows 2 and 4 and nothing is held. If it passes, the
    result is stored as held with the versions it used and is not shown: a
    held preliminary plan shows the pause message with the private link
    and counts as a shown start for the address on its start day; its
    set-aside stays; a held final design's actual cost comes out of what it
    drew from its set-aside and the rest goes back to the set-aside
    ("Money rules", Settle). Opening the link during the pause shows the
    pause message in place of the held result (for a held final design,
    the preliminary plan with the pause message). After the resume (flow 9)
    a held result still present used only unchanged versions: it is shown
    at the next opening with no new request, and a held final design is
    first written as shown and then releases what is left of its set-aside
    (same order and tidy-up repair as flow 4). A held result whose versions
    changed was removed at the resume and a remake is due (flow 14).
    **Counting (FR-010, F-010):** a plan's first final design is counted
    once, at the moment it is produced, meaning the moment it is stored
    shown or held after passing the check, in the EAT month of that moment;
    the plan's "first final design counted" flag is set in the same
    planner-database write and the counter is raised right after it. Its
    later showing after a resume counts nothing, and a remade final design
    counts nothing. A result discarded because its plan was deleted or its
    attempt cleared was never stored and is not counted.
13. **Notice on shown plans (Q-081 a).** From the moment komy records a
    finding naming a table version as wrong, every shown preliminary plan
    or final design whose recorded versions include it shows the fixed
    notice "used a rule since corrected", each time it is shown, during
    the pause and after. Plans that used only other versions show nothing.
    The notice is computed from the finding and the plan's recorded
    versions; nothing is written to the plan.
14. **Remakes (Q-078 c, Q-081 a).** After a resume, a remake is due for a
    held result whose versions changed and for the latest shown result
    carrying the notice. Only an "Open my plan" press starts one: at most
    one request per press, none while one is running for the plan (busy
    message), at most 3 per plan per EAT day (busy message after that),
    and only if the one check passes (otherwise the monthly pause message,
    plan and set-aside kept, retried at the first visit after the month
    changes). Remakes do not count toward the daily limits, but each
    attempt counts as a plan requested in FR-012's counts. A remake that
    passes the check replaces the result it remakes and is shown without
    the "rule since corrected" notice; a final design made under corrected
    versions for a plan whose earlier shown result carried that notice
    shows the fixed notice "made under corrected rules" (a plan flag set
    when such a remake starts). Starting a remake sets the plan's running
    attempt and raises the day's attempt count under the plan-row lock,
    before the money step; the plan's visible state is "writing_remake"
    until the remake ends. A failed remake keeps the plan, its notice and
    its set-aside, and returns to the state it started from with the remake
    still due; the next attempt waits for the next press. A remake that
    stops with its process is cleared by flow 16 the same way. A noticed
    preliminary plan cannot be confirmed until its remake is shown.
15. **Arrangement change.** If Anthropic grants zero retention in writing
    (DEC-011), komy repeats LP-P7 (b); a building-team session prepares
    the release with the approved Q-064 a sentence and komy puts it live;
    komy changes the recorded arrangement setting in the same step; the startup check refuses any mismatch (ADR-008).
16. **Stopped attempts (F-001).** Every request that writes for a plan
    (submit, confirm, remake) first sets the plan's running attempt (its
    hold reference) and its start time under a lock on the plan row. An
    attempt is "running" only while its start time is less than 5 minutes
    old: the time budget is 90 seconds, and no live request can still be
    waiting on Claude after it, so an older marker means the process died
    (for example a worker killed at its timeout with all its threads). A
    stopped attempt is cleared, under the plan-row lock, by whichever comes
    first: any later press on the plan (open, confirm, a repeat submit;
    help never changes anything and simply shows the plan without its
    running result), or the hourly job's sweep. Clearing returns the plan to
    the state the attempt started from: a stopped "writing" (first
    preliminary plan) is a start that showed no plan, so the plan row is
    deleted and its set-aside released; a stopped "confirming" returns to
    "preliminary" with its confirm choice; a stopped "writing_remake"
    returns to the state it started from with its remake still due. Then,
    under the month-row lock, the attempt's hold, if still open, is
    released with its most-cost recorded as its cost (it may have been
    billed), and what it drew from the set-aside is not given back (drawn
    minus most-cost is never positive); the attempt counts once as "not
    made" (FR-012), and a remake attempt stays counted toward the plan's 3
    a day. If the stopped request is in fact still alive and ends later,
    its settle finds its hold released and records nothing, and its result
    is discarded (its attempt is no longer the plan's). The farmer who
    pressed sees the busy message and can press again; a plan is never left
    showing "busy" for more than 5 minutes after its process stops.
17. **Money settings change (F-005).** A release that changes the model,
    the price table or a step's limits runs the re-sizing step before the
    new web process starts: under the month-row lock it computes the new
    most-costs, re-sizes every open set-aside not yet drawn on to the new
    final-design most-cost, checks recorded cost plus all open amounts at
    the current rate against the cap, and records the new settings'
    fingerprint, all in one transaction. If the total would not fit, it
    changes nothing and the release waits (the running release continues);
    komy, guided by a building-team session, retries the step after
    waiting plans are confirmed or deleted, or after the month changes and
    the recorded cost starts again at zero.
    A lower most-cost always fits. komy sees the change and the re-sized
    total on his planner page.

```mermaid
sequenceDiagram
  participant F as Farmer's phone
  participant W as web (planner)
  participant DB as Platform database
  participant PDB as Planner database
  participant A as Anthropic
  F->>W: POST submit (fields, form token)
  W->>W: validate fields: form list, FR-009 validator, one rule engine run, per-answer engine asks
  alt answers do not fit, table gap or form not read
    W-->>F: FR-009 lines, neutral or fixed message (nothing stored, no call)
  end
  W->>PDB: claim token: insert plan "writing" with running attempt (unique hash)
  alt token already claimed
    W-->>F: that plan, or busy message
  end
  W->>W: fast turn-aways (pause, daily limits, concurrency)
  W->>DB: lock month row; re-check pause and day count; money check; hold + set-aside; day start count +1
  alt refused inside the lock
    W->>PDB: delete plan row
    W-->>F: pause, daily-limit or monthly pause message
  end
  W->>A: allowed fields + rule numbers (one call, budgeted)
  A-->>W: reply or refusal
  W->>W: check text (layout, slots, numbers, lists)
  W->>DB: lock month row; cost entry; release hold; read pause; release set-aside if no plan
  alt passes, no harm pause at settle
    W->>PDB: store text + versions, state preliminary (only if attempt still current)
    W-->>F: plan + private link + warning + notes
  else passes, harm pause open at settle
    W->>PDB: store as held preliminary (only if attempt still current)
    W-->>F: pause message + private link
  else fails, refused or silent
    W->>PDB: delete plan row
    W-->>F: "The planner is busy, please try again later"
  end
```

```mermaid
stateDiagram-v2
  [*] --> writing: submit claims the token
  writing --> [*]: refused in the locked step (row deleted)
  writing --> preliminary: text passes, no pause at settle
  writing --> held_preliminary: text passes, harm pause open at settle
  writing --> [*]: fail, refusal, silence, or stopped attempt cleared (row deleted, set-aside released)
  held_preliminary --> preliminary: first opening after the resume ends, versions unchanged
  held_preliminary --> remake_due: resume step 2, a version changed (held text deleted)
  remake_due --> writing_remake: Open my plan, locked step passes
  writing_remake --> preliminary: remake passes
  writing_remake --> remake_due: remake fails, refused, or stopped attempt cleared
  preliminary --> confirming: confirm, no notice, no running attempt
  confirming --> preliminary: refused in the locked step
  confirming --> final: text passes, no pause at settle
  confirming --> held_final: text passes, harm pause open at settle
  confirming --> preliminary: fail, refusal, silence, or stopped attempt cleared
  held_final --> final: first opening after the resume ends, versions unchanged
  held_final --> preliminary: resume step 2, a version changed (held text deleted, final remake due)
  preliminary --> [*]: 30 days after last visit, or Delete my plan now
  final --> [*]: 30 days after last visit, or Delete my plan now
```

The notice of flow 13 and a due remake of a shown result are conditions
on the "preliminary" and "final" states (computed from the finding and the
recorded versions), not separate states; a remake of a shown result runs as
"writing_remake" and returns to the state it started from if it fails or
stops. Every state can end by deletion (30 days after the last visit, or
"Delete my plan now"), also while an attempt is running (flow 6); the
diagram shows it only for the two resting states. "Resuming" is a state of
the harm pause in the platform database, not of a plan.

## Failure, retry, idempotency and consistency
| Flow | Failure | Behaviour |
| --- | --- | --- |
| Submit | Repeat tap, refresh, back button, reply lost on a weak connection, two taps at the same moment | The form token is the plan's identity and its hash is unique in the planner database; the token is claimed by inserting the plan before any money step, so the losing request touches no money and no count and never starts a call; it shows the plan, or the busy message while its attempt runs (F-007) |
| Any Claude request | Short failure (FR-012's list: no answer, timeout or dropped connection; HTTP 429 `rate_limit_error` with `retry-after`; HTTP 500 `api_error`; HTTP 504 `timeout_error`; HTTP 529 or 503 `overloaded_error`) | At most one retry, only if at least 25 seconds of the time budget remain (and `retry-after` fits); then busy message; counted as "not made" toward alert (b) |
| Any Claude request | Any other refusal (lasting: the classes below, and every form not in the short list) | Never retried (client library retries off); busy message; counted as "not made"; alert (c) at once on the first of each form, repeated for the same form at most once in 6 hours |
| Any Claude request | Check withholds the text | No retry; busy message; counted as withheld; alert (a) if the day's share passes 1 in 4 |
| Submit | Answers that do not fit, a form opened before the band removal, a missing token or a tampered choice | Refused at flow 2a before the token is claimed: FR-009's heading line and one line per answer, the budget-choice line for the removed band, or the "form could not be read" message; one invalid input counted, nothing stored, no call; a resubmit after correcting is a fresh submit with the same token, since nothing was claimed |
| Submit | The validator's copy and the engine disagree on a farmer's answers (drift that passed the build and startup checks, or an engine refusal reason the copy does not describe) | The engine decides, answer by answer: each answer the unchanged engine refuses gets its line, with the copy's range if the engine accepts it, else the range recomputed from the loaded tables if the engine accepts that, else the answer's "no range" line; answers only the validator refused get no line; an engine "fits" makes the plan unless an off-list budget was sent; the "validator and engine disagree" count rises (both refusing on different answers included) and komy gets alert "refusal disagreement" by SMS and email at most once a day; komy opens a building-team session, which prepares the corrected copy or table for the checker's re-check, and komy puts the release live (ADR-016) |
| Startup | The answer-limits copy is unsigned, or fails a drift check | The planner still starts; only new submits get the busy message (counted as turned away under "limits list check failed"); plan reading, confirm, final designs, remakes, delete and jobs continue; komy is alerted by SMS and email at startup and at most once a day; recovery as the row above (ADR-016 (8)) |
| Submit | Planner database unavailable | The token cannot be claimed: busy message before any hold or call; error logged without the address; nothing counted as requested |
| Submit | Platform database unavailable | Existing error page; no call |
| The one locked step | Many requests at once near the cap, a harm report or a rate change at the same moment | One locked month row serialises every admission and every writer of the pause, the day count, the rate and the ledger, so recorded cost plus open amounts never passes the cap and no request is admitted after a harm report commits (DEC-017; F-002) |
| The one check | No reply, so the actual cost is unknown | The most-cost is recorded (safe side); the rest of the hold is nil; a preliminary start releases its set-aside |
| Any attempt (submit, confirm, remake) | Process dies after the plan's running attempt is set (before, during or after the call) | The attempt counts as running for at most 5 minutes; then the next press on the plan or the hourly sweep clears it and returns the plan to its starting state (flow 16): "writing" is deleted and its set-aside released, "confirming" returns to "preliminary", "writing_remake" returns with its remake still due; its hold is released at its most-cost; counted once as "not made" (F-001) |
| Any attempt | Process dies after the money step and its plan is gone (deleted meanwhile, or the planner database lost) | The hourly tidy-up records the most-cost for holds older than the budget plus 10 minutes and releases them; set-asides with no live plan after 2 hours are released (DEC-017), but only when the planner database answers; while it cannot be reached no set-aside is released, and after a lost database is recreated empty the lost plans' set-asides go within about 3 hours of the recreation (F-044) |
| Any attempt | The request was only slow, not dead, and ends after its attempt was cleared | Its settle finds its hold released and records nothing; its result is discarded, never stored or shown |
| Delete | "Delete my plan now" or the 30-day deletion while a request for the plan runs | Plan row deleted and set-aside released at once; the running request settles its own hold, gives nothing back to the released set-aside, writes nothing and discards its result; not counted under FR-010 |
| Confirm or remake | Set-aside plus free room does not cover the attempt (after a failed attempt or a raised rate) | The cap wins: monthly pause message, no request; plan, confirm choice and set-aside stay; retried after the month changes (FR-008) |
| Remake | Visit while a remake runs; fourth attempt in an EAT day | Busy message, no request (FR-014) |
| Resume | A table found wrong still loaded at that version or lower | Resume refused at step 1, before anything in the planner database is touched; the pause holds; alert to komy |
| Resume | Planner database down, a crash, or a release between the steps | The pause stays "resuming" (still a pause); held texts already removed stay removed (removal is idempotent); "Finish resume" and the hourly job re-run from step 1; the pause ends only after no held result with changed versions remains (F-003) |
| Harm report | Recorded while a request runs | The request ends normally; its settle reads the pause under the lock, so a passing result is held whenever its settle follows the report (flow 12) |
| Harm report | Recorded while a request is being admitted | The report and the admission take the same month-row lock; whichever commits second sees the first, so a request admitted after the report is impossible |
| Plan link | Unknown, deleted or mistyped token | 200 "expired" page, same for all three |
| Deletion job | Fails or the planner database is down | Next hourly run catches up; heartbeat alert after 3 hours; a plan would pass 31 days only after about 23 hours of failed runs |
| Month row | First request of a month races | Unique month key; the loser re-reads |
| Exchange rate | Not set | No plan starts; busy message; alert to komy once a day |
| Overall daily count | Two processes at once, two submits at a count of 59 | Checked and raised inside the locked step, so the 61st start is always turned away (exact); the earlier read is only a fast turn-away |
| Money settings | A release changes the model, price table or a reply limit while plans wait | Untouched set-asides are re-sized under the lock; if they would not fit, the release waits; production refuses planner requests while the recorded fingerprint differs (flow 17; F-005) |
| Production switch | Switched off after launch | Every planner address answers the same 200 "not available" page, writes no log line with the address, starts nothing; jobs and heartbeat keep running (F-004) |
| Visitor address | Front door does not send the forwarded address | The connection's own address is used (every visitor would share one count); a warning without any address is logged and komy is alerted once a day; VER-203's hosted check catches it before launch |
| Per-address count | Two web processes, restart | Each process counts separately and a restart forgets; one address may reach about 10 in a day, which komy accepted (Q-073) |
| Counters | Counter write fails | Plan outcome stands; warning logged with the counter name only (I-001 ADR-003 pattern) |

Consistency model: the planner database and the platform database are
separate, with no cross-database transaction. Money, the harm pause and the
day's overall count are decided in the platform database alone, under one
month-row lock (DEC-017). Each plan step touches the two databases in a
fixed order: the plan row is claimed (and its running attempt set) first,
money second, the result written last and only if the attempt is still the
plan's. The possible inconsistencies, and what repairs them, are: a plan
row with a running attempt but no money or no live request (cleared after 5
minutes, flow 16); money kept for a plan that no longer exists (the hourly
tidy-up, safe side: new plans may pause a little early, never past the
cap); a pause left "resuming" (finished by komy's button or the hourly job,
still a pause meanwhile, flow 9). What a farmer sees during these windows is
the busy message or the pause message, never a result that must not be
shown. Counts may differ from plans by the plans deleted since, which is
intended (FR-010); a crash between storing a first final design and raising
the counter loses that one count (the I-001 ADR-003 counter pattern).

Refusal classes (SRC-038, SRC-042, FR-012). The short-failure list is
FR-012's, exactly; everything else is lasting. The named lasting classes
only label the alert:

| Class | Answer from Anthropic | Alert |
| --- | --- | --- |
| Spend limit komy set | HTTP 400 `invalid_request_error`, message beginning "You have reached your specified ... API usage limits" | (c) |
| Tier spend cap | HTTP 429 with `error.details.error_code` `enforced_spend_limit_reached`, no `retry-after` | (c) |
| Billing failure | HTTP 402 `billing_error` | (c) |
| Prepaid credit used up (Q-068) | No published status (SRC-042); seen as HTTP 402 or HTTP 400 with a credit-balance message | (c) |
| Key not accepted | HTTP 401 `authentication_error` | (c) |
| Key lacks permission or archived workspace | HTTP 403 `permission_error` | (c) |
| Account suspended | HTTP 400 "This organization has been disabled", or `organization_on_hold` | (c) |
| Any other refusal | Any form not in the short list (for example HTTP 404, 408, 409, 413, a 429 without `retry-after`, an unpublished status) | (c), labelled "other lasting refusal" |
| Short failure | FR-012's list (above) | (b) by share |

## Observability
| Signal | Tied to | Owner | Alert |
| --- | --- | --- | --- |
| Daily and monthly counts: requested (every Claude request, remakes included), withheld, not made (refused or silent), remake attempts, turned away by each daily limit, by concurrency, by harm pause, by the monthly cap and by "limits list check failed" (new submits closed by the FR-009 copy's checks, ADR-016 (8), kept apart from the capacity reasons), invalid inputs, final designs (each plan once) | FR-010, FR-012, FR-014, FR-018, OUTCOME-001 | komy reads; sponsor reads the target | (a) withheld share over 1 in 4 in an EAT day; (b) not-made share over 1 in 4 in a day; each at most once a day |
| FR-009 "validator and engine disagree" count (ADR-016) | FR-009, RISK-215 | komy receives (SMS and email, the existing route) and opens a building-team session to prepare the fix | Alert "refusal disagreement" on the first in an EAT day, at most once a day |
| FR-009 answer-limits copy failing its sign-off or drift check (new submits closed) | FR-009, FR-017, RISK-215 | komy receives (SMS and email) | Alert "limits list check failed" at startup and at most once a day while it lasts |
| Lasting refusal by form | FR-012 (c), RISK-012 | komy receives; building team fixes the cause | At once on the first, then at most once in 6 hours per form |
| Month: recorded cost; open holds and set-asides at the current rate; cost entries with the rate used | FR-008, NFR-005, Q-049 | komy | Monthly summary on the 1st with a reminder to check the bill; a warning on the page when open amounts no longer fit after a rate change |
| Exchange rate age | FR-008 | komy | Daily alert while unset |
| Harm pause, finding, refused resume | FR-014 | komy | Alert when a pause opens and when a resume is refused |
| Deletion and tidy-up runs (numbers deleted, stopped attempts cleared, amounts released, released entries deleted) | NFR-003, FR-006, FR-008 | building team; komy | Existing heartbeat: no completed run for 3 hours |
| Stopped attempts cleared, by kind (counted as "not made") | FR-012, F-001 | building team; komy | Through alert (b)'s share |
| Resume not finished (pause "resuming") | FR-014, F-003 | komy | Alert when step 2 or 3 fails, repeated by the hourly retry at most once in 6 hours |
| Money settings: fingerprint recorded vs running; re-sizing refused | FR-008, NFR-005, F-005 | building team; komy | Planner refuses requests and alerts while they differ |
| Visitor address missing from the front door | FR-018, F-008 | building team | Warning with no address; alert at most once a day |
| Journal oldest-entry age (I-001 ADR-005) | BR-005 logs limit | komy receives | I-001's daily job |
| Plan time (submit to page) as a duration histogram, no plan id | NFR-002 | building team | None; reviewed after launch against 60 seconds |
| NFR-006 test-set result per language | NFR-006 | risk-owner | Fails the build |

No signal holds an input, plan text, token or address.

## Capacity
Target: 20 final designs a month within 3 months (OUTCOME-001); no demand
baseline (A-002).

- **Daily limits (FR-018, decided numbers).** Overall: 60 new preliminary
  plans per EAT day, exact. Per internet address: the configured limit is
  5 shown preliminary plans per EAT day; because each of the 2 web
  processes counts separately and a restart forgets (DEC-015 A), one
  address may in practice reach about 10, the enforcement looseness komy
  accepted (Q-073); no stricter per-address bound is built. Failed starts
  count toward 60 only. Confirms, final designs and remakes are not
  limited daily; remakes are bounded by FR-014 (one per press, 3 per plan
  per day) and the cap.
- **Concurrency.** At most 4 Claude calls at once across both web
  processes (DEC-012); beyond that the busy message. Web process: 2
  workers with 8 threads each (16 request slots), worker timeout 120
  seconds; time budget per request 90 seconds (first call up to 60
  seconds, one retry only within the remainder). SPIKE-004 confirms the
  existing suite passes under threads and sign-in answers within 2 seconds
  while 4 plans wait (VER-202).
- **Cost per request (design estimate, to be replaced by SPIKE-003).**
  Using SRC-038 prices for Sonnet 5.5 ($2 per million word-pieces read,
  $10 written) and about KES 130 per dollar (designer assumption,
  unverified; komy's rate replaces it): a preliminary plan of about 3,000
  read and 2,000 written costs about $0.026 (KES 3.4); a final design of
  about 4,000 read and 4,000 written about $0.048 (KES 6.2). Each most-cost
  uses the step's limits: prompt at most 6,000 and reply at most 5,000
  word-pieces, about $0.062 (KES 8).
- **What waiting plans hold back** (the figures the requirements' step 10
  quotes). Each waiting preliminary plan keeps about KES 8 set aside. At
  the full overall limit with nothing confirmed, about 1,800 plans wait at
  once, about KES 14,400 (58 percent of the cap); at estimated costs the
  month records about KES 6,100 more, so new plans do not pause. If every
  plan cost its full KES 8, new preliminary plans would pause around day
  23 of such a month. At the target rate, set-asides stay under KES 1,000.
- **Remakes after a widely used table is found wrong.** At most every live
  plan (about 1,800 at the limit) may need one remake; remakes of shown
  final designs draw on free room only, about KES 8 each, so in that month
  new plans may pause earlier (accepted reading at the v012 approval).
  Remakes run only at farmers' own presses and share the 4-call limit.
- **Storage.** Planner database: a plan row with inputs, numbers, up to two
  results and a held result is under 80 KB; 1,800 live plans is under 150
  MB. Platform database: one counter row per day, one cost row per Claude
  request and one ledger entry per open hold or set-aside (about 1,800 at
  most; released entries are deleted within about an hour); under 30,000
  new rows a year, kept 3 years (Q-083 a), under 100,000 rows.
- **Scaling triggers.** Plan time 95th percentile over 60 seconds, the
  concurrency limit turning away more than 1 plan in 20 on any day, or the
  overall limit reached on 3 days in a month: revisit the limits, the
  model and DEC-012 Option B.

## Rollout
Slices are planned at Gate 5. Proposed order, each releasable alone:
0. **Building team's first job (Q-072 a): SPIKE-004 and SPIKE-002.** If
   either fails, building stops and the work returns to planning
   (DEC-012's fallback, or DEC-007 Option B, needs a new owner decision).
1. **Planner core on test copies:** module, planner database, rule engine
   with made-up tables marked unchecked ("approximate" labels on test
   copies only), the check with the number reader, AI stand-in, form,
   preliminary plan, plan link with the two buttons, counts, deletion job,
   komy's planner page, front-page link and tab (production switch off;
   DEC-016).
2. **Final design:** confirm, final roadmap, printable drawing, rights
   section and "Delete my plan now".
3. **Money, limits and alerts (DEC-017):** ledger, the one locked step
   (with the harm-pause and daily-count re-checks), set-asides, releases,
   rate re-valuation, recovery of stopped attempts, tidy-up and deletion of
   released entries, the money-settings re-sizing step, daily limits with
   the visitor-address rule, refusal classes, alerts (a) to (c), monthly
   summary, the restore-runbook steps. SPIKE-003 measures
   real costs on a spike copy.
4. **Harm pause and remakes:** harm report, finding, the three-step
   resume with its retry, held results, notices, remakes and their bound,
   FR-010 once-per-plan count at production.
5. **Launch readiness:** inventory exception (ADR-010), production startup
   checks, the planner database on the production host (SPIKE-006), signed
   rule tables and word lists, the approved wording list and texts in both
   languages, the NFR-006 set at the agreed size.
Launch (BR-009): after VER-028 records LP-P1 to LP-P7 (LP-P6 being the
platform's own launch steps LP-1 to LP-11, quoted in SRC-034 and SRC-052),
the operator turns
on the production switch (DEC-016). The project setting
`sensitive_workflows` is now `enabled` (`.discovery/pex.config`), without
the toolkit's live sensitive acceptance run; komy accepted that risk as
risk-owner (Q-097, receipt user-turn:2026-12-05/Yes, I accept this risk;
packet RISK-214), so approved packets can be handed to the building team.

FR-009 and FR-001 rework (requirements v014, ADR-016, DEC-018 Option B):
one release on the test copies carries the validator, its made-up
answer-limits copy (unchecked, matching the made-up tables), the form's
offered budget choices without the removed band, the new wording entries,
the disagreement count and alert, and the build drift test, so no copy
shows a line without its check. The engine, its loader and its rule tables
are not changed. A form page opened before that release may still send the
removed band and gets the budget-choice line. Before launch, the copy is
checked and signed with the tables (slice 5). The production drift check
runs at startup and daily, and closes only new submits when it fails
(ADR-016 (8)); it is not one of the switch's startup checks. Rollback is the previous
release; refusals store nothing, so no data needs undoing.

## Order of edits to shared files
Both initiatives change the same existing files. ADR-015 makes the
following contractual, checked against I-001's approved design v003 and
approved handoff v002 (SLICE-001, TASK-005); details of how each line is
written stay delegated to each packet.

| File | I-001's change (its approved records) | I-002's change |
| --- | --- | --- |
| `templates/web/landing.html` | "Learn" link in the section bar, and its own display rule that keeps that one link visible below 860 CSS pixels while the four existing section links stay hidden (handoff v002 TASK-005, Q-078 (a)); the 420-pixel rule that tightens the top bar's spacing (Q-095) | "Farm planner" link inserted on the section-bar line just before its closing `</nav>` (Q-104: deleting the insertion gives back the Base-sha line byte for byte), opening `/planner/sw/` (Q-071), shown only when the production switch is on (DEC-016), with its own display rule that applies only to the planner link; one added marker line directly before the `<header class="lp-top">` line, rendering a hidden empty element only with the switch on; one added `@media (max-width:479.98px)` block whose selectors start from that marker through `~`, drawing the brand name and section links slightly smaller (not below .8rem; nothing hidden; Q-107 (a), widened to 479 pixels, E-6, E-7); this is I-002's own rule, separate from I-001's 420-pixel spacing rule; I-001's link and rules are not edited |
| `templates/web/_nav.html` | "Learn" tab in each role's menu (TASK-005) | One added first line rendering the hidden planner marker only with the switch on; one planner tab per role's menu, shown only when the switch is on; komy's tab opens komy's planner page, the other roles' tabs open `/planner/sw/` |
| `templates/web/_styles.html` | Signed-in menu fit (commit e0fee58, at 7d076b3): bottom bar below 1152 CSS pixels, top tabs from 1152 with every label on one line (Q-095) | One added `@media (min-width:1152px)` block before `</style>`, selectors `.tabs .<marker> ~ a` only (no `:has()`), setting only tab-link side padding, icon gap and label size above ADR-015's floors (E-3); no existing line changes |
| `apps/core/jobs.py` | I-001's daily log-age job (design v003, ADR-005) | The two planner jobs (hourly; daily); entries in the job list only |
| `config/settings/base.py` | I-001's content app in the installed apps | Planner app in the installed apps; planner database alias with defaults needing no new value in the build; planner router ahead of the existing audit router |
| `config/urls.py` | `/learn/` routes | `/planner/` and `/komy/planner/` routes |
| `apps/ops/inventory.py` | not changed by I-001 | Exception path (ADR-010, Q-063) |

Ordering rule: I-002's packet starts from a commit that already contains
every I-001 change to these files that is merged when the packet is cut,
and each initiative adds only its own lines and changes none of the
other's. If I-001's change to a file is not yet merged, I-002 adds its
lines to the file as at caa931d8 and whichever merges second keeps the
other's lines unchanged; the only edit of an existing line is the Q-104
insertion. I-001's tests are treated by I-002 like existing tests:
unchanged and passing (RISK-207), with the switch off in the build's test
run (Q-103 A). I-001's TASK-005 AC7 width check is repeated with the
planner link present at 320, 360, 420, 421, 428, 430, 440, 460, 472,
479, 480, 600, 800 and 1280 CSS pixels, and
each role's menu is checked with the planner tab at 360, 600, 800, 1151,
1152 and 1280 (VER-211); if they
cannot fit within ADR-015's limits, building stops and returns to planning
(ADR-015). With the switch off, the top bar and menu of every shared page
are recorded equal to the Base-sha element for element (VER-211), so the
shared style change is seen only where the planner shows.

### Sources for the shared-style rework
Register of the records ADR-015's rework rests on (design-003 F-019). They
are repository and project records, cited here by location; the lead may
have the researcher copy them into `evidence/` as SRC entries, which would
change no design statement.

| Id | Record | Location | What it supports |
| --- | --- | --- | --- |
| E-1 | Execution stop S4 on TASK-009 | `.agent-pipeline/tasks/T-020.md`, Decisions log rows of 2026-12-07 (senior-dev AC2 run; lead confirmation, "5 failures: front 360; komy 1152/1280; helper 1152/1280"), open question 11; MANIFEST "Execution handoff receipts" 2026-12-07T17:52:09Z, handoff/v009 `rejected`, route design-rework | The measured widths (front page 378 at 360 and 320; komy 1248 at 1152, 1312 at 1280; helper 1227, 1291), bottom bars and supplier and pickup tabs fit, switch off fits everywhere |
| E-2 | Width-check screenshots | `screenshots/T-020/front-360.png`, `screenshots/T-020/komy-1280.png` | The front-page top bar at 360 with "Learn" and "Farm planner"; komy's seven tabs at 1280 |
| E-3 | komy's allowance of a small shared-style change | T-020 Decisions log, lead row of 2026-12-07 (owner: "Small shared-style change (Recommended)"); MANIFEST "Invalidations" 2026-12-07T17:52:17Z, from gate 4, by komy, receipt user-turn:2026-12-07/Yes, reopen the design (Recommended), reason "Owner allows one small, limited change to the shared page style file ... so the Planner tab and the Farm planner link fit" | The wide-screen tab fit in `_styles.html` and keeping the tab and link everywhere |
| E-4 | Q-107 | MANIFEST "Questions" Q-107, answered (a) by komy (product-owner), receipt user-turn:2026-12-07/Slightly smaller text (Recommended) | The narrow-phone front-page fit: brand name and top links slightly smaller, nothing hidden |
| E-5 | Shared files at the packet's Base-sha | Execution repository, `templates/web/_styles.html`, `templates/web/landing.html`, `templates/web/_nav.html`, `templates/web/base.html` read with `git show` at 7d076b3 (unchanged up to 6e967f8); `_styles.html` last changed by e0fee58 | The existing tab breakpoint (1152), the tab and bottom-bar rules, I-001's 860- and 420-pixel rules, the section-bar line, both menus including `_nav.html`, and that no existing rule selects by child position in the menus or the front-page header |
| E-6 | T-020 pass 2 width measurement | Recorded in `.agent-pipeline/tasks/T-020.md`, decision-log rows dated 2026-12-07 (lead, owner decision: "scroll width 472 at every width 421-479 px ... fits at 420 and below and 480 and above; switch off fits everywhere"; and the lead's correction row: "472 px wide at every sampled width from 421 to 470 px (samples 421, 428, 430, 440, 450, 460, 470) and fits at 480 ... the overflow range is 421-471 px, not 421-479"); branch t-020-task009 at 1b63e92, Chromium | With the switch on and the v005 blocks, front-page scroll width 472 at every sampled window from 421 to 470, so windows 421 to 471 overflow; fits at 420 and below and at 480; switch off fits everywhere. The 479.98-pixel bound covers the corrected range with margin, and VER-211 checks 472 and 479 explicitly |
| E-7 | komy's direction on the bound | MANIFEST "Invalidations" row 2026-12-07T22:57:12Z, Human komy, receipt user-turn:2026-12-07/Fix it first, which answered the question "fix the 421 to 479 px front-page overflow before finishing TASK-009, or finish first?" with the stated consequence "the narrow-phone fit bound must change from 420 to 479 px"; confirmed by komy's approval of design v006 as architect (MANIFEST "Approvals", 2026-12-07T23:01:12Z, receipt user-turn:2026-12-07/Yes, approve v006 (Recommended): "the narrow-phone fit rule now applies up to 479.98 px (Q-107 a widened by komy)") | The narrow-phone block's bound moves from 420 to 479.98 pixels; I-001's 420-pixel rule unchanged |

## Rollback
Code: redeploy the previous image; new tables stay unused; turning the
production switch off (DEC-016) hides the planner, link and tab at once
without a release. Schema: additive migrations in the platform database;
reversing them drops counts, ledger and cost records, so take a platform
backup first. Planner database: dropping it loses live plans, which is the
accepted RISK-014 outcome; the tidy-up then releases their set-asides.
Web process settings revert in the environment file. Inventory exception:
reverting the code makes the Claude row a problem line again, so the
planner switch must be off first. Time to roll back code: under 1 hour.

After a platform database restore: counts, ledger, cost records, month
rows, the rate, harm-pause records and findings return to the restore
point (the platform's RPO 1 hour, RTO 12 hours and 30-day window,
SRC-055); spending, starts, reports and rate changes after it are lost from
the record. Plans are unaffected (separate store, not restored), and no plan's
last visit changes (FR-004). The restore runbook (`docs/runbooks/restore.md`)
gains these planner steps, corrective, in this order (F-006):
1. Keep the production switch off when the web process starts again (the
   rest of the platform may start; the planner answers "not available").
2. Re-create the set-aside entry of every live plan whose reference is
   missing, from the amount the plan records and whether it was drawn on
   (DEC-017); clear every running attempt (flow 16 applies at once, since
   none can still be running).
3. Record the missing cost: komy reads, on Anthropic's Console, the
   planner workspace's spend in dollars for every UTC day from the restore
   point's day to today, and the full amount is entered as one "restore
   correction" cost entry in the current EAT month at the current rate. It
   is not reduced by the cost already recorded on the restore point's day,
   so the part of that day before the restore point is counted twice:
   the safe side. If the Console has not yet caught up, the correction is
   entered again later as a further entry.
4. Set the day's overall start count to 60 when the restore point lies in
   the current EAT day, so no new preliminary plan starts until midnight
   (the restored count may be too low, and FR-018's 60 is exact); a
   restore point on an earlier day needs nothing, since the count resets
   at midnight. Confirms, final designs and remakes are not limited daily
   and continue.
5. komy re-records any harm report, finding and exchange-rate change made
   after the restore point (his alerts and his own notes list them), so the
   pause, the resume refusal and the rate hold.
6. komy turns the production switch on again.
Steps 2 and 4 are planner commands run as the schema owner; steps 3 and 5
need komy's Console and back-office access. VER-206 runs this runbook on a
test copy.

## Operational ownership
komy (operator, data-owner, sponsor, risk-owner): sets up the Anthropic
organization and the planner workspace with its key and backstop spend
limit (about a quarter above KES 25,000 at his rate); accepts the
Commercial Terms; keeps the LP-P7 (b) record using the Q-067 record set
(accepted terms version and date; a dated Console capture showing no zero
retention active, with his statement that no grant exists; a dated copy of
Anthropic's live retention page; the planner workspace name); applies for
zero retention (DEC-011); sets and checks the exchange rate; reads counts;
records wrong-plan reports, harm reports and the checker's findings, and
resumes; approves each re-checked table version (FR-017) and the wording
list (Q-070); receives alerts; turns the production switch on after
VER-028 (DEC-016). The building team owns code, tests, the rule-table and
word-list files and their sign-off records as filed from the checkers'
written checks, the NFR-006 set, the runbook text and releases.
Specialists (vet or livestock officer, fundi or quantity surveyor,
translator, lawyer) check what LP-P1 to LP-P5 and FR-017 name. Cost owner:
sponsor (komy), at most KES 25,000 a month for Claude plus the planner
database server.

**Who acts in production, and how fast (F-014).** The building team is AI
agent sessions and holds no production access of its own; the platform's
own runbooks name komy as the maintainer after the MVP, with at least one
maintenance session a month (SRC-055, quoting `docs/runbooks/README.md`
and its Q-075). komy answered Q-082: "only komy can log in to the live
server and do repair steps; he can act the same day" (receipt
user-turn:2026-12-01/Q-082 only me, same day, Q-083 a), and accepted
RISK-213 as risk-owner (user-turn:2026-12-01/Accept RISK-208, RISK-209,
RISK-210, RISK-212, RISK-213). So komy performs every production step
below. **How:** komy is non-technical and works from a tablet, so each
step that needs the host console or a schema-owner command is written in
the runbook with its exact commands, and komy runs it from his tablet in
the host's web console while a building-team AI session (Claude Code)
guides him step by step and checks each output; the session itself holds
no production access. **When:** "same day" means komy starts the step on
the same EAT day as the alert or decision, and the planner fails closed
until it is done. The earlier assumed times (1 hour, 4 hours, 2 working
days) are replaced by "same day"; none of them is assured (RISK-213).

**Host requirement H-CONSOLE (design-005 F-029, design-006 F-032,
design-007 F-042).** Any production host, and the database servers it
runs, must provide a browser-based console that works on komy's Android
tablet with no other device. It must give schema-owner access to both the
platform database server and the planner database server, a way to change
the production environment settings (the planner switch among them) and
restart the web process, and a way to read `archive_mode` and the host's
snapshot and backup settings. It is checked when the host is chosen (LP-1),
as part of SPIKE-006; a host without it is not used for the planner. The
way of working is rehearsed by VER-213: komy performs the switch-off and
the recreate of an empty planner database from his tablet on the hosted
test copy, guided by a building-team session, and repeats both on the
production host once chosen, before launch. Until VER-213 passes, RISK-213
says the treatment is not rehearsed.

| Production step | Needs | Performed by | Response (Q-082) |
| --- | --- | --- | --- |
| Turn the production switch off (first rollback step) | Production environment setting | komy, guided by a building-team session | same day as the alert or decision |
| Recreate an empty planner database (RISK-014) | Host console, database server, schema-owner command | komy, guided by a building-team session | same day (planner shows the busy message meanwhile; the rest of the platform is unaffected) |
| Platform restore planner steps 1 to 6 above | Host console, schema-owner commands, Anthropic Console, back office | komy for every step; steps 1, 2 and 4 guided by a building-team session | same day, within the platform's 12-hour RTO where the platform's runbook sets it; the planner stays closed until step 6 |
| Release a corrected rule table during a harm pause (RISK-210) | Release path to production | a building-team session prepares the release (with the FR-009 copy unchanged if the drift checks show its numbers unaffected and the checker's written check says so, or a new copy version checked and approved with the table, ADR-016 (3)); komy puts it live | same day as the checker's written re-check and komy's approval; a late or wrong copy closes only new submits |
| Act on a "refusal disagreement" or "limits list check failed" alert (ADR-016) | komy's alert; release path | komy opens a building-team session, which prepares the corrected copy or table for the checker's re-check; komy puts the release live | same day as the checker's re-check; meanwhile refusals still name each answer the engine refuses (disagreement) or new submits stay closed (failed check) |
| Correct a stopped deletion job (NFR-003) | Worker process, host console | komy, guided by a building-team session | same day as the heartbeat alert |
| Run the money-settings re-sizing step (flow 17) | Release path, schema-owner command | komy, guided, as part of the release | with the release |
| Inspect `archive_mode` and host snapshots (VER-019, SPIKE-006) | Host console, database server | komy, guided; komy as data-owner reads the record | before launch, and after any host change |
| Finish an unfinished resume | komy's planner page | komy (the hourly job also retries) | same day as the alert |

## Stack selection
The platform stack is fixed and reused: Django 5.2, PostgreSQL 16,
gunicorn, server-rendered pages without script (governing DEC-002, which
compared a separate service and rejected it). The choices still open were
compared against the drivers D1 to D13 in `03-options.md`.

**Claude client (governing DEC-012, DEC-011).**

| Criterion | Anthropic's Python library (chosen) | A general web client calling the API directly (alternative) |
| --- | --- | --- |
| Requirements fit | Typed errors with status, type and `error.details.error_code` for the refusal classes; retries can be switched off (FR-012); usage figures for settle (FR-008) | Same, with error parsing written by hand |
| Organizational capability | Documented by Anthropic, common | Plain, but more own code to test |
| Operability | One pinned dependency (it brings its own web client) | One dependency |
| Support horizon | Maintained with the API | Maintained |
| Lock-in | Anthropic only, which CON-003 requires anyway | Same |
| Cost | Free; small | Free; more build time |
| Exit path | Behind one planner client module; exit cost about a day to swap to direct calls | n/a |

**Model (governing DEC-011; delegated choice within it).** Allowed: models
that are not Covered Models (SRC-037), chosen by SPIKE-003 for cost and
time and by the NFR-006 set for Swahili quality. Alternatives compared at
the spike: Sonnet 5.5, Haiku 5.5 (about a twentieth of the cost, Swahili
quality unknown), Opus 5.5 (about twice Sonnet). Migration cost of a later
change: one setting plus a rerun of the NFR-006 set and the LP-P7 (b)(v)
truth check, and the money-settings re-sizing step of flow 17 (a change
that would not fit under the cap waits).

**Money ledger (governing DEC-017, Option A decided by the sponsor).**
Option A (one ledger in the platform database, chosen) was compared in
DEC-017 against the alternative Option B (set-asides with the plan in the
planner database, totals only in the platform database). Option A keeps the
cap exact with one locked check in one database; its price is one small
ledger row per waiting plan under a random reference and the hourly
tidy-up (RISK-211). Exit cost: a one-off move of at most 31 days of
amounts to Option B's layout.

**Printable drawing (governing DEC-002).**

| Criterion | Inline SVG drawn by planner code from rule numbers (chosen) | PDF made by a library on the server (alternative) |
| --- | --- | --- |
| Requirements fit | Sizes come only from rule outputs; warning, structure and county notes on the drawing; prints from the phone's browser | Same; a file to download |
| Organizational capability | Small, testable code | Library knowledge |
| Operability | No dependency, no fonts or system packages | Heavy dependency with system packages |
| Support horizon | Ours | Maintained |
| Lock-in | None | Low |
| Cost | Small build; a few KB per drawing | Larger image and pages |
| Exit path | Switch to a PDF later from the same drawing model; exit cost a few days | n/a |

**Rule-table format (governing DEC-006).** Comma-separated tables read with
the standard library (chosen: printable for the vet and fundi, no
dependency) against the alternatives JSON (harder for a checker to read)
and YAML (needs a new dependency). Migration cost to another format: a
one-off conversion with the same content re-signed as a new version.

**Number reader (governing DEC-007).** Own code (chosen) against the
alternative of an existing words-to-numbers library: none known to the
designer reads Swahili number words (unverified; SPIKE-002 confirms).
Exit cost: the reader sits behind one function.

## Spikes placed
| Spike | When | Gate or slice | Governs | If it fails |
| --- | --- | --- | --- | --- |
| SPIKE-002 Swahili and English number reader (1 day) | The building team's first job (Q-072 a) | Before slice 1's check is built; stop-and-return condition | ADR-004; NFR-006 feasibility | Building stops; back to planning for DEC-007 (Option B adds a second review) |
| SPIKE-004 Web process under threads (3 hours) | The building team's first job (Q-072 a), replacing DEC-012's "before Gate 4 approval" | Before slice 1; stop-and-return condition | ADR-006, VER-202 | Building stops; back to planning: DEC-012's fallback (a new service) changes the deploy-files test, which Q-063 excluded, so a new sponsor answer is needed |
| SPIKE-003 Cost and time per request (3 hours) | When komy's Anthropic organization exists; made-up inputs, spike key, non-Covered models | Before Gate 5 sizes slice 3 | Most-costs, backstop value, time budget, model choice (ADR-006, ADR-007) | Most-costs change; daily limits stay as komy set them; the step-10 arithmetic is redone for komy |
| SPIKE-005 Plan addresses in logs (2 hours) | On the hosted test copy in slice 1 | Slice 1 acceptance | ADR-005, VER-201 | Add the missing redaction or response rule before slice 1 is accepted |
| SPIKE-006 Host snapshots, the planner database, the production front door and the tablet console (2 hours plus 1 hour plus 1 hour) | Once the production host is chosen (LP-1, SRC-034) | Before the production planner database is created; part of VER-019, VER-203 and VER-213 | ADR-002, ADR-013, "Operational ownership" (H-CONSOLE) | Another Kenyan host for the planner database, or back to DEC-003; a host without H-CONSOLE is not used for the planner; if the production front door does not set the visitor address in a header the planner can trust from a fixed front-door address (SRC-053 covers only the hosted test copy), the trusted address and header are configured for it and VER-203's distinct-address and forged-header checks are rerun on production before launch, or the per-address rule returns to planning |

## Delegated to implementation
Delegated by the architect capacity (komy) through DEC-002 and DEC-012,
by the product-owner through DEC-006, and by the sponsor through DEC-017
(which keeps DEC-013's backstop), to the building team, within the ADRs:
- Model, field, app, template and URL-name details; migration layout; how
  the link, its display rule, the marker and the tab are written, the
  marker class name, and the exact values of the two planner-only fit
  blocks at or above their floors, within ADR-015.
- The concurrency-limit mechanism, as long as at most 4 calls run at once
  across processes.
- Exact thread count, worker timeout and per-call timeouts within the
  stated budget, as SPIKE-004 and SPIKE-003 confirm.
- The reply layout's markers and slot syntax, and the prompt wording, as
  long as the NFR-006 set passes and only allowed fields are sent.
- Rule-table column layout, the version numbering and the sign-off
  record's file format, within ADR-003's required content.
- Only the arithmetic of the conversion (rounding, and how the KES
  figures are computed for display); the mechanism itself is fixed by
  DEC-017 Record 2: amounts stay in dollars and are converted at komy's
  current rate at every check, and no stored amount is rewritten at a rate
  change.
- The batch size of the resume's step 2 and of the hourly sweeps, as long
  as each batch is its own transaction and re-running is harmless.
- The model, the price table and the per-step limits, only through the
  re-sizing step of flow 17.
- SVG drawing style within NFR-001's measure for the drawing.
- Back-office labels; farmer-facing wordings come from the wording list.
- For FR-009 (ADR-016, DEC-018 Option B): the validator module's name,
  the names and shape of its entries, the answer-limits copy's folder,
  file name and column layout, the wording keys and slot names, and how
  the drift test walks the tables, as long as the engine, its loader and
  its rule tables stay unchanged and ADR-016's clauses, rounding, line
  order, "no submitted value reaches the composing step", sign-off and
  drift checks hold.
- Alert de-duplication windows, within "Observability".

## Questions for komy
No question is open for this design. The FR-009 rework raises none: its
wordings, including the "form could not be read" message and the five
"no range" lines, join the Q-070 list komy approves as a whole, and DEC-018
is decided (Option B). The three
questions this design raised earlier are answered and recorded in
MANIFEST.md:

- **Q-082** (sponsor): answered "only komy can log in to the live server
  and do repair steps; he can act the same day" (komy;
  user-turn:2026-12-01/Q-082 only me, same day, Q-083 a). Lands in
  "Operational ownership", RISK-014, RISK-210 and RISK-213.
- **Q-083** (data-owner): answered (a) "the planner's records in the main
  database (cost entries, harm-pause records, findings, rate changes) are
  kept 3 years, like the platform's event log" (same receipt). Lands in 05
  "Retention, residency and deletion".
- **Q-107** (product-owner): answered by komy, (a) "Slightly smaller text
  (Recommended)" (user-turn:2026-12-07/Slightly smaller text
  (Recommended)): on phones up to 420 pixels, while the "Farm planner" link
  shows, the brand name and the top links are drawn a little smaller and
  nothing is hidden. komy later widened the bound to 479.98 pixels ("Fix
  it first", receipt user-turn:2026-12-07/Fix it first, E-7, confirmed in
  his design v006 approval) after T-020 pass 2 measured the front page
  overflowing from 421 to 471 pixels (E-6, as corrected in T-020.md; first
  reported as 421 to 479). ADR-015 carries it
  with its limits (one `@media (max-width:479.98px)` block of added lines
  in `landing.html` only, separate from I-001's 420-pixel rule,
  text not below .8rem, section-bar gap not below .5rem) and VER-211's
  proof.

## Notes for the lead
- **FR-001 and FR-009 rework (requirements v014; design v006 invalidated
  2026-12-10).** New ADR-016, governed by DEC-018, which komy decided
  as architect: Option B, a separate validator with its own copy of the
  limits, the engine untouched (Record 2, receipt
  user-turn:2026-12-10-dec018-option-b; the agent had recommended Option
  A). DEC-006 still governs the tables. ADR-016, RISK-215 and VER-212 are
  written for Option B, as the decision's acknowledged consequences say.
  Changed: ADR-003 (Links; Decision: the engine alone decides, and the copy
  is signed off by the same rule and drift-checked at startup;
  Consequences); in this file the header, "In plain words", "How the
  answers since Gate 3 land" (Q-111 to Q-114, DEC-018), the FR-001 and
  FR-009 trace rows, TB-1, "Integrations" (wording list, the
  answer-limits copy, the alert kind), flow 2a, two submit rows in the
  failure table, "Observability", "Rollout", "Delegated to implementation"
  and "Readiness"; in 05 the header, "In plain words", a new answer-limits
  copy concept and the counter, rule-table, sign-off and wording-list
  rows, classification, "Lineage and quality", TB-1, TB-9, an abuse row,
  "Privacy", "Failure modes", new RISK-215 and VER-212. The delivery map
  and packet are the slicer's to update after design approval.
- **What Option B leaves untouched, and why it matters.** The engine
  compares the band's position in `fields.BUDGET_BANDS` with the ranges
  table's `lowest_budget_band` (1). So that list keeps all three bands, and
  only the form's offered choices drop "under KES 200,000"; the engine
  then still refuses the old value on its own. The ranges table and
  `budget_birds` (with its `under_200k` row) stay as they are.
- **Review-014 observations handed to Gate 4, by item.** "About" in the
  land line: metres unrounded, so the Swahili entry must not soften it
  (for the Q-070 list). Smallest land in general: defined as max(L, S) by
  S, stored in the copy per ground answer and checked against the engine
  (ADR-016 (2), (8)). Refusals outside FR-009's lines: own "form could not
  be read" message, never the heading alone. Budget index after removal:
  the engine's three-band order list is kept unchanged, and the copy names
  the lowest offered band by key, checked against the engine. Review-013 metres step:
  length and width accept any decimal. F-051 and F-052, accepted by komy
  with the approval, are implemented as approved and stated in ADR-016's
  Consequences, RISK-215 and VER-212 (4 by 20 case recorded).
- **Readings for the lead.** (1) The "form could not be read" refusal
  still counts one invalid input, as the general message did at 8c5f960.
  (2) For komy to confirm (design-007 summary): when only the validator
  refuses and the engine would plan, the plan goes ahead, because the
  engine's tables are the signed rules; the case is counted and alerted.
  The one exception is an off-list budget value, which is always refused
  (F-039). If komy would rather refuse in that case too, it is a small
  change to ADR-016 (7). (3) An `Infinity` or `NaN` entry is "unreadable"
  (clause (c)), as `engine._decimal` already treats it. (4) The extra
  re-check work: the copy needs a new version and the checker's re-check
  only when a table change alters one of its numbers. When no number
  changes, the checker's written check for the table states the copy is
  unaffected (ADR-016 (3), F-040). (5) Two designer-read facts the design
  now relies on, stated in ADR-016 (2): `inputs_out_of_range` holds the
  smallest-house comparison (the design-007 observation), and each of its
  conditions reads one answer plus the unit, which is what makes the
  one-answer-at-a-time engine asks exact.
- **Main at 593bcaf (T-032 merged).** `git diff 8c5f960 593bcaf --
  apps/planner` is empty (designer read), so every 8c5f960 fact in ADR-016
  (2) holds at 593bcaf. The lead chooses the packet's Base-sha at Gate 6.
- **Design reviews 005 to 008, by finding.**

| Finding | Answer | Where |
| --- | --- | --- |
| F-029, F-032, F-042 tablet console | Fixed. Host requirement H-CONSOLE (browser console on komy's Android tablet with schema-owner access to both database servers, environment settings, web restart, `archive_mode` and snapshot settings), checked at LP-1 within SPIKE-006; a host without it is not used. New VER-213: komy performs the switch-off and the empty planner database recreate from his tablet, guided by a session, on the hosted test copy and later on the production host; RISK-213 says the treatment is not rehearsed until VER-213 passes | "Operational ownership" (H-CONSOLE), header, "Spikes placed" SPIKE-006; 05 "Backup, restore and recovery", RISK-213, VER-213 |
| F-030, F-033, F-043 building team in production and alerts | Fixed. Each named location now says the building team prepares and komy puts live or performs, guided: flow 17 (komy retries), "In plain words", "System context" text and diagram (building team to komy to the platform), flow 15, RISK-210 title and statement, ADR-003 Consequences, 05 "In plain words", 05 "Deletion job stops" (komy, guided). New FR-009 locations: ADR-016 (7), the Observability rows, the failure-table rows and 05's failure-mode row say komy receives the alert by SMS and email (the existing route; the building team has no alert channel) and opens a building-team session. The alerts contract row says every kind reaches komy only | as listed; "Operational ownership" (new rows for disagreement alerts and a stopped deletion job) |
| F-031, F-034, F-044 tidy-up with the planner database unreachable | Fixed. A set-aside is orphaned only when the planner database answers and holds no live plan with its reference; unreachable means nothing is released (holds still are) and the run row records it; after a lost database is recreated empty, release within about 3 hours of the recreation. VER-206 (5) now separates unreachable for over 2 hours (nothing released) from recreated empty | "Money rules" Tidy-up, flow 7, failure table; 05 "Backup, restore and recovery", RISK-014 row, VER-206 (5) |
| F-035, F-045 E-6 and E-7 | Fixed. E-6 now cites its record in `.agent-pipeline/tasks/T-020.md` (2026-12-07 rows, including the lead's correction to 421-471 px). E-7 now cites the MANIFEST Invalidations row 2026-12-07T22:57:12Z with receipt user-turn:2026-12-07/Fix it first and the question it answered, and komy's design v006 approval stating "up to 479.98 px (Q-107 a widened by komy)", receipt user-turn:2026-12-07/Yes, approve v006 (Recommended). The 479.98 bound covers the corrected range | "Sources for the shared-style rework", "How the answers land" Q-107 row, "Questions for komy" Q-107 |
| F-036, F-046 headers and notes | Fixed. Both headers name reviews 005, 006 and 007; this table answers F-029 to F-046 by number; "Readiness" names pass 008 | 04 and 05 headers; "Readiness" |
| F-037 drift checks prove only what they probe | Fixed. ADR-016 (2) states, as read at 8c5f960, which answers and which table key columns determine the range and land outcomes (unit, length, width, layers, budget band for the range; unit, length, width and ground for the land; `sketch_sizes` keyed by element only, `placement` by ground and element). The drift checks now (a) fail if any of those tables' headers or key sets differ from that set, and (b) probe the engine for every value of every fixed-choice answer: the full product of all fixed-choice answers except county in the build test, and in production each answer's every value in turn for every ground and unit, plus every county once. Land shapes: the corner, each side 0.001 m less, each side at its limit with the other side large (in both label orders where the ranges allow), and a 0.5 m grid up to the ranges' largest values in the build. The remaining assumption (land between grid points) is stated in RISK-215. "In plain words" now says what the checks prove | ADR-016 (2), (8); 05 "Lineage and quality", RISK-215, VER-212 (1), (2) |
| F-038 disagreement paths and FR-009 | Fixed as the reviewer suggested, within Option B. The unchanged engine is asked one answer at a time (`inputs_out_of_range` with that answer kept and the others from the startup-proved fit set; the land by `rule_plan`), so the farmer is told exactly the answers the engine refuses. Each range shown is accepted by the engine with his other answers just before it is shown, from the copy or else recomputed from the loaded tables. The general lines are gone; only a "no range" line naming the answer remains, for drift the checks missed, stated as an FR-009 exception in the trace row, ADR-016 Consequences and RISK-215. Any difference between the two lists, including both refusing on different answers, is counted and alerted to komy (SMS and email). The "reconciles" sentence is corrected | ADR-016 (7); flow 2a (iv), (v); trace row FR-009; failure table; 05 "Lineage and quality", failure modes, RISK-215, VER-212 (3) |
| F-039 off-list budget under the override | Fixed. An off-list budget value is refused by the form list in flow 2a (ii), whatever the copy or the engine say, with the budget-choice line plus a line for each other answer the engine refuses; VER-212 (3) adds a stricter copy and an engine that would plan | ADR-016 (4), (7); flow 2a (ii); VER-212 (3) |
| F-040 RISK-210 and what a drift refusal closes | Fixed with the preferred design. A failed copy sign-off or drift check closes only new submits (busy message, turned away count, SMS and email to komy); plan reading, confirm, final designs, remakes, delete, komy's page and the jobs continue, because none reads the copy. ADR-014's switch checks exclude it. The optional relief is adopted: a table change that alters no copy number keeps the copy, with the checker's written check stating it is unaffected and the drift checks passing; otherwise a new copy version is re-checked with the table. RISK-210, "Releasing a corrected table" and the operational row name this | ADR-016 (3), (8); ADR-014; "Deployment" (startup checks, releasing a corrected table); "Operational ownership"; 05 RISK-210 |
| F-041 flow-2 order | Fixed. Flow 2a (iv) is the single engine run, before the token is claimed; 2d uses its result and recomputes nothing; a table gap at 2a gives the neutral message with no plan row; the sequence diagram puts the checks and the engine before the claim | flow 2a, 2d; sequence diagram |
| F-047 land never asked when another answer is refused (design-008) | Fixed with the reviewer's fix, within Option B and with the engine untouched. Whenever the one-answer asks accept the length and the width, the land is judged by the engine. If the range passes on the submitted answers, the single run decides. Otherwise one more `rule_plan` runs with the submitted unit, length, width, ground and fixed choices, and fit-set layers and budget band (the fit band also replaces an off-list one). `RuleOutOfRange` means the land is refused, which is exact since the land reads no layers or band (ADR-016 (2)). A table gap there gives the neutral message, impossible while the drift checks pass. The land line now appears beside the layers, budget-band or budget-choice line, and these submits count no disagreement. VER-212 (1a) adds the three combined fixtures; VER-212 (1) now expects the land ask in the engine set. VER-009 belongs to the approved requirements and is not edited | ADR-016 (7)(iv); flow 2a (iv); trace row FR-009; 05 "Lineage and quality", RISK-215 Treatment, VER-212 (1), (1a), (3a) |
| F-048 six sentences (design-008) | Fixed. The copy's contract-row versioning now follows ADR-016 (3). "Questions for komy" names the five "no range" lines, not the general lines. TB-9 says a copy problem closes new submits only and the planner starts. The 05 "Resume refused" row has a building-team session prepare and komy put live. Drift-closed submits count under their own turned-away reason, "limits list check failed", named in ADR-016 (7)(i), flow 2a, "Deployment", the failure table, "Observability" and the 05 daily counter row. ADR-016 (2) states that `placement.side` is copied into the sketch for drawing only and is not read by the land arithmetic | as listed |
| F-049 build test size (design-008) | Fixed. The full product covers only the fixed-choice answers the engine's decisions read (unit, ground, budget band: 16); every other answer's values run in turn for every unit and ground (520); the same 536 combinations run in the build and in production. The land grid runs once per unit and ground, in the build only. Expected size on the made-up tables: about 22,000 engine runs in the build and about 16,000 in production. Everything is exhaustive, within 5 minutes; only the grid step may widen (to 1 m and 3 ft, recorded) if checked tables ever exceed that, never the combinations. VER-212 (1) is bounded at about 4,000 submits | ADR-016 (8)(iii); 05 "Lineage and quality", VER-212 (1), (2) |
- **Design rework after execution (T-020, TASK-009, S4; design v002
  invalidated 2026-12-07) and after design review pass 003.** Changed:
  ADR-015, ADR-005, ADR-007, ADR-012; in this file the CON-001 trace row,
  "Integrations" (planner addresses), "Deployment" (logs, money settings),
  "Money rules" (locked step, Release, Tidy-up), flows 4, 9 and 12,
  "Rollout", "Order of edits to shared files", "Delegated to
  implementation", "Sources for the shared-style rework", Q-107 and
  "Readiness"; in 05 RISK-207 and VER-201, VER-206, VER-208, VER-210,
  VER-211. No DEC is proposed: DEC-002 and DEC-017 still govern and no
  decided option changes. The delivery map (SLICE-002) and the packet
  (TASK-009 AC2, S4, Prohibited-paths, and the explicit naming of E-3 and
  Q-107 (a)) are the slicer's to update after design approval.
- **Bound rework after T-020 pass 2 (design v005 invalidated 2026-12-07).**
  Only the narrow-phone block's bound changes: `max-width:420px` becomes
  `max-width:479.98px` (E-6, E-7), with VER-211's front-page widths, RISK-207
  and the 420 quotes in this file updated; I-001's own 420-pixel rule is
  unchanged and named as a separate rule. One reading for the lead: a scroll
  width of 472 would by itself overflow only windows below 472; E-6 reports
  overflow up to 479, so the design covers the whole reported range and
  VER-211 checks 472 and 479 explicitly.
- **Risk acceptances to re-confirm.** RISK-014's row, RISK-210 and RISK-213
  now state Q-082's "same day" in place of the assumed times; komy's
  acceptances of 2026-12-01 were given against the earlier wording. Whether
  they carry over is for the lead and komy as risk-owner; this design
  accepts nothing.
- **Design review passes 003 and 004, by finding.**

| Finding | Answer | Where |
| --- | --- | --- |
| F-019 look change beyond CON-001 | Fixed. The allowance and the T-020 facts are cited by register id (E-1 to E-4, with MANIFEST receipts); the CON-001 trace row states the switch-on look change, its limits, the allowance and CON-001's "later packet explicitly allows" clause; the packet must name the allowance | "Sources for the shared-style rework"; "Requirement trace" CON-001; ADR-015 Context, Decision, Consequences; 05 RISK-207 |
| F-020 `:has()` dependency | Fixed without re-asking komy: no fit rule uses `:has()` or another relational pseudo-class. I-002's own added lines render a hidden, empty planner marker element (only with the switch on) before the front-page header and as the first item of each menu; both fit blocks select through it with the sibling combinator `~`, which every browser supports. The wrong consequence statement is replaced. VER-211 (2) rejects any functional pseudo-class in the added selectors and (5) repeats the front-page cases in a second browser engine. Q-107's answer is unaffected, since the tradeoff the reviewer named no longer exists | ADR-015; "Order of edits to shared files"; 05 VER-211, RISK-207 |
| F-021 Q-104 insertion, Q-103, widths | Fixed. The Q-104 insertion is described (content: I-002's planner-link tag; place: the section-bar line, found by its content, immediately before `</nav>`; it is an edit of an existing line, the only one; checked by deleting the insertion and comparing byte for byte) with komy's receipt; Q-103 A is cited with its receipt; 04's width lists now equal ADR-015 and VER-211 | ADR-015 Context and Decision; "Order of edits to shared files"; 05 VER-211 (1) |
| F-022 stale text | Fixed. Header, "Rollout" (`sensitive_workflows=enabled`, Q-097, RISK-214) and "Readiness" updated; F-023 to F-026 answered below | this file |
| F-023 malformed plan-link paths, error email | Fixed. A catch-all route answers every other path under `/planner/` with the same 200 page (no 404 line); public planner views catch their own errors; the redaction filter on `django.request` and `django.security` removes the request object and token-shaped path values for planner paths before any handler, `mail_admins` included | "Integrations" planner addresses; "Deployment" logs; ADR-005; 05 VER-201 (malformed paths, forced error with a made-up admin address), SPIKE-005 inventory |
| F-024 word list in the resume | Fixed by limiting the comparison to the checked rule tables FR-014 names; a held result with unchanged tables is checked again against the current word lists without an AI request, and only one that fails is deleted and remade (Q-020: nothing that failed the check is shown). No reading is left for the lead | Flow 9 steps 1 to 3; ADR-012; 05 VER-208 (6) |
| F-025 where the fingerprint is checked | Fixed. The one locked step compares the running process's fingerprint with the recorded one at every admission, as its first check | "Money rules" (locked step (0)); "Deployment" money settings; ADR-007; 05 VER-210 (5) |
| F-027 Q-082 and Q-083 not carried in (design-004) | Fixed. Both answers land with their exact recorded wording and receipt; komy performs every production step, same day, from his tablet with a building-team session guiding him and checking each output; the 1-hour, 4-hour and 2-working-day assumptions are replaced by "same day" and RISK-014 and RISK-213 say the 4-hour target no longer holds; 3-year retention with deletion by the daily job; open questions emptied, Q-107 shown as answered; headers updated. The design applies Q-083's 3 years also to counters, month rows and money-settings records, which the question covered but the recorded answer does not list; stated in 05 for the lead | "In plain words", "How the answers since Gate 3 land", worker row, "Capacity", "Operational ownership", "Questions for komy"; 05 header, "In plain words", "Retention", "Backup, restore and recovery", "Failure modes", RISK-014 row, RISK-210, RISK-213 |
| F-028 marker zero size (design-004) | Fixed both ways: the marker carries an inline `display:none` besides `hidden`, which no non-`!important` rule overrides (the shared templates hold none at 7d076b3); and VER-211 (4) checks with the switch on that each marker has no box and that removing it changes no element's box where no fit block applies | ADR-015 Decision and Consequences; 05 VER-211 (4) |
| F-026 show versus release | Fixed. Order: write the plan as final shown, then release; the hourly tidy-up releases any open set-aside whose live plan has its final design shown; same for a held final design shown after a resume | "Money rules" Release and Tidy-up; flows 4 and 12; ADR-007; 05 VER-206 (8) |
- **Design review pass 001, by finding.**

| Finding | Where it is answered |
| --- | --- |
| F-001 stuck confirm or remake | Flow 16 (running attempt with a 5-minute limit, cleared by the next press or the hourly sweep, return state per kind); flows 2b, 4, 6, 14; "Money rules" Settle and Release (a request for a deleted plan settles its own hold and discards its result); state diagram; failure table; ADR-002, ADR-007, ADR-012; VER-206 kills the process in "writing", "confirming" and "writing_remake" and deletes a plan during a running request |
| F-002 pause and 60 outside the lock | "Money rules" (the one locked step re-checks the harm pause and the day's count; every writer of the pause takes the same lock); flows 2c, 2e, 9, 12; ADR-007, ADR-012, ADR-013; VER-207 |
| F-003 resume across two databases | Flow 9 steps 1 to 3 ("resuming" stays a pause; refusal before any planner-database change; idempotent removal; retry by button and hourly job); flow 12; ADR-012; VER-208. Removal is not lazy: it finishes before the pause ends, so FR-014's "at the resume" holds without a reconciliation through the lead |
| F-004 switch off and logs; jobs | "Deployment" (200 "not available" page for every planner address, no address in logs, jobs and heartbeat in every switch state); ADR-005, ADR-014; VER-201, VER-204 extended |
| F-005 set-asides on a money-settings change | "Money rules", flow 17, "Integrations" (money settings), "Deployment"; ADR-007; VER-210 (the design-stage case beside VER-008, which belongs to the approved requirements) |
| F-006 corrective restore | "Rollback" steps 1 to 6 (missing cost recorded from komy's Console reading, safe-side double count; day count set to 60 on a same-day restore; switch off until done); 05 "Backup, restore and recovery"; VER-206 |
| F-007 double tap | Flow 2b (token claimed by a unique insert before any money step; the loser touches no money and no count); failure table; VER-207 |
| F-008 visitor address | "Integrations" (rightmost `X-Forwarded-For` only from the trusted front door; Caddy file unchanged); TB-0; ADR-013; VER-203 hosted-copy check |
| F-009 komy's actions and CSRF | TB-1, TB-4, flow 8; ADR-005; 05 threat row; VER-209 |
| F-010 counting a held final design | Flow 12 "Counting" (once, when produced: stored shown or held, in that moment's EAT month); ADR-012 |
| F-011 retention of platform rows | 05 "Retention, residency and deletion" (released ledger entries deleted within about an hour; other records kept 3 years, Q-083 a, then deleted by the daily planner job) |
| F-012 re-valuation method | "Delegated to implementation" now limited to arithmetic; "Money rules" Rate change states DEC-017 Record 2's mechanism. No superseding DEC is needed |
| F-013 shared-file edits | ADR-015 (new), "Order of edits to shared files" cut to the file list, each initiative's own lines, and the ordering rule; I-002 adds its own display rule and never edits I-001's; checked against I-001 design v003 and handoff v002 TASK-005 |
| F-014 who acts in production | "Operational ownership" table: komy performs every step, same day, guided by a building-team session (Q-082); RISK-213 (accepted by komy) and RISK-014, RISK-210 state it |

- **No disagreement with any finding.** None is withdrawn or disputed.
- **DEC-016 reading (F-004).** With the switch off, planner addresses now
  answer a fixed 200 "not available" page instead of behaving as if the
  planner did not exist. No planner form, plan, link or tab is served, which
  the design reads as within DEC-016's acknowledged "hides the planner, its
  front-page link and tab". If the lead reads DEC-016 as requiring a
  not-found answer, the alternative is a not-found answer with the
  address removed from Django's log line by the redaction filter, which
  SPIKE-005 would then have to prove; that would be a question for the
  sponsor.
- **Restore-day stop (F-006).** Setting the day's count to 60 after a
  same-day restore stops new preliminary plans until midnight. This keeps
  FR-018's exact 60 and is a design choice, stated to komy in plain words
  at the top of this file, not a new requirement.
- **DEC-017 is decided (Option A)** and supersedes DEC-013; ADR-007 names
  it. No new or superseding DEC is proposed in this pass.
- **Base for "existing tests unchanged".** VER-013 compares with caa931d8.
  I-001's merged tests are newer; this design treats them as unchangeable
  too (RISK-207, ADR-015). The lead decides the I-002 packet's Base-sha at
  Gate 6.
- **Spikes.** Per Q-072 a, SPIKE-004 and SPIKE-002 are not run before Gate
  4 approval; the packet must carry them as the first job with
  stop-and-return conditions.
- **Specialist consultations.** LP-P1 to LP-P5 and FR-017 name the vet or
  livestock officer, the fundi or quantity surveyor, the translator and
  the lawyer; recording them (`pex.sh specialist require`) is a lead
  action. The design also recommends the lawyer reads 05 "Privacy"
  (in-memory use of internet addresses, DEC-015).
- **LP-P6 record.** SRC-052 quotes the platform's LP-2, LP-3 and LP-7 to
  LP-10; with SRC-034 (LP-1, LP-4, LP-5, LP-6a, LP-6b, LP-11) every item
  LP-P6 requires is quoted from repository text. Neither record shows the
  steps as done; VER-028 records that before launch.
- **Evidence recorded since the rework.** SRC-053 (front door, hosted test
  copy only), SRC-054 (production logging; nothing reads
  `X-Forwarded-For`), SRC-055 (restore runbook targets; komy as
  maintainer), SRC-056 (Caddy `X-Forwarded-For` defaults) and SRC-057
  (Django logs 4xx and 5xx with the path) are cited where the design relies
  on them (F-004, F-006, F-008, F-014; ADR-005, ADR-013, ADR-014). Two gaps
  stay open and are stated where they matter: the production front door is
  not in the repository (re-checked under SPIKE-006 and VER-203), and
  whether Caddy or gunicorn write access logs by default is not established
  (RISK-201, SPIKE-005).

## Readiness for design review
Ready to freeze for design review pass 009, against requirements v014:
the FR-001 and FR-009 rework for DEC-018 Option B (ADR-016, RISK-215,
VER-212, VER-213) and design reviews 005 to 008 (F-029 to F-049) are
answered by number under "Notes for the lead", none handed on
unanswered. Earlier: findings F-001 to F-014 were
closed in pass 002; design-003's F-019 to F-026 and design-004's F-027 and
F-028 are answered by number under "Notes for the lead". Q-082, Q-083 and
Q-107 are answered and land in the design ("How the answers since Gate 3
land"); komy accepted RISK-213 as risk-owner (user-turn:2026-12-01/Accept
RISK-208, RISK-209, RISK-210, RISK-212, RISK-213). No question is open for
this design.
