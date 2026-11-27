# Review - requirements pass 001

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: requirements
Pass: 001
Reviewer-role: independent-challenger
Fresh-context: yes
Candidate: baselines/requirements/v001
Candidate-hash: sha256:1b4a738919fd7b4e4a6edbba2d898b9dfb87b5ad1d817ed65859b0e48fd7b850
Inputs: .discovery/I-001/baselines/requirements/v001/ (MANIFEST.md, artifacts/00-brief.md, 01-stakeholders.md, 02-requirements.md, artifacts/evidence/SRC-005, 006, 009, 014, 017, 018, 019, 021, 022, 023, 024); .discovery/_toolkit/roles/independent-challenger.md; .discovery/_toolkit/templates/initiative/REVIEW.md; CLAUDE.md; .discovery/pex.config. No prior reviews for this gate. Drafts, the live initiative MANIFEST.md and author reasoning were not read.
Verdict: CHANGES_REQUESTED
Residual-risks: none

## Findings

### F-001 - [high] "Go public before launch" contradicts where the pages could run
- Where: 02-requirements.md BR-001, CON-004, VER-011 (Environment); 00-brief.md Brownfield baseline "Deployment constraints", conflict 9.
- Problem: BR-001 lets the pages go public before launch preconditions LP-1 to LP-11 are met. The brief says production waits for those preconditions, and CON-004 says every other copy (local, staging, test, hosted staging) holds "made-up content and data only". So real articles cannot go on hosted staging, and production is not yet allowed to run. No requirement says which copy serves the public pages before launch, or whether production may run early for the blog and academy alone. VER-011 says "the live public pages" without naming a copy.
- Why it matters: two "must" rules cannot both be met as written. Gate 3 would have to decide whether production starts early, which is a sponsor or risk-owner matter. If production runs early, real farmers who follow the group-buying link (FR-009) reach a live sign-in on a service whose launch preconditions are not met.
- Requested change: get komy's decision on where the public pages run before launch, and on whether the LP preconditions or CON-004's "made-up content" wording apply to blog and academy content. Record it as a requirement or constraint, with the group-buying link behaviour on that copy covered, and state it in VER-011.

### F-002 - [high] Reused SMS tips go public without the general-advice-only and supplier checks, and cannot be withdrawn from the web
- Where: 02-requirements.md BR-004, BR-005, BR-006, FR-005, FR-006, FR-008; oracles of BR-005 and FR-008.
- Problem: BR-004 and BR-006 apply to "every published item". FR-008 publishes every approved SMS tip on the web "whatever the SMS tips switch says". But tips were approved only against the tip content rule. The general-advice-only limit (no measurements) and the no-group-buying-supplier limit were never checked for them, and FR-005 shows and confirms those limits only for articles, lessons and videos. FR-006 can withdraw articles, lessons and videos but not tips. BR-005's oracle says every approved tip must appear. Under CON-001, komy also has no web-only way to hide a tip.
- Why it matters: SMS husbandry tips can easily carry quantities, for example water or feed per bird. These would reach the public without the check that the standard profile and RISK-001 rely on. A wrong tip could stay public with no withdrawal path except changing the SMS tips area, which CON-001 forbids.
- Requested change: say how reused tips are checked against the general-advice-only and supplier limits before they appear on the web. Say whether komy can keep a tip off the web without touching its SMS approval. Then align the oracles of BR-005, FR-006 and FR-008.

### F-003 - [high] "No stored addresses" assumes nothing logs reader addresses, which was never checked
- Where: 02-requirements.md BR-002, FR-003, NFR-003, VER-002; 00-brief.md "Current state" and conflict 6; SRC-017.
- Problem: komy's Q-015 answer promises "no stored IP addresses". SRC-017 searched for cookies, analytics and visit counting only. Nothing records whether the existing platform's logs store request addresses: the core "logs" area named in the brief, the web server, the reverse proxy or the hosting provider. The oracles cover "stored data" of the application and leave out the logs. The requirement is stated as a fact ("stores no address") with no evidence behind it.
- Why it matters: most hosting setups record visitor addresses in access logs by default. If they do here, the main data promise to readers is broken from day one, and the "customer data: removed" profile reasoning rests on a false premise.
- Requested change: add evidence on whether any application, server or hosting log records reader addresses. Ask the data-owner whether the rule covers those logs, and what retention applies if they cannot be turned off. Bring the oracles and VER-002 in line with that scope.

