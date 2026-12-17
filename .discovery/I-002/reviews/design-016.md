# Review - design pass 016

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: design
Pass: 016
Reviewer-role: architecture-reviewer
Fresh-context: yes
Candidate: baselines/design/v016
Candidate-hash: sha256:25f9a96dbf6b154264705ef2dfc8171ed73eb678ac06fc98f795ec25327ce0e9
Inputs: .discovery/I-002/baselines/design/v016/ (MANIFEST.md in full; 03-options.md lines 40-69 and 190-279; 04-system-design.md lines 1-80, 170-300, 365-463, 985-1135, 1182-1312 and 1540-1600, plus searches for "VER-039", "DEC-042", "Claude stand-in", "refusal reason", "incomplete"; 05-data-and-risk.md lines 1-30, 95-114, 335-364, 440-458, 645-657 and 708-713, plus a search for "VER-039"; adr/ADR-004, ADR-006, ADR-017 and ADR-023 in full; decisions/DEC-042 in full); for comparison, .discovery/I-002/baselines/design/v015/ (MANIFEST.md in full; adr/ADR-004 and ADR-006 in full; ADR-017 and ADR-023 searched); the approved requirements bundle .discovery/I-002/baselines/requirements/v029/ (MANIFEST.md in full; 02-requirements.md FR-003, NFR-006, VER-039, LP-P5, the Q-180 to Q-187 rows, readings (65) (d) and (66), "A mixed plan" lines 800-824, the profit-label lines 1365-1379, the sixteenth-pass note lines 270-289, and searches for VER-039, Q-18x, broiler weeks); .discovery/_toolkit/roles/architecture-reviewer.md; .discovery/_toolkit/templates/initiative/REVIEW.md; CLAUDE.md; .discovery/pex.config; .discovery/I-002/reviews/design-015.md in full. The Candidate-hash is copied from the lead's dispatch; I had no shell to recompute it or to diff files byte by byte. The v016 MANIFEST.md names its parent as requirements v029 sha256:8eea7fa1..., matching the v029 bundle the design cites, and its previous version as v015 sha256:cddb9739..., which matches design-015's Candidate-hash. Closure rows for F-001 to F-071 carry the closures as design-015 records them.
Verdict: CHANGES_REQUESTED
Residual-risks: none accepted by this review. RISK-208's Treatment is reworded in pass 016 (the VER-039 run and a leaked test key). The RISK-012 row in 05 "Requirement risks after design" gains a VER-039 citation; its requirement node is unchanged. The candidate accepts none of them.

## Summary for the lead

**What v016 is.** v016 is v015 rebuilt against approved requirements v029, with DEC-042 Option A (decided by komy as data-owner on 2026-12-12, Record 2) built in. It applies the seven points of `03-options.md`, "Gate 3 check against requirements v029".

**Only the stated parts changed.** Comparing the manifests, 7 of 64 v015 hashes differ and one record is added:
- changed: `03-options.md`, `04-system-design.md`, `05-data-and-risk.md`, `adr/ADR-004.md`, `adr/ADR-006.md`, `adr/ADR-017.md`, `adr/ADR-023.md`;
- added: `decisions/DEC-042.md`;
- every other ADR, decision record and evidence record is byte-identical to v015.

Each changed file matches a point in "Changes in pass 016". ADR-006 v015 to v016: I read both in full. The only changes are the instructions clause (no ordinals), the VER-039 exception to the key rule, and SPIKE-011's cut-plan step 1 runs. ADR-004 is rewritten for v029 FR-003 as point 2 describes. Limit: without a shell I could not diff the unread parts of 04 and 05. The lead's structural check should confirm them.

