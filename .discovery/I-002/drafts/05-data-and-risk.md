# Data and risk

> Author: system designer. Design pass 001 for I-002 (Gate 4), with
> `04-system-design.md`. Data is modelled before storage is chosen.
> Profile `sensitive`: threats, abuse cases, privacy, trust boundaries and
> recovery are never "not applicable". Risks that remain after treatment
> are marked `Residual: yes` and go to the risk-owner (komy) for
> `pex.sh risk accept` before design approval; nothing here accepts a risk.
> Requirement-stage risks RISK-001 to RISK-015 keep their ids and live in
> the approved requirements; this file states what the design adds to each
> and what remains ("Requirement risks after design"). Design-stage risks
> are RISK-201 onward and design-stage checks VER-201 onward (these ids are
> I-002's own and unrelated to I-001's RISK-101 and VER-101 series).

## In plain words, for komy
A plan holds only the farmer's fixed answers, the checked numbers, Claude's
words, a scrambled form of his link and the time he last opened it. It
sits in its own database that is never backed up, and is gone within an
hour of 30 days passing without a visit, or at once if he presses "Delete
my plan now". Your counts and costs hold numbers only. Anthropic keeps its
own copy for its own period, as the notice says. The main dangers that
remain are the ones you already know from the requirements (a farmer
building without a fundi, a wrong rule, unsafe advice slipping past the
check, Anthropic's longer keeping of flagged items), plus a few the design
adds, such as a host quietly taking disk snapshots of the planner database,
or many phones sharing one internet address hitting the daily limit. Each
is listed below with what reduces it; you decide whether to accept what is
left.

## Data concepts and ownership
| Concept | Identifier | Holds | States | Source of truth | Owning capacity |
| --- | --- | --- | --- | --- | --- |
| Plan | Internal id; the plan link's token is held only as its SHA-256 hash | The twelve allowed answers, the language, the rule outputs, the fingerprints of the rule tables and word lists used, preliminary text, final text, state, created time, last visit | writing, preliminary, confirming, final; then deleted | Planner database | data-owner |
| Form token | 256-bit random value in the form page; becomes the plan link's secret on submit | Nothing until submit; afterwards only its hash in the plan | issued (not stored), used | The farmer's page; hash in the plan | data-owner |
| Rule table | File name and content fingerprint | Densities, sizes, feed, water, ventilation per warmth choice, timings per flock start, brooding, placement per ground, equipment counts, materials, budget band to flock size, each "not sure" setting, smallest and largest inputs | unchecked (test copies only), signed off | Files kept with the code | product-owner |
| Sign-off record | Table fingerprint | Checker capacity, check date, komy's approval date, the checker's written check reference | filed | Files kept with the code | product-owner |
| Word list | File name and fingerprint | Medicine, vaccine product, dose, diagnosis, structural, siting-distance and warmth-method terms in both languages | unchecked, signed off | Files kept with the code | risk-owner |
| Daily counter row | EAT date | Numbers: requested, withheld, not made, turned away by each limit, invalid inputs, final designs, wrong-plan reports, harm reports | open for the day | Platform database | sponsor |
| Month row | EAT month | Cap, spent, open holds, reserve | open, closed | Platform database | sponsor |
| Cost entry | Internal id | EAT date, step kind (preliminary or final), model, word-pieces read and written, dollar cost, rate, KES cost; no plan id and no time of day | settled | Platform database | sponsor |
| Exchange rate | Effective date | KES per dollar set by komy | current, past | Platform database | sponsor |
| Harm pause | Single row | On or off, set and cleared times | on, off | Platform database | risk-owner |
| Arrangement record | Single row | Which Anthropic keeping arrangement production uses (standard 30-day or granted zero retention) and the LP-P7 (b) record date | one of two values | Platform database; set by release with komy's record | data-owner |
| Per-device day counter | Keyed by the internet address, only in web-process memory (if DEC-015 Option A is chosen) | A count for the current EAT day | forgotten at day end or restart | Memory only | data-owner |
| Anthropic's copy | none on our side | Each request and reply under Anthropic's keeping | outside the platform | Anthropic | data-owner (LP-P7) |

Relationships: a plan links to the rule-table and word-list fingerprints it
used (so a harm report can be traced to a table version, FR-014). No
platform-database row refers to a plan, and no plan refers to an account,
party, session or address (FR-013).

## Classification, purpose and access
| Concept | Classification | Purpose | Who and what may access |
| --- | --- | --- | --- |
| Plan | Personal data under the protective reading komy chose (Q-036): the answers with the link may point to one person | Let the farmer return, confirm and keep his plan (Q-003) | Whoever presents the token, through the planner service only; the deletion job; no page lists plans; komy only through a link a farmer sends him (help opening) |
| Form token and plan link | Secret (authorises access to one plan) | Return access | The farmer and anyone he forwards it to (RISK-005); stored only as a hash |
| Request to Claude | Personal data leaving Kenya under the recorded exception | Write the plan text | Planner client only; allowed fields and rule outputs only (FR-007) |
| Rule tables, sign-offs, word lists | Internal, not personal | Every number and every check | Building team edits; checkers review; komy approves |
| Counters, month row, cost entries, rate, harm pause, arrangement | Internal, not personal | Success measure, cap, alerts, launch record | komy's planner page (komy check); worker jobs |
| Per-device day counter | Personal data processed in memory for misuse control (DEC-015) | Daily per-device cap | Web process memory only |

## Retention, residency and deletion
| Place | What sits there | Limit and how it is met | Residency | Proof |
| --- | --- | --- | --- | --- |
| Planner database | Plans | Hourly job deletes 30 days after the last visit; "writing" rows older than one hour deleted; "Delete my plan now" deletes at once; never later than 31 days after the last visit | Kenya (production host) | VER-006, VER-019 |
| Planner database backups, recovery archive, snapshots | Nothing: none exist (DEC-003) | Host settings off; `archive_mode` checked at startup | Kenya | VER-019, VER-204, SPIKE-006 |
| Platform database and its 30-day recovery archive | No plan data; counts, costs, settings only | Unchanged platform backup (CON-001) | Kenya | VER-019 (search of a test-copy backup for made-up answers and tokens) |
| Web, worker and front-door logs | No token, answer or plan text by rule; the visitor's address may appear in error output | Journal kept 5 days (I-001 ADR-005), within the 7-day limit; token kept out of POST addresses; plan-link GETs always 200; redaction filter | Kenya | VER-019, VER-201, SPIKE-005 |
| Platform event log (kept 3 years) | Only komy's back-office actions, with ids and counts | Planner writes no answer, text or link there | Kenya | VER-019 |
| Web-process memory | Per-device day counts (DEC-015 Option A) | Forgotten at the end of the EAT day or on restart; never written | Kenya | VER-203 |
| Alerts (email, SMS to komy) | Kind and counts only | Existing alert retention | Existing | VER-021 |
| Anthropic | Requests and replies | Outside the platform's promise; standard 30-day keeping or granted zero retention; flagged items up to 2 years; legal holds longer (SRC-037, SRC-041); the notice says so | Outside Kenya, under the recorded exception | LP-P7 record, VER-020, VER-028 |
| Any store komy owns for Anthropic's copies | Nothing: Enterprise Frontier Safeguards is never used (Q-066) | None configured | n/a | VER-019 |

Deletion is proven by the hourly job's run rows (count deleted, a number),
by the moved-clock test (VER-006), and, for the absence of copies, by
VER-019's inspection of the host settings and a search of test-copy
backups and logs for made-up answers and tokens. SRC-041 adds that a
switch to zero retention does not reach requests sent before it; the
notice sentence for zero retention (Q-064 a) is written with that in mind
(LP-P7 b v).

## Lineage and quality
- Inputs come only from fixed choices and numbers; server-side validation
  refuses anything outside the choices or the rule tables' ranges (FR-001,
  FR-009). Feet are converted to metres before rules run; the plan shows
  the farmer's unit.
