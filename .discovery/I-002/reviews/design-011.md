# Review - design pass 011

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: design
Pass: 011
Reviewer-role: architecture-reviewer
Fresh-context: yes
Candidate: baselines/design/v011
Candidate-hash: sha256:b1ab638a922bb72684a09ad7c649d5f29167a75063846bec10b0eda522a9dd18
Inputs: .discovery/I-002/baselines/design/v011/ (MANIFEST.md; 04-system-design.md in full; 05-data-and-risk.md lines 225-236 and 300-719, plus a search for RISK-020, RISK-222, RISK-225, VER-213, VER-214, VER-216, VER-217 and VER-220; adr/ADR-014, ADR-017, ADR-019, ADR-020, ADR-021, ADR-022 and ADR-023 in full); the approved requirements bundle v022 (.discovery/I-002/baselines/requirements/v022/artifacts/02-requirements.md lines 2085-2232: FR-023 to NFR-007); .discovery/_toolkit/roles/architecture-reviewer.md; CLAUDE.md; .discovery/I-002/reviews/design-010.md in full. I followed design-010's layout and did not re-read the REVIEW.md template. The Candidate-hash is copied from the lead's dispatch. I had no shell to recompute it. The v011 MANIFEST.md names its parent as requirements v022 sha256:504faf23..., which matches the design header. Not read: 03-options.md, the other ADRs, the decision and evidence records, the rest of 05, requirements 00 and 01 and the rest of 02, design reviews 001 to 009, and the repository. Every "designer read at 1756d3c" statement, and the record of Q-164 to Q-169 in MANIFEST.md, is taken as written.
Verdict: CHANGES_REQUESTED
Residual-risks: none accepted by this review. RISK-016, RISK-017, RISK-020, RISK-203, RISK-216 and RISK-222 have new wording, and RISK-225 is new. The candidate accepts none of them.

## Summary for the lead

What v011 is: the rework of v010 after design-010, against the same approved requirements v022. All ten findings, F-053 to F-062, are resolved. I checked each one in the ADRs and the VER items, not only in the resolution table.

What v011 does well:
- **F-053 (launch time).** The launch time is now held in three places: the platform database, the no-backup planner database and the status record. The gate always uses the earliest, and production never writes a new launch time while any copy exists. The one remaining path is named in RISK-222 and tested in VER-217 (6).
- **F-054 (cleared key).** The gate is split. *Stand-in* exists only off production, and in production the stand-in switch is refused at startup. *No key* behaves like *stopped*.
- **F-055 (money needed).** It now counts the day-0 purchase of birds or chicks. VER-214 (6) (d) fails the build if the purchase is dropped.
- **F-057 to F-062 (low findings).** Each is fixed as asked: order across the two databases, part-name lists, first real sending time, the Confirm wait for pictures, loop generations and call leases, and the dormant-entry guard.

**How the design handles Q-169: sound.** komy answered F-056 with Q-169 (free unconfirmed picture money after 7 days). That conflicts with approved v022. The design builds the v022 rule now and keeps Q-169 as a money setting fixed at "never" until a requirements reopen is approved. Why I judge this sound:
- It makes no human decision inside the design.
- It names the exact v022 items that would change: BR-011, FR-025 with its pause message and its oracle, NFR-007, VER-037, RISK-020, the "Picture budget reached" edge case, and possibly FR-023.
- It sends two readings to komy rather than settling them: whether the 7 days count through a harm pause, and when room is judged.
- It uses the same startup guard as Q-165 (a), with a startup test (VER-220 (2)).
- It names the longer pause under v022 as RISK-225, for komy to accept or to shrink through the reopen.

Two notes on this approach:
- The guard is a record check. Startup can only see that an approval *names* a requirements version; it cannot see that the version contains the reopen. That is acceptable here, because the same discipline already guards table and wording approvals.
- Building the dormant path costs build and test effort for a rule that is not yet approved, and the reopen may come out differently. I suggest the slicer keeps it separable, or places it after the reopen. That is the slicer's and the lead's call, not a defect.

**One medium problem, so CHANGES_REQUESTED.**
- **F-063: the full-pot pause is not limited to "about a month".** Under v022 a set-aside lasts until 30 days after the plan's *last visit*, and "Open my plan" is a counted visit with no daily limit. So a script that filled the pot (5 days at 60 a day) can keep all new plans paused for as long as it likes, at the cost of one POST per plan per month. That includes text plans. RISK-225 and the abuse table say "up to about a month", so komy would be accepting a wrong bound. Q-169 counts from the plan's start, so it would close this hole. That matters for the reopen, but until then the risk must be stated truly.

