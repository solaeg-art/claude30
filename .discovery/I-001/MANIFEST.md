# I-001 - Farm planner, blog and academy add-on for Kenyan poultry farmers

> The single status and handoff surface for this initiative.
> **Only `scripts/pex/pex.sh` writes this file.** Roles request transitions and
> supply evidence; the lead runs the script; the script checks preconditions
> before it writes. The Claude adapter's guard hook denies direct edits.
> `scripts/pex/pex.sh status I-001` prints a summary.

## Status
Initiative: I-001
Title: Farm planner, blog and academy add-on for Kenyan poultry farmers
Created: 2026-11-27T17:52:59Z
Status: requirements-approval
Current-owner: human:komy (product-owner)
Blocked-from-status: none
Blocked-from-owner: none
Blocked-on: none
Latest-handoff: reviews/requirements-010.md PASS (F-001..F-053 closed; F-054 low, non-blocking: tell komy Q-064(a) timing changed at read-back) → next: human:komy (product-owner)

## Profile
Profile: standard
Profile-triggers: none
Profile-rationale: Scope narrowed by the sponsor (choice B) to a public blog and web academy only: no building plans (safety trigger removed), no farmer details entered or kept (customer-data trigger removed), no legal liability text on plans. The farm planner moves to its own sensitive initiative I-002. (narrowed scope: Farm planner removed from I-001 and moved to I-002; I-001 = blog and web academy only)
Profile-receipt: komy | user-turn:2026-11-27/confirmed, I-002 now
Framing-receipt: komy | Yes (problem worth planning further); scope confirmed as blog and web academy only: 'confirmed, I-002 now' | user-turn:2026-11-27/confirmed, I-002 now

## Data handling policy
Allowed-providers: anthropic
Prohibited-content: secrets,credentials,personal-data,payment-data,confidential-marked
Redaction-rule: replace prohibited values with [REDACTED:<category>] before they reach model context or any artifact
Compliance-frameworks: none
Policy-receipt: komy | user-turn:2026-11-27/1. Correct 2.the default as they are 3. Fuller and add warning message
Policy-config-digest: sha256:70a1e411db96cd0912988eca4ddba1a4a3ce7e0ae677c6eb0efdeec98b0e5c76

## Repository
Execution-repository: https://github.com/solaeg-art/kenya-poultry
Base-sha: caa931d839459d1e98657627053669b0752766c0
Agent-toolkit-version: v1.0.2
Agent-toolkit-commit: 2db06e7f2ed25721f86de3aa95561f166d9c67c8

## Capacities
| Capacity | Human | Basis | Wording | Receipt |
| --- | --- | --- | --- | --- |
| sponsor | komy | Solo owner of the platform; holds all six capacities after each was explained (asked 'Do you hold all six?', answered '1 yes', confirmed '1. Correct') | 1 yes; 1. Correct | user-turn:2026-11-27/1. Correct 2.the default as they are 3. Fuller and add warning message |
| product-owner | komy | Solo owner of the platform; holds all six capacities after each was explained (asked 'Do you hold all six?', answered '1 yes', confirmed '1. Correct') | 1 yes; 1. Correct | user-turn:2026-11-27/1. Correct 2.the default as they are 3. Fuller and add warning message |
| architect | komy | Solo owner of the platform; holds all six capacities after each was explained (asked 'Do you hold all six?', answered '1 yes', confirmed '1. Correct') | 1 yes; 1. Correct | user-turn:2026-11-27/1. Correct 2.the default as they are 3. Fuller and add warning message |
| data-owner | komy | Solo owner of the platform; holds all six capacities after each was explained (asked 'Do you hold all six?', answered '1 yes', confirmed '1. Correct') | 1 yes; 1. Correct | user-turn:2026-11-27/1. Correct 2.the default as they are 3. Fuller and add warning message |
| risk-owner | komy | Solo owner of the platform; holds all six capacities after each was explained (asked 'Do you hold all six?', answered '1 yes', confirmed '1. Correct') | 1 yes; 1. Correct | user-turn:2026-11-27/1. Correct 2.the default as they are 3. Fuller and add warning message |
| delivery-rep | komy | Solo owner of the platform; holds all six capacities after each was explained (asked 'Do you hold all six?', answered '1 yes', confirmed '1. Correct') | 1 yes; 1. Correct | user-turn:2026-11-27/1. Correct 2.the default as they are 3. Fuller and add warning message |

## Specialist consultations
| Area | Required-by | Human specialist | Receipt |
| --- | --- | --- | --- |

## Baselines
Current-requirements: none
Current-design: none
Current-delivery: none
Current-handoff: none

