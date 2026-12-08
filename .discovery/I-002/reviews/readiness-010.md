# Review - readiness pass 010

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: readiness
Pass: 010
Reviewer-role: independent-challenger
Fresh-context: yes
Candidate: baselines/handoff/v012
Candidate-hash: sha256:5c9c4671b6adeb0d1935b0a9cdcba802ddad85c550e922843c8b4e29df9584d7
Inputs: .discovery/I-002/baselines/handoff/v012/ (MANIFEST.md; artifacts/07-execution-handoff.md read in full; the DEC files were listed but not read). Charter .discovery/_toolkit/roles/independent-challenger.md; template .discovery/_toolkit/templates/initiative/REVIEW.md; CLAUDE.md; .discovery/pex.config. Earlier pass reviews/readiness-009.md read in full (it carries F-001 to F-023). To check the packet's contract against its sources, I also read design v005's ADR-015 and its "Sources for the shared-style rework" register (E-1 to E-5), and the T-020 Decisions-log rows that E-1 cites (.agent-pipeline/tasks/T-020.md, rows 165 to 172). The execution clone /home/user/nakuru-poultry-platform was read with file reads only (no shell): .git/HEAD, refs/heads/main, refs/remotes/origin/main and refs/heads/t-020-task009; templates/web/base.html, _nav.html, the top of _styles.html (lines 1 to 35) and landing.html's header styles and lines 132 to 138; a search for the planner switch. Not checked: the aggregate hash (no shell; it matches the dispatch), `git ls-remote`, CI logs. The dispatch held no drafts or author reasoning, and none were used.
Verdict: NOT READY
Residual-risks: RISK-001, RISK-002, RISK-003, RISK-004, RISK-005, RISK-007, RISK-008, RISK-010, RISK-011, RISK-012, RISK-013, RISK-014, RISK-201, RISK-203, RISK-206, RISK-208

## Residual risks named for the human decision

- The header lists the MANIFEST "Risks" entries the packet links to SLICE-002. They are unchanged from v009 except RISK-014, which was re-accepted on 2026-12-07 with design v005's wording. They are listed so that komy (risk-owner) has the full set when the packet comes back. This verdict does not accept any of them.
- Named in prose only, as before: RISK-214 (sensitive profile enabled without the live acceptance run; Q-097), and the TASK-010 exposure (planner public on the hosted test copy during the sitting; owner komy as data-owner). The lead still has to tell komy that MANIFEST "Profile-rationale" shows the fail-closed wording.

## What v012 changed, checked against the repository

- Base-sha 6e967f86f0458f6dadc75de0732b950e04ae7555. The clone's HEAD is refs/heads/main. Local main and origin/main both hold 6e967f8, and `t-020-task009` holds a2d938d. This matches "Repository and base" and Clean-tree-policy.
- The original base (7d076b3) and Base-sha are now kept apart. Every check that depends on the state before this slice is stated against 7d076b3 by name: the 462 test ids, the line-136 byte comparison, and VER-211's switch-off recording. Prohibited-paths limits are measured against 7d076b3. S7's exclusion for TASK-009's own merge is explained, together with the toolkit's HEAD comparison. This answers why v011 was refused.
- Marker feasibility. base.html includes `_nav.html` inside `<nav class="tabs">` and inside `<nav class="bnav">`. So a marker on the first line of `_nav.html` is a preceding sibling of every tab link, and `.tabs .<marker> ~ a` reaches them. On the front page, the marker line between `<body>` and `<header class="lp-top">` is a sibling of the header. The existing `.tabs a` rule has specificity (0,1,1), and the fit selector's is (0,2,1), so the fit rules win without `!important`. `.bnav a{flex:1}` does not take the marker, because the marker carries an inline `display:none`. The switch already exists for tests (fixtures named `planner_on`), and it can reach the templates through a planner template tag without touching config/settings/base.py.
- Wide-screen fit: plausible. At the floors, each tab saves about 11 px of side padding, about 3 px of icon gap and about 13 percent of its label width. For komy's seven tabs that is about 150 px. The measured overflow (E-1) is 96 px at 1152 and 32 px at 1280. Whether it fits is still decided by AC2, but the levers are at least the right size.
- Narrow-phone fit at 320 px: not plausible. See F-024.

