# Data and risk

> Author: system designer. Gate 4 pass 010 for the reworked planner, with
> `04-system-design.md`, against approved requirements v022
> (sha256:504faf231a070d09ade89d453f5d87929e67ee7489988cc76be7d869ed39c45b)
> and the decided records listed there. It replaces design v009's data and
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
the table numbers, for the words) and OpenAI (house sizes, bird types and
numbers, part names and county, for the pictures). OpenAI's keeping is
written in the notice as "not yet known" until you record its terms; by
its published terms it keeps requests up to 30 days for abuse checks, and
longer when the law requires (SRC-065). Pictures stop by themselves 1
month after launch unless the three privacy steps are recorded.

The dangers the design adds, each listed below with what reduces it: the
money arithmetic could be wrong for every plan at once (treated by every
worked example in the requirements becoming a test); a table's cases could
fall out of order (tested on every approved table); pictures could be late
or fewer than 3 if prices or your rate rise; an AI picture can carry words
or numbers we did not ask for, and nobody looks at it before the farmer
does; the picture status record could be wrong. You decide whether to
accept what is left.

## Data concepts and ownership
| Concept | Identifier | Holds | States | Source of truth | Owning capacity |
| --- | --- | --- | --- | --- | --- |
| Plan | Internal id; token held only as its SHA-256 hash, unique | Unit, length, width, budget, county, bird types with numbers, water, power, flock start per type, warmth, ground, experience, language; engine outputs (houses per type, places, fit case, cut numbers, about-X-more); the money count's shown figures per case with each figure's oldest month last checked; each result's text (step 1, step 2, held) with every table and word-list version and fingerprint used; state; last visit; Claude and picture set-aside references and amounts; running attempt and start; remake attempts of the day; "no pictures" flag; the house-details fingerprint last sent for pictures; flags (step 2 counted, made under corrected figures) | writing, step 1, held step 1, remake due, confirming, writing remake, step 2, held step 2; then deleted | Planner database | data-owner |
| Picture | Internal id; picture key held only as its SHA-256 hash, unique | Plan id, number 1 to 3, state (wanted, running, made, failed), attempt start, image format, bytes (target at most 300 KB, accepted at most 2 MB), size, made time | wanted, running, made, failed; deleted with the plan | Planner database | data-owner |
| Form token | 256-bit random value in the form page | Nothing until submit; then its hash in the plan | issued, used | Farmer's page | data-owner |
| Table version | Table name, version, fingerprint | The values (houses, places, feed, water, ventilation, brooding, timings, equipment, materials with overall part sizes, prices, performance, the flock cycle per type and case, the ready-to-lay lag, rent and lease, money rules inputs) | unapproved, approved, later re-checked | Files with the code | product-owner |
| Source record | Table version | Per value: source id, confidence, full page or excerpt, seller or not, month last checked, feed bag size; the sources set aside for density, warmth and air; komy's written reason for a seller-only or excerpt-only value of those three; borrowed-from-layers marks for kienyeji | filed | Files with the code | product-owner |
| Approval record | Table version fingerprint | komy's dated approval naming the fingerprint; later checker re-check references (LC-1, LC-2) | filed | Files with the code | product-owner |
| Wording list | Fingerprint | Every fixed farmer-facing line other than the translator and lawyer texts, both languages, with komy's approval | unapproved, approved | Files with the code | product-owner |
| Word and phrase lists | File and fingerprint | Medicine, vaccine product, dose, diagnosis, structural, siting-distance, warmth-method terms; promise and payback phrases outside slots | filed | Files with the code | risk-owner |
| Status record (DEC-038) | Single record | Company; RISK-017 acceptance reference; lawyer's written view reference; komy's rule (1 month after the start); keeping terms, accepted terms and exception references; the lawyer's finding and date | as recorded | Files with the code | data-owner |
| Public-since time | Single row | The moment production first served the planner with the switch on | empty, set | Platform database (written by production) | data-owner |
| Daily counter row | EAT date | Outcome counts, turned-away reasons, invalid inputs, step 2 plans, reports, picture counts by outcome | open for the day | Platform database | sponsor |
| Month row | EAT month | Claude recorded KES; picture recorded KES and budget; the lock | open, closed | Platform database | sponsor |
| Ledger entry | Random reference | Pot (Claude or picture), kind (hold or set-aside), amount (Claude in dollars, picture in KES), drawn, dates | open, released, deleted within about an hour | Platform database | sponsor |
| Cost entry | Internal id | Pot, EAT date, kind, model, usage, dollars, rate, KES; no plan reference, no time of day | settled | Platform database | sponsor |
| Money settings | Fingerprint | Claude model, prices, step limits; picture model, size, quality, price | current, past | Platform database | sponsor |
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
| Counters, month rows, ledger, cost entries, rate, pause, finding, public-since | Internal, not personal | Measures, pots, alerts, launch | komy's planner page; jobs |
| Per-address counter | Personal data in memory | Daily per-address limit | Web memory only |

