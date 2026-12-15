# Review - design pass 023

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: design
Pass: 023
Reviewer-role: architecture-reviewer
Fresh-context: yes
Candidate: baselines/design/v024
Candidate-hash: sha256:aa9753fd4958c568e124a30ea081d810c64970777dddd0086a724ca3c01b794a
Inputs: .discovery/I-002/baselines/design/v024/ (MANIFEST.md in full, compared line by line with the v023 MANIFEST.md; adr/ADR-018 in full, compared with v023's ADR-018 in full; adr/ADR-014 Decision in full; evidence/SRC-055 in full; 04-system-design.md lines 1-40, 480-499, 1200-1324, 1555-1594, 1780-1809, 1939-1965, plus searches of the v024 artifacts for "F-075", "pass 024", "restore.md", "step 5", "Place in the file", "Order in a restore", "design-022" and "design-023"); .discovery/_toolkit/roles/architecture-reviewer.md; CLAUDE.md; .discovery/pex.config (named in the dispatch, not needed for this pass); .discovery/I-002/reviews/design-022.md in full. I copied the Candidate-hash from the lead's dispatch. I had no shell, so I could not recompute it. The v024 MANIFEST.md names its previous version as v023 sha256:f681a46b..., which matches design-022's Candidate-hash.
Verdict: PASS
Residual-risks: none accepted by this review. The risk acceptances that design-021 and design-022 list are still outstanding.

## Summary for the lead

**What v024 is.** A small rework that answers design-022 F-075 and nothing else.

**What changed, v023 to v024 (by the manifest fingerprints).** Only `04-system-design.md` and ADR-018 changed. Every other file is byte-identical: `03`, `05`, every other ADR, and every decision and evidence record.
- **ADR-018.** The "Shared restore runbook" paragraph now places the block "after step 4 and before step 5 (which starts the worker and the web process)", with a first line that turns the switch off or confirms it off.
- **04.** The changes are in the header, the restore.md row of "Order of edits to shared files", "Rollback" (step (1), "Place in the file", "Order in a restore", "Proof"), "Changes in pass 023" and the new "Review design-022 findings".

**F-075 is fixed.** I checked the fix against the runbook as SRC-055 quotes it:
- **Place.** The block goes inside the "## Restore" list, after step 4 (audit gap) and directly before step 5 ("Run the open-order reconciliation ..., start the worker, then the web process"). No step is renumbered. This is the first of the two ways design-022 offered, and the one-block, added-lines-only rule still holds.
- **The act.** Planner step (1) is now an act: "turn the switch off, or confirm it is off", before step 5, and keep it off until planner step (7). The next line says steps (2) to (7) come after runbook step 5.
- **The act can be done at that point.** ADR-014 makes the switch a production setting that komy changes "at once without a release". It does not depend on the web process, which is at zero at that point, and a database restore cannot change it.
- **The later steps need the web process.** Step (6) reads komy's page, and steps (2) to (5) are data work. Steps (2) to (7) all run after step 5, with the planner closed, so the order works.
- **Proof check.** It now covers the block's place before step 5's line, its first line, and the unchanged numbering.
- **Background jobs.** "Order in a restore" now says plainly that the switch does not stop them, and that step (2) repairs whatever they leave. That answers design-022's observation on jobs running at worker start.
- **I-001's later merge.** The order of I-001's lines and the planner block in the file is declared not to matter, as long as the planner block stays before step 5. That answers design-022's other observation.

**No decision is made quietly.** The fix stays inside what Q-175 and Q-088 A allow: added lines only, in one block, in the shared runbook. DEC-003 Option A is unaffected. The fix makes no new human choice. CON-001 still holds: the runbook is not a base test, page, SMS text or rule, and VER-013's full base-suite run still applies.

**Consistency.** The header, "Deployment" ("in the order stated there"), the shared-files row, ADR-018, "Rollback", "Changes in pass 023" and "Review design-022 findings" all agree. No other section mentions the old "keep the switch off" wording.

**Observations (not defects):**
- **Pass label.** The 04 header and the change table still call this content "pass 023", with the F-075 rework folded in, although the frozen candidate is v024. This is harmless because "Review design-022 findings" records the rework by number. The slicer should cite the candidate version (v024), not the pass label.
- **Readiness wording.** "Readiness for design review" still says "every finding of design-010 to design-013 has a resolution above". It does not mention design-022, whose single finding is resolved in its own section. This is stale wording only.
- **Runbook at current main.** The designer still has not reread the runbook at the current main (Notes for the lead). If the current main's "## Restore" list differs from SRC-055 (for example, if step 5 has been renumbered or split), the packet's proof check must anchor on the line that starts the worker and the web process, not on the number 5. The design's wording ("before step 5's line (\"start the worker, then the web process\")") already points that way. The slicer may want to say so explicitly.
- **Earlier observations still apply**, as design-021 and design-022 list them.

**Items for the lead, not design defects:** as design-022 lists them. Before design approval:
- the SPIKE-013 measured evidence (ADR-011 (6)) must be shown;
- komy must approve the three new wording lines;
- komy, as risk-owner, must accept the listed risks (RISK-018 and RISK-001 in their pass-021 wording, RISK-227 in its pass-022 wording, and the others that `05` and Readiness name).

This PASS is a review verdict only. It approves nothing and accepts no risk.

## Findings

No new findings in this pass.

## Closure of earlier findings
> One row per finding from every earlier pass. Closure is exactly one of fixed,
> withdrawn, disputed (the note answers the author's reason) or accepted-risk
> (the note cites the RISK-NNN a human accepted with pex.sh risk accept).

| Finding | Pass | Closure | Note |
| --- | --- | --- | --- |
| F-001 | 001 | fixed | Closed in pass 002, as design-021 records; not reopened by v024. |
| F-002 | 001 | fixed | Closed in pass 002, as design-021 records; not reopened by v024. |
| F-003 | 001 | fixed | Closed in pass 002, as design-021 records; not reopened by v024. |
| F-004 | 001 | fixed | Closed in pass 002, as design-021 records; not reopened by v024. |
| F-005 | 001 | fixed | Closed in pass 002, as design-021 records; not reopened by v024. |
| F-006 | 001 | fixed | Closed in pass 002, as design-021 records; not reopened by v024. |
| F-007 | 001 | fixed | Closed in pass 002, as design-021 records; not reopened by v024. |
| F-008 | 001 | fixed | Closed in pass 002, as design-021 records; not reopened by v024. |
| F-009 | 001 | fixed | Closed in pass 002, as design-021 records; not reopened by v024. |
| F-010 | 001 | fixed | Closed in pass 002, as design-021 records; not reopened by v024. |
| F-011 | 001 | fixed | Closed in pass 002, as design-021 records; not reopened by v024. |
| F-012 | 001 | fixed | Closed in pass 002, as design-021 records; not reopened by v024. |
| F-013 | 001 | fixed | Closed in pass 002, as design-021 records; not reopened by v024. |
| F-014 | 001 | fixed | Closed in pass 002, as design-021 records; not reopened by v024. |
| F-015 | 002 | withdrawn | Superseded by F-023 to F-026, which are fixed. |
| F-016 | 002 | withdrawn | Superseded by F-023 to F-026, which are fixed. |
| F-017 | 002 | withdrawn | Superseded by F-023 to F-026, which are fixed. |
| F-018 | 002 | withdrawn | Superseded by F-023 to F-026, which are fixed. |
| F-019 | 003, 004 | fixed | Closed in passes 004 and 005, as design-021 records; not reopened by v024. |
| F-020 | 003, 004 | fixed | Closed in passes 004 and 005, as design-021 records; not reopened by v024. |
| F-021 | 003, 004 | fixed | Closed in passes 004 and 005, as design-021 records; not reopened by v024. |
| F-022 | 003, 004 | fixed | Closed in passes 004 and 005, as design-021 records; not reopened by v024. |
| F-023 | 003, 004 | fixed | Closed in passes 004 and 005, as design-021 records; not reopened by v024. |
| F-024 | 003, 004 | fixed | Closed in passes 004 and 005, as design-021 records; not reopened by v024. |
| F-025 | 003, 004 | fixed | Closed in passes 004 and 005, as design-021 records; not reopened by v024. |
| F-026 | 003, 004 | fixed | Closed in passes 004 and 005, as design-021 records; not reopened by v024. |
| F-027 | 003, 004 | fixed | Closed in passes 004 and 005, as design-021 records; not reopened by v024. |
| F-028 | 003, 004 | fixed | Closed in passes 004 and 005, as design-021 records; not reopened by v024. |
| F-029 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-030 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-031 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-032 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-033 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-034 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-035 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-036 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-037 | 007 | fixed | Closed in pass 008, as design-021 records; not reopened by v024. |
| F-038 | 007 | fixed | Closed in pass 008, as design-021 records; not reopened by v024. |
| F-039 | 007 | fixed | Closed in pass 008, as design-021 records; not reopened by v024. |
| F-040 | 007 | fixed | Closed in pass 008, as design-021 records; not reopened by v024. |
| F-041 | 007 | fixed | Closed in pass 008, as design-021 records; not reopened by v024. |
| F-042 | 007 | fixed | Closed in pass 008, as design-021 records; not reopened by v024. |
| F-043 | 007 | fixed | Closed in pass 008, as design-021 records; not reopened by v024. |
| F-044 | 007 | fixed | Closed in pass 008, as design-021 records; not reopened by v024. |
| F-045 | 007 | fixed | Closed in pass 008, as design-021 records; not reopened by v024. |
| F-046 | 007 | fixed | Closed in pass 008, as design-021 records; not reopened by v024. |
| F-047 | 008 | fixed | Closed in pass 009, as design-021 records; not reopened by v024. |
| F-048 | 008 | fixed | Closed in pass 009, as design-021 records; not reopened by v024. |
| F-049 | 008 | fixed | Closed in pass 009, as design-021 records; not reopened by v024. |
| F-050 | 009 | withdrawn | As closed in design-010 to design-022; not reopened by v024. |
| F-051 | 009 | withdrawn | As closed in design-010 to design-022; not reopened by v024. |
| F-052 | 009 | withdrawn | As closed in design-010 to design-022; not reopened by v024. |
| F-053 | 010 | fixed | ADR-014 and ADR-021 byte-identical in v024; restore step (6) unchanged. Not reopened. |
| F-054 | 010 | fixed | ADR-021 byte-identical in v024. Not reopened. |
| F-055 | 010 | fixed | ADR-017 byte-identical in v024. Not reopened. |
| F-056 | 010 | fixed | ADR-019 byte-identical in v024. Not reopened. |
| F-057 | 010 | fixed | ADR-020 byte-identical in v024. Not reopened. |
| F-058 | 010 | fixed | ADR-022 byte-identical in v024. Not reopened. |
| F-059 | 010 | fixed | ADR-021 byte-identical in v024. Not reopened. |
| F-060 | 010 | fixed | ADR-020 byte-identical in v024. Not reopened. |
| F-061 | 010 | fixed | ADR-020 byte-identical in v024. Not reopened. |
| F-062 | 010 | fixed | ADR-023 byte-identical in v024. Not reopened. |
| F-063 | 011 | fixed | ADR-007 and ADR-019 byte-identical in v024. Not reopened. |
| F-064 | 011 | fixed | ADR-019 and ADR-020 byte-identical in v024. Not reopened. |
| F-065 | 011 | fixed | ADR-007 and ADR-019 byte-identical in v024. Not reopened. |
| F-066 | 011 | fixed | ADR-021 byte-identical in v024. Not reopened. |
| F-067 | 011 | fixed | ADR-020 byte-identical in v024. Not reopened. |
| F-068 | 011 | fixed | ADR-014 byte-identical; the launch-time refusal text in 04 "Rollback" is unchanged. Not reopened. |
| F-069 | 012 | fixed | ADR-007 and ADR-012 byte-identical in v024. Not reopened. |
| F-070 | 012 | fixed | ADR-019 byte-identical in v024. Not reopened. |
| F-071 | 013 | fixed | ADR-007 and ADR-012 byte-identical in v024. Not reopened. |
| F-072 | 016 | fixed | ADR-004 byte-identical in v024. Not reopened. |
| F-073 | 018 | fixed | ADR-011 byte-identical in v024. Not reopened. |
| F-074 | 019 | fixed | ADR-011 and ADR-003 byte-identical in v024. Not reopened. |
| F-075 | 022 | fixed | 04 "Rollback" ("Place in the file", "Order in a restore", "Proof", step (1)), the restore.md row of "Order of edits to shared files" and ADR-018 now place the one planner block in the runbook's "## Restore" list after step 4 and directly before step 5's line ("start the worker, then the web process"). Its first line turns the switch off or confirms it off; ADR-014 makes the switch a production setting, so this works with web and worker at zero. The proof checks the block's place and first line. |
