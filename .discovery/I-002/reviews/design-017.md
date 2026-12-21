# Review - design pass 017

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: design
Pass: 017
Reviewer-role: architecture-reviewer
Fresh-context: yes
Candidate: baselines/design/v017
Candidate-hash: sha256:411f73df942e7da93f8b32ec2b2e6326273e4b10c5d730be4508421c032ee1e2
Inputs: .discovery/I-002/baselines/design/v017/ (MANIFEST.md in full; adr/ADR-004, ADR-006 and ADR-017 in full; 04-system-design.md lines 1-30, 340-450, 1320-1360 and 1585-1625, plus searches for "pass 017", "F-072", "design-016", "day 42", "week 6", "ceil"; 05-data-and-risk.md lines 340-364, 645-669 and 708-713, plus searches for "VER-205", "RISK-012", "(7)"); for comparison, .discovery/I-002/baselines/design/v016/MANIFEST.md in full; the approved requirements bundle .discovery/I-002/baselines/requirements/v029/ (02-requirements.md lines 270-339, 800-824 and 3965-3994, plus a search for "week 6", "week 7", "(66)", "(65) (d)", "Q-181", "Q-188"); .discovery/_toolkit/roles/architecture-reviewer.md; .discovery/_toolkit/templates/initiative/REVIEW.md; CLAUDE.md; .discovery/pex.config; .discovery/I-002/reviews/design-016.md in full. I copied the Candidate-hash from the lead's dispatch. I had no shell, so I could not recompute it or diff files byte by byte. The v017 MANIFEST.md names its parent as requirements v029 sha256:8eea7fa1..., the same bundle v016 cited. It names its previous version as v016 sha256:25f9a96d..., which matches design-016's Candidate-hash. The closure rows for F-001 to F-071 carry the closures as design-016 records them.
Verdict: PASS
Residual-risks: none accepted by this review. No RISK node's wording changed in pass 017. The RISK-012 design treatment row in 05 has a reworded "What remains" cell; its requirement node is unchanged. The candidate accepts no risk.

## Summary for the lead

**What v017 is.** v017 reworks v016 after design-016. It fixes F-072, applies four of design-016's wording observations, and builds komy's answer Q-188 for the broiler label at day 42.

**Only the stated parts changed.** I compared the v016 and v017 manifests. 5 of the 64 hashes differ and nothing was added or removed.
- Changed: `04-system-design.md`, `05-data-and-risk.md`, `adr/ADR-004.md`, `adr/ADR-006.md`, `adr/ADR-017.md`.
- Unchanged (byte-identical to v016): `03-options.md`, ADR-023 and every other ADR, decision record and evidence record.

Every changed file matches a row in 04, "Changes in pass 017":
- ADR-004: the layout refusal reason, the reason order, and the English allow-list case.
- ADR-006: the Links line only, as far as I can see. Its Decision reads as design-016 describes v016.
- ADR-017: (13) uses the Q-188 counting rule.
- 04: "Deployment" (the Keys paragraph and the diagram label), "Questions for komy", the trace row, and the change tables.
- 05: VER-205, VER-214 (7) and the RISK-012 row.

Limit: without a shell I could not diff the unread parts of 04 and 05. The lead's structural check should confirm them.

**F-072 is fixed.**
- **Refusal reasons.** ADR-004 now returns a reason for a reply whose layout does not parse into the named sections. The reasons have a fixed order, and a reply refused for several reasons reports the first. The note that VER-039's list of reasons "is read as not complete" is stated openly.
- **Fixtures with no reply.** "Deployment", Keys, gives every fixture in each language and step exactly one outcome: shown, refused (with its reason), or no reply (with one of four classes).
  - No-reply fixtures are named and counted on their own. They are kept out of the refused share, which is refused replies over replies received.
  - Time-budget and short-failure fixtures are sent once more at the end of the run.
  - Any fixture still without a reply makes the run incomplete. An incomplete run never counts for LP-P5 and is rerun in full with a fresh key.
  - If the same fixture fails again, it goes to komy by name, and the lead routes it as a defect against NFR-002 or ADR-006.
