# Review - design pass 034

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: design
Pass: 034
Reviewer-role: architecture-reviewer
Fresh-context: yes
Candidate: baselines/design/v035
Candidate-hash: sha256:d94dd79d829349f1b3e739674fe0d66f75345f0f0975e18150a5bcf1e4032038
Inputs: .discovery/I-002/baselines/design/v035/. I read MANIFEST.md and adr/ADR-019.md in full. In 04-system-design.md I read lines 1-40, 554-556, 708-719, 760-907, 949-967, 1060-1119, 1235-1274 and 2128-2139, and searched for "pass 036", "F-090" to "F-092", "for good", "current rate", "did not fit", "over budget", "only at a counted visit", "free room covers" and stale rate wording. In 05-data-and-risk.md I read lines 1-14 and 355-374, RISK-217 (Statement and Treatment), and VER-210, VER-216 and VER-220 in full. I searched the whole candidate for "past the KES 20", "rate or price", "no longer fits", "can never" and "effective most-cost", and searched adr/ADR-020.md for failed-request wording. To find what changed, I compared the v035 manifest fingerprints with the v034 MANIFEST.md only, and read nothing else from v034. From the approved requirements v041 (cited by the v035 manifest), I read FR-025 Example, Acceptance-oracle and Assumptions (02-requirements.md lines 2809-2812) and searched for "failed request" and "is charged". I also read .discovery/_toolkit/roles/architecture-reviewer.md, CLAUDE.md and .discovery/I-002/reviews/design-033.md in full; design-033 was used for its findings and closure table. The Candidate-hash comes from the lead's dispatch. I had no shell and could not recompute it. The v035 manifest gives Previous v034 sha256:14320eaf..., which matches design-033's Candidate-hash, and Parent-requirements v041 sha256:4119337e....
Verdict: CHANGES_REQUESTED
Residual-risks: this review accepts none. RISK-217 (pass-035 wording) and RISK-228 still await komy's decision as risk-owner.

## Summary for the lead

**What v035 is.** Compared with v034, only `04-system-design.md`, `05-data-and-risk.md` and `adr/ADR-019.md` changed. Every other artifact is byte-identical. The parent requirements are still v041. This is designer pass 036, the rework after design-033 (F-090 to F-092), plus a sweep of picture-money wording.

**What is right.**
- **F-090 is fixed.**
  - ADR-019 (5) now uses the fixed KES hold, which a rate change does not move. It covers:
    - the free-room hold for a plan whose rest was released
    - "over budget" with the rest kept, and the automatic attempt
    - the charged-failure settle
    - the return of a hold's unused part, plan's part first
    - the excess and the recorded pass
  - In ADR-019 (6), the one rule (Q-222) replaces the old "can never pay a retry ... for good" text, and the pass-035 warning and alert replace the rate sentence.
  - The Consequences no longer say "unless the rate ... past the KES 20".
  - VER-220 (4) now matches VER-216 (9) and VER-037.
- **F-091 is fixed.**
  - Flow 11 now lists "over budget" and the minute check's automatic attempt (and what happens when it fails), and points retries to the one rule.
  - The picture-state list adds "over budget" and both minute-check cases.
  - Flow 3's counted-visit retry adds the free-room hold.
- **F-092 is fixed.**
  - VER-216 (3) is the pass-035 path: all 3 pictures admitted at the KES hold, the excess taken from the rest then free room, and the warning and alert. A one-slot case covers "did not fit" under the one rule.
  - VER-210 tests flow 17's picture rules, including that a price, size, quality or `complexity` change alone leaves the hold unchanged.
  - The 05 failure-mode row now detects through the rate warning and alerts, and recovers through komy's Q-219/Q-220 re-confirmation.
- My search found no "for good" release of a rest, no "past the KES 20", no "no longer fits" at admission and no current-rate conversion of the picture hold left in any ADR, flow or VER. The only "for good" left is the "no pictures" mark, which is correct.

**What needs another pass (1 new finding, low).**
- **F-093 (low):** two picture rows of 04's failure table still say a failed request records nothing:
  - HTTP 429 and 5xx
  - content refusal

  This conflicts with FR-025's failed-request assumption, which covers "refused" requests too, and with 04 "Unknown cost", ADR-019 (5) and VER-216 (9). The pass-036 sweep lists "the other failure rows" as consistent, but these two are not. The fix is wording in two table rows.

