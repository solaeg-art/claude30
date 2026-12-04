# Options analysis

> Author: system designer. Decision drivers come first, technologies second.
> Each material choice becomes a `decisions/DEC-NNN.md` record, proposed with
> `pex.sh propose`. Once proposed, a decision record is append-only: a
> revision is a new DEC that names the one it supersedes.
>
> Inputs: approved requirements v017
> (sha256:dadaef86f87ffa1ed02f386fc4929e2fc80b8f21eaae9cb8d9adc7654c969259),
> which adds a bounded CON-001 exception for the shared signed-in top bar
> and menu layout (see "Applying requirements v017" at the end) to
> requirements v013
> (sha256:5aec079482ec69934926563f217348bce2f571e1dc8b2191b7c48dead565cca9),
> which differs from the v011 these options were first written against only
> where komy dropped the tablet promise (NFR-002, VER-007, FR-017, RISK-019,
> VER-017) and in VER-013's Swahili wording (see "Applying requirements
> v013" at the end); its evidence SRC-001 to SRC-043 and SRC-048 to SRC-054; and the execution repository read by the
> designer with `git show` at base SHA caa931d839459d1e98657627053669b0752766c0.
> No production host is chosen here: CON-006 records the production hosting
> company as `unknown`, and every option below is written to work on any host
> that runs the platform's existing container image.

## Decision drivers
Each driver names the requirement ids it comes from and why it separates the
options.

| # | Driver | From | Why it decides between paths |
| --- | --- | --- | --- |
| D1 | Inside the one platform, as a new tab and pages; nothing else in the platform changes except CON-001's other exceptions (the front page's "Learn" link, log settings, and since v017 the shared signed-in top bar and menu layout so it fits 320 and 768 pixels, bounded by CON-001 (a) to (f)); every existing test and build check passes unchanged | CON-001, BR-001, FR-001, FR-002, VER-005 | Rules out a separate site or product; favours additions in new modules over edits to existing apps, tables, settings and the built-in admin allow-list |
| D2 | Only komy, through the existing back-office sign-in (phone code plus authenticator), writes, approves and withdraws; any other role is refused | BR-003, FR-004, FR-006, RISK-015 | A content tool with its own sign-in, users or password would add a second way in |
| D3 | Approval carries four confirmations, the supplier check against the platform's own supplier records, both language texts, and edit-clears-approval | FR-004, FR-005, FR-007, FR-016, VER-004, VER-012 | The approval step must be ours to shape; generic editors do not enforce it |
| D4 | Readers who are not signed in get no cookie; nothing identifying is stored; only per-page per-day counts are kept | BR-002, FR-003, FR-010, NFR-003 | Excludes analytics services and anything that keeps a language or visit state in a cookie or session |
| D5 | Our own logs delete reader addresses within 7 days, always; the host's own logs are disclosed, not controlled | CON-006, BR-002, RISK-013, VER-002, VER-016, NFR-005 | Decides whether addresses are written at all, and how deletion is enforced on any host |
| D6 | 0 bytes from YouTube before the reader taps play; a note above every video; the player loads after the tap | FR-011, FR-012, NFR-004, RISK-009, RISK-011, CON-005 | Separates link-out, two-step page and in-page script designs; the platform has no script today (SRC-022) |
| D7 | Every page at most 100 KB first load, pictures included (pass/fail) | NFR-001, VER-006 | Pictures must be made small by the platform or by komy; language and layout choices change page weight |
| D8 | Uploaded photos lose their location data automatically before publishing; recognisable people only with agreement | FR-015, RISK-017, CON-004 | The platform has no image handling and no image library today (designer, requirements.txt at caa931d8) |
| D9 | Content, pictures, web approvals and counts come back after a restore within the existing 1-hour recovery point | NFR-005, RISK-016, VER-015 | The existing restore is a point-in-time restore of the database only (docs/runbooks/restore.md at caa931d8); anything kept outside the database needs its own backup |
| D10 | Content wording must not trip the no-fee and no-money-path build checks; content kept as data is not scanned | RISK-003, BR-006, CON-002, SRC-009 | Content must live in the database, not in templates or code |
| D11 | English and Swahili for every written item, the reader can choose; fixed wordings in both languages | FR-007, FR-009, FR-012, FR-014, VER-010, VER-013 | With no cookie, the choice must travel in the page address or both texts must be on the page; the platform has `USE_I18N = False` today |
| D12 | Link wording follows launch day on every copy, test copies included | FR-009, BR-001, VER-013 | Something must tell each copy that launch day has come |
| D13 | Web-approved SMS tips are shown without changing the SMS tips area; the SMS stop line reads oddly on the web | BR-005, FR-008, RISK-004, VER-008, SRC-020 | Decides where the web approval lives and how the stop line is shown |
| D14 | komy works alone; every publishing step works in a normal web browser on a phone, tablet or computer, with no app, plug-in, installation or particular device, checked by the building team's automated browser run at 320, 768 and 1280 pixels, not by a hand check; operations stay what komy already runs | NFR-002, VER-007, SRC-012, SRC-048, SRC-049 | Penalises options that need new services, consoles, PC programs or anything outside a normal web browser, or back-office screens that cannot be used at a 320-pixel width |
| D15 | Data policy: no personal data in model context; test copies made-up data only | CON-004, MANIFEST data handling policy | Spikes run on test copies with made-up content only |

