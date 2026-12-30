# Review - design pass 039

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: design
Pass: 039
Reviewer-role: architecture-reviewer
Fresh-context: yes
Candidate: baselines/design/v040
Candidate-hash: sha256:420cef7607e03aeb587cc4a80e5f46e9f4fee25e90a01def48d186c4c182d63a
Inputs: .discovery/I-002/baselines/design/v040/. I read MANIFEST.md and ADR-025 in full. To find what changed, I compared the v040 manifest fingerprints with the v039 MANIFEST.md only. Only 04-system-design.md, 05-data-and-risk.md and ADR-025 changed; every other file is byte-identical. I read nothing else from v039. In 04 I read lines 1-100 (header), 542 (NFR-002 trace row), 625-770 (alerts row, "Deployment" including "Web process", "Startup checks in production" and "Mail time limit"), 1387 ("Alert email" failure row), 1700-1760 (end of "Change-control Q-228" and start of "Rollback"), 1975-2019 (end of "Delegated to implementation", "Questions for komy"), 2400-2424 ("Review design-038 findings", "Review design-037 findings") and 2750-2770 (readiness text). I also searched the candidate for "pass 041", "F-097", "per worker", "16 web threads", `GUNICORN_CMD_ARGS`, "admission" and the planner-slot wording. In 05 I read lines 1-12 (header), 389 (failure-mode row), 478-488 (RISK-203), 728-739 (RISK-229), 756-763 (VER-201 end, VER-202) and 880-891 (VER-219 end, VER-221). I searched DEC-012 for "thread" and "worker". I did not reopen the approved requirements v041. The manifest's Parent-requirements entry (v041 sha256:4119337e...) is unchanged from v039. I also read .discovery/_toolkit/roles/architecture-reviewer.md, the REVIEW.md template, CLAUDE.md and .discovery/I-002/reviews/design-038.md in full; design-038 was used for its findings and closure table. I did not open the execution repository, so the claims about c95909a (`deploy/server/compose.yaml`, `tests/test_planner_threads.py`, `GUNICORN_CMD_ARGS`) are taken from the candidate. The Candidate-hash comes from the lead's dispatch; I had no shell and could not recompute it. The v040 manifest gives Previous v039 sha256:811a3382..., which matches design-038's Candidate-hash.
Verdict: PASS
Residual-risks: this review accepts none. RISK-229 (now with its pass-041 wording) and RISK-230 still await komy's decision as risk-owner, together with RISK-201 (pass-038 wording), RISK-217 (pass-035 wording) and RISK-228.

## Summary for the lead

**What v040 is.** Designer pass 041 reworks pass 040 after design-038 (F-097). It changes only ADR-025 ((2a) and Consequences), the 04 sections its header lists, and in 05 one failure-mode row, RISK-229 and VER-221.

**What is right.**
- **F-097 (per worker, not per process).** ADR-025 (2a) now says the in-memory rules belong to each of the 2 gunicorn workers, and that the two workers do not share them. It gives the site-wide numbers. Outside admission, at most 4 threads wait on mail at once. Each front-door kind is tried at most twice per 15 minutes. Alert (c) is tried at most twice per 15 minutes and only one at a time across the site, because of its site-wide try-lock. A restart adds one more try per worker.
- **Thread count stated.** "Web process" in "Deployment" now gives the thread count, read at c95909a. It is 8 threads per worker (16 site-wide), set only through `GUNICORN_CMD_ARGS` and in no deploy file. The design says the "other pages keep threads" claim rests on that number. The worst case is 6 of 8 threads busy in one worker (4 planner slots and 2 front-door waits). I checked the sums: 6 of 8, "fewer than 7 threads could fill a worker", and 8 of 16 site-wide are all right. The worst case puts all 4 slots in one worker, which fits the site-wide 4-slot limit in RISK-203.
- **Test matches production.** VER-221's repeated-fault step now runs on a real gunicorn server. It uses the unchanged `--workers 2` command and `--threads 8 --timeout 120`, and the run's record must show those values read back. It adds the cases F-097 asked for. VER-202's 4 planner requests are held while each front-door trigger repeats, and the held requests also end in alert (c). The same 2-second page measure is used throughout.
- **Launch gate.** The launch inspection now also records production's worker count and its thread and timeout numbers. If they are not 2, 8 and 120, the switch stays off until VER-221 and VER-202 pass with production's values, or the values are changed. This closes the gap where production's thread count was never shown.
- **Consistency.** ADR-025, the alerts row, the NFR-002 trace row, "Web process", "Mail time limit", the "Alert email" failure row, "Change-control Q-228", the delegated line, 05's failure-mode row, RISK-229 (5) and VER-221 all use the same unit and the same numbers. The readiness text says komy's RISK-229 decision is on its pass-041 wording.
- **No hidden human decision.** No new value is added. The 15 minutes and the 10 seconds are still the designer's values, disclosed as before.

