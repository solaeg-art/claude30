# Review - design pass 004

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: design
Pass: 004
Reviewer-role: architecture-reviewer
Fresh-context: yes
Candidate: baselines/design/v004
Candidate-hash: sha256:a0d4097fbde3915aeea5ad4634d4e75ea1d8a976b412501aab6232b72efd2e44
Inputs: .discovery/I-001/baselines/design/v004/ (MANIFEST.md; artifacts 03-options.md, 04-system-design.md and 05-data-and-risk.md in full; adr/ADR-004 and ADR-010 in full, which are the only ADRs whose hash differs from v003; decisions/DEC-012.md; evidence searched for SRC-047, SRC-048, SRC-049 and the SMS stand-in); baselines/design/v003/MANIFEST.md, used only to compare per-file hashes; approved requirements .discovery/I-001/baselines/requirements/v013/ (02-requirements.md: NFR-002, VER-007, FR-017, RISK-019, VER-017) and reviews/requirements-013.md for what changed in v013; .discovery/I-001/decisions/DEC-012.md; charter .discovery/_toolkit/roles/architecture-reviewer.md; review rules in .discovery/_toolkit/discovery-flow.md; template .discovery/_toolkit/templates/initiative/REVIEW.md; guidance /home/user/claude30/CLAUDE.md; prior design reviews design-001.md to design-003.md. The reviewer has no shell and could not recompute the aggregate hash; it is the one given in the dispatch. No drafts or author reasoning were read.
Verdict: CHANGES_REQUESTED
Residual-risks: none

## Why the verdict is CHANGES_REQUESTED

