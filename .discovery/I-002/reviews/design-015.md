# Review - design pass 015

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: design
Pass: 015
Reviewer-role: architecture-reviewer
Fresh-context: yes
Candidate: baselines/design/v015
Candidate-hash: sha256:cddb973923350431642542fd85db554e47b63685770f1c9f141c3b511b40c9bd
Inputs: .discovery/I-002/baselines/design/v015/ (MANIFEST.md in full; 04-system-design.md lines 1-40, 1050-1084 and 1480-1504, plus a search for "VER-219", "RISK-223", "kept privacy", "never removed", "test_planner", "svg", "F-097", "readiness-030", "byte-identical"; 05-data-and-risk.md lines 580-745; adr/ADR-018 in full); the same parts of .discovery/I-002/baselines/design/v014/ for comparison (MANIFEST.md in full; 04 lines 1-40, 1040-1074 and 1474-1498, plus the traceability rows for DEC-025 and CON-001; 05 lines 580-745; ADR-018 in full); line counts of 04 and 05 in both versions; .discovery/_toolkit/roles/architecture-reviewer.md; CLAUDE.md; .discovery/I-002/reviews/design-014.md in full. I followed design-014's layout and did not re-read the REVIEW.md template. The Candidate-hash is copied from the lead's dispatch; I had no shell to recompute it or to diff files byte by byte. The v015 MANIFEST.md names its parent as requirements v026 sha256:18ebe37a..., the same as v014, and its previous version as v014 sha256:5c5f139a..., which matches design-014's Candidate-hash. I did not read the requirements bundle again in this pass, because the change does not touch any requirement text. I also did not read readiness-030, the repository, or `tests/test_planner_link.py`. The closure rows for F-001 to F-071 carry the closures exactly as design-014.md records them.
Verdict: PASS
Residual-risks: none accepted by this review. RISK-223's Treatment is reworded in pass 015 (the one named test exception). RISK-226 keeps its pass-014 wording. RISK-006, RISK-020, RISK-216, RISK-222, RISK-016, RISK-017 and RISK-203 keep the wording design-014 lists. The candidate accepts none of them.

## Summary for the lead

**What v015 is.** v015 is v014 plus one named exception that komy chose after readiness-030 F-097. It is still built against approved requirements v026, with the same hash.

**Only the stated parts changed.** I compared v015 with v014 in these ways:
- **Manifests.** 61 of the 64 file hashes are identical. Only `04-system-design.md`, `05-data-and-risk.md` and `adr/ADR-018.md` differ. Nothing was added or removed, so 03, every other ADR, every decision record and every evidence record are byte-identical to v014.
- **ADR-018.** I read both versions in full. The only change is at the end of the Decision. v014 said "tests of kept parts are never removed (VER-219)". v015 says "tests of kept parts are never removed and stay byte-identical, except the one assertion komy allowed after readiness-030 F-097: `"<svg" in opened` in `tests/test_planner_link.py` (line 200 at base 1756d3c), since the new step 1 page has no drawing (VER-219, RISK-223)". The title, Links, Context, Consequences and Reversibility are unchanged.
- **04.** The file is exactly 6 lines longer (1,498 to 1,504 lines). Those 6 lines are the new header note at lines 3-10, which states the exception and "Nothing else changed". The "Order of edits to shared files" row "Planner tests at the base" gains the clause "kept privacy tests stay byte-identical except the one `"<svg" in opened` assertion in `tests/test_planner_link.py` (readiness-030 F-097, VER-219)", without adding a line. Everything I compared after the header is unchanged, moved down by exactly 6 lines:
  - the DEC-025 and CON-001 traceability rows;
  - the Rollout tail;
  - the Rollback opening;
  - the design-013 resolution table;
  - "Readiness for design review".
- **05.** It has the same line count (744 lines). In lines 580-745, which hold RISK-223 to VER-219, only two things changed: RISK-223 Treatment and VER-219 Method. RISK-223's Statement, Likelihood, Impact, owner and Residual are unchanged. RISK-224, RISK-226 and VER-201 to VER-220 are word for word the same as v014.

Limit: without a shell I could not diff the unread parts of 04 and 05 byte by byte. The evidence is:
- the matching line counts;
- the exact 6-line shift in 04;
- the identical sections I compared;
- the grep for the exception's terms, which finds them only in the changed places (plus VER-216's unrelated, unchanged "byte-identical requests").

