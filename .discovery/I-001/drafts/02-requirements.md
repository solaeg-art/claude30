# Requirements

> Author: business analyst. Every graph node is a level-two heading with its
> machine fields on the lines directly below it (no blank line in between).
> `Links` and `Verification` take comma-separated exact ids. Prose mentions do
> not create edges.
>
> Status: **ready for requirements review (pass 017;
> reviews 014 to 016, F-060 to F-067, addressed below).** Gate 2 was reopened
> again on 2026-12-04 (readiness-014 F-024): CON-001 gains a bounded
> exception for the layout of the shared signed-in top bar and main menu,
> so that signed-in pages fit phones and tablets (SRC-051); NFR-002 and
> VER-007 now say what "fits" means. Before that, Gate 2 was reopened
> on 2026-12-04 because komy dropped the tablet publishing promise (SRC-048);
> NFR-002 and VER-007 are rewritten, and Q-081 to Q-084 are answered
> (SRC-049), so no question from the reopening remains open. Reviews 003 to
> 012 are addressed below; Q-061 (SRC-038), Q-062 as replaced (SRC-039), Q-063
> (SRC-040) and Q-064 (SRC-041) are answered. No blocking question
> remains. komy reframed again, with read-back
> confirmation (SRC-031). Q-030 is now option b: the blog and academy are
> built inside the main platform as a new menu tab, one website. They go
> public only when the platform launches; until then, test copies show
> made-up articles only. Q-012 no longer allows an early start. Q-052: komy
> runs the pages as part of running the platform. The one allowed exception
> to "no change to the existing platform" is a new menu tab plus new blog
> and academy pages; existing pages, texts and SMS rules stay as they are.
> (Later answers added the front page's "Learn" link, the log settings and,
> on 2026-12-04, the small-screen top bar and menu layout; see CON-001.)
> The pages reuse the platform's existing back-office sign-in (a code sent
> to komy's phone plus an authenticator code, SRC-036),
> its backups and restore drill, its real group-buying supplier list, and
> its host (Kenya for production). The "Re-derivation under option b"
> table shows what each separate-site answer now means. Q-053 to Q-055 and
> the reopened Q-028 are answered (SRC-033; Q-020, Q-049 and Q-055 settled
> again, SRC-034). No blocking question remains;
> the open questions (Q-017, Q-018, Q-027, Q-037, Q-050, Q-051) are
> non-blocking.
>
> F-029: the lead read back the 16 "all suggestions" answers (Q-042 to
> Q-049, Q-053 to Q-055, Q-056 to Q-059, Q-060, Q-061, Q-062 (as replaced),
> Q-063 and Q-064, as they now stand below) to komy, who confirmed all 16
> as correct (Q-065, SRC-042). That includes the change to Q-064 (a), from
> "recorded as a risk at launch" to "decided by the risk-owner at the Gate 2
> approval", which komy was told explicitly (closes F-054). komy also
> confirmed every `Priority` value (raising FR-006 from should to must), the
> RISK treatments as proposed, FR-004's re-approval-after-edit rule,
> NFR-004's "0 bytes before tap" measure and the standard profile
> (Q-065). Confirming a treatment is not accepting a risk: each residual
> risk is still to be accepted or refused by the risk-owner and recorded
> with `pex.sh risk accept`. The Swahili wording of "Join group buying" is
> "Jiunge na ununuzi wa pamoja" (Q-066, SRC-042). Q-019
> and Q-024 were re-confirmed after read-back (SRC-024); their earlier
> answers survive in the planning repository's history (commit fb77912).
>
> Names used throughout: **the blog and academy pages** are the new pages
> inside the platform. "Test copy" means the platform's local, staging,
> test and hosted-staging copies, which hold made-up data only.

## Re-derivation under option b
| Earlier answer or rule | Under option b | Why |
| --- | --- | --- |
| Q-030 option 3 (separate public blog site) and option c (Droplet test copy) | Replaced | Q-030 option b (SRC-031) |
| Q-012 go public early | Replaced: public only when the platform launches | SRC-031 |
| Q-040 after launch: move into the platform? | Moot | The pages are inside the platform from the start |
| Q-042 password plus authenticator code on the separate site | Simpler: komy uses the platform's existing back-office sign-in, unchanged: a code sent to komy's phone plus an authenticator code (SRC-036). Q-042's recorded "a password plus an authenticator code, like the back office today" described the back office inaccurately; the decision (komy only, second factor, no one else) is unchanged | SRC-031, SRC-036 |
| Q-043 tips copied in by hand | Moot: tips are in the same platform; Q-031's separate web approval still applies; the row's wording is superseded by this table | SRC-031; RISK-018 removed |
| Q-044 supplier list kept in the separate site's back office | Simpler: the check uses the platform's real group-buying supplier records (supplier parties); the row's wording is superseded by this table | SRC-031, SRC-032; FR-016 rewritten |
| Q-045 choose a host keeping addresses 7 days or less | Replaced via Q-058 option a: no host-choice requirement on the hosting company's own logs; our own logs 7 days; the privacy note states the host's real period | SRC-037; CON-006 rewritten |
| Q-046 survive a rebuild, weekly backup | Simpler: covered by the platform's existing backups (recovery point 1 hour, 30-day window; targets, with the production drill waiting for LP-11) and its quarterly restore drill, provided they include the new content and counts | SRC-031, SRC-032; NFR-005 rewritten |
| Q-035 outside links hide the referring page | Still applies | Nothing about it depends on where the pages run |
| Q-036 small pictures; 100 KB pass/fail | Still applies, to the new pages only; existing pages keep the report-only budget | CON-001 |
| Q-047 people only with agreement; location data removed (worded for the separate site) | Still applies, inside the platform | Q-050 (how agreement is recorded) must stay within CON-004 |
| Q-048 privacy note (7-day logs, no cookies for readers; YouTube note names the page; worded for the separate site) | Still applies; "no cookies for readers" now means readers who are not signed in; signed-in platform users keep their existing sign-in cookie | SRC-017; Q-051 is simpler, because existing privacy handling is the platform's own |
| Q-049 plain-text "coming soon" on the separate site | Replaced: inside the platform, "Group buying coming soon" is a link to the public front page | SRC-034 |
| Q-020 "coming soon" link | Replaced (same answer as Q-049): a "Group buying coming soon" link to the public front page; Q-028's cookie acceptance applies | SRC-034 |
| Q-028 front-page cookie through the group-buying link | Reopened and re-answered: still acceptable; blog and academy pages set none for readers | SRC-033 |
| Q-038 password on the public test copy | Still moot (closed) | No public test copy under option b |
| Q-039 reload window | Still moot (closed) | Q-033 dropped the reload rule (SRC-029); its closing referred to the separate site, and holds unchanged under option b |
| Q-041 machine addresses behind the test-copy password | Still moot (closed) | No new password on any test copy; its closing referred to option 3 and holds unchanged under option b |
| Q-056 link wording from launch day | New: from launch day the link says "Join group buying"; on test copies before launch it says "Group buying coming soon" | SRC-035 |
| Q-057 what "launch" is | New: the day komy switches the real platform on for real farmers, after the launch preconditions are met; the pages go public and the 3-month window starts that day | SRC-035 |
| Q-058 host logs on the production host | Replaced by option a (simplify): our own logs are deleted within 7 days, always; the hosting company's own logs are not a launch condition; the privacy note states honestly how long the host keeps them. The earlier launch condition, its "no Kenyan host can" fallback and the analyst's precedence wording are withdrawn | SRC-037 |
| Q-059 front-page cookie via any route | New: the front page's one form-protection cookie is acceptable via any route, including the "Learn" link | SRC-035 |
| Q-060 sign-in codes stop arriving | New: komy uses the platform's existing back-office recovery steps. The runbook covers a lost phone or authenticator, not SMS codes failing, so during an SMS outage publishing and withdrawal wait for SMS or need a host-console step (RISK-019) | SRC-037, SRC-036 |
| Q-032 and Q-048 flat "7 days" | Refined by the later Q-058: the 7 days apply to our own logs; the hosting company's own logs are disclosed in the privacy note and are not a launch condition | SRC-037 |
| Q-053 way in for readers | New: a "Learn" link in the public front page's existing section bar, for everyone; the new tab in the menu for every signed-in role. This front-page change is allowed in addition to Q-052 | SRC-033 |
| Q-055 preparing content before launch | Replaced: komy writes real articles and lessons before launch on komy's own device (for example Google Docs or tablet notes) and enters them in the platform at launch; the platform holds no real articles before launch, and test copies keep made-up articles only | SRC-034 |
| Test-copy rule (ADR-003: made-up data only) | Applies unchanged: test copies show made-up articles only | SRC-031 |

## Rework of review 003
| Finding | What changed | Still open |
| --- | --- | --- |
| F-024 | Under option b there is no second website. komy runs the pages as part of running the platform (Q-052), using its existing backups, restore drill and host. The stakeholder map names komy as the platform operator. NFR-005, CON-006, RISK-013, RISK-016 and the exception rows now point to the platform's existing operations | Resolved: Q-054 allows a platform-wide log-settings change (SRC-033) |
| F-025 | The pages live inside the platform, so CON-002's no-fee, no-money-path and no-integration rules and their build checks bind the new pages' code and templates. VER-005 now also covers the new pages. RISK-003 is about the new pages' templates | none |
| F-026 | VER-012 checks against the platform's registered group-buying suppliers. Videos are checked for supplier names by komy by watching (FR-005, RISK-008). The picture-consent confirmation is now the fourth confirmation in FR-005, checked in VER-004 | none |
| F-027 | CON-004 and the brief now name exactly the personal data the pages may involve: pictures of people who agreed, reader addresses in technical logs for at most 7 days, and komy's own existing account. Q-050 must stay within that | Q-050, Q-051 (non-blocking) |
| F-028 | "The platform shows/stores" is now correct under option b; FR-013 and CON-002 aligned (YouTube on academy and blog pages); RISK-013's description of SRC-025 corrected; SRC-029 register row corrected | none |
| F-029 | Status note above: the lead reads back Q-042 to Q-049, Q-053 to Q-055, Q-056 to Q-059 and Q-060 to Q-064 one at a time at approval | The lead, at approval |

## Rework of review 004
| Finding | What changed | Resolved by |
| --- | --- | --- |
| F-030 | Launch is defined (the day komy switches the real platform on for real farmers, after the launch preconditions); BR-001, FR-001, FR-002 and OUTCOME-001 depend on it; FR-004 now says no real item before launch, while test copies show made-up published items | Q-057 (SRC-035) |
| F-031 | Superseded by Q-058 option a (SRC-037): the host's 7-day logs are no longer a launch condition and there is no "no Kenyan host can" fallback; see the review 005 rows. VER-016 now finds the hosting company's real period for the privacy note; the production hosting company is recorded as `unknown` | Q-058 option a (SRC-037) |
| F-032 | BR-002, the exception rows and the brief's guardrail: the front page's one cookie is accepted via any route, including "Learn" | Q-059 (SRC-035) |
| F-033 | FR-009: "Join group buying" from launch day; "Group buying coming soon" only on test copies before launch; the Swahili text is set by komy at approval | Q-056 (SRC-035) |
| F-034 | CON-004 now lists the supplier names the check reads; the brief no longer says the pages read none of the platform's data | none (wording) |
| F-035 | SRC-034 register row, the glossary entries "Add-on" and "Test copy", RISK-008's title, VER-012's evidence owner, the F-029 row and VER-013's role list corrected. The back-office recovery runbook is backed by SRC-036: its evidence record was read from the working tree at 315ec4d (medium); the analyst also read the runbook at the base SHA with `git show caa931d8:docs/runbooks/back-office-recovery.md` and found the same steps | none (wording) |

