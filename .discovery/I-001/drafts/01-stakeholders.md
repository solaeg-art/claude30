# Stakeholders, authority, glossary, sources

> Author: business analyst. Agents may *identify* stakeholders; they never
> speak for them. A capacity with no confirmed human stays visibly unassigned
> and is recorded in MANIFEST.md only through `pex.sh capacity` with a direct
> human receipt. PQ-NN are proposed questions; the lead assigns Q- ids.
> Scope narrowed by the sponsor's split (SRC-014): blog and web academy only.

## Stakeholder map
| Stakeholder | Interest | Affected how | Consulted how | Represented by |
| --- | --- | --- | --- | --- |
| Readers of the blog and web academy: any farmer in Kenya and the public, not signed in | unknown: not yet asked; komy reports they ask questions weekly (SRC-015, Q-017) | Primary users; read published content in English or Swahili; enter and leave no details; only anonymous visit counts (SRC-014, SRC-018) | not yet | unassigned (komy speaks as product-owner, not as a reader) |
| komy as platform operator, sole author and approver, and support contact | stated by komy (SRC-001, SRC-014, SRC-018, SRC-031) | Writes and approves all content through the back office with its second factor (Q-042), approves SMS tips for the web, checks the content rules, reads visit counts, withdraws wrong items, and runs the pages as part of running the platform, with its existing backups and restore drill (Q-052) | interview (lead session) | komy |
| Video hosting service (YouTube) | not applicable: an outside service, not consulted | Hosts komy's training videos for the academy and blog (Q-022, Q-029); receives the device address of readers who tap play, and may set cookies, only after that tap (Q-023); allowed on the academy pages, not a banned integration (Q-024, SRC-024) | not applicable | not applicable |
| Platform's hosting provider (Kenya for production) | not applicable: an outside service, not consulted | Its logs must keep blog and academy readers' addresses 7 days or less (CON-006); whether a platform-wide log change is allowed is open (PQ-54) | not applicable | not applicable |
| People shown in pictures (farmers, helpers) | unknown | Shown recognisably only if they agreed (Q-047); how agreement is recorded is open (Q-050) | asked by komy before a picture is published | unassigned |
| Group-buying suppliers | unknown | Must never be named in content (Q-016); the pages carry a plain-text "coming soon" note about group buying (Q-038) | not yet | unassigned |
| Registered group-buying farmers | unknown | Must not be affected; may also read the pages; the pages mention group buying as "coming soon" without a link (Q-038) | not yet | unassigned |
| Helpers, suppliers and pick-up points (existing parties) | unknown | Their pages and SMS stay as they are, except a new menu tab (Q-052); which roles see it is open (PQ-55); their reading is counted without recording who they are | not yet | unassigned |
| Registered vets and para-professionals | unknown | Content refers readers with health problems to them under the tip content rule (SRC-006, Q-008) | not yet | unassigned |
| Building team (planner, builder, reviewer, tester agents) | receive an approved packet | Execute the Now slice later | through the execution handoff | komy as delivery-rep |

## Decision rights
| Capacity | Decision scope | Human | Authority confirmed |
| --- | --- | --- | --- |
| sponsor | whether this is worth doing, priority, go/no-go, profile | komy | user-turn:2026-11-27/1. Correct 2.the default as they are 3. Fuller and add warning message (SRC-003) |
| product-owner | scope, content rules, requirement and slice approval, handoff authorization | komy | same receipt (SRC-003) |
| architect | system boundaries, significant technology choices | komy | same receipt (SRC-003) |
| data-owner | what counts as reader details, what may be kept, access | komy | same receipt (SRC-003) |
| risk-owner | whether a remaining risk (for example wrong advice in an article) is acceptable | komy | same receipt (SRC-003) |
| delivery-rep | whether slices are feasible to execute | komy | same receipt (SRC-003) |

Data handling policy: project defaults confirmed by komy (SRC-003):
allowed provider anthropic; prohibited content secrets, credentials,
personal data, payment data and confidential-marked; no compliance framework
named.

