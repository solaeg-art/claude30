# Initiative brief

> Author: business analyst. Gate 1 framing, narrowed by the sponsor's split
> (SRC-014); frozen into the requirements bundle. Every statement below traces
> to a source in `01-stakeholders.md` (SRC-) or is marked `unknown` with a
> recorded question (Q-) or a proposed question (PQ-NN; the lead assigns the
> Q- id when it records it). Nothing here is decided by the analyst. Updated
> with komy's answers to Q-007 to Q-016, Q-019 and Q-022 to Q-026 (SRC-018,
> SRC-019, SRC-021, SRC-023), and the re-confirmed Q-019 and Q-024
> (SRC-024).

## Requester and context
komy, the solo owner of the existing Kenya poultry group-buying platform, who
holds all six capacities (sponsor, product-owner, architect, data-owner,
risk-owner, delivery-rep) per the recorded receipt (SRC-003). komy is
non-technical and works from a tablet (SRC-012). komy already runs the
SMS-first group-buying platform built under an earlier planning initiative
(SRC-004, SRC-005). komy reports that farmers ask komy questions every week
(SRC-015).

## Problem
In the requester's words, as narrowed by the sponsor's split (SRC-014): I-001
is "a public blog and web academy only": web pages, free, for any farmer in
Kenya, with no farmer details entered or kept and no building plans.

Restated plainly: farmers in Kenya ask komy questions every week (SRC-015),
and there is no public place on the platform where they can read answers and
learn for themselves. komy wants free public web pages (a blog and a learning
"academy") that anyone can read without signing in or giving any details,
without changing anything the group-buying platform does today.

Evidence and its limits: the weekly-questions answer (SRC-015) was given to
the question "who struggles today without such plans", asked before the
split. What farmers ask about, how komy answers today, and whether articles
would answer those questions are `unknown` (Q-017). komy's success target is
100 page visits a month across all blog and academy pages, not counting
visits made while komy is signed in, over the first 3 months after the pages go public (Q-007,
Q-019; SRC-018, SRC-021, SRC-024); komy confirmed after read-back that
"komy's own visits" means visits made while komy is signed in (SRC-024).

komy's answers that shape the scope (SRC-018, SRC-019): komy writes and
approves all content; the SMS tip content rule applies; the academy reuses
the SMS tips plus new lessons; pages in English and Swahili; pages link to
group buying; the blog and academy are built inside the main platform
as a new menu tab, one website, public only when the platform launches,
with test copies showing made-up articles only until then (Q-030 option
b, Q-012, Q-052; SRC-031, replacing the earlier separate-site and Droplet
test copy choices); general advice only, with all measurements and
building specifications kept in I-002 (later narrowed by Q-021 to building
measurements only; feed and water amounts allowed, SRC-026); visits counted anonymously only (no
cookies, no stored addresses, nothing identifying; a count per page per
day); products, brands, prices and other sites may be named, never a
group-buying supplier. The academy is mainly educational training videos
that komy uploads to YouTube, plus written lessons and the reused SMS tips
(Q-022, SRC-021). On video pages the YouTube player appears, and the video
loads, only after the reader taps play, and nothing goes to YouTube before
that tap; YouTube videos are allowed on the academy pages and are not a
banned integration (re-confirmed, SRC-024); there is no
video length limit; there will be videos in English and Swahili (Q-023 to
Q-026, SRC-023).

## Current state and evidence
- **No blog exists.** No blog page, model or address at the base SHA
  (SRC-007; confidence medium).
- **No public learning pages exist.** Without the normal party sign-in, only
  these are reachable today: the front page (with the first sign-in step),
  the sign-in steps, sign-out, health, the SMS webhook and the uptime
  callback (both need a secret in the address), and the built-in admin
  login page. The terms page needs a signed-in party (SRC-007; confidence
  medium).
