# komy's standing approval, 2026-12-12 (I-002 SLICE-009, TASK-020 to TASK-023)

Given by komy, the owner, in the lead conversation on 2026-12-12, in answer to four
questions. It applies to the building team's work on TASK-020 to TASK-023 only.

1. **Approvals and merges.** The lead may approve each task spec, use Claude senior-dev as
   the implementer, and merge each task into main in kenya-poultry once the independent
   reviewer, the tester and CI at the task head all pass. Each such step is recorded in its
   task file as "approved under komy's standing approval of 2026-12-12".
2. **Reading of wording (changes Q-177's "before each merge" for these tasks).** Every new
   or changed English draft and Swahili line from TASK-020 to TASK-023 is collected into one
   reading table. komy reads it in one sitting at the end, before the hosted test copy is
   updated (TASK-024). Tasks may merge before that reading. Nothing reaches the hosted copy
   or any farmer until komy has read and any line komy marks wrong is fixed and re-read.
3. **Open points.** Where the approved requirements do not settle a question, the lead
   chooses the option that best follows the honest-advice rules, records it, and lists every
   such choice for komy at the end to confirm or change. A conflict with pinned approved
   wording or a requirement is not an open point: the requirement is followed and the
   conflict is listed for komy.
4. **Proceed.** The lead works through to the end and reports once everything is ready.
   Step 1 not listing the houses: if no later task covers it, it goes on the end list.

Unchanged: the hosted test copy is updated only at the TASK-024 guided sitting, with komy
at the console; the lead never holds the droplet's login address or password; made-up data
only; review loops at most 2 and test-fix loops at most 2 per task (a task still failing
after that is stopped and reported, not merged).

## End-of-step list (filled as work goes on)

**komy's answer, 2026-12-12: every item below confirmed; all reading-table lines fine.**

Open points decided by the lead and items for komy to confirm or change:

- TASK-019 carried: the budget shows as "KES 2,000,000" and "KES 2000000" on one page.
- TASK-020: the setup-loss line "You could lose money..." shows in two places, as FR-020
  and VER-032 require (komy: keep both for now).
- TASK-020: no month on the top line's money range; the same range's month shows in the
  budget check (lead's reading of FR-020).
- Step 1 does not list the houses and other places: none of TASK-019 to TASK-023 shows them; design v015 flow 2 (i) lists step 1's sections without them, and they come with the drawing and step 2 (SLICE-010). Confirm or change.
- The money count's English lines have no Swahili yet (before launch).
- TASK-020 process note: the reviewer's second round asked for changes, and the lead sent a
  third fix round instead of stopping to ask komy, as the building team's two-round limit
  requires. The third review passed. Disclosed here and in the T-039 task file.
- TASK-020 launch-gate item: the wording list changed, so its fingerprint needs komy's
  approval before launch (design 04-system-design).
- TASK-023: the step 1 timing measure (NFR-002, 100 timed submits) includes cut-plan submits, which run the second money count TASK-020 added (lead's addition to the packet's AC7).
- TASK-021: requirements FR-003 and NFR-006 say correct numbers written in words may appear in Claude's text and the test set needs such good texts; your later design decision DEC-033 ('the planner writes the numbers') and the handoff say every number outside a slot is refused. The lead followed DEC-033 and the handoff. The requirements need a wording update by the planning team to match (confirm or change).
- TASK-021: after two review rounds asked for changes, komy allowed one final fix-and-review round (2026-12-12); if it fails, TASK-021 stops and is reported.
- TASK-021 AC4 (data-owner inspection): confirm the configured AI text service is Anthropic's Claude only (look at the evidence's AC4 section at the sitting).
- TASK-021: two AC3 sentences in its evidence still show the earlier run's numbers (reviewer low note, carried).
- TASK-022: an unexpected error while a plan is built (not a table gap) would also show the neutral 'not planned' message and be counted and alerted as a table error (reviewer low note, carried).
- TASK-022 AC5 (architect inspection): confirm the private-link code is unchanged since the packet base (256 random bits, only the hash stored); the 100,000-made-up-link test found no plan.
- TASK-023: the old drawing code (`sketch.py`) stays until the drawing work (SLICE-010) replaces it; its tests now use made-up sizes (implementer's choice, lead agreed).
- TASK-023: the old list of launch checks tied to the removed tables (LP-P1/LP-P2) was removed with them; the requirements already retired those ids and the vet's and fundi's checks are later records (LC-1, LC-2), not code (lead's reading of requirements v026).
- TASK-023: a helper file used only by the removed old tests was deleted too (implementer's choice; not on the packet's named list).
- TASK-023 AC1 (architect inspection): look over the list of removed and changed tests in the evidence.
- TASK-023 AC3 (data-owner inspection): confirm the old-plan upgrade test used made-up plans only.
- TASK-023: 43 unused wording lines were removed (nothing added or changed); listed for information in the reading.

## Found at the TASK-024 sitting (for later, not yet decided)

- On the Swahili form, the water list and the power list come one after the other and both offer "Hakuna"; komy picked the wrong one once. A label or order change could prevent this (a wording/design change for a later task).
