# Review - design pass 037

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: design
Pass: 037
Reviewer-role: architecture-reviewer
Fresh-context: yes
Candidate: baselines/design/v038
Candidate-hash: sha256:7b9e1eb10b58eceeb698c4c29c2512dd57c68b19f8a8ff60e96fd628df37888d
Inputs: .discovery/I-002/baselines/design/v038/. I read MANIFEST.md, ADR-014 and the new ADR-025 in full. In 04-system-design.md I read lines 1-70 (header), 390-439 ("What pass 039 changes" and the start of "How the decisions and observations land"), 596-726 (integrations rows from the word lists to money settings, and "Deployment" through "Mail time limit"), 1320-1345 (failure table rows), 1540-1690 ("Order of edits to shared files", "Front-door logs (T-084)", "Change-control T-084", "Change-control Q-228", the start of "Rollback"), 1900-1925 ("Delegated to implementation" end, "Questions for komy" pass 039) and 2640-2656 (readiness end). I also searched 04 for "pass 039", "Q-228", "Q-229", "ADR-024", "threads", "front-door address missing" and the trace rows for FR-012, FR-018, NFR-002 and CON-001. In 05-data-and-risk.md I read lines 380-395 (failure-mode rows and the opening of "Requirement risks after design"), 720-774 (end of RISK-228, RISK-229, RISK-230, VER-201 to VER-204) and 876-887 (end of VER-219, VER-221). I read ADR-013 in full and the headings of DEC-002 and DEC-012's options. To find what changed, I compared the v038 manifest fingerprints with the v037 MANIFEST.md only and read nothing else from v037: 04, 05 and ADR-014 changed, ADR-025 is new, every other file is byte-identical. From the approved requirements v041 (cited by the v038 manifest), I read the headings of FR-012, FR-018 and NFR-002 and the CON-001 statement in 02-requirements.md. I also read .discovery/_toolkit/roles/architecture-reviewer.md, the REVIEW.md template, CLAUDE.md and .discovery/I-002/reviews/design-036.md in full; design-036 was used for its finding and closure table. I did not open the execution repository, so the claims about `apps/core/alerts.py`, `apps/planner/address_limit.py`, `apps/planner/client.py` and the kept tests at c95909a are taken from the candidate. The Candidate-hash comes from the lead's dispatch; I had no shell and could not recompute it. The v038 manifest gives Previous v037 sha256:d41e9032..., which matches design-036's Candidate-hash, and Parent-requirements v041 sha256:4119337e..., unchanged.
Verdict: CHANGES_REQUESTED
Residual-risks: this review accepts none. RISK-229 and RISK-230 are new and await komy's decision as risk-owner, with RISK-201 (pass-038 wording), RISK-217 (pass-035 wording) and RISK-228.

## Summary for the lead

**What v038 is.** Designer pass 039 builds komy's answer to Q-228 ("Build them in now") after he reopened gate 4. It adds two launch safeguards. (1) ADR-025 sets a 10-second mail time limit as one added line at the end of `config/settings/base.py`. It also makes the planner's alerts sent inside a farmer's request whole or nothing. (2) ADR-014 adds three production startup refusals: Claude key, Claude model setting and front-door setting missing. Q-229 (a) is respected: no runbook line changes.

**What is right.**
- **Options and boundary.** ADR-025 compares four options honestly. It explains why `apps/core/alerts.py` stays unchanged (ADR-015, CON-001) and why the setting goes at the file's end, so the two kept tests that read the file pass. The effect on I-001's own mails is stated, and the sponsor's allowance under CON-001 is named.
- **The 10-second value.** It is justified against the 90-second Claude budget and the 120-second web timeout. It is disclosed as the designer's value, approved with the design, so no human decision is made quietly. The per-step (not per-send) nature of the bound is named in RISK-229 (2).
- **Startup refusals.** Their scope is exact. They apply only in production, and unset, empty or spaces-only all count as missing. They check presence only, and the residual for a present but wrong value is named in RISK-230. komy's page shows the setting's name and never its value. Recovery needs no release. They need no shared file and respect the kept `PLANNER_MODEL` test. VER-204's added cases test each refusal on its own, with the switch on and off, and include a positive case and a test-settings case.
- **Consistency.** ADR-014, ADR-025, the alerts row, "Deployment", the two failure rows, "Order of edits", the delegated line, "Change-control Q-228", 05's failure modes, RISK-229, RISK-230, VER-204 and VER-221 agree with each other.

