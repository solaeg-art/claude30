# Review - design pass 038

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: design
Pass: 038
Reviewer-role: architecture-reviewer
Fresh-context: yes
Candidate: baselines/design/v039
Candidate-hash: sha256:811a338214b0968146255b89507bcb34ef6d44fb58ed124b01664426c099c8a5
Inputs: .discovery/I-002/baselines/design/v039/. I read MANIFEST.md and ADR-025 in full. To find what changed, I compared the v039 manifest fingerprints with the v038 MANIFEST.md only. Only 04-system-design.md, 05-data-and-risk.md and ADR-025 changed; every other file is byte-identical. I read nothing else from v038. In 04 I read lines 1-90 (header), 415-444 ("In plain words" pass-040 text), 510-540 (trace rows FR-004 to CON-001), 612-645 (integrations rows from Claude to money settings, and the start of "Deployment"), 725-764 ("Startup checks in production" end, "Mail time limit", deployment drawing), 1490-1514 ("Capacity", time and storage), 1364-1367 (the last failure rows), 1560-1720 ("Order of edits to shared files" to the start of "Rollback", including "Change-control Q-228"), 1950-1974 (end of "Delegated to implementation", "Questions for komy") and 2366-2377 ("Review design-037 findings"). I also searched 04 for "pass 040", "15 minutes", "threads", "workers", "planner slot" and "admission limit". In 05 I read lines 385-388 (failure-mode rows), 726-737 (RISK-229), 758-763 (VER-202) and 880-889 (end of VER-219, VER-221), and searched it for RISK-229, VER-221 and "pass 040". I read DEC-012 in full. I did not reopen the approved requirements v041. The manifest's Parent-requirements entry (v041 sha256:4119337e...) is unchanged from v038, and design-037 read the FR-012, FR-018, NFR-002 and CON-001 headings. I also read .discovery/_toolkit/roles/architecture-reviewer.md, the REVIEW.md template, CLAUDE.md and .discovery/I-002/reviews/design-037.md in full; design-037 was used for its findings and closure table. I did not open the execution repository, so the claims about c95909a (`apps/core/alerts.py`, `apps/planner/address_limit.py`, `apps/planner/views.py`, `config/settings/production.py`, `NAKURU_EMAIL_BACKEND`) are taken from the candidate. The Candidate-hash comes from the lead's dispatch; I had no shell and could not recompute it. The v039 manifest gives Previous v038 sha256:7b9e1eb1..., which matches design-037's Candidate-hash.
Verdict: CHANGES_REQUESTED
Residual-risks: this review accepts none. RISK-229 (now with part (5)) and RISK-230 still await komy's decision as risk-owner, together with RISK-201 (pass-038 wording), RISK-217 (pass-035 wording) and RISK-228.

## Summary for the lead

**What v039 is.** Designer pass 040 reworks pass 039 after design-037. It changes only ADR-025, the 04 sections its header lists, and in 05 one failure-mode row, RISK-229 and VER-221.

**What is right.**
- **F-094 (repeated waits).** ADR-025 (2a) adds two per-kind rules, held in memory: one send at a time, and a 15-minute hold after a failed send. The hold holds only the alert kind and a time, never a farmer or an address. The design now says where each alert is sent relative to admission, from c95909a. The two front-door alerts are sent before the 4-slot admission and alert (c) inside it. RISK-229 (5) names what is left, and VER-221 adds repeated and simultaneous submits with VER-202's 2-second measure. The 15 minutes is disclosed as the designer's value, so no human decision is made quietly.
- **F-095 (trace rows).** The FR-012, FR-018, NFR-002 and CON-001 rows now carry ADR-014 and ADR-025 where they apply, and VER-204, VER-221 and VER-202. The header lists the trace table.
- **F-096 (non-SMTP mail sender).** ADR-025 (4) and VER-221 add a launch inspection of `NAKURU_EMAIL_BACKEND` on production's own environment. The evidence owner is the tester, komy inspects as architect, and it runs before the first switch-on and in any release that changes the sender. The step stays in SLICE-016, and only names and numbers are recorded.
- **Observations from design-037.** The table in "Order of edits to shared files" is now one table, its two `config/settings/base.py` rows are one row, and "at the end" is now explicit. The possible duplicate email is named in RISK-229 (5).
- **Consistency.** ADR-025, the alerts row, "Mail time limit", the "Alert email" failure row, "Change-control Q-228", the delegated line, 05's failure-mode row, RISK-229 and VER-221 agree with each other.

