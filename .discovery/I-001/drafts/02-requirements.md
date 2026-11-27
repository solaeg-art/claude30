# Requirements

> Author: business analyst. Every graph node is a level-two heading with its
> machine fields on the lines directly below it (no blank line in between).
> `Links` and `Verification` take comma-separated exact ids. Prose mentions do
> not create edges.
>
> Status: **draft, not ready.** The lead is asking komy to re-confirm two
> recorded answers (coordinator, 2026-11-27), so they are treated as
> blocking until re-confirmed. Q-019: excluding komy's own visits needs a
> way to tell komy apart under the anonymous-count rule (Q-015), and no way
> is stated (SRC-021). Q-024: komy's literal "yes" could be read either way
> (SRC-023). The other blocking questions are answered (Q-007 to Q-016 and
> Q-022 to Q-026). Register entries SRC-007, SRC-009 and SRC-017 were
> corrected to match the researcher's evidence records. Every `Priority`
> value, every RISK `Treatment`, FR-004's re-approval-after-edit rule and
> NFR-004's "0 bytes before tap" measure are the analyst's proposals. komy
> has not confirmed them and decides them at the Gate 2 approval.

## Open items
| Question | Class | Blocks | What stays unknown until answered |
| --- | --- | --- | --- |
| Q-019 re-confirmation (lead asking komy) | blocking | OUTCOME-001 (Metric), FR-010, VER-011 | Whether komy's own visits are excluded and, if so, how komy is told apart without identifying readers (Q-015); whether the "all pages, first 3 months after going public" details stand |
| Q-024 re-confirmation (lead asking komy) | blocking | CON-002, CON-005, FR-011, RISK-009 | Whether showing YouTube videos is allowed under the no-integration constraints |
| Q-017 weekly topics, today's answers, blog vs academy | non-blocking | FR-002 | What the first content covers; how videos, lessons and tips are grouped or ordered |
| Q-018 correcting wrong content | non-blocking | FR-006, RISK-006, RISK-008, RISK-012 | How fast wrong content is corrected or withdrawn (who: komy, per Q-008) |
| Q-020 group-buying link before launch | non-blocking | FR-009, RISK-007 | What the link says while group buying is not yet open to real farmers |
| Q-021 scope of "all measurements" | non-blocking | BR-004 | Whether non-building quantities (for example feed or water per bird) are also excluded |
| Q-027 one video per language? | non-blocking | FR-007 | Must every video exist in both languages, or may a video be in one language only, and are subtitles wanted? |
| PQ-28 (proposed) cookie on the group-buying front page | non-blocking | FR-009 | The existing front page sets a form-protection cookie through its sign-in form (SRC-017); is that acceptable for a reader who follows the group-buying link, given that the front page may not change (CON-001)? |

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
   Swahili (Q-008, Q-010; SRC-018). For the academy, which is mainly
   training videos, komy uploads each video to YouTube and adds it to the
   academy (Q-022, SRC-021). Videos are in English and in Swahili (Q-026).
2. komy checks it against the tip content rule (no medicine, vaccine
   product, dose or diagnosis; health problems referred to a registered vet
   or para-professional), against the general-advice-only limit (no
   measurements or building specifications; those belong to I-002), and
   against the supplier limit (products, brands, prices and other sites may
   be named, never a group-buying supplier) (SRC-018, SRC-019).
3. komy approves it; only then does it become public (Q-008).
4. The web academy shows komy's approved training videos, written lessons
   and SMS tips (Q-008, Q-022). The SMS tips' writing, approval, switch and sending stay as they
   are (CON-001).
5. Any reader in Kenya opens the blog or academy on the web, free, without
   signing in, and reads. Each page links to group buying (Q-011). The
   reader enters nothing; no cookie is set, no address is stored and nothing
   identifying is kept; the platform counts visits anonymously, per page per
   day (Q-015). On a video page, the YouTube player appears and the video
   loads only after the reader taps play; nothing goes to YouTube before
   that tap (Q-023, Q-025). YouTube is allowed (Q-024).
6. The pages may go public before the group-buying launch preconditions are
   met (Q-012).
7. komy reads the visit counts to judge the target: 100 page visits a month
   across all blog and academy pages, komy's own visits not counted, over
   the first 3 months after the pages go public (Q-019, SRC-021). If an item is wrong, komy withdraws or corrects it
   (Q-008; speed open in Q-018).

