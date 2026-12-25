# Review - design pass 036

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: design
Pass: 036
Reviewer-role: architecture-reviewer
Fresh-context: yes
Candidate: baselines/design/v037
Candidate-hash: sha256:d41e9032e6714b585155cc176e5e38a55d20d5610bc94e8b98027f0eb66e210a
Inputs: .discovery/I-002/baselines/design/v037/. I read MANIFEST.md and ADR-005 in full. In 04-system-design.md I read lines 1-60 (header), 1496-1577 ("Order of edits to shared files", "Front-door logs (T-084)", "Change-control T-084"), 1725-1736 (the worker-service alternative) and the SPIKE-005 and SPIKE-006 rows (1769-1770). I also searched 04 for "T-084", "CON-001", "Caddy", "502", "front door" and "pass 038". In 05-data-and-risk.md I read the header (lines 1-4), the Logs row (141), RISK-201 (444-453) and VER-201 (719-724). To find what changed, I compared the v037 manifest fingerprints with the v036 MANIFEST.md only, and read nothing else from v036. From the approved requirements v041 (cited by the v037 manifest), I read CON-001 and the heading of BR-005 in 02-requirements.md. I also read .discovery/_toolkit/roles/architecture-reviewer.md, CLAUDE.md, .discovery/pex.config and .discovery/I-002/reviews/design-035.md in full; design-035 was used for its finding and closure table. The dispatch also offered the execution repository (kenya-poultry at 139123d) for read-only checks. I did not open it, because the charter limits my inputs to the list above. So the claims about the Caddyfile's `{$CADDY_GLOBAL}` line, its tab indentation and the banned patterns in I-001's test are taken from the candidate and not checked against the code. The Candidate-hash comes from the lead's dispatch. I had no shell and could not recompute it. The v037 manifest gives Previous v036 sha256:3f59b849..., which matches design-035's Candidate-hash, and Parent-requirements v041 sha256:4119337e..., unchanged.
Verdict: PASS
Residual-risks: this review accepts none. RISK-201 has a new Treatment and a new Remaining clause (pass 038). RISK-217 (pass-035 wording) and RISK-228 still await komy's decision as risk-owner.

## Summary for the lead

**What v037 is.** This is designer pass 038, a change-control return from execution T-084 (TASK-054, open question 4). The header says komy reopened gate 4. Compared with v036, three files changed: `04-system-design.md`, `05-data-and-risk.md` and `ADR-005`. Every other ADR, DEC and evidence file is byte-identical. The parent requirements are still v041.

**The problem it fixes.** While the web process is stopped (any deploy or restart), the front door (Caddy) writes one error line per request. Each line holds the full address, including the plan-link token or picture key, and the client address. BR-005 does not allow logs to hold the link at all. The design correctly says a risk acceptance cannot waive this, because BR-005 is a requirement.