**New finding:** F-097 (low).

**Still standing from design-036 and design-037 (not rechecked; v039 does not touch them):**
- The evidence behind T-084 is not recorded as an SRC file.
- komy's reopen choices (including Q-228) are not recorded in a DEC.
- The release must carry komy's confirmed KES hold and limit.
- RISK-217's title still uses its old framing.
- design-030's optional VER-003 note is still open.

**Items for the lead, not design defects.** Before design approval:
- komy answers Q-197.
- komy, as risk-owner, accepts RISK-012 and RISK-003 (pass-031 wording).
- komy approves the two drawing lines.
- komy, as risk-owner, decides on RISK-201 (pass-038 wording), RISK-217 (pass-035 wording), RISK-228, RISK-229 (with part (5)) and RISK-230.
- komy approves or changes the designer's two values, the 10 seconds and the 15 minutes.

Two packets need the sponsor's allowance under CON-001: the `config/settings/base.py` line, and the Caddyfile and test-line change. Before the first real sending, komy confirms Q-219 and Q-220.

A CHANGES_REQUESTED here approves nothing and accepts no risk. Design approval and the risk decisions remain komy's.

## Findings

### F-097 - [low] The new mail-wait bound is stated "per web process", but production runs 2 web workers with their own memory, and VER-221 does not test it under production's worker and thread settings
- Where: `artifacts/adr/ADR-025.md` Decision (2a) and Consequences. In 04: "Deployment" ("Web process. 2 workers with threads", line 631), "Mail time limit", "Change-control Q-228" ("Repeated faults"), the NFR-002 trace row ("neither holds every submit nor stalls other pages") and "Review design-037 findings" (F-094 row). In 05: RISK-229 (5), VER-221 (Environment "test copy with made-up data, loopback only") and VER-202.
- Problem: ADR-025 (2a) keeps its "one send at a time" rule and its 15-minute hold "in memory only" in "each web process". It derives its bound from that: "at most 2 threads outside admission waiting on mail", and alert (c) "at most one slot inside admission per 15 minutes". In "Deployment", though, the web process is one service with 2 gunicorn workers. Each worker has its own memory, so the in-memory rules can only work per worker. Site-wide, the real bound is then twice what the text says: up to 4 threads outside admission waiting on mail at once, and each kind tried up to twice per 15 minutes. Alert (c) is still one at a time site-wide because of its site-wide try-lock, but it can be tried twice per 15 minutes. The design never says which unit it means. Whether 4 mail waits outside admission, plus up to 4 admitted plans waiting on Claude, still leave sign-in and group-buying pages within 2 seconds depends on the thread count per worker. That count is not stated anywhere in the design; it is set in the environment (DEC-012, SPIKE-004). VER-202 measures pages on the hosted test copy with the web thread settings. VER-221's repeated-fault step, by contrast, runs on a loopback test copy. Nothing says it uses production's 2 workers and thread count, or that it runs while VER-202's 4 planner requests are held. So "make at most one connection per kind per web process" and "pages within 2 seconds" could both pass under a single-worker or single-threaded setup that is not production's.
- Why it matters: The containment claim is what closes F-094, and DEC-012 Option A relies on it (NFR-002, CON-001). As written, a builder may read "web process" as the whole service and believe the stated bound holds site-wide. Separately, the measure could pass in a setup where the two-fault worst case (lasting fault, silent mail, planner slots full) is never tried.
- Requested change: Say that the in-memory rules and their bounds apply per web worker, and give the site-wide numbers for production's 2 workers in ADR-025 (2a), RISK-229 (5) and "Change-control Q-228". Make VER-221's repeated-fault step run with production's web worker and thread settings, as VER-202 does. Include a case where the silent-mail faults happen while VER-202's 4 planner requests are held, and check that sign-in and group-buying pages still answer within 2 seconds. If the thread count matters to the claim, say the claim rests on the thread count SPIKE-004 sets.