## Exceptions and manual fallbacks
| Situation | What happens | Manual fallback |
| --- | --- | --- |
| Reader has no smartphone or no data bundle | Cannot read web pages | As today: ask komy (Q-017); the SMS group buying is unchanged; SMS tips stay off in Release 1 (SRC-013) |
| Reader wants to ask a question or comment | No form exists: no details are entered (SRC-014) | As today: ask komy by the existing route (Q-017) |
| Article touches a sick bird, medicine or dose | The tip content rule applies (Q-008) | The article refers the reader to a registered vet or para-professional (SRC-006) |
| Reader wants house sizes, densities or building specifications | Not given: general advice only (Q-014) | The farm planner, once I-002 delivers it |
| A reused SMS tip ends with the SMS stop line ("To stop tips, reply TIPS OFF.") | The line makes no sense on a web page (SRC-020) | How tip text is shown on the web is a Gate 3 matter; the SMS text itself does not change (CON-001) |
| A supplier named in an article later joins group buying | The article now breaks the supplier limit (Q-016) | komy withdraws or edits the article (FR-006); how fast is open (Q-018) |
| An error is found in a published item | komy withdraws or corrects it (FR-006) | Until withdrawn, the wrong item stays visible; speed open (Q-018) |
| komy is unavailable | Nothing new is published; published items stay as they are | None needed; no deadline (SRC-016) |
| Content wording trips an existing build check (for example a fee word or a messaging-app name) | If the wording is in application code or a page template, the build fails; content kept as data is not scanned (SRC-009); where content lives is a Gate 3 matter | Reword the item; any change to the checks themselves is outside this initiative (CON-001) |
| A page fails to load | Reader sees an error | Reader tries later or asks komy; no other fallback identified |
| Pages go public before group buying is open to real farmers | The group-buying link leads to a service not yet open (Q-012, Q-011) | Wording of the link meanwhile is open (Q-020) |
| A video is removed, made private or blocked on YouTube | The academy item shows no playable video | komy withdraws or replaces the item (FR-006); speed open (Q-018) |
| YouTube is unreachable, or the reader cannot afford the video data | The video does not play; the reader paid nothing for video unless they tapped play (Q-025) | Reader uses written lessons, SMS tips or the blog; no length limit is set (Q-025) |
| YouTube shows other videos or adverts around or after komy's video | After the tap, the reader may see content that breaks the tip content rule or names a group-buying supplier (RISK-010) | None identified; outside komy's control once YouTube is allowed (Q-024) |
| Reader follows the group-buying link to the existing front page | The front page's sign-in form sets a form-protection cookie (SRC-017) | Open (PQ-28); the front page itself may not change (CON-001) |
| Reader taps play | YouTube then receives the reader's device address and may set cookies (Q-023) | Reader who does not want that does not tap; written lessons and tips remain |
| Visit counting fails for a day | That day's counts are missing | komy judges the target on the days counted; no other fallback identified |

## BR-001 - Anyone in Kenya can read the blog and web academy free, without signing in
Owning-gate: 2
Links: OUTCOME-001
Statement: Every published blog article and web academy item can be read by anyone, free of charge, without signing in or registering, and the pages may go public before the group-buying launch preconditions are met.
Source: SRC-001, SRC-014, SRC-018 (Q-012)
Rationale: The sponsor scoped I-001 to free public pages for any farmer in Kenya and allowed them to go public early.
Owner: product-owner
Priority: must
Consequence-of-omission: Readers who are not registered group-buying farmers could not read the content, defeating the purpose.
Example: A person in Kisumu who has never used the platform opens the blog and reads an article without any sign-in step.
Acceptance-oracle: A visitor with no account and no session can open every published item and sees no sign-in prompt and no charge.
Assumptions: none
Dependencies: CON-001
Open-questions: none

## BR-002 - No reader details are entered or kept; visits are counted anonymously only
Owning-gate: 2
Links: OUTCOME-001
Statement: No reader enters any details; the platform sets no cookie for readers, stores no address and keeps nothing that identifies a reader; the only thing kept about reading is an anonymous count of visits per page per day. Nothing is sent to YouTube unless the reader taps play on a video.
Source: SRC-014, SRC-018 (Q-015), SRC-023 (Q-023)
Rationale: The sponsor removed the customer-data trigger by excluding reader details; the data-owner allowed anonymous counts so success can be measured.
Owner: data-owner
Priority: must
Consequence-of-omission: Reader data would become personal data under the existing privacy rules and would reopen the profile decision; or success could not be measured.
Example: A reader reads three articles and leaves; afterwards the platform holds only the three pages' visit counts for that day, each one higher, and nothing else about that reader.
Acceptance-oracle: After scripted visits, the only new stored data is per-page per-day counts; no cookie was set on any reader response and no address or other identifying value was stored; before a reader taps play, no request goes to YouTube (Q-023).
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

