# System design

> Author: system designer. Design pass 001 for I-002 (Gate 4). Follows the
> approved requirements v006
> (sha256:6661835ac6f99c5a4c8344f7e1c8b6668041827d299ab9ae1b96447275654d0d)
> and the decided records DEC-002, DEC-003, DEC-006, DEC-007, DEC-008,
> DEC-010, DEC-011, DEC-012, DEC-013 and DEC-014 (all Option A, decided by
> komy; DEC-001, DEC-004, DEC-005 and DEC-009 are superseded and not used).
> It never fills a human decision. Two new choices are raised as proposed
> records, not decided here: DEC-015 (how the per-device daily cap knows a
> device) and DEC-016 (how the planner stays closed to the public in
> production until every launch precondition is recorded).
>
> Evidence: SRC-001 to SRC-042. SRC-041 (RQ-003, medium) and SRC-042
> (RQ-004, medium) are new since Gate 3 and are used below. Repository facts
> come from the execution repository read with `git show` at base SHA
> caa931d839459d1e98657627053669b0752766c0; they are labelled "designer read
> at caa931d8". I-001's approved design v003 is reused where it applies and
> named each time. Diagrams: mermaid. ADRs are in `adr/` beside this file.
> No production host is chosen yet (platform LP-1); the design states what
> any host must provide.
>
> Answers since Gate 3 began, all in MANIFEST.md with komy's receipts:
> Q-024 yes, Q-028 yes (numbers proposed below for komy), Q-030 yes, Q-063
> yes, Q-064 a, Q-067 yes, Q-068 yes. Where each lands is in "How the
> answers since Gate 3 land".
>
> Names: **planner pages** are the new public pages; **planner database** is
> the separate store for plans (DEC-003); **platform database** is the
> existing application database; **plan link** is the farmer's private link;
> **rule tables** are the checked rules (DEC-006); **the check** is the AI
> text check (DEC-007); **hold** is the money set aside before a Claude call
> (DEC-013).

## In plain words, for komy
The planner becomes a new part of the same website. A farmer fills a short
form (fixed choices and numbers only), the checked tables work out every
number, Claude writes the words around those numbers, and a strict
automatic check reads Claude's words before the farmer sees anything. Plans
live in their own small database that is never backed up, so no copy of a
plan can outlive your 31-day promise; the counts and costs you see live in
the main database and survive. Claude is called while the farmer waits
(up to about a minute), with at most 4 plans being written at once, so
sign-in and orders are never held up. Before every call the planner sets
aside the most that plan could cost; it never lets the month pass
KES 25,000, and it keeps money aside so a farmer who already has a
preliminary plan can still get his final design (your Q-024 answer). If
Anthropic refuses for a reason that lasts (a limit reached, credit used up,
a key not accepted, the account disabled), you get an alert at once.

Four things need you before this design can be frozen for review:
1. DEC-015: how the per-device daily limit recognises a phone (recommended:
   count each internet address only in the website's memory for the day,
   never written anywhere).
2. DEC-016: how the planner stays closed to the public until every launch
   check is recorded (recommended: a switch that is off on the real website
   until then).
3. Confirm the daily limits proposed for Q-028: 5 new plans a day from one
   internet address and 60 new plans a day overall (PQ-069).
4. Two small wording questions (PQ-070, PQ-071).

The lead also has one item: your Q-068 "yes" (alert when credit is used up)
changes what FR-012's check says, so it is a small requirements change (see
"Notes for the lead").

