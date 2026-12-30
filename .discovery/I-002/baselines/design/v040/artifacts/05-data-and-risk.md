# Data and risk

> Author: system designer. Gate 4 pass 041 (review design-038 F-097: in
> this file only the "Alert mail server silent" failure-mode row,
> RISK-229, VER-221 and this line changed). Pass 040 (review design-037 F-094 to
> F-096 and one observation: in this file only the "Alert mail server
> silent" failure-mode row, RISK-229, VER-221 and this line changed). Pass
> 039 (komy's Q-228 answer: in this
> file only two failure-mode rows, the new RISK-229 and RISK-230, VER-204,
> the new VER-221, one sentence of "Requirement risks after design" and
> this line changed). Pass 038 (change-control T-084: in this
> file only the Logs row, RISK-201, VER-201 and this line changed). Pass 036 (design-033 F-090 to F-092 and
> the full picture-money sweep: in this file only the abuse rows on
> confirming and retries, the failure-mode rows on refused admissions and
> on rate or cost above the hold, the plain-language note, the month-row
> and money-settings rows, the RISK-020 summary row, VER-210, VER-216 (3), VER-220 (4) and
> this line changed). Pass 035 (design-032 F-089: in this
> file only RISK-217, VER-216 (9) and this line changed). Pass 034 (carries requirements v041,
> Q-216 (A) to Q-222: in this file only RISK-217, RISK-228, VER-216 and
> this line changed). Pass 033 (rework after review design-031
> F-085 and F-086: in this file only RISK-217, RISK-228, VER-216 and this
> line changed; see `04-system-design.md`, "Review design-031 findings").
> Earlier: pass 032 (DEC-046 Option A, the picture
> model gpt-image-2.6-flare as an unpinned alias: in this file only the new
> RISK-228 and this line changed; see `04-system-design.md`'s header).
> Earlier: pass 025 (requirements v035, impact set
> FR-003, NFR-006, VER-003, VER-039, BR-002, RISK-003, RISK-012: the
> reviewed word lists as data, the lineage rule for Claude's text, TB-6,
> one failure mode and the RISK-003 and RISK-012 rows changed; see
> `04-system-design.md`, "Changes in pass 025"; everything else is v024
> word for word). Earlier: pass 022 (komy's Q-193 answer, Ruling
> B "No sizes, no post rows": the privacy lines naming what OpenAI gets,
> RISK-227 and VER-216 (5) changed; see `04-system-design.md`, "Changes in
> pass 022"); pass 021 (DEC-044 Option A: the exact
> drawing restyled bigger and bolder, the first AI picture shown big above
> it with feeders, drinkers and birds; in this file only the RISK-001 and
> RISK-018 rows, the new RISK-227 and this line changed, see
> `04-system-design.md`, "Changes in pass 021"); pass 020 (no-source
> placeholder bounds, review design-019 F-074) changed nothing here;
> pass 019 was the rework of pass 018 after
> review design-018 F-073, with komy's Q-192; pass 018 added house part
> sizes to the tables and the engine's stored outputs after stop S9 on
> TASK-025, Q-191; pass
> 017 was the rework of pass 016 after review design-016 F-072; pass 016 updated design v015 for
> requirements v029 and DEC-042 Option A; changes listed in
> `04-system-design.md`, "Changes in pass 017"; pass 013 was the rework of
> pass 012 after review design-012, with komy's Q-174 built in) for the
> reworked planner, with `04-system-design.md`, against approved
> requirements v029
> (sha256:8eea7fa145243e8878a57036c83ae48b3603c72113fb0eb796d5694b79ce664f)
> and the decided records listed there. RISK-225 (pass 011) is retired:
> v026's 7-day release removed its cause. It replaces design v009's data and
> risk file (frozen in `baselines/design/v009/`). Data is modelled before
> storage is chosen. Profile `sensitive`: threats, abuse cases, privacy,
> trust boundaries and recovery are never "not applicable". Risks that
> remain after treatment are `Residual: yes` and go to the risk-owner
> (komy) for `pex.sh risk accept` before design approval; nothing here
> accepts a risk. Requirement-stage risks RISK-001 to RISK-020 keep their
> ids and live in the approved requirements; design-stage risks are
> RISK-201 onward and design-stage checks VER-201 onward. RISK-215 and
> VER-212 (v009's separate validator) lapsed with DEC-031 and are not
> carried; RISK-214 was a packet risk and is not a design node.

## In plain words, for komy
A plan holds the farmer's answers (now with his typed budget and bird
numbers), the numbers worked out from your tables, Claude's explaining
words, which version of each table it used, a scrambled form of his link,
the time he last opened it and, after step 2, up to 3 pictures. It sits in
its own database that is never backed up and is gone within an hour of 30
days passing without a visit, pictures included, or at once if he presses
"Delete my plan now". Your counts, costs and the money kept aside hold
numbers only.

Two outside companies get some of his details: Anthropic (the answers and
the table numbers, for the words) and OpenAI (bird types and numbers, part
names and county, for the pictures; no house sizes). OpenAI's keeping is
written in the notice as "not yet known" until you record its terms; by
its published terms it keeps requests up to 30 days for abuse checks, and
longer when the law requires (SRC-065). Pictures stop by themselves 1
month after launch unless the three privacy steps are recorded.

The dangers the design adds, each listed below with what reduces it: the
money arithmetic could be wrong for every plan at once (treated by every
worked example in the requirements becoming a test); a table's cases could
fall out of order (tested on every approved table); pictures could be late
or fewer than 3 if prices or your rate rise, and wait while the month
is over its picture budget (Q-216, Q-217); an AI picture can carry words
or numbers we did not ask for, and nobody looks at it before the farmer
does; the picture status record could be wrong; and, rarely, if many
farmers (or a script) press yes during a harm pause and never come back,
the money kept for them stays kept until their plans are deleted, up to
about a month after the pause ends (RISK-226); if your finding names a
figure their quick result used, it is freed 7 days after you resume
unless they say yes again. Under your 7-day rule, plans
nobody confirms can fill a pot for about 7 days at most, though misuse can
fill it again each time room comes back (RISK-020, RISK-006). You decide
whether to accept what is left.

## Data concepts and ownership
| Concept | Identifier | Holds | States | Source of truth | Owning capacity |
| --- | --- | --- | --- | --- | --- |
| Plan | Internal id; token held only as its SHA-256 hash, unique | Unit, length, width, budget, county, bird types with numbers, water, power, flock start per type, warmth, ground, experience, language; engine outputs (houses per type, each house design's overall length and width and part overall sizes: eave, ridge and dwarf-wall heights, door and footbath sizes, ADR-024 (1a); places, fit case, cut numbers, about-X-more); the money count's shown figures per case with each figure's oldest month last checked; each result's text (step 1, step 2, held) with every table and word-list version and fingerprint used; state; last visit; Claude and picture set-aside references and amounts; a copy of the set-asides' release facts (first step 1 start, confirm kept time, held-until-resume mark and its release date; the ledger is the source of truth); confirm choice (and "confirm withdrawn by finding", Q-174); running attempt and start; remake attempts of the day; "no pictures" flag; the house-details fingerprint last sent for pictures; flags (step 2 counted, made under corrected figures) | writing, step 1, held step 1, remake due, confirming, writing remake, step 2, held step 2; then deleted | Planner database | data-owner |
| Picture | Internal id; picture key held only as its SHA-256 hash, unique | Plan id, number 1 to 3, state (wanted, running, made, failed with its reason), attempt start, image format, bytes (target at most 300 KB, accepted at most 2 MB), size, made time | wanted, running, made, failed; deleted with the plan | Planner database | data-owner |
| Form token | 256-bit random value in the form page | Nothing until submit; then its hash in the plan | issued, used | Farmer's page | data-owner |
| Table version | Table name, version, fingerprint | The values (houses, house parts' overall sizes in the linked house-parts table, ADR-003 (9), places, feed, water, ventilation, brooding, timings, equipment, materials with overall part sizes, prices, performance, the flock cycle per type and case, the ready-to-lay lag, rent and lease, money rules inputs) | unapproved, approved, later re-checked | Files with the code | product-owner |
| Source record | Table version | Per value: source id, confidence, full page or excerpt, seller or not, month last checked, feed bag size; the sources set aside for density, warmth and air; komy's written reason for a seller-only or excerpt-only value of those three; borrowed-from-layers marks for kienyeji | filed | Files with the code | product-owner |
| Approval record | Table version fingerprint | komy's dated approval naming the fingerprint; later checker re-check references (LC-1, LC-2) | filed | Files with the code | product-owner |
| Wording list | Fingerprint | Every fixed farmer-facing line other than the translator and lawyer texts, both languages, with komy's approval | unapproved, approved | Files with the code | product-owner |
| Word and phrase lists | File and fingerprint | Medicine, vaccine product, dose, diagnosis, structural, siting-distance, warmth-method terms; promise and payback phrases outside slots | filed | Files with the code | risk-owner |
| Status record (DEC-038) | Single record | Company; RISK-017 acceptance reference; lawyer's written view reference; komy's rule (1 month after the start); keeping terms, accepted terms and exception references; the lawyer's finding and date | as recorded | Files with the code | data-owner |
| Launch time and first real sending time | Single row in each database | The moment production first served the planner with the switch on; the moment it first admitted an OpenAI request under *allowed* | empty, set (never overwritten) | Written by production into the platform database and the planner database's launch record; copied into the status record by the next release; the earliest held value counts (ADR-014, ADR-021) | data-owner |
| Picture call lease | Slot number 1 to 3 | Holder (worker start id, loop generation), start time | free, held, expired after 5 minutes | Platform database | building team |
| Daily counter row | EAT date | Outcome counts, turned-away reasons, invalid inputs, step 2 plans, reports, picture counts by outcome | open for the day | Platform database | sponsor |
| Month row | EAT month | Claude recorded KES; picture recorded KES and budget; picture budget passes (amount, time, Q-216); the lock | open, closed | Platform database | sponsor |
| Ledger entry | Random reference | Pot (Claude or picture), kind (hold or set-aside), amount (Claude in dollars, picture in KES), drawn, dates; for a set-aside, its release time (first step 1 start + 7 days, or pause end + 7 days for a held result), or kept (no release time), or held until resume | open (with a release time, kept, or held until resume), released, deleted within about an hour | Platform database | sponsor |
| Cost entry | Internal id | Pot, EAT date, kind, model, usage, dollars, rate, KES; no plan reference, no time of day | settled | Platform database | sponsor |
| Money settings | Fingerprint | Claude model, prices, step limits; picture model alias and SPIKE-012 version, `complexity`, size, quality, price, picture hold in KES and per-plan picture limit in KES (3 holds at most the limit; Q-219, Q-220) | current, past | Platform database | sponsor |
| Exchange rate, harm pause, finding, arrangement | as in v009 | Rate by date; pause states; finding with table versions; Anthropic arrangement | as in v009 | Platform database | sponsor, risk-owner, data-owner |
| Per-address day counter | Address, memory only | Shown and running starts today | forgotten at day end | Web-process memory | data-owner |
| Anthropic's copy | none on our side | Requests and replies | outside the platform | Anthropic | data-owner (LP-P7) |
| OpenAI's copy | none on our side | Picture requests and pictures | outside the platform | OpenAI | data-owner (LP-P8) |

Relationships: each result links to the table and list versions it used;
each picture belongs to one plan and is deleted with it; a finding links to
table versions, never to a plan; the only platform rows that point at a
plan are its open ledger entries, by random references the plan holds. No
plan refers to an account, party, session or address (FR-013).

## Classification, purpose and access
| Concept | Classification | Purpose | Access |
| --- | --- | --- | --- |
| Plan and its pictures | Personal data under the protective reading (Q-036): land size, exact budget, bird numbers and county with the link may point to one person | Let the farmer return, confirm and keep his plan | The token holder, through the planner service only; the sweep; the picture job for its own pictures; komy only through a link a farmer sends |
| Token, plan link | Secret | Return access | The farmer and whoever he forwards it to; hash only stored |
| Picture key | Secret, narrower (one picture) | Let the plan page show the picture | Only pages behind the token show it; hash stored |
| Request to Claude | Personal data leaving Kenya under the recorded exception | Write the explanations | Claude client; allowed fields only (FR-007) |
| Request to OpenAI | Personal data leaving Kenya under the accepted risk until the deadline, then under the exception | Make the pictures | Picture client; allowed fields only (FR-024) |
| Tables, records, lists, status record | Internal, not personal | Every number; the gate | Building team files; komy approves |
| Reviewed word lists (allow-list, time words, ordinal phrases, trigger and laying-end words with short forms, safe phrases; v035) | Internal, not personal: words only, with komy's approval reference per entry | What Claude's text may hold outside a slot, and which timings are withheld (ADR-004 (3b)) | Building team files each entry only with komy's approval reference; the build refuses any other; kept with the release as long as it is live, every version in the repository history; never holds reply text |
| Counters, month rows, ledger, cost entries, rate, pause, finding, launch and first-sending times, call leases | Internal, not personal | Measures, pots, alerts, launch | komy's planner page; jobs |
| Per-address counter | Personal data in memory | Daily per-address limit | Web memory only |

## Retention, residency and deletion
| Place | What sits there | Limit and how it is met | Residency | Proof |
| --- | --- | --- | --- | --- |
| Planner database | Plans and pictures; the launch record (two times, no farmer data, kept while the database lives) | Hourly sweep deletes 30 days after the last visit, in every switch state; "Delete my plan now" at once; a first plan whose attempt stopped is deleted when cleared; never later than 31 days | Kenya | VER-006, VER-019, VER-218 |
| Planner database backups, archive, snapshots | Nothing (DEC-003) | Off; `archive_mode` checked at startup | Kenya | VER-019, VER-204, SPIKE-006 |
| Platform database, live | Counters, month rows, ledger, cost entries, rate, settings, pause, finding, arrangement, launch and first-sending times, call leases | Open ledger entries live as long as their plan plus the 2-hour tidy-up, and an unconfirmed plan's set-asides no longer than 1 hour past their release time; released entries deleted at the next hourly run; other planner records kept 3 years then deleted by the daily job (Q-083 a, as approved for design v005) | Kenya | VER-019, VER-206 |
| Platform backups (30 days) | Copies of those rows | Unchanged; no answer, text, link, key or picture | Kenya | VER-019 |
| Logs | No token, picture key, answer, text or picture; visitor addresses at most 7 days | Journal 5 days; redaction filter; picture and plan addresses answer 200; the front door's default log excludes its error and handler lines, so a stopped web process leaves no request in it (ADR-005, T-084); the picture client logs class, status and code only | Kenya | VER-201 |
| Phone cache | A picture the farmer viewed | Private caching up to 7 days; on the farmer's own device, not a platform copy | the farmer's phone | VER-218 |
| Anthropic | Requests and replies | As "Anthropic's copy" (30 days standard; flagged up to 2 years; legal holds) | Outside Kenya | LP-P7, VER-020 |
| Anthropic test workspace (VER-039, DEC-042) | Requests and replies built only from the made-up VER-002 and VER-005 fixtures; no farmer data | Anthropic's standard keeping (30 days); outside the platform's promise, harmless because nothing in it is real; the test key deleted after each run, its removal recorded | Outside Kenya | VER-205, VER-039 |
| OpenAI | Picture requests and pictures | Outside the 31-day promise; published terms (SRC-065, low confidence): up to 30 days for abuse monitoring, longer if the law requires; zero retention only with OpenAI's approval; the notice says "not yet known" until komy records the terms | Outside Kenya (United States by default) | LP-P8, VER-020, VER-217 |

Deletion is proven by the sweep's run rows, the moved-clock tests (VER-006,
VER-218) and VER-019's inspection and search of test-copy backups and logs.

## Lineage and quality
- Inputs are fixed choices and typed numbers; feet convert to metres at
  exactly 0.3048 before any rule; shown sizes return to the farmer's unit.
- Every number shown comes from the engine or the money count over approved
  table versions; each plan stores the versions and fingerprints used, so
  any figure can be recomputed and traced to a source record (BR-002,
  FR-017).
- The money count (ADR-017) is the only source of money figures; the
  requirements' worked examples (dip, ready-to-lay gap, setup-dipped
  check, setup, no-payback, late-payback, loss, mixed, comparison,
  kienyeji) are build tests with their month-by-month tables (VER-214).
- Table quality rules at build and approval: every answer choice has a row
  per type, including each "not sure"; every value has a source record;
  every house width a type can get has a house-parts row for each item of
  the fixed list, and no other item is accepted (ADR-003 (9)); for
  each type and flock start, the case-order test holds across bird numbers
  from 20 to 5,000 (VER-215); a price older than 6 months fails the launch
  check (LP-P9) and is flagged on plans after launch.
- Claude's text is accepted only if every number is a filled slot from the
  plan's slot list (step numbers are written by the layout, outside
  Claude's text), apart from the reviewed allow-list of expressions
  stating no amount ("mara moja"), ordinal phrases and step openers komy
  approved, and ordinal timings next to a time word he approved in a
  sentence with no trigger or laying-end word and no money slot while all
  four trigger groups of that language hold an approved word; and no
  listed term or phrase appears (ADR-004, ADR-023; v035 FR-003). Such a
  timing is never compared with the tables: its quality rests on the
  instructions, which ask for no ordinals (DEC-045 Option A), and VER-039's count, not on lineage to a table
  (RISK-003).
- List quality rules at build: every entry carries komy's approval
  reference; the time-word, ordinal-phrase and trigger lists ship empty;
  no allow-list entry holds an ordinal; each file's fingerprint is pinned
  and any change reruns the NFR-006 set (ADR-004 (3b)).
- Pictures are not checked for content (Q-117, Q-127); their bytes are
  checked for format and size (TB-11).
- Reconciliation: monthly, komy compares each pot's recorded cost with its
  bill (Anthropic, OpenAI); hourly, the tidy-up reconciles open set-asides
  of both pots with live plans. Counts reconcile with nothing else on
  purpose.

## Backup, restore and recovery
- **Planner database: no backup by design (DEC-003).** RPO: all live plans
  and pictures may be lost (RISK-014). RTO: recreated empty by komy the same
  day from his tablet, guided (Q-082, H-CONSOLE, VER-213). Meanwhile the
  planner shows the busy message; the rest of the platform is unaffected.
- **Platform database: unchanged** 30-day point-in-time recovery (RPO 1
  hour, RTO 12 hours, SRC-055) covering counters, both pots, the ledger,
  rate, pause, finding, arrangement and the launch and first-sending
  times. A restore never brings back a plan or a picture, so the last
  visit cannot be reset, and it cannot move the launch time later: the
  planner database's launch record and, after the first release after
  launch, the status record still hold it, and production copies the
  earliest back (ADR-014).
- **After a platform restore:** the seven runbook steps in 04 "Rollback"
  (switch kept off; set-asides of both pots reconciled with the release
  facts each plan row holds, so a restore never releases a kept set-aside
  or revives an expired one; running attempts cleared; missing cost entered in full from both providers' usage pages;
  same-day count set to 60; komy re-records reports, findings and rate;
  launch and first-sending times checked against komy's launch record
  after production copies them back; switch on).
- **Planner database lost:** the tidy-up releases no set-aside while it
  cannot be reached; after recreation the lost plans' set-asides of both
  pots go within about 3 hours.
- **Tables, records, lists, status record:** in the code history and every
  release image; recovery is a redeploy.
- **Restore drill:** the platform's LP-11 drill confirms the restored
  database holds no plan, picture or link (VER-019).

## Migration and reconciliation
No real data moves. The release that brings the new form deletes every plan
on test copies (made-up data, plus strangers' answers on the hosted test
copy under the accepted exposure), because their answers have the old shape
(layers only, bands); their links then show "expired". New platform tables
and columns arrive by additive migrations; the picture table is added to
the planner database by its migration. The v009 refusal machinery's
platform tables (the limits-check status and its counts) are emptied and
dropped by a migration named in the packet that retires them (ADR-018);
they hold no farmer data. Reconciliation: as "Lineage and quality".
Irreversible steps: dropping the planner database (accepted outcome);
dropping the retired tables (they hold only counts and check results).

## Database selection
Access patterns: plans and pictures written a few times per step, read by
token hash or picture-key hash (one indexed lookup), picture bytes read
whole, deleted in bulk by age; at most about 1,800 live plans and 5,400
pictures; strong consistency per row; must keep no copy beyond the live
data and sit in Kenya. Money and counts need a transactional row lock and
must survive a lost plan store.

| Criterion | Separate PostgreSQL 16 server, no backup, pictures as rows (chosen) | Pictures as files on the server's disk beside the plan database (alternative) | Pictures in an object store (alternative) |
| --- | --- | --- | --- |
| Requirements fit | One deletion removes plan and pictures in one transaction; one no-backup proof (DEC-003) | Needs its own deletion and its own no-backup and no-snapshot proof | A new outside component; its keeping and residency need their own proof and maybe an exception |
| Access patterns | Fits (about 2 GB at the worst) | Fits | Fits |
| Organizational capability | Same engine | Familiar, but new rules | New skill and account |
| Operability | One server already planned | Volume settings per host | New service, new keys |
| Support horizon | Long | Long | Long |
| Lock-in | None | None | Provider |
| Cost | Included | None | Small |
| Exit path | Moving pictures out later: a one-off copy of at most 31 days, exit cost about a day | n/a | n/a |

Chosen: pictures as rows in the planner database (governing DEC-032 and
DEC-003). Money, counts and the status times stay in the platform database
(DEC-017, DEC-038). Migration cost if wrong: a one-off copy of live plans
and pictures, or letting them expire while a new store fills.

## Threat analysis
Assets: plans and pictures (personal data), plan links and picture keys,
both pots (komy's money), the Anthropic and OpenAI keys, the integrity of
plan numbers (safety and money), the honesty of the notice, platform
availability.

| Crossing | Threat | Control |
| --- | --- | --- |
| TB-0 | Forged forwarded address | Trusted front door only, rightmost entry (ADR-013) |
| TB-1 | Tampered fields, huge numbers, markup | Server-side checks; numbers parsed as decimals within a storage bound that is never a refusal reason below 10^12; no free text; nothing typed is echoed in a refusal; output escaped |
| TB-1 | Scripts burning both pots | Overall 60 exact; per-address 5; set-asides keep waiting farmers' step 2 and pictures paid for 7 days; unconfirmed set-asides released 7 days after the start whatever the visits; backstops at both providers |
| TB-1 | Inputs crafted to blow up the count (5,000 birds of each type, tiny land) | The count is linear in months and types (36 months x 3 cases x 3 types); bounded bird numbers; the land layout is bounded by the number of houses |
| TB-2 | Guessing links | 256-bit token, hash at rest, uniform 200 |
| TB-2p | Guessing picture keys; a key leaked by a shared screenshot of the address | 128-bit keys, hash at rest, always 200 with a placeholder for unknown keys; a key shows one picture, not the plan; deleted with the plan |
| TB-2 and TB-2p | Links or keys in logs | Always-200 answers, redaction filter extended to picture paths, no outside resources, same-origin referrer policy |
| TB-3 | Plan joined to a signed-in identity | Planner never reads the session (VER-022) |
| TB-4 | Forged request rides komy's session (false finding, wrong rate) | Platform form protection and komy check (VER-209) |
| TB-5 | Identifying data to Anthropic | Request builder (VER-007) |
| TB-6 | Claude's text with a wrong number, a promise or a payback claim | Slots only; number reader; promise and payback phrase lists outside slots; NFR-006 |
| TB-6 | Claude's text with an unchecked ordinal timing (v035): a wrong sale or laying timing next to an approved time word, or a health, money or laying-end timing in unlisted words | Only approved time words let a timing through; amount, unclear, trigger, laying-end and money-slot timings withheld; four-group gate per language; instructions ask for no ordinals (DEC-045 Option A, decided 2026-12-18); count and share markers a fixed, add-only set (Q-211); trigger words of both languages read in every sentence (Q-212); VER-039 counts shown timings against the tables and marks missed triggers; residual RISK-003, accepted with Q-208 |
| TB-9 | A list entry filed without komy's word (a time word or ordinal phrase that lets text through, or a trigger struck so a gate opens wrongly) | Per-entry approval reference refused by the build if missing; fingerprint per file; NFR-006 rerun on any change; the gate read at every check, so a struck last entry closes it (Q-210); list changes only by release |
| TB-10 | Extra data to OpenAI (budget, link, address, other answers, Claude's text) | Picture request built from a fixed list of plan fields (VER-036); no `user` field; worker only, so no browser address |
| TB-10 | OpenAI key stolen | Key only in production; image-only rights; project usage limit; komy can revoke |
| TB-5 | The VER-039 test key leaks into a building-team transcript, log or report (DEC-042) | Separate test workspace with a spend limit of about USD 20; the key given as a hidden setting on a closed copy only, never through chat or a file; the run's output and report hold no key; komy deletes it after each run, at once on any sign of a leak; no farmer data can be reached with it (RISK-208, VER-205) |
| TB-11 | Picture bytes that are not an image, or are huge, served as HTML | Format magic and size checked; served with the stored image type and `nosniff`; never inline HTML |
| TB-11 | Picture carries offensive or misleading content or text | OpenAI's own moderation; the illustration-only line; our drawing is the one to build from; residual RISK-221 |
| TB-9 | A table version reaches production without komy's approval; a table changed by a stolen back-office login | Startup refuses unapproved fingerprints (ADR-003); tables are not editable in the back office (DEC-037) |
| TB-9 | Status record edited to keep pictures going past the deadline | The record changes only by release; the gate never allows a deadline later than 3 months after the start; the start is the earliest launch time held in either database or the record, so a later value typed into the record cannot move it, and startup refuses a mismatch; VER-217; komy's approval of the release |
| TB-9 | A restore or re-switch that resets the launch time to later | Production never writes a launch time while any copy exists; the planner database copy cannot be rolled back (ADR-014, VER-217 (6)) |
| TB-9 | A release that switches the stand-in on in production, or a setting that turns on the test seam | Startup refuses the stand-in switch; no setting can select the test seam, which only the test runner can replace in its own process, and startup checks the real gate provider (ADR-014, ADR-021 (9)) |
| TB-9 | A wording release that changes a rule (for example the payback or dip line) rather than its final words | The build holds the requirements' expected lines for every fixture (VER-214), so such an entry fails the build before komy approves it (ADR-023 (6)) |
| TB-7 | Insider reads plans or pictures | A-003 (validated) |
| TB-8 | Host snapshots copy plans and pictures | Host settings, `archive_mode` check, SPIKE-006 (RISK-202) |
| Repudiation | komy's actions disputed | Events with ids and counts |

## Abuse cases
| Abuse | Control |
| --- | --- |
| A script starts plans all day to empty the pots | Overall 60 exact; per-address 5; each unconfirmed set-aside is released 7 days after its plan's start, so any 7 days hold at most about 420 to 480 starts (KES 8,400 to 9,600), inside the KES 10,000 picture budget (DEC-041): the daily limit, not the picture pot, turns real farmers away on such days (RISK-006); once pictures were already made that month for about 24 plans (a script bunching its starts at the two ends of the 7-day window, 480 set-asides) to about 95 plans (steady starts, 420), the pot can pause new plans too, for at most about 7 days at a time, so at about the target volume a script timing its starts can briefly pause new plans (RISK-020, design-012 F-070); both need komy's acceptance again; komy's page shows the open set-asides, the next release time and warns when a pot paused new plans on 3 of the last 7 days; komy may raise the budget or switch the planner off for a day; farmers who confirm within 7 days keep their step 2 and pictures |
| A script keeps "opening" its unconfirmed plans to hold their money (design-011 F-063) | Visits never move the release time, which sits on the ledger entry from the start (ADR-007 (2)); the money goes 7 days after the start whatever the visits |
| A script presses Confirm on all its waiting plans during a harm pause, then never comes back | The press counts (Q-171), so their set-asides are kept past day 7; after the resume each kept step 2 is made at the farmer's next counted visit, so a visit always draws on kept money and cannot keep it alive, but set-asides of plans never revisited after the resume stay kept until the plans are deleted, 30 days after their last counted visit, which is at most about a month after the pause ends (visits during the pause are counted but make no step 2). If komy's finding, in this or a later harm pause, names a version such a plan's step 1 used while its step 2 has not been made, its confirmation is withdrawn and its money is released 7 days after the pause ends unless the farmer confirms the remade step 1 (Q-174). At most the plans started in the 7 days before the pause (about 420 at the full limit, up to about 480 if bunched: KES 8,400 to 9,600 of the KES 10,000 picture budget), so the picture pot may stay mostly held for up to about a month after the pause ends, leaving KES 400 to 1,600 (about 20 to 80 starts) less that month's pictures made (RISK-226); komy's page shows kept set-asides not yet drawn on |
| Confirming late to grab money freed by others | Each late press makes one room check under the month-row lock; a failing press writes nothing; no press can pass either pot's limit |
| Confirming every scripted plan to spend picture money | Pictures are held from the set-aside taken at step 1 (the per-plan limit, KES 20 at present), retries beyond it only from the month's free room within the budget (Q-222); bounded by the 60 a day |
| Pressing "Show pictures" or "Open my plan" repeatedly to make picture retries | One retry per missing picture per counted visit, within the plan's set-aside rest or, once the rest is released under the one rule, the month's free room (Q-222); never during a pause, a stop or while the month is over its budget |
| Remakes to get new pictures | New pictures only when house details changed and the picture pot has room |
| Rotating addresses | The overall limit still holds (RISK-204) |
| Typing huge land or money to stress the engine | Bounded computation; honest "fits" answer; no refusal |
| Enumerating links or picture keys | Long random secrets; uniform answers; no listing |
| Using the planner as a free writing or picture service | No free text; inputs are fixed choices and numbers; pictures follow fixed instructions |
| Fake harm reports | Only komy records them, after judging |
| Social engineering komy to read a plan | Only a link a farmer sends; no edit; no copy |
| Printing a plan or a picture as a certified design | Warning, structure note, county note on the drawing and the print layout; the illustration-only line under every picture |
| A lender shown only the money section | The money warning and, for a far-too-small plan, the money line at the top of the money section (RISK-019) |

## Privacy
- **Personal data:** the answers with the link (now including the exact
  budget and bird numbers), the pictures derived from them, and the
  visitor's address in memory and error output. No name, phone, exact
  location, account or session id.
- **Purpose and minimisation:** kept only to let the farmer return and
  confirm; Claude gets the allowed fields and table numbers (FR-007);
  OpenAI gets only bird types and numbers (and so the number of
  houses), part names and county, no house sizes (FR-024 as a ceiling,
  Q-193 Ruling B), never the budget, link, address, other answers, money
  or Claude's text; the link and picture keys are stored as hashes; counts
  hold numbers only; a refused submit stores nothing but one count.
- **Lawful basis and notice:** the approved notice before submit (FR-011),
  with the Anthropic sentence for the recorded arrangement and the
  picture-company line from the status record ("we do not yet know how
  long it keeps what it receives" until komy records the terms, then the
  approved keeping line, translated and lawyer-checked).
- **Rights:** the plan page shows what is kept, pictures included, and
  "Delete my plan now" (DEC-014); deletion cannot reach Anthropic's or
  OpenAI's copies, which the rights section says.
- **Transfers:** Anthropic under the written exception (DEC-010) and
  accepted terms (LP-P7); OpenAI under komy's accepted RISK-017 until the
  deadline (DEC-036: 1 month after launch), then only with the three steps,
  the exception counting only with the lawyer's written finding that it is
  adequate (Q-159). The lawyer's view is recorded before any real sending,
  whatever it says (Q-152).
- **Human specialist:** the Kenyan lawyer (LP-P4, LP-P7, LP-P8) is
  required; the design recommends the lawyer also reads this section, the
  status record's states and OpenAI's terms when checking the exception.

## Compliance
The data handling policy lists no compliance framework (`Compliance-
frameworks: none`). What applies from the requirements: Kenyan data
protection through the lawyer's checks (LP-P4, including ODPC registration
and a DPIA; LP-P7 for Anthropic; LP-P8 and the exception for OpenAI); the
platform's Kenya-only component check kept honest (DEC-010, DEC-038); the
project policy (made-up data outside production) met by both stand-ins on
every test copy. RISK-017 records the knowing choice to send to OpenAI
before its exception exists and possibly against legal advice; the design
adds no legal judgement of its own.

## Failure modes
| Failure mode | Detection | Impact | Recovery | Who is told |
| --- | --- | --- | --- | --- |
| Anthropic outage | Short-failure share | Busy message | Automatic | komy, alert (b) |
| Lasting Anthropic refusal | First refusal | Busy for every plan | komy acts in the Console | komy, alert (c) |
| Check withholds most texts | Withheld share | Busy | Fix lists or prompt; NFR-006 rerun | komy, alert (a) |
| A reviewed list wrong: an entry without approval, a time word that lets wrong timings through, or the four-group gate open on an empty group | Build refusal (missing approval reference); NFR-006 empty-group and line-break texts; VER-039 shown-timing count; a harm report | Unchecked timings shown to farmers (RISK-003) | Strike or fix the entry by release, NFR-006 rerun; a harm pause under FR-014 when farmers were harmed | Build; komy |
| OpenAI outage | Picture not-made counts | Step 2 without pictures, failed-picture line | Retries at counted visits | komy's page |
| Lasting OpenAI refusal (key, billing, limit) | First refusal | No pictures | komy acts in OpenAI's console | komy, alert at once |
| Picture loop dead | Job entry finds it not alive | Pictures wait up to a minute | Job entry restarts the loop within a minute | none needed |
| Picture loop hung or worker down | Loop heartbeat, written by the loop thread at every wake and never delayed by a call (2 minutes: replacement loop; 10 minutes: alert); sweep heartbeat | Pictures "being made", then failed | A replacement loop generation after 2 minutes, while calls already running finish and are stored if within 5 minutes; if that fails too, komy restarts the worker, same day (RISK-213); call leases expire after 5 minutes and are freed on worker start | komy, alert after 10 minutes |
| Picture pot full of unconfirmed set-asides plus that month's pictures (needs a script at the full daily limit and pictures already made for about 24 plans, starts bunched at the window's ends, to about 95 plans, steady starts; unconfirmed starts alone cannot fill the KES 10,000 budget) | Admission; komy's page (open set-asides by kind, next release time, pause days) | All new plans pause, text included, with the shared pause message, for at most about 7 days from the oldest open unconfirmed set-aside; it can start again as room comes back under misuse | The 7-day releases themselves; komy raising the budget or lowering the per-plan limit by a release (sponsor, DEC-041); switching the planner off for a day during a clear attack | komy's page warning under KES 1,000 free and at 3 pause days in 7 |
| Pot held by set-asides kept during a harm pause and never drawn on | komy's page (kept set-asides not yet drawn on) | New plans may pause for up to about a month after the pause ends (RISK-226) | A counted visit after the resume makes the plan's step 2; plans never revisited are deleted 30 days after their last counted visit, at most about a month after the pause ends; kept plans whose step 1 the finding named are released 7 days after the pause ends unless reconfirmed (Q-174); komy raising the budget by a release | komy's page |
| Hourly sweep stops | Sweep heartbeat | Due set-asides are still released by the next locked step of any request; komy's page release times stay true | Restart, same day | komy, heartbeat after 3 hours |
| Picture pot full of recorded cost | Admission | All new plans pause, text included | Month change, or komy raises the budget by a release | komy's page warning |
| OpenAI key cleared in production (komy stopping pictures) | Gate *no key* | No pictures; new plans set aside nothing; the fixed line; never the stand-in | komy sets the key again; plans holding set-asides get missing pictures at counted visits | komy's page shows the gate state |
| Launch time missing from every copy (platform restored to before launch and planner database lost, before the status-record release) | Startup and komy's page | Production would take a new, later launch time | Runbook keeps the switch off and tells the lead; RISK-222 | komy, the lead |
| Status record launch time mistyped or not in whole seconds UTC | Startup refusal, named on komy's page | Planner closed (deletion keeps running) | Corrected release copying the value from komy's page, same day (ADR-014) | komy; building team |
| Picture admission refused by the gate, a harm pause or the month over its budget | Picture state "failed" with reason | That plan's step 2 shows the fixed line at once | Retried at a counted visit once the gate allows or after the resume; "over budget" made automatically once back within the budget (Q-217) | komy's page counts |
| Rate rise leaving the KES picture hold below its dollar figure, or pictures costing more than their hold (pass 036, design-033 F-092) | Rate warning on komy's page and alert "picture hold below cost at this rate"; alerts "picture cost above most-cost" and "picture budget passed" | Excess taken from rests then free room; a short rest released and the picture retried from free room (Q-222); while over the budget no picture starts, made automatically once back within it (Q-216, Q-217) | komy confirms the hold and the per-plan limit again after a SPIKE-012 rerun if needed (Q-219, Q-220), by a money-settings change (flow 17) | komy, alerts; komy's page counts |
| Status record deadline reached without the three steps | Gate | Pictures stop on every copy; new plans set aside nothing | komy records the steps; the lawyer's finding | komy, 7 days before and at the stop |
| Money count error | Fixtures in the build; komy's spot checks | Every plan's money figures wrong | Fix and release; plans keep the figures they showed until remade only under a harm pause | Build; komy |
| Case order fails for a plan | Run-time check | That plan shows the no-figure line in place of the payback line | Table fix under DEC-037 | komy, alert |
| Table gap for an answer combination | Run-time | Neutral "not planned" message | Table fix | komy, alert |
| Price refresh late | Oldest-month reminder | Prices flagged after 6 months | Refresh release | komy, reminder 30 days before |
| Planner database lost | Errors | Plans and pictures lost | Recreate empty, same day | komy |
| Deletion sweep stops | Heartbeat | Plans could pass 31 days after about 23 hours | Restart, same day | komy |
| Platform database restored | Runbook | Records behind reality | Seven planner steps | komy, guided |
| Harm report | Recorded by komy | New plans, step 2, pictures pause | Finding, table release, resume | komy |
| Unapproved table version or malformed status record in production | Startup | Planner closed | Approve or fix, release | Building team; komy |
| Host snapshot of the planner database | VER-019 | Copies may outlive 31 days | Turn off and delete | komy as data-owner |
| Alert mail server silent (pass 039) | The send gives up after 10 silent seconds (ADR-025); error logged as today | That alert's email and text message are not sent; the farmer's page and the job are as without the alert | Planner request-path alerts are sent again at the first occurrence after a 15-minute hold in that web worker, with one send of a kind at a time in it (per worker, so at most twice per kind site-wide with 2 workers; pass 041), so repeated submits do not each wait (ADR-025 (2a)); a job's alert at its next run (RISK-229) | komy, by the next alert or the job heartbeat |
| Claude key, model or front-door setting missing in production (pass 039) | Startup | Planner closed; the rest of the platform and deletion run | Set the value, restart the web process (ADR-014; RISK-230) | komy's page names the refusal |

## Requirement risks after design
Each stays owned by the risk-owner (komy); the design adds treatments and
accepts nothing. Pass 039 (Q-228) adds two design-stage risks, RISK-229
and RISK-230, both `Residual: yes`, for komy's decision; no existing
risk's wording changes, so earlier acceptances stand. Rows whose wording changed in pass 012 (requirements v026
and review design-011): RISK-006 and RISK-020 (their requirement
statements changed in v026, so komy's earlier acceptance does not carry
over, v026 "Approval preconditions" point 5; F-063). Design-stage risks
whose wording changed in pass 012: RISK-216 (F-067) and RISK-222 (F-068);
RISK-226 is new; RISK-225 is retired (its cause, set-asides held until
deletion, is gone in v026). Rows and nodes changed in pass 011 and not
yet accepted keep that need: RISK-016, RISK-017, RISK-203. Pass 013
(review design-012): the RISK-020 row's threshold is now a range (F-070),
and RISK-226 is reworded for Q-174 and the corrected bound (F-069).
Pass 019 (design-018 F-073, Q-192): the RISK-001 row's treatment and
"What remains" now name the dashed, not-to-scale drawing of a part with
no source; the requirement node RISK-001 is unchanged, but because the
design treatment and the remaining exposure changed, the row is marked
for komy's re-acceptance as risk-owner.
Pass 016 (requirements v029, DEC-042): the RISK-012 row cites VER-039 as
a pre-launch measurement (its requirement node is unchanged, so komy's
acceptance of it stands); the design-stage node RISK-208's treatment
changed for the VER-039 run, so it needs komy's acceptance again.
Pass 021 (DEC-044): the RISK-001 and RISK-018 rows' treatment and "What
remains" changed (the restyled drawing; the big first picture and its
band), so both rows are marked for komy's re-acceptance as risk-owner;
RISK-227 is new; pass 022 rewrote it for komy's Q-193 answer (Ruling
B), so it is accepted in that wording.
Pass 025 (requirements v035): komy accepted the requirement nodes RISK-003
and RISK-012 in their v035 wording on 2026-12-18; their design rows'
treatment and "What remains" changed (the reviewed lists, the gate, the
safe-phrase exception, VER-039's new report, DEC-045 Option A, Q-211 and
Q-212, all decided or answered by komy on 2026-12-18), so both rows need
komy's acceptance as risk-owner with the design: RISK-012 in its pass-025
wording as extended in passes 030 and 031 (the whole-reply and
number-in-letters refusals, the "I" after a time word with no comma) and
RISK-003 in its pass-031 wording, whose "What remains"
adds the word-in-between leak (review design-026 observation) and the
remaining narrow number-in-letters forms (design-028 F-083). No design-stage
node is added or changed.