### F-004 - [high] BR-004 narrows the owner's "all measurements" answer, and BR-006's example breaks it
- Where: 02-requirements.md BR-004 (Statement and Acceptance-oracle), BR-006 (Example), Open items Q-021; 00-brief.md Non-goals ("No measurements or building specifications in content"); SRC-019.
- Problem: komy chose "all measurements and building specifications stay in the farm planner (I-002)" (SRC-019). The brief's non-goal repeats "no measurements". BR-004 restates this as only "house dimensions, bird densities or building specifications" and parks everything else in Q-021, which is marked non-blocking. BR-006's sample article includes "a 50 kg bag", which is a measurement under the owner's wording. Q-021 is listed as non-blocking, but it decides what BR-004's oracle actually checks.
- Why it matters: this rule is the stated basis for removing the safety trigger and keeping the standard profile. The requirements now hold three different versions of it: the owner's wording, the non-goal and BR-004. The oracle is incomplete until Q-021 is answered, so neither komy at approval (FR-005) nor the tester can apply it consistently.
- Requested change: either get the Q-021 answer before approval, or keep BR-004 at the owner's stated scope until komy narrows it. Then make the non-goal, BR-004, its oracle and the BR-006 example agree.

### F-005 - [medium] "Page visit" is undefined, so the outcome can be met without any farmer
- Where: 00-brief.md OUTCOME-001 (Metric, Target); 02-requirements.md FR-010, RISK-005, VER-011; SRC-021 and SRC-024 analyses.
- Problem: nothing defines what counts as a visit. Open questions include search-engine crawlers and other automated clients, uptime or link checkers, reloads, error pages, and whether tapping play counts. SRC-021 and SRC-024 both note that komy's own visits while signed out are still counted. As sole author and checker, komy is likely to make many such visits, for example checking pages from a phone. RISK-005 covers only "a few readers opening many pages".
- Why it matters: the target is small (100 a month). Crawlers alone on public pages can exceed it. The success reading in VER-011 would then say nothing about farmers, and Gate 3 would have to decide what a visit is.
- Requested change: ask the product-owner to define what counts as a visit, including automated traffic and komy's signed-out checks, within the no-identifying-data rule. Widen RISK-005, or add a risk, to cover these sources of overcount.

### F-006 - [medium] The group-buying link breaks the "no cookie" rule, and Q-028 is filed as non-blocking
- Where: 02-requirements.md BR-002 (Statement), FR-009 (Acceptance-oracle carve-out), CON-001, Open items Q-028.
- Problem: BR-002 says "the platform sets no cookie for readers". FR-009 requires a link on every page to the front page, which sets a form-protection cookie (SRC-017), and CON-001 forbids changing the front page. FR-009's oracle excludes that cookie "until Q-028 is answered", which hides a clash between two "must" rules rather than resolving it.
- Why it matters: whether this cookie is acceptable is a data-owner decision about the core privacy promise. Left open, it gets settled by default at build time.
- Requested change: treat Q-028 as blocking, or get the data-owner's answer before approval. Then word BR-002 or FR-009, and the link target, to match the answer, and remove the open-ended oracle carve-out.

### F-007 - [medium] VER-012 adds a content ban the owner did not make
- Where: 02-requirements.md VER-012; BR-006; 00-brief.md conflict 5; RISK-003.
- Problem: VER-012 checks every published item against the code-level no-fee and no-money-path word lists. The brief and RISK-003 say these lists apply to code and templates, and that content kept as data is not scanned. BR-006 bans only a komy fee and group-buying suppliers, and Q-016 allows products, brands, prices and sites. Under VER-012, an article mentioning "vet fees", "M-Pesa" or "WhatsApp" would fail a verification for a rule that does not forbid it.
- Why it matters: the verification turns a build-check side effect into a business rule without komy's decision, and it contradicts BR-006's oracle.
- Requested change: make VER-012 check what BR-006 actually requires. If komy wants the word lists applied to content, record that as komy's decision in BR-006.

### F-008 - [medium] Readers are not told what tapping play sends to YouTube
- Where: 02-requirements.md Exceptions row "Reader taps play", FR-011, RISK-009; 00-brief.md conflict 11.
- Problem: the fallback "Reader who does not want that does not tap" assumes the reader knows that tapping play sends their device address to YouTube, which may set cookies. No requirement says readers are told this before tapping, and no question asks komy whether they should be.
- Why it matters: this is the only point where reader information leaves the platform. The data-owner's acceptance of it (Q-023) rests on the reader choosing, and a reader cannot choose without knowing.
- Requested change: ask the data-owner whether readers must be told before tapping play, and record the answer as a requirement or as an explicit decision not to tell them.