- Every plan number is a rule output computed from signed-off tables; each
  plan stores the fingerprints used, so any plan number can be recomputed
  and traced to the table version and its checker (BR-002, FR-014).
- Claude's text is a derived product: it is accepted only if every number
  in it, after slot filling, is in the plan's allowed set (rule outputs,
  step numbers, the farmer's own answers) and no listed term appears
  (FR-003). The number reader reads figures, English and Swahili words,
  mixed forms and amount words.
- Quality rules on rule tables (ADR-003): every choice of every input has a
  row, including each "not sure"; smallest and largest values exist; unit
  columns are present; the build test fails on a gap.
- Reconciliation: monthly, komy compares the month row's spent total with
  Anthropic's bill (Q-049); a difference beyond the rate's drift is
  RISK-209's signal. Counts are reconciled against nothing else on
  purpose: plans are deleted.

## Backup, restore and recovery
- **Planner database: no backup by design (DEC-003).** RPO for plans: all
  live plans may be lost (RISK-014, accepted with reduce in the
  requirements, still for the risk-owner). RTO: an empty planner database
  is recreated from migrations within 4 hours by the building team; until
  then the planner shows the busy message and alerts komy; every other
  platform function is unaffected. Farmers start again; nothing tells a
  farmer his plan was lost other than the "expired" page.
