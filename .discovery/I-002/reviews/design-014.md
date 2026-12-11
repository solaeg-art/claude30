# Review - design pass 014

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: design
Pass: 014
Reviewer-role: architecture-reviewer
Fresh-context: yes
Candidate: baselines/design/v014
Candidate-hash: sha256:5c5f139a85cadd4d4fc075a974ec4ef93c844f88c9538d55ae8df5a7559e2923
Inputs: .discovery/I-002/baselines/design/v014/ (MANIFEST.md; 04-system-design.md lines 1-140, 140-170, 430-689 and 1237-1499, plus searches for "F-071", "this pause", "earlier one", "kept during", "not yet drawn", "propos", "only the daily limit", "RISK-217", "never pay"; 05-data-and-risk.md lines 30-59, 236-240, 302-305, 514-523, 600-611 and 720-731, plus searches for "earlier", "kept during", "did not fit"; adr/ADR-007, ADR-012 and ADR-019 in full; decisions/DEC-041 searched for its status lines and read from line 55 to the end); the approved requirements bundle v026 (.discovery/I-002/baselines/requirements/v026/artifacts/02-requirements.md: a search for Q-174 and reading 64, lines 1432-1463 (FR-008 and FR-025 summary bullets) and 3720-3750 (reading 64 (a) to (f))); .discovery/_toolkit/roles/architecture-reviewer.md; CLAUDE.md; .discovery/I-002/reviews/design-013.md in full. I followed design-013's layout and did not re-read the REVIEW.md template. The Candidate-hash is copied from the lead's dispatch; I had no shell to recompute it. The v014 MANIFEST.md names its parent as requirements v026 sha256:18ebe37a..., which matches the design header and the hash design-013 checked, and its previous version as v013 sha256:4bcf0b54..., which matches design-013's Candidate-hash. Not read: 03-options.md, the rest of 04 and 05, the other ADRs, the other decision records and the evidence records, requirements 00 and 01 and the rest of 02, design reviews 001 to 012, and the repository. The closure rows for F-001 to F-070 carry the closures exactly as design-013.md records them.
Verdict: PASS
Residual-risks: none accepted by this review. RISK-006 and RISK-020 have v026 wording (RISK-020's design row carries the F-070 range). RISK-216 and RISK-222 have pass-012 design wording. RISK-226 is reworded again in pass 014 for F-071 ("in this or any later harm pause, while their step 2 has not been made"). RISK-016, RISK-017 and RISK-203 still carry their pass-011 wording, not yet accepted. The candidate accepts none of them.

## Summary for the lead

What v014 is: the rework of v013 after design-013, still against approved requirements v026 (same hash). The only change in substance is F-071's scope fix. The design-013 observations are also handled, apart from one wording claim (see below).

**F-071 is fixed.** I checked the artifacts themselves, not only the resolution table. One scope now appears everywhere: "every plan whose Confirm was kept during a harm pause (this one or an earlier one) and whose step 2 has not been made, at the moment komy records the finding". It is in these places:
- ADR-007 (3a), where it is stated once as the scope;
- ADR-012 (3b), which points back to ADR-007 (3a);
- "Money rules" ("Held until resume");
- flows 3 and 9;
- the state diagram's withdrawn transition;
- the failure table, including a new row "Kept in one pause, noticed in the next";
- 05: the abuse row, the failure row, the RISK-226 Statement and the opening summary.

This scope matches v026:
- FR-008 says "A Confirm kept during a harm pause is withdrawn when komy's recorded finding names a table version its step 1 used". It sets no limit to the current pause.
- Reading 64 (b) says Q-174 "covers only presses kept before the record". That is the "at the moment komy records the finding" clause.
- For a press in pause 1, pause-2 end + 7 days is always later than the plan's own day 7, so reading 64 (a) still holds.

So the design decides nothing new. VER-220 (4) has the case design-013 asked for, farmer R:
1. kept in made-up pause 1;
2. resume with no named version, and no visit;
3. pause 2's finding names his version;
4. the remake comes first, and no step 2 is made from the old step 1;
5. the entries are released within 1 hour after pause-2 end + 7 days, even with daily opens.

**The design-013 observations are handled:**
- **DEC-041 is shown as decided** in the 04 header, "How the decisions and observations land", "Questions for komy", the Gate 3 note, "Readiness" and ADR-019 Context. DEC-041's own `Status: proposed` header is the permanent proposal part. Its Record 2 says decided, which is how the record format works, so this is not a lag.
- **Both plain-words passages are aligned.** 04 "In plain words" now gives the 24-to-95-plan range and says a script timing its starts can pause new plans for a few days. 05's opening summary now says "about a month after the pause ends".
- **The Confirm let through outside a pause whose step 2 failed is now stated.** It is a confirmation under v026 (FR-025's "Confirms"). It is outside Q-174 (reading 64 (b)). Its step 1 is remade first, and its next Confirm draws on the kept amounts. VER-220 (4) tests this. The rule comes from v026's text, not from the design, so there is no human decision hidden in it.
- **Readings 64 (a) to (f)** are listed in "Questions for komy" and in "Readiness" next to 59 (b) and (d).
- **ADR-019 (6)** (releasing a picture rest that can never pay a retry): the resolution table says this is "noted for komy beside RISK-217". RISK-217 in 05 does not mention it. See the observations below.

**No new defects, so PASS.** Nothing below changes behaviour that VER-220 checks or a v026 rule.

**Observations (for the slicer, the builder or the lead; not defects):**
- **A plan already withdrawn when a second finding arrives.** Take a plan kept in pause 1 whose Confirm pause 1's finding withdrew. Resume 1 dates its entries pause-1 end + 7 days. The farmer does not visit, so the old step 1 is still the one shown. Pause 2 then starts, and its finding names a version that step 1 used. Read literally, the new scope ("whose Confirm was kept during a harm pause ... step 2 not made") could include this plan again. If it did, the finding step would mark the entries again, and the pause-2 end would move their date to pause-2 end + 7 days. That goes against reading 64 (d) ("nor a second harm pause starting before that date, moves the date") and ADR-007 (4). The design's own definitions already rule this out:
  - the finding step marks the plan's *kept* entries, and kept means the release time is cleared;
  - the withdrawn plan's entries already carry a date;
  - flow 3 and the state diagram say "kept ... and not withdrawn".

  So a careful build does the right thing. To make it explicit, the slicer could add "and not already withdrawn by a finding" to the scope, and add a VER-220 (4) variant: R withdrawn in pause 1, a second finding in pause 2 before his date, and his date unchanged.
- **The RISK-217 note is not where the resolution table says.** The design-013 resolution row says ADR-019 (6)'s release is "noted for komy beside RISK-217". RISK-217 (05) and its treatment say nothing about it. Only ADR-019 (6) and the review-resolution rows describe it. This was only ever a suggestion for the lead, so it is not a defect. When the lead puts RISK-217 to komy, they should mention it: after a rate drop, a retry that could then succeed is lost, because the rest was already released.
- **v026 treats two failed step 2 cases differently.** A Confirm kept during a pause whose step 2 attempt after the resume failed is in Q-174's scope: a later finding withdraws it, and its money goes at pause end + 7 days. A Confirm let through outside a pause whose step 2 failed is not: it stays kept until deletion while revisited. Both follow v026's text as written, and the design says so in "Notes for the lead". If komy wants them treated alike, that is a requirements question through the lead.

**Items for the lead, not design defects:**
- Before design approval, komy as risk-owner must accept:
  - RISK-006 and RISK-020 in their v026 wording, with RISK-020's design row as corrected for F-070;
  - RISK-216 and RISK-222 in their pass-012 design wording;
  - RISK-226 in its pass-014 wording (Statement and treatment changed for F-071);
  - RISK-016, RISK-017 and RISK-203 in their pass-011 wording.
- Readings 59 (b), 59 (d) and 64 (a) to (f) are still for komy to confirm in the requirements. The design builds them as written.
- This review accepts no risk and approves nothing.

## Findings

No new findings in this pass.

## Closure of earlier findings
> One row per finding from every earlier pass. Closure is exactly one of fixed,
> withdrawn, disputed (the note answers the author's reason) or accepted-risk
> (the note cites the RISK-NNN a human accepted with pex.sh risk accept).

| Finding | Pass | Closure | Note |
| --- | --- | --- | --- |
| F-001 | 001 | fixed | Closed in pass 002, as design-013 records; not reopened by v014. |
| F-002 | 001 | fixed | Closed in pass 002, as design-013 records; not reopened by v014. |
| F-003 | 001 | fixed | Closed in pass 002, as design-013 records; not reopened by v014. |
| F-004 | 001 | fixed | Closed in pass 002, as design-013 records; not reopened by v014. |
| F-005 | 001 | fixed | Closed in pass 002, as design-013 records; not reopened by v014. |
| F-006 | 001 | fixed | Closed in pass 002, as design-013 records; not reopened by v014. |
| F-007 | 001 | fixed | Closed in pass 002, as design-013 records; not reopened by v014. |
| F-008 | 001 | fixed | Closed in pass 002, as design-013 records; not reopened by v014. |
| F-009 | 001 | fixed | Closed in pass 002, as design-013 records; not reopened by v014. |
| F-010 | 001 | fixed | Closed in pass 002, as design-013 records; not reopened by v014. |
| F-011 | 001 | fixed | Closed in pass 002, as design-013 records; not reopened by v014. |
| F-012 | 001 | fixed | Closed in pass 002, as design-013 records; not reopened by v014. |
| F-013 | 001 | fixed | Closed in pass 002, as design-013 records; not reopened by v014. |
| F-014 | 001 | fixed | Closed in pass 002, as design-013 records; not reopened by v014. |
| F-015 | 002 | withdrawn | Superseded by F-023 to F-026, which are fixed. |
| F-016 | 002 | withdrawn | Superseded by F-023 to F-026, which are fixed. |
| F-017 | 002 | withdrawn | Superseded by F-023 to F-026, which are fixed. |
| F-018 | 002 | withdrawn | Superseded by F-023 to F-026, which are fixed. |
| F-019 | 003, 004 | fixed | Closed in passes 004 and 005, as design-013 records; not reopened by v014. |
| F-020 | 003, 004 | fixed | Closed in passes 004 and 005, as design-013 records; not reopened by v014. |
| F-021 | 003, 004 | fixed | Closed in passes 004 and 005, as design-013 records; not reopened by v014. |
| F-022 | 003, 004 | fixed | Closed in passes 004 and 005, as design-013 records; not reopened by v014. |
| F-023 | 003, 004 | fixed | Closed in passes 004 and 005, as design-013 records; not reopened by v014. |
| F-024 | 003, 004 | fixed | Closed in passes 004 and 005, as design-013 records; not reopened by v014. |
| F-025 | 003, 004 | fixed | Closed in passes 004 and 005, as design-013 records; not reopened by v014. |
| F-026 | 003, 004 | fixed | Closed in passes 004 and 005, as design-013 records; not reopened by v014. |
| F-027 | 003, 004 | fixed | Closed in passes 004 and 005, as design-013 records; not reopened by v014. |
| F-028 | 003, 004 | fixed | Closed in passes 004 and 005, as design-013 records; not reopened by v014. |
| F-029 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-030 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-031 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-032 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-033 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-034 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-035 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-036 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-037 | 007 | fixed | Closed in pass 008, as design-013 records; not reopened by v014 (subjects retired by DEC-031 stay retired). |
| F-038 | 007 | fixed | Closed in pass 008, as design-013 records; not reopened by v014 (subjects retired by DEC-031 stay retired). |
| F-039 | 007 | fixed | Closed in pass 008, as design-013 records; not reopened by v014 (subjects retired by DEC-031 stay retired). |
| F-040 | 007 | fixed | Closed in pass 008, as design-013 records; not reopened by v014 (subjects retired by DEC-031 stay retired). |
| F-041 | 007 | fixed | Closed in pass 008, as design-013 records; not reopened by v014 (subjects retired by DEC-031 stay retired). |
| F-042 | 007 | fixed | Closed in pass 008, as design-013 records; not reopened by v014 (subjects retired by DEC-031 stay retired). |
| F-043 | 007 | fixed | Closed in pass 008, as design-013 records; not reopened by v014 (subjects retired by DEC-031 stay retired). |
| F-044 | 007 | fixed | Closed in pass 008, as design-013 records; not reopened by v014 (subjects retired by DEC-031 stay retired). |
| F-045 | 007 | fixed | Closed in pass 008, as design-013 records; not reopened by v014 (subjects retired by DEC-031 stay retired). |
| F-046 | 007 | fixed | Closed in pass 008, as design-013 records; not reopened by v014 (subjects retired by DEC-031 stay retired). |
| F-047 | 008 | fixed | Closed in pass 009, as design-013 records; not reopened by v014. |
| F-048 | 008 | fixed | Closed in pass 009, as design-013 records; not reopened by v014. |
| F-049 | 008 | fixed | Closed in pass 009, as design-013 records; not reopened by v014. |
| F-050 | 009 | withdrawn | As closed in design-010 to design-013; not reopened by v014. |
| F-051 | 009 | withdrawn | As closed in design-010 to design-013; not reopened by v014. |
| F-052 | 009 | withdrawn | As closed in design-010 to design-013; not reopened by v014. |
| F-053 | 010 | fixed | As closed in design-011 to design-013: launch time held in three places, the gate uses the earliest (ADR-014, ADR-021 (2)); not reopened by v014. |
| F-054 | 010 | fixed | As closed in design-011 to design-013: *stand-in* only off production, *no key* acts like *stopped* (ADR-021 (4)); not reopened by v014. |
| F-055 | 010 | fixed | As closed in design-011 to design-013: money needed counts the day-0 purchase (ADR-017 (14), VER-214 (6)); not reopened by v014. |
| F-056 | 010 | fixed | As closed in design-011 to design-013; the dormant Q-169 setting stays retired under v026 (ADR-019); not reopened by v014. |
| F-057 | 010 | fixed | As closed in design-011 to design-013: platform commit first under the plan-row lock, lost "wanted" write repaired (ADR-020 (2)); the widened finding step keeps the same order (platform first, ADR-012 (3b)). Not reopened. |
| F-058 | 010 | fixed | As closed in design-011 to design-013: fixed part names per type and design (ADR-022 (2), VER-216 (5)); not reopened by v014. |
| F-059 | 010 | fixed | As closed in design-011 to design-013: first real sending time recorded once and shown (ADR-021 (8)); not reopened by v014. |
| F-060 | 010 | fixed | As closed in design-011 to design-013: Confirm waits up to 110 seconds after the press (ADR-020 (5)); not reopened by v014. |
| F-061 | 010 | fixed | As closed in design-011 to design-013: loop generations and 5-minute leases (ADR-020 (1)); not reopened by v014. |
| F-062 | 010 | fixed | As closed in design-011 to design-013; the guard stays retired, its job done by the build's pinned fixture lines (ADR-023 (6)); not reopened by v014. |
| F-063 | 011 | fixed | As closed in design-012 and design-013: release time on each ledger entry, released at every locked step and hourly, no visit moves it (ADR-007 (2), ADR-019 (3)). The earlier-pause path design-013 raised as F-071 is now closed too; not reopened by v014. |
| F-064 | 011 | fixed | As closed in design-012 and design-013: refused picture admissions fail at once with their reason (ADR-020 (2), (3), ADR-019 (5)); not reopened by v014. |
| F-065 | 011 | fixed | As closed in design-012 and design-013: the late picture check uses the new-step-1 gate condition; the release sits on the entry (ADR-007 (2), ADR-019 (3), (4)); not reopened by v014. |
| F-066 | 011 | fixed | As closed in design-012 and design-013: a single gate provider replaceable only inside the test runner (ADR-021 (9), TB-9, VER-204); not reopened by v014. |
| F-067 | 011 | fixed | As closed in design-012 and design-013: the loop thread never makes or waits on a call (ADR-020 (1), VER-216 (2)); not reopened by v014. |
| F-068 | 011 | fixed | As closed in design-012 and design-013: whole seconds UTC, refusal by name, same-day corrected release (ADR-014, RISK-222, VER-217 (6)); not reopened by v014. |
| F-069 | 012 | fixed | As closed in design-013: built as komy's Q-174 (v026); finding step marks in the platform database first, withdraws the confirm choice, the pause cannot end before it finishes, the remake comes first, money released at pause end + 7 days unless reconfirmed (ADR-007 (3a), ADR-012 (3b), (3c), ADR-019 (3); flows 3, 4, 9, 13, 14; VER-220 (4) P and Q). v014 widens its scope for F-071 without changing the mechanism. Not reopened. |
| F-070 | 012 | fixed | As closed in design-013: the threshold is the about-24-to-about-95-plans range in 04 "Capacity" (b), ADR-019 (7) and Consequences, the first abuse row, the failure row, the RISK-020 row and DEC-041 Option C. The stale 04 "In plain words" line design-013 noted is now aligned ("about 24 to 95 plans"). Not reopened. |
| F-071 | 013 | fixed | One scope everywhere: every plan whose Confirm was kept during a harm pause (this one or an earlier one) and whose step 2 has not been made, at the moment komy records the finding. It is in ADR-007 (3a) (stated once), ADR-012 (3b), "Money rules", flows 3 and 9, the state diagram's withdrawn transition, the failure table (new row "Kept in one pause, noticed in the next"), 05's abuse and failure rows, and the RISK-226 Statement. This matches v026 FR-008 (no limit to the current pause) and reading 64 (a), (b). VER-220 (4) adds farmer R (kept in pause 1, no visit, noticed in pause 2, remake first, no step 2 from the old step 1, released within 1 hour after pause-2 end + 7 days despite daily opens). The Confirm let through outside a pause whose step 2 failed is stated as outside Q-174 under v026's rule for confirmed plans (ADR-007 (3a), "Notes for the lead", VER-220 (4)). The re-marking of an already-withdrawn plan is left as an observation for the slicer. |