| Risk | Design treatment added | What remains | Residual | Acceptance owner |
| --- | --- | --- | --- | --- |
| RISK-001 unsafe structure | Drawing code has no input for a structural size; structure note on every page, drawing and print; a house part whose size has no source is drawn dashed with no size and labelled "not to scale" (ADR-011 (3a), Q-192); the restyled drawing shows timber only at corners, door, eave and ridge, textures at a fixed size with "Textures show the material only, not sizes or counts", and the tank and feed bags as fixed-size symbols with "Symbol only, not to scale" (ADR-011 (8), pass 021); post spacing read from the AI picture: RISK-227 | A farmer may build without a fundi; a farmer or fundi may still read a size off a dashed, not-to-scale part, a texture or a symbol | yes | risk-owner |
| RISK-002 tables wrong | Source record per value; approval by fingerprint enforced at startup; case-order test; versions stored per plan; harm pause, findings, notices, remakes | The published source itself may be wrong; no checker until LC-1, LC-2 | yes | risk-owner |
| RISK-003 AI writes numbers or advice | The planner writes every number; Claude writes slots only, except the ordinal timings and phrases komy lists (v035); phrase lists for promises and payback claims, the safe-phrase exception for the promise search only (ADR-004 (4)); ordinal timings let through only next to an approved time word and withheld for amounts, unclear sense, trigger or laying-end words and money slots, with the four-group gate (ADR-004 (3)); every list entry only with komy's approval reference; the instructions ask for no ordinals (DEC-045 Option A, decided by komy 2026-12-18), so a shown timing is a Claude slip; count and share markers a fixed, add-only refusing set (Q-211); trigger words of both languages read in every sentence (Q-212); VER-039 counts shown ordinal timings against the tables and marks missed health, money or laying-end words (pass 025) | Unforeseen phrasing of unsafe advice; an ordinal timing that Claude writes despite its instructions next to an approved time word, which the tables did not give, shown unchecked by komy's choice (Q-184); health, money or laying-end timings in words or forms not on the list, or cut off by an unapproved short form, which also carry RISK-007's and RISK-016's residual (Q-208, Q-209); a "how often" or count ordinal with a word or a slot between its count word and the ordinal ("for a further second week", "every single second day", "every [slot] second week"), which the closeness rule does not mark (ADR-004 (3.3) (b), Q-199, Q-211), so it is shown as a timing when its sentence holds no trigger word or money slot; like every shown timing it needs a Claude slip against its instructions and is listed by VER-039; and, not caught by the number rule, Roman numerals in a non-standard form ("IIII", "VV"), a lower-case word on the short exception list used as a numeral ("vi", "xl", "mm"), a single "L", "C", "D" or "M" used as a number, a single "I", "V" or "X" after a word not on the fixed time and count list, or separated from a listed word by a comma, other punctuation or a line break ("week, V"), and number words run together with a joining word ("fiveandtwenty", "miananusu"); misspelled listed words ("vacinate") are unlisted forms under Q-208 (ADR-004 (3.0), pass 030; run-together number words and standard Roman numerals are otherwise refused, design-028 F-083) | yes | risk-owner |
| RISK-004 warnings may not protect | Fixed texts on every page, drawing, picture block and print | Legal effect | yes | risk-owner |
| RISK-005 link reaches someone else | Light page; confirm on delete; picture keys show one picture only | A link holder sees, keeps alive or deletes the plan | yes | risk-owner |
| RISK-006 cap used by misuse | Limits; set-asides with a release time on each ledger entry, so revisits cannot keep them past 7 days; due set-asides released at every locked step and hourly; late confirmers checked at each press under the one lock; pause-days warning on komy's page; backstops | Address rotation within 60; real farmers turned away on a misuse day; a pause of up to about 7 days at a time that misuse can start again as room comes back; a late confirmer may have to press again; kept set-asides of plans confirmed during a harm pause and never revisited (RISK-226) | yes | risk-owner |
| RISK-007 medicine advice | Word lists; vaccination as a cost range only, laid out by the planner | Unforeseen phrasing | yes | risk-owner |
| RISK-008 wrong materials or counts | Every count a table output; materials label until LC-2 | Source values may be wrong | yes | risk-owner |
| RISK-009 data abroad (Claude) | Exception, notice, LP-P7, switch | Lawyer's view; ODPC and DPIA outcome | yes | risk-owner |
| RISK-010 platform copies past 31 days | No-backup planner database for plans and pictures; sweep; redaction | Host behaviour (RISK-202); error output (RISK-201) | yes | risk-owner |
| RISK-011 siting and approval | County note fixed; siting list | A farmer may not check | yes | risk-owner |
| RISK-012 silent blocking | Slots make the check simpler and stricter; counts and alerts; listed ordinal timings, ordinal phrases and step openers, the 15 allow-list entries and safe phrases let harmless text through (ADR-004 (3), (3a), (4)); before launch, VER-039 measures the share of real Claude replies for the made-up fixtures that the check refuses, with reasons split into the ordinal sub-reasons and the word next to each refused ordinal, so komy sees which entries would help (LP-P5; Q-187 with the risk-owner); NFR-006 rerun on any list change (pass 025) | The new lists start empty, so refusals fall only as far as komy approves entries; each approved short form, word part or broad trigger word adds refusals ("loss" in "weight loss", "-chanj" in "kuchanja kuni"), and unclear ordinals stay refused (Q-198); no pass mark (Q-203), an early indication from one reply per fixture, language and step, judged by komy (Q-187); with the instructions asking for no ordinals (DEC-045 Option A), ordinals Claude writes anyway are refused until komy lists the words next to them; Q-212's reading of both languages' trigger words in every sentence adds a few refusals in mixed-language replies; since passes 029 and 030 the whole reply is also refused when it holds any letter from another alphabet (a Greek, Cyrillic or Arabic letter), any invisible formatting character (a zero-width space, a soft hyphen, a direction mark, or the joiner inside many emoji, so an emoji built from several pictures refuses the reply), an all-capital acronym that is also a Roman numeral ("CV", "MD", "CD", "XL", "MM", "MIX"), a lower-case "iv", a list labelled "(i)" or "(ii)" (or a lettered list that reaches "i."), "step I", a first-person "I" written straight after a time or count word with no comma between ("Every week I check the drinkers"; with a comma, "Every few days, I would check", it is shown), the Swahili "sitasita" ("hesitate"), or a doubled number written as one word ("mbilimbili"); each is unlikely in a plain-words explanation, and VER-039 names the reason for each; a lasting problem in a short-failure form (RISK-205) | yes | risk-owner |
| RISK-013 unsafe warmth | Warmth only from tables; warmth-method list | Farmer's own choices | yes | risk-owner |
| RISK-014 restore limits | Plans and pictures only in the no-backup store; recreate same day | Lost plans and pictures; same day not assured (RISK-213) | yes | risk-owner |
| RISK-015 Anthropic keeps longer | Allowed fields; honest sentence; zero-retention application | Flagged items and legal holds | yes | risk-owner |
| RISK-016 money estimates acted on | One count read by every figure; all worked examples as tests; case-order test; restock line rules pinned; the money needed counts the birds or chicks bought, pinned by VER-214 (6); every label from the wording list | Low-confidence sources; a real bad year may be worse than the bad case | yes | risk-owner |
| RISK-017 picture company | Allowed fields only, with part names that reveal no other answer; worker-only calls; test copies never send; automatic stop at 1 month after launch (DEC-036, DEC-038), from a launch time that a restore or re-switch cannot move later; the gate refuses any deadline beyond 3 months | Up to 1 month of real details at OpenAI under its default 30-day keeping and legal holds, possibly against legal advice; copies already sent are not recalled | yes | risk-owner |
| RISK-018 building from a wrong picture | Illustration-only line under every picture; the big first picture also under a bold illustration-only band, directly above our drawing (pass 021, ADR-020 (5)); our drawing named as the one to build from and restyled bigger and bolder so it is not the plain choice beside the picture (ADR-011 (8)); labels tested by SPIKE-009 and SPIKE-012 | About 1 label in 13 points at the wrong part (SRC-066); invented text (RISK-221); a big photo-like picture of the farmer's own house, with birds, feeders and drinkers, is more tempting to build from than the drawing below it (DEC-044), and no person checks it before the farmer sees it | yes | risk-owner |
| RISK-019 far-too-small plans acted on | Top line first on every page; the two fixed lines; land outline on the drawing | A farmer who misreads | yes | risk-owner |
| RISK-020 picture pot stops new plans | Pot warning on komy's page; open set-asides by kind, the next release time and the pause-days warning on komy's page; no set-aside during a stop or with no key; the 7-day release on each ledger entry, released at every locked step and hourly, whatever the visits (design-011 F-063); the shared pause message names no end date; the budget passed only by the excess of pictures already running, recorded and alerted, then no picture starts until back within it and blocked pictures are made automatically (Q-216 (A), Q-217 (A)) | With the KES 10,000 budget (DEC-041) unconfirmed starts alone cannot fill it under the daily limit; it fills by cost at about 595 plans' pictures in a month (then paused to the month end), or by a script at the full limit once pictures were made that month for about 24 plans (starts bunched at the window's ends) to about 95 plans (steady starts), so at about the target volume a script timing its starts can briefly pause new plans (design-012 F-070), each such pause lasting at most about 7 days from its oldest open set-aside and able to start again as room comes back; worst picture month KES 10,000; a late confirmer may get no pictures; a pot held after a harm pause by kept set-asides never drawn on (RISK-226) | yes | risk-owner |