| Key | Type | Version | Hash | State |
| --- | --- | --- | --- | --- |
| requirements/v001 | requirements | v001 | sha256:1b4a738919fd7b4e4a6edbba2d898b9dfb87b5ad1d817ed65859b0e48fd7b850 | withdrawn |
| requirements/v002 | requirements | v002 | sha256:599aebd3bdbdc78c51e8437d9ceded7fb7a2ac43b599c41ce56022cbf5bde57d | withdrawn |
| requirements/v003 | requirements | v003 | sha256:1d3ca12f49c0603a6b6a4c29bd6f18aa3923ad06deb1a69e6048910d0a693d18 | withdrawn |
| requirements/v004 | requirements | v004 | sha256:ad34c8b16f23801738c437e50c6ddaffe35cf13f9d9905a29ae8a3fcd610e69a | withdrawn |
| requirements/v005 | requirements | v005 | sha256:6c71fe14cbe370627befb684f8ed4c87b215e5b538462079ab477de8381080f1 | withdrawn |
| requirements/v006 | requirements | v006 | sha256:cdb0c6c5a802c800f2ffcf04e59e394ef6a25b2954f7a485f208e8718214da78 | withdrawn |
| requirements/v007 | requirements | v007 | sha256:971bd7c3c5f9128081f24ecc64b60c0b148fd545727b94c8b67ba8b5c3af693d | withdrawn |
| requirements/v008 | requirements | v008 | sha256:a3ddf8ea01bcd877beb501db95dc082f29a6540a33592ab2afa0b31e6c19baab | withdrawn |
| requirements/v009 | requirements | v009 | sha256:7b0d0f94f6bc41520618d89eeebe5db2e5e4ae4d4aadc97b46c266a14ef810f9 | withdrawn |
| requirements/v010 | requirements | v010 | sha256:d7ad5a8ffde18d8ab0abea0f39c70bbe7b71b185a16475e85e352d9ac9e2d26f | candidate |

## Approvals
| Key | Hash | Human | Capacities | Date | Wording | Receipt | Consequences |
| --- | --- | --- | --- | --- | --- | --- | --- |