**Requirement coverage for v029 is complete, except one gap in the VER-039 report (F-072).**
- **FR-003, Q-180, Q-184, Q-185.** ADR-004 (3) refuses every number outside a slot and every ordinal in any sense, both languages, including expressions built on an ordinal. Step numbers are moved out of Claude's sections, so no exception is left. (3a) is a reviewed allow-list that may hold no ordinal ("mara moja", "no one", "every one of the feeders"). Changing it gives a new fingerprint and reruns the NFR-006 set. ADR-023 (2) and ADR-006 tell Claude to avoid ordinals. This matches FR-003 word for word, including its examples.
- **NFR-006.** The rebuilt set's counts and kinds match the v029 Measure: at least 50 bad and 50 good texts per language; 10 in words or mixed forms with the three ordinal kinds; 10 good with "mara moja"; 10 money texts. The named borderline bad texts are included.
- **Q-181 (labels).** ADR-017 (13) uses floor(d / (365/12)) + 1, or by week for broilers. It is kept apart from the restock X on purpose, as reading (65) (d) requires. VER-214 (7) pins both rules, including the boundary days. This gives kienyeji month 6 and layers month 5, as v029 says.
- **Q-182, Q-183, F-089 (top line).** ADR-023 (1) and (5) follow FR-019 and FR-020, and reading (66) (a) and (d).
  - On step 1, the top-line range shows no month or flag; both show once, with the same range, in the budget check.
  - On step 2, shown and printed, "Last checked in [month]" and the flag sit beside the range.
- **NFR-002.** Cut-plan submits are in the timing, "Capacity" and SPIKE-011.
- **VER-039 and DEC-042.** These are built consistently into:
  - "Deployment" Keys, ADR-006, TB-5, "Capacity" (test cost) and "Rollout" step 6;
  - in 05: VER-205, RISK-208, a retention row and a TB-5 threat row.

  Every point fixed in DEC-042 is carried: made-up fixtures only; a separate workspace with a limit of about USD 20; key never in chat, file or log; removal recorded; spend outside the Claude pot. VER-205 now inspects each part of the closed-copy rule, including checks that the hosted test copy holds no key and that no key-shaped string is in the output. The design adds a sound rule beyond DEC-042: a run stopped by the spend limit is reported incomplete and never counts for LP-P5.

**Honest tradeoffs.** No human decision is hidden.
- The Gate 3 check against v029 found one genuine choice and put it to komy as DEC-042.
- RISK-208's changed treatment is named for re-acceptance (04 "Changes in pass 016", 05 lines 343-346).
- RISK-012's requirement node is unchanged, and Q-187 stays with the risk-owner.
- ADR-004 (3a)'s allow-list and the "6 whole months" flag reading are design detail inside approved rules.

**F-072 is the one defect.** It is low severity, but VER-039 exists to inform komy's launch decision (LP-P5, RISK-012), so the report must account for every fixture.

**Observations (for the slicer, the builder or the lead; not defects):**
- **Broiler label at a whole week.** ADR-017 (13) and VER-214 (7) put a first sale on exactly day 42 in week 7. This follows komy's rule and reading (66) consistently: month 1, or week 1, starts at arrival, and the label is never earlier than the sale. But the requirements' examples say "from about week 6" for broilers "sold at about 5 to 6 weeks". If the approved table's typical weeks to market is exactly 6, farmers will read "from about week 7". The design is transparent about this. The lead may want komy to see it before tables are approved.
- **Deployment diagram.** The diagram still labels the Anthropic arrow "production only". The text, TB-5 and ADR-006 correctly add the closed VER-039 copy, so this is cosmetic.
- **How the closed copy goes live.** The design says the closed copy runs "the release image under test" with real Claude, while the base client keeps the stand-in behind `LIVE = False`. How the same image selects the live client on a non-production copy is left to the build, as it was for SPIKE-011. The packet should name that mechanism, and VER-205's automated test should show that the hosted test copy, which has no key, cannot select it.
- **How komy hands over the key.** DEC-042 and "Deployment" require komy to give the key "as a hidden setting, never through chat". The launch-readiness packet must name a concrete way a non-technical owner on a tablet can do this. If none exists, the rule fails safe: no run happens.
- **What remains of RISK-012.** In the 05 row, "What remains" still names only RISK-205. Under v029 the larger remaining risk is a higher share of good replies withheld, with no pass mark. VER-039 measures it and Q-187 asks about it. komy may want that stated when he looks at Q-187.
- **ADR-006 Links** do not list VER-039 or RISK-208, which ADR-006 now governs in part. This is a cross-reference nicety.
- **English allow-list.** "At once" and "once" are the English counterparts of "mara moja". The allow-list review should decide whether "once" is an amount word. The NFR-006 set should hold an English fixed-expression case, not only the Swahili one.
- The design-015 observations still apply unchanged: the brittle negative `<svg` check, the SLICE-010 test reference, and the record of the readiness-030 change being kept in the header only. So do the design-014 observations those passes carried.