## RISK-201 - A plan link, picture key or answer reaches a log we keep
Owning-gate: 4
Links: BR-005, FR-006, FR-024
Verification: VER-019, VER-201
Statement: An error line, a security warning or a library's request log writes a plan-link address, a picture address with its key, or an answer into a log, so a copy sits outside the planner database (logs are kept 5 days, within 31, but BR-005 says logs never keep the link or answers).
Likelihood: medium
Impact: low
Treatment: reduce: plan-link and picture GET addresses always answer 200, also with the switch off; actions post the token in the body; the redaction filter covers planner tokens and picture keys on Django's request and security loggers in every switch state; the Claude and picture clients log only class, status and code; the front door's default log excludes `http.log.error` and `http.handlers`, so requests it cannot pass on while the web process is stopped leave no URI or address (ADR-005 "Front door", pass 038, T-084); SPIKE-005 is repeated with picture addresses and stopped-web requests and VER-201 searches the logs. Remaining after treatment: a later `caddy:2` release (the tag is not pinned) that logs requests under another name, or a production front door other than this Caddyfile, until VER-201's repeat or SPIKE-006 finds it
Acceptance-owner: risk-owner
Residual: yes

## RISK-202 - The production host copies the planner database without being asked
Owning-gate: 4
Links: BR-005, FR-006
Verification: VER-019, VER-204
Statement: The chosen host takes disk snapshots or backups by default, so copies of plans and pictures exist beyond 31 days and the notice's promise is untrue.
Likelihood: medium
Impact: medium
Treatment: reduce: the host setting is named at LP-1 and checked by SPIKE-006; the planner refuses to start with the recovery archive on; VER-019 inspects the host before launch; a host that cannot switch them off is not used for the planner database
Acceptance-owner: risk-owner
Residual: yes