## Questions
| ID | Class | Gate | Question | Answer-owner | Resolution-owner | Due | State | Answer | Receipt |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Q-001 | blocking | 2 | What does the planner produce: a preliminary plan only, or something certified for construction? And after the farmer confirms the preliminary plan, what is the final design? | product-owner | lead | Gate 2 requirements | answered | preliminary then once confirmed by the farmer a final design / 3. Fuller and add warning message we are not responsible for any failures in the implementation | komy; user-turn:2026-11-27/3. Fuller and add warning message we are not responsible for any failures in the implementation |
| Q-002 | blocking | 2 | Who supplies and checks the plan rules (house dimensions, bird densities, ventilation, water needs), and does that need a qualified specialist? | product-owner | lead | Gate 2 | answered | Out of scope for I-001 after the sponsor's choice B (split); moved to I-002 farm planner. Owner: 'confirmed, I-002 now'. | komy; user-turn:2026-11-27/confirmed, I-002 now |
| Q-003 | blocking | 2 | Are farmers' inputs and plans kept? If so, for how long, and how does a farmer come back to confirm the preliminary plan and get the final design? | data-owner | lead | Gate 2 | answered | Out of scope for I-001 after the sponsor's choice B (split); moved to I-002 farm planner. Owner: 'confirmed, I-002 now'. | komy; user-turn:2026-11-27/confirmed, I-002 now |
| Q-004 | blocking | 2 | What exact warning wording appears on plans, does a legal reviewer check it, and which Kenyan building, environment or livestock rules apply? | risk-owner | lead | Gate 2 | answered | Out of scope for I-001 after the sponsor's choice B (split); moved to I-002 farm planner. Owner: 'confirmed, I-002 now'. | komy; user-turn:2026-11-27/confirmed, I-002 now |
| Q-005 | blocking | 2 | What does the fuller final design add (for example bill of materials, costs and their price source, printable drawings), and which inputs and goals are collected from the farmer? | product-owner | lead | Gate 2 | answered | Out of scope for I-001 after the sponsor's choice B (split); moved to I-002 farm planner. Owner: 'confirmed, I-002 now'. | komy; user-turn:2026-11-27/confirmed, I-002 now |
| Q-006 | blocking | 1 | Who struggles today without such plans, how often, and how does komy know? | sponsor | lead | Gate 1 | answered | Farmers ask me weekly. | komy; user-turn:2026-11-27/B. Farmers ask me weekly. Yes. No deadline |
| Q-007 | blocking | 2 | What will be measured to show success, with what target and by what date? | sponsor | lead | Gate 2 | answered | 100 readers a month within 3 months | komy; user-turn:2026-11-27/Q-007: 100 readers a month within 3 months. Q-008: I write and approve; same rule; reuse tips plus new lessons (read-back confirmed: Yes, all correct) |
| Q-008 | blocking | 2 | Who writes and approves blog and academy content, does the SMS tips approval rule apply, and does the web academy reuse the SMS tips? | product-owner | lead | Gate 2 | answered | I write and approve; same rule; reuse tips plus new lessons (same rule = the SMS tips content rule: no medicines, doses or diagnoses) | komy; user-turn:2026-11-27/Q-007: 100 readers a month within 3 months. Q-008: I write and approve; same rule; reuse tips plus new lessons (read-back confirmed: Yes, all correct) |
| Q-009 | blocking | 2 | Which birds does the planner cover: layers only, or broilers and kienyeji (improved indigenous) too? | product-owner | lead | Gate 2 | answered | Out of scope for I-001 after the sponsor's choice B (split); moved to I-002 farm planner. Owner: 'confirmed, I-002 now'. | komy; user-turn:2026-11-27/confirmed, I-002 now |
| Q-010 | non-blocking | 2 | Which languages for the web pages: English and Swahili? | product-owner | lead | Gate 2 | answered | English and Swahili | komy; user-turn:2026-11-27/Q-007: 100 readers a month within 3 months. Q-008: I write and approve; same rule; reuse tips plus new lessons (read-back confirmed: Yes, all correct) |
| Q-011 | non-blocking | 2 | Any link to group buying or to registered farmers? | product-owner | lead | Gate 2 | answered | Yes link | komy; user-turn:2026-11-27/Q-007: 100 readers a month within 3 months. Q-008: I write and approve; same rule; reuse tips plus new lessons (read-back confirmed: Yes, all correct) |
| Q-012 | non-blocking | 2 | Can these public pages go live before the platform's production launch preconditions are met? | sponsor | lead | Gate 2 | answered | No longer early: the pages go public only when the main platform launches (Q-030 option b). Earlier answer, now replaced: 'Yes go public early' (2026-11-27). | komy; user-turn:2026-11-28/option b / correct |
| Q-013 | non-blocking | 1 | Is there an urgency or a deadline? | sponsor | lead | Gate 1 | answered | No deadline | komy; user-turn:2026-11-27/B. Farmers ask me weekly. Yes. No deadline |
| Q-014 | blocking | 2 | May blog or academy articles give housing dimensions, bird densities or building specifications? (If yes, the safety trigger may come back.) | sponsor | lead | Gate 2 | answered | a. General advice only: articles give general advice; all measurements and building specifications stay in the farm planner (I-002). (Earlier 'Yes, with the warning' replaced after the consequence was explained.) | komy; user-turn:2026-11-27/a. General advice only (Recommended) |
| Q-015 | blocking | 2 | Does 'no farmer details kept' also cover server-log addresses, cookies and anonymous visit counts, and may visits be counted to measure success (Q-007)? | data-owner | lead | Gate 2 | answered | Count visits anonymously (read back and confirmed: no cookies, no stored IP addresses, nothing that identifies a reader; a count per page per day) | komy; user-turn:2026-11-27/Q-007: 100 readers a month within 3 months. Q-008: I write and approve; same rule; reuse tips plus new lessons (read-back confirmed: Yes, all correct) |
| Q-016 | blocking | 2 | May content name products, brands, prices, suppliers or other websites? | product-owner | lead | Gate 2 | answered | Yes, but no suppliers who are in group buying | komy; user-turn:2026-11-27/Q-007: 100 readers a month within 3 months. Q-008: I write and approve; same rule; reuse tips plus new lessons (read-back confirmed: Yes, all correct) |
| Q-017 | non-blocking | 2 | What do farmers ask each week, how does komy answer today, and how should the academy differ from the blog? | sponsor | lead | Gate 2 | open | — | none |
| Q-018 | non-blocking | 2 | Who corrects or withdraws wrong content, and how fast? | product-owner | lead | Gate 2 | open | — | none |
| Q-019 | blocking | 2 | Q-007 target '100 readers a month': since only an anonymous count per page per day is kept, does it mean 100 page visits a month across all pages? Do komy's own visits count? Do the 3 months start when the pages go public? | sponsor | lead | Gate 2 | answered | a: 100 page visits a month across all blog and academy pages, not counting visits made while komy is signed in, over the first 3 months after the pages go public | komy; user-turn:2026-11-27/Q-019 a, Q-024 yes |
| Q-020 | non-blocking | 2 | What should the group-buying link say while group buying is not yet open to real farmers? | product-owner | lead | Gate 2 | answered | 1 b: inside the platform, 'Group buying coming soon' is a link to the public front page. (Earlier answers, now replaced: plain text with no link on the separate site, 2026-11-28; a 'coming soon' link, 2026-11-27.) | komy; user-turn:2026-11-28/1 b, 2 a |
| Q-021 | non-blocking | 2 | Does 'all measurements stay in the planner' also rule out non-building quantities such as feed or water per bird? | sponsor | lead | Gate 2 | answered | a: only building measurements are banned; feed and water amounts per bird are allowed | komy; user-turn:2026-11-27/1 c, 2 separate approval, 3 a, 4 b, 5 accept / correct, coming soon, 7 days |
| Q-022 | blocking | 2 | What is the academy mainly, who uploads, where are videos hosted, and are written lessons and reused SMS tips part of it? | product-owner | lead | Gate 2 | answered | Academy will be mainly for educational videos, training will be uploaded there; i upload the videos, youtube; also there will be written lesson in the academy; reused SMS tips: yes | komy; user-turn:2026-11-27/1. i upload the videos, youtube also there will be written lesson in the academy. yes 2. yes ; for this I-002 too, as for I-001 confirmed; q-019 100 page visits |
| Q-023 | blocking | 2 | A YouTube player on the page receives the reader's device address and may set cookies. Does the 'nothing identifying readers' rule (Q-015) cover that? Is a player on the page, a plain link to YouTube, or something else acceptable? | data-owner | lead | Gate 2 | answered | b (tap to load: the YouTube player appears on the page only after the farmer taps play; nothing goes to YouTube before that tap) | komy; user-turn:2026-11-27/Q-023 b, Q-024 yes, Q-025 yes, I-002 same defaults |
| Q-024 | blocking | 2 | Does YouTube count as an outside integration under the stated constraints (no SMS provider, payment, credit-bureau or messaging-app integration)? | architect | lead | Gate 2 | answered | yes: YouTube videos are allowed on the academy pages (not one of the banned integrations) | komy; user-turn:2026-11-27/Q-019 a, Q-024 yes |
| Q-025 | blocking | 2 | May a video load only when the reader taps play, and is there a limit on video length, quality or size because of phone data costs? | product-owner | lead | Gate 2 | answered | Videos load only when the farmer taps play: yes. Length limit: none. | komy; user-turn:2026-11-27/Q-023 b, Q-024 yes, Q-025 yes / Q-025 none |
| Q-026 | blocking | 2 | For videos: which spoken language, subtitles in English and Swahili, or one video per language? | product-owner | lead | Gate 2 | answered | there will be videos in english and swahili | komy; user-turn:2026-11-27/Sensitive. Yes; Q-025 none, Q-026 there will be videos in english and swahili |
| Q-027 | non-blocking | 2 | Must every video exist in both English and Swahili, or may a video be in one language, and are subtitles wanted? | product-owner | lead | Gate 2 | open | — | none |
| Q-028 | non-blocking | 2 | The existing front page sets a form-protection cookie through its sign-in form, so a reader who follows the group-buying link gets one. Is that acceptable, given the front page stays unchanged? | data-owner | lead | Gate 2 | answered | Q-028 still acceptable: the front page's one form-protection cookie, reached via the group-buying link, is acceptable; blog and academy pages set none for readers. (Earlier closing, now replaced: moot under option 3, 2026-11-28; original answer: acceptable, 2026-11-27.) | komy; user-turn:2026-11-28/all suggestions, Q-028 still acceptable |
| Q-029 | non-blocking | 2 | Q-024 allows YouTube on academy pages. May blog posts also show YouTube videos (tap to load, as Q-023)? | product-owner | lead | Gate 2 | answered | yes: blog posts may show YouTube videos too, tap-to-load like the academy | komy; user-turn:2026-11-27/1 a, 2 yes hide, 3 a, 4 a, 5 yes |
| Q-030 | blocking | 2 | Before the platform launches, where do the public blog and academy pages run (which copy, with real content), and what does the group-buying link do there? | sponsor | lead | Gate 2 | answered | option b (read back and confirmed 'correct'): the blog and academy are built inside the main platform as a new menu tab, one website; public only when the main platform launches; until launch test copies show made-up articles only. Reuses the platform's back-office sign-in with authenticator, its backups and restore drill, its real group-buying supplier list, and its host (Kenya for production). Earlier answers now replaced: 3, a separate public website (2026-11-28); c, the Droplet test copy (2026-11-27). | komy; user-turn:2026-11-28/option b / correct |
| Q-031 | blocking | 2 | Do approved SMS tips reach the web automatically, and how is a single tip kept off or taken off the web? | product-owner | lead | Gate 2 | answered | separate approval: an SMS tip appears on the web only when komy separately approves it for the web | komy; user-turn:2026-11-27/1 c, 2 separate approval, 3 a, 4 b, 5 accept / correct, coming soon, 7 days |
| Q-032 | blocking | 2 | Do server, proxy, container and hosting-provider logs count as 'stored addresses' that must not exist for readers? | data-owner | lead | Gate 2 | answered | b: short-term technical logs that include readers' internet addresses are acceptable if deleted within 7 days | komy; user-turn:2026-11-27/1 c, 2 separate approval, 3 a, 4 b, 5 accept / correct, coming soon, 7 days |
| Q-033 | blocking | 2 | What counts as a page visit for the 100-a-month target (for example: search-engine robots, reloads, komy signed out)? | product-owner | lead | Gate 2 | answered | yes drop the reload rule: a visit is one page opened by a real browser (not a search-engine robot) while komy is not signed in; every opening counts, reloads included. (Earlier answer, now replaced: reloads within a few minutes do not count again; on 2026-11-27.) | komy; user-turn:2026-11-28/3, yes drop the reload rule |
| Q-034 | blocking | 2 | Must readers be told, before they tap play, that YouTube will receive their device's internet address? | data-owner | lead | Gate 2 | answered | a: yes, a short note above each video before the reader taps play (e.g. 'Playing this video connects to YouTube, which will see your internet address') | komy; user-turn:2026-11-27/1 a, 2 yes hide, 3 a, 4 a, 5 yes |
| Q-035 | blocking | 2 | May blog and academy content link to outside websites, and what may such links pass on (for example which page the reader came from)? | data-owner | lead | Gate 2 | answered | yes hide: articles may link to outside websites, and those links hide which of our pages the reader came from | komy; user-turn:2026-11-27/1 a, 2 yes hide, 3 a, 4 a, 5 yes |
| Q-036 | blocking | 2 | Is the 100 KB first-load page budget a pass/fail rule for these pages, and may articles and lessons contain pictures? | product-owner | lead | Gate 2 | answered | a: pictures allowed, small and compressed; the 100 KB first-load limit is a pass/fail rule for the page itself (videos load only on tap) | komy; user-turn:2026-11-27/1 a, 2 yes hide, 3 a, 4 a, 5 yes |
| Q-037 | non-blocking | 2 | Should published content avoid words the built-in checks reject in code (for example 'fee', 'M-Pesa'), or should those checks not apply to published content? | product-owner | lead | Gate 2 | open | — | none |
| Q-038 | blocking | 2 | On the now-public test copy only the test-phones page has a password; the front page and sign-in are open (correcting the lead's read-back of Q-030). Should the front page and sign-in get a password there? If so, where does the 'coming soon' link go? If not, a real farmer could type a real phone number into the open sign-in. | sponsor | lead | Gate 2 | answered | close leftovers: no longer applies under Q-030 option 3; the test copy is not public and keeps made-up data only. (Earlier answer, now moot: a, password the platform pages on the public test copy, with 'coming soon' as plain text.) | komy; user-turn:2026-11-28/all suggestions, close leftovers |
| Q-039 | non-blocking | 2 | How many minutes is 'a few minutes' in the reload rule for counting visits? | product-owner | lead | Gate 2 | answered | close leftovers: no longer applies under Q-030 option 3 (separate public website; the reload rule was dropped and the test copy is not public) | komy; user-turn:2026-11-28/all suggestions, close leftovers |
| Q-040 | non-blocking | 2 | After launch, do the pages move to production, and do the visit counts carry over? | sponsor | lead | Gate 2 | open | — | none |
| Q-041 | non-blocking | 2 | On the public test copy only blog and academy pages are open (Q-038). Do the health page, the uptime callback and the SMS webhook stay reachable without the new password? Each is guarded by a secret in its address or used by the host's health check. | product-owner | lead | Gate 2 | answered | close leftovers: no longer applies under Q-030 option 3 (separate public website; the reload rule was dropped and the test copy is not public) | komy; user-turn:2026-11-28/all suggestions, close leftovers |
| Q-042 | blocking | 2 | On the separate public blog site, how does komy sign in to publish, is there a second step (like an authenticator code), and may anyone else hold access? | product-owner | lead | Gate 2 | answered | all suggestions: only komy publishes, signing in with a password plus an authenticator code, like the back office today; no one else holds access | komy; user-turn:2026-11-28/all suggestions |
| Q-043 | blocking | 2 | Before launch, how do approved SMS tips get onto the separate blog site? | product-owner | lead | Gate 2 | answered | all suggestions: before launch komy copies each approved SMS tip in by hand and approves it for the web; no automatic link to the platform before launch | komy; user-turn:2026-11-28/all suggestions |
| Q-044 | blocking | 2 | Before launch, which suppliers count as 'in group buying' (whom articles must never name), and where is that list kept? | product-owner | lead | Gate 2 | answered | all suggestions: komy keeps a short list of group-buying suppliers on the blog site, in its back office, and the check uses that list | komy; user-turn:2026-11-28/all suggestions |
| Q-045 | blocking | 2 | If the hosting company keeps readers' internet addresses longer than 7 days and komy cannot delete them, what applies (choose a host that doesn't, accept it, or something else)? | data-owner | lead | Gate 2 | answered | a (simplify, via Q-058): no host-choice requirement on the hosting company's own logs; our own logs 7 days; the privacy note states the host's real period. (Earlier answer, now replaced: choose a host keeping reader addresses 7 days or less or allowing logs off, 2026-11-28.) | komy; user-turn:2026-11-28/a |
| Q-046 | blocking | 2 | Must articles, lessons, web approvals and visit counts survive a rebuild of the site, and is a regular backup wanted? | product-owner | lead | Gate 2 | answered | all suggestions: yes, articles, lessons, web approvals and visit counts must survive a rebuild, with a weekly backup | komy; user-turn:2026-11-28/all suggestions |
| Q-047 | blocking | 2 | May pictures show recognisable people, and must hidden location data be removed from photos before publishing? | data-owner | lead | Gate 2 | answered | all suggestions: pictures may show recognisable people only if they have agreed; the site removes hidden location data from photos automatically | komy; user-turn:2026-11-28/all suggestions, close leftovers |
| Q-048 | blocking | 2 | Are readers told that their internet address may sit in logs for up to 7 days; does existing privacy handling cover the blog site; and should the video note also say YouTube learns which page they are on? | data-owner | lead | Gate 2 | answered | all suggestions: yes, a short privacy note says readers' internet addresses may be kept in logs for up to 7 days and that no cookies are used; and the YouTube note also says YouTube learns which page the reader is on | komy; user-turn:2026-11-28/all suggestions, close leftovers |
| Q-049 | non-blocking | 2 | Keep 'Group buying coming soon' as plain text (no link) on the separate site? | product-owner | lead | Gate 2 | answered | 1 b: a link to the public front page, not plain text (inside the platform). (Earlier answer, now replaced: plain text on the separate site, 2026-11-28.) | komy; user-turn:2026-11-28/1 b, 2 a |
| Q-050 | non-blocking | 2 | How is a pictured person's agreement recorded, given the public blog site holds no personal data? | data-owner | lead | Gate 2 | open | — | none |
| Q-051 | non-blocking | 2 | Does the platform's existing privacy handling (rights requests, breach register) cover the public blog site and its 7-day logs? | data-owner | lead | Gate 2 | open | — | none |
| Q-052 | blocking | 2 | Who runs the blog and academy (backups, updates, log deletion, host rules), and which change to the existing platform is allowed? | sponsor | lead | Gate 2 | answered | komy runs it as part of running the main platform (i run it). Allowed exception to 'no change to the existing platform': a new menu tab plus new blog and academy pages inside the platform; existing pages, texts and SMS rules stay as they are; existing tests unchanged unless the final packet allows a change. (Read back and confirmed 'correct'.) | komy; user-turn:2026-11-28/i run it, but i need the website to be linked to the main platform like adding new additional tab / option b / correct |
| Q-053 | blocking | 2 | The platform's menu shows only to signed-in parties and the public front page has none. How does a reader who is not signed in reach the blog and academy? May the front page change for this, and which roles see the new tab? | product-owner | lead | Gate 2 | answered | all suggestions: the public front page gets a 'Learn' link (blog and academy) for everyone, in its existing section bar; the new tab appears in the menu for every signed-in role (helpers, suppliers, agrovets and komy). This front-page change is allowed in addition to the Q-052 exception. | komy; user-turn:2026-11-28/all suggestions, Q-028 still acceptable |
| Q-054 | blocking | 3 | If keeping reader addresses 7 days or less needs a platform-wide change to log settings, is that allowed? | data-owner | lead | before Gate 3 | answered | all suggestions: yes, a platform-wide change to log settings is allowed so reader addresses are kept 7 days or less | komy; user-turn:2026-11-28/all suggestions, Q-028 still acceptable |
| Q-055 | non-blocking | 2 | May komy prepare real articles and lessons before launch, and where are they kept until then? | product-owner | lead | Gate 2 | answered | 2 a: komy writes real articles and lessons before launch on komy's own device (for example Google Docs or notes on the tablet) and enters them in the platform at launch; test copies keep made-up articles only. (Earlier answer, now replaced: unpublished drafts in the platform, 2026-11-28.) | komy; user-turn:2026-11-28/1 b, 2 a |
| Q-056 | non-blocking | 2 | Once group buying opens at launch, does the link keep saying 'coming soon'? If not, what does it say and when does it change? | product-owner | lead | Gate 2 | answered | all suggestions: from launch day the link says 'Join group buying' | komy; user-turn:2026-11-28/all suggestions (review 004 points) |
| Q-057 | blocking | 2 | What does 'launch' mean for the blog and academy going public and for the start of the 3-month target window? | sponsor | lead | Gate 2 | answered | all suggestions: launch = the day komy switches the real platform on for real farmers, after the launch preconditions are met; the 3-month window starts that day | komy; user-turn:2026-11-28/all suggestions (review 004 points) |
| Q-058 | blocking | 2 | On the production host (Kenya), what if the hosting provider keeps reader addresses longer than 7 days and komy cannot delete them? | data-owner | lead | Gate 2 | answered | a (simplify): our own logs are deleted within 7 days, always; the hosting company's own logs are NOT a launch condition; the privacy note states honestly how long the host keeps them. (Earlier answer, now replaced: a host keeping logs 7 days or less or allowing them off is a launch condition, with the note as fallback, 2026-11-28.) | komy; user-turn:2026-11-28/a |
| Q-059 | blocking | 2 | Does Q-028's acceptance of the front page's form-protection cookie also cover readers arriving through the 'Learn' link? | data-owner | lead | Gate 2 | answered | all suggestions: yes, the same front-page cookie is acceptable via any route, including the 'Learn' link | komy; user-turn:2026-11-28/all suggestions (review 004 points) |
| Q-060 | blocking | 2 | If sign-in codes stop arriving by SMS, how does komy sign in to publish or remove a harmful item? | product-owner | lead | Gate 2 | answered | suggestion: if sign-in codes stop arriving, komy uses the platform's existing back-office recovery steps (the runbook for losing access to the phone or authenticator) | komy; user-turn:2026-11-28/Q060 suggestions |
| Q-061 | blocking | 2 | If the hosting company's log period for reader addresses cannot be found, or has no limit, what does the privacy note say, and do the pages still go public? | data-owner | lead | Gate 2 | answered | all suggestions: the privacy note says plainly 'Our hosting company may keep visitor addresses in its own logs; we do not control how long'; the pages still go public | komy; user-turn:2026-11-28/all suggestions (Q-061, Q-062) |
| Q-062 | blocking | 2 | During an SMS outage, who carries out the technical host-console step to let komy publish or withdraw content? | product-owner | lead | Gate 2 | answered | a: before launch a Claude session writes a step-by-step guide for the sign-in-recovery host-console step; during an SMS outage komy follows it alone; nothing from the real server is shown to a Claude session; if stuck, komy describes the problem in own words, never pasting server output. (Earlier answer, now replaced: komy with live step-by-step help from a Claude session, 2026-11-28.) | komy; user-turn:2026-11-28/a, yes I-002 too |
| Q-063 | blocking | 2 | Is the sign-in recovery guide (for an SMS outage) part of what I-001 delivers, is it rehearsed once on a test copy before launch, and if komy gets stuck does publishing simply wait for SMS to return? | product-owner | lead | Gate 2 | answered | suggestion: the sign-in recovery guide is part of what I-001 delivers; before launch komy practises it once on a test copy, on the tablet, to check it can be followed alone; if komy gets stuck, publishing and withdrawal simply wait until the sign-in texts work again | komy; user-turn:2026-11-28/Q-063 suggestion, I-002 all suggestions |
| Q-064 | blocking | 2 | If the recovery-guide rehearsal (VER-017) is not done before launch, does the platform launch wait, or is it an accepted risk? And does komy accept that a rehearsal on a test copy is not an end-to-end test of the real server step? | risk-owner | lead | Gate 2 | answered | suggestions: (a) the platform launch does not wait for the recovery-guide practice; if it has not been done by launch, the missed practice is recorded as a risk komy accepts at launch; (b) komy knowingly accepts that a practice on a test copy is not an end-to-end test of the real server step | komy; user-turn:2026-11-28/Q-064 suggestions, I-002 all suggestions |