## Findings

### F-024 - [high] The narrow-phone fit block cannot reach the 320-pixel width that TASK-009 AC2 requires, so the packet heads into a predictable second S4 stop
- Where: 07-execution-handoff.md, Prohibited-paths (1)(b); TASK-009 AC2 (front page at 320 and 360) and its S4 route. The source is design v005 ADR-015 Decision (2). The evidence is E-1, the T-020 Decisions-log rows of 2026-12-07 (senior-dev AC2 run and "One tightening attempt"). Repository: templates/web/_styles.html line 20 (`.brand small{display:block;...;font-size:.72rem}`) and line 18 (`.brand{...;white-space:nowrap}`). templates/web/landing.html lines 35 and 135.
- Problem: The only levers allowed on the front page up to 420 px are:
  - the section bar's `gap` (at least .5rem);
  - the section-bar links' `font-size` (at least .8rem);
  - the brand's `font-size` on `.brand` (at least .8rem).

  T-020 already tried the first two. With them, plus no-wrap, the page stayed 380 px wide at both 360 and 320 px. The builder recorded that "brand with its tagline takes about 195 px", and that the only further fixes would resize or hide the tagline.

  The new brand lever does not reach the tagline. The tagline (`<small>`, "Feed and inputs, bought together") is sized in rem (.72rem), so changing `.brand`'s font-size leaves it unchanged. The brand is one non-wrapping block whose width is the wider of its title line and its tagline line, so shrinking the title saves nothing once the tagline is the wider line.

  Even in the best case, where the title is wider and the tagline counts for nothing, the saving is at most 20 percent of the title, about 32 px. The 320-px case needs about 56 to 60 px.

  Selecting the tagline is not a way out either:
  - Its floor would be .8rem, which is larger than today's .72rem.
  - `white-space`, `display` and hiding are all excluded.

  So within ADR-015 v005 and Prohibited-paths (1)(b), AC2's front-page 320 case (and likely 360) cannot pass.
- Why it matters: The packet is internally consistent, and S4 catches the failure. But the evidence the design itself cites already shows the outcome. Authorizing v012 as it stands sends TASK-009 back into the same stop it hit under v009: a third execution cycle, another Gate 4 reopen, and more of komy's time. It also means the decision komy made in Q-107 (a), "slightly smaller text, nothing hidden", is presented to him as sufficient when, on these numbers, it is not. That is an owner decision being made on an incomplete picture, so it should reach komy before approval, not after a build.
- Requested change: Before this packet is authorized, the lead takes the 320-pixel arithmetic to komy, who chooses one of these.
  - (a) Reopen Gate 4, so that ADR-015's narrow-phone block gains a lever that acts on the real constraint. Examples: the tagline's size or wrapping, the bird mark's size or the brand gap, or "Sign in"'s padding. Each would need a floor and komy's product-owner answer. Then refresh the packet.
  - (b) Proceed knowing that a front-page S4 stop at 320 px is likely. This is recorded in the packet as an accepted non-blocking uncertainty with komy as its owner. TASK-009's order (or a stated precondition) then has the front-page width check at the chosen floor values run first, before the rest of TASK-009 is built, so that the stop costs as little as possible.

  Either way, the packet must not imply that Q-107 (a) is known to be enough.