## Retention, residency and deletion
| Place | What sits there | Limit and how it is met | Residency | Proof |
| --- | --- | --- | --- | --- |
| Planner database | Plans and pictures | Hourly sweep deletes 30 days after the last visit, in every switch state; "Delete my plan now" at once; a first plan whose attempt stopped is deleted when cleared; never later than 31 days | Kenya | VER-006, VER-019, VER-218 |
| Planner database backups, archive, snapshots | Nothing (DEC-003) | Off; `archive_mode` checked at startup | Kenya | VER-019, VER-204, SPIKE-006 |
| Platform database, live | Counters, month rows, ledger, cost entries, rate, settings, pause, finding, arrangement, public-since | Open ledger entries live as long as their plan plus the 2-hour tidy-up; released entries deleted at the next hourly run; other planner records kept 3 years then deleted by the daily job (Q-083 a, as approved for design v005) | Kenya | VER-019, VER-206 |
| Platform backups (30 days) | Copies of those rows | Unchanged; no answer, text, link, key or picture | Kenya | VER-019 |
| Logs | No token, picture key, answer, text or picture | Journal 5 days; redaction filter; picture and plan addresses answer 200; the picture client logs class, status and code only | Kenya | VER-201 |
| Phone cache | A picture the farmer viewed | Private caching up to 7 days; on the farmer's own device, not a platform copy | the farmer's phone | VER-218 |
| Anthropic | Requests and replies | As "Anthropic's copy" (30 days standard; flagged up to 2 years; legal holds) | Outside Kenya | LP-P7, VER-020 |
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
  per type, including each "not sure"; every value has a source record; for
  each type and flock start, the case-order test holds across bird numbers
  from 20 to 5,000 (VER-215); a price older than 6 months fails the launch
  check (LP-P9) and is flagged on plans after launch.
- Claude's text is accepted only if every number is a filled slot from the
  plan's slot list (or a step number the layout writes) and no listed
  term or phrase appears (ADR-004, ADR-023).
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
  rate, pause, finding, arrangement and public-since time. A restore never
  brings back a plan or a picture, so the last visit cannot be reset.