**What is right.**
- **Options are compared honestly.** Five options are laid out, A to D plus the status quo, with coverage, test method, cons and exit cost for each. Option A excludes `http.log.error` and `http.handlers` from Caddy's default log. It is the only option that covers both the handler-error line and the mid-answer abort line on every version checked, with no I-001 banned words and no visible page change. B depends on the version and misses the aborts. C would need a second I-001 test line changed. D drops TLS lines too. The choice sits under DEC-008 through ADR-005, which is the right place.
- **Boundary and contract.** The Caddyfile change is stated exactly: three lines, where they go, and added lines only. I-001's test changes in only one digest value and needs the sponsor's allowance (CON-001). `compose.yaml`, including the `caddy:2` tag, stays unchanged. The slicer instructions (one building task, merged and deployed before TASK-032 and TASK-054's sitting) are clear.
- **Reversibility.** The exit cost is stated (remove three lines, minutes). Pinning the image tag is named as a later, reversible narrowing.
- **Verification has a negative control.** VER-201 now runs with the web process stopped on a local compose copy. It expects 0 markers with the changed Caddyfile and requires that the same run on the Base-sha Caddyfile does find them, so the search is proven able to find. `caddy adapt` checks the exclusion. The hosted test copy records `caddy version`, and the check is repeated on production's front door at SPIKE-006. This answers the main uncertainty in the source reading with an empirical test.
- **Consistency.** ADR-005, the Logs row in 05, RISK-201's Treatment and residual, VER-201, SPIKE-005 and SPIKE-006 all say the same thing. The operational cost is stated in ADR-005's Consequences: the front door no longer records failed requests for anyone, platform included, and outages show in `docker compose ps` and the web journal. The residual is named in RISK-201 with risk-owner as acceptance owner: a later `caddy:2` that logs requests under another name, or a different production front door.

**New findings:** none.

**Observations (not defects):**
- **Split table.** In "Order of edits to shared files", a blank line (04 line 1507) separates the Caddyfile and test-file rows from the rest of the table. In rendered markdown those two rows will not show as table rows. "Change-control T-084" names both rows, so the contract is not lost, but the lead can have the blank line removed in any later pass. In the same section, the intro "as added lines only" does not strictly fit the test-file row, which changes a value; the row's own text is exact.
- **Worker-service sentence.** "Picture making" (04 line 1734) still calls a deploy-file change something "CON-001 excludes". That is now loosely worded next to an allowed Caddyfile change. CON-001 in v041 allows test changes a packet explicitly allows, which the Caddyfile row relies on through the test row. This is a wording issue, not a conflict.
- **Evidence not on record.** The facts behind the change are not recorded as an SRC file in the candidate: the T-084 local reproduction, which ADR-005 cites as `evidence/I002-TASK-032/guide.md`, a path outside the bundle, and the Caddy source reading of v2.11.9 and v2.4.6. VER-201's negative-control run keeps this from being a defect, but an SRC record would make the basis checkable later.
- **`{$CADDY_GLOBAL}` value.** The added `log default` block sits after the `{$CADDY_GLOBAL}` placeholder. If any environment's value of that placeholder ever holds its own `log default` or a level setting, the result could differ. The hosted K39 to K41 run and SPIKE-006 test the real environments end to end, so this is covered. I note it because I did not read the code.
- **komy's choice not in a DEC.** komy's reopening of gate 4 and his choice to fix rather than accept (2026-12-25) appear only in the design text. No DEC records them. The lead may want them on record through the usual pex step.
- **Readiness section out of date.** "Readiness for design review" still ends at pass 036 and mentions neither pass 037 nor pass 038. The header and "Change-control T-084" carry the record.
- **Still standing:**
  - From design-032 to design-035: the release must carry komy's confirmed KES hold and limit.
  - RISK-217's title still uses its pre-pass-035 framing.
  - design-030's optional VER-003 note is still open.

**Items for the lead, not design defects.** Before design approval:
- komy answers Q-197.
- komy, as risk-owner, accepts RISK-012 and RISK-003 in their pass-031 wording.
- komy approves the two drawing lines.
- komy, as risk-owner, decides on:
  - RISK-217 (pass-035 wording)
  - RISK-228
  - RISK-201 in its pass-038 wording (new Treatment and Remaining clause)

The packet for the Caddyfile task must carry the sponsor's allowance for the I-001 test-line change (CON-001). Before the first real sending, komy confirms the KES picture hold and the per-plan limit (Q-219, Q-220).

A PASS here means only that this reviewer found no open design defect. It approves nothing and accepts no risk. Design approval and the risk decisions remain komy's.

## Findings

None new in this pass.

## Closure of earlier findings
> One row per finding from every earlier pass. Closure is exactly one of fixed,
> withdrawn, disputed (the note answers the author's reason) or accepted-risk
> (the note cites the RISK-NNN a human accepted with pex.sh risk accept).

| Finding | Pass | Closure | Note |
| --- | --- | --- | --- |
| F-001 | 001 | fixed | Closed in pass 002, as design-021 records; v037 changes only ADR-005, 04's front-door and change-control text, and 05's Logs row, RISK-201 and VER-201, and does not reopen it. |
| F-002 | 001 | fixed | Closed in pass 002, as design-021 records; v037 does not reopen it. |
| F-003 | 001 | fixed | Closed in pass 002, as design-021 records; v037 does not reopen it. |
| F-004 | 001 | fixed | Closed in pass 002, as design-021 records; v037 does not reopen it. |
| F-005 | 001 | fixed | Closed in pass 002, as design-021 records; v037 does not reopen it. |
| F-006 | 001 | fixed | Closed in pass 002, as design-021 records; v037 does not reopen it. |
| F-007 | 001 | fixed | Closed in pass 002, as design-021 records; v037 does not reopen it. |
| F-008 | 001 | fixed | Closed in pass 002, as design-021 records; v037 does not reopen it. |
| F-009 | 001 | fixed | Closed in pass 002, as design-021 records; v037 does not reopen it. |
| F-010 | 001 | fixed | Closed in pass 002, as design-021 records; v037 does not reopen it. |
| F-011 | 001 | fixed | Closed in pass 002, as design-021 records; v037 does not reopen it. |
| F-012 | 001 | fixed | Closed in pass 002, as design-021 records; v037 does not reopen it. |
| F-013 | 001 | fixed | Closed in pass 002, as design-021 records; v037 does not reopen it. |
| F-014 | 001 | fixed | Closed in pass 002, as design-021 records; v037 does not reopen it. |
| F-015 | 002 | withdrawn | Superseded by F-023 to F-026, which are fixed. |
| F-016 | 002 | withdrawn | Superseded by F-023 to F-026, which are fixed. |
| F-017 | 002 | withdrawn | Superseded by F-023 to F-026, which are fixed. |
| F-018 | 002 | withdrawn | Superseded by F-023 to F-026, which are fixed. |
| F-019 | 003, 004 | fixed | Closed in passes 004 and 005, as design-021 records; v037 does not reopen it. |
| F-020 | 003, 004 | fixed | Closed in passes 004 and 005, as design-021 records; v037 does not reopen it. |
| F-021 | 003, 004 | fixed | Closed in passes 004 and 005, as design-021 records; v037 does not reopen it. |
| F-022 | 003, 004 | fixed | Closed in passes 004 and 005, as design-021 records; v037 does not reopen it. |
| F-023 | 003, 004 | fixed | Closed in passes 004 and 005, as design-021 records; ADR-005's catch-all planner route text is unchanged in v037. Not reopened. |
| F-024 | 003, 004 | fixed | Closed in passes 004 and 005, as design-021 records; v037 does not reopen it. |
| F-025 | 003, 004 | fixed | Closed in passes 004 and 005, as design-021 records; v037 does not reopen it. |
| F-026 | 003, 004 | fixed | Closed in passes 004 and 005, as design-021 records; v037 does not reopen it. |
| F-027 | 003, 004 | fixed | Closed in passes 004 and 005, as design-021 records; v037 does not reopen it. |
| F-028 | 003, 004 | fixed | Closed in passes 004 and 005, as design-021 records; v037 does not reopen it. |
| F-029 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-030 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-031 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-032 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-033 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-034 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-035 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-036 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-037 | 007 | fixed | Closed in pass 008, as design-021 records; v037 does not reopen it. |
| F-038 | 007 | fixed | Closed in pass 008, as design-021 records; v037 does not reopen it. |
| F-039 | 007 | fixed | Closed in pass 008, as design-021 records; v037 does not reopen it. |
| F-040 | 007 | fixed | Closed in pass 008, as design-021 records; v037 does not reopen it. |
| F-041 | 007 | fixed | Closed in pass 008, as design-021 records; v037 does not reopen it. |
| F-042 | 007 | fixed | Closed in pass 008, as design-021 records; v037 does not reopen it. |
| F-043 | 007 | fixed | Closed in pass 008, as design-021 records; v037 does not reopen it. |
| F-044 | 007 | fixed | Closed in pass 008, as design-021 records; v037 does not reopen it. |
| F-045 | 007 | fixed | Closed in pass 008, as design-021 records; v037 does not reopen it. |
| F-046 | 007 | fixed | Closed in pass 008, as design-021 records; v037 does not reopen it. |
| F-047 | 008 | fixed | Closed in pass 009, as design-021 records; v037 does not reopen it. |
| F-048 | 008 | fixed | Closed in pass 009, as design-021 records; v037 does not reopen it. |
| F-049 | 008 | fixed | Closed in pass 009, as design-021 records; v037 does not reopen it. |
| F-050 | 009 | withdrawn | Closed this way in design-010 to design-035; v037 does not reopen it. |
| F-051 | 009 | withdrawn | Closed this way in design-010 to design-035; v037 does not reopen it. |
| F-052 | 009 | withdrawn | Closed this way in design-010 to design-035; v037 does not reopen it. |
| F-053 | 010 | fixed | ADR-014 and ADR-021 are byte-identical in v037. Not reopened. |
| F-054 | 010 | fixed | ADR-019 and ADR-021 are byte-identical in v037. Not reopened. |
| F-055 | 010 | fixed | ADR-017 is byte-identical in v037. Not reopened. |
| F-056 | 010 | fixed | ADR-019 is byte-identical in v037. Not reopened. |
| F-057 | 010 | fixed | ADR-020 is byte-identical; the picture state list is outside the pass-038 change list. Not reopened. |
| F-058 | 010 | fixed | ADR-022 is byte-identical in v037. Not reopened. |
| F-059 | 010 | fixed | ADR-021 is byte-identical in v037. Not reopened. |
| F-060 | 010 | fixed | ADR-020 is byte-identical in v037. Not reopened. |
| F-061 | 010 | fixed | ADR-020 is byte-identical in v037. Not reopened. |
| F-062 | 010 | fixed | ADR-023 is byte-identical in v037. Not reopened. |
| F-063 | 011 | fixed | ADR-019 is byte-identical; the 7-day release rows are outside the pass-038 change list. Not reopened. |
| F-064 | 011 | fixed | ADR-019 is byte-identical; the admission row is outside the pass-038 change list. Not reopened. |
| F-065 | 011 | fixed | ADR-019 and ADR-007 are byte-identical in v037. Not reopened. |
| F-066 | 011 | fixed | ADR-021 is byte-identical in v037. Not reopened. |
| F-067 | 011 | fixed | ADR-020 is byte-identical; the loop-hang row is outside the pass-038 change list. Not reopened. |
| F-068 | 011 | fixed | ADR-014 is byte-identical in v037. Not reopened. |
| F-069 | 012 | fixed | ADR-007 and ADR-012 are byte-identical in v037. Not reopened. |
| F-070 | 012 | fixed | ADR-019 is byte-identical in v037. Not reopened. |
| F-071 | 013 | fixed | ADR-007 and ADR-012 are byte-identical in v037. Not reopened. |
| F-072 | 016 | fixed | ADR-004 is byte-identical in v037. Not reopened. |
| F-073 | 018 | fixed | ADR-011 is byte-identical in v037. Not reopened. |
| F-074 | 019 | fixed | ADR-011 and ADR-003 are byte-identical in v037. Not reopened. |
| F-075 | 022 | fixed | ADR-018 is byte-identical; the restore-runbook row of "Order of edits to shared files" (04 line 1506) is unchanged and "Rollback" is outside the pass-038 change list. Not reopened. |
| F-076 | 024 | fixed | ADR-004 is byte-identical in v037. Not reopened. |
| F-077 | 024 | fixed | ADR-004 is byte-identical in v037. Not reopened. |
| F-078 | 024 | fixed | ADR-004 is byte-identical in v037. Not reopened. |
| F-079 | 025 | fixed | ADR-004 is byte-identical in v037. Not reopened. |
| F-080 | 026 | fixed | ADR-004 is byte-identical in v037. Not reopened. |
| F-081 | 027 | fixed | ADR-004 is byte-identical in v037. Not reopened. |
| F-082 | 028 | fixed | ADR-004 is byte-identical in v037. Not reopened. |
| F-083 | 028 | fixed | ADR-004 is byte-identical; 05 changes only in its Logs row, RISK-201 and VER-201, not RISK-003 or RISK-012. Not reopened. |
| F-084 | 029 | fixed | ADR-004 is byte-identical in v037. Not reopened. |
| F-085 | 031 | fixed | ADR-019 is byte-identical; 04 "Unknown cost" and the picture-answer row are outside the pass-038 change list. Not reopened. |
| F-086 | 031 | fixed | 05 changes only in its Logs row, RISK-201 and VER-201, so VER-216 (8) is unchanged. Not reopened. |
| F-087 | 032 | fixed | ADR-020 is byte-identical in v037. Not reopened. |
| F-088 | 032 | fixed | The "Money settings" row and flow 17 are outside the pass-038 change list. Not reopened. |
| F-089 | 032 | fixed | ADR-019 is byte-identical; VER-216 is outside 05's pass-038 changes. Not reopened. |
| F-090 | 033 | fixed | ADR-019 is byte-identical; VER-220 is outside 05's pass-038 changes. Not reopened. |
| F-091 | 033 | fixed | The picture state list and flows 3 and 11 are outside the pass-038 change list. Not reopened. |
| F-092 | 033 | fixed | VER-216, VER-210 and the failure-mode row are outside 05's pass-038 changes. Not reopened. |
| F-093 | 034 | fixed | The failure table's picture-request rows are outside the pass-038 change list; the 429/5xx row (04 line 1273) still carries the "Unknown cost" clause. Not reopened. |