**Items for the lead, not design defects:**
- Before design approval, komy as risk-owner must accept:
  - RISK-208 in its pass-016 wording. Its Treatment changed, so any earlier acceptance does not carry over.
  - RISK-223 in its pass-015 wording, if not already accepted in that wording.
  - The risks design-015 listed, in the wording it gives: RISK-006 and RISK-020 (v026 wording, kept in v029), RISK-216 and RISK-222, RISK-226, and RISK-016, RISK-017 and RISK-203.
  - Whether to put the RISK-012 row's new citation to komy is the lead's judgement, as 04 says.
- Readings 59 (b), 59 (d), 64 (a) to (f), 65 and 66 (a) to (e) are for komy to confirm in the requirements. Q-187 is open and non-blocking.
- The lead's structural check should confirm the full-file diffs of 03, 04 and 05 against v015.
- This review accepts no risk and approves nothing.

## Findings

### F-072 - [low] The VER-039 report has no outcome for layout refusals or for fixtures that get no reply
- Where: `artifacts/adr/ADR-004.md` Decision (the refusal reasons the check returns); `artifacts/04-system-design.md` "Deployment", Keys (the VER-039 run and its report); `artifacts/05-data-and-risk.md` VER-205 (the run's checks).
- Problem: ADR-004 says the check returns one of four refusal reasons for the VER-039 report: an ordinal outside a slot, another number outside a slot, an unlisted slot, or a listed word or phrase. But ADR-004 (1) also refuses any reply whose named sections do not parse ("refuses any other layout"). No reason is defined for that refusal, so the report cannot give it the reason VER-039 requires for "each refused reply". The run also defines only one no-reply case: a spend-limit error, which makes the run incomplete. It does not say what happens when a fixture's request gets no usable reply for another reason, such as the 90-second budget running out, a short failure after its one retry (ADR-006), or a lasting refusal from Anthropic. Such a fixture could be dropped silently, which would change the refused share. Or it could make every run "incomplete" and block LP-P5, with no rule for a rerun.
- Why it matters: VER-039 is how komy judges, before launch, how often real replies would be withheld (RISK-012, Q-187, LP-P5). With the slot-and-section layout, layout failures are a likely large share of refusals. If they are misfiled under another reason, or left out, komy would judge the launch on a wrong picture. A run's count of replies per language and step also needs a defined treatment for fixtures that got no reply.
- Requested change: Give layout refusals their own reason in ADR-004's returned reasons and in the VER-039 report. Note for the lead that VER-039's list of reasons is read as not complete. Then state in "Deployment" (or ADR-006) how the run treats a fixture with no usable reply other than the spend limit: retried within ADR-006's rules, then reported by name with its failure class and kept out of the refused share, or making the run incomplete. VER-205 or the run's rules should check that every fixture in each language and step is accounted for in the report.

## Closure of earlier findings
> One row per finding from every earlier pass. Closure is exactly one of fixed,
> withdrawn, disputed (the note answers the author's reason) or accepted-risk
> (the note cites the RISK-NNN a human accepted with pex.sh risk accept).

| Finding | Pass | Closure | Note |
| --- | --- | --- | --- |
| F-001 | 001 | fixed | Closed in pass 002, as design-015 records; not reopened by v016. |
| F-002 | 001 | fixed | Closed in pass 002, as design-015 records; not reopened by v016. |
| F-003 | 001 | fixed | Closed in pass 002, as design-015 records; not reopened by v016. |
| F-004 | 001 | fixed | Closed in pass 002, as design-015 records; not reopened by v016. |
| F-005 | 001 | fixed | Closed in pass 002, as design-015 records; not reopened by v016. |
| F-006 | 001 | fixed | Closed in pass 002, as design-015 records; not reopened by v016. |
| F-007 | 001 | fixed | Closed in pass 002, as design-015 records; not reopened by v016. |
| F-008 | 001 | fixed | Closed in pass 002, as design-015 records; not reopened by v016. |
| F-009 | 001 | fixed | Closed in pass 002, as design-015 records; not reopened by v016. |
| F-010 | 001 | fixed | Closed in pass 002, as design-015 records; not reopened by v016. |
| F-011 | 001 | fixed | Closed in pass 002, as design-015 records; not reopened by v016. |
| F-012 | 001 | fixed | Closed in pass 002, as design-015 records; not reopened by v016. |
| F-013 | 001 | fixed | Closed in pass 002, as design-015 records; not reopened by v016. |
| F-014 | 001 | fixed | Closed in pass 002, as design-015 records; not reopened by v016. |
| F-015 | 002 | withdrawn | Superseded by F-023 to F-026, which are fixed. |
| F-016 | 002 | withdrawn | Superseded by F-023 to F-026, which are fixed. |
| F-017 | 002 | withdrawn | Superseded by F-023 to F-026, which are fixed. |
| F-018 | 002 | withdrawn | Superseded by F-023 to F-026, which are fixed. |
| F-019 | 003, 004 | fixed | Closed in passes 004 and 005, as design-015 records; not reopened by v016. |
| F-020 | 003, 004 | fixed | Closed in passes 004 and 005, as design-015 records; not reopened by v016. |
| F-021 | 003, 004 | fixed | Closed in passes 004 and 005, as design-015 records; not reopened by v016. |
| F-022 | 003, 004 | fixed | Closed in passes 004 and 005, as design-015 records; not reopened by v016. |
| F-023 | 003, 004 | fixed | Closed in passes 004 and 005, as design-015 records; not reopened by v016. |
| F-024 | 003, 004 | fixed | Closed in passes 004 and 005, as design-015 records; not reopened by v016. |
| F-025 | 003, 004 | fixed | Closed in passes 004 and 005, as design-015 records; not reopened by v016. |
| F-026 | 003, 004 | fixed | Closed in passes 004 and 005, as design-015 records; not reopened by v016. |
| F-027 | 003, 004 | fixed | Closed in passes 004 and 005, as design-015 records; not reopened by v016. |
| F-028 | 003, 004 | fixed | Closed in passes 004 and 005, as design-015 records; not reopened by v016. |
| F-029 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-030 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-031 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-032 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-033 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-034 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-035 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-036 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-037 | 007 | fixed | Closed in pass 008, as design-015 records; not reopened by v016 (subjects retired by DEC-031 stay retired). |
| F-038 | 007 | fixed | Closed in pass 008, as design-015 records; not reopened by v016 (subjects retired by DEC-031 stay retired). |
| F-039 | 007 | fixed | Closed in pass 008, as design-015 records; not reopened by v016 (subjects retired by DEC-031 stay retired). |
| F-040 | 007 | fixed | Closed in pass 008, as design-015 records; not reopened by v016 (subjects retired by DEC-031 stay retired). |
| F-041 | 007 | fixed | Closed in pass 008, as design-015 records; not reopened by v016 (subjects retired by DEC-031 stay retired). |
| F-042 | 007 | fixed | Closed in pass 008, as design-015 records; not reopened by v016 (subjects retired by DEC-031 stay retired). |
| F-043 | 007 | fixed | Closed in pass 008, as design-015 records; not reopened by v016 (subjects retired by DEC-031 stay retired). |
| F-044 | 007 | fixed | Closed in pass 008, as design-015 records; not reopened by v016 (subjects retired by DEC-031 stay retired). |
| F-045 | 007 | fixed | Closed in pass 008, as design-015 records; not reopened by v016 (subjects retired by DEC-031 stay retired). |
| F-046 | 007 | fixed | Closed in pass 008, as design-015 records; not reopened by v016 (subjects retired by DEC-031 stay retired). |
| F-047 | 008 | fixed | Closed in pass 009, as design-015 records; not reopened by v016. |
| F-048 | 008 | fixed | Closed in pass 009, as design-015 records; not reopened by v016. |
| F-049 | 008 | fixed | Closed in pass 009, as design-015 records; not reopened by v016. |
| F-050 | 009 | withdrawn | As closed in design-010 to design-015; not reopened by v016. |
| F-051 | 009 | withdrawn | As closed in design-010 to design-015; not reopened by v016. |
| F-052 | 009 | withdrawn | As closed in design-010 to design-015; not reopened by v016. |
| F-053 | 010 | fixed | As closed in design-011 to design-015 (ADR-014, ADR-021 (2)); both ADRs byte-identical in v016. Not reopened. |
| F-054 | 010 | fixed | As closed in design-011 to design-015 (ADR-021 (4)); ADR-021 byte-identical in v016. Not reopened. |
| F-055 | 010 | fixed | As closed in design-011 to design-015: money needed counts the day-0 purchase. ADR-017 (14) and VER-214 (6) read as in v015 in the parts I compared; ADR-017 changed only in its Context and (13). Not reopened. |
| F-056 | 010 | fixed | As closed in design-011 to design-015 (ADR-019, byte-identical in v016). Not reopened. |
| F-057 | 010 | fixed | As closed in design-011 to design-015 (ADR-020 (2), byte-identical in v016). Not reopened. |
| F-058 | 010 | fixed | As closed in design-011 to design-015 (ADR-022 (2), byte-identical in v016). Not reopened. |
| F-059 | 010 | fixed | As closed in design-011 to design-015 (ADR-021 (8)). Not reopened. |
| F-060 | 010 | fixed | As closed in design-011 to design-015 (ADR-020 (5)). Not reopened. |
| F-061 | 010 | fixed | As closed in design-011 to design-015 (ADR-020 (1)). Not reopened. |
| F-062 | 010 | fixed | As closed in design-011 to design-015; ADR-023 (6) keeps the retired guard's job in the build's pinned fixture lines, unchanged in v016. Not reopened. |
| F-063 | 011 | fixed | As closed in design-012 to design-015 (ADR-007 (2), ADR-019 (3), both byte-identical in v016). Not reopened. |
| F-064 | 011 | fixed | As closed in design-012 to design-015 (ADR-020 (2), (3), ADR-019 (5)). Not reopened. |
| F-065 | 011 | fixed | As closed in design-012 to design-015 (ADR-007 (2), ADR-019 (3), (4)). Not reopened. |
| F-066 | 011 | fixed | As closed in design-012 to design-015 (ADR-021 (9), TB-9, VER-204). Not reopened. |
| F-067 | 011 | fixed | As closed in design-012 to design-015 (ADR-020 (1), VER-216 (2)). Not reopened. |
| F-068 | 011 | fixed | As closed in design-012 to design-015 (ADR-014, RISK-222, VER-217 (6)). Not reopened. |
| F-069 | 012 | fixed | As closed in design-013 to design-015: built as komy's Q-174 (ADR-007 (3a), ADR-012 (3b), (3c), both byte-identical in v016). Not reopened. |
| F-070 | 012 | fixed | As closed in design-013 to design-015: the 24-to-95-plans range in 04 "Capacity" (b), unchanged in v016, and ADR-019 (7). Not reopened. |
| F-071 | 013 | fixed | As closed in design-014 and design-015: one scope for the finding step (ADR-007 (3a), ADR-012 (3b), byte-identical in v016). Not reopened. |