## Assumptions
| ID | Assumption | Validation-owner | State |
| --- | --- | --- | --- |

## Decisions
| ID | Owning-gate | Owner | State | Proposal-hash | Superseded-by |
| --- | --- | --- | --- | --- | --- |

## Risks
| ID | Acceptance-owner | State | Human | Wording | Receipt | Risk-digest |
| --- | --- | --- | --- | --- | --- | --- |

## Coverage
Coverage: not computed

## Invalidations
| When | From-gate | Impact | Invalidated | Reason | Human | Receipt |
| --- | --- | --- | --- | --- | --- | --- |

## Execution handoff receipts
| When | Key | Hash | Event | Detail |
| --- | --- | --- | --- | --- |

## Transition log
| When | From | To | Owner | Evidence |
| --- | --- | --- | --- | --- |
| 2026-11-27T17:53:04Z | intake | discovery | business-analyst | Requester confirmed restated idea (user-turn:2026-11-27/yes, web pages, any farmer in Kenya): free public web page where any farmer in Kenya enters what they have and what they want and gets a farm plan and building layout, plus a blog and a web-page academy, as an add-on leaving the SMS group-buying platform unchanged. |
| 2026-11-27T22:28:28Z | discovery | requirements-review | independent-challenger | Requirements v001 frozen (sha256:1b4a738919fd7b4e4a6edbba2d898b9dfb87b5ad1d817ed65859b0e48fd7b850); analyst marked ready; no blocking questions open |
| 2026-11-27T22:32:04Z | requirements-review | requirements-rework | business-analyst | reviews/requirements-001.md CHANGES_REQUESTED: F-001..F-013 |
| 2026-11-27T23:28:42Z | requirements-rework | requirements-review | independent-challenger | Requirements v002 frozen (sha256:599aebd3bdbdc78c51e8437d9ceded7fb7a2ac43b599c41ce56022cbf5bde57d) after rework of review 001; no blocking questions open |
| 2026-11-27T23:31:28Z | requirements-review | requirements-rework | business-analyst | reviews/requirements-002.md CHANGES_REQUESTED: F-014..F-023 (F-001..F-013 closed fixed) |
| 2026-11-28T03:56:44Z | requirements-rework | requirements-review | independent-challenger | Requirements v003 frozen (sha256:1d3ca12f49c0603a6b6a4c29bd6f18aa3923ad06deb1a69e6048910d0a693d18) after rework of review 002 under the owner's reframing (Q-030 option 3); no blocking questions open |
| 2026-11-28T03:59:09Z | requirements-review | requirements-rework | business-analyst | reviews/requirements-003.md CHANGES_REQUESTED: F-024..F-029 (F-001..F-023 closed fixed) |
| 2026-11-28T05:56:55Z | requirements-rework | requirements-review | independent-challenger | Requirements v004 frozen (sha256:ad34c8b16f23801738c437e50c6ddaffe35cf13f9d9905a29ae8a3fcd610e69a) after rework of review 003 under the owner's reframing to option b (inside the platform); no blocking questions open |
| 2026-11-28T05:59:38Z | requirements-review | requirements-rework | business-analyst | reviews/requirements-004.md CHANGES_REQUESTED: F-030..F-035 (F-024..F-029 closed fixed) |
| 2026-11-28T06:15:51Z | requirements-rework | requirements-review | independent-challenger | Requirements v005 frozen (sha256:6c71fe14cbe370627befb684f8ed4c87b215e5b538462079ab477de8381080f1) after rework of review 004; no blocking questions open |
| 2026-11-28T06:18:14Z | requirements-review | requirements-rework | business-analyst | reviews/requirements-005.md CHANGES_REQUESTED: F-036..F-040 (F-001..F-035 closed fixed) |
| 2026-11-28T10:43:59Z | requirements-rework | requirements-review | independent-challenger | Requirements v006 frozen (sha256:cdb0c6c5a802c800f2ffcf04e59e394ef6a25b2954f7a485f208e8718214da78) after rework of review 005; no blocking questions open |
| 2026-11-28T10:46:00Z | requirements-review | requirements-rework | business-analyst | reviews/requirements-006.md CHANGES_REQUESTED: F-041..F-044 (F-001..F-040 closed fixed) |
| 2026-11-28T16:08:37Z | requirements-rework | requirements-review | independent-challenger | Requirements v007 frozen (sha256:971bd7c3c5f9128081f24ecc64b60c0b148fd545727b94c8b67ba8b5c3af693d) after rework of review 006; no blocking questions open |
| 2026-11-28T16:10:41Z | requirements-review | requirements-rework | business-analyst | reviews/requirements-007.md CHANGES_REQUESTED: F-045..F-047 (F-001..F-044 closed fixed) |
| 2026-11-28T16:13:41Z | requirements-rework | requirements-review | independent-challenger | Requirements v008 frozen (sha256:a3ddf8ea01bcd877beb501db95dc082f29a6540a33592ab2afa0b31e6c19baab) after rework of review 007; no blocking questions open |
| 2026-11-28T16:15:56Z | requirements-review | requirements-rework | business-analyst | reviews/requirements-008.md CHANGES_REQUESTED: F-048..F-051 (F-001..F-047 closed fixed) |
| 2026-11-28T16:20:03Z | requirements-rework | requirements-review | independent-challenger | Requirements v009 frozen (sha256:7b0d0f94f6bc41520618d89eeebe5db2e5e4ae4d4aadc97b46c266a14ef810f9) after rework of review 008; no blocking questions open |
| 2026-11-28T16:21:52Z | requirements-review | requirements-rework | business-analyst | reviews/requirements-009.md CHANGES_REQUESTED: F-052, F-053 (F-001..F-051 closed fixed) |
| 2026-11-28T16:22:28Z | requirements-rework | requirements-review | independent-challenger | Requirements v010 frozen (sha256:d7ad5a8ffde18d8ab0abea0f39c70bbe7b71b185a16475e85e352d9ac9e2d26f) after rework of review 009; no blocking questions open |
| 2026-11-28T16:24:07Z | requirements-review | requirements-approval | human:komy (product-owner) | reviews/requirements-010.md PASS (F-001..F-053 closed; F-054 low, non-blocking: tell komy Q-064(a) timing changed at read-back) |
