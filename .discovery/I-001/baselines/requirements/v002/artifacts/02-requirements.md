# Requirements

> Author: business analyst. Every graph node is a level-two heading with its
> machine fields on the lines directly below it (no blank line in between).
> `Links` and `Verification` take comma-separated exact ids. Prose mentions do
> not create edges.
>
> Status: **ready for requirements review (pass 002).** komy has answered
> every decision raised by review 001 (Q-020, Q-021, Q-028 to Q-036, Q-038;
> SRC-026, SRC-028). No blocking question remains. The open questions
> (Q-017, Q-018, Q-027, Q-037, Q-039, Q-040 and the proposed PQ-41) are
> non-blocking. Q-019 and Q-024 were re-confirmed after read-back
> (SRC-024); their earlier recorded answers survive only in the planning
> repository's history (commit fb77912), because the question rows were
> overwritten in place. Every `Priority` value, every RISK `Treatment`,
> FR-004's re-approval-after-edit rule and NFR-004's "0 bytes before tap"
> measure are the analyst's proposals. komy has not confirmed them and
> decides them at the Gate 2 approval.

## Rework of review 001
| Finding | What changed | Resolved by |
| --- | --- | --- |
| F-001 | BR-001, CON-004 and VER-011: the Droplet test copy serves the public pages with real articles and videos before launch; the test-copy rule becomes "real articles allowed, still no real personal data". FR-009: the group-buying link says "coming soon" | Q-030, Q-020 (SRC-026); Q-038 (SRC-028): on the public test copy only the blog and academy pages are open, the platform pages get a simple password, and "coming soon" is plain text with no link |
| F-002 | BR-005, FR-005, FR-006, FR-008: a tip appears on the web only after komy's separate web approval, with the content rules confirmed; withdrawing it from the web leaves its SMS approval alone | Q-031 (SRC-026) |
| F-003 | BR-002, NFR-003, VER-002, RISK-013: technical logs holding reader addresses are allowed only if deleted within 7 days, covering container output, web-server and proxy logs, the host's firewall and other host logs, and the hosting provider's logs; the application stores none | Q-032 (SRC-026); SRC-025 evidence (low confidence on tool defaults) |
| F-004 | BR-004, the brief's non-goal and the glossary: only building measurements are banned; feed and water amounts are allowed; the BR-006 example stands | Q-021 (SRC-026) |
| F-005 | OUTCOME-001, FR-010, VER-011, RISK-005: a visit is one page opened by a real browser, not a search-engine robot, while komy is not signed in; reloads within a few minutes do not count again | Q-033 (SRC-026); the exact minutes are open, Q-039 (non-blocking) |
| F-006 | FR-009 and BR-002: "coming soon" is now plain text with no link, so no reader is sent to the front page and its cookie; blog and academy pages set no cookie | Q-038 (SRC-028), which makes Q-028 moot |
| F-007 | VER-012 checks only what BR-006 requires | Q-037 stays open, non-blocking |
| F-008 | FR-012: a short note above each video, before play, says that playing connects to YouTube, which will see the reader's internet address | Q-034 (SRC-026) |
| F-009 | CON-005, FR-011: YouTube is allowed on blog posts too, tap to load, with the same note. New FR-013: outside links are allowed and hide which page the reader came from | Q-029, Q-035 (SRC-026) |
| F-010 | NFR-001: the 100 KB first load is a pass/fail rule for the page itself, pictures included, videos excluded because they load on tap; pictures allowed, small and compressed | Q-036 (SRC-026) |
| F-011 | Brief provenance corrected; register rows SRC-008, SRC-021 and SRC-024 aligned; history of Q-019 and Q-024 noted above | The lead records the reopening of Q-019 and Q-024 in MANIFEST.md (outside the analyst's authority) |
| F-012 | FR-005 proposed priority raised to must, to match RISK-001 and RISK-002 | komy confirms at approval |
| F-013 | GOAL-001 and CON-001 share one wording; CON-001 names the two existing test-copy behaviours komy chose to change (real content allowed, Q-030; a simple password on the platform pages, Q-038) | PQ-41 (non-blocking) for the machine addresses |

## Open items
| Question | Class | Blocks | What stays unknown until answered |
| --- | --- | --- | --- |
| PQ-41 (proposed) machine addresses on the public test copy | non-blocking (product-owner) | CON-001, CON-004, VER-013 | Q-038 opens only the blog and academy pages. Do the health page, the uptime callback and the SMS webhook stay reachable without the new password? Each is guarded by a secret in the address or used by the host's health check (SRC-027). Putting them behind the password would change existing behaviour and could stop the uptime monitor. |
| Q-039 reload window | non-blocking (product-owner) | FR-010, VER-011 | How many minutes is "a few minutes" in the Q-033 reload rule? |
| Q-040 after launch | non-blocking (sponsor) | BR-001, VER-011 | When the platform launches, do the blog and academy move to production, and do the visit counts carry over if this happens inside the first 3 months? |
| Q-037 build-check word lists for content | non-blocking (product-owner) | BR-006, VER-012 | Should published content also avoid the code-level no-fee and no-money-path words, although Q-016 allows them? |
| Q-017 weekly topics, today's answers, blog vs academy | non-blocking | FR-002 | What the first content covers; how videos, lessons and tips are grouped or ordered |
| Q-018 correcting wrong content | non-blocking | FR-006, RISK-006, RISK-008, RISK-012 | How fast wrong content is corrected or withdrawn (who: komy, per Q-008) |
| Q-027 one video per language? | non-blocking | FR-007 | Must every video exist in both languages, or may a video be in one language only, and are subtitles wanted? |

## Current process
1. A farmer with a question about poultry keeping asks komy; komy reports
   this happens every week (SRC-015). How farmers reach komy and how komy
   answers is `unknown` (Q-017).
2. The platform has no public article or learning pages. Without the
   normal party sign-in, only the front page, the sign-in steps, sign-out,
   health, the secret-guarded SMS webhook and uptime callback, and the
   built-in admin login are reachable; the terms page needs a signed-in
   party (SRC-007).
3. The existing SMS tips academy lets komy alone write an English and a
   Swahili tip of at most 3 SMS segments ending with the stop line, check it
   against the tip content rule, approve it and order it for a weekly SMS
   send to registered farmers; editing an approved tip clears its approval
   (SRC-006). This pillar is switched off in Release 1 (SRC-013), so no tips
   reach farmers today.
4. Nothing about readers is collected today because there are no readers,
   and no page visits are counted (SRC-017).
5. The platform shows no videos. Every page today is self-contained, with
   inline styling and no script, and loads nothing from another site
   (SRC-022).

## Target process
1. komy writes a blog article or a written academy lesson, in English and
   Swahili, with small, compressed pictures if wanted (Q-008, Q-010, Q-036).
   For the academy, which is mainly training videos, komy uploads each video
   to YouTube and adds it to the academy; blog posts may also show YouTube
   videos (Q-022, Q-029). Videos are in English and in Swahili (Q-026).
2. komy checks it against the tip content rule (no medicine, vaccine
   product, dose or diagnosis; health problems referred to a registered vet
   or para-professional), against the general-advice-only limit (no building
   measurements or specifications, which stay in I-002; feed and water
   amounts per bird are allowed), and against the supplier limit (products,
   brands, prices and other sites may be named, never a group-buying
   supplier) (SRC-018, SRC-019, SRC-026).
3. komy approves it; only then does it become public (Q-008).
4. The web academy shows komy's approved training videos and written
   lessons, and those SMS tips that komy has separately approved for the
   web under the same checks (Q-031). The SMS tips' writing, approval,
   switch and sending stay as they are (CON-001).
5. Any reader in Kenya opens the blog or academy on the public Droplet test
   copy, free, without signing in, and reads (Q-030). Each page carries a
   plain-text note that group buying is "coming soon", with no link
   (Q-020, Q-038). The
   reader enters nothing; the blog and academy pages set no cookie; the
   application stores no reader address; short-term technical logs that
   include addresses are deleted within 7 days (Q-032); the platform counts
   visits anonymously, per page per day (Q-015). Outside links in content
   hide which page the reader came from (Q-035). Above each video a short
   note says that playing it connects to YouTube, which will see the
   reader's internet address; the YouTube player appears and the video
   loads only after the reader taps play (Q-023, Q-025, Q-034).
6. The pages go public on the Droplet test copy before the launch
   preconditions are met; there, real articles and videos are allowed and
   real personal data still is not (Q-030). On that copy only the blog and
   academy pages are open; the platform pages (front page, sign-in, admin
   login) ask for a simple password, and test-phones keeps its own (Q-038).
   What happens after launch is open (Q-040).
7. komy reads the visit counts to judge the target: 100 page visits a month
   across all blog and academy pages over the first 3 months after the
   pages go public. A visit is one page opened by a real browser, not a
   search-engine robot, while komy is not signed in; reloads within a few
   minutes do not count again (Q-019, Q-033; minutes open, Q-039). If an
   item is wrong, komy withdraws or corrects it (Q-008; speed open in
   Q-018).

## Exceptions and manual fallbacks
| Situation | What happens | Manual fallback |
| --- | --- | --- |
| Reader has no smartphone or no data bundle | Cannot read web pages | As today: ask komy (Q-017); the SMS group buying is unchanged; SMS tips stay off in Release 1 (SRC-013) |
| Reader wants to ask a question or comment | No form exists: no details are entered (SRC-014) | As today: ask komy by the existing route (Q-017) |
| Article touches a sick bird, medicine or dose | The tip content rule applies (Q-008) | The article refers the reader to a registered vet or para-professional (SRC-006) |
| Reader wants house sizes, densities or building specifications | Not given: no building measurements; those stay in I-002 (Q-014, Q-021) | The farm planner, once I-002 delivers it |
| An SMS tip contains a building measurement or names a group-buying supplier | komy does not approve it for the web (Q-031); it can still go by SMS under its own rules | None needed; the SMS approval is untouched (CON-001) |
| A reused SMS tip ends with the SMS stop line ("To stop tips, reply TIPS OFF.") | The line makes no sense on a web page (SRC-020) | How tip text is shown on the web is a Gate 3 matter; the SMS text itself does not change (CON-001) |
| A supplier named in an article later joins group buying | The article now breaks the supplier limit (Q-016) | komy withdraws or edits the article (FR-006); how fast is open (Q-018) |
| An error is found in a published item | komy withdraws or corrects it (FR-006) | Until withdrawn, the wrong item stays visible; speed open (Q-018) |
| komy is unavailable | Nothing new is published; published items stay as they are | None needed; no deadline (SRC-016) |
| Content wording trips an existing build check (for example a fee word or a messaging-app name) | If the wording is in application code or a page template, the build fails; content kept as data is not scanned (SRC-009); where content lives is a Gate 3 matter | Reword the item; any change to the checks themselves is outside this initiative (CON-001) |
| A page fails to load | Reader sees an error | Reader tries later or asks komy; no other fallback identified |
| Pages go public before group buying is open to real farmers | The pages run on the Droplet test copy; a plain-text note says group buying is "coming soon" (Q-030, Q-020, Q-038) | Readers keep asking komy as today (Q-017) |
| A real farmer finds the test copy's front page or sign-in | A password prompt stops them before any sign-in step (Q-038) | None needed; only komy and testers hold the password |
| komy wants to write or approve content on the public test copy | komy enters the simple password, then signs in as today (Q-038) | None needed |
| A video is removed, made private or blocked on YouTube | The academy item shows no playable video | komy withdraws or replaces the item (FR-006); speed open (Q-018) |
| YouTube is unreachable, or the reader cannot afford the video data | The video does not play; the reader paid nothing for video unless they tapped play (Q-025) | Reader uses written lessons, SMS tips or the blog; no length limit is set (Q-025) |
| YouTube shows other videos or adverts around or after komy's video | After the tap, the reader may see content that breaks the tip content rule or names a group-buying supplier (RISK-010) | None identified; outside komy's control once YouTube is allowed (Q-024) |
| Reader taps play | The note above the video has told the reader that YouTube will see their internet address (Q-034); YouTube then receives it and may set cookies (Q-023) | A reader who does not want that does not tap; written lessons and tips remain |
| Search engines or komy (signed out) open the pages | Search-engine robots are not counted; komy's signed-out visits are (Q-033) | None; RISK-005 |
| Technical logs with reader addresses are not deleted within 7 days | The Q-032 promise is broken (RISK-013) | komy deletes them by hand; how is a Gate 3 matter |
| Visit counting fails for a day | That day's counts are missing | komy judges the target on the days counted; no other fallback identified |

## BR-001 - Anyone in Kenya can read the blog and web academy free, without signing in
Owning-gate: 2
Links: OUTCOME-001
Statement: Every published blog article and web academy item can be read by anyone, free of charge, without signing in or registering. Before the platform launches, the pages are public on the Droplet test copy with real articles and videos; there, only the blog and academy pages are open, and the platform pages (front page, sign-in, admin login) ask for a simple password. Where the pages run after launch is open (Q-040).
Source: SRC-001, SRC-014, SRC-018 (Q-012), SRC-026 (Q-030), SRC-028 (Q-038)
Rationale: The sponsor scoped I-001 to free public pages for any farmer in Kenya and chose the test copy as the place to go public before launch.
Owner: product-owner
Priority: must
Consequence-of-omission: Readers who are not registered group-buying farmers could not read the content, defeating the purpose.
Example: A person in Kisumu who has never used the platform opens the blog on the test copy's web address and reads an article without any sign-in step.
Acceptance-oracle: On the Droplet test copy, a visitor with no account and no session can open every published item and sees no sign-in prompt, no password prompt and no charge; the front page, sign-in and admin login ask for the simple password first; the test-phones page still asks for its own password.
Assumptions: none
Dependencies: CON-001, CON-004
Open-questions: Q-040

## BR-002 - No reader details are entered or kept; visits are counted anonymously only
Owning-gate: 2
Links: OUTCOME-001
Statement: No reader enters any details. Blog and academy page responses set no cookie, and the application stores no reader address and nothing that identifies a reader; the only thing it keeps about reading is an anonymous count of visits per page per day. Short-term technical logs that include readers' internet addresses are allowed only if deleted within 7 days; this covers every log on the copy that could hold one: container output, web-server and proxy logs, firewall logs on the host, other host logs, and logs kept by the hosting provider. Nothing is sent to YouTube unless the reader taps play on a video. Outside links hide which page the reader came from. Blog and academy pages do not link readers to the platform's front page or sign-in (Q-038).
Source: SRC-014, SRC-018 (Q-015), SRC-023 (Q-023), SRC-025, SRC-026 (Q-032, Q-035), SRC-028 (Q-038); how the deletion is done is a Gate 3 matter
Rationale: The sponsor removed the customer-data trigger by excluding reader details; the data-owner allowed anonymous counts and short-lived technical logs.
Owner: data-owner
Priority: must
Consequence-of-omission: Reader data would become personal data under the existing privacy rules and would reopen the profile decision; or success could not be measured.
Example: A reader reads three articles and leaves; afterwards the application holds only the three pages' visit counts for that day, and 8 days later no log anywhere on the copy holds that reader's address.
Acceptance-oracle: After scripted visits: the only new application data is per-page per-day counts; no blog or academy response set a cookie; no application data holds a visitor's address; no container-output, web-server, proxy, firewall, other host or hosting-provider log holds a visitor's address 7 days after the visit; before a reader taps play, no request goes to YouTube; following an outside link sends no referring page.
Assumptions: none
Dependencies: none
Open-questions: none

## BR-003 - Only content komy has approved is public
Owning-gate: 2
Links: OUTCOME-001
Statement: komy writes and approves every blog article and academy lesson; an item becomes public only after komy approves it.
Source: SRC-006, SRC-018 (Q-008)
Rationale: Public advice to farmers carries the platform's name; the SMS tips already require komy's approval.
Owner: product-owner
Priority: must
Consequence-of-omission: Unchecked or draft content could reach the public.
Example: Given an article saved but not approved, when a reader opens the blog, then that article does not appear.
Acceptance-oracle: An item komy has not approved never appears on a public page; only komy's account can approve or withdraw.
Assumptions: none
Dependencies: none
Open-questions: none

## BR-004 - Content follows the tip content rule and gives no building measurements
Owning-gate: 2
Links: OUTCOME-001
Statement: Every published item, SMS tips shown on the web included, follows the SMS tip content rule ("General husbandry only: no medicine, vaccine product, dose or diagnosis, and health problems are referred to a registered vet or para-professional") and gives no building measurements or building specifications, which stay in I-002. Feed and water amounts per bird are allowed.
Source: SRC-006, SRC-018 (Q-008), SRC-019 (Q-014), SRC-026 (Q-021)
Rationale: Medicine and dose advice, or building measurements someone builds from, could harm birds or people; the split removed the safety trigger on this basis.
Owner: product-owner
Priority: must
Consequence-of-omission: Harmful or out-of-scope advice could be published, and the standard profile might no longer fit.
Example: An article may say how much water a layer drinks a day; it may not give a house width, a cage size or a number of birds per square metre.
Acceptance-oracle: No published item names a medicine, vaccine product, dose or diagnosis, or gives a measurement or specification of a house, cage, run, store, opening or other building, or a bird density per area.
Assumptions: none
Dependencies: CON-003
Open-questions: none

## BR-005 - The web academy is mainly training videos, plus written lessons and web-approved SMS tips
Owning-gate: 2
Links: OUTCOME-001
Statement: The web academy is mainly educational training videos that komy uploads to YouTube, and also holds written lessons and those SMS tips komy has separately approved for the web. Approving or withdrawing a tip for the web does not change its SMS approval, and the SMS tips' writing, approval, switch and sending stay unchanged.
Source: SRC-006, SRC-013, SRC-018 (Q-008), SRC-021 (Q-022), SRC-026 (Q-031)
Rationale: komy chose videos as the main way to teach and reuses tips, but only after checking each one for the web.
Owner: product-owner
Priority: must
Consequence-of-omission: The academy would not offer what komy intends, unchecked tips could reach the public, or the SMS tips area could change by accident.
Example: Given an approved video "Cleaning drinkers", an approved written lesson, one tip approved for the web and one tip approved only for SMS, when a visitor opens the academy, then the video, the lesson and the first tip are listed and the second tip is not.
Acceptance-oracle: Every approved video and written lesson, and every tip approved for the web, appears in the web academy; no other tip appears; the SMS tips tests at the base SHA still pass unchanged.
Assumptions: none
Dependencies: CON-001
Open-questions: none

## BR-006 - Content may name and link products, brands, prices and sites, never a group-buying supplier or a komy fee
Owning-gate: 2
Links: OUTCOME-001
Verification: VER-012
Statement: Published content may name products, brands, prices and other websites, and may link to outside websites, but never names a supplier who is in group buying; it states no komy fee, charge or subscription. Whether content should also avoid the code-level build-check words is open (Q-037, non-blocking).
Source: SRC-009, SRC-018 (Q-016), SRC-026 (Q-035)
Rationale: komy allowed commercial mentions and outside links except group-buying suppliers; the platform's no-fee rule binds everything.
Owner: product-owner
Priority: must
Consequence-of-omission: An article could favour one group-buying supplier over others or contradict the no-fee promise.
Example: An article may say "a 50 kg bag of layers mash from brand X costs about KES 3,000 in some shops" and link to brand X's website; it may not name a supplier that takes part in group buying.
Acceptance-oracle: No published item names a supplier registered in group buying at the time of approval, and no item states a komy fee, charge or subscription.
Assumptions: none
Dependencies: CON-002
Open-questions: Q-037

## FR-001 - Public blog pages
Owning-gate: 2
Links: BR-001
Verification: VER-001
Statement: The platform shows a public list of published blog articles and a page for each article, open without sign-in.
Source: SRC-001, SRC-014
Rationale: Delivers the blog part of the scope.
Owner: product-owner
Priority: must
Consequence-of-omission: There is no blog.
Example: Given two published articles and one unpublished, when a visitor with no session opens the blog list, then the two published articles are listed and each opens.
Acceptance-oracle: With no session, the blog list returns the published articles only and each article page shows its text with no sign-in prompt.
Assumptions: none
Dependencies: none
Open-questions: none

## FR-002 - Public web academy pages
Owning-gate: 2
Links: BR-001, BR-005
Verification: VER-001, VER-008
Statement: The platform shows public web academy pages listing approved training videos, written lessons and SMS tips, with a page for each, open without sign-in; how items are grouped or ordered is open (Q-017).
Source: SRC-001, SRC-014, SRC-018 (Q-008), SRC-021 (Q-022)
Rationale: Delivers the academy part of the scope.
Owner: product-owner
Priority: must
Consequence-of-omission: There is no web academy.
Example: Given one approved video, one approved lesson and one approved tip, when a visitor with no session opens the academy, then all three are listed and open.
Acceptance-oracle: With no session, the academy pages return approved videos, lessons and tips only, each reachable with no sign-in prompt.
Assumptions: none
Dependencies: none
Open-questions: Q-017

## FR-003 - No reader input, no cookies, nothing identifying stored
Owning-gate: 2
Links: BR-002
Verification: VER-002
Statement: Blog and academy pages offer no form, comment box, sign-up or contact field; their responses set no cookie; the platform stores no reader address or other identifying value; video pages contact YouTube only after the reader taps play.
Source: SRC-014, SRC-017, SRC-018 (Q-015), SRC-023 (Q-023)
Rationale: Implements "no farmer details entered or kept" as komy defined it. The platform can set three kinds of cookie today (SRC-017); how the new pages avoid them is a Gate 3 matter.
Owner: data-owner
Priority: must
Consequence-of-omission: Reader details could be entered or kept.
Example: Given any blog or academy page, when a visitor with no session opens it, then the response sets no cookie and the page contains no input field.
Acceptance-oracle: Inspection of every public blog and academy page finds zero input fields; responses to a visitor with no session carry zero cookies of any kind, including the session, form-protection and messages cookies the platform can set today (SRC-017); after scripted visits, no stored value contains the visitor's address; a video page makes no request to YouTube until play is tapped.
Assumptions: none
Dependencies: none
Open-questions: none

## FR-004 - Unapproved content is never public
Owning-gate: 2
Links: BR-003
Verification: VER-003
Statement: An item komy has not approved, or whose approval was cleared, never appears on a public page; editing an approved item clears its approval until komy approves again, as SMS tips already do.
Source: SRC-006, SRC-018 (Q-008)
Rationale: Keeps drafts and unchecked edits away from readers; reused tips already behave this way. For blog articles and new lessons this mirrors the tips and is the analyst's proposal for komy to confirm at the Gate 2 approval.
Owner: product-owner
Priority: must
Consequence-of-omission: Drafts or unchecked edits could be read by the public.
Example: Given an approved article, when komy edits its text, then the article leaves the public pages until komy approves it again.
Acceptance-oracle: A draft item and an edited, not re-approved item are absent from every public list and their pages are not reachable.
Assumptions: none
Dependencies: none
Open-questions: none

## FR-005 - Content rules shown and confirmed at approval
Owning-gate: 2
Links: BR-004, BR-006
Verification: VER-004
Statement: When komy approves a blog article, written lesson, training video, or an SMS tip for the web, the tip content rule, the no-building-measurements limit and the no-group-buying-supplier limit are shown in full and komy confirms they were applied.
Source: SRC-006, SRC-018 (Q-008, Q-016), SRC-019 (Q-014), SRC-026 (Q-021, Q-031)
Rationale: The SMS tips already show the tip rule in full at approval and record komy's confirmation. This is the proposed treatment of RISK-001 and RISK-002, so its proposed priority matches theirs.
Owner: product-owner
Priority: must
Consequence-of-omission: komy could forget a rule; nothing would show it was applied; RISK-001 and RISK-002 would have no treatment.
Example: Before approving a tip for the web, komy sees the three rules and ticks that each was applied; without the tick, web approval does not complete.
Acceptance-oracle: No approval of an article, lesson, video or tip-for-the-web can complete without the confirmation, and the confirmation is recorded with the approval.
Assumptions: none
Dependencies: none
Open-questions: none

## FR-006 - komy withdraws a published item
Owning-gate: 2
Links: BR-003
Verification: VER-003
Statement: komy can take a published blog article, lesson or video off the public pages at once, and can withdraw a tip's web approval without changing its SMS approval; how fast wrong content must be corrected is open (Q-018).
Source: SRC-018 (Q-008), SRC-026 (Q-031); speed open in Q-018
Rationale: A wrong item, one naming a supplier who has since joined group buying, or a video no longer available on YouTube needs a way off the public pages.
Owner: product-owner
Priority: should
Consequence-of-omission: A wrong item stays public until a code change, or until the SMS tips area is changed, which CON-001 forbids.
Example: Given a tip approved for SMS and for the web, when komy withdraws its web approval, then it leaves the web academy and is still approved for SMS.
Acceptance-oracle: After withdrawal the item is absent from every public list and its page is not reachable; a withdrawn tip's SMS approval is unchanged.
Assumptions: none
Dependencies: FR-004
Open-questions: Q-018

## FR-007 - Every item in English and Swahili
Owning-gate: 2
Links: BR-001
Verification: VER-010
Statement: Every blog article, written lesson and SMS tip is published in English and in Swahili, and the reader can choose either; the academy offers videos in English and videos in Swahili, each labelled with its language.
Source: SRC-009, SRC-018 (Q-010), SRC-023 (Q-026)
Rationale: komy chose both languages, matching every farmer-facing SMS text today.
Owner: product-owner
Priority: must
Consequence-of-omission: Readers who read or understand only one of the languages would be left out.
Example: Given an approved article, when a reader switches to Swahili, then the Swahili text of the same article is shown; given a Swahili video, its listing says it is in Swahili.
Acceptance-oracle: No written item can be approved without both texts, every published written item shows in either language, and every published video shows its language; whether every video must exist in both languages is open (Q-027).
Assumptions: none
Dependencies: none
Open-questions: Q-027

## FR-008 - Web academy reuses SMS tips without changing them
Owning-gate: 2
Links: BR-005
Verification: VER-008
Statement: komy approves an SMS tip for the web separately from its SMS approval; the web academy shows the English and Swahili text of web-approved tips only, without changing how tips are written, approved, switched or sent; how the SMS stop line is treated on the web is a Gate 3 matter.
Source: SRC-006, SRC-013, SRC-018 (Q-008), SRC-020, SRC-026 (Q-031)
Rationale: Implements the reuse choice while keeping the SMS tips area unchanged.
Owner: product-owner
Priority: must
Consequence-of-omission: Tips would have to be written twice, unchecked tips could reach the web, or the SMS area could change.
Example: Given the SMS tips switch is off and one tip is approved for the web, when a visitor opens the academy, then the tip is shown on the web and no SMS is sent.
Acceptance-oracle: Web-approved tips appear in the web academy whatever the SMS tips switch says, and no other tip appears; the SMS tips tests at the base SHA still pass unchanged.
Assumptions: none
Dependencies: CON-001
Open-questions: none

## FR-009 - Each page carries a plain-text "coming soon" group-buying note
Owning-gate: 2
Links: BR-001
Verification: VER-013
Statement: Each blog and academy page shows a plain-text note that group buying is "coming soon" until group buying opens; the note is not a link and sends the reader nowhere.
Source: SRC-018 (Q-011), SRC-026 (Q-020), SRC-028 (Q-038)
Rationale: komy wants readers to know group buying is coming without sending them to platform pages that are password-protected on the test copy; this replaces the link in Q-020 and makes the Q-028 front-page cookie case moot.
Owner: product-owner
Priority: should
Consequence-of-omission: Readers would not learn that group buying is coming.
Example: Given any article page before group buying opens, when a reader looks at it, then it shows "Group buying: coming soon" as plain text, with nothing to tap.
Acceptance-oracle: Every public blog and academy page shows the note, in the page's language, while group buying is not open, and the note contains no link.
Assumptions: none
Dependencies: CON-001
Open-questions: none

## FR-010 - Anonymous visit count per page per day
Owning-gate: 2
Links: BR-002
Verification: VER-011
Statement: The platform counts visits to each public blog and academy page per day, anonymously. A visit is one page opened by a real browser, not a search-engine robot, while komy is not signed in; reloads within a few minutes do not count again. komy can see the counts per page per day and the total across all pages per month.
Source: SRC-018 (Q-007, Q-015), SRC-021, SRC-024 (Q-019), SRC-026 (Q-033)
Rationale: Lets komy judge the success target without keeping reader details.
Owner: data-owner
Priority: must
Consequence-of-omission: Success could not be shown.
Example: Given a browser opens article A, reloads it 1 minute later, and a search-engine robot opens it too, when komy opens the counts, then article A shows 1 visit for that day.
Acceptance-oracle: Scripted visits produce exactly matching per-page per-day counts and month totals; visits while signed in as komy, requests from search-engine robots and reloads inside the reload window add nothing; nothing else is stored about the visits. The reload window in minutes is open (Q-039).
Assumptions: none
Dependencies: FR-003
Open-questions: Q-039

## FR-011 - komy adds a YouTube training video to the academy or a blog post
Owning-gate: 2
Links: BR-005
Verification: VER-014
Statement: komy adds a training video that komy has uploaded to YouTube to the academy or to a blog post, with a title, description and language, and approves it under FR-005 before it is public; on the page, the YouTube player appears and the video loads only after the reader taps play, and nothing goes to YouTube before that tap; no video length limit applies.
Source: SRC-021 (Q-022), SRC-023 (Q-023, Q-025), SRC-024 (Q-024), SRC-026 (Q-029)
Rationale: Videos are the academy's main content, komy hosts them on YouTube, and blog posts may show them too.
Owner: product-owner
Priority: must
Consequence-of-omission: The academy could not show its main content.
Example: Given komy has uploaded "Cleaning drinkers" to YouTube and approved it in the academy, when a reader opens its page, then the title, description, the FR-012 note and a play button show, and when the reader taps play, then the YouTube player loads and plays.
Acceptance-oracle: An added, approved video appears where komy placed it and an unapproved one does not; opening a page with an approved video makes no request to YouTube; after tapping play, the video plays.
Assumptions: none
Dependencies: FR-004, FR-005
Open-questions: none

## FR-012 - A note above each video before play
Owning-gate: 2
Links: BR-002
Verification: VER-014
Statement: Above each video, before the reader taps play, a short note says that playing the video connects to YouTube, which will see the reader's internet address; the note is in the page's language.
Source: SRC-023 (Q-023), SRC-026 (Q-034)
Rationale: The data-owner's acceptance of tap to load rests on the reader choosing to tap, and a reader cannot choose without knowing.
Owner: data-owner
Priority: must
Consequence-of-omission: Readers could send their internet address to YouTube without knowing it.
Example: Above a video: "Playing this video connects to YouTube, which will see your internet address" (komy's example wording, SRC-026), with a Swahili version on Swahili pages.
Acceptance-oracle: Every page with a video shows the note above it, in English and in Swahili for the matching page language, before any tap; final wording is komy's at approval.
Assumptions: none
Dependencies: FR-011
Open-questions: none

## FR-013 - Outside links hide the referring page
Owning-gate: 2
Links: BR-002, BR-006
Verification: VER-002
Statement: Content may link to outside websites; when a reader follows one, the outside site is not told which of the platform's pages the reader came from.
Source: SRC-026 (Q-035)
Rationale: Keeps reading habits private while allowing useful links.
Owner: data-owner
Priority: must
Consequence-of-omission: Outside sites would learn which platform article each reader was reading.
Example: Given an article linking to brand X's website, when a reader taps the link, then brand X's site opens and receives no referring page address.
Acceptance-oracle: Following any outside link from a blog or academy page sends no referring page.
Assumptions: none
Dependencies: none
Open-questions: none

## NFR-001 - Article pages are light enough for low data use
Owning-gate: 2
Links: FR-001, FR-002
Verification: VER-006
Quality: performance (page weight)
Source: SRC-005, SRC-026 (Q-036)
Owner: product-owner
Priority: must
Scenario: A visitor with no session (source) opens a blog article, lesson, tip or video page, with its pictures, for the first time (stimulus) on a phone with an empty cache (environment) on the public pages (artifact); the page loads (response).
Measure: first-load transfer of at most 100 KB per page, pictures included, before any tap on play; a page over 100 KB fails (pass/fail, Q-036); videos are outside the measure because they load only on tap
Verification-method: measurement of transferred bytes per page on the test copy

## NFR-004 - Video costs the reader no data until they choose to play it
Owning-gate: 2
Links: FR-011
Verification: VER-006
Quality: performance (data cost)
Source: SRC-005, SRC-021 (Q-022), SRC-023 (Q-025)
Owner: product-owner
Priority: should
Scenario: A reader on phone data (source) opens a video page and does not tap play (stimulus) on a phone with an empty cache (environment) on the academy video page (artifact); the page shows the title, description and a way to play (response).
Measure: 0 bytes transferred from YouTube before the reader taps play (Q-023, Q-025); no video length limit (Q-025)
Verification-method: measurement of transferred bytes on a video page with no tap, on the test copy

## NFR-002 - Publishing works from komy's tablet
Owning-gate: 2
Links: FR-004, FR-005, FR-006
Verification: VER-007
Quality: usability
Source: SRC-012, SRC-018 (Q-008), SRC-026 (Q-036)
Owner: product-owner
Priority: should
Scenario: komy (source) writes an item with a picture or adds a video, approves and withdraws an item (stimulus) on a tablet with no PC (environment) in the back office (artifact); each step completes (response).
Measure: 100% of writing, picture-adding, video-adding, approval and withdrawal steps complete on a tablet browser; 0 steps need a PC
Verification-method: manual check by komy on a tablet against the test copy

## NFR-003 - Nothing identifying leaves a lasting trace
Owning-gate: 2
Links: FR-003, FR-010
Verification: VER-002
Quality: privacy
Source: SRC-018 (Q-015), SRC-017, SRC-025, SRC-026 (Q-032)
Owner: data-owner
Priority: must
Scenario: 100 scripted visits from 10 different made-up addresses (source) read blog and academy pages, with and without a leftover session from the first sign-in step (stimulus), on the Droplet test copy (environment) across the application, its stored data, container output, web-server and proxy logs, the host's firewall and other host logs, and the hosting provider's logs (artifact); the pages are served and counted (response).
Measure: 0 cookies of any kind (session, form-protection, messages or other) set on blog and academy responses; 0 occurrences of any of the 10 addresses in application data; 0 occurrences in any of those logs 7 days after the run, including addresses of visitors the firewall blocked; 0 requests to YouTube before play is tapped; stored counts equal to the visits under the FR-010 definition
Verification-method: automated test plus inspection of stored data on the day of the run and of logs on day 8

## CON-001 - Existing behaviour, pages, texts, rules, switches and tests do not change
Owning-gate: 2
Links: BR-001, BR-005
Verification: VER-005
Statement: The existing platform's behaviour, pages, SMS texts, rules, switches and tests do not change; every test and build check that passes at base SHA caa931d8 still passes unchanged, unless a later packet explicitly allows a test change. komy chose two changes, both on the Droplet test copy only: real blog and academy content is allowed there (Q-030), and its platform pages (front page, sign-in, admin login) ask for a simple password (Q-038) (CON-004). Whether the health page, uptime callback and SMS webhook stay open is open (PQ-41). New pages and addresses, and shared settings changed only as far as the new pages need without changing existing behaviour, are not barred.
Source: SRC-001, SRC-012, SRC-026 (Q-030), SRC-028 (Q-038)
Owner: product-owner
Rationale: The request is an add-on; the existing platform serves real parties under recorded decisions. GOAL-001 uses the same wording.

## CON-002 - Free, with no money path or messaging-app integration
Owning-gate: 2
Links: BR-006
Verification: VER-005
Statement: No fee, charge or subscription for readers or anyone; no payment, SMS-provider, credit-bureau or messaging-app integration; the existing no-fee and no-money-path build checks stay in force. Naming a brand or site in content (Q-016) is not an integration; YouTube videos are allowed on the academy pages and are not a banned integration (Q-024).
Source: SRC-001, SRC-009, SRC-012, SRC-018, SRC-024
Owner: product-owner
Rationale: The sponsor asked for free pages; the existing platform's rules forbid fees and money paths.

## CON-003 - No farm planner, building plans or measurements in I-001
Owning-gate: 2
Links: BR-004
Verification: VER-009
Statement: No page takes farm inputs or produces a farm plan, layout, drawing, dimensions or building specifications; that work belongs to I-002.
Source: SRC-014, SRC-019
Owner: sponsor
Rationale: The sponsor's split and the Q-014 answer removed the safety trigger on this basis; the standard profile depends on it.

## CON-004 - No real personal data outside production; real articles allowed on the test copy
Owning-gate: 2
Links: BR-002, BR-001
Verification: VER-002, VER-013
Statement: Local, staging, test and hosted-staging copies hold no real personal data: farmer details, sign-ins and group buying there stay made-up. Real blog articles, lessons, pictures and videos are allowed on the Droplet test copy, which becomes a public website. There, only the blog and academy pages are open; the platform pages (front page, sign-in, admin login) ask for a simple password, and the test-phones page keeps its own password. The health page, uptime callback and SMS webhook are covered by PQ-41.
Source: SRC-004, SRC-012, SRC-026 (Q-030), SRC-027, SRC-028 (Q-038)
Owner: data-owner
Rationale: The earlier rule (made-up data only, ADR-003) was changed by komy for this initiative's content only; the password keeps real farmers from typing real phone numbers into the test copy's sign-in.

## CON-005 - Videos are hosted on YouTube, uploaded by komy
Owning-gate: 2
Links: BR-005, FR-011
Verification: VER-014
Statement: Training videos are uploaded by komy and hosted on YouTube, not on the platform; YouTube videos are allowed on academy pages and blog posts, tap to load, and are not a banned integration.
Source: SRC-021 (Q-022), SRC-024 (Q-024), SRC-026 (Q-029)
Owner: product-owner
Rationale: komy's stated choice of video host.

## RISK-001 - Housing guidance drifts into measurements
Owning-gate: 2
Links: BR-004
Verification: VER-004
Statement: An article could slip from general advice into dimensions, densities or specifications that someone builds from, reintroducing the safety trigger the split removed (SRC-014, SRC-019).
Likelihood: medium
Impact: high
Treatment: proposed reduce: the general-advice-only limit shown and confirmed at approval (FR-005); not confirmed by komy; acceptance is the risk-owner's decision
Acceptance-owner: risk-owner
Residual: yes

## RISK-002 - Health or medicine advice harms birds or farmers
Owning-gate: 2
Links: BR-004
Verification: VER-004
Statement: Despite the tip content rule, an article could name a medicine, vaccine product or dose, or read as a diagnosis, and harm birds or readers.
Likelihood: low
Impact: high
Treatment: proposed reduce: the tip rule shown and confirmed at approval (FR-005); not confirmed by komy; acceptance is the risk-owner's decision
Acceptance-owner: risk-owner
Residual: yes

## RISK-003 - Content wording trips the existing build checks
Owning-gate: 2
Links: BR-006
Verification: VER-005
Statement: Naming brands and sites is allowed (Q-016), but words such as "M-Pesa", "wallet" or "WhatsApp", or a fee word, written into application code or page templates fail the existing no-fee and no-money-path checks, blocking releases or tempting a change to the checks; content kept as data is not scanned (SRC-009).
Likelihood: medium
Impact: medium
Treatment: proposed reduce: where content lives is a Gate 3 matter; not confirmed by komy; acceptance is the risk-owner's decision
Acceptance-owner: risk-owner
Residual: yes

## RISK-004 - Reused tips read oddly on the web
Owning-gate: 2
Links: BR-005
Verification: VER-008
Statement: Tips are written for SMS (3 segments, ending with "To stop tips, reply TIPS OFF.") and may read oddly or confuse web readers (SRC-006, SRC-020).
Likelihood: high
Impact: low
Treatment: proposed reduce: Gate 3 decides how tip text shows on the web without changing the SMS text; not confirmed by komy; acceptance is the risk-owner's decision
Acceptance-owner: risk-owner
Residual: yes

## RISK-005 - Page visits overstate how many farmers are helped
Owning-gate: 2
Links: OUTCOME-001, FR-010
Verification: VER-011
Statement: The target is 100 page visits a month, not distinct readers. Search-engine robots and quick reloads are left out (Q-033), but a few readers opening many pages, automated clients that look like real browsers, and komy's own visits while signed out all still count. With a target this small, it could be met without many farmers.
Likelihood: medium
Impact: medium
Treatment: proposed accept: komy chose this definition (Q-019, Q-033); not confirmed by komy; acceptance is the risk-owner's decision
Acceptance-owner: risk-owner
Residual: yes

## RISK-006 - Wrong or outdated content stays public
Owning-gate: 2
Links: BR-003
Verification: VER-003
Statement: With komy writing, approving and watching everything alone (SRC-003, SRC-018), a wrong or outdated item (for example an old price) may stay public until komy notices; how fast is open (Q-018).
Likelihood: medium
Impact: medium
Treatment: proposed reduce: withdrawal (FR-006) and the Q-018 answer; not confirmed by komy; acceptance is the risk-owner's decision
Acceptance-owner: risk-owner
Residual: yes

## RISK-007 - Readers expect group buying that is not yet open
Owning-gate: 2
Links: FR-009
Verification: VER-013
Statement: The pages go public before group buying is open to real farmers (Q-012, Q-030); readers who see "coming soon" may ask komy when it opens, or look for it on the platform pages, which now ask for a password (Q-038).
Likelihood: medium
Impact: low
Treatment: proposed accept: the plain-text "coming soon" note (Q-020, Q-038); not confirmed by komy; acceptance is the risk-owner's decision
Acceptance-owner: risk-owner
Residual: yes

## RISK-008 - A named supplier later joins group buying
Owning-gate: 2
Links: BR-006
Verification: VER-012
Statement: An article approved while it named a supplier outside group buying breaks the Q-016 limit once that supplier joins group buying, and nothing flags it.
Likelihood: medium
Impact: medium
Treatment: proposed reduce: withdrawal or editing (FR-006) once noticed; not confirmed by komy; acceptance is the risk-owner's decision
Acceptance-owner: risk-owner
Residual: yes

## RISK-009 - YouTube receives or keeps information about readers
Owning-gate: 2
Links: BR-002, FR-011
Verification: VER-014
Statement: After a reader taps play, YouTube receives the reader's device address and may set cookies or other storage; this is the first outside service the public pages load (SRC-022); a mistake in design could make the player load before the tap; and a reader who misses the FR-012 note may tap without knowing.
Likelihood: high
Impact: low
Treatment: proposed reduce: tap to load (Q-023) and the FR-012 note, checked by VER-014; what YouTube collects after the tap remains; not confirmed by komy; acceptance is the risk-owner's decision
Acceptance-owner: risk-owner
Residual: yes

## RISK-010 - YouTube shows content komy did not approve
Owning-gate: 2
Links: BR-004, BR-006
Verification: VER-014
Statement: Around or after komy's video, YouTube may show other videos or adverts that name medicines or doses, give building measurements or promote a group-buying supplier, which the content rules forbid for komy's own content.
Likelihood: medium
Impact: medium
Treatment: proposed accept: outside komy's control once YouTube is allowed (Q-024); not confirmed by komy; acceptance is the risk-owner's decision
Acceptance-owner: risk-owner
Residual: yes

## RISK-011 - Videos cost farmers too much phone data
Owning-gate: 2
Links: FR-011
Verification: VER-006
Statement: Videos are far larger than the 100 KB page budget (SRC-005) and have no length limit (Q-025); a farmer who taps play on phone data may pay more than expected, or be unable to watch.
Likelihood: medium
Impact: medium
Treatment: proposed reduce: tap to load (NFR-004), so no video data is used without a tap; not confirmed by komy; acceptance is the risk-owner's decision
Acceptance-owner: risk-owner
Residual: yes

## RISK-012 - A video stops being available on YouTube
Owning-gate: 2
Links: FR-011
Verification: VER-014
Statement: A video removed, made private or blocked on YouTube leaves an academy item with nothing to play until komy notices (Q-018).
Likelihood: medium
Impact: low
Treatment: proposed reduce: withdrawal or replacement (FR-006); not confirmed by komy; acceptance is the risk-owner's decision
Acceptance-owner: risk-owner
Residual: yes

## RISK-013 - Logs keep reader addresses longer than 7 days
Owning-gate: 2
Links: BR-002
Verification: VER-002
Statement: The application stores no reader addresses, but other logs on the Droplet may: the container runtime keeps container output until the container is removed unless rotation is set up, and the settings' "kept 14 days by the host" has no matching setting in the deploy files; the firewall that setup.sh switches on can record addresses of blocked visitors; the web server and HTTPS front door write no access log as configured, though tool defaults were not run; the hosting provider's (DigitalOcean) logs are unchecked (SRC-025, low confidence). komy allows such logs only if deleted within 7 days (Q-032).
Likelihood: high
Impact: medium
Treatment: proposed reduce: 7-day deletion of every such log, checked in VER-002; the mechanism is a Gate 3 matter; not confirmed by komy; acceptance is the risk-owner's decision
Acceptance-owner: risk-owner
Residual: yes

## RISK-014 - Real personal data enters the public test copy through a platform page
Owning-gate: 2
Links: BR-001, BR-002
Verification: VER-013
Statement: The Droplet test copy becomes public (Q-030). Its front page and sign-in were open at the base SHA (SRC-027), and the first sign-in step keeps whatever phone is typed (SRC-017). If the simple password (Q-038) is missing from any platform page, or is shared beyond komy and testers, a real farmer could put real personal data on a copy that must hold none (CON-004).
Likelihood: low
Impact: high
Treatment: proposed reduce: the simple password on every platform page and the plain-text note with no link (Q-038), checked by VER-013; not confirmed by komy; acceptance is the risk-owner's decision
Acceptance-owner: risk-owner
Residual: yes

## VER-001 - Public pages open without sign-in
Owning-gate: 2
Method: automated test: a client with no session requests the blog and academy lists and item pages; published items return, drafts do not, no sign-in redirect
Environment: test environment with made-up content
Evidence-owner: tester (building team)

## VER-002 - No reader input, no cookies, nothing identifying kept
Owning-gate: 2
Method: inspection of every public blog and academy page for input fields; automated test of the NFR-003 scenario (session, form-protection, messages and any other cookies; stored addresses; count totals); inspection on day 8, for the scripted addresses, of container output, web-server and proxy logs, the host's firewall and other host logs, and what the hosting provider keeps (by the provider's documentation or support answer where the logs cannot be read); automated test that outside links send no referring page (FR-013); check that non-production copies hold no real personal data
Environment: test environment and the Droplet test copy
Evidence-owner: tester (building team)

## VER-003 - Unapproved, edited and withdrawn items are not public
Owning-gate: 2
Method: automated test covering draft, approved, edited-after-approval and withdrawn items, tips withdrawn from the web, and that only komy's account can approve or withdraw
Environment: test environment with made-up content
Evidence-owner: tester (building team)

## VER-004 - Content rules applied at approval
Owning-gate: 2
Method: automated test that approval needs the three-rule confirmation; manual review by komy of the first published items, and of any SMS tips shown on the web, against the tip rule, the no-building-measurements limit and the supplier limit
Environment: test environment, then the Droplet test copy
Evidence-owner: tester (building team); product-owner for the manual review

## VER-005 - Existing platform unchanged and build checks pass
Owning-gate: 2
Method: automated: the full existing test suite and build checks from base SHA caa931d8 run unchanged and pass; a comparison shows no change to existing tests, SMS texts or switches
Environment: continuous test run on the execution repository
Evidence-owner: tester (building team)

## VER-006 - Page weight measured
Owning-gate: 2
Method: measurement of first-load transferred bytes, with an empty cache, for the blog list, one article, the academy list, one written lesson and one video page without tapping play, including bytes from YouTube (expected 0), and an article with pictures; any page over 100 KB fails
Environment: the Droplet test copy
Evidence-owner: tester (building team)

## VER-007 - Tablet publishing check
Owning-gate: 2
Method: manual check: komy writes an item, adds a made-up test video, approves and withdraws them on a tablet
Environment: the Droplet test copy
Evidence-owner: product-owner

## VER-008 - SMS tips reuse and isolation
Owning-gate: 2
Method: automated test that web-approved tips, and no other tips, appear in the web academy with the SMS tips switch off and on, and that approving or withdrawing a tip for the web leaves its SMS approval unchanged; the existing SMS tips tests running unchanged; manual look by komy at how reused tips read on the web
Environment: test environment
Evidence-owner: tester (building team); product-owner for the manual look

## VER-009 - Scope boundary inspection
Owning-gate: 2
Method: inspection of the delivered pages and the packet: no farm-input form, plan, layout, drawing, dimension or building specification exists
Environment: the Droplet test copy and the execution packet
Evidence-owner: reviewer (building team)

## VER-010 - Language check
Owning-gate: 2
Method: automated test that approval of a written item needs both English and Swahili texts and that every published written item shows in either language; every published video shows its language, and at least one English and one Swahili video are listed once videos are published
Environment: test environment
Evidence-owner: tester (building team)

## VER-011 - Visit counts and success target
Owning-gate: 2
Method: automated test that scripted visits produce matching per-page per-day counts and month totals, and that visits signed in as komy, search-engine robot requests and reloads inside the reload window (Q-039) are not counted; after going public, komy reads each month's total across all pages against 100 visits for the first 3 months
Environment: test environment; then the public Droplet test copy for 3 months after going public (after launch: Q-040)
Evidence-owner: tester (building team); sponsor for the target reading

## VER-012 - Content wording and supplier check
Owning-gate: 2
Method: automated check that no published item names a supplier registered in group buying or states a komy fee, charge or subscription; manual check by komy at approval that no group-buying supplier is named; any word-list check of content only if komy decides it (Q-037)
Environment: test environment, then the Droplet test copy
Evidence-owner: tester (building team); product-owner for the manual check

## VER-013 - Group-buying note and test-copy access check
Owning-gate: 2
Method: automated test that every public blog and academy page shows the plain-text "coming soon" note with no link; automated test on the Droplet test copy that, with no session, blog and academy pages open without a password; that the front page, sign-in, sign-in code step and admin login ask for the simple password before showing anything, so no phone number can be typed; and that test-phones still asks for its own password. Machine addresses are checked per PQ-41.
Environment: test environment and the Droplet test copy
Evidence-owner: tester (building team); product-owner for the wording

## VER-014 - Video checks
Owning-gate: 2
Method: automated test that an added, unapproved video is not public and an approved one is; check that the FR-012 note shows above every video, in the page's language, before any tap; inspection that a video page makes no request to YouTube and sets no cookie or storage before play is tapped, and that the player loads after the tap; manual check by komy that each video plays and follows the content rules
Environment: test environment and the Droplet test copy
Evidence-owner: tester (building team); product-owner for the manual check