## Paths considered
| Path | Considered? | Summary | Decision record |
| --- | --- | --- | --- |
| Do nothing | yes, and out | No pages are built; readers keep asking komy (Q-017). Fails BR-001 and the sponsor's scope; recorded as each DEC's defer consequence | n/a (each DEC's Defer/status quo) |
| Process change | yes, partly | komy writes on own device before launch and enters at launch (Q-055, already decided). As the only route for photo location removal it fails FR-015's "automatically"; kept as a fallback in DEC-006 | DEC-006 |
| Reuse existing | yes, in | Reuse the platform's back office and its sign-in, the policy module and audit events, the tips approval pattern, the supplier Party records, the database and its backups, Django's default `Referrer-Policy: same-origin` (no `SECURE_REFERRER_POLICY` override at caa931d8) for FR-013, and the no-cache middleware so every opening reaches the server for FR-010 | DEC-001, DEC-002, DEC-003, DEC-007 |
| Buy | yes, mostly out | Hosted CMS or hosted analytics would put content or reader addresses outside the platform, add a sign-in, and send reader data to a third party (D2, D4, D9). Compared in DEC-001 (installable CMS package, not hosted) and noted in DEC-003; hosted options are out | DEC-001, DEC-003 |
| Configure | yes, in | Log settings (Q-054 allows a platform-wide change), Django's built-in admin, YouTube's privacy-enhanced embed domain, launch-day setting | DEC-001, DEC-004, DEC-005, DEC-009 |
| Build | yes, in | New content module and back-office pages, counter, tap-to-load pages, photo processing, language handling | DEC-001 to DEC-010 |

## Spikes
Each spike is timeboxed, runs on a local or hosted test copy with made-up
content only (D15), and has a result that can prove the recommendation wrong.

| Spike | Question (falsifiable) | Timebox | Invalidates if false |
| --- | --- | --- | --- |
| SPIKE-001 YouTube embed and referrer | With the page's `Referrer-Policy: same-origin` and the iframe given its own referrer policy, does a `youtube-nocookie.com` embed play on Android Chrome (run by the building team; no hand run on komy's tablet), and does the video page make 0 requests to any YouTube domain before the tap? | 2 hours | DEC-004 Option A (embed form); fall back to Option C (link out) |
| SPIKE-002 Photo re-encoding | Does re-encoding a tablet photo with location data on the web process remove every metadata block (no GPS tags left by an independent reader), produce a file that keeps the article page under 100 KB, and finish within 5 seconds per photo on the hosted test copy's size of machine? | 3 hours | DEC-006 Option A; DEC-007 sizing |
| SPIKE-003 Log inventory on a test copy | After scripted visits from made-up addresses on the hosted test copy, which stores hold an address on day 0 (container output, Caddy, gunicorn, Django, ufw/kernel log, journal, server snapshots), and does each store forget it by day 7 with the DEC-005 settings? | 4 hours over 8 days | DEC-005 recommendation; VER-002 method |
| SPIKE-004 Cookie-free reader pages | Do the new reader pages, rendered through the existing middleware stack for a visitor with no session, return zero `Set-Cookie` headers (session, form-protection, messages)? | 1 hour | DEC-001, DEC-003 and DEC-008 assumptions |

