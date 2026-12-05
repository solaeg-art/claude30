# System design

> Author: system designer. Design pass 002 for I-002 (Gate 4). Follows the
> approved requirements v012
> (sha256:e4247b602d1fe8c577638dadef2d96931ffaf100fb3d6664a5b322f2f6305ef9)
> and the decided records DEC-002, DEC-003, DEC-006, DEC-007, DEC-008,
> DEC-010, DEC-011, DEC-012, DEC-014, DEC-015, DEC-016 and DEC-017 (all
> Option A, decided by komy). DEC-001, DEC-004, DEC-005, DEC-009 and DEC-013
> are superseded and not used; **DEC-017** (sponsor, Option A: one money
> ledger in the platform database) replaces DEC-013, which no longer fitted
> v012 (see `03-options.md`, "Re-check against v012"). This design never
> fills a human decision.
>
> Evidence: SRC-001 to SRC-052. Repository facts come from the execution
> repository read with `git show` at base SHA
> caa931d839459d1e98657627053669b0752766c0, labelled "designer read at
> caa931d8". I-001's approved design v003 is reused where it applies and
> named each time. Diagrams: mermaid. ADRs are in `adr/` beside this file.
> No production host is chosen yet (platform LP-1, SRC-034); the design states what
> any host must provide.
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
re-checked table is in place, which needs a release by the building team.
After you resume, kept-back plans are shown if their rules did not change,
or made again if they did; plans already shown that used a wrong rule
carry a notice and are made again when the farmer next opens them.

Nothing more is needed from you before this design is frozen for review.
At design approval you decide, as risk-owner, whether to accept the
residual risks listed in `05-data-and-risk.md`.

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
| BR-005 nothing identifying, deletion, no platform copy after 31 days | No identity read; planner database with no backup; hourly deletion; token never in logs; counts only | ADR-001, ADR-002, ADR-005 | VER-004, VER-006, VER-019, VER-022, VER-201 |
| BR-006 free, exact KES 25,000 cap with set-asides | Money rules: hold, set-aside, settle, release, re-value, carry-over; daily limits; Anthropic backstop (DEC-017) | ADR-007, ADR-013 | VER-008, VER-030 |
| BR-007 privacy rules, exception, terms | Notice on the form; rights on the plan page; inventory exception; LP-P7 record | ADR-008, ADR-009, ADR-010 | VER-020, VER-028 |
| BR-008 county note, no siting | County note fixed on every plan; siting-distance list in the check | ADR-004 | VER-017, VER-026 |
| BR-009 public only after every launch precondition | Production switch off until VER-028 (DEC-016), which records LP-P1 to LP-P7 (LP-P6: platform LP-1 to LP-11, SRC-034, SRC-052); startup refusals | ADR-003, ADR-008, ADR-014 | VER-028, VER-204 |
| FR-001 form with allowed inputs only | Fixed-choice form, no free text; ranges from the rule tables | ADR-003 | VER-001 |
| FR-002 preliminary plan | Flow 2 | ADR-003, ADR-004, ADR-006 | VER-002 |
| FR-003 AI text checked | The check (layout, slots, number reader, lists), also for every remake | ADR-004 | VER-003, VER-023 |
| FR-004 private link and visits | Light page with "Open my plan" and "Open for help"; only "Open my plan" and "Confirm" move the clock | ADR-005 | VER-004, VER-012 |
| FR-005 final design and roadmap | Flow 4; printable drawing generated from rule numbers | ADR-004, ADR-011 | VER-005 |
| FR-006 deletion | Hourly deletion job in the planner database, releasing set-asides (DEC-017) | ADR-002, ADR-007 | VER-006, VER-019 |
| FR-007 only allowed fields to Claude | Request builder takes only the named inputs and rule outputs, also for remakes | ADR-006 | VER-007 |
| FR-008 exact cap, set-asides, releases, re-valuation, remakes | "Money rules" and flows 2, 4, 11, 13, 14 (DEC-017) | ADR-007 | VER-008 |
| FR-009 plain message when inputs do not fit | Rule engine refuses before any Claude call | ADR-003 | VER-009 |
| FR-010 monthly count of final designs | Daily counter rows in the platform database (I-001 ADR-003 pattern); each plan's first final design counted once | ADR-002, ADR-012 | VER-018 |
| FR-011 notice before submit | Notice block on the form from the approved catalogue; Anthropic sentence chosen by the recorded arrangement | ADR-008 | VER-020 |
| FR-012 counts and alerts | Outcome counters including remakes; alerts (a), (b), (c); short-failure list exactly as FR-012, everything else lasting | ADR-006 | VER-021 |
| FR-013 no signed-in identity; komy sees counts | Planner code never reads the session or account; komy's planner page shows counts only | ADR-001 | VER-022 |
| FR-014 reports, harm pause, held results, findings, notices, remakes | Flows 9, 12, 13, 14; resume refused while a table found wrong has no newer signed version | ADR-012, ADR-003 | VER-024 |
| FR-015 too many layers, water or power none | Rule engine outputs and fixed reason texts | ADR-003 | VER-025 |
| FR-016 four extra answers | Rule tables per choice, including each "not sure" | ADR-003 | VER-027 |
| FR-017 a changed table used only after its checker's re-check | Version and checker capacity in every sign-off; production refuses an unsigned or wrongly signed version; plans record the versions they used | ADR-003 | VER-029 |
| FR-018 daily limits | Overall 60 counted exactly in the platform database; per address 5 in web-process memory (DEC-015); only shown starts count toward 5; remakes, confirms and finals not limited | ADR-013 | VER-030, VER-203 |
| NFR-001 light pages | Server-rendered pages without script; drawing as inline SVG measured separately | ADR-011 | VER-010 |
| NFR-002 plan within 60 seconds (95 percent) | Time budget per call; SPIKE-003 measures | ADR-006 | VER-011 |
| NFR-003 deletion on time | Hourly job; heartbeat alert after 3 hours | ADR-002 | VER-006 |
| NFR-004 links cannot be guessed | 256-bit random token; only its hash stored | ADR-005 | VER-012 |
| NFR-005 spend never passes the cap | One locked check per request over recorded cost, holds and set-asides (DEC-017) | ADR-007 | VER-008 |
| NFR-006 check accuracy | Fixed test set in the build, rerun on every change | ADR-004 | VER-023 |
| CON-001 platform unchanged | Only the listed existing files change, each named under "Order of edits to shared files"; existing tests unchanged | ADR-001, ADR-010 | VER-013 |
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
company (not chosen, LP-1, SRC-034); the building team, which releases corrected
rule tables after the checkers' re-checks (FR-017). The boundary is the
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
  BT[Building team] -->|release with re-checked, signed tables| P
  H[Hosting company in Kenya - not chosen] --- P