- **The check on the report.** The report shows, per language and step, that the fixture total equals shown plus refused plus no reply, and VER-205 inspects this. komy's launch picture can therefore no longer be skewed by fixtures that are dropped or filed under the wrong reason.

**Q-188 is inside the approved requirements and is not a hidden decision.**
- **What v029 says.** Requirements v029 "A mixed plan" and reading (65) (d) say a label names "the month in which the first sales fall", with month 1 starting at the first birds' arrival. The same text gives "from about week 6 for broilers".
- **What the design does.** Week 1 is days 1 to 7 and month 1 is days 1 to 365/12, so day 42 falls in week 6. This fits that text better than v016's floor + 1 rule (week 7). It changes no other example: layers stay at month 5 and kienyeji at month 6.
- **Who decided.** komy decided it as product-owner, with a recorded user-turn receipt, in answer to design-016's observation. The design records it openly in "Questions for komy", the trace table and "Changes in pass 017".
- **What stays the same.** Labels only change. The count's event months, the payback, the dip sentence and the restock X keep their own rules, as reading (65) (d) requires. VER-214 (7) pins the boundaries: day 38 is week 6, day 42 is week 6, day 43 is week 7, and day 0 is week 1 and month 1. It also fails the build if one rule is used for both the label and the restock X.

**The design-016 observations are handled.**
- The diagram label, the RISK-012 "What remains" cell, ADR-006's Links and the English allow-list case (ADR-004 (3a)) are fixed as wording.
- Two items are left for the launch-readiness packet, as design-016 suggested: how the closed copy selects the live Claude client, and how komy hands over the key from his tablet.

**Observations (for the slicer, the builder or the lead; not defects):**
- **Reports of stopped runs.** A lasting refusal or the spend limit stops a VER-039 run at once. Fixtures not yet sent then fit none of the outcomes (shown, refused, or one of the four no-reply classes). As a result, an incomplete run's report cannot meet "total equals shown plus refused plus no reply" as written. This does not affect LP-P5, because such a run never counts and is rerun in full. The builder should add a "not sent (run stopped)" count so VER-205's inspection has a clear answer for incomplete runs.
- **Where Q-188 is recorded.** Q-188 is recorded in the design only. The lead should make sure it sits with the initiative's recorded answers and its receipt, like Q-164 to Q-167. It should also be written into the requirements at the next Gate 2 reopen, so "A mixed plan" states the day-counting rule and not only its examples.
- **The month-boundary test case.** VER-214 (7)'s made-up sale "exactly on day 365/12 x 5" is not a whole day. That is fine because the count uses exact decimals, but the test must give the sale day as an exact decimal, not round it to a whole day.
- The design-016 observations that are not fixed in v017 still apply: the closed copy's live-client mechanism and komy's key hand-over (both for the launch-readiness packet). So do the earlier observations design-016 carried: the brittle negative `<svg` check, the SLICE-010 test reference, and the readiness-030 change being recorded in the header only.

**Items for the lead, not design defects:**
- Before design approval, komy as risk-owner must accept the same risks design-016 listed, unchanged by pass 017:
  - RISK-208 in its pass-016 wording;
  - RISK-223 in its pass-015 wording, if not already accepted in that wording;
  - RISK-006 and RISK-020 (v026 wording, kept in v029), RISK-216, RISK-222, RISK-226, RISK-016, RISK-017 and RISK-203, in the wording design-015 gives.
- Pass 017 rewords the RISK-012 design row's "What remains" cell. The requirement node is unchanged. Whether to show komy the new wording is the lead's judgement, as it was for the pass-016 citation.
- komy should confirm readings 59 (b), 59 (d), 64 (a) to (f), 65 and 66 (a) to (e) in the requirements. Q-187 is open and blocks nothing.
- The lead's structural check should confirm the full-file diffs of 04 and 05 against v016.
- This review accepts no risk and approves nothing.

## Findings

No new findings in this pass.