The changes made for requirements v013 are correct and complete (see "Checks
on the v013 changes" below). The verdict is driven by the review rules, not by
a new serious problem. Design-003 raised three low findings (F-023, F-024,
F-025). Design v004 does not address any of them: 04-system-design.md says
"every decision, ADR choice, data rule and residual risk of v003 stands", the
Flow 7, "Existing logging and access rules" and "Page weight of lists" text is
unchanged, and SRC-047 has the same hash as in v003. Under discovery-flow.md
"Independent review rules", every earlier finding must be closed as fixed,
withdrawn, disputed or accepted-risk, and "anything else keeps the gate
closed". None of those values honestly applies: the findings still hold, the
author gave no reason to dispute them, and no human accepted a risk for them.
Each fix is a sentence or an evidence quote, so one short rework pass should
close them together with F-026.

## Findings

### F-026 - [low] The candidate does not say that DEC-012 was decided, or how
- Where: 04-system-design.md header ("the decided records DEC-001 to DEC-011"); 05-data-and-risk.md header ("Governing decisions: DEC-001 to DEC-011 (decided)"); 03-options.md "Decision records" table (DEC-012 row gives only the recommendation) and "Applying requirements v013" (DEC-012 "asks whether ..."); decisions/DEC-012.md Record 2
- Problem: The bundled DEC-012 shows komy decided Option A ("Keep them all") as product-owner at 10:41:27Z, one second before the freeze. The three design files still describe DEC-012 as a pending question, and both headers list only DEC-001 to DEC-011 as the governing decided records. The design's content does follow Option A: no option, ADR or risk changed. But the text that approvers read does not record the decision this pass rests on.
- Why it matters: The design-approval brief and the slicer read these headers to learn which decisions govern the design. A reader who sees DEC-012 as still open could think the DEC-010 question (visual editor) is unresolved, or that pass 004 went ahead before the product-owner answered.
- Requested change: State in the design headers and in 03-options.md that DEC-012 is decided (Option A, product-owner, with its date), and list it with the governing decisions.

## Checks on the v013 changes (no finding)

- Per-file hashes: compared with v003, only 03-options.md, 04-system-design.md, 05-data-and-risk.md, ADR-004 and ADR-010 changed, and DEC-012, SRC-048 and SRC-049 were added. This matches the design's own "Applying requirements v013" table.
- NFR-002 and VER-007 (v013): the Rollout paragraph "Publishing check in a normal web browser" covers every step in VER-007's method (sign-in with phone code and authenticator, item with picture, video, tip web approval, approve and withdraw, counts) at 320, 768 and 1280 pixels, in a standard browser, on a test copy with made-up data, with no hand run by komy. "Delegated to implementation" ties back-office layout to all three widths and keeps the browser tool out of the runtime image, so CON-001 and VER-005 are not touched. The building team owns the run (Operational ownership), matching VER-007's evidence owner.
- FR-017, VER-017 and RISK-019: the recovery-guide practice is once, by komy, on any device (Q-081), separate from VER-007. This matches the v013 acceptance oracle.
- DEC-012 and honest tradeoffs: D14 is restated without the tablet but still penalises anything outside a normal web browser, so the DEC comparisons stand. The designer did not quietly reopen DEC-010. The question went to the product-owner as DEC-012, with the case for Option B stated fairly. The decision itself is only missing from the text (F-026).
- ADR-004 and ADR-010: only the device wording changed. SPIKE-001 now runs on Android Chrome by the building team. That is not weaker evidence than komy's tablet, because SPIKE-001 still decides DEC-004 Option A against Option C.
- "Not changed on purpose": keeping "from the tablet" in RISK-104 and ADR-009 as a description of komy's situation, not a promise, is reasonable. It keeps RISK-104's wording stable for the risk-owner. SPIKE-002's "tablet photo" is a test input.
- No new residual risk, data concept, trust boundary or failure mode comes from v013. RISK-101 to RISK-109 are worded as in v003.

## Pass notes (not findings)

- The VER-007 paragraph names `apps/sms/standin.py` and a demo phone page from the designer's own read. The SMS stand-in itself is backed by SRC-005 and SRC-036. The file path and demo page are not in an evidence record. This only describes how a test signs in, and it prescribes no file, so it is not raised. The slicer should treat the path as a pointer, not a contract.
- This is the fourth review pass on this gate. Under discovery-flow.md the lead raises that with the human. The remaining items are small and textual. They do not point to a framing problem.
- This verdict approves nothing and accepts no risk. RISK-101 to RISK-105, RISK-108 and RISK-109 still need their risk-owner.

## Closure of earlier findings
> One row per finding from every earlier pass. Closure is exactly one of fixed,
> withdrawn, disputed (the note answers the author's reason) or accepted-risk
> (the note cites the RISK-NNN a human accepted with pex.sh risk accept).

| Finding | Pass | Closure | Note |
| --- | --- | --- | --- |
| F-001 | 001 | fixed | Closed in pass 003. Flow 6 and the supplier-check fields are unchanged in v004. |
| F-002 | 001 | fixed | Closed in pass 003. ADR-005 has the same hash as v003. |
| F-003 | 001 | fixed | Closed in pass 003. ADR-011 has the same hash. |
| F-004 | 001 | fixed | Closed in pass 003 (DEC-011 Option B, ADR-013 unchanged). |
| F-005 | 001 | fixed | Closed in pass 003. ADR-009 has the same hash. RISK-104 is worded as before. |
| F-006 | 001 | fixed | Closed in pass 003. |
| F-007 | 001 | fixed | Closed in pass 003. ADR-006 has the same hash. |
| F-008 | 001 | fixed | Closed in pass 003. ADR-012 has the same hash. The leftover alert-function detail is F-023, still open. |
| F-009 | 001 | fixed | Closed in pass 003. |
| F-010 | 001 | fixed | Closed in pass 003. The leftover policy-header claim is F-024, still open. |
| F-011 | 001 | fixed | Closed in pass 003. |
| F-012 | 001 | fixed | Closed in pass 003. |
| F-013 | 001 | fixed | Closed in pass 003. |
| F-014 | 001 | fixed | Closed in pass 003. ADR-007 has the same hash. |
| F-015 | 001 | fixed | Closed in pass 003. |
| F-016 | 001 | fixed | Closed in pass 003. The new VER-007 paragraph names an existing file only as a pointer (see the pass note), not as a prescription. |
| F-017 | 002 | fixed | Closed in pass 003. SRC-046 and SRC-047 are byte-identical to v003. |
| F-018 | 002 | fixed | Closed in pass 003. |
| F-019 | 002 | fixed | Closed in pass 003. |
| F-020 | 002 | fixed | Closed in pass 003. |
| F-021 | 002 | fixed | Closed in pass 003. |
| F-022 | 002 | fixed | Closed in pass 003. The leftover web-tip title is F-025, still open. |
| F-023 | 003 | not closed (keeps the gate closed) | Not addressed in v004. Flow 7 still says "the SMS still carries the record" after an email failure, and still says nothing about the notice's dedupe key. SRC-047 is unchanged, and VER-107 still does not test two notices sent close together. Requested change as in design-003. |
| F-024 | 003 | not closed (keeps the gate closed) | Not addressed in v004. "Existing logging and access rules" still cites the policy module's header, and SRC-047 still does not quote it. Requested change as in design-003: quote the header, or base the conclusion only on current behaviour. |
| F-025 | 003 | not closed (keeps the gate closed) | Not addressed in v004. "Page weight of lists" and "List summaries" still do not say where a web tip's list title and date come from. Requested change as in design-003. |