## Glossary
| Term | Meaning | Source |
| --- | --- | --- |
| Add-on | New pages added beside the existing platform; nothing existing changes | SRC-001 |
| Blog | Public web pages of articles published by the platform | SRC-001, SRC-014 |
| Web academy | Public learning pages on the web: mainly komy's training videos hosted on YouTube, plus written lessons and approved SMS tips | SRC-001, SRC-006, SRC-014, SRC-018, SRC-021 |
| Training video | An educational video komy records and uploads to YouTube and adds to the academy | SRC-021 |
| Tap to load | The YouTube player appears on a video page, and the video loads, only after the reader taps play; nothing goes to YouTube before that | SRC-023 |
| Page visit | One page opened by a real browser, not a search-engine robot, while komy is not signed in; every opening counts, reloads included | SRC-026, SRC-029 |
| Web approval | komy's separate approval that lets an SMS tip appear on the web; it does not change the tip's SMS approval | SRC-026 |
| Group-buying supplier list | The platform's own records of suppliers registered in group buying, used by the content check at approval | SRC-031 |
| Privacy note | A short note on the blog and academy pages saying that readers' internet addresses may be kept in logs for up to 7 days, that the pages set no cookies for readers who are not signed in, and that YouTube may set its own after a tap | SRC-030 |
| Blog and academy pages | New pages inside the platform, reached through a new menu tab (one website), public only when the platform launches; test copies show made-up articles only until then | SRC-031 |
| SMS tips academy | The existing `apps/academy`: short bilingual tips komy writes and approves, sent by SMS weekly; switched off in Release 1 | SRC-006, SRC-013 |
| Tip content rule | "General husbandry only: no medicine, vaccine product, dose or diagnosis, and health problems are referred to a registered vet or para-professional" | SRC-006 |
| Reader details | Anything a reader would enter or the platform would keep about a reader, including cookies and addresses; none allowed | SRC-014, SRC-018 |
| Anonymous visit count | The number of visits to one page on one day, with nothing that identifies a reader | SRC-018 |
| General advice only | Content explains what and why and gives no building measurements or specifications, which stay in the farm planner (I-002); feed and water amounts per bird are allowed | SRC-019, SRC-026 |
| Group-buying supplier | A supplier taking part in the existing group buying; never named in content | SRC-004, SRC-018 |
| Publish | Make a content item visible on the public pages | analyst's plain-language gloss |
| Group buying | The existing SMS-first service where helpers place joint orders of feed and non-prescription items for farmers | SRC-004 |
| Helper | An existing party who registers farmers and works orders on their behalf | SRC-004 |
| komy | The platform owner's account and role name; holds every capacity | SRC-003, SRC-004 |
| Made-up data | Invented people, numbers and farms used in every copy except production | SRC-004, SRC-012 |
| Test copy (hosted staging) | A hosted copy of the platform that holds made-up data only; unchanged by I-001 | SRC-008 |
| Profile | How much human interaction the planning gates need: routine, standard or sensitive; the sponsor sets it | Toolkit SYSTEM.md |

## Moved to I-002
Stakeholders and terms specific to the farm planner moved to I-002 with the
sponsor's split (SRC-014): farmers entering farm inputs, builders or
contractors (fundis) who build from a plan, building, livestock-housing and
veterinary specialists who would check plan rules, neighbours affected by
farms built from plans, regulators for building approval, environment and
livestock rules, and the third-party creator whose images inspired the plan
(SRC-011). Glossary terms moved: farm planner, what they have, what they
want, preliminary plan, final design, building layout, biosecurity entry,
warning, and layer, broiler and kienyeji as plan types.

