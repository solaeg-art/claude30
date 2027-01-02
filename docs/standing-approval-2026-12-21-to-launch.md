# komy's standing approval up to launch, and the 8-day test cancelled (2026-12-21)

The lead recorded these from komy's own answers in chat on 2026-12-21.

1. **The 8-day test is cancelled.** I-001's day-0 run of 2026-12-11 was voided by the 2026-12-12 deploy
   (evidence/I002-TASK-024/sitting.md), and no new day 0 was ever recorded. komy wrote: "can you cancel this 8 days
   test. and complete this website as i am getting frustrated already from this long process". komy then chose
   "Accept, cancel it (Recommended)", which accepts that nothing checks whether the test visits left anything behind
   on the online test copy.
   - I-001: Q-095 answered.
   - I-002: Q-175 reopened and answered again. Code no longer waits for day 8.
   - The 2026-12-15 standing approval item 4, the merge hold on TASK-040, no longer applies.
   - T-025 (TASK-013) and the repeat TASK-014 sitting are cancelled, not done.
2. **Standing approval.** komy chose "Yes, standing approval (Recommended)". For the rest of the I-002 farm planner,
   up to but not including the launch to real farmers, the lead may approve plans, task specs and merges.
   - Each merge still comes only after the independent review, the tester and CI all pass at the task head.
   - The lead records each such approval as "approved under komy's standing approval of 2026-12-21".
3. **Still asked each time:**
   - money and paid accounts
   - anything only komy can do on the tablet: sittings and console steps
   - risk acceptances not already given
   - failures after the allowed loops
   - the launch itself (SLICE-016)

## End-of-step list

- 2026-12-21: recorded.
- 2026-12-21: TASK-040 (T-059) merged as PR 52 (e9ba68d) after CI 6277 passed, 7 skipped, twice. SLICE-011 finished.
- 2026-12-21: handoff v048 (SLICE-012 AI pictures, TASK-047 to TASK-054 plus TASK-032) authorized under this standing approval (product-owner and risk-owner rows); readiness-041 READY WITH ACCEPTED RISKS, findings F-122 to F-126 carried into the task specs.
- 2026-12-21: K8, the sponsor's allowance for SLICE-012's listed test lines and the three shared files (apps/core/jobs.py, config/settings/base.py, apps/ops/inventory.py): komy "Allow them (Recommended)" (user-turn:2026-12-21/Allow them). Anything not listed still stops and asks.
- 2026-12-21: K1/K2 picture trial: komy chose "Now, guide me".

## From T-077 — 2026-12-21