**Observations (not defects):**
- The design-032 and design-033 release-checklist note still stands. The production release must carry komy's confirmed KES hold and limit, not the pre-SPIKE USD 0.043 or KES 6.
- RISK-217's title and Statement still lead with the pre-pass-035 framing ("the third picture no longer fits"). The Treatment is current. komy should read the Treatment when he decides.
- In 04, line 2112 (the design-012 findings table) still mentions "a rest that can never pay a retry". It is history, not a rule, and needs no change.
- design-030's optional VER-003 observation is still optional and has not been taken up.

**Items for the lead, not design defects.** Before design approval:
- komy answers Q-197.
- komy, as risk-owner, accepts RISK-012 and RISK-003 in their pass-031 wording.
- komy approves the two drawing lines.
- komy, as risk-owner, decides on RISK-217 (pass-035 wording) and RISK-228.

Before the first real sending, komy confirms the KES picture hold and the per-plan limit (Q-219, Q-220).

This review approves nothing and accepts no risk.

## Findings

### F-093 - Two failure-table rows record nothing for a failed request that may be billed (low; failure semantics, requirement coverage)

**What it says.** The 04 failure table has these rows:
- line 1264, "Picture request | HTTP 429 with retry advice, 500, 502, 503, 504": "Picture failed; nothing recorded unless a picture came back; counted not made; retried only at a counted visit"
- line 1266, "Content refusal": "Picture failed; counted separately; no alert unless more than 1 in 4 pictures in a day". It says nothing about cost or settle.

**What governs.**
- FR-025 v041, Assumptions (02-requirements.md line 2811): a failed picture request ("refused, timed out or unusable") is charged nothing or only what OpenAI bills. "Any such charge is recorded as that request's real cost and settled like any picture, and a rest it leaves short of a hold falls under the one rule (Q-222)". VER-037 checks a made-up charged failure.
- 04 "Unknown cost" (lines 895-901): an error answer with no picture records nothing "unless its `usage` shows a charge, which is recorded as its real cost and settled like any picture".
- ADR-019 (5) (pass 036) says the same. VER-216 (9): "an error answer whose stand-in `usage` shows a charge records that charge as its real cost".

**Why it matters.** Builders and testers read the failure table row by row. Line 1264's test, "unless a picture came back", has a different trigger from the governing rule, "unless its `usage` shows a charge". A builder following the row would drop a billed 5xx or refused answer's charge. That money would then be missing from recorded cost, and the one rule would not run for the rest it leaves short. SPIKE-012 has not yet shown whether such failures are billed, so the design must not assume they are free. The pass-036 sweep says it checked "the other failure rows" and found them consistent.

**To resolve:**
- In line 1264, replace "nothing recorded unless a picture came back" with the "Unknown cost" rule: nothing recorded unless the answer's `usage` shows a charge, which is recorded and settled like any picture, under the one rule if the rest falls short. Or point the row to "Money rules", "Unknown cost".
- Give the content-refusal row the same cost clause.

