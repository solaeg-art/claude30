# Review - requirements pass 002

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: requirements
Pass: 002
Reviewer-role: independent-challenger
Fresh-context: yes
Candidate: baselines/requirements/v002
Candidate-hash: sha256:599aebd3bdbdc78c51e8437d9ceded7fb7a2ac43b599c41ce56022cbf5bde57d
Inputs: .discovery/I-001/baselines/requirements/v002/ (MANIFEST.md, artifacts/00-brief.md, 01-stakeholders.md, 02-requirements.md, artifacts/evidence/SRC-025, 026, 027, 028); .discovery/_toolkit/roles/independent-challenger.md; .discovery/_toolkit/templates/initiative/REVIEW.md; CLAUDE.md; .discovery/pex.config; reviews/requirements-001.md. The aggregate hash is the one given in the dispatch. The reviewer has no shell and could not recompute it; the per-file hashes are listed in the bundle MANIFEST.md. Drafts, the live initiative MANIFEST.md and author reasoning were not read. The dispatch contained no drafts or author reasoning.
Verdict: CHANGES_REQUESTED
Residual-risks: none

## Findings

### F-014 - [medium] Who can publish on the public test copy rests on test credentials that the requirements do not describe
- Where: 02-requirements.md BR-003 (Acceptance-oracle "only komy's account can approve or withdraw"), CON-004 ("sign-ins there stay made-up"), Exceptions row "komy wants to write or approve content on the public test copy", RISK-014; SRC-027 (test-phones "shows every stand-in SMS, sign-in codes included").
- Problem: before launch, komy writes and approves real public content on the Droplet test copy. Under CON-004, komy's sign-in there must be a made-up account. On that copy, SMS sign-in codes go to the stand-in and are shown on the test-phones page. The simple password is held by "komy and testers". So anyone holding the simple password and the test-phones password can get komy's sign-in code. Whether the second factor on komy's back office stops them is not stated. Neither is what that factor is on the test copy, or who the "testers" are.
- Why it matters: the copy is now the public website. BR-003 and VER-003 treat "komy's account" as komy alone. On this copy that account is a shared test identity, which can publish to the public under the platform's name. A Gate 3 designer would have to guess whether this is acceptable.
- Requested change: get the product-owner's and data-owner's decision on how komy signs in on the public test copy, within CON-004, and who besides komy may hold each password. State how BR-003's "only komy" holds on that copy, or record the limitation as a risk with its owner.

### F-015 - [medium] Not counting reloads conflicts with "no cookie, no stored address"
- Where: 02-requirements.md FR-010 (Statement, Acceptance-oracle), BR-002, FR-003, NFR-003; OUTCOME-001 Metric; 00-brief.md conflict 6.
- Problem: FR-010 must not count a reload by the same reader within a few minutes. To spot a reload, the platform has to recognise the same browser across two requests. The only usual ways to do that are a cookie, browser storage or the reader's address. BR-002 and FR-003 ban cookies and storing addresses, and BR-002 bans "anything that identifies a reader". No requirement says whether holding an address, or a value derived from it, in memory for the reload window counts as "storing" it. Nor does any say whether browser-side storage that never reaches the server is allowed. Today's pages also have no script (SRC-022).
- Why it matters: two "must" rules may not both be met as written. Whoever builds it will settle a data-owner question (what may be held briefly, and where) by default.
- Requested change: get the data-owner's answer on what, if anything, may be held for the reload window and where. Alternatively, drop or loosen the reload rule. Then align FR-010, BR-002, FR-003 and NFR-003's measure.

### F-016 - [medium] The "Droplet test copy" is not shown to be the hosted-staging copy the evidence describes
- Where: 01-stakeholders.md Glossary rows "Droplet test copy" and "Test copy (hosted staging)"; 00-brief.md Deployment constraints (environments listed as local, staging, test, hosted staging, production); SRC-025 (deploy/server files, droplet-deploy.md); SRC-027 (config/settings/hosted_staging.py, urls_hosted_staging.py); SRC-008.
- Problem: the requirements use "Droplet test copy" as the public site. The brief's environment list has no Droplet entry. There are two glossary rows and two runbooks (droplet-deploy.md and hosted-staging.md). SRC-027's open-paths finding comes from the hosted-staging settings and URL set. SRC-025's log finding comes from the Droplet deploy files. No evidence shows that the Droplet runs the hosted-staging settings. Nothing says whether the Droplet is also where production will run, which Q-040 touches.
- Why it matters: BR-001, CON-004, RISK-013, RISK-014 and VER-013 all rest on facts about "the" test copy. If the Droplet and hosted staging are different copies, or the Droplet is the future production host, the password, log and no-real-data reasoning may describe the wrong copy.
- Requested change: add evidence that names which environment and settings the Droplet runs, and whether production will share it. Then use one name for that copy throughout.