## Rework of review 005
| Finding | What changed | Resolved by |
| --- | --- | --- |
| F-036 | The host's own logs are no longer a launch condition, so nothing adds to the launch preconditions and the pages need no separate go-public control; BR-001's dependency on CON-006 is removed; Q-057's "the pages go public that day" stands | Q-058 and Q-045 option a (SRC-037) |
| F-037 | The "no Kenyan host can" trigger and the analyst's precedence wording are gone. One rule everywhere: our own logs 7 days, always; the hosting company's own logs, the real period stated in the privacy note. BR-002's oracle, CON-006, NFR-003, VER-016, the brief's non-goal and the glossary carry the same rule | Q-058 option a (SRC-037) |
| F-038 | FR-009: the wording follows launch day on every copy; before launch day every copy, test copies included, shows "Group buying coming soon"; from launch day every copy shows "Join group buying". komy sets the Swahili wording of both at the Gate 2 approval. Stakeholder rows and brief item 8 updated | Q-056 (SRC-035) |
| F-039 | SRC-035 and SRC-036 register rows match their records (medium, evidence exists); SRC-036's provenance stated as above; the brief's non-goal now repeats CON-004's list | none (wording) |
| F-040 | New exception row and RISK-019: if sign-in codes stop arriving, Q-060 points komy to the back-office recovery runbook, but that runbook covers a lost phone or authenticator, not an SMS outage (SRC-036, SRC-037); publishing and withdrawal then wait for SMS, or komy does the host-console step alone from a guide written before launch | Q-060 (SRC-037), Q-062 (SRC-039) |

## Rework of review 006
| Finding | What changed | Still open |
| --- | --- | --- |
| F-041 | BR-002, target process step 5, the brief's conflict 6 and profile reasoning, and the F-031 row now say: our own logs 7 days; the hosting company's own logs keep addresses for the host's own period, which we do not control; the profile reasoning names this for the sponsor at approval | Q-061 (SRC-038) |
| F-042 | FR-014, VER-016, BR-002's oracle, CON-006 and the host-logs exception row: the privacy note says plainly "Our hosting company may keep visitor addresses in its own logs; we do not control how long"; the pages still go public whatever VER-016 finds | Q-061 (SRC-038) |
| F-043 | RISK-006 and the F-040 row no longer say the runbook covers an SMS outage; Q-060 to Q-062 added to the read-back list; during an SMS outage komy does the host-console step alone from a step-by-step guide a Claude session writes before launch, with nothing from the real server shown to a Claude session (RISK-019, SMS exception row) | Q-062 as replaced (SRC-039) |
| F-044 | SRC-037 register row matches its record (medium, record exists). Every register row was checked against its evidence record: confidence matches for SRC-001 to SRC-037, and no row claims a missing record | none |

## Rework of review 007
| Finding | What changed | Still open |
| --- | --- | --- |
| F-045 | New FR-017 makes the sign-in recovery guide an I-001 deliverable, verified by a rehearsal komy does alone on a test copy on the tablet before launch (VER-017); RISK-019, RISK-006, VER-003 and the SMS exception row say that if komy gets stuck, publishing and withdrawal wait until the sign-in texts work again | Q-063 (SRC-040) |
| F-046 | SRC-039 register row matches its record (medium, record exists); every register row SRC-001 to SRC-039 re-checked against its evidence record | none |
| F-047 | BR-002, FR-014, CON-006, VER-016 and the host-logs exception rows: Q-061's plain sentence applies only when the host's period is unknown or unlimited; "the pages go public either way" is its own statement, not note content; F-029 row and read-back list include Q-060 to Q-063; glossary "Privacy note" refreshed | none |

## Rework of review 008
| Finding | What changed | Still open |
| --- | --- | --- |
| F-048 | The register check against every evidence record was run as the last step of this pass | none |
| F-049 | RISK-019, VER-017, FR-017 and the "not yet launched" row: launch does not wait for the practice; the missed-practice and untested-real-server parts are residual parts of RISK-019 for the risk-owner at the Gate 2 approval | Q-064 (SRC-041) |
| F-050 | RISK-019 and RISK-006 now link to FR-017 and are verified by VER-017; FR-017's priority is must, following its risks as FR-005 does, confirmed by komy (Q-065) | none |
| F-051 | FR-014: the 7-day, no-cookies and YouTube clauses apply always; only the host-period sentence is conditional; VER-017 says "practise once", per Q-063 | none |

## Rework of review 009
| Finding | What changed | Still open |
| --- | --- | --- |
| F-052 | FR-017's oracle now holds only tester-checkable facts; RISK-019 and VER-017 say komy's Q-064 answer proposes accepting, and the risk-owner decides at the Gate 2 approval with pex.sh risk accept | none |
| F-053 | The possibly-missed practice is named now as a residual part of RISK-019 for the approval; if the risk-owner refuses, the requirement goes back for rework; nothing is recorded at launch | none |

## Rework of review 010
| Finding | What changed | Still open |
| --- | --- | --- |
| F-054 | RISK-019 and the status note's read-back list record that Q-064 (a) was moved from launch to the Gate 2 approval and that komy confirmed the change, told explicitly (Q-065) | none |