**New findings:** none.

**Observations (not findings; no change needed for this verdict):**
- *Later changes to production's environment.* The launch inspection runs before the switch is first turned on, and again in a release that changes the mail sender. `GUNICORN_CMD_ARGS` and `NAKURU_EMAIL_BACKEND` are environment values, though, and RISK-203 says the thread setting can be changed without a release. So a later environment change that cuts threads below 7, or swaps the mail sender, would not trigger the check again. The lead may want the slicer or the runbook owner to name "any change to these two environment values" as a trigger for the re-inspection. This is not a new risk. The thread count has mattered since DEC-012 and RISK-203.
- *"Questions for komy", pass 041.* It says the 8 threads "are the value already set through the environment". "Web process" is more careful: no deploy file sets the value, and production's value is only recorded at launch. A future pass could reword that line to match "Web process".

**Still standing from design-036 to design-038 (not rechecked; v040 does not touch them):**
- The evidence behind T-084 is not recorded as an SRC file.
- komy's reopen choices (including Q-228) are not recorded in a DEC.
- The release must carry komy's confirmed KES hold and limit.
- RISK-217's title still uses its old framing.
- design-030's optional VER-003 note is still open.

**Items for the lead, not design defects.** Before design approval:
- komy answers Q-197.
- komy, as risk-owner, accepts RISK-012 and RISK-003 (pass-031 wording).
- komy approves the two drawing lines.
- komy, as risk-owner, decides on RISK-201 (pass-038 wording), RISK-217 (pass-035 wording), RISK-228, RISK-229 (pass-041 wording) and RISK-230.
- komy approves or changes the designer's two values, the 10 seconds and the 15 minutes.

Two packets need the sponsor's allowance under CON-001: the `config/settings/base.py` line, and the Caddyfile and test-line change. Before the first real sending, komy confirms Q-219 and Q-220.

A PASS here approves nothing and accepts no risk. It says only that this reviewer requests no further design change. Design approval and the risk decisions remain komy's.

## Findings

None new in this pass.