### F-009 - [medium] YouTube and outside links on blog pages are not addressed
- Where: 02-requirements.md CON-002, CON-005, FR-003, FR-011; SRC-023 "Conflicts and incentives"; Q-016.
- Problem: SRC-023 records that the confirmed Q-024 wording allows YouTube "on the academy pages" only, and that whether blog pages may show or link to YouTube "is not stated". The requirements do not carry this gap: no open question, no rule. Q-016 also allows articles to name other sites, but nothing says whether articles may link to them, or what such links may pass on about the reader.
- Why it matters: a builder or designer has to guess whether blog articles may embed videos or link out. Either choice affects BR-002's privacy promise.
- Requested change: record an open question or a rule on YouTube in blog articles and on outside links in content, linked to BR-002 and CON-005.

### F-010 - [medium] The page-weight NFR has an unconfirmed measure, and pictures are not covered
- Where: 02-requirements.md NFR-001 (Measure); 00-brief.md conflict 10.
- Problem: NFR-001 leaves open whether the 100 KB budget is enforced or report-only. The brief says pages with pictures may exceed it, but no requirement says whether articles or lessons may contain pictures, and no question asks komy.
- Why it matters: an NFR whose pass or fail is undecided cannot be verified. Whether content includes pictures shapes both the authoring requirements (NFR-002 on the tablet) and page weight.
- Requested change: get the product-owner's decision on enforced or report-only. Record whether content items may contain pictures, as a requirement or an open question.

### F-011 - [low] Evidence provenance is stated more strongly than the records support
- Where: 00-brief.md "Brownfield baseline" ("the local working branch is one docs-only commit ahead and was not used"); 01-stakeholders.md Source register rows SRC-021 and SRC-024; evidence SRC-005, 006, 009, 017, 022 and SRC-024 analysis.
- Problem: every repository evidence record says it was read from the working tree at HEAD 315ec4d, one commit after the base SHA, with "git show unavailable". That contradicts the brief's statement that the ahead commit was not used. Only some points were re-checked at the base SHA. The register also lags its records: SRC-024 says "no evidence record written yet" although the record exists, and SRC-021 is listed as medium while its record says high. SRC-024 also reports that the Q-019 and Q-024 rows in MANIFEST.md were overwritten in place, with no invalidation or transition-log entry.
- Why it matters: this is minor for the content, since the extra commit is reportedly docs-only. But the brief presents an assumption as fact, and the history of the two reopened answers is not recorded in the place that governs the initiative.
- Requested change: correct the brief's provenance statement and the register rows. Ask the lead to record the reopening of Q-019 and Q-024 in MANIFEST.md through the normal process.

### F-012 - [low] The risk treatments depend on a "should" requirement
- Where: 02-requirements.md FR-005 (Priority: should); RISK-001 and RISK-002 (Treatment).
- Problem: the only treatment proposed for the two high-impact risks is FR-005, which is a "should" and so could be dropped.
- Why it matters: if FR-005 were deferred, RISK-001 and RISK-002 would be left untreated, with no signal to the risk-owner.
- Requested change: bring FR-005's priority in line with the risks it treats, or state another treatment for those risks.

### F-013 - [low] "Without any change" in the goal is stricter than CON-001 and any add-on can meet
- Where: 00-brief.md GOAL-001 ("without any change to the existing SMS group-buying platform"); 02-requirements.md CON-001; 00-brief.md "do not store" caching and cookie notes.
- Problem: new pages need new addresses, and the no-cookie and caching outcomes may need changes to shared settings. Read literally, the goal forbids these. CON-001 limits only pages, SMS texts, rules, switches and tests, plus existing behaviour.
- Why it matters: the execution team could read the goal as forbidding any shared-code change and get stuck, or ignore it.
- Requested change: word the goal and CON-001 the same way, stating that the limit is on existing behaviour, pages, texts, rules, switches and tests.

## Closure of earlier findings
> One row per finding from every earlier pass. Closure is exactly one of fixed,
> withdrawn, disputed (the note answers the author's reason) or accepted-risk
> (the note cites the RISK-NNN a human accepted with pex.sh risk accept).

| Finding | Pass | Closure | Note |
| --- | --- | --- | --- |
| none | - | - | First pass for this gate |
