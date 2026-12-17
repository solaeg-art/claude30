# Review - design pass 022

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: design
Pass: 022
Reviewer-role: architecture-reviewer
Fresh-context: yes
Candidate: baselines/design/v023
Candidate-hash: sha256:f681a46b88f173cd1c1e91c2ec30950af4a51d878873594333f3c263088cffa6
Inputs: .discovery/I-002/baselines/design/v023/ (MANIFEST.md in full; adr/ADR-018 in full, compared with v022's ADR-018 in full; adr/ADR-014 in full; decisions/DEC-003 in full; evidence/SRC-055 in full; 04-system-design.md lines 1-40, 470-509, 600-622, 1190-1289, 1500-1559, 1750-1769, 1890-1928, plus searches of all v023 artifacts for "pass 023", "restore.md", "restore runbook", "Q-175", "Q-088", "59 (b)" and "64 (a)"); for comparison, the v022 MANIFEST.md; requirements v029 `02-requirements.md` CON-001 (lines 2549-2556); .discovery/_toolkit/roles/architecture-reviewer.md; CLAUDE.md; .discovery/pex.config; .discovery/I-002/reviews/design-021.md in full. I copied the Candidate-hash from the lead's dispatch. I had no shell, so I could not recompute it. The v023 MANIFEST.md names its previous version as v022 sha256:cbc38e49..., which matches design-021's Candidate-hash.
Verdict: CHANGES_REQUESTED
Residual-risks: none accepted by this review. The risk acceptances listed in design-021 are still outstanding.

## Summary for the lead

**What v023 is.** A small pass:
- It builds komy's Q-175 "Housekeeping" answer (with Q-088 A). The planner's restore steps now go into the platform's shared restore runbook, `docs/runbooks/restore.md`, as I-002's own added lines.
- It records komy's confirmation of readings 59 (b), 59 (d) and 64 (a) to (f) (Q-196, Q-195). These change no design behaviour.

**What changed, v022 to v023 (by the manifest fingerprints).** Only `04-system-design.md` and ADR-018. Every other file, `03`, `05`, every other ADR, decision and evidence record, is byte-identical. The ADR-018 change is one added paragraph ("Shared restore runbook"). The `04` changes are in the header, "Deployment", "Order of edits to shared files", "Rollback", "Questions for komy", "Notes for the lead", "Changes in pass 023" and "Readiness".

**What is right.**
- **Decision record.** Q-175 and the confirmations carry komy's receipts. No human decision is made quietly. DEC-003 Option C's "restore step separate from the platform's restore runbook" was not the chosen option, so writing the planner steps into the shared runbook does not contradict DEC-003 Option A.
- **Readings 59 and 64.** They are recorded as confirmed in "Questions for komy", "Notes for the lead" and "Readiness". Nothing else changes, as the header says.
- **Shared-file rule.** The runbook joins the shared-files table with the "added lines only" rule and a diff check. The content of steps (1) to (7) is unchanged. The note that the designer did not reread the runbook at current main is honest, and the placement rule covers both cases (I-001's lines present or not).
- **CON-001.** A runbook is not a group-buying page, SMS text or rule, so the change sits inside CON-001. The packet's full base-suite run (VER-013) still catches any base test that might read the runbook.

**One new finding, F-075 (medium).** The stated place for the planner block puts "keep the switch off" after the runbook step that starts the web process. Details below.

**Observations (not defects):**
- **I-001's later merge.** If I-002 merges first and I-001 later appends its re-application steps after the planner block, the file order will differ from "Place in the file". The design says re-application and planner steps may run in either order, so this does no harm. The slicer may want to say the order of those two blocks in the file does not matter.
- **Jobs run at worker start.** ADR-014 runs the sweeps, the hourly tidy-up and the picture loop's clearing in every switch state. The worker therefore runs them against the restored database before step (2) reconciles the pots. This was so before v023 too, and step (2) is written to repair whatever state it finds. It is named here only so the F-075 fix does not assume that turning the switch off stops the jobs.
- **Earlier observations still apply**, as design-021 lists them (texture tile unit, the open SPIKE-013 measured evidence, the FR-023/FR-024 data-owner question, "number of houses", the privacy notice, `05`'s "is accepted" wording, the tank on every plan, and the items carried from design-017 to design-020).

**Items for the lead, not design defects:** as design-021 lists them. Before design approval the SPIKE-013 measured evidence must be shown, komy must approve the new wording lines, and komy as risk-owner must accept the listed risks. This review accepts no risk and approves nothing.

## Findings

### F-075 (medium) - The restore runbook block turns the planner switch "off" only after the runbook has already started the web process

**Where:** 04 "Rollback", "Where these steps are written", "Place in the file" and "Order in a restore"; 04 "Order of edits to shared files" (restore.md row); ADR-018 Decision ("Shared restore runbook").

**What the design says.** The planner block comes "after the runbook's existing database restore steps". Its first line "says the planner's switch stays off from the restore until step (7)". Step (1) is "keep the switch off".

**Why that fails.** SRC-055 shows the runbook's own "## Restore" list:
1. scale web and worker to zero;
2. restore the database;
3. replay the ledger;
4. record the audit gap;
5. "start the worker, then the web process";
6. inbound recovery.

So a block placed after the existing steps comes after step 5. After launch the switch is on (ADR-014: a production setting that komy turns off "at once without a release"), and nothing in the runbook turns it off before step 5. An operator following the runbook from the top therefore brings the planner live before reading "keep the switch off". That opens a window, up to the runbook's 12-hour recovery time while step 6 runs, in which:
- farmers are admitted and charged against pot entries that step (2) has not yet reconciled;
- running text and picture attempts have not been cleared;
- the restore-correction costs of step (3) have not been entered.

The Claude and picture pots can then be overspent, up to the provider backstops, and plans are served from a pre-reconciliation state. "Keep the switch off" presupposes a step that turned it off, and no such step comes before the web start.

I-001 already met the same need for its reader hold by switching it on "in the runbook's shell step, before the web process starts". The planner's switch needs the same placement.

**Why this is a design matter.** The design itself says it "states the order here, so no packet decides it by its own reading". A packet following it literally writes the hazard into the runbook.

**What would close it (the designer chooses how).** The design should state that the planner switch is turned off, or confirmed off, before the runbook starts the worker and web process. Two ways would work:
- place I-002's one added block before the step that starts the worker and the web process (still added lines only, still one block); or
- add a separate switch-off line beside the runbook's step 1, and say that this deliberately relaxes the one-block rule.

Either way, "Order in a restore" should name the point in the runbook's sequence where the switch goes off, and the proof check should be adjusted to match.

## Closure of earlier findings
> One row per finding from every earlier pass. Closure is exactly one of fixed,
> withdrawn, disputed (the note answers the author's reason) or accepted-risk
> (the note cites the RISK-NNN a human accepted with pex.sh risk accept).

| Finding | Pass | Closure | Note |
| --- | --- | --- | --- |
| F-001 | 001 | fixed | Closed in pass 002, as design-021 records; not reopened by v023. |
| F-002 | 001 | fixed | Closed in pass 002, as design-021 records; not reopened by v023. |
| F-003 | 001 | fixed | Closed in pass 002, as design-021 records; not reopened by v023. |
| F-004 | 001 | fixed | Closed in pass 002, as design-021 records; not reopened by v023. |
| F-005 | 001 | fixed | Closed in pass 002, as design-021 records; not reopened by v023. |
| F-006 | 001 | fixed | Closed in pass 002, as design-021 records; not reopened by v023. |
| F-007 | 001 | fixed | Closed in pass 002, as design-021 records; not reopened by v023. |
| F-008 | 001 | fixed | Closed in pass 002, as design-021 records; not reopened by v023. |
| F-009 | 001 | fixed | Closed in pass 002, as design-021 records; not reopened by v023. |
| F-010 | 001 | fixed | Closed in pass 002, as design-021 records; not reopened by v023. |
| F-011 | 001 | fixed | Closed in pass 002, as design-021 records; not reopened by v023. |
| F-012 | 001 | fixed | Closed in pass 002, as design-021 records; not reopened by v023. |
| F-013 | 001 | fixed | Closed in pass 002, as design-021 records; not reopened by v023. |
| F-014 | 001 | fixed | Closed in pass 002, as design-021 records; not reopened by v023. |
| F-015 | 002 | withdrawn | Superseded by F-023 to F-026, which are fixed. |
| F-016 | 002 | withdrawn | Superseded by F-023 to F-026, which are fixed. |
| F-017 | 002 | withdrawn | Superseded by F-023 to F-026, which are fixed. |
| F-018 | 002 | withdrawn | Superseded by F-023 to F-026, which are fixed. |
| F-019 | 003, 004 | fixed | Closed in passes 004 and 005, as design-021 records; not reopened by v023. |
| F-020 | 003, 004 | fixed | Closed in passes 004 and 005, as design-021 records; not reopened by v023. |
| F-021 | 003, 004 | fixed | Closed in passes 004 and 005, as design-021 records; not reopened by v023. |
| F-022 | 003, 004 | fixed | Closed in passes 004 and 005, as design-021 records; not reopened by v023. |
| F-023 | 003, 004 | fixed | Closed in passes 004 and 005, as design-021 records; not reopened by v023. |
| F-024 | 003, 004 | fixed | Closed in passes 004 and 005, as design-021 records; not reopened by v023. |
| F-025 | 003, 004 | fixed | Closed in passes 004 and 005, as design-021 records; not reopened by v023. |
| F-026 | 003, 004 | fixed | Closed in passes 004 and 005, as design-021 records; not reopened by v023. |
| F-027 | 003, 004 | fixed | Closed in passes 004 and 005, as design-021 records; not reopened by v023. |
| F-028 | 003, 004 | fixed | Closed in passes 004 and 005, as design-021 records; not reopened by v023. |
| F-029 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-030 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-031 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-032 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-033 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-034 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-035 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-036 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-037 | 007 | fixed | Closed in pass 008, as design-021 records; not reopened by v023. |
| F-038 | 007 | fixed | Closed in pass 008, as design-021 records; not reopened by v023. |
| F-039 | 007 | fixed | Closed in pass 008, as design-021 records; not reopened by v023. |
| F-040 | 007 | fixed | Closed in pass 008, as design-021 records; not reopened by v023. |
| F-041 | 007 | fixed | Closed in pass 008, as design-021 records; not reopened by v023. |
| F-042 | 007 | fixed | Closed in pass 008, as design-021 records; not reopened by v023. |
| F-043 | 007 | fixed | Closed in pass 008, as design-021 records; not reopened by v023. |
| F-044 | 007 | fixed | Closed in pass 008, as design-021 records; not reopened by v023. |
| F-045 | 007 | fixed | Closed in pass 008, as design-021 records; not reopened by v023. |
| F-046 | 007 | fixed | Closed in pass 008, as design-021 records; not reopened by v023. |
| F-047 | 008 | fixed | Closed in pass 009, as design-021 records; not reopened by v023. |
| F-048 | 008 | fixed | Closed in pass 009, as design-021 records; not reopened by v023. |
| F-049 | 008 | fixed | Closed in pass 009, as design-021 records; not reopened by v023. |
| F-050 | 009 | withdrawn | As closed in design-010 to design-021; not reopened by v023. |
| F-051 | 009 | withdrawn | As closed in design-010 to design-021; not reopened by v023. |
| F-052 | 009 | withdrawn | As closed in design-010 to design-021; not reopened by v023. |
| F-053 | 010 | fixed | ADR-014 and ADR-021 byte-identical in v023; the restore steps' (6) is unchanged. Not reopened. |
| F-054 | 010 | fixed | ADR-021 byte-identical in v023. Not reopened. |
| F-055 | 010 | fixed | ADR-017 byte-identical in v023. Not reopened. |
| F-056 | 010 | fixed | ADR-019 byte-identical in v023. Not reopened. |
| F-057 | 010 | fixed | ADR-020 byte-identical in v023. Not reopened. |
| F-058 | 010 | fixed | ADR-022 byte-identical in v023. Not reopened. |
| F-059 | 010 | fixed | ADR-021 byte-identical in v023. Not reopened. |
| F-060 | 010 | fixed | ADR-020 byte-identical in v023. Not reopened. |
| F-061 | 010 | fixed | ADR-020 byte-identical in v023. Not reopened. |
| F-062 | 010 | fixed | ADR-023 byte-identical in v023. Not reopened. |
| F-063 | 011 | fixed | ADR-007 and ADR-019 byte-identical in v023. Not reopened. |
| F-064 | 011 | fixed | ADR-019 and ADR-020 byte-identical in v023. Not reopened. |
| F-065 | 011 | fixed | ADR-007 and ADR-019 byte-identical in v023. Not reopened. |
| F-066 | 011 | fixed | ADR-021 byte-identical in v023. Not reopened. |
| F-067 | 011 | fixed | ADR-020 byte-identical in v023. Not reopened. |
| F-068 | 011 | fixed | ADR-014 byte-identical; the launch-time refusal text in 04 "Rollback" is unchanged. Not reopened. |
| F-069 | 012 | fixed | ADR-007 and ADR-012 byte-identical in v023. Not reopened. |
| F-070 | 012 | fixed | ADR-019 byte-identical in v023. Not reopened. |
| F-071 | 013 | fixed | ADR-007 and ADR-012 byte-identical in v023. Not reopened. |
| F-072 | 016 | fixed | ADR-004 byte-identical in v023. Not reopened. |
| F-073 | 018 | fixed | ADR-011 byte-identical in v023. Not reopened. |
| F-074 | 019 | fixed | ADR-011 and ADR-003 byte-identical in v023. Not reopened. |