**New findings:** F-094 (medium), F-095 (low), F-096 (low).

**Observations (not defects):**
- **Split table, again.** "Order of edits to shared files" still has the blank line (04 line 1551). The new `config/settings/base.py` row now also falls in the part that will not render as a table. The table also has two rows for `config/settings/base.py` (lines 1548 and 1553). "Placed at the end of the file after every existing line" should say whether that means after the picture-key lines that I-002 itself adds.
- **Possible duplicate email.** A silent mail server can stop after it has accepted the message. In that case the email may still arrive. Because the send counted as failed, the next occurrence sends it again, so komy may get a duplicate. This is harmless, but RISK-229 could say so.
- **Still standing from design-036:**
  - The evidence behind T-084 is not recorded as an SRC file.
  - komy's reopen choices are not recorded in a DEC. This pass adds Q-228 to that list.
  - The release must carry komy's confirmed KES hold and limit.
  - RISK-217's title still uses its old framing.
  - design-030's optional VER-003 note is still open.

**Items for the lead, not design defects.** Before design approval:
- komy answers Q-197.
- komy, as risk-owner, accepts RISK-012 and RISK-003 (pass-031 wording).
- komy approves the two drawing lines.
- komy, as risk-owner, decides on:
  - RISK-201 (pass-038 wording)
  - RISK-217 (pass-035 wording)
  - RISK-228
  - RISK-229
  - RISK-230

Two packets need the sponsor's allowance under CON-001: the `config/settings/base.py` line and the Caddyfile and test-line change. Before the first real sending, komy confirms Q-219 and Q-220.

A CHANGES_REQUESTED here approves nothing and accepts no risk. Design approval and the risk decisions remain komy's.

## Findings

### F-094 - [medium] Whole-or-nothing request-path alerts remove the one-per-day bound on mail waits, so a lasting fault can tie up web threads on every submit
- Where: `artifacts/adr/ADR-025.md` Decision (2) and Consequences; 04 "Integrations and public contracts" alerts row, failure row "Alert email (pass 039)", "Change-control Q-228"; 05 RISK-229, VER-221, VER-202; ADR-013 (front-door alerts on a submit).
- Problem: Today, per "Change-control Q-228", a failed front-door alert send still leaves a record that holds the next try back 24 hours. So a silent mail server holds at most one submit per day for that alert. ADR-025 (2) removes the record on a failed send, so that de-duplication no longer applies while mail is down. The trigger can last: the front door sends no forwarded address, or its name does not resolve. RISK-230 names such a misconfiguration as able to pass startup. In that state, every submit retries the alert and waits at least 10 seconds on a web thread. RISK-229 (2) says the wait can approach the 120-second timeout. The design does not say whether these front-door alerts are sent before or after the planner's admission limit of 4 (DEC-012). If they are sent before, the number of web threads held this way has no bound. Then the sign-in and group-buying pages can stall, which breaks the containment DEC-012 relies on and VER-202 measures (NFR-002, CON-001). Alert (c) repeats the same way on every lasting refusal, though inside admission. RISK-229 names neither the repetition nor the risk of running out of threads. VER-221 tests one submit during the silence and one after it, never repeated submits during it.
- Why it matters: This pass's change makes a two-fault case worse (planner fault plus silent mail). Before, it cost one long hang a day. Now it can hold every submit, and with them platform pages. The design claims the opposite: "can no longer hold a farmer's page ... without end".
- Requested change: State and bound what happens when request-path planner alerts keep failing. For example, a short back-off held only in memory after a failed request-path send, or sending them only inside the planner's admission limit; the designer chooses. Say where the front-door alerts sit relative to admission. Name any residual in RISK-229. Extend VER-221 or VER-202 with repeated submits against the silent server, and check that platform pages still answer within VER-202's 2 seconds.