### F-025 - [low] "Every criterion of TASK-004 to TASK-008 still holds at the final head" has no method or evidence owner for the criteria that are not automated tests
- Where: 07-execution-handoff.md, Prohibited-paths (the paragraph on files added by pull requests 15 to 19), compared with the "Progress, not to be redone" header and the task order ("not planned or run again"). Context: a2d938d already changes apps/planner/wording.json, which TASK-005 AC2 (the notice word for word) and TASK-006 AC5 (the "approximate" labels) depend on.
- Problem: TASK-009 may edit I-002's own earlier files only "provided every criterion of TASK-004 to TASK-008 still holds at the final head". The automated criteria are covered by CI and S3. Others are not:
  - komy's inspections (TASK-004 AC6, TASK-006 AC2, AC3 and AC7);
  - the timed and scripted runs (TASK-007 AC6 and AC7, TASK-008 AC5).

  For these, the packet says neither how "still holds" is shown nor who shows it. It also says those tasks are not to be re-run.
- Why it matters: The tester must decide alone whether an edit to a shared I-002 file (for example the wording list) obliges a repeat of a manual or timed check. That is a small verification-scope choice, not a business decision, so it does not block.
- Requested change: State the oracle. Either the full CI suite at the final head (with S3) is the whole proof, or any edit to a file that a non-automated TASK-004 to TASK-008 criterion relies on is listed in TASK-009's evidence together with the criteria re-checked and who checked them.

## Closure of earlier findings
> One row per finding from every earlier pass. Closure is exactly one of fixed,
> withdrawn, disputed (the note answers the author's reason) or accepted-risk
> (the note cites the RISK-NNN a human accepted with pex.sh risk accept).

| Finding | Pass | Closure | Note |
| --- | --- | --- | --- |
| F-001 | 001 | fixed | Fixed in earlier versions. SLICE-001 matter, recorded in handoff v006, not carried. |
| F-002 | 001 | fixed | Thread values come only through the environment (TASK-009 AC6, TASK-010 AC5). app.env gets new entries only. |
| F-003 | 001 | fixed | Reader gaps were closed by TASK-004 (merged). The rest stays within RISK-003. |
| F-004 | 001 | fixed | TASK-010 keeps the client-side timing, the hold window and the attempt rule. The 2.0-second limit is never relaxed. |
| F-005 | 001 | fixed | The waiting address does not come back. The TASK-010 exposure is named in prose with komy as owner. |
| F-006 | 001 | fixed | TASK-009 AC5 compares the 462 original-base test ids across two runs, now explicitly against 7d076b3. |
| F-007 | 001 | fixed | SLICE-001 matter, not carried. |
| F-008 | 001 | fixed | The put-back discipline stays in TASK-010 AC1 and AC6. |
| F-009 | 001 | fixed | TASK-004 AC6 kept confirmation by someone other than the builder. The task is done and merged. |
| F-010 | 002 | fixed | S10 still routes a threaded-run failure to komy. |
| F-011 | 003 | fixed | SLICE-001 matter, not carried. |
| F-012 | 003 | fixed | SLICE-001 matter, not carried. |
| F-013 | 004 | fixed | S3 still states that no re-run rule applies, with the reason. |
| F-014 | 004 | fixed | RISK-214 is named in prose with komy as acceptance owner, citing Q-097. |
| F-015 | 005 | withdrawn | Moot, as readiness-006 recorded. |
| F-016 | 005 | withdrawn | Superseded by F-017, as readiness-006 recorded. |
| F-017 | 006 | fixed | The header still cites the 2026-12-04T18:36:23Z transition row and the Profile-rationale wording. |
| F-018 | 006 | fixed | Only TASK-009 and TASK-010 are to be planned and run. TASK-004 to TASK-008 are recorded as merged. |
| F-019 | 007 | fixed | The Q-104 line-136 insertion is consistent across Prohibited-paths (1), S4, TASK-009 AC1 and AC7, measured against 7d076b3. |
| F-020 | 007 | fixed | Q-105 is unchanged. TASK-005 is merged. |
| F-021 | 007 | fixed | The TASK-008 AC5 email oracle is unchanged. TASK-008 is merged. |
| F-022 | 008 | withdrawn | Superseded by F-023, as readiness-009 recorded. |
| F-023 | 009 | withdrawn | TASK-005 is done and merged (pull request 16) and is not to be planned or re-run under v012, so no planner will act on AC4's wording. Any residual question about re-checking merged criteria is carried in F-025. |