- **Platform database: unchanged.** The existing 30-day point-in-time
  recovery (RPO 1 hour, RTO 12 hours, designer read of
  `docs/runbooks/restore.md` at caa931d8) covers counts, cost entries, the
  month row, the rate, the harm-pause flag and the arrangement record. A
  restore never brings back a plan, so "a restore does not reset the last
  visit" holds by construction (FR-004).
- **After a platform restore:** the restore runbook gains the planner step
  in `04-system-design.md` ("Rollback"): re-check the month row against
  Anthropic's usage page and re-set the harm pause if a harm report came
  after the restore point.
- **Restore drill:** the platform's LP-11 drill also confirms that the
  restored database holds no planner record (VER-019).
- **Rule tables and word lists** are in the code history and every release
  image; their recovery is a redeploy.

## Migration and reconciliation
No existing data moves: the platform has no planner, plan or AI data at
caa931d8 (SRC-012, SRC-015). New platform tables arrive by additive
migrations; the planner database is created empty. Reconciliation is
limited to the monthly cost check above. Irreversible steps: dropping the
planner database loses live plans (accepted outcome); nothing else is
irreversible.

## Database selection
Access patterns first: plans are written once per step, read by token hash
(one indexed lookup), updated on visits and state changes, and deleted in
bulk by age; at most a few thousand live rows; strong consistency per row;
no reporting queries; the store must keep no copy beyond the live data and
must sit in Kenya. Counts and money need a transactional row lock and must
survive a lost planner store, so they go in the existing platform database
(DEC-003, DEC-013).

| Criterion | Separate PostgreSQL 16 server, no backup (chosen) | SQLite file on the web host, no backup (alternative) | In-memory store such as Redis with persistence off (alternative) |
| --- | --- | --- | --- |
| Requirements fit | Meets DEC-003 Option A literally; transactions; indexed lookups; deletion by age | Two web processes and the worker share one file; locking under threads is weak; file lives on the web host's disk, which may be snapshotted with it | A restart loses every plan (far beyond RISK-014's "rare fault"); deletion by expiry is easy |
| Access patterns | Fits | Fits at this size | Fits |
| Organizational capability | Same engine as the platform; the building team already runs it | Familiar but new in this platform | New component and skill |
| Operability | One more server to keep running and patched; archive and snapshot settings must stay off | No server, but host disk snapshots and image rebuilds touch it | New service, which the deploy-files test and Q-063's answer exclude |
| Support horizon | PostgreSQL 16 supported for years | Long | Long |
| Lock-in | None; plain SQL | None | Low |
| Cost | A small server in Kenya (amount known at LP-1) | None | A small service |
| Exit path | Moving plans elsewhere is a one-off copy of at most 31 days of data; exit cost about a day | Same | Same |