The lead's structural check should confirm the full-file diff.

**The exception is narrow.** All four places say the same thing:
- **One assertion only:** `"<svg" in opened`, at one named line of one named file at the named base.
- **Fenced by VER-219.** VER-219 says that assertion "may change, and only it; the diff shows no other changed line in that file or in any other kept privacy test". RISK-223 says VER-219 "fails on any other changed line". This is a stronger check than v014's, because the "fail on any other line" rule is now explicit.
- **Named replacement and cover.** The packet must name:
  - what the assertion checked (a drawing was shown on the reopened plan page);
  - the new assertion (the reopened step 1 page shows no drawing);
  - the SLICE-010 test that covers the drawing on step 2.

  This follows ADR-018's general rule for changed tests (named, with the property and the test that now covers it).
- **Consistent everywhere.** The ADR-018 Decision, the 04 header, the 04 shared-files row, RISK-223 Treatment and VER-219 Method all name the same file, line, base and reason. ADR-018 and RISK-223 now say "byte-identical", which matches what VER-219 already required in v014. That removes a small gap: v014's ADR-018 and RISK-223 said only "never removed".

**The exception is safe for privacy.** The assertion being changed checks content (whether a drawing appears), not a privacy property. The privacy properties that RISK-223 lists (deletion, redaction, link, cookies, identity, router and grants, four-call limit) stay byte-identical. That includes every other line of `test_planner_link.py`, which still runs against the reopened page. The changed check moves to the correct place:
- step 1 under v026 shows no drawing;
- the drawing on step 2 is covered by a named test.

Changing this line was already allowed under DEC-025 and CON-001 ("unless a packet allows it"), and komy, as sponsor, chose it. No human decision is hidden in the design.

**No new defects, so PASS.**

**Observations (for the slicer, the builder or the lead; not defects):**
- **A negative check can be brittle.** The new assertion says the step 1 page has no `<svg`. If step 1 ever gains an unrelated inline SVG (an icon, for example), this kept test fails, and a second exception would be needed. That fails safe, not open. The builder could keep step 1 free of inline SVG, or the packet could choose a marker specific to the drawing. Any such choice must stay within the one-line change VER-219 allows.
- **The packet depends on a slice ID.** VER-219 names "the SLICE-010 test". If the slices are renumbered, the packet should name the test that covers the drawing on step 2, whatever its slice.
- **The resolution record is in the header.** 04's resolution tables and "Readiness for design review" still read as pass 014. The readiness-030 F-097 change is recorded only in the header note. That is enough for a one-item reopen. The lead may want the packet or readiness record to cite komy's choice so it can be traced outside the design.
- The design-014 observations still apply unchanged, because v015 does not touch them:
  - a plan already withdrawn when a second finding arrives;
  - the RISK-217 note that is not where the resolution table says;
  - v026's two different treatments of a failed step 2.

