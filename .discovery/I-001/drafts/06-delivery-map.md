# Delivery map

> Author: delivery slicer. Slices are vertical: each delivers an actor outcome
> or tests a critical assumption end to end, and carries its own data,
> security, observability, migration, rollout, and verification work. Task
> detail exists only for the Now slice, and only in the execution handoff.
> The number of `Horizon: now` slices may not exceed the project WIP limit.
> The product owner orders slices; the delivery representative confirms
> feasibility. This team does not dictate estimates.
>
> Inputs: approved requirements v017
> (sha256:dadaef86f87ffa1ed02f386fc4929e2fc80b8f21eaae9cb8d9adc7654c969259),
> approved design v008
> (sha256:e8fba84262f885d8de1bd919b65b6e6f5336dc189c9cc12712c932f405a5ad03,
> approved by komy as architect and risk-owner, RISK-110 and RISK-111
> accepted at that approval), decided DEC-001 to DEC-013, reviews design-003
> (PASS, low findings F-023, F-024, F-025 carried below), design-005 (PASS),
> design-008 (PASS, with the pass note on the "about 51 / 30 pixels"
> tolerance taken up in SLICE-001) and readiness-014 (NOT READY, F-024: the
> signed-in top bar and menu work went beyond the approved baselines, now
> settled by CON-001's fourth exception and ADR-014). WIP limit: 1 Now slice
> (`pex.config` `wip_active_slices=1`). Execution repository base when this
> map was first cut: caa931d839459d1e98657627053669b0752766c0; see
> "Repository drift" at the end. This revision (v005 candidate) changes the
> approved map v004 only because SLICE-001 is built and merged and komy
> reopened Gate 5 on 2026-12-08 to make SLICE-002 the Now slice
> (invalidation of delivery v004 and handoff v015, "Yes, reopen for
> SLICE-002 (Recommended)"); requirements v017 and design v008 are
> unchanged. See "Changes for the SLICE-002 reopen" at the end. The earlier
> change records for v013 and v005 and for v017 and v008 are kept above it
> unchanged.
>
> Standing rules that bind every slice: made-up data only on every copy we
> build or test (CON-004); no SMS-provider, payment, credit-bureau or
> messaging-app integration (CON-002; komy's notices and log-age alerts use
> the platform's existing alert function, which is not a new integration);
> existing tests and build checks unchanged unless the execution packet
> explicitly allows a test change (CON-001); existing pages change only
> within CON-001's four exceptions, the fourth being the shared signed-in top
> bar and menu layout bounded by CON-001 (a) to (f) and ADR-014, delivered in
> SLICE-001 only. No later slice adds a menu item (CON-001 (d) allows only the
> Learn tab), so ADR-014's measured widths stay valid for the whole map; a
> later need for a menu item or a top-bar change is a Gate 2 matter, not
> slice work. Nothing in this map reopens a requirement, decision or design
> choice; where a slice depends on something the design does not yet state,
> it says so and names the stop condition.
>
> Not designed in: Q-074 (an optional back-office reminder on production
> before launch, "anything you approve here is public at once"). It stays an
> open, non-blocking product-owner question and no slice builds it. If komy
> later says yes, it becomes a requirements change, not slice work.

## Done
Done slices keep their id and order number so earlier packets and building
records still trace to them. The toolkit's slice horizons are only now,
next and later, and SLICE-001 is the only slice that links BR-004, FR-003,
FR-013, CON-002, CON-003, RISK-001, RISK-002, RISK-003, RISK-015, RISK-107,
RISK-110, RISK-111, RISK-201 and ADR-014. So its slice record below is kept
in full, with `Horizon: later` only because no "done" value exists, and a
`Done:` field saying so. It is not later work and gets no packet.

### SLICE-001 (order 1) - komy publishes a two-language written article or lesson, and anyone reads it free, without signing in, leaving no trace: done
Built under handoffs v002 to v015 (each approved by komy) as building-team
tasks T-001 to T-010, all at status done with their records in
`.agent-pipeline/tasks/T-001.md` to `T-010.md`, merged to
solaeg-art/kenya-poultry main. The last two pieces were the small-screen
top bar and menu (T-009, packet TASK-009, pull request 9, merge 13e123c)
and the written-items cards on phones (T-010, packet TASK-010, pull request
10, merge 8888047). The closing release check (T-008, packet TASK-006) then
passed AC2, the repeated VER-007 run, at 320, 768 and 1280 pixels on a test
copy of 8888047 (Run 4, 2026-12-04, review PASS), so the three
SLICE-001-internal dependency rows of map v004 are closed. komy's top-bar
overhang at 1280 pixels measured 51.453 CSS pixels; komy as product-owner
raised the limit to 51.5 for it (Q-090), so the stop route of ADR-014 was
used once and answered, and nothing else changed.

Still binding after it is done: Q-080 (a). SLICE-001 may run on production
or on any internet-reachable copy, the hosted test copy included, only
together with or after SLICE-002 on that same copy. This is one reason
SLICE-002 is Now.

## Now
**SLICE-002 - Our own logs forget readers' internet addresses within 7
days.**

Why now: komy moved the Now slice here when reopening Gate 5 on
2026-12-08; it was already next in the approved order (order 2), so no
order changes. Three facts make it the right next slice. (1) Its proof,
SPIKE-003, needs 8 calendar days on the hosted test copy, and its result can
rule out a production host (Q-073), so it should start early. (2) Under
Q-080 (a) SLICE-001, now built, may not run on the hosted test copy or
production until SLICE-002 runs on that same copy. (3) I-002's TASK-010
(hosted log inventory and timing) waits until this slice's log deletion is
merged and running on the hosted test copy (I-001 Q-080 (a); I-002 Q-101
A; I-002 handoff v014 TASK-010 precondition). The slice changes no page and
adds no menu item, so ADR-014 and CON-001's fourth exception are not
touched.

Why SLICE-001 went first (map v001 to v004) is recorded in the approved
baselines and is not repeated here.

## Next
Ordered at outcome level by the product owner's review (proposal below;
order 3 to 8, unchanged from map v004). All of SLICE-002 to SLICE-008 must
be done before launch day (SLICE-009). Their order is a proposal for komy
to confirm.

3. SLICE-003 - Readers watch komy's training videos only after tapping play
   (SPIKE-001 first: a yes/no test on Android Chrome, run by the building
   team; a "no" needs a new decision from the data-owner before the rest of
   the slice).
4. SLICE-004 - komy adds photos to an article or lesson, and readers see them
   with no hidden location data.
5. SLICE-005 - komy sees anonymous visit counts per page per day and per month.
6. SLICE-006 - komy shows chosen SMS tips in the web academy without changing
   them.
7. SLICE-007 - After a database restore, nothing komy withdrew comes back
   public.
8. SLICE-008 - komy can sign in and withdraw an item during an SMS outage,
   using a practised step-by-step guide.

## Later
9. SLICE-009 - Launch day: the pages go public for real readers with honest
   wording, and komy reads the 3-month target. Outcome: on the day komy
   switches the real platform on, the link reads "Join group buying", the
   privacy note states the real host period, production held nothing before
   launch, and komy can judge 100 visits a month over the first 3 months.
   Hypothesis it tests: OUTCOME-001's target (100 page visits a month) is
   reachable with the content komy prepares before launch. This slice cannot
   be scheduled until the platform's own launch preconditions and the
   production host (CON-006, unknown) are known.

SLICE-001's record below also carries `Horizon: later`, only because the
toolkit has no "done" horizon (see "Done"); it is finished work, not later
work.

## Dependencies and decoupling
| Dependent slice | Depends on | Why | How to decouple |
| --- | --- | --- | --- |
| SLICE-003 to SLICE-007 | SLICE-001 (done) | They add to the content module, reader layout, approval and fingerprint that SLICE-001 built | Met: SLICE-001 is merged on main (8888047 and later). SLICE-002 and SLICE-008 never needed it, except that ADR-005 places SLICE-002's daily log-age job in the content module, which now exists |
| SLICE-001 on the hosted test copy, production or any internet-reachable copy | SLICE-002 running on that same copy (Q-080 (a)) | The privacy note promises 7-day log deletion, which only SLICE-002 delivers | None: komy chose (a) over accepting the gap or changing the note. Deploying SLICE-002 to a copy brings SLICE-001 with it in the same image, which (a) allows |
| I-002 TASK-010, hosted log inventory and timing (outside this initiative) | SLICE-002's log deletion merged and running on the hosted test copy (I-002 Q-101 A; I-002 handoff v014 TASK-010 precondition) | I-002's hosted checks must see the same log limits the platform will run with | I-002 Q-101 B (move those checks to I-002 SLICE-005's hosted sitting) was offered and komy declined it. This map does not change for it; it only makes SLICE-002 the Now slice |
| SLICE-002 log-age alert | Existing alert function and worker heartbeat | ADR-005 raises the existing alert | None needed: both exist at the base SHA (SRC-047), and re-read at 5c2df1c the alert record (`apps/core/models.py`) and the heartbeat job are unchanged; the worker's job list only gained I-002's hourly planner sweep |
| SLICE-002 proof (SPIKE-003, VER-002 day-8 inspection) | 8 calendar days on the hosted test copy with made-up addresses | The deletion must be shown to work on a quiet copy | None inside the slice; the build and VER-104's build tests do not wait for it, only the slice's close does |
| SLICE-001 closing check and small-screen work (map v004 rows) | - | Closed: T-009 and T-010 merged, T-008 AC2 passed at 320, 768 and 1280 pixels, ADR-014's overhang stop answered by komy (Q-090) | Not needed any more |
| SLICE-003 video play | SPIKE-001 result | ADR-004 holds only if YouTube plays with an origin-only referrer on Android Chrome | If SPIKE-001 fails, the rest of SLICE-003 stops; DEC-004 Option C (link out to YouTube) needs a superseding DEC from the data-owner; SLICE-004 to SLICE-008 continue unaffected |
| SLICE-004 pictures | SPIKE-002 result; Pillow as the one new dependency (DEC-006) | Memory and page weight must be measured before the upload view is trusted | If SPIKE-002 shows more than the expected memory, the slice stops and returns to Gate 4 (Capacity, ADR-006); SLICE-005 onward continue |
| SLICE-006 web-tip list title | Answer to the list-title question below (F-025) | The design does not say where a web tip's list title and date come from | Constrain the title to text already covered by the fingerprint and supplier check (see SLICE-006); komy's answer only picks among options that meet that constraint |
| SLICE-007 notices | The kinds of action that exist when it ships | Notices are sent for item withdrawal, approval-clearing edit, picture deletion and web-tip withdrawal (ADR-012) | SLICE-007 covers the actions that exist when it ships; if SLICE-004 or SLICE-006 ships after SLICE-007, that slice carries its own notice and the drill step for it. Before launch production holds no real content (Q-055, VER-110), so a withdrawal without a notice before SLICE-007 cannot republish real content |
| SLICE-007 notice behaviour | The existing alert function's dedupe and email-failure behaviour (F-023) | The design relies on two behaviours SRC-047 does not show | If either needs a change to the existing alert function, that is a change to existing behaviour (CON-001): stop and return to the lead for a Gate 4 decision |
| SLICE-009 | SLICE-001 to SLICE-008; the production host (CON-006); the platform's launch | VER-016 needs the real host; VER-109 needs every wording; VER-110 runs on production | None: launch is the integration point by definition. SLICE-008's rehearsal is not a launch condition (Q-064) |

## SLICE-001 - komy publishes a two-language written article or lesson, and anyone reads it free, without signing in, leaving no trace
Owning-gate: 5
Links: OUTCOME-001, BR-001, BR-002, BR-003, BR-004, BR-006, FR-001, FR-002, FR-003, FR-004, FR-005, FR-006, FR-007, FR-009, FR-013, FR-014, FR-016, NFR-001, NFR-002, NFR-003, CON-001, CON-002, CON-003, CON-004, RISK-001, RISK-002, RISK-003, RISK-006, RISK-007, RISK-008, RISK-015, RISK-107, RISK-109, RISK-110, RISK-111, RISK-201, ADR-001, ADR-008, ADR-010, ADR-011, ADR-013, ADR-014
Horizon: later
Order: 1
Done: yes - built and merged as building-team tasks T-001 to T-010 under handoffs v002 to v015; T-008 AC2 (VER-007) passed at 320, 768 and 1280 pixels on 8888047. Horizon reads later only because the toolkit has no done value; no packet will be written for this slice. The text below is the v004 record, kept unchanged as the description of what was built. Q-080 (a) still binds its rollout to internet-reachable copies (see "Done")
Actor-outcome: komy, signed in to the existing back office in a normal web browser on any device, writes a blog article or a written academy lesson in English and Swahili with the agreed light marks and outside links, sees the content rule, the no-building-measurements limit, the supplier limit and the current group-buying supplier names, ticks the four confirmations and approves; any visitor with no account opens /learn/sw/ or /learn/en/ from the front page's "Learn" link (signed-in roles from the new menu tab), reads the paginated lists and the item in either language, reaches the privacy note, and sees a "Group buying coming soon" link to the front page; nothing is stored about the reader and no cookie is set; an edit takes the item off the public pages until komy approves again; komy withdraws an item and the next request no longer shows it; every publishing step completes at 320, 768 and 1280 pixels with every control it uses on screen and no page scrolling sideways, because every signed-in role's top bar and menu fit phones and tablets (bottom menu below a switch-over width, tighter phone top bar) while computers keep the top menu as today plus the Learn tab.
Includes: Data: new content module with additive migrations only (items, approval records, the content fingerprint over everything readers see), existing tips, parties and other tables not altered; supplier names read only at approval behind the komy check and never stored with the item. Security: content back office behind the existing phone-code plus authenticator sign-in and the policy module's komy check, every other role refused (VER-003); renderer escapes everything except the agreed marks and allows only http and https links with noopener noreferrer (ADR-010); reader pages answer anything not published exactly like a missing address. Privacy: reader layout with no form and no form-protection token; reader views make no session writes, no policy role checks and no event calls (design "Existing logging and access rules"); zero Set-Cookie headers on every reader response signed out, and only the existing session cookie signed in (SPIKE-004 first, then VER-002); privacy note in both languages carrying Q-061's plain host sentence until VER-016's result is known. Page weight: 10 text-only entries per list page with the 120 and 200 character limits (VER-105); approval refused above 100 KB per page (VER-102). Group-buying link: shows the before-launch wordings in both languages on every copy (FR-009, VER-101 before-launch part); the launch-day setting and the "Join" wordings come in SLICE-009. Existing pages: only the new menu tab, the front page's "Learn" link and the shared signed-in top bar and menu layout change (CON-001 exceptions, the last bounded by (a) to (f) and ADR-014; see "Small-screen top bar and menu" below). Content back-office list on phones: the written-items list shows each article as a card with its details and links stacked (Q-086), inside the new content back office (design v008 "Delegated to implementation"; no CON-001 exception needed). Observability: content actions write events with record ids only, as tips do. Rollout: same image on every copy; reader pages, "Learn" link and tab are public from this release (DEC-011 Option B, ADR-013); test copies carry made-up items only; from the first release that reaches production, the VER-110 check that production lists no approved item. Rollback: redeploy the previous image; new tables stay unused; removing the link and tab hides the feature. Verification: VER-001, VER-002 (cookies, input fields, stored values, outside-link referrer, privacy note reachability, no event or access record of a page read, made-up data on test copies), VER-003 (item and role parts), VER-004 (automated four-confirmation part), VER-005 (existing tests and build checks from caa931d8 unchanged and passing; the page-by-page comparison with a running caa931d8 copy, one made-up account per role, at 320, 768 and 1280 pixels, on the named sample including one form-ending page per role scrolled to the bottom; menu items, order, labels, icons and destinations per CON-001 (d); at 1280 pixels the Learn tab and its measured overhang the only allowed difference, every label on one line), VER-006 (text pages), VER-007 (written-item steps: sign-in, writing, approval, edit and withdrawal, in the building team's tester's automated run in a standard web browser at 320, 768 and 1280 pixels on a test copy with made-up items, a step complete only if every control it uses is visible and within the screen width and no page it opens scrolls sideways; no hand run by komy; repeated in full after the small-screen work is merged), VER-009, VER-010 (written items), VER-012 (text and fee parts), VER-013, VER-101 (before-launch part), VER-102, VER-105, VER-108 (text and placement parts), VER-110.
Small-screen-top-bar-and-menu: Outcome: on a phone or a tablet, every signed-in role (komy, helper, supplier, pickup agrovet) sees its top bar and menu within the screen, with no sideways scrolling and no control under the menu, and komy's publishing steps work at 320 and 768 pixels; on a computer the top menu looks as it does today plus the Learn tab. Shape: the Gate 6 packet carries it as its own task in this slice (proposed TASK-009; the id is the packet's), separate from the release-check task whose run failed (TASK-006, building-team task T-008), and merged before T-008's AC2 is repeated. The written-items cards (Q-086) are content back-office layout already in this slice; the packet may put them in the same task or a sibling task, as long as both merge before that repeat. Fixed by ADR-014 and DEC-013 (not choices for the builder): the existing bottom menu below a switch-over width that is at least the widest role's measured need plus a classic vertical scrollbar (about 1143 pixels) and at most 1280 pixels; at 1280 pixels and wider, the bar and tabs as built at Base-sha 0fcc222 with one change only, every top-bar label on one line as at caa931d8; at phone widths the top bar tightened by layout only, nothing removed or reworded; room below the content at least the bottom menu's full height including the safe-area inset wherever it shows; both menus from the one per-role list, so items, order, labels, icons and destinations stay as at caa931d8, plus the Learn tab as built ("Learn", "doc" icon, last, /learn/sw/); only the shared base layout and shared styles change, with no page body, text, front page, pre-code sign-in page or existing test changed (CON-001 (e)). Delegated (design v008): the exact switch-over width inside that range, how the phone bar is tightened, and how the caa931d8 comparison copy is set up. Acceptance outcomes the packet's criteria must carry, all measured by the building team's tester, none judged by the builder: (1) every role's bar fits the screen (no sideways scrolling, nothing cut off, every label on one line) at the chosen switch-over width and at 1280 pixels, each measured on a page tall enough to scroll with a classic vertical scrollbar taking page width; any sideways scrolling is a failure, never a pass; (2) the bottom menu shows at 768 pixels and at every width below the switch-over width, and the top tabs at and above it; (3) at 320 and 768 pixels, CON-001 (f) holds on VER-005's sample against the same page at the same width at caa931d8, including the last control of each sampled page scrolled clear of the bottom menu; (4) at 1280 pixels the build measures and records every role's real overhang of the bar's content past its 64rem row, in CSS pixels as read, with method and screenshot. Overhang rule, with no silent tolerance (review design-008 pass note): the accepted figures are the ones komy accepted, 51 pixels for komy and 30 for helper (Q-088, Q-089, RISK-111), and 0 for supplier and pickup agrovet, which do not overhang at 0fcc222 (SRC-055). A reading at or below those figures passes. Any reading above them, by any amount, including a fraction of a pixel, and any reading the tester cannot state as one figure at or below them (for example readings that differ between runs or browsers), is not rounded, averaged or judged "about the same": the build stops and the question returns through the lead to the product-owner, who either accepts the measured figure or chooses a fallback (ADR-014). The packet may name a wider allowance only if the product-owner gives one in their own words before the packet is frozen; otherwise these figures are exact. The same stop route applies to every other ADR-014 stop case: no switch-over width up to 1280 pixels that passes (1); any role's bar not fitting at 1280 pixels; or keeping 1280 pixels as built needing any change other than one-line labels. Residual risks: RISK-110 (an unsampled page with its own fixed or floating element) and RISK-111 (the wide-screen overhang) accepted by komy as risk-owner at design v008 approval; nothing new is accepted here.
Carries: F-024 (review design-003, low): before relying on "komy's supplier read at approval needs no access-log entry", the execution planner reads the policy module's header at the base SHA and records what it says in the task evidence. If it states the rule, quote it. If it states nothing, the conclusion rests only on current behaviour (SRC-047 claim 2), and the packet says so. If it says supplier reads must be access-logged, execution stops and the lead returns the point to Gate 4 for the data-owner, because adding an access-log entry would change existing behaviour (CON-001).
Packet-watch: the front page's "Learn" link, the menu tab and the shared signed-in top bar and menu layout within CON-001 (a) to (f) and ADR-014 are the only existing-page changes allowed; for the top bar and menu change, CON-001 (e) allows no change to any existing test, so if an existing test at the base SHA asserts the exact menu or bar, execution must find a way that leaves it passing unchanged, or stop and return through the lead; for the other existing-page changes the earlier rule stands (the packet says explicitly whether a test may change, or execution leaves it passing unchanged). The front page and RISK-201's two-line "Sign in" bands stay as at Base-sha (ADR-014 changes no front page). Base-sha stays 0fcc222 unless the packet records a new one (read 2026-12-04: execution repository HEAD equals 0fcc222).
Dependencies: none
Not-applicable: CON-006 - own-log retention is delivered by SLICE-002 before launch, and this slice writes no client address on purpose; RISK-005 - visit counting is delivered by SLICE-005; RISK-009 - no video in this slice, see SLICE-003; RISK-010 - no YouTube content in this slice, see SLICE-003; RISK-013 - own-log retention is SLICE-002; RISK-016 - the restore drill extension is SLICE-007, and new tables already sit in the backed-up database; RISK-017 - pictures arrive in SLICE-004, although the consent confirmation is one of the four confirmations here; RISK-019 - the SMS-outage guide is SLICE-008; RISK-102 - own-log retention is SLICE-002; RISK-104 - the launch-day setting is SLICE-009, and this slice only shows the before-launch wording; RISK-105 - picture deletion arrives in SLICE-004; RISK-108 - the reader hold and notices are SLICE-007; NFR-005 - restore coverage of new content is SLICE-007; ADR-002 - web tips are SLICE-006; ADR-003 - counting is SLICE-005; ADR-004 - videos are SLICE-003; ADR-005 - own-log retention is SLICE-002; ADR-006 - picture re-encoding is SLICE-004; ADR-007 - picture storage and access are SLICE-004; ADR-009 - the launch-day setting is SLICE-009; ADR-012 - the reader hold is SLICE-007

## SLICE-002 - Our own logs forget readers' internet addresses within 7 days
Owning-gate: 5
Links: OUTCOME-001, BR-002, NFR-003, NFR-005, CON-006, RISK-013, RISK-102, ADR-005
Horizon: now
Order: 2
Actor-outcome: a reader's internet address is gone from every log the platform controls within 7 days on every copy we set up, and komy is alerted by the existing alert (email and SMS) if the deletion stops working; tests the critical assumption that a quiet copy really drops old lines (SPIKE-003, 8 days).
Includes: Data: no new stored data except the log-age status file; no access log or client-address field configured in Caddy, gunicorn or Django. Operations: journald log driver for every service, journal kept 5 days with daily files, a daily timer that rotates then vacuums and writes the status file, firewall logging off on hosts we set up, daily rotation of text log files, disk snapshots 7 days or less or not used (ADR-005, Q-054 allows the platform-wide change). Observability: daily worker job raises the existing alert if the oldest entry is over 6 days or the status file is missing or over 2 days old, and the existing heartbeat covers the job. Verification: SPIKE-003 on the hosted test copy with made-up addresses, VER-104, VER-002 day-8 inspection, NFR-003's log part. Rollout: deploy-file and host-setup change on each copy we run; komy as operator receives the alerts; production host choice must meet Q-073 (time-limited deletion with an age signal) or it cannot be chosen. Rollback: log settings revert independently of the application.
Packet-watch: from the 2026-12-08 drift read (see "Repository drift"); points for Gate 6, none of them changes this slice's outcome, links or order. (1) Existing tests now read `deploy/server/compose.yaml`: besides `tests/test_server_deploy_files.py` (present at 0fcc222), I-002's `tests/test_planner_concurrency.py` and `tests/test_planner_threads.py` parse the web service's gunicorn command line and assert that the file carries no `--threads`, `--timeout` or `GUNICORN_CMD_ARGS`. The journald log-driver change must leave all of them passing unchanged (CON-001), or the packet must say explicitly that a test may change. (2) I-002's planner app installs a log filter at start (`apps/planner/logs.py`, TASK-008) that removes internet addresses from Django's own log records platform-wide. It serves ADR-005's secondary aim but is not the time limit: SPIKE-003's day-0 inventory records what each store holds with the filter in place, and Caddy, gunicorn, kernel and firewall output are outside it. VER-104's "no client-address field configured in Django logging" still holds at 5c2df1c (the LOGGING setting is unchanged). (3) The hosted test copy is now updated from GitHub `main` through the browser console (`docs/runbooks/droplet-deploy.md`, added 2026-12-06), so deploying this slice there deploys everything on `main`, including SLICE-001 (allowed together with this slice by Q-080 (a)) and I-002's merged work, whose state on that copy is I-002's business. The host-setup part of this slice (journal drop-in, timer, firewall logging, status file) must be written into that runbook route as well as the PC route. (4) The platform's LOGGING comment says application logs are "kept 14 days by the host"; after this slice the host keeps 5 days (ADR-005), so the packet should say whether that comment and the runbooks are corrected in this slice. (5) Base-sha: MANIFEST.md still records 0fcc222; execution repository HEAD, local `main` and `origin/main` are 5c2df1c33439b992c7eb8421dfcf0308b7bd21fc (read 2026-12-08). The packet records the base it actually uses; the lead updates the manifest.
Dependencies: none
Not-applicable: RISK-005 - counting is SLICE-005; CON-004 - this slice adds no data the pages involve beyond what SLICE-001 already carries; RISK-009 - YouTube is SLICE-003; RISK-017 - pictures are SLICE-004; RISK-105 - picture backups are covered in SLICE-004 and SLICE-007; RISK-107 - reader-response cookies and records are SLICE-001; ADR-003 - counting is SLICE-005; ADR-004 - videos are SLICE-003; ADR-007 - picture storage is SLICE-004; ADR-012 - the reader hold is SLICE-007; RISK-016 - content backup coverage is SLICE-007

## SLICE-003 - Readers watch komy's training videos only after tapping play
Owning-gate: 5
Links: OUTCOME-001, BR-002, BR-005, FR-002, FR-005, FR-007, FR-011, FR-012, FR-016, NFR-001, NFR-002, NFR-004, CON-001, CON-005, RISK-008, RISK-009, RISK-010, RISK-011, RISK-012, RISK-101, RISK-109, ADR-001, ADR-004, ADR-008, ADR-011
Horizon: next
Order: 3
Actor-outcome: komy adds a YouTube video komy uploaded, with title, description, language and placement (academy or a blog post), watches it, confirms it was watched for supplier names and approves; a reader on phone data opens the video page, sees the title, description and the note that playing connects to YouTube, and nothing goes to YouTube until the reader taps play, after which the privacy-enhanced player plays.
Includes: Spike first: SPIKE-001 (privacy-enhanced embed with an origin-only iframe referrer on Android Chrome, run by the building team with no hand run on komy's tablet, 0 YouTube requests before the tap, what the player stores after play) with a yes/no result; on "no", stop and return to the lead for a superseding DEC (data-owner, DEC-004 Option C). Data: video fields join the content fingerprint, so any video change clears approval (Q-071, VER-108). Privacy: the play step is a separate page step; nothing from YouTube on the first page; page-level referrer policy stays same-origin. Wording: the FR-012 note in both languages joins the wording catalogue. Counting rule when SLICE-005 exists: the play step adds nothing. Verification: VER-014, VER-006 (video page, 0 YouTube bytes before the tap), VER-010 (language labels, one English and one Swahili video listed), VER-012 (watched-for-suppliers confirmation), VER-007 (the automated run at 320, 768 and 1280 pixels extended with adding a made-up test video), VER-110 at each production release before launch. Rollout and rollback: as SLICE-001; test videos are made-up uploads only.
Dependencies: SLICE-001
Not-applicable: RISK-005 - counting is SLICE-005, and the play step adds nothing to it; CON-004 - videos add no personal data the pages store; CON-006 - own-log retention is SLICE-002; RISK-004 - web tips are SLICE-006; RISK-013 - own-log retention is SLICE-002; RISK-017 - pictures are SLICE-004; RISK-102 - own-log retention is SLICE-002; RISK-105 - picture backups are SLICE-004 and SLICE-007; RISK-107 - reader-response cookies are handled in SLICE-001 and re-tested here through VER-014; ADR-002 - web tips are SLICE-006; ADR-003 - counting is SLICE-005; ADR-005 - own-log retention is SLICE-002; ADR-006 - picture re-encoding is SLICE-004; ADR-007 - picture storage is SLICE-004; ADR-010 - video fields add no new light marks beyond SLICE-001's renderer; ADR-009 - the launch-day setting is SLICE-009; ADR-013 - no go-public control is already in place from SLICE-001; RISK-003 - the renderer and its build-check exposure are settled in SLICE-001; RISK-001 - the content rule at approval is delivered in SLICE-001; RISK-002 - the content rule at approval is delivered in SLICE-001; NFR-003 - the no-trace scenario is SLICE-001, SLICE-002 and SLICE-005; RISK-201 - front-page Sign in wrap from SLICE-001's Learn link; this slice does not change the front page; ADR-014 - the shared signed-in top bar and menu change is delivered and measured in SLICE-001; this slice adds no menu item and changes no bar or menu (CON-001 (d)), and its steps run in the layout SLICE-001 leaves; RISK-110 - the bottom-menu room rule and VER-005's sample are SLICE-001's; this slice adds no page with its own fixed or floating element to the existing signed-in pages; RISK-111 - the wide-screen overhang comes from SLICE-001's Learn tab, and this slice adds nothing to the top bar

## SLICE-004 - komy adds photos to an article or lesson, and readers see them with no hidden location data
Owning-gate: 5
Links: OUTCOME-001, BR-002, FR-001, FR-004, FR-005, FR-015, NFR-001, NFR-002, CON-004, RISK-017, RISK-103, RISK-105, RISK-109, ADR-006, ADR-007, ADR-010, ADR-011
Horizon: next
Order: 4
Actor-outcome: komy uploads a photo (for example one taken on komy's tablet) to an item, adds a caption in each language, places it with a picture mark, confirms that every recognisable person agreed, and approves; readers see a small re-encoded picture with no location or other hidden data; a picture of a draft, withdrawn or changed item, or a deleted picture, answers like a missing address; komy can delete a picture at once.
Includes: Spike first: SPIKE-002 (re-encode a tablet photo: no metadata left, page within 100 KB, under 5 seconds, peak memory against the 100 MB expectation through the in-memory upload handler). Dependency: Pillow, the one new runtime dependency (DEC-006), named in the packet's permissions and dependencies. Security: upload only in the content back office; 15 MB cap in that view's own in-memory upload handler, shared upload settings unchanged; JPEG and PNG only with pixel caps; the original is never stored, even on disk. Data: pictures in the existing database (DEC-007) beside their item; picture list and caption hashes join the fingerprint, so adding, replacing or removing a picture clears approval (Q-071). Access: the "Picture access" rule and no-store kept (ADR-007). Privacy: agreement recorded only as komy's confirmation on the approval record, no name of the person pictured stored (Q-050 stays open with the data-owner). Verification: VER-002 (no location data in published picture files), VER-106, VER-102 and VER-006 (article with pictures), VER-108 (picture parts), VER-007 (the automated run at 320, 768 and 1280 pixels extended with adding a made-up picture), VER-110 at each production release before launch. Rollout and rollback: as SLICE-001; made-up photos without real people on test copies.
Dependencies: SLICE-001
Not-applicable: RISK-005 - counting is SLICE-005; CON-006 - own-log retention is SLICE-002; NFR-005 - restore coverage of pictures is checked in SLICE-007's drill; RISK-009 - YouTube is SLICE-003; RISK-013 - own-log retention is SLICE-002; RISK-016 - restore coverage is SLICE-007; RISK-102 - own-log retention is SLICE-002; RISK-107 - reader-response cookies are SLICE-001 and re-tested here by VER-106; ADR-003 - counting is SLICE-005; ADR-004 - videos are SLICE-003; ADR-005 - own-log retention is SLICE-002; ADR-013 - no go-public control is in place from SLICE-001; ADR-001 - the content module exists from SLICE-001; ADR-009 - the launch-day setting is SLICE-009; ADR-002 - web tips are SLICE-006; ADR-012 - the post-restore step for picture deletions is SLICE-007, or this slice if it ships later; NFR-003 - the no-trace scenario is SLICE-001, SLICE-002 and SLICE-005; RISK-001 - the content rule at approval is SLICE-001; RISK-002 - the content rule at approval is SLICE-001; RISK-008 - the supplier check is SLICE-001 and captions are added to its fields here through FR-016's rule; RISK-006 - withdrawal is SLICE-001; RISK-015 - the sign-in is unchanged from SLICE-001; RISK-003 - the renderer is SLICE-001; ADR-014 - the shared signed-in top bar and menu change is delivered and measured in SLICE-001; this slice adds no menu item and changes no bar or menu (CON-001 (d)), and its picture step runs in the layout SLICE-001 leaves; RISK-110 - the bottom-menu room rule and VER-005's sample are SLICE-001's; the upload page is in the new content back office, covered by VER-007's step here

## SLICE-005 - komy sees anonymous visit counts per page per day and per month
Owning-gate: 5
Links: OUTCOME-001, BR-002, FR-010, NFR-003, RISK-005, ADR-003
Horizon: next
Order: 5
Actor-outcome: komy opens the counts page in the back office in a normal web browser and sees, per reader page and per Africa/Nairobi day, how many times it was opened by a browser that was not a robot and not signed in as komy, reloads and signed-in helpers included, with month totals and zero-count days marked; nothing else about the visit is stored.
Includes: Data: one counter row per page key and day, language-neutral, a number only; no event or access log used. Rules: GETs of lists, item pages and the privacy note; robot list kept in one place with a test; the play step adds nothing. Failure: a failed counter write logs a warning naming only the page key and never fails the page. Privacy: NFR-003 scenario with 100 scripted visits from 10 made-up addresses, stored data inspected for 0 occurrences. Verification: VER-011 (automated part), VER-002 (count totals, nothing else stored), VER-007 (the automated run at 320, 768 and 1280 pixels extended with reading the counts). Rollout and rollback: as SLICE-001; counts exist from this release only, so the 3-month target window (from launch) is not affected.
Dependencies: SLICE-001
Not-applicable: CON-004 - counts are anonymous and add no personal data; CON-006 - own-log retention is SLICE-002; NFR-005 - restore coverage of counts is checked in SLICE-007's drill; RISK-009 - YouTube is SLICE-003; RISK-013 - own-log retention is SLICE-002; RISK-016 - restore coverage of counts is SLICE-007; RISK-017 - pictures are SLICE-004; RISK-102 - own-log retention is SLICE-002; RISK-105 - picture backups are SLICE-004 and SLICE-007; RISK-107 - reader-response cookies are SLICE-001, and counting must keep them at zero, re-tested here by VER-002; ADR-004 - videos are SLICE-003; ADR-005 - own-log retention is SLICE-002

## SLICE-006 - komy shows chosen SMS tips in the web academy without changing them
Owning-gate: 5
Links: OUTCOME-001, BR-005, BR-006, FR-002, FR-005, FR-006, FR-007, FR-008, FR-016, NFR-002, CON-001, RISK-004, RISK-106, RISK-109, ADR-002, ADR-008
Horizon: next
Order: 6
Actor-outcome: komy opens an existing SMS tip in the content back office, sees its English and Swahili web texts exactly as readers will (stop line removed), the rules and the supplier names, ticks the four confirmations and approves it for the web; readers see it in the web academy whatever the SMS tips switch says; komy can withdraw the web approval, and the tip's SMS approval, texts and sending never change; any later tip text change clears the web approval.
Includes: Data: a web-approval record bound to a fingerprint of the tip's two texts; the tips table and the SMS tips area are not altered; read-only access to tip texts. Rules: refused if either web text is empty or names a supplier, or the fingerprint changed since the page was opened. List entries: summary from the web text under the design's cut rule. Verification: VER-008 (switch off and on, SMS approval unchanged, existing SMS tips tests unchanged), VER-012 (tip part), VER-108 (tip text change clears, SMS approval action does not), VER-003 (web-tip withdrawal), VER-007 (the automated run at 320, 768 and 1280 pixels extended with web-approving a made-up tip), VER-110 at each production release before launch (no web-approved tip on production). Rollout and rollback: as SLICE-001; test copies use made-up tips only.
Carries: F-025 (review design-003, low): the design does not say where a web tip's list title and date come from. Constraint for this slice: the title shown in lists must come from the tip's two web texts already covered by the tip fingerprint, the supplier check and the both-languages rule, or else be brought under all three; it must never come from another tip field (for example an internal name or code). The date is a reader-visible fact and must not reveal anything about readers. komy's answer to the list-title question picks among options that meet this constraint; the packet for this slice records it.
Dependencies: SLICE-001
Not-applicable: RISK-005 - counting is SLICE-005; RISK-003 - tip texts are data, not code or templates, so the build checks do not scan them; RISK-008 - tips have no video, and the text supplier check is FR-016 here; RISK-010 - no YouTube content in tips; RISK-001 - the content rule at approval is SLICE-001 and is applied to tips through FR-005; RISK-002 - as RISK-001; RISK-006 - item withdrawal is SLICE-001, and web-tip withdrawal is FR-006 here; RISK-015 - the sign-in is unchanged from SLICE-001; RISK-019 - the SMS-outage guide is SLICE-008; RISK-108 - the post-restore step for web-tip withdrawals is SLICE-007, or this slice if it ships later; NFR-001 - tip pages are text only and measured with SLICE-001's checks; CON-002 - no new money path or integration; CON-005 - tips have no video; ADR-001 - the content module exists from SLICE-001; ADR-003 - counting is SLICE-005; ADR-004 - videos are SLICE-003; ADR-007 - tips have no pictures; ADR-006 - tips have no pictures, so no re-encoding; ADR-009 - the launch-day setting is SLICE-009; ADR-010 - tip texts are shown as plain web text, not through the light marks; ADR-011 - tips use their own fingerprint under ADR-002; ADR-012 - the reader hold is SLICE-007; ADR-013 - no go-public control is in place from SLICE-001; RISK-007 - the group-buying link is SLICE-001; RISK-201 - front-page Sign in wrap from SLICE-001's Learn link; this slice does not change the front page; ADR-014 - the shared signed-in top bar and menu change is delivered and measured in SLICE-001; this slice adds no menu item and changes no bar or menu (CON-001 (d)), and its steps run in the layout SLICE-001 leaves; RISK-110 - the bottom-menu room rule and VER-005's sample are SLICE-001's; this slice adds no page with its own fixed or floating element to the existing signed-in pages; RISK-111 - the wide-screen overhang comes from SLICE-001's Learn tab, and this slice adds nothing to the top bar

## SLICE-007 - After a database restore, nothing komy withdrew comes back public
Owning-gate: 5
Links: OUTCOME-001, BR-001, BR-003, FR-006, NFR-005, RISK-016, RISK-105, RISK-108, ADR-007, ADR-012
Horizon: next
Order: 7
Actor-outcome: komy receives a notice (email at once, SMS queued) for every item withdrawal, approval-clearing edit, picture deletion and web-tip withdrawal; after a restore the operator switches on the reader hold before the web process starts, readers see "temporarily unavailable" and nothing is counted, komy re-applies each noticed action from the back office (helped by a list of approvals made after the restore point) and releases the hold; items, pictures, approvals, web approvals, counts and the launch-day setting all come back with the platform's existing backups.
Includes: Data: one reader-hold record per copy, switched on by one command in the existing restore shell step, released by komy (audited). Notices: sent after commit through the existing alert function, holding the kind of action, the item's short code and title and the time, no personal data; an email failure never undoes the change and shows "notice email not sent" in the back office. Runbook: the existing restore runbook gains the hold and re-application steps. Verification: VER-015 and VER-107 in the restore drill's throwaway databases with made-up data, NFR-005 (100% of new content and counts back, no reader address in any backup). Rollout: before launch; if SLICE-004 or SLICE-006 ships after this slice, it adds its own notice and drill step.
Carries: F-023 (review design-003, low): (1) every notice is unique per action and is never deduplicated by the alert function's dedupe window: two withdrawals or deletions close together each produce their own notice; (2) the SMS is queued even when the email fails. VER-107's drill run includes two notices sent close together and an SMS after a forced email failure. The execution planner first checks at the base SHA how the existing alert function treats its dedupe key and an email error. If meeting (1) or (2) needs any change to the existing alert function, that changes existing behaviour (CON-001): execution stops and the lead returns the point to Gate 4.
Dependencies: SLICE-001
Not-applicable: RISK-005 - counting is SLICE-005, and the drill only checks that counts come back; CON-001 - the only existing-area change is the restore runbook text, and no existing behaviour, test or rule changes; CON-004 - the drill uses made-up data and notices hold no personal data; RISK-006 - delivered through withdrawal in SLICE-001 and the guide in SLICE-008; RISK-015 - the sign-in is unchanged; RISK-019 - the SMS-outage guide is SLICE-008; RISK-109 - early approval on production is checked by VER-110 in the publishing slices; NFR-001 - no reader page weight change; NFR-002 - re-application uses the same back-office actions checked in earlier slices; ADR-001 - the content module exists from SLICE-001; ADR-002 - web-tip records are SLICE-006; ADR-003 - counting is SLICE-005; ADR-005 - log retention is SLICE-002, and snapshots are covered there; ADR-011 - the fingerprint is SLICE-001; ADR-013 - the hold is a restore safeguard, not a go-public control; RISK-017 - picture consent is SLICE-004; RISK-103 - uploads are SLICE-004; RISK-201 - front-page Sign in wrap from SLICE-001's Learn link; this slice does not change the front page; ADR-014 - the shared signed-in top bar and menu change is delivered and measured in SLICE-001; this slice adds no menu item and changes no bar or menu (CON-001 (d)), and the reader hold and re-application use pages and layout that already exist; RISK-110 - the bottom-menu room rule and VER-005's sample are SLICE-001's; this slice adds no page with its own fixed or floating element to the existing signed-in pages; RISK-111 - the wide-screen overhang comes from SLICE-001's Learn tab, and this slice adds nothing to the top bar

## SLICE-008 - komy can sign in and withdraw an item during an SMS outage, using a practised step-by-step guide
Owning-gate: 5
Links: OUTCOME-001, BR-003, FR-017, RISK-006, RISK-019
Horizon: next
Order: 8
Actor-outcome: if sign-in texts stop arriving, komy follows a step-by-step guide alone, on any device, to do the host-console step, signs in to the back office and withdraws an item; nothing from the real server is ever shown to a Claude session; komy has practised it once on a test copy with made-up data and the result is recorded.
Includes: Documentation: the guide is a building-team deliverable written by a Claude session before launch, asking for no server output to be shared; if komy gets stuck, publishing and withdrawal wait until the sign-in texts work again. Verification: VER-017 (komy practises once, alone, on any device, on a test copy; finished or stuck, and where, recorded by komy as product-owner). Not a launch condition (Q-064); the untested real-server part and a missed practice are the accepted residual parts of RISK-019. No code change; no change to the existing back-office sign-in or its recovery runbook beyond adding the new guide.
Dependencies: none
Not-applicable: RISK-005 - counting is SLICE-005; RISK-015 - the sign-in itself is unchanged; RISK-108 - the restore case is SLICE-007; ADR-001 - no content-module change; ADR-011 - no approval change; ADR-012 - the restore case is SLICE-007

## SLICE-009 - Launch day: the pages go public for real readers with honest wording, and komy reads the 3-month target
Owning-gate: 5
Links: OUTCOME-001, BR-001, BR-002, FR-009, FR-010, FR-014, CON-006, RISK-005, RISK-007, CON-001, RISK-104, RISK-109, ADR-001, ADR-009, ADR-013
Horizon: later
Order: 9
Actor-outcome: on the day komy switches the real platform on, komy sets the launch-day setting and the link reads "Join group buying" / "Jiunge na ununuzi wa pamoja" on production and then every copy; the privacy note states the hosting company's real log period (or Q-061's plain sentence); every fixed wording matches the one list komy approved; production held no approved item or web tip before launch; komy enters and approves the real items prepared on komy's own device; komy reads each month's total against 100 visits for 3 months.
Includes: Outcome and hypothesis level only; task detail waits for this slice's own packet. Expected content: launch-day setting and seeds (ADR-009, VER-103, VER-101 from-launch part), fixed-wordings list approval (Q-072, VER-109), the host period (VER-016, CON-006; needs the production host, which is unknown), the before-launch and launch-day production checks (VER-110, RISK-109), komy's review of the first real items (VER-004 manual part), and the target reading (VER-011, sponsor).
Dependencies: SLICE-001, SLICE-002, SLICE-003, SLICE-004, SLICE-005, SLICE-006, SLICE-007
Not-applicable: CON-004 - real items enter only at launch, under the rules built in earlier slices; NFR-005 - restore coverage is SLICE-007; RISK-009 - YouTube is SLICE-003; RISK-013 - own-log retention is SLICE-002 and the host part is FR-014 here; RISK-016 - restore coverage is SLICE-007; RISK-017 - pictures are SLICE-004; RISK-102 - own-log retention is SLICE-002; RISK-105 - picture backups are SLICE-004 and SLICE-007; RISK-107 - reader-response cookies are SLICE-001; ADR-003 - counting is SLICE-005, and this slice only reads the counts; ADR-004 - videos are SLICE-003; ADR-005 - own-log retention is SLICE-002; ADR-008 - addresses and the catalogue exist from SLICE-001, and this slice only approves the wordings; ADR-002 - web tips are SLICE-006; NFR-002 - setting the launch-day date is one back-office action in a normal web browser, not one of NFR-002's listed publishing steps, and is checked through VER-103; NFR-003 - the no-trace scenario is SLICE-001, SLICE-002 and SLICE-005; RISK-201 - front-page Sign in wrap from SLICE-001's Learn link; this slice does not change the front page; ADR-014 - the shared signed-in top bar and menu change is delivered and measured in SLICE-001; this slice adds no menu item and changes no bar or menu (CON-001 (d)), and the launch-day wording changes reader and front-page link text only; RISK-110 - the bottom-menu room rule and VER-005's sample are SLICE-001's; this slice adds no page with its own fixed or floating element to the existing signed-in pages; RISK-111 - the wide-screen overhang comes from SLICE-001's Learn tab, and this slice adds nothing to the top bar

## RISK-201 - "Sign in" shows on two lines at two in-between front-page widths
Owning-gate: 6
Links: CON-001, BR-001
Verification: VER-013, VER-005
Statement: At Base-sha 0fcc222 the signed-out front page's "Sign in" button shows on two lines (about 62 pixels high instead of 40, still wholly on screen, no sideways scroll) at 421 to 427 and 860 to 870 CSS pixels, where the pre-slice platform caa931d showed it on one line; caa931d wrapped at 320 to 354 instead, which the slice fixed (TASK-008 fixed the narrow-phone sideways scroll; TASK-006 goes ahead with this residual). The slice's "Learn" link moved the wrap, a cosmetic change to an existing page against CON-001 (lead's measurement, `.agent-pipeline/logs/T-007/sweep/signin-wrap-caa931d-vs-0fcc222.txt`).
Likelihood: high
Impact: low
Treatment: accept (cosmetic; owner's answer 2026-12-04 "Accept it for now (Recommended)", fixed later with other front-page work, TASK-006 goes ahead; fixed by a later front-page packet, pointer as written in the execution packet's "Approvals and residual-risk acceptance"); acceptance still to be recorded by the risk-owner with pex.sh risk accept
Acceptance-owner: risk-owner
Residual: yes

## Repository drift
Assessed read-only on 2026-11-29 against the base the design cites,
`caa931d839459d1e98657627053669b0752766c0` (MANIFEST.md "Base-sha").

| Ref | Commit | Relation to base |
| --- | --- | --- |
| Remote `main` (read with `git ls-remote origin`) | caa931d839459d1e98657627053669b0752766c0 | Equal to the base: no drift on the target branch |
| Local checkout HEAD, branch `ccr-647dda21-ltic1h` | 315ec4d183cbc7462bb1879853dd63a9d5f98ce9 | One commit after the base |
| Local `main` ref (not fetched since) | d2baaef26df502fcb076a48fd0f7b348ccc9073f | 17 commits behind the base (an ancestor); stale local ref, not drift |

Changed paths from the base to 315ec4d (`git diff --name-only`):
`docs/runbooks/droplet-deploy.md`, `docs/runbooks/hosted-staging.md`. The
commit records the repository rename to `solaeg-art/kenya-poultry` in two
runbooks for the hosted test copy. It touches no code, test, template,
setting, deploy file, the restore runbook or the back-office recovery
runbook, and none of the approved interfaces (reader addresses, play step,
YouTube embed, outside links, picture addresses, supplier read, tip texts),
constraints (CON-001 to CON-006) or the outcome. Verdict: **packet-only**.
At Gate 6 the packet records the base it actually uses and its target
branch, and never substitutes a SHA silently.

Points for Gate 6 (not blocking this map): the local clone's remote is
`solaeg-art/nakuru-poultry-platform`, while MANIFEST.md names
`https://github.com/solaeg-art/kenya-poultry`; from this session the new
address asked for credentials while the old one answered, so the packet's
`Repository` must be confirmed by the lead. The local `main` ref is stale;
the packet's base must be read from the remote `main` or a refreshed ref,
not from local `main`.

Re-read on 2026-12-04 for this revision (read-only): execution repository
`/home/user/nakuru-poultry-platform`, branch `main`, HEAD, local `main` and
`origin/main` all equal MANIFEST.md "Base-sha"
`0fcc222af75387d04d05afa60416f5526815fe63`; `git diff --name-only` from the
Base-sha to HEAD is empty, and `pex.sh check-drift I-001` reports that HEAD
matches the Base-sha. No drift.

Re-read on 2026-12-08 for this revision (read-only, for what SLICE-002
touches): execution repository `/home/user/nakuru-poultry-platform`, HEAD,
local `main` and `origin/main` all equal
`5c2df1c33439b992c7eb8421dfcf0308b7bd21fc`; MANIFEST.md "Base-sha" is
still `0fcc222af75387d04d05afa60416f5526815fe63`, and `pex.sh check-drift
I-001` reports DRIFT. First-parent merges since 0fcc222: pull requests 9
and 10 (I-001 SLICE-001, T-009 and T-010), 11 (sign-in fix), 12 and 13,
14 (I-002 SPIKE-002 reader) and 15 to 20 (I-002 TASK-004 to TASK-009).
`git diff --name-only 0fcc222 5c2df1c` lists 214 paths. Against what
SLICE-002 touches:

| Area SLICE-002 changes or relies on | Changed since 0fcc222? | Finding |
| --- | --- | --- |
| Deploy files `deploy/server/` (compose, Caddyfile, setup, update) and the image's gunicorn command | No | Unchanged; the journald driver, Caddy and gunicorn settings start from the same files ADR-005 was designed on |
| Django `LOGGING` in `config/settings/base.py` | No (the file changed only for the planner app, its database and router) | No access log or client-address field configured, as ADR-005 and VER-104 expect |
| Existing alert record and worker heartbeat (`apps/core/models.py`, `apps/core/jobs.py`) | Alert no; job list one added line | I-002's hourly `planner_sweep` joined the job list; adding a daily log-age job is still additive |
| Content module (`apps/content/`) | Yes, by SLICE-001's T-010 (written-items cards) | Exists, so ADR-005's daily job has its home |
| Django log records | Yes: new `apps/planner/logs.py` filter (I-002 TASK-008) | Removes addresses from Django's records; additive, does not replace the time limit (Packet-watch (2)) |
| Tests reading deploy files | Yes: new I-002 tests read `compose.yaml` | Must stay passing (Packet-watch (1)) |
| Hosted test copy runbook `docs/runbooks/droplet-deploy.md` | Yes: browser-console update from GitHub `main` | SLICE-002's host setup must fit this route (Packet-watch (3)) |
| Everything else (I-002 planner, reader, evidence files, front page and shared layout edits under I-002 ADR-015) | Yes | Touches no SLICE-002 interface, constraint or outcome |

Verdict for SLICE-002: **packet-only**. No changed path touches an
approved interface, constraint (CON-001 to CON-006) or outcome that
SLICE-002 delivers; the Gate 6 packet records base 5c2df1c (or the HEAD it
actually reads) and carries the Packet-watch points. Outside SLICE-002 and
not material to it: I-002's planner tab and front-page link and its
wide-screen tab tightening (`templates/web/_nav.html`, `_styles.html`,
`landing.html`, shown only while I-002's planner switch is on) change the
shared signed-in bar that ADR-014 measured. That change is governed by
I-002's own ADR-015; no I-001 slice adds a menu item, so this map is
unchanged, but the standing-rule sentence that ADR-014's measured widths
"stay valid for the whole map" holds only for the bar without the planner
tab.

## Changes for requirements v013 and design v005
Approved delivery map v002 was invalidated when komy dropped the tablet
publishing promise (requirements v013, SRC-048, SRC-049; design v005;
DEC-012 Option A keeps DEC-001 to DEC-010). Slices, order, horizons,
dependencies and outcomes are unchanged. Only the following changed.

| Item | Change |
| --- | --- |
| Inputs | Requirements v013 and design v005 with their hashes; DEC-001 to DEC-012; review design-005 |
| Now: why SLICE-001 is first | "works from the tablet" replaced by NFR-002's "normal web browser on any device", shown by the tester's automated VER-007 run at 320, 768 and 1280 pixels |
| Next item 3 (SLICE-003) and SLICE-003 Includes | SPIKE-001 is a yes/no test on Android Chrome run by the building team, not on komy's tablet (design v005 "Applying requirements v013", `03-options.md` SPIKE-001) |
| VER-007 placement | VER-007 is now one automated browser test by the building team's tester, at 320, 768 and 1280 pixels on a test copy with made-up items, with no hand run by komy (Q-083, Q-084). It stays split by slice as before: each publishing slice extends the same run with the step it adds (SLICE-001 sign-in, writing, approval, edit and withdrawal; SLICE-003 adding a video; SLICE-004 adding a picture; SLICE-005 reading the counts; SLICE-006 web-approving a tip). VER-007 is complete when SLICE-006 and SLICE-005 have added their steps. Because the run uses a test copy, it does not need a copy reachable from the internet, so in SLICE-001 it no longer waits for SLICE-002 (Q-080 (a) still governs any internet-reachable copy) |
| SLICE-001, SLICE-005 Actor-outcome | "from the tablet" replaced by "in a normal web browser" |
| SLICE-004 Actor-outcome | "a tablet photo" now "a photo (for example one taken on komy's tablet)"; the tablet is komy's situation, not a promise (requirements v013 "Not changed"). SPIKE-002's "tablet photo" stays: it is a test input (design v005) |
| SLICE-006 | NFR-002 moved from Not-applicable to Links: its scenario includes web-approving a tip, which this slice's VER-007 step checks; ADR-006 and ADR-009, which share NFR-002, recorded as Not-applicable with reasons |
| SLICE-008 Actor-outcome and Includes | The guide and the once-before-launch practice (VER-017) are "on any device", not the tablet (FR-017, Q-081) |
| SLICE-009 Not-applicable NFR-002 | Reason reworded: the launch-day setting is one back-office action in a normal web browser, not one of NFR-002's listed steps, checked through VER-103 (VER-103 never named the tablet) |
| Not changed on purpose | RISK-201 and "Repository drift" (records); SLICE-007's NFR-002 reason (already device-neutral) |

## Changes for requirements v017 and design v008
Approved delivery map v003 was invalidated when Gate 2 was reopened on
readiness-014 F-024: the small-screen signed-in top bar and menu work
(handoff v014's TASK-009) went beyond CON-001 as it then stood. Requirements
v017 added CON-001's fourth exception, bounded by (a) to (f), and reworded
NFR-002, VER-007 and VER-005; design v008 added ADR-014, RISK-110 and
RISK-111 under DEC-013 Option A. Slices, order, horizons, outcomes of
SLICE-002 to SLICE-009 and every other dependency are unchanged. Only the
following changed.

| Item | Change |
| --- | --- |
| Inputs | Requirements v017 and design v008 with their hashes; DEC-001 to DEC-013; reviews design-008 and readiness-014 |
| Standing rules | Existing pages change only within CON-001's four exceptions; the top bar and menu exception is delivered in SLICE-001 only; no later slice adds a menu item |
| Now: why SLICE-001 is first | Adds that the publishing run failed on the shared top bar and menu at 320 and 768 pixels, so the slice carries the ADR-014 change before the run is repeated |
| Dependencies | Three rows added inside SLICE-001: the repeat of T-008's AC2 waits for the small-screen work; VER-005 needs a running caa931d8 copy; ADR-014's measured conditions, with the stop route to the product-owner |
| SLICE-001 Links | RISK-110, RISK-111 and ADR-014 added |
| SLICE-001 Actor-outcome | Adds that every publishing step completes at 320, 768 and 1280 pixels with nothing off screen and no sideways scrolling, and what every signed-in role sees on phones, tablets and computers |
| SLICE-001 Includes | "Existing pages" names the third allowed change; the Q-086 written-items cards; VER-005 and VER-007 described as reworded in requirements v017, VER-007 repeated after the small-screen work |
| SLICE-001 new field Small-screen-top-bar-and-menu | The work as its own task in the Gate 6 packet (proposed TASK-009), its fixed and delegated parts from ADR-014 and design v008, four acceptance outcomes, and the overhang rule with no silent tolerance (51 pixels komy, 30 helper, 0 supplier and pickup agrovet; any higher or uncertain reading stops and returns to the product-owner), as asked in review design-008's pass note |
| SLICE-001 Packet-watch | Adds the top bar and menu exception and CON-001 (e)'s no-test-change rule for it; front page and RISK-201 unchanged; Base-sha read |
| SLICE-003, SLICE-004, SLICE-006, SLICE-007, SLICE-009 Not-applicable | ADR-014 and RISK-110 (and RISK-111 where it shares a link) recorded with reasons: the change is SLICE-001's and these slices add no menu item or bar change |
| Repository drift | 2026-12-04 read added: HEAD equals Base-sha 0fcc222, no drift |
| Not changed on purpose | RISK-201 (accepted, front page, which ADR-014 does not touch); SLICE-002 to SLICE-009 outcomes, order and horizons; the v013 and v005 change record above; 07-execution-handoff.md (Gate 6, not part of this revision) |

## Changes for the SLICE-002 reopen
Approved delivery map v004 was invalidated from Gate 5 on 2026-12-08
(komy: "Yes, reopen for SLICE-002 (Recommended)"): SLICE-001 is built and
merged, and the Now slice moves to SLICE-002, which I-002's TASK-010 needs
first. Requirements v017, design v008, DEC-001 to DEC-013 and every
accepted risk are unchanged. Slices, outcomes, links, Not-applicable
records and the order 1 to 9 are unchanged. Only the following changed.

| Item | Change |
| --- | --- |
| Header | Revision note for the v005 candidate |
| New section Done | SLICE-001 recorded as done, with its building records (T-001 to T-010), the merges that closed it (13e123c, 8888047), the T-008 AC2 pass and Q-090; Q-080 (a) noted as still binding |
| Now | SLICE-002, with why now: komy's reopen, SPIKE-003's 8 days, Q-080 (a), and I-002 TASK-010 waiting on it. SLICE-001's "why first" text is left to the approved baselines |
| Next | SLICE-002 moved out; SLICE-003 to SLICE-008 unchanged, order 3 to 8 |
| Later | A note that SLICE-001's record reads `Horizon: later` only because the toolkit has no done value; SLICE-009 unchanged |
| Dependencies | The SLICE-002-to-SLICE-007 row now reads SLICE-003 to SLICE-007 on SLICE-001 (done, met); new rows for Q-080 (a), for I-002 TASK-010 depending on SLICE-002 (outside this initiative), and for SPIKE-003's 8 days; the alert-and-heartbeat row re-checked at 5c2df1c; the three SLICE-001-internal rows of v004 merged into one closed row |
| SLICE-001 | `Horizon: now` to `later` and a new `Done:` field; every other field kept as in v004 |
| SLICE-002 | `Horizon: next` to `now` and a new `Packet-watch` field from the drift read; Links, Actor-outcome, Includes, Dependencies and Not-applicable unchanged |
| Repository drift | 2026-12-08 read added: HEAD 5c2df1c, 214 changed paths since 0fcc222, assessed against SLICE-002: packet-only |
| Not changed on purpose | SLICE-003 to SLICE-009 records; RISK-201; earlier change records; 07-execution-handoff.md (still the v015 SLICE-001 packet; Gate 6 rewrites it after this map is approved) |