## BR-004 - Content follows the tip content rule and gives general advice only
Owning-gate: 2
Links: OUTCOME-001
Statement: Every published item follows the SMS tip content rule ("General husbandry only: no medicine, vaccine product, dose or diagnosis, and health problems are referred to a registered vet or para-professional") and gives general advice only: no house dimensions, bird densities or building specifications, which stay in I-002.
Source: SRC-006, SRC-018 (Q-008), SRC-019 (Q-014)
Rationale: Medicine and dose advice, or building measurements, could harm birds or people; the split removed the safety trigger on this basis.
Owner: product-owner
Priority: must
Consequence-of-omission: Harmful or out-of-scope advice could be published, and the standard profile might no longer fit.
Example: An article on housing says why good airflow matters but gives no size or opening measurement; an article on sick birds names no medicine or dose and refers the reader to a registered vet or para-professional.
Acceptance-oracle: No published item names a medicine, vaccine product, dose or diagnosis, or gives a house dimension, bird density or building specification; whether other quantities (for example feed per bird) are also excluded is open (Q-021).
Assumptions: none
Dependencies: CON-003
Open-questions: Q-021

## BR-005 - The web academy is mainly training videos, plus written lessons and reused SMS tips
Owning-gate: 2
Links: OUTCOME-001
Statement: The web academy is mainly educational training videos that komy uploads to YouTube, and also holds written lessons and komy's approved SMS tips; the SMS tips' writing, approval, switch and sending stay unchanged.
Source: SRC-006, SRC-013, SRC-018 (Q-008), SRC-021 (Q-022)
Rationale: komy chose videos as the main way to teach, and to reuse tips rather than write them twice.
Owner: product-owner
Priority: must
Consequence-of-omission: The academy would not offer what komy intends, or the SMS tips area could change by accident.
Example: Given an approved video "Cleaning drinkers", an approved written lesson and an approved SMS tip, when a visitor opens the academy, then all three are listed.
Acceptance-oracle: Every approved video, written lesson and SMS tip appears in the web academy; nothing unapproved appears; the SMS tips tests at the base SHA still pass unchanged.
Assumptions: none
Dependencies: CON-001
Open-questions: none

## BR-006 - Content may name products, brands, prices and sites, never a group-buying supplier or a komy fee
Owning-gate: 2
Links: OUTCOME-001
Verification: VER-012
Statement: Published content may name products, brands, prices and other websites, but never a supplier who is in group buying; it states no komy fee, charge or subscription.
Source: SRC-009, SRC-018 (Q-016)
Rationale: komy allowed commercial mentions except group-buying suppliers; the platform's no-fee rule binds everything.
Owner: product-owner
Priority: must
Consequence-of-omission: An article could favour one group-buying supplier over others or contradict the no-fee promise.
Example: An article may say "a 50 kg bag of layers mash from brand X costs about KES 3,000 in some shops"; it may not name a supplier that takes part in group buying.
Acceptance-oracle: No published item names a supplier registered in group buying at the time of approval, and no item states a komy fee, charge or subscription.
Assumptions: none
Dependencies: CON-002
Open-questions: none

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
Statement: When komy approves a blog article, written lesson or training video, the tip content rule, the general-advice-only limit and the no-group-buying-supplier limit are shown in full and komy confirms they were applied.
Source: SRC-006, SRC-018 (Q-008, Q-016), SRC-019 (Q-014)
Rationale: The SMS tips already show the tip rule in full at approval and record komy's confirmation.
Owner: product-owner
Priority: should
Consequence-of-omission: komy could forget a rule; nothing would show it was applied.
Example: Before approving, komy sees the three rules and ticks that each was applied; without the tick, approval does not complete.
Acceptance-oracle: Approval cannot complete without the confirmation, and the confirmation is recorded with the approval.
Assumptions: none
Dependencies: none
Open-questions: none