## Closure of earlier findings
> One row per finding from every earlier pass. Closure is exactly one of fixed,
> withdrawn, disputed (the note answers the author's reason) or accepted-risk
> (the note cites the RISK-NNN a human accepted with pex.sh risk accept).

| Finding | Pass | Closure | Note |
| --- | --- | --- | --- |
| F-001 | 001 | fixed | Closed in pass 002, as design-021 records; v039 changes only ADR-025 and the pass-040 parts of 04 and 05 listed in their headers, and does not reopen it. |
| F-002 | 001 | fixed | Closed in pass 002, as design-021 records; v039 does not reopen it. |
| F-003 | 001 | fixed | Closed in pass 002, as design-021 records; v039 does not reopen it. |
| F-004 | 001 | fixed | Closed in pass 002, as design-021 records; v039 does not reopen it. |
| F-005 | 001 | fixed | Closed in pass 002, as design-021 records; v039 does not reopen it. |
| F-006 | 001 | fixed | Closed in pass 002, as design-021 records; v039 does not reopen it. |
| F-007 | 001 | fixed | Closed in pass 002, as design-021 records; v039 does not reopen it. |
| F-008 | 001 | fixed | Closed in pass 002, as design-021 records; v039 does not reopen it. |
| F-009 | 001 | fixed | Closed in pass 002, as design-021 records; v039 does not reopen it. |
| F-010 | 001 | fixed | Closed in pass 002, as design-021 records; v039 does not reopen it. |
| F-011 | 001 | fixed | Closed in pass 002, as design-021 records; v039 does not reopen it. |
| F-012 | 001 | fixed | Closed in pass 002, as design-021 records; v039 does not reopen it. |
| F-013 | 001 | fixed | Closed in pass 002, as design-021 records; v039 does not reopen it. |
| F-014 | 001 | fixed | Closed in pass 002, as design-021 records; v039 does not reopen it. |
| F-015 | 002 | withdrawn | Superseded by F-023 to F-026, which are fixed. |
| F-016 | 002 | withdrawn | Superseded by F-023 to F-026, which are fixed. |
| F-017 | 002 | withdrawn | Superseded by F-023 to F-026, which are fixed. |
| F-018 | 002 | withdrawn | Superseded by F-023 to F-026, which are fixed. |
| F-019 | 003, 004 | fixed | Closed in passes 004 and 005, as design-021 records; v039 does not reopen it. |
| F-020 | 003, 004 | fixed | Closed in passes 004 and 005, as design-021 records; v039 does not reopen it. |
| F-021 | 003, 004 | fixed | Closed in passes 004 and 005, as design-021 records; v039 does not reopen it. |
| F-022 | 003, 004 | fixed | Closed in passes 004 and 005, as design-021 records; v039 does not reopen it. |
| F-023 | 003, 004 | fixed | Closed in passes 004 and 005, as design-021 records; ADR-005 is byte-identical in v039. Not reopened. |
| F-024 | 003, 004 | fixed | Closed in passes 004 and 005, as design-021 records; v039 does not reopen it. |
| F-025 | 003, 004 | fixed | Closed in passes 004 and 005, as design-021 records; v039 does not reopen it. |
| F-026 | 003, 004 | fixed | Closed in passes 004 and 005, as design-021 records; v039 does not reopen it. |
| F-027 | 003, 004 | fixed | Closed in passes 004 and 005, as design-021 records; v039 does not reopen it. |
| F-028 | 003, 004 | fixed | Closed in passes 004 and 005, as design-021 records; v039 does not reopen it. |
| F-029 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-030 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-031 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-032 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-033 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-034 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-035 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-036 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-037 | 007 | fixed | Closed in pass 008, as design-021 records; v039 does not reopen it. |
| F-038 | 007 | fixed | Closed in pass 008, as design-021 records; v039 does not reopen it. |
| F-039 | 007 | fixed | Closed in pass 008, as design-021 records; v039 does not reopen it. |
| F-040 | 007 | fixed | Closed in pass 008, as design-021 records; v039 does not reopen it. |
| F-041 | 007 | fixed | Closed in pass 008, as design-021 records; v039 does not reopen it. |
| F-042 | 007 | fixed | Closed in pass 008, as design-021 records; v039 does not reopen it. |
| F-043 | 007 | fixed | Closed in pass 008, as design-021 records; v039 does not reopen it. |
| F-044 | 007 | fixed | Closed in pass 008, as design-021 records; v039 does not reopen it. |
| F-045 | 007 | fixed | Closed in pass 008, as design-021 records; v039 does not reopen it. |
| F-046 | 007 | fixed | Closed in pass 008, as design-021 records; v039 does not reopen it. |
| F-047 | 008 | fixed | Closed in pass 009, as design-021 records; v039 does not reopen it. |
| F-048 | 008 | fixed | Closed in pass 009, as design-021 records; v039 does not reopen it. |
| F-049 | 008 | fixed | Closed in pass 009, as design-021 records; v039 does not reopen it. |
| F-050 | 009 | withdrawn | Closed this way in design-010 to design-037; v039 does not reopen it. |
| F-051 | 009 | withdrawn | Closed this way in design-010 to design-037; v039 does not reopen it. |
| F-052 | 009 | withdrawn | Closed this way in design-010 to design-037; v039 does not reopen it. |
| F-053 | 010 | fixed | ADR-014 and ADR-021 are byte-identical in v039. Not reopened. |
| F-054 | 010 | fixed | ADR-019 and ADR-021 are byte-identical in v039. Not reopened. |
| F-055 | 010 | fixed | ADR-017 is byte-identical in v039. Not reopened. |
| F-056 | 010 | fixed | ADR-019 is byte-identical in v039. Not reopened. |
| F-057 | 010 | fixed | ADR-020 is byte-identical; the picture state list is outside the pass-040 change list. Not reopened. |
| F-058 | 010 | fixed | ADR-022 is byte-identical in v039. Not reopened. |
| F-059 | 010 | fixed | ADR-021 is byte-identical in v039. Not reopened. |
| F-060 | 010 | fixed | ADR-020 is byte-identical in v039. Not reopened. |
| F-061 | 010 | fixed | ADR-020 is byte-identical in v039. Not reopened. |
| F-062 | 010 | fixed | ADR-023 is byte-identical in v039. Not reopened. |
| F-063 | 011 | fixed | ADR-019 is byte-identical; the 7-day release rows are outside the pass-040 change list. Not reopened. |
| F-064 | 011 | fixed | ADR-019 is byte-identical; the admission row is outside the pass-040 change list. Not reopened. |
| F-065 | 011 | fixed | ADR-019 and ADR-007 are byte-identical in v039. Not reopened. |
| F-066 | 011 | fixed | ADR-021 is byte-identical in v039. Not reopened. |
| F-067 | 011 | fixed | ADR-020 is byte-identical; the loop-hang row is outside the pass-040 change list. Not reopened. |
| F-068 | 011 | fixed | ADR-014 is byte-identical in v039; the "Launch time" failure row is outside the pass-040 change list. Not reopened. |
| F-069 | 012 | fixed | ADR-007 and ADR-012 are byte-identical in v039. Not reopened. |
| F-070 | 012 | fixed | ADR-019 is byte-identical in v039. Not reopened. |
| F-071 | 013 | fixed | ADR-007 and ADR-012 are byte-identical in v039. Not reopened. |
| F-072 | 016 | fixed | ADR-004 is byte-identical; the VER-039 text in "Deployment" (04 line 643 onward) is outside the pass-040 change list. Not reopened. |
| F-073 | 018 | fixed | ADR-011 is byte-identical in v039. Not reopened. |
| F-074 | 019 | fixed | ADR-011 and ADR-003 are byte-identical in v039. Not reopened. |
| F-075 | 022 | fixed | ADR-018 is byte-identical; the restore-runbook row of "Order of edits to shared files" (04 line 1573) is unchanged in substance by the table join, and "Rollback" is outside the pass-040 change list. Not reopened. |
| F-076 | 024 | fixed | ADR-004 is byte-identical in v039. Not reopened. |
| F-077 | 024 | fixed | ADR-004 is byte-identical in v039. Not reopened. |
| F-078 | 024 | fixed | ADR-004 is byte-identical in v039. Not reopened. |
| F-079 | 025 | fixed | ADR-004 is byte-identical in v039. Not reopened. |
| F-080 | 026 | fixed | ADR-004 is byte-identical in v039. Not reopened. |
| F-081 | 027 | fixed | ADR-004 is byte-identical in v039. Not reopened. |
| F-082 | 028 | fixed | ADR-004 is byte-identical in v039. Not reopened. |
| F-083 | 028 | fixed | ADR-004 is byte-identical; 05 changes only one failure-mode row, RISK-229 and VER-221, not RISK-003 or RISK-012. Not reopened. |
| F-084 | 029 | fixed | ADR-004 is byte-identical in v039. Not reopened. |
| F-085 | 031 | fixed | ADR-019 is byte-identical; 04 "Unknown cost" and the picture-answer row are outside the pass-040 change list. Not reopened. |
| F-086 | 031 | fixed | VER-216 is outside 05's pass-040 changes. Not reopened. |
| F-087 | 032 | fixed | ADR-020 is byte-identical in v039. Not reopened. |
| F-088 | 032 | fixed | The "Money settings" row (04 line 621) is outside the pass-040 change list. Not reopened. |
| F-089 | 032 | fixed | ADR-019 is byte-identical; VER-216 is outside 05's pass-040 changes. Not reopened. |
| F-090 | 033 | fixed | ADR-019 is byte-identical; VER-220 is outside 05's pass-040 changes. Not reopened. |
| F-091 | 033 | fixed | The picture state list and flows 3 and 11 are outside the pass-040 change list. Not reopened. |
| F-092 | 033 | fixed | VER-216, VER-210 and their failure-mode row are outside 05's pass-040 changes. Not reopened. |
| F-093 | 034 | fixed | The failure table's picture-request rows are outside the pass-040 change list (only the "Alert email" row changed). Not reopened. |
| F-094 | 037 | fixed | ADR-025 (2a) adds one send per kind at a time and a 15-minute in-memory hold after a failed send. It says from c95909a where each alert is sent relative to admission, RISK-229 (5) names the residual, and VER-221 adds repeated and simultaneous submits with VER-202's 2-second measure. What the bound counts (per worker or per service) and the test's process settings remain open as the new F-097. |
| F-095 | 037 | fixed | The FR-012, FR-018, NFR-002 and CON-001 trace rows (04 lines 518, 524, 534, 540) name ADR-014 and ADR-025 where they apply, and VER-204, VER-221 and VER-202; the 04 header lists the trace rows. |
| F-096 | 037 | fixed | ADR-025 (4) and VER-221 add a launch inspection of `NAKURU_EMAIL_BACKEND` on production's own environment (evidence owner the tester, inspected by komy as architect), before the first switch-on and in any release that changes the sender; the switch stays off if the sender is not SMTP and no limit of 10 seconds or less is shown; "Change-control Q-228" keeps that step in SLICE-016. |