## Source register
| Source | Title | Type | Date | Confidence | Notes |
| --- | --- | --- | --- | --- | --- |
| SRC-001 | Owner's confirmed idea (user-turn: "yes, web pages, any farmer in Kenya"), as restated in the lead's dispatch | interview | 2026-11-27 | high | Original combined idea; planner part moved to I-002 by SRC-014 |
| SRC-002 | Q-001 answer: preliminary, then final design once confirmed by the farmer; fuller; warning "we are not responsible for any failures in the implementation" | interview | 2026-11-27 | high | Planner only; moved to I-002 (SRC-014) |
| SRC-003 | Capacities and data policy receipt ("1. Correct 2.the default as they are 3. Fuller and add warning message") | interview | 2026-11-27 | high | MANIFEST.md Capacities and Data handling policy |
| SRC-004 | Execution repository README.md at base SHA caa931d8 | repository | 2026-11-27 | medium | Still names "Nakuru County" while registration accepts all 47 counties (SRC-010) |
| SRC-005 | docs/execution-plan.md at base SHA caa931d8 (SLICE-001 plan, stack, stand-ins, launch preconditions) | repository | 2026-11-27 | medium | Plan of an earlier initiative; its decisions bind the existing platform |
| SRC-006 | apps/academy (models.py, services.py) at base SHA caa931d8: SMS tips, approval, content rule, empty consultant attribute | repository | 2026-11-27 | medium | Same word "academy" as the request |
| SRC-007 | apps/web (urls.py, views.py), config/urls.py, apps/core/middleware.py, templates/web at base SHA caa931d8 | repository | 2026-11-27 | medium | Reachable without party sign-in: front page, sign-in steps, sign-out, health, SMS webhook and uptime callback (secret in the address), admin login; terms needs a signed-in party; no blog. Read by the researcher from the working tree one commit after the base SHA; analyst re-checked routes at the base SHA |
| SRC-008 | docs/runbooks/hosted-staging.md at base SHA caa931d8 | repository | 2026-11-27 | medium | Hosted test copy, made-up data only; the commit after the base SHA (315ec4d) changed this runbook, and the evidence record was read from that later version |
| SRC-009 | apps/core/buildchecks.py and apps/core/policy.py at base SHA caa931d8 | repository | 2026-11-27 | medium | Fee and money-path checks scan every application Python file (except migrations and the checks file) and every page template; the scoped-read check scans only surface Python files (views, admin, jobs, URL modules, view folders, management commands, web area), no templates. Analyst re-checked at the base SHA |
| SRC-010 | apps/farmers/registration.py at base SHA caa931d8 | repository | 2026-11-27 | medium | Eligibility: any Kenyan county; mainly relevant to I-002 and Q-011 |
| SRC-011 | 14 TikTok images of a 1,500-layer house concept, 30 m x 10 m, from a third-party poultry-farm account, shown by the owner | web | 2026-11-27 | low | Moved to I-002; not used in I-001; never copied or reproduced; account handle kept in the lead's dispatch, not repeated here |
| SRC-012 | Lead's dispatch constraints and project CLAUDE.md (made-up data only outside production, no integrations, existing tests unchanged, owner non-technical on a tablet) | document | 2026-11-27 | medium | Constraints, not stakeholder wishes |
| SRC-013 | apps/core/switches.py at base SHA caa931d8 | repository | 2026-11-27 | medium | Release 1: only group buying on; SMS tips off |
| SRC-014 | Sponsor's split choice B: I-001 is a public blog and web academy only (any farmer in Kenya, web pages, free, no farmer details entered or kept, no building plans); planner to I-002; profile standard, triggers none ("confirmed, I-002 now") | interview | 2026-11-27 | high | MANIFEST.md Profile and Framing receipts |
| SRC-015 | Q-006 answer: "Farmers ask me weekly." | interview | 2026-11-27 | medium | Given to the pre-split question about plans; topics and count not stated (Q-017) |
| SRC-016 | Q-013 answer: "No deadline" | interview | 2026-11-27 | high | MANIFEST.md Questions |
| SRC-017 | Search of apps, config and templates at base SHA caa931d8 for analytics, page-visit counting and cookies | repository | 2026-11-27 | medium | No analytics or visit counting; cookies: sign-in session, form protection, and by the framework's default a messages cookie when a one-time notice is shown; sessions saved on every request when not empty |
| SRC-018 | Answers to Q-007 (100 readers a month within 3 months), Q-008 (komy writes and approves; tip content rule applies; reuse tips plus new lessons), Q-010 (English and Swahili), Q-011 (yes, link), Q-012 (yes, go public early), Q-015 (anonymous visit counts only: no cookies, no stored addresses, nothing identifying; per page per day), Q-016 (may name products, brands, prices, sites; never a group-buying supplier) | interview | 2026-11-27 | high | MANIFEST.md Questions; read-back confirmed by komy |
| SRC-019 | Answer to Q-014: general advice only; all measurements and building specifications stay in I-002 (replaced an earlier "Yes, with the warning" after the consequence was explained) | interview | 2026-11-27 | high | MANIFEST.md Questions |
| SRC-020 | apps/sms/catalogue.py at base SHA caa931d8: SMS tip stop line in English and Swahili | repository | 2026-11-27 | medium | Every approved tip ends with this line |
| SRC-021 | Answers to Q-019 (100 page visits a month across all blog and academy pages, komy's own visits not counted, first 3 months after going public) and Q-022 (academy mainly educational training videos; komy uploads; YouTube; also written lessons; reused SMS tips stay) | interview | 2026-11-27 | high | Matches its evidence record (high); Q-019's wording was later settled by the read-back confirmation SRC-024; the earlier recorded answer survives only in the planning repository history (commit fb77912) |
| SRC-022 | docs/evidence/first-load.md, first-load-slice-002.md, first-load-slice-003.md and docs/execution-plan.md at base SHA caa931d8 | repository | 2026-11-27 | medium | Pages are self-contained server-rendered HTML with inline CSS and no script; nothing loaded from other sites |
| SRC-023 | Answers to Q-023 (b, tap to load: nothing goes to YouTube before the reader taps play), Q-024 (YouTube allowed, not a banned integration), Q-025 (video loads only on tap; no length limit), Q-026 (there will be videos in English and Swahili) | interview | 2026-11-27 | high | Q-024's literal 'yes' could be read either way; settled by the read-back confirmation SRC-024 |
| SRC-024 | Read-back confirmations: Q-019 = a (100 page visits a month across all blog and academy pages, not counting visits made while komy is signed in, first 3 months after the pages go public); Q-024 = yes (YouTube videos allowed on the academy pages, not a banned integration) | interview | 2026-11-27 | high | MANIFEST.md Questions, receipt "Q-019 a, Q-024 yes"; evidence record SRC-024 exists. The Q-019 and Q-024 rows were overwritten in place, with no invalidation or transition-log entry; the earlier answers survive in commit fb77912 |
| SRC-025 | Logging and log retention on the Droplet test copy: deploy/server/Caddyfile, compose.yaml, setup.sh, Dockerfile, config/settings/base.py, apps/core/models.py, docs/runbooks/droplet-deploy.md at base SHA caa931d8 | repository | 2026-11-27 | low | Evidence record SRC-025 (researcher). No access log set for the web server or HTTPS front door; application logs hold actor ids only; container output kept until the container is removed unless rotated, and the settings' "kept 14 days by the host" has no matching setting; the firewall setup.sh enables can log blocked visitors' addresses; provider logs unchecked; tool defaults from background knowledge, nothing run; describes the platform's own deploy files for its hosted test copy; production hosting (Kenya) not checked |
| SRC-026 | Answers to Q-020 ("coming soon" link), Q-021 (a: only building measurements banned; feed and water amounts allowed), Q-028 (a: front-page cookie via the link acceptable), Q-029 (YouTube on blog posts too, tap to load), Q-030 (c: Droplet test copy serves the public pages with real articles and videos; no real personal data; test sign-in and test-phones kept password-protected), Q-031 (separate web approval for tips), Q-032 (b: technical logs with addresses deleted within 7 days), Q-033 (visit definition), Q-034 (a: note above each video before play), Q-035 (outside links allowed, referring page hidden), Q-036 (a: small compressed pictures; 100 KB first load pass/fail for the page itself) | interview | 2026-11-27 | medium | Evidence record SRC-026 (medium: numbered replies mapped to questions by the lead's read-backs). Q-030's "test sign-in kept password-protected" rested on a false premise (SRC-027) and was settled by Q-038 (SRC-028); Q-020's link and Q-028 were replaced by Q-038 |
| SRC-027 | Analyst's check at base SHA caa931d8 (git show) of hosted-staging access: config/settings/hosted_staging.py, config/urls_hosted_staging.py, apps/testphones/views.py, apps/web/views.py (signin) | repository | 2026-11-27 | medium | Evidence record SRC-027 (medium: read from the working tree one commit after the base SHA; analyst read the same files at the base SHA). Only test-phones has its own password; the front page, sign-in, /health/, the token-guarded SMS webhook and uptime paths, and the admin login at /config-admin/ are open; the first sign-in step keeps the typed phone in the session; background only under Q-030 option 3 |
| SRC-028 | Answer to Q-038 ("a instead"): on the public test copy only the blog and academy pages are open; the platform pages (front page, sign-in, admin login) get a simple password; the "coming soon" group-buying note is plain text with no link, replacing the link in Q-020 and making Q-028 moot. komy first chose b, then a after being told b breaks the no-real-personal-data rule and ADR-003 | interview | 2026-11-27 | high | Evidence record SRC-028 exists. Its password part is moot under Q-030 option 3 (SRC-029); the plain-text note was re-confirmed by Q-049 (SRC-030). Q-020, Q-028 and Q-038 are now closed as moot in MANIFEST.md, each quoting its earlier answer |
| SRC-029 | Reframed answers of 2026-11-28: Q-030 option 3 (a separate small public website just for the blog and academy, with real content and no test sign-ins, before the platform launches; replaces the Droplet test copy) and Q-033 (reload rule dropped: every page opened by a real browser, not a robot, while komy is not signed in counts) | interview | 2026-11-28 | high | Evidence record SRC-029 exists. Q-030 option 3 has since been replaced by option b (SRC-031); the Q-033 answer stands |
| SRC-030 | Answers of 2026-11-28 to Q-042 (only komy publishes, password plus authenticator code), Q-043 (tips copied in by hand and approved for the web; no automatic link before launch), Q-044 (supplier list in the blog site's back office, used by the check), Q-045 (host keeping addresses 7 days or less or allowing logs off; design-stage requirement), Q-046 (content, approvals and counts survive a rebuild; weekly backup), Q-047 (recognisable people only with agreement; location data removed automatically), Q-048 (privacy note on 7-day logs and no cookies; YouTube note names the page), Q-049 (plain-text "coming soon") | interview | 2026-11-28 | medium | MANIFEST.md Questions; receipts "all suggestions" and "all suggestions, close leftovers", i.e. komy accepted the lead's suggested options; evidence record SRC-030 exists (medium). Q-048's "no cookies are used" is read as no site cookies for readers; komy's sign-in cookie and YouTube's after-tap cookies are stated in FR-014. Under Q-030 option b (SRC-031), Q-043 and Q-044 are moot, Q-042, Q-045 and Q-046 are simpler, and Q-047 to Q-049 are re-read as stated in 02-requirements.md; the lead reads each back to komy at approval (F-029) |
| SRC-031 | Reframed answers of 2026-11-28, read back and confirmed "correct": Q-030 option b (blog and academy built inside the main platform as a new menu tab, one website; public only when the platform launches; test copies show made-up articles only until then; reuses back-office sign-in with authenticator, backups and restore drill, real group-buying supplier list, and host, Kenya for production); Q-012 (no early start); Q-052 (komy runs it as part of running the platform; allowed exception: a new menu tab plus new blog and academy pages; existing pages, texts and SMS rules unchanged; existing tests unchanged unless the final packet allows) | interview | 2026-11-28 | high | MANIFEST.md Questions rows Q-012, Q-030, Q-052, which keep their earlier answers; no evidence record yet |
| SRC-032 | Analyst's check at base SHA caa931d8 (git show): templates/web/base.html and _nav.html (the menu is shown only when a party is signed in; the public front page has no menu); docs/runbooks/restore.md (recovery point 1 hour, recovery time 12 hours, 30-day backup window, restore drill repeated every quarter) | repository | 2026-11-28 | high | No evidence record yet |