Chosen: a separate PostgreSQL 16 server (governing DEC-003, Option A
decided by komy). Migration cost if it proves wrong: a one-off copy of
live plans, or simply letting plans expire while the new store fills.

## Threat analysis
Assets: plans (personal data), plan links (access secrets), the cap (komy's
money), the planner workspace key, the integrity of plan numbers (safety),
the honesty of the notice (compliance), platform availability. Threat
actors: curious or malicious visitors, scripts, competitors burning the
cap, someone holding a forwarded link, an insider with database access
(covered by A-003), Anthropic as a processor.

| Crossing | Threat | Control |
| --- | --- | --- |
| TB-1 form | Tampering with fields (values outside choices, huge numbers, script text) | Server-side validation against fixed choices and rule ranges; no free text; output escaped |
| TB-1 form | Resource exhaustion: scripted submits to burn the cap or tie up threads | Per-device and overall daily caps; concurrency limit of 4; hold before call; monthly cap; backstop at Anthropic (RISK-006, RISK-204) |
| TB-2 link | Guessing links (information disclosure) | 256-bit tokens, hash at rest; uniform 200 "expired" page; 100,000-try test (NFR-004, VER-012) |
| TB-2 link | Link leaked by previews, logs or referrers | Light page shows no plan content; token never in POST addresses; redaction filter; no outside links or resources on planner pages; same-origin referrer policy (ADR-005, RISK-201) |
| TB-2 link | A forwarded link used by another person, including "Delete my plan now" | Accepted in the requirements (RISK-005); confirm step on delete |
| TB-3 session | Plan joined to a signed-in identity | Planner code never reads the session, account or role; test with every role (VER-022) |
| TB-4 back office | komy's page listing plans (disclosure) | No query path: planner models reachable only through the planner service; komy page reads counters only (FR-013) |
| TB-5 to Anthropic | Identifying data sent (disclosure) | Request builder takes only named fields; test records every request (FR-007, VER-007) |
| TB-5 to Anthropic | Workspace key stolen (spoofing, cost) | Key only in the production environment; backstop limit on the workspace; key not in logs; komy can revoke it in the Console |
| TB-6 reply | Claude's text carries markup, a wrong number or unsafe advice (tampering via the model, prompt injection is not possible from inputs because there is no free text) | Escaping; layout parse; slot fill; number reader; word lists; failing text never shown (FR-003) |
| TB-7 store | Insider reads plans directly | Not enforced by the planner (A-003, validated); production credentials held by the operator only |
| TB-8 host | Snapshots or backups copy plans silently | Host settings, startup check of `archive_mode`, SPIKE-006 and VER-019 (RISK-202) |
| Repudiation | komy's actions (rate, reports, resume, switch) disputed | Events with ids and counts, existing audit module |
| Privilege | Planner code used to reach farmer data | Planner imports no farmer module; guarded managers raise on unscoped reads; build checks unchanged |

## Abuse cases
| Abuse | Control |
| --- | --- |
| Free-tier exploitation: a script requests plans all day to empty komy's month | Overall daily cap (60) bounds the burn to about KES 480 a day; the month cannot empty early; per-device cap; monthly cap; alert when the overall cap is reached (counted as turned away) |
| Rotating addresses to dodge the per-device cap | The overall cap still holds; per-device is only a first filter (RISK-204) |
| Enumerating links to harvest plans | 256-bit tokens; uniform response; no listing |
| Using the planner as a free general writing service | No free text; inputs are fixed choices; the reply must pass the layout and number check or is withheld |
| Social engineering komy into reading or changing a plan | komy can only open a link a farmer sends; there is no edit function; no copy kept (Q-048) |
| A farmer or competitor files fake harm reports to pause the planner | Only komy records reports; he judges a report before recording it; the pause is lifted by komy after the checker looks (FR-014) |
| Re-submitting to get a different plan text after a withheld one | Allowed; each try counts toward caps and costs a hold |
| Printing a plan and presenting it as a certified design | Warning, structure note and county note printed on the drawing in both languages (BR-001, BR-003, BR-008; RISK-004 residual) |