### F-017 - [medium] The supplier ban has nothing to check against where content is published
- Where: 02-requirements.md BR-006 (Acceptance-oracle "supplier registered in group buying at the time of approval"), VER-012 (automated check), RISK-008; CON-004.
- Problem: content is published on the Droplet test copy, where group buying and suppliers stay made-up (CON-004). Real group-buying suppliers are not recorded there, and before launch they may not be recorded anywhere. VER-012's automated check and BR-006's oracle therefore compare real articles with made-up supplier names. The check passes whatever the article says.
- Why it matters: the oracle cannot be checked as written. In practice, the supplier ban is komy's memory at approval, which is a weaker treatment than the requirements state.
- Requested change: ask the product-owner what counts as "a supplier in group buying" before launch, for example suppliers agreed but not yet live, and where that list is kept. Then make BR-006's oracle and VER-012 checkable against it. If the check can only be manual, say so and update RISK-008.

### F-018 - [medium] Seven-day deletion of hosting-provider logs may be impossible, and the fallback cannot work for them
- Where: 02-requirements.md BR-002 (Statement and Acceptance-oracle), NFR-003 (Measure), VER-002 ("by the provider's documentation or support answer"), RISK-013, Exceptions row "Technical logs with reader addresses are not deleted within 7 days" (fallback "komy deletes them by hand"); SRC-025.
- Problem: BR-002 is a "must" covering "logs kept by the hosting provider". komy cannot delete the provider's logs, by hand or otherwise. The provider's retention was not checked (SRC-025). No requirement says what happens if the provider keeps addresses beyond 7 days: whether that is accepted, whether the promise is reworded, or whether hosting must change.
- Why it matters: if the provider keeps addresses longer, the requirement cannot be met. The only recorded fallback does not apply, and the decision lands at Gate 3 or test time without the data-owner.
- Requested change: get the provider's retention as evidence, or ask the data-owner now what applies if it exceeds 7 days. Record that as a rule or as a named risk with its acceptance owner, and correct the exception row.

### F-019 - [medium] Losing the test copy's content or counts has no exception path
- Where: 02-requirements.md Exceptions and manual fallbacks; BR-001; VER-011 (Environment "the public Droplet test copy for 3 months"); CON-004.
- Problem: the test copy now holds the only published real content and the visit counts the success reading depends on. The requirements do not cover a rebuild, a redeploy, or a reset to made-up data on that copy, which test copies commonly have. Nothing says whether real content and counts must survive these events, or what komy does if they are lost.
- Why it matters: a solo owner working from a tablet could lose every article, and the 3-month target reading, without warning. Gate 3 would have to decide whether this copy needs production-like keeping of content.
- Requested change: ask the product-owner whether content and counts on the test copy must survive rebuilds and resets. Record the answer as a requirement or an exception row with a fallback.

### F-020 - [low] The outcome guardrail still bans all measurements
- Where: 00-brief.md OUTCOME-001 Guardrail ("no item gives medicine, dose, diagnosis, measurements or building specifications").
- Problem: Q-021 (SRC-026) narrowed the ban to building measurements and allowed feed and water amounts. BR-004, the non-goal and the glossary follow that answer. The guardrail does not.
- Why it matters: a reviewer or tester applying the guardrail would fail content that BR-004 allows. This is a remnant of F-004.
- Requested change: bring the guardrail in line with Q-021.

### F-021 - [low] Register and history lag recurs (remainder of F-011)
- Where: 01-stakeholders.md Source register row SRC-028 ("no evidence record yet"); 02-requirements.md status note and F-011 rework row; SRC-028 "Conflicts and incentives".
- Problem: the SRC-028 row says no evidence record exists, but artifacts/evidence/SRC-028.md is in the bundle. The rework of F-011 hands the Q-019 and Q-024 reopening record to the lead, but the candidate does not show it was done. SRC-028 also reports that the Q-020 and Q-028 rows in MANIFEST.md still show answers that were later replaced, with no cross-reference.
- Why it matters: this is minor for the content. But the governing record still shows overwritten answers and superseded answers as if they were current.
- Requested change: correct the SRC-028 row. Ask the lead to record, through the normal process, the reopening of Q-019 and Q-024 and that Q-038 replaces Q-020 and Q-028, and note in the candidate where this is recorded.