## RISK-203 - Waiting for Claude slows or breaks the rest of the website
Owning-gate: 4
Links: NFR-002, CON-001, FR-002
Verification: VER-013, VER-202
Statement: Planner calls fill the web process's request slots or expose code that is not thread-safe, so other pages slow down; step 2's reply is longer than v009 assumed; a Confirm request now also waits up to 110 seconds after the press for its pictures (ADR-020 (5)), so planner slots are held longer and more farmers may see the busy message at busy times.
Likelihood: low
Impact: high
Treatment: reduce: at most 4 planner requests at once, counting Claude calls and Confirm requests waiting for pictures alike; 90-second Claude budget and a 110-second wait limit inside the 120-second timeout; pictures are made in the worker, never in a web request; SPIKE-004 passed; SPIKE-011 times step 2; VER-202 measures other pages while 4 Confirm requests wait; the switch or the thread setting can be reverted without a release
Acceptance-owner: risk-owner
Residual: yes

## RISK-204 - The per-address daily limit turns away real farmers who share an address, and lets one address past 5
Owning-gate: 4
Links: BR-006, FR-018, RISK-006
Verification: VER-203, VER-030, VER-207
Statement: Farmers behind one shared address may together reach 5 shown plans in a day; a script rotating addresses is not stopped by the per-address limit; with two web processes and restarts, one address may reach about 10 a day (Q-073).
Likelihood: medium
Impact: low
Treatment: reduce: trusted front-door address only; the overall 60 is exact; only shown starts count toward 5; running starts count until they end; counts shown to komy
Acceptance-owner: risk-owner
Residual: yes

## RISK-205 - A lasting problem at Anthropic arrives as a short-failure form, so komy is not alerted at once
Owning-gate: 4
Links: FR-012, RISK-012
Verification: VER-021
Statement: A lasting problem that Anthropic reports in a form from FR-012's short list raises only alert (b) at the end of a day's share.
Likelihood: low
Impact: medium
Treatment: reduce: classes decided by status, type and code; alert (b) as the second net; every listed and an unlisted form tested
Acceptance-owner: risk-owner
Residual: yes

## RISK-206 - The notice sentences about Anthropic or the picture company do not match what production uses
Owning-gate: 4
Links: FR-011, BR-007, BR-012
Verification: VER-020, VER-028, VER-204, VER-217
Statement: After a zero-retention grant, a Covered Model, a feature that keeps data longer, or OpenAI's keeping becoming known (or changing), the sentence shown to farmers is no longer true.
Likelihood: low
Impact: medium
Treatment: reduce: the Anthropic sentence follows the recorded arrangement and production refuses a mismatch; the picture-company line is chosen by the status record (unknown until the terms reference exists, then the approved keeping line), and production refuses a status record whose keeping-terms reference exists without an approved keeping line in the wording list; komy repeats LP-P7 and the LP-P8 records at every change
Acceptance-owner: risk-owner
Residual: yes

## RISK-207 - I-001 and I-002 edits to the same files undo each other
Owning-gate: 4
Links: CON-001, FR-001
Verification: VER-013, VER-211
Statement: The shared files both initiatives edit (front page, menu, style file, job list, settings, inventory check) are changed by both, and one change overwrites the other.
Likelihood: low
Impact: low
Treatment: reduce: ADR-015's rules, merged at the base; this rework adds lines only to the job list, the inventory check and the settings, each named in "Order of edits to shared files"; I-001's tests unchanged
Acceptance-owner: risk-owner
Residual: no

## RISK-208 - A real farmer's answers reach Anthropic or OpenAI from a test copy
Owning-gate: 4
Links: CON-004, BR-009, FR-026
Verification: VER-014, VER-205, VER-038
Statement: The hosted test copy is reachable by strangers who may type real answers (handoff v018); a configured Claude or picture key would send them abroad before the launch preconditions.
Likelihood: low
Impact: medium
Treatment: reduce: test copies hold neither key and use both stand-ins; spike keys exist only for spike runs with made-up fixtures on a spike copy and are removed afterwards; the VER-039 run (DEC-042 Option A) uses a separate test-workspace key that komy creates for each run and deletes afterwards, given as a hidden setting only to a closed test copy with no public address that holds only the made-up fixture files, never to the hosted test copy, so no stranger's answer can reach Anthropic through it; if that key leaks into a transcript, log or report, the most anyone can spend with it is the test workspace's limit of about USD 20 until komy deletes it, and no farmer data is exposed; the copy's settings are inspected after each deploy (VER-038), and each spike or VER-039 key's removal is recorded (VER-205)
Acceptance-owner: risk-owner
Residual: yes

## RISK-209 - The recorded cost differs from a provider's bill
Owning-gate: 4
Links: BR-006, BR-011, FR-008, FR-025
Verification: VER-008, VER-037, VER-206, VER-210
Statement: A wrong price in the money settings or a drifting rate lets the real Claude or picture spend pass its limit while the record stays under it; OpenAI's own pages give two different token prices for gpt-image-2 (SRC-065 Q2); after a restore the spend since the restore point is missing until komy's reading is entered.
Likelihood: medium
Impact: low
Treatment: reduce: most-costs use the higher published price; unknown costs are recorded at the most; the actual picture cost is computed from the returned usage at the recorded price; komy checks both bills monthly with a reminder; backstop limits at both providers about a quarter above each pot; the restore runbook enters missing cost in full
Acceptance-owner: risk-owner
Residual: yes

## RISK-210 - A harm pause after a value is found wrong lasts until a corrected table is prepared, approved and put live by komy
Owning-gate: 4
Links: FR-014, FR-017, RISK-002
Verification: VER-024, VER-029, VER-208
Statement: Tables are files with the code (DEC-037), so a corrected version reaches production only by a release that a building-team session prepares and komy approves and puts live; after a later checker has checked the table, the checker's re-check is needed too. Until then new plans, step 2 and pictures stay paused.
Likelihood: medium
Impact: medium
Treatment: reduce: a corrected table is one file, its source record and komy's approval, with every fixture and the case-order test run first; komy acts the same day (Q-082); his page shows why a resume is refused; farmers keep reading their plans and keep their set-asides
Acceptance-owner: risk-owner
Residual: yes