## Privacy
- **Personal data:** the planner answers with the link, and the visitor's
  internet address in logs (Q-036's protective reading). No name, phone,
  exact location, account or session id is collected or stored (BR-005,
  FR-013).
- **Purpose and minimisation:** answers are kept only to let the farmer
  return and confirm; Claude receives only the allowed fields and the rule
  outputs (FR-007); the link is stored only as a hash; counts hold numbers
  only; cost entries hold the date, not the time.
- **Lawful basis and notice:** stated in the approved notice before submit
  (FR-011), checked by the lawyer (LP-P4); the Anthropic sentence follows
  the recorded arrangement (ADR-008).
- **Retention:** as in "Retention, residency and deletion".
- **Subject rights (DEC-014, ADR-009):** the plan page shows everything
  kept and offers "Delete my plan now"; correction is by starting a new
  plan; questions go to the existing privacy contact with the link, which
  komy opens with the help button. Anthropic forwards any data request it
  receives and gives reasonable help (DPA D.1, D.2; SRC-041); whether that
  is enough under Kenyan law is the lawyer's LP-P4 and LP-P7 (c) check.
- **Transfer:** to Anthropic outside Kenya under the written exception
  (ADR-010) and accepted terms (LP-P7).
- **Human specialist:** the Kenyan lawyer named in LP-P4 and LP-P7 (c) is
  required; the design recommends the lawyer also reads this section and
  DEC-015's outcome, since the per-device limit processes internet
  addresses.

## Compliance
The initiative's data handling policy lists no compliance framework
(`Compliance-frameworks: none`), so no framework-specific control applies.
What still applies, from the approved requirements: Kenyan data protection
is handled through the lawyer's checks (LP-P4, including whether ODPC
registration and a DPIA are needed, and LP-P7 c for the transfer); the
platform's own Kenya-only rule is kept honest by ADR-010; the project's
policy (Allowed-providers: anthropic; made-up data outside production) is
met by CON-003 and CON-004 controls. Anthropic's DPA offers help with a
DPIA (SRC-041, B.6). A human legal specialist is required, as recorded in
LP-P4; the design adds no legal judgement of its own.

## Failure modes
| Failure mode | Detection | Impact | Recovery | Who is told |
| --- | --- | --- | --- | --- |
| Anthropic outage | Short-failure share over 1 in 4 in a day | Busy message | Automatic when Anthropic returns | komy, alert (b) |
| Lasting refusal (limit, credit, key, disabled) | First refusal | Busy message for every plan | komy acts in the Console | komy, alert (c) at once |
| Check withholds most texts | Withheld share over 1 in 4 | Busy message | Building team fixes lists or prompt; NFR-006 rerun | komy, alert (a) |
| Planner database lost | Errors and busy message; error log | All live plans lost | Recreate empty within 4 hours | komy by alert; building team |
| Deletion job stops | Heartbeat after 3 hours | Plans could pass 31 days after about 23 hours | Fix and rerun; catches up | komy, heartbeat alert |
| Monthly cap reached | Month row | New plans pause; finals continue from reserve | Next EAT month | Shown on komy's page |
| Harm report | komy records it | New plans and finals pause | komy resumes after the checker | komy |
| Exchange rate unset | Check before each plan | No plans | komy sets it | komy, daily alert |
| Unsigned rule table or list in production | Startup check | Planner does not start | File the sign-off, release | Building team; komy |
| Arrangement and notice sentence out of step | Startup check | Planner does not start | Release the matching sentence or correct the record | Building team; komy |
| Web threads exhausted | Concurrency limit turning away plans; slow pages | Busy message for planner; platform pages keep their slots | Tune limits (SPIKE-004) | Building team |
| Host snapshot found on planner database | VER-019 inspection | Copies may outlive 31 days | Turn off and delete snapshots | komy as data-owner |