**Five low items:**
- F-064: no stated outcome when the gate refuses a picture admission, so a farmer can wait 110 seconds and then see "being made" instead of the fixed line.
- F-065: the dormant Q-169 path asks for *allowed*, so VER-220 (3) cannot pass on a test copy. It also misses the remake-due state.
- F-066: no stated way to test the production gate states with the stand-in.
- F-067: the 2-minute heartbeat is shorter than the 150-second picture call.
- F-068: the launch-time mismatch refusal has no stated precision and no recovery step.

**Items for the lead, not design defects:**
- Before design approval, komy as risk-owner must accept the reworded risks and RISK-225, with RISK-225's wording corrected per F-063.
- F-063 is new input for the Q-169 reopen (and for joining it with Q-168). Under v022 the pause has no bound against a script; under Q-169 it is bounded by 7 days from the start.
- FR-025's farmer message "until the next month" is untrue under v022 too. The design flags this correctly as a requirements point.
- This review accepts no risk and approves nothing.

## Findings

### F-063 - [medium] Revisits keep unconfirmed set-asides alive, so a script can pause all new plans with no time limit; RISK-225 and the abuse table say "up to about a month"
- Where:
  - 04 "Money rules", the full-pot pause paragraph ("up to about a month, crossing the month change").
  - 04 "Capacity", Picture pot.
  - ADR-019 Decision ("about 30 days after their last visits ... the pause can last about a month").
  - 05 "Abuse cases", first row ("pauses all new plans until those plans expire about 30 days after their last visit, so up to about a month").
  - 05 failure-mode row "Picture pot full of set-asides".
  - 05 RISK-020 row; RISK-225 title and Statement.
  - v022 FR-004 and 04 flow 3: "Open my plan" moves the last visit.
- Problem:
  - Under v022, a picture set-aside of an unconfirmed plan is released only when the plan is deleted, 30 days after its **last visit**.
  - "Open my plan" is a counted visit. Flow 3 and the daily limits (FR-018: new step 1 starts, 60 overall and 5 per address) put no limit on presses to open existing plans.
  - So a script that fills the pot in about 5 days at the overall limit can then press "Open my plan" on each of its roughly 300 plans once every 29 days. Those set-asides never expire, and the pot stays full. All new plans, text included, stay paused for as long as the script runs.
  - komy's only lever is a budget raise by release, and the script can refill the extra room at KES 1,200 a day.
  - The same effect, more slowly, comes from real farmers who come back to unconfirmed plans.
  - The design's stated bound ("up to about a month") holds only if no one revisits. komy's page signal would show the oldest release date moving forward, but nothing names this case or gives a response to it.
  - The same mechanism lets misuse accumulate more than 1,800 Claude set-asides over time. RISK-006 already covers the Claude cap; the picture pot is the cheaper target.
- Why it matters: RISK-225 is the risk komy is asked to accept in place of v022's "rest of the month". Accepting "up to about a month" when the real exposure is an open-ended, cheap stop of the whole planner is accepting the wrong risk. It also changes the cost-benefit of the Q-169 reopen: Q-169 counts from the plan's start, which bounds this attack at about 7 days.
- Requested change:
  - State in RISK-225, the abuse row, the failure-mode row, "Money rules", "Capacity" and ADR-019 that revisits extend the pause, and that under v022 a script can hold it with no time limit.
  - Give komy's page a signal for this pattern. For example, count the open unconfirmed set-asides whose plans were revisited without confirming, or alert when the oldest-release date has moved later for N days in a row.
  - Name komy's response in the runbook. Any change to the release rule itself (for example, counting from the start) is the Q-169 reopen, not the design's choice.
  - Tell the lead, as input to that reopen, that Q-169's 7 days from the start closes this.

