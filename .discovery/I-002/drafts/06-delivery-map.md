# Delivery map

> Author: delivery slicer. Slices are vertical: each delivers an actor outcome
> or tests a critical assumption end to end, and carries its own data,
> security, observability, migration, rollout, and verification work. Task
> detail exists only for the Now slice, and only in the execution handoff.
> The number of `Horizon: now` slices may not exceed the project WIP limit.
> The product owner orders slices; the delivery representative confirms
> feasibility. This team does not dictate estimates.
>
> Candidate v022 (2027-01-02), from delivery v021 (approved by komy
> 2026-12-30T08:00:50Z as product owner and delivery representative,
> sha256:f0115c12f5a8afb209e791c79110500ae1a2fc7842c4f91fb3c8a50f49fad3cb),
> against the same approved requirements v041
> (sha256:4119337e62644ed68bbf6437a966c22ec7a245d32afb5422f15408232780dafe)
> and approved design v040
> (sha256:420cef7607e03aeb587cc4a80e5f46e9f4fee25e90a01def48d186c4c182d63a).
> Delivery v021 and handoff v055 were invalidated only because SLICE-014
> is finished (MANIFEST.md Gate 5 reopen of 2027-01-02T01:06:14Z, receipt
> user-turn:2027-01-02/Plan next stage, reopened by the lead under komy's
> standing approval of 2026-12-21): TASK-061 to TASK-068 merged as pull
> requests 74 to 81, main ec2f71a34e60d6b53f329cad3441b1d515cdcd55; no
> hosted sitting (Q-230 (b)), so the hosted test copy still runs c95909a.
> komy chose to plan the next stage. Q-228 (a) and Q-231 (a) are answered
> (MANIFEST.md). This is the smallest change that carries that; what
> changes from v021, and nothing else:
> 1. **SLICE-014 done.** Recorded under "Done" with its evidence; its
>    record reads `Horizon: later` with a `Done: yes` line. Its open items
>    from `docs/handover-2027-01-01-slice014.md` "Carried to the next
>    planning step" are placed under "SLICE-014 carry-overs".
> 2. **SLICE-015 is the one Now slice** (WIP limit 1). Its outcome and
>    order are v021's, Q-228 (a)'s work first. On question 6 (a) it takes
>    one small fixes task first, as SLICE-014 did on Q-227 (a), for the
>    SLICE-014 leftovers that can make a later run fail for reasons that
>    are not the code's or touch the paths SLICE-015 builds on; so its
>    links add ADR-012 and ADR-018 (kept test lines change only with the
>    sponsor's allowance, VER-219), and their Not-applicable lines go.
>    Its tasks are outlined by id only (see "Now").
> 3. **Next is empty; SLICE-016 stays Later.** Nothing in requirements
>    v041 or design v040 forces another order. Q-231 (a) is answered: the
>    designer adds the further VER-221 launch-inspection trigger before
>    SLICE-016's packet, so question 5 is closed and SLICE-016 carries the
>    answer (outcome level only).
> 4. **Repository.** Main moved from c95909a to ec2f71a by the eight
>    merges of handoff v055's own tasks; packet-only drift, no path
>    SLICE-015 builds on changed in a way that touches an approved outcome,
>    constraint or interface (see "Repository").
>
> Candidate v021, revised 2026-12-30, against approved requirements v041
> (unchanged) and approved design v040
> (sha256:420cef7607e03aeb587cc4a80e5f46e9f4fee25e90a01def48d186c4c182d63a,
> approved by komy 2026-12-30 as architect, risk-owner and data-owner;
> RISK-229 and RISK-230 accepted). Design v037 was invalidated by komy's
> answer to Q-228 (MANIFEST.md Gate 4 reopen of 2026-12-30T00:04:45Z,
> receipt user-turn:2026-12-30/Build them in now); v040 changes only
> ADR-014 (three production refusals), the new ADR-025 (the alert mail
> time limit, request-path alerts whole or nothing, the per-worker
> 15-minute hold) and the parts of 04 and 05 that carry them; every other
> ADR, flow and the "Rollback" section are byte-identical to v037. komy's
> answers Q-227 to Q-230 (MANIFEST.md, 2026-12-30) are carried. What
> changes from the 2026-12-29 candidate below, and nothing else:
> 1. **Q-227 (a), Q-230 (b): SLICE-014 holds the small fixes task and no
>    hosted sitting.** The task's items are fixed (see "SLICE-013
>    carry-overs"); the hosted test copy stays on c95909a.
> 2. **Q-228 (a): ADR-014's three new refusals and ADR-025 are built in
>    SLICE-015 (Next), as its first building work, before its VER-039
>    run.** Why SLICE-015 and not SLICE-014 (Now): the refusals are
>    startup checks, SLICE-015's own outcome and its VER-204; the mail
>    limit and the hold protect farmers' requests on production, which
>    stays switched off until SLICE-016, so nothing a farmer meets waits
>    for them; SLICE-014's harm pause adds no alert sent inside a
>    farmer's request, so ADR-025 (2)'s list of three is complete without
>    it; and keeping the one `config/settings/base.py` line (which also
>    changes I-001's mail, with the sponsor's allowance) out of SLICE-014
>    keeps that packet free of shared-file edits. Built before the
>    VER-039 run, the limit is in place on the launch release that run
>    measures. SLICE-015's links add FR-012, FR-018, NFR-002, ADR-013,
>    ADR-015, ADR-025, RISK-203, RISK-204, RISK-205, RISK-207, RISK-229
>    and RISK-230; its Not-applicable lines for ADR-013, ADR-015,
>    RISK-203, RISK-205 and RISK-207 are removed, since
>    `config/settings/base.py` is now edited, and it records RISK-006,
>    RISK-216, ADR-007, ADR-019 and ADR-020 not applicable with reasons.
> 3. **SLICE-016's guided key, model and mail-limit checks are now
>    covered by SLICE-015** (VER-204, VER-221), except VER-221's launch
>    inspection of production's mail sender (`NAKURU_EMAIL_BACKEND`,
>    sender name and `EMAIL_TIMEOUT`) and its web worker count and
>    `GUNICORN_CMD_ARGS` thread and timeout values, and VER-203's
>    production front-door re-check, which stay in SLICE-016. SLICE-016
>    links ADR-025, RISK-203, RISK-229 and RISK-230.
> 4. **Q-229 (a): no runbook line changes.** The lead gives the exact
>    restore lines when asked, as the runbook says.
> 5. **The designer's three points are placed** under "SLICE-013
>    carry-overs": no deploy file sets `GUNICORN_CMD_ARGS`; no
>    `EMAIL_HOST` in `config/settings` at c95909a; design-039 observation
>    1 (a later environment change should trigger the launch inspection
>    again), which is new question 5.
> 6. **"ADR-006 retry"**: its likely source is found and recorded (see
>    "SLICE-013 carry-overs"); no slice changes ADR-006.
> 7. Every slice record links ADR-025, RISK-229 and RISK-230 or records
>    them not applicable with a reason.
>
> Candidate v021 (2026-12-29), from delivery v020 (approved by komy
> 2026-12-27T19:25:26Z as product owner and delivery representative under
> komy's standing approval of 2026-12-21,
> sha256:fb3d376722c2f1f7381aa0050d92d5fe9edc2c6ff016de37435d83fd6ca1e930),
> against the same approved requirements v041 and approved design v037
> (see "Inputs (v021)"). Delivery v020 and handoff v054 were invalidated
> only because SLICE-013 is finished (MANIFEST.md Gate 5 reopen of
> 2026-12-29T18:52:29Z, receipt user-turn:2026-12-29/Plan next stage):
> TASK-056 to TASK-059 merged as pull requests 70 to 73, main
> c95909a534d5fa3d8cbb4cff21cab62c41db4977; TASK-060, komy's own short
> hosted sitting (Q-226), ran on 2026-12-29 and passed its tester; the
> hosted test copy runs c95909a with the planner on, its trusted
> front-door setting (`NAKURU_PLANNER_FRONT_DOOR`) set and both stand-ins
> on. komy chose to plan the next stage. This is the smallest change that
> carries that; what changes from v020, and nothing else:
> 1. **SLICE-013 done.** Recorded under "Done" with its evidence; its
>    record reads `Horizon: later` with a `Done: yes` line. Its open items
>    from `docs/handover-2026-12-29-slice013.md` and the task records
>    T-086 to T-090 are placed under "SLICE-013 carry-overs".
> 2. **SLICE-014 (the harm pause) is the one Now slice** (WIP limit 1).
>    Its outcome and order are v020's. It takes three carried items: the
>    way to set the day's overall count to 60 after a restore (design v037
>    "Rollback" step (4), which SLICE-013's packet could not build), the
>    test of the turn-away order at the limit of 60 (T-086 review finding
>    2), and, on komy's answer to question 1, one small task fixing the
>    weaknesses SLICE-013 left in its alerts and tests. So its links add
>    ADR-013 (it touches the overall count and the turn-away order) and,
>    with that small task, FR-012 and RISK-205.
> 3. **Next and Later unchanged.** SLICE-015 stays Next and SLICE-016
>    Later; nothing in requirements v041 or design v037 forces another
>    order (SLICE-014's dependencies, SLICE-010 to SLICE-012, are met, and
>    SLICE-015 depends on SLICE-014). SLICE-016 carries four launch checks
>    left from SLICE-013 (see "SLICE-013 carry-overs").
> 4. **Repository.** Main moved from 973f784 to c95909a by the four merges
>    of handoff v054's own tasks (packet-only drift; see "Repository").
>
> Candidate v020 (2026-12-27), from delivery v019 (approved by komy
> 2026-12-25T06:08:20Z as product owner and delivery representative under
> komy's standing approval of 2026-12-21,
> sha256:2536364e24c7705e9ceef9ea2e0dae9e6a8262592f433f9f1c5e1df3a54a95cc),
> against the same approved requirements v041 and approved design v037
> (see "Inputs (v020)"). Delivery v019 and handoff v053 were invalidated
> only because SLICE-012 is finished (MANIFEST.md Gate 5 reopen of
> 2026-12-27T19:19:54Z, receipt user-turn:2026-12-27/Plan SLICE-013):
> TASK-055 merged as pull request 69, main
> 973f7843eff082a80e30431ab41e93c6dcf072bf; sitting B ran 2026-12-26 to
> 2026-12-27 and TASK-032 (T-083) and TASK-054 (T-084) passed their
> testers; the hosted test copy runs 973f784 with the planner on, the
> picture stand-in on and no AI sending. komy chose to plan SLICE-013
> next. This is the smallest change that carries that; what changes from
> v019, and nothing else:
> 1. **SLICE-012 done.** Recorded under "Done" with its evidence; its
>    record reads `Horizon: later` with a `Done: yes` line. Its open limits
>    from sitting B and the building records are placed under "SLICE-012
>    carry-overs".
> 2. **SLICE-013 is the one Now slice** (WIP limit 1). Its outcome, links
>    and order are v019's; its record names the design's own parts it
>    already implied (ADR-013's missing-forwarded-address alert, the
>    Alerts list), takes two carried notes (the late Confirm under a
>    closed gate, the TASK-027 flake) and states that its hosted VER-203
>    part needs a guided step whose placement is komy's (see "Questions
>    for komy").
> 3. **Next and Later unchanged.** SLICE-014 and SLICE-015 stay Next in
>    that order and SLICE-016 Later; nothing in requirements v041 or
>    design v037 forces another order (their dependencies, SLICE-010 to
>    SLICE-012, are met).
> 4. **Repository.** Main moved from 139123d to 973f784 by one merge,
>    TASK-055's own (packet-only drift; see "Repository").
>
> Candidate v019 (2026-12-25), from delivery v018 (approved by komy
> 2026-12-21T17:24:36Z as product owner and delivery representative,
> sha256:ab68cd1bf91dba799277e5462a53925b5471f6b1e93a373ef7f60b393f173e54),
> against the same approved requirements v041 and approved design v037
> (see "Inputs (v019)"). Delivery v018 and handoff v051 were invalidated
> by the change-control return from execution T-084 (TASK-054; MANIFEST.md
> reject of 2026-12-25T05:43:02Z and Gate 4 reopen of 05:43:16Z): while
> the web process is stopped (every deploy and restart, and TASK-054's
> AC4 restarts), the Caddy front door writes one error line per request
> it cannot pass on, holding the full address (plan-link token, picture
> key) and the visitor's address, so TASK-054 AC2 and VER-201 could not
> pass. komy chose to fix it before sitting B. Nothing of sitting B has
> run: the hosted test copy still runs 4aedfda. This is the smallest
> change that carries design v037; what changes from v018, and nothing
> else:
> 1. **One new building task in SLICE-012, TASK-055 (the front-door log
>    change).** It changes `deploy/server/Caddyfile` exactly as design
>    v037 "Order of edits to shared files" and ADR-005 "Front door" state
>    (three added lines in the global options block, directly after the
>    `{$CADDY_GLOBAL}` line, with at most one added comment line above
>    them: `log default {`, `exclude http.log.error http.handlers`, `}`),
>    and one line of I-001's test `tests/test_log_limits_deploy.py`, the
>    Caddyfile digest in `BASE_SHA256`, to the changed file's digest.
>    komy allowed exactly these two changes as sponsor (Q-224, answered
>    2026-12-25, "Allow both (Recommended)"); anything else in `deploy/`
>    or in that test still stops and asks. It is proven on a local copy
>    with the web process stopped (VER-201's front-door method, design
>    v037).
> 2. **Order inside the slice.** TASK-055 comes before TASK-032 and
>    TASK-054: it merges to main after its own review, tester and CI, and
>    reaches the hosted test copy in sitting B by TASK-032's one deploy of
>    the final head, before TASK-054's checks. TASK-054's log search then
>    expects 0 matches, the stopped-web requests included, and sitting B
>    records the Caddy version actually running on the copy (the image tag
>    `caddy:2` is not pinned).
> 3. **SLICE-012's links add BR-005** (logs never keep the link), which
>    the front-door change serves directly; ADR-005, RISK-201, NFR-004,
>    CON-001 and RISK-207 were already SLICE-012's. Its Includes,
>    Packet-watch and Dependencies name the change; "Dependencies and
>    decoupling" gains one row.
> 4. **Done recorded.** TASK-047 (SPIKE-012, sitting A, 2026-12-21, no
>    repository change) and TASK-048 to TASK-053 (pull requests 63 to 68,
>    main 139123d16b7a89650120e90c98e5e99a7d9d861d) are done; SLICE-012's
>    remaining tasks are TASK-055, TASK-032 and TASK-054 (see "Now",
>    "Repository").
> No slice, horizon or order changes: SLICE-012 stays the one Now slice
> with TASK-032 in its one hosted sitting; SLICE-013 to SLICE-015 follow
> in that order; SLICE-016 is Later.
>
> Candidate v018 (2026-12-21), from delivery v017 (approved by komy
> 2026-12-21T03:17:34Z as product owner and 03:17:37Z as delivery
> representative under komy's standing approval of 2026-12-21,
> sha256:dc5a7dc338e06d560a81214500832ffa9b966fe880a26b5996f6e938e067abc9),
> against approved requirements v041 and approved design v036 (see
> "Inputs (v018)"). Delivery v017 and handoff v048 were invalidated by the
> change-control return from execution T-076 (MANIFEST.md reopens of
> 2026-12-21T16:14:28Z at Gate 3, 16:31:36Z at Gate 2 and 17:00:35Z at
> Gate 4): before SPIKE-012 (TASK-047) made any paid request, the lead
> found OpenAI switches gpt-image-2 off on 2027-02-10, and komy chose to
> pick the newer model first (receipt user-turn:2026-12-21/Pick newer
> model first). TASK-047's run kit is prepared (offline proof 30 of 30)
> and not run; no money was spent. This is the smallest change that
> carries v041 and v036; what changes from v017, and nothing else:
> 1. **The picture model (DEC-046 Option A, superseding DEC-035's model
>    choice only).** SLICE-012's pictures come from the
>    gpt-image-2.6-flare alias, not pinned, with `complexity` medium on
>    every request (Q-214), no `user` or `safety_identifier` field; the
>    answer's `model` and `usage` are recorded with every picture, settle
>    takes the real cost from `usage`, and komy is alerted when the
>    returned version changes, a picture costs more than the most-cost,
>    or `usage` is missing (ADR-022 (1) to (4), RISK-228). The company
>    (OpenAI), endpoint, quality, size, `n` and Ruling B are unchanged.
> 2. **SPIKE-012 (sitting A) on flare,** with one
>    gpt-image-2.6-sunburst comparison picture beside the first flare
>    picture, reported to komy separately and never counted in flare's
>    measures (Q-215; about USD 0.05, inside the USD 3 limit and the USD
>    2.60 stop). It also measures image output tokens and cost by
>    `usage` against the about 1,650-token line (RISK-217), records the
>    returned `model` as the measured version, and records whether failed
>    or refused requests are billed (FR-025's assumption). The prepared
>    T-076 kit is reused, brought to these points at Gate 6.
> 3. **komy's new money step after SPIKE-012 (Q-219, Q-220).** komy
>    confirms the picture hold (SPIKE-012's highest measured flare cost
>    plus 10 per cent, in KES) and, with it, the KES 20 per-plan limit
>    again, raised if needed so 3 holds always fit. Until then test copies
>    use the design's USD 0.043 (KES 6) placeholder; the release that
>    makes the first real sending carries komy's confirmed values.
> 4. **The picture-money rules of v041 and v036 "Money rules"** (Q-216
>    (A), Q-217 (A), Q-222, generalising Q-218 and Q-221): the hold is a
>    fixed KES amount, 3 holds at most the limit, checked by the re-sizing
>    step; a cost above the hold comes from the plan's rest, then free
>    room, and only what neither covers passes the KES 10,000 budget,
>    recorded and alerted; while the month is over its budget no picture
>    starts and confirmed farmers see step 2 at once with the drawing and
>    the "could not be made now" line, their pictures made automatically
>    once room returns or the month changes; whenever the rest cannot
>    cover a hold it goes back to the month and the picture is retried
>    from free room at counted visits; a billed failure is settled like any
>    picture. These are SLICE-012's picture pot, worker and verification
>    (VER-037 as in v041, VER-216 (8) and (9)), not a new slice.
> 5. **Links:** SLICE-012 adds RISK-228 (new in design v036, accepted by
>    komy as risk-owner); SLICE-009 and SLICE-010 record it not
>    applicable. No other link changes: FR-023, FR-025, NFR-007, VER-037,
>    VER-216, BR-011, RISK-020, RISK-217, ADR-019, ADR-020 and ADR-022
>    were already SLICE-012's.
> 6. **Which SLICE-012 tasks the change reaches** (for Gate 6, named only;
>    see "Now"): TASK-047, TASK-049, TASK-050, TASK-051 and TASK-053, and
>    TASK-052 only where its fixed "could not be made now" line and its
>    counted-visit retry meet the "over budget" reason and the free-room
>    retry. TASK-048, TASK-054 and TASK-032 change only their baseline
>    references.
> No slice, horizon or order changes: SLICE-012 stays Now with TASK-032
> folded into its one hosted sitting, as in v017; SLICE-013 to SLICE-015
> follow in that order; SLICE-016 is Later. Main is still e9ba68d.
>
> Candidate v017 (2026-12-21), from delivery v016 (approved by komy
> 2026-12-18T13:55:49Z as product owner and 13:56:07Z as delivery
> representative, sha256:8ffd53ae4f2dfaf0abd9ce3b205fc793cfd76a269f23bf32afd7d3d049ae7c33)
> against the same approved requirements v035 and design v031. The lead
> reopened Gate 5 on 2026-12-21 under komy's standing approval of that day
> (MANIFEST.md reopen of 2026-12-21T03:01:51Z, which invalidated delivery
> v016 and handoff v046; receipt user-turn:2026-12-21/Yes, standing
> approval; `docs/standing-approval-2026-12-21-to-launch.md`). The facts
> it records: SLICE-017 is finished (TASK-041 to TASK-046 merged as pull
> requests 57 to 62, the last 395f40d on 2026-12-21); SLICE-011 is
> finished (TASK-040 merged as pull request 52, main
> e9ba68db22d30f3dc37f810c0cd66e1b08e8ebfc, 2026-12-21); komy cancelled
> I-001's 8-day test (I-001 Q-095) and answered Q-175 again: code joins
> main as each task passes its review, its tester and CI, with no I-001
> day-8 wait (MANIFEST.md "Questions", receipt user-turn:2026-12-21/Accept,
> cancel it). komy wants the fastest honest route to launch with as few
> separate sittings as possible. What changes from v016, and nothing else:
> 1. **SLICE-011 and SLICE-017 are done** (see "Done"). Both records read
>    `Horizon: later` with a `Done: yes` line; their links are unchanged.
> 2. **No I-001 day-8 dependency is left.** TASK-040's (met: merged),
>    TASK-032's (removed: it now waits only for SLICE-012's building work,
>    see 4), and the "within whatever I-001 window is then open" condition
>    on SLICE-012's hosted parts and on later slices' hosted steps are gone.
>    Nothing in this map waits for I-001.
> 3. **SLICE-012 (AI pictures) is the Now slice**, order 12 as before. Its
>    one building precondition, SLICE-011's money lock on main, is met.
> 4. **TASK-032 is folded into SLICE-012's one hosted sitting.** SLICE-012
>    already needs a guided sitting on the hosted test copy (SPIKE-005's log
>    inventory with picture addresses, VER-038, VER-213's picture part).
>    That one sitting, at the end of SLICE-012, puts main as it then stands
>    (SLICE-010, SLICE-011, SLICE-017, TASK-040 and SLICE-012) on the hosted
>    test copy in one deploy, and runs TASK-032's approved SLICE-010 owner
>    checks beside SLICE-012's own hosted checks. TASK-032 keeps its id and
>    its approved criteria, carried into SLICE-012's packet (Gate 6). So
>    SLICE-012 asks komy for two sittings, not three: SPIKE-012 at its start
>    (komy's OpenAI account and a spike key) and the one hosted sitting at
>    its end. The alternative, TASK-032 now as its own sitting, is in
>    "Questions for komy".
> 5. **SLICE-012's verification** also names the picture parts of VER-206
>    and VER-210 (a picture attempt stopped by a worker kill, the restore
>    correction of the picture pot, a picture price change), which test
>    what SLICE-012 builds; no link changes.
> 6. "Done", "Dependencies and decoupling", "Repository" and the standing
>    rules record main at e9ba68d and the cancelled I-001 test.
> No slice's links and no Next or Later order change: SLICE-013,
> SLICE-014 and SLICE-015 follow in that order, SLICE-016 is Later.
>
> Candidate v016 (2026-12-18), from delivery v015 (approved by komy
> 2026-12-15T02:39:50Z, sha256:614cb553c5751089e77fb21f1a935cf9265c9815812c245d3c0c9ab75c13f98f)
> against approved requirements v035 and approved design v031. komy
> reopened Gate 2 on 2026-12-18 for option D of T-068 with Q-197 and
> T-069's one-line rule (MANIFEST.md reopen of 2026-12-18T10:04:08Z,
> widened at 12:07:46Z and 12:18:14Z, which invalidated delivery v015 and
> handoff v044; receipt user-turn:2026-12-18/Yes, reopen from step 2).
> Requirements v035 and design v031 change only their impact set (FR-003,
> NFR-006, VER-003, VER-039, BR-002, RISK-003, RISK-012; ADR-004, ADR-006,
> ADR-023; DEC-033 superseded by DEC-045), so this map is re-sliced only
> for that. What changes from v015, and nothing else:
> 1. **New slice SLICE-017, proposed as Now:** the text check brought to
>    v035 and v031 (the time-word list, the ordinal-phrase list with step
>    openers, the trigger and laying-end word list in four groups with
>    short forms and its four-group gate, the one matching rule ADR-004
>    (3.0) for every list, the safe-phrase list now matched on one line,
>    the fixed count and share markers (Q-211), both languages' trigger
>    words in every sentence (Q-212), the figure and numbers-in-letters
>    rules, the money mark on slots, the reason order with the ordinal
>    sub-reasons and the VER-039 reason groups, the NFR-006 set and
>    VER-003 tests of v035), with the instructions unchanged under DEC-045
>    Option A. What T-067 (pull request 55, merge 2b70b12) and T-069 (pull
>    request 56, merge 372a70f) already put on main is recorded as
>    delivered and is not redone (see "Done", "Built outside the packet").
> 2. **SLICE-011:** its building work TASK-035 to TASK-039 is recorded as
>    delivered (pull requests 48 to 51); TASK-040 (pull request 52, open)
>    still waits for the recorded end of I-001's 8-day test, as komy
>    authorized in v044. The map proposes that TASK-040 stands as its own
>    small step, as TASK-032 does, so SLICE-011 reads `Horizon: later`
>    and SLICE-017 can be the one Now slice. This is komy's choice as
>    product owner (see "Questions for komy"); the slice's links do not
>    change.
> 3. **SLICE-015:** the VER-039 run and its report follow v035 and design
>    v031 "Deployment" (list fingerprints, the ordinal sub-reasons, the
>    word next to each refused ordinal with the tester's marking, the
>    shown ordinal timings against the tables, one category per reason, a
>    rerun after any list change before launch), and the NFR-006 set at
>    its agreed size is v035's; it links RISK-003, whose design row now
>    rests on that report.
> 4. "Done", "Dependencies and decoupling", "Repository" and TASK-032's
>    drift note record main at 372a70f6eef6b96bd83329d5cc5c9f56d9e1f0d.
> No other slice, link or order changes: SLICE-012 to SLICE-016 keep
> their records; SLICE-012 still waits for SLICE-011's TASK-040.
>
> Candidate v015 (2026-12-15), from delivery v014 (approved by komy
> 2026-12-15T02:23:46Z, sha256:bc17114e33920785b33cf5e6f66be7b5d003b9d391fc4ead696468a59f6c93d1)
> against approved design v024. komy reopened Gate 4 on 2026-12-15 for
> Q-175 "Housekeeping" (MANIFEST.md reopen of 2026-12-15T02:24:46Z, which
> invalidated design v022, delivery v014 and handoff v042; receipt
> user-turn:2026-12-15/Yes, reopen for it (Recommended)). Design v024
> (pass 023, after review design-022 F-075) puts the restore runbook
> `docs/runbooks/restore.md` on I-002's shared-files list with the
> planner's restore steps, their place and their order (design v024
> "Deployment", "Order of edits to shared files", "Rollback", ADR-018).
> What changes from v014, and nothing else:
> 1. The parent design is v024 (see "Inputs").
> 2. SLICE-011's restore-steps dependency is met: the row in "Dependencies
>    and decoupling" now states the design's place, order and proof, and
>    the sentences that said the addition was still to come (SLICE-011
>    "Includes", "Packet-watch", "Dependencies", "Now", "For the lead") say
>    it is in design v024. Because v024's ADR-018 now governs the runbook
>    block SLICE-011 writes, SLICE-011 links ADR-018 instead of recording
>    it not applicable.
> No other slice, link or order changes: SLICE-011 stays Now, then
> SLICE-012; TASK-032 stays its own non-blocking hosted step.
>
> Candidate v014 (2026-12-15), from delivery v013 (approved by komy
> 2026-12-14T17:53:28Z) against the same approved design v022. komy
> reopened Gate 5 on 2026-12-15 (MANIFEST.md reopen of
> 2026-12-15T02:19:11Z, which invalidated delivery v013 and handoff v042;
> receipt user-turn:2026-12-15/Start the picture budget now). What changes
> from v013, and nothing else:
> 1. TASK-034, the drawing restyle, is recorded as delivered: pull request
>    47 (record T-054), merged 2026-12-15T02:04:46Z; main is now
>    6e2c3a806a7227d79af5c8a7b640e1758f9d2e30 in solaeg-art/kenya-poultry.
>    komy confirmed the look ("Yes, that's the look") and read the three
>    new lines ("All good") on 2026-12-15 before the merge. SLICE-010's
>    building work is complete (see "Done").
> 2. TASK-032, the one guided hosted sitting, moves into its own small
>    step (see "Done", "The hosted step: TASK-032"). It runs only after
>    I-001's 8-day test has ended and that end is recorded, with komy at
>    the console; the hosted test copy stays unchanged until then. It does
>    not block the Now slice, and the Now slice does not block it. At the
>    sitting the hosted copy is updated from main as main then stands,
>    which may by then hold SLICE-011's merges; that step says how this
>    meets the drift check.
> 3. SLICE-011 is the Now slice, followed by SLICE-012 as in v013.
>    SLICE-011 is the money lock and the Claude month (KES 25,000); the
>    picture budget itself (KES 10,000) is SLICE-012's, built under that
>    same lock straight after, so komy's "Start the picture budget now"
>    starts with SLICE-011.
> No slice's links and no other order change. SLICE-010 keeps its record,
> now `Horizon: later` with its building work delivered, because only its
> hosted step remains.
>
> Candidate v013 (2026-12-14), re-sliced from delivery v012 (approved by
> komy 2026-12-13T06:39:04Z) against approved design v022 (DEC-044 Option
> A, Q-193 Ruling B; design v022 "Changes in pass 021" and "Changes in
> pass 022"). At the SLICE-010 sitting of 2026-12-14 komy accepted the
> exact drawing's details but found its look not appealing, and reopened
> Gate 3 (MANIFEST.md reopen of 2026-12-14T15:03:48Z, which invalidated
> design v020, delivery v012 and handoff v041 and moved TASK-032 to the
> new packet). What changes from v012, and nothing else:
> 1. SLICE-010 gains one piece of work, the restyle of the exact drawing
>    (ADR-011 (8), bigger and bolder), with the colour-fill fault fix
>    (ADR-011 (8a)), its checks (ADR-011 (7) (iv) to (xiv)) and the full
>    SPIKE-013 measured checks on every made-up test fixture as must-pass,
>    and komy's reading of the three new wording lines.
> 2. SLICE-011 and then SLICE-012 follow straight after SLICE-010's
>    drawing work, without waiting for SLICE-010's hosted sitting (design
>    v022 "Changes in pass 021", delivery note); they keep orders 11 and
>    12, because SLICE-012's picture pot shares SLICE-011's money lock.
>    SLICE-012 now carries the big first picture with the bold band
>    (ADR-020 (5), ADR-023 (1)) and Ruling B (no house sizes sent;
>    per-type feeders, drinkers and birds; ADR-022 (2), (6)).
> 3. SLICE-010's delivered tasks are recorded as delivered: TASK-033 and
>    TASK-025 to TASK-031 merged (pull requests 38 to 45), main now
>    b44fb933731109dcdc0d7244db2e25c181125bea in solaeg-art/kenya-poultry.
>    TASK-032, the one guided hosted sitting, is carried: it runs only
>    after I-001's 8-day test has ended and that end is recorded.
> SLICE-010 stays Now. Links change only where v022 forces it: SLICE-010
> adds RISK-018 (ADR-011 now links it); SLICE-012 adds BR-003, RISK-001
> and RISK-227 (ADR-022 (6), RISK-227 new in v022). No other slice, link
> or order changes.
>
> Earlier candidates, for the record:
>
> Candidate v010 (2026-12-12). komy reopened Gate 5 on 2026-12-12 because
> SLICE-009 is done: TASK-017 to TASK-023 are merged to main (now
> 5407f9989900c8fe609aaf5b4e06338b7452b819) and TASK-024's guided sitting
> put that commit on the hosted test copy on 2026-12-12 with the planner
> left on. Delivery v009 and handoff v037 are invalidated (MANIFEST.md
> "Latest-handoff"). What changes from v009: SLICE-009 moves to "Done"
> with its evidence, SLICE-010 becomes Now with SPIKE-010 still its first
> step, SLICE-009's carry-overs and komy's end-list items are placed on
> the slices they touch, and "Repository" records the new base. The
> slices, their links and the Next and Later order are unchanged from
> v009 (approved by komy on 2026-12-11T18:53:16Z).
>
> Refreshed 2026-12-12 against requirements v029 and design v017. The
> first v010 draft's three questions are answered: Q-178 (SLICE-010's
> tasks merge to main as each passes), Q-179 (change the Swahili "Hakuna"
> wording inside SLICE-010) and Q-180 (the FR-003 and NFR-006 wording
> updated to DEC-033, written into v029 with Q-181 to Q-186). Design v017
> adds DEC-042 Option A (the VER-039 run on a closed test copy with a
> per-run test key) and komy's label counting (Q-188, Q-189). What this
> refresh changes: SLICE-010 also brings the step 1 built in SLICE-009 to
> v029 and v017 where the code differs (see SLICE-010 "Includes"), and
> carries the Hakuna wording; SLICE-015 places VER-039 and the DEC-042
> run, as design v017 "Rollout" step 6 says. No slice's links and no
> slice order change; v029 and v017 add no requirement, constraint or
> ADR, and the one new check, VER-039, verifies NFR-006.
>
> Refreshed 2026-12-13 against design v020, after the building team hit
> stop S9 on TASK-025: the house view needs part heights and door and
> footbath sizes that no table or stored output held at 4aedfda. komy
> answered Q-191 ("Add them to the tables properly") and Q-192 ("Draw it,
> mark it not to scale"). Design v020 (passes 018 to 020) adds the
> house-parts table (ADR-003 (9)), the engine's stored house-design part
> sizes (ADR-024 (1a), (8)) and the dashed not-to-scale rule for a part
> with no source (ADR-011 (3a)), with build and startup refusal of a
> house-parts version whose stored heights are out of order or leave no
> room. What this refresh changes: SLICE-010 carries these, the
> house-parts table and stored outputs as the input step of SPIKE-010
> (ADR-011 (1) lets the drawing read only stored engine outputs). No
> slice's links and no slice order change. Design v020 changed only
> ADR-003, ADR-011, ADR-024 and their notes in `04` and `05`, so this
> map's references to design v017 sections ("Rollout", "Order of edits
> to shared files", "Deployment", "Notes for the lead") hold unchanged in
> v020. (v011 added FR-016's step 2 part, VER-027 and RISK-013 to
> SLICE-010 after readiness-034 F-108; v012 is this v020 refresh,
> approved by komy 2026-12-13T06:39:04Z.)
>
> Candidate v007 (2026-12-11) was a full rewrite after komy reopened
> Gate 1 for the reworked planner (free entry, three bird types and
> mixes, the 36-month money count, our own drawing, AI pictures, the
> 7-day release of set-aside money, the picture-company status record).
> Its slices SLICE-009 to SLICE-016 replaced v006's SLICE-003 to
> SLICE-008, which described the old planner. Ids that lapsed with the
> rework (the old separate-validator risk and check, and every superseded
> decision record) are not cited.
>
> Inputs (v021, revised 2026-12-30): approved requirements v041
> (sha256:4119337e62644ed68bbf6437a966c22ec7a245d32afb5422f15408232780dafe),
> unchanged, and approved design v040
> (sha256:420cef7607e03aeb587cc4a80e5f46e9f4fee25e90a01def48d186c4c182d63a),
> which replaces design v037: every reference below to a design v037 part
> holds in v040 unchanged, except ADR-014, ADR-025 (new), "Order of edits
> to shared files" (one `config/settings/base.py` row extended) and the
> parts of 04 and 05 that carry them (review design-039 PASS). Q-227 (a),
> Q-228 (a), Q-229 (a) and Q-230 (b) are answered (MANIFEST.md,
> 2026-12-30). Open and non-blocking: Q-187, Q-194, and new question 5.
> WIP limit: 1 Now slice. Execution repository: solaeg-art/kenya-poultry,
> `main` still at c95909a534d5fa3d8cbb4cff21cab62c41db4977 (read again
> 2026-12-30). The 2026-12-29 paragraph follows, kept for the record.
>
> Inputs (v021): the same approved requirements v041
> (sha256:4119337e62644ed68bbf6437a966c22ec7a245d32afb5422f15408232780dafe)
> and approved design v037
> (sha256:d41e9032e6714b585155cc176e5e38a55d20d5610bc94e8b98027f0eb66e210a),
> both unchanged since v019; every requirement, design, decision and risk
> reference holds as in v020. Readings 59 (b), 59 (d) and 64 (a) to (f),
> which SLICE-014's record asks komy to confirm before its packet, were
> confirmed on 2026-12-15 (Q-195 "Confirm all six (Recommended)", Q-196
> "Confirm both (Recommended)"). Open and non-blocking: Q-187, Q-194, as in
> v020. WIP limit: 1 Now slice. Execution repository:
> solaeg-art/kenya-poultry, `main` at
> c95909a534d5fa3d8cbb4cff21cab62c41db4977 (see "Repository"). The
> paragraphs below are v020's and earlier, kept for the record.
>
> Inputs (v020): the same approved requirements v041
> (sha256:4119337e62644ed68bbf6437a966c22ec7a245d32afb5422f15408232780dafe)
> and approved design v037
> (sha256:d41e9032e6714b585155cc176e5e38a55d20d5610bc94e8b98027f0eb66e210a),
> both unchanged since v019; every requirement, design, decision and risk
> reference holds as in v019. Open and non-blocking: Q-187, Q-194, as in
> v019. WIP limit: 1 Now slice. Execution repository:
> solaeg-art/kenya-poultry, `main` at
> 973f7843eff082a80e30431ab41e93c6dcf072bf (see "Repository"). The
> paragraphs below are v019's and earlier, kept for the record.
>
> Inputs (v019): approved requirements v041
> (sha256:4119337e62644ed68bbf6437a966c22ec7a245d32afb5422f15408232780dafe),
> unchanged, and approved design v037
> (sha256:d41e9032e6714b585155cc176e5e38a55d20d5610bc94e8b98027f0eb66e210a,
> approved by komy as architect and data-owner 2026-12-25T05:55:55Z,
> receipt user-turn:2026-12-25/Approve v037 (Recommended), and as
> risk-owner 2026-12-25T05:56:03Z, receipt user-turn:2026-12-25/Accept the
> risk (Recommended); review design-036 PASS). Design v037 is v036 outside
> ADR-005 ("Front door"), the new "Front-door logs (T-084)" and
> "Change-control T-084" sections, two rows of "Order of edits to shared
> files", the SPIKE-005 and SPIKE-006 rows, and in `05` the Logs row,
> RISK-201 and VER-201 (pass 038); every other requirement, design and
> decision reference below holds unchanged. Risks: RISK-201's residual in
> its pass-038 wording (a later `caddy:2` release, or a production front
> door other than this Caddyfile, logging requests under another name) is
> accepted by komy as risk-owner on 2026-12-25; every other risk keeps its
> acceptance. Sponsor's allowance: Q-224 (answered 2026-12-25, receipt
> user-turn:2026-12-25/Allow both (Recommended)). Open and non-blocking:
> Q-187, Q-194, as in v018. WIP limit: 1 Now slice. Execution repository:
> solaeg-art/kenya-poultry, `main` at
> 139123d16b7a89650120e90c98e5e99a7d9d861d (see "Repository"). The
> paragraphs below are v018's and earlier, kept for the record.
>
> Inputs (v018): approved requirements v041
> (sha256:4119337e62644ed68bbf6437a966c22ec7a245d32afb5422f15408232780dafe,
> approved by komy as product owner 2026-12-21T16:59:26Z, receipt
> user-turn:2026-12-21/Approve v041 (Recommended)) and approved design v036
> (sha256:3f59b8495b28ead50af50093644ee3bef0bd5dd7fba05301056cde6fc5be9838,
> approved by komy as architect and data-owner 2026-12-21T17:19:28Z,
> receipt user-turn:2026-12-21/Approve v036 (Recommended)). v041 is v035
> word for word outside BR-011, FR-023, FR-025, NFR-007, VER-037, RISK-020,
> "Exceptions", "Approval preconditions" point 5 and the question records
> (passes 24 to 28: Q-216 to Q-222 and FR-025's failed-request
> assumption). Design v036 is v031 outside ADR-019, ADR-020, ADR-022, DEC-046
> (superseding DEC-035), the picture rows of "Integrations and public
> contracts", "Money rules" ("Picture pot"), the picture failure rows,
> "Capacity", "Spikes placed" (SPIKE-012 and its new sunburst comparison
> row), flows 3, 10, 11 and 17, the picture state list, and in `05`
> RISK-217, the new RISK-228 and VER-216 (passes 032 to 037); every other
> requirement, design and decision reference below holds unchanged.
> Decided records used: those of v017 with DEC-046 in place of DEC-035
> (DEC-035 is cited only in history). Risks: RISK-020 (v041 wording),
> RISK-217 and RISK-228 (v036 wording) are accepted by komy as risk-owner
> on 2026-12-21 (MANIFEST.md "Risks"); every other risk SLICE-012 links
> keeps its earlier acceptance. Open and non-blocking: Q-187 (SLICE-015),
> Q-194 (FR-024's Example phrase, data-owner, still open after v041). WIP
> limit: 1 Now slice. Execution repository: solaeg-art/kenya-poultry,
> `main` at e9ba68db22d30f3dc37f810c0cd66e1b08e8ebfc, unchanged (see
> "Repository"). The paragraphs below are v017's and earlier, kept for the
> record.
>
> Inputs (v017): the same approved requirements v035
> (sha256:9b298bf9706d7e735ad5d31a3a38c9ebef3176169df96aaea1d02bff123f86b1)
> and approved design v031
> (sha256:8018208178af573cc5e5e951bb6ab6da2699ba7b6a8650ba054d82aa03c75341)
> as v016, so every requirement, design and decision reference below
> holds unchanged. Risks: every risk SLICE-012 links is accepted by komy
> as risk-owner in its current wording (MANIFEST.md "Risks"; RISK-001,
> RISK-018 and RISK-227 on 2026-12-14, RISK-207 on 2026-12-15, the rest
> earlier). Open and non-blocking: Q-187 (SLICE-015), Q-194 (FR-024's
> Example phrase, data-owner, next requirements reopen). WIP limit: 1 Now
> slice. Execution repository: solaeg-art/kenya-poultry, `main` at
> e9ba68db22d30f3dc37f810c0cd66e1b08e8ebfc (read-only fetch, 2026-12-21;
> see "Repository"). The paragraphs below are v016's and earlier, kept for
> the record.
>
> Inputs (v016): approved requirements v035
> (sha256:9b298bf9706d7e735ad5d31a3a38c9ebef3176169df96aaea1d02bff123f86b1,
> approved by komy as product owner 2026-12-18T12:51:23Z, receipt
> user-turn:2026-12-18/Approve v035; review requirements-034 PASS) and
> approved design v031
> (sha256:8018208178af573cc5e5e951bb6ab6da2699ba7b6a8650ba054d82aa03c75341,
> approved by komy as architect 2026-12-18T13:37:24Z with the Q-197
> wording and the two drawing lines, and as risk-owner and data-owner at
> 2026-12-18T13:46:09Z and 13:46:13Z; review design-030 PASS). v035 is
> v029 word for word outside FR-003, NFR-006, VER-003, VER-039, BR-002,
> RISK-003 and RISK-012; design v031 is v024 outside ADR-004, ADR-006,
> ADR-023, DEC-045, the RISK-003 and RISK-012 rows, the reviewed lists'
> data and lineage rows, TB-6, TB-9 and one failure mode in `05`, the
> VER-039 run in "Deployment" and the pass-025 to pass-031 notes; so
> every other design reference in this map holds unchanged. DEC-045
> (Option A, decided by komy as architect 2026-12-18) supersedes DEC-033:
> the planner writes every number and Claude is still told to write no
> ordinal. Q-198 to Q-212 are answered (MANIFEST.md "Questions"); Q-197
> is answered by komy's approval of the ADR-004 (4) wording. RISK-003
> and RISK-012 are accepted by komy as risk-owner in their v031 wording.
> Decided records used: those of v015 below, with DEC-045 in place of
> DEC-033 (DEC-033 is cited only in the history of done slices). The
> paragraph below is v015's, kept for the record.
>
> Inputs (v015): approved requirements v029
> (sha256:8eea7fa145243e8878a57036c83ae48b3603c72113fb0eb796d5694b79ce664f,
> approved by komy as product owner 2026-12-12T18:49:09Z), approved design
> v024 (sha256:aa9753fd4958c568e124a30ea081d810c64970777dddd0086a724ca3c01b794a,
> approved by komy as architect, data-owner and risk-owner
> 2026-12-15T02:32:20Z, receipt user-turn:2026-12-15/Approve (Recommended);
> review design-023 PASS; risks unchanged from v022 and their acceptances
> stand). Design v024 is v022 with pass 023 only: the restore runbook on
> the shared-files list with the planner's restore steps as one block
> after runbook step 4 and before step 5, its first line turning the
> planner switch off or confirming it off (Q-175, design-022 F-075;
> ADR-018, "Deployment", "Order of edits to shared files", "Rollback"),
> and komy's confirmation of readings 59 (b), 59 (d) and 64 (a) to (f)
> recorded in "Notes for the lead"; everything else is v022 word for word,
> so this map's other design references hold unchanged. (Design v022,
> approved by komy 2026-12-14T17:46:32Z, review design-021 PASS, was the
> parent of v013 and v014.) Design v022 is v020 with passes 021 and 022:
> DEC-044 Option A (the exact drawing restyled bigger and bolder, the
> first AI picture shown big above it with a bold band, per-type feeders,
> drinkers and birds in the picture instructions) and Q-193 Ruling B (no
> house sizes sent, no numbers and no regular post or rafter row asked);
> only ADR-011, ADR-020 (5), ADR-022 (2) and (6), ADR-023 (1), flow 4, the
> wording list, their trace and risk rows and the spike rows changed, so
> this map's references to "Rollout", "Order of edits to shared files",
> "Deployment" and "Notes for the lead" hold unchanged. Design v020 is v017 with the
> house-parts passes 018 to 020 (Q-191, Q-192, design-018 F-073,
> design-019 F-074). Design v017 is v015 updated for v029 and DEC-042
> (pass 016) and for review design-016 (pass 017: F-072 low, the VER-039
> report's outcomes; Q-188 labels); its "Rollout", "Order of edits to
> shared files" and slice-relevant ADRs are otherwise v015's. The single
> named test exception of v015 (the `"<svg" in opened` assertion in
> `tests/test_planner_link.py`, VER-219, RISK-223, ADR-018) stands.
> Decided records used, and only these: DEC-002, DEC-003, DEC-007,
> DEC-008, DEC-010, DEC-011, DEC-012, DEC-014, DEC-015, DEC-016, DEC-017,
> DEC-022, DEC-024, DEC-025, DEC-031, DEC-032, DEC-033, DEC-035, DEC-036,
> DEC-037, DEC-038, DEC-039, DEC-041, DEC-042 and DEC-044 (DEC-043 is
> superseded by DEC-044 and not cited). Risks: the requirement
> risks RISK-001 to RISK-020 and the design risks RISK-201 to RISK-213 and
> RISK-216 to RISK-227, accepted by komy for their current wording
> (MANIFEST.md "Risks"; RISK-208 for its v017 wording at the design v017
> approval; RISK-001, RISK-018 and RISK-227 as written in v022 at the
> design v022 approval).
> Open and non-blocking: Q-187 (whether RISK-012's likelihood
> still holds, risk-owner, judged when the VER-039 report is in), the
> requirements review's low findings F-090 and F-091, and FR-024's stale
> Example phrase "it holds the sizes" (data-owner, corrected at the next
> requirements reopen; the statement governs until then, design v022
> "Questions for komy"). WIP limit: 1 Now slice (`pex.config`
> `wip_active_slices=1`). Execution repository: solaeg-art/kenya-poultry,
> read-only clone `/home/user/nakuru-poultry-platform`, main at
> 6e2c3a806a7227d79af5c8a7b640e1758f9d2e30 (v014); MANIFEST.md "Base-sha"
> is still handoff v042's b44fb933731109dcdc0d7244db2e25c181125bea until
> Gate 6 (see "Repository").
>
> Standing rules that bind every slice:
> - **Made-up data only** on every copy we build or test, and test copies
>   never reach Anthropic or OpenAI: both stand-ins, no key on any test copy
>   (CON-004, RISK-208, VER-205). The only exceptions are the ones design
>   v017 "Deployment" Keys names: spike runs (SPIKE-011, SPIKE-012) and the
>   VER-039 run (DEC-042 Option A), each on a closed copy with made-up
>   fixtures and a test key komy creates and deletes; never the hosted
>   test copy. Made-up tables, wordings and records are marked unchecked
>   or unapproved on test copies.
> - **Production stays closed.** Production receives each release with the
>   planner switched off (DEC-016, ADR-014) until SLICE-016.
> - **The platform stays unchanged.** Existing tests and build checks pass
>   unchanged unless a packet explicitly allows a change with the sponsor's
>   allowance (CON-001, VER-013). Planner tests at the base are removed or
>   changed only as a packet names them, each with the property it checked
>   and the test that now covers it (ADR-018, VER-219, RISK-223). Shared
>   files change only as design v017 "Order of edits to shared files" and
>   ADR-015 state.
> - **Merges and the hosted test copy (v017).** komy cancelled I-001's
>   8-day test on 2026-12-21 (I-001 Q-095; I-002 Q-175 answered again),
>   accepting that nothing checks whether the test visits left anything on
>   the hosted test copy. So no slice or step waits for I-001: every task
>   joins main as it passes its review, its tester and CI. The hosted test
>   copy still changes only in a guided sitting with komy; nobody updates
>   it from main or changes its settings outside one. As last recorded
>   (T-044 sitting, 2026-12-12) it runs 4aedfda with the planner on
>   (v018). (History: under Q-176 and Q-178 the hosted copy was held for
>   I-001's day-8 check, and TASK-032 and TASK-040 waited for its recorded
>   end; that wait ended with the cancellation.)
> - **Approvals under the standing approval (v017).** Up to but not
>   including launch, the lead may approve plans, task specs and merges,
>   each merge only after the independent review, the tester and CI pass
>   at the task head, recorded as "approved under komy's standing approval
>   of 2026-12-21". Still komy's own, each time: money and paid accounts;
>   anything only komy can do on the tablet (sittings and console steps);
>   risk acceptances not already given; failures after the allowed loops;
>   the launch (SLICE-016).
> - **komy approves each step.** komy is non-technical and holds every
>   capacity. Every production step is theirs, from their tablet, guided
>   (design "Operational ownership", Q-082); every hosted test-copy step is
>   a guided sitting with them.
> - **Nothing here reopens** a requirement, decision or design choice.
>   Where a slice depends on something the design does not state, the
>   slice names it and its stop condition.
>
> Outside the build: the launch preconditions LP-P3 to LP-P10 (the
> translator, the Kenyan lawyer, komy's records, the platform's own launch
> steps, Anthropic's terms, the picture-company steps, the price ages, the
> farmer read-through) and the later checks LC-1 and LC-2 (the vet and the
> fundi, within 3 months after launch) are human work. Only SLICE-016
> (Later) depends on them.

## Done
Done slices keep their ids, so earlier packets and building records still
trace to them. SLICE-001 and SLICE-002 carry no slice record of their own
in this map, because the rework changed what they built and every
requirement they once linked is linked again by a slice below. SLICE-009
keeps its record below, unchanged in its links, because it is the only
slice that links BR-008, BR-013, FR-002, FR-007, FR-009, FR-013 and
FR-015. (FR-001, FR-020 and ADR-016 are also linked by SLICE-010 since
v010. FR-016 and RISK-013 are also linked by SLICE-010 since
readiness-034 F-108, for step 2's roadmap.) The toolkit's horizons are
only now, next and later, so that record reads `Horizon: later` with a
`Done: yes` line (the practice of I-001's delivery map); no packet will be
written for it.

**SLICE-001 (order 1), the two riskiest assumptions, done 2026-12-06.**
SPIKE-004 yes (Claude called inside the farmer's request, with threads:
DEC-012 holds) and SPIKE-002 yes (the fixed number reader: DEC-007 holds).
Records `.agent-pipeline/tasks/T-012.md` to `T-014.md`.

**SLICE-002 (order 2), the first planner on the test copies, done
2026-12-10** under handoff v032 and earlier packets: the layers-only
planner with its private link, 30-day deletion, log redaction, separate
planner database, production switch, four-call limit, counts page,
front-page link and planner tab is merged on main (pull requests 15 to 20
and 24 to 29; records T-015 to T-020, T-026, T-028 to T-030, T-033) and
public on the hosted test copy since 2026-12-09. Its last two pieces, the
per-answer refusal message and its hosted check, merged as pull request 29
(1756d3c) and passed on the hosted test copy on 2026-12-10 (T-034, deploy
end 2026-12-10T16:07:41Z). Under design v015 (DEC-025, ADR-018) its
privacy and platform plumbing is **kept unchanged**, and its refusal
machinery (budget bands, the separate validator and its copy, drift
checks, refusal wording and their counters) is **retired by SLICE-009**.

**SLICE-009 (order 9), honest step 1 on the test copies, done 2026-12-12**
under handoff v037 (approved by komy 2026-12-11T22:10:03Z as product
owner, risk-owner and sponsor; invalidated by this reopen only because
its slice is finished):
- **Merged.** TASK-017 to TASK-023 are merged to main as pull requests 30
  to 36 (records `.agent-pipeline/tasks/T-036.md` to `T-042.md`, evidence
  `docs/evidence/TASK-017-evidence.md` to `TASK-023-evidence.md` in the
  execution repository). TASK-020 to TASK-023 were approved and merged
  under komy's standing approval of 2026-12-12
  (`docs/standing-approval-2026-12-12.md`). Main is
  5407f9989900c8fe609aaf5b4e06338b7452b819: exactly 7 merges and no
  direct commit since 1756d3c, every changed path under `apps/planner/`,
  `templates/planner/`, `tests/` and `docs/evidence/` (see "Repository").
- **Hosted.** TASK-024 (record T-043, `evidence/I002-TASK-024/sitting.md`
  "Result"): the hosted test copy moved from 1756d3c to 5407f99 in one
  guided sitting on 2026-12-12, 16:18:24Z to 17:27:24Z, komy at the
  console and tablet, the lead never connected. A safety copy was taken
  and proved readable first; all 28 old-shape plans were deleted and the
  two retired limits tables dropped; the planner is left on; no AI key,
  the stand-in answered every plan; no AI-service name and none of the
  made-up markers, tokens or answers in any log over the whole sitting;
  no setting changed. komy read step 1 in English and Swahili (fits, mixed
  cut plan, far too small, money short, water "none") and judged the pages
  as intended, the "not enough" box first and reading as "don't build".
  Deploy end for I-001: 2026-12-12T16:26:51Z.
- **komy's readings.** komy read the end-of-step wording table (all lines
  fine) and confirmed every item on the end list on 2026-12-12. Where those
  items, and the one item found at the sitting, touch a later slice they
  are placed under "SLICE-009 carry-overs" below.

**SLICE-010 (order 10), step 2 and our exact drawing, building work
complete 2026-12-15** under handoffs v041 and v042 (v042 approved by komy
2026-12-14T18:06:27Z; invalidated by the 2026-12-15 reopen only because
the slice's building work is finished). Its record below keeps its links
and reads `Horizon: later`; only its hosted step remains:
- **Merged.** TASK-033 and TASK-025 to TASK-031 as pull requests 38 to 45
  (records T-045 to T-052, handoff v041); T-053 as pull request 46
  (owner-approved print and wording fix, outside v041); TASK-034, the
  drawing restyle, as pull request 47 (record T-054, handoff v042), merged
  2026-12-15T02:04:46Z. Main is
  6e2c3a806a7227d79af5c8a7b640e1758f9d2e30: the merge of pull request 47
  onto b44fb93, nothing else (see "Repository"). Evidence
  `docs/evidence/TASK-034-evidence.md` in the execution repository.
- **komy's readings.** On 2026-12-15, before the merge, komy confirmed the
  restyled look ("Yes, that's the look") and read the three new lines
  `drawing.textures_material_only`, `drawing.symbol_not_to_scale` and
  `picture.band_not_your_size` ("All good"), recorded by the lead in T-054
  (AC6). The lines stay made up and unapproved on test copies until the
  launch wording work (SLICE-015).
- **Still to do:** TASK-032 only, the hosted step below. (v017:) folded
  into SLICE-012's one hosted sitting; it no longer waits for I-001.

**SLICE-011 (order 11), komy's Claude month, done 2026-12-21.** (v017)
TASK-040 (record T-059, pull request 52) merged as
e9ba68db22d30f3dc37f810c0cd66e1b08e8ebfc on 2026-12-21, after komy
cancelled I-001's 8-day test, which lifted its merge hold
(`docs/standing-approval-2026-12-21-to-launch.md`); main was first merged
into its branch (f2cd88c) and CI passed at that head (6277 passed, 7
skipped, run twice, as the lead recorded). Evidence
`docs/evidence/TASK-040-evidence.md` in the execution repository. The
restore runbook block is on main, placed as design v024 (unchanged in
v031) "Rollback" states. SLICE-011 has no hosted step of its own; its
money work reaches the hosted test copy in SLICE-012's one hosted sitting,
where komy sets the exchange rate on their page (see "Now"). The record
below is v016's, kept for the record.

*v016 record:* **SLICE-011 (order 11), komy's Claude month, building work merged except
TASK-040, 2026-12-16** under handoff v044 (approved by komy
2026-12-15T04:26:05Z as product owner, sponsor and risk-owner;
invalidated by the 2026-12-18 reopen, which changed nothing SLICE-011
builds: ADR-007, ADR-018 and the money rules are v024 word for word in
design v031):
- **Merged.** TASK-036 (pull request 48, record T-055), TASK-037 (49,
  T-056), TASK-038 (50, T-057) and TASK-039 (51, T-058), each under komy's
  standing approval of 2026-12-15 for SLICE-011's specs and merges;
  evidence `docs/evidence/TASK-036-evidence.md` to `TASK-039-evidence.md`
  in the execution repository.
- **SPIKE-011 (TASK-035, records T-060, T-062, T-065).** Run on closed
  spike copies with komy's spike keys, made-up farms only. Its answer to
  "95 of 100 within the budget" is no (T-065, 2026-12-17): the check
  refused most real replies, number and ordinal refusals first among
  them. komy chose the fixes B, C and D in that order (S13, after T-068):
  B and C are T-069, D is SLICE-017. Real money settings still enter by
  the re-sizing step (flow 17) by SLICE-015 at the latest, as before.
- **Still to do:** TASK-040 only (record T-059, pull request 52 open,
  tester passed, komy's AC4 reading recorded): the planner's restore
  steps and the restore runbook block, which merges only after the
  recorded end of I-001's 8-day test (v044 authorization). Proposed in
  v016 as its own small step (see "The remaining SLICE-011 step:
  TASK-040"); komy's choice.

**SLICE-017 (order 11), the text check to requirements v035, done
2026-12-21** under handoff v046 (approved by komy 2026-12-18; invalidated
by the 2026-12-21 reopen only because its slice is finished):
- **Merged.** TASK-041 (pull request 57, record T-070, merge 162f377),
  TASK-042 (58, T-071, c737d0b), TASK-043 (59, T-072, eea4f49), TASK-044
  (60, T-073, 59fcd5f), TASK-045 (61, T-074, b5983b3) and TASK-046 (62,
  T-075, 395f40d, merged 2026-12-21 on komy's word). TASK-043 to TASK-045
  were approved and merged under komy's standing approval of 2026-12-19
  (`evidence/I002-SLICE017-standing-approval.md`). Evidence
  `docs/evidence/TASK-041-evidence.md` to `TASK-046-evidence.md` in the
  execution repository and `evidence/I002-SLICE017-T041/` to `-T046/` in
  claude30.
- **komy's list entries.** TASK-046 filed the entries komy approved one by
  one (249, per pull request 62's title; komy's answers and receipts in
  `evidence/I002-SLICE017-T046/answers.md` and `filed-entries.txt`).
- **Still open, not here:** whether real Claude replies now pass more
  often is measured only by the VER-039 run (SLICE-015; RISK-012, Q-187).

**SLICE-012 (order 12), AI pictures with step 2, done 2026-12-27** (v020)
under handoff v053 (invalidated by the 2026-12-27 reopen only because its
slice is finished; packet v053 task order step 4: SLICE-012 is finished
when TASK-054 passes):
- **Merged.** TASK-048 to TASK-053 as pull requests 63 to 68 (records
  T-077 to T-082, main 139123d); TASK-055, the front-door log change, as
  pull request 69 (record T-085, tester PASS 5/5, CI 6621 passed and 7
  skipped at 29aa20b, equal to the base), main
  973f7843eff082a80e30431ab41e93c6dcf072bf; every merge under komy's
  standing approval of 2026-12-21. TASK-047 (SPIKE-012, sitting A,
  2026-12-21) changed no repository file; evidence in claude30
  `evidence/I002-TASK-047/`.
- **Sitting B, 2026-12-26 to 2026-12-27** (komy at the console and
  tablet, the lead checking each paste-back; records
  `evidence/I002-TASK-032/sitting.md` and
  `evidence/I002-TASK-054/sitting.md`, tester copies in their `tester/`
  folders). TASK-032 (T-083): 7 of 7 criteria, tester pass 1 PASS.
  TASK-054 (T-084): 5 of 5 criteria, tester pass 1 PASS. The hosted test
  copy runs 973f784 (web and worker image bd4a7a69b53d, db 3950ad7c3148,
  caddy 4851e54a46b2, Caddy v2.11.9 recorded as VER-201 asks), with the
  planner on, the exchange rate a made-up 130, the picture key setting
  empty and the gate saying stand-in. The front door ran the new
  Caddyfile; the log search over 2135 minutes found 0 matches with both
  self-tests yes (K42); no outbound AI or picture request was made, the
  stand-in staying on throughout, the picture-key rehearsal included (K26
  to K34). komy confirmed every reading as intended (B6 to B11, B13 to
  B15). Deviations, none a stop, are in the shared record's "Stop events
  and deviations" (B2, K44, one extra plan and refused form, B8).
- **Still open:** placed under "SLICE-012 carry-overs" below.

**SLICE-013 (order 13), daily limits and Claude alerts, done 2026-12-29**
(v021) under handoff v054 (approved by komy 2026-12-28T00:24:45Z as product
owner and risk-owner under komy's standing approval of 2026-12-21;
invalidated by the 2026-12-29 reopen only because its slice is finished):
- **Merged.** TASK-056 (pull request 70, record T-086, merge c8a6964, the
  overall 60 in its own day table inside the one locked step), TASK-057
  (71, T-087, 973a4ee, the per-address 5 in memory with the trusted front
  door read from the planner's own process setting
  `NAKURU_PLANNER_FRONT_DOOR`, and the "front-door address missing" and
  "front-door not found" alerts), TASK-058 (72, T-088, a396163, FR-012's
  refusal classes and alerts (a) to (c)) and TASK-059 (73, T-089,
  c95909a, the end-to-end proof on a closed copy), each after its review,
  tester and CI, under komy's standing approval of 2026-12-21; main
  c95909a534d5fa3d8cbb4cff21cab62c41db4977. Evidence
  `docs/evidence/TASK-056-evidence.md` to `TASK-059-evidence.md` in the
  execution repository and `evidence/I002-TASK-056/` to `-TASK-060/` in
  claude30. komy read the one new Swahili line (`message_day_limit`,
  "Reads well", K1) and allowed the existing test lines the limits
  touched (K2 and the 2026-12-28 and 2026-12-29 allowances, recorded in
  `docs/standing-approval-2026-12-21-to-launch.md` "SLICE-013").
- **TASK-060, komy's short hosted sitting, 2026-12-29** (Q-226 "Own short
  sitting"; record T-090, `evidence/I002-TASK-060/sitting.md`): a safety
  copy taken and read whole, the hosted test copy moved from 973f784 to
  c95909a with one added setting line (the trusted front door), both new
  migrations applied, the planner left on, both stand-ins on, no AI key.
  One connection was turned away after 5 shown plans while a second still
  got a plan and a confirmed plan went on to step 2; forged forwarded
  addresses from a third connection were counted under the real one
  (turned away after 5); no front-door alert; komy read the daily-limit
  message in English and Swahili as intended; the log search found 0
  matches. Tester PASS on all 6 criteria. No stop; the deviations are in
  the record's "Stop events and deviations".
- **Still open:** placed under "SLICE-013 carry-overs" below.

**SLICE-014 (order 14), the harm pause, resume, remakes and restore step,
done 2027-01-01** (v022) under handoff v055 (approved by komy
2026-12-30T08:22:03Z as product owner and risk-owner under komy's standing
approval of 2026-12-21; invalidated by the 2027-01-02 reopen only because
its slice is finished):
- **Merged.** TASK-061 (pull request 74, record T-091, SLICE-013's small
  leftovers, Q-227 (a)), TASK-062 (75, T-092, wrong-plan and harm reports
  and the harm pause on new starts), TASK-063 (76, T-093, held results and
  Confirm during a pause), TASK-064 (77, T-094, the finding step and
  notices), TASK-065 (78, T-095, the resume), TASK-066 (79, T-096, remakes
  after the resume), TASK-067 (80, T-097, restore step (4)'s planner-only
  way to set today's count to 60 and the runbook's planner steps
  rehearsed in order, the runbook unchanged, Q-229 (a)) and TASK-068 (81,
  T-098, the end-to-end proof on a closed copy), each after its review,
  tester and CI, under komy's standing approval of 2026-12-21; main
  ec2f71a34e60d6b53f329cad3441b1d515cdcd55. Main's last green runs: pull
  request 81 head 7487428, 6959 passed, 7 skipped, 0 failed (handover).
  Evidence `docs/evidence/TASK-061-evidence.md` to `TASK-068-evidence.md`
  in the execution repository and `evidence/I002-TASK-061/` to
  `-TASK-068/` in claude30. komy's readings and allowances (K1, K2, K3)
  are recorded in the task files and in
  `docs/standing-approval-2026-12-21-to-launch.md`.
- **No hosted sitting** (Q-230 (b)): the hosted test copy still runs
  c95909a; none of SLICE-014's merges is on it.
- **Still open:** placed under "SLICE-014 carry-overs" below.

**Built outside the packet, 2026-12-16 to 2026-12-18.** Owner-approved
tasks merged to main on komy's own word, each sensitive, offline, made-up
text only, no key on any copy; none is a packet task, and the drift they
cause is assessed at Gate 6 (see "Repository"):
- T-061 (pull request 53): Claude's reply cap per step set to the
  design's step limits.
- T-064 (pull request 54): the reply layout and slot names in the
  instructions (delegated prompt wording, ADR-023 (2)).
- **T-067 (pull request 55, merge 2b70b12): the safe-phrase list.**
  `apps/planner/lists/safe_phrases.json`, fixed phrases holding their own
  negation, set aside before the promise search only; several entries of
  other lists narrowed to their dangerous senses; 54 NFR-006 guard texts
  added, every bad text still withheld. Design v031 ADR-004 (4) now holds
  exactly this rule (Q-197, komy approved the wording 2026-12-18), with
  one difference left for SLICE-017: the safe-phrase match must stay
  within one line (Q-202).
- **T-069 (pull request 56, merge 372a70f): the allow-list growth and
  the one-line allow-list rule.** The instructions name the everyday
  number traps (B); the 13 allow-list entries komy approved ("one
  another" struck) are filed with a new pinned fingerprint (C); the
  allow-list matches only within one line ("Close the gap"), old entries
  included; NFR-006 good and guard texts added. Design v031 ADR-004 (3a)
  and requirements v035 FR-003 hold exactly this.
- T-063, T-066 and T-068 were diagnoses only (no code).

### SLICE-009 carry-overs
Each item is from the end list of `docs/standing-approval-2026-12-12.md`
(confirmed by komy on 2026-12-12) or from the sitting record. "Placed"
names the slice that carries it; nothing here changes a requirement,
decision or design choice.

| Item | Placed | How |
| --- | --- | --- |
| Step 1 does not list the houses and other places; they come with the drawing and step 2 (design v015 flow 2 (i), FR-002 "no sketch or drawing is shown in step 1"); komy also confirmed "the one line stands" (step 1 shows one fixed costs line, the land line waits for the drawing) | SLICE-010 | Step 2 and the drawing show the houses and other places (FR-005 (a) and (f), FR-022); the land line arrives with the drawing |
| The old drawing code stays until the drawing work replaces it; its tests use made-up sizes (TASK-023) | SLICE-010 | The packet names every old drawing test removed or changed, with the property it checked, the test that now covers it and the sponsor's allowance (ADR-018, VER-219, RISK-223) |
| FR-003 and NFR-006 allowed correct numbers written in words in Claude's text; DEC-033 and handoff v037 refuse every number outside a slot (TASK-021) | Settled in v029 (Q-180, with Q-184 and Q-185 on ordinals and Q-186 on VER-039); SLICE-010 and SLICE-015 | SLICE-010 brings the step 1 check and its NFR-006 set to v029 FR-003 as it extends the check to step 2; SLICE-015 runs VER-039 before launch |
| Swahili form: the water list and the power list come one after the other and both offer "Hakuna"; komy picked the wrong one once (found at the sitting) | SLICE-010 (Q-179) | komy answered "Change the Swahili wording": the Swahili wording only changes, through the wording list komy reads; the form's fields, order and checks stay as built (ADR-016 unchanged) |
| The money count's English lines have no Swahili yet (before launch) | SLICE-015 | Their Swahili entries are part of the wording list made ready for launch; step 2's money lines in SLICE-010 follow the same wording-list practice (komy reads new Swahili lines) |
| The wording list changed, so its fingerprint needs komy's approval before launch (TASK-020) | SLICE-015 | Already a startup refusal ("the wording list is unapproved", ADR-014) and a launch record (VER-028, SLICE-016) |
| An unexpected error while a plan is built (not a table gap) also shows the neutral "not planned" message and is counted and alerted as a table error (TASK-022 reviewer low note) | SLICE-013 | Lead mentions it to komy with SLICE-013's packet, where FR-012's refusal classes and the "too many plans fail" alert are built; step 2 in SLICE-010 reuses the path as built |
| The budget shows in two number formats on one page (TASK-019); the setup-loss line shows in two places (komy: keep both for now); no month on the top line's money range (TASK-020) | none | Confirmed by komy as built; listed so the read-through before launch (LP-P10) sees them |
| TASK-023 step 1 timing (NFR-002) includes cut-plan submits; 43 unused wording lines removed; the removed launch-check list for LP-P1 and LP-P2; a helper file of removed tests deleted; the TASK-020 third review round | none | Recorded and confirmed; no later slice action |
| The standing approval of 2026-12-12 covered TASK-020 to TASK-023 only | For the lead | SLICE-010's approvals, merges and wording reading need komy's own steps or a new standing approval |

### SLICE-012 carry-overs
(v020) Each item is from `docs/handover-2026-12-27-sitting-b.md` "Still
open (carried)", with its source record. "Placed" names the slice or
owner that carries it; nothing here changes a requirement, decision or
design choice, and none is accepted here.

| Item | Placed | How |
| --- | --- | --- |
| Sitting-guide findings from T-083 "Findings for docs": B2 (the guide expected a Confirm button at 4aedfda), B8 (the English list misses two money lines on the Swahili page), K44 (the traceback estimate) | Execution (the next hosted sitting's guide) | The building team's guides are not part of this map or a packet; whichever sitting next runs on the hosted copy (SLICE-013's hosted step, see "Questions for komy") corrects them in its guide |
| K42 prints Caddy certificate paths that hold the copy's host name | Execution (the next hosted sitting's guide); the lead | The next log-search guide prints no host name (data handling policy, redaction rule); whether the existing paste-backs need redacting is the lead's to judge |
| `evidence/T-044-colours/guide.md` holds the hosted copy's address in cleartext | The lead | Outside this map and the slicer's write paths; redaction under the data handling policy is the lead's (with komy as data-owner if needed) |
| A late billed picture answer after the 150-second limit (T-079 finding 9, T-080 to T-083): the hold is recorded as an estimate, a real bill could differ | SLICE-016 (first real pictures) | Design "Unknown cost" already expects it; only real sending can show a difference, so the first bill comparison after real pictures start reads it (RISK-209's bill comparison as built); no rule changes |
| The restore reconcile re-creates set-asides with no room check (T-081, T-082) | The lead, for komy as risk-owner | No slice builds a room check: the restore steps are design v024 "Rollback" as approved (ADR-018, RISK-213). Changing them would be a Gate 4 return, not slice work; the lead names it with RISK-213's residual |
| A late Confirm under a closed picture gate appears in no late count (T-081 to T-083) | SLICE-013 (mention only) | The lead mentions it to komy with SLICE-013's packet, where FR-012's counts and alerts are built, as with TASK-022's low note; any change is komy's choice then, and one the design does not hold returns to planning |
| komy moved the big-flock picture check to the first real pictures, before launch (T-084 AC3, user-turn:2026-12-25/Yes, move it) | SLICE-016 (first real pictures) | Viewed with the first real pictures under LP-P8, before farmers see real pictures; the stand-in cannot show it |
| The TASK-027 timing flake (`test_planner_task027.py`, T-085: one CI attempt failed, the rerun passed) | SLICE-013 (packet-watch) | The packet keeps v053's flake rule (a rerun of the same head, recorded); a fix that changes the test is a planner test change at the base, named with the sponsor's allowance (ADR-018, VER-219) |
| Token prices are in the picture money fingerprint: a copy whose recorded picture settings predate it admits no picture until the re-sizing step runs (T-080, T-082) | SLICE-016 (rollout) | The release that makes the first real sending runs the re-sizing step with komy's confirmed hold and limit (design v036 "Money rules", unchanged in v037) |

(v021) Status of the rows above after SLICE-013: the two mentions with
SLICE-013's packet (TASK-022's low note, the late Confirm under a closed
picture gate) were made in handoff v054 "Lead mentions with this packet"
and change nothing; any change stays komy's choice. The TASK-027 flake rule
was carried in v054 and is carried again (see SLICE-014's Packet-watch).
B2, B8, K44 and K42 were for "whichever guide the hosted VER-203 step
uses"; TASK-060's guide printed no file path (K42, T-090 Decisions log).
Every other row stands where it is placed.

### SLICE-013 carry-overs
(v021) Each item is from `docs/handover-2026-12-29-slice013.md` "Carried
to the next planning step" and the Decisions logs, review verdicts and
test results of `.agent-pipeline/tasks/T-086.md` to `T-090.md`. "Placed"
names the slice or owner that carries it; nothing here changes a
requirement, decision or design choice, and none is accepted here. No
address, host name or setting value is copied into this map.

| Item | Placed | How |
| --- | --- | --- |
| The restore step "set the day's overall count to 60 when the restore point is today" (design v037 "Rollback" step (4); T-086, T-089 Decisions logs). The runbook block on main since TASK-040 already holds the step, saying a later task builds the way to do it and, until then, to ask the lead for the exact line; SLICE-013's packet prohibited runbooks and built no way to do it | SLICE-014 (Now) | A planner-only way to set today's overall count (the `starts` column of TASK-056's day table) to 60, rehearsed on a test copy with VER-206's restore run, its runbook steps run in order. The runbook line stays as it is (it already names the step and the fallback; design v037 "Order of edits to shared files" allows no change to an existing line), so the packet changes no runbook; the lead gives the exact line in a restore (komy chose to leave the runbook lines as they are, Q-229 (a); design v040 changes no runbook). SLICE-014 is the natural place: it links RISK-213, and restore step (5), re-recording harm reports and findings, needs the harm pause this slice builds |
| T-086 review low finding 2: the fast turn-away at 60 stands before the input-validity check and `fast_verdict`, and no test covers an invalid form submitted at 60 | SLICE-014 (Now) | SLICE-014 adds the harm-pause turn-away at the head of the same fast-check order (design v037 flow 2 (d): harm pause, 60, 5, four calls); its packet proves the whole order with new tests, an invalid form at 60 and at a pause included, and changes no kept test |
| T-086 review low finding 3: TASK-056's AC1 test sets the per-plan cap to none rather than restoring it | SLICE-014 (Now), small fixes task (Q-227 (a)) | A change to a test merged with SLICE-013 is a kept-test change and needs the sponsor's allowance (ADR-018, VER-219), named in the packet |
| T-087: the opt-in 100-submit timed run in `tests/test_planner_task023.py` now fails at the per-address 5 (allowed by TASK-057's spec; the mixed run passes) | None (recorded) | No slice in Next or Later re-runs the opt-in timed runs (NFR-002 is not linked by SLICE-014 to SLICE-016). A packet that does so names the address change per submit as a kept-test change with the sponsor's allowance |
| T-087 tester note: `tests/test_planner_task057.py::test_ac5...` fails if run on 2027-01-12 East Africa Time (its made-up day equals that day) | SLICE-014 (Now), small fixes task (Q-227 (a)); Packet-watch until it merges | The small fixes task removes the clash, a kept-test change with the sponsor's allowance (ADR-018, VER-219). Until that task merges, the packet carries the rule the lead set in T-087: if a run on that day fails only there, rerun it the next day, unchanged, both runs recorded |
| T-087 review findings 11 and 12 (information): a front-door name lookup that times out leaves its thread running, so a hanging name service could pile up threads in a web process; the lookup's 5-second memory is keyed by the name only | SLICE-016 (production host) | Production's front door and name service are chosen with the host (SPIKE-006); the launch release's VER-203 front-door re-check also confirms the lookup answers at once there. Finding 12 is harmless: no action |
| T-088 review finding 1 (medium): two lasting refusal forms that differ only in a type or code that is not a plain identifier share one key, so the second is held back as a repeat for 24 hours (F-142 keys on the raw values) | SLICE-014 (Now), small fixes task (Q-227 (a)) | A planner-only fix in the alert code with new tests (FR-012, RISK-205, VER-030), keeping alert (c) whole or nothing as TASK-058 built it (ADR-025 (2)). Real Claude answers carry plain identifiers, so it matters only for an unusual answer; real answers are first seen in SLICE-015's VER-039 run |
| T-088 review finding 3 (low): alerts (a) and (b) judge only yesterday, so a day whose next day's sweeps never ran is never judged | None (named limit) | A sweep that stops is already alerted by the platform's job heartbeat; the limit is recorded with TASK-058's evidence. No rule changes |
| T-088 review finding 8 (information): the alert code's exception log writes the exception's own text; today only the kind is written, but a future exception holding a farmer's text would reach a log | SLICE-014 (Now), small fixes task (Q-227 (a)) | A planner-only change so the line names the kind only (RISK-201, BR-005); a packet that touches this code must keep the log free of farmer text anyway |
| T-088 lead carry: a sending of an alert by mail or SMS that hangs holds the farmer's request, because no send timeout is set (TASK-057's front-door alerts too) | SLICE-015 (Next), first building work (Q-228 (a), ADR-025); one launch step stays in SLICE-016 | Design v040 ADR-025: one added `EMAIL_TIMEOUT = 10` line at the end of `config/settings/base.py` (at most one comment line), with the sponsor's allowance (CON-001, ADR-015; it changes I-001's mail too), `apps/core/alerts.py` unchanged; the three request-path planner alerts whole or nothing, one send of a kind at a time and a 15-minute hold after a failed send in each web worker (ADR-025 (2), (2a)); proven by VER-221 (with VER-202's measure). Only email can hold a request (the text message is queued by the worker). RISK-229 accepted by komy 2026-12-30. VER-221's launch inspection on production's own environment (mail sender and `EMAIL_TIMEOUT`; worker, thread and timeout values) stays in SLICE-016 |
| T-088 lead carry: a missing Claude key or model setting on the real path ends every plan as "no answer", with no alert (c) and no startup refusal (lead's reading of FR-012, 2026-12-29) | SLICE-015 (Next) (Q-228 (a), ADR-014) | Design v040 ADR-014 adds the production refusals "Claude key missing" and "Claude model missing" (unset, empty or spaces only), proven by VER-204's added cases, names only on komy's page and in logs (data-owner approval 2026-12-30). A present but wrong key or model is RISK-230 (accepted 2026-12-30): alert (c) fires at the first request. The guided SLICE-016 check of these two settings is no longer needed |
| Production needs the trusted front-door setting too: with it unset the forwarded address is never read, so every visitor would share the front door's own count of 5 (TASK-057 delegated choice, TASK-060's setting line) | SLICE-015 (Next) for the refusal (Q-228 (a), ADR-014); SLICE-016 (rollout; VER-203 front-door re-check) for the value | ADR-014's refusal "front-door setting missing" (`NAKURU_PLANNER_FRONT_DOOR`) is built and proven with VER-204 in SLICE-015. The release that opens production still sets the value for production's own front door and proves it right with VER-203's production re-check (a wrong value is RISK-230) |
| T-089 review findings 1, 3, 4, 5 and tester note 6c: TASK-059's test takes its expected set-aside amounts from the shipped constants (1); scans the worker's whole log for tracebacks, which an unrelated worker error would fail (3); can leave a stopped process and port if the run is killed outright (4); evidence omits three prohibited paths and the "test that now covers it" column (5); does not pin that the settings value of the front door is unset (6c) | SLICE-014 (Now), small fixes task (Q-227 (a)) for 3, 4 and 6c; none for 1 and 5 | 3, 4 and 6c can make a later full-suite run fail for reasons that are not the code's, so the small fixes task fixes them, a kept-test change with the sponsor's allowance (ADR-018, VER-219); until it merges, SLICE-014's packet treats such a failure under its stop rules (S1). 1 and 5 are evidence wording only, closed by recording them |
| T-090: `sms_no_delivery_report` fires on the hosted test copy (its made-up phones send no receipts) | None (recorded) | Harmless on the test copy; the next hosted sitting's guide expects it |
| T-090: B1's exchange-rate line was not read back (deviation 3; no criterion needed it) | Execution (the next hosted sitting's guide) | The next sitting on the hosted copy reads komy's exchange-rate line from komy's page first |
| T-090 rehearsal note: whether the hosted copy's site name has an IPv6 record was checked yes or no before the limits (K7); production's front door may differ | SLICE-016 (production host) | Checked again on the production host with VER-203's re-check |
| The cleartext address in `evidence/T-044-colours/guide.md` (claude30) | The lead (data handling policy; komy as data-owner) | Outside this map and the slicer's write paths: the lead redacts it under the redaction rule. Removing it from the file does not remove it from git history; whether that matters is komy's as data-owner |
| A server address in cleartext in the execution repository's `docs/runbooks/droplet-deploy.md` (around line 174; T-090 senior-dev note) | The lead, as an owner-approved repository change outside any packet (komy as data-owner and sponsor) | It is a platform runbook, not one of I-002's shared files (design v037 lists only `docs/runbooks/restore.md`), so no I-002 packet can edit it; an owner-approved task, as T-053 and T-061 were, or I-001's owner, can. The same git-history point applies |
| Older items from earlier handovers (guide findings, late billed answer, restore reconcile room, late Confirm under a closed gate, TASK-022 low note, TASK-027 flake, token prices in the picture money fingerprint) | As placed under "SLICE-009 carry-overs" and "SLICE-012 carry-overs" | Unchanged; see the status note under "SLICE-012 carry-overs" |
| "ADR-006 retry" (listed among the older items of the 2026-12-29 handover) | SLICE-015 (VER-039 report wording); recorded | (revised 2026-12-30) Likely source found: ADR-006 allows "at most one retry for a short failure if 25 seconds remain and any `retry-after` fits", and the client as built makes none (`.agent-pipeline/tasks/T-060.md` Decisions log 2026-12-16: "ADR-006's optional one retry is not exercised; stated in the report"; T-088 AC2: "no request is retried (the client as built)"). Zero retries is within "at most one", so nothing is missing against ADR-006 and no slice changes it; SLICE-015's VER-039 report states, as SPIKE-011's did, that no short failure was retried. The handover names no record, so the lead confirms this is the item meant; if not, the lead names it and it is placed then |
| (design v040, designer's note) No deploy file sets `GUNICORN_CMD_ARGS` at c95909a: the 8 threads per web worker that ADR-025 (2a)'s bound and VER-202 rest on come from each copy's own environment (`--threads 8 --timeout 120` is the repository's value, read by the kept test `tests/test_planner_threads.py`) | SLICE-015 (VER-221 run); SLICE-016 (launch inspection) | SLICE-015's VER-221 repeated-fault step sets the value explicitly on its gunicorn server and records it read back from the running server; SLICE-016's launch inspection records production's own worker, thread and timeout values, and the switch stays off if they are not 2, 8 and 120 until VER-221 and VER-202 pass with them or the values are changed (ADR-025 (2a)). No slice adds the value to a deploy file (design v040 lists no `deploy/` edit) |
| (design v040, designer's note) No `EMAIL_HOST` is set in any `config/settings` file at c95909a, so production's mail server comes from Django's default or the environment, a platform matter | The lead, for I-001's owner and the production host choice (SPIKE-006); SLICE-016 | Whether alert mail reaches komy at all on production is the platform's mail setup, outside I-002's shared files; the lead passes the note to I-001 and SPIKE-006. VER-221's launch inspection records names and numbers only, never a host, user or password (data-owner approval 2026-12-30) |
| (review design-039 observation 1) `GUNICORN_CMD_ARGS` and `NAKURU_EMAIL_BACKEND` are environment values that can change without a release, so a later change would not trigger VER-221's launch inspection again (the design names "before the switch is first turned on and in any release that changes the mail sender") | Question 5 (architect), before SLICE-016's packet | Naming "any change to either value in production's environment" as a further trigger extends VER-221's stated triggers, so the slicer records it as a question rather than adding it; SLICE-016 carries the answer. Not a new risk (RISK-203, RISK-229 as accepted) |

(v022) Status of the rows above after SLICE-014: the rows placed in
SLICE-014 (Now) were built by TASK-061 and TASK-067 (restore step (4),
the fast-check order tests, T-086 finding 3, the T-087 date clash, T-088
findings 1 and 8, T-089 findings 3, 4 and 6c); the 2027-01-12 rerun rule
ends with TASK-061's merge. Question 5 is answered (Q-231 (a)): the
designer adds the further trigger before SLICE-016's packet. Every other
row stands where it is placed.

### SLICE-014 carry-overs
(v022) Each item is from `docs/handover-2027-01-01-slice014.md` "Carried
to the next planning step", with its source record in
`.agent-pipeline/tasks/T-091.md` to `T-098.md`. "Placed" names the slice,
the named limit, or the owner that carries it; nothing here changes a
requirement, decision or design choice, and none is accepted here. No
address, host name or setting value is copied into this map. "Small fixes
task" means SLICE-015's first task if komy answers question 6 (a); on (b)
each such row becomes a named limit under the flake rules in SLICE-015's
Packet-watch.

| Item | Placed | Why |
| --- | --- | --- |
| PR 80 point 1 (T-097 review info 8): a late picture whose row belongs to a newer attempt is counted "plan deleted" while the plan is still there | None (named limit) | TASK-067 AC5's condition is "a remake deletes its row"; when the remake re-uses the row nothing was deleted, and the evidence names the limit. It is a label on komy's count only: no farmer sees it and no money moves. No rule changes |
| PR 80 point 2: the test helper `reconciled` in `tests/test_planner_task067.py` would raise on the over-limit warning (never printed in those tests today) | SLICE-015, small fixes task (question 6) | The handover names it for a fix under an allowance ("K3 to fix"); a kept-test change needs the sponsor's allowance (ADR-018, VER-219). SLICE-015 changes the alert and mail paths, so a helper that raises on a warning line could fail a later run for a reason that is not the code's |
| T-095 review pass 2 finding 1 (low): a kill between the settle and the reply drop can leave the kept reply on a never-held plan row | None (named limit; the lead's ruling of 2027-01-01, T-095) | The key is on the plan's own row, is never shown and names no farmer, and the 30-day deletion removes the row (BR-005 holds). Residual under RISK-002's harm-pause treatment, owner komy as risk-owner; the lead names it with that residual |
| T-095 review pass 2 finding 4 (info): the picture pot's dated release writes no event (the Claude pot's does) | None (named limit) | An audit-trail asymmetry only: both pots keep the date and release alike, and the picture pot has no event ledger of that kind by design (ADR-019). No rule changes |
| The PR 78 point (Graphify P2; T-095 Decisions log): a request admitted before a harm report may still be running when a resume ends, and its result is not held | None (named limit; the lead's ruling, carried in TASK-065's spec and evidence) | It needs a reply later than the request budget plus 10 minutes after the report, and the notices and remakes still follow any finding that names the version it used (ADR-012). Residual under RISK-002, owner komy as risk-owner; the lead names it with that residual. A change would be a design change (Gate 4), not slice work |
| T-094 review info 3: `findings.history()` has no "table not yet made" tolerance, so komy's page would raise on a platform database still at an older migration (`named()`, the farmer path, has it) | SLICE-015, small fixes task (question 6) | SLICE-015's launch release is the first to carry migrations 0022 to 0026 beyond the test copies; a planner-only guard keeps komy's page working in the migrate window the release passes through. Planner code, new tests (ADR-012) |
| T-094 review info 4: while a pause is in force komy's page parses every shipped table file on each load, so a parse failure in any of them breaks the page, not only the finding form | SLICE-015, small fixes task (question 6) | SLICE-015 brings the real table files; a planner-only guard keeps komy's page, the place where komy pauses and resumes, open if one fails to parse. The startup and case-order checks (ADR-014, ADR-017) still refuse such a file on production; this only keeps the page readable |
| T-094 review info 5: every plan opening and Confirm reads all finding rows from the platform database | None (recorded) | Correct as built. SLICE-015's VER-221 uses VER-202's 2-second page measure on the launch release, which would show a cost on the farmer's path; no rule changes |
| T-098 review info 7: byte-identity of protected modules, `wording.json` "added entries only" and the migration rules are asserted in the evidence, not shown | None (evidence wording) | The slicer's read-only `git diff --numstat c95909a ec2f71a` shows `wording.json` 16 lines added and 0 removed and no protected path changed (see "Repository"); closed by recording it |
| T-098 review info 8: the end-to-end address search looks for the plain digest of each made-up address, not the keyed form the planner uses (T-080) | SLICE-015, small fixes task (question 6) | A cheap added search in a kept test (ADR-018, VER-219, BR-005): the literal search is the requirement and is clean, the keyed form closes the gap the reviewer named |
| Test to harden: `tests/test_planner_task061.py::test_ac4_an_interrupted_run_leaves_no_process_and_frees_the_port[twice]` (port already in use, Errno 98; one unchanged CI re-run on komy's answer) | SLICE-015, small fixes task (question 6); Packet-watch until it merges | Run in every full suite; SLICE-015's VER-221 adds real gunicorn servers on local ports, which makes a port clash likelier. Until the fix merges the packet carries a named re-run rule for this test (one unchanged re-run of the same head, both recorded) |
| Test to harden: `tests/test_planner_client.py::test_ac5_the_full_flow_makes_no_outbound_connection[error-sw]` (0.3-second budget for the stand-in; one unchanged CI re-run on komy's answer) | SLICE-015, small fixes task (question 6); Packet-watch until it merges | Its error case passes through alert (c), which ADR-025 wraps with the mail limit and hold in SLICE-015, so the test must be firm before that work lands. The no-outbound property itself must stay (CON-004, VER-205); only the timing budget is hardened. Until the fix merges, the same named re-run rule |
| Test to harden: the task056 AC1 test (`tests/test_planner_task056.py`) | SLICE-015, small fixes task (question 6) | The handover lists it among the tests to harden without a record line; TASK-061 AC3 fixed its cap restore, so the builder confirms the weakness meant with the lead first and, if none remains, records it closed |
| The stale closed-copy settings docstring (`tests/planner_closed_copy_settings.py`: "only the task059 run names this module", false since TASK-061; T-091 review low 1) | SLICE-015, small fixes task (question 6) | A wording-only change in a kept test helper, with the sponsor's allowance; SLICE-015's VER-039 closed copy and VER-221 runs reuse the closed-copy pattern, so the note should be true |
| Cleartext addresses: `evidence/T-044-colours/guide.md` (claude30) and `docs/runbooks/droplet-deploy.md` (execution repository) | The lead (data handling policy; komy as data-owner and sponsor) | As under "SLICE-013 carry-overs": outside this map and the slicer's write paths, and the runbook is a platform runbook no I-002 packet may edit (design v040 shared-files list). The git-history point stands |
| "SLICE-015 needs Q-228 answered first; Q-231 before the SLICE-016 (launch) packet" | Met (Q-228 (a), design v040); SLICE-016 (Q-231 (a)) | Q-228 (a)'s work is SLICE-015's first building work. Q-231 (a): the designer adds the further VER-221 trigger before SLICE-016's packet; SLICE-016 carries it |
| Older items from earlier handovers | As placed under "SLICE-009 carry-overs" to "SLICE-013 carry-overs" | Unchanged |

### The hosted step: TASK-032 (v017: folded into SLICE-012's one hosted sitting)
**v017.** The I-001 condition is gone (komy cancelled the 8-day test on
2026-12-21), so TASK-032 waits for nothing outside I-002. SLICE-012 needs
its own guided sitting on the hosted test copy anyway (SPIKE-005's log
inventory with picture addresses, VER-038's outbound check, VER-213's
picture switch-off), and every sitting means komy at the console and
tablet with a platform backup and a deploy. So TASK-032 runs inside that
one sitting, at SLICE-012's end:
- **One deploy.** The hosted test copy goes from 4aedfda (as last
  recorded) to main as it stands once SLICE-012's building tasks have
  merged: SLICE-010's tasks and restyle, SLICE-011's money work and
  TASK-040's runbook block, SLICE-017's check and komy's filed list
  entries, and SLICE-012. Since 4aedfda only planner paths and
  `docs/runbooks/restore.md` have changed on main (read-only,
  `git diff --name-only 4aedfda e9ba68d`, 2026-12-21), with six additive
  planner migrations (0010 to 0015) and SLICE-012's own. A platform backup
  proved readable comes first, as SLICE-011's rollout requires before its
  migrations.
- **TASK-032 keeps its id and its approved criteria** (handoff v042,
  AC1 to AC7: precondition checks and the deploy, no AI key and stand-in
  on, the log search, komy's readings of step 2 in both languages, the
  far-too-small fixture, the restyled drawing shown and printed in grey,
  delete-now and counts), carried into SLICE-012's packet and linked to
  SLICE-012 there, with only what the folding changes: the I-001
  precondition is removed, the deploy target is the head at the sitting,
  and komy sets the exchange rate on their planner page after the deploy
  and before the checks (no plan starts without a rate; handoff v044).
  Its owner checks remain SLICE-010's (FR-005, FR-006, FR-019, FR-022,
  VER-005, VER-006, VER-031, VER-034).
- **SLICE-012's hosted checks** run in the same sitting, as their own
  task in the packet (at most 7 criteria per task).
- **What komy gives up by folding.** komy and testers see step 2, the
  money limit and the new check on the hosted copy only after SLICE-012's
  building work, not now. Nothing else depends on the hosted copy being
  updated sooner: no building task reads it.
- **Drift.** There is none to assess for the folded step: the deploy
  target is the packet's own final head, reached only through the
  packet's own merges from its Base-sha, and any other merge is stop S7
  as usual.

*Kept for the record (v014 to v016):* komy chose on 2026-12-15 to start the picture budget now rather than wait
for this sitting (MANIFEST.md reopen of 2026-12-15T02:19:11Z). So TASK-032
keeps its id and its link to SLICE-010, and stands as its own small step
beside the Now slice. It is a guided sitting, not building work.
- **What it does.** The one guided sitting that puts SLICE-010 (the
  delivered tasks and the restyle) on the hosted test copy, with komy at
  the console and tablet, as handoff v042 described it; made-up data
  only, no AI key, the stand-ins answer.
- **When.** Only after I-001's 8-day test has ended and the I-001 lead has
  recorded that end, and with komy at the console. TASK-034 has merged and
  komy's reading is recorded (2026-12-15), so that is the only condition
  left. Until then nobody updates the hosted test copy from main or
  changes its settings, whatever merges to main meanwhile.
- **Does not block the Now slice.** No SLICE-011 task waits for it, and it
  waits for no SLICE-011 task. It is not a slice and holds no building
  work, so it does not count against the one-Now-slice limit; komy's
  2026-12-15 choice is the say-so v013 asked for.
- **Drift once SLICE-011 merges.** The sitting updates the hosted copy from
  main as main stands at the sitting, not from a fixed older commit. If
  SLICE-011 tasks have merged by then, main has moved past 6e2c3a8 and the
  sitting would also put that SLICE-011 work on the hosted copy. So,
  before the sitting, `pex.sh check-drift I-002` lists what changed since
  the recorded base, and the slicer assesses the changed paths as for any
  drift: merges made under SLICE-011's approved packet, each having passed
  its own checks, are expected and go on with SLICE-010 (a packet-only
  refresh: the step records main's commit at the sitting, readiness review
  and komy's re-authorization, never a silent new SHA); anything else (an
  I-001 merge, a platform fix, an owner-requested change) is assessed as
  drift in the usual way and the lead and komy decide. If the merged
  SLICE-011 work includes its database changes, the sitting takes the
  platform backup before them, as SLICE-011's rollout says. TASK-032's
  checks stay SLICE-010's; anything SLICE-011 adds to the hosted copy is
  checked by SLICE-011's own criteria. The other way round, the sitting
  changes only the hosted copy, never main, so it is not drift for
  SLICE-011's packet. (v016:) Main has since moved to 372a70f with
  SLICE-011's merges (pull requests 48 to 51) and the owner-approved
  T-061, T-064, T-067 and T-069 (pull requests 53 to 56), and SLICE-017's
  merges will follow; the same assessment covers them: T-061 to T-069
  were merged on komy's own word outside any packet, so they are drift
  for the slicer to assess, not packet work; SLICE-017's merges are
  checked by SLICE-017's own criteria. The sitting puts the check as main
  then holds it on the hosted copy, with whatever list entries komy has
  approved by then.

### The remaining SLICE-011 step: TASK-040 (v017: done)
**v017.** Merged as pull request 52 (e9ba68d) on 2026-12-21, after komy
cancelled I-001's 8-day test; nothing about it remains. The text below is
v016's, kept for the record.

Proposed, for komy's choice (see "Questions for komy"), on the v014
pattern of TASK-032:
- **What it is.** TASK-040 of handoff v044 (record T-059, pull request 52
  open, built, reviewed and tested; komy's AC4 reading recorded): after a
  platform restore the planner stays closed until komy's guided steps
  have put the Claude pot right, and those steps are the one added block
  in `docs/runbooks/restore.md` that design v024 (unchanged in v031)
  places after runbook step 4 and before step 5.
- **When.** It merges only after the I-001 lead has recorded the end of
  I-001's 8-day test, as komy authorized in v044. Nothing about it
  changed in v035 or v031.
- **Does not block the Now slice.** SLICE-017 neither waits for it nor
  changes anything it builds (the restore runbook block, the money
  step). It holds no
  new building work, so it does not count against the one-Now-slice
  limit, if komy agrees.
- **Drift.** Pull request 52 was branched before main moved to 372a70f;
  before its merge the branch is brought onto main as main then stands
  and re-checked by its own criteria, and `pex.sh check-drift I-002`
  lists what changed, assessed as for TASK-032.
- **Where its task detail lives.** TASK-040's acceptance criteria are
  handoff v044's, already approved by komy. The lead decides at Gate 6
  whether it is carried with its id as a separate, non-blocking step in
  SLICE-017's packet or given its own small packet when I-001's end is
  recorded; this map writes no new task detail for it.
- **SLICE-012 still waits for it.** SLICE-012's picture pot shares
  SLICE-011's money lock, so SLICE-012 starts only after TASK-040 has
  merged (v044 authorization), unchanged.
- **Where its task detail lives.** TASK-032's acceptance criteria are
  handoff v042's, already approved. The lead decides at Gate 6 whether it
  is carried with its id as a separate, non-blocking step in SLICE-011's
  packet (the v041 to v042 practice) or given its own small packet when
  I-001's end is recorded; this map writes no new task detail for it.

### SLICE-010 as sliced in v013 (kept for the record)
**SLICE-010 - A farmer confirms his step 1 and gets step 2: the full mini
business plan, the rent, lease or build comparison, the roadmap and our
own exact drawing (site plan and 3D-style house view), and he can read
what is kept and delete his plan himself. Starts with SPIKE-010, the
drawing sample komy judges.**

**Where SLICE-010 stood (v013).** Delivered under handoff v041 (approved
by komy 2026-12-13T06:45:21Z; invalidated by the 2026-12-14 reopen only
for the drawing's look):
- **Merged to main** in solaeg-art/kenya-poultry, each task as it passed
  (Q-178): TASK-033 house-parts table (pull request 38, record T-046),
  TASK-025 SPIKE-010 with komy's yes (pull request 39, T-045), TASK-026
  step 1 to v029 and the Hakuna wording (pull request 40, T-047), TASK-027
  step 2 money plan (pull request 41, T-048), TASK-028 comparison and
  roadmap (pull request 42, T-049), TASK-029 exact drawing and old drawing
  code removed (pull request 43, T-050), TASK-030 what we keep and delete
  now (pull request 44, T-051), TASK-031 slice proof (pull request 45,
  T-052). Evidence under `docs/evidence/` in the execution repository.
  These stay delivered; the new packet does not redo them.
- **Also on main:** T-053 (pull request 46, merged 2026-12-14 under komy's
  approval of its spec): step 2's printed boxes fit A4 and the English
  "their day" wording. It is not a v041 task; it touches only
  `apps/planner/`, `tests/` and `docs/evidence/`. Main is
  b44fb933731109dcdc0d7244db2e25c181125bea (see "Repository").
- **Still to do in SLICE-010:** (1) the **drawing restyle** (new work,
  design v022, ADR-011 (8)); (2) **TASK-032**, carried with its id: the one
  guided hosted sitting, which now also puts the restyle on the hosted test
  copy, and runs only after I-001's 8-day test has ended and that end is
  recorded.

**The drawing restyle (new work in SLICE-010, DEC-044 Option A).** At the
SLICE-010 sitting of 2026-12-14 komy accepted the drawing's details and
found its look not appealing. The restyle keeps every size, position and
rule of the delivered drawing and changes only its look, as ADR-011 (8)
fixes it: faces in colour and soft shading with the fill rule (8a);
corrugated roof, diamond mesh and block-course textures that are not sizes
(8b); timber only at corners, door frame, eave and ridge (8c); no-source
parts still dashed with no fill (8d); distinct greys in print (8e); the
tank and feed-bag symbols without size (8f); no birds, feeders or drinkers
(8g); bigger and bolder (8h: full content width, outlines at least 2 px,
timber at least 3 px, bold part names, labels at least 13 px at 360 px);
copying nothing (8i); inline, each drawing at most 300 KB (8j). It
includes:
- **The colour-fill fault fix (ADR-011 (8a)).** SPIKE-013's
  `.ol{fill:none}` stylesheet rule hid every face fill. A face's fill comes
  from its face style only; no outline, line or label style sets a fill.
- **Its checks (ADR-011 (7) (iv) to (xiv), added to VER-034's test, both
  languages, every existing VER-034 check unchanged):** geometry unchanged
  by the look (iv); only the allowed added objects (v); the fixed lines in
  the page's language (vi); no bird, feeder or drinker (vii); the fill in
  effect on every solid face is its tone, so the SPIKE-013 fault fails the
  test (viii); grey print, five face tones at least 10 apart, labels black
  on a white halo (ix); frame without spacing for the smallest and largest
  house of each type (x); textures defined once with a fixed tile size
  (xi); symbols the same size, with their line and no number (xii);
  no-source parts with fill none, no pattern, shading or timber (xiii);
  bigger and bolder at 360 px and in A4 print (xiv).
- **The full SPIKE-013 measured checks as must-pass, on every made-up test
  fixture** (design v022 approval, architect: "the full size, readability
  and grey-print checks become must-pass conditions of the building
  task"; ADR-011 (6)): on every made-up drawing fixture the build carries,
  at least SPIKE-013's mixed plan of three types, ADR-011 (7)'s fixtures
  (i) and (ii) and the smallest and largest house of each type, in English
  and Swahili, each
  drawing is at most 300 KB, no two labels overlap at a 360-pixel screen,
  a grey printout tells roof, side wall, end wall, dwarf wall and ground
  apart, and checks (7) (viii) to (xiv) hold. Any one failing fails the
  task; none is waived, sampled or left to judgement.
- **Three new wording lines for komy's reading** (design v022 "Questions
  for komy"; English proposed there, Swahili by the translator and checked
  by the lawyer like the other fixed lines; made-up and unapproved on test
  copies): `drawing.textures_material_only` ("Textures show the material
  only, not sizes or counts.", ADR-011 (8b)) and
  `drawing.symbol_not_to_scale` ("Symbol only, not to scale.", ADR-011
  (8f)), both drawn by the restyle; and `picture.band_not_your_size`
  ("Picture only: not your size or number of birds. Build from the
  measured drawing below.", ADR-022 (6) (B3)), which komy reads with the
  other two now and which is first shown on the page by SLICE-012's bold
  band. komy's reading of the three is recorded before the restyle merges
  (the Q-090 practice) or before TASK-032 under a recorded standing
  approval.

Why SLICE-010 stays Now: the restyle is SLICE-010's own drawing work
(design v022 "Changes in pass 021", delivery note), and the farmer's
outcome, "our exact drawing, the one to build from", is not finished
until komy finds it appealing enough. SLICE-011 follows as soon as the
restyle has merged (see "Next" and "Dependencies and decoupling"); it does
not wait for TASK-032.

Why now (v010, kept for the record): it is next in the order komy approved in v009 (design v017
"Rollout" step 3), it builds straight on SLICE-009's count, engine and
plan row now on main and on the hosted test copy, and it needs no new
account, no money pot (test copies spend nothing, both stand-ins) and no
picture work. Its first step is SPIKE-010: a drawing sample of the
smallest and largest house, shown to komy, with a yes or no. If no, the
design's fallback (fewer labels, a callout list) is tried and shown
again; if komy still says no, building stops and returns to Gate 3
(DEC-024) before any other SLICE-010 work. It also finishes what step 1
leaves for later: the houses and other places, the land line and the
replacement of the old drawing code. And because it extends the same
check, wording list and money labels to step 2, it is where the step 1
built under v026 is brought to v029 and v017 (the ordinal rule and its
allow-list, the refusal reason, the NFR-006 set, the label months and
weeks, and the step 1 flag placement), with the Swahili "Hakuna" wording
komy asked for (Q-179).

It stays one slice: step 2 without the drawing would tell farmers to
build from a drawing that is not there (FR-022 "the one to build from"),
and delete-now and the rights section belong with the first page that
holds a full plan. The packet splits it into several trace-linked tasks,
SPIKE-010's task first.

## Now
**SLICE-015 - Production refuses to open the planner while any launch
condition the code can see is broken; alert email can no longer hold a
farmer's page; the real tables, wordings, test set and read-through
material are ready; and komy reads the VER-039 report.**

Why now (v022): it is next in the order komy approved (v009 to v021) and
komy chose to plan the next stage on 2027-01-02
(user-turn:2027-01-02/Plan next stage). Its dependencies are met: SLICE-009
to SLICE-014 and SLICE-017 are on main (ec2f71a), SLICE-014's small fixes
task included (TASK-061, pull request 74, which ADR-025's request-path
rule builds on), and Q-228 is answered (a), design v040 holding its
additions. SLICE-014 is done, so the one Now place is free. Nothing in
requirements v041 or design v040 forces another order: SLICE-016 depends
on SLICE-015 and on the production host.

**What the slice holds** (its record below; nothing here is new to the
approved design):
- (on question 6 (a)) first, one small fixes task for the SLICE-014
  leftovers placed here under "SLICE-014 carry-overs": two tests hardened,
  one test helper and one docstring corrected, one keyed address search
  added, and two planner-only guards on komy's page (T-094 info 3 and 4);
  kept test lines only with the sponsor's allowance (ADR-018, VER-219);
- design v040's additions (Q-228 (a)), built before the VER-039 run:
  ADR-014's three new production refusals (VER-204's added cases) and
  ADR-025's mail time limit, request-path alerts whole or nothing and the
  per-worker 15-minute hold, with the one `config/settings/base.py` line
  under the sponsor's allowance (VER-221 automated part, VER-202);
- the other startup checks of ADR-014, launch-time writing in both
  databases on the first switch-on, the price refresh path (DEC-037), the
  real table files from the published evidence with komy's records, the
  arrangement setting and its sentences (ADR-008, DEC-011);
- the wording list made ready for launch (the money count's Swahili
  entries and SLICE-014's new lines among it; its fingerprint approved by
  komy), the NFR-006 set at its agreed size and the LP-P10 read-through
  material;
- last, the VER-039 run under DEC-042 Option A on a closed test copy with
  komy's per-run test key, and komy's dated record of reading its report.

**Verification.** VER-016, VER-020 (automated part), VER-023, VER-029,
VER-039, VER-204 (with the three new refusal cases), VER-205, VER-221
(automated part), VER-202, VER-013; with the small fixes task, VER-219.

**What komy does in SLICE-015, and only this** (everything else is
lead-approvable under the standing approval of 2026-12-21, which does not
cover money, keys, sittings, new risks or new Swahili lines):
1. **The sponsor's allowance** for the `config/settings/base.py` line
   (I-001's mail gets the same limit) and for any kept test line, the
   small fixes task's included.
2. **Approvals as owner of the records**: each real table version's
   fingerprint and source records, the wording list's fingerprint, and
   a reading of the new Swahili lines in one batch before they join main.
3. **The VER-039 key step**: a per-run key in a separate test workspace
   (spend limit about USD 20, about KES 1,200 expected), handed to the
   closed copy as a hidden setting from the tablet, deleted afterwards;
   then reading the report and recording, dated, that they have seen it
   (LP-P5), with Q-187 put to them then.
4. On question 7 only: whether the hosted test copy moves to the launch
   release in the same sitting.

**Decoupling inside the slice.** Every building task proves its part on
local and CI copies and merges to main as it passes; the refusals
(ADR-014) and the mail limit (ADR-025) can ship in either order. Only the
VER-039 run waits, by definition, for the check, lists, instructions and
slot list of the launch release.

### SLICE-015's tasks (for Gate 6; ids only, no task detail)
Gate 6 splits the slice into trace-linked tasks of 1 to 7 criteria each,
from requirements v041, design v040 and this map, with the base read then
(main ec2f71a at this map); it may split or renumber these:
- TASK-069 - the small fixes task (only on question 6 (a));
- TASK-070 - ADR-014's three new production refusals;
- TASK-071 - ADR-025's mail time limit, request-path alerts and hold,
  with the `config/settings/base.py` line;
- TASK-072 - the other startup checks and launch-time writing;
- TASK-073 - the price refresh path, the real table files and records,
  the arrangement setting and sentences;
- TASK-074 - the wording list, the NFR-006 set and the LP-P10 material;
- TASK-075 - the VER-039 run and report (komy's key step);
- TASK-076 - the hosted deploy of the launch release (only on question
  7 (a)).
The packet carries the TASK-027 flake rule and, until the small fixes
task merges, the two named re-run rules of "SLICE-014 carry-overs".

### SLICE-014 as Now in v021 (kept for the record)
**SLICE-014 - When a plan may have harmed someone, komy pauses the planner,
records what was found, and only corrected tables reach farmers after the
resume, with the Confirm-during-a-pause and held-result money rules.**

Why now (v021): it is next in the order komy approved (v009 to v020) and
komy chose to plan the next stage on 2026-12-29
(user-turn:2026-12-29/Plan next stage). Its dependencies, SLICE-010 to
SLICE-012, are met (step 2, the Claude pot and the picture pot are on main
since 973f784), and SLICE-013 is done, so the one Now place is free. It
needs no account, no key and no money: every check runs on test copies with
made-up data and both stand-ins (CON-004, VER-205). Nothing in requirements
v041 or design v037 forces another order: SLICE-015 depends on SLICE-014,
whose table-approval and pause items its startup checks complete.
(Revised 2026-12-30) Design v040 does not change this: its additions
(ADR-014's three refusals, ADR-025) are built in SLICE-015, not here
(see the header, point 2), and the parts of design v037 this slice cites
are unchanged in v040.

**What the slice holds** (its record below; requirements v041 FR-014 and
FR-017, design v037 ADR-012, ADR-007 (3), (3a), (4), ADR-019 and flows 3
and 9; nothing here is new to the approved design):
- komy's wrong-plan and harm reports recorded as counts on komy's page;
  from a harm report no Claude or picture request starts for a new plan, a
  step 2 or a remake, while farmers can still open their plans; the
  harm-pause turn-away first in the fast-check order (flow 2 (d)), counted
  toward neither daily limit (ADR-013);
- a running result held, the finding step, the three-step resume with
  "Finish resume" and its hourly retry, a table version found wrong
  blocking the resume until a corrected version is approved and released
  (ADR-012, FR-017);
- the notices and remakes, with pictures, at the farmer's next counted
  visit; remakes never limited by the daily limits (ADR-013 Context);
- the pause press and held-result money rules on both pots, the withdrawn
  Confirm of Q-174, and the design-014 finding-step scope and VER-220 (4)
  variant already carried in the record;
- komy's actions under the platform's form protection (VER-209);
- (v021, carried from SLICE-013) the way to set today's overall count to
  60 after a restore (design v037 "Rollback" step (4)), rehearsed with the
  runbook's steps in order on a test copy (VER-206, restore part), and the
  whole fast-check order proven with new tests, an invalid form at 60
  included (T-086 finding 2);
- (v021, komy's answer Q-227 (a)) one small task fixing what SLICE-013
  left in its alert code and tests (see "SLICE-013 carry-overs");
- (revised 2026-12-30, Q-230 (b)) no hosted sitting: the hosted test
  copy stays on c95909a.

**Verification.** VER-024, VER-029 (automated part), VER-206 (restore
part: steps (4) and (5)), VER-207 (harm pause; with the daily count, the
pause and remakes in one order), VER-208, VER-209, VER-220 (4), VER-013;
with the small fixes task, VER-030 (alert (c) forms) as well.

**What komy does in SLICE-014, and only this** (everything else is
lead-approvable under the standing approval of 2026-12-21, which does not
cover money, keys, sittings, new risks or new Swahili lines):
1. **One reading** of the slice's new Swahili lines (the pause message,
   the "figure since corrected" and "made under corrected figures"
   notices, any new line on komy's page), in one batch in chat, before
   they join main (Q-090, Q-177 practice).
2. **The sponsor's allowance** for any existing test line the slice must
   change (ADR-018, VER-219), named in the packet, the small fixes task's
   test lines included (komy chose the task, Q-227 (a)).
(Revised 2026-12-30) Questions 1 to 4 are answered (Q-227 to Q-230); no
sitting is part of this slice (Q-230 (b)).

**Decoupling inside the slice.** Every building task proves its part on
local and CI copies and merges to main as it passes. No verification of
the slice needs the hosted test copy, and komy chose no sitting for it
(Q-230 (b)): its merges reach the hosted copy only at the next sitting
that deploys main.

### SLICE-014's tasks under v021 (kept for the record; built as TASK-061 to TASK-068)
Gate 6 splits the slice into trace-linked tasks of 1 to 7 criteria each,
from requirements v041, design v037 and this map, with the base read then
(main c95909a at this map). The packet carries v054's start rule and flake
rule (TASK-027) and the 2027-01-12 rerun rule (see "SLICE-013
carry-overs") until the small fixes task removes that clash. (Revised
2026-12-30) The packet cites design v040 and holds the small fixes task
(Q-227 (a)) and no sitting task (Q-230 (b)).

### SLICE-013 as Now in v020 (kept for the record)
**SLICE-013 - Misuse is limited (60 new plans a day across Kenya, 5 from
one internet address), and komy is told at once when Claude refuses for a
lasting reason or too many plans fail.**

Why now (v020): it is next in the order komy approved (v009 to v019) and
komy chose it on 2026-12-27 (user-turn:2026-12-27/Plan SLICE-013). Its one
dependency, SLICE-011's locked step in which the overall 60 is counted, is
on main since e9ba68d, and SLICE-012 is done, so the one Now place is
free. It needs no account, no key and no money: test copies keep both
stand-ins (CON-004, VER-205). Nothing in requirements v041 or design
v037 forces another order: SLICE-014 depends on SLICE-010 to SLICE-012
(met) and could go first only if komy reorders; SLICE-015 depends on both
SLICE-013 and SLICE-014, whose items its startup checks complete.

**What the slice holds** (its record below; requirements v041 FR-012 and
FR-018, design v037 ADR-013, ADR-006, ADR-007 and the Alerts row of
"Integrations and public contracts"; nothing here is new to the approved design):
- the overall 60 checked early as a fast turn-away and re-checked and
  raised inside the one locked step, before both pots (ADR-013, ADR-007,
  ADR-019 unchanged);
- the per-address 5 in each web process's memory, keyed by the rightmost
  `X-Forwarded-For` entry only when the connection comes from the
  configured trusted front-door address, and the connection's own address
  otherwise; shown plus running starts; cleared at 00:00 EAT; never
  written to a table, file or log (DEC-015, ADR-013);
- a missing forwarded address from the front door logged without any
  address and alerted ("front-door address missing", ADR-013, design
  "Integrations and public contracts", Alerts row);
- the polite daily-limit message from the wording list (made up and
  unapproved on test copies; a new Swahili line goes to komy for reading
  before it joins main, the Q-090 and Q-177 practice), with Confirm,
  step 2 and earlier plans never limited;
- FR-012's refusal classes and alerts (a) to (c) through the existing
  alert function, counts only.

**Verification.** VER-021, VER-030, VER-207 (daily count), VER-013, and
VER-203: its automated part (8 submits at once from one address start at
most 5 requests; the rightmost entry only from the trusted front door; no
table, file or log holds the counts) on local and CI copies, and its
**hosted part** (two real addresses count separately; a forged header
counts under the real address) on the hosted test copy. The production
front-door re-check of VER-203 is SLICE-016's.

**What komy does in SLICE-013, and only this** (everything else is
lead-approvable under the standing approval of 2026-12-21, which does not
cover money, keys, sittings or the launch):
1. **One reading** of the slice's new Swahili lines (the daily-limit
   message, any new alert wording), in one batch in chat.
2. **The hosted VER-203 step**, which needs a guided step on the hosted
   test copy with komy at the console and tablet, including a deploy of
   main to it (the copy runs 973f784, which has none of this slice).
   Where that step sits is komy's choice as product owner (see "Questions
   for komy", question 1); a sitting is not covered by the standing
   approval.
3. The lead's two mentions with the packet (information, any change
   komy's choice): TASK-022's reviewer low note and the late Confirm under
   a closed picture gate (see "SLICE-012 carry-overs").

**Decoupling inside the slice.** Every building task proves its part on
local and CI copies and merges to main as it passes; none waits for the
hosted step. Only VER-203's hosted part waits for the hosted copy, and
the slice's farmer-visible outcome on the hosted copy waits for the same
deploy.

### SLICE-013's tasks (for Gate 6; outline only, no task detail)
Gate 6 splits the slice into trace-linked tasks of 1 to 7 criteria each,
from requirements v041, design v037 and this map, with the base read then
(main 973f784 at this map). The hosted part's place in the task order
follows komy's answer to question 1. The packet carries v053's start rule
and flake rule (see "SLICE-012 carry-overs", TASK-027).

### SLICE-012 as Now in v017 to v019 (kept for the record)
**SLICE-012 - A farmer gets up to 3 AI pictures with his step 2, the first
shown big directly above our exact drawing under a bold band saying it is
a picture only, not his size or number of birds; made by the background
worker from the gpt-image-2.6-flare model within a KES 10,000 monthly
picture budget that only pictures already running can pass, from a
request that sends no house size (Ruling B); pictures start and stop
exactly as the picture-company status record allows. Starts with SPIKE-012
on flare; ends with the one hosted sitting, which also carries TASK-032.**

Why now (v019): unchanged. The slice's building tasks TASK-048 to
TASK-053 are merged (main 139123d) and sitting A is done; only sitting B
was left when T-084 found the front door logging stopped-web requests.
The fix belongs to this slice's outcome (no link reaches a log, BR-005,
RISK-201) and must be on the hosted copy before TASK-054's log search, so
it is one more building task here, not a new slice.

Why now (v018): unchanged from v017. The return from T-076 changed the
picture model and the picture-money rules inside this slice, not its
outcome, order or precondition; nothing was built or merged for it yet
(main e9ba68d), so the slice restarts at SPIKE-012 with the prepared kit.

Why now (v017): it is next in the order komy approved (v013 to v016), and
its one building precondition is met: SLICE-011's money lock, which the
picture pot shares (DEC-044 Option A, design v022 "Changes in pass 021"),
is on main with TASK-040 (e9ba68d). SLICE-017 is done, so the one Now
place is free. Nothing in it waits for I-001 any more. It is the last
slice that adds a farmer-facing feature before the guard slices
(SLICE-013 to SLICE-015), and SLICE-013 and SLICE-014 both build on its
picture pot (the overall count is checked before both pots; the harm
pause acts on pictures), so it comes before them.

**What komy does in SLICE-012, and only this** (everything else is
lead-approvable under the standing approval of 2026-12-21):
1. **Sitting A, at the start (SPIKE-012):** create or open komy's OpenAI
   organization with prepaid credit (under USD 3 for the spike), a spike
   project with image rights only and a low spend limit, and a spike key
   handed to a closed spike copy as a hidden setting, never through chat,
   a file or a log, as SPIKE-011 did (`evidence/I002-TASK-035*`); then
   delete the key in the console, recorded (VER-205). In the same sitting
   komy reads the spike report: as risk-owner, the share of pictures
   showing a number, a size or a regular row of posts or rafters
   (RISK-227; numbers or bays above komy's tolerance go back to the
   risk-owner, not on with the slice), and, with a Swahili speaker komy
   trusts if wanted, whether the Swahili labels are spelled right in at
   least 4 of 5 pictures (Q-167: otherwise English labels, automatically).
   **(v018)** Status from T-076: komy has created the spike project
   "kenya-poultry-spike" and its key, saved as this cloud environment's
   network secret for `api.openai.com` (no file or process holds it), and
   said prepaid credit and the project spend limit are each under USD 3;
   the run kit is prepared and proven offline. What sitting A now holds,
   per design v036 "Spikes placed": the run on gpt-image-2.6-flare with
   `complexity` medium (DEC-046, Q-214); one gpt-image-2.6-sunburst
   comparison picture beside the first flare picture, read by komy
   separately, not a pass or fail (Q-215; moving to sunburst would be
   komy's decision as architect, then a money-settings change and a
   SPIKE-012 rerun, outside this slice); the report adds each picture's
   image output tokens and cost by `usage` against the about 1,650-token
   line, the returned `model` value, and whether failed or refused
   requests were billed. Then **komy confirms the picture hold** (the
   report's highest flare cost plus 10 per cent, in KES at their rate that
   day) **and the per-plan limit again** (KES 20, raised if needed so 3
   holds fit; Q-219, Q-220), as sponsor. If a picture uses more than about
   1,650 tokens, the limit and the KES 10,000 budget go back to komy as
   sponsor (DEC-041), or quality, size or `complexity` is lowered by a
   money-settings change; either is komy's, not the building team's. After
   the run komy deletes the key and removes the network secret, both
   recorded (VER-205).
2. **One reading of SLICE-012's new Swahili lines** (the Q-090 and Q-177
   practice: before the piece that adds them joins main), offered together
   in one batch in chat, not at a console.
3. **Sitting B, at the end:** the one guided hosted sitting with komy at
   the console and tablet: backup, deploy, exchange rate, TASK-032's
   SLICE-010 checks, SLICE-012's hosted checks and the picture-key
   rehearsal of VER-213.
(v018) One new money decision is komy's in this slice: the picture hold
and the per-plan limit confirmed together after SPIKE-012 (above). Test
copies still spend nothing (both stand-ins) and use the design's USD 0.043
(KES 6) placeholder hold until then; the KES 10,000 budget stays komy's
DEC-041 value. komy's confirmed hold and limit enter the money settings by
a money-settings change through the re-sizing step, which refuses
settings where 3 holds exceed the limit; this slice enters them when the
report is in before its last building task, and in any case the release
that makes the first real sending carries them (design v036 "Money
rules"). (v017 text:) No new money decision is needed beyond the spike credit: test copies
spend nothing (both stand-ins), and the KES 10,000 picture budget and KES
20 per plan are already komy's decision (DEC-041). The production OpenAI
key, its usage limit (about KES 12,500) and the zero-retention choice
belong to launch (SLICE-016, LP-P8), not here.

**Decoupling inside the slice.** Building does not wait for SPIKE-012's
report: it builds against the picture stand-in, and the spike's answer
sets only the output format, the compression value and the label language
(design "Delegated to implementation"), before the hosted sitting. If the
spike's answer is a stop (over 300 KB with no setting that fixes it, or
numbers or bays above komy's tolerance), the slice stops at that point
and returns to the risk-owner or Gate 4, as design "Spikes placed" says.
(v018) The stand-in returns settable made-up `model` and `usage` values
(ADR-022 (3)), so the version alert, settle from `usage`, the excess,
budget-pass, stop-all, automatic-recovery and one-rule paths are built and
proven offline with made-up costs and the placeholder hold, without the
spike. The spike's answer also sets the hold and limit komy confirms; over
the 1,650-token line it goes back to komy as sponsor, as above, and the
slice waits only for that decision, not for a design change. Choosing
sunburst instead of flare would be a design change returned through the
lead, never absorbed by the packet.

### SLICE-012's tasks under v019 (for Gate 6; ids only, no task detail)
- **Done, not redone:** TASK-047 (SPIKE-012, sitting A, 2026-12-21;
  evidence in claude30 `evidence/I002-TASK-047/`, no repository change);
  TASK-048 to TASK-053, merged as pull requests 63 to 68 (501bff4,
  1ff3f9e, 4e60b0a, 01ad49d, 0fec947, 139123d), each after its review,
  tester and CI, under komy's standing approval of 2026-12-21.
- **TASK-055 (new): the front-door log change.** `deploy/server/Caddyfile`
  and the one I-001 test line exactly as design v037 "Order of edits to
  shared files" states, with komy's allowance Q-224; proven on a local
  copy with the web process stopped (VER-201, design v037 "Front-door
  logs (T-084)"). It merges before sitting B.
- **TASK-032 and TASK-054 (sitting B), in that order, after TASK-055 has
  merged:** TASK-032's one deploy puts the final head, TASK-055 included,
  on the hosted copy before TASK-054's checks; TASK-054 AC2 and VER-201's
  hosted search then include requests made while the web process is
  stopped and expect 0 matches, and the running Caddy version is recorded
  (design v037 VER-201). Otherwise unchanged apart from their baseline
  references.
The building team's sitting guide drafts in claude30
`evidence/I002-TASK-032/` expect the head 139123d and the stopped-web
markers to be found; they are execution's to bring to the final head and
are not part of this map or the packet.

### SLICE-012's tasks under v018 (kept for the record)
Handoff v048 split SLICE-012 into TASK-047 to TASK-054 with TASK-032.
Gate 6 rewrites the packet from approved requirements v041, design v036
and this map, carrying the change only into the tasks it reaches and
keeping every other criterion as approved in v048:
- **TASK-047 (SPIKE-012):** the flare model, `complexity` medium, the
  sunburst comparison picture reported apart, tokens and cost by `usage`
  against the 1,650-token line, the returned `model`, billed failures,
  and the hold and limit put to komy (Q-219, Q-220); the T-076 kit and its
  offline proof are reused and brought to these points.
- **TASK-049 (picture pot):** the KES picture hold and the 3-holds check
  in the money settings and re-sizing step, the rate warning and its
  alert, the excess, budget-pass, stop-all and one-rule rules of "Money
  rules", and VER-037 as in v041 (heavier-picture fixture, returned-hold
  and charged-failure checks).
- **TASK-050 (request and connector):** the flare alias and `complexity`
  medium in money settings and request, no `safety_identifier`, `model`
  and `usage` recorded, the version, cost-above-most-cost and
  usage-missing alerts, the stand-in's settable values (VER-216 (8)).
- **TASK-051 (worker):** settle from `usage`, a picture with no `usage`
  stored at its hold as an estimate, the "over budget" failure with its
  automatic making once room returns or the month changes, and the
  "did not fit" rest release with the free-room retry (VER-216 (9)).
- **TASK-052 (page):** only where its fixed "could not be made now" line
  and its counted-visit retry meet the "over budget" reason and the
  free-room retry.
- **TASK-053 (end-to-end proof):** VER-037's v041 cases and a budget pass
  on the busy test copy with made-up costs above the hold.
- **TASK-048, TASK-054 and TASK-032:** unchanged apart from their
  baseline references.

### SLICE-017 as Now in v016 (kept for the record)
**SLICE-017 - Claude's explaining words reach the farmer when their only
ordinal is a timing next to a time word komy approved, or a phrase or step
opener komy approved; every other number, ordinal, listed word or promise
still withholds the whole text, the same way on every list.**

Why now (v016): SPIKE-011 showed that the check refuses most real Claude
replies, number and ordinal refusals first among them (T-065), and komy
chose the fixes B, C and D in that order (S13). B and C are on main
(T-069), with T-067's safe phrases before them; D, with the matching rule
that now binds every list, is what requirements v035 and design v031
approved on 2026-12-18. It needs no account, no key and no money (test
copies keep the stand-in), it depends on nothing that is still open, and
it must be in place before the VER-039 run measures the launch check
(SLICE-015). SLICE-011's one remaining step, TASK-040, waits for I-001
and does not touch the check, so the two run side by side if komy agrees
(see "Questions for komy"). SLICE-017 takes order 11, SLICE-011's place,
because it runs while SLICE-011's last step waits; no approved slice is
renumbered.

**What is already built and is not redone** (main 372a70f; see "Done",
"Built outside the packet"):
- the safe-phrase list and its use before the promise search only, the
  narrowed list entries and their NFR-006 guard texts (T-067, merge
  2b70b12), which is ADR-004 (4) as komy approved its wording (Q-197);
- the 13 allow-list entries komy approved with their pinned fingerprint,
  the allow-list matched only within one line, the instructions naming
  the everyday number traps, and their NFR-006 texts (T-069, merge
  372a70f), which is ADR-004 (3a) and FR-003's allow-list;
- the instructions already ask for no ordinal in any sense, which DEC-045
  Option A keeps (ADR-023 (2), ADR-006): no instruction change is built.

**What remains, and is the Now slice** (design v031 ADR-004 against the
check at 372a70f; the designer read 5703c28, whose check refuses every
ordinal outside a slot and lets the safe-phrase match cross a line
break): the one matching rule (3.0) for every list and every withholding
match; the safe-phrase match brought within one line (Q-202); the money
mark on slots (2); sentences and short forms (3.1); the letting-through
lists (3.2) with the ordinal-phrase list and step openers; the ordinal
find and judgement (3.3) with the fixed ordinal list and the fixed count
and share markers (Q-211); the trigger and laying-end list (3.4) with its
four-group gate and both languages read in every sentence (Q-212); the
reviewed lists as data (3b); the reason order, sub-reasons and what the
caller gets ("Outcome and reasons"); and the NFR-006 set and VER-003 tests
of v035. The new lists ship empty, so until komy approves entries a
farmer sees what he sees today, apart from the stricter refusals (3.0)
adds.

Before SLICE-017's packet (Gate 6): komy's choice on TASK-040 and the Now
slice (see "Questions for komy"). Nothing else is needed: no design
addition, no account, no key.

### SLICE-011 as Now in v014 and v015 (kept for the record)
**SLICE-011 - komy's Claude month never passes KES 25,000: money is kept
back for every step 2, released after 7 days if the farmer does not
confirm, and a late confirmer is checked at his press. Starts with
SPIKE-011 (real step 2 time and cost, on komy's Anthropic account).**

Why now (v014): its one building precondition in v013, SLICE-010's
restyle merged to main, is met (pull request 47, 2026-12-15), and komy
chose on 2026-12-15 to start the picture budget now instead of waiting for
SLICE-010's hosted sitting. The picture budget (SLICE-012) is checked
under this slice's money lock with the same 7-day clock, so SLICE-011
comes first; SLICE-012 follows straight after it. The slice's record
below is v013's, unchanged except its horizon and its met dependency.

Before SLICE-011's packet (Gate 6), as v013 already placed them (nothing
here is new):
- the small Gate 4 addition of the restore runbook to the shared-files
  list (Q-175 "Housekeeping": "small design addition for the restore
  guide before the SLICE-011 packet"): met in v015, design v024 "Order of
  edits to shared files" lists `docs/runbooks/restore.md` and "Rollback"
  states the block's place, order and proof;
- komy confirms design v017 "Notes for the lead" readings 59 (b) and
  59 (d) (SLICE-011 "Packet-watch"): met in v015, komy confirmed both on
  2026-12-15 (Q-196, receipt user-turn:2026-12-15/Confirm both
  (Recommended)), recorded in design v024 "Notes for the lead";
- SPIKE-011 needs komy's Anthropic organization and a spike key on a
  spike copy, set up just before it is needed (Q-175 "Accounts"); until
  its result, the design's estimated most-costs are used.

## Next
(v022:) SLICE-014 is done and SLICE-015 is Now (see "Now"); no slice is
Next, SLICE-016 stays Later. komy's own steps named in v017 below still
stand for SLICE-015 (now listed under "Now") and SLICE-016. Item 15 below
is kept for the order's record.

(v021:) SLICE-013 is done and SLICE-014 is Now (see "Now"); SLICE-015
stays Next, SLICE-016 Later. komy's own steps named in v017 below still
stand for SLICE-015 and SLICE-016. SLICE-013's hosted VER-203 step ran as
its own short sitting (Q-226, TASK-060), so nothing of SLICE-013 waits for
SLICE-015's VER-039 key sitting. If question 2 brings a design addition
(the mail-send timeout, or startup checks for the key, model and
front-door settings), its building lands in SLICE-015 or SLICE-016 as that
addition places it. (Revised 2026-12-30) It did (Q-228 (a), design v040):
SLICE-015 builds ADR-014's three new refusals and ADR-025 first, before
its VER-039 run; SLICE-016 keeps only VER-221's launch inspection and
VER-203's production front-door re-check of these items.

(v020:) SLICE-012 is done and SLICE-013 is Now (see "Now"); SLICE-014
and SLICE-015 stay Next in that order, SLICE-016 Later. komy's own steps
named in v017 below still stand for SLICE-014 to SLICE-016; SLICE-013's
hosted VER-203 step is now the Now slice's and its placement is komy's
question 1 (see "Questions for komy"). If komy chooses to carry it to
SLICE-015's VER-039 sitting, SLICE-015's record gains that step and a
deploy of main to the hosted copy; the VER-039 run itself still never
uses the hosted copy.

Ordered at outcome level, the order of v009 with SLICE-011 and SLICE-012
pulled straight after SLICE-010's drawing work (DEC-044 Option A, design
v022 "Changes in pass 021", delivery note); from v014 SLICE-011 is Now.
komy as product owner orders them; komy as delivery representative
confirms feasibility. (v016:) the order is unchanged. SLICE-017 is Now
beside SLICE-011's waiting TASK-040; SLICE-012 comes after both, since it
needs TASK-040 merged (shared money lock) and the one-Now-slice limit
holds it until SLICE-017 is done or komy reorders.

(v017:) SLICE-012 is Now; the order of what follows is unchanged. No
slice in Next waits for I-001. komy's own steps in them, named so that
each later packet can put them into as few sittings as possible (each
packet decides, with the lead):
- SLICE-013: the hosted-copy part of VER-203 (two real addresses count
  separately; a forged header counts under the real address) needs a
  guided hosted step. Proposed: done in the same sitting as SLICE-015's
  VER-039 key step (or whichever sitting komy has next), not a sitting of
  its own.
- SLICE-014: no hosted step is named in its record; komy's harm-pause
  actions are tested with made-up roles (VER-209).
- SLICE-015: komy's real-table approvals and wording-list approval, the
  VER-039 run's key (komy's Anthropic test workspace, a per-run key
  created and deleted from the tablet, about KES 1,200 of spend), and
  reading its report. Proposed: one sitting for the key and the report.
- SLICE-016 (Later): the production host, the production OpenAI key and
  usage limit, VER-213 on the production host, and the switch-on.

12. SLICE-012 is done (v020; see "Done"). Kept here for the order's
    record.
13. SLICE-013 is done (v021; see "Done"). Kept here for the order's
    record.
14. SLICE-014 is done (v022; see "Done"). Kept here for the order's
    record.
15. (v022: SLICE-015 is Now; see "Now". Its v021 outcome text is kept
    here for the order's record.) SLICE-015 - Production refuses to open the planner while any launch
    condition the code can see is broken, and the real tables, wordings,
    test set and read-through material are ready for the launch records;
    last, the VER-039 run measures how many real Claude replies the check
    would refuse, on a closed test copy with a per-run test key (DEC-042
    Option A), and komy records that they have seen the report; from
    v016 the report also names the list fingerprints, each refused
    ordinal's sub-reason and neighbouring word, and the shown ordinal
    timings against the tables, so komy can grow the lists.
    (Revised 2026-12-30, Q-228 (a)) Before the VER-039 run, SLICE-015
    also builds design v040's additions: production refuses the switch
    when the Claude key, the Claude model setting or the trusted
    front-door setting is missing (ADR-014, VER-204), and every alert
    email gives up after 10 silent seconds, the planner's request-path
    alerts whole or nothing with a 15-minute hold per web worker after a
    failed send (ADR-025, VER-221), the one `config/settings/base.py`
    line under the sponsor's allowance.

## Later
16. SLICE-016 - Launch: farmers in Kenya use the planner on the live
    website. Outcome: after LP-P3 to LP-P10 are recorded (VER-028), komy
    turns the production switch on, production writes the launch time
    (which starts the picture-company deadline), and within 7 days a small
    release copies it into the status record. Hypotheses it tests: the
    target of 20 step 2 plans a month (OUTCOME-001) is reachable; farmers
    read the money cases as estimates and a "not enough" plan as "do not
    build or borrow for this" (A-004, A-006, checked first by LP-P10);
    published sources are good enough for honest ranges until the vet and
    the fundi check the tables within 3 months (A-005, LC-1, LC-2). It
    cannot be scheduled until the production host is chosen (platform
    LP-1, SPIKE-006). (v020) It also carries three SLICE-012 items for the
    first real pictures (see "SLICE-012 carry-overs"): the big-flock
    picture check komy moved there, the re-sizing step for the picture
    money fingerprint, and the first bill comparison that reads any late
    billed answer. (v021) It also carries four launch checks left from
    SLICE-013 (see "SLICE-013 carry-overs"): the planner's trusted
    front-door setting set for production's own front door and proven by
    VER-203's re-check, with the name lookup answering at once there and
    the IPv6 question checked again; the Claude key and model settings
    shown to hold values (names only) before the switch-on; and the
    mail-send timeout, a named limit until a design addition lets a slice
    build it (question 2). (Revised 2026-12-30) With Q-228 (a) the key,
    model and front-door presence checks and the mail time limit are
    built in SLICE-015; SLICE-016 keeps VER-221's launch inspection
    (production's mail sender and `EMAIL_TIMEOUT`, web worker count,
    `GUNICORN_CMD_ARGS` thread and timeout values; switch off if they
    differ) and VER-203's production front-door re-check (the value right,
    not only present), with any further trigger for the inspection that
    question 5 brings. (v022) Question 5 is answered (Q-231 (a)): the
    designer adds the further trigger (a change of either value in
    production's environment repeats VER-221's launch inspection, the
    switch staying off until it passes) before SLICE-016's packet, and
    SLICE-016 carries it.

## Dependencies and decoupling
| Dependent slice | Depends on | Why | How to decouple |
| --- | --- | --- | --- |
| SLICE-009 (done) | SLICE-002's merged plumbing at 1756d3c | ADR-018 kept the plan row, link, sweep, redaction, switch, client, check parser and loader | Met: merged as pull requests 30 to 36 and on the hosted test copy since 2026-12-12 |
| SLICE-010 | SLICE-009 | Step 2 reads the same count, engine and plan row; Confirm extends step 1's page | Met: SLICE-009 is on main at the Base-sha 5407f99 |
| SLICE-010 drawing sample | The made-up house-parts table and the engine's stored part sizes (ADR-003 (9), ADR-024 (1a), Q-191) | ADR-011 (1): the drawing reads only stored engine outputs, so the sample needs them; Q-191 rules out example sizes | Met: TASK-033 (pull request 38) joined main with TASK-025's yes (pull request 39) |
| SLICE-010 drawing | SPIKE-010 (komy judges a drawing sample) | DEC-024 and ADR-011 hold only if the 3D-style view can be drawn legibly and komy finds it good enough | Met: komy's yes (TASK-025, T-045); the drawing is on main (TASK-029, pull request 43) |
| SLICE-010 drawing restyle | The delivered drawing on main at b44fb93 (TASK-029, TASK-031); design v022 ADR-011 (8), (8a), (7) (iv) to (xiv); SPIKE-013's re-sample, whose look komy found right on 2026-12-14 | The restyle changes only the look of shapes the delivered drawing already draws from stored numbers, so it builds on that code and its VER-034 test | Met: TASK-034 merged as pull request 47 (T-054) on 2026-12-15, main 6e2c3a8, after komy's look confirmation and reading |
| SLICE-010 merges to main | Each task passing its own checks, in task order | Q-178 (komy, 2026-12-12): merge as each task passes | Met: merged. Main merges do not change the hosted copy (v017: no I-001 condition remains, Q-175 answered again 2026-12-21) |
| SLICE-010 hosted step (TASK-032; v017: folded into SLICE-012's one hosted sitting) | SLICE-012's building tasks merged, and komy at the console (the restyle merged and komy's reading recorded: met 2026-12-15; the I-001 condition removed 2026-12-21) | One guided sitting with one backup and one deploy puts everything on main on the hosted copy, which SLICE-012's own hosted checks need anyway | Decoupled the other way if komy prefers: TASK-032 as its own sitting now, from main at e9ba68d, at the cost of one more sitting and a second deploy later for SLICE-012 (see "Questions for komy") |
| SLICE-011 | SLICE-010's drawing work: the restyle merged to main (not SLICE-010's hosted sitting) | The 7-day release keeps set-asides at the first Confirm press, and the late confirmer is checked at that press; the Confirm and step 2 it guards are on main since pull requests 41 to 45 | Met: pull request 47 merged 2026-12-15; komy made SLICE-011 Now at the 2026-12-15 Gate 5 return, with TASK-032 as its own step. The step 1 holds and set-asides could have shipped with SLICE-009; kept in order to build the ledger once against the real Confirm |
| SLICE-011 money settings | SPIKE-011 (real step 2 time and cost; komy's Anthropic organization and a spike key on a spike copy) | Most-costs, the backstop and the time budget | Build and verify with the design's estimated most-costs; real figures enter through the re-sizing step (flow 17) by SLICE-015 at the latest |
| SLICE-011 restore steps | The restore runbook `docs/runbooks/restore.md` on I-002's shared-files list with the planner's restore steps, their place and their order (design v024 "Deployment", "Order of edits to shared files", "Rollback", ADR-018); I-001 also changes the runbook (its reader hold and re-application steps, I-001 ADR-012) | Design "Rollback" steps (1) to (7) go into the runbook as I-002's own lines, and the order of the two initiatives' edits must be stated by the design, not read from ADR-015 by a packet | Met in design v024 (Q-175 answered (a), Gate 4 reopen of 2026-12-15, design-022 F-075 closed): one block of added lines only, inside the "## Restore" list after step 4 and directly before step 5 ("start the worker, then the web process"), no step renumbered and no existing or I-001 line removed, changed or moved; its first line turns the planner switch off or confirms it off, and planner steps (2) to (7) run after step 5 with the planner closed. If I-001's lines are at that point at the packet's Base-sha the block comes after them; otherwise whichever initiative merges second keeps the other's lines, the block staying before step 5's line. Proof, as "Rollback" states it: `git diff <Base-sha>` of the file shows added lines only, all in that one block, placed and first-lined as above. The packet takes all of this from the design and the Base-sha, never from its own reading of ADR-015 |
| SLICE-011 remaining step (TASK-040) | (v016) the recorded end of I-001's 8-day test | The runbook block was authorized to merge only after I-001's end | Met 2026-12-21: komy cancelled the test, which lifted the hold; merged as pull request 52, e9ba68d, after main was merged into its branch and CI passed there |
| SLICE-017 | The check as merged on main at 372a70f (T-067's safe phrases, T-069's allow-list, one-line allow-list rule and instruction passage) | ADR-004 (3a) and (4) as approved are already built there; the slice adds the rest of ADR-004 to the same check | Met: merged 2026-12-18 (pull requests 55 and 56). If main moves before Gate 6 (TASK-040, a fix), the packet records the base read then, never by substitution |
| SLICE-017 farmer-visible effect | komy's approval of list entries one by one: time words, ordinal phrases and step openers, the trigger and laying-end words of all four groups per language, short forms (FR-003's proposed first entries) | The time-word, ordinal-phrase and trigger lists ship empty, and no time word works in a language until all four trigger groups hold an approved entry (Q-207, Q-210) | Build and prove the rule with VER-003's made-up test list of the proposed first entries; real entries are data, filed by a later release with komy's approval reference and an NFR-006 rerun (ADR-004 (3b)); none blocks the slice |
| SLICE-017 real-reply effect | A real Claude run, which test copies never make (CON-004) | Whether real replies now pass more often is unproven offline; komy asked for "no more test" at T-069 | None inside the slice: the VER-039 run in SLICE-015 measures it on the launch release; a paid spike earlier would be komy's own request |
| SLICE-015 VER-039 run | The check, its reviewed lists (allow-list, time words, ordinal phrases, trigger and laying-end words with short forms, safe phrases; v016), the AI instructions and the slot list being those of the launch release, so SLICE-017 first; a closed test copy; komy's Anthropic organization and a separate test workspace and key | DEC-042 Option A and design v017 "Deployment" Keys, "Rollout" step 6 | None: the run measures the launch release, so it comes last before launch, and again after any later pre-launch change to those parts. The closed copy follows the spike-copy pattern SPIKE-011 first uses |
| SLICE-012 | SLICE-011 | The picture pot is checked under the same month-row lock as the Claude pot, with the same 7-day clock | Met 2026-12-21: SLICE-011 done, TASK-040 included (e9ba68d). One lock by design (design v022 "Changes in pass 021") |
| SLICE-012 big first picture and bold band | SLICE-010's restyled drawing on main | Picture 1 sits directly above the exact drawing, and the band line points the farmer to "the measured drawing below" (ADR-020 (5), ADR-023 (1)) | Met: the restyle merged 2026-12-15 (pull request 47); on test copies the stand-in picture fills picture 1's place (FR-026) |
| SLICE-012 picture settings | SPIKE-012 (an OpenAI spike key on a spike copy, under USD 3), run with the pass-021 instructions and the Ruling B request only; (v018) on gpt-image-2.6-flare with `complexity` medium, plus one sunburst comparison picture (DEC-046, Q-214, Q-215) | Picture size, format and whether labels are in Swahili or English (Q-167); the share of pictures showing a number, a size or a regular row of posts or rafters, reported to the risk-owner (RISK-227); (v018) tokens and cost by `usage`, the measured `model` version, whether failures are billed, and from them the picture hold and per-plan limit komy confirms (Q-219, Q-220) | Build against the picture stand-in with settable `model` and `usage` and the USD 0.043 placeholder hold; SPIKE-012's result sets the format, compression and label language before the slice's hosted check, and komy's confirmed hold and limit enter by a money-settings change; numbers or bays above the risk-owner's tolerance go back to the risk-owner, and more than about 1,650 tokens a picture goes back to komy as sponsor (DEC-041), not on with the slice |
| SLICE-012 hosted parts | The hosted test copy and komy's one guided sitting at the slice's end (v017: no I-001 window; TASK-032 runs in the same sitting) | SPIKE-005's log inventory repeated with picture addresses, VER-038's outbound check, VER-213's picture switch-off | Local parts do not wait; every building task merges before the sitting. Met 2026-12-27 (v020): sitting B ran on 973f784, TASK-032 and TASK-054 passed |
| SLICE-012 hosted log checks (TASK-054 AC2, VER-201's hosted search, TASK-032 AC3) (v019) | TASK-055, the front-door log change, merged to main and deployed to the hosted copy by TASK-032's one deploy in sitting B; komy's sponsor allowance Q-224 (met 2026-12-25) | While the web process is stopped Caddy logs each request it cannot pass on with its full address and the visitor's address (T-084); the search over the sitting, restarts included, can only find 0 matches once the three Caddyfile lines are running (design v037 "Front-door logs (T-084)") | None that keeps BR-005: running the sitting first and recording AC2 as not met was T-084's option (a), which komy did not choose; the status quo with an accepted risk cannot waive a requirement (design v037). TASK-055 needs no sitting and no account, so it adds one building task, not a sitting. Met (v020): merged as pull request 69 (973f784), deployed in sitting B; the search found 0 matches (K42) |
| SLICE-012 SPIKE-012 sitting | komy's OpenAI organization with prepaid credit (under USD 3) and a spike key, created and deleted by komy (Q-175 "Accounts: just before needed") | The spike needs a real picture call; test copies never hold a key (CON-004) | Building tasks use the picture stand-in and do not wait; only the format, compression and label-language values, the go-on decision on RISK-227 and (v018) komy's confirmed hold and limit wait for the report. (v018) Met in part per T-076: the spike project and key exist as the environment's network secret, credit and spend limit each under USD 3; komy deletes the key and removes the secret after the run |
| SLICE-013 (done) | SLICE-011 | The overall 60 is counted inside the one locked step | Met: SLICE-011 done, its locked step on main since e9ba68d (v020). The per-address 5 and the alerts (a) to (c) need no locked step. (v021) SLICE-013 merged as pull requests 70 to 73, main c95909a |
| SLICE-013 hosted VER-203 part (v020) | The hosted test copy running a main that holds SLICE-013's merged tasks (it runs 973f784), and komy at the console and tablet for a guided step | Two real addresses and a forged header can only be tried through the real front door (ADR-013, VER-203) | Building and the automated VER-203 part do not wait. The hosted part sits either at the slice's end, as a short sitting of its own, or in the next sitting komy has (SLICE-015's VER-039 key sitting), carried with its id as TASK-032 once was; komy's choice (question 1). Until it runs, VER-203's hosted part is open and the slice is not done. Met (v021): komy chose its own short sitting (Q-226); TASK-060 ran on 2026-12-29 on c95909a and passed |
| SLICE-014 | SLICE-010 to SLICE-012 | The harm pause stops step 2, pictures and remakes, and its money rules (Confirm during a pause, held result) act on both pots | None: the pause is defined over step 2, money and pictures. Met (v021): all three are on main (973f784 and since). (v022) SLICE-014 done: TASK-061 to TASK-068 merged, main ec2f71a |
| SLICE-014 restore count and turn-away order (v021) | SLICE-013's overall count on main (TASK-056's day table, c8a6964) and its fast-check order | Restore step (4) sets that count; the harm-pause turn-away stands before the 60 in the same order and counts toward neither limit | Met: SLICE-013 done, main c95909a. If the count's storage changes later, the restore way changes with it in the same packet. (v022) Built: TASK-067, pull request 80 |
| SLICE-014 small fixes task (v021, question 1) | komy's answer and, for test lines, the sponsor's allowance | The fixes change code and tests merged with SLICE-013 | Decoupled: the harm-pause tasks do not wait for it. Answer met (revised 2026-12-30): Q-227 (a), the task is built; the sponsor's allowance for its named test lines is given with the packet. (v022) Met: TASK-061 merged as pull request 74 under K2 |
| SLICE-015 mail limit and request-path alerts (ADR-025) (revised 2026-12-30) | SLICE-013's alert code on main (TASK-057, TASK-058) and SLICE-014's small fixes task merged (it changes alert (c)'s repeat key in the same code); the sponsor's allowance for the `config/settings/base.py` line (CON-001, ADR-015) | ADR-025 (2) and (2a) wrap the three request-path alerts SLICE-013 built; the small fixes task must keep alert (c) whole or nothing so ADR-025 (2a) builds on it | Order by slice (SLICE-014 before SLICE-015) removes the overlap; if komy reorders, either change can land first, since the repeat key and the hold are separate rules, and the second packet records the base it reads. The `EMAIL_TIMEOUT` line needs nothing from SLICE-014. (v022) Met: SLICE-013's alerts and TASK-061 (the repeat key) are on main at ec2f71a; the allowance for the line is asked with SLICE-015's packet |
| SLICE-015 three new refusals (ADR-014) (revised 2026-12-30) | The existing startup checks and komy's page (built in SLICE-009 to SLICE-012) | The refusals join the same switch and name their setting on the same page | Can ship alone: the three checks read the settings where the real Claude path and the address rule read them, planner code only, no shared file |
| SLICE-015 small fixes task (v022, question 6) | komy's answer to question 6 and, for kept test lines, the sponsor's allowance (ADR-018, VER-219) | The fixes change tests and planner code merged with SLICE-014 | Decoupled: the refusal, mail-limit and launch-record tasks do not wait for it; until it merges the two named re-run rules stand (Packet-watch). It should merge before the ADR-025 task changes alert (c)'s path, so the `[error-sw]` test is firm first; if it cannot, the ADR-025 task records the base it reads |
| SLICE-015 hosted deploy (v022, question 7) | komy's answer and a sitting with komy at the console and tablet; the launch release built | The hosted test copy runs c95909a; SLICE-014's migrations and harm pause have run only on local, CI and closed copies | Decoupled: no SLICE-015 verification needs the hosted copy (the VER-039 run never uses it). On (a) the deploy sits in the VER-039 key sitting; on (b) the copy waits and SLICE-016's rollout carries the first deploy of these migrations |
| SLICE-016 launch inspection (VER-221) and front-door re-check (VER-203) (revised 2026-12-30) | SLICE-015's ADR-025 and ADR-014 work merged and in the launch release; the production host and its environment (SPIKE-006) | The inspection reads production's own environment; the re-check needs the real front door | None: both need production's environment by definition |
| SLICE-015 | SLICE-009 to SLICE-014 and SLICE-017 | Startup checks cover every table, wording, setting and record the earlier slices add; the VER-039 run measures SLICE-017's check | A check can ship with the slice that adds its item; SLICE-015 then completes the set |
| SLICE-016 | SLICE-015; LP-P3 to LP-P10; the production host (platform LP-1, SPIKE-006) | VER-028 needs every record; VER-019 and VER-203 need the real host | None: launch is the integration point by definition |

## SLICE-009 - A farmer on a test copy types his land, budget and birds freely and gets an honest step 1
Owning-gate: 5
Links: OUTCOME-001, BR-001, BR-002, BR-003, BR-005, BR-008, BR-010, BR-013, BR-014, FR-001, FR-002, FR-003, FR-007, FR-009, FR-013, FR-015, FR-016, FR-019, FR-020, NFR-001, NFR-002, NFR-006, CON-001, CON-002, CON-003, CON-004, CON-005, CON-006, CON-007, RISK-001, RISK-002, RISK-003, RISK-004, RISK-005, RISK-007, RISK-010, RISK-011, RISK-012, RISK-013, RISK-014, RISK-016, RISK-019, RISK-201, RISK-203, RISK-207, RISK-208, RISK-219, RISK-220, RISK-223, RISK-224, ADR-001, ADR-002, ADR-003, ADR-004, ADR-005, ADR-006, ADR-014, ADR-015, ADR-016, ADR-017, ADR-018, ADR-023, ADR-024
Horizon: later
Order: 9
Done: yes - built and merged as TASK-017 to TASK-023 (pull requests 30 to 36, records T-036 to T-042) under handoff v037, main 5407f9989900c8fe609aaf5b4e06338b7452b819; TASK-024's guided sitting (T-043, `evidence/I002-TASK-024/sitting.md`) put 5407f99 on the hosted test copy on 2026-12-12 with the planner left on. Horizon reads later only because the toolkit has no done value; no packet will be written for this slice. The text below is the v009 record, kept unchanged as the description of what was built; its carry-overs are under "Done"
Actor-outcome: a farmer with no account, on a phone, on a test copy (local and CI first, then the hosted test copy as soon as the slice is built and checked, Q-176) opens the Swahili or English planner form, reads that it covers layers, broilers and improved kienyeji on deep litter only, types his land's length and width in metres or feet and his budget in KES, picks one, two or three bird types with a whole number of each, and answers water, power, warmth, ground, experience and, for each layer or kienyeji type, the flock start; only an empty or unreadable answer, no bird type, a bird number that is not whole or outside 20 to 5,000, or a fixed choice not on its list is named back, in one message with a heading line and one line per answer, never repeating his number, with no result, no plan row and no AI request; every other set of answers gets step 1, laid out by the planner: the houses for each type and the other places from the tables, whether they fit his land (all fit, some fit by one same-share cut, or far too small with the "not enough" top line, the two fixed lines and the plan for the birds he asked), whether his money is enough at the high end of the costs, and rough money figures in KES as dated ranges in a bad, typical and good case, all read from one month-by-month count over 36 months (first-year figure, when the setup money comes back with the back-to-stay months first and the dip sentence, the restock line, the loss and setup lines), an old price range flagged, the no-figure line if the cases fall out of order, the neutral "not planned" message on a table gap; honest advice when water or power is "none"; the warning, money warning, estimate line, structure note and county note on every step 1; Claude's words (the stand-in on every test copy) only in explaining sections whose numbers are named slots, any other number or listed phrase withholding the text; he keeps his private link as today; komy sees counts only; the old refusal machinery is gone and old test-copy plans are deleted.
Includes: Retirement (ADR-018, ADR-016 (5), DEC-025, DEC-031): the budget bands and their wording, the separate validator, its answer-limits copy, the drift checks, the refusal wording, the limits gate, their alert kinds and two counters (models dropped by an additive-then-drop migration as ADR-018 states), and the sweep's daily limits check are removed; every planner test removed or changed is named in the packet with the property it checked and the test that now covers it, with the sponsor's allowance, and tests of kept parts are never removed (VER-219, RISK-223, CON-001). Kept unchanged in behaviour, with their tests unchanged (ADR-018): the planner database, router and grants, the plan row keyed by the token hash with no identity column, the hourly sweep and stopped-attempt clearing, log redaction and the always-200 answers, cookie-free pages, the link, open and help addresses, the production switch, the four-call limit and outcome counts, the Claude client and stand-in, the check's section and slot parsing and number reader, the wording-list mechanism, the CSV loader and fingerprints, the front-page link, tab and ADR-015's fit blocks. Form and checks (ADR-016, DEC-031): exactly FR-001's fields, the 20 to 5,000 range read once from the bird table the engine reads, the storage bound only for column fit, one invalid-input count and nothing else stored. Engine (ADR-024): per type houses (one house per type, or several of the largest size), the other places, the stated layout on the land, how-much-fits case 1, 2 or 3 with one same-share cut and the 20-bird floor, water and power "none" rows (FR-015), the four extra answers only through table rows per answer and type (FR-016). Tables (ADR-003, DEC-037): made-up values for the three types, money, prices and the flock cycle in the new record format, each version with a made-up source record per value and a made-up approval by fingerprint, marked unchecked on test copies; loaded through the kept loader. Money count (ADR-017, DEC-022): exact decimals, three cases, the cycle komy chose, money needed counting the day-0 purchase, every figure, line and label read from the count; the build carries every worked example and pinned line of VER-214 and the case-order test of VER-215, a case-order failure showing the no-figure line, counted and alerted as a table error through the existing alert function. Step 1 page (ADR-023, DEC-033): the planner lays out every number and fixed line, Claude writes only explaining sections with named slots; the check (ADR-004, DEC-007) gets the new slot and phrase lists, and the NFR-006 test set in the build at a starting size covers the new money, promise and advice texts per language and fails the build when it fails (VER-023 automated part). Wording list: made-up English and Swahili entries for the form, the FR-009 lines, the top line and the two "not enough" lines, the restock, dip, payback, loss and setup templates, the no-figure line and the old-range flag, all unapproved on test copies; komy reads the new Swahili lines before merge (the Q-090 practice). Notice: the existing notice block stays, with its wording entries brought to the new answer set (the picture-company line arrives with SLICE-012). Claude client (ADR-006, DEC-012): only the allowed fields of the new input set and the table numbers go in the request (FR-007), stand-in only, no key on any test copy, 90-second budget, four-call limit unchanged. Data: plan rows hold the new answer shape and the count outputs with the table versions used; the release that brings the new form deletes every plan on test copies (ADR-018), the planner database keeps no backup (ADR-002). komy's planner page: counts only (requested, withheld, not made, invalid inputs, table errors), no plan listed (FR-013, ADR-001). Observability: plan time as today, alerts counts only, nothing typed by a farmer in any log (RISK-201). Verification: VER-001, VER-002, VER-003, VER-004 (unchanged link and visit rules on the new plans), VER-007, VER-009, VER-010 (form and step 1 page), VER-011 (step 1), VER-012 (unchanged), VER-013, VER-014, VER-022, VER-023 (automated part), VER-025, VER-026 (step 1), VER-027, VER-031 (top line and lines, the drawing part is SLICE-010), VER-032 (step 1 figures), VER-201 (kept, re-run), VER-205, VER-211 (switch off: shared pages as at the Base-sha), VER-214, VER-215, VER-219. Rollout: local and CI first; each task merged to main as it passes (Q-176); the hosted test copy gets it in one guided sitting with komy as soon as the slice is built and checked, I-001's stopped 8-day test restarting after that deploy, with the planner left on (v018) and the old plans deleted by the release; production receives it with the switch off (DEC-016). Rollback: the switch off hides the planner at once; redeploying the previous image is possible but brings back refusals komy no longer wants, so the path is forward (ADR-018 Reversibility); dropping the test copies' plans loses only made-up plans.
Carries: The table gap and case-order paths (ADR-017 (10), RISK-220) are tested with made-up tables built to fail, since approved tables should not produce them. Q-164 (a) (ready-to-lay lag 0 weeks), Q-165 (a) and (b) (dip sentence and restock line) and the pinned VER-214 lines are built as approved in v026, the build's pinned fixture lines guarding the wording entries (ADR-023 (6)).
Packet-watch: Every removed or changed planner test at the base is listed by name with its sponsor allowance, and any change to a test outside `apps/planner`'s own tests stops the slice (CON-001). No template, style, URL or deploy file outside the planner changes (design "Order of edits to shared files"); the front-page link and tab are unchanged, and VER-211's switch-off comparison is re-run because the planner's own pages change. If a requirement cannot be met inside ADR-016, ADR-017, ADR-023 or ADR-024 as written, building stops and returns to planning.
Dependencies: SLICE-002's plumbing merged at 1756d3c; for the hosted deploy, every SLICE-009 task merged and komy's Swahili reading recorded (no I-001 precondition, Q-176)
Not-applicable: RISK-008 - the materials list is part of step 2, SLICE-010; RISK-009 - nothing real leaves a test copy, and the inventory exception, Anthropic's terms and the lawyer's transfer check are SLICE-012, SLICE-015 and SLICE-016; RISK-015 - test copies send nothing to Anthropic, and the keeping arrangement is recorded in SLICE-015 and SLICE-016; RISK-202 - the production host is SLICE-016; RISK-205 - the refusal classes and alert (c) are SLICE-013; RISK-210 - harm pauses and corrected-table releases are SLICE-014; RISK-211 - no money ledger exists before SLICE-011; RISK-212 - remakes are SLICE-014; RISK-213 - the planner stays closed in production, and the production repair steps arrive with the money in SLICE-011; RISK-216 - pictures are SLICE-012; RISK-227 - added by design v022 after this slice was done, and pictures are SLICE-012; RISK-228 - added by design v036 after this slice was done; it is about the picture model, and pictures are SLICE-012; ADR-007 - the Claude pot is SLICE-011, and test copies spend nothing; ADR-008 - the Anthropic sentence and its arrangement setting are unchanged, and the production match check is SLICE-015; ADR-009 - the rights section and delete-now are SLICE-010; ADR-010 - the inventory exception is SLICE-012; ADR-011 - step 1 has no drawing, the drawing is SLICE-010; ADR-012 - the harm pause is SLICE-014; ADR-013 - daily limits are SLICE-013; ADR-019 - the picture pot is SLICE-012; ADR-020 - pictures are SLICE-012; ADR-021 - the status record is SLICE-012; ADR-022 - the picture connector is SLICE-012; ADR-025 - (design v040) added after this slice was done; the mail time limit and the request-path alert rules are built in SLICE-015 and change nothing this slice delivered; RISK-229 - its treatment (ADR-025) is built in SLICE-015

## SLICE-010 - A farmer confirms his step 1 and gets step 2 with our exact drawing, and can delete his plan himself
Owning-gate: 5
Links: OUTCOME-001, BR-001, BR-002, BR-003, BR-004, BR-005, BR-010, BR-014, BR-015, FR-001, FR-003, FR-004, FR-005, FR-006, FR-010, FR-016, FR-019, FR-020, FR-021, FR-022, NFR-001, NFR-002, NFR-003, NFR-006, CON-001, CON-002, CON-004, CON-005, CON-007, RISK-001, RISK-002, RISK-003, RISK-004, RISK-005, RISK-007, RISK-008, RISK-010, RISK-011, RISK-012, RISK-013, RISK-016, RISK-018, RISK-019, RISK-201, RISK-203, RISK-208, RISK-219, RISK-220, RISK-223, RISK-224, ADR-001, ADR-002, ADR-003, ADR-004, ADR-005, ADR-006, ADR-009, ADR-011, ADR-014, ADR-016, ADR-017, ADR-018, ADR-023, ADR-024
Horizon: later
Order: 10
Delivered: TASK-033 and TASK-025 to TASK-031 merged to main as pull requests 38 to 45 (records T-045 to T-052) under handoff v041; T-053 (pull request 46, owner-approved print and wording fix); TASK-034, the drawing restyle, merged as pull request 47 (record T-054) under handoff v042 on 2026-12-15, after komy's look confirmation and reading of the three new lines; main 6e2c3a806a7227d79af5c8a7b640e1758f9d2e30 in solaeg-art/kenya-poultry. The building work is complete and is not redone. Horizon reads later only because the toolkit has no done value and the one remaining piece is not building work. Remaining: TASK-032, the hosted sitting; from v017 folded into SLICE-012's one hosted sitting, with no I-001 condition (see "Done", "The hosted step: TASK-032")
Actor-outcome: a farmer holding a step 1 presses "Confirm" and gets step 2: setup and running costs item by item, income and profit per month per type and in total, the first-year figure and the payback line for the whole plan, restock lines, the rent a ready-built house, lease land and build, or build on own land comparison, the roadmap per type, and our own exact labelled drawing (a scaled site plan of his land and a 3D-style view of each house with the parts named and their overall sizes, no structural figure; coloured and textured, bigger and bolder, readable at 360 pixels and in grey print, with no birds, feeders or drinkers and no post or rafter spacing), which says it is the one to build from; every page and the printed form carry the warning, money warning, estimate line, structure note, county note and the materials label; Confirm counts as a visit, a second press while it is being written gets the busy message; the plan page shows "What we keep" and "Delete my plan now", which removes the plan at once; komy's monthly count of step 2 plans counts each plan once and survives deletion.
Includes: SPIKE-010 first (design "Spikes placed"): a drawing sample of the smallest and largest house under 300 KB with no overlapping labels at 360 pixels, shown to komy; yes or no, with the design's fallback and the stop to Gate 3 (DEC-024) if they still say no (done: komy said yes, TASK-025). Its proof uses all seven size labels (eave, ridge and dwarf-wall heights, door width and height, footbath length and width) on the smallest house, plus one view with a dashed not-to-scale part (design v020 note for the slicer). Its input step (design v020, Q-191): the made-up house-parts table linked to the house table, keyed by type and width, with those seven items, low, typical and high ends, a `use` column and its own made-up source and approval records (ADR-003 (9)); the loader refuses any other item, and the build fails, and loading refuses the version at startup, when a width the house table can give lacks a row for an item, when a version's stored heights are out of the order dwarf wall < door top < eave < ridge, or when a no-source height's placeholder has no room (ADR-003 (9), ADR-011 (3a)); the engine stores each house design's overall size and part sizes at the end the `use` column names, a "no source" part as "no source", with the table versions used (ADR-024 (1a), (8)). This input step joins main only with SPIKE-010's yes, so nothing of the slice joins main before it. Plan states step 1, confirming and step 2 with the running attempt and its 5-minute limit; the check on every step 2 text including the roadmap's medicine, vaccine and dose lists (VER-003, VER-005); the drawing as inline SVG from the plan's stored engine outputs only (ADR-011 (1), CON-005, VER-015, VER-034) measured for page weight (NFR-001), a part stored as "no source" drawn by ADR-011 (3a)'s fixed rule (dashed outline and dependent edges, no dimension line, no number, labelled with its part name and the new wording entry `drawing.part_not_to_scale`, its extent the fixed placeholder; Q-192), with ADR-011 (7)'s made-up fixtures (i) to (iii) and a made-up case refusing a fully sourced version whose stored heights are out of order, a door as high as the eave included (design-020 observation); materials quantities worked from the same stored house-parts values, a materials figure that needs a no-source part showing the no-figure line, tested together with the drawing on such a part (ADR-024 (1a), ADR-003 (9)); the comparison from the same count (FR-021, VER-033); the drawing for the birds asked on a far-too-small plan (VER-031 drawing part); rights section and delete-now (ADR-009, DEC-014), a running request for a deleted plan discarding its result; the step 2 count raised once per plan (FR-010, VER-018). The four extra answers on step 2 (FR-016's step 2 part, FR-005 "reflects the four extra answers", readiness-034 F-108, komy "Add them to SLICE-010"): the experience answer changes only the roadmap's wording and learning steps, never a number; for day-old chicks, or young birds with power "none", the brooding corner, the warmth method and how long it lasts come only from the tables; no warmth method the tables do not name appears, and a Claude reply naming one is withheld (VER-027 step 2 part, RISK-013, ADR-004 (4)). Step 2's dated ranges per v029 FR-020 and FR-019 (Q-183): on screen and printed, the "not enough" top line's money range carries "Last checked in [month]" next to it and the old-figure flag when more than 6 whole months old (ADR-023 (1), (5)). Step 1 and the check brought to v029 and v017 (the packet's planner compares the code at 5407f99 with each point and changes only what differs, naming every test changed with its allowance): the check refuses ordinals in English and Swahili in any sense and expressions built on one, with no step-number exception inside Claude's text, keeps a reviewed allow-list of fixed expressions that state no amount ("mara moja"), and returns its refusal reason, a layout that does not parse first in the fixed reason order (FR-003, ADR-004 (3), (3a), Q-184, Q-185); the AI instructions ask for no ordinals (ADR-023 (2), ADR-006); the NFR-006 set rebuilt for v029, with its borderline bad texts and good texts carrying fixed expressions in both languages, applied to step 1 and step 2 texts (VER-003, VER-023 automated part); profit labels give the month, or for broilers the week, in which the typical first sales fall, counting week 1 as days 1 to 7 and month 1 alike from the first birds' arrival (layers month 5, kienyeji month 6, broilers week 6), kept apart from the restock month (ADR-017 (13), VER-214 (7), Q-181, Q-188, Q-189); on step 1 the "not enough" top line's range has neither month nor flag, both shown once with the same range in the budget check (FR-020, VER-032, including its old step 1 money-short fixture); NFR-002's step 1 timing keeps the cut-plan submits TASK-023 already includes. The Swahili "Hakuna" wording (Q-179): the Swahili entries for the water and power lists' "Hakuna" choices change so the two cannot be mixed up, through the wording list komy reads before the hosted sitting; the form's fields, order, values and checks stay as built (FR-001, ADR-016). **The drawing restyle (design v022, DEC-044 Option A; new work after the delivered tasks):** the look of ADR-011 (8) to (8j) on the delivered site plan and house views, changing no size, position or dimension and adding no input to ADR-011 (1); the colour-fill fault fix (ADR-011 (8a): a face's fill comes from its face style only, no outline, line or label style sets a fill; SPIKE-013's `.ol{fill:none}` fault); VER-034's test gains ADR-011 (7) (iv) to (xiv) over the same fixtures in both languages, every existing VER-034 check unchanged; **must-pass, on every made-up drawing fixture the build carries** (at least SPIKE-013's mixed plan of three types, ADR-011 (7)'s fixtures (i) and (ii), and the smallest and largest house of each type), in English and Swahili: each drawing at most 300 KB, no label overlap at a 360-pixel screen, a grey printout that tells roof, side wall, end wall, dwarf wall and ground apart, and checks (7) (viii) to (xiv); any failure fails the task, and one that cannot be met returns to Gate 3 (ADR-011 (6)); the three new wording lines (`drawing.textures_material_only`, `drawing.symbol_not_to_scale`, `picture.band_not_your_size`) go to komy for reading in English and Swahili, made-up and unapproved on test copies, the two drawing lines drawn by the restyle and the band line first shown by SLICE-012; page weight (NFR-001) and the 360-pixel and A4 layout re-measured on the restyled step 2 page; the restyle on test copies draws no picture and needs none (the big picture is SLICE-012). Verification: VER-003, VER-004, VER-005, VER-006 (delete-now), VER-010 (step 2 and drawing), VER-011 (step 2), VER-015, VER-018, VER-023 (automated part), VER-026 (step 2, screen and print), VER-027 (step 2 part: the roadmap), VER-031, VER-032 (step 1 money-short fixtures and step 2), VER-033, VER-034 (with (7) (iv) to (xiv) for the restyle), VER-202, VER-214 (7). VER-039 is not run here: it measures the launch release and belongs to SLICE-015. Rollout and rollback: as SLICE-009; made-up plans only; local and CI first; each task merged to main as it passes (Q-178); the hosted copy in one guided sitting, TASK-032 (carried; v017: in SLICE-012's one hosted sitting, with no I-001 condition), putting the delivered tasks and the restyle on it together; production receives it with the switch off (DEC-016); the switch off hides the planner at once; the restyle stores no data, so going back to the delivered look is a code revert (ADR-011 Reversibility).
Carries: RISK-018 (linked from v013, since ADR-011 links it in design v022): the restyled drawing stays the exact one to build from, with its own fixed lines, so the big AI picture SLICE-012 puts above it has a measured drawing to point to; the picture side of RISK-018 is SLICE-012's. From SLICE-009 (see "Done", "SLICE-009 carry-overs"): step 2 and the drawing show the houses and other places that step 1 leaves out, and the land line arrives with the drawing (komy, 2026-12-12); the old drawing code kept by TASK-023 is replaced, and every old drawing test removed or changed is named with the property it checked, the test that now covers it and the sponsor's allowance (ADR-018, VER-219, RISK-223). The number rule is settled in v029 (Q-180, Q-184, Q-185) and the Hakuna wording rides here (Q-179). Design v017's "once" and "at once" reading (ADR-004 (3a)) is decided in the allow-list review, and the NFR-006 set then holds an English case of that decision.
Packet-watch: the new public POST addresses (confirm, delete) answer the 200 "not available" page with the switch off and post the token in the body, like the kept addresses (ADR-005, ADR-014). Step 2's fixed cost lines (for example a county business permit) must pass the existing no-fee and money-path build checks unchanged (CON-002). Any planner test changed is named with its allowance as in SLICE-009. No template, style, URL or deploy file outside the planner changes; VER-211's switch-off comparison is re-run because the planner's pages change. The restyle's packet names every existing drawing test it changes with the property it checked and the test that now covers it (ADR-018, VER-219, RISK-223); a measured check is never loosened to pass. Main has moved from MANIFEST.md's Base-sha 4aedfda to b44fb93 by handoff v041's own merges (pull requests 38 to 45) and T-053 (pull request 46, outside v041); Gate 6 assesses that drift and records the new base before the packet is approved.
Dependencies: SLICE-009 (done, on main since 5407f99); SPIKE-010's yes (met); for the restyle, the delivered drawing on main at b44fb93 (met: merged as pull request 47); for TASK-032, the restyle merged and komy's reading recorded (met 2026-12-15), SLICE-012's building tasks merged (v017: TASK-032 runs in SLICE-012's one hosted sitting; the I-001 condition was removed when komy cancelled the 8-day test on 2026-12-21), with komy at the console
Not-applicable: NFR-004 - links and tokens are made as in SLICE-002, unchanged, and picture keys are SLICE-012; RISK-009 - nothing real leaves a test copy, and the transfer records are SLICE-015 and SLICE-016; RISK-014 - no new store, delete-now uses the planner database as built; RISK-202 - the production host is SLICE-016; RISK-205 - the refusal classes and alert (c) are SLICE-013; RISK-207 - no shared file is edited in this slice; RISK-210 - harm pauses and corrected-table releases are SLICE-014; RISK-211 - set-asides arrive with SLICE-011; RISK-212 - remakes are SLICE-014; RISK-213 - the production repair steps arrive with the money in SLICE-011 and the harm pause in SLICE-014; RISK-216 - pictures are SLICE-012; RISK-221 - pictures are SLICE-012; RISK-227 - it is about the AI picture, which is SLICE-012; the restyled drawing draws timber only at corners, door, eave and ridge (ADR-011 (8c)) and is checked for it (ADR-011 (7) (x)); RISK-228 - it is about the AI picture model behind the flare alias, which is SLICE-012; the drawing is drawn by the planner from stored numbers and calls no model; ADR-007 - releasing set-asides when step 2 is shown or the plan is deleted arrives with the Claude pot in SLICE-011; ADR-010 - the inventory exception is SLICE-012; ADR-012 - this slice raises the step 2 count once per plan, and remakes, which must not count again, are SLICE-014; ADR-013 - daily limits are SLICE-013, and Confirm and step 2 are never limited daily; ADR-015 - no shared file is edited in this slice; ADR-019 - the picture pot is SLICE-012; ADR-020 - pictures are SLICE-012; ADR-022 - the picture connector is SLICE-012; ADR-025 - (design v040) added after this slice was done; the mail time limit and the request-path alert rules are built in SLICE-015 and change nothing this slice delivered; RISK-229 - its treatment (ADR-025) is built in SLICE-015

## SLICE-011 - komy's Claude month never passes KES 25,000, and every confirmed farmer's step 2 stays paid for
Owning-gate: 5
Links: OUTCOME-001, BR-006, FR-008, NFR-005, CON-001, CON-002, CON-006, RISK-006, RISK-014, RISK-207, RISK-209, RISK-211, RISK-213, ADR-002, ADR-006, ADR-007, ADR-014, ADR-015, ADR-018, ADR-023
Horizon: later
Order: 11
Done: yes - TASK-036 to TASK-039 merged as pull requests 48 to 51 (records T-055 to T-058) under handoff v044; SPIKE-011 (TASK-035) run as T-060, T-062 and T-065, its 95-of-100 answer no because the check refused most real replies (the fix was SLICE-017, now done); TASK-040 (record T-059) merged as pull request 52, main e9ba68db22d30f3dc37f810c0cd66e1b08e8ebfc, on 2026-12-21 after komy cancelled I-001's 8-day test. Horizon reads later only because the toolkit has no done value; no packet will be written for this slice. Its money work reaches the hosted test copy in SLICE-012's one hosted sitting, where komy sets the exchange rate
Actor-outcome: komy sets the exchange rate on their planner page and sees the month's recorded Claude cost, the open holds and set-asides split into unconfirmed (with the next release time), kept and held, and a warning when the pot paused new plans on 3 or more of the last 7 days; before Claude is asked for a new step 1 the planner keeps back the most that step 1 and its step 2 could cost, so recorded cost plus everything kept back never passes KES 25,000; new step 1s get the shared pause message when the next would not fit; a farmer who confirms within 7 days of his first step 1 always gets step 2; money kept back for a farmer who has not confirmed is freed 7 days after his start, whatever he visits; a late confirmer gets step 2 only if there is room at his press, otherwise the late-confirmer message and he may press again; a stopped or failed request gives back what it should; a rate change re-values every open amount at once; a money-settings change re-sizes untouched set-asides or waits; after a platform restore the planner stays closed until komy's guided corrective steps are done.
Includes: SPIKE-011 first (needs komy's Anthropic organization and a spike key on a spike copy). The one ledger under random references (DEC-017, ADR-007), the locked step's order (0) to (4), release times on entries, kept at the first Confirm let through, late Claude check at each press, settle and release, hourly money tidy-up, re-sizing step (flow 17), daily alert while no rate is set, monthly summary; restore runbook steps (design v024 "Rollback") written into `docs/runbooks/restore.md` as the one added block the design places, and rehearsed on a test copy. Verification: VER-008, VER-206, VER-207 (Claude pot and double tap), VER-210, VER-220 (Claude pot cases (1) to (3) and (5)), VER-013. Rollout and rollback: as SLICE-009; a platform backup before the migrations.
Packet-watch: design v017 "Notes for the lead" readings 59 (b) and 59 (d) (a late confirmer may press again, one shared pause message) are confirmed by komy before this slice's packet. The restore runbook is shared with I-001 (RISK-207): its planner steps go in exactly as design v024 "Rollback" and "Order of edits to shared files" place and order them (ADR-018, Q-175), with that proof, never by the packet's own reading of ADR-015 (see "Dependencies and decoupling", SLICE-011 restore steps). From v014: this slice's merges to main leave the hosted test copy unchanged; they moved main past 6e2c3a8, and (v017) they reach the hosted copy in SLICE-012's one hosted sitting with TASK-032, with no I-001 wait (see "Done", "The hosted step: TASK-032"). Any hosted step of this slice follows whatever I-001 window is then open, as for every later slice.
Dependencies: SLICE-010's drawing work, that is the restyle merged to main (DEC-044 Option A: straight after it, not after SLICE-010's hosted sitting TASK-032; met: pull request 47, 2026-12-15, main 6e2c3a8); SPIKE-011 for real money settings (estimates until then); the small Gate 4 addition of the restore runbook to the shared-files list (Q-175; met: design v024)
Not-applicable: RISK-203 - no new waiting request is added; RISK-204 - the per-address limit is SLICE-013; RISK-212 - remakes are SLICE-014; RISK-223 - the base's planner tests named for removal are removed in SLICE-009, and this slice removes none; RISK-226 - money kept for presses made during a harm pause is SLICE-014; ADR-001 - the money step reads no visitor identity, and the module boundary is unchanged; ADR-004 - the text check is unchanged by money; ADR-005 - no new public address and no new token handling, the late check runs on the Confirm address built in SLICE-010; ADR-010 - the inventory exception is SLICE-012; ADR-012 - the pause press and held-result money rules are SLICE-014; ADR-013 - the overall daily count inside the locked step is SLICE-013; ADR-019 - the picture pot is SLICE-012, built under this slice's lock; ADR-025 - (design v040) added after this slice was done; the mail time limit and the request-path alert rules are built in SLICE-015 and change nothing this slice delivered; RISK-229 - its treatment (ADR-025) is built in SLICE-015

## SLICE-017 - The text check follows requirements v035: approved ordinal timings and phrases reach the farmer, every other number, ordinal and listed word stays withheld, and every list matches the same way
Owning-gate: 5
Links: OUTCOME-001, BR-002, FR-003, NFR-006, CON-001, CON-002, CON-004, RISK-003, RISK-007, RISK-012, RISK-016, RISK-223, ADR-004, ADR-006, ADR-018, ADR-023
Horizon: later
Order: 11
Done: yes - TASK-041 to TASK-046 merged as pull requests 57 to 62 (records T-070 to T-075) under handoff v046, the last 395f40d on 2026-12-21, with the list entries komy approved one by one filed by TASK-046. Horizon reads later only because the toolkit has no done value; no packet will be written for this slice. The check as merged reaches the hosted test copy in SLICE-012's one hosted sitting. The text below is the v016 record, kept unchanged as the description of what was built
Actor-outcome: a farmer on a test copy (local and CI first; the stand-in answers, no key) who gets step 1 or step 2 sees Claude's explaining sections when the only ordinal outside a slot is (i) a timing next to a time word komy approved ("the fifth week", "mwezi wa tano") in a sentence that holds no trigger word of any of the four groups, no laying-end word and no money-marked slot, while that language's trigger list holds an approved entry in every group, or (ii) inside an ordinal phrase komy approved, or a step opener komy approved at the start of a sentence or line; the timing is never compared with the tables, as komy accepted (Q-184); every other ordinal is withheld (unclear, carrying an amount or count, written with figures, a health, money, restocking or laying-end timing, or any timing while a group is empty), as is every number outside a slot however written (any figure character, digits joined to letters, run-together number words, Roman numerals in letters, list labels), any entry of a list that lets words through broken across a line, any listed word or phrase of ADR-004 (4) and any promise (a safe phrase set aside on one line for the promise search only), and any reply holding a control or format character or a letter of another alphabet; a withheld reply shows the busy message and is counted (FR-012), and nothing of its reasons, ordinals or words is kept by the live planner; until komy approves entries, a farmer sees exactly what the check at 372a70f shows, apart from the stricter (3.0) refusals; komy is offered each proposed first entry one by one and sees, before approving, any word of it that another list refuses.
Includes: **Already built, not redone** (main 372a70f; "Done", "Built outside the packet"): T-067's safe-phrase list, set aside before the promise search only, its narrowed entries and NFR-006 guard texts (ADR-004 (4), Q-197); T-069's 13 approved allow-list entries, the one-line allow-list match, the pinned fingerprint, the instruction passage and their NFR-006 texts (ADR-004 (3a)). The packet's planner compares the check at the packet's base with each point below and changes only what differs, naming every changed test with its allowance (ADR-018, VER-219, RISK-223, CON-001). **Remaining work (design v031 ADR-004):** (3.0) the one matching rule for every match, letting-through and withholding alike: refusing characters reported as layout; one line-break form; NFC copy for letting-through matches and NFKC copy for withholding matches, a span found on the first removed from the second; full case folding; words, apostrophes and hyphens read as the rule says for each kind; gaps of spaces or tabs only for letting-through matches and of any withholding gap with at most one line break for withholding matches; punctuation inside and outside entries; slots as word gaps; no match across sections; text shown escaped as plain text; the figure rule on the reply as received (any Unicode number character, digits joined to letters, units or currency marks; digit ordinals under (3.3)); numbers in letters that are not number words (run-together number words; Roman numerals in letters by rules (ii) (a) to (d) with the fixed exception list and the fixed time and count words, both add-or-remove only in the withholding direction). The safe-phrase match brought within one line (Q-202), the one change to T-067's built rule, with "entry across a line" as a reporting reason only. (2) The money mark on every slot-list entry, derived by the build from what fills the slot, an unclassifiable source counted as money, and the build check that no slot fills with a single case or single price. (3.1) Sentences, with approved short forms as the fifth kind of trigger-list entry. (3.2) The letting-through entries taken out for the ordinal judgement and the number read only, leaving a word gap; the ordinal-phrase list with each entry marked phrase or step opener, a step opener letting through only at a sentence or line start; the build refusing an ordinal-phrase entry that holds a time word; the build listing, when an entry is offered to komy, any word of it another list holds. (3.3) The ordinal find with the fixed ordinal list (English "first" to "hundredth" and the named others, compounds through their parts, Swahili concords with every number word, "kwanza" and "pili"), add-only; the judgement in the fixed order (b) amount or count with the fixed count and share markers directly next to the ordinal or time word (Q-211, add-only), the timing test, (a), (e) gate closed, (d) laying-end, (c) health, money or restocking or a money slot; a passed timing taken out for the number read only. (3.4) Trigger and laying-end matching: whole words or marked word parts, multi-word entries across a withholding gap within the sentence, both languages' entries read in every sentence (Q-212), the gate per language read from the approved list at every check (Q-210). (3b) The reviewed lists as data: allow-list, time words, ordinal phrases, trigger list (four groups plus short forms), safe phrases, each entry with its words, language, group, match kind and komy's approval reference; the time-word, ordinal-phrase and trigger lists ship empty; the build refuses an entry without an approval reference, pins each file's fingerprint and reruns the NFR-006 set on any change, a struck entry included. **Outcome and reasons:** the first refusal reason in the fixed order (layout, unlisted slot, ordinal with sub-reason (a) to (e), entry across a line, number, then each listed-word rule of (4) as its own reason in the order ADR-004 gives, last the lone-value reason from the fill step), one category per VER-039 reason group; for an (a) refusal the ordinal and its neighbouring word; for a shown reply each passed ordinal with its time word; only tests and the VER-039 run read these, the live planner keeping only the FR-012 counts. **Instructions (DEC-045 Option A, ADR-023 (2), ADR-006):** unchanged; a test holds that they still ask for no ordinal in any sense and that no list file change alters them. **NFR-006 set and VER-003:** the set built to v035 NFR-006 per language (at least 50 bad and 50 good, the named per-language minimums, the T-067 and T-069 guard kinds kept), the v029 ordinal-timing bad texts moved to the must-show side only when komy approves their time word, texts that need an unapproved entry joining on approval; VER-003's tests run the check against a made-up test list holding FR-003's proposed first entries, so the gate, word parts, line-break rules, short forms and money slots are proven before any real entry exists, with every case ADR-004 names (the two-line marker texts, the marker-elsewhere pairs, the capitalised marker, figures joined to letters, run-together and Roman-numeral texts with their good pairs, "I" after a comma, the single numeral after a time word, the Roman-numeral character, the list label, "step I", "iv", "IIII" shown as the named leak, "sitasita" and "MIX" refused as the stated cost, each (3.0) case, the ordinal-phrase entry with a dose word, and one reply per refusal reason, the lone-value reason through the fill step). **Entries (komy's, one by one, through the lead):** FR-003's proposed first entries (time words, ordinal phrases and step openers, the four trigger groups per language, short forms) are offered once the rule is built, each filed only with komy's approval reference; none is a building precondition, and the lists stay made up and unchecked on test copies until the SLICE-007 sign-off and LC-1. Data: no plan, table, money or schema change; the lists hold words only (`05` "Reviewed word lists"). Observability: FR-012 counts unchanged; nothing typed by a farmer and no reply text in any log. Verification: VER-003, VER-023 (automated part), VER-013, VER-205 (no key on any test copy; made-up text only). VER-039 is not run here: it measures the launch release in SLICE-015. Rollout: local and CI first; each task merged to main as it passes, on komy's word or a standing approval komy records; the hosted test copy only in a guided sitting (v017: SLICE-012's one hosted sitting, with TASK-032, carries it; no I-001 window); production receives it with the switch off (DEC-016). Rollback: a list entry is struck by a release with an NFR-006 rerun; a rule is reverted by a release; no stored data changes (ADR-004 Reversibility).
Carries: RISK-003 (accepted by komy as risk-owner in its v031 wording): an approved time word lets an unchecked timing through, unlisted health, money or laying-end words leak, and the narrow forms ADR-004 names are not caught; VER-039 counts and marks them in SLICE-015. RISK-012 (accepted in its v031 wording): the lists start empty, so refusals fall only as far as komy approves entries, and (3.0) adds whole-reply refusals (acronyms that are numerals, "(i)" list labels, "I" straight after a time word, other alphabets, emoji joiners); whether real replies now pass more often is unproven until VER-039, owner komy as risk-owner (Q-187). RISK-007 and RISK-016 now rest partly on the trigger list's reach; komy chose to keep them as accepted (Q-210). Q-209: the starter lists are never complete; reviews judge the rule, not each missing word.
Packet-watch: No new public address, template, style, URL, deploy or shared file; the check stays inside the planner (ADR-015 unchanged). Every existing planner test or NFR-006 text that the stricter (3.0) rules or the one-line safe-phrase match would change is named in the packet with the property it checked, the test that now covers it and the sponsor's allowance (ADR-018, VER-219, RISK-223); NFR-006 texts are added, and moved only as ADR-004 says. A list entry is never filed without komy's approval reference, and no entry is proposed or filed by the building team on its own reading. If a rule of ADR-004 cannot be built as written, building stops and returns to planning. Main moved from MANIFEST.md's Base-sha 6e2c3a8 to 372a70f by handoff v044's own merges and the owner-approved T-061, T-064, T-067 and T-069; Gate 6 assesses that drift and records the new base before the packet is approved.
Dependencies: the check on main at 372a70f with T-067 and T-069 merged (met); for the farmer-visible effect, komy's approval of list entries (not a building precondition; decoupled by VER-003's made-up test list); none on SLICE-011's TASK-040 or on SLICE-012
Not-applicable: RISK-002 - no table or table version changes, and a passed ordinal timing is never compared with the tables (Q-184), so the tables' correctness is untouched; RISK-008 - no materials quantity or equipment count changes; RISK-203 - no new waiting request is added, the check runs inside the same request as today; RISK-205 - no refusal class or alert changes, a withheld reply is counted as built (FR-012), and the alerts are SLICE-013's; RISK-207 - no shared file is edited; RISK-208 - no key on any copy and no real request, made-up text only, and the VER-039 run with its test key is SLICE-015's; RISK-219 - the money count is unchanged, the money mark only reads which slots it fills; ADR-001 - no identity is read, and the module boundary is unchanged; ADR-002 - no data store, schema or retention change, the lists hold words only; ADR-003 - no table file changes, the reviewed word lists follow ADR-004 (3b), not ADR-003; ADR-005 - no new public address and no token handling; ADR-010 - the inventory exception is SLICE-012's; ADR-012 - the harm pause is SLICE-014's and unchanged; ADR-013 - daily limits are SLICE-013's; ADR-014 - no startup refusal is added, list approval is enforced by the build (ADR-004 (3b)), and the production checks are SLICE-015's; ADR-015 - no shared file is edited; ADR-017 - the money count is unchanged, the check only reads which slots it fills; ADR-022 - the picture connector is SLICE-012's, and pictures are not checked (Q-117); ADR-024 - the engine is unchanged; ADR-025 - (design v040) added after this slice was done; the mail time limit and the request-path alert rules are built in SLICE-015 and change nothing this slice delivered; RISK-229 - its treatment (ADR-025) is built in SLICE-015

## SLICE-012 - A farmer gets up to 3 AI pictures with step 2, the first big above our drawing under a bold band, with no house size sent, within the picture budget, only while the status record allows
Owning-gate: 5
Links: OUTCOME-001, BR-003, BR-005, BR-011, BR-012, BR-015, FR-011, FR-023, FR-024, FR-025, FR-026, NFR-002, NFR-004, NFR-007, CON-001, CON-002, CON-003, CON-004, CON-005, CON-006, CON-007, RISK-001, RISK-009, RISK-017, RISK-018, RISK-020, RISK-201, RISK-203, RISK-206, RISK-207, RISK-208, RISK-209, RISK-211, RISK-216, RISK-217, RISK-218, RISK-221, RISK-222, RISK-227, RISK-228, ADR-001, ADR-002, ADR-005, ADR-007, ADR-009, ADR-010, ADR-014, ADR-015, ADR-019, ADR-020, ADR-021, ADR-022, ADR-023
Horizon: later
Order: 12
Done: yes - (v020) TASK-047 (SPIKE-012, sitting A, 2026-12-21), TASK-048 to TASK-053 (pull requests 63 to 68, records T-077 to T-082) and TASK-055 (pull request 69, record T-085) merged under handoff v053, main 973f7843eff082a80e30431ab41e93c6dcf072bf; sitting B, 2026-12-26 to 2026-12-27, ran TASK-032 (T-083, 7 of 7, tester PASS) and TASK-054 (T-084, 5 of 5, tester PASS) and left the hosted test copy on 973f784 with the planner on, the picture stand-in on and no AI sending (`evidence/I002-TASK-032/sitting.md`, `evidence/I002-TASK-054/sitting.md`). Horizon reads later only because the toolkit has no done value; no packet will be written for this slice. Its open limits are under "SLICE-012 carry-overs". The text below is the v019 record, kept unchanged as the description of what was built
Actor-outcome: a farmer who confirms gets, with his step 2, up to 3 pictures of his houses made by the background worker and served from the website (his phone never talks to the picture company), each with the illustration-only line pointing him to our drawing; picture 1, photo-like with his bird type's feeders, drinkers and birds, is shown big directly above our exact drawing, across the full width on a phone and in print, under a bold band saying "Picture only: not your size or number of birds. Build from the measured drawing below."; pictures 2 and 3 are smaller, below the drawing; when picture 1 is not made, nothing shows above the drawing and the notice or the "use the measured drawing" line shows below it; no house length, width or height ever goes to the picture company, and the pictures are asked for no numbers, no measurements and no regular row of posts or rafters (Ruling B); a picture that fails shows "use the measured drawing" and is retried at his next counted visit; pictures go with his plan; the notice names the picture company with the plain line that its keeping is not yet known; komy's picture month passes KES 10,000 only by the real cost, above their picture holds, of pictures already running when the room ran out, each pass recorded and alerted to komy, and then no picture starts until the month is back within the budget or changes, a confirmed farmer caught by it seeing step 2 at once with the drawing and the "could not be made now" line and getting his pictures automatically once room returns or the next month begins (v018; Q-216, Q-217); the per-plan limit komy confirms with the picture hold (KES 20 at present, raised if needed so 3 holds fit; Q-219, Q-220) is kept back per new plan and released after 7 days unconfirmed, a late confirmer judged once, and whenever a plan's rest cannot cover a hold it goes back to the month and the missing picture is retried from free room at counted visits (Q-222); pictures come from the gpt-image-2.6-flare alias, and komy is told when the version OpenAI returns changes (DEC-046, RISK-228); pictures start in production only when komy's acceptance and the lawyer's written view are in the status record and stop by themselves 1 month after launch unless the three steps are done; clearing the OpenAI key stops pictures with no release; test copies only ever show the stand-in picture.
Includes: SPIKE-012 first (spike key, made-up fixtures, under USD 3; Q-167 label language), run with the pass-021 instructions and the Ruling B request only, measuring each picture's size and time and the share of pictures showing a number, a size or a regular row of posts or rafters, reported to komy as risk-owner (design v022 "Spikes placed", RISK-227). **(v018, design v036 "Spikes placed", DEC-046, Q-214, Q-215):** on gpt-image-2.6-flare with `complexity` medium, measuring also each picture's image output tokens and cost by `usage` against the about 1,650-token line (RISK-217), recording every returned `model` value as the measured version (RISK-228) and whether failed or refused requests are billed (FR-025's assumption), with one gpt-image-2.6-sunburst comparison picture beside the first flare picture, reported apart and never counted in flare's measures; its highest flare cost plus 10 per cent becomes the picture hold komy confirms in KES, with the per-plan limit again (Q-219, Q-220). **The big first picture and the bold band (DEC-044 Option A; ADR-020 (5), ADR-023 (1), flow 4):** picture 1 large directly above the drawing restyled in SLICE-010, the band a page element in high contrast (white bold text on a dark band, at least section-heading size) carrying `picture.band_not_your_size` in the page's language (read by komy in SLICE-010), the approved FR-023 illustration-only line beneath every picture, pictures 2 and 3 smaller below the drawing and lazy-loaded, missing-picture notices below the drawing; the same stored files, each picture at most 300 KB measured separately, no larger picture requested (NFR-001); on test copies the stand-in picture in picture 1's place. **Ruling B and the per-type instructions (Q-193, answered by komy as risk-owner 2026-12-14; ADR-022 (2), (6)):** the request carries only the number of houses per type, each bird type and its number, the part names in the plan's language and the county, never a house length, width or height (B1); each bird type's fixed part-name list adds its feeders, drinkers and birds (layers: feeders, drinkers, layer hens; broilers: feeders, drinkers, broiler chickens; improved kienyeji: feeders, drinkers, kienyeji chickens; names from the wording list, read with it), named for every plan of that type whatever its other answers, so two plans with the same types, numbers, county and language still send byte-identical requests; the fixed instructions ask for a photo-like labelled 3D view with the wooden frame, iron-sheet roof, mesh walls and block dwarf wall, birds inside with feeders and drinkers and a floor not crowded, "no numbers, no measurements, labels are part names only", and timber only at the corners, the door, the eave and the ridge with no row of evenly spaced posts or rafters (B2); the house-details fingerprint for FR-023's remake rule is unchanged (B4); no setting or switch for sizes is built. Picture pot under the month-row lock (ADR-019, DEC-041); (v018) its rules as design v036 "Money rules" ("Picture pot") and ADR-019 (5), (6) state them for requirements v041: the picture hold a fixed KES amount in the money settings, with the per-plan limit, the flare alias and the version SPIKE-012 recorded, `complexity`, size, quality and price; the re-sizing step (flow 17) refusing settings where 3 holds exceed the limit; a rate at which the KES hold is below its dollar figure warning on komy's page and alerting "picture hold below cost at this rate"; each admission drawing its hold from the rest (first pictures and retries), the rest then free room (a remade step 2), or free room only (a plan whose rest was released); settle recording the real cost from `usage`, giving what is left of a hold back where it came from, and taking any excess from the rest, then free room, the remainder a pass of the budget recorded on the month row and alerted "picture budget passed" (Q-216); while recorded plus open picture amounts pass the budget, no admission starts, the picture failed "over budget" with the rest kept and made automatically once back within the budget or at the month change (Q-217); whenever the rest cannot cover a hold, for any reason, the rest released in the same transaction, the picture failed "did not fit" and retried at counted visits from free room when free room covers a hold (Q-222); a failed request's billed charge settled like any picture (FR-025's assumption); the picture loop and job in the worker with leases and generations (ADR-020, DEC-032), one job-list entry in `apps/core/jobs.py` and the settings names in `config/settings/base.py` as design "Order of edits to shared files" lists; picture connector with only allowed fields and no `user` field (ADR-022, DEC-039: no backup company), (v018, DEC-046 in place of DEC-035's model choice) to the gpt-image-2.6-flare alias, not pinned, with `complexity` medium on every request and no `safety_identifier` field, recording each answer's `model` and `usage`, alerting komy once when the returned `model` differs from the last recorded one (first, SPIKE-012's; a missing `model` counts as a change to "none"), "picture cost above most-cost" when a real cost passes the money-settings most-cost, and "picture usage missing" when an answer with a picture has no `usage` (stored, settled at its hold as an estimate) (ADR-022 (4)); the stand-in returning settable made-up `model` and `usage` (ADR-022 (3)); picture addresses with 128-bit keys, always 200, never a visit (VER-218); status record, gate states and the test seam (ADR-021, DEC-036, DEC-038); the inventory check's exception for Claude and the picture company's interim state in `apps/ops/inventory.py` with the sponsor's allowance (ADR-010, DEC-010); SPIKE-005's log inventory repeated with picture addresses on the hosted test copy; VER-213's picture switch-off from komy's tablet. Verification: VER-035, VER-036, VER-037, VER-038, VER-201, VER-205, VER-206 (picture parts, v017), VER-207 (picture pot), VER-210 (picture part, v017), VER-213 (picture part), VER-216 (with (5): no recorded request holds a house length, width or height; v018: (8) the flare request fields, `model` and `usage` recording, settle from `usage` and the version alert, and (9) the cost-above-hold, fixed-hold, budget-pass, stop-all with automatic recovery, one-rule, charged-failure and missing-`usage` rules; VER-037 above as in requirements v041, with the heavier-picture fixture, the remade step 2 cases, the returned-hold and charged-failure checks and the inspection that the limit holds 3 holds), VER-217, VER-218, VER-220 (picture pot), VER-013. **The one hosted sitting (v017), with TASK-032 folded in:** after every building task of the slice has merged, one guided sitting with komy at the console and tablet takes a platform backup proved readable, deploys main as it then stands to the hosted test copy (SLICE-010's tasks and restyle, SLICE-011's money work and TASK-040's runbook block, SLICE-017's check with komy's filed entries, and this slice), has komy set the exchange rate on their planner page, runs TASK-032's approved SLICE-010 owner checks (carried with its id, its I-001 precondition removed) and this slice's hosted checks (SPIKE-005's log inventory with picture addresses, VER-038's outbound check, VER-205's inspection, VER-213's picture part, komy's view of picture 1's stand-in under the bold band above the drawing), and leaves the planner on (v018). **(v019) The front-door log change (design v037 ADR-005 "Front door", "Front-door logs (T-084)", "Order of edits to shared files", RISK-201, VER-201; T-084):** before sitting B, `deploy/server/Caddyfile` gains exactly three lines inside its global options block, directly after the `{$CADDY_GLOBAL}` line, with at most one added comment line above them (`log default {`, `exclude http.log.error http.handlers`, `}`, tab-indented as the file is), so no front-door line carries a request while the web process is stopped and certificate lines stay; I-001's `tests/test_log_limits_deploy.py` changes only the Caddyfile digest in `BASE_SHA256`, to the changed file's digest, every other line byte-identical and passing (komy's sponsor allowance Q-224); proven on a local compose copy with the unchanged `caddy:2` image and the web process stopped (marker requests get 502, Caddy's output holds 0 markers, the same run on the Base-sha Caddyfile finds them, `caddy adapt` shows the exclusion); merged before sitting B and deployed there by TASK-032's one deploy, so TASK-054's log search with stopped-web requests expects 0 matches and records the running `caddy version`. `compose.yaml` (its `caddy:2` tag included), `setup.sh`, `update.sh` and `host/` stay unchanged. Rollout and rollback: as SLICE-009; dropping the picture table loses pictures only; the layout and band are page code, reversible by a release; the front-door lines are removed, and the test line restored, by a revert in minutes.
Carries: RISK-227 (new in design v022, accepted by komy as risk-owner in its pass-022 wording): Ruling B reduces it and does not remove it; SPIKE-012's measured share goes to komy, and numbers or bays above their tolerance go back to the risk-owner before the slice goes on. RISK-001 and RISK-018 (v022 rows): the big picture is more tempting to build from than the drawing below it; the band line, the illustration-only line and the restyled drawing directly below are the treatment, and no person checks a picture before the farmer sees it (RISK-221). Review design-014 observation on RISK-217: ADR-019 (6) releases a confirmed plan's picture rest that can never pay a retry, so after a later rate drop a retry that could then succeed is lost; the lead mentions it to komy with RISK-217 when this slice's packet is approved. (v018: that loss is answered by Q-222, the released rest's missing picture now retried from free room, so the observation is closed and needs no mention.) (v018) RISK-228 (new in design v036, accepted by komy as risk-owner): OpenAI can change the model behind the flare alias; the treatment built here is the recorded `model` and `usage`, the version, cost-above-most-cost and usage-missing alerts, and komy's decision on switching pictures off and rerunning SPIKE-012 (VER-216 (8), (9)). RISK-217 (v036 wording) and RISK-020 (v041 wording), both accepted by komy on 2026-12-21: a picture can cost more than its hold, so pictures already running can pass the budget, and while it is passed farmers who confirmed in time get their pictures only later.
Packet-watch: the edits to `apps/core/jobs.py`, `config/settings/base.py` and `apps/ops/inventory.py` are added lines only, exactly as design v017 "Order of edits to shared files" lists them, each with the sponsor's allowance in the packet (CON-001, RISK-207); the existing inventory tests pass unchanged. Test copies, the hosted one included, never hold an OpenAI key (FR-026); real pictures on the hosted test copy would be a design change (design "Notes for the lead" (1)). (v018) The model name in the money settings is the alias exactly as DEC-046 names it, never a value the building team picks; any change of model, `complexity`, size, quality, hold or limit is a money-settings change komy confirms and reruns SPIKE-012's checks. The placeholder hold (USD 0.043, KES 6) never reaches a release that sends real pictures. No request field is added beyond ADR-022 (2) and (1); a change to the request fields reopens the design (data-owner, design v036 approval). (v019) `deploy/server/Caddyfile` and `tests/test_log_limits_deploy.py` change only as design v037 "Order of edits to shared files" states and Q-224 allows (`git diff <Base-sha>` of the Caddyfile shows added lines only; of the test, the one digest value); any other change in `deploy/` or in that test, pinning the `caddy:2` tag included, is a stop that asks again. A Caddy release that logs requests under another name, or a production front door other than this Caddyfile, stays RISK-201's accepted residual, caught by VER-201's repeats and SPIKE-006.
Dependencies: SLICE-011 (straight after it, DEC-044 Option A; met 2026-12-21, e9ba68d); SLICE-010's restyled drawing on main, which picture 1 sits above (met); SPIKE-012 with the Ruling B request on gpt-image-2.6-flare with the sunburst comparison (komy's OpenAI account and spike key, sitting A; decoupled: building uses the stand-in); komy's confirmation of the picture hold and per-plan limit after SPIKE-012 (Q-219, Q-220; decoupled: test copies use the placeholder hold); the hosted parts and TASK-032 in one guided sitting after the building tasks merge (v017: no I-001 condition); (v019) TASK-055's front-door log change merged before sitting B and deployed in it before TASK-054's checks, with komy's allowance Q-224 (met 2026-12-25)
Not-applicable: RISK-005 - (v019, applies through BR-005) who receives a plan link is unchanged since SLICE-002 and SLICE-009; this slice keeps links and picture keys out of logs (RISK-201, linked) and never changes how a link is made or given; RISK-010 - (v019, through BR-005) this slice adds no platform copy of planner data: pictures live in the planner database with no backup (ADR-002), and the front-door change removes a place a link was written; the 31-day checks on the production host are SLICE-016's (VER-019); RISK-014 - (v019, through BR-005) restore limits are unchanged; the picture pot's restore steps are the runbook block on main since SLICE-011, rehearsed, and the planner database is still not backed up; RISK-202 - (v019, through BR-005) the production host is SLICE-016's; RISK-003 - no AI text is added; pictures are not text, their labels are fixed part names, and the request asks for no numbers; RISK-011 - siting and building rules are met by the plan and the exact drawing built in SLICE-009 and SLICE-010, and the picture carries no size or layout; RISK-015 - Anthropic's keeping and its notice sentence are recorded in SLICE-015 and SLICE-016; RISK-223 - the base's planner tests named for removal are removed in SLICE-009, and this slice removes none; RISK-226 - money kept for presses made during a harm pause is SLICE-014; ADR-004 - the text check is unchanged, pictures are not text and carry the fixed illustration-only line; ADR-006 - the Claude client is unchanged, and the picture client follows ADR-022; ADR-008 - the Anthropic sentence is unchanged, and its production match check is SLICE-015; ADR-011 - the drawing and its restyle are SLICE-010's and unchanged here; picture 1 is placed above it and the band line points to it; ADR-012 - pictures during a harm pause and remade pictures are SLICE-014; ADR-013 - daily limits are SLICE-013; ADR-016 - the form is unchanged since SLICE-009; ADR-018 - pictures are new parts, and no base planner test is removed; ADR-024 - the engine is unchanged, and the part names sent are fixed per bird type and house design; ADR-025 - (design v040) added after this slice was done; the mail time limit and the request-path alert rules are built in SLICE-015 and change nothing this slice delivered; RISK-229 - its treatment (ADR-025) is built in SLICE-015

## SLICE-013 - Misuse is limited, and komy is told at once when Claude refuses or too many plans fail
Owning-gate: 5
Links: OUTCOME-001, BR-006, FR-012, FR-018, CON-001, CON-002, RISK-006, RISK-012, RISK-204, RISK-205, ADR-002, ADR-006, ADR-007, ADR-013, ADR-023
Horizon: later
Order: 13
Done: yes - (v021) TASK-056 to TASK-059 merged as pull requests 70 to 73 (records T-086 to T-089) under handoff v054, main c95909a534d5fa3d8cbb4cff21cab62c41db4977; TASK-060 (T-090), komy's own short sitting on 2026-12-29 (Q-226), put c95909a on the hosted test copy with the trusted front-door setting and passed VER-203's hosted part, tester PASS (`evidence/I002-TASK-060/sitting.md`). Horizon reads later only because the toolkit has no done value; no packet will be written for this slice. Its open items are under "SLICE-013 carry-overs". The text below is the v020 record, kept unchanged as the description of what was built
Actor-outcome: a farmer who starts a 6th new plan from the same internet address in an EAT day, or the 61st of the day across Kenya, sees the polite daily-limit message and no request is made, while Confirm, step 2 and earlier plans keep working; komy gets the existing alert at once on the first of each lasting refusal from Claude, and when withheld or not-made plans pass 1 in 4 of a day.
Includes: the overall 60 inside the one locked step; the per-address 5 in web-process memory keyed by the rightmost forwarded address from the trusted front door only (DEC-015, ADR-013), never stored or logged; FR-012's refusal classes and alerts (a) to (c). Verification: VER-021, VER-030, VER-203 (automated and hosted-test-copy parts), VER-207 (daily count), VER-013. The production front-door re-check of VER-203 is SLICE-016. (v020, design v037 as approved, nothing new:) the overall count read early only as a fast turn-away and re-checked and raised inside the locked step before both pots (ADR-013, ADR-007, ADR-019 unchanged); a second tap with the same form token never reaching that step (ADR-002); running starts counted until they end, a running start becoming a shown start only when it produces a shown or held plan, the map cleared at 00:00 EAT; a missing forwarded address from the front door logged without any address and alerted (ADR-013, design "Integrations and public contracts", Alerts row, "front-door address missing"); the daily-limit message from the wording list, made up and unapproved on test copies, with any new Swahili line read by komy before it joins main (Q-090, Q-177 practice). Rollout: local and CI first; each task merged to main as it passes, under komy's standing approval of 2026-12-21; the hosted test copy only through a guided step with a backup and a deploy of main (its placement is komy's, "Questions for komy" question 1), the planner left on; production receives it with the switch off (DEC-016). Rollback: the switch off hides the planner at once; the overall count is a column of the day's counter row (ADR-013) and the per-address map lives in memory only, so a release reverts them and no farmer data is lost.
Carries: TASK-022 reviewer low note (SLICE-009, confirmed on komy's end list 2026-12-12): an unexpected error while a plan is built, not a table gap, also shows the neutral "not planned" message and is counted and alerted as a table error. The lead mentions it to komy with this slice's packet, where FR-012's refusal classes and the "too many plans fail" alert are built; any change is komy's choice then. (v020, from "SLICE-012 carry-overs":) a late Confirm under a closed picture gate appears in no late count; the lead mentions it with the packet in the same way, and any change the design does not hold returns to planning. The sitting-guide findings B2, B8, K44 and K42 go to whichever guide the hosted VER-203 step uses (execution's).
Packet-watch: (v020) The trusted front-door address is configuration; if it, or any other part of the slice, needs an edit to a shared file that design v037 "Order of edits to shared files" does not list (for example a new name in `config/settings/base.py`, or any change to `deploy/` or `compose.yaml`), building stops and returns to planning (CON-001, ADR-015), as does any front-door change. The address is never written to a table, file or log, the forged-header and missing-address tests included (ADR-013, DEC-015). The packet keeps v053's start rule and flake rule for the TASK-027 timing flake; a change to that test is a planner test change at the base, named with the sponsor's allowance (ADR-018, VER-219). Main moved from MANIFEST.md's Base-sha 139123d to 973f784 by TASK-055 only; Gate 6 records the base it reads then.
Dependencies: SLICE-011 (met, e9ba68d); for the hosted VER-203 part, SLICE-013's tasks merged, a deploy of main to the hosted test copy and komy at the console (placement komy's, question 1)
Not-applicable: CON-006 - limits and alerts add no payment path; RISK-203 - no new waiting request is added; RISK-207 - no shared file is expected to change; RISK-209 - the recorded cost and the bill comparison are SLICE-011 and SLICE-012; RISK-212 - remakes are SLICE-014; RISK-223 - the base's planner tests named for removal are removed in SLICE-009, and this slice removes none; RISK-226 - money kept for presses made during a harm pause is SLICE-014; ADR-001 - no identity is read, and the per-address count is keyed by the address only and kept in memory; ADR-004 - the check is unchanged, and this slice only counts and alerts its results; ADR-005 - no new public address and no token handling; ADR-010 - the inventory exception is SLICE-012; ADR-012 - turn-aways by a harm pause are counted in SLICE-014; ADR-014 - with the switch off nothing is counted, as already built; ADR-015 - no shared file is expected to change, and the front door's configuration stays unchanged; ADR-018 - the base's planner tests named for removal are removed in SLICE-009, and this slice removes none; ADR-019 - the picture pot is unchanged, and the overall count is checked before both pots in the same lock; ADR-025 - (design v040) added after this slice was done; SLICE-015 builds it over the three request-path alerts this slice built (alert (c) already whole or nothing, the two front-door alerts made so there); RISK-229 - its treatment (ADR-025) is built in SLICE-015; RISK-230 - the presence refusals are SLICE-015's (ADR-014), and alert (c) and the front-door alerts as built here are its treatment, unchanged

## SLICE-014 - When a plan may have harmed someone, komy pauses the planner and only corrected tables reach farmers after the resume
Owning-gate: 5
Links: OUTCOME-001, BR-002, BR-004, FR-012, FR-014, FR-017, CON-001, CON-002, RISK-002, RISK-003, RISK-008, RISK-205, RISK-210, RISK-212, RISK-213, RISK-220, RISK-224, RISK-226, ADR-002, ADR-003, ADR-004, ADR-006, ADR-007, ADR-012, ADR-013, ADR-018, ADR-019, ADR-020, ADR-023, ADR-024
Horizon: later
Order: 14
Done: yes - (v022) TASK-061 to TASK-068 merged as pull requests 74 to 81 (records T-091 to T-098) under handoff v055, main ec2f71a34e60d6b53f329cad3441b1d515cdcd55; no hosted sitting (Q-230 (b)), the hosted test copy still on c95909a. Horizon reads later only because the toolkit has no done value; no packet will be written for this slice. Its open items are under "SLICE-014 carry-overs". The text below is the v021 record, kept unchanged as the description of what was built
Actor-outcome: komy records wrong-plan reports and harm reports as counts; from a harm report no Claude or picture request starts for a new plan, a step 2 or a remake, while farmers can still open their plans; a running result is held; komy records the finding; a table version found wrong blocks the resume until a corrected version is approved and released; on "Resume" every held result that must never be shown is removed before the pause ends; shown plans that used a corrected version carry the notice and are remade at the farmer's next counted visit; a Confirm pressed during a pause counts when pressed; a held step 1 keeps both set-asides until 7 days after the resume; a Confirm kept during a pause whose step 1 a finding names is withdrawn, the step 1 remade first and the farmer confirms again (Q-174).
Includes: harm pause, finding step, three-step resume with "Finish resume" and the hourly retry (ADR-012), held results, notices and remakes with pictures, the pause press and held-result money rules on both pots (ADR-007 (3), (3a), (4), ADR-019), komy's actions under the platform's form protection (VER-209). Verification: VER-024, VER-029 (automated part), VER-207 (harm pause), VER-208, VER-209, VER-220 (4), VER-013. (v021, design v037 as approved, nothing new:) the harm-pause turn-away first in the fast-check order of flow 2 (d) (harm pause, 60, 5, four calls), counted toward neither daily limit, and remakes never passing through or raising the daily limits (ADR-013 Context, FR-018); new Swahili lines (the pause message, the notices, any line on komy's page) from the wording list, made up and unapproved on test copies, read by komy before they join main (Q-090, Q-177 practice). **Carried from SLICE-013 ("SLICE-013 carry-overs"):** (1) a planner-only way to set today's overall count of new plans (the `starts` column of TASK-056's day table) to 60, for restore step (4) of design v037 "Rollback", which prints counts only and changes nothing else, rehearsed with the runbook's planner steps in order after a made-up platform restore on a test copy (VER-206, restore part, with step (5)'s re-recording of a harm report and finding on komy's page); the runbook is not changed (its step (4) line already names the step, and "Order of edits to shared files" allows no change to an existing line); (2) the whole fast-check order proven by new tests at the limits, an invalid form submitted at 60 and during a pause included (T-086 finding 2), with every kept test of TASK-056 and TASK-057 unchanged; (3) on komy's answer Q-227 (a) (question 1), one small task: alert (c)'s repeat key built from the raw form values with the message kept clean (T-088 finding 1, F-142, VER-030), the alert code's exception line naming the kind only (T-088 finding 8, RISK-201), and the test weaknesses of T-086 finding 3, T-089 findings 3, 4 and note 6c and the 2027-01-12 date clash of `tests/test_planner_task057.py`, each changed test line named with the property it checks, the test that now covers it and komy's allowance (ADR-018, VER-219). Rollout: local and CI first; each task merged to main as it passes, under komy's standing approval of 2026-12-21; the hosted test copy only through a guided sitting (question 4), the planner left on (revised 2026-12-30: komy chose no sitting, Q-230 (b), so the hosted copy stays on c95909a until a later sitting deploys main); production receives it with the switch off (DEC-016). Rollback: the switch off hides the planner at once; the mechanism is internal to the planner (ADR-012 Reversibility: medium), its tables are added by additive migrations, and a release reverts the code; whether a revert may run while a pause is in force is the packet's to state.
Carries: review design-014 observation (reviewer's suggestion): the finding step's scope is built as "every plan whose Confirm was kept during a harm pause (this one or an earlier one), whose step 2 has not been made and which is not already withdrawn by a finding", which design v017's own definitions (unchanged from v015) already imply (the finding step marks kept entries, a withdrawn plan's entries already carry a date, flow 3 and the state diagram say "kept and not withdrawn"), and the packet adds a VER-220 (4) variant: farmer R withdrawn in pause 1, a second finding in pause 2 before his date, his date unchanged (reading 64 (d), ADR-007 (4)). This adds no rule. If the builder finds the design cannot hold it as written, building stops and returns to planning. Readings 59 (b), 59 (d) and 64 (a) to (f) are confirmed by komy before this slice's packet (design "Questions for komy"). (v021) Met: confirmed 2026-12-15 (Q-195, Q-196). The restore count step, the turn-away order tests and question 1's small task are carried from SLICE-013 (see "Includes" and "SLICE-013 carry-overs").
Packet-watch: (v021) No shared file changes: design v037 "Order of edits to shared files" lists none for this slice (revised 2026-12-30: nor does design v040, whose one new row, the `config/settings/base.py` mail line, is SLICE-015's), so `config/`, `apps/core/` (the alert function and job list included), `apps/ops/`, `apps/web/`, `templates/web/`, `deploy/` and every runbook stay byte-identical; a need to change one stops building and returns to planning (CON-001, ADR-015), as does any change to `apps/planner/logs.py` (pinned in I-001's `tests/test_log_limits_deploy.py`). The restore count way is planner code only. komy's pause, finding and resume actions use the platform's form protection and komy check (VER-209), and nothing a farmer typed reaches a log or an alert. Every kept test stays byte-identical except as the packet names with the sponsor's allowance (ADR-018, VER-219). The packet keeps v054's start rule and the TASK-027 flake rule, and adds the lead's T-087 rule: a run on 2027-01-12 East Africa Time whose only failure is `tests/test_planner_task057.py::test_ac5...` is rerun the next day, unchanged, both runs recorded. A failure of `tests/test_planner_task059.py` from an unrelated worker log line or a leaked process (T-089 findings 3, 4) is S1 unless the small fixes task has fixed it. (Revised 2026-12-30) The slice adds no planner alert sent inside a farmer's request (design v040 ADR-025 (2) lists exactly three, all SLICE-013's); a need for one stops building and returns to planning. The small fixes task keeps alert (c) whole or nothing (no alert record after a failed send), which ADR-025 (2a) builds on in SLICE-015. If the design cannot hold the finding-step scope or the held-result rules as written, building stops and returns to planning. Main moved from MANIFEST.md's Base-sha 973f784 to c95909a by handoff v054's own merges only; Gate 6 records the base it reads then.
Dependencies: SLICE-010, SLICE-011, SLICE-012 (all met, v021); SLICE-013's overall count and fast-check order on main (met, c95909a); for the small fixes task (Q-227 (a)), the sponsor's allowance for its test lines
Not-applicable: RISK-203 - remakes share the four-call limit, unchanged; RISK-207 - no shared file is edited; RISK-223 - the base's planner tests named for removal are removed in SLICE-009, and this slice removes none; (v021) kept test lines change only as the packet names with the sponsor's allowance (ADR-018, now linked); ADR-001 - no identity is read, and the module boundary is unchanged; ADR-005 - no new public address, remakes start at the farmer's own press on the addresses built in SLICE-009 and SLICE-010; ADR-010 - the inventory exception is SLICE-012; ADR-014 - the production refusal of an unapproved table version is SLICE-015; ADR-015 - no shared file is edited; ADR-017 - the money count is unchanged, and a corrected table passes the case-order test built in SLICE-009; ADR-025 - (revised 2026-12-30, design v040) the mail time limit, the whole-or-nothing rule for the two front-door alerts and the per-worker hold are built in SLICE-015; the small fixes task keeps alert (c) whole or nothing as TASK-058 built it, and the slice adds no alert sent inside a farmer's request (Packet-watch); RISK-229 - its treatment (ADR-025) is built in SLICE-015; RISK-230 - the presence refusals are SLICE-015's; the small fixes task changes only which lasting forms share a repeat key, and alert (c) still fires at once on the first lasting refusal, which RISK-230's treatment relies on

## SLICE-015 - Production refuses to open the planner while any launch condition the code can see is broken
Owning-gate: 5
Links: OUTCOME-001, BR-007, BR-009, FR-003, FR-011, FR-012, FR-017, FR-018, NFR-002, NFR-006, CON-001, CON-002, CON-003, CON-004, RISK-002, RISK-003, RISK-008, RISK-009, RISK-012, RISK-015, RISK-017, RISK-203, RISK-204, RISK-205, RISK-206, RISK-207, RISK-208, RISK-210, RISK-220, RISK-222, RISK-224, RISK-229, RISK-230, ADR-002, ADR-003, ADR-004, ADR-006, ADR-008, ADR-009, ADR-012, ADR-013, ADR-014, ADR-015, ADR-017, ADR-018, ADR-021, ADR-023, ADR-025
Horizon: now
Order: 15
Actor-outcome: komy, or whoever runs a production release, sees production refuse the switch and name the reason on komy's page when any loaded table version lacks komy's approval for its fingerprint or a value lacks its source record, the case-order test fails, a price is more than 6 months old on the day the switch is first turned on, the wording list is unapproved, the Anthropic arrangement and its notice sentence do not match, a Covered Model is configured, the planner database reports its recovery archive on, the status record is malformed or its launch time differs or is not in whole seconds UTC, the picture stand-in is on, the gate provider is not the real one, or (design v040, Q-228 (a)) the Claude key, the Claude model setting or the trusted front-door setting is missing ("Claude key missing", "Claude model missing", "front-door setting missing", the setting's name only, never its value); a silent mail server can no longer hold a farmer's page or the worker's jobs without end, every alert email giving up after 10 silent seconds and the planner's request-path alerts whole or nothing with a 15-minute hold per web worker after a failed send (ADR-025); the real tables with their published sources and komy's approvals, the wording list, the NFR-006 set at its agreed size and the LP-P10 read-through plans are ready; and komy reads the VER-039 report (how many real Claude replies for the made-up farms, per language and step, the check would refuse, and why) and records, dated, that they have seen it, so LP-P5 can be recorded.
Includes: (revised 2026-12-30, Q-228 (a), design v040, built first, before the VER-039 run) ADR-014's three new production refusals (Claude key, Claude model setting, trusted front-door setting `NAKURU_PLANNER_FRONT_DOOR`: unset, empty or spaces only counts as missing; production only, test copies unaffected; planner code only, read where the real Claude path and the address rule read them, no line in any settings file), proven by VER-204's added cases; ADR-025: one `EMAIL_TIMEOUT = 10` line at the end of `config/settings/base.py` (at most one comment line, the file's new last line), the request-path planner alerts (alert (c), "front-door address missing", "front-door not found") whole or nothing, and in each web worker one send of a kind at a time and a 15-minute hold after a send fails or passes the limit, in memory only, holding only the kind and a time, proven by VER-221's automated part (the silent made-up mail server on loopback; the repeated-fault step on a real gunicorn server from the unchanged `--workers 2` command with `GUNICORN_CMD_ARGS="--threads 8 --timeout 120"` read back, VER-202's 4 planner requests held in some cases, VER-202's 2-second page measure); the 10 seconds and the 15 minutes are komy's approved values, a change being a design change. Then the other startup checks (ADR-014), launch-time writing in both databases on the first switch-on, the price refresh path by a Claude app session (DEC-037), the real table files from the published evidence with komy's records, the arrangement setting and its sentences (ADR-008, DEC-011). Then, last, **the VER-039 run under DEC-042 Option A** (design v017 "Rollout" step 6, "Deployment" Keys, ADR-004, ADR-006): once the check, its allow-list, the AI instructions and the slot list are those of the launch release, the building team starts a closed test copy no stranger can reach, from the launch release image, holding only the VER-002 and VER-005 made-up fixture files; komy creates a key in a separate test workspace of their Anthropic organization (spend limit about USD 20, standard keeping, same model, instructions and slot lists) from their tablet and hands it to that copy as a hidden setting, never through chat; every fixture is sent in English and Swahili for step 1 and step 2 and ends shown, refused with its reason, or no reply with its class; time-budget and short-failure fixtures are sent once more at the end; any fixture still without a reply makes the run incomplete, not counted for LP-P5 and rerun in full with a fresh key, and a fixture failing again goes to komy by name as a defect against NFR-002 or ADR-006; the report names the release fingerprint and model and, per language and step, the totals (shown plus refused plus no reply), the refused share and each reason; from v016 (requirements v035 VER-039, design v031 "Deployment" and ADR-004 "Outcome and reasons") it also names each reviewed list's fingerprint, gives one category per refusal reason with the ordinal sub-reasons (a) to (e), names for each (a) refusal the ordinal and its neighbouring word with the tester's marking ("counts things or a share, not an entry" or "could be a time word or fixed phrase", only the second shown to komy as a possible entry), counts the shown ordinal timings with whether each matches the tables, and marks shown timings that an unlisted health, money or laying-end word let through (Q-208), still holding no reply text; no refused reply is shown to anyone as a plan; komy deletes the key and its removal is recorded (VER-205); the run is repeated after any later pre-launch change to the check, any reviewed list (a struck entry included; ADR-004 (3b)), the AI instructions or the slot list. The run costs at most about KES 1,200 at the design's estimates, on komy's Anthropic bill, outside the live planner's KES 25,000 cap. The closed copy's live-client mechanism and komy's key hand-over are this slice's packet's to settle, as review design-016 says. The live planner's workspace, key and backstop (DEC-011, DEC-017) are untouched. Verification: VER-016 (records ready), VER-020 (automated part), VER-023, VER-029, VER-039, VER-204 (with the three new refusal cases), VER-205 (the VER-039 run: key removed, report totals), VER-221 (automated part; its launch inspection is SLICE-016's), VER-202 (its measure and held requests, as VER-221 uses them), VER-013. (v022, question 6 (a)) First, before the ADR-025 work, one small fixes task for the SLICE-014 leftovers placed here under "SLICE-014 carry-overs": the port test of `tests/test_planner_task061.py` and the `[error-sw]` no-outbound test of `tests/test_planner_client.py` hardened (the no-outbound property kept, only the timing budget and port handling made firm), the `reconciled` helper of `tests/test_planner_task067.py`, the closed-copy settings docstring, the keyed address search added to TASK-068's search, the task056 AC1 weakness confirmed with the lead, and two planner-only guards on komy's page (`findings.history()` before the finding table exists; a table file that fails to parse while a pause is in force), each kept test line only with the sponsor's allowance (ADR-018, VER-219) and the harm pause's rules unchanged (ADR-012). On question 6 (b) none of this is built and the rows stand as named limits. On question 7 (a), the launch release is deployed to the hosted test copy in the VER-039 key sitting, a platform backup first, the planner left as komy chooses, both stand-ins on and no AI key on the copy (CON-004); on (b) the copy stays on c95909a.
Carries: From SLICE-009's end list (komy, 2026-12-12): the money count's English lines get their Swahili entries in the wording list made ready here, and the wording list's new fingerprint needs komy's approval before launch (already refused at startup while unapproved, ADR-014). The items komy kept as built (two number formats for the budget, the setup-loss line in two places, no month on the top line's range) are listed for the LP-P10 read-through material. Q-187 (risk-owner, non-blocking): whether RISK-012's medium likelihood still holds is judged by komy when the VER-039 report is in; the lead puts it to them with the report. VER-039 has no pass mark: komy decides from the report whether launch goes ahead (LP-P5, recorded under VER-028 in SLICE-016). (Revised 2026-12-30, from "SLICE-013 carry-overs") Q-228 (a): T-088's mail-send carry and its missing key or model carry, and the production front-door presence (the value itself stays SLICE-016's VER-203 re-check); RISK-229 and RISK-230 as komy accepted them on 2026-12-30. The VER-039 report states that no short failure was retried (the client as built; ADR-006 allows at most one), as SPIKE-011's report did ("ADR-006 retry"). (v022, "SLICE-014 carry-overs") the small fixes task's items (question 6); SLICE-014's 16 added `wording.json` lines join the wording list whose fingerprint komy approves before launch (ADR-014).
Packet-watch: (revised 2026-12-30) One shared file only: `config/settings/base.py`, exactly the one added `EMAIL_TIMEOUT` line (with at most one comment line) at the end of the file after every line it then holds, as design v040 "Order of edits to shared files" states, named in the packet with the sponsor's allowance (CON-001, ADR-015) and with the note that I-001's mails get the same limit; `git diff <Base-sha>` of the file shows only those added lines, and the kept tests `tests/test_planner_task048_inventory.py::test_ac6_the_two_shared_files_only_add_lines_to_their_base` and `tests/test_log_limits_deploy.py` pass unchanged (VER-221). `apps/core/alerts.py`, every other `config/` file, `deploy/` (no `GUNICORN_CMD_ARGS` is added to a deploy file) and every runbook stay byte-identical; a need to change one stops building and returns to planning. No `PLANNER_MODEL` in any settings module (kept test `tests/test_planner_client.py::test_ac4_no_covered_model_is_configured_in_any_settings_module`). The refusals, the hold and their logs record setting names, the mail sender's name and `EMAIL_TIMEOUT` only, never a key, password, host or address (komy as data-owner, 2026-12-30); nothing about a farmer or an address is kept by the hold. The small fixes task of SLICE-014 must be on main first (see "Dependencies and decoupling"); (v022) met, TASK-061 at ec2f71a. (v022) The packet keeps the TASK-027 flake rule and adds, until the small fixes task merges (or for the slice on question 6 (b)), one unchanged re-run of the same head, both attempts recorded, when the only failure is `tests/test_planner_task061.py::test_ac4_an_interrupted_run_leaves_no_process_and_frees_the_port[twice]` or `tests/test_planner_client.py::test_ac5_the_full_flow_makes_no_outbound_connection[error-sw]` (komy's answers on pull requests 77 and 81); a second failure at the same head, or any other failure, stops building. The 2027-01-12 rerun rule ended with TASK-061. The guards on komy's page change no harm-pause rule; a need to change one returns to planning (ADR-012). The test key never appears in any file, artifact, log or chat (data handling policy; RISK-208's v017 treatment covers the leak case, worst case about USD 20 with no farmer data). The run never uses the hosted test copy, production, or the live planner's key. If the packet cannot keep the key out of building-team sessions with the hidden-setting mechanism, it stops and returns to the lead rather than choosing another route (DEC-042 Option B was not chosen).
Dependencies: SLICE-009 to SLICE-014 and SLICE-017 (met, v022, main ec2f71a; for ADR-025, SLICE-013's alerts and SLICE-014's small fixes task on main); for the small fixes task, komy's answer to question 6 and the sponsor's allowance for its test lines; for the hosted deploy, question 7; the sponsor's allowance for the `config/settings/base.py` line; for the VER-039 run, the launch release's check, reviewed lists, AI instructions and slot list, a closed test copy, and komy's separate Anthropic test workspace and per-run key
Not-applicable: RISK-007 - the roadmap's medicine, vaccine and dose checks are built in SLICE-010; the VER-039 run only reports what the launch release's check refuses, and adds no rule; RISK-212 - remakes are unchanged since SLICE-014; RISK-218 - the picture company's keeping and the zero-retention request are komy's records in SLICE-016; RISK-223 - the base's planner tests named for removal are removed in SLICE-009, and this slice removes none; ADR-001 - no identity is read; ADR-005 - no new public address and no token handling; ADR-010 - the inventory exception and interim state are built in SLICE-012, and the lawyer's check of the exception is LP-P4 in SLICE-016; ADR-022 - the picture connector is unchanged since SLICE-012, and the production key and backstop are SLICE-016; RISK-006 - the day's 60 and how it is counted are unchanged, and the new refusals and the mail limit add no retry; RISK-216 - the picture loop and the job heartbeat are unchanged; the mail limit only shortens a job's wait on a silent mail server (VER-221's job case); ADR-007 - the locked money check is unchanged, and alert (c) keeps its place as built; ADR-019 - the picture pot is unchanged; ADR-020 - the picture loop is unchanged; only an email it sends now gives up after 10 silent seconds

## SLICE-016 - Launch: farmers in Kenya use the planner on the live website
Owning-gate: 5
Links: OUTCOME-001, BR-007, BR-009, BR-012, CON-001, CON-002, RISK-004, RISK-009, RISK-015, RISK-017, RISK-202, RISK-203, RISK-206, RISK-208, RISK-218, RISK-222, RISK-229, RISK-230, ADR-002, ADR-003, ADR-006, ADR-008, ADR-010, ADR-013, ADR-014, ADR-021, ADR-022, ADR-025
Horizon: later
Order: 16
Actor-outcome: on the day komy turns the production switch on, farmers in Kenya reach the planner from the live front page and get plans built only from approved tables in the translator's and lawyer's approved words, under Anthropic terms komy accepted, from a planner database on a Kenyan host with no backup, archive or snapshot; pictures go to the picture company only as LP-P8 allows; komy can judge the target of 20 step 2 plans a month.
Includes: outcome and hypotheses only (see "Later"). Records LP-P3 to LP-P10 (VER-028), SPIKE-006 on the chosen host, VER-019, VER-203's front-door re-check, (revised 2026-12-30) VER-221's launch inspection on production's own environment, VER-213 repeated on the production host, the launch-time release within 7 days, LC-1 and LC-2 within 3 months after launch.
Carries: (v020) the three SLICE-012 items for the first real pictures (see "SLICE-012 carry-overs"). (v021, "SLICE-013 carry-overs", outcome level only): production's trusted front-door setting set and proven by VER-203's re-check, the front door's name lookup answering at once and the IPv6 question checked again on the production host; the Claude key and model settings shown to hold values, by name only, before the switch-on; the mail-send timeout, a named limit until a design addition lets a slice build it (question 2). (Revised 2026-12-30, Q-228 (a), design v040) The key, model and front-door presence checks and the mail time limit are now built in SLICE-015 (ADR-014, ADR-025; VER-204, VER-221), so the guided key and model check and the mail-limit check leave this slice, except: VER-221's launch inspection, by the tester with komy inspecting as architect, before the switch is first turned on and in any release that changes the mail sender, recording whether `NAKURU_EMAIL_BACKEND` is set, the effective mail sender's name and `EMAIL_TIMEOUT`, and the web service's worker count and `GUNICORN_CMD_ARGS` thread and timeout numbers read from the running web process (names and numbers only, never a host, user or password); the switch stays off if the sender is not Django's SMTP sender until that sender's own limit of at most 10 seconds is shown or the value is changed, and if the values are not 2 workers, 8 threads and 120 seconds until VER-221's repeated-fault step and VER-202 pass with them or they are changed (ADR-025 (2a), (4)). No deploy file sets `GUNICORN_CMD_ARGS`, so production's value is only known from this inspection. VER-203's production front-door re-check (the value right, not only present; RISK-230) also stays; production's environment must hold the front-door value before the switch can turn on. Whether a later change of `GUNICORN_CMD_ARGS` or `NAKURU_EMAIL_BACKEND` in production's environment triggers the inspection again is question 5. Production's mail server (no `EMAIL_HOST` in `config/settings` at c95909a) is the platform's, through the lead to I-001 and SPIKE-006.
Dependencies: SLICE-015 (its ADR-014 and ADR-025 work in the launch release); LP-P3 to LP-P10; the production host; (v022) the designer's VER-221 trigger addition for Q-231 (a), before SLICE-016's packet
Not-applicable: RISK-207 - launch changes only production's environment settings (the switch, keys, the front-door value), no shared file; the one `config/settings/base.py` line is SLICE-015's; RISK-223 - no planner test is removed at launch; ADR-001 - the module boundary is unchanged since SLICE-009; ADR-004 - the check is unchanged since SLICE-015's test set; ADR-005 - link handling is unchanged since SLICE-012; ADR-009 - the rights section is unchanged since SLICE-012; ADR-015 - launch changes only production's environment settings, no shared file; the one `config/settings/base.py` line is SLICE-015's; ADR-018 - no planner test is removed at launch; ADR-020 - the picture loop runs in the worker as on the hosted test copy; the launch inspection reads the web service's worker, thread and timeout values only

## Repository
**v022 (read-only, 2027-01-02).** In `/home/user/kenya-poultry`, `git
rev-parse HEAD` is **ec2f71a34e60d6b53f329cad3441b1d515cdcd55** with a
clean tree (local branch `claude/lucid-curie-wz63i0`), and the
remote-tracking `origin/main` holds the same value (not re-fetched; the
local `main` ref is stale at e9ba68d and is not used). From c95909a
(MANIFEST.md "Base-sha") `git log --first-parent` shows eight merges and
no direct commit, all handoff v055's own tasks: pull requests 74
(4370515, TASK-061), 75 (76dfd79, TASK-062), 76 (ba1735e, TASK-063), 77
(63dba8c, TASK-064), 78 (48b9869, TASK-065), 79 (c1da516, TASK-066), 80
(af81b83, TASK-067) and 81 (ec2f71a, TASK-068). `git diff --name-only
c95909a ec2f71a` changes 50 paths:
- `apps/planner/` only for code: new `findings.py`, `harm.py`,
  `remake.py`, `resume.py` and `management/commands/set_restore_day_count.py`;
  changed `backoffice.py`, `claude_alerts.py`, `claude_money.py`,
  `client.py`, `fit_tables.py`, `jobs.py`, `limits.py`, `models.py`,
  `picture_loop.py`, `picture_money.py`, `pictures.py`, `plans.py`,
  `routers.py` and `views.py`; migrations 0022 to 0026 added;
  `wording.json` 16 lines added, 0 removed;
- `templates/planner/page.html`, `plan.html`, `step2.html` (the planner's
  own pages; `_front_link.html`, `_marker.html`, `_tab.html` unchanged);
- `tests/`: eight new task test files and two new closed-copy helpers
  (`planner_task068_copy.py`, `planner_task068_settings.py`); kept files
  changed only in `test_planner_task056.py`, `test_planner_task057.py`,
  `test_planner_task059.py` and `planner_closed_copy_settings.py` (K2
  for TASK-061);
- `docs/evidence/TASK-061-evidence.md` to `TASK-068-evidence.md` (new).

`git diff --name-only c95909a ec2f71a` over the protected and shared
paths (`config/`, `apps/core/`, `apps/ops/`, `apps/web/`, `templates/web/`,
`deploy/`, `docs/runbooks/`, `Dockerfile`, the dependency files,
`.github/`, `check.py`, `lists/`, `logs.py`, `money_count.py`) is empty.

**Drift against c95909a for SLICE-015's paths: packet-only.** Evidence,
path by path, against the interfaces SLICE-015 builds on:
- `config/settings/base.py` (ADR-025's one line), `apps/core/alerts.py`
  (unchanged by design v040), `deploy/` and `compose.yaml` (the
  `--workers 2` command VER-221 starts from), and the kept tests
  `tests/test_planner_threads.py`, `tests/test_planner_task048_inventory.py`,
  `tests/test_log_limits_deploy.py` and `tests/test_planner_client.py`:
  unchanged, so design v040 "Order of edits to shared files" applies as
  written;
- the startup checks: `apps/planner/apps.py` and `picture_status.py`
  unchanged; `picture_money.py` changed only in its hold, settle,
  reconcile and report functions, not its `startup_check`;
- where ADR-014's new refusals read their settings: `address_limit.py`
  (the front-door setting) unchanged; in `client.py` the model and key
  reading is unchanged, the diff adds only a raw-form digest to the
  error-answer form (TASK-061, T-088 finding 1);
- ADR-025's request-path alerts: `claude_alerts.py` changed exactly as
  delivery v021 planned for SLICE-014's small fixes task (the repeat key
  from the raw-form digest; the error line names the kind only); alert
  (c) stays whole or nothing inside one `_send`, which ADR-025 (2) and
  (2a) wrap; the two front-door alerts in `address_limit.py` are
  unchanged.
No approved outcome, constraint or interface is affected, so the refresh
is a new Base-sha for SLICE-015's packet (ec2f71a, read again at Gate 6),
never a silent substitution. Whether to record it is the lead's, with
the authorized human. The hosted test copy still runs c95909a.

**v021 (read-only, 2026-12-29).** In `/home/user/kenya-poultry`, `git
rev-parse HEAD` is **c95909a534d5fa3d8cbb4cff21cab62c41db4977** with a
clean tree (local branch `claude/lucid-curie-wz63i0`), and `git
ls-remote origin refs/heads/main` returns the same value. From 973f784
(MANIFEST.md "Base-sha") main has four first-parent merges and no direct
commit, all handoff v054's own tasks, each merged after its review, tester
and CI under komy's standing approval of 2026-12-21: pull request 70
(c8a6964, TASK-056, T-086), 71 (973a4ee, TASK-057, T-087), 72 (a396163,
TASK-058, T-088) and 73 (c95909a, TASK-059, T-089). `git diff --name-only
973f784 c95909a` changes 32 paths:
- `apps/planner/` only for code: new `address_limit.py` and
  `claude_alerts.py`; changed `backoffice.py`, `claude_money.py` (the
  Claude-pot locked step, lead ruling F-141), `client.py` (the error-answer
  form only; both instruction texts and the request builder untouched),
  the planner's own `jobs.py`, `limits.py`, `models.py`, `routers.py` (one
  name, T-086), `standin.py` and `views.py`; migrations 0020 and 0021
  added (21 and 16 lines, none changed); `wording.json` 4 lines added
  (`message_day_limit`, read by komy, K1), none changed;
- `tests/`: four new task test files and two new closed-copy helpers;
  `tests/conftest.py` 10 lines added (K2 (1)); kept planner tests changed
  only in `test_planner_client.py`, `test_planner_task021.py`,
  `test_planner_task023.py`, `test_planner_task028.py`,
  `test_planner_task029.py`, `test_planner_task031.py` and
  `test_planner_task049_confirm.py`, each under komy's recorded
  allowances (K2 (2), the 2026-12-28 S1 allowance and the 2026-12-29
  helper pass-through; T-086, T-087, T-089 Decisions logs);
- `docs/evidence/TASK-056-evidence.md` to `TASK-059-evidence.md` (new).
`git diff --name-only` over the packet's protected paths (`check.py`,
`lists/`, `logs.py`, `money_count.py`, every picture module, `config/`,
`apps/core/`, `apps/ops/`, `apps/web/`, `apps/ledger/`, `apps/numreader/`,
`templates/`, `deploy/`, `Dockerfile`, `docs/runbooks/`, the dependency
files and `.github/`) is empty. So the drift is **packet-only**: every
change is handoff v054's approved work inside its allowed paths, and no
approved outcome, constraint or interface is affected. The trusted
front-door setting is read by the planner's own code from the process
environment (no new name in `config/settings/base.py`), as v054 ruled;
on the hosted test copy it is one line in the copy's settings file, set by
komy in TASK-060, and production has none yet (SLICE-016). The hosted test
copy runs c95909a since TASK-060. Gate 6 reads the base again when it
writes SLICE-014's packet.

**v020 (read-only, 2026-12-27).** In `/home/user/kenya-poultry`, `git
rev-parse HEAD` is **973f7843eff082a80e30431ab41e93c6dcf072bf** with a
clean tree (local branch `claude/lucid-curie-wz63i0`), and `git
ls-remote origin refs/heads/main` returns the same value. From 139123d
(MANIFEST.md "Base-sha") main has one first-parent merge and no direct
commit: pull request 69 (973f784, parents 139123d and 29aa20b), handoff
v053's own TASK-055 (T-085), merged under komy's standing approval of
2026-12-21. `git diff --numstat 139123d 973f784` changes exactly three
paths: `deploy/server/Caddyfile` (3 lines added, none removed),
`tests/test_log_limits_deploy.py` (1 line changed, the Caddyfile digest
in `BASE_SHA256`) and `docs/evidence/TASK-055-evidence.md` (new). Both
shared-file changes are exactly what design v037 "Order of edits to
shared files" states and komy allowed as sponsor (Q-224). So the drift is
packet-only: no approved outcome, constraint or interface is affected.
The hosted test copy runs 973f784 since sitting B. Gate 6 reads the base
again when it writes SLICE-013's packet.

**v019 (read-only, 2026-12-25).** In `/home/user/kenya-poultry`, `git
rev-parse HEAD` is **139123d16b7a89650120e90c98e5e99a7d9d861d** with a
clean tree (local branch `claude/lucid-curie-wz63i0`), and `git
ls-remote origin refs/heads/main` returns the same value. From e9ba68d
main has six first-parent merges and no direct commit, all of them handoff
v051's own building tasks, each merged after its review, tester and CI
under komy's standing approval of 2026-12-21
(`docs/standing-approval-2026-12-21-to-launch.md`): pull request 63
(501bff4, TASK-048, T-077), 64 (1ff3f9e, TASK-049, T-078), 65 (4e60b0a,
TASK-050, T-079), 66 (01ad49d, TASK-051, T-080), 67 (0fec947, TASK-052,
T-081) and 68 (139123d, TASK-053, T-082). Every changed path (`git diff
--name-only e9ba68d 139123d`) is under `apps/planner/` (migrations 0016
to 0019 added, none changed), `templates/planner/`, `tests/`,
`docs/evidence/`, or is one of the three allowed shared files
(`apps/core/jobs.py` 1 line added, `config/settings/base.py` 8 added,
`apps/ops/inventory.py` 78 added, none removed). No `deploy/`, runbook,
`templates/web/`, dependency or CI file changed. The existing test lines
changed beyond v051's list carry komy's allowances recorded in the same
file (TASK-048's four, 2026-12-22; TASK-051's three, 2026-12-23;
TASK-052's `tests/test_log_limits_deploy.py` line 73, the planner log
module's digest, 2026-12-24). So the drift is packet-only: no approved
outcome, constraint or interface is affected. The hosted test copy still
runs 4aedfda (sitting B has not started).

**v018 (read-only, 2026-12-21).** In the read-only clone
`/home/user/kenya-poultry`, `git rev-parse HEAD` is
**e9ba68db22d30f3dc37f810c0cd66e1b08e8ebfc**, and `git ls-remote origin
refs/heads/main` returns the same value: main has not moved since v017
and MANIFEST.md "Base-sha" 372a70f's drift to e9ba68d is as v017 assessed
it. Nothing of SLICE-012 was built or merged under handoff v048 (TASK-047
changes no repository file and was stopped before its run). Gate 6 reads
the base again when it writes the packet.

**v017 (read-only, 2026-12-21).** `git -C /home/user/solaeg-art/kenya-poultry
fetch origin main` then `rev-parse origin/main`:
**e9ba68db22d30f3dc37f810c0cd66e1b08e8ebfc** (short e9ba68d), "Merge pull
request #52 from solaeg-art/t-059-restore-steps", 2026-12-21T02:43:04Z.
The value the lead passed in the request, `e9ba68d22d30f3dc37f810c0cd66e1b08e8ebfc`,
has 39 characters and lacks the "b" after "e9ba68d"; the repository's
value above is used. From 372a70f (v016's base) to e9ba68d main has seven
first-parent merges and no direct commit: pull requests 57 to 62 (handoff
v046's TASK-041 to TASK-046) and 52 (handoff v044's TASK-040, with main
merged into its branch first, f2cd88c). Every changed path
(`git diff --name-only 372a70f e9ba68d`, 41 paths) is under
`apps/planner/` (the check, `claude_money.py`, `list_review.py`,
`plans.py`, the five reviewed list files, two management commands),
`tests/` (planner tests and fixtures), `docs/evidence/` (TASK-040 to
TASK-046) or `docs/runbooks/restore.md` (TASK-040's one block, which
design v024 places): no other shared file, template, style, URL, deploy,
dependency or CI file changed. All of it is approved packet work, so the
base moves with no change to any approved id; Gate 6 records it. From the
hosted copy's last recorded commit 4aedfda to e9ba68d, the only paths
outside `apps/planner/`, `templates/planner/`, `tests/` and
`docs/evidence/` are `docs/runbooks/restore.md`, and the added planner
migrations are 0010 to 0015, all additive. The read-only clone's local
`main` branch is behind `origin/main` (clean tree); whoever may change the
clone fast-forwards it before building. CI's push run on e9ba68d was
still in progress at this read (check run 156497774966); the pull
request's run at the same tree passed (6277 passed, 7 skipped, as the lead
recorded).

**v016 (read-only, 2026-12-18).** Read through the GitHub API (`gh api`,
read-only), because both local clones are shallow and not fetched since
2b70b12 and b991c23. On GitHub, solaeg-art/kenya-poultry `main` is
**372a70f66eef6b96bd83329d5cc5c9f56d9e1f0d** (short 372a70f), "Merge pull
request #56 from solaeg-art/t-069-number-traps", merged
2026-12-18T08:26:20Z. From MANIFEST.md "Base-sha" 6e2c3a8 it is 24 commits
ahead and 0 behind: pull requests 48 to 51 (handoff v044's TASK-036 to
TASK-039) and 53 to 56 (the owner-approved T-061, T-064, T-067 and T-069,
outside any packet). Every changed path (compare 6e2c3a8...372a70f) is
under `apps/planner/`, `templates/planner/`, `tests/` (planner tests and
fixtures, and `tests/conftest.py`, whose added made-up exchange-rate lines
komy allowed as sponsor at the v044 authorization) or `docs/evidence/`:
no shared platform file, style, URL or deploy file changed. Pull request
52 (TASK-040, which adds the restore runbook block) is open and not on
main. This map takes 372a70f as SLICE-017's starting point; Gate 6 reads
the packet's base SHA from the repository then, and has the drift since
6e2c3a8 assessed (T-061 to T-069 are not packet tasks), never by silent
substitution. The hosted test copy is unchanged by these merges.

**v014 (read-only, 2026-12-15), kept for the record.** On GitHub, solaeg-art/kenya-poultry
`main` is **6e2c3a806a7227d79af5c8a7b640e1758f9d2e30** (short 6e2c3a8),
"Merge pull request #47 from solaeg-art/t-054-drawing-restyle", merged
2026-12-15T02:04:46Z, with parents b44fb933731109dcdc0d7244db2e25c181125bea
(MANIFEST.md "Base-sha", handoff v042's base) and the TASK-034 branch head
e2f71e393b24c26619a2608c2d39ea59306a6188. So from b44fb93 to 6e2c3a8 there
is exactly one merge, handoff v042's own TASK-034, and no direct commit.
Every path it changes (`git diff --name-only b44fb93 e2f71e3` in
`/home/user/nakuru-poultry-platform`) is under `apps/planner/`,
`templates/planner/`, `tests/` (planner tests and fixtures only) or
`docs/evidence/`: no shared platform file, template, style, URL or deploy
file changed. The read-only clone is on branch `t-054-drawing-restyle` at
e2f71e3 with a clean tree; its local `main` and `origin/main` still read
b44fb93 because it has not been fetched since the merge, so Gate 6 reads
the packet's base SHA from the repository after a fetch by whoever may
change the clone, never by substitution. This map takes 6e2c3a8 as
SLICE-011's starting point. The hosted test copy is not changed by these
merges; it changes only in TASK-032's sitting.

**v013 (read-only, 2026-12-14), kept for the record.** In `/home/user/nakuru-poultry-platform`
`HEAD`, local `main` and `origin/main` are
**b44fb933731109dcdc0d7244db2e25c181125bea** (short b44fb93), and the
working tree is clean. MANIFEST.md "Base-sha" is still handoff v041's
4aedfda162c7060d8fceaf153cb6adaf61380595. From 4aedfda to b44fb93 there
are 9 pull-request merges and no direct commit on main: pull requests 38
to 45 are handoff v041's own tasks (TASK-033, TASK-025 to TASK-031), and
pull request 46 is T-053 (step 2's printed boxes fit A4, English "their
day"), merged on 2026-12-14 under komy's approval of its spec, outside
v041. Every changed path (`git diff --name-only 4aedfda b44fb93`) is under
`apps/planner/`, `templates/planner/`, `tests/` (planner tests and
fixtures only) or `docs/evidence/`: no shared platform file, template,
style, URL or deploy file changed. This map takes b44fb93 as the starting
point for the restyle; Gate 6 records the packet's base SHA from the
repository and has the drift since 4aedfda assessed (T-053 is not a v041
task), never by silent substitution. The hosted test copy is not changed
by any of these merges; it changes only in TASK-032's sitting.

Earlier, kept for the record. Execution base for SLICE-010 in v010:
**5407f9989900c8fe609aaf5b4e06338b7452b819**
(short 5407f99). Read-only on 2026-12-12 in
`/home/user/nakuru-poultry-platform`: `HEAD`, local `main` and
`origin/main` are 5407f9989900c8fe609aaf5b4e06338b7452b819, equal to
MANIFEST.md "Base-sha", and the working tree is clean. The last merge is
pull request 36 (TASK-023). From 1756d3c (v009's base) to 5407f99 there are
exactly the 7 SLICE-009 merges, pull requests 30 to 36 (TASK-017 to
TASK-023), and no direct commit. Every changed path
(`git diff --name-only 1756d3c 5407f99`) is under `apps/planner/`,
`templates/planner/`, `tests/` (planner tests and fixtures only) or
`docs/evidence/`: no shared platform file, template, style, URL or deploy
file changed, as design v015 and v017 "Order of edits to shared files"
require. These changes are the approved SLICE-009 packet's own work, so
they touch no approved outcome, constraint or interface beyond what
handoff v037 allowed. The hosted test copy runs the same commit since
2026-12-12 (K14 and K34 of the sitting record). Design v017, like v015,
states the shared files as at 1756d3c, and none of them changed by
5407f99; the step 1 points v029 and v017 changed after SLICE-009 was
built are placed in SLICE-010.

## Questions for komy
**v022.** No question blocks approving this map. Question 5 is answered
(Q-231 (a)): the designer adds the trigger before SLICE-016's packet.
Two new questions, both non-blocking for this map and needed before
SLICE-015's packet:

6. **Fix SLICE-014's leftovers first** (product owner; the test lines also
   as sponsor). SLICE-014 left two tests that sometimes fail on a slow
   machine (each was re-run once on your answer), a test helper that
   would break on a warning, an out-of-date note in a test file, one
   extra address search, and two small guards so your planner page stays
   open during a pause if a table file is broken or the database is
   mid-update (see "SLICE-014 carry-overs").
   - (a) Fix them in one small task at the start of SLICE-015, as you
     chose for SLICE-013's leftovers (Q-227). Recommended: SLICE-015
     works on the same alert and test paths, so firm tests first mean
     fewer false stops. You allow the changed test lines.
   - (b) Leave them: each stays a named limit, and the two flaky tests
     keep a "re-run once, unchanged" rule for the whole slice.
7. **Update the hosted test copy in SLICE-015** (product owner). It
   still runs the version from before SLICE-014; the harm pause and its
   five database changes have only run on closed copies.
   - (a) Move it to the launch release in the same sitting as the VER-039
     key step, a backup first. Recommended: the launch release gets one
     real-server rehearsal before production, with no extra sitting.
   - (b) Leave it on c95909a; the first real-server run of these changes
     is then the launch release in SLICE-016.

For the lead (v022): the cleartext-address rows, the named limits'
residuals under RISK-002 (owner komy as risk-owner) and the task056 AC1
item's meaning (see "SLICE-014 carry-overs") are the lead's to pass on;
the Q-231 (a) design addition goes to the designer before SLICE-016's
packet.

**v021, revised 2026-12-30.** No question blocks approving this map or
SLICE-014's packet. Questions 1 to 4 below are answered (MANIFEST.md
Q-227 to Q-230): 1 (a) fix them, the small fixes task is in SLICE-014;
2 (a) build them in now, design v040 holds them and SLICE-015 builds them
(header, point 2); 3 (a) leave the runbook lines; 4 (b) no sitting. One
new question, non-blocking, for komy as architect, needed before
SLICE-016's packet (review design-039 observation 1):

5. **When the launch inspection is done again** (architect). Before the
   switch is first turned on, the tester checks two settings on the live
   site that the alert-email safeguard relies on: which mail sender it
   uses, and how many workers and threads the web part runs with. The
   design repeats that check only in a release that changes the mail
   sender. Both settings can also be changed on the server without a
   release, and then nobody would check them again.
   - (a) Also repeat the check whenever either setting is changed on the
     live site, the switch staying off until it passes. Safer; one more
     step for whoever changes them. It adds a trigger to VER-221, so the
     designer records it first (a small design addition).
   - (b) Keep the design as it is: the check runs before the first
     switch-on and in any release that changes the mail sender. No design
     change; a later change on the server goes unchecked (within RISK-203
     and RISK-229 as accepted).

For the lead (revised 2026-12-30): "ADR-006 retry" is no longer
untraced; its likely source is recorded under "SLICE-013 carry-overs"
for the lead to confirm. The `EMAIL_HOST` note goes to I-001's owner and
SPIKE-006. The residual risks named below now also include RISK-229 and
RISK-230, which komy accepted as risk-owner on 2026-12-30 (this map
accepts none); RISK-203's hanging-send part is treated by ADR-025 in SLICE-015.

**v021.** No question blocks approving this map. Questions 1 and 4 are
for komy as product owner (question 1's test lines also as sponsor),
questions 2 and 3 as architect; SLICE-014's packet (Gate 6) needs
answers to 1 and 4, because they decide whether it holds a fixes task and
a sitting task. The map is drafted on answer (a) of question 1 and holds
both answers of question 4; the other answers remove one task each and
change nothing else. A sitting is not covered by komy's standing approval
of 2026-12-21, and neither are test-line allowances, so the lead cannot
answer 1 or 4 on komy's behalf.

1. **Small fixes left from SLICE-013** (product owner; the test lines
   also need komy's allowance as sponsor). After SLICE-013 the reviewers
   and testers left a few weaknesses, none of which a farmer sees today:
   one alert can be held back for a day when Claude sends an unusual
   error (T-088 finding 1); one error line could one day write more than
   it should (T-088 finding 8); and four test weaknesses can make a later
   test run fail for reasons that are not the code's (the 2027-01-12 date
   clash, the closed-copy test's worker-log check and process clean-up,
   the front-door setting not pinned, a test that does not restore a
   setting).
   - (a) Fix them in SLICE-014 as one small extra task, with komy's
     allowance for the changed test lines. One more task in the packet;
     the harm-pause tasks do not wait for it.
   - (b) Leave them as named limits. The alert item then becomes a launch
     check in SLICE-016; the test items stay with the rerun rules in
     SLICE-014's Packet-watch.
2. **Two launch safeguards the design does not yet hold** (architect;
   any answer but "leave them" is a Gate 4 return). (i) A mail or SMS
   alert that hangs holds the farmer's page until it ends, because no
   send time limit is set; the fix needs a platform file the design does
   not let I-002 change (it touches RISK-203, waiting requests). (ii)
   Production would open the planner even with no Claude key, no model
   setting or no trusted front-door setting; with no front-door setting
   every visitor would share one daily limit of 5.
   - (a) Have the designer add them before SLICE-015's packet, so
     SLICE-015's startup checks refuse a missing key, model or front-door
     setting and a send time limit is built there.
   - (b) Keep them as guided checks in SLICE-016's launch steps (names
     only, no new rule) and the send time limit as a named limit. This
     map is drafted on (b), which needs no design change.
3. **Runbook lines that say "ask the lead"** (architect). The restore
   runbook's planner block says, for the picture pot's two steps and for
   step (4), that the way to do it "is built later; until then ask the
   lead". The picture-pot commands exist since SLICE-012, and step (4)'s
   way arrives with SLICE-014. The design lets no existing runbook line
   change, so the lines stay as they are unless the design allows it.
   - (a) Leave them: in a restore the lead gives the exact lines, as the
     runbook says.
   - (b) Have the designer allow a small runbook update naming the
     commands, built in SLICE-014 or SLICE-015 (a Gate 4 return).
4. **Whether SLICE-014 ends with a hosted sitting** (product owner). No
   check of the slice needs the hosted test copy; every one runs on test
   copies with made-up data.
   - (a) A short guided sitting at the end of SLICE-014: a backup, a
     deploy of main, and komy trying a pause, a finding and a resume on
     the hosted copy from the tablet. komy practises the steps they would
     use in production; one more sitting.
   - (b) No sitting: the hosted copy stays on c95909a until the next
     sitting komy has (none is planned before launch, since SLICE-015's
     VER-039 run never uses the hosted copy). Fewest sittings.

For the lead, not questions for this map:
- **Approval.** Under komy's standing approval of 2026-12-21 the lead may
  approve this map as product owner and delivery representative, as for
  v017 to v020; whether `pex.sh` accepts that receipt is the lead's to
  settle. `delivery_feasibility=required`: feasible from main c95909a,
  with no account, key or money.
- **Outside this map** (see "SLICE-013 carry-overs"): the cleartext
  address in `evidence/T-044-colours/guide.md` (claude30) and the server
  address in `docs/runbooks/droplet-deploy.md` (execution repository,
  around line 174), both for the lead under the data handling policy,
  with komy as data-owner; removing them from the files leaves them in
  git history. The source of "ADR-006 retry" in the 2026-12-29 handover,
  which the slicer could not trace. The restore reconcile with no room
  check stays RISK-213's residual, komy as risk-owner.
Residual risks named, not accepted here: RISK-204 (farmers sharing an
address share its limit; now also: with production's front-door setting
missing, all visitors would share one), RISK-006 (retries in an Anthropic
outage can use up the day's 60), RISK-203 (a hanging alert send holds a
request; question 2), and SLICE-014's own RISK-210, RISK-212 and
RISK-226 in their accepted wording; owner komy as risk-owner.
Non-blocking, unchanged: Q-187, Q-194, VER-213 (1) and (3).

**v020.** One choice for komy as product owner affects the Now slice. It
does not block approving this map, which records both answers, but
SLICE-013's packet (Gate 6) needs it, because it decides whether the
packet holds a hosted task. A sitting is not covered by komy's standing
approval of 2026-12-21 ("not money, keys, sittings or the launch"), so
the lead cannot answer it on komy's behalf.

1. **Where SLICE-013's hosted VER-203 step goes** (product owner; the
   "Next" note (written in v017, kept in v019) proposed folding it into another sitting; not decided
   here). The step deploys main to the hosted test copy, with a backup
   first, and tries two real addresses and a forged header through the
   real front door, with komy at the console and tablet.
   - (a) A short guided sitting of its own at the end of SLICE-013, after
     its tasks merge. SLICE-013 is done when it passes; the hosted copy
     shows the daily limits at once. One more sitting.
   - (b) Folded into the next sitting komy has, proposed as SLICE-015's
     VER-039 key sitting, carried with its id as TASK-032 once was.
     SLICE-013's building work is complete when its tasks merge, but the
     slice stays not done until that sitting; the hosted copy keeps
     running 973f784 until then, and SLICE-014's merges join the same
     deploy. Fewest sittings.
   The slicer offers no recommendation as a decision: (a) closes the slice
   sooner and checks the real front door before SLICE-014 builds on the
   hosted copy; (b) saves a sitting, as komy asked before (v017).

For the lead, not questions for this map:
- **Approval.** Under komy's standing approval of 2026-12-21 the lead may
  approve this map as product owner and delivery representative, as for
  v017 to v019; whether `pex.sh` accepts that receipt is the lead's to
  settle. `delivery_feasibility=required`: feasible from main 973f784,
  with no account, key or money.
- **Mentions with SLICE-013's packet** (information; any change komy's):
  TASK-022's reviewer low note; the late Confirm under a closed picture
  gate.
- **Outside this map** (see "SLICE-012 carry-overs"): the cleartext
  address in `evidence/T-044-colours/guide.md` and K42's printed host
  name (the lead, data handling policy); the restore reconcile with no
  room check (RISK-213's residual, komy as risk-owner).
Residual risks named, not accepted here: RISK-204 (farmers sharing an
address share its limit) and RISK-006 (retries in an Anthropic outage can
use up the day's 60), both in their accepted wording; owner komy as
risk-owner. Non-blocking, unchanged: Q-187, Q-194, VER-213 (1) and (3).

**v019.** No question blocks this map, and it asks komy no new choice:
the fix itself is design v037's, approved by komy on 2026-12-25, and the
sponsor's allowance for the Caddyfile lines and the one I-001 test line
is answered (Q-224, "Allow both (Recommended)", receipt
user-turn:2026-12-25/Allow both (Recommended)). Under komy's standing
approval of 2026-12-21 the lead may approve this map as product owner and
delivery representative; whether `pex.sh` accepts that receipt is the
lead's to settle. Named, not accepted here: RISK-201's residual in its
pass-038 wording (owner komy as risk-owner, accepted 2026-12-25). One
fact for execution, not a question: the Caddy version actually running
on the hosted copy is recorded in sitting B, because `caddy:2` is not
pinned (design v037 VER-201). Still open from TASK-054's record and
outside this map: komy moved the big-flock picture check to the first
real pictures before launch (T-084, user-turn:2026-12-25/Yes, move it).

**v018.** No question blocks this map, and it asks komy no new choice:
the model (DEC-046), `complexity` (Q-214), the sunburst comparison
(Q-215) and the money rules (Q-216 to Q-222) are already komy's answers,
and TASK-032 stays folded into the one hosted sitting as komy approved in
v017. Under komy's standing approval of 2026-12-21 the lead may approve
this map as product owner and delivery representative; whether `pex.sh`
accepts that receipt is the lead's to settle.

komy's own points in SLICE-012 under v018 (not questions for this map;
the packet names each with its task): sitting A's run on flare with the
sunburst comparison, on the spike project and key komy already set up;
reading the report as risk-owner (RISK-227) and for the Swahili spelling
(Q-167), and the sunburst picture as information only; **confirming the
picture hold and the per-plan limit as sponsor after the report** (Q-219,
Q-220), and deciding as sponsor if a picture uses more than about 1,650
tokens (DEC-041); deleting the key and removing the network secret after
the run; the one batch reading of new Swahili lines; sitting B.

Residual risks named, not accepted here (all accepted by komy in their
current wording): RISK-228 (OpenAI changes the model behind the flare
name; owner komy as risk-owner), RISK-217 and RISK-020 (a picture costs
more than its hold, pictures already running pass the budget, and
farmers who confirmed in time wait for their pictures), and those of
v017 below. Non-blocking, unchanged: Q-194, Q-187, VER-213 (1) and (3).

**v017.** No question blocks this map. Under komy's standing approval of
2026-12-21 the lead may approve it as product owner and delivery
representative, recorded as "approved under komy's standing approval of
2026-12-21"; whether `pex.sh` accepts that receipt for the delivery
approval is the lead's to settle. The map is drafted on the answer that
needs the fewest sittings:

1. **Where TASK-032 goes** (product owner; drafted on (a)).
   - (a) Folded into SLICE-012's one hosted sitting at its end: one
     backup, one deploy, one sitting for SLICE-010 to SLICE-012 and
     SLICE-017. **(Recommended:** fewest sittings, which komy asked for;
     nothing else needs the hosted copy sooner.)
   - (b) TASK-032 now, as its own sitting from main at e9ba68d, so komy
     and testers see step 2, the money limit and the new check on the
     hosted copy within days; SLICE-012 then needs a second hosted deploy
     at its end. One more sitting.

komy's own points in SLICE-012 (not questions for this map; the packet
names each with its task): komy's OpenAI organization and prepaid credit
under USD 3 (money, account); creating and deleting the spike key
(console); reading the spike report as risk-owner (RISK-227's numbers and
bays share; within komy's tolerance or back to the risk-owner) and the
Swahili label spelling (Q-167); one batch reading of the slice's new
Swahili lines (Q-177 practice); the one hosted sitting (console and
tablet, with the exchange rate set by komy). The lead mentions review
design-014's RISK-217 observation to komy with the packet (information
only; RISK-217 is already accepted).

Non-blocking, for the lead:
- **Q-194** (FR-024's Example phrase, data-owner) stays for the next
  requirements reopen; VER-216 (5) checks that no request holds a house
  size.
- **Q-187** (risk-owner) stays open until the VER-039 report (SLICE-015).
- **VER-213 (1) and (3)** (switch-off and planner database recreate on the
  hosted copy) are placed in no slice except their production repeat in
  SLICE-016; SLICE-012 rehearses only the picture part (2). Dropping the
  hosted planner database would delete visitors' plans (v018), a
  data-owner choice; this map leaves (1) and (3) to SLICE-016's production
  host, which holds no data, unless the lead wants (1) added to SLICE-012's
  sitting (a few minutes).

Residual risks named, not accepted here: RISK-227 (numbers or bays in a
picture; SPIKE-012 measures it, owner komy as risk-owner), RISK-001 and
RISK-018 (the big picture is more tempting to build from than the drawing
below it), RISK-221 (no person checks a picture before the farmer sees
it), RISK-217 (a rate or price rise leaves the third picture unpaid), all
accepted by komy in their current wording.

**v016, kept for the record.** One choice comes with approving this map (product owner and
delivery representative); this map is drafted on the recommended answer,
and the other answers change only two horizons and the "Now" text:

1. **SLICE-011's last step and the Now slice.** SLICE-011's money work is
   merged except TASK-040 (the restore steps), which may merge only after
   the I-001 test end is recorded. Only one slice can be "Now".
   - (a) TASK-040 becomes its own small waiting step, as TASK-032 did, and
     the new check slice SLICE-017 is Now; SLICE-012 (pictures) still
     waits for TASK-040. **(Recommended:** the check work needs nothing
     that is still open, and the VER-039 run before launch needs it.)
   - (b) Keep SLICE-011 Now until TASK-040 merges; SLICE-017 waits first
     in line, so the check work cannot start before the I-001 end.
   - (c) Put the check work inside SLICE-011. Not recommended: the money
     slice would then carry a second, unrelated outcome.

Non-blocking, for the lead to put to komy later:
- **When to be offered the first list entries** (product owner,
  risk-owner): FR-003's proposed time words, ordinal phrases and step
  openers, trigger and laying-end words and short forms, one by one.
  Proposed: once SLICE-017's rule is built, so komy sees for each entry
  any word another list refuses (ADR-004 (3.2)). Until then farmers see
  no change from the new lists; time words work in a language only after
  every trigger group of that language has an approved word.
- **FR-024's Example phrase** (Q-194, data-owner) was not taken up in the
  2026-12-18 reopen (outside its impact set); it stays for the next
  requirements reopen, and VER-216 (5) still checks that no request holds
  a house size.
- **Q-187** (risk-owner) stays open until the VER-039 report (SLICE-015).

Residual risks named, not accepted here: whether real Claude replies now
pass more often is unproven until VER-039 (RISK-012, owner komy as
risk-owner); unchecked ordinal timings and unlisted trigger words
(RISK-003, accepted by komy in its v031 wording).

**v015, kept for the record.** No question blocks this map. komy approves it as product owner and
delivery representative (v014: SLICE-010's building work recorded as
complete; SLICE-011 Now, then SLICE-012 with the big picture and Ruling
B; TASK-032 as its own small step waiting for the recorded end of I-001's
8-day test, not blocking SLICE-011).

Answered for v014: **where the carried sitting goes** (v013's first
non-blocking question). komy chose on 2026-12-15 "Start the picture
budget now" (MANIFEST.md reopen of 2026-12-15T02:19:11Z): TASK-032 becomes
its own small step and SLICE-011 becomes Now.

Non-blocking, for the lead to put to komy later:
- **FR-024's Example phrase** "it holds the sizes" (data-owner): design
  v022 proposes correcting it to "holds the bird type, number, part names
  and Nakuru" at the next requirements reopen; until then the statement
  governs and VER-216 (5) checks no request holds a house size.

Answered for v010 (MANIFEST.md "Questions", 2026-12-12):
- Q-178: SLICE-010's tasks merge to main as each passes ("Yes, as each
  task passes"); the hosted copy changes only in a guided sitting.
- Q-179: the Swahili "Hakuna" wording changes inside SLICE-010 ("Change
  the Swahili wording"); the form's fields, order and checks stay.
- Q-180: the FR-003 and NFR-006 wording is updated to DEC-033 ("Update
  the requirement wording"), written into requirements v029 with Q-181 to
  Q-186; design v017 follows, with DEC-042 Option A for VER-039 and the
  label counting of Q-188 and Q-189.

Still open elsewhere, not blocking this map: Q-187 (risk-owner, judged
when the VER-039 report is in, carried in SLICE-015).

### Answered earlier (v007 and v009, kept for the record)
komy answered the five questions of v007 as Q-175 (2026-12-11). They then
replaced its answer to question 1 with Q-176 (2026-12-11, Gate 5 reopen
of 18:50:17Z): "install the planner and dont wait for 8 days". So:
- the current I-001 8-day test (day 0 2026-12-11) is stopped, and that
  run is void;
- code joins main as each task passes;
- SLICE-009 goes onto the hosted test copy in one guided sitting as soon
  as it is built and checked;
- a new I-001 8-day test, including the new planner, follows that deploy,
  and I-001 is re-planned separately.

At the same approval, komy gave the sponsor's allowance for the packet's
listed test changes (the svg line included) and confirmed that the planner
stays on after the sitting (v018). The v007 questions are kept below for
the record, with komy's answers.

1. (Answered by Q-176, replacing Q-175's "join after day 8".) When does
   the new planner code join main, and when does it go onto the hosted
   test copy? As each task passes, and as soon as the slice is built and
   checked.
2. **Do you approve the order of the slices** (Now: SLICE-009, honest
   step 1; then step 2 with our drawing, Claude money, pictures, daily
   limits and alerts, harm pause, production checks; launch later)?
   - (a) Yes, as listed, with the drawing sample (SPIKE-010) as the first
     step of SLICE-010. **(Recommended)**
   - (b) Yes, but make the drawing sample part of the Now slice, so you see
     the drawing within days; the Now slice gets bigger.
3. **Two short tests need real accounts.** SPIKE-011 (how long and how much
   a step 2 costs with real Claude, made-up farms, about a day) needs your
   Anthropic organization and a temporary test key; SPIKE-012 (picture
   size and Swahili spelling, under USD 3) needs an OpenAI project and a
   temporary test key. Neither touches the test copy or real farmers.
   - (a) Set up the Anthropic one before SLICE-011 starts and the OpenAI
     one before SLICE-012 starts; nothing is needed for the Now slice.
     **(Recommended)**
   - (b) Set both up now, so the tests can run early.
4. **The steps for repairing the planner after a database restore** must go
   into the platform's shared restore guide, which I-001 also changes, but
   design v015 does not list that guide among the files I-002 may change.
   - (a) As you decided before (Q-088 A), a small design reopen adds the
     guide to that list, under the same "add only our own lines" rule,
     before SLICE-011's packet. **(Recommended)**
   - (b) Decide when SLICE-011's packet is prepared.
5. **The reviewer's tidy-up for the harm pause** (review design-014): a
   plan whose Confirm a finding already withdrew must not have its money
   date moved by a second finding. The design already works that way; the
   reviewer suggested writing it out and testing it.
   - (a) Write "and not already withdrawn by a finding" into SLICE-014 and
     add the extra test (farmer R withdrawn in one pause, a second finding
     in the next, his date unchanged). No rule changes. **(Recommended)**
   - (b) Leave it to the builder's reading of the design.

For the lead, not questions for this map:
- **Before SLICE-011's packet (v015).** The small Gate 4 addition of the
  restore runbook (Q-175) is in design v024's "Order of edits to shared
  files" and "Rollback" (met); readings 59 (b) and 59 (d) are confirmed
  (Q-196, 2026-12-15, met); SPIKE-011's account set-up still comes before
  Gate 6 as v014 placed it (see "Now"). TASK-032's task detail at
  Gate 6: carried with its id as a separate, non-blocking step in
  SLICE-011's packet, or its own small packet when I-001's end is
  recorded (see "The hosted step: TASK-032").
- **Feasibility.** `pex.config` `delivery_feasibility=required`: komy as
  delivery representative confirms the slices are feasible when they
  approve this map.
- **Standing approval.** komy's standing approval of 2026-12-12 covered
  TASK-020 to TASK-023 only; at handoff v041 komy applied it to TASK-026
  to TASK-031 with one reading before TASK-032. The restyle's approval,
  merge and the reading of the three new lines need komy's own steps or a
  new standing approval from them.
- **Trace (v016, 2026-12-18).** `pex.sh trace I-002 --stage delivery`
  reports only the same 10 known problems in superseded decision records
  and none in this map (SLICE-017's applicable nodes are linked or
  recorded not applicable). `verify-handoff.sh` was again refused to the
  slicer by the guard; the delivery gate's own check on the frozen bundle,
  run by `pex.sh`, covers it. The 07 draft is still handoff v044's packet
  and is rewritten at Gate 6 after komy approves this map.
- **Before SLICE-017's packet (v016).** komy's answer to question 1; the
  drift since 6e2c3a8 assessed (see "Repository"); the lead decides where
  TASK-040's and TASK-032's carried task detail sits. A standing approval
  for SLICE-017's specs and merges, if komy wants one, is komy's own step;
  each list entry stays komy's own word.
- **Trace (v015, 2026-12-15).** `pex.sh trace I-002 --stage delivery`
  reports only the same 10 known problems in superseded decision records
  and none in this map. `verify-handoff.sh` was again refused to the
  slicer by the guard; the delivery gate's own check on the frozen bundle,
  run by `pex.sh`, covers it. The 07 draft is still handoff v042's packet
  and is rewritten at Gate 6 after komy approves this map.
- **Trace (v014, 2026-12-15).** `pex.sh trace I-002 --stage delivery`
  reports only the same 10 known problems in superseded decision records
  and none in this map. `verify-handoff.sh` was again refused to the
  slicer by the guard; the delivery gate's own check on the frozen
  bundle, run by `pex.sh`, covers it. The 07 draft is still handoff v042's
  packet and is rewritten at Gate 6 after komy approves this map.
- **Trace (v013, 2026-12-14).** `pex.sh trace I-002 --stage delivery`
  reports only the same 10 known problems in superseded decision records
  and none in this map. `verify-handoff.sh` again could not be run by the
  slicer (the guard refuses commands naming `.discovery`); the delivery
  gate's own check on the frozen bundle, run by `pex.sh`, covers it. The
  07 draft is still handoff v041's packet and is rewritten at Gate 6 after
  komy approves this map.
- **Requirements v029 readings 66 (a), (c), (d) and (e)** ("Notes for the
  lead", for komy to confirm or change; (b) is now Q-185). (a) printed step
  1 keeps step 1's rule, (c) the per-language kinds inside NFR-006's
  counts and (d) the step 1 old-figure flag placement bind SLICE-010, so
  they are needed before its packet; (e) VER-039's fixtures, reasons and no
  pass mark binds SLICE-015. The map builds them as written; if komy
  changes one, only that page rule, test-set make-up or report changes.
- **Analyst readings 59 (b), 59 (d) and 64 (a) to (f)** (design v017
  "Questions for komy") were confirmed by komy as product-owner on
  2026-12-15, each as written: 59 (b) and 59 (d) under Q-196 (receipt
  user-turn:2026-12-15/Confirm both (Recommended)) and 64 (a) to (f) under
  Q-195 (receipt user-turn:2026-12-15/Confirm all six (Recommended));
  design v024 "Notes for the lead" records them. They bind SLICE-011 and
  SLICE-014, which build them as written.
- **Review design-014's third observation.** Under v026, unchanged on
  this point in v029, a Confirm kept during a harm pause whose step 2 then
  failed can be withdrawn by a later finding, while a Confirm let through
  outside a pause whose step 2 failed stays kept until deletion. Both
  follow the requirements as written; treating them alike would be a
  requirements change. The slicer builds v029 as written.
- **RISK-012 and RISK-208.** RISK-208 was accepted for its v017 wording at
  the design approval. Design v017 notes the lead may judge whether to put
  RISK-012's design treatment row (now citing VER-039) to komy with it;
  Q-187 is carried in SLICE-015.
- **RISK-217 note** (review design-014's second observation) is carried in
  SLICE-012 for when its packet is put to komy.
- **Trace and checks (2026-12-12).** `pex.sh trace I-002 --stage
  delivery` reports no problem in this map or in the current
  `07-execution-handoff.md` (still SLICE-009's packet, whose tasks link
  SLICE-009's kept record). It reports only the 10 known problems in
  superseded decision records in `decisions/` (launch precondition labels
  and a lapsed risk in `Links:`), which are immutable and not cited by
  this map. The 07 draft is rewritten for SLICE-010 at Gate 6 after komy
  approves this map. The slicer again could not run `verify-handoff.sh`
  itself: the guard refuses commands naming `.discovery` other than
  `pex.sh`. The delivery gate's own check on the frozen bundle, run by
  `pex.sh`, covers it.

## Readiness
**v022.** v021 against the same requirements v041 and design v040.
SLICE-014 is recorded done (`Horizon: later`, `Done: yes`) with its
evidence, and its open items are placed under "SLICE-014 carry-overs"
(in SLICE-015's small fixes task on question 6 (a), as named limits, or
with the lead). SLICE-015 is the one Now slice (WIP limit 1), its outcome
and order unchanged, Q-228 (a)'s work first, its tasks outlined by id
only; its links add ADR-012 and ADR-018 for the small fixes task, and
their Not-applicable lines are removed. Next is empty; SLICE-016 stays
Later and carries Q-231 (a). Two dependency rows are added and four
marked met. Drift from c95909a to ec2f71a is packet-only for SLICE-015's
paths. No slice reopens a requirement, decision or design choice.
Ready to freeze for approval as product owner and delivery
representative.

**v021, revised 2026-12-30.** The 2026-12-29 candidate against the same
requirements v041 and the newly approved design v040. SLICE-014 stays the
one Now slice (WIP limit 1), its outcome and order unchanged, with the
small fixes task (Q-227 (a)) and no sitting (Q-230 (b)). Q-228 (a)'s work,
ADR-014's three refusals and ADR-025, is placed in SLICE-015 (Next) as
its first building work, before its VER-039 run (header, point 2);
SLICE-015's links and Not-applicable lines follow the one
`config/settings/base.py` line it now edits. SLICE-016 keeps only
VER-221's launch inspection and VER-203's production re-check of those
items, and links RISK-203. Every slice links or records ADR-025,
RISK-229 and RISK-230. The designer's three points and "ADR-006 retry"
are placed. No slice reopens a requirement, decision or design choice;
question 5 would be a small design addition only if komy chooses (a).
Ready to freeze for approval as product owner and delivery
representative.

**v021.** v020 against the same requirements v041 and design v037.
SLICE-013 is recorded done (`Horizon: later`, `Done: yes`) with its
evidence, and its open items are placed under "SLICE-013 carry-overs".
SLICE-014 is the one Now slice (WIP limit 1), its outcome and order
unchanged; its record names the design's own parts it already implied
(the harm-pause place in the fast-check order, remakes outside the daily
limits), carries restore step (4)'s way, the turn-away order tests and,
on question 1 (a), one small fixes task, and so links ADR-013 and
ADR-018 and, with that task, FR-012 and RISK-205; it gains its rollout,
rollback and packet-watch. SLICE-015 stays Next and SLICE-016 Later; no
baseline forces another order. SLICE-016 carries four launch checks.
Three dependency rows are marked met and two added. No slice reopens a
requirement, decision or design choice; questions 2 and 3 would be Gate
4 returns only if komy chooses them. Ready to freeze for approval as
product owner and delivery representative.

**v020.** v019 against the same requirements v041 and design v037.
SLICE-012 is recorded done (`Horizon: later`, `Done: yes`) with its
evidence, and its open limits are placed under "SLICE-012 carry-overs".
SLICE-013 is the one Now slice (WIP limit 1), its links, outcome and order
unchanged; its record names design v037's own parts it already implied,
its rollout and rollback, two carried notes and its packet-watch, and
states its hosted VER-203 step with komy's placement choice (question 1,
non-blocking for this map, needed before Gate 6). SLICE-014 and SLICE-015
stay Next in that order, SLICE-016 Later; no baseline forces another
order. One dependency row is added and four marked met. No slice reopens
a requirement, decision or design choice. Ready to freeze for approval as
product owner and delivery representative.

**v019.** v018 against the same requirements v041 and design v037, with
the smallest change that carries design pass 038: SLICE-012 gains one
building task, TASK-055 (the Caddyfile lines and the one I-001 test line
exactly as design v037 "Order of edits to shared files" states, under
komy's allowance Q-224), ordered before TASK-032 and TASK-054 and
deployed in sitting B before TASK-054's checks; SLICE-012 links BR-005
and records RISK-005, RISK-010, RISK-014 and RISK-202 not applicable with
reasons; one dependency row is added; TASK-047 to TASK-053 are recorded
done (main 139123d, drift packet-only). No other slice, link, horizon or
order changes; SLICE-012 stays the one Now slice (WIP limit 1). No slice
reopens a requirement, decision or design choice. `verify-handoff.sh
--delivery` against v041 and v037 passes. Ready to freeze for approval as
product owner and delivery representative.

**v018.** v017 against approved requirements v041 and design v036, with
the smallest change that carries them: SLICE-012's record, its "Now"
text and its dependency rows take DEC-046 (flare, `complexity` medium,
`model` and `usage` recorded, the three new picture alerts), SPIKE-012's
sunburst comparison (Q-215), the picture-money rules Q-216 to Q-222 with
komy's hold and limit confirmation after SPIKE-012 (Q-219, Q-220), and
VER-216 (8) and (9); SLICE-012 links RISK-228, and SLICE-009 and
SLICE-010 record it not applicable. The SLICE-012 tasks the change
reaches are named for Gate 6 without task detail. No other slice, link,
horizon or order changes; SLICE-012 stays the one Now slice (WIP limit
1) with TASK-032 in its one hosted sitting. No slice reopens a
requirement, decision or design choice. `verify-handoff.sh --delivery`
against v041 and v036 passes. Ready to freeze for approval as product
owner and delivery representative.

**v017.** v016 against the same requirements v035 and design v031.
SLICE-011 and SLICE-017 are recorded as done (`Horizon: later`, `Done:
yes`); SLICE-012 is the one Now slice (WIP limit 1); SLICE-013 to
SLICE-015 stay Next in the same order and SLICE-016 Later. No I-001 day-8
condition remains anywhere in the current text; history paragraphs say
it is ended. TASK-032 is folded into SLICE-012's one hosted sitting,
carried with its id and its approved criteria. SLICE-012 adds the picture
parts of VER-206 and VER-210 to its verification; no slice's links
change. No slice reopens a requirement, decision or design choice. Ready
to freeze for approval as product owner and delivery representative
(under komy's standing approval of 2026-12-21, if the lead relies on it).

**v016, kept for the record.** v015 against requirements v035 and design v031. One new slice,
SLICE-017 (the text check to v035 and ADR-004 as approved, less what
T-067 and T-069 already merged), proposed as the one Now slice (WIP limit
1); SLICE-011's building work is recorded as merged except TASK-040,
proposed as its own small waiting step, so SLICE-011 reads
`Horizon: later` (komy's choice, question 1); SLICE-015's VER-039 run and
report and NFR-006 set follow v035 and v031, and it links RISK-003. Every
other slice, link and order is v015's. Every node of the impact set is
linked by a slice: FR-003, NFR-006, BR-002, RISK-003, RISK-012, ADR-004,
ADR-006 and ADR-023 by SLICE-017 (and earlier slices), VER-003 and
VER-023 in SLICE-017, VER-039 in SLICE-015. No slice reopens a
requirement, decision or design choice. Ready to freeze for komy's
approval as product owner and delivery representative, with question 1.

**v015, kept for the record.** v014 against design v024. The slices, the Now, Next and Later
order, TASK-032's own non-blocking hosted step and every link are v014's,
except that SLICE-011 now links ADR-018 (v024's ADR-018 governs the
runbook block SLICE-011 writes) instead of recording it not applicable.
SLICE-011's restore-steps dependency is met by design v024 and states the
design's place, order and proof for the runbook block. One Now slice,
SLICE-011 (WIP limit 1), followed by SLICE-012. No slice reopens a
requirement, decision or design choice. Ready to freeze for komy's
approval as product owner and delivery representative.

**v014, kept for the record.** The slices, their links and the Next and Later order are v013's.
SLICE-010's building work is recorded as complete (TASK-034, pull request
47, main 6e2c3a8) and its record reads `Horizon: later`; TASK-032 is its
own small step after the recorded end of I-001's 8-day test, not blocking
the Now slice, with its drift handling stated. One Now slice, SLICE-011
(WIP limit 1), followed by SLICE-012. No slice reopens a requirement,
decision or design choice. Ready to freeze for komy's approval as product
owner and delivery representative.

**v013, kept for the record.** Every approved requirement and requirement risk of v029, every
design risk (RISK-227 included) and every ADR of design v022 is linked by
at least one slice, and every NFR, constraint, risk and ADR that shares a
link with a slice is linked or recorded as not applicable with its reason.
One Now slice, SLICE-010 (WIP limit 1): its delivered tasks TASK-033 and
TASK-025 to TASK-031 are recorded as merged (main b44fb93), and it carries
the drawing restyle (ADR-011 (8), the fill fault fix, checks (7) (iv) to
(xiv), the full SPIKE-013 measured checks on every made-up fixture as
must-pass, the three new lines for komy's reading) and TASK-032, the
hosted sitting after the recorded end of I-001's 8-day test. SLICE-011 and
SLICE-012 follow straight after the restyle, SLICE-012 with the big first
picture, the bold band and Ruling B. Links changed only where design v022
forces it: SLICE-010 adds RISK-018; SLICE-012 adds BR-003, RISK-001 and
RISK-227; RISK-227 is recorded not applicable, with reasons, for SLICE-009
and SLICE-010, and RISK-003 and RISK-011 for SLICE-012. No slice reopens a
requirement, decision or design choice. Ready to freeze for komy's
approval as product owner and delivery representative.

**v012, kept for the record.** Every approved requirement and requirement risk of v029, every design risk
and every ADR of design v020 is linked by at least one slice, and every
NFR, constraint, risk and ADR that shares a link with a slice is linked or
recorded as not applicable with its reason (`pex.sh trace I-002 --stage
delivery`, see above). One Now slice, SLICE-010 (WIP limit 1), with
SPIKE-010 first; SLICE-009 is done and keeps its record as
`Horizon: later` with `Done: yes`. The Next and Later order is unchanged
from v009. Links changed only where v029 and v017 force it: SLICE-010 adds
FR-001 and ADR-016 (the Hakuna wording, Q-179) and FR-020 (step 2's dated
range, Q-183, and step 1's flag placement), and, after readiness-034 F-108 and komy's "Add them to SLICE-010", FR-016 and RISK-013 with VER-027's step 2 part (the roadmap and the four extra answers); SLICE-015 adds FR-003,
CON-003, CON-004 and RISK-012 (the VER-039 run under DEC-042 Option A, as
design v017 "Rollout" step 6 places it). SLICE-009's carry-overs and
komy's end-list items are placed (SLICE-010, SLICE-013, SLICE-015, the
lead). Design v020's house-parts table, stored part sizes and dashed
not-to-scale rule are placed in SLICE-010, the table and stored outputs
as SPIKE-010's input step, with no link change (ADR-003, ADR-011,
ADR-024 and RISK-001 were already linked). The execution base is 5407f99. No slice reopens a requirement,
decision or design choice. Ready to freeze for komy's approval as product
owner and delivery representative.