- **After a platform restore:** the seven runbook steps in 04 "Rollback"
  (switch kept off; set-asides of both pots re-created; running attempts
  cleared; missing cost entered in full from both providers' usage pages;
  same-day count set to 60; komy re-records reports, findings and rate;
  public-since re-written from komy's launch record if lost; switch on).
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
| TB-1 | Scripts burning both pots | Overall 60 exact; per-address 5; set-asides keep waiting farmers' step 2 and pictures paid; backstops at both providers |
| TB-1 | Inputs crafted to blow up the count (5,000 birds of each type, tiny land) | The count is linear in months and types (36 months x 3 cases x 3 types); bounded bird numbers; the land layout is bounded by the number of houses |
| TB-2 | Guessing links | 256-bit token, hash at rest, uniform 200 |
| TB-2p | Guessing picture keys; a key leaked by a shared screenshot of the address | 128-bit keys, hash at rest, always 200 with a placeholder for unknown keys; a key shows one picture, not the plan; deleted with the plan |
| TB-2 and TB-2p | Links or keys in logs | Always-200 answers, redaction filter extended to picture paths, no outside resources, same-origin referrer policy |
| TB-3 | Plan joined to a signed-in identity | Planner never reads the session (VER-022) |
| TB-4 | Forged request rides komy's session (false finding, wrong rate) | Platform form protection and komy check (VER-209) |
| TB-5 | Identifying data to Anthropic | Request builder (VER-007) |
| TB-6 | Claude's text with a wrong number, a promise or a payback claim | Slots only; number reader; promise and payback phrase lists outside slots; NFR-006 |
| TB-10 | Extra data to OpenAI (budget, link, address, other answers, Claude's text) | Picture request built from a fixed list of plan fields (VER-036); no `user` field; worker only, so no browser address |
| TB-10 | OpenAI key stolen | Key only in production; image-only rights; project usage limit; komy can revoke |
| TB-11 | Picture bytes that are not an image, or are huge, served as HTML | Format magic and size checked; served with the stored image type and `nosniff`; never inline HTML |
| TB-11 | Picture carries offensive or misleading content or text | OpenAI's own moderation; the illustration-only line; our drawing is the one to build from; residual RISK-221 |
| TB-9 | A table version reaches production without komy's approval; a table changed by a stolen back-office login | Startup refuses unapproved fingerprints (ADR-003); tables are not editable in the back office (DEC-037) |
| TB-9 | Status record edited to keep pictures going past the deadline | The record changes only by release; the gate never allows a deadline later than 3 months after the start; VER-217; komy's approval of the release |
| TB-7 | Insider reads plans or pictures | A-003 (validated) |
| TB-8 | Host snapshots copy plans and pictures | Host settings, `archive_mode` check, SPIKE-006 (RISK-202) |
| Repudiation | komy's actions disputed | Events with ids and counts |

## Abuse cases
| Abuse | Control |
| --- | --- |
| A script starts plans all day to empty the pots | Overall 60 exact; per-address 5; at the full limit the picture pot pauses new plans after about 5 days (RISK-020 accepted); waiting farmers keep their step 2 and pictures |
| Confirming every scripted plan to spend picture money | Pictures cost only the set-aside already taken at step 1; no more than KES 20 a plan; bounded by the 60 a day |
| Pressing "Show pictures" or "Open my plan" repeatedly to make picture retries | One retry per missing picture per counted visit, only within the plan's set-aside rest; never during a pause or a stop |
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
  OpenAI gets only house sizes, bird types and numbers, part names and
  county (FR-024), never the budget, link, address, other answers, money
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
| OpenAI outage | Picture not-made counts | Step 2 without pictures, failed-picture line | Retries at counted visits | komy's page |
| Lasting OpenAI refusal (key, billing, limit) | First refusal | No pictures | komy acts in OpenAI's console | komy, alert at once |
| Picture loop stalled or worker down | Loop heartbeat; sweep heartbeat | Pictures "being made", then failed | Job entry restarts the loop; komy restarts the worker | komy, alert |
| Picture pot full | Admission | All new plans pause, text included | Next month, or komy raises the budget by a release | komy's page warning |
| Rate or price rise past KES 20 for 3 pictures | Picture not fitting the set-aside | Fewer than 3 pictures | komy raises the per-plan limit by a release, or lowers quality | komy's page (count "did not fit") |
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

## Requirement risks after design
Each stays owned by the risk-owner (komy); the design adds treatments and
accepts nothing.

| Risk | Design treatment added | What remains | Residual | Acceptance owner |
| --- | --- | --- | --- | --- |
| RISK-001 unsafe structure | Drawing code has no input for a structural size; structure note on every page, drawing and print | A farmer may build without a fundi | yes | risk-owner |
| RISK-002 tables wrong | Source record per value; approval by fingerprint enforced at startup; case-order test; versions stored per plan; harm pause, findings, notices, remakes | The published source itself may be wrong; no checker until LC-1, LC-2 | yes | risk-owner |
| RISK-003 AI writes numbers or advice | The planner writes every number; Claude writes slots only; phrase lists for promises and payback claims | Unforeseen phrasing of unsafe advice | yes | risk-owner |
| RISK-004 warnings may not protect | Fixed texts on every page, drawing, picture block and print | Legal effect | yes | risk-owner |
| RISK-005 link reaches someone else | Light page; confirm on delete; picture keys show one picture only | A link holder sees, keeps alive or deletes the plan | yes | risk-owner |
| RISK-006 cap used by misuse | Limits; set-asides; backstops | Address rotation within 60; real farmers turned away on a misuse day | yes | risk-owner |
| RISK-007 medicine advice | Word lists; vaccination as a cost range only, laid out by the planner | Unforeseen phrasing | yes | risk-owner |
| RISK-008 wrong materials or counts | Every count a table output; materials label until LC-2 | Source values may be wrong | yes | risk-owner |
| RISK-009 data abroad (Claude) | Exception, notice, LP-P7, switch | Lawyer's view; ODPC and DPIA outcome | yes | risk-owner |
| RISK-010 platform copies past 31 days | No-backup planner database for plans and pictures; sweep; redaction | Host behaviour (RISK-202); error output (RISK-201) | yes | risk-owner |
| RISK-011 siting and approval | County note fixed; siting list | A farmer may not check | yes | risk-owner |
| RISK-012 silent blocking | Slots make the check simpler and stricter; counts and alerts | A lasting problem in a short-failure form (RISK-205) | yes | risk-owner |
| RISK-013 unsafe warmth | Warmth only from tables; warmth-method list | Farmer's own choices | yes | risk-owner |
| RISK-014 restore limits | Plans and pictures only in the no-backup store; recreate same day | Lost plans and pictures; same day not assured (RISK-213) | yes | risk-owner |
| RISK-015 Anthropic keeps longer | Allowed fields; honest sentence; zero-retention application | Flagged items and legal holds | yes | risk-owner |
| RISK-016 money estimates acted on | One count read by every figure; all worked examples as tests; case-order test; restock line rules pinned; every label from the wording list | Low-confidence sources; a real bad year may be worse than the bad case | yes | risk-owner |
| RISK-017 picture company | Allowed fields only; worker-only calls; test copies never send; automatic stop at 1 month after launch (DEC-036, DEC-038); the gate refuses any deadline beyond 3 months | Up to 1 month of real details at OpenAI under its default 30-day keeping and legal holds, possibly against legal advice; copies already sent are not recalled | yes | risk-owner |
| RISK-018 building from a wrong picture | Illustration-only line under every picture; our drawing named as the one to build from; labels tested by SPIKE-009 and SPIKE-012 | About 1 label in 13 points at the wrong part (SRC-066); invented text (RISK-221) | yes | risk-owner |
| RISK-019 far-too-small plans acted on | Top line first on every page; the two fixed lines; land outline on the drawing | A farmer who misreads | yes | risk-owner |
| RISK-020 picture pot stops new plans | Pot warning on komy's page; no set-aside during a stop | At the full daily limit, about 5 days of starts fill it | yes | risk-owner |

## RISK-201 - A plan link, picture key or answer reaches a log we keep
Owning-gate: 4
Links: BR-005, FR-006, FR-024
Verification: VER-019, VER-201
Statement: An error line, a security warning or a library's request log writes a plan-link address, a picture address with its key, or an answer into a log, so a copy sits outside the planner database (logs are kept 5 days, within 31, but BR-005 says logs never keep the link or answers).
Likelihood: medium
Impact: low
Treatment: reduce: plan-link and picture GET addresses always answer 200, also with the switch off; actions post the token in the body; the redaction filter covers planner tokens and picture keys on Django's request and security loggers in every switch state; the Claude and picture clients log only class, status and code; SPIKE-005 is repeated with picture addresses and VER-201 searches the logs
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
Statement: Planner calls fill the web process's request slots or expose code that is not thread-safe, so other pages slow down; step 2's reply is longer than v009 assumed.
Likelihood: low
Impact: high
Treatment: reduce: at most 4 Claude calls at once; 90-second budget; pictures run in the worker, never in a web request; SPIKE-004 passed; SPIKE-011 times step 2; the switch or the thread setting can be reverted without a release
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
Treatment: reduce: test copies hold neither key and use both stand-ins; spike keys exist only for spike runs with made-up fixtures on a spike copy and are removed afterwards; the copy's settings are inspected after each deploy (VER-038)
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
Treatment: reduce: the job-list entry restarts a dead loop within a minute; a loop heartbeat alerts komy after 10 minutes; stopped picture attempts are cleared after 5 minutes and never paid twice; pictures are queued at the step 2 admission so they run beside Claude's text; a failed picture never holds up step 2 and is retried at the next counted visit; picture time is measured (VER-011)
Acceptance-owner: risk-owner
Residual: yes

## RISK-217 - The KES 20 per-plan picture limit no longer covers 3 pictures after a rate or price rise
Owning-gate: 4
Links: BR-011, FR-025, FR-023
Verification: VER-037, VER-216
Statement: Three medium pictures cost about KES 16.8 at the money settings' higher price and KES 130 a dollar; above about KES 155 a dollar, or if OpenAI raises its price or the size or quality is changed, the third picture no longer fits the KES 20 set-aside and farmers get 2 pictures with the failed-picture line.
Likelihood: low
Impact: low
Treatment: reduce: each picture is checked against the set-aside's rest before it starts, so the budget is never passed; "did not fit" is counted on komy's page; komy can raise the per-plan limit and the budget by a small release (DEC-020 is reversible); the lower published price may halve the cost (SRC-065 Q2)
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
Statement: The status record is filled by komy through the planning team and reaches production by release; a mistyped reference, a finding recorded as adequate when the lawyer did not say so, or a lost public-since time would move the stop.
Likelihood: low
Impact: high
Treatment: reduce: the deadline is worked out from production's own public-since time, never typed; the gate refuses any deadline later than 3 months after the start; the lawyer's finding must quote the written check's date and reference; the record is inspected under VER-028 and VER-217; komy is alerted 7 days before the deadline and when the stop begins; a lost public-since time is re-written from komy's launch record by the restore runbook, and until then the gate treats pictures as stopped
Acceptance-owner: risk-owner
Residual: yes

## RISK-223 - Removing the base's planner tests hides a regression in the kept privacy parts
Owning-gate: 4
Links: CON-001, BR-005, FR-006
Verification: VER-013, VER-219
Statement: DEC-025 retires the refusal machinery and rewrites the form and engine, so packets remove or change planner tests that pass at the base; a removed test may have been the only check on a kept privacy property (deletion, logs, no identity).
Likelihood: low
Impact: medium
Treatment: reduce: every removed or changed planner test is named in its packet with the property it checked and the test that now covers it; tests of kept parts (deletion, redaction, link, cookies, identity, router and grants, four-call limit) are never removed; VER-219 diffs the test inventory against the base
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

## VER-201 - No plan link, picture key or answer in any log we keep
Owning-gate: 4
Links: BR-005, FR-006, RISK-201
Method: automated test: open, press, expire, mistype and delete made-up plan links; fetch made-up picture addresses (known, unknown, deleted); cause a server error on planner and picture addresses; search the captured Django, gunicorn and front-door output for the made-up tokens, keys and answers; repeat with the switch off; malformed planner paths answer 200; an error forced inside a public planner view sends no email holding a token, key or answer; inspection: SPIKE-005's log inventory with picture addresses, recorded as evidence
Environment: test copy with made-up data
Evidence-owner: tester (building team); inspection by data-owner

## VER-202 - The website stays responsive while plans wait for Claude
Owning-gate: 4
Links: NFR-002, CON-001, RISK-203
Method: automated test: run the full existing suite with the web thread settings; on the hosted test copy hold 4 planner requests on a stand-in delayed 60 seconds and measure that sign-in and group-buying pages answer within 2 seconds and a fifth plan gets the busy message; with 3 pictures running in the worker on a delayed picture stand-in, the same pages still answer within 2 seconds and the SMS outbox job still runs each minute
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
Links: BR-009, FR-017, BR-012, RISK-202, RISK-206
Method: automated test with production settings: startup refuses with a table version whose fingerprint has no approval record, a value without a source record, a loaded set failing the case-order test, a price older than 6 months when the switch is first turned on, an unapproved wording list, an arrangement mismatch, a Covered Model, `archive_mode` on, a malformed status record, or a keeping-terms reference without an approved keeping line; production refuses planner requests while the money-settings fingerprint differs; with the switch off every planner and picture address answers the same 200 page and the sweep still deletes aged made-up plans with their pictures
Environment: test environment with production settings and made-up data
Evidence-owner: tester (building team)

## VER-205 - Test copies cannot send anything to Anthropic or OpenAI
Owning-gate: 4
Links: CON-004, RISK-208
Method: inspection of each test copy's environment (no Claude key, no picture key, both stand-ins on); automated test that with test settings a submit, a confirm and the picture job make no outbound request; each spike key recorded as removed after its spike
Environment: every test copy
Evidence-owner: data-owner

## VER-206 - Stopped attempts, deletions during a request and lost plans give money back correctly in both pots, and a restore is corrected
Owning-gate: 4
Links: FR-008, FR-025, NFR-005, RISK-211, RISK-213
Method: as design v009's VER-206 (1) to (8), for text attempts and also for picture attempts: kill the worker during a picture call and between the reply and settle; check the picture is failed within 5 minutes, its hold recorded at most-cost, never paid twice, and the plan's picture set-aside rest correct; delete a plan while a picture runs (picture never stored; set-aside released); make the planner database unreachable then recreate it (no set-aside of either pot released while unreachable; all released within about 3 hours after); restore the platform database and run the seven runbook steps (both pots' set-asides re-created, both corrections entered); after every step neither pot passed its limit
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
Method: as design v009's VER-210 (1) to (5) for the Claude pot; plus a picture price or size change: picture set-asides stay KES 20, the new most-cost is used at the next picture admission, a picture that no longer fits is counted "did not fit" and none is requested, and the fingerprint is recorded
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
Method: rehearsal on the hosted test copy, komy on his Android tablet only, guided by a building-team session with no access of its own: (1) switch the planner off and on; (2) clear and restore the picture key setting (with a spike stand-in key) and see step 2 fall back to the failed-picture line; (3) drop and recreate an empty planner database; time taken and any step he could not do recorded; repeated on the production host before launch
Environment: hosted test copy with made-up data; then the production host with no real data
Evidence-owner: komy as operator; the lead records the evidence

## VER-214 - The money count gives every worked example's month-by-month figures and the pinned rules
Owning-gate: 4
Links: BR-010, FR-002, FR-005, FR-020, FR-021, RISK-016, RISK-219
Method: automated build test with made-up tables holding exactly the requirements' fixture values: (1) the dip fixture, the ready-to-lay gap fixture and the broiler setup-dipped check give, month by month, the event months, part-month nets (to the nearest KES 1,000) and running totals in the requirements' tables, and the expected payback line, dip sentence and month R, first-year lines and restock lines; (2) pinned rules (ADR-017): the ready-to-lay fixture's bought flock lays from month 1 in every case with a ready-to-lay lag of 0; the restock line's X is the earliest case's chick-arrival elapsed month rounded down (17 and 34 in the dip fixture, 12 and 29 in the ready-to-lay gap fixture); each restock line's A end uses the good case's values for the same restock number, also where the good case does not reach that restock within 36 months (the dip fixture's second line); the "includes months after the 3 years" label appears when any case's counted restock period ends after month 36, so both second lines (dip 34, ready-to-lay 29) carry it and both first lines do not; the count reports that only the good case dips in the dip fixture and only the bad case in the ready-to-lay gap fixture. Under the approved v022 form the lines read exactly as v022 expects (no qualifier, then "In a bad case"). With the Q-165 (a) wording entries switched on after its Gate 2 reopen, they read "In a good case" and "In a bad case", with the back-to-stay months first; the restock lines use Q-165 (b)'s "By about month X (counted from when your first birds arrive)" form; (3) the setup, no-payback, late-payback, loss, mixed, comparison and kienyeji fixtures give the lines VER-002, VER-005, VER-032 and VER-033 expect; (4) the broiler check is run as a rule test of the first-year line on its typical series only (the setup-dipped line), not as a full broiler plan; (5) the count prints a readable month table for each fixture, kept as build evidence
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
Links: FR-023, FR-025, NFR-002, BR-004, RISK-216, RISK-217, RISK-221
Method: automated tests with a picture stand-in timed like SRC-066: (1) a confirmed plan's 3 pictures are wanted at the step 2 admission and all stored within 60 seconds at a 35-second stand-in; at most 3 picture calls run at once across two confirmed plans; (2) the loop thread is killed: the job entry restarts it within a minute, the running picture is failed after 5 minutes and never paid twice, and the alert fires after 10 minutes without a heartbeat; (3) a raised made-up rate makes the third picture not fit: two pictures stored, the third "did not fit", no request made; (4) bytes that are not the requested format, or over 2 MB, are discarded and counted; (5) every picture request recorded at the stand-in holds only the allowed fields and the fixed instructions, and has no `user` field
Environment: test copy with made-up data
Evidence-owner: tester (building team)

## VER-217 - The status record gate starts and stops pictures exactly, and the component check shows the right state
Owning-gate: 4
Links: BR-012, FR-023, FR-025, FR-026, RISK-017, RISK-206, RISK-218, RISK-222
Method: automated tests with production-like settings, a picture stand-in and a moved clock: (1) with the RISK-017 reference but no lawyer's view reference: no picture request, new plans set aside nothing, the component check fails; (2) with both: requests allowed, the check shows "allowed by accepted risk until <deadline>", the deadline being the public-since time plus one calendar month (31 January gives the last day of February); (3) 7 days before the deadline komy's made-up alert fires; at the deadline a new step 1 sets aside nothing, a running picture finishes, no new picture is admitted, plans started before keep their set-asides, and the check fails; (4) with keeping terms, accepted terms and an exception reference whose lawyer finding is "adequate": pictures resume, missing pictures of earlier plans are retried at counted visits, and the check shows "allowed by exception"; with a finding "not adequate" or none: the stop holds; (5) a record whose rule would give a deadline more than 3 months after the start is refused at startup; (6) public-since missing after a made-up restore: pictures treated as stopped until it is re-written; plus inspection on the deadline day by komy as data-owner that the production check shows the stop or the exception (VER-028's deadline check)
Environment: test copy with made-up data and production-like settings; production on the deadline day (no farmer data inspected)
Evidence-owner: tester (building team) for the tests; data-owner for the deadline-day inspection

## VER-218 - Picture addresses show only their own picture, never count as visits, and go with the plan
Owning-gate: 4
Links: BR-005, FR-004, FR-006, FR-024, NFR-004
Method: automated test: a made-up picture address answers 200 with the picture, the stored image type, `nosniff` and private caching; an unknown, deleted or malformed key answers 200 with the fixed placeholder; fetching a picture does not change the plan's last visit; deleting the plan, and the 30-day sweep, remove its pictures so their addresses then give the placeholder; 100,000 made-up keys find no picture; the step 2 page and print layout load pictures only from the platform
Environment: test copy with made-up data
Evidence-owner: tester (building team)

## VER-219 - The retired refusal machinery is gone and the kept privacy tests still pass unchanged
Owning-gate: 4
Links: CON-001, FR-009, BR-005, RISK-223
Method: `git diff <Base-sha>` and a test inventory: the validator, limits gate, drift check, refusal composer, answer-limits copy, budget bands and their counters are removed, with each removed test named in a packet with the sponsor's allowance and the test now covering its property; the tests of deletion, log redaction, the link, cookies, identity, the router and grants and the four-call limit are byte-identical and pass; the daily sweep no longer runs a limits check
Environment: build
Evidence-owner: tester (building team); inspection by architect