### F-095 - [low] The requirement trace rows do not carry the pass-039 additions
- Where: 04 requirement trace table: FR-012 (line 500), FR-018 (line 506, "Unchanged"), NFR-002 (line 516) and CON-001 (line 522).
- Problem: ADR-025 and VER-221 link FR-012, FR-018, NFR-002 and CON-001. ADR-014's new refusals serve FR-012 (no silent "no answer") and FR-018 (the front-door setting behind the per-address count). Yet the trace rows still list only ADR-006/VER-021, ADR-013/VER-030/VER-203, ADR-006/ADR-020 and ADR-015/ADR-018, and FR-018 still reads "Unchanged". The header's change list does not include the trace table.
- Why it matters: The slicer maps requirements to building work through these rows. A slicer reading them would not see that ADR-025, VER-221 or the new VER-204 cases bear on these requirements, or that CON-001 now has one more allowed shared line.
- Requested change: Update the four trace rows so each names the pass-039 ADRs and VERs that now cover it, and list the trace table in the header's change list.

### F-096 - [low] ADR-025 (4)'s launch check of a non-SMTP production mail sender has no verification that runs where it applies
- Where: ADR-025 Decision (4) ("a launch check of that release (VER-221)"); 05 RISK-229 Treatment ("a launch check of any non-SMTP mail sender's own time limit"); VER-221 (Environment "test copy with made-up data, loopback only"); "Change-control Q-228" (SLICE-016's guided mail-timeout check "covered by these").
- Problem: VER-221 checks that production *settings* select Django's SMTP sender. The design says production's mail sender only "defaults to SMTP", so production's environment can choose another. VER-221 runs only on a loopback test copy and has no step that reads the production environment's real mail sender. At the same time, "Change-control Q-228" lets the slicer drop SLICE-016's guided check of the mail time limit, because these checks are said to cover it. As a result, the treatment RISK-229 relies on for case (4) has no owner or place in any VER.
- Why it matters: If production's environment selects another mail sender, the 10-second limit silently does not apply, and the original hang returns in production only. That is the one place the safeguard is for.
- Requested change: Give ADR-025 (4) a concrete verification step, with an environment and an evidence owner, that confirms which mail sender production's environment actually uses. If that sender is not SMTP, the step confirms its time limit. This can be a VER-221 inspection at launch, or a line kept in SLICE-016. Make "Change-control Q-228" say which.

## Closure of earlier findings
> One row per finding from every earlier pass. Closure is exactly one of fixed,
> withdrawn, disputed (the note answers the author's reason) or accepted-risk
> (the note cites the RISK-NNN a human accepted with pex.sh risk accept).

| Finding | Pass | Closure | Note |
| --- | --- | --- | --- |
| F-001 | 001 | fixed | Closed in pass 002, as design-021 records; v038 changes only ADR-014, the new ADR-025, the pass-039 parts of 04 and 05 listed in their headers, and does not reopen it. |
| F-002 | 001 | fixed | Closed in pass 002, as design-021 records; v038 does not reopen it. |
| F-003 | 001 | fixed | Closed in pass 002, as design-021 records; v038 does not reopen it. |
| F-004 | 001 | fixed | Closed in pass 002, as design-021 records; v038 does not reopen it. |
| F-005 | 001 | fixed | Closed in pass 002, as design-021 records; v038 does not reopen it. |
| F-006 | 001 | fixed | Closed in pass 002, as design-021 records; v038 does not reopen it. |
| F-007 | 001 | fixed | Closed in pass 002, as design-021 records; v038 does not reopen it. |
| F-008 | 001 | fixed | Closed in pass 002, as design-021 records; v038 does not reopen it. |
| F-009 | 001 | fixed | Closed in pass 002, as design-021 records; v038 does not reopen it. |
| F-010 | 001 | fixed | Closed in pass 002, as design-021 records; v038 does not reopen it. |
| F-011 | 001 | fixed | Closed in pass 002, as design-021 records; v038 does not reopen it. |
| F-012 | 001 | fixed | Closed in pass 002, as design-021 records; v038 does not reopen it. |
| F-013 | 001 | fixed | Closed in pass 002, as design-021 records; v038 does not reopen it. |
| F-014 | 001 | fixed | Closed in pass 002, as design-021 records; v038 does not reopen it. |
| F-015 | 002 | withdrawn | Superseded by F-023 to F-026, which are fixed. |
| F-016 | 002 | withdrawn | Superseded by F-023 to F-026, which are fixed. |
| F-017 | 002 | withdrawn | Superseded by F-023 to F-026, which are fixed. |
| F-018 | 002 | withdrawn | Superseded by F-023 to F-026, which are fixed. |
| F-019 | 003, 004 | fixed | Closed in passes 004 and 005, as design-021 records; v038 does not reopen it. |
| F-020 | 003, 004 | fixed | Closed in passes 004 and 005, as design-021 records; v038 does not reopen it. |
| F-021 | 003, 004 | fixed | Closed in passes 004 and 005, as design-021 records; v038 does not reopen it. |
| F-022 | 003, 004 | fixed | Closed in passes 004 and 005, as design-021 records; v038 does not reopen it. |
| F-023 | 003, 004 | fixed | Closed in passes 004 and 005, as design-021 records; ADR-005 is byte-identical in v038. Not reopened. |
| F-024 | 003, 004 | fixed | Closed in passes 004 and 005, as design-021 records; v038 does not reopen it. |
| F-025 | 003, 004 | fixed | Closed in passes 004 and 005, as design-021 records; v038 does not reopen it. |
| F-026 | 003, 004 | fixed | Closed in passes 004 and 005, as design-021 records; v038 does not reopen it. |
| F-027 | 003, 004 | fixed | Closed in passes 004 and 005, as design-021 records; v038 does not reopen it. |
| F-028 | 003, 004 | fixed | Closed in passes 004 and 005, as design-021 records; v038 does not reopen it. |
| F-029 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-030 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-031 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-032 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-033 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-034 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-035 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-036 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-037 | 007 | fixed | Closed in pass 008, as design-021 records; v038 does not reopen it. |
| F-038 | 007 | fixed | Closed in pass 008, as design-021 records; v038 does not reopen it. |
| F-039 | 007 | fixed | Closed in pass 008, as design-021 records; v038 does not reopen it. |
| F-040 | 007 | fixed | Closed in pass 008, as design-021 records; v038 does not reopen it. |
| F-041 | 007 | fixed | Closed in pass 008, as design-021 records; v038 does not reopen it. |
| F-042 | 007 | fixed | Closed in pass 008, as design-021 records; v038 does not reopen it. |
| F-043 | 007 | fixed | Closed in pass 008, as design-021 records; v038 does not reopen it. |
| F-044 | 007 | fixed | Closed in pass 008, as design-021 records; v038 does not reopen it. |
| F-045 | 007 | fixed | Closed in pass 008, as design-021 records; v038 does not reopen it. |
| F-046 | 007 | fixed | Closed in pass 008, as design-021 records; v038 does not reopen it. |
| F-047 | 008 | fixed | Closed in pass 009, as design-021 records; v038 does not reopen it. |
| F-048 | 008 | fixed | Closed in pass 009, as design-021 records; v038 does not reopen it. |
| F-049 | 008 | fixed | Closed in pass 009, as design-021 records; v038 does not reopen it. |
| F-050 | 009 | withdrawn | Closed this way in design-010 to design-036; v038 does not reopen it. |
| F-051 | 009 | withdrawn | Closed this way in design-010 to design-036; v038 does not reopen it. |
| F-052 | 009 | withdrawn | Closed this way in design-010 to design-036; v038 does not reopen it. |
| F-053 | 010 | fixed | ADR-014 changed in v038, but only by the pass-039 context sentence, the three refusals and one Consequences clause; the "launch time cannot move later" text (earliest-value rule, no hand edit, mismatch refusal) is unchanged, and ADR-021 is byte-identical. Not reopened. |
| F-054 | 010 | fixed | ADR-019 and ADR-021 are byte-identical in v038. Not reopened. |
| F-055 | 010 | fixed | ADR-017 is byte-identical in v038. Not reopened. |
| F-056 | 010 | fixed | ADR-019 is byte-identical in v038. Not reopened. |
| F-057 | 010 | fixed | ADR-020 is byte-identical; the picture state list is outside the pass-039 change list. Not reopened. |
| F-058 | 010 | fixed | ADR-022 is byte-identical in v038. Not reopened. |
| F-059 | 010 | fixed | ADR-021 is byte-identical in v038. Not reopened. |
| F-060 | 010 | fixed | ADR-020 is byte-identical in v038. Not reopened. |
| F-061 | 010 | fixed | ADR-020 is byte-identical in v038. Not reopened. |
| F-062 | 010 | fixed | ADR-023 is byte-identical in v038. Not reopened. |
| F-063 | 011 | fixed | ADR-019 is byte-identical; the 7-day release rows are outside the pass-039 change list. Not reopened. |
| F-064 | 011 | fixed | ADR-019 is byte-identical; the admission row is outside the pass-039 change list. Not reopened. |
| F-065 | 011 | fixed | ADR-019 and ADR-007 are byte-identical in v038. Not reopened. |
| F-066 | 011 | fixed | ADR-021 is byte-identical in v038. Not reopened. |
| F-067 | 011 | fixed | ADR-020 is byte-identical; the loop-hang row (04 line 1323) is unchanged. Not reopened. |
| F-068 | 011 | fixed | ADR-014's "Precision and recovery" text (whole seconds UTC, "launch time format", corrected release) is unchanged in v038; the failure row "Launch time" (04 line 1338) is unchanged. Not reopened. |
| F-069 | 012 | fixed | ADR-007 and ADR-012 are byte-identical in v038. Not reopened. |
| F-070 | 012 | fixed | ADR-019 is byte-identical in v038. Not reopened. |
| F-071 | 013 | fixed | ADR-007 and ADR-012 are byte-identical in v038. Not reopened. |
| F-072 | 016 | fixed | ADR-004 is byte-identical; the VER-039 "no reply" text in "Deployment" (04 lines 664-685) is unchanged. Not reopened. |
| F-073 | 018 | fixed | ADR-011 is byte-identical in v038. Not reopened. |
| F-074 | 019 | fixed | ADR-011 and ADR-003 are byte-identical in v038. Not reopened. |
| F-075 | 022 | fixed | ADR-018 is byte-identical; the restore-runbook row of "Order of edits to shared files" (04 line 1550) is unchanged and "Rollback" is outside the pass-039 change list. Not reopened. |
| F-076 | 024 | fixed | ADR-004 is byte-identical in v038. Not reopened. |
| F-077 | 024 | fixed | ADR-004 is byte-identical in v038. Not reopened. |
| F-078 | 024 | fixed | ADR-004 is byte-identical in v038. Not reopened. |
| F-079 | 025 | fixed | ADR-004 is byte-identical in v038. Not reopened. |
| F-080 | 026 | fixed | ADR-004 is byte-identical in v038. Not reopened. |
| F-081 | 027 | fixed | ADR-004 is byte-identical in v038. Not reopened. |
| F-082 | 028 | fixed | ADR-004 is byte-identical in v038. Not reopened. |
| F-083 | 028 | fixed | ADR-004 is byte-identical; 05 changes only in two failure-mode rows, RISK-229, RISK-230, VER-204, VER-221 and one sentence of "Requirement risks after design", not RISK-003 or RISK-012. Not reopened. |
| F-084 | 029 | fixed | ADR-004 is byte-identical in v038. Not reopened. |
| F-085 | 031 | fixed | ADR-019 is byte-identical; 04 "Unknown cost" and the picture-answer row are outside the pass-039 change list. Not reopened. |
| F-086 | 031 | fixed | VER-216 (8) is outside 05's pass-039 changes. Not reopened. |
| F-087 | 032 | fixed | ADR-020 is byte-identical in v038. Not reopened. |
| F-088 | 032 | fixed | The "Money settings" row (04 line 603) and flow 17 are unchanged. Not reopened. |
| F-089 | 032 | fixed | ADR-019 is byte-identical; VER-216 is outside 05's pass-039 changes. Not reopened. |
| F-090 | 033 | fixed | ADR-019 is byte-identical; VER-220 is outside 05's pass-039 changes. Not reopened. |
| F-091 | 033 | fixed | The picture state list and flows 3 and 11 are outside the pass-039 change list. Not reopened. |
| F-092 | 033 | fixed | VER-216, VER-210 and the failure-mode row are outside 05's pass-039 changes. Not reopened. |
| F-093 | 034 | fixed | The failure table's picture-request rows (04 lines 1320-1324 read) are unchanged; pass 039 only appends two rows at the table's end. Not reopened. |