## Requirement risks after design
Each stays owned by the risk-owner (komy), who decides acceptance; the
design adds treatments, it accepts nothing.

| Risk | Design treatment added | What remains | Residual | Acceptance owner |
| --- | --- | --- | --- | --- |
| RISK-001 unsafe structure | Rule tables hold no structural values; structural word list in the check; structure note on every page and drawing | A farmer may still build without a fundi | yes | risk-owner |
| RISK-002 wrong rules | Fingerprinted tables, sign-off enforced at startup, re-check of every change (Q-030), plans store the table version for tracing, harm pause | The checked rule itself may be wrong | yes | risk-owner |
| RISK-003 invented numbers or advice | Slots for numbers; every number read and compared; reviewed lists; NFR-006 set in the build | Unforeseen phrasing of unsafe advice | yes | risk-owner |
| RISK-004 warning may not protect | Warning on page, print and drawing, both languages, fixed text | Legal effect under Kenyan law | yes | risk-owner |
| RISK-005 link reaches someone else | Light page shows no content to previews; delete needs a confirm step | A person with the link sees, keeps alive or deletes the plan | yes | risk-owner |
| RISK-006 cap used up by misuse | Overall and per-device daily caps (PQ-069, DEC-015), concurrency limit | Address rotation within the overall cap; real farmers turned away on a misuse day | yes | risk-owner |
| RISK-007 medicine or vaccine advice | Medicine, vaccine product, dose and diagnosis lists reviewed by the vet (LP-P5); referral sentence allowed | Unforeseen phrasing | yes | risk-owner |
| RISK-008 wrong materials or equipment counts | Tables signed by the fundi or the vet; every count is a rule output | The checked rule itself may be wrong | yes | risk-owner |
| RISK-009 data abroad without a decided position | Inventory exception (ADR-010), notice, rights section, LP-P7 record, production switch (DEC-016) | Lawyer's view of the transfer and ODPC/DPIA outcome | yes | risk-owner |
| RISK-010 platform copies outlive 31 days | No-backup planner database, hourly deletion, token kept out of logs, redaction, 5-day journal | Host behaviour outside our view until SPIKE-006 (RISK-202) and error output not caught by the filter (RISK-201) | yes | risk-owner |
| RISK-011 siting and approval | County note fixed; siting-distance list | A farmer may not check with his county | yes | risk-owner |
| RISK-012 silent blocking | Outcome counts; alerts (a), (b), (c) with refusal classes including credit used up | Refusal forms Anthropic changes or does not publish (RISK-205) | yes | risk-owner |
| RISK-013 unsafe warmth for chicks | Warmth only from rule tables; warmth-method list in the check | Farmer's own choices on the ground | yes | risk-owner |
| RISK-014 restore limits | Planner store separate; platform restore unchanged; 4-hour recreate | A lost planner database loses every live plan | yes | risk-owner |
| RISK-015 Anthropic's longer keeping | Only allowed fields sent; honest sentence chosen by the recorded arrangement; zero-retention application (DEC-011) | Flagged items up to 2 years, legal holds longer, not told | yes | risk-owner |