### F-022 - [low] Real pictures may carry personal data
- Where: 02-requirements.md Target process step 1, NFR-001, NFR-002 (pictures allowed, Q-036); CON-004; BR-002.
- Problem: real pictures are now allowed on a copy that must hold no real personal data. No requirement covers recognisable people (farmers, helpers) in pictures, or the location data that tablet cameras store inside picture files.
- Why it matters: a farm photo could publish a person's face or the exact place it was taken, against CON-004's purpose.
- Requested change: ask the data-owner whether pictures may show recognisable people, and whether location data inside picture files must be removed. Record the answer.

### F-023 - [low] Readers are told about YouTube but not about the 7-day logs; the YouTube note leaves out the page
- Where: 02-requirements.md BR-002 (Consequence-of-omission "Reader data would become personal data under the existing privacy rules"), FR-012, FR-013; 00-brief.md Profile recommendation (customer data).
- Problem: readers' internet addresses are now allowed in technical logs for up to 7 days. Nothing says whether readers are told this. Nor does anything say whether the platform's existing privacy handling (rights requests, breach register) covers these logs, although BR-002's own rationale treats kept reader data as personal data. After a tap, YouTube also learns which page the video was on. The FR-012 note mentions only the internet address, and FR-013 hides the referring page only for links.
- Why it matters: this weakens the basis for "customer data: removed", and readers' choice to tap rests on a partial note.
- Requested change: ask the data-owner whether readers get a short notice about the logs and whether existing privacy handling covers them. Then confirm whether the video note should also say that YouTube learns which page the reader is on.

## Closure of earlier findings
> One row per finding from every earlier pass. Closure is exactly one of fixed,
> withdrawn, disputed (the note answers the author's reason) or accepted-risk
> (the note cites the RISK-NNN a human accepted with pex.sh risk accept).

| Finding | Pass | Closure | Note |
| --- | --- | --- | --- |
| F-001 | 001 | fixed | Q-030 and Q-038 place the pages on the Droplet test copy, put a password on the platform pages and turn the link into plain text. BR-001, CON-004 and VER-011/013 state it. PQ-41 (machine addresses) is reasonably non-blocking. The identity of that copy is raised as F-016, and publishing credentials as F-014. |
| F-002 | 001 | fixed | Tips now need separate web approval under FR-005's three rules, and web approval can be withdrawn without touching the SMS approval (Q-031; BR-005, FR-006, FR-008, VER-008). |
| F-003 | 001 | fixed | SRC-025 added. Q-032 sets 7-day deletion and BR-002, NFR-003 and VER-002 now cover every log type. Whether provider logs can be deleted at all is raised as F-018. |
| F-004 | 001 | fixed | Q-021 settles the scope, and BR-004, the non-goal, the glossary and the BR-006 example agree. The OUTCOME-001 guardrail remnant is raised as F-020. |
| F-005 | 001 | fixed | Q-033 defines a visit and RISK-005 covers the remaining overcount. Q-039 (minutes) is reasonably non-blocking. The conflict between the reload rule and the privacy rules is raised as F-015. |
| F-006 | 001 | fixed | Q-038 removes the link, so no reader is sent to the front-page cookie. BR-002 now bans links to the front page. The oracle carve-out is gone. |
| F-007 | 001 | fixed | VER-012 checks only what BR-006 requires. The word-list question is Q-037, non-blocking. Whether the supplier check can be run is raised as F-017. |
| F-008 | 001 | fixed | FR-012 and VER-014 (Q-034) require a note before play. Its scope is raised as F-023. |
| F-009 | 001 | fixed | Q-029 (YouTube on blog posts, tap to load) and Q-035 / FR-013 (outside links hide the referring page) are recorded. |
| F-010 | 001 | fixed | Q-036 makes NFR-001 pass/fail with pictures included, and VER-006 measures it. |
| F-011 | 001 | fixed | The brief's provenance statement and the SRC-008, SRC-021 and SRC-024 rows are corrected. The recurring register lag (SRC-028) and the MANIFEST history are carried forward as F-021. |
| F-012 | 001 | fixed | FR-005 is proposed as must, matching RISK-001 and RISK-002. komy confirms at approval. |
| F-013 | 001 | fixed | GOAL-001 and CON-001 share the limit wording. CON-001 names the two test-copy changes and allows new pages and settings changed only as far as they need. |