## RISK-211 - Money set aside for a plan stays kept back after the plan is gone, or the platform database holds plan-linked records
Owning-gate: 4
Links: FR-008, FR-025, NFR-005, BR-005, RISK-014
Verification: VER-008, VER-037, VER-206
Statement: A crash between the two databases or a lost planner database leaves Claude or picture set-asides with no plan, so new plans pause earlier than needed; each waiting plan has up to two ledger entries with random references in the platform database and its backups.
Likelihood: low
Impact: low
Treatment: reduce: hourly tidy-up for both pots, only when the planner database answers; released entries deleted at the next run; references random and meaningless once the plan is gone; restore runbook re-creates missing entries
Acceptance-owner: risk-owner
Residual: yes

## RISK-212 - After a widely used table is found wrong, remakes crowd out new plans
Owning-gate: 4
Links: FR-014, FR-008, BR-006, RISK-002
Verification: VER-024
Statement: Every live plan that used a wrong version is remade at its farmer's next "Open my plan"; remade shown step 2 plans draw only on free room and may also need new pictures from free room, so new plans may pause earlier that month.
Likelihood: low
Impact: medium
Treatment: reduce: remakes only at farmers' presses, one per press, 3 per plan per day, through the locked step; new pictures only if house details changed and the picture pot has room
Acceptance-owner: risk-owner
Residual: yes

## RISK-213 - Repair steps on the live server wait for komy, the only person who can do them
Owning-gate: 4
Links: RISK-014, FR-014, FR-008, NFR-005, NFR-003
Verification: VER-206, VER-213
Statement: Recreating a lost planner database, the restore steps, putting a corrected table or price refresh live, switching pictures off, and inspecting host snapshots all wait for komy, solo and non-technical, on his tablet with a building-team session guiding him; "same day" (Q-082) is not an assured time.
Likelihood: medium
Impact: medium
Treatment: reduce: every step that can be automatic is (sweeps, tidy-up, resume retry, the picture stop at the deadline); the planner fails closed while a step waits; each step is in the runbook with exact commands; H-CONSOLE required of the host; VER-213 rehearses komy's steps
Acceptance-owner: risk-owner
Residual: yes

## RISK-216 - Pictures arrive late or not at all because the picture loop or worker stalls
Owning-gate: 4
Links: FR-023, NFR-002, BR-015
Verification: VER-011, VER-216
Statement: The picture loop runs as a thread in the existing worker process (ADR-020); if it hangs, the worker restarts or OpenAI is slow (SRC-066: about 33 seconds a picture, 78 at high quality; Google needed retries), step 2 shows "being made" and later the failed-picture line, and NFR-002's 120 seconds is missed.
Likelihood: medium
Impact: low
Treatment: reduce: the job-list entry restarts a dead loop within a minute; the loop thread never makes or waits on a picture call and writes its heartbeat at every wake, so a slow call (up to 150 seconds) never looks like a hang (design-011 F-067); a hung loop (no heartbeat for 2 minutes) is replaced by a new loop generation and the hung one exits if it wakes, while calls it started finish and their pictures are stored and settled if they return within 5 minutes; the 3 call slots are leases that expire after 5 minutes and are freed on worker start; if the replacement fails too, the heartbeat alerts komy after 10 minutes and he restarts the worker (RISK-213); stopped picture attempts are cleared after 5 minutes, never stored late and never paid twice; pictures are queued at the step 2 admission so they run beside Claude's text, and the Confirm request waits up to 110 seconds after the press for them; a failed picture never holds up step 2 and is retried at the next counted visit; NFR-002's picture measure is the share of step 2 pages sent with all pictures within 120 seconds (VER-011, VER-216)
Acceptance-owner: risk-owner
Residual: yes

