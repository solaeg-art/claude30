# Execution handoff packet

> Author: delivery slicer. Covers the Now slice only (SLICE-001). This is a
> contract, not implementation micromanagement: it fixes outcomes,
> constraints, interfaces, and accepted decisions, and never prescribes
> source files, classes, algorithms, or estimates unless an approved ADR
> makes them contractual. The execution planner owns file scope and
> estimates. Each task has 1 to 7 acceptance criteria.

## Packet
Initiative: I-001
Requirements-baseline: v011 sha256:859793a829779da58821b376ce561aa6c9ff2b7013b50011ee227adb26a72814
Design-baseline: v003 sha256:0d95a6c3b953439bb873be0380f64ddd5790530945f4b8b408ab32ad391a817f
Delivery-baseline: v001 sha256:d03d8e8a35b5337198727e222c585939166822309dd3f26b186a0a5b66d6e662
Slice: SLICE-001
Repository: /home/user/nakuru-poultry-platform
Target-branch: main
Base-sha: caa931d839459d1e98657627053669b0752766c0
Clean-tree-policy: Execution starts from a clean working tree checked out at Base-sha, which is the remote main (origin refs/heads/main) read with git ls-remote at writing time; work happens on a new branch from that commit and merges back to main. The session branch ccr-647dda21-ltic1h (commit 315ec4d183cbc7462bb1879853dd63a9d5f98ce9, runbook text only, assessed packet-only at Gate 5) is not the base and is not merged into this work by execution. The local main ref in the clone is stale (d2baaef26df502fcb076a48fd0f7b348ccc9073f) and must not be used as the base. For the toolkit's drift check to pass, the clone at Repository must have HEAD at Base-sha when the packet enters readiness review and when it is exported (see "Repository and base").
Prohibited-paths: changes to or deletion of any file that exists under tests/ at Base-sha (new test files may be added); apps/core/buildchecks.py; apps/core/policy.py, apps/core/audit.py and apps/core/alerts.py (called, never changed); apps/academy/ (the existing SMS tips app); apps/sms/ (SMS texts, catalogue and keywords); every existing migration of every existing app; deploy/ (log retention belongs to SLICE-002); .github/workflows/; every existing template and page other than the two places the approved design lets change: the public front page's section bar ("Learn" link) and the main menu (new tab)
Agent-toolkit-version: v1.0.2
Agent-toolkit-commit: 2db06e7f2ed25721f86de3aa95561f166d9c67c8
Build-test-constraints: Django 5.2 on Python 3.12 and PostgreSQL 16, as at Base-sha; the build is the existing CI workflow (python -m pytest --create-db with the throwaway CI roles and synthetic data); every test and build check present at Base-sha must pass unchanged (CON-001); no new runtime or test dependency in this slice (Pillow arrives with SLICE-004 only); no real credentials, secrets, phone numbers, supplier names or personal data in code, fixtures, tests, evidence or test copies (CON-004 and the data handling policy); no SMS-provider, payment, credit-bureau or messaging-app integration (CON-002); USE_I18N stays off (ADR-008); the 100 KB page limit is measured in this packet as 100,000 bytes, the stricter reading, in VER-102, VER-105 and VER-006 alike
Handoff-consumption: git-reference

## Repository and base
Read on 2026-11-29 with read-only commands in /home/user/nakuru-poultry-platform.

| Ref | Commit | Relation to Base-sha |
| --- | --- | --- |
| Remote main (git ls-remote origin, at writing time) | caa931d839459d1e98657627053669b0752766c0 | Equal: no drift on the target branch |
| Remote HEAD (same call) | caa931d839459d1e98657627053669b0752766c0 | Equal |
| Clone HEAD, branch ccr-647dda21-ltic1h | 315ec4d183cbc7462bb1879853dd63a9d5f98ce9 | One commit after the base; changed paths docs/runbooks/droplet-deploy.md and docs/runbooks/hosted-staging.md only; packet-only (Gate 5 "Repository drift") |
| Clone's local main ref (not refreshed) | d2baaef26df502fcb076a48fd0f7b348ccc9073f | An older ancestor; stale, not used |

Address used and why: the packet's `Repository` is the local clone path
`/home/user/nakuru-poultry-platform`, because the toolkit's drift check
(run by `pex.sh transition ... readiness-review`, `check-drift` and
`export`) reads this field and needs a local Git directory; a web address
in this field makes that check refuse. The clone's `origin` is
`https://github.com/solaeg-art/nakuru-poultry-platform`, which answered from
this session and holds Base-sha on main. MANIFEST.md names
`https://github.com/solaeg-art/kenya-poultry`; the platform's own commit
315ec4d says the repository was renamed to that name, and GitHub forwards
the old address. From this session the new address asked for credentials,
so it could not be checked here. An execution session elsewhere clones
either address and checks out Base-sha; they are the same repository by the
platform's own record, not by a check made here. MANIFEST.md is unchanged.

## Blocking questions
none

