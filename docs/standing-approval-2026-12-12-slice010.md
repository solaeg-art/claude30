# komy's standing approval for SLICE-010 (TASK-026 to TASK-031), 2026-12-12

Given by komy, the owner, in the lead conversation on 2026-12-12, with the authorisation
of handoff v040 (answer: "Same as step 1 (Recommended)"). It works like the standing
approval of 2026-12-12 for step 1 (`docs/standing-approval-2026-12-12.md`).

1. **Approvals and merges.** For TASK-026 to TASK-031, the lead may approve each task spec,
   use Claude senior-dev as the implementer, and merge each task into main in kenya-poultry
   once the independent reviewer, the tester and CI at the task head all pass (Q-178: code
   joins main as each task passes). Each step is recorded in its task file as "approved
   under komy's standing approval of 2026-12-12 for SLICE-010".
2. **Reading.** Every new or changed English draft and Swahili line from TASK-025 to
   TASK-031 goes into one reading table that komy reads in one sitting before the hosted
   copy is updated (TASK-032). Tasks may merge before that reading. Nothing reaches the
   hosted copy until komy has read and any line komy marks wrong is fixed and re-read.
3. **Open points** are decided by the lead under the honest-advice rules, recorded, and
   listed for komy at the end; a conflict with pinned wording or a requirement is followed
   and listed.
4. **Not covered:** TASK-025, the drawing sample: komy judges it in person (yes or no; a
   second no stops the slice and returns to Gate 3 under DEC-024). TASK-032, the hosted
   sitting: komy at the console, only after I-001's 8-day test (day 0 after
   2026-12-12T23:14:36Z) has ended and that is recorded.

Unchanged: made-up data only; the lead never holds the droplet's login address or password;
review loops at most 2 and test-fix loops at most 2 per task (a task still failing is stopped
and reported); the sponsor's test-change allowance covers only the list in handoff v040
"Planner tests at the base".

## End-of-step list (filled as work goes on)

Carried over to handoff v041 by komy on 2026-12-13 ("Yes, carry them over (Recommended)"; plan authorised "Authorise version 41 (Recommended)"). TASK-033 (house-parts table) is like TASK-025: it merges only after komy's yes on the drawing sample.

- 2026-12-13: TASK-033 merged (PR #38, 0adbbdb) and TASK-025 merged (PR #39, a003ab2), after komy's yes on the drawing sample.
- 2026-12-13, found while photographing step 1 for komy (local copy, made-up answers): the long private link at the bottom of the plan runs past the right edge on a narrow screen, so the page scrolls sideways a little. To fix in TASK-030 (links on the plan page), and check in TASK-031's responsive test.
- TASK-026 (T-047) open point decided by the lead: "up to about KES N more" stays without month or flag, as requirements v029 call it the other single money figure allowed (range 0 to N).
- TASK-026 waits for komy's own yes to the allow-list entries (working default: "at once" and "mara moja" allowed; bare "once" and dose phrases refused).
- 2026-12-13: TASK-026 merged (PR #40, 4fe61c5). komy recorded yes to the allow-list ("Yes, agree (Recommended)").
- TASK-027 (T-048) open points decided by the lead, for komy's end list: (1) the materials list uses a new made-up, unchecked materials table (quantities only, no prices), with its item rules shown for komy's later inspection; (2) "first birds" shows as its own line among the setup items, outside the setup total, saying it is already in the first-year figure, so no figure already shown changes.
- TASK-027 review: the materials list will not include timber posts, because the post spacing it needs is forbidden in any table or list (BR-003). Equipment stays a cost line on step 2, with no feeder or drinker counts, for komy's end list.
- TASK-028 (T-049) open point decided by the lead, for komy's end list: the rent-or-lease-or-build comparison uses a new made-up, unchecked table; house rent ships with no source (the page says no reliable figure was found), and land lease is made-up. komy reads the roadmap samples and the extra-answer roadmap summary at the one SLICE-010 sitting.
- 2026-12-13: TASK-027 merged (PR #41, 49c8d4b).
- TASK-029 (T-050) open point decided by the lead, for komy's end list: with no published eave height, the drawing dashes the roof, mesh walls, gable and everything at or above the eave line, shows no eave size, and marks it not to scale. komy inspects the printed drawing and the removed-test list at the one SLICE-010 sitting.
- 2026-12-13: TASK-028 merged (PR #42, eb3463f).
- 2026-12-14: komy allowed one extra fix and review round for TASK-029 ("Yes, one extra round (Recommended)"): the no-source footbath is now drawn at the design's fixed size. TASK-029 passed.
- Found 2026-12-14: one timing-sensitive test in this slice's own tests (TASK-027's "a later press may succeed", 0.5 s budget) failed once on main's online run and passed on a rerun. To harden in TASK-030 or TASK-031 (no farmer-facing effect).
- For komy's sitting: the wide 9 m "no eave height" test drawing looks flat and open at one end; check it when inspecting the printed drawings.
- TASK-030 (T-051) open point decided by the lead, for komy's end list: the "Delete my plan now" button also shows on the help view (a kept test requires the help page to match the plan page); if deleting fails, the farmer sees the busy message and the plan is never reported deleted.
- 2026-12-14: TASK-029 merged (PR #43, 88ae0a9).
- TASK-030: the "What we keep" section says it keeps "your answers, with the budget you typed, and your plan and its drawing" without listing each answer or the budget figure; komy to say at the sitting whether that is enough.
- 2026-12-14: TASK-030 merged (PR #44, 983e92c). SLICE-010's building tasks are all merged; TASK-031 (proof only) started.
- 2026-12-14: TASK-031 merged (PR #45, e7bae3c). SLICE-010 is fully built and proved. Next: the one SLICE-010 sitting with komy (the reading table `docs/slice-010-reading-table.md`, the owner inspections, and this end list). Added to the end list during TASK-031: the shipped TASK-028 roadmap line `roadmap.roadmap_few_home_chickens.a` says "what his day is like"; komy to say whether to make it neutral later.
- 2026-12-14: the one SLICE-010 sitting held; every reading and owner inspection recorded in `docs/slice-010-sitting-2026-12-14.md` (komy accepted all the lead's end-list decisions).

## Extension for TASK-034 (handoff v042), 2026-12-14

komy authorised handoff v042 ("Authorize v042 (Recommended)"), allowed the named TASK-034 test changes
("Allow (Recommended)") and extended this standing approval to TASK-034 ("Yes, same as before
(Recommended)"): the lead may approve TASK-034's spec and merge it after the independent reviewer, the tester
and CI at the task head all pass. Not covered: komy reads the three new wording lines and confirms the restyled
drawing is the look they approved (SPIKE-013) before the merge. TASK-032 keeps its own conditions.
- 2026-12-15: TASK-034 (drawing restyle) merged (PR #47, 6e2c3a8) after komy's look confirmation and reading. SLICE-010 now waits only for TASK-032 (the hosted sitting, after I-001's 8-day test).
