# Options analysis

> **Re-check against requirements v012 (2026-12-01).** komy approved
> requirements v012
> (sha256:e4247b602d1fe8c577638dadef2d96931ffaf100fb3d6664a5b322f2f6305ef9)
> after the Gate 3 decisions were made. v012 changes FR-008 (money set
> aside for every final design within the exact cap, release on a failed
> start, re-valuation at a rate change, remakes), FR-012 (lasting refusals
> including used-up credit, HTTP 403 and any refusal not in the short
> list), FR-014 (harm pause over final designs, held results, remakes,
> notices, komy's finding record), new FR-017 (re-checks by the vet and the
> fundi or quantity surveyor), new FR-018 (daily limits), VER-019 and
> VER-028 (Q-067 record set) and OUTCOME-001. Each decided record was
> re-read against v012; the result is under "Re-check against v012" below.
> One record no longer fits: **DEC-013 is replaced by the new proposal
> DEC-017** (Supersedes: DEC-013). Every other decided record still fits.
> The rest of this file is the Gate 3 analysis against v006 and is kept as
> written; its decision drivers D7 and D13 are read with the v012 wording
> of FR-008 and FR-012.
>
> Author: system designer. Decision drivers come first, technologies second.
> Each material choice is a `decisions/DEC-NNN.md` record, proposed with
> `pex.sh propose`. Once proposed, a decision record is append-only: a
> revision is a new DEC that names the one it supersedes.
>
> Inputs: approved requirements v006
> (sha256:6661835ac6f99c5a4c8344f7e1c8b6668041827d299ab9ae1b96447275654d0d),
> its evidence SRC-001 to SRC-040 (SRC-037 and SRC-038 are the researcher's
> answers to RQ-001 and RQ-002 below), komy's answer Q-064 a recorded in
> MANIFEST.md at the v006 approval, the execution repository read by the
> designer with `git show` at base SHA
> caa931d839459d1e98657627053669b0752766c0, and I-001's approved design v003
> (decided DEC-001 to DEC-011), reused where it applies. No decision here is
> taken: every `Human decision` field is empty. Profile sensitive;
> `sensitive_workflows=fail-closed`, so planning continues but the handoff
> to the building team stays blocked until the project enables sensitive
> work.
>
> Revision after the Gate 2 reopen: v004 was invalidated and v006 approved.
> DEC-001, DEC-004, DEC-005 and DEC-009 rested on the withdrawn first Q-061
> answer or on unverified Anthropic facts, so each is replaced by a new
> record that names it in `Supersedes` (table below). The originals stay
> unchanged as records. DEC-002, DEC-003, DEC-006, DEC-007, DEC-008 and
> DEC-010 were re-checked against v006 and still fit.
>
> Designer background knowledge is labelled "unverified" wherever it is used
> and is never cited as evidence; the research questions below turn it into
> evidence or refute it.

## In plain words, for komy
The research is back. Anthropic, the company behind Claude, keeps its own
copy of what we send, and no arrangement Anthropic offers can make every
copy disappear within 31 days (items its safety systems flag can be kept up
to 2 years). You therefore decided that your 31-day promise covers only the
platform, that the notice tells farmers honestly what Anthropic keeps, and
that Anthropic's normal 30-day keeping is acceptable, with "zero retention"
something you may ask for without the launch waiting for it.

So the Anthropic question is now small: do you ask Anthropic for zero
retention now, or not for now. Below are the choices, each with a
recommendation you may follow or not.