## Closure of earlier findings
> One row per finding from every earlier pass. Closure is exactly one of fixed,
> withdrawn, disputed (the note answers the author's reason) or accepted-risk
> (the note cites the RISK-NNN a human accepted with pex.sh risk accept).

| Finding | Pass | Closure | Note |
| --- | --- | --- | --- |
| F-001 | 001 | fixed | Closed in pass 002, as design-016 records; not reopened by v017. |
| F-002 | 001 | fixed | Closed in pass 002, as design-016 records; not reopened by v017. |
| F-003 | 001 | fixed | Closed in pass 002, as design-016 records; not reopened by v017. |
| F-004 | 001 | fixed | Closed in pass 002, as design-016 records; not reopened by v017. |
| F-005 | 001 | fixed | Closed in pass 002, as design-016 records; not reopened by v017. |
| F-006 | 001 | fixed | Closed in pass 002, as design-016 records; not reopened by v017. |
| F-007 | 001 | fixed | Closed in pass 002, as design-016 records; not reopened by v017. |
| F-008 | 001 | fixed | Closed in pass 002, as design-016 records; not reopened by v017. |
| F-009 | 001 | fixed | Closed in pass 002, as design-016 records; not reopened by v017. |
| F-010 | 001 | fixed | Closed in pass 002, as design-016 records; not reopened by v017. |
| F-011 | 001 | fixed | Closed in pass 002, as design-016 records; not reopened by v017. |
| F-012 | 001 | fixed | Closed in pass 002, as design-016 records; not reopened by v017. |
| F-013 | 001 | fixed | Closed in pass 002, as design-016 records; not reopened by v017. |
| F-014 | 001 | fixed | Closed in pass 002, as design-016 records; not reopened by v017. |
| F-015 | 002 | withdrawn | Superseded by F-023 to F-026, which are fixed. |
| F-016 | 002 | withdrawn | Superseded by F-023 to F-026, which are fixed. |
| F-017 | 002 | withdrawn | Superseded by F-023 to F-026, which are fixed. |
| F-018 | 002 | withdrawn | Superseded by F-023 to F-026, which are fixed. |
| F-019 | 003, 004 | fixed | Closed in passes 004 and 005, as design-016 records; not reopened by v017. |
| F-020 | 003, 004 | fixed | Closed in passes 004 and 005, as design-016 records; not reopened by v017. |
| F-021 | 003, 004 | fixed | Closed in passes 004 and 005, as design-016 records; not reopened by v017. |
| F-022 | 003, 004 | fixed | Closed in passes 004 and 005, as design-016 records; not reopened by v017. |
| F-023 | 003, 004 | fixed | Closed in passes 004 and 005, as design-016 records; not reopened by v017. |
| F-024 | 003, 004 | fixed | Closed in passes 004 and 005, as design-016 records; not reopened by v017. |
| F-025 | 003, 004 | fixed | Closed in passes 004 and 005, as design-016 records; not reopened by v017. |
| F-026 | 003, 004 | fixed | Closed in passes 004 and 005, as design-016 records; not reopened by v017. |
| F-027 | 003, 004 | fixed | Closed in passes 004 and 005, as design-016 records; not reopened by v017. |
| F-028 | 003, 004 | fixed | Closed in passes 004 and 005, as design-016 records; not reopened by v017. |
| F-029 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-030 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-031 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-032 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-033 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-034 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-035 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-036 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-037 | 007 | fixed | Closed in pass 008, as design-016 records; not reopened by v017 (subjects retired by DEC-031 stay retired). |
| F-038 | 007 | fixed | Closed in pass 008, as design-016 records; not reopened by v017 (subjects retired by DEC-031 stay retired). |
| F-039 | 007 | fixed | Closed in pass 008, as design-016 records; not reopened by v017 (subjects retired by DEC-031 stay retired). |
| F-040 | 007 | fixed | Closed in pass 008, as design-016 records; not reopened by v017 (subjects retired by DEC-031 stay retired). |
| F-041 | 007 | fixed | Closed in pass 008, as design-016 records; not reopened by v017 (subjects retired by DEC-031 stay retired). |
| F-042 | 007 | fixed | Closed in pass 008, as design-016 records; not reopened by v017 (subjects retired by DEC-031 stay retired). |
| F-043 | 007 | fixed | Closed in pass 008, as design-016 records; not reopened by v017 (subjects retired by DEC-031 stay retired). |
| F-044 | 007 | fixed | Closed in pass 008, as design-016 records; not reopened by v017 (subjects retired by DEC-031 stay retired). |
| F-045 | 007 | fixed | Closed in pass 008, as design-016 records; not reopened by v017 (subjects retired by DEC-031 stay retired). |
| F-046 | 007 | fixed | Closed in pass 008, as design-016 records; not reopened by v017 (subjects retired by DEC-031 stay retired). |
| F-047 | 008 | fixed | Closed in pass 009, as design-016 records; not reopened by v017. |
| F-048 | 008 | fixed | Closed in pass 009, as design-016 records; not reopened by v017. |
| F-049 | 008 | fixed | Closed in pass 009, as design-016 records; not reopened by v017. |
| F-050 | 009 | withdrawn | As closed in design-010 to design-016; not reopened by v017. |
| F-051 | 009 | withdrawn | As closed in design-010 to design-016; not reopened by v017. |
| F-052 | 009 | withdrawn | As closed in design-010 to design-016; not reopened by v017. |
| F-053 | 010 | fixed | As closed in design-011 to design-016 (ADR-014, ADR-021 (2)); both ADRs byte-identical in v017. Not reopened. |
| F-054 | 010 | fixed | As closed in design-011 to design-016 (ADR-021 (4)); ADR-021 byte-identical in v017. Not reopened. |
| F-055 | 010 | fixed | As closed in design-011 to design-016: money needed counts the day-0 purchase. ADR-017 (14) and VER-214 (6) read as design-016 describes; pass 017 changed only ADR-017 (13) and VER-214 (7). Not reopened. |
| F-056 | 010 | fixed | As closed in design-011 to design-016 (ADR-019, byte-identical in v017). Not reopened. |
| F-057 | 010 | fixed | As closed in design-011 to design-016 (ADR-020 (2), byte-identical in v017). Not reopened. |
| F-058 | 010 | fixed | As closed in design-011 to design-016 (ADR-022 (2), byte-identical in v017). Not reopened. |
| F-059 | 010 | fixed | As closed in design-011 to design-016 (ADR-021 (8)). Not reopened. |
| F-060 | 010 | fixed | As closed in design-011 to design-016 (ADR-020 (5)). Not reopened. |
| F-061 | 010 | fixed | As closed in design-011 to design-016 (ADR-020 (1)). Not reopened. |
| F-062 | 010 | fixed | As closed in design-011 to design-016; ADR-023 (6) is byte-identical in v017. Not reopened. |
| F-063 | 011 | fixed | As closed in design-012 to design-016 (ADR-007 (2), ADR-019 (3), both byte-identical in v017). Not reopened. |
| F-064 | 011 | fixed | As closed in design-012 to design-016 (ADR-020 (2), (3), ADR-019 (5)). Not reopened. |
| F-065 | 011 | fixed | As closed in design-012 to design-016 (ADR-007 (2), ADR-019 (3), (4)). Not reopened. |
| F-066 | 011 | fixed | As closed in design-012 to design-016 (ADR-021 (9), TB-9, VER-204). Not reopened. |
| F-067 | 011 | fixed | As closed in design-012 to design-016 (ADR-020 (1), VER-216 (2)). Not reopened. |
| F-068 | 011 | fixed | As closed in design-012 to design-016 (ADR-014, RISK-222, VER-217 (6)). Not reopened. |
| F-069 | 012 | fixed | As closed in design-013 to design-016 (ADR-007 (3a), ADR-012 (3b), (3c), both byte-identical in v017). Not reopened. |
| F-070 | 012 | fixed | As closed in design-013 to design-016 (04 "Capacity" (b), ADR-019 (7)). Not reopened. |
| F-071 | 013 | fixed | As closed in design-014 to design-016 (ADR-007 (3a), ADR-012 (3b), byte-identical in v017). Not reopened. |
| F-072 | 016 | fixed | ADR-004 returns a layout refusal reason, first in a fixed reason order. In "Deployment", Keys, every fixture in each language and step ends shown, refused (with reason) or no reply (with one of four classes). No-reply fixtures are named, counted on their own and kept out of the refused share. There is a retry-at-end, incomplete-run and full-rerun rule, with repeat failures routed to komy. VER-205 inspects the per-language, per-step totals. An incomplete run's unsent fixtures are an observation only. |