## RISK-201 - A plan link or answer reaches a log we keep
Owning-gate: 4
Links: BR-005, FR-006
Verification: VER-019, VER-201
Statement: An error line, a security warning or a library's request log writes a plan-link address or an answer into a log, so a copy sits outside the planner database (logs are kept 5 days, so within 31 days, but BR-005 says logs never keep the link or answers).
Likelihood: medium
Impact: low
Treatment: reduce: tokens only in GET addresses that always answer 200; every action posts the token in the form body to a fixed address; a redaction filter on Django's request and security loggers replaces planner tokens; the AI client library's request logging is lowered to warnings; planner code logs only error class, status and code, never message bodies; SPIKE-005 and VER-201 search the logs
Acceptance-owner: risk-owner
Residual: yes

## RISK-202 - The production host copies the planner database without being asked
Owning-gate: 4
Links: BR-005, FR-006
Verification: VER-019, VER-204
Statement: The chosen host takes disk snapshots or backups of every server by default, so copies of plans exist beyond 31 days and the notice's promise is untrue.
Likelihood: medium
Impact: medium
Treatment: reduce: the host setting that switches snapshots and backups off for the planner database server is named at LP-1 and checked by SPIKE-006; the planner refuses to start if the server's recovery archive is on; VER-019 inspects the host settings before launch; a host that cannot switch them off is not used for the planner database
Acceptance-owner: risk-owner
Residual: yes

## RISK-203 - Waiting for Claude slows or breaks the rest of the website
Owning-gate: 4
Links: NFR-002, CON-001, FR-002
Verification: VER-013, VER-202
Statement: Running the web process with threads exposes platform code that is not thread-safe, or planner calls fill the request slots, so sign-in, orders or helper pages slow down or fail.
Likelihood: low
Impact: high
Treatment: reduce: at most 4 Claude calls at once out of 16 slots; a 90-second budget per plan step; SPIKE-004 runs the full existing suite under threads and measures sign-in under 4 waiting plans before Gate 4 approval (DEC-012); the switch (DEC-016) or the thread setting can be reverted without a release
Acceptance-owner: risk-owner
Residual: yes

## RISK-204 - The per-device daily limit turns away real farmers who share an address
Owning-gate: 4
Links: BR-006, FR-001
Verification: VER-203
Statement: Many phones in Kenya reach the internet through shared addresses, so farmers behind one address may together reach 5 plans in a day and be turned away; or a script rotates addresses and the per-device limit does nothing.
Likelihood: medium
Impact: low
Treatment: reduce: the overall cap is the real protection; the per-device number allows several tries (PQ-069); turned-away counts are shown to komy so he can ask for a change; the message invites the farmer to try tomorrow
Acceptance-owner: risk-owner
Residual: yes

## RISK-205 - A lasting refusal is not recognised, so komy is not alerted at once
Owning-gate: 4
Links: FR-012
Verification: VER-021
Statement: Anthropic changes its error forms or uses one that is not published (for example for an empty prepaid balance or an archived workspace, SRC-042), so a lasting refusal is treated as a short failure and only alert (b) fires, at the end of a day's share.
Likelihood: medium
Impact: medium
Treatment: reduce: classes decided by status, type and code rather than message wording; every unclassified HTTP 400 and every 401, 402 and 403 treated as lasting; alert (b) remains as the second net; the stand-in tests every published form
Acceptance-owner: risk-owner
Residual: yes

## RISK-206 - The notice sentence about Anthropic does not match what production uses
Owning-gate: 4
Links: FR-011, BR-007
Verification: VER-020, VER-028, VER-204
Statement: After a zero-retention grant, an admin re-enabling 30-day keeping on the workspace, a model change to a Covered Model, or use of a feature that keeps data longer, the sentence shown to farmers is no longer true.
Likelihood: low
Impact: medium
Treatment: reduce: the sentence is chosen by the recorded arrangement; production refuses to start on a mismatch, an unapproved sentence or a Covered Model; the client sends no Files or Batch requests; komy repeats LP-P7 (b) whenever the arrangement changes and the Console is re-checked at each repeat (DEC-011)
Acceptance-owner: risk-owner
Residual: yes