- **"Academy" today means SMS tips, not web pages.** `apps/academy` holds
  short English and Swahili tips that komy writes and approves, sent by SMS
  on one weekday, limited to 3 SMS segments, under a content rule: "General
  husbandry only: no medicine, vaccine product, dose or diagnosis, and health
  problems are referred to a registered vet or para-professional" (Q-093 of
  the earlier initiative), which komy confirms at each approval (SRC-006;
  confidence medium). The SMS tips switch is off in Release 1 (SRC-013;
  confidence medium). A "consultant" attribute on tips stays empty until a
  later slice of the earlier initiative (SRC-006; confidence medium).
- **Farmers ask komy questions weekly** (SRC-015; confidence medium: the
  owner's own observation, no count or topic list).
- **No videos and nothing from other sites.** Pages today are
  self-contained, with inline styling and no script, and load nothing from
  another site (SRC-022; confidence medium). No explicit rule against
  third-party services was found beyond the no-integration constraints
  (SRC-009, SRC-012).
- **No visit counting exists.** The base SHA has no analytics or page-visit
  counting (SRC-017; confidence medium).
- **Cookies the platform can set today.** A sign-in session cookie (also
  created when an anonymous visitor submits the first sign-in step, which
  stores the entered phone in the session), a form-protection cookie (set
  when a page shows a form; the front page shows the sign-in form), and, by
  the web framework's default, a short-lived messages cookie when a page
  shows a one-time notice (used after accepting terms) (SRC-017; confidence
  medium: the messages point rests on the framework's documented default,
  not a run). Sessions are saved on every request when not empty (analyst's
  check of config/settings/base.py at the base SHA, SRC-017).

## Brownfield baseline
Repository: https://github.com/solaeg-art/kenya-poultry at base SHA
`caa931d839459d1e98657627053669b0752766c0`, inspected read-only. Provenance
(review 001, F-011): the researcher's repository evidence records were read
from the local working tree at 315ec4d, one commit after the base SHA,
because `git show` was not available to the researcher. That commit changes
only two runbooks, docs/runbooks/droplet-deploy.md and
docs/runbooks/hosted-staging.md (analyst's check), so SRC-008 may differ in
detail from the base SHA. The analyst's own checks (routes, build checks,
cookie settings, log settings, the SMS stop line) were read at the base SHA
with `git show caa931d8:<path>`; each is marked "analyst's check" where it
is used.

**Boundaries.** One web application with server-rendered pages and no script
framework (SRC-005, ADR-001 of the earlier initiative), plus one worker
process for the SMS outbox and scheduled jobs. Functional areas: core
(policy, guard, logs, switches, build checks), parties (accounts, sign-in,
roles), farmers (registration), sms, orders (group buying), ledger, privacy
(rights requests, deletion, retention), ops (health, breach register), web
(party pages and komy's back office), academy (SMS tips), demo and test
phones (SRC-004).

**Interfaces.** Reachable without the normal party sign-in: the front page
(landing page with the first sign-in step), the sign-in steps, sign-out,
health, the SMS webhook and the uptime callback (each guarded by a secret
in the address), and the built-in admin login page. The terms page needs a
signed-in party. Everything else is behind a phone-code sign-in with one
role per session; komy's back office also needs a
second factor, and every SMS tip action is komy's alone behind it (SRC-006,
SRC-007). Hosted staging adds a password-protected test-phones page (SRC-008).
Page language markup today is English; every farmer-facing SMS text is in
English and Swahili (SRC-007, SRC-009).

**Data stores and flows.** One relational database for the application and
a separate insert-only ledger store, both behind adapters; SMS goes through an
adapter with a stand-in until a real provider is chosen (SRC-004, SRC-005).
SMS tip content is configuration that only komy changes, not farmer data
(SRC-006). A blog or web academy that keeps no reader details adds no farmer
data flow (SRC-014).

**Deployment constraints.** Environments: local, staging, test, hosted
staging and production. Every copy except production holds made-up data only
(ADR-003; unchanged by I-001: test copies show made-up articles only
until launch, Q-030 option b);
production waits for launch preconditions (LP-1 to LP-11) recorded through the
earlier initiative (SRC-004, SRC-005, SRC-008). Every page response is sent
with "do not store" caching except static files, and this would also apply
to new blog and academy pages unless a design changes it, so phones would
re-download each page on every visit (SRC-007; how pages are cached is a
Gate 3 matter). A 100 KB first-load budget is measured
and reported, not enforced (SRC-005).

**Automated rules that already guard the existing platform** (SRC-009; each
fails the build when it finds anything):
- *Scoped reads:* the "surface" code files (views, admin, job and URL
  modules, view folders, management commands, and everything in the web
  area) may read farmer data only through the policy module. This check
  scans those Python files only, not templates or other code.
- *No fee:* no line in any Python file of the application (except
  migrations and the checks file itself) or any page template may name a
  fee, commission, subscription, platform or service charge, or levy, except
  in wording that states the rule (for example "no fee"); comment lines are
  skipped. The same check covers SMS text templates and data field names.
- *No money path:* no line in the same Python files and page templates may
  name a payment, credit-bureau or messaging-app route (the word list
  includes "M-Pesa", "wallet", "escrow", "payout" and "WhatsApp"), except in
  lines that say "no payment".
- Content kept as data rather than in code or page templates is not read by
  the fee and money-path checks (analyst's check at the base SHA); where
  content lives is a Gate 3 matter.
- Every farmer-facing SMS text needs English and Swahili.

**Conflicts and tensions between the request and current reality** (for the
designer and the owner; no source-level change is prescribed here). Items
resolved by komy's answers are kept with their resolution:
1. **Name collision.** "Academy" already names the SMS tips area. Resolved:
   the web academy shows the approved SMS tips plus new lessons (Q-008); the
   SMS tips area stays unchanged.
2. **SMS-shaped tips on the web.** Every tip ends with the SMS stop line
   ("To stop tips, reply TIPS OFF." / "Kusimamisha vidokezo, jibu VIDOKEZO
   ZIMA.") and is cut to 3 SMS segments (SRC-006, SRC-020). How tip text is
   shown on the web without changing the SMS text is a Gate 3 matter.
3. **Content rule.** Resolved: the tip content rule binds the blog and
   academy (Q-008). Reused SMS tips were approved against that rule only;
   resolved: a tip appears on the web only when komy separately approves it
   for the web, and withdrawing that approval leaves its SMS approval alone
   (Q-031, SRC-026).
4. **Housing content and the split.** Resolved: general advice only; only
   building measurements and specifications are banned and stay in I-002;
   feed and water amounts per bird are allowed (Q-014, Q-021; SRC-019,
   SRC-026).
5. **Wording checks.** Content may name brands and sites and link to them
   (Q-016, Q-035), but the no-fee and no-money-path checks scan every
   application Python file and every page template, so words such as "fee",
   "M-Pesa" or "WhatsApp" written into code or templates would fail the
   build; content kept as data is not scanned. Where content lives is a
   Gate 3 matter (SRC-009). Whether komy wants the word lists applied to
   content is open, non-blocking (Q-037). Outside links hide which page the
   reader came from (Q-035).
6. **"No details kept" and measuring success.** Only an anonymous count
   per page per day; no cookies on blog and academy pages, no addresses in
   application data (Q-015). The existing platform can set a session
   cookie, a form-protection cookie and a messages cookie (SRC-017); the
   new blog and academy pages must set none for visitors who are not
   signed in, while signed-in parties keep their existing sign-in cookie.
   The group-buying link leads to the existing front page, which sets one
   form-protection cookie; Q-028 recorded that as acceptable. A visit is one page
   opened by a real browser, not a search-engine robot, while komy is not
   signed in; every opening counts, reloads included (Q-019, Q-033;
   SRC-029). Dropping the reload rule removes the need to recognise a
   returning browser. Our own technical logs must delete reader addresses
   within 7 days (Q-032); the hosting company's own logs on the platform's
   host (Kenya for production, SRC-031) may keep them for the host's own
   period, which is disclosed, not bounded, and possibly unknown (Q-058;
   if it is not known or has no limit, the privacy note says plainly "Our hosting company may keep visitor addresses in its own logs; we do not control how long", and the pages still go public, Q-061). SRC-025's findings about the platform's own
   deploy files show how such logs are missed: container output kept
   until removal, application logs "kept 14 days by the host" (internal
   ids only), and firewall logging of blocked visitors. A platform-wide
   change to log settings is allowed so that our own logs keep reader
   addresses 7 days or less (Q-054, SRC-033); the hosting company's own
   logs are not a launch condition, and the privacy note states how long
   it keeps them (Q-058, SRC-037). A short privacy note tells readers about our
   own 7-day logs and the host's own period, that the pages set no cookies
   for readers, and that YouTube may set its own after a tap (Q-048, Q-058;
   SRC-030, SRC-037).
7. **Languages.** Resolved: English and Swahili (Q-010).
8. **Link to group buying and the way in.** Under option b the pages go
   public with the platform; each page carries a link to the public front
   page reading "Group buying coming soon" before launch day and "Join
   group buying" from launch day, on every copy (Q-011, Q-020, Q-049,
   Q-056; SRC-034, SRC-035). The way in is
   a new menu tab (Q-052). But the platform's menu appears only to
   signed-in parties, and the public front page has no menu (SRC-032).
   Resolved: a "Learn" link in the public front page's existing section bar
   (How it works, Services, For farmers, Your data) for everyone, and the
   new tab in the menu for every signed-in role; this front-page change is
   allowed in addition to Q-052 (Q-053, SRC-033). The group-buying link's
   front-page cookie is accepted (Q-028, re-answered).
9. **Going public.** Reframed again (SRC-031): the blog and academy are
   built inside the main platform as a new menu tab, one website, public
   only when the platform launches (Q-030 option b; Q-012 no longer allows
   an early start). komy runs them as part of running the platform
   (Q-052). They reuse the back-office sign-in with its second factor, the
   platform's backups (recovery point 1 hour, 30-day window) and quarterly
   restore drill (SRC-032), its real group-buying supplier records, and its
   host (Kenya for production). The separate-site answers become simpler
   or moot: Q-042 (existing back-office sign-in), Q-043 (moot: no copying
   of tips), Q-044 (moot: the real supplier records are used), Q-045 (moot
   as a host choice; the 7-day rule stays), Q-046 (met by the platform's
   backups) and Q-040 (moot). komy may prepare real articles and lessons
   before launch on komy's own device (for example Google Docs or tablet
   notes) and enters them in the platform at launch; test copies keep
   made-up articles only (Q-055, SRC-034).
10. **Page weight and pictures.** Resolved: pictures allowed, small and
    compressed; the 100 KB first load is a pass/fail rule for the page
    itself, with videos loading only on tap (Q-036). Pictures show
    recognisable people only if they agreed; hidden location data is
    removed from photos automatically (Q-047, SRC-030).
11. **YouTube and "nothing identifying".** Resolved: tap to load. The
    YouTube player appears only after the reader taps play, and nothing goes
    to YouTube before that (Q-023). After the tap, YouTube receives the
    reader's device address and may set cookies; komy chose this. It is the
    first outside service the public pages load (SRC-022). A short note
    above each video tells readers this before they tap (Q-034).
12. **Is YouTube an integration?** Resolved: YouTube videos are allowed on
    the academy pages and are not a banned integration; komy re-confirmed
    this after read-back (Q-024, SRC-024). Blog posts may show YouTube
    videos too, tap to load (Q-029).
13. **Video data cost.** Resolved: video loads only on tap; no length limit
    (Q-025).
14. **Video languages.** Resolved: videos in English and Swahili (Q-026);
    whether every video must exist in both is open, non-blocking (Q-027).
15. **Content YouTube chooses.** After the tap, YouTube may show other
    videos or adverts that the content rules would forbid for komy's own
    content (Q-008, Q-014, Q-016).

## Affected users and stakeholders
Full map in `01-stakeholders.md`. In short:
- **Users:** readers of the blog and web academy: any farmer in Kenya and
  the public, without signing in (SRC-001, SRC-014).
- **People whose work changes:** komy, as operator, sole author and approver
  and support contact (SRC-003, SRC-018).
- **People who must not be affected:** existing group-buying parties
  (helpers, suppliers, pick-up points, registered farmers) (SRC-001, SRC-004).
- **Possibly affected, not yet consulted:** registered vets and
  para-professionals that health content refers readers to (SRC-006,
  SRC-018); group-buying suppliers, who must never be named (SRC-018).
- **Decision authority:** komy holds all six capacities (SRC-003). No
  capacity is unassigned. No specialist consultation is recorded.

## Urgency
No deadline (SRC-016). Farmers ask komy weekly (SRC-015); what waiting costs
them has not been stated.

## Non-goals
Confirmed by the sponsor's split or the dispatch constraints (SRC-001,
SRC-012, SRC-014):
- No farm planner, no farm plans, no building layouts or construction
  drawings (moved to I-002).