## Accepted non-blocking uncertainties
- Q-017 (non-blocking, open): how items are grouped or ordered. This slice builds the blog list and the academy list only; newest entries first, because the design pages lists by "older" and "newer". No further grouping.
- Q-018 (non-blocking, open): how fast wrong content is corrected. Withdrawal takes effect on the next request (FR-006); no time target is built.
- Q-027 (non-blocking, open): video languages. Not touched: no video in this slice.
- Q-037 (non-blocking, open): whether komy's content avoids the build-check words. No word-list check runs on komy's typed content in this slice. The existing no-fee and no-money-path checks cover the new module's code, templates and reader wording catalogue (TASK-005 AC5).
- Q-050 (non-blocking, open, data-owner): how a pictured person's agreement is recorded. No pictures in this slice; the consent confirmation is still one of the four confirmations (FR-005).
- Q-051 (non-blocking, open, data-owner): whether the rights-request and breach procedures cover these pages. Nothing in this slice depends on it.
- Q-072 (answered): komy approves all fixed reader wordings as one list before launch (VER-109, SLICE-009). Until then the Swahili privacy-note wording and labels in this slice are the building team's drafts and are public on any copy that runs this release (DEC-011). The two group-buying wordings (Q-066, Q-067) and Q-061's English sentence are already fixed.
- Q-074 (answered "no"): no "anything you approve here is public at once" reminder on production. Not built.
- Q-075 (answered "a"): web-tip list titles. SLICE-006 only; not used here.
- Review design-003 low findings F-023 (SLICE-007) and F-025 (SLICE-006, settled by Q-075) do not apply to this slice. F-024 applies and is stop condition S2 below.

## Approvals and residual-risk acceptance
- requirements/v011 sha256:859793a829779da58821b376ce561aa6c9ff2b7013b50011ee227adb26a72814: approved by komy (product-owner) on 2026-11-28T21:21:37Z
- design/v003 sha256:0d95a6c3b953439bb873be0380f64ddd5790530945f4b8b408ab32ad391a817f: approved by komy (architect) on 2026-11-29T16:36:47Z
- design/v003 sha256:0d95a6c3b953439bb873be0380f64ddd5790530945f4b8b408ab32ad391a817f: approved by komy (risk-owner) on 2026-11-29T16:36:56Z
- delivery/v001 sha256:d03d8e8a35b5337198727e222c585939166822309dd3f26b186a0a5b66d6e662: approved by komy (product-owner,delivery-rep) on 2026-11-29T17:12:06Z

Residual risks accepted by komy as risk-owner (MANIFEST.md "Risks"), linked to this slice: RISK-001, RISK-002, RISK-003, RISK-006, RISK-007, RISK-008, RISK-015, RISK-109. RISK-107 is not residual (design treatment, tested here by VER-002). No new residual risk is introduced by this packet. Acceptance owner of any residual part found during execution: komy (risk-owner), through the lead; execution never accepts a risk.

## Change control
Material requirement or design changes found during execution return to the owning gate through the pre-execution lead (`pex.sh reject` / `pex.sh invalidate`). Execution never absorbs them silently.

### Stop-and-return conditions
Execution stops the affected task and reports to the pre-execution lead, without working around it, when any of these occurs:

- S1 (SPIKE-004, RISK-107): TASK-001 shows that a reader response cannot reach zero `Set-Cookie` headers signed out, or only the existing session cookie signed in, without changing how an existing page behaves. Return to Gate 4.
- S2 (F-024, review design-003): before relying on "komy's supplier read at approval needs no access-log entry", the execution planner reads the policy module's header at Base-sha and quotes it in TASK-003's evidence. The slicer's own read-only reading at Base-sha (`git show caa931d:apps/core/policy.py`) found the header line: "komy: as controller, reads every record in the back office; nothing is hidden from komy (financing reads would be access-logged; none exist)." The header also says "Every read or change of farmer data goes through here"; supplier names are party data, not farmer data. If the planner's reading differs, or the header says supplier reads must be access-logged, stop: the lead returns the point to Gate 4 for the data-owner, because adding an access-log entry would change existing behaviour (CON-001). If the header said nothing, the conclusion would rest only on current behaviour (SRC-047 claim 2), and the evidence must say so.
- S3 (CON-001): any test or build check that passes at Base-sha fails, or would pass only if an existing test, test helper or build check were changed. No existing test may change in this packet (see "Existing tests"). Do not edit the test; stop.
- S4 (CON-001): meeting a criterion needs a change to an existing page other than the front page's section bar and the main menu, or a change to existing behaviour, SMS texts, rules, switches, the tips table, shared middleware behaviour on existing pages, or an existing back-office page (including a link on komy's back-office home).
- S5: any new runtime or test dependency, new permission, or new outside service is needed. This packet allows none.
- S6 (CON-002, RISK-003): a no-fee or no-money-path build check flags new code, a template or a reader wording, and the wording cannot be changed without changing what komy approved. Never change the check.
- S7 (CON-004): any step needs real content, a real supplier name, a real phone number or any real personal data, in tests, fixtures, evidence or a test copy.
- S8: `pex.sh check-drift I-001` reports drift before execution planning. Reject to readiness-rework; the slicer assesses the changed paths. Never substitute a SHA.
- S9: the approved design does not say something a criterion needs and no delegated choice covers it. Ask through the lead; do not guess.