```

## Containers and boundaries
No new deployable unit and no new process (DEC-012; Q-063). One new data
store (DEC-003).

| Unit | New responsibility | Owner |
| --- | --- | --- |
| New planner module (a new Django app inside the platform, ADR-001) | Form, rule engine, rule-table loader and sign-off check, Claude client, the check, plan pages, held results and remakes, rights section, deletion and tidy-up job, counters, money rules, komy's planner page | Building team builds; komy operates |
| Planner database (new store, ADR-002) | Plans only: inputs, rule outputs, each result's text and the table versions it used, held results, token hash, state, last visit, confirm choice, set-aside reference and amount (DEC-017), remake attempts of the day | Building team builds; komy as data-owner; host runs it in Kenya |
| Platform database (existing) | New tables for counts, the money ledger and month rows (DEC-017), cost entries, the exchange rate, harm-pause records and findings, the arrangement record; nothing about any farmer | Building team; komy |
| Existing web process | Runs planner pages, including remakes started by "Open my plan"; gets threads and a longer timeout through its environment settings (ADR-006); holds the per-address day counts in memory (DEC-015) | Building team; komy as operator |
| Existing worker process | Runs two new planner jobs from the job list (hourly deletion with money tidy-up; daily summary acting on the 1st) | Building team |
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
| Planner addresses | `/planner/sw/` and `/planner/en/` roots (form, notice), the plan link `/planner/<lang>/p/<token>/` (GET only), and fixed POST addresses for submit, open, help, confirm and delete that carry the token in the form body, never in the address (ADR-005) | Building team | Public; a scheme change keeps redirects |
| Front page link and tab | "Farm planner" in the front page's section bar and a tab in every role's menu, opening `/planner/sw/` with a link to English on every page (Q-071) | Building team | Existing pages change only there (CON-001) |
| Claude Messages API | One non-streaming request per plan step or remake, to the planner workspace's key; model from an allowed list that excludes Covered Models; no Files, Batch or Safeguards features; no user identifier or metadata; reply size limit set per step; client retries switched off (ADR-006, ADR-008) | Building team; Anthropic owns the API | Pinned client library version; model change reruns NFR-006 and LP-P7 (b)(v) |
| Reply layout | Claude replies in a fixed sectioned layout with numbers written as named slots; anything else is withheld (ADR-004) | Building team | Changes rerun the NFR-006 set |
| Refusal classes | FR-012's short-failure list, exactly; every other refusal is lasting (table under "Failure, retry, idempotency and consistency") | Building team | Anthropic may add forms (SRC-042); a new form is lasting by default |
| Rule tables and sign-off records | Plain tables kept with the code; each table has a version number and fingerprint and belongs to the LP-P1 or LP-P2 list; each sign-off record names table, version, fingerprint, checker capacity, check date, written check reference and komy's approval date (ADR-003) | product-owner approves; building team files | Every change is a new version and a new sign-off (Q-030, Q-075, FR-017) |
| Word lists of the check | Medicine, vaccine product, dose, diagnosis, structural, siting-distance and warmth-method lists as data files, signed off like rule tables; the money-path pattern reused by reference (ADR-004) | risk-owner approves; vet reviews medicine and dose lists (LP-P5) | Same as rule tables |
| The wording list (Q-070) | One English and Swahili catalogue of the planner's other fixed wordings: busy, monthly pause, harm-pause new-plan and confirm messages, daily-limit message, expired page, the notice "used a rule since corrected", the notice "made under corrected rules", buttons and labels; its fingerprint carries komy's approval record. The warning, the privacy notice and the county note stay with the translator and lawyer (LP-P3, LP-P4) | product-owner approves | A changed entry is a new fingerprint and a new approval |
| Inventory exception | A component outside Kenya passes only if it names an exception id found in the code-held exception list, which cites the lawyer-checked record; shown as "allowed by exception" (ADR-010) | data-owner | List changes need a release |
| Alerts | `alerts.send(kind, message)` with counts only; kinds for alerts (a), (b), (c), harm pause recorded, resume refused, a missing exchange rate and a stopped job (heartbeat) | Building team | Existing function unchanged |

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
  gunicorn or Django. The planner adds its own rules in ADR-005.
- **Production public switch (DEC-016, ADR-014).** A production setting,
  off by default, without which production serves no planner page, no
  front-page link and no tab; it can be on only when the startup checks
  pass, and is turned on as the operator step after VER-028 is recorded.
  Test copies run with it on.
- **Startup checks in production (ADR-003, ADR-008, ADR-014).** Production
  refuses to run the planner if any rule table or word list lacks a
  sign-off matching its version and fingerprint, or carries a sign-off by
  the wrong checker capacity for its list (FR-017); if the wording list
  lacks komy's approval; if the recorded Anthropic arrangement is not one
  of the two allowed or its notice sentence is not approved; if the
  configured model is a Covered Model; or if the planner database server
  reports its recovery archive on (`archive_mode`). Disk snapshots cannot
  be seen from inside and are inspected under VER-019 (VER-204).
- **Releasing a corrected table during a harm pause.** A corrected table
  is an ordinary release: new version file, the checker's sign-off and
  komy's approval filed with it, startup check passes. The release does not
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
| TB-1 Internet to planner form and submit | Anyone | None (FR-001) | Fixed fields validated server-side against the rule tables; no free text; form token for idempotency; daily limits (FR-018, DEC-015); concurrency limit; harm pause and cap checks before any call; no cookie set; CSRF not used on planner POSTs because no ambient credential exists |
| TB-2 Internet to plan link and its buttons | Whoever holds the link | The 256-bit token is the only authorisation (FR-004, NFR-004); the planner service enters `policy.system_scope` only after the token matches | GET shows only the light page; buttons POST the token in the body; unknown and deleted tokens get the same 200 "expired" page; no cookie; only "Open my plan" can start a remake |
| TB-3 Signed-in session to planner pages | Signed-in party | Existing session is present but never read by planner code | Planner code does not touch `request.user`, the session or the policy module's role checks (ADR-001) |
| TB-4 komy to komy's planner page | komy only | Existing back-office sign-in and the policy module's komy check | Counts, exchange rate, report counters, harm report, finding, resume; resume refused by the planner while a table found wrong has no newer signed version; events with ids and counts only |
| TB-5 Platform to Anthropic | Server code | Planner workspace key held in the production environment only | Allowed fields only (FR-007); no token, address or identity; TLS; lasting refusals alert (FR-012 c) |
| TB-6 Anthropic reply to the farmer's screen | Claude's text (untrusted) | none | Layout parse, slot fill, number reader, word lists; failing text never shown (FR-003); text is HTML-escaped |
| TB-7 Planner module to planner database | Server code | Planner database credentials; guarded manager on planner models, reachable only through the planner service | No other module can list plans; komy has no page that lists plans (FR-013; A-003) |
| TB-8 Platform to hosting company | Network and disks | Host's own | Planner database host settings: no backup, archive or snapshot (SPIKE-006, VER-019) |
| TB-9 Building team release to production | Building team | Existing release path | Startup check refuses any rule table or word list without a matching sign-off by the right checker capacity and komy's approval (FR-017) |

## Money rules
(DEC-017 Option A: one money ledger in the platform database)

- **Amounts.** A step's most-cost is its prompt and reply limits at the
  price table, in US dollars: a preliminary plan step and a final design
  step each about $0.062 (KES 8 at the designer's assumed rate; "Capacity").
- **Ledger (platform database).** A hold entry and a set-aside entry carry
  a random reference (not the token, not the plan id), a dollar amount, an
  open or released state and dates. The plan keeps its set-aside reference
  and the dollar amount set aside. Cost entries hold the EAT date, step
  kind (preliminary, final, remake), model, word-pieces, dollars, the rate
  and KES; no plan reference and no time of day.
- **The one check.** Every Claude request starts only inside one
  transaction that locks the current EAT month row: month's recorded KES
  cost + (all open holds and set-asides in dollars) x current rate + (the
  new request's amounts) x current rate <= KES 25,000. For a new
  preliminary plan the new amounts are its hold plus its set-aside. For a
  final-design attempt or a remake of a held final design, the request
  starts only if what is left of its own set-aside plus the free room
  covers its most-cost, and the hold takes the difference. For a remade
  preliminary plan only a hold is taken. For a remade shown final design
  the whole hold comes from free room.
- **Settle.** When the request ends, a cost entry records the actual cost
  (or the most-cost if no reply arrived) at the current rate, the hold is
  released, and for a final design the cost is taken out of its set-aside.
- **Release.** A preliminary start that shows no plan releases its
  set-aside at once. A set-aside is released when the final design is
  shown or the plan is deleted (deletion job, "Delete my plan now"). A held
  result keeps its set-aside until it is shown, remade or deleted.
- **Rate change.** komy's new rate takes effect at once for every open
  amount, because amounts are in dollars; recorded KES costs do not change.
  If the open amounts no longer fit, the check fails for every request
  until they fit or the month changes, and farmers see the pause message
  and keep their plans (FR-008 oracle (1), (3)).
- **Month change.** The first check after 00:00 EAT on the 1st creates the
  new month row with zero recorded cost; open amounts are not tied to a
  month, so they count against the new month by themselves.
- **Tidy-up.** The hourly job releases open holds older than the time
  budget plus 10 minutes (recording their most-cost) and open set-asides
  older than 2 hours whose reference no live plan holds (a lost planner
  database, a crash between two steps).
- **Backstop.** A monthly spend limit on the planner workspace about a
  quarter above the cap at komy's rate (DEC-013's backstop, kept by
  DEC-017); reaching it raises alert (c).

## Runtime flows
1. **Form.** GET `/planner/sw/` (or `/en/`): the form with the twelve
   allowed fields, the "layers only" statement, the warning and the notice
   block above the submit button (FR-011), and a hidden fresh 256-bit form
   token that becomes the plan link's secret. Nothing is stored. If a harm
   pause or the monthly cap is in force, the form shows the matching fixed
   message from the wording list instead of the submit button.
2. **Submit and preliminary plan.** POST to the fixed submit address with
   the fields and the form token.
   a. Validate fields (FR-001, FR-009); out-of-range or non-fitting inputs
      get the plain message, no plan, no Claude call.
   b. If a plan with this token's hash exists, show it (repeat tap, back
      button, lost reply): no second call (idempotency).
   c. In order, each turning the farmer away with its fixed message, a
      "turned away" count and no call, counting toward neither daily
      limit: harm pause; overall daily limit (the day's start count in the
      platform database has reached 60); per-address limit (this web
      process's memory shows 5 shown starts plus running starts for the
      address today, DEC-015); concurrency limit (4 calls running).
   d. Rule engine computes every plan number from the signed-off tables
      (FR-002, FR-015, FR-016), with each table's version and fingerprint.
   e. The one check (DEC-017): lock the month row; if the hold and
      set-aside do not fit, the monthly pause message and no call;
      otherwise write both ledger entries and add one to the day's overall
      start count in the same transaction; add one running start for the
      address in memory.
   f. Insert the plan in state "writing" in the planner database with its
      set-aside reference (last visit = now: the farmer's own submit is a
      visit by a person).
   g. Build the request from the allowed fields and rule outputs only
      (FR-007); call Claude within the time budget (ADR-006).
   h. Settle (cost entry, hold released); count the outcome (FR-012).
   i. Run the check (ADR-004). Pass, no harm pause: store the text with the
      versions used, state "preliminary", show the plan with the plan link,
      the warning in both languages, the structure note and the county
      note; the address's shown count rises by one. Pass, harm pause
      recorded meanwhile: flow 12. Fail, refusal or silence: release the
      set-aside, delete the plan row, show the busy message, count withheld
      or not made, evaluate alerts (FR-012); the address's running start
      ends without counting toward its 5.
3. **Open the link.** GET the plan link: a light page naming only the
   planner, with "Open my plan" and "Open for help" buttons; no plan
   content; nothing recorded. Unknown or deleted token: the same "this
   plan has expired, start again" page with status 200. Pressing "Open my
   plan" (POST, token in body) sets last visit to now (also during a harm
   pause) and then: shows the plan (with the notice of flow 13 if it
   applies); or, during a harm pause, shows the pause message in place of a
   held result (flow 12); or, after a resume, starts a due remake (flow 14).
4. **Confirm and final design.** "Confirm this plan" (POST, token in body)
   counts as a visit. If a final exists or is being written, show it or the
   busy message. If a harm pause holds, the fixed confirm-during-pause
   message, no call; plan, confirm choice and set-aside stay. If the
   preliminary plan carries the notice of flow 13 and has not been remade,
   no final-design request: the remake of flow 14 runs first. Otherwise the
   final-design attempt passes the one check (its set-aside plus free
   room), calls Claude, checks, stores the final with the versions used,
   shows it with the printable drawing (ADR-011), releases what is left of
   the set-aside and counts a final design if this plan's first (FR-010).
   A failure returns the plan to "preliminary" with the busy message; a
   further attempt runs only if the check still passes, otherwise the
   monthly pause message and the plan stays.
5. **Help opening.** "Open for help" (POST, token in body) shows what the
   farmer would see (a held result is never shown; a noticed plan shows its
   notice) and changes nothing: no visit, no count, no remake, no copy
   (Q-048, FR-013).
6. **Rights and delete.** The plan page carries a "What we keep" section:
   what is kept, until when, that no platform copy outlives 31 days, the
   Anthropic sentence for the recorded arrangement, and "Delete my plan
   now" with a confirm step; deletion removes the plan row at once and
   releases its set-aside (DEC-014, ADR-009; release by DEC-017).
7. **Deletion and tidy-up job.** Hourly worker job: delete every plan
   (held results included) whose last visit is more than 30 days ago, and
   every "writing" row older than one hour; release their set-asides; then
   the money tidy-up of "Money rules"; record the counts deleted and
   released (numbers) in the job's run row. Hourly runs meet "first daily
   run, never later than 31 days" with about 23 hours of margin; the
   heartbeat alerts after 3 hours without a completed run (NFR-003).
8. **komy's planner page.** Daily and monthly counts (requested, withheld,
   not made, remake attempts, turned away by each limit and pause, final
   designs, wrong-plan and harm reports), the month's recorded cost, the
   open holds and set-asides in KES at the current rate, the exchange rate
   with its history, the backstop value komy recorded, the harm-pause
   state with its finding, and the buttons "Record wrong-plan report",
   "Record harm report", "Record finding" and "Resume". No plan, input,
   text or link is shown or searchable (FR-013).
9. **Harm pause, finding and resume.** "Record harm report" opens a harm
   pause in the platform database, counts the report and alerts komy;
   from then no Claude request starts for a new preliminary plan, a final
   design or a remake; existing links keep opening plans. "Record finding"
   (as soon as the checker reports, apart from any resume) stores either
   "no table found wrong" or the tables found wrong, each with the version
   and fingerprint in use, chosen from the loaded tables. "Resume" first
   asks for a finding if none is recorded, and is refused, with the reason
   shown and an alert, while any table recorded as found wrong is still
   loaded at that version or lower, that is, until a release brings a newer
   version with the right checker's sign-off and komy's approval (FR-017,
   Q-079 a). On resume, flow 12's held results are settled and remakes
   become due (flows 13, 14). A month change during the pause starts the
   new month row but does not end the pause.
10. **Month change.** The first check after 00:00 EAT on the 1st creates
    the new month row with the cap; open holds and set-asides carry
    (DEC-017). A daily job, acting on the 1st, sends komy the
    previous month's counts and cost and reminds him to check the rate
    against Anthropic's bill (Q-049).
11. **Exchange-rate change.** komy enters a new rate; it applies to every
    open amount at once (DEC-017); the page shows the open amounts
    at the new rate and warns if they no longer fit under the cap, in which
    case no request starts until they fit or the month changes.
12. **Held results (Q-077 b).** A request already running when a harm
    report is recorded ends normally: settle and check. If it fails, it is
    handled as in flows 2 and 4 and nothing is held. If it passes, the
    result is stored as held with the versions it used and is not shown:
    a held preliminary plan shows the pause message with the private link
    and counts as a shown start for the address on its start day; its
    set-aside stays; a held final design's cost comes out of its set-aside
    and the rest stays. Opening the link during the pause shows the pause
    message in place of the held result (for a held final design, the
    preliminary plan with the pause message). At resume: if every version
    it used is still the loaded version, it is shown at the next opening
    with no new request (a held final design then releases what is left of
    its set-aside and is counted under FR-010 once); otherwise the held
    text is removed and a remake is due (flow 14). FR-010 counts a held
    final design once, when produced.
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
    when such a remake starts). A failed remake keeps the plan, its notice
    and its set-aside; the next attempt waits for the next press. A
    noticed preliminary plan cannot be confirmed until its remake is shown.
15. **Arrangement change.** If Anthropic grants zero retention in writing
    (DEC-011), komy repeats LP-P7 (b); the building team releases the
    approved Q-064 a sentence; the recorded arrangement setting is changed
    in the same step; the startup check refuses any mismatch (ADR-008).

```mermaid
sequenceDiagram
  participant F as Farmer's phone
  participant W as web (planner)
  participant DB as Platform database
  participant PDB as Planner database
  participant A as Anthropic
  F->>W: POST submit (fields, form token)
  W->>PDB: plan with this token? (no)
  W->>W: validate, harm pause, daily limits, concurrency, rule engine
  W->>DB: lock month row; hold + set-aside; day start count +1
  W->>PDB: insert plan "writing" with set-aside reference
  W->>A: allowed fields + rule numbers (one call, budgeted)
  A-->>W: reply or refusal
  W->>DB: cost entry; release hold
  W->>W: check text (layout, slots, numbers, lists)
  alt passes, no harm pause
    W->>PDB: store text + versions, state preliminary
    W-->>F: plan + private link + warning + notes
  else passes, harm pause recorded meanwhile
    W->>PDB: store as held preliminary
    W-->>F: pause message + private link
  else fails, refused or silent
    W->>DB: release set-aside; alerts (a)/(b)/(c) if due
    W->>PDB: delete plan row
    W-->>F: "The planner is busy, please try again later"
  end
