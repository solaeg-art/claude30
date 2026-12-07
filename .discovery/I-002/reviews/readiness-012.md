# Review - readiness pass 012

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: readiness
Pass: 012
Reviewer-role: independent-challenger
Fresh-context: yes
Candidate: baselines/handoff/v014
Candidate-hash: sha256:21f63d0b46b2c9b92b6806ad1c208c056ba7ee24d4d4728af0a089fc80674233
Inputs: .discovery/I-002/baselines/handoff/v014/ (MANIFEST.md; artifacts/07-execution-handoff.md read in full, lines 1 to 570; the DEC files were listed but not read). Charter .discovery/_toolkit/roles/independent-challenger.md; template .discovery/_toolkit/templates/initiative/REVIEW.md; CLAUDE.md; .discovery/pex.config (not re-read; unchanged reliance on readiness-011's reading). Earlier pass reviews/readiness-011.md read in full (it carries F-001 to F-026). To check the packet's statements against what it cites: .discovery/I-002/MANIFEST.md (Q-110 row, the "Risks" acceptance rows, the 2026-12-07T22:57:12Z "Invalidations" row); design v006 04-system-design.md (E-6, E-7 and the "Bound rework" note, by search); /home/user/claude30/screenshots/T-020/front-fit-measurement.md. The execution clone /home/user/nakuru-poultry-platform was read with file reads only: .git/HEAD (refs/heads/main), refs/heads/main and refs/remotes/origin/main (both 6e967f8), refs/heads/t-020-task009 (1b63e92). Not checked: the aggregate hash (no shell; it matches the dispatch), `git ls-remote`, CI logs, the clone's working-tree state, the contents of 1b63e92. The dispatch held no drafts or author reasoning, and none were used.
Verdict: READY WITH ACCEPTED RISKS
Residual-risks: RISK-001, RISK-002, RISK-003, RISK-004, RISK-005, RISK-007, RISK-008, RISK-010, RISK-011, RISK-012, RISK-013, RISK-014, RISK-201, RISK-203, RISK-206, RISK-208

## Residual risks named for the human decision

- The header lists the MANIFEST "Risks" entries the packet links to SLICE-002, unchanged from v013. Each has an "accepted" row by komy in MANIFEST.md (RISK-014 re-accepted 2026-12-07). They are listed so komy (risk-owner) has the full set in front of him. This verdict accepts none of them.
- Named in prose only, as before: RISK-214 (sensitive profile enabled without the live acceptance run; Q-097, owner komy) and the TASK-010 exposure (planner public on the hosted test copy during the sitting; owner komy as data-owner). The lead still has to tell komy that MANIFEST "Profile-rationale" shows the old fail-closed wording.
- The 320-pixel wrapping that readiness-011 asked the lead to show komy is now answered: Q-110, "Acceptable (Recommended)", recorded in MANIFEST.md and cited in the packet.
- Not a risk entry, but komy should know before he approves (F-028): nobody has yet measured whether the allowed values are enough at 421 to 471 pixels. If they are not, TASK-009 stops again under S4.

## What v014 changed, checked

- Bound: every place that means I-002's narrow-phone block now reads `max-width:479.98px`: Prohibited-paths (1)(b), In-scope, Blast-radius, E-3, AC7. Every remaining "420" names I-001's own rule, the old measurement or history, and Prohibited-paths and AC7 keep I-001's `max-width:420px` rule byte-identical. S4 and Fixed-decisions still say "ADR-015 v005". The header states that design v006 governs wherever v005 is named, so this is not a contradiction.
- AC2 now checks the front page at 421, 428, 430, 440, 460, 472, 479 and 480 as well as the earlier widths, with font-size floors from 320 to 479 and original-base values from 480. AC7's switch-off recording adds 421 and 479. This matches design v006 VER-211 as quoted in 04-system-design.md.
- F-026: TASK-007 AC4, TASK-007 AC5 and TASK-008 AC4 are now in "Finished tasks at the final head". Each lists the files it relies on, what triggers a re-check, and who re-checks (komy as data-owner or architect). Fixed.
- Resume point: refs/heads/t-020-task009 in the clone holds 1b63e921bd6baa97250396f2c40d52fa44fd8851, matching the packet. HEAD is refs/heads/main, and main and origin/main hold 6e967f86f0458f6dadc75de0732b950e04ae7555, matching Base-sha.
- Blocking questions: none. Each task has 1 to 7 criteria. Repository, target branch and base SHA are present. No source files or estimates are prescribed beyond the files ADR-015 makes contractual.

## Findings

### F-027 - [low] The packet and design v006 give different overflow ranges for T-020 pass 2
- Where: 07-execution-handoff.md, header "Refresh after design v006" ("472 pixels wide at 421 to 471 pixel windows") and "Accepted non-blocking uncertainties", F-024 bullet ("472 wide at 421 to 471"). Against design v006 04-system-design.md E-6 ("scroll width 472 at every window from 421 to 479") and its "Bound rework" note.
- Problem: The packet says the overflow ran from 421 to 471 pixels. The design it cites says 421 to 479. The design's own note says that a 472-pixel page cannot overflow a window 472 pixels or wider. E-6 is also only "as reported by the coordinator", and the lead still has to record it in T-020.md. No measurement file is committed for it, unlike the 320, 360 and 420 measurements.
- Why it matters: Small. The bound (479.98) and AC2's widths (472 and 479 included) cover both readings, so the planner does not have to guess anything. But the packet should describe its evidence the way its source does, and the source should be a recorded file.
- Requested change: At the next refresh, make the range match design v006, or note the difference and which is right. Cite the T-020 pass 2 measurement as a recorded source once the lead has written it down.

### F-028 - [low] No measurement shows the allowed values fit at 421 to 471 pixels
- Where: 07-execution-handoff.md, Prohibited-paths (1)(b), "Accepted non-blocking uncertainties" (F-024 bullet, last sentence), TASK-009 AC2, S4. Source: screenshots/T-020/front-fit-measurement.md.
- Problem: The only fit measurement with the allowed values was taken at 320, 360 and 420, where I-001's own 420-pixel spacing rule also applies. There, the brand saved 32 pixels and the section bar 23 at 420. From 421 up, I-001's rule no longer applies and the page is 472 wide, so the block has to save at least 51 pixels at a 421 window, using only the brand size, the section-bar gap and the link size. The 420 figures (32 + 23 = 55) leave a margin of about 4 pixels. The section-bar gap may save more without I-001's tighter spacing, but nobody has measured it. Design v006 widened the bound without measuring the floor values at the new widths.
- Why it matters: This does not block, and the planner does not have to invent anything: AC2 checks these widths and S4 stops the work on failure. But this would be the third time TASK-009 stops on front-page fit. A failure would mean another design reopen, and Prohibited-paths (1)(b) leaves no other way to save space.
- Requested change: Before authorization, or as TASK-009's first recorded step, run the existing probe at 421, 440 and 471 with the v006 bound and the floor values, and record the result in the same place as the 320 to 420 measurement. If it does not fit, raise it with komy before building rather than after.

## Closure of earlier findings
> One row per finding from every earlier pass. Closure is exactly one of fixed,
> withdrawn, disputed (the note answers the author's reason) or accepted-risk
> (the note cites the RISK-NNN a human accepted with pex.sh risk accept).

| Finding | Pass | Closure | Note |
| --- | --- | --- | --- |
| F-001 | 001 | fixed | SLICE-001 matter, recorded in handoff v006, not carried. |
| F-002 | 001 | fixed | Thread values come only through the environment (TASK-009 AC6, TASK-010 AC5). app.env gets new entries only. |
| F-003 | 001 | fixed | Reader gaps were closed by TASK-004 (merged). The rest stays within RISK-003. |
| F-004 | 001 | fixed | TASK-010 keeps the client-side timing, the hold window and the attempt rule. The 2.0-second limit is never relaxed. |
| F-005 | 001 | fixed | The waiting address does not come back. The TASK-010 exposure is named in prose with komy as owner. |
| F-006 | 001 | fixed | TASK-009 AC5 compares the 462 original-base test ids across two runs, against 7d076b3. |
| F-007 | 001 | fixed | SLICE-001 matter, not carried. |
| F-008 | 001 | fixed | The put-back discipline stays in TASK-010 AC1 and AC6. |
| F-009 | 001 | fixed | TASK-004 AC6 keeps confirmation by someone other than the builder, with its re-check in "Finished tasks at the final head". |
| F-010 | 002 | fixed | S10 still routes a threaded-run failure to komy. |
| F-011 | 003 | fixed | SLICE-001 matter, not carried. |
| F-012 | 003 | fixed | SLICE-001 matter, not carried. |
| F-013 | 004 | fixed | S3 still states that no re-run rule applies, with the reason. |
| F-014 | 004 | fixed | RISK-214 is named in prose with komy as acceptance owner, citing Q-097. |
| F-015 | 005 | withdrawn | Moot, as readiness-006 recorded. |
| F-016 | 005 | withdrawn | Superseded by F-017, as readiness-006 recorded. |
| F-017 | 006 | fixed | The header still cites the 2026-12-04T18:36:23Z transition row and the Profile-rationale wording. |
| F-018 | 006 | fixed | Only TASK-009 and TASK-010 are to be planned and run. |
| F-019 | 007 | fixed | The Q-104 line-136 insertion is consistent across Prohibited-paths (1), S4, TASK-009 AC1 and AC7, against 7d076b3. |
| F-020 | 007 | fixed | Q-105 is unchanged. TASK-005 is merged. |
| F-021 | 007 | fixed | The TASK-008 AC5 email oracle is unchanged, and it is re-run at the final head. |
| F-022 | 008 | withdrawn | Superseded by F-023, as readiness-009 recorded. |
| F-023 | 009 | withdrawn | As readiness-010 recorded. TASK-005 is merged and not re-run. |
| F-024 | 010 | withdrawn | As readiness-011 recorded: the premise was wrong (`.brand small` is hidden below 521 px). The new 421 to 479 range is carried as F-028. |
| F-025 | 010 | fixed | "Finished tasks at the final head" states the oracle, the re-check triggers, the owners and the S3/S9 routes. |
| F-026 | 011 | fixed | TASK-007 AC4, TASK-007 AC5 and TASK-008 AC4 are now listed, each with the files it relies on, what triggers a re-check, and the re-check owner (komy as data-owner or architect). |