| DEC | The choice, plainly | Recommended (designer's view) |
| --- | --- | --- |
| DEC-011 (replaces DEC-001) | Whether to ask Anthropic for zero retention now | Launch on the normal 30-day keeping and ask for zero retention now, in parallel; switch only if Anthropic says yes in writing, and only with the new notice sentence ready |
| DEC-002 | How tightly the planner's code is tied to the rest of the website | A new part of the same website that reuses the same building blocks as the blog and academy |
| DEC-003 | Where plans are stored so the platform keeps no copy after 31 days, without touching the platform's 30-day backups | A separate small planner database with no backups at all; if it is ever lost, farmers simply start again |
| DEC-012 (replaces DEC-004) | Where the website waits for Claude, so a slow reply or a refusal never blocks sign-in or orders | Inside the farmer's own page visit, with the website given more "hands" and a limit on plans at once |
| DEC-013 (replaces DEC-005) | How the KES 25,000 a month limit is kept, and whether to set a limit at Anthropic too | Set aside the most a plan could cost before asking Claude, settle to the real cost after, and set a limit at Anthropic clearly above yours, only as a safety net |
| DEC-006 | Where the vet's and fundi's checked tables live | As tables kept with the code; the system refuses to run any table that lacks its signed check and your approval |
| DEC-007 | How Claude's words are checked before a farmer sees them | A fixed rule-based check that finds every number however written and compares it with the checked tables, and stops listed words |
| DEC-008 | How a real visit is told apart from a chat app's link preview | The link opens a light page with an "Open my plan" button; only the button press counts |
| DEC-014 (replaces DEC-009) | How a farmer with no name on file sees or deletes his data | His link is the proof: the plan page shows what is kept, says plainly what Anthropic keeps, and has "Delete my plan now" |
| DEC-010 | How the platform's "Kenya only" safety check treats Claude | Claude is listed honestly and marked "allowed by your lawyer-checked exception" |

All ten current records can be presented now. DEC-001, DEC-004, DEC-005
and DEC-009 are not presented: each is superseded by its replacement once
the replacement is proposed and komy, as that record's owner, confirms the
supersession.

## Research done and still open
**RQ-001 (done: SRC-037, medium; its "no" conclusion high).** No published
Anthropic arrangement ends every kept copy of an API request within 31
days: flagged items up to 2 years, legally required copies with no stated
end, whatever the arrangement. Standard keeping is 30 days; Legacy zero
data retention keeps nothing after the reply apart from those exceptions,
is requested through Anthropic's sales team, and has unpublished
eligibility. This led to the Gate 2 reopen and, here, to DEC-011.

**RQ-002 (done: SRC-038, high).** Prices per model, the organization and
workspace spend limits, their refusals, the tier caps and the UTC month.
Feeds DEC-013 and SPIKE-003.

**RQ-003 (open; timebox 1 hour; researcher; Anthropic's own published
pages only; no prohibited content).** Answers review-006's observation on
LP-P7 (b)(i). Quote with retrieval dates:
1. whether an ordinary organization (no zero data retention) sees a "Data
   retention" page or any setting naming "Standard data retention
   (30-day retention)" in the Claude Console, and if so where; and what
   the Console shows that tells an ordinary organization from a
   zero-retention one (for example the Programs page or the privacy
   settings page);
2. the commercial data retention article on privacy.claude.com that
   SRC-037 could not reach: the standard keeping period for API requests
   and replies, what the 30 days count from, and how it squares with the
   API documentation's "not retained by default";
3. whether a change from standard keeping to zero retention affects
   requests sent before the change;
4. whether Anthropic's data processing addendum says how Anthropic helps
   a customer answer a person's request to see or delete his data (for
   DEC-014 and the lawyer's LP-P4 check; the lawyer, not the researcher,
   judges what Kenyan law needs).
What it falsifies: if item 1 shows ordinary organizations do see the
setting, the record below simplifies to a Console capture; if item 2
shows ordinary traffic is not kept at all, komy's notice sentence
overstates Anthropic's keeping (the safe direction) and the LP-P7 (b)(v)
truth check takes it to komy and the lawyer.

**RQ-004 (open; timebox 1 hour; researcher; after RQ-003; Anthropic's own
published error documentation only).** Answers review-006's observation on
FR-012 (c). Quote with retrieval dates the HTTP status, error type, any
`error.details.error_code` and the opening words of the message Anthropic
returns for:
1. an API key that is wrong, revoked or deleted ("key not accepted");
2. a key whose workspace is archived or lacks permission;
3. a suspended or disabled organization ("account suspended");
4. prepaid credit used up or a billing failure;
5. overload, server error and an ordinary rate limit (with `retry-after`),
   so short failures are told apart from lasting refusals;