```

```mermaid
stateDiagram-v2
  [*] --> writing: submit passes limits and the one check
  writing --> preliminary: text passes, no pause
  writing --> held_preliminary: text passes, harm pause recorded
  writing --> [*]: fail, refusal, silence (row deleted, set-aside released)
  held_preliminary --> preliminary: resume, versions unchanged
  held_preliminary --> remake_due: resume, a version changed
  remake_due --> writing_remake: Open my plan, check passes
  writing_remake --> preliminary: remake passes
  writing_remake --> remake_due: remake fails
  preliminary --> confirming: confirm, no pause, no notice
  confirming --> final: text passes, no pause
  confirming --> held_final: text passes, harm pause recorded
  confirming --> preliminary: fail, refusal, silence
  held_final --> final: resume, versions unchanged
  held_final --> preliminary: resume, a version changed (final remake due)
  preliminary --> [*]: 30 days after last visit, or Delete my plan now
  final --> [*]: 30 days after last visit, or Delete my plan now
```

The notice of flow 13 and a due remake of a shown result are conditions
on the "preliminary" and "final" states (computed from the finding and the
recorded versions), not separate states.

## Failure, retry, idempotency and consistency
| Flow | Failure | Behaviour |
| --- | --- | --- |
| Submit | Repeat tap, refresh, back button, reply lost on a weak connection | The form token is the plan's identity: a second submit with the same token never starts a second call; it shows the plan, or the busy message while state is "writing" |
| Any Claude request | Short failure (FR-012's list: no answer, timeout or dropped connection; HTTP 429 `rate_limit_error` with `retry-after`; HTTP 500 `api_error`; HTTP 504 `timeout_error`; HTTP 529 or 503 `overloaded_error`) | At most one retry, only if at least 25 seconds of the time budget remain (and `retry-after` fits); then busy message; counted as "not made" toward alert (b) |
| Any Claude request | Any other refusal (lasting: the classes below, and every form not in the short list) | Never retried (client library retries off); busy message; counted as "not made"; alert (c) at once on the first of each form, repeated for the same form at most once in 6 hours |
| Any Claude request | Check withholds the text | No retry; busy message; counted as withheld; alert (a) if the day's share passes 1 in 4 |
| Submit | Planner database unavailable | Busy message before any hold or call; error logged without the address; nothing counted as requested |
| Submit | Platform database unavailable | Existing error page; no call |
| The one check | Many requests at once near the cap | One locked month row serialises every check, so recorded cost plus open amounts never passes the cap (DEC-017) |
| The one check | No reply, so the actual cost is unknown | The most-cost is recorded (safe side); the rest of the hold is nil; a preliminary start releases its set-aside |
| The one check | Process dies between hold and settle | The hourly tidy-up records the most-cost for holds older than the budget plus 10 minutes and releases them; set-asides with no live plan after 2 hours are released (DEC-017) |
| Confirm or remake | Set-aside plus free room does not cover the attempt (after a failed attempt or a raised rate) | The cap wins: monthly pause message, no request; plan, confirm choice and set-aside stay; retried after the month changes (FR-008) |
| Remake | Visit while a remake runs; fourth attempt in an EAT day | Busy message, no request (FR-014) |
| Resume | A table found wrong still loaded at that version or lower | Resume refused with the reason; the pause holds; alert to komy |
| Harm report | Recorded while a request runs | The request ends normally; a passing result is held (flow 12) |
| Plan link | Unknown, deleted or mistyped token | 200 "expired" page, same for all three |
| Deletion job | Fails or the planner database is down | Next hourly run catches up; heartbeat alert after 3 hours; a plan would pass 31 days only after about 23 hours of failed runs |
| Month row | First request of a month races | Unique month key; the loser re-reads |
| Exchange rate | Not set | No plan starts; busy message; alert to komy once a day |
| Overall daily count | Two processes at once | Counted in the locked transaction of the one check, so the 61st start is always turned away (exact) |
| Per-address count | Two web processes, restart | Each process counts separately and a restart forgets; one address may reach about 10 in a day, which komy accepted (Q-073) |
| Counters | Counter write fails | Plan outcome stands; warning logged with the counter name only (I-001 ADR-003 pattern) |

Consistency model: the planner database and the platform database are
separate, with no cross-database transaction. Money is decided in the
platform database alone (DEC-017: one locked check, ledger entries
in the same transaction); the plan row is written after the money step, so
the worst inconsistency is money kept for a plan that does not exist, given
back by the hourly tidy-up (safe side: new plans may pause a little early,
never past the cap). Held and remade results change one plan row at a time.
Counts may differ from plans by the plans deleted since, which is intended
(FR-010).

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
| Daily and monthly counts: requested (every Claude request, remakes included), withheld, not made (refused or silent), remake attempts, turned away by each daily limit, by concurrency, by harm pause and by the monthly cap, invalid inputs, final designs (each plan once) | FR-010, FR-012, FR-014, FR-018, OUTCOME-001 | komy reads; sponsor reads the target | (a) withheld share over 1 in 4 in an EAT day; (b) not-made share over 1 in 4 in a day; each at most once a day |
| Lasting refusal by form | FR-012 (c), RISK-012 | komy receives; building team fixes the cause | At once on the first, then at most once in 6 hours per form |
| Month: recorded cost; open holds and set-asides at the current rate; cost entries with the rate used | FR-008, NFR-005, Q-049 | komy | Monthly summary on the 1st with a reminder to check the bill; a warning on the page when open amounts no longer fit after a rate change |
| Exchange rate age | FR-008 | komy | Daily alert while unset |
| Harm pause, finding, refused resume | FR-014 | komy | Alert when a pause opens and when a resume is refused |
| Deletion and tidy-up runs (numbers deleted and released) | NFR-003, FR-006, FR-008 | building team; komy | Existing heartbeat: no completed run for 3 hours |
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
  request and one ledger entry per open hold or set-aside, under 40,000
  rows a year.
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
3. **Money, limits and alerts (DEC-017):** ledger, the one check,
   set-asides, releases, rate re-valuation, tidy-up, daily limits,
   refusal classes, alerts (a) to (c), monthly summary. SPIKE-003 measures
   real costs on a spike copy.
4. **Harm pause and remakes:** harm report, finding, resume refusal, held
   results, notices, remakes and their bound, FR-010 once-per-plan count.
5. **Launch readiness:** inventory exception (ADR-010), production startup
   checks, the planner database on the production host (SPIKE-006), signed
   rule tables and word lists, the approved wording list and texts in both
   languages, the NFR-006 set at the agreed size.
Launch (BR-009): after VER-028 records LP-P1 to LP-P7 (LP-P6 being the
platform's own launch steps LP-1 to LP-11, quoted in SRC-034 and SRC-052),
the operator turns
on the production switch (DEC-016). Under `sensitive_workflows=fail-closed`
none of this can be handed to the building team until the project enables
sensitive work.

## Order of edits to shared files
Both initiatives change the same existing files. I-001's SLICE-001 packet
(handoff v002, approved; TASK-005) already fixes its own edits at base
caa931d8, so I-001 goes first in each file and I-002 builds on the result.
Each initiative's CON-001 allowance covers only its own lines.

| File | I-001 change (first) | I-002 change (second) | Rule |
| --- | --- | --- | --- |
| `templates/web/landing.html` | "Learn" link in the section bar, plus a display rule that keeps that one link visible below 860 pixels while the four existing section links stay hidden (TASK-005) | "Farm planner" link to `/planner/sw/` placed after "Learn" in the same bar; I-001's narrow-screen rule is extended to cover the planner link too | I-002's packet starts from the commit where I-001's TASK-005 is merged; if I-002 were ever first, the mirror rule applies |
| `templates/web/_nav.html` | "Learn" tab in each of the four role branches | Planner tab after "Learn" in each branch; komy's tab opens komy's planner page, which links to the public planner; the other roles' tabs open `/planner/sw/` | Same order; each branch gains exactly one I-002 line |
| `apps/core/jobs.py` | I-001's daily log-age job (its ADR-005) | Two entries: planner deletion and tidy-up (hourly) and planner monthly summary (daily, acts on the 1st); added after I-001's entry and before `heartbeats` | Dictionary entries only; whoever merges second rebases and keeps the other's entries |
| `config/settings/base.py` | I-001's content app in the installed apps | Planner app in the installed apps; a planner database alias with defaults that need no new environment value in the build; the planner router placed before the existing audit router | Both add one installed-app line each; I-002 changes no I-001 line |
| `config/urls.py` | `/learn/` routes | `/planner/` and `/komy/planner/` routes | Additive lines only |
| `apps/ops/inventory.py` | not changed by I-001 | Exception path (ADR-010, Q-063) | I-002 only |

I-001's tests added by its packets are treated by I-002 like existing
tests: they stay unchanged and must pass (RISK-207).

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
point. Plans are unaffected (separate store, not restored), and no plan's
last visit changes (FR-004). The restore runbook gets planner steps,
before the web process starts: re-create the set-aside entry for every live
plan whose reference is missing, from the amount the plan records
(DEC-017); compare the month row with Anthropic's usage page; and re-record
any harm report and finding made after the restore point (komy's alerts
list them), so the pause and the resume refusal hold.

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
written checks, releases of corrected tables, the NFR-006 set, the
restore-runbook steps and releases. Specialists (vet or livestock officer,
fundi or quantity surveyor, translator, lawyer) check what LP-P1 to LP-P5
and FR-017 name. Cost owner: sponsor (komy), at most KES 25,000 a month
for Claude plus the planner database server.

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
truth check; a price change also changes the most-costs of new holds and
set-asides.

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
| SPIKE-006 Host snapshots and the planner database (2 hours) | Once the production host is chosen (LP-1, SRC-034) | Before the production planner database is created; part of VER-019 | ADR-002 | Another Kenyan host for the planner database, or back to DEC-003 |

## Delegated to implementation
Delegated by the architect capacity (komy) through DEC-002 and DEC-012,
by the product-owner through DEC-006, and by the sponsor through DEC-017
(which keeps DEC-013's backstop), to the building team, within the ADRs:
- Model, field, app, template and URL-name details; migration layout; how
  the link and tab are added, within "Order of edits to shared files".
- The concurrency-limit mechanism, as long as at most 4 calls run at once
  across processes.
- Exact thread count, worker timeout and per-call timeouts within the
  stated budget, as SPIKE-004 and SPIKE-003 confirm.
- The reply layout's markers and slot syntax, and the prompt wording, as
  long as the NFR-006 set passes and only allowed fields are sent.
- Rule-table column layout, the version numbering and the sign-off
  record's file format, within ADR-003's required content.
- How the ledger re-values amounts (dollars converted at each check, or
  rewritten at the rate change), as long as FR-008 oracle (9) holds
  (DEC-017).
- SVG drawing style within NFR-001's measure for the drawing.
- Back-office labels; farmer-facing wordings come from the wording list.
- Alert de-duplication windows, within "Observability".

## Questions for komy
None open from this design. Q-069 to Q-073 are answered and applied, and
DEC-017 is decided (Option A).

## Notes for the lead
- **DEC-017 replaces DEC-013.** komy decided DEC-017 Option A as sponsor
  and DEC-013 is superseded; ADR-007 names DEC-017 as its governing
  decision and this design is settled on Option A.
- **Base for "existing tests unchanged".** VER-013 compares with caa931d8.
  I-001's merged tests are newer; this design treats them as unchangeable
  too (RISK-207). The lead decides the I-002 packet's Base-sha at Gate 6.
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

## Readiness for design review
Ready to freeze for design review. DEC-017 is decided (Option A) and
supersedes DEC-013; ADR-007 is settled on it; LP-P6 is covered by SRC-034
and SRC-052. Everything else (DEC-015, DEC-016, Q-069 to Q-073, the v012
requirement changes) is applied.