## How the answers since Gate 3 land
| Answer | Where it lands in this design |
| --- | --- |
| Q-024 yes: at the monthly cap, farmers with a preliminary plan can still confirm and get the final design | Flow 4 and ADR-007: a final-design reserve for every live unconfirmed plan; new preliminary plans stop first; the cap stays absolute |
| Q-028 yes: daily caps per device and overall, numbers proposed for komy | Flow 2, "Capacity" (numbers and reasoning), PQ-069 (numbers), DEC-015 (how a device is recognised), RISK-204 |
| Q-030 yes: every later rule change is re-checked | ADR-003: any changed table has a new fingerprint and production refuses to start until its new sign-off and approval are filed; the word lists of the check are treated the same way |
| Q-063 yes: the Kenya-only check may be extended; the deploy-files test is not changed | ADR-010; "Deployment" (no new service, compose file and its test unchanged) |
| Q-064 a: under granted zero retention the notice states the shorter period | ADR-008: two notice sentences; the zero-retention one is unusable until approved, translated and lawyer-checked |
| Q-067 yes: the LP-P7 (b)(i) record set for standard keeping | "Operational ownership" (komy's launch record), ADR-008; SRC-041 confirms an ordinary organization has no "Standard data retention" setting, so the record set is the route |
| Q-068 yes: alert (c) also fires when prepaid credit is used up | "Failure, retry, idempotency and consistency" (refusal classes), ADR-006; this widens FR-012 (c) and its oracle, so it is a requirements change for the lead ("Notes for the lead") |

## Requirement trace
Every approved requirement and requirement-stage risk, with the design
element that answers it and the verification that proves it. "VER-2xx" ids
are design-stage checks defined in `05-data-and-risk.md`.

| Requirement | Design answer | ADR / DEC | Verification |
| --- | --- | --- | --- |
| BR-001 warning on every plan | Warning in both languages on every plan page, the printable drawing and the final design, from the approved catalogue; fixed text, never AI text | ADR-004, ADR-011 | VER-002, VER-005, VER-017 |
| BR-002 checked rules set every number | Rule engine over signed-off rule tables; Claude writes numbers only as slots the platform fills; the check compares every number with the allowed set | ADR-003, ADR-004 | VER-002, VER-003, VER-016, VER-023 |
| BR-003 layout and sizes only | Rule tables hold no structural values; structure note fixed on every plan; the check's structural word list | ADR-003, ADR-004 | VER-002, VER-003 |
| BR-004 preliminary first, final after confirm | Plan states (preliminary, confirming, final); confirm is a button on the plan page | Flow 4 | VER-005 |
| BR-005 nothing identifying, deletion, no platform copy after 31 days | No identity read; planner database with no backup; hourly deletion; token never in logs; counts only | ADR-001, ADR-002, ADR-005 | VER-004, VER-006, VER-019, VER-022, VER-201 |
| BR-006 free, KES 25,000 cap | Hold and settle on a locked month row in the platform database; final-design reserve; daily caps; Anthropic backstop | ADR-007 | VER-008 |
| BR-007 privacy rules, exception, terms | Notice on the form; rights on the plan page; inventory exception; LP-P7 record | ADR-008, ADR-009, ADR-010 | VER-020, VER-028 |
| BR-008 county note, no siting | County note fixed on every plan; siting-distance list in the check | ADR-004 | VER-017, VER-026 |
| BR-009 public only after every launch precondition | Production startup refusals plus the public switch proposed in DEC-016 | ADR-003, ADR-008, DEC-016 (proposed) | VER-028, VER-204 |
| FR-001 form with allowed inputs only | Fixed-choice form, no free text; ranges from the rule tables | Flow 1 | VER-001 |
| FR-002 preliminary plan | Flow 2 | ADR-003, ADR-004, ADR-006 | VER-002 |
| FR-003 AI text checked | The check (layout, slots, number reader, lists) | ADR-004 | VER-003, VER-023 |
| FR-004 private link and visits | Light page with "Open my plan" and "Open for help"; only the press of "Open my plan" moves the clock | ADR-005 | VER-004, VER-012 |
| FR-005 final design and roadmap | Flow 4; printable drawing generated from rule numbers | ADR-004, ADR-011 | VER-005 |
| FR-006 deletion | Hourly deletion job in the planner database; no other platform store holds plans | ADR-002 | VER-006, VER-019 |
| FR-007 only allowed fields to Claude | Request builder takes only the named inputs and rule outputs | ADR-006 | VER-007 |
| FR-008 pause at the cap | Hold and settle, pause message, EAT month | ADR-007 | VER-008 |
| FR-009 plain message when inputs do not fit | Rule engine refuses before any Claude call | ADR-003 | VER-009 |
| FR-010 monthly count of final designs | Daily counter rows in the platform database (I-001 ADR-003 pattern) | ADR-002 | VER-018 |
| FR-011 notice before submit | Notice block on the form from the approved catalogue; Anthropic sentence chosen by the recorded arrangement | ADR-008 | VER-020 |
| FR-012 counts and alerts | Outcome counters; alerts (a), (b) and (c) through the existing alert channel; refusal classes | ADR-006 | VER-021 |
| FR-013 no signed-in identity; komy sees counts | Planner code never reads the session or account; komy's planner page shows counts only | ADR-001 | VER-022 |
| FR-014 wrong-plan and harm reports | Back-office counters; harm pause stops every Claude call until komy resumes | Flow 9 | VER-024 |
| FR-015 too many layers, water or power none | Rule engine outputs and fixed reason texts | ADR-003 | VER-025 |
| FR-016 four extra answers | Rule tables per choice, including each "not sure"; experience changes wording only | ADR-003 | VER-027 |
| NFR-001 light pages | Server-rendered pages without script; drawing as inline SVG measured separately | ADR-011 | VER-010 |
| NFR-002 plan within 60 seconds (95 percent) | Time budget per call; SPIKE-003 measures | ADR-006 | VER-011 |
| NFR-003 deletion on time | Hourly job; heartbeat alert after 3 hours | ADR-002 | VER-006 |
| NFR-004 links cannot be guessed | 256-bit random token; only its hash stored | ADR-005 | VER-012 |
| NFR-005 spend never passes the cap | Locked month row; worst-case holds | ADR-007 | VER-008 |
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
support contact, the only person who records reports, sets the exchange
rate and resumes after a harm pause); programs that fetch links (chat-app
previews, robots). External systems: Anthropic's Claude API (outside
Kenya, the only AI service, CON-003); the existing alert channels (email
and the SMS outbox to komy's own number, unchanged); the hosting company
(not chosen, LP-1). The boundary is the existing platform: one website, one
image, the existing web and worker processes (DEC-002), plus one new data
store, the planner database (DEC-003).

```mermaid
flowchart LR
  F[Farmer, not signed in, on a phone] -->|HTTPS, no cookie set| P
  S[Signed-in party] -->|HTTPS, existing session; planner reads none of it| P
  K[komy on tablet] -->|existing back-office sign-in| P
  B[Chat-app preview or robot] -->|fetches the address only| P
  subgraph P[Existing platform - one website]
    PP[Planner pages /planner/sw/ and /planner/en/]
    KB[komy planner page: counts, rate, reports, resume]
    EX[Existing pages, SMS, group buying - unchanged]
    DB[(Platform database: counts, costs, month row, settings)]
    PDB[(Planner database: plans only, no backup)]
    PP --> PDB
    PP --> DB
    KB --> DB
    EX --> DB
  end
  PP -->|allowed fields and rule numbers only, planner workspace key| A[Anthropic Claude API, outside Kenya]
  P -.->|existing alert: email and SMS, counts only| KM[komy]
  H[Hosting company in Kenya - not chosen] --- P
```

## Containers and boundaries
No new deployable unit and no new process (DEC-012; Q-063). One new data
store (DEC-003).

| Unit | New responsibility | Owner |
| --- | --- | --- |
| New planner module (a new Django app inside the platform, ADR-001) | Form, rule engine, rule-table loader and sign-off check, Claude client, the check, plan pages, rights section, deletion job, counters, cost ledger, komy's planner page | Building team builds; komy operates |
| Planner database (new store, ADR-002) | Plans only: inputs, rule outputs, AI text, token hash, state, last visit, table fingerprints | Building team builds; komy as data-owner; host runs it in Kenya |
| Platform database (existing) | New tables for counts, cost entries, the month row, the exchange rate, the harm-pause flag and the arrangement record; nothing about any farmer | Building team; komy |
| Existing web process | Runs planner pages; gets threads and a longer timeout through its environment settings (ADR-006) | Building team; komy as operator |
| Existing worker process | Runs two new planner jobs from the job list (deletion hourly; monthly summary) | Building team |
| Existing web app (front page and menu) | "Farm planner" link on the public front page; planner tab for every signed-in role (CON-001 allowance) | Building team |
| Existing ops module (`apps/ops/inventory.py`) | Accepts a recorded exception for a component outside Kenya (ADR-010; Q-063) | Building team |
| Anthropic organization (external, configured) | A planner workspace with its own key and its own monthly spend limit as a backstop (DEC-011, DEC-013) | komy sets it up and keeps the LP-P7 record |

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
| Front page link and tab | "Farm planner" in the front page's section bar and a tab in every role's menu; target language per PQ-071 (recommended `/planner/sw/`, as Learn) | Building team | Existing pages change only there (CON-001) |
| Claude Messages API | One non-streaming request per plan step, to the planner workspace's key; model from an allowed list that excludes Covered Models; no Files, Batch or Safeguards features; no user identifier or metadata; reply size limit set per step; client retries switched off (ADR-006, ADR-008) | Building team; Anthropic owns the API | Pinned client library version; model change reruns NFR-006 and LP-P7 (b)(v) |
| Reply layout | Claude replies in a fixed sectioned layout with numbers written as named slots; anything else is withheld (ADR-004) | Building team | Changes rerun the NFR-006 set |
| Refusal classes | Lasting refusals and short failures, from SRC-038 and SRC-042 (table under "Failure, retry, idempotency and consistency") | Building team | Codes can grow (SRC-042); unknown codes fall back to status |
| Rule tables and sign-off records | Plain tables kept with the code; each sign-off record names the table, its fingerprint, checker, check date and komy's approval date (ADR-003) | product-owner approves; building team files | Every change is a new fingerprint and a new sign-off (Q-030) |
| Word lists of the check | Medicine, vaccine product, dose, diagnosis, structural, siting-distance and warmth-method lists as data files, signed off like rule tables; the money-path pattern reused by reference (ADR-004) | risk-owner approves; vet reviews medicine and dose lists (LP-P5) | Same as rule tables |
| Inventory exception | A component outside Kenya passes only if it names an exception id found in the code-held exception list, which cites the lawyer-checked record; shown as "allowed by exception" (ADR-010) | data-owner | List changes need a release |
| Alerts | `alerts.send(kind, message)` with counts only; kinds for alerts (a), (b), (c), harm pause, a missing exchange rate and a stopped job (heartbeat) | Building team | Existing function unchanged |

## Deployment
Same image and process layout on every copy (local, staging, test, hosted
staging, production); new tables arrive by additive migrations run as the
schema owner (existing step).

- **Planner database.** Production: a separate PostgreSQL 16 server in
  Kenya, with no backup, no recovery archive and no disk snapshot (DEC-003,
  ADR-002); the host setting that prevents snapshots is named once the host
  is chosen (SPIKE-006). Test copies: a second database in the existing
  database container, created by a planner command run as the existing
  schema owner (which may create databases), so the compose file, the
  database-roles script and both deploy-file tests stay unchanged (designer
  read at caa931d8: `tests/test_server_deploy_files.py` fixes the services
  and the roles). The planner database is reached with the same database
  roles as the platform database on test copies; production gets its own
  credentials on its own server.
- **Web process settings.** Threads and a longer worker timeout are set
  through the process environment (for example gunicorn's command-argument
  environment variable), not the compose file; values are fixed in
  "Capacity" and confirmed by SPIKE-004 (DEC-012). Each copy's environment
  file gets the setting through the documented operator step.
- **Claude access.** Only production holds the planner workspace key.
  Every test copy uses the AI stand-in, so nothing typed on an
  internet-reachable test copy can reach Anthropic (CON-004, RISK-208).
  SPIKE-003 and the NFR-006 calibration run real Claude with made-up inputs
  only, on a test copy set up for that run, with a separate spike key, and
  the key is removed afterwards (VER-205).
- **Logs.** I-001's ADR-005 applies unchanged: every container logs to the
  host journal, kept 5 days, with an age signal; no access log in Caddy,
  gunicorn or Django. The planner adds its own rules in ADR-005 (token
  never in a POST address, every plan-link GET answers 200, a redaction
  filter on Django's request and security loggers).
- **Production public switch.** Proposed in DEC-016 (sponsor). Recommended:
  a production setting, off by default, without which production serves no
  planner page, no front-page link and no tab; it can be turned on only
  when the startup checks pass, and is turned on as the operator step after
  VER-028 is recorded. Test copies run with it on.
- **Startup checks in production (ADR-003, ADR-008).** Production refuses
  to start the planner if any rule table or word list lacks its sign-off,
  if the recorded Anthropic arrangement is not one of the two allowed, if
  the notice sentence for that arrangement is not approved, if the
  configured model is a Covered Model, or if the planner database server
  reports its recovery archive switched on (`archive_mode`); disk snapshots
  cannot be seen from inside and are inspected under VER-019 (VER-204).

```mermaid
flowchart TB
  subgraph KE[Hosting in Kenya]
    C[Caddy front door] --> W[web: gunicorn, threads, planner pages]
    WK[worker: job list incl. planner jobs]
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
| TB-1 Internet to planner form and submit | Anyone | None (FR-001) | Fixed fields validated server-side against the rule tables; no free text; form token for idempotency; daily caps (DEC-015, PQ-069); concurrency limit; no cookie set; CSRF not used on planner POSTs because no ambient credential exists (the token or nothing authorises) |
| TB-2 Internet to plan link and its buttons | Whoever holds the link | The 256-bit token is the only authorisation (FR-004, NFR-004); the planner service enters `policy.system_scope` only after the token matches | GET shows only the light page; buttons POST the token in the body; unknown and deleted tokens get the same 200 "expired" page; no cookie; no-store kept |
| TB-3 Signed-in session to planner pages | Signed-in party | Existing session is present but never read by planner code | Planner code does not touch `request.user`, the session or the policy module's role checks (ADR-001; I-001's rule for reader views) |
| TB-4 komy to komy's planner page | komy only | Existing back-office sign-in and the policy module's komy check | Counts, exchange rate, report counters, resume; events with ids and counts only |
| TB-5 Platform to Anthropic | Server code | Planner workspace key held in the production environment only | Allowed fields only (FR-007); no token, address or identity; TLS; lasting refusals alert (FR-012 c) |
| TB-6 Anthropic reply to the farmer's screen | Claude's text (untrusted) | none | Layout parse, slot fill, number reader, word lists; failing text never shown (FR-003); text is HTML-escaped and never treated as markup |
| TB-7 Planner module to planner database | Server code | Planner database credentials; guarded manager on planner models, reachable only through the planner service | No other module can list plans (UnscopedAccess); komy has no page that lists plans (FR-013; A-003 for direct database access) |
| TB-8 Platform to hosting company | Network and disks | Host's own | Planner database host settings: no backup, archive or snapshot (SPIKE-006, VER-019) |

## Runtime flows
1. **Form.** GET `/planner/sw/` (or `/en/`): the form with the twelve
   allowed fields, the "layers only" statement, the warning and the notice
   block above the submit button (FR-011), and a hidden fresh 256-bit form
   token that becomes the plan link's secret. Ranges come from the loaded
   rule tables. Nothing is stored. If a harm pause or the monthly cap is in
   force, the form shows the polite pause message instead of the submit
   button.
2. **Submit and preliminary plan.** POST to the fixed submit address with
   the fields and the form token.
   a. Validate fields (FR-001, FR-009); out-of-range or non-fitting inputs
      get the plain message, no plan, no Claude call.
   b. If a plan with this token's hash exists, show it (repeat tap, back
      button, lost reply): no second call (idempotency).
   c. Check the harm pause, the daily caps (per device, DEC-015; overall)
      and the concurrency limit; beyond a limit, the polite message and a
      count, no call.
   d. Rule engine computes every plan number from the signed-off tables
      (FR-002, FR-015, FR-016), with the tables' fingerprints.
   e. Take a hold on the locked month row (ADR-007); if it does not fit,
      the pause message and no call.
   f. Insert the plan in state "writing" in the planner database (last
      visit = now: the farmer's own submit is a visit by a person).
   g. Build the request from the allowed fields and rule outputs only
      (FR-007); call Claude within the time budget (ADR-006).
   h. Settle the hold to the actual cost; count the outcome.
   i. Run the check (ADR-004). Pass: store the text, state "preliminary",
      show the plan with the plan link, the warning in both languages, the
      structure note and the county note. Fail, refusal or silence: delete
      the plan row, show "The planner is busy, please try again later",
      count withheld or not made, evaluate alerts (FR-012).
3. **Open the link.** GET the plan link: a light page naming only the
   planner, with "Open my plan" and "Open for help" buttons; no plan
   content; nothing recorded. Unknown or deleted token: the same "this
   plan has expired, start again" page with status 200. Pressing "Open my
   plan" (POST, token in body) shows the plan and sets last visit to now,
   also during a harm pause (FR-004; DEC-008).
4. **Confirm and final design.** "Confirm this plan" (POST, token in body)
   counts as a visit. If a final exists or is being written, show it or
   "being prepared". If a harm pause is on, the pause message (no new AI
   request, VER-024). Otherwise draw on the plan's final-design reserve
   (Q-024: allowed at the monthly cap), call Claude for the final design and
   full roadmap, check, store, show the final with the printable drawing
   (ADR-011); count a final design (FR-010). A failure returns the plan to
   "preliminary" with the busy message.
5. **Help opening.** "Open for help" (POST, token in body) shows the plan
   or final exactly as the farmer sees it and changes nothing: no visit,
   no count, no copy (Q-048, FR-013).
6. **Rights and delete.** The plan page carries a "What we keep" section:
   what is kept, until when, that no platform copy outlives 31 days, the
   Anthropic sentence for the recorded arrangement, and "Delete my plan
   now" with a confirm step; deletion removes the plan row at once
   (DEC-014, ADR-009).
7. **Deletion job.** Hourly worker job: delete every plan whose last visit
   is more than 30 days ago, and every "writing" row older than one hour;
   record the count deleted (a number) in the job's run row. Hourly runs
   meet the requirement's "first daily run, never later than 31 days" with
   about 23 hours of margin; the heartbeat alerts after 3 hours without a
   completed run (NFR-003).
8. **komy's planner page.** Daily and monthly counts (requested, withheld,
   not made, turned away by limits, final designs, wrong-plan and harm
   reports), the month's cost, holds and reserve, the exchange rate with
   its history, the backstop value komy recorded, the harm-pause state and
   the "Resume" button; buttons to add a wrong-plan report or a harm report.
   No plan, input, text or link is shown or searchable (FR-013).
9. **Harm pause.** Recording a harm report sets the pause flag in the
   platform database and alerts komy; every new plan and every final
   design shows the pause message; existing links keep opening plans;
   "Resume" (komy, audited with ids only) clears it after the checker has
   looked (FR-014).
10. **Month change.** The first request after 00:00 EAT on the 1st creates
    the new month row with the cap; the final-design reserve of live
    unconfirmed plans carries into it (ADR-007). A monthly job on the 1st
    sends komy the previous month's counts and cost and reminds him to
    check the exchange rate against Anthropic's bill (Q-049).
11. **Arrangement change.** If Anthropic grants zero retention in writing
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
  W->>W: validate, caps, rule engine
  W->>DB: lock month row, take hold
  W->>PDB: insert plan "writing", last visit now
  W->>A: allowed fields + rule numbers (one call, budgeted)
  A-->>W: reply or refusal
  W->>DB: settle hold, count outcome
  W->>W: check text (layout, slots, numbers, lists)
  alt passes
    W->>PDB: store text, state preliminary
    W-->>F: plan + private link + warning + notes
  else fails, refused or silent
    W->>PDB: delete plan row
    W->>DB: alerts (a)/(b)/(c) if due
    W-->>F: "The planner is busy, please try again later"
  end
```

```mermaid
stateDiagram-v2
  [*] --> writing: submit passes limits and hold
  writing --> preliminary: text passes the check
  writing --> [*]: fail, refusal, silence (row deleted)
  preliminary --> confirming: farmer confirms
  confirming --> final: text passes the check
  confirming --> preliminary: fail, refusal, silence
  preliminary --> [*]: 30 days after last visit, or "Delete my plan now"
  final --> [*]: 30 days after last visit, or "Delete my plan now"
```

## Failure, retry, idempotency and consistency
| Flow | Failure | Behaviour |
| --- | --- | --- |
| Submit | Repeat tap, refresh, back button, reply lost on a weak connection | The form token is the plan's identity: a second submit with the same token never starts a second call; it shows the plan, or "being prepared" while state is "writing" |
| Submit | Short failure at Anthropic (429 with retry-after or a ramp limit, 408, 409, 500, 503 or 529 overload, 504, timeout, connection error) | At most one retry, only if at least 25 seconds of the time budget remain and no `x-should-retry: false`; then busy message; counted as "not made" toward alert (b) |
| Submit | Lasting refusal (classes below) | Never retried (client library retries off); busy message; counted as "not made"; alert (c) at once, repeated for the same class at most once in 6 hours |
| Submit | Check withholds the text | No retry (cost, and it would bias the NFR-006 measure); busy message; counted as withheld; alert (a) if the day's share passes 1 in 4 |
| Submit | Planner database unavailable | Busy message before any hold or call; error logged without the address; nothing counted as requested |
| Submit | Platform database unavailable | Existing error page; no call |
| Hold | Two plans at once near the cap | Holds are taken on one row locked for update, so the month's spent plus holds plus reserve never passes the cap; a call that times out keeps its full hold (safe side) |
| Hold | Process dies between hold and settle | Holds older than the time budget plus 10 minutes are settled at their full amount by the hourly job (safe side) |
| Confirm | Reserve cannot cover the final because prices or the rate changed since the reserve was set | The cap is absolute (BR-006): the final waits with the pause message; this edge is RISK-209's |
| Plan link | Unknown, deleted or mistyped token | 200 "expired" page, same for all three, so nothing reveals whether a plan existed and Django does not log a "not found" line with the address |
| Deletion job | Fails or the planner database is down | Next hourly run catches up; heartbeat alert after 3 hours; a plan would pass 31 days only after about 23 hours of failed runs, so komy has about 20 hours to act |
| Month row | First request of a month races | Unique month key; the loser re-reads |
| Exchange rate | Not set | No plan starts; busy message; alert to komy once a day |
| Counters | Counter write fails | Plan outcome stands; warning logged with the counter name only (I-001 ADR-003 pattern) |

Consistency model: the planner database and the platform database are
separate, with no cross-database transaction. The money rule is enforced
in the platform database alone (lock, hold, settle), and the plan row is
created only after the hold, so the worst inconsistency is a hold with no
plan, settled at full cost (safe side). Counts may differ from plans by the
plans deleted since, which is intended (FR-010).

Refusal classes (SRC-038, SRC-042; Anthropic says not to match on message
wording, so status, type and code decide wherever they can):

| Class | Answer from Anthropic | Treated as | Alert |
| --- | --- | --- | --- |
| Spend limit komy set | HTTP 400 `invalid_request_error`, message beginning "You have reached your specified ... API usage limits" | Lasting | (c) |
| Tier spend cap | HTTP 429 with `error.details.error_code` `enforced_spend_limit_reached` (no `retry-after`) | Lasting | (c) |
| Contract spend limit | `contract_spend_limit_reached` | Lasting | (c) |
| Key not accepted | HTTP 401 `authentication_error`, except a message beginning "CORS requests are not allowed" | Lasting | (c) |
| No permission or archived workspace | HTTP 403 `permission_error` (archived-workspace status not published) | Lasting | (c) |
| Billing failure or prepaid credit used up (Q-068) | HTTP 402 `billing_error`; an empty prepaid balance has no published status (SRC-042), so any HTTP 400 that is not the spend-limit form is also treated as lasting | Lasting | (c) |
| Organization disabled | `organization_on_hold`, or HTTP 400 with "This organization has been disabled" | Lasting | (c) |
| Temporary | 429 with `retry-after` or `ramp_limit_exceeded`, 408, 409, 500, 503, 504, 529, timeout, connection error | Short | (b) by share |

Treating every unclassified HTTP 400 as lasting also catches a planner bug
that makes every request malformed; that is wider than FR-012 (c) names
(see "Notes for the lead").

## Observability
| Signal | Tied to | Owner | Alert |
| --- | --- | --- | --- |
| Daily and monthly counts: requested (a Claude call was started), withheld, not made (refused or silent), turned away by daily cap, by concurrency limit, by harm pause or by monthly cap, invalid inputs, final designs | FR-010, FR-012, OUTCOME-001 | komy reads; sponsor reads the target | (a) withheld share over 1 in 4 in an EAT day; (b) not-made share over 1 in 4 in a day; each at most once a day |
| Lasting refusal by class | FR-012 (c), RISK-012 | komy receives; building team fixes the cause | At once on the first, then at most once in 6 hours per class |
| Month row: cap, spent, holds, reserve; cost entries with the rate used | FR-008, NFR-005, Q-049 | komy | Monthly summary on the 1st with a reminder to check the bill |
| Exchange rate age | FR-008 | komy | Daily alert while unset |
| Harm pause state | FR-014 | komy | Alert when set |
| Deletion job runs and plans deleted per run (a number) | NFR-003, FR-006 | building team; komy | Existing heartbeat: no completed run for 3 hours |
| Journal oldest-entry age (I-001 ADR-005) | BR-005 logs limit | komy receives | I-001's daily job |
| Plan time (submit to page) as a duration histogram, no plan id | NFR-002 | building team | None; reviewed after launch against 60 seconds |
| NFR-006 test-set result per language | NFR-006 | risk-owner | Fails the build |

No signal holds an input, plan text, token or address.

## Capacity
Target: 20 final designs a month within 3 months (OUTCOME-001); no demand
baseline (A-002). Designed headroom: 60 new preliminary plans a day.

- **Concurrency.** At most 4 Claude calls at once across both web
  processes (DEC-012); beyond that the busy message. Web process: 2
  workers with 8 threads each (16 request slots), worker timeout 120
  seconds; time budget per plan step 90 seconds (first call up to 60
  seconds, one retry only within the remainder). So at most 4 of 16 slots
  can wait on Claude and at least 12 serve the rest of the platform.
  SPIKE-004 confirms the existing suite passes under threads and sign-in
  answers within 2 seconds while 4 plans wait (VER-202).
- **Cost per plan (estimate, to be replaced by SPIKE-003).** Using SRC-038
  prices for Sonnet 5.5 ($2 per million word-pieces read, $10 written) and
  an exchange rate of about KES 130 per dollar (designer assumption,
  unverified; komy's rate replaces it): a preliminary plan of about 3,000
  word-pieces read and 2,000 written costs about $0.026 (KES 3.4); a final
  design of about 4,000 read and 4,000 written about $0.048 (KES 6.2). The
  hold uses the step's limits instead: prompt at most 6,000 and reply at
  most 5,000 word-pieces, about $0.062 (KES 8) per step.
- **Daily caps proposed for Q-028 (PQ-069).** Overall: 60 new preliminary
  plans per EAT day. Per device: 5 new preliminary plans per EAT day.
  Final designs are not capped separately (at most one per plan). Only
  plans that reach the Claude step count. Reasoning: misuse that uses the
  whole overall cap every day costs at most 60 x KES 8 = KES 480 a day,
  about KES 14,400 a month, so it can never empty the KES 25,000 month
  before its end, which is RISK-006's harm; 60 a day is about 90 times the
  target of 20 final designs a month. Rule for later changes: overall cap
  x 30 x the preliminary hold stays at or below 60 percent of the monthly
  cap. The per-device number allows a farmer several tries while a shared
  mobile address (many phones behind one address) rarely reaches it
  (RISK-204).
- **Final-design reserve.** Each live unconfirmed plan keeps one final hold
  (about KES 8) in reserve. At the full overall cap for 30 days that is at
  most 1,800 plans, KES 14,400 reserved; at the target rate it is under
  KES 1,000.
- **Storage.** Planner database: a plan row with inputs, numbers and two
  texts is under 50 KB; 1,800 live plans is under 100 MB. Platform
  database: one counter row per day and one cost row per Claude call,
  under 30,000 rows a year.
- **Scaling triggers.** Plan time 95th percentile over 60 seconds, or the
  concurrency limit turning away more than 1 plan in 20 on any day, or the
  overall cap reached on 3 days in a month: revisit the limits, the model
  and DEC-012 Option B.

## Rollout
Slices are planned at Gate 5. Proposed order, each releasable alone:
1. **Planner core on test copies:** module, planner database, rule engine
   with made-up tables marked unchecked ("approximate" labels on test
   copies only), the check with the number reader (after SPIKE-002), AI
   stand-in, form, preliminary plan, plan link with the two buttons,
   counts, deletion job, komy's planner page, front-page link and tab
   (test copies only while the production switch is off; DEC-016).
2. **Final design:** confirm, final roadmap, printable drawing, rights
   section and "Delete my plan now".
3. **Money and alerts:** hold and settle, final-design reserve, daily caps,
   refusal classes, alerts (a) to (c), harm pause, monthly summary. Runs
   against the stand-in; SPIKE-003 measures real costs on a spike copy.
4. **Launch readiness:** inventory exception (ADR-010), production startup
   checks, the planner database on the production host (SPIKE-006), signed
   rule tables and word lists, approved texts in both languages, the
   NFR-006 set at the agreed size.
Launch (BR-009): after VER-028 records LP-P1 to LP-P7, the operator turns
on the production switch (DEC-016). Until then production serves no planner
page, link or tab. The privacy contact and komy's alert number are already
live. Under `sensitive_workflows=fail-closed` none of this can be handed to
the building team until the project enables sensitive work.

## Order of edits to shared files
Both initiatives change the same existing files. I-001's SLICE-001 packet
(handoff v002, approved; TASK-005) already fixes its own edits at base
caa931d8, so I-001 goes first in each file and I-002 builds on the result.
Each initiative's CON-001 allowance covers only its own lines.

| File | I-001 change (first) | I-002 change (second) | Rule |
| --- | --- | --- | --- |
| `templates/web/landing.html` | "Learn" link in the section bar, plus a display rule that keeps that one link visible below 860 pixels while the four existing section links stay hidden (TASK-005) | "Farm planner" link placed after "Learn" in the same bar; I-001's narrow-screen rule is extended to cover the planner link too, without changing the four existing links or "Learn" | I-002's packet starts from the commit where I-001's TASK-005 is merged; if I-002 were ever first, the mirror rule applies (I-001 rebases and keeps the planner link) |
| `templates/web/_nav.html` | "Learn" tab in each of the four role branches (komy, helper, supplier, pickup agrovet) | Planner tab after "Learn" in each branch; komy's tab opens komy's planner page, which links to the public planner; the other roles' tabs open the public planner | Same order; each branch gains exactly one I-002 line |
| `apps/core/jobs.py` | I-001's daily log-age job (its ADR-005) | Two entries: planner deletion (hourly) and planner monthly summary (daily, acts on the 1st); added after I-001's entry and before `heartbeats` | Dictionary entries only; whoever merges second rebases and keeps the other's entries; the heartbeat covers both |
| `config/settings/base.py` | I-001's content app in the installed apps | Planner app in the installed apps; a planner database alias in the database settings function with defaults that need no new environment value in the build; the planner router placed before the existing audit router | Both add one installed-app line each; I-002 changes no I-001 line |
| `config/urls.py` | `/learn/` routes | `/planner/` and `/komy/planner/` routes | Additive lines only |
| `apps/ops/inventory.py` | not changed by I-001 | Exception path (ADR-010, Q-063) | I-002 only |

I-001's tests added by its packets are treated by I-002 like existing
tests: they stay unchanged and must pass (RISK-207). Whether I-002's packet
uses caa931d8 or the commit after I-001's merge as its Base-sha is a lead
matter at Gate 6 (see "Notes for the lead").

## Rollback
Code: redeploy the previous image; new tables stay unused; turning the
production switch off (DEC-016) hides the planner, link and tab at once
without a release. Schema: additive migrations in the platform database;
reversing them drops counts and cost records, so take a platform backup
first. Planner database: dropping it loses live plans, which is the
accepted RISK-014 outcome; farmers start again. Web process settings revert
in the environment file. Inventory exception: reverting the code makes the
Claude row a problem line again, so the planner switch must be off first.
Time to roll back code: under 1 hour.

After a platform database restore: counts, cost records, the month row,
the harm-pause flag and the exchange rate return to the restore point.
Plans are unaffected (separate store, not restored), and no plan's last
visit changes (FR-004). The restore runbook gets one planner step: before
the web process starts, check the month row against Anthropic's usage page
and set the harm-pause flag if a harm report was recorded after the restore
point (komy's notices list it).

## Operational ownership
komy (operator, data-owner, sponsor): sets up the Anthropic organization
and the planner workspace with its key and backstop spend limit (about a
quarter above KES 25,000 at his rate, DEC-013); accepts the Commercial
Terms; keeps the LP-P7 (b) record using the Q-067 record set (accepted
terms version and date; a dated capture of the Console showing no zero
retention active, with his statement that no grant exists, since SRC-041
shows an ordinary organization has no "Standard data retention" setting; a
dated copy of Anthropic's live retention page; the planner workspace name);
applies for zero retention (DEC-011); sets and checks the exchange rate;
reads counts; records wrong-plan and harm reports and resumes after the
checker; receives alerts; turns the production switch on after VER-028
(DEC-016). The building team owns code, tests, the rule-table and word-list
files and their sign-off records as filed from the checkers' written
checks, the NFR-006 set, the restore-runbook step and releases. Specialists
(vet or livestock officer, fundi or quantity surveyor, translator, lawyer)
check what LP-P1 to LP-P5 name. Cost owner: sponsor (komy), at most
KES 25,000 a month for Claude plus the planner database server.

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

Neither name matches the money-path pattern; the dependency goes into
`requirements.txt`, the platform's first outbound library besides SMS.

**Model (governing DEC-011; delegated choice within it).** Allowed: models
that are not Covered Models (SRC-037), chosen by SPIKE-003 for cost and
time and by the NFR-006 set for Swahili quality. Alternatives compared at
the spike: Sonnet 5.5 (estimate above), Haiku 5.5 (about a twentieth of the
cost, Swahili quality unknown), Opus 5.5 (about twice Sonnet). Migration
cost of a later change: one setting plus a rerun of the NFR-006 set and the
LP-P7 (b)(v) truth check; no data migration.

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
dependency) against the alternatives JSON (no dependency, harder for a
checker to read) and YAML (readable, needs a new dependency). Migration
cost to another format: a one-off conversion with the same fingerprinted
content re-signed.

**Number reader (governing DEC-007).** Own code (chosen) against the
alternative of an existing words-to-numbers library: none known to the
designer reads Swahili number words (unverified; SPIKE-002 confirms), and
English-only libraries would leave half the requirement uncovered. Exit
cost: the reader sits behind one function.

## Spikes placed
| Spike | When | Gate or slice | Governs | If it fails |
| --- | --- | --- | --- | --- |
| SPIKE-002 Swahili and English number reader (1 day) | Before the check is built; DEC-007's record says it confirms the reader | Before Gate 4 approval if the lead can run it then; otherwise first task of slice 1, as a stop-and-return condition | ADR-004; NFR-006 feasibility | Back to DEC-007 (Option B adds a second review) |
| SPIKE-003 Cost and time per plan (3 hours) | When komy's Anthropic organization exists; made-up inputs, spike key, non-Covered models | Before Gate 5 sizes slice 3 | Hold sizes, daily caps, backstop value, time budget, model choice (ADR-006, ADR-007) | Numbers change; PQ-069 is re-put to komy if the caps move |
| SPIKE-004 Web process under threads (3 hours) | Before Gate 4 approval: DEC-012's recorded consequence | Gate 4 approval | ADR-006, VER-202 | DEC-012 Option B needs a new service, which Q-063's answer excludes, so a new owner answer is needed |
| SPIKE-005 Plan addresses in logs (2 hours) | On the hosted test copy in slice 1 | Slice 1 acceptance | ADR-005, VER-201 | Add the missing redaction or response rule before slice 1 is accepted |
| SPIKE-006 Host snapshots and the planner database (2 hours) | Once the production host is chosen (LP-1) | Before the production planner database is created; part of VER-019 | ADR-002 | The host cannot be used for the planner database; another Kenyan host for it, or back to DEC-003 |

## Delegated to implementation
Delegated by the architect capacity (komy) through DEC-002 and DEC-012,
and by the product-owner through DEC-006, to the building team, within the
ADRs:
- Model, field, app, template and URL-name details; migration layout; how
  the link and tab are added, within "Order of edits to shared files".
- The concurrency-limit mechanism (for example database advisory locks),
  as long as at most 4 calls run at once across processes.
- Exact thread count, worker timeout and per-call timeouts within the
  stated budget, as SPIKE-004 and SPIKE-003 confirm.
- The reply layout's markers and slot syntax, and the prompt wording, as
  long as the NFR-006 set passes and only allowed fields are sent.
- Rule-table column layout and the sign-off record's file format, within
  ADR-003's required content.
- SVG drawing style within NFR-001's measure for the drawing.
- Back-office labels; farmer-facing wordings follow PQ-070.
- Alert de-duplication windows, within "Observability".

## Questions for komy
| Id | Question | Class | Answer owner | Why it matters |
| --- | --- | --- | --- | --- |
| PQ-069 (proposed) | For Q-028's daily limits: may the planner allow at most 5 new plans a day from one internet address and at most 60 new plans a day overall (Kenya days), with final designs not limited separately, and only plans that reach Claude counting? | non-blocking; before Gate 4 approval | sponsor | Sets the caps in ADR-007; 60 a day keeps a day of misuse to about KES 480, so the month cannot empty early ("Capacity") |
| PQ-070 (proposed) | May the planner's other fixed wordings (busy, pause, daily-limit and expired messages, button and field labels, the structure note) be sent to komy as one English and Swahili list to approve before launch, as for I-001 (its Q-072), with the professional translator writing only the warning, the notice and the county note as LP-P3 says? | non-blocking; before Gate 5 | product-owner | No requirement names who approves these texts; a farmer reads every one of them |
| PQ-071 (proposed) | Should the front-page "Farm planner" link and the tab open the Swahili planner first, as "Learn" does, with a link to English on every page? | non-blocking; before Gate 5 | product-owner | Decides the link target in "Integrations and public contracts" |

## Notes for the lead
- **Q-068 is a requirements change.** FR-012 (c) and its oracle list the
  refusals that raise the immediate alert and say it fires "on no other
  answer"; VER-021 tests exactly that list. komy's Q-068 "yes" adds the
  credit-used-up refusal (and the design treats any unclassified HTTP 400
  as lasting, because Anthropic publishes no status for an empty prepaid
  balance, SRC-042). The design follows komy's answer. The approved text
  does not yet say so, so a small change to FR-012, VER-021 and RISK-012's
  treatment is needed through the lead (a reopen by the sponsor, or the
  route the lead prefers) before the design can be approved against it.
- **Base for "existing tests unchanged".** VER-013 compares with caa931d8.
  I-001's merged tests are newer; this design treats them as unchangeable
  too (RISK-207). The lead decides the I-002 packet's Base-sha at Gate 6.
- **Spikes before Gate 4 approval.** DEC-012's record makes SPIKE-004 a
  condition of Gate 4 approval; the options draft also named SPIKE-002.
  Building work for spikes may fall under the fail-closed handoff block;
  the lead decides how they run, or takes to komy whether Gate 4 approval
  carries them as stop-and-return conditions, as I-001 did.
- **Fallback for DEC-012.** If SPIKE-004 fails, DEC-012's fallback (a new
  service) changes the deploy-files test, which Q-063 excluded, so a new
  sponsor answer would be needed.
- **LP-P6 record.** As the requirements note, a record quoting the
  platform's LP-2, LP-3 and LP-7 to LP-10 is still needed before VER-028.

## Readiness for design review
Not yet ready to freeze. Before freezing: DEC-015 and DEC-016 proposed by
the lead (`pex.sh propose`) and decided by their owners (data-owner and
sponsor); ADR-007 and the switch text then cite them, and an ADR for the
chosen DEC-016 option is added; PQ-069 to PQ-071 answered; the lead's route for the Q-068
requirements change chosen; SPIKE-004 (and SPIKE-002 if the lead keeps it)
run or carried as conditions by komy's decision. The structural check
result is in the designer's reply.