6. the full list of `error.details.error_code` values, if published.
Designer background knowledge, unverified and not evidence: Anthropic's
error list includes 401 `authentication_error` for a key problem, 403
`permission_error`, a billing-related error, 429 `rate_limit_error`, 500
`api_error` and 529 `overloaded_error`; no published form specific to a
suspended account is known to the designer.
What it falsifies: if no published form exists for a suspended account,
alert (c) for that case can only be tested against whatever form RQ-004
finds closest, and the lead decides whether FR-012's oracle needs a
clarification. If item 4 shows a lasting "credit used up" refusal, PQ-68
below applies.

## How standard keeping is shown (LP-P7 (b)(i), review-006 observation)
The requirements name the Console setting "Standard data retention
(30-day retention)" as the record for standard keeping, but SRC-037 found
that setting described only for zero-retention organizations, so an
ordinary organization may not show it. Designer proposal, for komy as
data-owner to confirm (PQ-67): for standard keeping on an ordinary
organization, komy's dated LP-P7 (b)(i) record consists of
1. the Commercial Terms version and date komy accepted, with the DPA they
   include (this is LP-P7 (a));
2. a dated capture of the production organization's Console privacy or
   data-retention page showing "Standard data retention (30-day
   retention)" for the planner workspace if the Console shows it; if it
   does not (RQ-003 item 1), a dated capture of the page that shows no
   zero-retention arrangement is active, together with komy's statement
   that Anthropic has granted no zero retention in writing;
3. a dated copy of Anthropic's live retention page stating standard
   keeping, taken on the day of the check (this also serves LP-P7 (b)(v));
4. the name of the planner workspace and the statement that the
   planner's key belongs to it (DEC-011).
VER-019 and VER-028 then inspect this record set. If the lead judges that
VER-019's wording requires the Console setting itself, that wording needs
a small clarification through the lead; komy's rule (exactly one of the
two arrangements) does not change.

## Decision drivers
Each driver names the requirement ids it comes from and why it separates
the options.

| # | Driver | From | Why it decides between paths |
| --- | --- | --- | --- |
| D1 | No copy of a plan anywhere in the platform (planner records, backups, recovery archive, logs) more than 31 days after the last visit; the platform's shared 30-day backups and restore stay unchanged | BR-005, FR-006, NFR-003, CON-001, RISK-010, RISK-014, VER-019 | Planner records cannot sit in the shared backups (30-day window, SRC-034, docs/runbooks/restore.md); separates separate-store, sealed-record and rolling-backup designs (DEC-003) |
| D2 | Anthropic's copy is outside the 31-day promise and is stated honestly: production uses exactly one of standard 30-day keeping or zero retention granted in writing; the notice sentence matches the arrangement in use and is true for its terms, model and features; no komy-owned store for Anthropic | BR-007, BR-009, FR-011, CON-003, RISK-009, RISK-015, VER-019, VER-020, VER-028 (Q-061, Q-064, Q-065, Q-066) | Decides whether to apply for zero retention, rules out Files, Batch and Covered Models, and requires the notice sentence to be chosen by the recorded arrangement (DEC-011, DEC-014) |
| D3 | Inside the one platform; nothing else changes; every existing test and build check passes unchanged unless a packet allows it | CON-001, CON-002, VER-013 | Favours new modules over edits; the deploy-files test fixes the services to db, web, worker and caddy (designer read at caa931d8), so any new service needs an explicit allowance |
| D4 | Slow Claude replies (up to about 60 seconds, NFR-002) and Anthropic refusals must not block sign-in, group buying or SMS sending; the farmer sees the busy message | NFR-002, CON-001, FR-012 | The web process runs 2 workers with a default 30-second timeout and the worker is one loop sending SMS every minute (designer read); decides where the call is made (DEC-012) |
| D5 | Every number comes from checked, signed-off rules; production never runs an unchecked rule or shows an "approximate" label | BR-002, BR-009, FR-014, FR-016, RISK-002, RISK-008, VER-016, VER-028 | Decides rule storage and how sign-off is enforced; harm reports must be traceable to the rule version |
| D6 | AI text is checked: 100 percent of bad texts withheld and at most 1 in 10 good texts withheld, in English and Swahili, numbers in figures, words and mixed forms | FR-003, NFR-006, RISK-003, RISK-007, RISK-012, RISK-013, VER-023 | Separates fixed rule-based checks from model-based reviews (repeatability, cost) |
| D7 | Monthly AI cost never passes KES 25,000 on East Africa Time months; the pause message, not an error, at the cap; Anthropic's own limit, in dollars on UTC months, can only be a second stop | BR-006, FR-008, NFR-005, RISK-006, SRC-038 | Requires a check before every request that holds even with many plans at once; decides whether and where a backstop is set at Anthropic (DEC-013) |
| D8 | Only a person's page load through the link is a visit; previews, help openings, openings after deletion and restores are not; no chat-app names in code | FR-004, Q-060, CON-002, RISK-005, VER-004 | Separates structural (button press) from list-based (preview signatures) detection |
| D9 | No name or phone kept; rights apply; komy sees counts only | BR-005, BR-007, FR-011, FR-013, VER-020, VER-022 | The private link is the only proof of ownership; decides the rights route |
| D10 | A written, lawyer-checked exception lets Claude handle answers outside Kenya, while the platform's component check fails any personal-data component outside Kenya | BR-007, RISK-009, SRC-032, VER-028 | Decides how the exception appears in the inventory without hiding Claude |
| D11 | komy is solo, non-technical, on a tablet; operations must stay small | SRC-008, A-003 | Penalises options needing new consoles, manual daily steps or hand-entered numbers |
| D12 | Data policy: no personal data in model context during planning; test copies hold made-up data only | CON-004, MANIFEST data handling policy | Spikes that call Claude use made-up inputs only |
| D13 | komy hears at once when Anthropic refuses for a reached limit or cap, a key not accepted or a suspended account, and when more than 1 plan in 4 a day is not made | FR-012, RISK-012, VER-021, SRC-038 | Lasting refusals must be recognised, never retried, and alerted; decides failure handling (DEC-012) and the backstop level (DEC-013) |

