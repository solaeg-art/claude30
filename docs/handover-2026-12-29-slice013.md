# Handover 2026-12-29: I-002 SLICE-013 (address limits) finished

## State
- kenya-poultry main c95909a (PR 70 TASK-056, PR 71 TASK-057, PR 72 TASK-058, PR 73 TASK-059). Branch
  `claude/lucid-curie-wz63i0` equals main.
- Hosted test copy runs c95909a since komy's sitting of 2026-12-29 (TASK-060, T-090): web and worker image
  e828b47a1a8c, caddy 4851e54a46b2 unchanged, planner on, `NAKURU_PLANNER_FRONT_DOOR` set, stand-ins on.
  Safety copy `/root/backups/nakuru-before-task060.dump` kept on the server.
- Task records T-086 to T-090 all done. Evidence: `evidence/I002-TASK-056..060/`.

## Carried to the next planning step (lead, Gate 5) — none blocks
- T-086 restore step (set the day's count back to 60): a runbook step to build; low findings 2 and 3.
- T-087 review findings 11 and 12; opt-in 100-submit timed run fails at the limit (allowed);
  `test_planner_task057::test_ac5` fails if run on 2027-01-12 EAT (rerun next day).
- T-088 findings 1, 3, 8; the mail-send timeout and a launch check for a missing key or model setting (SLICE-016).
- T-089 review findings 1, 3, 4, 5 and tester note 6c.
- T-090: `sms_no_delivery_report` fires on the test copy (pretend phones send no receipts; harmless); B1's
  exchange-rate line was not read back.
- Cleartext addresses to remove: `evidence/T-044-colours/guide.md` (claude30) and
  `docs/runbooks/droplet-deploy.md` (kenya-poultry, around line 174).
- Older items from earlier handovers stand (guide findings, late billed answer, restore reconcile room,
  late Confirm under a closed gate, TASK-022 low note, TASK-027 flake, token prices in the money
  fingerprint, ADR-006 retry).

## Next
komy chooses the next slice through `/discover` (the standing approval of 2026-12-21 covers plans, specs and
merges up to, not including, the launch; sittings, money, new risks and new Swahili lines still go to komy).