- The base "skips as at Base-sha" count of 7 is machine-dependent in practice (the implementer's local run skipped 6); the tolerance needs the CI run as its authority, not a local count.
- 2026-12-22: TASK-048 (T-077) merged as PR 63 (501bff4) after review (Pass 3 PASS, third round accepted by komy), tester PASS and CI (6368 passed, 7 skipped, twice). komy allowed four existing test-line changes and read the K5 Swahili wording.
- 2026-12-22: TASK-049 (T-078) merged as kenya-poultry PR 64, merge 1ff3f9e, approved under komy's standing approval of 2026-12-21 after review Pass 2 PASS, tester Run 1 PASS and CI green (6415 passed, 7 skipped).
- 2026-12-22: TASK-050 (T-079) merged as kenya-poultry PR 65, merge 4e60b0a, approved under komy's standing approval of 2026-12-21 after review Pass 2 PASS, tester Run 1 PASS and CI green (6522 passed, 7 skipped).
- 2026-12-24: TASK-051 (T-080) merged as kenya-poultry PR 66, merge 01ad49d, approved under komy's standing approval of 2026-12-21 after review Pass 2 PASS, tester Run 1 PASS and CI green (6561 passed, 7 skipped). komy allowed three existing test-line changes (2026-12-23) and added OpenCode balance.
- 2026-12-24: TASK-052 (T-081) merged as kenya-poultry PR 67, merge 0fec947, approved under komy's standing approval of 2026-12-21 after review Pass 2 PASS, tester Run 1 PASS and CI green (6615 passed, 7 skipped). komy allowed changing tests/test_log_limits_deploy.py line 73 (2026-12-24).
- 2026-12-25: TASK-053 (T-082) merged as kenya-poultry PR 68, merge 139123d, approved under komy's standing approval of 2026-12-21 after review Pass 1 PASS, tester Run 1 PASS, the lead's AC2 re-run at the head and CI green (6621 passed, 7 skipped). Tests and evidence only; no existing test line changed.

## SLICE-013 — 2026-12-27 to 2026-12-28

- 2026-12-27: komy chose "Plan SLICE-013" (user-turn:2026-12-27/Plan SLICE-013). Gate 5 reopened; delivery v020 (SLICE-013 Now) approved under this standing approval.
- 2026-12-28: Q-226, the placement of SLICE-013's hosted step: komy "Own short sitting (Recommended)" (user-turn:2026-12-28/Own short sitting (Recommended)).
- 2026-12-28: handoff v054 (SLICE-013, TASK-056 to TASK-060) authorized under this standing approval; readiness-047 READY WITH ACCEPTED RISKS, findings F-141 to F-144 carried into the task specs; no new risk accepted.
- 2026-12-28: K2, the sponsor's allowance for existing test lines (handoff v054 "Planner tests at the base"): komy "Allow them (Recommended)" (user-turn:2026-12-28/Allow them (Recommended)). It allows exactly two kinds of change: (1) added lines in `tests/conftest.py` that empty the per-address map before each test; (2) outside VER-219's kept privacy tests, only the internet address a kept test's client sends, where one test starts more than 5 shown plans from one address, or more than 60 in one EAT day. Anything else still stops and asks.
- 2026-12-28: TASK-056 (T-086) S1 allowance for three kept tests outside K2: komy "Allow them (Recommended)" (user-turn:2026-12-28/Allow them (Recommended), second question of the day). Exactly: in `tests/test_planner_client.py::test_ac4_every_recorded_request_holds_only_the_allowed_fields` and `tests/test_planner_task021.py::test_ac4_every_recorded_request_holds_only_the_allowed_fields_the_table_numbers_and_the_slot_list`, the second language's 37 made-up plans are sent on the next made-up day by the moved clock, with what each test checks unchanged; in `tests/test_planner_task023.py`, `FINAL = "0019_pictures"` becomes `FINAL = "0020_daily_limit_count"`. Nothing else.
- 2026-12-28: K1 for TASK-056: komy read the Swahili line of `message_day_limit` ("Hakuna mpango mpya unaoweza kuanzishwa leo, kwa sababu mpangaji amefikia kikomo cha mipango mipya kwa siku. Tafadhali jaribu tena kesho.") and answered "Reads well" (user-turn:2026-12-28/Reads well).
- 2026-12-29: TASK-057 (T-087), K2 scope for test helpers: komy "Yes, covered (Recommended)" (user-turn:2026-12-29/Yes, covered (Recommended)). A shared test helper may change only to pass the pretend client address through, with every changed line listed in the evidence; anything else still comes to komy.

## SLICE-014 — 2026-12-29 to 2026-12-30

- 2026-12-29: komy chose "Plan next stage" (user-turn:2026-12-29/Plan next stage). Gate 5 reopened.
- 2026-12-30: Q-227 to Q-230 answered by komy (fix the leftovers as one task; build the launch checks in now; runbook lines unchanged; no hosted sitting). Q-228 reopened gate 4.
- 2026-12-30: design v040 (ADR-014 refusals, ADR-025 mail time limit, 10 s and 15 min) approved by komy as architect, risk-owner and data-owner; RISK-229 and RISK-230 accepted. Delivery v021 approved by komy; Q-231 (re-run the launch inspection after a later change to the worker or mail-sender setting) answered "Yes, re-check".
- 2026-12-30: K2 for TASK-061: komy "Allow them (Recommended)" (user-turn:2026-12-30/Allow them (Recommended)). Exactly the lines listed in handoff v055 TASK-061 in tests/test_planner_task056.py, tests/test_planner_task057.py, tests/test_planner_task059.py, and added lines only in tests/planner_closed_copy_settings.py. Anything else still stops and asks.
- 2026-12-30: handoff v055 (SLICE-014, TASK-061 to TASK-068) authorized under this standing approval; readiness-048 READY WITH ACCEPTED RISKS, F-145 to F-147 carried into the task specs; no new risk accepted.
- 2026-12-31: TASK-064 (T-094) merged as kenya-poultry PR 77, merge 63dba8c, approved under komy's standing approval of 2026-12-21 after review Pass 1 PASS, tester pass 1 PASS, the lead's check and CI green (6833 passed, 7 skipped; one task061 port-test failure re-run once under komy's ruling "Re-run, fix test later"). komy read the K1 lines ("Reads well", "Clear enough").
- 2027-01-01: TASK-065 (T-095) merged as kenya-poultry PR 78, merge 48b9869, approved under komy's standing approval of 2026-12-21 after review Pass 2 PASS (Pass 1 changes requested, one fix loop), tester pass 1 PASS, the lead's check and CI green (6893 passed, 7 skipped, both runs). komy read the K1 lines ("Reads well", "Clear enough") and accepted the kept-Confirm cap overrun ("Accept it", user-turn:2027-01-01/Accept it).
- 2027-01-01: K3 for TASK-066: komy "Allow them (Recommended)" (user-turn:2027-01-01/Allow them (Recommended)). Exactly the lines listed in T-096 open question 1 in tests/test_planner_task065.py and tests/test_planner_task064.py, plus added lines in those same tests. Anything else still stops and asks.
- 2027-01-01: TASK-066 (T-096) merged as kenya-poultry PR 79 (c1da516) under this approval, after two review passes, the tester and CI passed; komy's K1 and money receipts recorded in the task file.
- 2027-01-01: TASK-067 (T-097) merged as kenya-poultry PR 80 (af81b83) under this approval, after two review passes, the tester and CI passed; komy's K1 and money receipts recorded in the task file.
- 2027-01-01: TASK-068 (T-098) merged as kenya-poultry PR 81 (ec2f71a) under this approval, after two review passes, the tester and CI passed (one unchanged CI re-run of `tests/test_planner_client.py::test_ac5_the_full_flow_makes_no_outbound_connection[error-sw]` on komy's answer "Re-run once (Recommended)"). SLICE-014 finished.
- 2027-01-02: I-002 delivery v022 and handoff v056 (SLICE-015) approved by the lead under this approval after readiness-049 READY WITH ACCEPTED RISKS; komy answered Q-232 "Fix them first (Recommended)" and Q-233 "Update it (Recommended)".
- 2027-01-02: TASK-069 (T-099) merged as kenya-poultry PR 82 (bd7d908) under this approval, after two review passes (one fix loop), the tester and CI passed (6995 passed, 7 skipped, no re-run); komy's K1 and K3 receipts recorded in the task file.
- 2027-01-02: TASK-070 (T-100) merged as kenya-poultry PR 83 (0f63a72) under this approval, after one review pass, the tester and CI passed (7029 passed, 7 skipped, no re-run); komy's K1 receipt for the three page lines recorded in the task file.
- 2027-01-02: K4 (TASK-071's one EMAIL_TIMEOUT line in config/settings/base.py) answered by komy: "Allow it (Recommended)" (receipt user-turn:2027-01-02/Allow it (Recommended)); told that I-001's own mails also give up after 10 silent seconds.
- 2027-01-02: TASK-071 K3 answered by komy: "Allow it (Recommended)" for one added line in each of two kept tests (task058 and task061, 3 cases) moving the test clock 16 minutes on; T-101 spec approved under this approval.
- 2027-01-02 — T-101 (TASK-071) PR 84: CI job failed outside the flake rule; komy chose one unchanged re-run (user-turn:2027-01-02/Re-run once (Recommended)).
- 2027-01-02 — T-101 (TASK-071) PR 84 merged as 3168c58 under the standing approval (review pass 1 and 2 PASS, tester PASS, CI green at d34c1e2 after komy's one re-run).
- 2027-01-02: TASK-072 K3 answered by komy: "Allow it (Recommended)" (added lines only in tests/test_planner_task070.py); K1 answered: "Reads well (Recommended)" for the 22 komy-page lines; T-102 spec approved under the standing approval.