## RISK-217 - The KES 20 per-plan picture limit no longer covers 3 pictures after a rate or price rise, or a picture costs more than its hold and the month passes the picture budget
Owning-gate: 4
Links: BR-011, FR-025, FR-023, RISK-228, DEC-041, DEC-046
Verification: VER-037, VER-216
Statement: Three medium pictures cost about KES 16.8 at the money settings' higher price and KES 130 a dollar; above about KES 155 a dollar (from pass 035, a rate above the one at which komy confirmed the KES hold makes real costs exceed it, until he confirms the hold and limit again), or if OpenAI raises its price or the size or quality is changed, the third picture no longer fits the KES 20 set-aside and farmers get 2 pictures with the failed-picture line (from pass 034, the third is retried from the month's free room at later counted visits, Q-222, so it may come later or not at all). Pass 033 (design-031 F-085): under the gpt-image-2.6-flare alias with `complexity` medium the tokens a picture uses are not fixed and OpenAI offers no field that caps them (SRC-067), so the most-cost is a measured ceiling, not a guarantee; a picture whose real cost by `usage` is above its hold takes the excess from the plan's set-aside rest and then from free room, and when neither covers it the month's recorded picture cost plus open amounts passes the KES 10,000 budget by that excess. A picture answer with no `usage` is settled at its hold as an estimate, which may be below the real cost. Pass 034 (requirements v041, Q-216 (A), Q-217): while the month is over its budget no picture starts, so farmers who confirmed in time see step 2 with the "could not be made now" line and get their pictures only later, automatically once room returns or at the month change; until SPIKE-012 shows otherwise, a failed request may also be billed (FR-025's assumption), which leaves the rest short of a hold as a heavier picture does.
Likelihood: low
Impact: low
Treatment: reduce: from pass 035 (design-032 F-089) the hold is confirmed and held in KES, so a rate rise never breaks Q-220's 3 holds within the per-plan limit, the re-sizing step refuses settings where 3 holds exceed the limit, and a rate at which the KES hold is below its dollar figure warns komy on his page and alerts "picture hold below cost at this rate" to prompt the Q-219/Q-220 re-confirmation, real costs above the hold meanwhile falling under the excess and one rules below; each picture is admitted only if its picture hold fits the set-aside's rest, so the budget is not passed while real costs stay at or under the hold; the hold is SPIKE-012's highest measured cost plus 10 per cent, confirmed by komy after SPIKE-012 together with the per-plan limit, raised if needed so 3 holds fit (Q-219, Q-220; "Money rules"), and changes only by a money-settings change; whenever the rest cannot cover a hold, for any reason, it is released to the month and the picture retried at counted visits from free room when free room covers a hold (Q-222); a billed failed request is recorded as its real cost and settled like any picture, and SPIKE-012 records whether failures are billed (FR-025's assumption); a pass of the budget is limited to the excess of pictures already running (at most 3 calls at once) when free room ran out, and is recorded and alerts komy ("picture budget passed"); while recorded plus open amounts pass the budget, no picture request starts at all, set-aside pictures of confirmed plans included, and new plans get the pause message, until releases or the month change bring it back under, when blocked pictures of plans holding a rest are made automatically (komy's answers Q-216 (A), Q-217 (A)); the alerts "picture cost above most-cost" and "picture usage missing" go to komy, who decides on a SPIKE-012 rerun and a new hold; OpenAI's project usage limit (about KES 12,500) stays the last stop; "did not fit" is counted on komy's page; komy can raise the per-plan limit and the KES 10,000 budget by a small release (DEC-041 keeps both settings; raising the limit to KES 25, for example, would leave the 500 set-asides at KES 12,500, so the budget would rise with it to keep unconfirmed starts from filling the pot); the lower published price may halve the cost (SRC-065 Q2). The overrun allowed is komy's answer Q-216 (A): only the excess of pictures already running, with no numeric tolerance
Acceptance-owner: risk-owner
Residual: yes

## RISK-218 - OpenAI keeps picture requests longer than the notice can say, or a zero-retention request is refused
Owning-gate: 4
Links: BR-012, FR-011, RISK-017
Verification: VER-020, VER-217
Statement: By its published terms (SRC-065, low confidence) OpenAI keeps API requests and outputs up to 30 days for abuse monitoring and longer when the law requires; zero retention needs OpenAI's approval, which a small account may not get. When komy records the keeping terms (step (i)), the notice's line must change from "not yet known" to a line that can only say "up to 30 days, longer if the law requires", and copies already sent are not recalled.
Likelihood: high
Impact: low
Treatment: reduce: only the allowed fields are sent; the notice's line follows the status record and production refuses a recorded terms reference without an approved line; komy may apply for zero retention, and a grant changes the line again through the same path; the backstop for legal holds is the deadline stop (DEC-036)
Acceptance-owner: risk-owner
Residual: yes

## RISK-219 - A mistake in the money count changes every money figure at once
Owning-gate: 4
Links: BR-010, FR-002, FR-005, FR-020, FR-021, RISK-016
Verification: VER-032, VER-214, VER-215
Statement: The money count (DEC-022) is the only source of every money figure; an error in its cycle rules, part-month splitting, payback rule, restock rule or mix handling would show wrong figures on every plan, consistently enough that the figures still agree with each other.
Likelihood: medium
Impact: high
Treatment: reduce: every worked example in the requirements, with its month-by-month table, is a build test; the observation rules (ready-to-lay lag, restock A end and label, dip qualifier, case-order fallback) are pinned in VER-214; the count can print a readable month table for any fixture, which komy and later the checkers can read; the case-order test runs on every approved table; the requirements' "at least KES 10,000 from the setup cost" margins keep the fixtures stable against the part-month rule
Acceptance-owner: risk-owner
Residual: yes

## RISK-220 - Real tables put a plan's cases out of order, or leave a gap, so a plan shows no payback line or no plan
Owning-gate: 4
Links: BR-010, FR-002, FR-005, RISK-002
Verification: VER-215
Statement: Under the flock cycle each case has its own sale and restock months, so the good case's payback can come later than the typical case's on some tables and bird numbers; a table can also lack a row for an answer combination.
Likelihood: low
Impact: medium
Treatment: reduce: the case-order test runs for every type and flock start over bird numbers 20 to 5,000 on every table version before komy approves it, and production refuses a version that fails; a run-time failure shows the plan with the no-figure line in place of the payback line (ADR-017 (10)) and alerts komy as a table error; a gap gives the neutral message and alerts komy
Acceptance-owner: risk-owner
Residual: yes

## RISK-221 - An AI picture shows words or numbers we did not ask for, and nobody checks it before the farmer sees it
Owning-gate: 4
Links: BR-015, FR-023, RISK-018
Verification: VER-035, VER-216
Statement: SPIKE-009 found invented text in 2 of 8 pictures (for example "POULTRY FEED", "600 broilers") and about 1 label in 13 pointing at the wrong part (SRC-066), and recommended that a person check labels before a picture is shown; no person can (komy sees no plan, FR-013), so a picture may show a bird number or size that differs from our drawing.
Likelihood: medium
Impact: medium
Treatment: reduce: fixed instructions ask for the exact labels and no other text; the illustration-only line under every picture says it may contain mistakes and to use the measured drawing; our drawing carries the exact sizes; SPIKE-012 measures label errors in both languages before slice 4
Acceptance-owner: risk-owner
Residual: yes

## RISK-222 - The status record is wrong or stale, so pictures continue past the deadline or stop early
Owning-gate: 4
Links: BR-012, FR-023, FR-026, RISK-017
Verification: VER-217, VER-028
Statement: The status record is filled by komy through the planning team and reaches production by release; a mistyped reference or a finding recorded as adequate when the lawyer did not say so would move the stop; a mistyped launch time in the record closes the planner until a corrected release. The launch time that starts the deadline cannot be moved later by a platform restore or a re-switch (design-010 F-053), but one path remains: if the platform database is restored to before launch and the planner database is lost, both before the release that copies the launch time into this record (due within 7 days of launch), no copy of the launch time is left and production would take a later one.
Likelihood: low
Impact: high
Treatment: reduce: the deadline is worked out from production's own launch time, never typed; the launch time is held in the platform database, the planner database's launch record (never backed up, so never rolled back) and, from the first release after launch, this record, and the gate uses the earliest; production never writes a new launch time while any copy exists and startup refuses a mismatch with the record; the launch time is written, shown, copied and compared in whole seconds UTC, any other form is refused by name, and the recovery is a same-day corrected release copying the value from komy's page, never a hand edit of a database (design-011 F-068); komy is alerted daily until the record holds the launch time; the restore runbook keeps the switch off and tells the lead if every copy is lost; the gate refuses any deadline later than 3 months after the start; production never runs the stand-in, so a cleared key cannot show it (F-054); the lawyer's finding must quote the written check's date and reference; the record, the launch time and the first real sending time are inspected under VER-028 and VER-217; komy is alerted 7 days before the deadline and when the stop begins
Acceptance-owner: risk-owner
Residual: yes

## RISK-223 - Removing the base's planner tests hides a regression in the kept privacy parts
Owning-gate: 4
Links: CON-001, BR-005, FR-006
Verification: VER-013, VER-219
Statement: DEC-025 retires the refusal machinery and rewrites the form and engine, so packets remove or change planner tests that pass at the base; a removed test may have been the only check on a kept privacy property (deletion, logs, no identity).
Likelihood: low
Impact: medium
Treatment: reduce: every removed or changed planner test is named in its packet with the property it checked and the test that now covers it; tests of kept parts (deletion, redaction, link, cookies, identity, router and grants, four-call limit) are never removed and stay byte-identical, with one named exception chosen by komy (readiness-030 F-097): the single `"<svg" in opened` assertion in `tests/test_planner_link.py` (line 200 at base 1756d3c), which checked that a drawing was shown on the reopened plan page, may change to assert the step 1 page shows no drawing, its packet naming the SLICE-010 test that covers the drawing on step 2; VER-219 diffs the test inventory against the base and fails on any other changed line
Acceptance-owner: risk-owner
Residual: yes

## RISK-224 - The quarterly price refresh is late, so plans show flagged prices or launch waits
Owning-gate: 4
Links: FR-017, FR-020, BR-010
Verification: VER-016, VER-032
Statement: Each refresh needs a Claude app session, the building team and a release (DEC-037); if the team is unavailable, prices pass 6 months and are flagged as possibly out of date, and LP-P9 fails at launch if any price is older than 6 months.
Likelihood: medium
Impact: low
Treatment: reduce: a reminder 30 days before any loaded price passes 6 months; the refresh is a small standing packet; flagged prices are still shown honestly (FR-020)
Acceptance-owner: risk-owner
Residual: yes

## RISK-226 - Money kept for Confirm presses made during a harm pause stays kept for up to about a month after the pause ends when those farmers never come back
Owning-gate: 4
Links: FR-014, FR-008, FR-025, BR-006, BR-011, RISK-006, RISK-020
Verification: VER-220, VER-024
Statement: A Confirm pressed during a harm pause counts when pressed and keeps the plan's Claude and picture set-asides past day 7 (Q-171). Because step 2 is made in the farmer's own page request (DEC-012), a kept plan's step 2 is made at his next counted visit after the resume, so a visit after the resume always draws on the kept money and cannot keep it alive; if he never comes back after the resume, nothing draws on or releases the kept set-asides until the plan is deleted, 30 days after its last counted visit (visits during the pause count but make no step 2), which is at most about a month after the pause ends. Kept plans whose step 1 komy's finding names (in this or any later harm pause, while their step 2 has not been made; design-013 F-071) are different: their confirmation is withdrawn and their money released 7 days after the pause ends unless the farmer confirms the remade step 1 (Q-174, ADR-007 (3a)). Real farmers rarely leave kept plans, but a script that knows of a pause can press Confirm on every plan it started in the 7 days before it (about 420 at the full daily limit, up to about 480 if it bunched its starts, KES 8,400 to 9,600 of the KES 10,000 picture budget, DEC-041), and so hold most of the picture pot, and some of the Claude cap, for up to about a month after the pause ends; the KES 400 to 1,600 left (about 20 to 80 starts), less that month's pictures made, then decides how soon new plans pause again. Only a harm pause, which komy records and which is rare, opens this path.
Likelihood: low
Impact: medium
Treatment: reduce: no plan can start during a harm pause, so the number of plans that can be kept this way is bounded by the starts of the 7 days before it and the daily limits; komy's page shows kept set-asides not yet drawn on and the pause-days warning; the KES 10,000 budget komy chose (DEC-041) leaves KES 400 to 1,600 free under the largest such hold; komy's Q-174 bounds the withdrawn-and-noticed case at 7 days after the pause ends; komy may raise the budget by a small release (a sponsor choice under DEC-041) or, for a clear attack, switch the planner off; any change to when kept money is released (for example 7 days after the resume when step 2 has not been made) is a requirements change through the lead, not the design's choice
Acceptance-owner: risk-owner
Residual: yes

## RISK-227 - A fundi reads a post or rafter spacing off the big AI picture of the farmer's own house
Owning-gate: 4
Links: BR-003, BR-015, FR-023, FR-024, RISK-001, RISK-018, DEC-044
Verification: VER-035, VER-216
Statement: Under DEC-044 Option A the first AI picture is shown large above the exact drawing and asks for a wooden frame. Under komy's Q-193 answer (Ruling B, 2026-12-14) the request carries no house length, width or height and asks for no numbers and no regular row of posts or rafters, but gpt-image-2 tends to draw evenly spaced posts and rafters (SRC-066) and may still do so, or write an invented number (RISK-221). A fundi who takes the farmer's length from the exact drawing and divides it by bays seen on the picture gets a post spacing for this farmer's house, which BR-003 says results never give. The bird number is asked for but never drawn exactly, so counting birds against the floor gives a wrong space per bird.
Likelihood: medium
Impact: high
Treatment: reduce: the request carries no sizes and asks for no numbers and no regular row of posts or rafters, and the bold band says "Picture only: not your size or number of birds. Build from the measured drawing below." (Q-193 Ruling B, ADR-022 (6)); the illustration-only line beneath every picture; the exact drawing, directly below, shows no intermediate post (ADR-011 (8c)) and carries the structure note; SPIKE-012 measures how often bays or numbers still appear and reports the share to the risk-owner; VER-216 (5) checks no request holds a house size
Acceptance-owner: risk-owner
Residual: yes

## RISK-228 - OpenAI changes the picture model behind the gpt-image-2.6-flare name, and farmers see pictures from a version nobody measured
Owning-gate: 4
Links: FR-023, FR-024, FR-025, NFR-001, BR-003, BR-011, RISK-018, RISK-217, RISK-221, RISK-227, DEC-046
Verification: VER-216
Statement: Under DEC-046 Option A the picture model is gpt-image-2.6-flare, offered only as an alias with no dated version (SRC-067 Q3), so OpenAI can swap the model behind it without notice. Look, label quality, Ruling B results (numbers, sizes, regular post or rafter rows), picture size, speed or token use can then change after SPIKE-012 measured them, with nothing changed on our side. Between the swap and komy's decision, farmers may get pictures from an unmeasured version: heavier pictures that no longer fit the KES 20 set-aside (2 pictures and the failed-picture line, the third retried from free room, Q-222), slower pictures past the Confirm wait, worse labels or a post row a fundi could read a spacing from. Pass 033 (design-031 F-085): heavier pictures can also come under an unchanged `model` value (for example because `complexity` medium varies by prompt); the first heavier pictures, already running when the change shows, are paid at their real cost and can pass the set-aside and, when free room is gone, the picture budget (RISK-217); an answer without `usage` or `model` hides the cost or the version of that picture.
Likelihood: medium
Impact: medium
Treatment: reduce: the money settings hold the alias exactly as DEC-046 names it, and `complexity` medium is always sent, so OpenAI's default never changes our request; the connector records the returned `model` and `usage` with every picture job and settle records the real cost from `usage`, so the pot never counts an assumed figure; a returned `model` that differs from the last recorded one (first, the version SPIKE-012 recorded) alerts komy at once (ADR-022 (4)); komy then decides whether to switch pictures off (the drawing still shows, FR-023) and rerun SPIKE-012's checks on the new version; a picture whose real cost is above the money-settings most-cost alerts komy ("picture cost above most-cost", at once, then at most once a day) with the same SPIKE-012 decision, under a changed or an unchanged `model` value; an answer with no `model` counts as a change to "none", and one with no `usage` is settled at its hold as an estimate and alerts komy ("picture usage missing"); each picture is still admitted only if its picture hold fits the set-aside, and a rest left short by a heavier picture is released and the picture retried from free room (Q-222), while a new hold for a heavier version is set only by komy's confirmation after a SPIKE-012 rerun (Q-219, Q-220), and no picture starts while the month is over its budget (RISK-217, Q-216 (A)); the band, the illustration-only line and the exact drawing below stay (RISK-227); the treatment is checked by VER-216 (8) and (9)
Acceptance-owner: risk-owner
Residual: yes

## RISK-229 - An alert email cut off by the mail time limit, or a slow mail server, still delays or loses an alert
Owning-gate: 4
Links: FR-012, FR-018, NFR-002, CON-001, RISK-203, RISK-205
Verification: VER-221, VER-202
Statement: With ADR-025's 10-second limit, a silent mail server no longer holds a farmer's request or the worker without end, but (1) the alert whose email is cut off is not sent by text message either, because the platform's alert function sends the email first and queues the text message after it; a planner alert sent from a job is then held back for its de-duplication window if it has one, and one that happens only once is lost; (2) the limit bounds each wait on the mail server, not the whole send, so a server that answers every step just inside 10 seconds can hold a request longer, up to the web process's 120-second timeout; (3) the same limit applies to I-001's mails, so a mail that used to arrive after a long wait now fails; (4) a production mail sender other than Django's SMTP sender ignores the setting; (5) (pass 040, unit and site-wide numbers pass 041) while mail stays silent and a request-path trigger lasts, each web worker (production has 2, each with its own memory and 8 threads) still waits on mail at most once per alert kind in 15 minutes, up to 2 of those waits outside the 4-slot admission (the front-door alerts) and alert (c)'s inside it, each up to (2)'s bound; site-wide that is up to 4 threads waiting on mail outside admission at once, each front-door kind tried up to twice and alert (c) up to twice in 15 minutes (one at a time across the site), and one more try per worker after each restart; the claim that other pages still find free threads rests on 8 threads per worker (worst case 6 of 8 in one worker); and the alert reaches komy up to about 15 minutes after mail recovers; a server that goes silent after accepting the message may still deliver it, so the next try can send komy a duplicate (harmless).
Likelihood: low
Impact: medium
Treatment: reduce: the 10-second limit for every SMTP send (ADR-025 (1)); the planner's request-path alerts whole or nothing, so the first occurrence after the hold sends them again (ADR-025 (2)); in each web worker one send of a request-path kind at a time and a 15-minute hold after a failed send, so a lasting fault costs a few waits an hour site-wide, not one per submit (ADR-025 (2a)); the platform's job runner and every planner request-path caller already catch the error, so the page and the job go on; the job heartbeat alerts a stalled worker; VER-221's launch inspection on production's own environment that its mail sender (`NAKURU_EMAIL_BACKEND`) is unset or the SMTP sender, or else that the named sender's own limit is at most 10 seconds, before the switch is first turned on (ADR-025 (4), SLICE-016); VER-221 proves the limit, the whole-or-nothing rule and the hold on a test copy, its repeated-fault step on a server with production's 2 workers and 8 threads and also with VER-202's 4 planner requests held, with platform pages measured as in VER-202; its launch inspection records production's worker, thread and timeout values. Not treated: queuing the text message before the email, which needs existing lines of `apps/core/alerts.py` changed (ADR-015)
Acceptance-owner: risk-owner
Residual: yes

## RISK-230 - Production opens the planner with a Claude key, model or front-door setting that is present but wrong
Owning-gate: 4
Links: BR-009, FR-012, FR-018, RISK-204, RISK-205
Verification: VER-204, VER-203, VER-021
Statement: ADR-014's pass-039 refusals check that the three settings hold a value, not that it is right: a wrong or revoked key or a mistyped model name passes startup, and every plan then ends as not made until komy acts; a front-door value that names the wrong host, or one that does not resolve, passes startup, and every visitor is then counted under the front door's own address, sharing one count of 5.
Likelihood: low
Impact: medium
Treatment: reduce: a missing value refuses the switch and is named on komy's page (ADR-014, VER-204); a wrong key or model gives a lasting refusal at the first request, which alerts komy at once (alert (c), FR-012, VER-021); a front-door name that does not resolve raises "front-door not found" and a front door sending no forwarded address raises "front-door address missing" (ADR-013); VER-203's re-check on the production front door proves the value before the switch is turned on (SLICE-016); komy's page shows the turned-away count
Acceptance-owner: risk-owner
Residual: yes

## VER-201 - No plan link, picture key or answer in any log we keep
Owning-gate: 4
Links: BR-005, FR-006, RISK-201
Method: automated test: open, press, expire, mistype and delete made-up plan links; fetch made-up picture addresses (known, unknown, deleted); cause a server error on planner and picture addresses; search the captured Django, gunicorn and front-door output for the made-up tokens, keys and answers; repeat with the switch off; malformed planner paths answer 200; an error forced inside a public planner view sends no email holding a token, key or answer; front door (pass 038, T-084): on a local compose copy running the unchanged `caddy:2` image and the changed Caddyfile, with the web process stopped, a made-up plan link and picture address with markers get 502 and Caddy's output holds 0 markers, while the same run on the Base-sha Caddyfile finds them (the search can find), and `caddy adapt` shows the default log excluding `http.log.error` and `http.handlers`; inspection: SPIKE-005's log inventory with picture addresses and the stopped-web requests on the hosted test copy (0 matches; the running `caddy version` recorded), repeated on production's front door at SPIKE-006, recorded as evidence
Environment: test copy with made-up data; local compose copy; hosted test copy; production front door at SPIKE-006
Evidence-owner: tester (building team); inspection by data-owner

## VER-202 - The website stays responsive while plans wait for Claude
Owning-gate: 4
Links: NFR-002, CON-001, RISK-203
Method: automated test: run the full existing suite with the web thread settings; on the hosted test copy hold 4 planner requests on a stand-in delayed 60 seconds and measure that sign-in and group-buying pages answer within 2 seconds and a fifth plan gets the busy message; with 3 pictures running in the worker on a delayed picture stand-in, the same pages still answer within 2 seconds and the SMS outbox job still runs each minute; with 4 Confirm requests waiting for slow stand-in pictures (ADR-020 (5)), the same pages still answer within 2 seconds, a fifth planner request gets the busy message, and every waiting Confirm answers within 110 seconds of its press
Environment: test copy with made-up data
Evidence-owner: tester (building team)

## VER-203 - Per-address counts stay in memory and a burst cannot pass 5
Owning-gate: 4
Links: FR-018, RISK-204
Method: as design v009: in one web process 8 submits at once from one address start at most 5 Claude requests; the address comes from the rightmost forwarded entry only from the trusted front door; no table, file or log holds the counts; on the hosted test copy two real addresses count separately and a forged header counts under the real address; repeated on the production front door (SPIKE-006)
Environment: test copy with made-up data
Evidence-owner: tester (building team)

## VER-204 - Production refuses to run the planner when a launch condition is broken
Owning-gate: 4
Links: BR-009, FR-017, BR-012, FR-018, RISK-202, RISK-206, RISK-230
Method: automated test with production settings: startup refuses with a table version whose fingerprint has no approval record, a value without a source record, a loaded set failing the case-order test, a price older than 6 months when the switch is first turned on, an unapproved wording list, an arrangement mismatch, a Covered Model, `archive_mode` on, a malformed status record (including a launch time not in whole seconds UTC), a keeping-terms reference without an approved keeping line, or a gate provider other than the real one (ADR-021 (9)), or (pass 039) a Claude key, a Claude model setting or a trusted front-door setting that is unset, empty or spaces only, each case on its own with every other check passing, giving exactly its refusal name ("Claude key missing", "Claude model missing", "front-door setting missing") on komy's page with the switch set on and set off, the planner's addresses answering the same 200 "not available" page, a platform page answering as usual, and no value, made-up key or part of one on the page or in the captured log; with all three set to made-up values and every other check passing, the switch turns on; with test settings and none of the three set, no refusal applies; production refuses planner requests while the money-settings fingerprint differs; with the switch off every planner and picture address answers the same 200 page and the sweep still deletes aged made-up plans with their pictures
Environment: test environment with production settings and made-up data
Evidence-owner: tester (building team)

## VER-205 - Test copies cannot send anything to Anthropic or OpenAI, except spike and VER-039 runs of made-up fixtures with a key removed afterwards
Owning-gate: 4
Links: CON-004, RISK-208
Method: inspection of each test copy's environment (no Claude key, no picture key, both stand-ins on); automated test that with test settings a submit, a confirm and the picture job make no outbound request; each spike key recorded as removed after its spike; for each VER-039 run (DEC-042 Option A): inspection that the test key sits only on the closed test copy, which has no public address and holds only the VER-002 and VER-005 fixture files, that the key belongs to the separate test workspace with its spend limit of about USD 20 and not to the planner workspace, that the hosted test copy's environment holds no Claude key before, during and after the run, that the run's output, logs and report hold no string in the form of an Anthropic key, that the report accounts for every VER-002 and VER-005 fixture in each language and step (fixture total equal to shown plus refused plus no reply, each no-reply fixture named with its class, "Deployment", design-016 F-072), and that komy's deletion of the key in the console is recorded, dated, after the run
Environment: every test copy; the closed VER-039 copy
Evidence-owner: data-owner

## VER-206 - Stopped attempts, deletions during a request and lost plans give money back correctly in both pots, and a restore is corrected
Owning-gate: 4
Links: FR-008, FR-025, NFR-005, RISK-211, RISK-213
Method: as design v009's VER-206 (1) to (8), for text attempts and also for picture attempts: kill the worker during a picture call and between the reply and settle; check the picture is failed within 5 minutes, its hold recorded at most-cost, never paid twice, and the plan's picture set-aside rest correct; delete a plan while a picture runs (picture never stored; set-aside released); make the planner database unreachable then recreate it (no set-aside of either pot released while unreachable; all released within about 3 hours after); restore the platform database and run the seven runbook steps (both pots' set-asides reconciled from the plans' release facts: an entry kept after the restore point is kept again, an entry whose release time passed and whose plan is not kept is released, a missing entry of a plan still inside its release time is re-created with that time; both corrections entered); after every step neither pot passed its limit
Environment: test copy with made-up data
Evidence-owner: tester (building team)

## VER-207 - The locked step is exact for the daily count, the harm pause, both pots and a double tap
Owning-gate: 4
Links: FR-018, FR-014, FR-008, FR-025, NFR-005, NFR-007, RISK-204, RISK-209
Method: automated tests with two web processes and the worker against one platform database: (1) two submits at a count of 59: exactly one starts; (2) a harm report between the fast checks and the locked step of a submit, a confirm, a remake and a picture admission: none starts; (3) a harm report while a text request waits: its passing result is held; (4) two submits with one token: one plan, one set of entries; (5) a submit and a picture remake competing for the last picture room: the pot never passes its budget; (6) fast checks and the locked step give the same message
Environment: test copy with made-up data
Evidence-owner: tester (building team)

## VER-208 - The resume removes what must never be shown before the pause ends, and survives failures
Owning-gate: 4
Links: FR-014, FR-010, RISK-002, RISK-210
Method: as design v009's VER-208 (1) to (6), with table versions approved under DEC-037 in place of signed versions, and pictures of a held step 2 kept or, when a remade step 2's house details changed, deleted with new ones wanted only under the picture pot's remake rule
Environment: test copy with made-up data
Evidence-owner: tester (building team)

## VER-209 - komy's planner actions keep the platform's form protection and komy check
Owning-gate: 4
Links: FR-013, FR-014, FR-008
Method: automated test: each komy planner action posted without a valid form-protection token, by another role, or without the second factor is refused and records nothing; the exemption is only on public planner POST addresses
Environment: test copy with made-up data
Evidence-owner: tester (building team)

## VER-210 - A money-settings change keeps every waiting plan's step 2 and pictures covered
Owning-gate: 4
Links: FR-008, FR-025, NFR-005, RISK-209
Method: as design v009's VER-210 (1) to (5) for the Claude pot; plus a picture money-settings change (flow 17; pass 036, design-033 F-092): with a made-up new picture hold and raised per-plan limit, open picture set-asides keep their amount, new set-asides take the new limit, holds already taken settle as before, new holds use the new hold, a rest left below the new hold falls under the one rule (Q-222: released, the picture retried from free room), settings with 3 holds above the limit are refused at startup, and the fingerprint is recorded; a price, size, quality or `complexity` change alone leaves the KES hold unchanged
Environment: test copy with made-up data
Evidence-owner: tester (building team)

## VER-211 - With the planner switch off every shared page looks as at the Base-sha, and with it on the link and tab fit within ADR-015's limits
Owning-gate: 4
Links: CON-001, FR-001, RISK-207
Method: as design v009's VER-211, rerun on the packet's Base-sha, since this rework changes no template or style file
Environment: local copy with made-up roles and a current browser engine
Evidence-owner: tester (building team)

## VER-213 - komy can do the switch-off, the picture switch-off and the planner database recreate from his tablet
Owning-gate: 4
Links: RISK-213, RISK-014, NFR-003
Method: rehearsal on the hosted test copy, komy on his Android tablet only, guided by a building-team session with no access of its own: (1) switch the planner off and on; (2) clear and set again the picture key setting (the console steps only; on the hosted test copy the gate stays *stand-in* whatever the key, so the farmer-facing result of a cleared key in production, the fixed "use the measured drawing" line, no set-aside and never the stand-in picture, is proven by VER-217 (8) with production settings); (3) drop and recreate an empty planner database; time taken and any step he could not do recorded; repeated on the production host before launch
Environment: hosted test copy with made-up data; then the production host with no real data
Evidence-owner: komy as operator; the lead records the evidence

## VER-214 - The money count gives every worked example's month-by-month figures and the pinned rules
Owning-gate: 4
Links: BR-010, FR-002, FR-005, FR-020, FR-021, RISK-016, RISK-219
Method: automated build test with made-up tables holding exactly the requirements' fixture values: (1) the dip fixture, the ready-to-lay gap fixture, the two-dip variant (iv) and the broiler setup-dipped check give, month by month, the event months, part-month nets (to the nearest KES 1,000) and running totals in the requirements' tables, and the expected payback line (back-to-stay months first), dip sentence and month R, first-year lines and restock lines of requirements v029 (unchanged from v026); (2) pinned rules (ADR-017): the ready-to-lay fixture's bought flock lays from month 1 in every case with a ready-to-lay lag of 0; the restock line's X is the earliest case's chick-arrival elapsed month rounded down (17 and 34 in the dip fixture, 12 and 29 in the ready-to-lay gap fixture); each restock line's A end uses the good case's values for the same restock number, also where the good case does not reach that restock within 36 months (the dip fixture's second line); the "includes months after the 3 years" label appears when any case's counted restock period ends after month 36, so both second lines (dip 34, ready-to-lay 29) carry it and both first lines do not; the count reports that only the good case dips in the dip fixture, only the bad case in the ready-to-lay gap fixture, and the good and typical cases in the two-dip variant (iv). The payback lines read exactly as v026 expects (Q-165 (a)): the back-to-stay months first, then the dip sentence, "In a good case, it may come back around month 18 ..." for the dip fixture, "In a bad case, it may come back around month 30 ..." with the setup-loss line for the ready-to-lay gap fixture, and no case named with R 17 for the two-dip variant; plus a made-up typical-only check (requirements reading 57 leaves it to Gate 4): a made-up series where only the typical case first reaches its setup cost and drops below again before its back-to-stay month gives "In a typical case, it may come back around month R ...", with R the typical case's first-reach month. The restock lines use Q-165 (b)'s "By about month X (counted from when your first birds arrive)" form; a wording list whose payback, dip or restock template would change any of these lines fails the build (ADR-023 (6)); (3) the setup, no-payback, late-payback, loss, mixed, comparison and kienyeji fixtures give the lines VER-002, VER-005, VER-032 and VER-033 expect; (4) the broiler check is run as a rule test of the first-year line on its typical series only (the setup-dipped line), not as a full broiler plan; (5) the count prints a readable month table for each fixture, kept as build evidence; (6) **money needed includes the birds or chicks bought** (ADR-017 (14), design-010 F-055), each case worked exactly, before display rounding: (a) a ready-to-lay plan with the ready-to-lay gap fixture's made-up values, setup 1,500 / 1,600 / 1,700 and birds bought on day 0 800 / 850 / 900 (good / typical / bad), laying from arrival: money needed 2,300 / 2,450 / 2,600, the daily running-cost window empty and the purchase still counted; with a budget of 2,000 the money does not fit and "about X more" runs from 300 to 600; (b) a day-old plan with made-up values, setup 1,000 / 1,100 / 1,200, chicks bought on day 0 200 / 220 / 240, rearing cost 100 / 110 / 120 a month and first egg 140 days after arrival in every case (140 / (365/12) = 4.6027 months): money needed 1,660.27 / 1,826.30 / 1,992.33; with a budget of 1,900 the money does not fit and "about X more" runs from 0 to 92.33; (c) a mix of (a) and (b) adds both types' needs, 3,960.27 / 4,276.30 / 4,592.33, with no sales income taken off; (d) the same three plans with the purchase left out would give 1,700 for (a)'s bad case and "fits" at 2,000: the test asserts "does not fit", so a count that drops the purchase fails the build; (7) **label months (ADR-017 (13), requirements v029 Q-181)**: each monthly-profit label names the month, counted from the first birds' arrival, in which the typical first sales fall: kienyeji from day-old chicks with a first egg at 22 weeks (day 154, elapsed 5.06 months) "from about month 6", (6) (b)'s first egg at day 140 (elapsed 4.60 months) month 5, a made-up first sale exactly on day 365/12 x 5 month 5 and one a day later month 6 (week 1 and month 1 count days 1 to 7 and 1 to 365/12, Q-188); broilers by the week in which the first sale falls, a made-up first sale on day 38 week 6, on day 42 week 6 and on day 43 week 7 (Q-188); a first sale on day 0 week 1 and month 1; the mixed fixture's total label names the month of the type that sells last; the requirements' label lines for the layer, kienyeji and mixed fixtures read as v029 sets out; and the restock X of (2) stays the elapsed month rounded down, so the build fails if one rule is used for both
Environment: build, made-up tables
Evidence-owner: tester (building team); inspection by product-owner