**Items for the lead, not design defects:**
- Before design approval, komy as risk-owner must accept:
  - RISK-223 in its pass-015 wording. Its Treatment changed in this pass, so if komy accepted it earlier in its old wording, that acceptance should be renewed.
  - The risks design-014 listed, in the wording design-014 gives: RISK-006 and RISK-020 (v026, with RISK-020's F-070 row), RISK-216 and RISK-222 (pass 012), RISK-226 (pass 014), and RISK-016, RISK-017 and RISK-203 (pass 011).
- Readings 59 (b), 59 (d) and 64 (a) to (f) are still for komy to confirm in the requirements.
- The lead's structural check should confirm the full-file diff of 04 and 05 against v014 (see the limit above).
- This review accepts no risk and approves nothing.

## Findings

No new findings in this pass.

## Closure of earlier findings
> One row per finding from every earlier pass. Closure is exactly one of fixed,
> withdrawn, disputed (the note answers the author's reason) or accepted-risk
> (the note cites the RISK-NNN a human accepted with pex.sh risk accept).

| Finding | Pass | Closure | Note |
| --- | --- | --- | --- |
| F-001 | 001 | fixed | Closed in pass 002, as design-014 records; not reopened by v015. |
| F-002 | 001 | fixed | Closed in pass 002, as design-014 records; not reopened by v015. |
| F-003 | 001 | fixed | Closed in pass 002, as design-014 records; not reopened by v015. |
| F-004 | 001 | fixed | Closed in pass 002, as design-014 records; not reopened by v015. |
| F-005 | 001 | fixed | Closed in pass 002, as design-014 records; not reopened by v015. |
| F-006 | 001 | fixed | Closed in pass 002, as design-014 records; not reopened by v015. |
| F-007 | 001 | fixed | Closed in pass 002, as design-014 records; not reopened by v015. |
| F-008 | 001 | fixed | Closed in pass 002, as design-014 records; not reopened by v015. |
| F-009 | 001 | fixed | Closed in pass 002, as design-014 records; not reopened by v015. |
| F-010 | 001 | fixed | Closed in pass 002, as design-014 records; not reopened by v015. |
| F-011 | 001 | fixed | Closed in pass 002, as design-014 records; not reopened by v015. |
| F-012 | 001 | fixed | Closed in pass 002, as design-014 records; not reopened by v015. |
| F-013 | 001 | fixed | Closed in pass 002, as design-014 records; not reopened by v015. |
| F-014 | 001 | fixed | Closed in pass 002, as design-014 records; not reopened by v015. |
| F-015 | 002 | withdrawn | Superseded by F-023 to F-026, which are fixed. |
| F-016 | 002 | withdrawn | Superseded by F-023 to F-026, which are fixed. |
| F-017 | 002 | withdrawn | Superseded by F-023 to F-026, which are fixed. |
| F-018 | 002 | withdrawn | Superseded by F-023 to F-026, which are fixed. |
| F-019 | 003, 004 | fixed | Closed in passes 004 and 005, as design-014 records; not reopened by v015. |
| F-020 | 003, 004 | fixed | Closed in passes 004 and 005, as design-014 records; not reopened by v015. |
| F-021 | 003, 004 | fixed | Closed in passes 004 and 005, as design-014 records; not reopened by v015. |
| F-022 | 003, 004 | fixed | Closed in passes 004 and 005, as design-014 records; not reopened by v015. |
| F-023 | 003, 004 | fixed | Closed in passes 004 and 005, as design-014 records; not reopened by v015. |
| F-024 | 003, 004 | fixed | Closed in passes 004 and 005, as design-014 records; not reopened by v015. |
| F-025 | 003, 004 | fixed | Closed in passes 004 and 005, as design-014 records; not reopened by v015. |
| F-026 | 003, 004 | fixed | Closed in passes 004 and 005, as design-014 records; not reopened by v015. |
| F-027 | 003, 004 | fixed | Closed in passes 004 and 005, as design-014 records; not reopened by v015. |
| F-028 | 003, 004 | fixed | Closed in passes 004 and 005, as design-014 records; not reopened by v015. |
| F-029 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-030 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-031 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-032 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-033 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-034 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-035 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-036 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-037 | 007 | fixed | Closed in pass 008, as design-014 records; not reopened by v015 (subjects retired by DEC-031 stay retired). |
| F-038 | 007 | fixed | Closed in pass 008, as design-014 records; not reopened by v015 (subjects retired by DEC-031 stay retired). |
| F-039 | 007 | fixed | Closed in pass 008, as design-014 records; not reopened by v015 (subjects retired by DEC-031 stay retired). |
| F-040 | 007 | fixed | Closed in pass 008, as design-014 records; not reopened by v015 (subjects retired by DEC-031 stay retired). |
| F-041 | 007 | fixed | Closed in pass 008, as design-014 records; not reopened by v015 (subjects retired by DEC-031 stay retired). |
| F-042 | 007 | fixed | Closed in pass 008, as design-014 records; not reopened by v015 (subjects retired by DEC-031 stay retired). |
| F-043 | 007 | fixed | Closed in pass 008, as design-014 records; not reopened by v015 (subjects retired by DEC-031 stay retired). |
| F-044 | 007 | fixed | Closed in pass 008, as design-014 records; not reopened by v015 (subjects retired by DEC-031 stay retired). |
| F-045 | 007 | fixed | Closed in pass 008, as design-014 records; not reopened by v015 (subjects retired by DEC-031 stay retired). |
| F-046 | 007 | fixed | Closed in pass 008, as design-014 records; not reopened by v015 (subjects retired by DEC-031 stay retired). |
| F-047 | 008 | fixed | Closed in pass 009, as design-014 records; not reopened by v015. |
| F-048 | 008 | fixed | Closed in pass 009, as design-014 records; not reopened by v015. |
| F-049 | 008 | fixed | Closed in pass 009, as design-014 records; not reopened by v015. |
| F-050 | 009 | withdrawn | As closed in design-010 to design-014; not reopened by v015. |
| F-051 | 009 | withdrawn | As closed in design-010 to design-014; not reopened by v015. |
| F-052 | 009 | withdrawn | As closed in design-010 to design-014; not reopened by v015. |
| F-053 | 010 | fixed | As closed in design-011 to design-014: launch time held in three places, the gate uses the earliest (ADR-014, ADR-021 (2)); both ADRs are byte-identical in v015. Not reopened. |
| F-054 | 010 | fixed | As closed in design-011 to design-014: *stand-in* only off production, *no key* acts like *stopped* (ADR-021 (4)); not reopened by v015. |
| F-055 | 010 | fixed | As closed in design-011 to design-014: money needed counts the day-0 purchase (ADR-017 (14), VER-214 (6), unchanged in v015); not reopened. |
| F-056 | 010 | fixed | As closed in design-011 to design-014; the dormant Q-169 setting stays retired under v026 (ADR-019); not reopened by v015. |
| F-057 | 010 | fixed | As closed in design-011 to design-014: platform commit first under the plan-row lock, lost "wanted" write repaired (ADR-020 (2)); not reopened by v015. |
| F-058 | 010 | fixed | As closed in design-011 to design-014: fixed part names per type and design (ADR-022 (2), VER-216 (5), unchanged in v015); not reopened. |
| F-059 | 010 | fixed | As closed in design-011 to design-014: first real sending time recorded once and shown (ADR-021 (8)); not reopened by v015. |
| F-060 | 010 | fixed | As closed in design-011 to design-014: Confirm waits up to 110 seconds after the press (ADR-020 (5)); not reopened by v015. |
| F-061 | 010 | fixed | As closed in design-011 to design-014: loop generations and 5-minute leases (ADR-020 (1)); not reopened by v015. |
| F-062 | 010 | fixed | As closed in design-011 to design-014; the guard stays retired, its job done by the build's pinned fixture lines (ADR-023 (6)); not reopened by v015. |
| F-063 | 011 | fixed | As closed in design-012 to design-014: release time on each ledger entry, released at every locked step and hourly, no visit moves it (ADR-007 (2), ADR-019 (3)), including the earlier-pause path; not reopened by v015. |
| F-064 | 011 | fixed | As closed in design-012 to design-014: refused picture admissions fail at once with their reason (ADR-020 (2), (3), ADR-019 (5)); not reopened by v015. |
| F-065 | 011 | fixed | As closed in design-012 to design-014: the late picture check uses the new-step-1 gate condition; the release sits on the entry (ADR-007 (2), ADR-019 (3), (4)); not reopened by v015. |
| F-066 | 011 | fixed | As closed in design-012 to design-014: a single gate provider replaceable only inside the test runner (ADR-021 (9), TB-9, VER-204); not reopened by v015. |
| F-067 | 011 | fixed | As closed in design-012 to design-014: the loop thread never makes or waits on a call (ADR-020 (1), VER-216 (2)); not reopened by v015. |
| F-068 | 011 | fixed | As closed in design-012 to design-014: whole seconds UTC, refusal by name, same-day corrected release (ADR-014, RISK-222, VER-217 (6)); not reopened by v015. |
| F-069 | 012 | fixed | As closed in design-013 and design-014: built as komy's Q-174 (v026) (ADR-007 (3a), ADR-012 (3b), (3c), ADR-019 (3); VER-220 (4) P and Q, unchanged in v015). Not reopened. |
| F-070 | 012 | fixed | As closed in design-013 and design-014: the about-24-to-about-95-plans range in 04 "Capacity" (b), ADR-019 (7), the abuse and failure rows, RISK-020 and DEC-041 Option C; RISK-226 and the touched ADRs are unchanged in v015. Not reopened. |
| F-071 | 013 | fixed | As closed in design-014: one scope everywhere (every plan whose Confirm was kept during a harm pause, this one or an earlier one, and whose step 2 has not been made, at the moment komy records the finding), in ADR-007 (3a), ADR-012 (3b), 04's flows, state diagram and failure table, 05's RISK-226 and rows, and VER-220 (4) farmer R. ADR-007 and ADR-012 are byte-identical in v015, and RISK-226 and VER-220 read word for word as in v014. The re-marking of an already-withdrawn plan stays an observation for the slicer. Not reopened. |