## FR-006 - komy withdraws a published item
Owning-gate: 2
Links: BR-003
Verification: VER-003
Statement: komy can take a published blog article, lesson or video off the public pages at once; how fast wrong content must be corrected is open (Q-018).
Source: SRC-018 (Q-008); speed open in Q-018
Rationale: A wrong item, one naming a supplier who has since joined group buying, or a video no longer available on YouTube needs a way off the public pages.
Owner: product-owner
Priority: should
Consequence-of-omission: A wrong item stays public until a code change.
Example: Given a published article, when komy withdraws it, then a visitor with no session no longer finds it in the list or at its address.
Acceptance-oracle: After withdrawal the item is absent from every public list and its page is not reachable.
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
Statement: The web academy shows each approved SMS tip's English and Swahili text without changing how tips are written, approved, switched or sent; how the SMS stop line is treated on the web is a Gate 3 matter.
Source: SRC-006, SRC-013, SRC-018 (Q-008), SRC-020
Rationale: Implements the reuse choice while keeping the SMS tips area unchanged.
Owner: product-owner
Priority: must
Consequence-of-omission: Tips would have to be written twice, or the SMS area could change.
Example: Given the SMS tips switch is off and one tip is approved, when a visitor opens the academy, then the tip is shown on the web and no SMS is sent.
Acceptance-oracle: Approved tips appear in the web academy whatever the SMS tips switch says; the SMS tips tests at the base SHA still pass unchanged.
Assumptions: none
Dependencies: CON-001
Open-questions: none

## FR-009 - Each page links to group buying
Owning-gate: 2
Links: BR-001
Verification: VER-013
Statement: Each blog and academy page shows a link to the group-buying service; the link passes on nothing about the reader; what it says before group buying is open to real farmers is open (Q-020).
Source: SRC-018 (Q-011)
Rationale: komy wants readers to find group buying.
Owner: product-owner
Priority: should
Consequence-of-omission: Readers would not learn about group buying from the pages.
Example: Given any article page, when a reader taps the group-buying link, then the group-buying front page opens.
Acceptance-oracle: Every public blog and academy page has the link, and following it carries no reader-identifying value; the existing front page's own form-protection cookie is outside this oracle until PQ-28 is answered.
Assumptions: none
Dependencies: CON-001
Open-questions: Q-020, PQ-28 (proposed)

## FR-010 - Anonymous visit count per page per day
Owning-gate: 2
Links: BR-002
Verification: VER-011
Statement: The platform counts visits to each public blog and academy page per day, anonymously, and komy can see the counts per page per day and the total across all pages per month; whether and how komy's own visits are left out is pending re-confirmation of Q-019.
Source: SRC-018 (Q-007, Q-015), SRC-021 (Q-019)
Rationale: Lets komy judge the success target without keeping reader details.
Owner: data-owner
Priority: must
Consequence-of-omission: Success could not be shown.
Example: Given 3 visits to article A and 2 to lesson B on 1 March, when komy opens the counts, then A shows 3 and B shows 2 for that day, and the month total includes 5.
Acceptance-oracle: Scripted visits produce exactly matching per-page per-day counts and month totals, and nothing else is stored about the visits; the oracle for komy's own visits waits on Q-019.
Assumptions: none
Dependencies: FR-003
Open-questions: Q-019

## FR-011 - komy adds a YouTube training video to the academy
Owning-gate: 2
Links: BR-005
Verification: VER-014
Statement: komy adds a training video that komy has uploaded to YouTube to the academy, with a title, description and language, and approves it under FR-005 before it is public; on the video page, the YouTube player appears and the video loads only after the reader taps play, and nothing goes to YouTube before that tap; no video length limit applies.
Source: SRC-021 (Q-022), SRC-023 (Q-023, Q-024, Q-025); Q-024 re-confirmation pending
Rationale: Videos are the academy's main content and komy hosts them on YouTube.
Owner: product-owner
Priority: must
Consequence-of-omission: The academy could not show its main content.
Example: Given komy has uploaded "Cleaning drinkers" to YouTube and approved it in the academy, when a reader opens its page, then only the title, description and a play button show, and when the reader taps play, then the YouTube player loads and plays.
Acceptance-oracle: An added, approved video appears in the academy and an unapproved one does not; opening an approved video page makes no request to YouTube; after tapping play, the video plays.
Assumptions: none
Dependencies: FR-004, FR-005
Open-questions: Q-024