## Rework of the 2026-12-04 reopening (tablet promise dropped)
| Change | What changed | Still open |
| --- | --- | --- |
| NFR-002 | komy dropped the tablet promise (SRC-048). NFR-002 keeps its id, links (FR-004, FR-005, FR-006), owner and priority, and now says publishing works in a normal web browser on a phone, tablet or computer, with no device-specific promise and no hand test on each device; its measure is an automated run in a standard web browser at 320, 768 and 1280 pixels (phone, tablet, computer; Q-084, SRC-049, which overtakes Q-082's two widths) | none |
| VER-007 | Same id, rewritten from "Tablet publishing check" (a hand check by komy on a tablet, evidence owner product-owner) to "Publishing steps pass in a normal web browser": an automated browser test of every NFR-002 step on a test copy, run by the building team's tester; no hand run on a particular device; komy confirmed this read-back, having been offered a hand check as the alternative (Q-083, SRC-049); it runs at the three Q-084 screen widths. The id is kept so that NFR-002 stays verified by the same node and later-stage references (TASK-006) still resolve; their content is reworked at those gates | none |
| FR-017, RISK-019, VER-017 | The once-before-launch practice of the sign-in recovery guide is now on any device, not the tablet (Q-081, SRC-049, replaces that part of Q-063, SRC-040). RISK-019's "komy, working from a tablet" stays: it describes komy's situation, not a promise | none |
| Not changed | The brief's "works from a tablet" and the tablet examples (FR-015, Q-055) describe komy's situation, not a promise | none |

## Rework of reviews 011 and 012
| Finding | What changed | Still open |
| --- | --- | --- |
| F-055 (review 011), F-056 (review 012) | VER-013's wording check now also names "Ununuzi wa pamoja unakuja hivi karibuni", the Swahili of "Group buying coming soon" before launch day (Q-067, SRC-043), next to "Jiunge na ununuzi wa pamoja" | none |
| F-057 | New register row SRC-049 (researcher's record of Q-081 to Q-084, keeping komy's picked labels apart from the lead's question and option texts). NFR-002, VER-007, FR-017, RISK-019 and VER-017 cite SRC-049 instead of bare question ids. SRC-049 shows komy was told in plain words that the tester's automated run replaces komy's hand check and was offered keeping a hand check (Q-083); the SRC-048 register row now points to SRC-049 for that point, which SRC-048 lists as not shown | none |
| F-058 | The 1280-pixel width is no longer the analyst's choice: komy picked the option with 320, 768 and 1280 pixels (Q-084, SRC-049). "komy to confirm" is gone from NFR-002, VER-007 and the rework table; the status note covers the reopening, and no question from it is open | none |
| F-059 | NFR-002's measure and VER-007 add a 768-pixel tablet width, by komy's choice (Q-084, SRC-049) | none |

## Rework of the second 2026-12-04 reopening (readiness-014 F-024, top bar and menu)
| Change | What changed | Still open |
| --- | --- | --- |
| CON-001 | Same id and links. New fourth exception, by komy's choice "Change the rule properly" (SRC-051): the layout of the shared signed-in top bar and main menu may change so that signed-in pages fit phones and tablets. Bounded to (a) that bar and where the menu is shown, for every role; (b) only what is needed for no sideways scrolling at NFR-002's 320 and 768 pixel widths (Q-084, SRC-049; the pixel figures are not komy's words in SRC-051); (c) computers keep today's top menu, checked at 1280 pixels; (d) the same menu items, labels and destinations, name chip and "Sign out", and no change to any text or behaviour; (e) no front-page, sign-in-page or existing-test change. Q-085's bottom menu on tablet-sized screens and tighter phone top bar is named as the intended fix, not required as a mechanism. The Q-054 log-settings exception is kept. The Q-086 article cards are in the new content back-office pages, already allowed, so they need no exception (SRC-051). Title widened; Rationale records the T-008 finding (768 pixels: bar to 1037; 320 pixels: "Sign out" to 356) | none |
| NFR-002 | Measure now says what a complete step is: every control it uses is visible and within the screen width, and its pages have no sideways scrolling (scrolling down allowed), from the lead-written options komy picked, "fit phones and tablets" and "so nothing needs sideways swiping" (SRC-051). This is the same tolerance as the approved packet's TASK-006 AC2, now stated at Gate 2 so that CON-001's "fit" has one meaning. Widths, owner, priority and links unchanged | none |
| VER-007 | Method carries the same "complete step" rule; widths, method, environment and evidence owner unchanged | none |
| VER-005 | The comparison of existing pages now allows the CON-001 top bar and menu layout change, and checks that at 1280 pixels the bar and menu are as today apart from the new tab, and that menu items, labels, destinations, name chip and "Sign out" are unchanged at every width | none |
| Brief, stakeholders | The brief's non-goal and OUTCOME-001 guardrail, the existing-parties row and the "Add-on" glossary entry list the new exception; SRC-051 register row added | none |

## Rework of review 014
| Finding | What changed | Still open |
| --- | --- | --- |
| F-060 | New evidence SRC-052 (repository at Base-sha 0fcc222): the top tabs and the phone bottom menu are built from one list per role, and the bottom menu shows each label as visible text under its icon. CON-001 (d) now lists each role's items, order, visible text labels and destinations from SRC-052, and says "label" means the words shown on screen; Q-085's fix keeps them all, so no owner decision is needed. VER-005 compares the menu that shows, at 320, 768 and 1280 pixels, with today's list for that role at Base-sha 0fcc222 | none |
| F-061 | CON-001 (b) narrowed: the exception requires only that the bar and menu themselves fit at 320 and 768 pixels; whole pages must fit only for komy's publishing steps (NFR-002), and other content of existing pages is not required to fit. New guardrail (f): at 320 and 768 pixels, for every role, on each page its menu links to and on the authenticator-code page, the bar and menu stay within the width, cover no control, and add no sideways scrolling beyond what the page's own content causes today at the same width. VER-005 checks (f) with one made-up account per role. The existing parties' representative is still unassigned and they are "not yet" consulted; this pass does not change that | none |
| F-062 | CON-001 (e) cites SRC-052 (the authenticator-code page renders through the shared base layout with the signed-in bar and menu) and the T-008 diagnostic run | none |

## Rework of review 015
| Finding | What changed | Still open |
| --- | --- | --- |
| F-063 | One comparison point everywhere in CON-001 and VER-005: the pre-initiative base SHA caa931d8 of github solaeg-art/kenya-poultry; /home/user/nakuru-poultry-platform is a clone of it (SRC-053). CON-001 says the MANIFEST Base-sha 0fcc222 already carries TASK-001 to TASK-008 (SRC-050), including the new tab (only _nav.html, +4 Learn lines, and landing.html changed under templates/web/, SRC-053), so it is never the comparison point. (d) lists each role's pre-initiative items from SRC-053 and names "Learn" as the new tab; (f) and VER-005 compare with the same page at the same width at caa931d8 | none |
| F-064 | The unproven "predates" claim is replaced by the lead's measurement at caa931d8 (SRC-053): the bar already overflowed at 320 pixels for all four roles and at 768 pixels for komy, helper and supplier (pickup exactly 768); the new tab widened komy's at 768 pixels from 942 to 1037; its effect for the other roles at 0fcc222 is unmeasured. What komy was told when choosing (SRC-051) holds before the new tab. The measured facts, including that the new tab widened komy's tablet bar from 942 to 1037 pixels, were read back to komy, who picked "Yes, keep the rule change (Recommended)" (Q-087, SRC-054; the question text is the lead's, and it did not mention that the new tab's effect for helper, supplier and pickup is unmeasured, which CON-001 still states); CON-001's Rationale and Source cite it | none |
| F-065 | (d) applies "unchanged" only to the pre-initiative items; the new tab's existence rests on BR-001 and VER-013, and its label, icon, place and address are left to design (Gate 4); VER-005 no longer checks them | none |

## Rework of review 016
| Finding | What changed | Still open |
| --- | --- | --- |
| F-066 | CON-001 (f) now applies to every signed-in page that shows the shared bar and menu, for every role, at 320 and 768 pixels, including pages opened from menu pages such as record details and forms. VER-005 checks a named sample: each role's pre-initiative menu destinations, the authenticator-code page, and at least one non-menu page per role ending in a form with a button at the bottom, including the last control with the page scrolled to the bottom (it must not sit under the fixed bottom menu, SRC-052). The sample's limit is stated: other pages are covered by the rule but not checked | none |
| F-067 | New SRC-050 register row matching its record (medium). CON-001 now rests "0fcc222 already holds this initiative's build work" on SRC-053 (the Learn items, from the lead's git diff) and labels "TASK-001 to TASK-008" as the lead's report in SRC-050's Location; the F-063 row's wording is left as written | none |

## Open items
| Question | Class | Blocks | What stays unknown until answered |
| --- | --- | --- | --- |
| Q-050 recording people's agreement | non-blocking (data-owner) | FR-015 | How agreement is recorded; the answer must stay within CON-004 |
| Q-051 privacy handling | non-blocking (data-owner) | BR-002, FR-014 | Whether the platform's rights-request and breach-register procedures also cover the blog and academy pages and their 7-day logs (expected simpler under option b) |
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
1. komy signs in to the platform's back office with its existing sign-in
   (a code sent to komy's phone plus an authenticator code), unchanged
   (Q-042, Q-052; SRC-031, SRC-036). Through the new blog and
   academy part of the platform, komy writes a blog article or a written
   academy lesson, in English and Swahili. Pictures are small and
   compressed; they show recognisable people only if they agreed, and
   hidden location data is removed from photos automatically (Q-008, Q-010,
   Q-036, Q-047). For the academy, which is mainly training videos, komy
   uploads each video to YouTube and adds it; blog posts may also show
   YouTube videos (Q-022, Q-029). Videos are in English and in Swahili
   (Q-026).
2. komy checks it against the tip content rule (no medicine, vaccine
   product, dose or diagnosis; health problems referred to a registered vet
   or para-professional), against the general-advice-only limit (no building
   measurements or specifications, which stay in I-002; feed and water
   amounts per bird are allowed), against the supplier limit (products,
   brands, prices and other sites may be named and linked, never a
   supplier registered in the platform's group buying), and confirms that
   every recognisable person in a picture agreed (SRC-018, SRC-019, SRC-026,
   SRC-030, SRC-031).
3. komy approves it; only then does it become visible, and only once the
   platform has launched (Q-008, Q-030 option b).
4. The web academy shows komy's approved training videos and written
   lessons, and those of the platform's SMS tips that komy has separately
   approved for the web under the same checks (Q-031). The SMS tips'
   writing, approval, switch and sending stay as they are (CON-001).
5. After launch, any reader in Kenya opens the blog or academy pages of the
   platform, free, without signing in, and reads; a reader who is not
   signed in finds them through a "Learn" link in the public front page's
   section bar, and signed-in parties through the new menu tab (Q-053). Each page links to group buying
   (Q-011). A short privacy note says our own logs may keep readers'
   internet addresses for up to 7 days, states how long the hosting
   company keeps them in its own logs, or, if that is not known or has no
   limit, says plainly "Our hosting company may keep visitor addresses in its own logs; we do not control how long" (Q-061), and says the pages set no
   cookies for readers who are not signed in and that YouTube may set its
   own after a tap (Q-048, Q-058). The reader enters nothing; the pages
   store no reader address; our own technical logs delete addresses within
   7 days, while the hosting company's own logs keep them for the host's
   disclosed period (Q-032, Q-058); visits
   are counted anonymously, per page per day (Q-015). Outside links hide
   which page the reader came from (Q-035). Above each video a short note
   says that playing it connects to YouTube, which will see the reader's
   internet address and which page they are on; the video loads only after
   the reader taps play (Q-023, Q-025, Q-034, Q-048).
6. Until launch, test copies show made-up articles only (ADR-003, CON-004).
   The pages' content and counts are kept by the platform's existing
   backups and restore drill (Q-046, SRC-031, SRC-032). Before launch komy
   writes real articles and lessons on komy's own device (for example
   Google Docs or tablet notes) and enters them in the platform at launch,
   where they are approved as usual (Q-055, SRC-034). Launch is the day
   komy switches the real platform on for real farmers, after the launch
   preconditions are met; the pages go public that day (Q-057, SRC-035).
7. komy reads the visit counts to judge the target: 100 page visits a month
   across all blog and academy pages over the first 3 months after the
   pages go public, which is the platform's launch. A visit is one page
   opened by a real browser, not a search-engine robot, while komy is not
   signed in; every opening counts, reloads included; visits by other
   signed-in parties count, without recording who they are (Q-019, Q-033;
   SRC-024, SRC-029). If an item is wrong, komy withdraws or corrects it
   (Q-008; speed open in Q-018).

## Exceptions and manual fallbacks
| Situation | What happens | Manual fallback |
| --- | --- | --- |
| Reader has no smartphone or no data bundle | Cannot read web pages | As today: ask komy (Q-017); SMS group buying is unchanged |
| Reader wants to ask a question or comment | No form exists: no details are entered (SRC-014) | Ask komy by the existing route (Q-017) |
| Article touches a sick bird, medicine or dose | The tip content rule applies (Q-008) | The article refers the reader to a registered vet or para-professional (SRC-006) |
| Reader wants house sizes, densities or building specifications | Not given: no building measurements; those stay in I-002 (Q-014, Q-021) | The farm planner, once I-002 delivers it |
| An SMS tip contains a building measurement or names a group-buying supplier | komy does not approve it for the web (Q-031); it can still go by SMS under its own rules | None needed; the SMS approval is untouched (CON-001) |
| A reused SMS tip ends with the SMS stop line ("To stop tips, reply TIPS OFF.") | The line makes no sense on a web page (SRC-020) | How tip text is shown on the web is a Gate 3 matter; the SMS text itself does not change (CON-001) |
| A supplier named in an article later joins group buying | The article now breaks the supplier limit (Q-016) | komy withdraws or edits the article (FR-006); how fast is open (Q-018) |
| A video names a group-buying supplier aloud | The automatic check reads text only (RISK-008) | komy watches each video before approval (FR-005) |
| An error is found in a published item | komy withdraws or corrects it (FR-006) | Until withdrawn, the wrong item stays visible; speed open (Q-018) |
| komy is unavailable or cannot sign in | Nothing new is published; published items stay as they are | The platform's existing back-office recovery: a lost authenticator or phone is reset from the host console (docs/runbooks/back-office-recovery.md, SRC-036) |
| Content wording trips an existing build check | If the wording is in code or a template of the new pages, the build fails; content kept as data is not scanned (SRC-009) | Reword; any change to the checks is outside this initiative (CON-001) |
| A page fails to load | Reader sees an error | Reader tries later or asks komy |
| The platform is not yet launched | No reader can see the pages; test copies show made-up articles only (Q-030 option b); komy practises the sign-in recovery guide once on a test copy (VER-017) | Readers keep asking komy as today (Q-017); komy writes real content on komy's own device and enters it at launch (Q-055); launch does not wait for the practice (Q-064); a missed or unfinished practice is a residual part of RISK-019, decided at the Gate 2 approval |
| A video is removed, made private or blocked on YouTube | The item shows no playable video | komy withdraws or replaces the item (FR-006) |
| YouTube is unreachable, or the reader cannot afford the video data | The video does not play; no video data is used unless the reader tapped play (Q-025) | Written lessons, SMS tips or the blog |
| YouTube shows other videos or adverts around or after komy's video | After the tap, the reader may see content that breaks the content rules (RISK-010) | None identified; outside komy's control (Q-024) |
| Reader follows the group-buying link, or opens the front page to use "Learn" | The front page's sign-in form sets one form-protection cookie (SRC-017) | Accepted via any route (Q-028, Q-059) |
| Reader taps play | The note has told the reader that YouTube will see their internet address and the page (Q-034, Q-048) | A reader who does not want that does not tap |
| Search engines or komy (signed out) open the pages | Robots are not counted; komy's signed-out visits and every reload are (Q-033) | None; RISK-005 |
| Our own technical logs keep reader addresses longer than 7 days | The Q-032 promise and the privacy note are broken (RISK-013) | komy, as platform operator, applies the platform-wide log settings (Q-054) |
| The hosting company keeps its own logs with reader addresses | Allowed; not a launch condition (Q-058) | The privacy note states the host's period (FR-014, VER-016); only if that period is unknown or unlimited, it says plainly "Our hosting company may keep visitor addresses in its own logs; we do not control how long" instead (Q-061) |
| The host's log period is unknown or unlimited at launch | The pages go public anyway (Q-061) | The privacy note carries Q-061's plain sentence (FR-014) |
| Sign-in codes stop arriving (SMS outage), so komy cannot sign in to publish or withdraw | A wrong item stays public until komy is back in (RISK-019) | The recovery runbook Q-060 points to covers a lost phone or authenticator, not SMS codes failing (SRC-036, SRC-037). komy waits for SMS to return, or does the host-console step alone from a step-by-step guide a Claude session writes before launch, sharing no server output (Q-062). The guide is an I-001 deliverable, practised once by komy on a test copy before launch (FR-017, VER-017); if komy gets stuck, publishing and withdrawal wait until the sign-in texts work again (Q-063) |
| The platform is restored after a fault | Blog and academy content, web approvals and visit counts come back with the rest of the platform (Q-046) | The platform's existing restore runbook (recovery point 1 hour, SRC-032) |
| A picture shows a recognisable person who has not agreed | komy does not publish it (Q-047) | komy crops or replaces the picture; location data is removed automatically either way |
| Visit counting fails for a day | That day's counts are missing | komy judges the target on the days counted |

## BR-001 - Anyone in Kenya can read the blog and web academy free, without signing in
Owning-gate: 2
Links: OUTCOME-001
Statement: From launch (the day komy switches the real platform on for real farmers, after the launch preconditions LP-1 to LP-11 are met, Q-057), every published blog article and web academy item can be read by anyone, free of charge, without signing in or registering. The blog and academy are new pages inside the platform, on one website (Q-030 option b, Q-052). Readers who are not signed in reach them through a "Learn" link in the public front page's existing section bar; every signed-in role reaches them through a new menu tab (Q-053). Until launch, the platform holds no real articles: test copies show made-up articles only, and komy writes real articles on komy's own device and enters them at launch (Q-055).
Source: SRC-001, SRC-014, SRC-031 (Q-012, Q-030 option b, Q-052), SRC-032, SRC-033 (Q-053), SRC-034 (Q-055), SRC-035 (Q-057)
Rationale: The sponsor scoped I-001 to free public pages for any farmer in Kenya, inside the platform komy already runs.
Owner: product-owner
Priority: must
Consequence-of-omission: Readers who are not registered group-buying farmers could not read the content, defeating the purpose.
Example: After launch, a person in Kisumu who has never used the platform opens an article on the platform and reads it without any sign-in step.
Acceptance-oracle: After launch, a visitor with no account and no session can open every published item and sees no sign-in prompt and no charge; the public front page's section bar shows a "Learn" link that opens the blog and academy; every signed-in role's menu shows the new tab; before launch, no real article is visible anywhere.
Assumptions: none
Dependencies: CON-001, CON-004; the platform's launch
Open-questions: none

## BR-002 - No reader details are entered or kept; visits are counted anonymously only
Owning-gate: 2
Links: OUTCOME-001
Statement: No reader enters any details. Blog and academy pages set no cookie for readers who are not signed in. Signed-in platform users keep their existing sign-in cookie, as on every platform page, and komy's back-office sign-in (Q-042) is komy's alone. YouTube may set its own cookies after a reader taps play (Q-023). Visitors who are not signed in receive no cookie from these pages; the front page's one form-protection cookie is accepted via any route, including "Learn" (Q-028, Q-059). The platform stores no reader address, and nothing that records who read what, for readers and signed-in parties alike; the only thing it keeps about reading is an anonymous count of visits per page per day. Technical logs: our own logs (application output, web server, proxy, firewall and anything else the platform controls) delete readers' addresses within 7 days, always; the hosting company's own logs are not a launch condition, and the privacy note states honestly how long the host keeps them (Q-058, Q-045). So the 7 days bind every log the platform controls; the hosting company's own logs may keep them for the host's own period, which the privacy note states; only if that period is unknown or unlimited does the note say plainly "Our hosting company may keep visitor addresses in its own logs; we do not control how long" (Q-061). The pages go public either way (Q-061). Outside links hide which page the reader came from. Pictures show recognisable people only if they agreed, and hidden location data is removed (Q-047, FR-015).
Source: SRC-014, SRC-017, SRC-018 (Q-015), SRC-023 (Q-023), SRC-026 (Q-032, Q-035), SRC-030 (Q-047, Q-048), SRC-031, SRC-035 (Q-059), SRC-037 (Q-045, Q-058); how the deletion is done is a Gate 3 matter
Rationale: The sponsor removed the customer-data trigger by excluding reader details; the data-owner allowed anonymous counts and short-lived technical logs.
Owner: data-owner
Priority: must
Consequence-of-omission: Reader data would become personal data under the existing privacy rules and would reopen the profile decision; or success could not be measured.
Example: A signed-in helper and an anonymous reader each read the same article; afterwards the platform holds that page's count for the day, higher by two, and no record of which party read it; 8 days later no log holds the anonymous reader's address.
Acceptance-oracle: After scripted visits: the only new data about reading is per-page per-day counts, with no party or account attached; no blog or academy response to a visitor who is not signed in set a cookie; no stored data holds a visitor's address; none of our own logs holds a visitor's address 7 days after the visit; the hosting company's own logs keep it no longer than the period the privacy note states (where it is not known, the note carries Q-061's plain statement instead); before a reader taps play, no request goes to YouTube; following an outside link sends no referring page.
Assumptions: none
Dependencies: CON-006
Open-questions: Q-051

## BR-003 - Only content komy has approved is public
Owning-gate: 2
Links: OUTCOME-001
Statement: komy writes and approves every blog article and academy lesson; an item becomes public only after komy approves it. komy does this through the platform's existing back-office sign-in, unchanged: a code sent to komy's phone plus an authenticator code (SRC-036); no one else holds this access (Q-042, Q-052).
Source: SRC-006, SRC-007, SRC-018 (Q-008), SRC-030 (Q-042), SRC-031
Rationale: Public advice to farmers carries the platform's name; the SMS tips already require komy's approval behind the same sign-in.
Owner: product-owner
Priority: must
Consequence-of-omission: Unchecked or draft content could reach the public.
Example: Given an article saved but not approved, when a reader opens the blog, then that article does not appear.
Acceptance-oracle: An item komy has not approved never appears on a public page; writing, approving and withdrawing are possible only for komy's account after the phone code and the authenticator code, and any other role is refused.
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
Statement: The web academy is mainly educational training videos that komy uploads to YouTube, and also holds written lessons and those of the platform's SMS tips that komy has separately approved for the web. Approving or withdrawing a tip for the web does not change its SMS approval, and the SMS tips' writing, approval, switch and sending stay unchanged.
Source: SRC-006, SRC-013, SRC-018 (Q-008), SRC-021 (Q-022), SRC-026 (Q-031), SRC-031
Rationale: komy chose videos as the main way to teach and reuses tips from the same platform, but only after checking each one for the web.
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
Source: SRC-009, SRC-018 (Q-016), SRC-026 (Q-035), SRC-031
Rationale: komy allowed commercial mentions and outside links except group-buying suppliers; the platform's no-fee rule binds everything.
Owner: product-owner
Priority: must
Consequence-of-omission: An article could favour one group-buying supplier over others or contradict the no-fee promise.
Example: An article may say "a 50 kg bag of layers mash from brand X costs about KES 3,000 in some shops" and link to brand X's website; it may not name a supplier that takes part in group buying.
Acceptance-oracle: No published item names a supplier registered in the platform's group buying at the time of approval (by komy's watching, for what a video says aloud), and no item states a komy fee, charge or subscription.
Assumptions: none
Dependencies: CON-002, FR-016
Open-questions: Q-037

## FR-001 - Public blog pages
Owning-gate: 2
Links: BR-001
Verification: VER-001
Statement: The platform shows, under its new blog and academy tab, a public list of published blog articles and a page for each article, open without sign-in from launch (Q-057); on test copies, with made-up articles.
Source: SRC-001, SRC-014, SRC-031 (Q-030 option b, Q-052)
Rationale: Delivers the blog part of the scope, inside the platform.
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
Statement: The platform shows, under its new blog and academy tab, public web academy pages listing approved training videos, written lessons and web-approved SMS tips, with a page for each, open without sign-in from launch (Q-057); on test copies, with made-up items; how items are grouped or ordered is open (Q-017).
Source: SRC-001, SRC-014, SRC-018 (Q-008), SRC-021 (Q-022), SRC-031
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
Statement: Blog and academy pages offer no form, comment box, sign-up or contact field; their responses to visitors who are not signed in set no cookie (signed-in platform users keep their existing sign-in cookie, as on every platform page); the platform stores no reader address or other identifying value; video pages contact YouTube only after the reader taps play.
Source: SRC-014, SRC-017, SRC-018 (Q-015), SRC-023 (Q-023)
Rationale: Implements "no farmer details entered or kept" as komy defined it. The platform can set three kinds of cookie today (SRC-017); how the new pages avoid them is a Gate 3 matter.
Owner: data-owner
Priority: must
Consequence-of-omission: Reader details could be entered or kept.
Example: Given any blog or academy page, when a visitor with no session opens it, then the response sets no cookie and the page contains no input field.
Acceptance-oracle: Inspection of every public blog and academy page finds zero input fields; responses to a visitor who is not signed in carry zero cookies of any kind, including the session, form-protection and messages cookies the platform can set today (SRC-017); after scripted visits, no stored value contains the visitor's address; a video page makes no request to YouTube until play is tapped.
Assumptions: none
Dependencies: none
Open-questions: none

## FR-004 - Unapproved content is never public
Owning-gate: 2
Links: BR-003
Verification: VER-003
Statement: An item komy has not approved, or whose approval was cleared, never appears on a public page, and before launch no real item exists or appears (real articles are entered only at launch, Q-055), while test copies show made-up published items for testing; editing an approved item clears its approval until komy approves again, as SMS tips already do.
Source: SRC-006, SRC-018 (Q-008), SRC-034 (Q-055), SRC-035 (Q-057), SRC-042 (Q-065)
Rationale: Keeps drafts and unchecked edits away from readers; reused tips already behave this way. For blog articles and new lessons this mirrors the tips and was confirmed by komy (Q-065).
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
Statement: When komy approves a blog article, written lesson, training video, or an SMS tip for the web, the tip content rule, the no-building-measurements limit and the no-group-buying-supplier limit are shown in full, together with the platform's current list of group-buying suppliers (FR-016), and komy confirms they were applied, that every video was watched for them, and that every recognisable person in a picture agreed (four confirmations).
Source: SRC-006, SRC-018 (Q-008, Q-016), SRC-019 (Q-014), SRC-026 (Q-021, Q-031), SRC-030 (Q-047), SRC-031
Rationale: The SMS tips already show the tip rule in full at approval and record komy's confirmation. This is the proposed treatment of RISK-001 and RISK-002, so its proposed priority matches theirs.
Owner: product-owner
Priority: must
Consequence-of-omission: komy could forget a rule; nothing would show it was applied; RISK-001 and RISK-002 would have no treatment.
Example: Before approving an article with a photo of a farmer, komy sees the rules and the supplier list and ticks the four confirmations; without them, approval does not complete.
Acceptance-oracle: No approval of an article, lesson, video or tip-for-the-web can complete without the four confirmations (content rule, no building measurements, no group-buying supplier including in what a video says, consent of recognisable people), and the confirmations are recorded with the approval.
Assumptions: none
Dependencies: none
Open-questions: none

## FR-006 - komy withdraws a published item
Owning-gate: 2
Links: BR-003
Verification: VER-003
Statement: komy can take a published blog article, lesson or video off the public pages at once, and can withdraw a tip's web approval without changing its SMS approval; this needs komy's back-office sign-in (Q-042, Q-052); how fast wrong content must be corrected is open (Q-018).
Source: SRC-018 (Q-008), SRC-026 (Q-031); speed open in Q-018; priority must: komy's "removing a must" meant FR-006 is a must-have, SRC-042 (Q-065), SRC-043 (Q-067)
Rationale: A wrong item, one naming a supplier who has since joined group buying, or a video no longer available on YouTube needs a way off the public pages.
Owner: product-owner
Priority: must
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
Statement: komy approves one of the platform's SMS tips for the web separately from its SMS approval; the web academy shows the English and Swahili text of web-approved tips only, without changing how tips are written, approved, switched or sent; how the SMS stop line is treated on the web is a Gate 3 matter.
Source: SRC-006, SRC-013, SRC-018 (Q-008), SRC-020, SRC-026 (Q-031), SRC-031
Rationale: Implements the reuse choice inside one platform while keeping the SMS tips area unchanged.
Owner: product-owner
Priority: must
Consequence-of-omission: Tips would have to be written twice, unchecked tips could reach the web, or the SMS area could change.
Example: Given the SMS tips switch is off and one tip is approved for the web, when a visitor opens the academy after launch, then the tip is shown on the web and no SMS is sent.
Acceptance-oracle: Web-approved tips appear in the web academy whatever the SMS tips switch says, and no other tip appears; the SMS tips tests at the base SHA still pass unchanged.
Assumptions: none
Dependencies: CON-001
Open-questions: none

## FR-009 - Each page links to group buying
Owning-gate: 2
Links: BR-001
Verification: VER-013
Statement: Each blog and academy page shows a link that opens the platform's public front page. The wording follows launch day, not the copy: before launch day every copy, test copies included, shows "Group buying coming soon" (Q-020, Q-049); from launch day every copy, test copies included, shows "Join group buying" (Q-056). The Swahili of "Join group buying" is "Jiunge na ununuzi wa pamoja" (Q-066); the Swahili of "Group buying coming soon", which only test copies show before launch, is "Ununuzi wa pamoja unakuja hivi karibuni" (Q-067). The link passes on nothing about the reader; the front page's one form-protection cookie is accepted (Q-028, Q-059).
Source: SRC-018 (Q-011), SRC-031 (Q-030 option b), SRC-033 (Q-028), SRC-034 (Q-020, Q-049), SRC-035 (Q-056, Q-059), SRC-042 (Q-066), SRC-043 (Q-067)
Rationale: komy wants readers to find group buying, which is part of the same website, with wording that is true on the day readers see it.
Owner: product-owner
Priority: should
Consequence-of-omission: Readers would not learn about group buying from the pages.
Example: Given any article page on launch day, when a reader taps "Join group buying", then the platform's public front page opens.
Acceptance-oracle: Before launch day every copy shows "Group buying coming soon"; from launch day every copy shows "Join group buying"; in Swahili, "Jiunge na ununuzi wa pamoja" from launch day, and "Ununuzi wa pamoja unakuja hivi karibuni" before it; the link opens the public front page and carries no reader-identifying value.
Assumptions: none
Dependencies: CON-001
Open-questions: none

## FR-010 - Anonymous visit count per page per day
Owning-gate: 2
Links: BR-002
Verification: VER-011
Statement: The platform counts visits to each blog and academy page per day, anonymously. A visit is one page opened by a real browser, not a search-engine robot, while komy is not signed in; every opening counts, reloads included; visits by other signed-in parties count without recording who they are. komy can see the counts per page per day and the total across all pages per month in the back office.
Source: SRC-018 (Q-007, Q-015), SRC-021, SRC-024 (Q-019), SRC-029 (Q-033), SRC-031
Rationale: Lets komy judge the success target without keeping reader details; with no reload rule, nothing has to recognise a returning browser (review 002, F-015).
Owner: data-owner
Priority: must
Consequence-of-omission: Success could not be shown.
Example: Given a browser opens article A, reloads it 1 minute later, and a search-engine robot opens it too, when komy opens the counts, then article A shows 2 visits for that day.
Acceptance-oracle: Scripted visits produce exactly matching per-page per-day counts and month totals; every opening by a browser counts, reloads included, including visits by signed-in helpers; visits while signed in as komy and requests from search-engine robots add nothing; nothing else is stored about the visits, and no event or access log entry names the visitor. Counts survive a restore (NFR-005).
Assumptions: none
Dependencies: FR-003
Open-questions: none

## FR-011 - komy adds a YouTube training video to the academy or a blog post
Owning-gate: 2
Links: BR-005
Verification: VER-014
Statement: komy adds a training video that komy has uploaded to YouTube to the academy or to a blog post, with a title, description and language, and approves it under FR-005, after watching it, before it is public; on the page, the YouTube player appears and the video loads only after the reader taps play, and nothing goes to YouTube before that tap; no video length limit applies.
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
Statement: Blog and academy content may link to outside websites; when a reader follows one, the outside site is not told which blog or academy page the reader came from.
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
Statement: The blog and academy pages show a short privacy note, in English and Swahili. It always says: that readers' internet addresses may be kept for up to 7 days in our own logs; that the pages set no cookies for readers who are not signed in; and that YouTube may set its own cookies once a reader taps play on a video. On the hosting company's own logs it states honestly how long the host keeps them (Q-058); only if that period is not known or has no limit, it says plainly "Our hosting company may keep visitor addresses in its own logs; we do not control how long" instead (Q-061). The pages go public whatever the host's period is (Q-061).
Source: SRC-030 (Q-048), SRC-023 (Q-023), SRC-031, SRC-037 (Q-058)
Rationale: Readers are told the trace their visit leaves; Q-048's "no cookies are used" is stated precisely (no cookies from the pages for readers who are not signed in; signed-in platform users keep their existing sign-in cookie; YouTube may set its own after a tap), without changing the decision.
Owner: data-owner
Priority: must
Consequence-of-omission: Readers would not know their address is kept briefly.
Example: The note reads, for example, "These pages set no cookies for readers. Our own technical logs may keep your internet address for up to 7 days; our hosting company keeps its own logs for [period found by VER-016]. If you tap play on a video, YouTube may set its own cookies." Final wording is komy's at approval.
Acceptance-oracle: The note can be reached from every blog and academy page, in both languages, and states the 7-day limit for our own logs and the hosting company's real period found by VER-016 (or, where none is known or it has no limit, Q-061's plain statement), that the pages set no cookies for readers who are not signed in, and that YouTube may set its own after a tap.
Assumptions: none
Dependencies: none
Open-questions: Q-051

## FR-015 - Pictures: people only with agreement; location data removed
Owning-gate: 2
Links: BR-002
Verification: VER-002
Statement: A picture may show a recognisable person only if that person has agreed; komy confirms this at approval (FR-005). The platform removes hidden location data from every uploaded photo automatically, before it is published.
Source: SRC-030 (Q-047)
Rationale: Keeps faces and farm locations out of public content without the person's say.
Owner: data-owner
Priority: must
Consequence-of-omission: A person's face or the exact place of a farm could be published.
Example: Given komy uploads a photo taken on the tablet with its location recorded, when the photo is published, then the published file carries no location data.
Acceptance-oracle: No published picture file carries location data; approval of an item with pictures cannot complete without komy's consent confirmation; how agreement is recorded is open (Q-050), and the answer must stay within CON-004.
Assumptions: none
Dependencies: FR-005
Open-questions: Q-050

## FR-016 - Supplier check uses the platform's group-buying suppliers
Owning-gate: 2
Links: BR-006
Verification: VER-012
Statement: At approval, the supplier check uses the platform's own records of suppliers registered in group buying (real in production, made-up on test copies); komy watches each video for supplier names, because what a video says aloud cannot be checked from text.
Source: SRC-031 (Q-030 option b), SRC-030 (Q-044)
Rationale: Inside the platform, the real supplier list already exists; a separate list (Q-044) is no longer needed.
Owner: product-owner
Priority: must
Consequence-of-omission: The supplier check would rest on komy's memory.
Example: Given "Supplier Y" is registered in group buying, when komy approves an article naming Supplier Y, then the check flags it and approval does not complete.
Acceptance-oracle: An article, lesson or tip whose text names a registered group-buying supplier cannot be approved; a video cannot be approved without komy's confirmation that it was watched for supplier names.
Assumptions: none
Dependencies: FR-005
Open-questions: none

## FR-017 - Sign-in recovery guide for an SMS outage
Owning-gate: 2
Links: BR-003
Verification: VER-017
Statement: I-001 delivers a step-by-step guide, written by a Claude session before launch, for the host-console step that lets komy sign in when sign-in texts stop arriving. komy follows it alone; nothing from the real server is shown to a Claude session, and if stuck komy describes the problem in komy's own words, never pasting server output. If komy gets stuck, publishing and withdrawal simply wait until the sign-in texts work again.
Source: SRC-036, SRC-037, SRC-039 (Q-062), SRC-040 (Q-063), SRC-041 (Q-064), SRC-049 (Q-081)
Rationale: The existing recovery runbook does not cover an SMS outage, and komy must be able to withdraw a wrong item without outside help seeing server data. It is the proposed treatment of RISK-019 and part of RISK-006's, so its proposed priority follows theirs, as FR-005's does (review 008, F-050).
Owner: product-owner
Priority: must
Consequence-of-omission: During an SMS outage a wrong or harmful item would stay public until the texts return.
Example: Given sign-in texts are not arriving, when komy follows the guide on a device of komy's choice, then komy can sign in to the back office and withdraw an item.
Acceptance-oracle: The guide exists before launch and asks for no server output to be shared; a record shows whether komy practised it once alone on a test copy, on any device (Q-081, SRC-049), and whether komy finished (VER-017).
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
Verification-method: measurement of transferred bytes per page on a test copy with made-up articles

## NFR-004 - Video costs the reader no data until they choose to play it
Owning-gate: 2
Links: FR-011
Verification: VER-006
Quality: performance (data cost)
Source: SRC-005, SRC-021 (Q-022), SRC-023 (Q-025), SRC-042 (Q-065)
Owner: product-owner
Priority: should
Scenario: A reader on phone data (source) opens a video page and does not tap play (stimulus) on a phone with an empty cache (environment) on the academy video page (artifact); the page shows the title, description and a way to play (response).
Measure: 0 bytes transferred from YouTube before the reader taps play (Q-023, Q-025); no video length limit (Q-025)
Verification-method: measurement of transferred bytes on a video page with no tap, on a test copy with made-up articles

## NFR-005 - Content and counts are kept by the platform's backups
Owning-gate: 2
Links: BR-001, FR-010
Verification: VER-015
Quality: recoverability
Source: SRC-030 (Q-046), SRC-031, SRC-032
Owner: product-owner
Priority: must
Scenario: The platform (source) is restored after a fault (stimulus) under its existing backup and restore runbook (environment), covering blog articles, lessons, pictures, web approvals of tips and visit counts with the rest of the platform's data (artifact); the pages come back with them (response).
Measure: after a restore, 100% of blog and academy items, web approvals and counts present at the restore point are back; the restore point is within the platform's existing 1-hour recovery point, which meets komy's weekly-backup answer; 0 reader addresses kept in any backup for more than 7 days (Q-032)
Verification-method: the platform's existing restore drill, extended to include the new content and counts

## NFR-002 - Publishing works in a normal web browser, on any device
Owning-gate: 2
Links: FR-004, FR-005, FR-006
Verification: VER-007
Quality: usability
Source: SRC-048, SRC-049 (Q-082, Q-083, Q-084), SRC-051 (pages fit phones and tablets), SRC-012, SRC-018 (Q-008), SRC-026 (Q-036), SRC-030 (Q-047), SRC-031
Owner: product-owner
Priority: should
Scenario: komy (source) signs in to the back office with the phone code and authenticator code, writes an item with a picture, adds a video, approves a tip for the web, approves and withdraws an item, and reads the visit counts (stimulus) in a normal web browser, whether on a phone, a tablet or a computer, with no particular device named (environment) in the platform's back office (artifact); each step completes (response). There is no device-specific promise and no hand test on each device (SRC-048).
Measure: 100% of sign-in, writing, picture-adding, video-adding, tip web-approval, approval, withdrawal and count-reading steps complete in an automated run in a standard web browser at each of three screen widths: 320 pixels (small phone), 768 pixels (tablet) and 1280 pixels (normal computer) (Q-084, SRC-049); a step counts as complete only if every control it uses is visible and lies within the screen width and every page it opens fits the screen with no sideways scrolling (scrolling down is allowed), following the options komy picked: pages "fit phones and tablets" (scope choice) and "so nothing needs sideways swiping" (Q-086); both texts were written by the lead (SRC-051); 0 steps need an app, a plug-in, an installation or a particular device; 0 hand runs on a particular device are needed to pass
Verification-method: automated browser test of every listed step against a test copy with made-up articles; no manual check on a particular device

## NFR-003 - Nothing identifying leaves a lasting trace
Owning-gate: 2
Links: FR-003, FR-010
Verification: VER-002
Quality: privacy
Source: SRC-018 (Q-015), SRC-026 (Q-032), SRC-029, SRC-031, SRC-037 (Q-058)
Owner: data-owner
Priority: must
Scenario: 100 scripted visits from 10 different made-up addresses (source), some not signed in and some signed in as made-up helpers, read blog and academy pages (stimulus) on a test copy holding made-up articles (environment) across the platform, its stored data, its own output, web-server and proxy logs, firewall and other host logs, and the hosting provider's logs (artifact); the pages are served and counted (response).
Measure: 0 cookies of any kind set on any blog or academy response to a visitor who is not signed in (signed-in visitors keep only their existing sign-in cookie; cookies YouTube sets after a tap are outside this count); 0 stored records linking a signed-in party to a page read; 0 occurrences of any of the 10 addresses in site data; 0 occurrences in any of our own logs 7 days after the run, including addresses of visitors a firewall blocked; the hosting company's own logs are outside this count, their period being the one the privacy note states (Q-058); 0 requests to YouTube before play is tapped; stored counts equal to the browser openings under the FR-010 definition (100 if none is by a robot or while signed in as komy)
Verification-method: automated test plus inspection of stored data on the day of the run and of logs on day 8

## CON-001 - Existing behaviour, pages, texts, rules, switches and tests do not change, except the new tab and pages and the small-screen top bar
Owning-gate: 2
Links: BR-001, BR-005
Verification: VER-005
Statement: The existing platform's behaviour, pages, SMS texts, rules, switches and tests do not change. The allowed exceptions are: a new menu tab plus new blog and academy pages inside the platform (Q-052); a "Learn" link in the public front page's existing section bar (Q-053); a platform-wide change to log settings so that reader addresses are kept 7 days or less (Q-054); and the layout of the shared signed-in top bar and main menu, so that signed-in pages fit phones and tablets (komy's choice "Change the rule properly", 2026-12-04, SRC-051). That last exception is bounded, and every "as today", "unchanged" and "no worse" in it compares with one starting point: the platform before this initiative, base SHA caa931d8 of the repository named in the brief (github solaeg-art/kenya-poultry; the execution folder /home/user/nakuru-poultry-platform is a clone of it, SRC-053). The later MANIFEST Base-sha 0fcc222 already carries this initiative's own build work: it adds the new menu tab's "Learn" item to every role's menu (SRC-053, from the lead's git diff), and by the lead's report it holds the merged TASK-001 to TASK-008 (SRC-050 Location, not analysed there); so it is never the comparison point. (a) it covers only the layout of the bar shown at the top of every signed-in page for every role (komy, helper, supplier, pickup agrovet), with the main menu, the name chip and "Sign out", and where the main menu is shown; (b) it allows only what is needed so that the bar and menu themselves lie within the screen width, causing no sideways scrolling, on every signed-in page at NFR-002's phone and tablet widths, 320 and 768 pixels (Q-084, SRC-049). That whole pages fit is required only for komy's publishing steps (NFR-002); the rest of any existing page, for any role, is not changed by this exception and is not required to fit, but must be left no worse (guardrail (f)); komy's Q-085 answer describes the intended fix: the existing phone-style bottom menu on tablet-sized screens as well, and a tighter phone top bar so "Sign out" fits (SRC-051); (c) computers keep today's top menu (SRC-051): at NFR-002's computer width, 1280 pixels, the top bar and main menu look and work as at caa931d8, with only the new menu tab added; where between the tablet and computer widths the layout changes over is not set here; (d) for each role, at every width, the menu that shows (top tabs or bottom menu) keeps every item that role had before this initiative, in the same order relative to each other, each with the same visible text label (the words shown on screen), icon and destination as at caa931d8 (SRC-053, SRC-052): komy: Back office (/komy/), Farmers (/komy/farmers/), Orders (/komy/orders/), Requests (/komy/requests/), Report (/komy/report/); helper: Home (/), Farmers (/farmers/), Orders (/orders/), Problems (/problems/), Support (/support/); supplier: Home (/), Orders (/orders/), Prices (/prices/), Problems (/problems/); pickup agrovet: Home (/), Deliveries (/orders/); and no other item is added except the new menu tab. The new menu tab is the only I-001 item (the "Learn" item added to each role's menu after caa931d8, SRC-053); that it exists for every role is required by BR-001 and VER-013, and its label, icon, place in the menu and address are left to design (Gate 4), not fixed by this bound. At caa931d8 the top tabs and the phone bottom menu are built from one list per role, and the bottom menu shows each label as visible text under its icon (SRC-052, SRC-053), so Q-085's fix keeps every pre-initiative item and label. The current page stays marked in the menu; the name chip and "Sign out" stay in the top bar on every signed-in page and work as at caa931d8; no text or behaviour of any page changes; (e) the public front page and the sign-in pages shown before the phone code is accepted are not covered (the authenticator-code page /komy/otp/, which already shows the signed-in top bar and menu, is covered: SRC-052; the shared base layout and styles did not change between caa931d8 and 0fcc222, SRC-053; the T-008 diagnostic run on a test copy found the bar there) (the front page's "Learn" link exception above is unchanged), and the exception allows no change to any existing test; (f) no-worse guardrail: at 320 and 768 pixels, for each role (komy, helper, supplier, pickup agrovet), on every signed-in page that shows the shared bar and menu (menu destinations, pages opened from them such as record details and forms, and the authenticator-code page), the changed bar and menu lie within the screen width, never cover a control of the page (every control can be scrolled into view without the bar or menu over it), and the page has no sideways scrolling except any that its own content, outside the bar and menu, already causes on the same page at the same width at caa931d8 (some page bodies were already wider than 320 pixels there, for example komy's orders page, SRC-053). Every test and build check that passes at base SHA caa931d8 still passes unchanged, unless the final packet explicitly allows a test change. Shared settings may otherwise change only as far as the new pages need, without changing existing behaviour.
Source: SRC-001, SRC-012, SRC-031 (Q-052), SRC-033 (Q-053, Q-054), SRC-051 (top bar and menu exception; Q-085), SRC-049 (Q-084 widths), SRC-052 (menu items, labels, the fixed bottom menu and the authenticator-code page), SRC-053 (pre-initiative menus and bar widths at caa931d8; 0fcc222 adds the Learn items), SRC-050 (lead's report that 0fcc222 holds TASK-001 to TASK-008), SRC-054 (Q-087, komy's read-back confirmation)
Owner: product-owner
Rationale: The request is an add-on inside the platform; the existing platform serves real parties under recorded decisions. GOAL-001 uses the same wording. The top bar and menu exception exists because the automated VER-007 run (building team T-008, 2026-12-04) found the shared signed-in top bar wider than the screen on every signed-in back-office page at 768 pixels (to 1037 pixels) and at 320 pixels ("Sign out" to 356 pixels). The lead's measurement at caa931d8, before any I-001 change (SRC-053, medium), shows the overflow already existed: at 320 pixels the bar ran past the screen for all four roles (komy 356, helper 362, supplier 373, pickup 364), and at 768 pixels for komy (942), helper (959) and supplier (844), with pickup exactly at 768; at 1280 pixels no role overflowed. The new menu tab made it worse for komy at 768 pixels (942 to 1037) and did not change komy's 320-pixel figure; its effect for helper, supplier and pickup at 0fcc222 is not measured (SRC-053), and pickup, at exactly 768 before, may now overflow at that width. What komy was told when choosing (the top menu does not fit on phone and tablet screens, works on a computer, and has too many items for spacing tweaks alone, SRC-051) holds at caa931d8 without the new tab. The lead then read these measured facts back to komy (question, lead-written: "before this project the top bar already didn't fit on phones (all users) or on tablets (you, helpers and suppliers). The Learn tab made your tablet bar wider (942 to 1037 pixels). With that known, do you still want the rule change ...?"), and komy picked "Yes, keep the rule change (Recommended)" (Q-087, SRC-054); the read-back did not mention that the new tab's effect for helper, supplier and pickup is unmeasured (SRC-054); NFR-002 cannot be met at those widths while the bar stays as it is (readiness-014 F-024), and komy chose to change this rule rather than record the fix as within scope or drop it (SRC-051).

## CON-002 - Free, with no money path or messaging-app integration
Owning-gate: 2
Links: BR-006
Verification: VER-005
Statement: No fee, charge or subscription for readers or anyone; no payment, SMS-provider, credit-bureau or messaging-app integration; the existing no-fee and no-money-path build checks stay in force and, because the pages are inside the platform, also scan the new pages' code and templates. Naming a brand or site in content (Q-016) is not an integration; YouTube videos are allowed on academy and blog pages, tap to load, and are not a banned integration (Q-024, Q-029).
Source: SRC-001, SRC-009, SRC-012, SRC-018, SRC-024, SRC-026 (Q-029), SRC-031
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

## CON-004 - Made-up data only on test copies; the personal data the pages may involve is named
Owning-gate: 2
Links: BR-002, BR-001
Verification: VER-002
Statement: The platform's test copies hold made-up data only, as before (ADR-003), and show made-up articles only until launch. In production, the blog and academy pages may involve only this personal data: pictures of recognisable people who agreed (Q-047); readers' internet addresses in our own technical logs for at most 7 days, and in the hosting company's own logs for the period the privacy note states (Q-032, Q-058); komy's own existing account; and the names of suppliers registered in group buying, which the approval check reads from the platform's existing supplier records and shows to komy (FR-005, FR-016). Suppliers may be individual traders, so these names may be personal data; the pages publish none of them. They hold no reader details. The answer to Q-050 (how agreement is recorded) must stay within this list or be added to it by the data-owner.
Source: SRC-004, SRC-012, SRC-026 (Q-032), SRC-030 (Q-047), SRC-031 (Q-030 option b), SRC-032, SRC-037 (Q-058)
Owner: data-owner
Rationale: Names exactly what the decisions allow, so that the profile reasoning and Q-051 rest on an exact list (review 003, F-027).

## CON-005 - Videos are hosted on YouTube, uploaded by komy
Owning-gate: 2
Links: BR-005, FR-011
Verification: VER-014
Statement: Training videos are uploaded by komy and hosted on YouTube, not on the platform; YouTube videos are allowed on academy and blog pages, tap to load, and are not a banned integration.
Source: SRC-021 (Q-022), SRC-024 (Q-024), SRC-026 (Q-029)
Owner: product-owner
Rationale: komy's stated choice of video host.

## CON-006 - Our own logs keep reader addresses 7 days or less; the host's own logs are stated honestly
Owning-gate: 2
Links: BR-002
Verification: VER-002, VER-016
Statement: Every log the platform controls that could hold the internet address of a blog or academy reader (application output, web server, proxy, firewall settings and the like) deletes it within 7 days, always (Q-032, Q-058); a platform-wide change to log settings is allowed for this (Q-054). The hosting company's own logs (for example network, load-balancer or attack-protection logs) are not a launch condition; the privacy note (FR-014) states honestly how long the host keeps them (Q-058, Q-045). The production hosting company and its retention are `unknown`; the only record is "Kenya for production" in the lead's read-back (SRC-031). Only if that retention is not known or has no limit, the privacy note says plainly "Our hosting company may keep visitor addresses in its own logs; we do not control how long" instead. The pages go public either way (Q-061). No mechanism is chosen here.
Source: SRC-026 (Q-032), SRC-031, SRC-025, SRC-033 (Q-054), SRC-037 (Q-045, Q-058), SRC-038 (Q-061)
Owner: data-owner
Rationale: komy controls the platform's own logs but not the hosting company's; the promise to readers is exact for the first and honest for the second.

## RISK-001 - Housing guidance drifts into measurements
Owning-gate: 2
Links: BR-004
Verification: VER-004
Statement: An article could slip from general advice into dimensions, densities or specifications that someone builds from, reintroducing the safety trigger the split removed (SRC-014, SRC-019).
Likelihood: medium
Impact: high
Treatment: reduce (confirmed by komy, Q-065): the general-advice-only limit shown and confirmed at approval (FR-005); acceptance still to be recorded by the risk-owner with pex.sh risk accept
Acceptance-owner: risk-owner
Residual: yes

## RISK-002 - Health or medicine advice harms birds or farmers
Owning-gate: 2
Links: BR-004
Verification: VER-004
Statement: Despite the tip content rule, an article could name a medicine, vaccine product or dose, or read as a diagnosis, and harm birds or readers.
Likelihood: low
Impact: high
Treatment: reduce (confirmed by komy, Q-065): the tip rule shown and confirmed at approval (FR-005); acceptance still to be recorded by the risk-owner with pex.sh risk accept
Acceptance-owner: risk-owner
Residual: yes

## RISK-003 - Content wording trips the existing build checks
Owning-gate: 2
Links: BR-006
Verification: VER-005
Statement: Naming brands and sites is allowed (Q-016), but words such as "M-Pesa", "wallet" or "WhatsApp", or a fee word, written into the new pages' code or templates fail the existing no-fee and no-money-path checks, which scan the whole platform, blocking releases or tempting a change to the checks; content kept as data is not scanned (SRC-009).
Likelihood: medium
Impact: medium
Treatment: reduce (confirmed by komy, Q-065): where content lives is a Gate 3 matter; acceptance still to be recorded by the risk-owner with pex.sh risk accept
Acceptance-owner: risk-owner
Residual: yes

## RISK-004 - Reused tips read oddly on the web
Owning-gate: 2
Links: BR-005
Verification: VER-008
Statement: Tips are written for SMS (3 segments, ending with "To stop tips, reply TIPS OFF.") and may read oddly or confuse web readers (SRC-006, SRC-020).
Likelihood: high
Impact: low
Treatment: reduce (confirmed by komy, Q-065): Gate 3 decides how tip text shows on the web without changing the SMS text; acceptance still to be recorded by the risk-owner with pex.sh risk accept
Acceptance-owner: risk-owner
Residual: yes

## RISK-005 - Page visits overstate how many farmers are helped
Owning-gate: 2
Links: OUTCOME-001, FR-010
Verification: VER-011
Statement: The target is 100 page visits a month, not distinct readers. Search-engine robots are left out (Q-033), but every reload now counts (SRC-029), and so do a few readers opening many pages, automated clients that look like real browsers, and komy's own visits while signed out. With a target this small, it could be met without many farmers.
Likelihood: high
Impact: medium
Treatment: accept (confirmed by komy, Q-065): komy chose this definition (Q-019, Q-033); acceptance still to be recorded by the risk-owner with pex.sh risk accept
Acceptance-owner: risk-owner
Residual: yes

## RISK-006 - Wrong or outdated content stays public
Owning-gate: 2
Links: BR-003, FR-017
Verification: VER-003, VER-017
Statement: With komy writing, approving and watching everything alone (SRC-003, SRC-018), a wrong or outdated item (for example an old price) may stay public until komy notices; how fast is open (Q-018). If sign-in codes stop arriving, komy cannot withdraw it until SMS works again or a host-console step lets komy in; the recovery runbook Q-060 points to does not cover an SMS outage (SRC-036, SRC-037), and for that step, komy follows, alone, a step-by-step guide that a Claude session writes before launch; nothing from the real server is shown to a Claude session, and if stuck komy describes the problem in komy's own words, never pasting server output (Q-062 as replaced; data policy). The recovery guide is delivered and rehearsed before launch (FR-017, VER-017); if komy gets stuck, withdrawal waits until the sign-in texts work again (Q-063).
Likelihood: medium
Impact: medium
Treatment: reduce (confirmed by komy, Q-065): withdrawal (FR-006) and the Q-018 answer; acceptance still to be recorded by the risk-owner with pex.sh risk accept
Acceptance-owner: risk-owner
Residual: yes

## RISK-007 - Readers expect to join group buying directly
Owning-gate: 2
Links: FR-009
Verification: VER-013
Statement: Readers who follow the group-buying link reach the platform's front page, but joining group buying needs a helper to register them (SRC-004); "any farmer in Kenya" reading the blog may expect to sign up there.
Likelihood: medium
Impact: low
Treatment: accept (confirmed by komy, Q-065): existing group-buying rules unchanged (CON-001); acceptance still to be recorded by the risk-owner with pex.sh risk accept
Acceptance-owner: risk-owner
Residual: yes

## RISK-008 - A group-buying supplier is named in a video or after joining
Owning-gate: 2
Links: BR-006
Verification: VER-012
Statement: The automatic supplier check reads text only, so a video that names a group-buying supplier aloud depends on komy's watching (FR-016); and an article approved while it named a supplier outside group buying breaks the Q-016 limit once that supplier joins.
Likelihood: medium
Impact: medium
Treatment: reduce (confirmed by komy, Q-065): the platform's supplier records checked at approval (FR-016), komy's watching of videos (FR-005), and withdrawal or editing (FR-006) once a supplier joins; acceptance still to be recorded by the risk-owner with pex.sh risk accept
Acceptance-owner: risk-owner
Residual: yes

## RISK-009 - YouTube receives or keeps information about readers
Owning-gate: 2
Links: BR-002, FR-011
Verification: VER-014
Statement: After a reader taps play, YouTube receives the reader's device address and may set cookies or other storage; this is the first outside service the public pages load (SRC-022); a mistake in design could make the player load before the tap; and a reader who misses the FR-012 note may tap without knowing.
Likelihood: high
Impact: low
Treatment: reduce (confirmed by komy, Q-065): tap to load (Q-023) and the FR-012 note, checked by VER-014; what YouTube collects after the tap remains; acceptance still to be recorded by the risk-owner with pex.sh risk accept
Acceptance-owner: risk-owner
Residual: yes

## RISK-010 - YouTube shows content komy did not approve
Owning-gate: 2
Links: BR-004, BR-006
Verification: VER-014
Statement: Around or after komy's video, YouTube may show other videos or adverts that name medicines or doses, give building measurements or promote a group-buying supplier, which the content rules forbid for komy's own content.
Likelihood: medium
Impact: medium
Treatment: accept (confirmed by komy, Q-065): outside komy's control once YouTube is allowed (Q-024); acceptance still to be recorded by the risk-owner with pex.sh risk accept
Acceptance-owner: risk-owner
Residual: yes

## RISK-011 - Videos cost farmers too much phone data
Owning-gate: 2
Links: FR-011
Verification: VER-006
Statement: Videos are far larger than the 100 KB page budget (SRC-005) and have no length limit (Q-025); a farmer who taps play on phone data may pay more than expected, or be unable to watch.
Likelihood: medium
Impact: medium
Treatment: reduce (confirmed by komy, Q-065): tap to load (NFR-004), so no video data is used without a tap; acceptance still to be recorded by the risk-owner with pex.sh risk accept
Acceptance-owner: risk-owner
Residual: yes

## RISK-012 - A video stops being available on YouTube
Owning-gate: 2
Links: FR-011
Verification: VER-014
Statement: A video removed, made private or blocked on YouTube leaves an academy item with nothing to play until komy notices (Q-018).
Likelihood: medium
Impact: low
Treatment: reduce (confirmed by komy, Q-065): withdrawal or replacement (FR-006); acceptance still to be recorded by the risk-owner with pex.sh risk accept
Acceptance-owner: risk-owner
Residual: yes

## RISK-013 - Logs keep reader addresses longer than 7 days
Owning-gate: 2
Links: BR-002
Verification: VER-002
Statement: The platform's application output, web server, proxy, firewall and other host logs, and its hosting provider (Kenya for production), may record readers' internet addresses. For our own logs komy allows this only if they are deleted within 7 days (Q-032, Q-058). SRC-025 describes the platform's own deploy files for the hosted test copy: container output is kept until removal unless rotated; the settings say application logs are "kept 14 days by the host", though they hold internal ids only; firewall logging can record blocked visitors. The hosting company's own logs are not a launch condition; their real period is found before launch (VER-016) and stated in the privacy note (Q-058).
Likelihood: high
Impact: medium
Treatment: reduce (confirmed by komy, Q-065): 7-day deletion of our own logs with the platform-wide log settings Q-054 allows, checked in VER-002; for the hosting company's own logs, accept with honest disclosure in the privacy note (Q-058), checked in VER-016; acceptance still to be recorded by the risk-owner with pex.sh risk accept
Acceptance-owner: risk-owner
Residual: yes

## RISK-015 - Publishing access is taken over
Owning-gate: 2
Links: BR-003
Verification: VER-003
Statement: Whoever holds komy's back-office access can publish to the public under the platform's name. The pages reuse komy's existing back-office sign-in unchanged, a code sent to komy's phone plus an authenticator code (Q-042, Q-052, SRC-036), so this risk is the same as the existing back-office risk, now with a public effect.
Likelihood: low
Impact: high
Treatment: reduce (confirmed by komy, Q-065): the existing back-office sign-in and second factor, checked in VER-003; acceptance still to be recorded by the risk-owner with pex.sh risk accept
Acceptance-owner: risk-owner
Residual: yes

## RISK-016 - Content or visit counts are lost
Owning-gate: 2
Links: BR-001, FR-010
Verification: VER-015
Statement: The platform holds the only copies of komy's articles, lessons, pictures and web approvals, and the visit counts the 3-month target reading depends on; if the platform's backups or restore drill leave the new content out, a fault could lose them.
Likelihood: low
Impact: high
Treatment: reduce (confirmed by komy, Q-065): the platform's existing backups and restore drill, extended to the new content (NFR-005, VER-015); acceptance still to be recorded by the risk-owner with pex.sh risk accept
Acceptance-owner: risk-owner
Residual: yes

## RISK-017 - Pictures publish a person or a place
Owning-gate: 2
Links: BR-002
Verification: VER-002
Statement: A farm photo could show a recognisable farmer or helper, or carry the exact place it was taken inside the picture file, as tablet cameras commonly record, and publish personal data (review 002, F-022).
Likelihood: low
Impact: medium
Treatment: reduce (confirmed by komy, Q-065): agreement confirmed at approval and automatic removal of location data (Q-047, FR-015); acceptance still to be recorded by the risk-owner with pex.sh risk accept
Acceptance-owner: risk-owner
Residual: yes

## RISK-019 - An SMS outage blocks publishing and withdrawal
Owning-gate: 2
Links: BR-003, FR-006, FR-017
Verification: VER-003, VER-017
Statement: komy's back-office sign-in starts with a code sent by SMS (SRC-036). If codes stop arriving, the recovery runbook komy is pointed to (Q-060) covers only a lost phone or authenticator (SRC-037). So publishing, and withdrawing a wrong or harmful item, wait until SMS works again or need a technical host-console step that komy, working from a tablet, may not be able to do. For that step, komy follows, alone, a step-by-step guide that a Claude session writes before launch; nothing from the real server is shown to a Claude session, and if stuck komy describes the problem in komy's own words, never pasting server output (Q-062 as replaced; data policy). The guide is an I-001 deliverable (FR-017), practised once by komy alone on a test copy, on any device, before launch (VER-017; Q-081, SRC-049, replaced "on the tablet" from Q-063). If komy gets stuck, publishing and withdrawal simply wait until the sign-in texts work again (Q-063). Residual parts, for the risk-owner to decide now at the Gate 2 approval: (1) the once-only practice runs on a test copy and does not cover reaching the real production host's console, so that part is untested; (2) the practice may not be done, or not finished, by launch, and launch does not wait for it (Q-064). For both, komy's Q-064 answer proposes accepting this; the risk-owner decides at the Gate 2 approval (recorded with pex.sh risk accept), and if the risk-owner refuses, the requirement goes back for rework. No acceptance is deferred to launch. komy's Q-064 (a) said the missed practice would be recorded as a risk at launch; this record moves that decision to the Gate 2 approval, and komy confirmed the change after being told explicitly (Q-065, SRC-042).
Likelihood: medium
Impact: medium
Treatment: accept (confirmed by komy, Q-065): wait for SMS to return, or komy does the host-console step alone from the pre-written guide (Q-062, FR-017); the two residual parts above as komy's Q-064 answer proposes; acceptance still to be recorded by the risk-owner at the Gate 2 approval with pex.sh risk accept
Acceptance-owner: risk-owner
Residual: yes

## VER-001 - Public pages open without sign-in
Owning-gate: 2
Method: automated test: a client with no session requests the blog and academy lists and item pages; published items return, drafts do not, no sign-in redirect
Environment: test environment with made-up content
Evidence-owner: tester (building team)

## VER-002 - No reader input, no cookies, nothing identifying kept
Owning-gate: 2
Method: inspection of every public blog and academy page for input fields; automated test of the NFR-003 scenario (no session, form-protection, messages or other site cookie on any reader response, and the publishing sign-in cookie only after komy signs in; stored addresses; count totals); inspection on day 8, for the scripted addresses, of container output, web-server and proxy logs, the host's firewall and other host logs, and what the hosting provider keeps (by the provider's documentation or support answer where the logs cannot be read); automated test that outside links send no referring page (FR-013); check that the platform's test copies hold made-up data only and no blog or academy content; automated test that published picture files carry no location data (FR-015); check that the privacy note (FR-014) is reachable from every blog and academy page in both languages; check that no event or access log entry records who read a page; inspection that the platform's host meets CON-006, by its settings or documentation
Environment: test environment
Evidence-owner: tester (building team)

## VER-003 - Unapproved, edited and withdrawn items are not public
Owning-gate: 2
Method: automated test covering draft, approved, edited-after-approval and withdrawn items, and tips withdrawn from the web; test that writing, approving and withdrawing are possible only for komy's account after its second factor, and that every other role is refused; the sign-in recovery guide is checked by VER-017
Environment: test environment with made-up content
Evidence-owner: tester (building team)

## VER-004 - Content rules applied at approval
Owning-gate: 2
Method: automated test that approval needs all four confirmations (content rule, no building measurements, no group-buying supplier including in videos, consent of recognisable people); manual review by komy of the first published items, and of any SMS tips shown on the web, against the tip rule, the no-building-measurements limit and the supplier limit
Environment: test environment, then production after launch
Evidence-owner: tester (building team); product-owner for the manual review

## VER-005 - Existing platform unchanged and build checks pass
Owning-gate: 2
Method: automated: the full existing test suite and build checks from base SHA caa931d8 run unchanged and pass, with the no-fee and no-money-path checks also covering the new pages' code and templates; a comparison shows no change to existing tests, SMS texts, rules or switches, and no change to existing pages beyond the new menu tab, the front page's "Learn" link and the layout of the shared signed-in top bar and main menu allowed by CON-001 (checked in a standard web browser with one made-up account per role, komy, helper, supplier and pickup agrovet, at 320, 768 and 1280 pixels: at 1280 pixels the bar and menu are as at caa931d8 apart from the new menu tab; at every width the menu that shows lists exactly the CON-001 (d) items for that role, in that order, with the same visible text labels, icons and destinations, compared with that role's pre-initiative list at caa931d8 (SRC-053), with only the new menu tab added (its label, icon, place and address not checked here), and the name chip and "Sign out" are present and work; at 320 and 768 pixels the CON-001 (f) checks pass on a named sample, each page compared with the same page at the same width at caa931d8: every page the role's pre-initiative menu items link to, the authenticator-code page, and at least one page per role that its menu does not link to and that ends in a form with a button at the bottom (for example a record's edit or reply form), where the role has one (if a role has none, the record says so); on each sampled page the check includes the last control on the page with the page scrolled to the bottom, which must be fully visible and not under the bottom menu. Limit: CON-001 (f) applies to every signed-in page, but only this sample is checked; other pages are not checked), nor to shared settings beyond what the new pages need and the Q-054 log settings
Environment: continuous test run on the execution repository
Evidence-owner: tester (building team)

## VER-006 - Page weight measured
Owning-gate: 2
Method: measurement of first-load transferred bytes, with an empty cache, for the blog list, one article, the academy list, one written lesson and one video page without tapping play, including bytes from YouTube (expected 0), and an article with pictures; any page over 100 KB fails
Environment: test copy with made-up articles
Evidence-owner: tester (building team)

## VER-007 - Publishing steps pass in a normal web browser
Owning-gate: 2
Method: automated browser test, run at each of three screen widths, 320 pixels (small phone), 768 pixels (tablet) and 1280 pixels (normal computer) (Q-084, SRC-049): in a standard web browser, a made-up komy signs in with the phone code and authenticator code, writes an item with a picture, adds a made-up test video, approves a tip for the web, approves and withdraws an item, and reads the visit counts; every step must complete, a step being complete only if every control it uses is visible and within the screen width and every page it opens has no sideways scrolling (scrolling down allowed; NFR-002, SRC-051), and none may need an app, a plug-in, an installation or a particular device. No hand run on a particular device is part of this check (SRC-048). Rewritten 2026-12-04: it was a hand check by komy on a tablet; komy confirmed the automated check by the building team's tester, with no hand check by komy (Q-083, SRC-049)
Environment: test copy with made-up articles
Evidence-owner: tester (building team)

## VER-008 - SMS tips reuse and isolation
Owning-gate: 2
Method: automated test that web-approved tips, and no other tips, appear in the web academy with the SMS tips switch off and on, and that approving or withdrawing a tip for the web leaves its SMS approval unchanged; the existing SMS tips tests running unchanged; manual look by komy at how reused tips read on the web
Environment: test environment
Evidence-owner: tester (building team); product-owner for the manual look

## VER-009 - Scope boundary inspection
Owning-gate: 2
Method: inspection of the delivered pages and the packet: no farm-input form, plan, layout, drawing, dimension or building specification exists
Environment: test environment and the execution packet
Evidence-owner: reviewer (building team)

## VER-010 - Language check
Owning-gate: 2
Method: automated test that approval of a written item needs both English and Swahili texts and that every published written item shows in either language; every published video shows its language, and at least one English and one Swahili video are listed once videos are published
Environment: test environment
Evidence-owner: tester (building team)

## VER-011 - Visit counts and success target
Owning-gate: 2
Method: automated test that scripted visits produce matching per-page per-day counts and month totals, that every browser opening counts, reloads and signed-in helpers included, and that visits signed in as komy and search-engine robot requests are not counted; check that counts survive a restore (VER-015); after going public, komy reads each month's total across all pages against 100 visits for the first 3 months
Environment: test environment; then production for the first 3 months after the platform launches
Evidence-owner: tester (building team); sponsor for the target reading

## VER-012 - Content wording and supplier check
Owning-gate: 2
Method: automated test that an article, lesson or tip whose text names a supplier registered in the platform's group buying cannot be approved, and that no published item states a komy fee, charge or subscription (FR-016); check that video approval needs komy's watched-for-suppliers confirmation; any word-list check of content only if komy decides it (Q-037)
Environment: test environment, then production after launch
Evidence-owner: tester (building team) for the automated checks; product-owner (komy) for the recorded confirmation, at each video's approval, that the video was watched for supplier names

## VER-013 - Group-buying link and way-in check
Owning-gate: 2
Method: automated test that every public blog and academy page links to group buying and that the link carries no reader-identifying value; check that the public front page's section bar has a "Learn" link that a visitor who is not signed in can follow to the blog and academy, and that the menu of every signed-in role (komy, helper, supplier, and pickup, shown as "Pickup agrovet", SRC-036) shows the new tab; check the link wording: "Group buying coming soon" before launch day and "Join group buying" from launch day, on every copy, with "Ununuzi wa pamoja unakuja hivi karibuni" as the Swahili of "Group buying coming soon" (Q-067, SRC-043) and "Jiunge na ununuzi wa pamoja" as the Swahili of "Join group buying" (Q-066, SRC-042)
Environment: test environment
Evidence-owner: tester (building team); product-owner for the wording

## VER-014 - Video checks
Owning-gate: 2
Method: automated test that an added, unapproved video is not public and an approved one is; check that the FR-012 note shows above every video, in the page's language, before any tap; inspection that a video page makes no request to YouTube and sets no cookie or storage before play is tapped, and that the player loads after the tap; manual check by komy that each video plays and follows the content rules
Environment: test environment
Evidence-owner: tester (building team); product-owner for the manual check

## VER-015 - Restore drill includes the new content
Owning-gate: 2
Method: the platform's existing restore drill (made-up data), extended so that blog and academy items, pictures, web approvals of tips and visit counts are checked after the restore; check that no backup keeps a reader address beyond 7 days
Environment: the restore drill's throwaway databases with made-up data
Evidence-owner: tester (building team)

## VER-016 - The hosting company's real log period, found before launch
Owning-gate: 2
Method: before launch, inspection of the production hosting company's documentation or support answer for every log it keeps itself that could hold a reader's address (for example network, load-balancer and attack-protection logs), to find how long it keeps them; check that the privacy note (FR-014) states that period; check that our own logs are set to delete readers' addresses within 7 days. This is not a launch condition (Q-058). If the period cannot be found, or the host keeps such logs with no limit, the note says plainly "Our hosting company may keep visitor addresses in its own logs; we do not control how long" instead (Q-061); the pages go public either way
Environment: the production host, before launch
Evidence-owner: data-owner (komy), with the building team supplying the settings and documentation

## VER-017 - Recovery guide rehearsal
Owning-gate: 2
Method: manual drill before launch, done once (Q-063): komy, alone, on any device (Q-081, SRC-049; Q-063 said the tablet), follows the sign-in recovery guide on a test copy with made-up data, and the result (finished or stuck, and where) is recorded. The drill does not reach the real production host's console, which is not yet known (CON-006). Launch does not wait for the drill (Q-064). That the drill may be missed or unfinished by launch, and that the real-server part stays untested, are residual parts of RISK-019, decided by the risk-owner at the Gate 2 approval, not at launch
Environment: a test copy with made-up data, before launch
Evidence-owner: product-owner (komy)