- No farmer or reader details entered or kept.
- No change to the existing platform's behaviour, pages, SMS texts, rules,
  switches or tests (unless the final packet explicitly allows a test
  change), except a new menu tab plus new blog and academy pages inside
  the platform (Q-052), a "Learn" link in the public front page's section
  bar (Q-053), a platform-wide log-settings change for the 7-day rule
  (Q-054), and the layout of the shared signed-in top bar and main menu so
  that they fit phones and tablets, with computers keeping today's top
  menu, no change to the pre-initiative menu items, labels, texts or
  behaviour, and every role's existing pages left no worse than at base
  SHA caa931d8 (CON-001, SRC-051, SRC-052, SRC-053).
- No fee, charge or subscription for readers or anyone else; the existing
  no-komy-fee rule stays.
- No payment, SMS provider, credit-bureau or messaging-app integration.
- No real personal data outside production, and only made-up articles on
  the platform's test copies until launch (Q-030 option b). In production
  the pages involve only this personal data: pictures of people who
  agreed; reader addresses in our own technical logs for at most 7 days,
  and in the hosting company's own logs for the period the privacy note
  states; komy's own existing account; and the names of group-buying
  suppliers the approval check reads, never published (CON-004).
- No copying or reproduction of the third-party TikTok images or their
  layout (SRC-011).