## NFR-001 - Article pages are light enough for low data use
Owning-gate: 2
Links: FR-001, FR-002
Verification: VER-006
Quality: performance (page weight)
Source: SRC-005
Owner: product-owner
Priority: should
Scenario: A visitor with no session (source) opens a blog article, lesson, tip or video page for the first time (stimulus) on a phone with an empty cache (environment) on the public pages (artifact); the page loads (response).
Measure: first-load transfer of at most 100 KB per page, video pages included, before any tap on play, the existing platform budget (SRC-005); whether it is enforced or report-only is for the product-owner to confirm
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
Source: SRC-012, SRC-018 (Q-008)
Owner: product-owner
Priority: should
Scenario: komy (source) writes or adds a video, approves and withdraws an item (stimulus) on a tablet with no PC (environment) in the back office (artifact); each step completes (response).
Measure: 100% of writing, video-adding, approval and withdrawal steps complete on a tablet browser; 0 steps need a PC
Verification-method: manual check by komy on a tablet against the test copy

## NFR-003 - Nothing identifying leaves a trace
Owning-gate: 2
Links: FR-003, FR-010
Verification: VER-002
Quality: privacy
Source: SRC-018 (Q-015)
Owner: data-owner
Priority: must
Scenario: 100 scripted visits from 10 different made-up addresses (source) read blog and academy pages, with and without a leftover session from the first sign-in step (stimulus), on hosted staging (environment) across the application and its stored data (artifact); the pages are served and counted (response).
Measure: 0 cookies of any kind (session, form-protection, messages or other) set on blog and academy responses, 0 stored occurrences of any of the 10 addresses, and stored counts that sum to exactly 100; 0 requests to YouTube before play is tapped
Verification-method: automated test plus inspection of stored data after the run

## CON-001 - The existing platform does not change
Owning-gate: 2
Links: BR-001, BR-005
Verification: VER-005
Statement: No group-buying page, SMS text, rule, switch or existing test changes; every test and build check that passes at base SHA caa931d8 still passes unchanged, unless a later packet explicitly allows a test change.
Source: SRC-001, SRC-012
Owner: product-owner
Rationale: The request is an add-on; the existing platform serves real parties under recorded decisions.

## CON-002 - Free, with no money path or messaging-app integration
Owning-gate: 2
Links: BR-006
Verification: VER-005
Statement: No fee, charge or subscription for readers or anyone; no payment, SMS-provider, credit-bureau or messaging-app integration; the existing no-fee and no-money-path build checks stay in force. Naming a brand or site in content (Q-016) is not an integration; showing or linking YouTube videos is recorded as allowed (Q-024, re-confirmation pending).
Source: SRC-001, SRC-009, SRC-012, SRC-018, SRC-023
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

## CON-004 - Made-up data only outside production
Owning-gate: 2
Links: BR-002
Verification: VER-002
Statement: Local, staging, test and hosted-staging copies hold made-up content and data only; no real personal data appears there.
Source: SRC-004, SRC-012
Owner: data-owner
Rationale: An existing platform rule recorded by the earlier initiative.

## CON-005 - Videos are hosted on YouTube, uploaded by komy
Owning-gate: 2
Links: BR-005, FR-011
Verification: VER-014
Statement: Academy training videos are uploaded by komy and hosted on YouTube, not on the platform; YouTube is recorded as allowed and not one of the banned integrations (Q-024, re-confirmation pending, SRC-023).
Source: SRC-021 (Q-022), SRC-023 (Q-024)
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
Links: OUTCOME-001
Verification: VER-011
Statement: The target is 100 page visits a month (Q-019), not distinct readers; a few readers opening many pages could meet it, so meeting it may not mean many farmers were helped.
Likelihood: medium
Impact: low
Treatment: proposed accept: komy chose page visits knowing only anonymous counts are kept (Q-015, Q-019); not confirmed by komy; acceptance is the risk-owner's decision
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

## RISK-007 - The group-buying link leads to a service not yet open
Owning-gate: 2
Links: FR-009
Verification: VER-013
Statement: The pages may go public before group buying is open to real farmers (Q-012), so readers following the link may find a service they cannot yet use (Q-020).
Likelihood: high
Impact: low
Treatment: proposed reduce: the Q-020 wording; not confirmed by komy; acceptance is the risk-owner's decision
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
Statement: After a reader taps play, YouTube receives the reader's device address and may set cookies or other storage; this is the first outside service the public pages load (SRC-022), and a mistake in design could make the player load before the tap.
Likelihood: high
Impact: low
Treatment: proposed reduce: tap to load (Q-023), checked by VER-014; what YouTube collects after the tap remains; not confirmed by komy; acceptance is the risk-owner's decision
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

