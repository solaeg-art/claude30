# Review - readiness pass 011

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: readiness
Pass: 011
Reviewer-role: independent-challenger
Fresh-context: yes
Candidate: baselines/handoff/v013
Candidate-hash: sha256:454d25889bba6c09dba06b8ebbec3c6c856a5447603fd086998f754ed7a18919
Inputs: .discovery/I-002/baselines/handoff/v013/ (MANIFEST.md; artifacts/07-execution-handoff.md read in full, lines 1 to 550; the DEC files were listed but not read). Charter .discovery/_toolkit/roles/independent-challenger.md; template .discovery/_toolkit/templates/initiative/REVIEW.md; CLAUDE.md; .discovery/pex.config. Earlier pass reviews/readiness-010.md read in full (it carries F-001 to F-025). To check the packet's answer to F-024 against the sources it cites, I read the cited measurement files /home/user/claude30/screenshots/T-020/front-fit-measurement.md, probe.js and front-320-with-fit.png (their hashes were not checked; no shell). The execution clone /home/user/nakuru-poultry-platform was read with file reads only: .git/HEAD (refs/heads/main), refs/heads/main (6e967f8); templates/web/_styles.html lines 18, 20, 34 and 113; templates/web/landing.html's include of _styles.html and its header styles and lines 134 to 135; a search of tests/test_planner_*.py for page-weight and no-outbound tests. Not checked: the aggregate hash (no shell; it matches the dispatch), `git ls-remote`, CI logs, the clone's working-tree state. The dispatch held no drafts or author reasoning, and none were used.
Verdict: READY WITH ACCEPTED RISKS
Residual-risks: RISK-001, RISK-002, RISK-003, RISK-004, RISK-005, RISK-007, RISK-008, RISK-010, RISK-011, RISK-012, RISK-013, RISK-014, RISK-201, RISK-203, RISK-206, RISK-208

## Residual risks named for the human decision

- The header lists the MANIFEST "Risks" entries the packet links to SLICE-002, unchanged from v012. They are listed so that komy (risk-owner) has the full set in front of him. This verdict accepts none of them; only komy can.
- Named in prose only, as before: RISK-214 (sensitive profile enabled without the live acceptance run; Q-097, owner komy), and the TASK-010 exposure (planner public on the hosted test copy during the sitting; owner komy as data-owner). The lead still has to tell komy that MANIFEST "Profile-rationale" shows the old fail-closed wording.
- Not a risk entry, but something komy should see before he approves: with the switch on, at 320 pixels, "Farm planner" and the platform's "Sign in" button each wrap onto two lines (front-320-with-fit.png, cited in the packet). The packet says this openly, and no limit forbids it. It is a visible change beyond "slightly smaller text", so the lead should show komy that screenshot when asking for approval.

## What v013 changed, checked

- F-024 (readiness-010) rested on the claim that the brand tagline shows on phones. That claim was wrong. templates/web/_styles.html line 113 holds `@media (max-width:520px){.brand small{display:none}...}`, and landing.html includes _styles.html (its line 6). So at 320 to 420 pixels the brand's width is its title line, which `.brand`'s `font-size` does scale. The lead's Chromium measurement (page width 378 to 320 at 320, 378 to 360 at 360, brand 191 to 159) matches that reading, and the screenshot shows "Learn", "Farm planner" and "Sign in" on screen at 320 with no sideways scrolling.
- The probe applied the test style with `!important` and a bare `.brand` selector, which the real block may not use. That does not change the result. Selectors of the allowed form `.<marker> ~ .lp-top .brand`, `.<marker> ~ .lp-top nav` and `.<marker> ~ .lp-top nav a` have higher specificity than every existing rule they override (`.brand`, `.lp-top nav`, `.lp-top nav a`, including inside I-001's 859.98-pixel block). Design v005 E-5 reads that the shared templates hold no `!important` rule. Only one engine was measured. The packet says so, and AC2's second engine plus S4 still cover it.
- F-025: the new subsection "Finished tasks at the final head" names the oracle (full CI at the final head for automated criteria), lists the non-automated criteria with the files they rely on and what triggers a re-check, names who re-checks, and sends failures to S3 or S9. Page weight (TASK-005 AC5, TASK-008 AC6) and the no-outbound test (TASK-007 AC5) are automated in tests/test_planner_form.py, test_planner_link.py, test_planner_plan.py and the client tests, so CI covers them. Three inspection-only criteria are still not listed (F-026, low).
- Base-sha: the clone's HEAD is refs/heads/main, and refs/heads/main holds 6e967f86f0458f6dadc75de0732b950e04ae7555, matching the packet. Nothing else changed from v012, as the header states. Blocking questions: none.

## Findings

### F-026 - [low] "Finished tasks at the final head" leaves out three inspection-only criteria
- Where: 07-execution-handoff.md, "Change control" > "Finished tasks at the final head". The criteria are TASK-007 AC4 (inspection of the client configuration by the data-owner), TASK-007 AC5 (inspection of settings by name, data-owner) and TASK-008 AC4 (inspection by the architect of how tokens are made).
- Problem: The subsection says the tester records, "for each criterion below", whether a file it relies on changed. The list does not include these three human inspections. If TASK-009's final head touches the planner client, the settings modules or the token code (all I-002 files it may edit), the packet does not say whether komy's inspection must be repeated.
- Why it matters: This is small. Prohibited-paths keeps config/settings/base.py to the app, alias and router, and TASK-009's scope touches neither the client nor tokens. So the tester is unlikely to face the question, and it is a verification-scope choice, not a business decision. It does not block.
- Requested change: At the next packet refresh (TASK-010's drift refresh is already expected), add these three criteria to the list, each with the files it relies on and its re-check owner (komy as data-owner or architect), or state that a change to those files is S9.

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
| F-006 | 001 | fixed | TASK-009 AC5 compares the 462 original-base test ids across two runs, against 7d076b3. |
| F-007 | 001 | fixed | SLICE-001 matter, not carried. |
| F-008 | 001 | fixed | The put-back discipline stays in TASK-010 AC1 and AC6. |
| F-009 | 001 | fixed | TASK-004 AC6 kept confirmation by someone other than the builder. Its re-check on change is now in "Finished tasks at the final head". |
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
| F-021 | 007 | fixed | The TASK-008 AC5 email oracle is unchanged. Its rerun at the final head is now stated. |
| F-022 | 008 | withdrawn | Superseded by F-023, as readiness-009 recorded. |
| F-023 | 009 | withdrawn | As readiness-010 recorded. TASK-005 is merged and not re-run. |
| F-024 | 010 | withdrawn | The premise was wrong. `_styles.html` line 113 hides `.brand small` below 521 px at both bases, so the brand lever acts on the real width. The packet now records a Chromium measurement showing the page fits at 320, 360 and 420 at the floor values. I checked that line and the cited files myself. AC2 and S4 remain the proof at the final head. |
| F-025 | 010 | fixed | The new subsection "Finished tasks at the final head" states the oracle, the per-criterion re-check triggers, the owners and the S3/S9 routes. The three omitted inspection criteria are carried as F-026 (low). |
