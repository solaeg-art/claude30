# Review - design pass 005

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: design
Pass: 005
Reviewer-role: architecture-reviewer
Fresh-context: yes
Candidate: baselines/design/v005
Candidate-hash: sha256:e95817690f947b04a3841044f389e67ed4021d639223ddbbb793a1696f19e3e2
Inputs: .discovery/I-001/baselines/design/v005/ (MANIFEST.md; 04-system-design.md and 05-data-and-risk.md in full; 03-options.md decision-records and "Applying requirements v013" sections; adr/ADR-012.md in full; decisions/DEC-012.md in full; evidence SRC-047 and the new SRC-050 in full); baselines/design/v004/MANIFEST.md, used only to compare per-file hashes; approved requirements bundle .discovery/I-001/baselines/requirements/v013/ as cited by the candidate (parent hash sha256:5aec0794...a9 matches v004's, so the requirements checks in design-004 still apply); charter .discovery/_toolkit/roles/architecture-reviewer.md; review rules in .discovery/_toolkit/discovery-flow.md; template .discovery/_toolkit/templates/initiative/REVIEW.md; guidance /home/user/claude30/CLAUDE.md; prior design reviews design-001.md to design-004.md. The reviewer has no shell and could not recompute the aggregate hash; it is the one given in the dispatch. No drafts or author reasoning were read.
Verdict: PASS
Residual-risks: none

## Why the verdict is PASS

Compared with v004, only 03-options.md, 04-system-design.md,
05-data-and-risk.md and ADR-012 changed, and SRC-050 was added. Every other
ADR, decision and evidence file has the same hash as in v004, which design-004
checked. The four open findings (F-026 to F-029) are each fixed, as shown
below. The fixes add no new decision, trust boundary, data concept or risk,
and change no existing one. No new finding is raised.

## Findings

None new in this pass.

## Checks on the pass 005 fixes (no finding)

- **F-026 (DEC-012 recorded).** The 04-system-design.md header lists DEC-001
  to DEC-012 as decided and states DEC-012's outcome (komy, product-owner,
  2026-12-04, Option A). The 05-data-and-risk.md header says the same. The
  03-options.md decision table and its "Applying requirements v013" section
  show DEC-012 as decided. This matches Record 2 in the bundled DEC-012.
- **F-027 (notices never skipped, SMS survives an email failure).** Flow 7
  now says notices carry no de-duplication key or window. SRC-050 claim 1
  shows the alert function skips an alert only when both are given, so no
  notice is skipped. For the send order, SRC-050 claim 2 shows the function
  emails before it queues the SMS, with no error handling. The design
  answers this in the content module: it catches the email failure and
  queues the SMS itself through the existing outbox, and the shared function
  stays unchanged (CON-001). If the mail backend does not raise an error,
  the function queues the SMS anyway, so the SMS is queued in both cases.
  ADR-012 says the same. VER-107 now checks two notices within one minute
  and the SMS after an email failure. RISK-108's wording ("email failed and
  SMS lost") is still accurate, so leaving it unchanged is correct.
- **F-028 (policy header).** SRC-050 quotes policy.py lines 15-16. The
  design quotes the rule and notes that current behaviour matches it
  (SRC-047 claim 2). SRC-050 honestly records that the header states intent
  and that the enforcing code was not checked. The design leans on both the
  rule and the behaviour, which is what F-028 asked for.
- **F-029 (web tip list title and date).** The new "Web tip list title and
  date" section takes the title from the start of the web text in the page
  language. It never uses the tip's single-language internal `title` field,
  which SRC-050 claim 4 shows is labelled "Title (only you see it)". So the
  tip fingerprint, the supplier check and the both-languages rule cover the
  title. The date is the web approval's time, which is not reader text.
  "Page weight of lists" points to the new section, and VER-105's
  maximum-length bound still holds (120 characters).
- **Evidence provenance.** SRC-050 was read at 0fcc222, not at caa931d8. It
  relies on the lead's reported empty diffs for the four quoted files, and
  the researcher did not run those diffs. The design adds "confirmed by the
  designer's read" at caa931d8. Medium confidence is stated, and this is
  the same standard the gate accepted for SRC-047. No finding.

## Pass notes (not findings)

- **Out-of-date header wording.** The 05-data-and-risk.md header still opens
  with "Design pass 004 changes only VER-101's F-055 wording". The
  04-system-design.md header describes passes 003 and 004 but not pass 005,
  even though pass 005 changed VER-107, Flow 7 and the headers themselves.
  Both statements are still literally true of pass 004, and the "Rework of
  review design-004 (pass 005)" table lists every pass 005 change. The
  approval brief should read that table, not the header, to learn what
  pass 005 changed.
- **"Notice email not sent" depends on the mail backend.** The message shows
  only if the configured mail backend raises an error. A backend that fails
  silently would show nothing, but the SMS is still queued. The SRC-050
  analysis notes that the backend setting was not inspected. The slicer may
  want VER-107's failing-email case to use the production mail backend
  setting.