### Existing tests (CON-001 and the Gate 5 packet-watch)
Checked read-only at Base-sha: `tests/test_front_page.py` checks fragments of the front page only: the hero line, the sign-in form and its form-protection field, the role statement, the made-up record and data sections, the test-copy banner, the sign-in step and the helper's home. It does not check the whole page, the section bar or the number of links. No existing test checks the main menu's entries (a search of `tests/` at Base-sha for the menu's labels and addresses found none). The first-load evidence scripts under `tests/` report page sizes without failing on them. The tests that scan every text column of the database (`tests/test_task002_registration.py`, `tests/test_task007_rights.py`) look for their own seeded values and are not expected to see the new, empty tables. **Existing tests this packet allows to change: none.** Every file under `tests/` at Base-sha, including `conftest.py`, `factories.py` and the other helpers, stays byte-identical; new tests go in new files. The "Learn" link and the menu tab must be added so that every existing test passes unchanged. If that proves impossible, apply stop condition S3.

### Owner's standing rules
- Made-up data only, everywhere this work builds or tests: fixtures, tests, evidence, screenshots and test copies (CON-004). Fixture names in this packet are clearly synthetic on purpose.
- No SMS-provider, payment, credit-bureau or messaging-app integration (CON-002). This slice sends no notices; notices through the existing alert function arrive with SLICE-007.
- Nothing is entered, approved or published on production before launch day (Q-055, RISK-109). All practice happens on a test copy.

### Task order
TASK-001 runs first; on S1 nothing else proceeds. TASK-002, then TASK-003, then TASK-004. TASK-005's "Learn" link and menu tab may ship only in the same release as TASK-004's reader pages, or after it, so the link never leads to a missing page (F-021). TASK-006 runs on the release that carries TASK-001 to TASK-005.

## TASK-001 - Spike: reader responses set no cookie through the existing shared code
Owning-gate: 6
Links: SLICE-001, BR-002, FR-003, NFR-003, RISK-107, ADR-001, ADR-008
Verification: VER-002
Problem: The reader pages must set zero cookies for visitors who are not signed in and only the existing session cookie for signed-in parties. But the platform's shared middleware runs on every response: sessions saved on every request, form protection, messages, the session policy and the second-factor layer. Whether a form-free reader page passes through it with no Set-Cookie header is the slice's riskiest assumption (SPIKE-004, RISK-107).
Actor: a reader who is not signed in; a signed-in helper, supplier or pickup agrovet
Outcome: a recorded yes or no, with the response headers as evidence, that a minimal reader-layout page at /learn/sw/ and /learn/en/ is served with zero Set-Cookie headers when signed out and at most the existing session cookie when signed in, without changing how any existing page behaves.
Business-value: protects BR-002's no-trace promise before the rest of the slice is built on it (OUTCOME-001)
Risk-class: standard
Risk-class-rationale: it touches no data and no existing page, but its answer decides whether the approved design holds; a "no" returns to Gate 4
Smallest-viable-slice: one reader-layout page with no form, no form-protection token, no message and no session write, requested through the full existing middleware signed out and signed in as each party role
Why-not-smaller: testing the layout alone would skip the shared middleware, which is where a cookie would come from
Blast-radius: none for existing users; the probe becomes the empty reader roots that TASK-004 extends, or is removed
In-scope: the two reader roots as an empty reader-layout page; header capture for signed-out, helper, supplier, pickup agrovet and komy requests; the recorded result
Out-of-scope: content, lists and links; any change to existing middleware or shared settings that alters an existing page's behaviour
Fixed-decisions: DEC-001 and ADR-001 (reader layout with no form, no form-protection token and no session writes; every reader response tested for zero Set-Cookie); DEC-008 and ADR-008 (addresses start with /learn/sw/ or /learn/en/; USE_I18N stays off)
Delegated-choices: how the view avoids session writes and form-protection tokens; test structure; whether the probe page is kept as the reader root
Constraints: BR-002 and FR-003 (zero cookies of any kind for visitors who are not signed in); NFR-003 (signed-in visitors keep only their existing sign-in cookie); CON-001 (shared settings change only as far as the new pages need, without changing existing behaviour); CON-004 (made-up accounts only)
Permissions-and-dependencies: none
Migration: none
Rollout: none on its own; ships with the slice release
Rollback: remove the probe page
Observability: none beyond the recorded spike result
Documentation: the spike result in the task evidence: yes or no, the headers per case, and any shared setting touched with why existing pages are unaffected
Open-questions: none

### Acceptance criteria
| AC | Criterion | Verification | Environment | Fixtures | Tolerance | Method | Evidence owner |
| --- | --- | --- | --- | --- | --- | --- | --- |
| AC1 | GET /learn/sw/ and GET /learn/en/ with no cookie return 200 with zero Set-Cookie headers, and the body has no form, input, textarea or select element and no form-protection token | VER-002 | test environment (CI settings, PostgreSQL 16) | empty content tables | zero: any Set-Cookie header or form element fails | automated test through the Django test client with the full existing middleware | tester (building team) |
| AC2 | The same two requests from sessions signed in as a made-up helper, supplier and pickup agrovet (one session role each) return 200; the only Set-Cookie header, if any, is the existing session cookie; no event-log or access-log row is added; the yes or no result is recorded, and on "no" work stops under S1 | VER-002 | test environment | made-up parties and accounts from the existing test factories, used unchanged | zero cookies other than the existing session cookie; zero new log rows | automated test, plus the recorded spike result | tester (building team) |

## TASK-002 - komy writes and previews a two-language article or lesson in the content back office
Owning-gate: 6
Links: SLICE-001, BR-003, FR-001, FR-002, FR-007, FR-013, NFR-002, CON-001, CON-002, CON-004, RISK-003, RISK-015, ADR-001, ADR-010, ADR-011
Verification: VER-002, VER-003
Problem: komy has no place in the platform to write blog articles or written lessons. Text written there will reach the public, so it must be safe to show, and its outside links must not tell other sites which page the reader came from.
Actor: komy, signed in to the existing back office with the phone code and the authenticator code, on the tablet
Outcome: komy creates a draft blog article (placement blog) or written lesson (placement academy) with English and Swahili titles and texts in the agreed light marks, edits it, and previews the rendered page in each language. No other role can reach these pages, and drafts are never public.
Business-value: the writing half of OUTCOME-001's content flow, inside the platform komy already runs
Risk-class: standard
Risk-class-rationale: a new komy-only write path behind the existing sign-in, whose rendered output later reaches readers' browsers
Smallest-viable-slice: one item form (placement, two titles, two texts), save as draft, edit, preview per language, and a list of komy's items
Why-not-smaller: without both languages and the preview, the approval in TASK-003 cannot show komy what readers will see
Blast-radius: komy only; new tables only; nothing is public until TASK-003 approves and TASK-004 serves it; a renderer flaw would later reach readers' browsers
In-scope: the new content module (a new app, separate from the existing academy app); create, edit, list and preview of written items; the light-marks renderer (paragraphs, headings, bullet lists, links); the content fingerprint recomputed in the same transaction as every save; events on create and edit; komy-only access
Out-of-scope: pictures and the picture-reference mark (SLICE-004; until then the renderer emits no picture element); video entries (SLICE-003); web tips (SLICE-006); visit counts (SLICE-005); the launch-day setting (SLICE-009); notices (SLICE-007); any rich-text or script editor; any link from komy's existing back-office home or other existing back-office pages (CON-001)
Fixed-decisions: DEC-001 and ADR-001 (new content module inside the platform, separate from the existing academy app; its back-office pages sit under the existing komy back office and use the policy module's komy check and audit events); DEC-010 and ADR-010 (plain text with the fixed marks, rendered by the platform's own small renderer that escapes everything else, allows only http and https link addresses and adds rel noopener noreferrer to every outside link; no dependency); ADR-011 (fingerprint over kind, placement, both titles and both texts, recomputed in the same transaction as any change)
Delegated-choices: model, field, app and template names; the exact mark syntax within DEC-010's set; preview layout; back-office labels and messages; the fingerprint's hash function; how komy reaches the content back office, within CON-001 and ADR-008 (the menu tab opens /learn/sw/ and no other existing page may change), so in practice by its own address, which komy can bookmark on the tablet, and by links between its own pages; whether a draft that was never approved can be deleted (if offered, it writes an event)
Constraints: BR-003 (komy only, through the existing back-office sign-in, unchanged); CON-002 and RISK-003 (no fee, money-path or messaging-app words in new code or templates; komy's typed content is data and is not scanned); CON-004 (made-up data only); CON-001 (additive only; existing back-office pages unchanged)
Permissions-and-dependencies: none
Migration: additive migrations that create the content module's tables, run as the schema owner by the existing migration step; no existing table is altered and no data moves
Rollout: ships with the slice release; the content back office is available to komy on every copy
Rollback: redeploy the previous image, leaving the new tables unused; reversing the migrations deletes content, so take a backup first
Observability: one event through the existing audit function on each create and edit, naming komy's account id and the item's record id and never any text
Documentation: a plain-language list of the light marks, with one example each, that komy can see while writing (form delegated)
Open-questions: none

### Acceptance criteria
| AC | Criterion | Verification | Environment | Fixtures | Tolerance | Method | Evidence owner |
| --- | --- | --- | --- | --- | --- | --- | --- |
| AC1 | GET and POST to every content back-office address (a) with no session, (b) as a made-up helper, supplier and pickup agrovet, (c) as komy before the authenticator step: (a) is sent to sign in, (b) is refused the way existing komy back-office pages refuse other roles, with the refusal written to the access log by the policy module, (c) gets no access; nothing is saved in any case | VER-003 | test environment | made-up accounts for every role, from the existing test factories | zero successful requests or saved rows by anyone but komy after the second factor | automated test | tester (building team) |
| AC2 | komy, after phone code and authenticator, creates a blog article and a written lesson with English and Swahili titles and texts, then edits each: both are saved as unapproved drafts and listed in the content back office; each create and edit writes exactly one event naming komy's account id and the item's record id and holding no item text; the stored fingerprint changes after each edit | VER-003 | test environment | two made-up items, for example "Fixture article one" and "Fixture lesson one" with made-up Swahili texts | exact event counts; fingerprint differs after every edit | automated test | tester (building team) |
| AC3 | An item text holding a script tag, an image tag with an onerror attribute, a form with an input, a link mark to a javascript: address, a link mark to a data: address, link marks to http://example.org/ and https://example.org/, plus a heading, a bullet list and two paragraphs, previews (and renders through the same renderer the reader pages use) with the tags shown as escaped text and no script, img, form or input element; the javascript: and data: links are not links; the two example.org links are anchors whose rel holds noopener and noreferrer; headings, list and paragraphs render as the agreed marks | VER-002 | test environment | the made-up text above | zero elements outside the agreed mark set; every outside link carries both rel values | automated renderer tests plus one preview page test | tester (building team) |

## TASK-003 - komy approves an item against the rules, and withdraws it
Owning-gate: 6
Links: SLICE-001, BR-003, BR-004, BR-006, FR-004, FR-005, FR-006, FR-007, FR-016, NFR-001, CON-003, CON-004, RISK-001, RISK-002, RISK-006, RISK-008, RISK-015, RISK-109, ADR-001, ADR-011, ADR-013
Verification: VER-003, VER-004, VER-010, VER-012, VER-102, VER-108
Problem: An item may become public only after komy has seen the rules, the limits and the current group-buying supplier names, ticked four confirmations, and approved exactly what was shown. An edit must take it off the public pages until komy approves it again, and komy must be able to take it off at once.
Actor: komy, on the tablet
Outcome: approving publishes the item at once, on every copy including production (no go-public step). A failed check refuses with the reasons. Any edit clears approval, and a withdrawal takes the item off on the next request.
Business-value: BR-003's "only content komy approved is public", carrying the treatments of RISK-001, RISK-002 and RISK-008 (OUTCOME-001)
Risk-class: standard
Risk-class-rationale: decides what the public sees under the platform's name, and reads supplier names (possibly personal data, CON-004) for komy only
Smallest-viable-slice: one approval page per item, showing the rules, the limits, the supplier names, the page weight per language and the rendered page in both languages, with four confirmations and an approve action; one withdraw action
Why-not-smaller: each check is a must-have treatment (FR-005, FR-007, FR-016, NFR-001 through VER-102, ADR-011), and withdrawal is a must (FR-006, Q-067)
Blast-radius: public pages on every copy; an approval on production publishes at once (RISK-109); supplier names are visible to komy only
In-scope: the approval page and action; the four confirmations (the content rule was applied; no building measurements; no group-buying supplier, including in what any video says; every recognisable person in a picture agreed); the tip content rule shown in full, word for word as the existing SMS tips approval shows it, together with the no-building-measurements limit and the no-group-buying-supplier limit; the current supplier names; the page weight per language, refused above 100,000 bytes; the both-languages rule; the supplier check; binding to the fingerprint shown, refused with "the item changed since you opened it" (wording delegated); one transaction with the item row locked, so a second identical approval does nothing; the approval record (four confirmations, fingerprint approved, time, komy's account id) and its event; edit clears approval; withdrawal by komy only, with an event, the withdrawn item kept for the record
Out-of-scope: notices on withdrawal or on an approval-clearing edit (SLICE-007); a production reminder banner (Q-074 answered no); bringing a withdrawn item back (not in the approved design); any word-list check of komy's typed content (Q-037 open); picture handling (SLICE-004); video entries (SLICE-003), although the video confirmation is always one of the four
Fixed-decisions: ADR-011 (fingerprint; the approval page carries the fingerprint shown and approval is refused if it differs; published means an approval's fingerprint equals the current one and the item is not withdrawn); DEC-011 and ADR-013 (no go-public control on any copy; approval publishes at once); ADR-001 (policy module's komy check; audit events); the design's supplier check fields for written items (both titles, both texts including link text, and the host name of each link address), matched case-insensitively against the organisation name and contact name of every supplier party that has not ended; supplier names read only in the content module's approval service behind the komy check, shown to komy only, never stored with the item or in any content table, and never in an event
Delegated-choices: whole-word or substring supplier matching, as long as AC3's examples are refused; how page weight is computed (rendered reader page per language, layout included), as long as VER-102 passes; back-office labels and messages, including the four confirmation labels; whether a refused approval writes an event (if it does: record ids and reason codes only, no text and no supplier name)
Constraints: CON-003 and BR-004 (general advice only; the no-building-measurements limit is shown and confirmed); CON-004 (supplier names may be personal data: read at approval only, never stored, never public); F-024 (stop condition S2); RISK-109 and Q-055 (nothing is entered or approved on production before launch: a rule for komy, not a technical control in this slice)
Permissions-and-dependencies: none
Migration: additive, as in TASK-002 (approval records)
Rollout: ships with the slice release
Rollback: as in TASK-002
Observability: one event on each approval and each withdrawal, with record ids only
Documentation: none; the approval page itself shows the rules and limits in full
Open-questions: none

### Acceptance criteria
| AC | Criterion | Verification | Environment | Fixtures | Tolerance | Method | Evidence owner |
| --- | --- | --- | --- | --- | --- | --- | --- |
| AC1 | komy posts approval of a valid draft four times, each time missing a different one of the four confirmations, then once with all four: the first four are refused and the item stays unpublished; the last completes, and the approval record holds the four confirmations, the fingerprint approved, the time and komy's account id, with one event holding record ids only | VER-004 | test environment | one made-up written item with both languages | exact: no approval with fewer than four confirmations | automated test | tester (building team) |
| AC2 | Approval of a written item with (a) an empty Swahili title, (b) an empty Swahili text, (c) an empty English title, (d) an empty English text is refused, naming the missing part; (e) with all four present, it is approved | VER-010 | test environment | five made-up written items | exact | automated test | tester (building team) |
| AC3 | With made-up supplier parties "Testa Feeds Ltd" (contact "Fixture Contact One") and "Mfanoshop", and an ended made-up supplier "Oldfixture Chicks": the approval page lists the current names to komy; approval is refused, naming the field, for items with "testa feeds ltd" in the English text, "FIXTURE CONTACT ONE" in the Swahili title, and a link to https://mfanoshop.example/feed; an item naming "Oldfixture Chicks" can be approved; after each attempt no content table holds any supplier name; the planner's quote of the policy module header at Base-sha is in the evidence (S2) | VER-012 | test environment | the made-up supplier parties above, and made-up items | zero approvals of an item naming a current supplier; zero supplier names in content tables | automated test, plus the recorded header quote | tester (building team) |
| AC4 | Approval of an item whose rendered Swahili page is over 100,000 bytes is refused, showing the size per language; an item whose pages are under 100,000 bytes in both languages is approved | VER-102 | test environment | two made-up items, one with a Swahili text long enough to pass the limit | limit 100,000 bytes per language page, layout included | automated test | tester (building team) |
| AC5 | (a) komy opens the approval page, the item is then edited in a second session, and komy submits approval from the first page: refused as "changed since you opened it", not published; (b) an approved item has its Swahili text, then its English title, then its placement changed, and after each change it is missing from every reader list and its reader pages answer like a missing address until approved again; (c) the same approval posted twice leaves one approval record | VER-108 | test environment | made-up items | exact | automated test | tester (building team) |
| AC6 | komy withdraws a published item: the next request to its reader address in both languages answers like a missing address, it is missing from every reader list, it stays in the content back office marked withdrawn, and one event is written; the same withdraw action posted by a made-up helper, supplier or pickup agrovet, or with no session, is refused (other roles access-logged by the policy module) and changes nothing | VER-003 | test environment | made-up items and accounts | exact: the next request already reflects the withdrawal | automated test | tester (building team) |

## TASK-004 - Anyone reads published articles and lessons in either language, leaving no trace
Owning-gate: 6
Links: SLICE-001, OUTCOME-001, BR-001, BR-002, BR-003, FR-001, FR-002, FR-003, FR-004, FR-007, FR-009, FR-013, FR-014, NFR-001, NFR-003, CON-004, RISK-007, RISK-107, ADR-001, ADR-008, ADR-010, ADR-013
Verification: VER-001, VER-002, VER-010, VER-101, VER-105
Problem: Readers need free public pages where they find and read komy's published articles and lessons in Swahili or English, without signing in, without a cookie and without any record of what they read, with a way to the group-buying front page and to a privacy note.
Actor: any visitor with no account; signed-in parties reading the same pages
Outcome: /learn/sw/ and /learn/en/ serve the blog list, the academy list, each published item and the privacy note. Lists are paginated and light. Each page links to the same page in the other language, to the privacy note, and to the front page with the before-launch group-buying wording. Nothing else is public, no cookie is set, and nothing about the reader is stored.
Business-value: the reading half of OUTCOME-001: anyone can read for free (BR-001) with no trace (BR-002)
Risk-class: standard
Risk-class-rationale: public pages on every copy, production included, carrying the platform's privacy promises
Smallest-viable-slice: two language roots, two paginated lists, an item page, a privacy note and the missing-address response, all in the reader layout
Why-not-smaller: an item page without lists cannot be found, and pages without the privacy note or the group-buying link break FR-014 and FR-009, which are must and should requirements on every reader page
Blast-radius: every visitor on every copy; signed-in parties' sessions; no existing page
In-scope: the reader pages above; published-only queries; the missing-address response for anything not published; 10 text-only entries per list page with "older" and "newer" links, newest first; list entries with a title of at most 120 characters, a summary of at most 200 characters made from the item's own text (marks removed, link text kept, link addresses dropped, cut at a word boundary), a language label and a date; the language switch link; the privacy note in both languages; the group-buying link with the before-launch wordings; reader wordings in the two-language catalogue in code; no-store on every reader response; same-origin referrer policy kept
Out-of-scope: visit counting (SLICE-005); video pages and the play step (SLICE-003); pictures (SLICE-004); web tips (SLICE-006); the reader hold (SLICE-007); the launch-day setting and the "Join" wordings (SLICE-009); any search, comment, sign-up or contact field; any script on reader pages
Fixed-decisions: ADR-001 (reader layout with no form, no form-protection token and no session writes; reader views make no policy role checks and write no events); ADR-008 (/learn/sw/ and /learn/en/ roots; each page links to the same page in the other language; Learn opens /learn/sw/; fixed wordings in one English and Swahili catalogue in code, tested for both languages); ADR-010 (the renderer from TASK-002); ADR-013 and DEC-011 (no go-public control: the pages are served on every copy, production included, from this release); the design's list rules (10 entries, 120 and 200 character limits, summary from the item's own text)
Delegated-choices: address shapes below the two roots; the pagination marker; which item date the list shows, as long as it comes from the item's own records and reveals nothing about readers; reader layout and styling within NFR-001; whether the title limit is enforced at entry or shown cut at a word boundary
Constraints: BR-002, FR-003, NFR-003 and RISK-107 (zero cookies signed out; only the existing session cookie signed in; zero input fields; no event, access or other record of a page read; no stored reader address); FR-013 (no referring page sent to outside sites); FR-014 (privacy note content); FR-009 (the link wordings exactly as approved, Q-066 and Q-067); CON-004 (made-up items only on test copies and in tests); NFR-001 (100,000 bytes per page)
Permissions-and-dependencies: none
Migration: none beyond TASK-002 and TASK-003
Rollout: public on every copy, production included, from the release that carries this task; on production the lists are empty until launch (Q-055, RISK-109)
Rollback: redeploy the previous image; removing the link and tab (TASK-005) hides the pages without losing data
Observability: none on reader views on purpose (no event, access entry or log line naming a reader); errors follow the existing error log, which records no client address on purpose
Documentation: none
Open-questions: none

### Acceptance criteria
| AC | Criterion | Verification | Environment | Fixtures | Tolerance | Method | Evidence owner |
| --- | --- | --- | --- | --- | --- | --- | --- |
| AC1 | With no session, the blog list and academy list in /learn/sw/ and /learn/en/ show exactly the published items; each published item page returns 200 with its text and no sign-in redirect or prompt; a draft, a withdrawn item, an edited-not-reapproved item and an unknown random id each return the same status and the same body as a missing address | VER-001 | test environment | made-up items: 2 published articles, 1 draft article, 1 withdrawn article, 1 approved-then-edited article, 2 published lessons, 1 draft lesson | exact | automated test | tester (building team) |
| AC2 | Every reader address (both lists in both languages including a second page, every published item page, the privacy note, and the missing-address response), requested with no session and then as a made-up helper, supplier, pickup agrovet and komy: signed out, zero Set-Cookie headers; signed in, none other than the existing session cookie; every body has no form, input, textarea or select element and no form-protection token; every response carries Cache-Control no-store and Referrer-Policy same-origin; every outside link in an item body has rel noopener noreferrer | VER-002 | test environment | the AC1 items, one of them with an outside link to https://example.org/ | zero exceptions | automated test over the full reader address list | tester (building team) |
| AC3 | 100 scripted reader requests from 10 made-up addresses (203.0.113.1 to 203.0.113.10), some with no session and some as made-up helpers: no event-log or access-log row is added; no row in any table is added or changed except the signed-in session's existing last-seen update; no stored value in any text column holds any of the 10 addresses or the scripted user-agent string | VER-002 | test environment | the AC1 items; made-up helpers; documentation-range addresses only | zero records linking a party to a page read; zero occurrences of the addresses | automated test with a scan of every text column | tester (building team) |
| AC4 | Every reader page links to the privacy note in its own language; the note exists in English and Swahili and states that our own logs may keep internet addresses for up to 7 days, that these pages set no cookies for readers who are not signed in, that YouTube may set its own cookies once a reader taps play, and the host sentence, in English exactly "Our hosting company may keep visitor addresses in its own logs; we do not control how long" (Q-061), with its Swahili draft in the catalogue for komy's list (Q-072) | VER-002 | test environment | the AC1 items | exact English host sentence; every reader page links to the note | automated test of links and catalogue entries | tester (building team); product-owner approves the wordings later under VER-109 |
| AC5 | Each published item shows its Swahili title and text under /learn/sw/ and its English title and text under /learn/en/; every reader page links to the same page in the other language; list entries show a language label; every reader wording key in the catalogue has a non-empty English and Swahili value | VER-010 | test environment | the AC1 items, with different made-up English and Swahili texts | exact | automated test | tester (building team) |
| AC6 | Every reader page in both languages has exactly one group-buying link, whose address is "/" with no query string or fragment and whose text is "Group buying coming soon" on English pages and "Ununuzi wa pamoja unakuja hivi karibuni" on Swahili pages; no "Join" wording appears in this release | VER-101 | test environment | the AC1 items | exact text match | automated test over the full reader address list | tester (building team); product-owner for the wording |
| AC7 | With 25 published articles and 25 published lessons whose titles are 120 characters and whose texts give summaries of the full 200 characters: list pages 1 and 2 show 10 entries and page 3 shows 5, newest first, with "older" and "newer" links; each entry has a title of at most 120 characters, a summary of at most 200 characters cut at a word boundary with marks and link addresses removed, a language label and a date; no list page has an img element; each list page is under 100,000 bytes in both languages | VER-105 | test environment (test copy for the TASK-006 measurement) | 50 made-up items at the maximum lengths | 100,000 bytes per list page; exact entry counts | automated measurement | tester (building team) |

## TASK-005 - Readers and signed-in roles find "Learn"; the existing platform is otherwise unchanged
Owning-gate: 6
Links: SLICE-001, BR-001, BR-006, FR-009, CON-001, CON-002, CON-003, RISK-003, RISK-007, ADR-008, ADR-013
Verification: VER-005, VER-009, VER-012, VER-013
Problem: Readers who are not signed in, and every signed-in role, need a way into the new pages. Nothing else in the existing platform may change, and the existing no-fee and no-money-path checks must keep passing over the new code.
Actor: a visitor on the public front page; komy, helpers, suppliers and pickup agrovets in the main menu
Outcome: the front page's existing section bar shows a "Learn" link, and every signed-in role's menu shows a new tab; both open /learn/sw/. Every existing test and build check passes unchanged, and the only changes to existing pages are those two.
Business-value: makes the content reachable (BR-001) while keeping the live platform as it is (CON-001)
Risk-class: standard
Risk-class-rationale: it changes two existing places seen by every visitor and every signed-in party
Smallest-viable-slice: one link in the section bar and one menu entry per role, plus the comparison evidence
Why-not-smaller: BR-001 requires both ways in; VER-005's comparison is what shows nothing else changed
Blast-radius: every visitor of the front page and every signed-in role's menu; a mistake shows on every page that carries the menu
In-scope: the "Learn" link in the front page's section bar; the new menu tab for komy, helper, supplier and pickup agrovet; the full existing suite and build checks run unchanged; the change comparison; the fee and money-path checks over the new module; the scope inspection
Out-of-scope: any other change to the front page, the menu, komy's back-office home or any existing page; any change to the build checks or existing tests; the launch-day wording switch (SLICE-009)
Fixed-decisions: ADR-008 ("Learn" and the menu tab open /learn/sw/, Swahili first, Q-069); ADR-013 and DEC-011 (link and tab show on every copy, production included, from this release, with no launch-day or environment condition); CON-001's exceptions as listed in the approved requirements
Delegated-choices: how the link and tab are added, as long as only those two existing places change; the tab's label, which joins the wordings list komy approves before launch (Q-072); icon and styling within the existing menu's pattern
Constraints: CON-001 (no existing test changes: see "Existing tests"; shared settings change only as far as the new pages need); CON-002 and RISK-003 (the existing no-fee and no-money-path checks stay in force and scan the new code and templates; never change them); CON-003 (no farm planner, plan, layout, dimensions or building specification)
Permissions-and-dependencies: none
Migration: none
Rollout: in the same release as TASK-004 or later, never earlier (F-021)
Rollback: removing the link and the tab hides the feature without data loss
Observability: none
Documentation: the release notes say in plain words that from this release the "Learn" link, the tab and the empty reader pages are public on every copy, production included (DEC-011), and that nothing is entered or approved on production before launch (Q-055)
Open-questions: none

### Acceptance criteria
| AC | Criterion | Verification | Environment | Fixtures | Tolerance | Method | Evidence owner |
| --- | --- | --- | --- | --- | --- | --- | --- |
| AC1 | GET / with no session shows a "Learn" link to /learn/sw/ in the front page's existing section bar, beside the existing section links; following it with no session returns the Swahili reader root with 200 and no sign-in prompt | VER-013 | test environment | none beyond the existing test data | exact | automated test | tester (building team) |
| AC2 | A page carrying the main menu, opened as made-up komy (after the second factor), helper, supplier and pickup agrovet, shows the new tab opening /learn/sw/ for every role; every existing menu entry keeps its label, address and order | VER-013 | test environment | made-up accounts for the four roles | exact | automated test | tester (building team) |
| AC3 | On the final branch, python -m pytest --create-db passes every test and build check that exists at Base-sha; git diff --diff-filter=MDR --name-only caa931d839459d1e98657627053669b0752766c0 HEAD -- tests/ lists nothing (no existing test file modified, deleted or renamed), and the build-check module is unchanged | VER-005 | continuous test run on the execution repository | the existing synthetic test data | zero failures; empty listing | automated test run plus the listed git command | tester (building team) |
| AC4 | The comparison git diff --name-only caa931d839459d1e98657627053669b0752766c0 HEAD shows that existing files changed only for the "Learn" link, the menu tab, and the routing and settings entries the new module needs, each hunk explained in the evidence; no change to SMS texts, the SMS catalogue, rules, switches, the existing academy app, the tips table, existing migrations, deploy files, the CI workflow or the behaviour of shared middleware on existing pages | VER-005 | the execution repository at the final commit | none | zero unexplained changes to existing files | reviewer inspection of the diff | tester (building team), with reviewer inspection |
| AC5 | With the new module installed, the existing no-fee and no-money-path build checks return no violation; the evidence shows the new module's code, templates and reader wording catalogue lie inside the folders those checks scan; no field of any new model has a fee, commission or subscription name; no reader wording states a komy fee, charge or subscription | VER-012 | test environment | none | zero violations | automated build checks plus inspection of the wording catalogue | tester (building team) |
| AC6 | No page delivered in this slice takes farm inputs or produces a farm plan, layout, drawing, dimension or building specification, and the packet prescribes none | VER-009 | test environment and this packet | none | zero findings | reviewer inspection | reviewer (building team) |

## TASK-006 - Release checks: page weight, komy's tablet run, made-up data on test copies, production publishes nothing
Owning-gate: 6
Links: SLICE-001, OUTCOME-001, BR-001, NFR-001, NFR-002, CON-004, RISK-109, ADR-013
Verification: VER-002, VER-006, VER-007, VER-110
Problem: Some promises can be shown only on a running copy and by komy: real first-load page weight, publishing from the tablet alone, test copies holding made-up data only, and production publishing nothing before launch.
Actor: the building team's tester; komy as product-owner, on the tablet
Outcome: recorded evidence, for the release carrying this slice, that the reader pages stay within 100,000 bytes on first load, that komy can do every publishing step on the tablet with no PC, that test copies hold made-up items only, and that production lists nothing.
Business-value: confirms OUTCOME-001's path works in komy's real conditions and that RISK-109's check is in place from the first release
Risk-class: routine
Risk-class-rationale: checks and records only; no code beyond any measurement script
Smallest-viable-slice: one measurement on a test copy, one tablet run by komy, one inspection of each running test copy, one production check per release before launch
Why-not-smaller: each check covers a different must or should requirement that automated tests cannot show alone (NFR-001, NFR-002, CON-004, BR-001 with RISK-109)
Blast-radius: none beyond the test copy used and the production check, which only reads
In-scope: the four checks and their evidence
Out-of-scope: komy's manual review of the first real items (VER-004 manual part, SLICE-009); the day-8 log inspection (SLICE-002); the video steps of the tablet check (SLICE-003); entering anything on production
Fixed-decisions: ADR-013 and DEC-011 (production behaves like every copy; no go-public step); Q-055 (nothing entered or approved on production before launch)
Delegated-choices: which test copy is used (local, staging or hosted staging), as long as it holds made-up data only; the measurement tool, as long as it counts transferred bytes with an empty cache, all subresources included
Constraints: CON-004 (made-up items only on every test copy); NFR-002 (0 steps need a PC); RISK-109 (VER-110 at every production release before launch)
Permissions-and-dependencies: none
Migration: none
Rollout: run on the release that carries TASK-001 to TASK-005, and VER-110 again at every later release to production before launch
Rollback: none
Observability: none beyond the recorded evidence
Documentation: the evidence records, with dates
Open-questions: none

### Acceptance criteria
| AC | Criterion | Verification | Environment | Fixtures | Tolerance | Method | Evidence owner |
| --- | --- | --- | --- | --- | --- | --- | --- |
| AC1 | On a test copy, first-load transferred bytes with an empty cache, all subresources included, for the blog list, one article, the academy list, one written lesson and the privacy note, each in both languages, are recorded and each is 100,000 bytes or less | VER-006 | test copy with made-up items | made-up items, including one article at the approval weight limit | 100,000 bytes per page; any page over it fails | measurement of transferred bytes, recorded as a table | tester (building team) |
| AC2 | komy, alone on the tablet with no PC, on a test copy: signs in with the phone code and authenticator, opens the content back office by its address or bookmark, writes a made-up article in both languages with an outside link, previews it, approves it with the four confirmations, opens it on the reader pages, edits it and sees it leave the reader pages, approves it again, withdraws it and sees it gone; each step is recorded as done, or the step where komy got stuck is recorded in komy's own words | VER-007 | test copy with made-up items | one made-up article written by komy during the check | 100% of steps complete; 0 steps need a PC | manual check by komy | product-owner |
| AC3 | Every test copy that runs this release holds made-up data only and no real blog or academy content, and every fixture and piece of evidence in this slice uses made-up names, numbers and addresses | VER-002 | each running test copy; the execution repository | none | zero real items or real personal data | inspection | tester (building team) |
| AC4 | At each release of this slice to production before launch: if production runs, a recorded check, with the date and release, that the production content back office lists no approved item and that the production blog and academy lists in both languages are empty, with anything found withdrawn at once by komy and recorded; if production does not run yet, the evidence records that with the date | VER-110 | production, before launch | none | zero approved items on production before launch | recorded check | product-owner |
