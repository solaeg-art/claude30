# Requirements

> Author: business analyst. Every graph node is a level-two heading with its
> machine fields on the lines directly below it (no blank line in between).
> `Links` and `Verification` take comma-separated exact ids. Prose mentions do
> not create edges.
>
> Status: **ready for requirements review (pass 003).** komy answered
> every question raised by review 002 under the option 3 framing (Q-042 to
> Q-049, SRC-030; Q-030 option 3 and Q-033, SRC-029). Q-020, Q-028, Q-038,
> Q-039 and Q-041 are closed as moot. No blocking question remains. The
> open questions (Q-017, Q-018, Q-027, Q-037, Q-040 and the proposed Q-050
> and Q-051) are non-blocking. Q-019 and Q-024 were re-confirmed after
> read-back (SRC-024); their earlier recorded answers survive only in the
> planning repository's history (commit fb77912). Every `Priority` value,
> every RISK `Treatment`, FR-004's re-approval-after-edit rule and NFR-004's
> "0 bytes before tap" measure are the analyst's proposals. komy has not
> confirmed them and decides them at the Gate 2 approval.
>
> Name used throughout: **the public blog site** is the separate website of
> Q-030 option 3. "Test copy" means only the existing platform copies
> (local, staging, test, hosted staging), which are unchanged by I-001.

## Re-derivation under option 3
| Earlier answer or rule | Under option 3 | Why |
| --- | --- | --- |
| Q-030 option c (Droplet test copy serves the public pages; test-copy rule becomes "real articles allowed") | Replaced | Q-030 is now option 3 (SRC-029) |
| Test-copy rule (ADR-003: made-up data only on every non-production copy) | Applies again, unchanged | No real content goes on a platform test copy any more; CON-004 is back to the existing rule |
| Q-038 password on the test copy's front page, sign-in and admin login | Moot; Q-038 closed | The test copy is no longer public; its pages stay as they are (CON-001) |
| Q-038 "coming soon" as plain text with no link | Re-confirmed for the public blog site | Q-049 (SRC-030) |
| Q-020 "coming soon" link to the front page | Moot; Q-020 closed | Replaced by Q-038, then Q-049; before launch the platform's front page exists only on test copies with made-up data |
| Q-028 front-page cookie through the link | Moot; Q-028 closed | There is no link to the front page |
| Q-041 machine addresses behind the new password | Moot; Q-041 closed | There is no new password on the test copy |
| Q-039 reload window | Moot; Q-039 closed | Q-033 drops the reload rule (SRC-029) |
| RISK-014 real phone numbers typed into the public test copy | Removed (id not reused) | The public blog site has no reader sign-in, and the test copy is not public |
| CON-001 carve-outs for the test copy | Removed | The existing platform changes in no way |
| SRC-025 log findings (Droplet deploy files) | No longer describe the public site | The host is a Gate 3 choice; komy's Q-045 sets the criterion: readers' addresses kept 7 days or less, or logs turned off (CON-006) |
| SRC-027 open paths on hosted staging | No longer relevant to readers | Kept as background on the test copy |
| Q-019 "not counting visits while komy is signed in" | Still applies, on the public blog site | komy signs in there with a password plus an authenticator code (Q-042) |
| Q-031 separate web approval for SMS tips | Still applies | Before launch komy copies each tip in by hand and approves it for the web (Q-043) |
| Q-032 7-day rule for technical logs | Still applies, to the public blog site and its host | Host criterion in CON-006 (Q-045) |

