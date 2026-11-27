# Requirements

> Author: business analyst. Every graph node is a level-two heading with its
> machine fields on the lines directly below it (no blank line in between).
> `Links` and `Verification` take comma-separated exact ids. Prose mentions do
> not create edges.
>
> Status: **in rework after requirements review 001 (CHANGES_REQUESTED,
> F-001 to F-013); not ready.** Each finding is addressed below or turned
> into a proposed question; the "Rework of review 001" table maps them.
> Answered blocking questions: Q-007 to Q-016, Q-019 and Q-022 to Q-026.
> Q-019 and Q-024 were re-confirmed after read-back (SRC-024); their earlier
> recorded answers survive only in the planning repository's history
> (commit fb77912), because the question rows were overwritten in place
> (F-011). Every `Priority` value, every RISK `Treatment`, FR-004's
> re-approval-after-edit rule and NFR-004's "0 bytes before tap" measure are
> the analyst's proposals. komy has not confirmed them and decides them at
> the Gate 2 approval.

## Rework of review 001
| Finding | What changed | Still open |
| --- | --- | --- |
| F-001 | BR-001, CON-004, FR-009 and VER-011 now say that the copy serving real readers before launch is unknown | PQ-30 (proposed blocking); Q-020 proposed to become blocking |
| F-002 | BR-005, FR-005, FR-006 and FR-008 no longer assume tips go to the web unchecked; the open parts are marked unknown | PQ-31 (proposed blocking) |
| F-003 | BR-002, FR-003, NFR-003 and VER-002 now cover logs; the analyst's base-SHA check of log settings is recorded as SRC-025 | PQ-32 (proposed blocking); a researcher evidence record for SRC-025 is needed |
| F-004 | BR-004 and the brief's non-goal restored to komy's wording ("all measurements and building specifications"); BR-006 example no longer contains a measurement | Q-021 proposed to become blocking |
| F-005 | OUTCOME-001, FR-010 and VER-011 now say what a "page visit" is unknown; RISK-005 widened to cover crawlers, checkers and komy's signed-out visits | PQ-33 (proposed blocking) |
| F-006 | FR-009 carve-out removed; FR-009 oracle unknown until Q-028; BR-002 scoped to blog and academy responses | Q-028 proposed to become blocking |
| F-007 | VER-012 now checks only what BR-006 requires | PQ-34 (proposed non-blocking) |
| F-008 | New FR-012: a notice before tapping play, unknown pending komy | PQ-35 (proposed blocking) |
| F-009 | CON-005 and BR-002 point to the open questions on YouTube in blog posts and on outside links | Q-029 proposed to become blocking; PQ-36 (proposed blocking) |
| F-010 | NFR-001 pass or fail status marked unknown; pictures in content marked unknown | PQ-37 (proposed blocking) |
| F-011 | Brief provenance corrected; register rows SRC-021 and SRC-024 aligned with their records; history of Q-019 and Q-024 noted above | The lead records the reopening of Q-019 and Q-024 in MANIFEST.md (outside the analyst's authority) |
| F-012 | FR-005 proposed priority raised to must, to match RISK-001 and RISK-002 | komy confirms at approval |
| F-013 | GOAL-001 and CON-001 now share one wording: existing behaviour, pages, SMS texts, rules, switches and tests stay unchanged | none |

## Open items
Ranked by how much each answer unblocks. "Proposed blocking" means the
analyst asks the lead to record or reclassify the question as blocking.

| Question | Class | Blocks | What stays unknown until answered |
| --- | --- | --- | --- |
| PQ-30 (proposed) where the public pages run before launch | proposed blocking (sponsor) | BR-001, CON-004, FR-009, VER-011 | Which copy serves real readers before the launch preconditions are met: production started early for the blog and academy only, or another copy. Do LP-1 to LP-11 apply to it, and may real content sit on a copy that today must hold made-up data only? What does the group-buying link do on that copy? |
| PQ-31 (proposed) reused SMS tips on the web | proposed blocking (product-owner) | BR-005, FR-005, FR-006, FR-008 | Do approved tips appear on the web automatically, or only after komy checks each one against the general-advice-only and supplier limits and chooses to show it? Can komy keep a tip off the web without touching its SMS approval? |
| PQ-32 (proposed) addresses in logs | proposed blocking (data-owner) | BR-002, FR-003, NFR-003, VER-002 | Does "no stored IP addresses" also cover web-server, proxy, container and hosting-provider logs? If some cannot be turned off, what retention is acceptable? |
| Q-021 scope of "all measurements" | proposed to become blocking (sponsor) | BR-004, FR-005, VER-004 | Whether "all measurements" also covers non-building quantities (feed or water per bird, pack sizes such as a 50 kg bag) |
| Q-028 cookie on the group-buying front page | proposed to become blocking (data-owner) | BR-002, FR-009, VER-013 | Whether the front page's form-protection cookie is acceptable for a reader who follows the group-buying link, or the link must go somewhere else |
| PQ-35 (proposed) notice before tapping play | proposed blocking (data-owner) | FR-011, FR-012, RISK-009 | Must readers be told, before tapping play, that playing sends their device address to YouTube, which may set cookies? If so, in what words? |
| PQ-33 (proposed) what counts as a page visit | proposed blocking (product-owner) | OUTCOME-001 (Metric), FR-010, RISK-005, VER-011 | Do search-engine crawlers and other automated clients, uptime or link checkers, reloads, error pages, taps on play, and komy's own checks while signed out count? All within the no-identifying-data rule |
| Q-029 YouTube in blog posts | proposed to become blocking (product-owner) | CON-005, BR-002, FR-011 | May blog posts also show YouTube videos (tap to load, as Q-023)? |
| PQ-36 (proposed) outside links in content | proposed blocking (data-owner) | BR-002, BR-006 | May articles and lessons link to the other sites Q-016 lets them name, and what may such links pass on about the reader (for example the address of the page the reader came from)? |
| PQ-37 (proposed) page budget and pictures | proposed blocking (product-owner) | NFR-001, NFR-002, VER-006 | Is the 100 KB first-load budget a pass or fail limit for the new pages, or report-only? May articles and lessons contain pictures, and if so are they added from the tablet? |
| PQ-34 (proposed) build-check word lists for content | proposed non-blocking (product-owner) | BR-006, VER-012 | Should published content also avoid the words the code-level no-fee and no-money-path checks look for (for example "fee", "M-Pesa", "WhatsApp"), although Q-016 allows them? |
| Q-020 group-buying link before launch | proposed to become blocking with PQ-30 (product-owner) | FR-009, RISK-007 | What the link says while group buying is not yet open to real farmers |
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
   Swahili (Q-008, Q-010; SRC-018). For the academy, which is mainly
   training videos, komy uploads each video to YouTube and adds it to the
   academy (Q-022, SRC-021). Videos are in English and in Swahili (Q-026).
2. komy checks it against the tip content rule (no medicine, vaccine
   product, dose or diagnosis; health problems referred to a registered vet
   or para-professional), against the general-advice-only limit (all measurements and building
   specifications stay in I-002; whether non-building quantities count is
   open, Q-021), and
   against the supplier limit (products, brands, prices and other sites may
   be named, never a group-buying supplier) (SRC-018, SRC-019).
3. komy approves it; only then does it become public (Q-008).
4. The web academy shows komy's approved training videos, written lessons
   and SMS tips (Q-008, Q-022). Whether tips appear on the web
   automatically or only after a separate web check, and how a tip is kept
   off the web, is unknown (PQ-31). The SMS tips' writing, approval, switch
   and sending stay as they are (CON-001).
5. Any reader in Kenya opens the blog or academy on the web, free, without
   signing in, and reads. Each page links to group buying (Q-011); where
   the link goes and what it does is open (Q-020, Q-028, PQ-30). The reader
   enters nothing; the blog and academy pages set no cookie, the platform
   stores no address (whether logs are covered is open, PQ-32) and nothing
   identifying is kept; the platform counts visits anonymously, per page per
   day (Q-015). On a video page, the YouTube player appears and the video
   loads only after the reader taps play; nothing goes to YouTube before
   that tap (Q-023, Q-025). Whether the reader is told what tapping sends
   to YouTube is open (PQ-35). YouTube is allowed on the academy pages
   (Q-024); on blog pages it is open (Q-029).
6. The pages may go public before the group-buying launch preconditions are
   met (Q-012). Which copy serves them to real readers until then is
   unknown (PQ-30).
7. komy reads the visit counts to judge the target: 100 page visits a month
   across all blog and academy pages, not counting visits made while komy
   is signed in, over the first 3 months after the pages go public (Q-019;
   SRC-021, SRC-024); what counts as a visit is open (PQ-33). If an item is wrong, komy withdraws or corrects it
   (Q-008; speed open in Q-018).

## Exceptions and manual fallbacks
| Situation | What happens | Manual fallback |
| --- | --- | --- |
| Reader has no smartphone or no data bundle | Cannot read web pages | As today: ask komy (Q-017); the SMS group buying is unchanged; SMS tips stay off in Release 1 (SRC-013) |
| Reader wants to ask a question or comment | No form exists: no details are entered (SRC-014) | As today: ask komy by the existing route (Q-017) |
| Article touches a sick bird, medicine or dose | The tip content rule applies (Q-008) | The article refers the reader to a registered vet or para-professional (SRC-006) |
| Reader wants house sizes, densities, building specifications or other measurements | Not given: general advice only; all measurements stay in I-002 (Q-014; scope of "all measurements" open, Q-021) | The farm planner, once I-002 delivers it |
| A reused SMS tip contains a quantity or names a group-buying supplier | Tips were approved only against the tip content rule (SRC-006); whether they are checked again before the web is unknown (PQ-31) | Unknown until PQ-31; the SMS approval may not change (CON-001) |
| A reused SMS tip ends with the SMS stop line ("To stop tips, reply TIPS OFF.") | The line makes no sense on a web page (SRC-020) | How tip text is shown on the web is a Gate 3 matter; the SMS text itself does not change (CON-001) |
| A supplier named in an article later joins group buying | The article now breaks the supplier limit (Q-016) | komy withdraws or edits the article (FR-006); how fast is open (Q-018) |
| An error is found in a published item | komy withdraws or corrects it (FR-006) | Until withdrawn, the wrong item stays visible; speed open (Q-018) |
| komy is unavailable | Nothing new is published; published items stay as they are | None needed; no deadline (SRC-016) |
| Content wording trips an existing build check (for example a fee word or a messaging-app name) | If the wording is in application code or a page template, the build fails; content kept as data is not scanned (SRC-009); where content lives is a Gate 3 matter | Reword the item; any change to the checks themselves is outside this initiative (CON-001) |
| A page fails to load | Reader sees an error | Reader tries later or asks komy; no other fallback identified |
| Pages go public before group buying is open to real farmers | Where the pages run and where the group-buying link leads are unknown (PQ-30, Q-020) | Unknown until PQ-30 and Q-020 |
| A video is removed, made private or blocked on YouTube | The academy item shows no playable video | komy withdraws or replaces the item (FR-006); speed open (Q-018) |
| YouTube is unreachable, or the reader cannot afford the video data | The video does not play; the reader paid nothing for video unless they tapped play (Q-025) | Reader uses written lessons, SMS tips or the blog; no length limit is set (Q-025) |
| YouTube shows other videos or adverts around or after komy's video | After the tap, the reader may see content that breaks the tip content rule or names a group-buying supplier (RISK-010) | None identified; outside komy's control once YouTube is allowed (Q-024) |
| Reader follows the group-buying link to the existing front page | The front page's sign-in form sets a form-protection cookie (SRC-017) | Open (Q-028); the front page itself may not change (CON-001) |
| Reader taps play | YouTube then receives the reader's device address and may set cookies (Q-023) | A reader can only choose not to tap if they know this; whether they are told is open (PQ-35); written lessons and tips remain |
| Search engines, link checkers or komy (signed out) open the pages | Visit counts rise without any farmer reading (F-005) | What counts as a visit is open (PQ-33) |
| Visit counting fails for a day | That day's counts are missing | komy judges the target on the days counted; no other fallback identified |

## BR-001 - Anyone in Kenya can read the blog and web academy free, without signing in
Owning-gate: 2
Links: OUTCOME-001
Statement: Every published blog article and web academy item can be read by anyone, free of charge, without signing in or registering, and the pages may go public before the group-buying launch preconditions are met; which copy of the platform serves them to real readers until then is unknown (PQ-30).
Source: SRC-001, SRC-014, SRC-018 (Q-012)
Rationale: The sponsor scoped I-001 to free public pages for any farmer in Kenya and allowed them to go public early. Production waits for launch preconditions LP-1 to LP-11, and every other copy holds made-up data only (CON-004), so going public early needs a decision on where (review 001, F-001).
Owner: product-owner
Priority: must
Consequence-of-omission: Readers who are not registered group-buying farmers could not read the content, defeating the purpose.
Example: A person in Kisumu who has never used the platform opens the blog and reads an article without any sign-in step.
Acceptance-oracle: A visitor with no account and no session can open every published item and sees no sign-in prompt and no charge, on the copy PQ-30 names (unknown).
Assumptions: none
Dependencies: CON-001, CON-004
Open-questions: PQ-30 (proposed)

## BR-002 - No reader details are entered or kept; visits are counted anonymously only
Owning-gate: 2
Links: OUTCOME-001
Statement: No reader enters any details; blog and academy page responses set no cookie; the platform stores no reader address and keeps nothing that identifies a reader; the only thing kept about reading is an anonymous count of visits per page per day. Nothing is sent to YouTube unless the reader taps play on a video. Whether "no stored address" also covers server, proxy, container and hosting logs (PQ-32), whether the group-buying link may lead to a page that sets a cookie (Q-028), and what outside links in content may pass on (PQ-36) are unknown.
Source: SRC-014, SRC-018 (Q-015), SRC-023 (Q-023), SRC-025
Rationale: The sponsor removed the customer-data trigger by excluding reader details; the data-owner allowed anonymous counts so success can be measured.
Owner: data-owner
Priority: must
Consequence-of-omission: Reader data would become personal data under the existing privacy rules and would reopen the profile decision; or success could not be measured.
Example: A reader reads three articles and leaves; afterwards the platform holds only the three pages' visit counts for that day, each one higher, and nothing else about that reader.
Acceptance-oracle: After scripted visits, the only new data the application stores is per-page per-day counts; no cookie was set on any blog or academy response; no address or other identifying value was stored by the application; before a reader taps play, no request goes to YouTube. Whether logs outside the application are in the check is unknown (PQ-32).
Assumptions: none
Dependencies: none
Open-questions: PQ-32 (proposed), Q-028, PQ-36 (proposed), Q-029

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
Statement: Every published item, reused SMS tips included, follows the SMS tip content rule ("General husbandry only: no medicine, vaccine product, dose or diagnosis, and health problems are referred to a registered vet or para-professional") and gives general advice only: all measurements and building specifications stay in I-002 (komy's wording, SRC-019). Whether "all measurements" also covers non-building quantities, for example feed or water per bird or a pack size, is unknown (Q-021).
Source: SRC-006, SRC-018 (Q-008), SRC-019 (Q-014)
Rationale: Medicine and dose advice, or measurements someone builds or doses from, could harm birds or people; the split removed the safety trigger on this basis.
Owner: product-owner
Priority: must
Consequence-of-omission: Harmful or out-of-scope advice could be published, and the standard profile might no longer fit.
Example: An article on housing says why good airflow matters but gives no size or opening measurement; an article on sick birds names no medicine or dose and refers the reader to a registered vet or para-professional.
Acceptance-oracle: No published item names a medicine, vaccine product, dose or diagnosis, or gives a building specification or a measurement of a house, cage, run, store or opening, or a bird density. For any other quantity the oracle is unknown until Q-021; until then such quantities are not marked as allowed.
Assumptions: none
Dependencies: CON-003
Open-questions: Q-021

## BR-005 - The web academy is mainly training videos, plus written lessons and reused SMS tips
Owning-gate: 2
Links: OUTCOME-001
Statement: The web academy is mainly educational training videos that komy uploads to YouTube, and also holds written lessons and komy's approved SMS tips; the SMS tips' writing, approval, switch and sending stay unchanged. Whether a tip appears on the web automatically once approved for SMS, or only after komy checks it against the general-advice-only and supplier limits and chooses to show it, and how komy keeps a tip off the web, are unknown (PQ-31).
Source: SRC-006, SRC-013, SRC-018 (Q-008), SRC-021 (Q-022)
Rationale: komy chose videos as the main way to teach, and to reuse tips rather than write them twice. Tips were approved against the tip content rule only (SRC-006), not against the limits added for the web (review 001, F-002).
Owner: product-owner
Priority: must
Consequence-of-omission: The academy would not offer what komy intends, unchecked tips could reach the public, or the SMS tips area could change by accident.
Example: Given an approved video "Cleaning drinkers", an approved written lesson and an SMS tip cleared for the web under the PQ-31 rule, when a visitor opens the academy, then all three are listed.
Acceptance-oracle: Every approved video and written lesson appears in the web academy and nothing unapproved appears; which SMS tips appear is unknown until PQ-31; the SMS tips tests at the base SHA still pass unchanged.
Assumptions: none
Dependencies: CON-001
Open-questions: PQ-31 (proposed)

## BR-006 - Content may name products, brands, prices and sites, never a group-buying supplier or a komy fee
Owning-gate: 2
Links: OUTCOME-001
Verification: VER-012
Statement: Published content may name products, brands, prices and other websites, but never a supplier who is in group buying; it states no komy fee, charge or subscription. Whether content may link to the sites it names is unknown (PQ-36); whether it should also avoid the code-level build-check words is unknown (PQ-34).
Source: SRC-009, SRC-018 (Q-016)
Rationale: komy allowed commercial mentions except group-buying suppliers; the platform's no-fee rule binds everything.
Owner: product-owner
Priority: must
Consequence-of-omission: An article could favour one group-buying supplier over others or contradict the no-fee promise.
Example: An article may say "layers mash from brand X costs about KES 3,000 a bag in some shops"; it may not name a supplier that takes part in group buying.
Acceptance-oracle: No published item names a supplier registered in group buying at the time of approval, and no item states a komy fee, charge or subscription.
Assumptions: none
Dependencies: CON-002
Open-questions: PQ-34 (proposed), PQ-36 (proposed)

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
Statement: When komy approves a blog article, written lesson or training video, the tip content rule, the general-advice-only limit and the no-group-buying-supplier limit are shown in full and komy confirms they were applied. Whether the same check applies before an SMS tip appears on the web is unknown (PQ-31).
Source: SRC-006, SRC-018 (Q-008, Q-016), SRC-019 (Q-014)
Rationale: The SMS tips already show the tip rule in full at approval and record komy's confirmation. This is the proposed treatment of RISK-001 and RISK-002, so its proposed priority matches theirs (review 001, F-012).
Owner: product-owner
Priority: must
Consequence-of-omission: komy could forget a rule; nothing would show it was applied; RISK-001 and RISK-002 would have no treatment.
Example: Before approving, komy sees the three rules and ticks that each was applied; without the tick, approval does not complete.
Acceptance-oracle: Approval of an article, lesson or video cannot complete without the confirmation, and the confirmation is recorded with the approval; for SMS tips shown on the web the oracle is unknown until PQ-31.
Assumptions: none
Dependencies: none
Open-questions: PQ-31 (proposed)

## FR-006 - komy withdraws a published item
Owning-gate: 2
Links: BR-003
Verification: VER-003
Statement: komy can take a published blog article, lesson or video off the public pages at once; whether and how a reused SMS tip can be taken off the web without touching its SMS approval is unknown (PQ-31); how fast wrong content must be corrected is open (Q-018).
Source: SRC-018 (Q-008); PQ-31, Q-018
Rationale: A wrong item, one naming a supplier who has since joined group buying, or a video no longer available on YouTube needs a way off the public pages.
Owner: product-owner
Priority: should
Consequence-of-omission: A wrong item stays public until a code change, or until the SMS tips area is changed, which CON-001 forbids.
Example: Given a published article, when komy withdraws it, then a visitor with no session no longer finds it in the list or at its address.
Acceptance-oracle: After withdrawal the item is absent from every public list and its page is not reachable; for SMS tips the oracle is unknown until PQ-31.
Assumptions: none
Dependencies: FR-004
Open-questions: PQ-31 (proposed), Q-018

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
Statement: The web academy shows the English and Swahili text of the SMS tips cleared for the web under the PQ-31 rule (unknown), without changing how tips are written, approved, switched or sent; how the SMS stop line is treated on the web is a Gate 3 matter.
Source: SRC-006, SRC-013, SRC-018 (Q-008), SRC-020
Rationale: Implements the reuse choice while keeping the SMS tips area unchanged.
Owner: product-owner
Priority: must
Consequence-of-omission: Tips would have to be written twice, or the SMS area could change.
Example: Given the SMS tips switch is off and one tip is cleared for the web, when a visitor opens the academy, then the tip is shown on the web and no SMS is sent.
Acceptance-oracle: Tips cleared for the web appear in the web academy whatever the SMS tips switch says, and no other tip appears; what "cleared" means is unknown until PQ-31; the SMS tips tests at the base SHA still pass unchanged.
Assumptions: none
Dependencies: CON-001
Open-questions: PQ-31 (proposed)

## FR-009 - Each page links to group buying
Owning-gate: 2
Links: BR-001
Verification: VER-013
Statement: Each blog and academy page shows a link to the group-buying service; the link passes on nothing about the reader. Where the link leads, given the front page's form-protection cookie (Q-028), and what it says and does on the copy that serves the pages before launch (Q-020, PQ-30), are unknown.
Source: SRC-018 (Q-011), SRC-017
Rationale: komy wants readers to find group buying.
Owner: product-owner
Priority: should
Consequence-of-omission: Readers would not learn about group buying from the pages.
Example: unknown until Q-028 and PQ-30 are answered.
Acceptance-oracle: Every public blog and academy page has the link, and following it carries no reader-identifying value; what the link target may set or show is unknown until Q-028, Q-020 and PQ-30.
Assumptions: none
Dependencies: CON-001
Open-questions: Q-020, Q-028, PQ-30 (proposed)

## FR-010 - Anonymous visit count per page per day
Owning-gate: 2
Links: BR-002
Verification: VER-011
Statement: The platform counts visits to each public blog and academy page per day, anonymously, leaving out visits made while komy is signed in, and komy can see the counts per page per day and the total across all pages per month. What counts as a visit (crawlers and other automated clients, uptime or link checkers, reloads, error pages, taps on play, komy's checks while signed out) is unknown (PQ-33).
Source: SRC-018 (Q-007, Q-015), SRC-021, SRC-024 (Q-019)
Rationale: Lets komy judge the success target without keeping reader details.
Owner: data-owner
Priority: must
Consequence-of-omission: Success could not be shown.
Example: Given 3 visits to article A and 2 to lesson B on 1 March, when komy opens the counts, then A shows 3 and B shows 2 for that day, and the month total includes 5.
Acceptance-oracle: Scripted visits produce exactly matching per-page per-day counts and month totals, visits made while signed in as komy add nothing, and nothing else is stored about the visits; which other requests are left out is unknown until PQ-33.
Assumptions: none
Dependencies: FR-003
Open-questions: PQ-33 (proposed)

## FR-011 - komy adds a YouTube training video to the academy
Owning-gate: 2
Links: BR-005
Verification: VER-014
Statement: komy adds a training video that komy has uploaded to YouTube to the academy, with a title, description and language, and approves it under FR-005 before it is public; on the video page, the YouTube player appears and the video loads only after the reader taps play, and nothing goes to YouTube before that tap; no video length limit applies. Whether blog posts may also show YouTube videos is unknown (Q-029).
Source: SRC-021 (Q-022), SRC-023 (Q-023, Q-025), SRC-024 (Q-024)
Rationale: Videos are the academy's main content and komy hosts them on YouTube.
Owner: product-owner
Priority: must
Consequence-of-omission: The academy could not show its main content.
Example: Given komy has uploaded "Cleaning drinkers" to YouTube and approved it in the academy, when a reader opens its page, then the title, description and a play button show (and any notice FR-012 requires), and when the reader taps play, then the YouTube player loads and plays.
Acceptance-oracle: An added, approved video appears in the academy and an unapproved one does not; opening an approved video page makes no request to YouTube; after tapping play, the video plays.
Assumptions: none
Dependencies: FR-004, FR-005
Open-questions: Q-029, PQ-35 (proposed)

## FR-012 - Readers are told what tapping play sends to YouTube
Owning-gate: 2
Links: BR-002
Verification: VER-014
Statement: unknown (PQ-35): whether, before tapping play, readers are told that playing sends their device address to YouTube, which may set cookies, and in what words. If the data-owner decides readers need not be told, this requirement records that decision instead.
Source: review 001 F-008; SRC-023 (Q-023); PQ-35
Rationale: The data-owner's acceptance of tap to load (Q-023) rests on the reader choosing to tap, and a reader cannot choose without knowing.
Owner: data-owner
Priority: should
Consequence-of-omission: Readers could send their device address to YouTube without knowing it.
Example: unknown until PQ-35 is answered.
Acceptance-oracle: unknown until PQ-35 is answered.
Assumptions: none
Dependencies: FR-011
Open-questions: PQ-35 (proposed)

## NFR-001 - Article pages are light enough for low data use
Owning-gate: 2
Links: FR-001, FR-002
Verification: VER-006
Quality: performance (page weight)
Source: SRC-005; PQ-37
Owner: product-owner
Priority: should
Scenario: A visitor with no session (source) opens a blog article, lesson, tip or video page for the first time (stimulus) on a phone with an empty cache (environment) on the public pages (artifact); the page loads (response).
Measure: first-load transfer of at most 100 KB per page, video pages included, before any tap on play, the existing platform budget (SRC-005); whether exceeding it fails the requirement or is only reported, and whether pictures in content count toward it, are unknown (PQ-37)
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
Source: SRC-012, SRC-018 (Q-008); whether adding pictures is one of the steps is unknown (PQ-37)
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
Source: SRC-018 (Q-015), SRC-017, SRC-025; PQ-32
Owner: data-owner
Priority: must
Scenario: 100 scripted visits from 10 different made-up addresses (source) read blog and academy pages, with and without a leftover session from the first sign-in step (stimulus), on hosted staging (environment) across the application, its stored data and the logs in scope under PQ-32 (artifact); the pages are served and counted (response).
Measure: 0 cookies of any kind (session, form-protection, messages or other) set on blog and academy responses, 0 stored occurrences of any of the 10 addresses in application data, 0 requests to YouTube before play is tapped, and stored counts that sum to exactly 100 (or to the number PQ-33's visit definition gives); the allowed number of address occurrences in server, proxy, container and hosting logs is unknown (PQ-32)
Verification-method: automated test plus inspection of stored data and logs after the run

## CON-001 - Existing behaviour, pages, texts, rules, switches and tests do not change
Owning-gate: 2
Links: BR-001, BR-005
Verification: VER-005
Statement: The existing platform's behaviour, pages, SMS texts, rules, switches and tests do not change; every test and build check that passes at base SHA caa931d8 still passes unchanged, unless a later packet explicitly allows a test change. New pages and addresses, and shared settings changed only as far as the new pages need without changing existing behaviour, are not barred by this constraint.
Source: SRC-001, SRC-012; review 001 F-013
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

## CON-004 - Made-up data only outside production
Owning-gate: 2
Links: BR-002, BR-001
Verification: VER-002
Statement: Local, staging, test and hosted-staging copies hold made-up content and data only; no real personal data appears there. Whether this applies to real blog and academy content, and which copy may serve real readers before launch, is unknown (PQ-30).
Source: SRC-004, SRC-012; PQ-30
Owner: data-owner
Rationale: An existing platform rule recorded by the earlier initiative; it meets Q-012's early go-public in a way not yet decided (review 001, F-001).

## CON-005 - Videos are hosted on YouTube, uploaded by komy
Owning-gate: 2
Links: BR-005, FR-011
Verification: VER-014
Statement: Academy training videos are uploaded by komy and hosted on YouTube, not on the platform; YouTube videos are allowed on the academy pages and are not a banned integration (Q-024). Whether blog pages may show YouTube videos is unknown (Q-029).
Source: SRC-021 (Q-022), SRC-024 (Q-024); Q-029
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
Statement: The target is 100 page visits a month, not counting visits while komy is signed in (Q-019, SRC-024), not distinct readers. It could be met without many farmers: a few readers opening many pages, search-engine crawlers and other automated clients, uptime or link checkers, reloads, and komy's own checks while signed out (SRC-021, SRC-024) all add visits, and the target is small (review 001, F-005).
Likelihood: high
Impact: medium
Treatment: proposed reduce: a visit definition from PQ-33; the rest proposed accept; not confirmed by komy; acceptance is the risk-owner's decision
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
Statement: After a reader taps play, YouTube receives the reader's device address and may set cookies or other storage; this is the first outside service the public pages load (SRC-022); a mistake in design could make the player load before the tap; and a reader who is not told (PQ-35) cannot choose not to tap.
Likelihood: high
Impact: low
Treatment: proposed reduce: tap to load (Q-023), checked by VER-014, and any notice FR-012 requires; what YouTube collects after the tap remains; not confirmed by komy; acceptance is the risk-owner's decision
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

## RISK-013 - Server or hosting logs keep reader addresses
Owning-gate: 2
Links: BR-002
Verification: VER-002
Statement: The application stores no reader addresses, but the web server, the HTTPS front door, the container runtime or the hosting provider may record them. At the base SHA none of these is set to write an access log in the deploy files, but defaults and provider logs were not checked, and production hosting is not defined (SRC-025). If they do record addresses, komy's promise of "no stored IP addresses" (Q-015) is broken from day one.
Likelihood: medium
Impact: medium
Treatment: proposed reduce: the PQ-32 answer and a check in VER-002; not confirmed by komy; acceptance is the risk-owner's decision
Acceptance-owner: risk-owner
Residual: yes

## VER-001 - Public pages open without sign-in
Owning-gate: 2
Method: automated test: a client with no session requests the blog and academy lists and item pages; published items return, drafts do not, no sign-in redirect
Environment: test environment with made-up content
Evidence-owner: tester (building team)

## VER-002 - No reader input, no cookies, nothing identifying kept
Owning-gate: 2
Method: inspection of every public blog and academy page for input fields; automated test of the NFR-003 scenario (session, form-protection, messages and any other cookies; stored addresses; count totals); inspection of web-server, proxy, container and hosting logs for the scripted addresses, to the scope PQ-32 sets; non-production copies checked for the content rule PQ-30 sets
Environment: test environment and hosted staging
Evidence-owner: tester (building team)

## VER-003 - Unapproved, edited and withdrawn items are not public
Owning-gate: 2
Method: automated test covering draft, approved, edited-after-approval and withdrawn items, and that only komy's account can approve or withdraw
Environment: test environment with made-up content
Evidence-owner: tester (building team)

## VER-004 - Content rules applied at approval
Owning-gate: 2
Method: automated test that approval needs the three-rule confirmation; manual review by komy of the first published items, and of any SMS tips shown on the web, against the tip rule, the general-advice-only limit (to the Q-021 scope) and the supplier limit
Environment: test environment, then hosted staging
Evidence-owner: tester (building team); product-owner for the manual review

## VER-005 - Existing platform unchanged and build checks pass
Owning-gate: 2
Method: automated: the full existing test suite and build checks from base SHA caa931d8 run unchanged and pass; a comparison shows no change to existing tests, SMS texts or switches
Environment: continuous test run on the execution repository
Evidence-owner: tester (building team)

## VER-006 - Page weight measured
Owning-gate: 2
Method: measurement of first-load transferred bytes, with an empty cache, for the blog list, one article, the academy list, one written lesson and one video page without tapping play, including bytes from YouTube (expected 0), and an article with pictures if PQ-37 allows them; pass or fail per PQ-37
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
Method: automated test that scripted visits produce matching per-page per-day counts and month totals, that visits made while signed in as komy are not counted, and that requests PQ-33 excludes are not counted; after going public, komy reads each month's total across all pages against 100 visits for the first 3 months
Environment: test environment; then, for 3 months after going public, the copy that serves real readers (unknown, PQ-30)
Evidence-owner: tester (building team); sponsor for the target reading

## VER-012 - Content wording and supplier check
Owning-gate: 2
Method: automated check that no published item names a supplier registered in group buying or states a komy fee, charge or subscription; manual check by komy at approval that no group-buying supplier is named; any word-list check of content only if komy decides it (PQ-34)
Environment: test environment, then hosted staging
Evidence-owner: tester (building team); product-owner for the manual check

## VER-013 - Group-buying link check
Owning-gate: 2
Method: automated test that every public blog and academy page has the link and that it carries no reader-identifying value; check of what the link target sets or shows, to the Q-028 and PQ-30 answers; manual check of the link wording per Q-020
Environment: test environment and hosted staging
Evidence-owner: tester (building team); product-owner for the wording

## VER-014 - Video checks
Owning-gate: 2
Method: automated test that an added, unapproved video is not public and an approved one is; check of the FR-012 notice to the PQ-35 answer; inspection that a video page makes no request to YouTube and sets no cookie or storage before play is tapped, and that the player loads after the tap; manual check by komy that each video plays and follows the content rules
Environment: test environment and hosted staging
Evidence-owner: tester (building team); product-owner for the manual check