- **Web tip title and summary overlap.** Both the list title (120 characters)
  and the summary (200 characters) start from the same web text, so a web
  tip's list entry repeats its opening words. This is a reader-layout
  question, delegated to implementation. It is not an architectural gap.
- **File pointers.** The `apps/core/alerts.py`, `apps/core/policy.py` and
  `apps/academy/models.py` line references describe existing code that the
  design relies on. They do not prescribe new source files. As with
  design-004's note on `apps/sms/standin.py`, the slicer should treat them
  as pointers, not contracts.
- **Review count.** This is the fifth review pass on this gate. Under
  discovery-flow.md the lead raises that with the human. The last two passes
  dealt only with small textual and evidence items. They do not point to a
  framing problem.
- This PASS approves nothing and accepts no risk. The residual risks RISK-101
  to RISK-105, RISK-108 and RISK-109 still need a decision from their
  risk-owner through `pex.sh risk accept` before design approval. The
  product-owner question raised inside RISK-109's treatment (a production
  reminder before launch) stays open for that human.

## Closure of earlier findings
> One row per finding from every earlier pass. Closure is exactly one of fixed,
> withdrawn, disputed (the note answers the author's reason) or accepted-risk
> (the note cites the RISK-NNN a human accepted with pex.sh risk accept).

| Finding | Pass | Closure | Note |
| --- | --- | --- | --- |
| F-001 | 001 | fixed | Closed in pass 003. Flow 6 and the supplier-check fields are unchanged in v005. |
| F-002 | 001 | fixed | Closed in pass 003. ADR-005 has the same hash as in v004. |
| F-003 | 001 | fixed | Closed in pass 003. ADR-011 has the same hash. |
| F-004 | 001 | fixed | Closed in pass 003 (DEC-011 Option B, ADR-013 unchanged). |
| F-005 | 001 | fixed | Closed in pass 003. ADR-009 has the same hash, and RISK-104's wording is unchanged. |
| F-006 | 001 | fixed | Closed in pass 003. List pagination is unchanged; the new web-tip title stays within 120 characters. |
| F-007 | 001 | fixed | Closed in pass 003. ADR-006 has the same hash. |
| F-008 | 001 | fixed | Closed in pass 003. The leftover alert-function detail (F-023/F-027) is now fixed too. |
| F-009 | 001 | fixed | Closed in pass 003. |
| F-010 | 001 | fixed | Closed in pass 003. The leftover policy-header claim (F-024/F-028) is now fixed too. |
| F-011 | 001 | fixed | Closed in pass 003. |
| F-012 | 001 | fixed | Closed in pass 003. |
| F-013 | 001 | fixed | Closed in pass 003. |
| F-014 | 001 | fixed | Closed in pass 003. ADR-007 has the same hash. |
| F-015 | 001 | fixed | Closed in pass 003. |
| F-016 | 001 | fixed | Closed in pass 003. The new file references are pointers to existing code only (see pass notes). |
| F-017 | 002 | fixed | Closed in pass 003. SRC-046 and SRC-047 have the same hashes as in v004. |
| F-018 | 002 | fixed | Closed in pass 003. |
| F-019 | 002 | fixed | Closed in pass 003. |
| F-020 | 002 | fixed | Closed in pass 003. |
| F-021 | 002 | fixed | Closed in pass 003. |
| F-022 | 002 | fixed | Closed in pass 003. The leftover web-tip title (F-025/F-029) is now fixed too. |
| F-023 | 003 | withdrawn | Withdrawn in pass 004 only so it could be restated as F-027. Its substance is fixed under F-027 in this pass. |
| F-024 | 003 | withdrawn | Withdrawn in pass 004 only so it could be restated as F-028. Its substance is fixed under F-028 in this pass. |
| F-025 | 003 | withdrawn | Withdrawn in pass 004 only so it could be restated as F-029. Its substance is fixed under F-029 in this pass. |
| F-026 | 004 | fixed | The 04 and 05 headers list DEC-001 to DEC-012 as decided and state DEC-012's outcome (Option A, komy, product-owner, 2026-12-04). 03-options.md shows DEC-012 as decided. |
| F-027 | 004 | fixed | Flow 7 and ADR-012: no de-duplication key or window, so no notice is skipped (SRC-050 claim 1). The content module queues the SMS itself if the email fails, with the shared function unchanged (SRC-050 claim 2, CON-001). VER-107 covers two notices close together and the email-failure case. |
| F-028 | 004 | fixed | The policy.py lines 15-16 header text is quoted in SRC-050 and in the design, and current behaviour (SRC-047 claim 2) is noted as matching it. |
| F-029 | 004 | fixed | New "Web tip list title and date": the title comes from the page-language web text (never the internal `title` field, SRC-050 claim 4), and the date is the web approval's time. |