## Closure of earlier findings
> One row per finding from every earlier pass. Closure is exactly one of fixed,
> withdrawn, disputed (the note answers the author's reason) or accepted-risk
> (the note cites the RISK-NNN a human accepted with pex.sh risk accept).

| Finding | Pass | Closure | Note |
| --- | --- | --- | --- |
| F-001 | 001 | fixed | Closed in pass 002, as design-021 records; v035 does not reopen it. |
| F-002 | 001 | fixed | Closed in pass 002, as design-021 records; v035 does not reopen it. |
| F-003 | 001 | fixed | Closed in pass 002, as design-021 records; v035 does not reopen it. |
| F-004 | 001 | fixed | Closed in pass 002, as design-021 records; v035 does not reopen it. |
| F-005 | 001 | fixed | Closed in pass 002, as design-021 records; v035 does not reopen it. |
| F-006 | 001 | fixed | Closed in pass 002, as design-021 records; v035 does not reopen it. |
| F-007 | 001 | fixed | Closed in pass 002, as design-021 records; v035 does not reopen it. |
| F-008 | 001 | fixed | Closed in pass 002, as design-021 records; v035 does not reopen it. |
| F-009 | 001 | fixed | Closed in pass 002, as design-021 records; v035 does not reopen it. |
| F-010 | 001 | fixed | Closed in pass 002, as design-021 records; v035 does not reopen it. |
| F-011 | 001 | fixed | Closed in pass 002, as design-021 records; v035 does not reopen it. |
| F-012 | 001 | fixed | Closed in pass 002, as design-021 records; v035 does not reopen it. |
| F-013 | 001 | fixed | Closed in pass 002, as design-021 records; v035 does not reopen it. |
| F-014 | 001 | fixed | Closed in pass 002, as design-021 records; v035 does not reopen it. |
| F-015 | 002 | withdrawn | Superseded by F-023 to F-026, which are fixed. |
| F-016 | 002 | withdrawn | Superseded by F-023 to F-026, which are fixed. |
| F-017 | 002 | withdrawn | Superseded by F-023 to F-026, which are fixed. |
| F-018 | 002 | withdrawn | Superseded by F-023 to F-026, which are fixed. |
| F-019 | 003, 004 | fixed | Closed in passes 004 and 005, as design-021 records; v035 does not reopen it. |
| F-020 | 003, 004 | fixed | Closed in passes 004 and 005, as design-021 records; v035 does not reopen it. |
| F-021 | 003, 004 | fixed | Closed in passes 004 and 005, as design-021 records; v035 does not reopen it. |
| F-022 | 003, 004 | fixed | Closed in passes 004 and 005, as design-021 records; v035 does not reopen it. |
| F-023 | 003, 004 | fixed | Closed in passes 004 and 005, as design-021 records; v035 does not reopen it. |
| F-024 | 003, 004 | fixed | Closed in passes 004 and 005, as design-021 records; v035 does not reopen it. |
| F-025 | 003, 004 | fixed | Closed in passes 004 and 005, as design-021 records; v035 does not reopen it. |
| F-026 | 003, 004 | fixed | Closed in passes 004 and 005, as design-021 records; v035 does not reopen it. |
| F-027 | 003, 004 | fixed | Closed in passes 004 and 005, as design-021 records; v035 does not reopen it. |
| F-028 | 003, 004 | fixed | Closed in passes 004 and 005, as design-021 records; v035 does not reopen it. |
| F-029 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-030 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-031 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-032 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-033 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-034 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-035 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-036 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-037 | 007 | fixed | Closed in pass 008, as design-021 records; v035 does not reopen it. |
| F-038 | 007 | fixed | Closed in pass 008, as design-021 records; v035 does not reopen it. |
| F-039 | 007 | fixed | Closed in pass 008, as design-021 records; v035 does not reopen it. |
| F-040 | 007 | fixed | Closed in pass 008, as design-021 records; v035 does not reopen it. |
| F-041 | 007 | fixed | Closed in pass 008, as design-021 records; v035 does not reopen it. |
| F-042 | 007 | fixed | Closed in pass 008, as design-021 records; v035 does not reopen it. |
| F-043 | 007 | fixed | Closed in pass 008, as design-021 records; v035 does not reopen it. |
| F-044 | 007 | fixed | Closed in pass 008, as design-021 records; v035 does not reopen it. |
| F-045 | 007 | fixed | Closed in pass 008, as design-021 records; v035 does not reopen it. |
| F-046 | 007 | fixed | Closed in pass 008, as design-021 records; v035 does not reopen it. |
| F-047 | 008 | fixed | Closed in pass 009, as design-021 records; v035 does not reopen it. |
| F-048 | 008 | fixed | Closed in pass 009, as design-021 records; v035 does not reopen it. |
| F-049 | 008 | fixed | Closed in pass 009, as design-021 records; v035 does not reopen it. |
| F-050 | 009 | withdrawn | Closed this way in design-010 to design-033; v035 does not reopen it. |
| F-051 | 009 | withdrawn | Closed this way in design-010 to design-033; v035 does not reopen it. |
| F-052 | 009 | withdrawn | Closed this way in design-010 to design-033; v035 does not reopen it. |
| F-053 | 010 | fixed | ADR-014 and ADR-021 are byte-identical in v035. Not reopened. |
| F-054 | 010 | fixed | ADR-019 (2) still marks "no pictures" for good on *no key*, *not yet allowed* or *stopped*; ADR-021 is byte-identical. Not reopened. |
| F-055 | 010 | fixed | ADR-017 is byte-identical in v035. Not reopened. |
| F-056 | 010 | fixed | ADR-019's pot sizing ((1), (7)) and the dateless pause message are unchanged by pass 036. Not reopened. |
| F-057 | 010 | fixed | ADR-020 is byte-identical. The state list now also names the minute check for a lost "wanted" write. Not reopened. |
| F-058 | 010 | fixed | ADR-022 is byte-identical in v035. Not reopened. |
| F-059 | 010 | fixed | ADR-021 is byte-identical in v035. Not reopened. |
| F-060 | 010 | fixed | ADR-020 is byte-identical in v035. Not reopened. |
| F-061 | 010 | fixed | ADR-020 (1) is byte-identical in v035. Not reopened. |
| F-062 | 010 | fixed | ADR-023 is byte-identical in v035. Not reopened. |
| F-063 | 011 | fixed | ADR-019 (3) and (8) and the 7-day release rules in 04 are unchanged. Not reopened. |
| F-064 | 011 | fixed | The at-once refusals stand in ADR-019 (5), flow 11 (now with "over budget") and the failure-table admission row. Not reopened. |
| F-065 | 011 | fixed | ADR-019 (3) and (4) are unchanged by pass 036, and ADR-007 is byte-identical. Not reopened. |
| F-066 | 011 | fixed | ADR-021 is byte-identical in v035. Not reopened. |
| F-067 | 011 | fixed | Flow 11's loop-thread and heartbeat text is unchanged. ADR-020 (1) is byte-identical. Not reopened. |
| F-068 | 011 | fixed | ADR-014 is byte-identical in v035. Not reopened. |
| F-069 | 012 | fixed | ADR-007 and ADR-012 are byte-identical in v035. Not reopened. |
| F-070 | 012 | fixed | ADR-019 (7) is unchanged by pass 036. Not reopened. |
| F-071 | 013 | fixed | ADR-007 and ADR-012 are byte-identical in v035. Not reopened. |
| F-072 | 016 | fixed | ADR-004 is byte-identical in v035. Not reopened. |
| F-073 | 018 | fixed | ADR-011 is byte-identical in v035. Not reopened. |
| F-074 | 019 | fixed | ADR-011 and ADR-003 are byte-identical in v035. Not reopened. |
| F-075 | 022 | fixed | ADR-018 is byte-identical in v035. 04 "Rollback" is not in the pass-036 change list. Not reopened. |
| F-076 | 024 | fixed | ADR-004 is byte-identical in v035. Not reopened. |
| F-077 | 024 | fixed | ADR-004 is byte-identical in v035. Not reopened. |
| F-078 | 024 | fixed | ADR-004 is byte-identical in v035. Not reopened. |
| F-079 | 025 | fixed | ADR-004 is byte-identical in v035. Not reopened. |
| F-080 | 026 | fixed | ADR-004 is byte-identical in v035. Not reopened. |
| F-081 | 027 | fixed | ADR-004 is byte-identical in v035. Not reopened. |
| F-082 | 028 | fixed | ADR-004 is byte-identical in v035. Not reopened. |
| F-083 | 028 | fixed | ADR-004 is byte-identical. The RISK-003 and RISK-012 rows are outside the pass-036 change list. Not reopened. |
| F-084 | 029 | fixed | ADR-004 is byte-identical in v035. Not reopened. |
| F-085 | 031 | fixed | The excess, overrun, missing-`usage` and missing-`model` rules stand in 04 "Money rules" (lines 825-836, 895-907), the failure-table answer row (line 1269) and ADR-019 (5). Not reopened. |
| F-086 | 031 | fixed | VER-216 (8) is unchanged. Not reopened. |
| F-087 | 032 | fixed | ADR-020 is byte-identical; its pass-035 note stands. Not reopened. |
| F-088 | 032 | fixed | The "Money settings" row and flow 17 stand. VER-210 now tests flow 17's picture rules (F-092). Not reopened. |
| F-089 | 032 | fixed | The KES hold, the 3-holds refusal and the below-cost warning stand. ADR-019 (5) and (6) now carry them too (F-090). Not reopened. |
| F-090 | 033 | fixed | ADR-019 (5) is restated to cover the fixed KES hold unmoved by a rate change; the free-room hold for a plan whose rest was released; "over budget" with the rest kept and the automatic attempt (Q-216 (A), Q-217 (A)); the charged-failure settle; the unused hold returned plan's part first; and the excess and recorded pass. In (6), the one rule (Q-222) replaces "for good", and the pass-035 warning and alert replace the rate sentence. The Consequences are restated. VER-220 (4) now expects the rest released and the picture retried from free room when free room covers a hold, as VER-216 (9) and VER-037 do. |
| F-091 | 033 | fixed | Flow 11 (04 lines 1083-1107) lists "over budget", the minute check's automatic attempt, what happens when that attempt fails, and retries under the one rule. The state list (lines 1244-1251) adds "over budget", and the minute check for a lost "wanted" write and for "over budget" pictures. Flow 3 (lines 960-964) adds the free-room hold. |
| F-092 | 033 | fixed | VER-216 (3) is restated as the pass-035 path, with a one-slot "did not fit" case under the one rule. VER-210 tests flow 17's picture rules and that a price, size, quality or `complexity` change alone leaves the hold unchanged. The 05 failure-mode row (line 368) detects through the rate warning and alerts, and recovers through Q-219/Q-220 re-confirmation. |