### F-064 - [low] No stated outcome when the gate or the harm pause refuses a picture admission, so a Confirm can wait 110 seconds and show "being made" instead of the fixed line
- Where: ADR-020 (2), (3), (5); 04 flow 4, flow 11; ADR-021 (4); 04 "Money rules" (only the pot's no-fit case says "counts as a failed picture"); FR-023 ("the stop handled like a failed picture").
- Problem:
  - Pictures are marked wanted at a step 2 admission unless the plan is marked "no pictures". A plan started *before* a stop, a key clearing or the deadline holds a set-aside and is not marked "no pictures", so its pictures become wanted.
  - The loop then checks the gate and the harm pause under the month-row lock. Neither ADR-020 (3) nor flow 11 says what happens when that check refuses: is the picture marked failed, or left wanted?
  - If it is left wanted:
    - the loop re-takes it every 3 seconds;
    - the Confirm request waits the full 110 seconds, because a picture is still wanted;
    - the farmer then sees "being made" and a "Show pictures" button, where ADR-021 (4) and FR-023 promise the fixed "use the measured drawing" line.
  - The same happens if a harm pause is recorded during a Confirm wait.
- Why it matters: A slow, misleading page in exactly the states where pictures are known not to come. It also adds a pointless loop cycle and a held web slot (RISK-203).
- Requested change: State that a picture admission refused by the gate (any state other than *allowed* or *stand-in*) or by the harm pause marks the picture failed with its reason, so it is retried at a counted visit only once the gate allows (FR-023). Or state that such pictures are not marked wanted at the step 2 admission. Add a VER-217 (3) or (8) case: a plan started before the stop confirms after it, and its Confirm page arrives without waiting, showing the fixed line.

### F-065 - [low] The dormant Q-169 path requires *allowed*, so it cannot run on a test copy, and its 7-day release misses the remake-due states
- Where: ADR-019 Decision (Q-169 paragraph: "if the gate says *allowed* and ... fits"); 04 "Money rules", Q-169 paragraph; VER-220 (3); ADR-021 (4) (off production the gate is always *stand-in*); 04 state diagram (`remake_due`, `writing_remake`).
- Problem:
  - For a new step 1, the set-aside is taken when the gate says *allowed* or *stand-in*. For the Q-169 re-set-aside at a late Confirm, only *allowed* is named.
  - On every test copy the gate is *stand-in*, so a plan confirming on day 8 would always be marked "no pictures". VER-220 (3) ("a plan confirming on day 8 with room gets a new KES 20 set-aside and its pictures") then cannot pass on its stated test copy.
  - The sweep releases set-asides of plans "still in step 1 (or held step 1)". A held step 1 whose versions changed at a resume moves to `remake_due` and `writing_remake`, which are unconfirmed states not named. Their set-asides would never be released under Q-169.
- Why it matters: The dormant path is built and tested now so that the reopen becomes a settings change. If its build test cannot pass, or it leaves a hole, that defeats the point.
- Requested change: Use the same gate condition as a new step 1 (*allowed* in production, *stand-in* off it) for the late re-set-aside. Name every unconfirmed state in the 7-day release (any state before `confirming`, remakes included).

### F-066 - [low] The production gate states cannot be reached on a test copy with the stand-in, but the requirement oracles and VER-217 test them there
- Where:
  - ADR-021 (4) ("Off production ... only *stand-in*, always").
  - ADR-014 (startup refuses the stand-in switch in production).
  - VER-217 Method ("production-like settings, a picture stand-in") against VER-217 (8) ("production settings with the stand-in switch on are refused at startup").
  - v022 FR-023 and FR-025 acceptance oracles ("On a test copy with a picture stand-in ... while a made-up picture stop is set"); VER-037, VER-035.
- Problem:
  - After the F-054 split, *not yet allowed*, *allowed*, *stopped* and *no key* exist only on a production copy. A production copy refuses the stand-in.
  - The design does not say how a test makes the gate give *stopped* or *allowed* while requests go to the stand-in. VER-217's own environment line conflicts with its case (8).
  - VER-215 (2) shows the pattern the design already uses elsewhere: a test-only override.
- Why it matters: The builder has to invent a seam. If it is placed wrongly (for example, a setting that a real copy could carry), it reopens F-054's hole. If it is left out, the approved oracles cannot be run as written.
- Requested change: State the test seam. For example, a build-test-only override of "is production" and of the connector, which cannot be set by any environment setting and is absent from the production image or refused at startup. Say which VER items use it (VER-035, VER-037, VER-217, VER-220).

### F-067 - [low] The 2-minute heartbeat limit is shorter than the 150-second picture call, so a normal slow call can trigger a replacement loop generation
- Where: ADR-020 (1) (heartbeat, "no heartbeat for 2 minutes" starts a replacement generation; the hung loop exits if it wakes); ADR-020 (3) (150-second call limit); 04 flow 11; VER-216 (2).
- Problem:
  - Nothing says the heartbeat keeps being written while calls are in flight. If the loop thread makes or waits on the calls itself (thread mechanics are delegated), a legitimate call of 120 to 150 seconds looks like a hang.
  - A new generation then starts. When the old generation's call returns at around 150 seconds, the attempt has not yet been stopped (that happens at 5 minutes). The design does not say whether the old loop stores and settles that good picture, or exits and leaves it to expire as failed, paid at most-cost.
- Why it matters: Spurious replacements, and pictures paid for but thrown away, under exactly the slow-provider conditions RISK-216 names.
- Requested change: Either require the heartbeat to be written independently of call duration, or set the hang limit above the call limit plus a margin (for example 3 minutes). State that a superseded generation still stores and settles a call that returns before its attempt is stopped, because the "attempt still current" check already guards against storing twice.

### F-068 - [low] The launch-time mismatch refusal has no stated precision and no recovery step
- Where: ADR-014 ("Startup refuses to turn the switch on when the status record holds a launch time and a database holds a different one"); ADR-021 (1), (2); 04 "Rollout" (launch-time release); "Operational ownership" (komy copies the launch time from his page).
- Problem:
  - The launch time reaches the status record through a person: komy reads it from his page and a release carries it.
  - The design does not state at what precision the value is copied and compared. A record holding minutes against a database holding microseconds is "different", and the planner would close at the very release meant to protect it.
  - Nor does it state the recovery when the refusal fires: a corrected release, or a console fix.
  - Mistyped values are already handled. An earlier value moves the stop earlier (RISK-222, "stop early"); a later value fails closed.
- Why it matters: A likely mistake in the first week after launch closes the planner, and the runbook has no step for it (RISK-213).
- Requested change: Fix the stored and compared precision (for example, whole seconds UTC, shown that way on komy's page). Add the recovery to "Rollback" or the runbook list, and a VER-217 (6) case for a precision-only difference.

## Closure of earlier findings
> One row per finding from every earlier pass. Closure is exactly one of fixed,
> withdrawn, disputed (the note answers the author's reason) or accepted-risk
> (the note cites the RISK-NNN a human accepted with pex.sh risk accept).

| Finding | Pass | Closure | Note |
| --- | --- | --- | --- |
| F-001 to F-014 | 001 | fixed | Closed in pass 002; restated as in design-010's closure table, not reopened by v011. |
| F-015 to F-018 | 002 | withdrawn | Superseded by F-023 to F-026, which are fixed. |
| F-019 to F-028 | 003, 004 | fixed | Closed in passes 004 and 005; not reopened by v011. |
| F-029 to F-036 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-037 to F-046 | 007 | fixed | Closed in pass 008; not reopened by v011 (subjects retired by DEC-031 stay retired). |
| F-047 to F-049 | 008 | fixed | Closed in pass 009; not reopened by v011. |
| F-050 to F-052 | 009 | withdrawn | As closed in design-010; not reopened by v011. |
| F-053 | 010 | fixed | ADR-014 and ADR-021 (2): the launch time is held in three places and the gate uses the earliest; no new write while any copy exists; startup refuses a mismatch; the remaining path is named in RISK-222; VER-217 (6), (7). Precision and recovery of the mismatch refusal are raised separately as F-068. |
| F-054 | 010 | fixed | ADR-021 (4): *stand-in* only off production; *no key* acts like *stopped*; startup refuses the stand-in in production; ADR-019, flow 12, Rollback, the ownership row, VER-213 (2) and VER-217 (8) agree. |
| F-055 | 010 | fixed | ADR-017 (14) counts setup, the day-0 purchase and daily running costs up to and including first sales, with no income netted and restocks excluded; VER-214 (6) (a) to (d) pins it with explicit values and a negative case. |
| F-056 | 010 | fixed | The real duration and its cause are stated in "Money rules", "Capacity", ADR-019, the 05 rows and RISK-225; komy's page shows the open set-asides and the oldest release date; the FR-025 message conflict is flagged; Q-169 is kept dormant pending its reopen. The open-ended extension by revisits is a new defect, F-063. |
| F-057 | 010 | fixed | ADR-020 (2), flow 4 and the consistency model fix the order (platform commit first, under the plan-row lock); a lost "wanted" write is repaired by the minute check and counted visits; VER-216 (6). |
| F-058 | 010 | fixed | ADR-022 (2): part names are fixed per type and standard design; picture 1 shows only common places; requests are byte-identical across other answers; VER-216 (5). |
| F-059 | 010 | fixed | ADR-021 (8): the first real sending time is recorded once, copied into the record and shown with the record's fingerprint on komy's page; VER-217 (9). |
| F-060 | 010 | fixed | ADR-020 (5), (6): the Confirm request waits up to 110 seconds after the press, keeping its slot, and moves the clock once; NFR-002 is measured as pages sent with all pictures; VER-216 (7), VER-202. The gate-refusal case that makes the wait run full is F-064. |
| F-061 | 010 | fixed | ADR-020 (1): loop generations replace a hung loop; leases expire after 5 minutes and are freed on worker start; the failure rows are corrected; VER-216 (2). The heartbeat-versus-call-time interaction is F-067. |
| F-062 | 010 | fixed | ADR-023 (6) and ADR-014: marked entries and settings are refused at startup unless their approval names the reopened requirements version; VER-214 (2) branch marked dormant; DEC-039 shown as decided and listed in the header. |