## RISK-207 - I-001 and I-002 edits to the same files undo each other
Owning-gate: 4
Links: CON-001, FR-001
Verification: VER-013
Statement: The front page, the menu, the job list or the settings are edited by both initiatives; one change overwrites the other, or I-001's newer tests fail because of I-002's link or tab.
Likelihood: medium
Impact: low
Treatment: reduce: the order and rules in "Order of edits to shared files"; I-002 starts from the commit with I-001's edits; I-001's tests are kept unchanged and must pass; each initiative's allowance covers only its own lines
Acceptance-owner: risk-owner
Residual: no

## RISK-208 - A real farmer's answers reach Anthropic from a test copy
Owning-gate: 4
Links: CON-004, BR-009
Verification: VER-014, VER-205
Statement: A hosted test copy is reachable from the internet; a real farmer finds it and submits his real answers, which a configured Claude key would send abroad before any launch precondition is met.
Likelihood: low
Impact: medium
Treatment: reduce: test copies hold no Claude key and use the stand-in; the spike key exists only during a spike run with made-up inputs and is removed afterwards; the existing "test copy, made-up data only" notice shows on test copies
Acceptance-owner: risk-owner
Residual: yes

## RISK-209 - The recorded cost differs from Anthropic's bill
Owning-gate: 4
Links: BR-006, FR-008
Verification: VER-008
Statement: A wrong price table or an exchange rate that drifts lets the real spend pass KES 25,000 while the planner's record stays under it, or makes the final-design reserve too small so a farmer waits for his final design at the cap.
Likelihood: medium
Impact: low
Treatment: reduce: holds use the step's maximum sizes; komy checks the record against the bill monthly with a reminder (Q-049); the backstop spend limit on the planner workspace stops spending at Anthropic about a quarter above the cap; lasting refusals alert at once
Acceptance-owner: risk-owner
Residual: yes

## VER-201 - No plan link or answer in any log we keep
Owning-gate: 4
Method: automated test: open, press, expire, mistype and delete made-up plan links, cause a form-protection failure and a server error on planner addresses, then search the captured Django, gunicorn and Caddy output for the made-up tokens and answers; inspection: SPIKE-005's log inventory on the hosted test copy recorded as evidence
Environment: test copy with made-up data
Evidence-owner: tester (building team); inspection by data-owner

## VER-202 - The website stays responsive while plans wait for Claude
Owning-gate: 4
Method: automated test: run the full existing suite with the web process's thread settings; on the hosted test copy, hold 4 planner requests on a stand-in delayed 60 seconds and measure that sign-in and group-buying pages answer within 2 seconds and a fifth plan gets the busy message
Environment: test copy with made-up data
Evidence-owner: tester (building team)

## VER-203 - Daily caps hold and per-device counts are never written
Owning-gate: 4
Method: automated test with a moved clock: the per-device limit turns away the sixth plan from one address in an EAT day and allows it the next day; the overall limit turns away the sixty-first plan; turned-away plans are counted and make no Claude call; inspection that no table, file or log holds the per-device counts (if DEC-015 Option A is chosen)
Environment: test copy with made-up data
Evidence-owner: tester (building team)

## VER-204 - Production refuses to run the planner when a launch condition is broken
Owning-gate: 4
Method: automated test with production settings: startup refuses with an unsigned rule table or word list, a recorded arrangement outside the two allowed, the zero-retention arrangement without its approved sentence, a Covered Model configured, or a planner database server reporting its recovery archive on; and with the public switch off (if DEC-016 Option A is chosen) no planner page, link or tab is served
Environment: test environment with production settings and made-up data
Evidence-owner: tester (building team)

## VER-205 - Test copies cannot send anything to Anthropic
Owning-gate: 4
Method: inspection of each test copy's environment (no planner workspace key; the AI client set to the stand-in) and an automated test that, with the test settings, submitting a plan makes no outbound request; the spike run's key is recorded as removed after the spike
Environment: every test copy
Evidence-owner: data-owner
