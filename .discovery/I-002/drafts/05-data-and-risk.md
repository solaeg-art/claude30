# Data and risk

> Author: system designer. Design pass 009 for I-002 (Gate 4): the design
> approved as v002, the ADR-015 rework after execution stop S4 (2026-12-07),
> the reworks after design reviews 003 (F-019 to F-026) and 004 (F-027,
> F-028), the FR-001 and FR-009 rework (2026-12-10; ADR-016, RISK-215,
> VER-212) under DEC-018 Option B (decided by komy as architect: a separate
> validator with its own signed copy of the limits, the engine untouched;
> receipt user-turn:2026-12-10-dec018-option-b), and the rework after design
> reviews 005 (F-029 to F-031), 006 (F-032 to F-036), 007 (F-037 to
> F-046) and 008 (F-047 to F-049; all answered by number in 04 "Notes for
> the lead"; VER-213 new), with
> `04-system-design.md`, against approved requirements v014
> (sha256:0560ac34ce213424c23301fe14e88e0fa2f816980c39e395aa4d886d71038cc2).
> The money ledger follows the decided DEC-017 Option A (one ledger in the
> platform database), which replaces DEC-013. Data is modelled before storage is chosen.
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
words (including a result kept back during a harm pause), which version of
each checked table it used, a scrambled form of his link and the time he
last opened it. It
sits in its own database that is never backed up, and is gone within an
hour of 30 days passing without a visit, or at once if he presses "Delete
my plan now". Your counts, costs and the money kept aside for final designs hold
numbers only; the money record points to a plan only by a random
reference, never to the farmer or his link (DEC-017). Anthropic keeps its
own copy for its own period, as the notice says. The main dangers that
remain are the ones you already know from the requirements (a farmer
building without a fundi, a wrong rule, unsafe advice slipping past the
check, Anthropic's longer keeping of flagged items), plus a few the design
adds, such as a host quietly taking disk snapshots of the planner database,
many phones sharing one internet address hitting the daily limit, a harm
pause that lasts until a corrected table is prepared by a building-team
session, re-checked, and put live by you, or
many remade plans after a widely used table is found wrong, or repair
steps on the live server waiting for you, since only you can log in to it
and you act the same day (Q-082, RISK-213), or a limit shown to a farmer
whose answer does not fit being wrong because the separate checker's list
of limits you chose (DEC-018) has drifted from the tables (RISK-215). If
the list fails its checks, only new plans stop; farmers can still open and
confirm their plans. On every refusal the real planner is asked which
answers it refuses, so a farmer is never told to change an answer that
fits; in rare drift cases a line may name the answer without its range,
and you get an SMS and email. A refused answer leaves
nothing behind but one count, and the refusal never repeats what he typed. Each is listed below with what reduces it; you decide whether
to accept what is left.

## Data concepts and ownership
| Concept | Identifier | Holds | States | Source of truth | Owning capacity |
| --- | --- | --- | --- | --- | --- |
| Plan | Internal id; the plan link's token is held only as its SHA-256 hash, unique | The twelve allowed answers, the language, the rule outputs, for each result (preliminary, final, held) its text and the version and fingerprint of every table and word list it used, state, confirm choice, last visit, set-aside reference and dollar amount and whether it was drawn on (DEC-017), the running attempt (a hold reference) and its start time while a request runs, remake attempts of the EAT day, a "made under corrected rules" flag, a "first final design counted" flag | writing, preliminary, held preliminary, remake due, confirming, writing remake, final, held final; then deleted | Planner database | data-owner |
| Form token | 256-bit random value in the form page; becomes the plan link's secret on submit | Nothing until submit; afterwards only its hash in the plan | issued (not stored), used | The farmer's page; hash in the plan | data-owner |
| Rule table | File name, version number and content fingerprint; belongs to the LP-P1 or LP-P2 list | Densities, sizes, feed, water, ventilation per warmth choice, timings per flock start, brooding, placement per ground, equipment counts, materials, budget band to flock size, each "not sure" setting, smallest and largest inputs; unchanged by the FR-009 rework (DEC-018 Option B) | unchecked (test copies only), signed off | Files kept with the code | product-owner |
| Answer-limits copy (ADR-016, DEC-018 Option B) | File name, version number and content fingerprint; on the LP-P1 list | In metres: the length and width ranges as shown (each taken together with the smallest house), the layers range, the smallest land per ground answer (longer by shorter), and the lowest offered budget band key; plus the name, version and fingerprint of each engine table it was checked against (ranges, `sketch_sizes`, `placement`, `house`) | unchecked (test copies only), signed off; a new version when a new version of those tables changes one of its numbers, otherwise kept with a "copy unaffected" statement in the table's sign-off (ADR-016 (3)) | Files kept with the code, beside the rule tables; the engine's tables stay the source of truth, and the copy must equal what they give (drift checks) | product-owner |
| Sign-off record | Table, version and fingerprint | Checker capacity (must match the table's list), check date, komy's approval date, the checker's written check reference; for the answer-limits copy, also the engine table versions it was checked against; for a new version of the ranges table, `sketch_sizes`, `placement` or `house`, a statement whether the copy (by version) is affected | filed | Files kept with the code | product-owner |
| Wording list (Q-070) | Fingerprint | The planner's other fixed wordings in English and Swahili, with komy's approval record; includes FR-009's heading line, its per-answer lines (length, width and land size in metres and in feet, budget choice, budget band, layers) with named number or band slots only, one "no range" line per answer naming it without numbers (used only on drift the checks missed), and the "form could not be read" message; no longer the general "inputs do not fit" message or the "under KES 200,000" label (ADR-016) | unapproved, approved | Files kept with the code | product-owner |
| Word list | File name and fingerprint | Medicine, vaccine product, dose, diagnosis, structural, siting-distance and warmth-method terms in both languages | unchecked, signed off | Files kept with the code | risk-owner |
| Daily counter row | EAT date | Numbers: overall starts (FR-018's 60), requested, withheld, not made, remake attempts, turned away by each limit and pause and by "limits list check failed" (FR-009 copy checks failing, ADR-016 (8)), invalid inputs, FR-009 validator and engine disagreements (ADR-016), final designs, wrong-plan reports, harm reports | open for the day | Platform database | sponsor |
| Month row | EAT month | Cap and recorded KES cost; the lock every money check takes | open, closed | Platform database | sponsor |
| Ledger entry (DEC-017) | Random reference (not the token, not the plan id) | Kind (hold or set-aside), dollar amount, for a hold the dollars drawn from a set-aside, for a set-aside whether it was drawn on, created and released dates | open, released, then deleted within about an hour | Platform database | sponsor |
| Cost entry | Internal id | EAT date, step kind (preliminary, final, remake, or restore correction), model, word-pieces read and written, dollar cost, rate, KES cost; no plan id and no time of day | settled | Platform database | sponsor |
| Money settings record | Fingerprint | The fingerprint of the model, prices and per-step limits in force, and when it took effect | current, past | Platform database | sponsor |
| Exchange rate | Effective date | KES per dollar set by komy | current, past | Platform database | sponsor |
| Harm-pause record | Internal id | Opened time, resume admitted time with the set of loaded versions, resumed time, refused resume attempts (times only) | open, resuming, resumed | Platform database | risk-owner |
| Finding | Harm-pause id | "No table found wrong", or each table name, version and fingerprint found wrong; recorded time | recorded | Platform database | risk-owner |
| Arrangement record | Single row | Which Anthropic keeping arrangement production uses (standard 30-day or granted zero retention) and the LP-P7 (b) record date | one of two values | Platform database; set by release with komy's record | data-owner |
| Per-address day counter | Keyed by the internet address, only in web-process memory (DEC-015 A) | Shown starts and running starts for the current EAT day | forgotten at day end or restart | Memory only | data-owner |
| Anthropic's copy | none on our side | Each request and reply under Anthropic's keeping | outside the platform | Anthropic | data-owner (LP-P7) |

Relationships: each result of a plan links to the table and word-list
versions it used (so a harm report can be traced to a version, held
results compared at resume and notices computed, FR-014). A finding links
to table versions, never to a plan. The only platform-database row that
refers to a plan is its open set-aside ledger entry, by a random reference
held in the plan (DEC-017 Option A; RISK-211). No
plan refers to an account, party, session or address (FR-013).

## Classification, purpose and access
| Concept | Classification | Purpose | Who and what may access |
| --- | --- | --- | --- |
| Plan | Personal data under the protective reading komy chose (Q-036): the answers with the link may point to one person | Let the farmer return, confirm and keep his plan (Q-003) | Whoever presents the token, through the planner service only; the deletion job; no page lists plans; komy only through a link a farmer sends him (help opening) |
| Form token and plan link | Secret (authorises access to one plan) | Return access | The farmer and anyone he forwards it to (RISK-005); stored only as a hash |
| Request to Claude | Personal data leaving Kenya under the recorded exception | Write the plan text | Planner client only; allowed fields and rule outputs only (FR-007) |
| Rule tables, the answer-limits copy, sign-offs, word lists | Internal, not personal | Every number and every check | Building team edits; checkers review; komy approves |
| Counters, month rows, ledger entries, cost entries, rate, harm-pause records, findings, arrangement | Internal, not personal (a ledger entry's random reference identifies no person and, once its plan is deleted, points to nothing) | Success measure, cap, alerts, harm pause, launch record | komy's planner page (komy check); worker jobs |
| Wording list | Internal, public once shown | Fixed messages and labels | Building team edits; komy approves |
| Per-address day counter | Personal data processed in memory for misuse control (DEC-015) | Daily per-address limit (FR-018) | Web process memory only |

## Retention, residency and deletion
| Place | What sits there | Limit and how it is met | Residency | Proof |
| --- | --- | --- | --- | --- |
| Planner database | Plans, including held results | Hourly job deletes 30 days after the last visit, in every production switch state; a first plan whose attempt stopped is deleted when cleared (at most about an hour after it stopped, flow 16); "Delete my plan now" deletes at once, even while a request runs; never later than 31 days after the last visit; a held result whose versions changed is removed in the resume's step 2, before the pause ends | Kenya (production host) | VER-006, VER-019, VER-024, VER-204, VER-206, VER-208 |
| Planner database backups, recovery archive, snapshots | Nothing: none exist (DEC-003) | Host settings off; `archive_mode` checked at startup | Kenya | VER-019, VER-204, SPIKE-006 |
| Platform database, live (F-011) | Ledger entries; counters, month rows, cost entries, exchange rates, money settings records, harm-pause records, findings, the arrangement record | Open ledger entries live as long as their plan (at most 31 days, plus the 2-hour tidy-up); released entries are deleted by the next hourly run. Every other planner record is kept 3 years, like the platform's event log (Q-083 a, komy; user-turn:2026-12-01/Q-082 only me, same day, Q-083 a), and the daily planner job deletes each record once it is more than 3 years old; they hold nothing about any farmer. Q-083 a names cost entries, harm-pause records, findings and rate changes; the design applies the same period to the planner's counters, month rows and money-settings records, which the question also covered and which likewise hold nothing about a farmer. The arrangement record is a single current row | Kenya | VER-019, VER-206 |
| Platform database backups and 30-day recovery archive | Copies of the live rows above | Unchanged platform backup (CON-001); a released ledger entry may stay in backups up to 30 days and holds no answer, text, link or address | Kenya | VER-019 (search of a test-copy backup for made-up answers and tokens) |
| Web, worker and front-door logs | No token, answer or plan text by rule; the visitor's address may appear in error output | Journal kept 5 days (I-001 ADR-005), within the 7-day limit; token kept out of POST addresses; plan-link GETs always 200, also with the production switch off (every planner address then answers the fixed 200 "not available" page); redaction filter installed in every switch state | Kenya | VER-019, VER-201, VER-204, SPIKE-005 |
| Platform event log (kept 3 years) | Only komy's back-office actions, with ids and counts | Planner writes no answer, text or link there | Kenya | VER-019 |
| Web-process memory | Per-address day counts (DEC-015 A) | Forgotten at the end of the EAT day or on restart; never written | Kenya | VER-203 |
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
  FR-009). Feet are converted to metres (exactly 0.3048 per foot) before
  rules run; the plan shows the farmer's unit.
- FR-009's refusal lines (ADR-016, DEC-018 Option B) come from the
  answer-limits copy, a second record of numbers whose source of truth is
  the engine's rule tables. The copy names the engine table versions and
  fingerprints it was checked against, and the same checker signs both.
  The separate validator reads only the copy. The untouched engine runs
  once per submit and decides whether a plan is made and which answers
  are refused, asked one answer at a time (ADR-016 (7)). The land is asked
  whenever the length and width are accepted, using fit-set layers and
  budget when those answers are refused, so the land line appears beside
  the layers or budget lines (design-008 F-047). A shown metre
  limit is the copy's value unrounded, or, if the engine does not accept
  it, the value recomputed from the loaded tables. A feet limit is rounded
  inward (smallest up, largest down, land sides up, one decimal). Every
  shown limit is accepted by the engine just before it is shown. The
  composing step gets only these entries and approved wording entries,
  never a submitted value. A refusal is not stored; it adds one to the
  day's invalid-input count, and any difference between the validator and
  the engine adds one to its own count.
- What the engine's range and land outcomes depend on, as read at 8c5f960,
  is stated in ADR-016 (2): the unit, length, width, layers and budget band
  for the range; the unit, length, width and ground for the land; and the
  ranges table, `sketch_sizes` (keyed by element), `placement` (keyed by
  ground and element) and the `house` width.
- Reconciliation of the copy with the tables (drift checks, ADR-016 (8)),
  in the build, at production startup and daily, in metres and feet:
  (i) the tables' columns and key values are exactly the ones in (2), so
  no new answer can enter the outcome unseen; (ii) the copy's recorded
  table versions equal the loaded ones, or each changed table's sign-off
  states the copy is unaffected; each number in the copy equals the value
  recomputed from the loaded tables; (iii) the unchanged engine is probed
  for every value of every fixed-choice answer: the full product of the
  answers its decisions read (unit, ground, budget band: 16 combinations)
  and every other answer's values in turn for every unit and ground (520),
  the same 536 combinations in the build and in production; the land grid
  runs once per unit and ground, in the build only; about 22,000 engine
  runs in the build (within 5 minutes, exhaustive) and about 16,000 in
  production (ADR-016 (8), design-008 F-049). It
  must accept the fit set and each shown limit and refuse just beyond it;
  make a plan at each ground's smallest land, with each side at its limit
  and the other large, in both label orders, and on a 0.5 m grid (once
  per unit and ground) in the
  build; refuse 0.001 m less on the side at its limit; and refuse the
  removed band. (iv) Each FR-009 wording entry in both languages uses only
  its line's slots. At run time, every submit with a refusal asks the
  engine answer by answer, so every disagreement on a refused submit is
  counted. A stricter copy is not caught when both refuse the same answer
  and the shown limit is accepted (RISK-215).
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
- Every result stores the table versions it used; the version-and-checker
  sign-off is enforced at startup (FR-017), so any shown number can be
  traced to a dated re-check by the right checker.
- Reconciliation: monthly, komy compares the month's recorded cost with
  Anthropic's bill (Q-049); a difference beyond the rate's drift is
  RISK-209's signal. Hourly, the tidy-up reconciles open set-asides with
  live plans and releases those whose plan is gone (DEC-017).
  Counts are reconciled against nothing else on purpose: plans are
  deleted.

## Backup, restore and recovery
- **Planner database: no backup by design (DEC-003).** RPO for plans: all
  live plans may be lost (RISK-014, accepted with reduce in the
  requirements, still for the risk-owner). RTO: an empty planner database
  is recreated from migrations by komy, the only person who can log in to
  the live server, the same day (Q-082), running the runbook's
  schema-owner command from his tablet in the host console H-CONSOLE while
  a building-team session guides him (04 "Operational ownership"; the host
  requirement is checked at LP-1 in SPIKE-006, and the step is rehearsed
  by VER-213). The earlier 4-hour target no
  longer holds; "same day" is komy's own answer, not an assured time
  (RISK-213). Until it is done the planner shows the busy message and alerts komy; every
  other platform function is unaffected. Farmers start again; nothing tells
  a farmer his plan was lost other than the "expired" page.
- **Platform database: unchanged.** The existing 30-day point-in-time
  recovery (RPO 1 hour, RTO 12 hours, 30-day window, SRC-055) covers counts, cost entries, the
  month rows, the ledger, the rate, harm-pause records, findings and the
  arrangement record. A restore never brings back a plan, so "a restore does not reset the last
  visit" holds by construction (FR-004).
- **After a platform restore (corrective, F-006):** the restore runbook
  gains the six planner steps in `04-system-design.md` ("Rollback"): keep
  the production switch off; re-create missing set-aside entries from the
  live plans and clear running attempts (DEC-017); record the missing
  cost from komy's reading of the planner workspace's spend on Anthropic's
  Console for every UTC day from the restore point's day, in full (the
  safe side); set the day's overall start count to 60 when the restore
  point is in the current EAT day; komy re-records harm reports, findings
  and rate changes made after the restore point; komy turns the switch on
  again. RPO for planner money records: the platform's 1 hour, made good by
  the correction step; RTO: within the platform's 12 hours, with the
  planner closed until the last step.
- **Planner database lost:** while it cannot be reached, the hourly
  tidy-up releases no set-aside (it cannot tell a lost plan from a live
  one) and records the failed reach in its run row. Once komy has
  recreated the empty database, the lost plans' set-asides are released
  within about 3 hours of the recreation (DEC-017; design-005 F-031,
  design-006 F-034, design-007 F-044). Until then new plans may pause a
  little early, never past the cap.
- **FR-009 answer-limits copy** (ADR-016): in the code history and every
  release image, like the tables. A missing or wrong copy closes new
  submits only; plans stay readable.
- **Restore drill:** the platform's LP-11 drill (SRC-034) also confirms that the
  restored database holds no planner record (VER-019).
- **Rule tables and word lists** are in the code history and every release
  image; their recovery is a redeploy.

## Migration and reconciliation
No existing data moves: the platform has no planner, plan or AI data at
caa931d8 (SRC-012, SRC-015). New platform tables arrive by additive
migrations; the planner database is created empty. Reconciliation is
limited to the monthly cost check, the hourly set-aside tidy-up, the
hourly clearing of stopped attempts, the resume's own check that no held
result with changed versions remains, and the restore correction above. Irreversible steps: dropping the
planner database loses live plans (accepted outcome); nothing else is
irreversible.

## Database selection
Access patterns first: plans are written once per step, read by token hash
(one indexed lookup), updated on visits and state changes, and deleted in
bulk by age; at most a few thousand live rows; strong consistency per row;
no reporting queries; the store must keep no copy beyond the live data and
must sit in Kenya. Counts and money need a transactional row lock and must
survive a lost planner store, so they go in the existing platform database
(DEC-003; the money ledger by DEC-017).

| Criterion | Separate PostgreSQL 16 server, no backup (chosen) | SQLite file on the web host, no backup (alternative) | In-memory store such as Redis with persistence off (alternative) |
| --- | --- | --- | --- |
| Requirements fit | Meets DEC-003 Option A literally; transactions; indexed lookups; deletion by age | Two web processes and the worker share one file; locking under threads is weak; file lives on the web host's disk, which may be snapshotted with it | A restart loses every plan (far beyond RISK-014's "rare fault"); deletion by expiry is easy |
| Access patterns | Fits | Fits at this size | Fits |
| Organizational capability | Same engine as the platform; the building team already runs it | Familiar but new in this platform | New component and skill |
| Operability | One more server to keep running and patched; archive and snapshot settings must stay off | No server, but host disk snapshots and image rebuilds touch it | New service, which the deploy-files test and Q-063's answer exclude |
| Support horizon | PostgreSQL 16 supported for years | Long | Long |
| Lock-in | None; plain SQL | None | Low |
| Cost | A small server in Kenya (amount known at LP-1, SRC-034) | None | A small service |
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
| TB-0 front door | Spoofing the visitor address with a forged `X-Forwarded-For` to dodge the per-address limit, or every visitor counted as the front door's address | The forwarded address is read only from the trusted front-door address, rightmost entry; a missing header is alerted; VER-203 checks both on the hosted test copy (ADR-013) |
| TB-1 form | Tampering with fields (values outside choices, huge numbers, script text) | Server-side validation against fixed choices and rule ranges; no free text; output escaped; refusal lines are composed only from approved wordings and numbers from the signed answer-limits copy, so no submitted value is reflected into the page (ADR-016); a tampered non-budget choice or a missing token gets the fixed "form could not be read" message |
| TB-1 form | Double submit racing past idempotency (resource exhaustion of the 60 and the cap) | Token hash unique; the token is claimed before any money step, so a second tap holds nothing and counts nothing (VER-207) |
| TB-1 form | Resource exhaustion: scripted submits to burn the cap or tie up threads | Overall daily limit (exact) and per-address limit counting running starts (FR-018, ADR-013); concurrency limit of 4; the one money check before every call; backstop at Anthropic (RISK-006, RISK-204) |
| TB-2 link | Guessing links (information disclosure) | 256-bit tokens, hash at rest; uniform 200 "expired" page; 100,000-try test (NFR-004, VER-012) |
| TB-2 link | Link leaked by previews, logs or referrers | Light page shows no plan content; token never in POST addresses; redaction filter; no outside links or resources on planner pages; same-origin referrer policy (ADR-005, RISK-201) |
| TB-2 link | A forwarded link used by another person, including "Delete my plan now" | Accepted in the requirements (RISK-005); confirm step on delete |
| TB-3 session | Plan joined to a signed-in identity | Planner code never reads the session, account or role; test with every role (VER-022) |
| TB-4 back office | komy's page listing plans (disclosure) | No query path: planner models reachable only through the planner service; komy page reads counters only (FR-013) |
| TB-4 back office | A stolen or mistaken back-office session records a harm report (denial of service) or a false "no table found wrong" finding to resume early (tampering) | Existing komy sign-in with its second factor; each action is an audited event with ids only; a resume with a table recorded wrong is refused until a newer signed version is loaded; a pause can be resumed only after a finding |
| TB-4 back office | A forged cross-site request rides komy's signed-in session to record a "no table found wrong" finding and resume, or to set a wrong exchange rate (tampering, F-009) | Every komy planner action is a POST under the platform's existing form protection (CSRF) and komy check, unchanged; the form-protection exemption covers only the public planner POST addresses, which carry no ambient credential; VER-209 |
| TB-2 link | Plan links written to logs while the production switch is off after launch (disclosure, F-004) | With the switch off every planner address answers the same 200 "not available" page, so Django writes no not-found line with the address; the redaction filter stays installed; VER-201 and VER-204 |
| TB-9 release | A changed table released without the right checker's re-check (tampering with plan numbers) | Startup refuses an unsigned version or a sign-off by the wrong checker capacity (FR-017, VER-029) |
| TB-9 release | A table changed without a new answer-limits copy, or a copy edited without the tables (farmers told limits that are not the rules) | The copy records the engine table versions it was checked against and is kept across a table change only with the checker's "copy unaffected" statement; the build drift test and the production drift check refuse a structure change, any unequal number, or a shown limit the engine refuses (production closes new submits only); the copy is signed off on the LP-P1 list (ADR-016, VER-212) |
| TB-5 to Anthropic | Identifying data sent (disclosure) | Request builder takes only named fields; test records every request (FR-007, VER-007) |
| TB-5 to Anthropic | Workspace key stolen (spoofing, cost) | Key only in the production environment; backstop limit on the workspace; key not in logs; komy can revoke it in the Console |
| TB-6 reply | Claude's text carries markup, a wrong number or unsafe advice (tampering via the model, prompt injection is not possible from inputs because there is no free text) | Escaping; layout parse; slot fill; number reader; word lists; failing text never shown (FR-003) |
| TB-7 store | Insider reads plans directly | Not enforced by the planner (A-003, validated); production credentials held by the operator only |
| TB-8 host | Snapshots or backups copy plans silently | Host settings, startup check of `archive_mode`, SPIKE-006 and VER-019 (RISK-202) |
| Repudiation | komy's actions (rate, reports, findings, resume, switch) disputed | Events with ids and counts, existing audit module |
| Privilege | Planner code used to reach farmer data | Planner imports no farmer module; guarded managers raise on unscoped reads; build checks unchanged |

## Abuse cases
| Abuse | Control |
| --- | --- |
| Free-tier exploitation: a script requests plans all day to empty komy's month | Overall daily limit (60, exact) bounds the burn to about KES 480 a day plus KES 480 set aside; at estimated costs the month does not pause, at worst-case costs new plans pause around day 23 (04 "Capacity"); waiting farmers keep their final designs (set-asides); turned-away counts shown to komy |
| Rotating addresses to dodge the per-address limit | The overall limit still holds; the per-address limit is only a first filter (RISK-204) |
| Firing many submits at once from one address to pass 5 | Running starts count toward the address's 5 until they end (ADR-013) |
| Pressing "Open my plan" repeatedly to make remakes after a correction | One remake request per press, none while one runs, at most 3 per plan per EAT day, each through the money check (FR-014) |
| A farmer's own failed starts used to lock him out | Failed starts do not count toward his address's 5 (FR-018) |
| Submitting many wrong answers to read the rule limits, or to load the server | The limits are not secret and are the checked rules' own; each refusal is decided before any token, money or Claude step, costs no AI spend and adds one invalid-input count; the overall daily limit is not touched |
| Enumerating links to harvest plans | 256-bit tokens; uniform response; no listing |
| Using the planner as a free general writing service | No free text; inputs are fixed choices; the reply must pass the layout and number check or is withheld |
| Social engineering komy into reading or changing a plan | komy can only open a link a farmer sends; there is no edit function; no copy kept (Q-048) |
| A farmer or competitor files fake harm reports to pause the planner | Only komy records reports; he judges a report before recording it; the pause is lifted by komy after the checker looks (FR-014) |
| Re-submitting to get a different plan text after a withheld one | Allowed; each try counts toward the overall 60 and costs a hold; it does not count toward the address's 5 |
| Sending a made-up `X-Forwarded-For` header to look like many addresses | Ignored: only the address the trusted front door reports is used (ADR-013) |
| Getting a remake or final design "for free" by killing the connection, or tapping twice | Closing the phone does not stop the server's request; a second tap meets the running attempt (busy message); a stopped attempt is recorded at its most-cost (flow 16) |
| Printing a plan and presenting it as a certified design | Warning, structure note and county note printed on the drawing in both languages (BR-001, BR-003, BR-008; RISK-004 residual) |

## Privacy
- **Personal data:** the planner answers with the link, and the visitor's
  internet address in logs (Q-036's protective reading). No name, phone,
  exact location, account or session id is collected or stored (BR-005,
  FR-013).
- **Purpose and minimisation:** answers are kept only to let the farmer
  return and confirm; Claude receives only the allowed fields and the rule
  outputs (FR-007); the link is stored only as a hash; counts hold numbers
  only; cost entries hold the date, not the time. A refused submit
  (FR-009) stores nothing but one count, sends nothing to Claude, writes
  no log line of its own, and its message repeats none of the farmer's
  numbers (ADR-016).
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
  DEC-015's outcome, since the per-address limit processes internet
  addresses in memory.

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
| Planner database lost | Errors and busy message; error log | All live plans lost | Recreate empty, same day (Q-082) | komy by alert; komy recreates it, guided by a building-team session |
| Deletion job stops | Heartbeat after 3 hours | Plans could pass 31 days after about 23 hours | komy, guided by a building-team session, restarts the worker or puts a prepared fix live, the same day; the next run catches up | komy, heartbeat alert (SMS and email) |
| Monthly cap reached | The one check | New preliminary plans pause; final designs continue from their set-asides | Next EAT month | Shown on komy's page |
| Rate raised so that set-asides no longer fit | The one check; warning on komy's page | No request of any kind until they fit or the month changes; farmers keep their plans | komy lowers the rate if it was wrong, or waits for the month | komy |
| Crash between money and plan steps | Hourly tidy-up | Money kept back for a plan that is gone; new plans may pause a little early | Tidy-up releases it (DEC-017) | Run row numbers |
| Process dies while a plan's attempt runs (writing, confirming, writing remake) | Running attempt older than 5 minutes, found at the next press or the hourly sweep | The farmer sees the busy message for at most 5 minutes after the stop, or until the sweep if he does not press | Cleared to the starting state; hold released at its most-cost; counted as not made (flow 16) | Run row numbers; alert (b) by share |
| Resume step 2 or 3 fails | Pause left "resuming" | The harm pause lasts longer; nothing that must not be shown is shown | "Finish resume" or the hourly retry | komy, alert |
| Money-settings re-sizing refused | The release step refuses | The release waits; the old model, prices and limits stay in use (if a price rose, RISK-209) | Retry after waiting plans clear or the month changes | Building team; komy's page |
| Visitor address missing from the front door | Warning and daily alert | Every visitor shares one per-address count; farmers turned away after 5 a day per process | Fix the front-door setting (LP-1) | Building team; komy |
| Platform database restored | Restore runbook | Recorded cost and day count behind reality | The six planner steps (04 "Rollback"), same day (Q-082) | komy for every step, guided by a building-team session |
| Harm report | komy records it | New plans, final designs and remakes pause; running results held | komy records the finding and resumes after the checker (and after a corrected table is released if one was wrong) | komy |
| Resume refused | Resume button | Pause continues | A building-team session prepares the release with the re-checked table (and the FR-009 copy if a shown limit changes); komy puts it live and resumes | komy, alert (SMS and email) |
| Many remakes after a widely used table is found wrong | Remake attempts and turned-away counts | Busy messages at peak; cap used earlier that month | Remakes spread over farmers' visits; month change | komy |
| Exchange rate unset | Check before each plan | No plans | komy sets it | komy, daily alert |
| Unsigned rule table or list in production | Startup check | Planner does not start | File the sign-off, release | Building team; komy |
| The answer-limits copy and the engine's tables disagree: a table changed with neither a new copy nor a "copy unaffected" statement, a table structure outside ADR-016 (2), a copy number unequal to the tables, a shown limit the engine refuses for some fixed-choice value, or a smallest land for a ground answer that makes no plan (RISK-215) | Build drift test; production drift check at startup and daily (ADR-016 (8)) | Build fails; in production only new submits close (busy message), while plan reading, confirm, final designs, remakes and jobs continue | A building-team session prepares a new copy version (or corrected table); the vet or livestock officer re-checks it; komy approves and puts it live (FR-017) | komy by SMS and email ("limits list check failed") |
| The validator and the engine disagree on a live submit (drift the checks did not catch), including both refusing on different answers | "Validator and engine disagree" count; alert "refusal disagreement" | The farmer is told each answer the engine refuses, with an engine-accepted range or, if none is accepted, the answer's "no range" line; answers only the validator refused get no line; an engine "fits" gives the plan (not for an off-list budget) | komy opens a building-team session, which prepares the corrected copy or table for the checker's re-check; komy puts it live | komy by SMS and email, at most once a day |
| A FR-009 wording entry whose slots do not match its line | Wording-list test in the build | Build fails | A building-team session corrects the entry; komy re-approves the list (Q-070) | Build output; komy |
| Arrangement and notice sentence out of step | Startup check | Planner does not start | Release the matching sentence or correct the record | Building team; komy |
| Web threads exhausted | Concurrency limit turning away plans; slow pages | Busy message for planner; platform pages keep their slots | Tune limits (SPIKE-004) | Building team |
| Host snapshot found on planner database | VER-019 inspection | Copies may outlive 31 days | Turn off and delete snapshots | komy as data-owner |

## Requirement risks after design
Each stays owned by the risk-owner (komy), who decides acceptance; the
design adds treatments, it accepts nothing.

| Risk | Design treatment added | What remains | Residual | Acceptance owner |
| --- | --- | --- | --- | --- |
| RISK-001 unsafe structure | Rule tables hold no structural values; structural word list in the check; structure note on every page and drawing | A farmer may still build without a fundi | yes | risk-owner |
| RISK-002 wrong rules | Versioned tables, sign-off by the right checker enforced at startup (FR-017), results store the versions used, harm pause over new plans and final designs, held results, findings, resume refusal, notices and remakes (ADR-012) | The checked rule itself may be wrong; farmers who do not return and printed copies are not reached; a rule found wrong outside a harm pause gives shown plans no notice (requirements residual) | yes | risk-owner |
| RISK-003 invented numbers or advice | Slots for numbers; every number read and compared; reviewed lists; NFR-006 set in the build | Unforeseen phrasing of unsafe advice | yes | risk-owner |
| RISK-004 warning may not protect | Warning on page, print and drawing, both languages, fixed text | Legal effect under Kenyan law | yes | risk-owner |
| RISK-005 link reaches someone else | Light page shows no content to previews; delete needs a confirm step | A person with the link sees, keeps alive or deletes the plan | yes | risk-owner |
| RISK-006 cap used up by misuse | Overall 60 exact and per-address 5 (about 10 in practice, Q-073), set-asides keep waiting farmers' final designs paid, concurrency limit | Address rotation within the overall limit; real farmers turned away on a misuse day or after outage retries use the day's 60 | yes | risk-owner |
| RISK-007 medicine or vaccine advice | Medicine, vaccine product, dose and diagnosis lists reviewed by the vet (LP-P5); referral sentence allowed | Unforeseen phrasing | yes | risk-owner |
| RISK-008 wrong materials or equipment counts | Tables signed by the fundi or quantity surveyor (LP-P2) or the vet (equipment counts, LP-P1), each version re-checked by the right checker (FR-017); every count is a rule output | The checked rule itself may be wrong | yes | risk-owner |
| RISK-009 data abroad without a decided position | Inventory exception (ADR-010), notice, rights section, LP-P7 record, production switch (DEC-016) | Lawyer's view of the transfer and ODPC/DPIA outcome | yes | risk-owner |
| RISK-010 platform copies outlive 31 days | No-backup planner database, hourly deletion, token kept out of logs, redaction, 5-day journal | Host behaviour outside our view until SPIKE-006 (RISK-202) and error output not caught by the filter (RISK-201) | yes | risk-owner |
| RISK-011 siting and approval | County note fixed; siting-distance list | A farmer may not check with his county | yes | risk-owner |
| RISK-012 silent blocking | Outcome counts including remakes; alerts (a), (b), (c); every refusal outside FR-012's short list raises (c) | A lasting problem that Anthropic reports in a short-failure form (RISK-205) | yes | risk-owner |
| RISK-013 unsafe warmth for chicks | Warmth only from rule tables; warmth-method list in the check | Farmer's own choices on the ground | yes | risk-owner |
| RISK-014 restore limits | Planner store separate; platform restore unchanged apart from the corrective planner steps; komy recreates an empty planner database the same day from the tablet console H-CONSOLE, guided by a building-team session (Q-082; VER-213 rehearses it); the tidy-up releases nothing while the database cannot be reached and gives back the lost plans' set-asides within about 3 hours after the recreation (DEC-017) | A lost planner database loses every live plan; the earlier 4-hour recreate target no longer holds: the planner may stay on the busy message for the rest of the day, because only komy can act (Q-082, RISK-213) | yes | risk-owner |
| RISK-015 Anthropic's longer keeping | Only allowed fields sent; honest sentence chosen by the recorded arrangement; zero-retention application (DEC-011) | Flagged items up to 2 years, legal holds longer, not told | yes | risk-owner |

## RISK-201 - A plan link or answer reaches a log we keep
Owning-gate: 4
Links: BR-005, FR-006
Verification: VER-019, VER-201
Statement: An error line, a security warning or a library's request log writes a plan-link address or an answer into a log, so a copy sits outside the planner database (logs are kept 5 days, so within 31 days, but BR-005 says logs never keep the link or answers).
Likelihood: medium
Impact: low
Treatment: reduce: tokens only in GET addresses that always answer 200, also with the production switch off (every planner address then answers the same 200 "not available" page, ADR-014); every action posts the token in the form body to a fixed address; a redaction filter on Django's request and security loggers replaces planner tokens, installed in every switch state; the AI client library's request logging is lowered to warnings; planner code logs only error class, status and code, never message bodies; SPIKE-005 and VER-201 search the logs, with the switch on and off. Production does not lower `django.request` (SRC-054), which logs every 4xx and 5xx response with its path (SRC-057), hence the always-200 answers. Not established: whether Caddy or gunicorn write access logs by default as the platform runs them; the treatment relies on I-001's ADR-005 statement that they do not, and SPIKE-005's log inventory must confirm it on the hosted test copy and, once chosen, on the production host
Acceptance-owner: risk-owner
Residual: yes

## RISK-202 - The production host copies the planner database without being asked
Owning-gate: 4
Links: BR-005, FR-006
Verification: VER-019, VER-204
Statement: The chosen host takes disk snapshots or backups of every server by default, so copies of plans exist beyond 31 days and the notice's promise is untrue.
Likelihood: medium
Impact: medium
Treatment: reduce: the host setting that switches snapshots and backups off for the planner database server is named at LP-1 (SRC-034) and checked by SPIKE-006; the planner refuses to start if the server's recovery archive is on; VER-019 inspects the host settings before launch; a host that cannot switch them off is not used for the planner database
Acceptance-owner: risk-owner
Residual: yes

## RISK-203 - Waiting for Claude slows or breaks the rest of the website
Owning-gate: 4
Links: NFR-002, CON-001, FR-002
Verification: VER-013, VER-202
Statement: Running the web process with threads exposes platform code that is not thread-safe, or planner calls fill the request slots, so sign-in, orders or helper pages slow down or fail.
Likelihood: low
Impact: high
Treatment: reduce: at most 4 Claude calls at once out of 16 slots, remakes included; a 90-second budget per request; SPIKE-004 runs the full existing suite under threads and measures sign-in under 4 waiting plans as the building team's first job, and building stops and returns to planning if it fails (Q-072 a, DEC-012); the switch (DEC-016) or the thread setting can be reverted without a release
Acceptance-owner: risk-owner
Residual: yes

## RISK-204 - The per-address daily limit turns away real farmers who share an address, and lets one address past 5
Owning-gate: 4
Links: BR-006, FR-018, RISK-006
Verification: VER-203, VER-030, VER-207
Statement: Many phones in Kenya reach the internet through shared addresses (designer background knowledge, unverified), so farmers behind one address may together reach the configured 5 shown plans in a day and be turned away; a script that rotates addresses is not stopped by the per-address limit; and because the count lives in each web process's memory, one address may reach about 10 in a day (Q-073).
Likelihood: medium
Impact: low
Treatment: reduce: the visitor address is read only from the trusted front door's rightmost `X-Forwarded-For` entry, so a forged header is ignored and real distinct addresses stay distinct (ADR-013, VER-203 on the hosted test copy); the overall 60 is the exact protection; the configured limit is 5 and about 10 is the enforcement looseness komy accepted (Q-073); only shown starts count, so a farmer's own failed starts never lock him out (FR-018); running starts count until they end, so a burst from one address cannot pass 5 in one process; turned-away counts are shown to komy; the fixed message invites the farmer to try tomorrow
Acceptance-owner: risk-owner
Residual: yes

## RISK-205 - A lasting problem at Anthropic arrives as a short-failure form, so komy is not alerted at once
Owning-gate: 4
Links: FR-012, RISK-012
Verification: VER-021
Statement: FR-012 makes every refusal outside its short list lasting, so a new or unpublished form already raises alert (c). What remains is a lasting problem that Anthropic reports as a form in the short list (for example a long outage answered with 529, or a network block that looks like no answer), which raises only alert (b) at the end of a day's share; and the reverse, an occasional new short form raising an unneeded alert (c).
Likelihood: low
Impact: medium
Treatment: reduce: classes decided by status, type and code from FR-012's list, never by message wording; alert (b) remains as the second net for short-form failures; the stand-in tests every listed form and an unlisted one (VER-021); an unneeded alert (c) is preferred to a missed one (FR-012)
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
Verification: VER-013, VER-211
Statement: The front page, the menu, the shared style file, the job list or the settings are edited by both initiatives; one change overwrites the other, I-001's newer tests fail because of I-002's link or tab, or the shared style change alters how existing pages look.
Likelihood: medium
Impact: low
Treatment: reduce: ADR-015, checked against I-001's approved design v003 and handoff v002 (TASK-005) and the shared files at 7d076b3: I-002 starts from the commit with I-001's merged edits; each initiative adds only its own lines and edits none of the other's; the planner link has its own narrow-screen display rule and I-001's rules (below 860 pixels, and I-001's own spacing rule at 420 pixels) are not edited; the one `_styles.html` block (tab fit from 1152 pixels) and the one `landing.html` block (slightly smaller brand name and section links up to 479.98 pixels, Q-107 (a) widened by komy's "Fix it first" after the 421-to-479 overflow measured in T-020 pass 2, nothing hidden; a separate rule from I-001's 420-pixel rule) are added lines only, set only the listed properties above their floors, and every selector starts from a planner marker element that is not rendered with the switch off, using only the sibling combinator (no `:has()`, so no browser falls back to an overflowing page); with the switch off, the top bar and menu of the front page and every role's page are recorded equal to the Base-sha element for element (VER-211); I-001's TASK-005 AC7 width check and the menu width check are repeated with the planner link and tab present, and building stops and returns to planning if they cannot pass within ADR-015's limits; I-001's tests are kept unchanged and must pass
Acceptance-owner: risk-owner
Residual: no

## RISK-208 - A real farmer's answers reach Anthropic from a test copy
Owning-gate: 4
Links: CON-004, BR-009
Verification: VER-014, VER-205
Statement: A hosted test copy is reachable from the internet; a real farmer finds it and submits his real answers, which a configured Claude key would send abroad before any launch precondition is met (BR-009; LP-P6's platform steps are quoted in SRC-034 and SRC-052).
Likelihood: low
Impact: medium
Treatment: reduce: test copies hold no Claude key and use the stand-in; the spike key exists only during a spike run with made-up inputs and is removed afterwards; the existing "test copy, made-up data only" notice shows on test copies
Acceptance-owner: risk-owner
Residual: yes

## RISK-209 - The recorded cost differs from Anthropic's bill
Owning-gate: 4
Links: BR-006, FR-008
Verification: VER-008, VER-206, VER-207, VER-210
Statement: A wrong price table or an exchange rate that drifts lets the real spend pass KES 25,000 while the planner's record stays under it; or komy's correction of the rate re-values the set-asides so that they no longer fit, and farmers wait until the next month for their final designs (FR-008's "cap wins"); or a needed price-table or model change has to wait because the re-sized set-asides would not fit (flow 17), and the old prices stay in use meanwhile; or, after a platform restore, the cost spent since the restore point is missing until komy's Console reading is entered.
Likelihood: medium
Impact: low
Treatment: reduce: holds and set-asides use the step's maximum sizes; unknown costs are recorded at the most; amounts are kept in dollars so a rate change re-values them exactly (DEC-017); komy's page warns when a new rate leaves them over the cap; a money-settings change re-sizes untouched set-asides under the lock and waits rather than break the cap (flow 17); the restore runbook records the missing cost with a safe-side double count before the planner reopens; komy checks the record against the bill monthly with a reminder (Q-049); the backstop spend limit on the planner workspace stops spending at Anthropic about a quarter above the cap; lasting refusals alert at once
Acceptance-owner: risk-owner
Residual: yes

## RISK-210 - A harm pause after a rule is found wrong lasts until a corrected table is prepared, re-checked and put live by komy
Owning-gate: 4
Links: FR-014, FR-017, RISK-002, RISK-215
Verification: VER-024, VER-029, VER-208, VER-212
Statement: Rule tables are files kept with the code (DEC-006), so a corrected version reaches production only by a release that a building-team session prepares and komy puts live. Under Q-079 a, komy cannot resume until it is loaded. Only komy can put the release live, the same day (Q-082, RISK-213). If he cannot that day, or a resume is left unfinished, new plans and final designs stay paused for longer than the checker's work alone would need. Since DEC-018 Option B (ADR-016), a correction to the ranges table, `sketch_sizes`, `placement` or `house` that changes a limit farmers are shown also needs a new version of the FR-009 answer-limits copy, checked by the same checker and approved by komy: two files and two sign-offs. When no shown limit changes, the checker's written check states the copy is unaffected and the copy is kept, so it stays one file. A late or wrong copy does not lengthen the pause for plan reading or final designs: it keeps only new submits closed after the resume, until it is corrected.
Likelihood: medium
Impact: medium
Treatment: reduce: the release of a corrected table is a small, routine change (one file, its sign-off and approval, plus a new answer-limits copy version only when a shown limit changes; ADR-016 (3)), with the startup check as its gate; the copy's own checks close only new submits (ADR-016 (8)). It is put live by komy, with a building-team session preparing the release and guiding him, the same day as the checker's written re-check and komy's approval (Q-082; 04 "Operational ownership"); komy's page shows why a resume is refused and when a resume is unfinished, and the hourly job retries an unfinished resume; farmers can still read their plans and keep their set-asides during the pause; a database-backed table editor (DEC-006 Option B) would shorten it but is not chosen
Acceptance-owner: risk-owner
Residual: yes

## RISK-211 - Money set aside for a plan stays kept back after the plan is gone, or the platform database holds plan-linked records
Owning-gate: 4
Links: FR-008, NFR-005, BR-005, RISK-014
Verification: VER-008, VER-206
Statement: Under the decided DEC-017 Option A (one money ledger in the platform database), a crash between the platform database step and the planner database step, or a lost planner database, leaves set-aside entries with no plan, so new preliminary plans pause earlier than needed until the tidy-up releases them; and each waiting plan's ledger entry, with its random reference, amounts and dates, sits in the platform database and its 30-day backups.
Likelihood: low
Impact: low
Treatment: reduce: the tidy-up runs hourly and releases set-asides older than 2 hours with no live plan, and deletes released entries at its next run, so the live database holds a plan-linked entry only while its plan lives (F-011); errors are always on the safe side (never past the cap); the reference is random, is not the token or plan id, and after the plan's deletion points to nothing; cost entries keep no plan reference; the restore runbook re-creates missing set-asides of live plans (VER-206); the alternative that would have kept no plan-linked rows in the platform database (DEC-017 Option B) was not chosen by the sponsor, because it made the exact cap check harder
Acceptance-owner: risk-owner
Residual: yes

## RISK-212 - After a widely used table is found wrong, remakes crowd out new plans
Owning-gate: 4
Links: FR-014, FR-008, BR-006, RISK-002
Verification: VER-024
Statement: Every live plan that used the wrong version is remade at its farmer's next press of "Open my plan"; remakes of shown final designs draw only on free room under the cap and all remakes share the 4-call limit, so in that month new preliminary plans may pause earlier and farmers may see the busy message more often.
Likelihood: low
Impact: medium
Treatment: reduce: remakes start only at farmers' own presses, so they spread over visits; one request per press and at most 3 per plan per EAT day; each passes the one money check, so the cap stays exact; komy sees remake attempts and turned-away counts; the trade-off was confirmed by komy at the v012 approval
Acceptance-owner: risk-owner
Residual: yes

## RISK-213 - Repair steps on the live server wait for komy, the only person who can do them
Owning-gate: 4
Links: RISK-014, FR-014, FR-008, NFR-005, NFR-003
Verification: VER-206, VER-213
Statement: Several production steps need someone who can log in to the host console and the servers: recreating a lost planner database, the planner steps after a platform restore, putting a corrected rule table live during a harm pause, the money-settings re-sizing step and inspecting host snapshots. The building team is AI agent sessions with no production access of its own, komy is solo, non-technical and works from a tablet, and the platform's runbooks name komy as maintainer with at least one maintenance session a month. komy answered Q-082: only he can log in to the live server and do repair steps, and he can act the same day (user-turn:2026-12-01/Q-082 only me, same day, Q-083 a). Every step therefore waits for komy, done from his tablet with a building-team session guiding him; "same day" replaces the earlier assumed 1-hour, 4-hour and 2-working-day targets and is not an assured time, so the planner may stay closed, busy or paused for the rest of a day, or longer if komy is unavailable.
Likelihood: medium
Impact: medium
Treatment: reduce: every step that can be automatic is (stopped attempts, the money tidy-up, finishing a resume, deletion, all hourly; the switch-off page needs only an environment setting); the planner fails closed while a step waits (busy, pause or "not available" message; no spend past the cap; deletion keeps running); each step is written into the runbook with its exact commands so that komy can run it with a building-team session guiding him and checking each output; response time "same day" (Q-082) in 04 "Operational ownership"; the production host must provide the tablet console H-CONSOLE (04 "Operational ownership"), checked at LP-1 in SPIKE-006, and a host without it is not used for the planner; VER-213 rehearses komy performing the switch-off and the recreate of an empty planner database from his tablet. Until VER-213 passes, on the hosted test copy and then on the production host, this way of working is not rehearsed, and "same day" rests on it unproven (design-005 F-029, design-006 F-032, design-007 F-042)
Acceptance-owner: risk-owner
Residual: yes

## RISK-215 - The validator's copy of the limits drifts from the engine's tables, so a FR-009 line is wrong or following it does not lead to a plan
Owning-gate: 4
Links: FR-009, FR-001, FR-017, RISK-002, RISK-210
Verification: VER-009, VER-212
Statement: Under DEC-018 Option B the limits a refused farmer is told come from a separate signed copy, while the untouched engine decides with its own tables. The copy can drift from them: a table changed without a new copy, a copy edited or mis-copied by hand, a feet value rounded the wrong way, the lowest budget band not matching the engine's position comparison, a smallest land for a ground answer that makes no plan, or a table gaining a dependence on another answer. The drift checks catch these for what they probe: every table column and key value; every copy number recomputed; every value of every fixed-choice answer; land shapes at and near each limit, with the other side large, in both label orders; and a 0.5 m land grid in the build. What remains after treatment, for komy's acceptance: (1) FR-009 exception: on drift the checks did not catch, a line may name its answer without a range ("no range" line), when neither the copy's range nor the range recomputed from the tables is accepted by the engine with the farmer's other answers. Each such case is counted and alerted. (2) A shown range is confirmed as accepted by the engine, not proven tight. If the copy is stricter than the engine at a value the checks did not probe, and both refuse the same answer, the farmer is told a stricter limit than the rule, and no disagreement is counted. (3) Land is checked at each limit and on a 0.5 m grid, not at every size in between; the design assumes that land at least as large as the shown smallest on both sides plans, which holds for the engine at 8c5f960 (ADR-016 (2)). (4) The engine's dependencies are stated as read at 8c5f960; any change to the engine code is a design change and must revisit ADR-016 (VER-212 (0) watches for it). (5) The vet or livestock officer re-checks the copy when a table change alters one of its numbers, and the release waits for it; meanwhile only new submits stay closed. Two parts remain by komy's choice at the v014 approval: on the made-up tables a side entered at its shown lower limit is always refused by the land line, because the shorter side needs 4 m (review 014 F-051); and length and width are judged by their labels, so land 20 by 4 m entered as length 4, width 20 gets the width line while 20 by 4 plans (F-052). The checked rule itself may be wrong (RISK-002).
Likelihood: medium
Impact: low
Treatment: reduce: the copy records the engine table versions it was checked against, is signed off on the LP-P1 list, and is kept across a table change only with the checker's "copy unaffected" statement (ADR-016 (3)). The drift checks run in the build, at production startup and daily (ADR-016 (8)). They refuse a table structure outside ADR-016 (2), any copy number unequal to the value recomputed from the loaded tables, and any shown limit the unchanged engine refuses or smallest land with which it makes no plan, across every fixed-choice value and the land shapes listed. In production a failure closes only new submits and alerts komy by SMS and email. At run time the engine is the judge: it runs once per submit, before the token is claimed, and is asked one answer at a time which answers it refuses. The land is asked whenever the length and width are accepted, with fit-set layers and budget if those are refused, so a refused layers or budget answer never hides the land line (design-008 F-047). The farmer is told exactly those answers. Each range shown has just been accepted by the engine, taken from the copy or else recomputed from the loaded tables. An off-list budget is always refused. Every difference between the validator and the engine, both refusing on different answers included, is counted and alerted to komy by SMS and email at most once a day (ADR-016 (7)). VER-009 and VER-212 check every line's numbers against the tables.
Acceptance-owner: risk-owner
Residual: yes

## VER-201 - No plan link or answer in any log we keep
Owning-gate: 4
Method: automated test: open, press, expire, mistype and delete made-up plan links, cause a server error on planner addresses, then search the captured Django, gunicorn and Caddy output for the made-up tokens and answers; repeat with the production switch off after made-up plans exist (every planner address, GET and POST, answers the same 200 "not available" page and no log line holds a made-up token); with the switch on, malformed planner paths (a made-up plan link with `)`, `.` or `]` added after its last slash, an unknown language segment, an extra path segment) answer 200 and no log line holds the made-up token; with a made-up admin address and an in-memory mail backend, an error forced inside a public planner GET and POST sends no email holding a made-up token, form value or answer, and no `django.request` ERROR record holds a request object for a planner path (design-003 F-023); inspection: SPIKE-005's log inventory on the hosted test copy recorded as evidence, including whether an admin email address is set and the error-email path
Environment: test copy with made-up data
Evidence-owner: tester (building team); inspection by data-owner

## VER-202 - The website stays responsive while plans wait for Claude
Owning-gate: 4
Method: automated test: run the full existing suite with the web process's thread settings; on the hosted test copy, hold 4 planner requests on a stand-in delayed 60 seconds and measure that sign-in and group-buying pages answer within 2 seconds and a fifth plan gets the busy message
Environment: test copy with made-up data
Evidence-owner: tester (building team)

## VER-203 - Per-address counts stay in memory and a burst cannot pass 5
Owning-gate: 4
Method: automated test with a moved clock, in one web process: 8 submits at once from one address with a slowed stand-in start at most 5 Claude requests; turned-away submits are counted and make no Claude call; the address is taken from the rightmost `X-Forwarded-For` entry only when the connection comes from the configured front-door address, and from the connection otherwise; inspection that no table, file or log holds the per-address counts (DEC-015 A); on the hosted test copy behind the unchanged Caddy file (SRC-053, SRC-056): submits from two real, different client addresses are counted separately, and a submit carrying a forged `X-Forwarded-For` is counted under its real address; the same two checks are repeated on the production front door once the production host is chosen (SPIKE-006), since the repository holds no production front-door file; FR-018's other cases are VER-030
Environment: test copy with made-up data
Evidence-owner: tester (building team)

## VER-204 - Production refuses to run the planner when a launch condition is broken
Owning-gate: 4
Method: automated test with production settings: startup refuses with an unsigned rule table or word list, a sign-off by the wrong checker capacity for the table's list, an unapproved wording list, a recorded arrangement outside the two allowed, the zero-retention arrangement without its approved sentence, a Covered Model configured, or a planner database server reporting its recovery archive on; production refuses planner requests while the recorded money-settings fingerprint differs from the running one; with the public switch off (DEC-016 A) no planner form, plan, link or tab is served and every planner address answers the same 200 "not available" page; with the switch off and made-up plans aged past 30 days and a moved clock, the hourly job still deletes them, releases their set-asides and completes its run (heartbeat sees it)
Environment: test environment with production settings and made-up data
Evidence-owner: tester (building team)

## VER-205 - Test copies cannot send anything to Anthropic
Owning-gate: 4
Method: inspection of each test copy's environment (no planner workspace key; the AI client set to the stand-in) and an automated test that, with the test settings, submitting a plan makes no outbound request; the spike run's key is recorded as removed after the spike
Environment: every test copy
Evidence-owner: data-owner

## VER-206 - Stopped attempts, deletions during a request and lost plans give money back correctly, and a restore is corrected
Owning-gate: 4
Method: DEC-017 Option A. Automated tests on a test copy with made-up plans, a slowed stand-in and a moved clock: (1) kill the process while a plan is "writing", "confirming" and "writing_remake" (before the call, during it, and between the reply and settle); check that within 5 minutes the next press clears each attempt to its starting state ("writing" deleted with its set-aside released, "confirming" back to "preliminary" with its confirm choice, "writing_remake" back with its remake due), that without a press the hourly sweep does the same, that each hold is released at its most-cost and counted once as not made, and that a further confirm or remake then runs; (2) let a slowed request outlive its 5 minutes and end after it was cleared: its settle records nothing more and its result is never stored or shown; (3) press "Delete my plan now", and separately run the 30-day deletion, while a preliminary, a final-design and a remake request runs: the plan row and set-aside go at once, each request settles its own hold, nothing is given back to the released set-aside, nothing is written or shown, and no final design is counted; (4) kill the process between the money step and the plan step, and between plan deletion and set-aside release: after the next hourly run no open set-aside lacks a live plan and no hold is older than the budget plus 10 minutes; (5) make the test planner database unreachable for more than 2 hours (moved clock, several hourly runs): no set-aside is released, holds older than the budget plus 10 minutes still are, and each run row records the failed reach; then drop it and recreate it empty: its set-asides are released by the first run at which they are older than 2 hours, within about 3 hours of the recreation (design-007 F-044); (6) after any release, no released ledger entry is left after the next hourly run; (7) restore the platform database to an earlier point on the same EAT day and run the six runbook steps: the switch stays off until the last step, every live plan's set-aside is re-created, the correction cost entry is at least the made-up Console figure for the gap, the day's overall count is 60 so the next new plan gets the daily-limit message while a confirm still runs, re-recorded pause and rate hold; (8) kill the process after a final design (and, separately, a held final design shown after a resume) is written as shown and before its set-aside is released: the plan shows its final design, and after the next hourly run its set-aside is released and no open set-aside belongs to a plan with its final design shown (design-003 F-026); after every step, recorded cost plus open amounts never passed the cap
Environment: test copy with made-up data
Evidence-owner: tester (building team)

## VER-207 - The locked step is exact for the daily count, the harm pause and a double tap
Owning-gate: 4
Links: FR-018, FR-014, FR-008, NFR-005, RISK-204, RISK-209
Method: automated tests on a test copy with made-up data and two web processes against one platform database, with a slowed stand-in: (1) at a day count of 59, two submits from different addresses reach the locked step at the same moment: exactly one Claude request starts and the other gets the daily-limit message, counting toward neither limit; (2) a harm report is recorded while a submit, a confirm and a remake are each between their fast checks and the locked step: none of them starts a Claude request and each shows its pause message; (3) a harm report is recorded while a request waits for Claude and again between its reply and its settle: in both cases its passing result is held, not shown; a request whose settle commits before the report is shown; (4) two submits with the same form token at the same moment: exactly one plan, one hold, one set-aside and one count exist, and the other request shows the busy message or the plan; (5) the fast turn-aways and the locked step give the same message for the same state
Environment: test copy with made-up data
Evidence-owner: tester (building team)

## VER-208 - The resume removes what must never be shown before the pause ends, and survives failures
Owning-gate: 4
Links: FR-014, FR-010, RISK-002, RISK-210
Method: automated tests on a test copy with made-up plans holding held preliminary plans and held final designs, some using a table version recorded wrong and replaced, some not: (1) a resume refused at step 1 leaves every held result and plan row unchanged; (2) a successful resume deletes every held text whose versions changed and marks its remake due before the pause is recorded as resumed, and a help opening or link preview at any moment shows none of it; (3) the planner database made unavailable during step 2, and the process killed in the middle of step 2: the pause stays "resuming", no new request is admitted, openings show the pause message, "Finish resume" and the hourly job complete it, and re-running changes nothing already processed; (4) a release that changes a loaded version between step 1 and step 3: step 3 does not end the pause and the retry compares against the new set; (5) a held final design produced in one EAT month and shown after a resume in the next is counted once, in the month it was produced, and its later showing and any remade final design count nothing (F-010); (6) a word list changed during the pause with no rule table changed: a held result that passes the re-check with the new word list is shown at the next opening with no AI request, and one made to fail it (a made-up word added) is deleted with its remake due before the pause ends; the resume makes no AI request (design-003 F-024)
Environment: test copy with made-up data
Evidence-owner: tester (building team)

## VER-209 - komy's planner actions keep the platform's form protection and komy check
Owning-gate: 4
Links: FR-013, FR-014, FR-008
Method: automated test: each of komy's planner actions (record wrong-plan report, harm report, finding, resume, finish resume, set the exchange rate), posted with komy's made-up signed-in session but without a valid form-protection token, is refused and records nothing; posted by a made-up helper, supplier or pickup agrovet session, or without the second factor, it is refused; the form-protection exemption is present only on the public planner POST addresses (inspection of the planner module's views)
Environment: test copy with made-up data
Evidence-owner: tester (building team)

## VER-210 - A model, price or reply-limit change keeps every waiting plan's first final design covered
Owning-gate: 4
Links: FR-008, NFR-005, RISK-209
Method: automated test on a test copy with a lowered made-up cap and made-up prices, beside VER-008: with waiting plans whose set-asides are not drawn on, one drawn on, and a running hold, run the re-sizing step with (1) higher most-costs that fit: every untouched set-aside equals the new final-design most-cost, the drawn one and the hold are unchanged, the fingerprint is recorded, and each waiting plan's first final-design attempt then starts; (2) higher most-costs that would not fit: nothing changes, the step refuses, and the old settings stay in use; (3) lower most-costs: untouched set-asides shrink and the step succeeds; (4) the web process started with settings whose fingerprint differs from the recorded one: planner requests get the busy message and komy is alerted; (5) a web process started with the old settings keeps running while the re-sizing step records the new fingerprint: its next submit, confirm and remake are refused at the locked step with the busy message, no hold or set-aside is written at the old amounts, and komy is alerted (design-003 F-025)
Environment: test copy with made-up data
Evidence-owner: tester (building team)

## VER-211 - With the planner switch off every shared page looks as at the Base-sha, and with it on the link and tab fit within ADR-015's limits
Owning-gate: 4
Links: CON-001, FR-001, RISK-207
Method: (1) `git diff <Base-sha>`: `templates/web/_styles.html` shows added lines only, all immediately before `</style>`, forming one `@media (min-width:1152px)` block; `templates/web/_nav.html` added lines only (the marker line first); `templates/web/landing.html` added lines plus the one Q-104 insertion on the section-bar line (deleting the inserted text gives back the Base-sha's line byte for byte), its added style lines being the planner link's display rule and one `@media (max-width:479.98px)` block; (2) automated test in a new file: every selector of the two blocks starts from the planner marker class through `~`, none contains `:has(`, `:is(`, `:where(` or another functional pseudo-class, only the properties ADR-015 lists appear, each value is at or above its floor (tab and front-page text not below .8rem), the bounds are exactly `min-width:1152px` and `max-width:479.98px`, I-001's separate `max-width:420px` rule is byte-identical to the Base-sha, and the marker and planner classes appear only in the planner's own partials; (3) real-browser width check with the switch off at 320, 360, 420, 421, 479, 480, 600, 800, 1151, 1152 and 1280 CSS pixels on the front page and each role's signed-in page: each top-bar and menu element's box and computed `display`, `font-size`, `padding` and `gap` equal the same recording from a clean checkout of the Base-sha with the same made-up data; (4) the same check with the switch on: I-001's TASK-005 AC7 cases with the planner link at 320, 360, 420, 421, 428, 430, 440, 460, 472, 479, 480, 600, 800 and 1280 pixels (page scroll width not above the window and "Sign in" wholly inside it at each), with brand and link font sizes at or above .8rem up to 479 and equal to the Base-sha from 480; each role's menu at 360, 600, 800, 1151, 1152 and 1280 pixels with every entry on screen without sideways scrolling, tab values at or above their floors from 1152 and equal to the Base-sha at 1151 and below; at every switch-on width each planner marker has computed `display:none` and no layout box, and, wherever no fit block applies (front page from 480, menus at 1151 and below), removing the marker elements from the rendered page in the browser changes no top-bar or menu element's box (design-004 F-028); (5) the switch-on front-page cases of (4) repeated in a second browser engine the machine provides (WebKit or Firefox beside Chromium); any failure is a stop-and-return (ADR-015)
Environment: local copy with made-up roles and a current browser engine; the Base-sha recording from a clean scratch checkout
Evidence-owner: tester (building team)

## VER-212 - The validator's copy matches the engine's tables, disagreements never show the heading alone, nothing typed is echoed, and the engine is untouched
Owning-gate: 4
Links: FR-009, FR-001, FR-017, RISK-215, RISK-201
Method: beside VER-009 and VER-001, which belong to the approved requirements: automated tests on a test copy with made-up rules and the AI stand-in: (0) `git diff <Base-sha>` shows no change to the engine module, the table loader, the ranges table, any file in the engine's rules folder, or the engine's three-band order list; (1) with the matching made-up copy, over a bounded set (design-008 F-049): for each of the 16 combinations of unit, ground and budget value (the two offered bands, with the removed band and one other off-list value added as extra budget values), submit each length, width and layers value in turn with the others at fit values (each shown limit, 0.001 m and one tenth of a foot inside and outside it, empty, unreadable, `NaN`, `Infinity`, exponent forms), and each land size around the ground's smallest land (the corner, each side 0.001 m less, each side at its limit with the other large, both label orders), each land size once with layers fit and once with layers not a whole number; for the other 520 combinations of ADR-016 (8)(iii), submit only the fit set and one land-too-small size. This is about 4,000 submits. For every submit, the validator's list equals the set of answers the engine asks refuse (the land ask included), the list is empty exactly when the unchanged engine makes a plan, and no disagreement is counted or alerted. (1a) combined refusals (design-008 F-047), each in English and Swahili with the matching made-up copy: 3 m by 6 m on flat and dry ground with 150.5 layers shows the heading, the land line and the layers line; the same land with a test copy whose made-up rules raise the lowest band to "over KES 500,000" and band "KES 200,000 to 500,000" shows the land line and the budget-band line; the same land with "under KES 200,000" shows the budget-choice line and the land line; each with the land given as the smallest land for that ground, no stand-in request, one invalid input, and no disagreement counted or alerted; (2) drift: in each case below the build drift test fails, and the production drift check closes new submits (form and submit show the busy message, counted as turned away under "limits list check failed", not under any capacity reason) while a plan link, "Open my plan", "Open for help", confirm, a final design, a remake and "Delete my plan now" still work and komy's made-up alert channel receives "limits list check failed". Cases: the made-up copy changed in one number at a time (each range limit, each ground's longer and shorter side, the lowest band); an engine table toggled (smallest house, a place size, a placement row, a range raised to two decimals) while the copy is not and no "copy unaffected" statement exists; a made-up `placement` or `sketch_sizes` version that adds a key column for another answer (for example a water-source column giving a larger water point for "none"), or a ground value the form does not offer, re-signed under the same copy definition. After a matching new copy version, both pass: every shown metre limit and every feet limit converted back is accepted by the engine; for each ground answer the smallest land shown, in metres and in feet, in both label orders where the ranges allow, makes a plan, as does each side at its limit with the other large and every land on the grid (once per unit and ground); the build drift test records its engine-run count (about 22,000 on the made-up tables) and its time, within 5 minutes. A made-up table change that alters no copy number passes with the copy kept and a "copy unaffected" statement in the sign-off record, and fails without it. With a lowest band raised to "over KES 500,000" in both, the budget-band line names it; (3) disagreement at run time, with the drift checks bypassed in the test only: a copy made looser than the engine (one ground's smallest land lowered; separately the length range widened) gives a submit the validator passes and the engine refuses; the page names the land (or the length) with a range the engine accepts, recomputed from the tables, never the heading alone. With both the copy and the recomputation made unacceptable (a test-only engine table override), the answer's "no range" line names it. A copy made stricter gives a submit the validator refuses and the engine accepts, and that makes the plan. A copy stricter on layers and looser on width gives both refusing on different answers; the page names only the width with an engine-accepted range, and no layers line. An off-list budget value with a copy and engine that would otherwise plan is refused with the budget-choice line (F-039). Each disagreement case adds one to the disagreement count, one invalid input for each refusal, sends at most one "refusal disagreement" alert per EAT day to komy's made-up email and SMS outbox, and makes no stand-in request for a refusal. A made-up table gap at submit gives the neutral message with no plan row; (3a) flow order: a refused submit, a table gap and a "form could not be read" submit create no plan row, claim no token and take no concurrency slot, and the plan computation runs once per submit, with at most one extra land-ask run and the one-answer `inputs_out_of_range` asks, all before the claim (inspection and a call count); (4) land 20 by 4 m entered as length 4, width 20 shows the width line only, and as length 20, width 4 makes a plan (as approved, review 014 F-052); a 3 m length on flat and dry ground with a 6 m width shows the land line only (F-051); (5) with submitted values chosen as distinctive made-up numbers and a crafted choice value carrying markup, no response body, captured log line or stored row holds them, the composing step's inputs (inspection of the planner module) take no submitted value, and no planner row or ledger entry is created by a refusal; (6) a submit with no form token, or with an off-list unit, county or ground, shows the "form could not be read" message, never the heading line alone, counts one invalid input and records no stand-in request; (7) the length and width inputs on the form accept a two-decimal value in a current browser
Environment: test copy with made-up data and the AI stand-in; production settings for the drift check in (2)
Evidence-owner: tester (building team)

## VER-213 - komy can do the switch-off and the planner database recreate from his tablet
Owning-gate: 4
Links: RISK-213, RISK-014, NFR-003
Method: rehearsal: on the hosted test copy, komy, on his Android tablet only, guided by a building-team session that has no access of its own and sees only what komy relays, (1) turns the planner switch off through the host's browser console and confirms the "not available" page, then turns it on again; (2) recreates an empty planner database from the runbook's schema-owner command after the test planner database is dropped (made-up data only), confirms that the planner answers again, and that the next hourly runs release the dropped plans' set-asides as VER-206 (5) states. The time taken and any step komy could not do are recorded. The same two steps are repeated on the production host once it is chosen and before launch, as part of SPIKE-006 and the H-CONSOLE check. A failure is a stop-and-return to planning for "Operational ownership" and RISK-213
Environment: hosted test copy with made-up data; then the production host before launch, with no real data
Evidence-owner: komy as operator; the lead records the evidence