## Closure of earlier findings
> One row per finding from every earlier pass. Closure is exactly one of fixed,
> withdrawn, disputed (the note answers the author's reason) or accepted-risk
> (the note cites the RISK-NNN a human accepted with pex.sh risk accept).

| Finding | Pass | Closure | Note |
| --- | --- | --- | --- |
| F-001 | 001 | fixed | Closed in pass 002, as design-021 records; v040 changes only ADR-025 and the pass-041 parts of 04 and 05 listed in their headers, and does not reopen it. |
| F-002 | 001 | fixed | Closed in pass 002, as design-021 records; v040 does not reopen it. |
| F-003 | 001 | fixed | Closed in pass 002, as design-021 records; v040 does not reopen it. |
| F-004 | 001 | fixed | Closed in pass 002, as design-021 records; v040 does not reopen it. |
| F-005 | 001 | fixed | Closed in pass 002, as design-021 records; v040 does not reopen it. |
| F-006 | 001 | fixed | Closed in pass 002, as design-021 records; v040 does not reopen it. |
| F-007 | 001 | fixed | Closed in pass 002, as design-021 records; v040 does not reopen it. |
| F-008 | 001 | fixed | Closed in pass 002, as design-021 records; v040 does not reopen it. |
| F-009 | 001 | fixed | Closed in pass 002, as design-021 records; v040 does not reopen it. |
| F-010 | 001 | fixed | Closed in pass 002, as design-021 records; v040 does not reopen it. |
| F-011 | 001 | fixed | Closed in pass 002, as design-021 records; v040 does not reopen it. |
| F-012 | 001 | fixed | Closed in pass 002, as design-021 records; v040 does not reopen it. |
| F-013 | 001 | fixed | Closed in pass 002, as design-021 records; v040 does not reopen it. |
| F-014 | 001 | fixed | Closed in pass 002, as design-021 records; v040 does not reopen it. |
| F-015 | 002 | withdrawn | Superseded by F-023 to F-026, which are fixed. |
| F-016 | 002 | withdrawn | Superseded by F-023 to F-026, which are fixed. |
| F-017 | 002 | withdrawn | Superseded by F-023 to F-026, which are fixed. |
| F-018 | 002 | withdrawn | Superseded by F-023 to F-026, which are fixed. |
| F-019 | 003, 004 | fixed | Closed in passes 004 and 005, as design-021 records; v040 does not reopen it. |
| F-020 | 003, 004 | fixed | Closed in passes 004 and 005, as design-021 records; v040 does not reopen it. |
| F-021 | 003, 004 | fixed | Closed in passes 004 and 005, as design-021 records; v040 does not reopen it. |
| F-022 | 003, 004 | fixed | Closed in passes 004 and 005, as design-021 records; v040 does not reopen it. |
| F-023 | 003, 004 | fixed | Closed in passes 004 and 005, as design-021 records; ADR-005 is byte-identical in v040. Not reopened. |
| F-024 | 003, 004 | fixed | Closed in passes 004 and 005, as design-021 records; v040 does not reopen it. |
| F-025 | 003, 004 | fixed | Closed in passes 004 and 005, as design-021 records; v040 does not reopen it. |
| F-026 | 003, 004 | fixed | Closed in passes 004 and 005, as design-021 records; v040 does not reopen it. |
| F-027 | 003, 004 | fixed | Closed in passes 004 and 005, as design-021 records; v040 does not reopen it. |
| F-028 | 003, 004 | fixed | Closed in passes 004 and 005, as design-021 records; v040 does not reopen it. |
| F-029 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-030 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-031 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-032 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-033 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-034 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-035 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-036 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-037 | 007 | fixed | Closed in pass 008, as design-021 records; v040 does not reopen it. |
| F-038 | 007 | fixed | Closed in pass 008, as design-021 records; v040 does not reopen it. |
| F-039 | 007 | fixed | Closed in pass 008, as design-021 records; v040 does not reopen it. |
| F-040 | 007 | fixed | Closed in pass 008, as design-021 records; v040 does not reopen it. |
| F-041 | 007 | fixed | Closed in pass 008, as design-021 records; v040 does not reopen it. |
| F-042 | 007 | fixed | Closed in pass 008, as design-021 records; v040 does not reopen it. |
| F-043 | 007 | fixed | Closed in pass 008, as design-021 records; v040 does not reopen it. |
| F-044 | 007 | fixed | Closed in pass 008, as design-021 records; v040 does not reopen it. |
| F-045 | 007 | fixed | Closed in pass 008, as design-021 records; v040 does not reopen it. |
| F-046 | 007 | fixed | Closed in pass 008, as design-021 records; v040 does not reopen it. |
| F-047 | 008 | fixed | Closed in pass 009, as design-021 records; v040 does not reopen it. |
| F-048 | 008 | fixed | Closed in pass 009, as design-021 records; v040 does not reopen it. |
| F-049 | 008 | fixed | Closed in pass 009, as design-021 records; v040 does not reopen it. |
| F-050 | 009 | withdrawn | Closed this way in design-010 to design-038; v040 does not reopen it. |
| F-051 | 009 | withdrawn | Closed this way in design-010 to design-038; v040 does not reopen it. |
| F-052 | 009 | withdrawn | Closed this way in design-010 to design-038; v040 does not reopen it. |
| F-053 | 010 | fixed | ADR-014 and ADR-021 are byte-identical in v040. Not reopened. |
| F-054 | 010 | fixed | ADR-019 and ADR-021 are byte-identical in v040. Not reopened. |
| F-055 | 010 | fixed | ADR-017 is byte-identical in v040. Not reopened. |
| F-056 | 010 | fixed | ADR-019 is byte-identical in v040. Not reopened. |
| F-057 | 010 | fixed | ADR-020 is byte-identical; the picture state list is outside the pass-041 change list. Not reopened. |
| F-058 | 010 | fixed | ADR-022 is byte-identical in v040. Not reopened. |
| F-059 | 010 | fixed | ADR-021 is byte-identical in v040. Not reopened. |
| F-060 | 010 | fixed | ADR-020 is byte-identical in v040. Not reopened. |
| F-061 | 010 | fixed | ADR-020 is byte-identical in v040. Not reopened. |
| F-062 | 010 | fixed | ADR-023 is byte-identical in v040. Not reopened. |
| F-063 | 011 | fixed | ADR-019 is byte-identical; the 7-day release rows are outside the pass-041 change list. Not reopened. |
| F-064 | 011 | fixed | ADR-019 is byte-identical; the admission row is outside the pass-041 change list. Not reopened. |
| F-065 | 011 | fixed | ADR-019 and ADR-007 are byte-identical in v040. Not reopened. |
| F-066 | 011 | fixed | ADR-021 is byte-identical in v040. Not reopened. |
| F-067 | 011 | fixed | ADR-020 is byte-identical; the loop-hang row is outside the pass-041 change list. Not reopened. |
| F-068 | 011 | fixed | ADR-014 is byte-identical in v040; the "Launch time" failure row is outside the pass-041 change list. Not reopened. |
| F-069 | 012 | fixed | ADR-007 and ADR-012 are byte-identical in v040. Not reopened. |
| F-070 | 012 | fixed | ADR-019 is byte-identical in v040. Not reopened. |
| F-071 | 013 | fixed | ADR-007 and ADR-012 are byte-identical in v040. Not reopened. |
| F-072 | 016 | fixed | ADR-004 is byte-identical; the VER-039 text in "Deployment" (04 line 662 onward) is unchanged by pass 041, which edits only the "Web process" bullet and "Mail time limit" there. Not reopened. |
| F-073 | 018 | fixed | ADR-011 is byte-identical in v040. Not reopened. |
| F-074 | 019 | fixed | ADR-011 and ADR-003 are byte-identical in v040. Not reopened. |
| F-075 | 022 | fixed | ADR-018 is byte-identical; "Order of edits to shared files" and "Rollback" are outside the pass-041 change list. Not reopened. |
| F-076 | 024 | fixed | ADR-004 is byte-identical in v040. Not reopened. |
| F-077 | 024 | fixed | ADR-004 is byte-identical in v040. Not reopened. |
| F-078 | 024 | fixed | ADR-004 is byte-identical in v040. Not reopened. |
| F-079 | 025 | fixed | ADR-004 is byte-identical in v040. Not reopened. |
| F-080 | 026 | fixed | ADR-004 is byte-identical in v040. Not reopened. |
| F-081 | 027 | fixed | ADR-004 is byte-identical in v040. Not reopened. |
| F-082 | 028 | fixed | ADR-004 is byte-identical in v040. Not reopened. |
| F-083 | 028 | fixed | ADR-004 is byte-identical; 05 changes only one failure-mode row, RISK-229 and VER-221, not RISK-003 or RISK-012. Not reopened. |
| F-084 | 029 | fixed | ADR-004 is byte-identical in v040. Not reopened. |
| F-085 | 031 | fixed | ADR-019 is byte-identical; 04 "Unknown cost" and the picture-answer row are outside the pass-041 change list. Not reopened. |
| F-086 | 031 | fixed | VER-216 is outside 05's pass-041 changes. Not reopened. |
| F-087 | 032 | fixed | ADR-020 is byte-identical in v040. Not reopened. |
| F-088 | 032 | fixed | The "Money settings" row (04 line 629) is outside the pass-041 change list. Not reopened. |
| F-089 | 032 | fixed | ADR-019 is byte-identical; VER-216 is outside 05's pass-041 changes. Not reopened. |
| F-090 | 033 | fixed | ADR-019 is byte-identical; VER-220 is outside 05's pass-041 changes. Not reopened. |
| F-091 | 033 | fixed | The picture state list and flows 3 and 11 are outside the pass-041 change list. Not reopened. |
| F-092 | 033 | fixed | VER-216, VER-210 and their failure-mode row are outside 05's pass-041 changes. Not reopened. |
| F-093 | 034 | fixed | The failure table's picture-request rows are outside the pass-041 change list (only the "Alert email" row changed). Not reopened. |
| F-094 | 037 | fixed | Closed in design-038. Pass 041 restates the bound per web worker with site-wide numbers, which keeps the containment and makes it exact (see F-097). |
| F-095 | 037 | fixed | Closed in design-038. Pass 041 changes only the NFR-002 row (04 line 542), adding the per-worker unit and the thread count. It still names ADR-025, VER-202 and VER-221. |
| F-096 | 037 | fixed | Closed in design-038. Pass 041 adds production's worker, thread and timeout values to the same launch inspection (ADR-025 (2a), VER-221, "Change-control Q-228"). The mail-sender check is unchanged. |
| F-097 | 038 | fixed | ADR-025 (2a) and Consequences, RISK-229 (5), "Change-control Q-228", "Mail time limit", the alerts row, the NFR-002 row and both failure rows now say the rules are per web worker. They give the site-wide numbers for 2 workers (4 mail waits outside admission; each kind at most twice per 15 minutes; alert (c) one at a time site-wide). "Web process" states 8 threads per worker from `GUNICORN_CMD_ARGS` and says the claim rests on it. VER-221's repeated-fault step runs on gunicorn with `--workers 2` and `--threads 8 --timeout 120`, read back from the running server. It includes cases with VER-202's 4 planner requests held, for both front-door triggers and for alert (c), with VER-202's 2-second measure. The launch inspection records production's values and keeps the switch off if they differ. |