## Decision records
| DEC | Choice | Owner | Recommendation (agent's, with confidence) |
| --- | --- | --- | --- |
| DEC-001 | How blog and academy content is stored, approved and published | architect | Build a new content module with its own back-office pages, following the tips pattern (high) |
| DEC-002 | How web-approved SMS tips are recorded and shown | product-owner | Separate web-approval record; the exact stop line is left off on the web at display time (medium) |
| DEC-003 | How the anonymous per-page per-day visit count is kept | data-owner | One counter row per page per day, added to when the page is served (high) |
| DEC-004 | How YouTube tap-to-load is delivered | data-owner | Two-step page without script: tapping play opens the same page with the privacy-enhanced player (medium, SPIKE-001) |
| DEC-005 | How our own logs keep reader addresses 7 days or less | data-owner | Write no reader address in any log we control, with a 6-day deletion backstop on every log store (medium, SPIKE-003) |
| DEC-006 | How photo location data is removed | data-owner | Re-encode every upload on the server with a maintained image library, also shrinking it (medium, SPIKE-002) |
| DEC-007 | Where pictures are kept | architect | In the platform's database, so the existing backups cover them (medium) |
| DEC-008 | How the reader chooses English or Swahili and how fixed wordings are held | product-owner | Language in the page address; fixed wordings in a small two-language catalogue; `USE_I18N` stays off (high) |
| DEC-009 | How each copy knows launch day for the link wording | product-owner | A launch date in the code, released to every copy before launch day; Option B (back-office setting) if the date cannot be fixed in advance (low) |
| DEC-010 | How article and lesson text is written and formatted | architect | Plain paragraphs plus a few marks for headings, lists, links and pictures, rendered by the platform (medium) |
| DEC-012 | Gate 3 direction after the NFR-002 change (requirements v013) | product-owner | Keep DEC-001 to DEC-010 as decided: no chosen option relied on the tablet; only their reason wording is out of date (high). **Decided** by komy (product-owner), 2026-12-04: Option A ("Keep them all") |
| DEC-013 | Gate 3 direction after the CON-001 top bar exception (requirements v017) | product-owner | Keep DEC-001 to DEC-012; the design applies Q-085 (ADR-014) and keeps the Learn tab as TASK-005 built it (high). **Decided** by komy (product-owner), 2026-12-04: Option A ("Keep all, Learn as built") |

## Notes for Gate 4
- F-055 (review requirements-011, low, non-blocking): VER-013's method checks
  "Jiunge na ununuzi wa pamoja" but not the Swahili "coming soon" wording
  "Ununuzi wa pamoja unakuja hivi karibuni" that FR-009 and its oracle
  require (Q-067). The Gate 4 design's verification mapping and the
  delivery tests must check both Swahili wordings on every copy, before and
  from launch day (DEC-009). The approved requirements are not edited here.
  Requirements v013 now names both Swahili wordings in VER-013 (review
  requirements-012, F-056); the design keeps VER-101 as its per-copy check.
- FR-013 is met by the platform's existing default referrer policy plus
  `rel="noreferrer"` on outside links; no DEC is needed, Gate 4 records it.
- Every play-step and language address (DEC-004, DEC-008) must be counted or
  not counted consistently under FR-010; Gate 4 fixes the rule.
- The data-owner's open Q-050 (how agreement is recorded) and Q-051 (privacy
  procedures) are not decided here; DEC-001's confirmation record is the
  place Q-050's answer would attach.

## Applying requirements v013
Only what the dropped tablet promise and VER-013's rewording change; no
existing option, recommendation or decision record changes. DEC-012 asked
the product-owner whether the decided records still stand; komy decided
Option A on 2026-12-04: DEC-001 to DEC-010 stand as decided.

| Where | What changed |
| --- | --- |
| Inputs | Requirements v013 replaces v011; SRC-048 and SRC-049 added |
| D14 | From "komy works alone from a tablet, no PC" to NFR-002's any-device, normal-browser promise checked by an automated browser run at 320, 768 and 1280 pixels (VER-007, tester); still penalises anything outside a normal web browser, so every DEC's comparison stands |
| SPIKE-001 | Runs on Android Chrome by the building team, no longer on komy's tablet (no hand check by komy, Q-083, SRC-049) |
| Notes for Gate 4, F-055 | Records that VER-013 now names both Swahili wordings |
| Decision records | New DEC-012 (product-owner), decided by komy on 2026-12-04 as Option A: DEC-001 to DEC-010 stand after the NFR-002 change, DEC-010 is not reopened; DEC-001 to DEC-011 are not edited |

## Applying requirements v017
CON-001 now allows the shared signed-in top bar and menu layout to change
within bounds (a) to (f), and leaves the Learn tab's label, icon, place and
address to the design. No decided option relied on the old CON-001 wording.

| Where | What changed |
| --- | --- |
| Inputs | Requirements v017; SRC-050 to SRC-054 |
| D1 | Names the new exception and its bounds |
| Decision records | New DEC-013 (product-owner), decided by komy on 2026-12-04 as Option A ("Keep all, Learn as built"): DEC-001 to DEC-012 stand, the design applies Q-085 (ADR-014) and keeps the Learn tab as TASK-005 built it |

