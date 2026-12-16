# komy's standing approval for SLICE-011 (TASK-035 to TASK-040), 2026-12-15

Recorded by the lead from komy's own answers in chat on 2026-12-15, when komy authorised handoff v044
("Authorize v044 (Recommended)").

1. **Approvals and merges.** For TASK-035 to TASK-040 the lead may approve each task spec and merge each task
   after the independent reviewer, the tester and CI at the task head all pass ("Yes, same as before
   (Recommended)"). The lead records each step as "approved under komy's standing approval of 2026-12-15 for
   SLICE-011".
2. **Not covered (asked each time):** anything outside the packet; setting up komy's Anthropic trial key for
   SPIKE-011 (set up just before it is needed, Q-175 "Accounts"); any risk acceptance; any owner inspection the
   packet names.
3. **Test-change allowance (sponsor):** the added made-up exchange-rate lines in tests/conftest.py only ("Allow
   (Recommended)").
4. **Merge hold:** TASK-040 (the restore runbook block) merges only after the I-001 lead has recorded the end of
   I-001's 8-day test (Q-175 "Join after day 8"). So SLICE-011 cannot finish, and SLICE-012 cannot start, before then.
5. **Risks:** RISK-207 accepted by komy ("Accept (Recommended)"); the other residual risks as already accepted.

## End-of-step list (filled as work goes on)

- readiness-038 F-111: the "held until resume" split and the harm-pause parts of VER-008's fixture are carried to
  SLICE-014's packet.
- readiness-038 F-110: RISK-207's wording should name docs/runbooks/restore.md at the next design reopen.
- 2026-12-15: komy (sponsor) allowed two named lines in tests/test_planner_task023.py for TASK-036 (line 208 FINAL to 0011_claude_money_ledger, one added made-up ClaudeRate line): "Allow the 2 lines (Recommended)".
- 2026-12-15: komy decided a money rule the design does not cover (TASK-036 finding 7): a recorded Claude cost counts in the month its start was admitted ("The month it started (Recommended)"). Carry into design at the next money-rules reopen.
- 2026-12-15: komy read TASK-036's Swahili pause line (message_pause) beside its English line: "All good".
- TASK-036 review pass 2 finding 3: the exchange-rate table's key is a counter, not a random reference (links to no plan); noted for komy as risk owner (RISK-211 reading).
- 2026-12-15: TASK-036 merged (PR #48, 077ba04).
- 2026-12-15: komy, as architect, allowed a design gap fix for TASK-037: the plan row stores the random reference of its own set-aside ("Allow (Recommended)"); add to ADR-007 (6) at the next design reopen.
- 2026-12-15: komy (sponsor) allowed one line for TASK-037: tests/test_planner_task023.py line 208 FINAL to the 0012 migration ("Allow line 208 (Recommended)").
- TASK-037 review findings for the next design reopen: a late-refused Confirm is not counted as a visit (design flow 4 says a Confirm counts); undo_confirm writes no release fact (TASK-039 counts).
- 2026-12-15: komy read TASK-037's Swahili line message_late: "All good". TASK-037 review pass 2 finding A routed to TASK-038: after a failed settle the pot over-reserves one step 2 most-cost (safe side) until the tidy-up repairs it.
- 2026-12-16: komy read TASK-039's new money lines on their own page (cost this month, open holds and set-asides, next release, late confirmations this month, pause days with cause, the two warnings, the no-rate line, set-aside releases in the last 7 days): "All good".
- 2026-12-15: TASK-037 merged (PR #49).
- 2026-12-15: komy (risk owner, sponsor) chose "Fix it (Recommended)" for TASK-038: a step 1 settle failure keeps the hold open until the tidy-up records it; allowed changing only the hold and set-aside state assertions in tests/test_planner_task036.py tests at lines 726 and 743.
- TASK-038 review: the hourly run record (ClaudeTidyRun) is never pruned; for the next design reopen.
- 2026-12-15: TASK-038 merged (PR #50).
- 2026-12-16: TASK-039 merged (PR #51, merge e08a873), approved under komy's standing approval of 2026-12-15 for SLICE-011.
- 2026-12-16: komy read TASK-040's planner block in docs/runbooks/restore.md (steps (1) to (7), shown in plain words): "Reads fine" — each step reads as an act they can do from their tablet, guided (AC4).
- 2026-12-16: komy said "yes, start the real-cost trial" (TASK-035, SPIKE-011). The key is created by komy just before the run and saved only through the cloud environment's secure network-secret form.
- 2026-12-16: komy chose the trial key's spend limit "USD 15" and the model "Claude Sonnet 5.5".
- 2026-12-16: the cloud platform does not accept a network secret for Anthropic's hosts. komy chose "Main setup, delete after": they add the trial key themselves as the environment variable SPIKE011_ANTHROPIC_KEY in this project's cloud environment settings, and delete it (and the key in the Anthropic console) right after the trial. The key never passes through chat.