## Paths considered
| Path | Considered? | Summary | Decision record |
| --- | --- | --- | --- |
| Do nothing | yes, and out | No planner; farmers keep asking komy weekly (SRC-006). Fails GOAL-001; kept as each DEC's defer consequence | n/a (each DEC's Defer/status quo) |
| Process change | yes, partly | komy answering farmers by hand stays the fallback when inputs do not fit (FR-009) or a plan is lost (RISK-014); rights requests through the privacy contact are compared in DEC-014; a manual reading of the inventory report is compared in DEC-010; komy's application to Anthropic for zero retention is compared in DEC-011 | DEC-010, DEC-011, DEC-014 |
| Reuse existing | yes, in | The platform's module pattern, guarded manager, build-check patterns (including the money-path pattern for AI text), alert channel, job list, East Africa Time clock, and the separate-store precedent of the deletion ledger; from I-001: language in the page address with a two-language catalogue, Swahili first (I-001 DEC-008, ADR-008), no visitor address written in our logs with time-limited log retention (I-001 DEC-005, ADR-005), and anonymous counter rows (I-001 DEC-003, ADR-003) for the monthly counts | DEC-002, DEC-003, DEC-007, DEC-010 |
| Buy | yes, mostly out | Claude itself is bought from Anthropic (CON-003; DEC-011). A hosted AI-safety or moderation service for the text check is out: it would send farmers' plans to a second outside company. Another AI company, or Claude bought through a cloud company, is out: CON-003 and the allowed provider "anthropic" permit only Anthropic's Claude, so either needs komy to reopen the requirements. Anthropic's Enterprise Frontier Safeguards is out (Q-066) | DEC-011 |
| Configure | yes, in | Anthropic organization: a planner workspace and key, its keeping arrangement and a spend limit; web process threads and timeout through environment settings; production host settings that keep the planner database out of snapshots | DEC-003, DEC-011, DEC-012, DEC-013 |
| Build | yes, in | Planner module, rules tables and loader, text check with a two-language number reader, cost hold, refusal handling and alerts, two-step plan page, rights page, inventory exception path | DEC-002 to DEC-014 (current records) |