- No building measurements or building specifications in content; they
  stay in the farm planner; feed and water amounts are allowed (SRC-019,
  SRC-026).
- No medicine, vaccine product, dose or diagnosis in content (SRC-018).
- No naming of group-buying suppliers in content (SRC-018).
- No cookies on blog and academy pages for visitors who are not signed
  in, no reader addresses in stored data, no record of who read what, none of our own technical logs keeps an address beyond 7 days (the hosting company's own period is stated in the privacy note),
  nothing identifying about readers (SRC-018, SRC-026).

## Profile recommendation
Decided by the sponsor: **standard**, triggers none (re-confirmed at the Gate 2 read-back, Q-065, SRC-042), after narrowing scope to
the blog and web academy only (SRC-014; recorded in MANIFEST.md Profile). The
analyst's trigger re-check for the narrowed scope, for the record:
- Safety: removed by excluding building plans; confirmed by the answers that
  content gives no building measurements (Q-014, Q-021) and follows the tip
  content rule (Q-008).
- Customer data: removed by "no farmer details entered or kept"; confirmed
  by the anonymous-count-only answer (Q-015). The platform keeps nothing
  about readers; YouTube receives reader information only after a reader
  chooses to tap play, after a note (Q-023, Q-034); our own technical
  logs keep addresses at most 7 days (Q-032). **For the sponsor at
  approval:** the hosting company's own logs may keep reader addresses for
  a period not yet known, which is disclosed in the privacy note, not
  bounded (Q-058); if it is not known or has no limit, the note says plainly
  "Our hosting company may keep visitor addresses in its own logs; we do not control how long" (Q-061). Readers never sign in to read, and
  the pages record nothing about which party read what. The exact
  personal data the pages may involve is listed in CON-004: pictures of
  people who agreed (Q-047, no location data), reader addresses in our
  own logs for at most 7 days and in the host's own logs for its disclosed
  period, komy's own account, and the names of group-buying suppliers the
  approval check reads. Whether existing privacy
  handling covers them is open, non-blocking (Q-051). The pages now sit
  inside a platform that holds real farmer data in production; the only
  platform data they read is the names of group-buying suppliers, for the
  approval check, which may be personal data for individual traders and is
  never published (CON-004). The
  sponsor may revisit the profile if any of these is judged a customer-data
  exposure.
- Identity, payments, compliance, irreversible migration, blast radius: no
  new exposure identified for read-only public articles.
Changing the profile is the sponsor's decision, not the analyst's.

## Moved to I-002
By the sponsor's split (SRC-014), the farm planner and everything specific to
it moved to I-002: the farmer inputs (what they have, what they want), the
preliminary plan and fuller final design with its non-responsibility warning
(SRC-002, Q-001), the plan contents (house, stores, water, manure shed,
biosecurity entry, cages, ventilation, dimensioned floor plan) (SRC-001), plan
rules and specialists (Q-002), keeping farmer inputs (Q-003), warning wording
and Kenyan rules (Q-004), final-design contents (Q-005), bird types (Q-009),
the related safety and customer-data triggers, builders (fundis), neighbours
and the owner's inspiration images (SRC-011). Nothing in this list is a
requirement of I-001.

## GOAL-001 - Free public blog and web academy for any farmer in Kenya
Owning-gate: 1
Statement: Any farmer in Kenya, and the public, can read a blog and a web academy free of charge, without signing in and without entering or leaving any personal details, and without changing the existing platform's behaviour, pages, SMS texts, rules, switches or tests (the same wording as CON-001).
Source: SRC-001, SRC-014, SRC-015

## OUTCOME-001 - Farmers find answers in the public blog and web academy
Owning-gate: 1
Links: GOAL-001
Metric: Page visits a month across all blog and web academy pages, taken from the anonymous visit counts per page per day (Q-007, Q-015, Q-019; SRC-018, SRC-021, SRC-024). A visit is one page opened by a real browser, not a search-engine robot, while komy is not signed in; every opening counts, reloads included (Q-033, SRC-029)
Baseline: 0 blog articles and 0 web academy pages published (no blog or web academy at the base SHA, SRC-007); farmers ask komy questions weekly, no count (SRC-015)
Target: 100 page visits a month, over the first 3 months after launch, the day komy switches the real platform on for real farmers after the launch preconditions are met (Q-019, Q-057; SRC-021, SRC-024, SRC-035); depends on the platform's launch, which has no date; no overall deadline (SRC-016)
Guardrail: The existing platform's behaviour, pages, SMS texts, rules, switches and tests do not change, except the new menu tab and pages, the front page's "Learn" link, the platform-wide log settings and the small-screen layout of the shared signed-in top bar and main menu (CON-001, SRC-051), and every test and build check that passes at base SHA caa931d8 still passes unchanged (SRC-001, SRC-012); no fee, payment or messaging-app integration appears (SRC-009); no reader details are entered or kept; the blog and academy pages set no cookie for readers who are not signed in, the front page's one form-protection cookie being accepted via any route including "Learn" (Q-028, Q-059); no reader address is stored, our own technical logs keep it 7 days or less, and the privacy note states honestly how long the hosting company keeps it in its own logs (Q-032, Q-058) (SRC-014, SRC-018, SRC-035); no item gives medicine, dose, diagnosis, building measurements or building specifications; feed and water amounts are allowed (SRC-018, SRC-019, SRC-026 Q-021)