## VER-215 - Cases stay in order on approved tables, and a plan whose cases fall out of order shows the no-figure line
Owning-gate: 4
Links: BR-010, FR-002, FR-005, RISK-219, RISK-220
Method: automated: (1) on every table version in the build, for each bird type and flock start and bird numbers 20, 50, 100, 300, 1,000 and 5,000 and two mixes, the good case's payback month is no later than the typical's and the typical's no later than the bad's (a case with no payback counts as later than any month); a made-up version that breaks it fails the build and is refused at startup; (2) a made-up plan forced out of order at run time (a test-only override) shows step 1 and step 2 with the approved no-figure line in place of the payback line, no dip sentence and no setup-loss line beside it, each first-year case's own line unchanged, one table-error count and one alert to komy
Environment: build and test copy with made-up tables
Evidence-owner: tester (building team)

## VER-216 - The worker makes pictures within the set-aside, in parallel, and recovers from a stall
Owning-gate: 4
Links: FR-023, FR-024, FR-025, NFR-002, BR-004, RISK-017, RISK-203, RISK-216, RISK-217, RISK-221, RISK-227, RISK-228
Method: automated tests with a picture stand-in timed like SRC-066 (from pass 033 the stand-in also returns made-up `model` and `usage` values that a test can set or leave out, ADR-022 (3)): (1) a confirmed plan's 3 pictures are wanted at the step 2 admission and all stored within 60 seconds at a 35-second stand-in; at most 3 picture calls run at once across two confirmed plans; (2) the loop thread is killed: the job entry restarts it within a minute and the running picture is failed after 5 minutes and never paid twice; the loop is made to hang (a stand-in call that never returns, and separately a hang outside the call): a replacement loop generation starts within about 3 minutes, the hung attempt is failed after 5 minutes, its call lease expires, a late result from the hung loop is not stored and not paid twice, and the hung loop exits when it wakes; with the replacement also made to hang, the "picture loop stalled" alert fires after 10 minutes without a heartbeat; a worker restart frees every lease of the earlier start (design-010 F-061); with a 140-second picture stand-in the loop's heartbeat is written at every wake throughout the call and no replacement generation starts (design-011 F-067); with the loop thread made to hang while a 60-second call runs on its call thread, the replacement generation starts and the call's picture, returned before its attempt is stopped, is stored and settled once, and the new generation does not take it again; (3) (pass 036, design-033 F-092) a raised made-up rate with the KES hold unchanged admits all 3 pictures at their holds, their stand-in `usage` costs come out above the hold, and the excess is taken from the plan's rest and then free room as in (9), while komy's page shows the rate warning and one "picture hold below cost at this rate" alert is raised; with pictures admitted one after another (call slots set to 1), a third picture whose hold no longer fits the rest is "did not fit" with no request and goes under the one rule (Q-222); (4) bytes that are not the requested format, or over 2 MB, are discarded and counted; (5) every picture request recorded at the stand-in holds only the allowed fields and the fixed instructions, and has no `user` field; two plans with the same house sizes, bird types, numbers, county and language but different water ("none" and piped), power ("none" and mains), warmth, ground, flock start, experience, land and budget send byte-identical requests, and no request names a water storage tank, a powered or lit part, or a brooder or warmth part (design-010 F-058); no recorded request holds a house length, width or height (Q-193 Ruling B, ADR-022 (6)); (6) the "wanted" write is made to fail after the step 2 admission commits: the plan keeps its set-aside, the loop's minute check marks its 3 pictures wanted and they are made; a refused admission never marks pictures wanted (design-010 F-057); (7) NFR-002 (design-010 F-060): with a 35-second picture stand-in and a 45-second Claude stand-in, the Confirm page arrives with all 3 pictures without any tap, within 120 seconds of the press; with a 150-second picture stand-in, the Confirm page arrives within 110 seconds of the press showing "being made" and the "Show pictures" button, and that page is counted as a miss in the NFR-002 measure; the wait moves the last visit once; (8) **request and record (ADR-022 (1), (4); design-031 F-086)**: every picture request recorded at the stand-in carries `complexity` equal to the money-settings value (medium, and a made-up other value after a made-up money-settings change) and has no `safety_identifier` and no `user` field; each picture job's outcome holds the answer's `model` and `usage` exactly as returned and no other added field; settle records the cost worked out from `usage` at the money-settings prices and the current rate, not the most-cost (a stand-in `usage` below the most-cost settles below the hold and returns the rest); with the SPIKE-012 version held in the money settings, a first answer naming that version raises no alert, and a first answer naming another value raises one "picture model version changed" alert naming only the old and new values while pictures go on, and a later answer with the same new value raises none; an answer with no `model` raises that alert with "none" as the new value; (9) **cost above the hold and missing `usage` (04 "Money rules", RISK-217, RISK-228; design-031 F-085; requirements v041, pass 034)**: a stand-in `usage` worth more than the hold records the real cost, takes the excess from the plan's set-aside rest and then from free room, raises one "picture cost above most-cost" alert naming only that cost, the most-cost and the `model` value (and none for a second such picture the same day), and the next admission still uses the money-settings hold (it changes only by a made-up money-settings change); with a rest left below one hold, the next picture of that plan is "did not fit" with no request, the rest is released to the month at once, and the picture is requested at the next counted visit with its hold from free room, and not when free room is made smaller than a hold (Q-222); with free room made too small, the excess passes the made-up budget, the pass is recorded and raises one "picture budget passed" alert, after which no picture request starts (a confirmed plan's first picture and a retry are each failed "over budget" with no request and the plan's set-aside rest kept; a remade step 2 with changed house details removes the old pictures and shows the fixed line) and a new step 1 gets the pause message, until a release, and separately the month change, brings recorded plus open amounts back within the budget, when the loop's minute check makes the "over budget" pictures of plans holding a rest with no visit (Q-216 (A), Q-217 (A)); an automatic attempt made to fail leaves a failed picture retried at counted visits, and a plan whose rest was released gets no automatic attempt; an error answer whose stand-in `usage` shows a charge records that charge as its real cost and settles it like any picture; an answer with a picture and no `usage` stores the picture, records its hold as the cost marked estimated, and raises one "picture usage missing" alert, then at most one in 6 hours; (pass 035, design-032 F-089) a made-up rate at which the KES hold is below its dollar figure warns on komy's page and raises one "picture hold below cost at this rate" alert while holds stay at the KES figure, and made-up settings with 3 holds above the per-plan limit are refused by the re-sizing step
Environment: test copy with made-up data
Evidence-owner: tester (building team)