Also considered and out, with the reason:
- Shortening the platform-wide backup window to about one day: would change
  how the rest of the platform is backed up and restored (CON-001) and break
  its 1-hour recovery point over 30 days (DEC-003 "Why now").
- Calling Claude inside the existing background worker: delays SMS sending
  and chick-evening checks by up to a minute per plan (D4; DEC-012).
- Anthropic's Batch service: half price, but asynchronous, kept 29 days and
  not available under zero retention (SRC-037, SRC-038; DEC-012).
- Waiting for zero retention before launch: komy chose Q-065 a, not b; a
  requirements reopen (DEC-011).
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
that can prove a recommendation wrong. The research questions are above.

| Spike | Question (falsifiable) | Timebox | Invalidates if false |
| --- | --- | --- | --- |
| SPIKE-001 (= RQ-001) | Done: SRC-037. No published arrangement ends every copy within 31 days | done | led to the Gate 2 reopen and DEC-011 |
| SPIKE-002 Swahili and English number reader | Over 100 made-up plan sentences per language with numbers in figures, words, mixed forms and amount words (for example "mia tatu na hamsini", "5 hundred", "nusu"), does a rule-based reader find and value 100 percent of numbers, with no false numbers in 50 number-free sentences? | 1 day | DEC-007 Option A; NFR-006 feasibility |
| SPIKE-003 Cost and time per plan | With made-up inputs in both languages on a test copy, using non-Covered models only (DEC-011), what are the word-pieces read and written, the cost at SRC-038 prices and the reply time for a preliminary plan and a final design, over 20 runs each? Is the 95th-percentile time within 60 seconds? | 3 hours | DEC-013 hold size and backstop level; DEC-012 timeout; NFR-002 |
| SPIKE-004 Web process under threads | With the web process given threads and a 90-second timeout through environment settings only (compose file unchanged), does the full existing test suite pass, and on the hosted test copy do sign-in and group-buying pages answer within 2 seconds while 4 made-up planner requests wait on a stand-in that delays 60 seconds? | 3 hours | DEC-012 Option A (fall back to Option B) |
| SPIKE-005 Planner addresses in logs | On the hosted test copy, after opening, pressing, expiring and mistyping made-up plan links, does any log we control (container output, front door, web server, Django's request and error logging) hold a plan link address? (Designer background knowledge, unverified: Django logs the address of pages that are not found, so expired or wrong links must not answer "not found".) | 2 hours | the Gate 4 log design for BR-005; DEC-008 page design |
| SPIKE-006 Host snapshots and the planner database | On the production host chosen at LP-1, can the planner database run with no backup, no recovery archive and no disk snapshot, and can that be shown to an inspector (VER-019)? | 2 hours, once the host is chosen | DEC-003 Option A on that host |

## Questions
| Id | Question | Class | Answer owner | Why it matters |
| --- | --- | --- | --- | --- |
| PQ-67 (proposed) | For standard keeping on an ordinary Anthropic organization, may komy's LP-P7 (b)(i) record be the set under "How standard keeping is shown" (accepted terms, a dated Console capture showing the setting or showing no zero retention active, komy's statement that no grant exists, a dated copy of Anthropic's live retention page, the planner workspace name)? | non-blocking; before Gate 4 approval | data-owner | VER-019 and VER-028 could otherwise fail for a reason unrelated to komy's rule (review-006 observation); the lead decides whether VER-019's wording needs a clarification |
| PQ-68 (proposed, only if RQ-004 finds a lasting "credit used up" or billing refusal) | Should FR-012 alert (c) also fire at once when Anthropic refuses because prepaid credit is used up or billing failed? Today such a refusal counts only toward the daily 1-in-4 share (b), and the oracle says (c) fires "on no other answer" | non-blocking; before Gate 4 approval | risk-owner | Such a refusal lasts until komy acts, the same reason (c) exists; a "yes" changes FR-012's oracle, which the lead may treat as a requirements change |
| Q-062 (recorded, open) | Does a sealed copy nobody can open without the farmer's link count as "no copy" under Q-058 b? | non-blocking; only if DEC-003 Option B | data-owner | Option B narrows the plain words of Q-058 b |
| Q-063 (recorded, open) | May the Kenya-only component check be extended for a recorded exception, and, if needed, the deploy-files test be changed, as exceptions to CON-001? | non-blocking; only if DEC-010 Option A or DEC-012 Option B | sponsor | CON-001 allows existing-file and test changes only when a packet says so |
| Q-064 (answered a) | If Anthropic grants zero retention, the notice states that shorter period | answered | data-owner | DEC-011 Option A needs that sentence written, translated and checked before any switch |
| Q-024 (recorded, open) | When the monthly cap is reached, can farmers who already have a preliminary plan still confirm and get their final design? | ask before Gate 4 | sponsor | Sets the pause rule in DEC-013's design |
| Q-030 (recorded, open) | Must the vet or livestock officer re-check later changes to the fixed rules? | ask before Gate 4 | product-owner | DEC-006 assumes "yes" (no unchecked table runs); a "no" would need a new approval path |
| Q-028 (recorded, open) | Is there a limit of plans per day, per device or overall? | ask before Gate 4 | sponsor | Sizes DEC-012's planner limit and RISK-006's treatment |

## Decision records
| DEC | Choice | Owner | State in this set | Recommendation (agent's, with confidence) |
| --- | --- | --- | --- | --- |
| DEC-001 | Which arrangement with Anthropic, so its copy is gone within 31 days | data-owner | **superseded by DEC-011** (written on the withdrawn Q-061 answer) | not presented |
| DEC-002 | How the planner's code sits inside the platform | architect | current; re-checked, unchanged | A new module in the same project reusing shared building blocks, as I-001 does (high) |
| DEC-003 | Where planner records are kept so the platform keeps no copy after 31 days | data-owner | current; re-checked, still needed for the platform's promise | A separate planner database with no backup, archive or snapshot (medium) |
| DEC-004 | How and where Claude is called | architect | **superseded by DEC-012** (relied on Anthropic's copy being inside the promise) | not presented |
| DEC-005 | How the monthly cap is kept | sponsor | **superseded by DEC-013** (unverified Anthropic facts; no UTC month or refusal alerts) | not presented |
| DEC-006 | How checked rules are stored, versioned and signed off | product-owner | current; re-checked, unchanged | Readable rule tables kept with the code, fingerprinted, with sign-off records the system enforces (medium) |
| DEC-007 | How the AI text check works | risk-owner | current; re-checked, unchanged | Fixed rule-based check: structured reply, every number read and compared, reviewed word lists (medium, SPIKE-002) |
| DEC-008 | How a person's visit is told from a preview or help opening | data-owner | current; re-checked, unchanged | "Open my plan" button; only the press counts; separate help button (high) |
| DEC-009 | How a farmer with no name on file uses his rights | data-owner | **superseded by DEC-014** (told the farmer Anthropic's copy ends "within the agreed period") | not presented |
| DEC-010 | How the Kenya-only component check records the Claude exception | data-owner | current; re-checked, unchanged | Extend the check to accept a recorded exception, shown on the report (medium; needs Q-063) |
| DEC-011 | Which Anthropic keeping arrangement the planner launches on, and whether to apply for zero retention now | data-owner | new; supersedes DEC-001 | Launch on standard 30-day keeping and apply for zero retention now; switch only on a written grant and with the Q-064 sentence approved (medium) |
| DEC-012 | How and where Claude is called, including refusals | architect | new; supersedes DEC-004 | In the farmer's own request, in the existing web process with threads, a longer timeout and a planner limit; lasting refusals never retried and alerted (medium, SPIKE-004) |
| DEC-013 | How the monthly cap is kept, and the Anthropic-side limit | sponsor | new; supersedes DEC-005 | Hold the most a plan can cost, settle to actual, plus a spend limit on the planner workspace about a quarter above the cap as a backstop (medium) |
| DEC-014 | How a farmer with no name on file uses his rights | data-owner | new; supersedes DEC-009 | The link is the proof: plan page shows what is kept, repeats the sentence about Anthropic, and offers immediate deletion (high) |
| DEC-017 | How the cap keeps money set aside for every final design, re-values it at a rate change and pays for remakes (v012) | sponsor | new after the v012 re-check; supersedes DEC-013 | One money ledger in the platform database under random references, amounts in dollars re-valued at every check, hourly tidy-up; DEC-013's backstop kept (medium) |

How the recommendations fit together: DEC-003 Option A works with every
DEC-012 option; DEC-003 Option B would force DEC-012 to an in-request call
and needs Q-062. DEC-011 gives the planner its own Anthropic workspace,
which DEC-013 uses for the backstop limit and LP-P7 (b) uses for its
record. DEC-012 and DEC-013 share one refusal handling: lasting refusals
show the busy message, are never retried and raise FR-012 alert (c).
DEC-013's cost records and the FR-010, FR-012 and FR-014 counts live in the
platform database, not the planner database, so they survive planner
deletion and a lost planner database. DEC-014's plan page shows the same
sentence about Anthropic that the notice shows, chosen by the arrangement
recorded under LP-P7 (b) (DEC-011).

Re-check of the unchanged records against v006: DEC-002, DEC-006, DEC-007,
DEC-008 and DEC-010 cite nothing that v006 changed (DEC-007 Option B still
sends the text to Anthropic a second time under the same terms, which v006
allows). DEC-003 cites Q-058 b and Q-056, which v006 keeps for the
platform's own copies; its options never relied on Anthropic's copy. The
new evidence would add citations to some of them (for example RISK-015
for DEC-010) but changes no option, pro, con or recommendation, so they
are not re-proposed.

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
  DEC-014) may need the platform's form-protection cookie. Gate 4 decides
  this for planner pages only, without changing I-001 pages.

## Notes for Gate 4 (no decision needed now)
- Logs must never hold a plan link (BR-005). Expired, deleted or mistyped
  links should answer with a normal page, not "not found", so the web
  framework does not log the address (SPIKE-005).
- The planner writes no answer, plan text or link into the platform's event
  log, which keeps entries 3 years (SRC-033).
- The planner database is a new personal-data component in Kenya and is
  declared in the inventory configuration (DEC-003, DEC-010).
- The Claude model is a reversible choice delegated to Gate 4 among
  models that are not Covered Models (DEC-011), measured by SPIKE-003 for
  cost and time and by the NFR-006 test set for Swahili quality; any change
  reruns the test set (NFR-006) and the LP-P7 (b)(v) truth check.
- Refusal forms for FR-012 (c): the spend-limit refusal (HTTP 400
  `invalid_request_error`, message starting "You have reached your
  specified API usage limits" or "... workspace API usage limits") and the
  tier-cap refusal (HTTP 429, `error.details.error_code`
  `enforced_spend_limit_reached`, no `retry-after`) are evidenced
  (SRC-038); the key-not-accepted and account-suspended forms come from
  RQ-004 before the tester's stand-in is specified.
- The notice sentence about Anthropic: review-006 notes that the plan text
  is generated by Anthropic, not "received". This is for the lawyer
  (LP-P4) and komy's truth check (LP-P7 b v); any change returns to komy.
  The design shows whichever approved sentence matches the recorded
  arrangement and needs no change either way.
- A web client library becomes the platform's first outbound library
  besides SMS (SRC-015); its name must not match the money-path build
  pattern, and the dependency is listed in requirements.txt.

## Re-check against v012
| DEC | Owner | Verdict | Reason |
| --- | --- | --- | --- |
| DEC-002 planner module inside the platform | architect | still fits | No v012 change touches the module boundary; new flows (held results, remakes, findings) live inside the planner module and komy's planner page |
| DEC-003 separate planner database, no backup | data-owner | still fits | Held results and the rule versions each result used are plan data and live with the plan; money and counts stay in the platform database as its consequences say. Where the per-plan set-aside is written is DEC-017's choice |
| DEC-006 rule tables as fingerprinted files with sign-off | product-owner | still fits | It was decided on the strict reading of Q-030, which komy then gave (and Q-075 for the fundi's list); FR-017's "dated re-check and approval naming the exact version" is its sign-off record; FR-014's "versions each result used" is its per-plan fingerprint. New consequence for the design approval brief, not a change of choice: a corrected table reaches production only by a release, so a harm pause after a rule is found wrong lasts until the building team releases the re-checked version (Q-079 a); named as RISK-210 |
| DEC-007 fixed rule-based check | risk-owner | still fits | Remakes pass the same check; the new notices are fixed texts the page adds, not Claude's text |
| DEC-008 "Open my plan" button | data-owner | still fits | FR-014 itself names DEC-008's button press as the only opening that starts a remake |
| DEC-010 inventory exception | data-owner | still fits | Nothing in v012 touches it |
| DEC-011 standard keeping, apply for zero retention | data-owner | still fits | VER-019 and VER-028 now use the Q-067 record set, which DEC-011 Option A's consequences already pointed to |
| DEC-012 Claude called in the farmer's request | architect | still fits | Remakes run in the farmer's "Open my plan" request and held results end in the request that started them, both within its design; FR-012's wider lasting list matches "lasting refusals never retried and alerted" (408, 409 and a 429 without `retry-after` now count as lasting, because FR-012's short list does not name them). Its consequence "SPIKE-004 must pass before Gate 4 is approved" was changed by komy himself as architect through Q-072 a (the building team's first job, stop-and-return); its fallback (Option B) is then decided back in planning, which matches the acknowledged "Option B is the fallback". The lead may still choose to re-propose it if a record-level change is wanted |
| DEC-013 hold and settle, backstop | sponsor | **no longer fits; superseded by DEC-017 (proposed)** | Decided on v006. Its text keeps the whole month on one row, says Q-024 would not change the choice, and offers an Option B (fixed charge, never settled) that FR-008 v012 rules out ("the hold is replaced by the request's actual cost"); it says nothing of set-asides, their release, carry-over, re-valuation or remakes |
| DEC-014 rights on the plan page | data-owner | still fits | "Delete my plan now" also releases the plan's set-aside (FR-008), a design consequence only |
| DEC-015 per-address count in memory | data-owner | still fits | FR-018 is built on it, with Q-073 accepting about 10 per address in practice; FR-018's rule that only shown starts count toward 5 is applied inside the in-memory counter |
| DEC-016 production switch | sponsor | still fits | Nothing in v012 touches it |

DEC-017 keeps DEC-013's backstop and its hold-and-settle idea, adds what
FR-008 v012 fixes, and asks one real question: where the money set aside
for each plan is written (Option A: a ledger in the platform database,
recommended, medium; Option B: with the plan in the planner database).
Decision drivers: D7 (exact cap, now with set-asides), D1 (what the
platform database and its backups may hold), D11 (no manual steps for
komy).

## Readiness for options review
- **v012 re-check (current):** to propose (lead, `pex.sh propose`):
  DEC-017. Then komy, as sponsor and DEC-013's owner, decides DEC-017 and
  confirms the supersession of DEC-013 (`pex.sh decision-supersede`). No
  other record needs re-deciding.
- Structural check: `scripts/pex/verify-design.sh --decisions
  .discovery/I-002/decisions` run on all fourteen records (result in the
  designer's reply).
- To propose (lead, `pex.sh propose`): DEC-011, DEC-012, DEC-013, DEC-014.
  Then komy, as each original's owner, confirms the supersessions
  (`pex.sh decision-supersede`): DEC-001 by DEC-011 (data-owner), DEC-004
  by DEC-012 (architect), DEC-005 by DEC-013 (sponsor), DEC-009 by DEC-014
  (data-owner).
- Ready for options review: DEC-002, DEC-003, DEC-006 to DEC-008, DEC-010
  to DEC-014.
- Before Gate 4 approval: RQ-003 and RQ-004 done; PQ-67 answered (and
  PQ-68 if RQ-004 finds a credit refusal); Q-063 answered if DEC-010
  Option A (or DEC-012 Option B) is chosen; Q-062 only if DEC-003 Option B
  is preferred; Q-024, Q-028 and Q-030 asked; SPIKE-002 and SPIKE-004 done.