## VER-001 - Public pages open without sign-in
Owning-gate: 2
Method: automated test: a client with no session requests the blog and academy lists and item pages; published items return, drafts do not, no sign-in redirect
Environment: test environment with made-up content
Evidence-owner: tester (building team)

## VER-002 - No reader input, no cookies, nothing identifying kept
Owning-gate: 2
Method: inspection of every public blog and academy page for input fields; automated test of the NFR-003 scenario (session, form-protection, messages and any other cookies; stored addresses; count totals); non-production copies checked for made-up data only
Environment: test environment and hosted staging
Evidence-owner: tester (building team)

## VER-003 - Unapproved, edited and withdrawn items are not public
Owning-gate: 2
Method: automated test covering draft, approved, edited-after-approval and withdrawn items, and that only komy's account can approve or withdraw
Environment: test environment with made-up content
Evidence-owner: tester (building team)

## VER-004 - Content rules applied at approval
Owning-gate: 2
Method: automated test that approval needs the three-rule confirmation; manual review by komy of the first published items against the tip rule and the general-advice-only limit
Environment: test environment, then hosted staging
Evidence-owner: tester (building team); product-owner for the manual review

## VER-005 - Existing platform unchanged and build checks pass
Owning-gate: 2
Method: automated: the full existing test suite and build checks from base SHA caa931d8 run unchanged and pass; a comparison shows no change to existing tests, SMS texts or switches
Environment: continuous test run on the execution repository
Evidence-owner: tester (building team)

## VER-006 - Page weight measured
Owning-gate: 2
Method: measurement of first-load transferred bytes, with an empty cache, for the blog list, one article, the academy list, one written lesson and one video page without tapping play, including bytes from YouTube (expected 0)
Environment: hosted staging
Evidence-owner: tester (building team)

## VER-007 - Tablet publishing check
Owning-gate: 2
Method: manual check: komy writes an item, adds a made-up test video, approves and withdraws them on a tablet
Environment: hosted staging
Evidence-owner: product-owner

## VER-008 - SMS tips reuse and isolation
Owning-gate: 2
Method: automated test that approved tips (and no unapproved tips) appear in the web academy with the SMS tips switch off and on, plus the existing SMS tips tests running unchanged; manual look by komy at how reused tips read on the web
Environment: test environment
Evidence-owner: tester (building team); product-owner for the manual look

## VER-009 - Scope boundary inspection
Owning-gate: 2
Method: inspection of the delivered pages and the packet: no farm-input form, plan, layout, drawing, dimension or building specification exists
Environment: hosted staging and the execution packet
Evidence-owner: reviewer (building team)

## VER-010 - Language check
Owning-gate: 2
Method: automated test that approval of a written item needs both English and Swahili texts and that every published written item shows in either language; every published video shows its language, and at least one English and one Swahili video are listed once videos are published
Environment: test environment
Evidence-owner: tester (building team)

## VER-011 - Visit counts and success target
Owning-gate: 2
Method: automated test that scripted visits produce matching per-page per-day counts and month totals and, once Q-019 is re-confirmed, how komy's own visits are treated; after going public, komy reads each month's total across all pages against 100 visits for the first 3 months
Environment: test environment; then the live public pages for 3 months after going public
Evidence-owner: tester (building team); sponsor for the target reading

## VER-012 - Content wording and supplier check
Owning-gate: 2
Method: automated check of every published item against the existing no-fee and no-money-path word lists; manual check by komy at approval that no group-buying supplier is named
Environment: test environment, then hosted staging
Evidence-owner: tester (building team); product-owner for the manual check

## VER-013 - Group-buying link check
Owning-gate: 2
Method: automated test that every public blog and academy page has the link and that it carries no reader-identifying value; manual check of the link wording per Q-020
Environment: test environment and hosted staging
Evidence-owner: tester (building team); product-owner for the wording

## VER-014 - Video checks
Owning-gate: 2
Method: automated test that an added, unapproved video is not public and an approved one is; inspection that a video page makes no request to YouTube and sets no cookie or storage before play is tapped, and that the player loads after the tap; manual check by komy that each video plays and follows the content rules
Environment: test environment and hosted staging
Evidence-owner: tester (building team); product-owner for the manual check