## VER-217 - The status record gate starts and stops pictures exactly, and the component check shows the right state
Owning-gate: 4
Links: BR-012, FR-023, FR-025, FR-026, RISK-017, RISK-206, RISK-218, RISK-222
Method: automated tests through the test seam (ADR-021 (9), design-011 F-066), which makes the gate answer "production" while every picture goes to the stand-in, with made-up status records and a moved clock; cases (5), (6)'s startup refusals and (8)'s stand-in refusal run as startup tests with the real provider and production settings: (1) with the RISK-017 reference but no lawyer's view reference: no picture request, new plans set aside nothing, the component check fails; (2) with both: requests allowed, the check shows "allowed by accepted risk until <deadline>", the deadline being the launch time plus one calendar month (31 January gives the last day of February); (3) 7 days before the deadline komy's made-up alert fires; at the deadline a new step 1 sets aside nothing, a running picture finishes, no new picture is admitted, plans started before keep their set-asides, and the check fails; a plan started before the stop and confirming after it gets its step 2 page without any wait for pictures (well under 110 seconds after the press with a 45-second Claude stand-in), showing the fixed "use the measured drawing" line in place of each picture, its pictures recorded failed "stopped", none wanted and none requested; a picture already wanted when a harm pause is recorded is failed "paused" at its admission and the waiting Confirm page arrives at once with the fixed line (design-011 F-064); (4) with keeping terms, accepted terms and an exception reference whose lawyer finding is "adequate": pictures resume, missing pictures of earlier plans are retried at counted visits, and the check shows "allowed by exception"; with a finding "not adequate" or none: the stop holds; (5) a record whose rule would give a deadline more than 3 months after the start is refused at startup; (6) the launch time cannot move later (design-010 F-053): after launch, a made-up platform restore that empties the launch time, then the switch turned off and on 10 days later, gives the original launch time back from the planner database's launch record, writes no new time, and the deadline is unchanged; the same with the planner database emptied instead; the same with both emptied after the status record holds the launch time; with the status record holding a launch time and a database holding a later one, startup refuses the switch; with both databases emptied and no time in the record (the one path RISK-222 names), the test records that production would take a new time, so the runbook's step (6) check against komy's launch record is what must catch it; precision (design-011 F-068): a launch time written by production holds whole seconds UTC with no fraction, komy's page shows it in the "YYYY-MM-DDTHH:MM:SSZ" form, a status record carrying exactly that text starts with the switch on, and records carrying the same moment as minutes only ("...T07:42Z"), with a fraction ("...T07:42:17.000Z") or in East Africa Time are each refused at startup as "launch time format", with the database value shown on komy's page, and a corrected release carrying the page's value then starts; (7) 2 days without the launch time in the status record raises the daily alert; (8) production settings with no OpenAI key (design-010 F-054): the gate says *no key*, a new step 1 sets aside nothing and is marked "no pictures", no picture request is made, step 2 shows the fixed "use the measured drawing" line and never the stand-in image, a plan that already held a set-aside keeps it and gets its missing pictures at a counted visit after the key is set again; production settings with the stand-in switch on are refused at startup; test settings with no key give *stand-in*; (9) the first real sending (design-010 F-059): the first request admitted under *allowed* writes its time once into both databases, a later request does not change it, and komy's page shows it with the launch time and the status record's fingerprint; plus inspection on the deadline day by komy as data-owner that the production check shows the stop or the exception, and, after the first release after launch, that the status record's launch time and first real sending time equal production's (VER-028's deadline check)
Environment: test copy with made-up data and the test seam; startup tests with production settings and the real provider; production on the deadline day (no farmer data inspected)
Evidence-owner: tester (building team) for the tests; data-owner for the deadline-day inspection

## VER-220 - The 7-day release, the pause press and the held result work on the ledger in every plan state, and komy's page shows the pots honestly
Owning-gate: 4
Links: FR-008, FR-014, FR-025, NFR-005, NFR-007, BR-006, BR-011, RISK-006, RISK-020, RISK-226
Method: automated tests with lowered made-up limits and most-costs and a moved clock, alongside the requirements' fixtures (the Claude 7-day fixture of VER-008, the 7-day fixture of VER-037 and the held-result fixture of VER-024, whose expected amounts they must reproduce): (1) **release on the entry, not the state** (design-011 F-063, F-065): for a plan in each unconfirmed state (step 1; held step 1 before and after a resume; remake due; writing a remake; a confirm refused by the locked step), both set-asides are released no later than 1 hour after the release time unless kept, also when "Open my plan" was pressed on days 5 and 6 and a remade step 1 ran on day 6; a confirm let through on day 6 and then failing keeps both past day 7; (2) **lazy and swept release**: with the sweep stopped, a new start at release time plus 1 minute finds the due set-asides already released inside its own locked step; with no traffic the sweep releases them within the hour; (3) **late confirmation** (design-011 F-065): on a test copy (gate *stand-in*), a plan confirming on day 8 with Claude and picture room gets a new kept Claude set-aside, then a new kept KES 20 picture set-aside, its step 2 and its pictures; with Claude room but no picture room, step 2 and the fixed line, "no pictures" for good, and no picture request at a later visit or a remade step 2; with no Claude room, the late-confirmer message, nothing written, no picture check, the plan in step 1, and a press two days later with room passing; through the test seam with the gate *stopped*, a late confirmer with room gets "no pictures" for good; (4) **pause press and held result**: during a made-up harm pause, a press within the 7 days keeps both set-asides past day 7 with no request; a press after the release runs the late checks at the press; after the resume, the kept plan's step 2 and pictures are made at its first counted visit from the kept amounts; a held step 1 result's set-asides are not released at the plan's day 7, get the release time "pause end + 7 days" in the transaction that ends the pause (not before, when a resume step fails and is retried), and are released within the hour after it if not confirmed; a second harm pause before that date does not move it, and a remade step 1 settled while a harm pause is open does not change any release time; **kept, then noticed** (Q-174, design-012 F-069): during a made-up harm pause farmer P presses Confirm within his 7 days (kept), then komy records a finding naming a table version P's step 1 used, while farmer Q, whose step 1 used no named version, is also kept; the finding step marks P's two entries "held until resume" and withdraws P's confirm choice; with the finding step made to stop between the two databases and retried, the result is the same; the resume cannot end the pause until the step has finished; after the resume, P's "Open my plan" (and, separately, P's Confirm) first remakes P's step 1 under the corrected version, no step 2 request is made from the old step 1, and P sees the remade step 1 with no step 2; P's entries are released no later than 1 hour after pause end + 7 days if P has not pressed Confirm again, also when P opened the plan every day; in a variant P confirms the remade step 1 on day 3 after the resume and step 2 and pictures are made from the reserved amounts with the "made under corrected figures" notice; Q's first counted visit after the resume makes Q's step 2 from Q's kept amounts; a Confirm pressed during the pause after the finding on P-like plans keeps nothing; at no point is a step 2 shown that used the version found wrong; **kept in one pause, noticed in the next** (design-013 F-071): farmer R presses Confirm during made-up harm pause 1 (kept); komy resumes with no named version and R does not visit; harm pause 2 starts and its finding names a version R's step 1 used; the finding step marks R's entries and withdraws R's Confirm; after resume 2, R's first counted visit remakes the step 1 first, no step 2 request is made from the old step 1, and R's entries are released no later than 1 hour after pause-2 end + 7 days if R has not confirmed again, also when R opened the plan every day; **a Confirm let through outside any pause whose step 2 then failed**, then a finding naming its version: its Confirm is not withdrawn and its entries stay kept (v026's rule for confirmed plans), its step 1 is remade first at the next counted visit, and its next Confirm draws on the kept amounts with no room check; **a picture rest that cannot cover a hold** (Q-222; pass 036, design-033 F-090): with made-up costs above the hold leaving a confirmed plan's rest below one KES hold, its missing picture is "did not fit" with no request, the rest is released to the month at once, and the picture is requested at the next counted visit with its hold from free room when free room covers a hold, and not while it does not (as VER-216 (9) and VER-037); (5) **komy's page** shows, for each pot, open set-asides split into unconfirmed (with release time), kept, held until resume and (pictures) confirmed-with-missing, the next release time, late confirmations by outcome, and the pause days in the last 7, warning at 3; with the plans of (4) never revisited after the resume, their kept set-asides stay shown as kept and not drawn on (RISK-226); (6) **write order**: the plan-row write of a kept time is made to fail after the platform commit: the entries stay kept, the next press continues as a confirmation, and the tidy-up copies the kept time back; (7) after every step recorded cost plus open amounts is at most each pot's limit, and no counted confirmation is ever both kept and late-checked
Environment: test copy with made-up data; the test seam for the gate states
Evidence-owner: tester (building team)

## VER-218 - Picture addresses show only their own picture, never count as visits, and go with the plan
Owning-gate: 4
Links: BR-005, FR-004, FR-006, FR-024, NFR-004
Method: automated test: a made-up picture address answers 200 with the picture, the stored image type, `nosniff` and private caching; an unknown, deleted or malformed key answers 200 with the fixed placeholder; fetching a picture does not change the plan's last visit; deleting the plan, and the 30-day sweep, remove its pictures so their addresses then give the placeholder; 100,000 made-up keys find no picture; the step 2 page and print layout load pictures only from the platform
Environment: test copy with made-up data
Evidence-owner: tester (building team)

## VER-219 - The retired refusal machinery is gone and the kept privacy tests still pass unchanged
Owning-gate: 4
Links: CON-001, FR-009, BR-005, RISK-223
Method: `git diff <Base-sha>` and a test inventory: the validator, limits gate, drift check, refusal composer, answer-limits copy, budget bands and their counters are removed, with each removed test named in a packet with the sponsor's allowance and the test now covering its property; the tests of deletion, log redaction, the link, cookies, identity, the router and grants and the four-call limit are byte-identical and pass, with **one named exception** (komy's choice after readiness-030 F-097): in `tests/test_planner_link.py` the single assertion `"<svg" in opened` (line 200 at base 1756d3c) may change, and only it; the diff shows no other changed line in that file or in any other kept privacy test; its packet names what it checked (a drawing was shown on the reopened plan page), the new step 1 assertion that the reopened step 1 page shows no drawing, and the SLICE-010 test that covers the drawing on step 2; the daily sweep no longer runs a limits check
Environment: build
Evidence-owner: tester (building team); inspection by architect

## VER-221 - An alert email gives up after 10 silent seconds, and a planner alert cut off that way is sent again next time
Owning-gate: 4
Links: FR-012, FR-018, NFR-002, CON-001, RISK-203, RISK-229, VER-202
Method: automated test (pass 039, ADR-025): with production settings the mail time limit is 10 seconds and the mail sender is Django's SMTP sender; `git diff <Base-sha>` of `config/settings/base.py` shows only added lines at the file's end (at most one comment line and the one setting) and the kept tests `test_planner_task048_inventory.py::test_ac6_the_two_shared_files_only_add_lines_to_their_base` and `test_log_limits_deploy.py` pass unchanged; against a made-up local mail server on loopback that accepts the connection and never answers, `alerts.send` raises within 10 seconds plus a 5-second margin and queues no text message; a submit from the trusted front door with no forwarded address, and separately a made-up lasting refusal (alert (c)), each against that silent server, give the farmer the same page as with a working server, within the 120-second web timeout, leave no alert record, write no address or farmer text to the log, and a second such submit or refusal after the server answers again sends the alert once; a job whose alert meets the silent server ends within the same bound (its error caught by the job or recorded as a failed job, as today) and the worker's next job runs at its slot; repeated faults (pass 040, ADR-025 (2a); web settings pass 041, design-038 F-097): run on a real gunicorn server started from the unchanged web command (`--workers 2`) with `GUNICORN_CMD_ARGS="--threads 8 --timeout 120"`, production's web settings as VER-202 uses them, the run's record showing 2 threaded workers and the value read back from the running server; with the silent server and each trigger held in turn (no forwarded address; a front-door name that does not resolve; a made-up lasting refusal), 20 submits over 2 minutes, 8 of them at once, make at most one connection per kind per web worker, so at most 2 per kind across the 2 workers, to the made-up server (alert (c): never two at once), every other submit's page arrives without waiting on mail, sign-in and group-buying pages, with requests reaching both workers, answer within 2 seconds throughout (VER-202's measure), and no alert record, address or farmer text is left; with 4 planner slots held (pass 041): while VER-202's 4 planner requests are held on a stand-in delayed 60 seconds, the two front-door triggers in turn with the same 20 submits give at most 2 connections per kind to the made-up server, every other submit gets the busy message without waiting on mail, and sign-in and group-buying pages answer within 2 seconds; and with the 4 held requests ending in a made-up lasting refusal (alert (c)), at most one connection to the made-up server is open at a time and at most 2 are made, the other held requests end as without the alert, and the same pages answer within 2 seconds; with the test clock moved past 15 minutes and the server answering, the next occurrence sends the alert once; after a successful send the de-duplication window holds the next one back as today; the full suite passes (VER-013); launch inspection (pass 040, ADR-025 (4)): on production's own environment, before the switch is first turned on and in any release that changes the mail sender, the tester records whether `NAKURU_EMAIL_BACKEND` is set and the effective mail sender's name and `EMAIL_TIMEOUT` (names and numbers only, no host, user or password); if the sender is not Django's SMTP sender, the switch stays off until that sender's own limit of at most 10 seconds is shown or the value is changed; (pass 041) in the same step the tester records the web service's worker count and the thread and timeout numbers of its `GUNICORN_CMD_ARGS` as read from the running web process; if they are not 2 workers, 8 threads and 120 seconds, the switch stays off until VER-221's repeated-fault step and VER-202 pass with those values or the values are changed
Environment: test copy with made-up data, loopback only, the repeated-fault step on a gunicorn server with production's web settings (2 workers, `--threads 8 --timeout 120`; pass 041); production environment for the launch inspection (SLICE-016)
Evidence-owner: tester (building team); launch inspection by architect