## Rework of review 002
| Finding | What changed | Resolved by |
| --- | --- | --- |
| F-014 | BR-003, FR-006, NFR-002, RISK-015: only komy publishes, signing in to the public blog site with a password plus an authenticator code; no one else holds access | Q-042 (SRC-030) |
| F-015 | FR-010, NFR-003, RISK-005: the reload rule is dropped; every page opened by a real browser, not a robot, while komy is not signed in counts | Q-033 (SRC-029) |
| F-016 | One name, "the public blog site", is used throughout; no platform copy carries public content | Q-030 option 3 (SRC-029) |
| F-017 | BR-006, FR-016, VER-012, RISK-008: komy keeps a short group-buying supplier list in the public blog site's back office, and the check uses it | Q-044 (SRC-030) |
| F-018 | CON-006, BR-002, NFR-003, RISK-013: the host must keep readers' addresses 7 days or less, or let komy turn such logs off; this is a criterion for the design stage | Q-045 (SRC-030) |
| F-019 | NFR-005, RISK-016, exception row: articles, lessons, web approvals and visit counts survive a rebuild, with a weekly backup | Q-046 (SRC-030) |
| F-020 | The brief's OUTCOME-001 guardrail bans building measurements only, matching Q-021 | none |
| F-021 | SRC-028 register row corrected. The lead is asked to record in MANIFEST.md that Q-019 and Q-024 were reopened; Q-020, Q-028, Q-038, Q-039 and Q-041 are now closed as moot, each quoting its earlier answer | The lead, through pex.sh (outside the analyst's authority) |
| F-022 | FR-015, CON-004, RISK-017: recognisable people only with their agreement; hidden location data removed from photos automatically | Q-047 (SRC-030); how agreement is recorded is open, Q-050 (non-blocking) |
| F-023 | FR-012, FR-014: a short privacy note on the 7-day logs, no site cookies for readers and YouTube's cookies after a tap; the YouTube note also says YouTube learns which page the reader is on | Q-048 (SRC-030); whether existing privacy handling covers the site is open, Q-051 (non-blocking) |

## Open items
| Question | Class | Blocks | What stays unknown until answered |
| --- | --- | --- | --- |
| Q-050 recording people's agreement | non-blocking (data-owner) | FR-015 | Q-047 allows recognisable people only if they agreed. Is the agreement recorded, and if so where, given the public blog site holds no personal data? |
| Q-051 privacy handling for the public blog site | non-blocking (data-owner) | BR-002, FR-014 | Do the platform's existing rights-request and breach-register procedures also cover the public blog site and its 7-day logs, or does the site need its own? |
| Q-040 after launch | non-blocking (sponsor) | BR-001, VER-011 | When the platform launches, does the public blog site stay separate or move into the platform, and do the visit counts carry over? |
| Q-037 build-check word lists for content | non-blocking (product-owner) | BR-006, VER-012 | Should published content also avoid the code-level no-fee and no-money-path words, although Q-016 allows them? |
| Q-017 weekly topics, today's answers, blog vs academy | non-blocking | FR-002 | What the first content covers; how videos, lessons and tips are grouped or ordered |
| Q-018 correcting wrong content | non-blocking | FR-006, RISK-006, RISK-008, RISK-012 | How fast wrong content is corrected or withdrawn |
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
1. komy signs in to the public blog site with a password plus an
   authenticator code; no one else holds publishing access (Q-042). komy
   writes a blog article or a written academy lesson, in English and
   Swahili, with small, compressed pictures if wanted; pictures show
   recognisable people only if they agreed, and the site removes hidden
   location data from photos automatically (Q-008, Q-010, Q-036, Q-047).
   For the academy, which is mainly training videos, komy uploads each
   video to YouTube and adds it; blog posts may also show YouTube videos
   (Q-022, Q-029). Videos are in English and in Swahili (Q-026).
2. komy checks it against the tip content rule (no medicine, vaccine
   product, dose or diagnosis; health problems referred to a registered vet
   or para-professional), against the general-advice-only limit (no building
   measurements or specifications, which stay in I-002; feed and water
   amounts per bird are allowed), and against the supplier limit (products,
   brands, prices and other sites may be named and linked, never a supplier
   on the group-buying supplier list komy keeps in the site's back office)
   (SRC-018, SRC-019, SRC-026, SRC-030).
3. komy approves it; only then does it become public (Q-008).
4. The web academy shows komy's approved training videos and written
   lessons, and SMS tips that komy has copied in by hand and approved for
   the web under the same checks; there is no automatic link to the
   platform before launch (Q-031, Q-043). The SMS tips' writing, approval,
   switch and sending in the platform stay as they are (CON-001).
5. Any reader in Kenya opens the public blog site, free, without signing in,
   and reads (Q-030 option 3, SRC-029). Each page carries a plain-text note,
   "Group buying coming soon", with no link (Q-049). A short privacy note
   says readers' internet addresses may be kept in logs for up to 7 days
   and that the site sets no cookies for readers (Q-048), and that YouTube may
   set its own once a reader taps play. The reader enters nothing; pages
   set no cookie for readers; the site stores no reader address; technical logs that
   include addresses are deleted within 7 days, on a host chosen to allow
   this (Q-032, Q-045); visits are counted anonymously, per page per day
   (Q-015). Outside links hide which page the reader came from (Q-035).
   Above each video a short note says that playing it connects to YouTube,
   which will see the reader's internet address and which page they are
   on; the YouTube player appears and the video loads only after the
   reader taps play (Q-023, Q-025, Q-034, Q-048).
6. The public blog site goes public before the platform launches; the
   platform and its test copies are unchanged and keep holding made-up data
   only (CON-001, CON-004). Articles, lessons, web approvals and visit
   counts survive a rebuild, with a weekly backup (Q-046). What happens
   after launch is open (Q-040).
7. komy reads the visit counts to judge the target: 100 page visits a month
   across all blog and academy pages over the first 3 months after the
   pages go public. A visit is one page opened by a real browser, not a
   search-engine robot, while komy is not signed in; every opening counts,
   reloads included (Q-019, Q-033; SRC-024, SRC-029). If an item is wrong,
   komy withdraws or corrects it (Q-008; speed open in Q-018).

## Exceptions and manual fallbacks
| Situation | What happens | Manual fallback |
| --- | --- | --- |
| Reader has no smartphone or no data bundle | Cannot read web pages | As today: ask komy (Q-017); the SMS group buying is unchanged; SMS tips stay off in Release 1 (SRC-013) |
| Reader wants to ask a question or comment | No form exists: no details are entered (SRC-014) | As today: ask komy by the existing route (Q-017) |
| Article touches a sick bird, medicine or dose | The tip content rule applies (Q-008) | The article refers the reader to a registered vet or para-professional (SRC-006) |
| Reader wants house sizes, densities or building specifications | Not given: no building measurements; those stay in I-002 (Q-014, Q-021) | The farm planner, once I-002 delivers it |
| An SMS tip contains a building measurement or names a group-buying supplier | komy does not copy it in or approve it for the web (Q-031, Q-043); it can still go by SMS under its own rules | None needed; the platform is untouched (CON-001) |
| komy edits a tip in the platform after copying it to the public blog site | The two copies differ (RISK-018) | komy copies the new text in by hand and approves it for the web again |
| A supplier's group-buying status is not on komy's list at approval | The check passes, but the supplier may be in group buying (RISK-008) | komy updates the list in the back office and withdraws or edits affected items (FR-006, FR-016) |
| A reused SMS tip ends with the SMS stop line ("To stop tips, reply TIPS OFF.") | The line makes no sense on a web page (SRC-020) | How tip text is shown on the web is a Gate 3 matter; the SMS text itself does not change (CON-001) |
| A supplier named in an article later joins group buying | The article now breaks the supplier limit (Q-016) | komy withdraws or edits the article (FR-006); how fast is open (Q-018) |
| An error is found in a published item | komy withdraws or corrects it (FR-006) | Until withdrawn, the wrong item stays visible; speed open (Q-018) |
| komy is unavailable | Nothing new is published; published items stay as they are | None needed; no deadline (SRC-016) |
| Content wording trips an existing build check (for example a fee word or a messaging-app name) | If the wording is in application code or a page template, the build fails; content kept as data is not scanned (SRC-009); where content lives is a Gate 3 matter | Reword the item; any change to the checks themselves is outside this initiative (CON-001) |
| A page fails to load | Reader sees an error | Reader tries later or asks komy; no other fallback identified |
| Pages go public before group buying is open to real farmers | The public blog site runs on its own; a plain-text note says group buying is "coming soon" (Q-030 option 3, Q-038) | Readers keep asking komy as today (Q-017) |
| komy cannot sign in to the public blog site (lost password or authenticator) | Nothing new is published; published items stay as they are | How komy regains access is a Gate 3 matter; no one else holds access (Q-042) |
| A video is removed, made private or blocked on YouTube | The academy item shows no playable video | komy withdraws or replaces the item (FR-006); speed open (Q-018) |
| YouTube is unreachable, or the reader cannot afford the video data | The video does not play; the reader paid nothing for video unless they tapped play (Q-025) | Reader uses written lessons, SMS tips or the blog; no length limit is set (Q-025) |
| YouTube shows other videos or adverts around or after komy's video | After the tap, the reader may see content that breaks the tip content rule or names a group-buying supplier (RISK-010) | None identified; outside komy's control once YouTube is allowed (Q-024) |
| Reader taps play | The note above the video has told the reader that YouTube will see their internet address (Q-034); YouTube then receives it and may set cookies (Q-023) | A reader who does not want that does not tap; written lessons and tips remain |
| Search engines or komy (signed out) open the pages | Search-engine robots are not counted; komy's signed-out visits and every reload are (Q-033, SRC-029) | None; RISK-005 |
| Technical logs with reader addresses are not deleted within 7 days | The Q-032 promise and the privacy note are broken (RISK-013) | For logs komy can reach: komy deletes them by hand (how is a Gate 3 matter); the host is chosen so that none are out of komy's reach (CON-006) |
| The public blog site is rebuilt, moved or fails | Articles, lessons, web approvals and visit counts are restored (Q-046) | From the latest weekly backup; at most about a week of changes is lost (NFR-005) |
| A picture shows a recognisable person who has not agreed | komy does not publish it (Q-047) | komy crops or replaces the picture; hidden location data is removed automatically either way |
| Visit counting fails for a day | That day's counts are missing | komy judges the target on the days counted; no other fallback identified |

## BR-001 - Anyone in Kenya can read the blog and web academy free, without signing in
Owning-gate: 2
Links: OUTCOME-001
Statement: Every published blog article and web academy item can be read by anyone, free of charge, without signing in or registering, on a separate small public website for the blog and academy (the public blog site), with real content and no test sign-ins, before the platform launches. Content, web approvals and counts survive a rebuild, with a weekly backup (Q-046, NFR-005); what happens after launch is open (Q-040).
Source: SRC-001, SRC-014, SRC-018 (Q-012), SRC-029 (Q-030 option 3), SRC-030 (Q-046)
Rationale: The sponsor scoped I-001 to free public pages for any farmer in Kenya and chose a separate site so that no platform copy has to hold real content or become public.
Owner: product-owner
Priority: must
Consequence-of-omission: Readers who are not registered group-buying farmers could not read the content, defeating the purpose.
Example: A person in Kisumu who has never used the platform opens the public blog site and reads an article without any sign-in step.
Acceptance-oracle: On the public blog site, a visitor with no account and no session can open every published item and sees no sign-in prompt, no password prompt and no charge; the site offers no test sign-in and no platform page.
Assumptions: none
Dependencies: CON-001, CON-004
Open-questions: Q-040

## BR-002 - No reader details are entered or kept; visits are counted anonymously only
Owning-gate: 2
Links: OUTCOME-001
Statement: No reader enters any details. Public blog site pages set no cookie for readers (komy's publishing sign-in, Q-042, needs a cookie in komy's browser only; YouTube may set its own after a reader taps play, Q-023), and the site stores no reader address and nothing that identifies a reader; the only thing it keeps about reading is an anonymous count of visits per page per day. Short-term technical logs that include readers' internet addresses are allowed only if deleted within 7 days. This covers every log that could hold one: the site's own output, web-server and proxy logs, firewall and other host logs, and logs kept by the hosting provider. The host is chosen so that readers' addresses are kept 7 days or less or such logs can be turned off (Q-045, CON-006). A short privacy note tells readers this and that no cookies are used (Q-048, FR-014). Nothing is sent to YouTube unless the reader taps play on a video. Outside links hide which page the reader came from. Pictures show recognisable people only if they agreed, and hidden location data is removed from photos (Q-047, FR-015).
Source: SRC-014, SRC-018 (Q-015), SRC-023 (Q-023), SRC-026 (Q-032, Q-035), SRC-029, SRC-030 (Q-045, Q-047, Q-048); how the deletion is done is a Gate 3 matter
Rationale: The sponsor removed the customer-data trigger by excluding reader details; the data-owner allowed anonymous counts and short-lived technical logs.
Owner: data-owner
Priority: must
Consequence-of-omission: Reader data would become personal data under the existing privacy rules and would reopen the profile decision; or success could not be measured.
Example: A reader reads three articles and leaves; afterwards the site holds only the three pages' visit counts for that day, and 8 days later no log komy controls holds that reader's address.
Acceptance-oracle: After scripted visits by readers, who are never signed in: the only new site data is per-page per-day counts; no response to a reader set a cookie; komy's sign-in cookie is set only after komy signs in; no site data holds a visitor's address; no log on the site or its host holds a visitor's address 7 days after the visit; before a reader taps play, no request goes to YouTube; following an outside link sends no referring page.
Assumptions: none
Dependencies: none
Open-questions: Q-051

## BR-003 - Only content komy has approved is public
Owning-gate: 2
Links: OUTCOME-001
Statement: komy writes and approves every blog article and academy lesson; an item becomes public only after komy approves it. Only komy publishes, signing in to the public blog site with a password plus an authenticator code, like the back office today; no one else holds access (Q-042).
Source: SRC-006, SRC-018 (Q-008), SRC-029, SRC-030 (Q-042)
Rationale: Public advice to farmers carries the platform's name; the SMS tips already require komy's approval.
Owner: product-owner
Priority: must
Consequence-of-omission: Unchecked or draft content could reach the public.
Example: Given an article saved but not approved, when a reader opens the blog, then that article does not appear.
Acceptance-oracle: An item komy has not approved never appears on a public page; writing, approving and withdrawing need komy's password and a valid authenticator code, a wrong code is refused, and no other way exists.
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
Statement: The web academy is mainly educational training videos that komy uploads to YouTube, and also holds written lessons and those SMS tips komy has separately approved for the web. Approving or withdrawing a tip for the web does not change its SMS approval, and the SMS tips' writing, approval, switch and sending stay unchanged. Before launch komy copies each tip in by hand and approves it for the web; there is no automatic link to the platform (Q-043).
Source: SRC-006, SRC-013, SRC-018 (Q-008), SRC-021 (Q-022), SRC-026 (Q-031), SRC-029, SRC-030 (Q-043)
Rationale: komy chose videos as the main way to teach and reuses tips, but only after checking each one for the web.
Owner: product-owner
Priority: must
Consequence-of-omission: The academy would not offer what komy intends, unchecked tips could reach the public, or the SMS tips area could change by accident.
Example: Given an approved video "Cleaning drinkers", an approved written lesson, one tip approved for the web and one tip not approved for the web, when a visitor opens the academy, then the video, the lesson and the first tip are listed and the second tip is not.
Acceptance-oracle: Every approved video and written lesson, and every copied tip approved for the web, appears in the web academy; no other tip appears; the public blog site makes no connection to the platform; the SMS tips tests at the base SHA still pass unchanged.
Assumptions: none
Dependencies: CON-001
Open-questions: none

## BR-006 - Content may name and link products, brands, prices and sites, never a group-buying supplier or a komy fee
Owning-gate: 2
Links: OUTCOME-001
Verification: VER-012
Statement: Published content may name products, brands, prices and other websites, and may link to outside websites, but never names a supplier who is in group buying; it states no komy fee, charge or subscription. Whether content should also avoid the code-level build-check words is open (Q-037, non-blocking).
Source: SRC-009, SRC-018 (Q-016), SRC-026 (Q-035), SRC-030 (Q-044)
Rationale: komy allowed commercial mentions and outside links except group-buying suppliers; the platform's no-fee rule binds everything.
Owner: product-owner
Priority: must
Consequence-of-omission: An article could favour one group-buying supplier over others or contradict the no-fee promise.
Example: An article may say "a 50 kg bag of layers mash from brand X costs about KES 3,000 in some shops" and link to brand X's website; it may not name a supplier that takes part in group buying.
Acceptance-oracle: No published item names a supplier on the group-buying supplier list in the public blog site's back office at the time of approval, and no item states a komy fee, charge or subscription.
Assumptions: none
Dependencies: CON-002, FR-016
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
Statement: Blog and academy pages offer no form, comment box, sign-up or contact field; their responses to readers set no cookie (only komy's signed-in browser holds the publishing sign-in cookie, Q-042); the platform stores no reader address or other identifying value; video pages contact YouTube only after the reader taps play.
Source: SRC-014, SRC-017, SRC-018 (Q-015), SRC-023 (Q-023)
Rationale: Implements "no farmer details entered or kept" as komy defined it. The platform can set three kinds of cookie today (SRC-017); how the new pages avoid them is a Gate 3 matter.
Owner: data-owner
Priority: must
Consequence-of-omission: Reader details could be entered or kept.
Example: Given any blog or academy page, when a visitor with no session opens it, then the response sets no cookie and the page contains no input field.
Acceptance-oracle: Inspection of every public blog and academy page finds zero input fields; responses to a reader (a visitor who has not signed in as komy) carry zero cookies of any kind, including the session, form-protection and messages cookies the platform can set today (SRC-017); after scripted visits, no stored value contains the visitor's address; a video page makes no request to YouTube until play is tapped.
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
Statement: When komy approves a blog article, written lesson, training video, or an SMS tip for the web, the tip content rule, the no-building-measurements limit and the no-group-buying-supplier limit are shown in full, together with the current group-buying supplier list (FR-016), and komy confirms they were applied.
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
Statement: komy can take a published blog article, lesson or video off the public pages at once, and can withdraw a tip's web approval without changing its SMS approval; this needs komy's sign-in on the public blog site (Q-042); how fast wrong content must be corrected is open (Q-018).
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
Statement: komy approves an SMS tip for the web separately from its SMS approval; the web academy shows the English and Swahili text of web-approved tips only, without changing how tips are written, approved, switched or sent; before launch komy copies each tip in by hand, with no automatic link to the platform (Q-043); how the SMS stop line is treated on the web is a Gate 3 matter.
Source: SRC-006, SRC-013, SRC-018 (Q-008), SRC-020, SRC-026 (Q-031), SRC-030 (Q-043)
Rationale: Implements the reuse choice while keeping the SMS tips area unchanged.
Owner: product-owner
Priority: must
Consequence-of-omission: Tips would have to be written twice, unchecked tips could reach the web, or the SMS area could change.
Example: Given komy has copied the tip "Clean water daily" in by hand, in English and Swahili, and approved it for the web, when a visitor opens the academy, then the tip is shown; a copied tip not yet approved for the web is not.
Acceptance-oracle: Only copied tips approved for the web appear in the web academy; the public blog site makes no connection to the platform; the SMS tips tests at the base SHA still pass unchanged.
Assumptions: none
Dependencies: CON-001
Open-questions: none

## FR-009 - Each page carries a plain-text "coming soon" group-buying note
Owning-gate: 2
Links: BR-001
Verification: VER-013
Statement: Each blog and academy page shows a plain-text note that group buying is "coming soon" until group buying opens; the note is not a link and sends the reader nowhere. komy re-confirmed this for the public blog site (Q-049).
Source: SRC-018 (Q-011), SRC-028 (Q-038), SRC-030 (Q-049)
Rationale: komy wants readers to know group buying is coming; before launch there is no public group-buying page to link to.
Owner: product-owner
Priority: should
Consequence-of-omission: Readers would not learn that group buying is coming.
Example: Given any article page before group buying opens, when a reader looks at it, then it shows "Group buying: coming soon" as plain text, with nothing to tap.
Acceptance-oracle: Every public blog and academy page shows the note, in the page's language, while group buying is not open, and the note contains no link.
Assumptions: none
Dependencies: none
Open-questions: none

## FR-010 - Anonymous visit count per page per day
Owning-gate: 2
Links: BR-002
Verification: VER-011
Statement: The public blog site counts visits to each blog and academy page per day, anonymously. A visit is one page opened by a real browser, not a search-engine robot, while komy is not signed in; every opening counts, reloads included. komy can see the counts per page per day and the total across all pages per month.
Source: SRC-018 (Q-007, Q-015), SRC-021, SRC-024 (Q-019), SRC-029 (Q-033), SRC-030 (Q-042, Q-046)
Rationale: Lets komy judge the success target without keeping reader details; with no reload rule, nothing has to recognise a returning browser (review 002, F-015).
Owner: data-owner
Priority: must
Consequence-of-omission: Success could not be shown.
Example: Given a browser opens article A, reloads it 1 minute later, and a search-engine robot opens it too, when komy opens the counts, then article A shows 2 visits for that day.
Acceptance-oracle: Scripted visits produce exactly matching per-page per-day counts and month totals; every opening by a browser counts, reloads included; visits while signed in as komy and requests from search-engine robots add nothing; nothing else is stored about the visits. Counts survive a rebuild (NFR-005).
Assumptions: none
Dependencies: FR-003
Open-questions: none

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
Statement: Above each video, before the reader taps play, a short note says that playing the video connects to YouTube, which will see the reader's internet address and which page the reader is on; the note is in the page's language.
Source: SRC-023 (Q-023), SRC-026 (Q-034), SRC-030 (Q-048)
Rationale: The data-owner's acceptance of tap to load rests on the reader choosing to tap, and a reader cannot choose without knowing.
Owner: data-owner
Priority: must
Consequence-of-omission: Readers could send their internet address to YouTube without knowing it.
Example: Above a video: "Playing this video connects to YouTube, which will see your internet address" (komy's example wording, SRC-026), with a Swahili version on Swahili pages.
Acceptance-oracle: Every page with a video shows the note above it, naming both the internet address and the page, in English and in Swahili for the matching page language, before any tap; final wording is komy's at approval.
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

## FR-014 - Short privacy note
Owning-gate: 2
Links: BR-002
Verification: VER-002
Statement: The public blog site shows a short privacy note, in English and Swahili, saying that readers' internet addresses may be kept in logs for up to 7 days, that the site sets no cookies for readers, and that YouTube may set its own cookies once a reader taps play on a video. komy's own publishing sign-in uses a cookie in komy's browser only, which does not concern readers.
Source: SRC-030 (Q-048), SRC-023 (Q-023), SRC-030 (Q-042)
Rationale: Readers are told the trace their visit leaves; Q-048's "no cookies are used" is stated precisely here (site cookies for readers: none; komy's sign-in: komy only; YouTube: after a tap), without changing the decision.
Owner: data-owner
Priority: must
Consequence-of-omission: Readers would not know their address is kept briefly.
Example: The note reads, for example, "This site sets no cookies for readers. Our technical logs may keep your internet address for up to 7 days. If you tap play on a video, YouTube may set its own cookies." Final wording is komy's at approval.
Acceptance-oracle: The note can be reached from every public page, in both languages, and states the 7-day limit, that the site sets no cookies for readers, and that YouTube may set its own after a tap.
Assumptions: none
Dependencies: none
Open-questions: Q-051

## FR-015 - Pictures: people only with agreement; location data removed
Owning-gate: 2
Links: BR-002
Verification: VER-002
Statement: A picture may show a recognisable person only if that person has agreed; komy confirms this at approval. The site removes hidden location data from every uploaded photo automatically, before it is published.
Source: SRC-030 (Q-047)
Rationale: Keeps faces and farm locations out of public content without the person's say.
Owner: data-owner
Priority: must
Consequence-of-omission: A person's face or the exact place of a farm could be published.
Example: Given komy uploads a photo taken on the tablet with its location recorded, when the photo is published, then the published file carries no location data.
Acceptance-oracle: No published picture file carries location data; approval of an item with pictures includes komy's confirmation that every recognisable person agreed; how agreement is recorded is open (Q-050).
Assumptions: none
Dependencies: FR-005
Open-questions: Q-050

## FR-016 - Group-buying supplier list in the back office
Owning-gate: 2
Links: BR-006
Verification: VER-012
Statement: komy keeps a short list of group-buying suppliers in the public blog site's back office; the supplier check at approval uses that list.
Source: SRC-030 (Q-044)
Rationale: Gives the supplier ban something to check against on a site that holds no group-buying data.
Owner: product-owner
Priority: must
Consequence-of-omission: The supplier check would rest on komy's memory.
Example: Given "Supplier Y" is on the list, when komy approves an article naming Supplier Y, then the check flags it and approval does not complete.
Acceptance-oracle: komy can add and remove names on the list; an item naming a listed supplier cannot be approved.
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
Verification-method: measurement of transferred bytes per page on the public blog site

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
Verification-method: measurement of transferred bytes on a video page with no tap, on the public blog site

## NFR-005 - Content and counts survive a rebuild
Owning-gate: 2
Links: BR-001, FR-010
Verification: VER-015
Quality: recoverability
Source: SRC-030 (Q-046)
Owner: product-owner
Priority: must
Scenario: The public blog site (source) is rebuilt or restored after a fault (stimulus) with its latest weekly backup (environment), covering articles, lessons, pictures, copied tips, web approvals, the supplier list and visit counts (artifact); the site comes back with them (response).
Measure: after a rebuild, 100% of items, web approvals and counts present at the last backup are restored; backups taken at least every 7 days, so at most 7 days of changes can be lost; 0 reader addresses kept in any backup for more than 7 days (Q-032)
Verification-method: restore drill from a backup on a copy holding made-up content

## NFR-002 - Publishing works from komy's tablet
Owning-gate: 2
Links: FR-004, FR-005, FR-006
Verification: VER-007
Quality: usability
Source: SRC-012, SRC-018 (Q-008), SRC-026 (Q-036), SRC-030 (Q-042, Q-044, Q-047)
Owner: product-owner
Priority: should
Scenario: komy (source) signs in with password and authenticator code, writes an item with a picture, adds a video, copies in a tip, updates the supplier list, approves and withdraws an item (stimulus) on a tablet with no PC (environment) on the public blog site's publishing pages (artifact); each step completes (response).
Measure: 100% of sign-in, writing, picture-adding, video-adding, tip-copying, supplier-list, approval and withdrawal steps complete on a tablet browser; 0 steps need a PC
Verification-method: manual check by komy on a tablet against the public blog site

## NFR-003 - Nothing identifying leaves a lasting trace
Owning-gate: 2
Links: FR-003, FR-010
Verification: VER-002
Quality: privacy
Source: SRC-018 (Q-015), SRC-026 (Q-032), SRC-029, SRC-030 (Q-045)
Owner: data-owner
Priority: must
Scenario: 100 scripted visits from 10 different made-up addresses (source) read blog and academy pages (stimulus) on a copy of the public blog site holding made-up content (environment) across the site, its stored data, its own output, web-server and proxy logs, firewall and other host logs, and the hosting provider's logs (artifact); the pages are served and counted (response).
Measure: 0 cookies of any kind set by the site on any response to a reader (komy's sign-in cookie appears only in a browser signed in as komy; cookies YouTube sets after a tap are outside this count); 0 occurrences of any of the 10 addresses in site data; 0 occurrences in any log on the site or its host 7 days after the run, including addresses of visitors a firewall blocked; 0 requests to YouTube before play is tapped; stored counts equal to the browser openings under the FR-010 definition (100 if none is by a robot or while signed in as komy)
Verification-method: automated test plus inspection of stored data on the day of the run and of logs on day 8

## CON-001 - Existing behaviour, pages, texts, rules, switches and tests do not change
Owning-gate: 2
Links: BR-001, BR-005
Verification: VER-005
Statement: The existing platform's behaviour, pages, SMS texts, rules, switches and tests do not change, on every copy; every test and build check that passes at base SHA caa931d8 still passes unchanged, unless a later packet explicitly allows a test change. The public blog site is separate (Q-030 option 3), so no existing page, password or test-copy rule changes for it.
Source: SRC-001, SRC-012, SRC-029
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

## CON-004 - Made-up data only on the platform's test copies; no personal data on the public blog site
Owning-gate: 2
Links: BR-002, BR-001
Verification: VER-002
Statement: The platform's local, staging, test and hosted-staging copies hold made-up data only, as before (ADR-003); no real blog or academy content goes on them. The public blog site holds real articles, lessons, pictures and videos, and no real personal data: no reader details and no test sign-ins. Pictures show recognisable people only if they agreed, and hidden location data is removed (Q-047).
Source: SRC-004, SRC-012, SRC-029 (Q-030 option 3), SRC-030 (Q-047)
Owner: data-owner
Rationale: Option 3 keeps the earlier rule intact by putting real content on a separate site.

## CON-005 - Videos are hosted on YouTube, uploaded by komy
Owning-gate: 2
Links: BR-005, FR-011
Verification: VER-014
Statement: Training videos are uploaded by komy and hosted on YouTube, not on the platform; YouTube videos are allowed on academy pages and blog posts, tap to load, and are not a banned integration.
Source: SRC-021 (Q-022), SRC-024 (Q-024), SRC-026 (Q-029)
Owner: product-owner
Rationale: komy's stated choice of video host.

## CON-006 - The host keeps reader addresses 7 days or less, or lets logs be turned off
Owning-gate: 2
Links: BR-002
Verification: VER-002
Statement: The design stage must choose a host for the public blog site that keeps readers' internet addresses 7 days or less, or lets komy turn such logs off. No host is chosen here.
Source: SRC-030 (Q-045), SRC-026 (Q-032)
Owner: data-owner
Rationale: komy cannot delete logs only the host keeps; the 7-day promise to readers holds only if the host is chosen to allow it.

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
Statement: The target is 100 page visits a month, not distinct readers. Search-engine robots are left out (Q-033), but every reload now counts (SRC-029), and so do a few readers opening many pages, automated clients that look like real browsers, and komy's own visits while signed out. With a target this small, it could be met without many farmers.
Likelihood: high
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
Statement: The public blog site goes public before group buying is open to real farmers (Q-012, Q-030 option 3); readers who see "coming soon" may ask komy when it opens.
Likelihood: medium
Impact: low
Treatment: proposed accept: the plain-text "coming soon" note (Q-038, Q-049); not confirmed by komy; acceptance is the risk-owner's decision
Acceptance-owner: risk-owner
Residual: yes

## RISK-008 - A group-buying supplier is named because no list is checked
Owning-gate: 2
Links: BR-006
Verification: VER-012
Statement: The supplier check is only as good as komy's back-office list (Q-044); a supplier missing from it passes, and an article approved while it named a supplier outside group buying breaks the Q-016 limit once that supplier joins.
Likelihood: medium
Impact: medium
Treatment: proposed reduce: the back-office supplier list (FR-016), checked at approval (FR-005), and withdrawal or editing (FR-006) once a supplier is added; not confirmed by komy; acceptance is the risk-owner's decision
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
Statement: The public blog site's own output, its web server, proxy, firewall and other host logs, and its hosting provider may record readers' internet addresses. komy allows this only if they are deleted within 7 days (Q-032). The host is not chosen (Gate 3). komy's criterion for the host (CON-006, Q-045) covers logs komy cannot delete. Evidence about the public blog site (SRC-025) shows such logs are easy to miss: container output kept until removal, an unbacked "14 days" comment, and firewall logging.
Likelihood: high
Impact: medium
Treatment: proposed reduce: the CON-006 host criterion and 7-day deletion of every log komy can reach, checked in VER-002; not confirmed by komy; acceptance is the risk-owner's decision
Acceptance-owner: risk-owner
Residual: yes

## RISK-015 - Publishing access to the public blog site is shared or taken over
Owning-gate: 2
Links: BR-003
Verification: VER-003
Statement: Whoever holds komy's publishing access to the public blog site can publish to the public under the platform's name. Only komy holds access, with a password plus an authenticator code (Q-042); losing or leaking both would let someone else publish.
Likelihood: low
Impact: high
Treatment: proposed reduce: password plus authenticator code (Q-042), checked in VER-003; not confirmed by komy; acceptance is the risk-owner's decision
Acceptance-owner: risk-owner
Residual: yes

## RISK-016 - Content or visit counts are lost
Owning-gate: 2
Links: BR-001, FR-010
Verification: VER-011
Statement: The public blog site holds the only published copies of komy's articles, lessons, pictures and web approvals, and the visit counts the 3-month target reading depends on. A rebuild, a move or a fault could lose them, and komy works alone from a tablet.
Likelihood: medium
Impact: high
Treatment: proposed reduce: survival of a rebuild and a weekly backup (Q-046, NFR-005), checked in VER-015; not confirmed by komy; acceptance is the risk-owner's decision
Acceptance-owner: risk-owner
Residual: yes

## RISK-017 - Pictures publish a person or a place
Owning-gate: 2
Links: BR-002
Verification: VER-002
Statement: A farm photo could show a recognisable farmer or helper, or carry the exact place it was taken inside the picture file, as tablet cameras commonly record, and publish personal data (review 002, F-022).
Likelihood: low
Impact: medium
Treatment: proposed reduce: agreement confirmed at approval and automatic removal of location data (Q-047, FR-015); not confirmed by komy; acceptance is the risk-owner's decision
Acceptance-owner: risk-owner
Residual: yes

## RISK-018 - Copied tips drift from the SMS tips
Owning-gate: 2
Links: BR-005
Verification: VER-008
Statement: Before launch komy copies tips in by hand (Q-043); a tip later edited in the platform, for example for a safety reason, keeps its old text on the public blog site until komy copies it again.
Likelihood: medium
Impact: low
Treatment: proposed accept: komy re-copies edited tips; not confirmed by komy; acceptance is the risk-owner's decision
Acceptance-owner: risk-owner
Residual: yes

## VER-001 - Public pages open without sign-in
Owning-gate: 2
Method: automated test: a client with no session requests the blog and academy lists and item pages; published items return, drafts do not, no sign-in redirect
Environment: test environment with made-up content
Evidence-owner: tester (building team)

## VER-002 - No reader input, no cookies, nothing identifying kept
Owning-gate: 2
Method: inspection of every public blog and academy page for input fields; automated test of the NFR-003 scenario (no session, form-protection, messages or other site cookie on any reader response, and the publishing sign-in cookie only after komy signs in; stored addresses; count totals); inspection on day 8, for the scripted addresses, of container output, web-server and proxy logs, the host's firewall and other host logs, and what the hosting provider keeps (by the provider's documentation or support answer where the logs cannot be read); automated test that outside links send no referring page (FR-013); check that the platform's test copies hold made-up data only and no blog or academy content; automated test that published picture files carry no location data (FR-015); check that the privacy note (FR-014) is reachable from every page in both languages; inspection that the chosen host meets CON-006, by its settings or documentation
Environment: test environment and the public blog site
Evidence-owner: tester (building team)

## VER-003 - Unapproved, edited and withdrawn items are not public
Owning-gate: 2
Method: automated test covering draft, approved, edited-after-approval and withdrawn items, and tips withdrawn from the web; test that writing, approving and withdrawing need komy's password and a valid authenticator code, that a wrong code is refused, and that no other way exists
Environment: test environment with made-up content
Evidence-owner: tester (building team)

## VER-004 - Content rules applied at approval
Owning-gate: 2
Method: automated test that approval needs the three-rule confirmation; manual review by komy of the first published items, and of any SMS tips shown on the web, against the tip rule, the no-building-measurements limit and the supplier limit
Environment: test environment, then the public blog site
Evidence-owner: tester (building team); product-owner for the manual review

## VER-005 - Existing platform unchanged and build checks pass
Owning-gate: 2
Method: automated: the full existing test suite and build checks from base SHA caa931d8 run unchanged and pass; a comparison shows no change to existing tests, SMS texts or switches
Environment: continuous test run on the execution repository
Evidence-owner: tester (building team)

## VER-006 - Page weight measured
Owning-gate: 2
Method: measurement of first-load transferred bytes, with an empty cache, for the blog list, one article, the academy list, one written lesson and one video page without tapping play, including bytes from YouTube (expected 0), and an article with pictures; any page over 100 KB fails
Environment: the public blog site
Evidence-owner: tester (building team)

## VER-007 - Tablet publishing check
Owning-gate: 2
Method: manual check: komy writes an item, adds a made-up test video, approves and withdraws them on a tablet
Environment: the public blog site
Evidence-owner: product-owner

## VER-008 - SMS tips reuse and isolation
Owning-gate: 2
Method: automated test that only copied tips approved for the web appear in the web academy, and that the public blog site makes no connection to the platform; the existing SMS tips tests running unchanged; manual look by komy at how reused tips read on the web
Environment: test environment
Evidence-owner: tester (building team); product-owner for the manual look

## VER-009 - Scope boundary inspection
Owning-gate: 2
Method: inspection of the delivered pages and the packet: no farm-input form, plan, layout, drawing, dimension or building specification exists
Environment: the public blog site and the execution packet
Evidence-owner: reviewer (building team)

## VER-010 - Language check
Owning-gate: 2
Method: automated test that approval of a written item needs both English and Swahili texts and that every published written item shows in either language; every published video shows its language, and at least one English and one Swahili video are listed once videos are published
Environment: test environment
Evidence-owner: tester (building team)

## VER-011 - Visit counts and success target
Owning-gate: 2
Method: automated test that scripted visits produce matching per-page per-day counts and month totals, that every browser opening counts, reloads included, and that visits signed in as komy and search-engine robot requests are not counted; check that counts survive a rebuild (VER-015); after going public, komy reads each month's total across all pages against 100 visits for the first 3 months
Environment: test environment; then the public blog site for 3 months after going public (after launch: Q-040)
Evidence-owner: tester (building team); sponsor for the target reading

## VER-012 - Content wording and supplier check
Owning-gate: 2
Method: automated check that no published item names a supplier registered in group buying or states a komy fee, charge or subscription; automated test that an item naming a supplier on the back-office list cannot be approved (FR-016); any word-list check of content only if komy decides it (Q-037)
Environment: test environment, then the public blog site
Evidence-owner: tester (building team); product-owner for the manual check

## VER-013 - Group-buying note check
Owning-gate: 2
Method: automated test that every public blog and academy page shows the plain-text "coming soon" note, in the page's language, with no link (Q-049); inspection that the public blog site has no test sign-in and no platform page
Environment: test environment and the public blog site
Evidence-owner: tester (building team); product-owner for the wording

## VER-014 - Video checks
Owning-gate: 2
Method: automated test that an added, unapproved video is not public and an approved one is; check that the FR-012 note shows above every video, in the page's language, before any tap; inspection that a video page makes no request to YouTube and sets no cookie or storage before play is tapped, and that the player loads after the tap; manual check by komy that each video plays and follows the content rules
Environment: test environment and the public blog site
Evidence-owner: tester (building team); product-owner for the manual check

## VER-015 - Rebuild and backup drill
Owning-gate: 2
Method: restore drill: rebuild a copy of the public blog site holding made-up content from its latest backup and check that every item, web approval, the supplier list and the visit counts are back; check that backups run at least every 7 days and keep no reader address beyond 7 days
Environment: a copy of the public blog site holding made-up content
Evidence-owner: tester (building team)
