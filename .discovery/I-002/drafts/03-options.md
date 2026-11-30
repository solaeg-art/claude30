# Options analysis

> Author: system designer. Decision drivers come first, technologies second.
> Each material choice is a `decisions/DEC-NNN.md` record, proposed with
> `pex.sh propose`. Once proposed, a decision record is append-only: a
> revision is a new DEC that names the one it supersedes.
>
> Inputs: approved requirements v004
> (sha256:5b981555f9759ba42d7d8503be29e1cafa4318391673efc15ba85effe84e7b64),
> its evidence SRC-001 to SRC-036, the execution repository read by the
> designer with `git show` at base SHA caa931d839459d1e98657627053669b0752766c0,
> and I-001's approved design v003 (decided DEC-001 to DEC-011), reused where
> it applies. No decision here is taken: every `Human decision` field is
> empty. Profile sensitive; `sensitive_workflows=fail-closed`, so planning
> continues but the handoff to the building team stays blocked until the
> project enables sensitive work.
>
> Designer background knowledge is labelled "unverified" wherever it is used
> and is never cited as evidence; the research questions below turn it into
> evidence or refute it.

## In plain words, for komy
The planner has one question that can stop it completely: Anthropic, the
company behind Claude, keeps its own copy of what we send. You promised
farmers that no copy of their plan exists anywhere after 31 days, and that
includes Anthropic's copy. So the first step is a short, bounded check of
Anthropic's published terms (below, "Early check"). If no Anthropic
arrangement fits, the planner cannot go public, and you would face a new
choice; nothing else is worth deciding before we know.

After that, there are ten choices, each with a recommendation you may
follow or not:

| DEC | The choice, plainly | Recommended (designer's view) |
| --- | --- | --- |
| DEC-001 | Which kind of agreement with Anthropic | Their standard business terms, on the shortest keeping setting, if the early check shows they fit; if not, a special "keep nothing" agreement |
| DEC-002 | How tightly the planner's code is tied to the rest of the website | A new part of the same website that reuses the same building blocks as the blog and academy |
| DEC-003 | Where plans are stored so no copy outlives 31 days, without touching the platform's 30-day backups | A separate small planner database with no backups at all; if it is ever lost, farmers simply start again |
| DEC-004 | Where the website waits for Claude, so a slow reply never blocks sign-in or orders | Inside the farmer's own page visit, with the website given more "hands" and a limit on plans at once |
| DEC-005 | How the KES 25,000 a month limit is kept | Set aside the most a plan could cost before asking Claude, settle to the real cost after, and also set a spend limit at Anthropic |
| DEC-006 | Where the vet's and fundi's checked tables live | As tables kept with the code; the system refuses to run any table that lacks its signed check and your approval |
| DEC-007 | How Claude's words are checked before a farmer sees them | A fixed rule-based check that finds every number however written and compares it with the checked tables, and stops listed words |
| DEC-008 | How a real visit is told apart from a chat app's link preview | The link opens a light page with an "Open my plan" button; only the button press counts |
| DEC-009 | How a farmer with no name on file sees or deletes his data | His link is the proof: the plan page shows what is kept and has "Delete my plan now" |
| DEC-010 | How the platform's "Kenya only" safety check treats Claude | Claude is listed honestly and marked "allowed by your lawyer-checked exception" |

DEC-001 is presented only after the early check returns. DEC-002 to DEC-010
can be presented now.

## Early check (first, timeboxed): can Anthropic's terms fit the 31-day promise?
This is the one falsifiable unknown that can end the initiative before
launch (BR-009, LP-P7, Q-061, SRC-036). It is a research task, not a design
task. The bounded question for the lead to give the researcher:

**RQ-001 (timebox 2 hours, researcher, public sources only, no prohibited
content).** From Anthropic's currently published commercial terms, data
processing addendum, privacy and data-retention documentation for its own
API (not consumer apps, not cloud resellers), quote with retrieval dates:
1. the standard keeping period for API requests and replies, and what it
   counts from (each request, or something else);
2. every longer keeping Anthropic reserves (for example for requests flagged
   under its usage policy, for safety review, legal holds or abuse
   investigation), how long, and whether the customer is told when it
   applies;
3. whether a zero-data-retention or shorter keeping arrangement exists, who
   is eligible (for example account size, minimum spend, sales agreement),
   how it is requested, and whether it removes the longer keeping in item 2;
4. whether any account or request setting controls keeping (the "shortest
   keeping setting" of Q-038), and its name;
5. whether the data processing addendum applies automatically to API
   customers or must be signed, and whether it addresses transfers of
   personal data from countries outside the EU, UK and US (Kenya's transfer
   rules are the lawyer's question at LP-P4, not the researcher's).

What the answer falsifies: if no published arrangement ends every kept copy
within 31 days of the request, DEC-001 has no fitting option, LP-P7 cannot
be met, and the lead brings the result to komy before Gate 4 approval (the
requirements' "Notes for the lead" already describe that path). If items
1 and 2 both end within 30 days, DEC-001 Option A is recommended; otherwise
Option B.

Designer background knowledge, unverified and not evidence: Anthropic has
published a standard API keeping period of some weeks or less, a much
longer keeping for flagged requests, and zero-data-retention by agreement
for some customers. If the longer keeping for flagged requests exceeds 31
days and is not removed by an arrangement komy can get, the promise cannot
be kept as written.

**RQ-002 (timebox 1 hour, researcher, after RQ-001).** From Anthropic's
published API pricing and console documentation, quote with retrieval
dates: the price per million word-pieces read and written for the current
Claude models; whether the console offers a monthly spend limit per account
or workspace and what happens to requests once it is reached. Feeds DEC-005
and SPIKE-003.

## Decision drivers
Each driver names the requirement ids it comes from and why it separates
the options.

| # | Driver | From | Why it decides between paths |
| --- | --- | --- | --- |
| D1 | No copy of a plan anywhere, backups, recovery archive and Anthropic's copy included, more than 31 days after the last visit; the platform's shared 30-day backups and restore stay unchanged | BR-005, FR-006, NFR-003, CON-001, RISK-010, RISK-014, VER-019 | Planner records cannot sit in the shared backups (30-day window, SRC-034, docs/runbooks/restore.md); separates separate-store, sealed-record and rolling-backup designs; sets the Anthropic keeping limit |
| D2 | Anthropic's keeping period written into signed terms and ending within 31 days of the last visit, before launch | LP-P7, BR-009, CON-003, RISK-009, VER-028 | The early check; decides which Anthropic arrangement and requires every request to be made no later than the visit it serves |
| D3 | Inside the one platform; nothing else changes; every existing test and build check passes unchanged unless a packet allows it | CON-001, CON-002, VER-013 | Favours new modules over edits; the deploy-files test fixes the services to db, web, worker and caddy (designer read at caa931d8), so any new service needs an explicit allowance |
| D4 | Slow Claude replies (up to about 60 seconds, NFR-002) must not block sign-in, group buying or SMS sending | NFR-002, CON-001, FR-012 | The web process runs 2 workers with a default 30-second timeout and the worker is one loop sending SMS every minute (designer read); decides where the call is made |
| D5 | Every number comes from checked, signed-off rules; production never runs an unchecked rule or shows an "approximate" label | BR-002, BR-009, FR-014, FR-016, RISK-002, RISK-008, VER-016, VER-028 | Decides rule storage and how sign-off is enforced; harm reports must be traceable to the rule version |
| D6 | AI text is checked: 100 percent of bad texts withheld and at most 1 in 10 good texts withheld, in English and Swahili, numbers in figures, words and mixed forms | FR-003, NFR-006, RISK-003, RISK-007, RISK-012, RISK-013, VER-023 | Separates fixed rule-based checks from model-based reviews (repeatability, cost) |
| D7 | Monthly AI cost never passes KES 25,000; the pause message, not an error, at the cap | BR-006, FR-008, NFR-005, RISK-006 | Requires a check before every request that holds even with many plans at once |
| D8 | Only a person's page load through the link is a visit; previews, help openings, openings after deletion and restores are not; no chat-app names in code | FR-004, Q-060, CON-002, RISK-005, VER-004 | Separates structural (button press) from list-based (preview signatures) detection |
| D9 | No name or phone kept; rights apply; komy sees counts only | BR-005, BR-007, FR-011, FR-013, VER-020, VER-022 | The private link is the only proof of ownership; decides the rights route |
| D10 | A written, lawyer-checked exception lets Claude handle answers outside Kenya, while the platform's component check fails any personal-data component outside Kenya | BR-007, RISK-009, SRC-032, VER-028 | Decides how the exception appears in the inventory without hiding Claude |
| D11 | komy is solo, non-technical, on a tablet; operations must stay small | SRC-008, A-003 | Penalises options needing new consoles, manual daily steps or hand-entered numbers |
| D12 | Data policy: no personal data in model context during planning; test copies hold made-up data only | CON-004, MANIFEST data handling policy | Spikes that call Claude use made-up inputs only |

## Paths considered
| Path | Considered? | Summary | Decision record |
| --- | --- | --- | --- |
| Do nothing | yes, and out | No planner; farmers keep asking komy weekly (SRC-006). Fails GOAL-001; kept as each DEC's defer consequence | n/a (each DEC's Defer/status quo) |
| Process change | yes, partly | komy answering farmers by hand stays the fallback when inputs do not fit (FR-009) or a plan is lost (RISK-014); rights requests through the privacy contact are compared in DEC-009; a manual reading of the inventory report is compared in DEC-010 | DEC-009, DEC-010 |
| Reuse existing | yes, in | The platform's module pattern, guarded manager, build-check patterns (including the money-path pattern for AI text), alert channel, job list, East Africa Time clock, and the separate-store precedent of the deletion ledger; from I-001: language in the page address with a two-language catalogue, Swahili first (I-001 DEC-008, ADR-008), no visitor address written in our logs with time-limited log retention (I-001 DEC-005, ADR-005), and anonymous counter rows (I-001 DEC-003, ADR-003) for the monthly counts | DEC-002, DEC-003, DEC-007, DEC-010 |
| Buy | yes, mostly out | Claude itself is bought (CON-003; DEC-001). A hosted AI-safety or moderation service for the text check is out: it would send farmers' plans to a second outside company (CON-003, D1). Claude through a cloud company instead of Anthropic is out of these options: farmers' answers would go to that company, which CON-003 and Q-061 do not cover (a new decision for komy if the early check fails) | DEC-001 |
| Configure | yes, in | Anthropic account keeping setting and spend limit; web process threads and timeout through environment settings; production host settings that keep the planner database out of snapshots | DEC-001, DEC-003, DEC-004, DEC-005 |
| Build | yes, in | Planner module, rules tables and loader, text check with a two-language number reader, cost hold, two-step plan page, rights page, inventory exception path | DEC-002 to DEC-010 |

Also considered and out, with the reason:
- Shortening the platform-wide backup window to about one day: would change
  how the rest of the platform is backed up and restored (CON-001) and break
  its 1-hour recovery point over 30 days (DEC-003 "Why now").
- Calling Claude inside the existing background worker: delays SMS sending
  and chick-evening checks by up to a minute per plan (D4; DEC-004).
- Planner tables in the shared database marked as not written to the
  recovery log: whether host backups and snapshots still copy them depends on
  a host not yet chosen (LP-1), and a raw copy of the files would still be a
  copy; too uncertain for a "no copy anywhere" promise (DEC-003).
- Claude writing no numbers at all, with every number only in
  platform-drawn tables: safer, but NFR-006's good-text set requires correct
  numbers written in words to be shown, so this would need a requirements
  reopen; DEC-007 Option A keeps the idea as an instruction to Claude (write
  rule numbers as slots the platform fills) without changing the measure.

## Spikes
Each spike is timeboxed, uses made-up data only (D12), and has a result
that can prove a recommendation wrong. The research questions RQ-001 and
RQ-002 are above.

| Spike | Question (falsifiable) | Timebox | Invalidates if false |
| --- | --- | --- | --- |
| SPIKE-001 (= RQ-001, researcher) | Does a published Anthropic arrangement end every kept copy of an API request, including reserved longer keeping, within 31 days of the request? | 2 hours | DEC-001 options; LP-P7; the planner's launch |
| SPIKE-002 Swahili and English number reader | Over 100 made-up plan sentences per language with numbers in figures, words, mixed forms and amount words (for example "mia tatu na hamsini", "5 hundred", "nusu"), does a rule-based reader find and value 100 percent of numbers, with no false numbers in 50 number-free sentences? | 1 day | DEC-007 Option A; NFR-006 feasibility |
| SPIKE-003 Cost and time per plan | With made-up inputs in both languages on a test copy, what are the word-pieces read and written, the cost at RQ-002 prices and the reply time for a preliminary plan and a final design, over 20 runs each? Is the 95th-percentile time within 60 seconds? | 3 hours | DEC-005 hold size; DEC-004 timeout; NFR-002 |
| SPIKE-004 Web process under threads | With the web process given threads and a 90-second timeout through environment settings only (compose file unchanged), does the full existing test suite pass, and on the hosted test copy do sign-in and group-buying pages answer within 2 seconds while 4 made-up planner requests wait on a stand-in that delays 60 seconds? | 3 hours | DEC-004 Option A (fall back to Option B) |
| SPIKE-005 Planner addresses in logs | On the hosted test copy, after opening, pressing, expiring and mistyping made-up plan links, does any log we control (container output, front door, web server, Django's request and error logging) hold a plan link address? (Designer background knowledge, unverified: Django logs the address of pages that are not found, so expired or wrong links must not answer "not found".) | 2 hours | the Gate 4 log design for BR-005; DEC-008 page design |
| SPIKE-006 Host snapshots and the planner database | On the production host chosen at LP-1, can the planner database run with no backup, no recovery archive and no disk snapshot, and can that be shown to an inspector (VER-019)? | 2 hours, once the host is chosen | DEC-003 Option A on that host |

## Questions proposed (for the lead to record)
| Id | Question | Class | Answer owner | Why it matters |
| --- | --- | --- | --- | --- |
| PQ-62 | Only if DEC-003 Option B is preferred: does a sealed copy of a plan that nobody can open without the farmer's link count as "no copy" for the Q-058 promise, given that sealed copies would stay in backups up to about 61 days? The Kenyan lawyer would check this reading at LP-P4. | blocking for DEC-003 Option B only | data-owner | Option B narrows the plain words of Q-058 b; the lead may judge it a requirements reopen |
| PQ-63 | Does the sponsor allow, under CON-001, a small change to one existing platform file, apps/ops/inventory.py, so the component check can show Claude as "allowed by exception" (DEC-010 Option A)? And, only if DEC-004 falls back to Option B, a change to the existing deploy-files test to add a planner web service? | blocking for DEC-010 Option A (and DEC-004 Option B) | sponsor | CON-001 allows existing-file and test changes only when a packet says so explicitly |
| Q-024 (recorded, open) | When the monthly cap is reached, can farmers who already have a preliminary plan still confirm and get their final design? | ask before Gate 4 | sponsor | Sets the pause rule in DEC-005's design |
| Q-030 (recorded, open) | Must the vet or livestock officer re-check later changes to the fixed rules? | ask before Gate 4 | product-owner | DEC-006 assumes "yes" (no unchecked table runs); a "no" would need a new approval path |
| Q-028 (recorded, open) | Is there a limit of plans per day, per device or overall? | ask before Gate 4 | sponsor | Sizes DEC-004's planner limit and RISK-006's treatment |

## Decision records
| DEC | Choice | Owner | Recommendation (agent's, with confidence) |
| --- | --- | --- | --- |
| DEC-001 | Which arrangement with Anthropic carries planner requests | data-owner | Standard commercial API terms on the shortest keeping setting, provided RQ-001 shows every kept copy ends within 30 days of the request; else a zero-retention arrangement (low; present after RQ-001) |
| DEC-002 | How the planner's code sits inside the platform | architect | A new module in the same project reusing shared building blocks, as I-001 does (high) |
| DEC-003 | Where planner records are kept so no copy outlives 31 days | data-owner | A separate planner database with no backup, archive or snapshot (medium) |
| DEC-004 | How and where Claude is called | architect | In the farmer's own request, in the existing web process with threads, a longer timeout and a planner limit (medium, SPIKE-004) |
| DEC-005 | How the monthly cap is kept | sponsor | Hold the most a request can cost, settle to actual, plus Anthropic's own spend limit (medium) |
| DEC-006 | How checked rules are stored, versioned and signed off | product-owner | Readable rule tables kept with the code, fingerprinted, with sign-off records the system enforces (medium) |
| DEC-007 | How the AI text check works | risk-owner | Fixed rule-based check: structured reply, every number read and compared, reviewed word lists (medium, SPIKE-002) |
| DEC-008 | How a person's visit is told from a preview or help opening | data-owner | "Open my plan" button; only the press counts; separate help button (high) |
| DEC-009 | How a farmer with no name on file uses his rights | data-owner | The link is the proof: plan page shows what is kept and offers immediate deletion (high) |
| DEC-010 | How the Kenya-only component check records the Claude exception | data-owner | Extend the check to accept a recorded exception, shown on the report (medium; needs PQ-63) |

How the recommendations fit together: DEC-003 Option A works with every
DEC-004 option; DEC-003 Option B would force DEC-004 to an in-request call
and needs PQ-62. DEC-004 Option A keeps every Claude request inside a
farmer's visit, which is what DEC-001's 30-day margin relies on. DEC-005's
cost records and the FR-010, FR-012 and FR-014 counts live in the platform
database, not the planner database, so they survive planner deletion and a
lost planner database.

## Reuse of I-001 and avoiding conflict with it
- Reused unchanged: language in the page address with a two-language
  catalogue, Swahili first (I-001 DEC-008, ADR-008); no visitor address
  written on purpose and time-limited retention of every log we control
  (I-001 DEC-005, ADR-005), which meets the planner's 7-day address limit;
  anonymous daily counter rows (I-001 DEC-003, ADR-003) as the pattern for
  FR-010, FR-012 and FR-014 counts.
- Shared files both initiatives change: the public front page
  (templates/web/landing.html) gets I-001's "Learn" link and I-002's "Farm
  planner" link; the navigation (templates/web/_nav.html) gets both tabs;
  the worker's job list (apps/core/jobs.py) gets jobs from both. Gate 4 and
  the delivery map must order these edits so neither initiative undoes the
  other, and each initiative's CON-001 allowance covers only its own link
  and tab.
- I-001's launch-day setting (I-001 DEC-009, DEC-011) does not govern the
  planner: the planner goes public only when LP-P1 to LP-P7 are recorded
  (BR-009). Gate 4 designs the planner's own production switch, off until
  VER-028 passes.
- I-001's reader pages set no cookie; the planner's button forms (DEC-008,
  DEC-009) may need the platform's form-protection cookie. Gate 4 decides
  this for planner pages only, without changing I-001 pages.

## Notes for Gate 4 (no decision needed now)
- Logs must never hold a plan link (BR-005). Expired, deleted or mistyped
  links should answer with a normal page, not "not found", so the web
  framework does not log the address (SPIKE-005).
- The planner writes no answer, plan text or link into the platform's event
  log, which keeps entries 3 years (SRC-033).
- The planner database is a new personal-data component in Kenya and is
  declared in the inventory configuration (DEC-003, DEC-010).
- The Claude model is a reversible choice delegated to Gate 4, measured by
  SPIKE-003 for cost and time and by the NFR-006 test set for Swahili
  quality; any change reruns the test set (NFR-006).
- A web client library becomes the platform's first outbound library
  besides SMS (SRC-015); its name must not match the money-path build
  pattern, and the dependency is listed in requirements.txt.

## Readiness for options review
- Structural check: `scripts/pex/verify-design.sh --decisions
  .discovery/I-002/decisions` passes for DEC-001 to DEC-010.
- Ready for options review now: DEC-002 to DEC-010.
- DEC-001 should be reviewed with this set but presented to komy only after
  RQ-001 is recorded as evidence; its confidence is low until then.
- Before Gate 4 approval: RQ-001 done; PQ-63 answered if DEC-010 Option A
  (or DEC-004 Option B) is chosen; PQ-62 only if DEC-003 Option B is
  preferred; Q-024, Q-028 and Q-030 asked; SPIKE-002 and SPIKE-004 done.
