# Handover 2027-01-01: I-002 SLICE-014 (harm pause, resume, remakes, restore step) finished

## State
- kenya-poultry main ec2f71a (PR 74 TASK-061, PR 75 TASK-062, PR 76 TASK-063, PR 77 TASK-064, PR 78 TASK-065,
  PR 79 TASK-066, PR 80 TASK-067, PR 81 TASK-068). Branch `claude/lucid-curie-wz63i0` equals main.
- Main's last green runs: PR 81 head 7487428, 6959 passed, 7 skipped, 0 failed (push job and the re-run job).
- No task in this slice deployed to the hosted test copy (Q-230 (b)); the copy still runs c95909a.
- Task records T-091 to T-098 all done. Evidence: `evidence/I002-TASK-061..068/`.

## Carried to the next planning step (lead) — none blocks
- PR 80 points: (1) a late picture whose row belongs to a newer attempt is counted "plan deleted" (named limit);
  (2) the test helper `reconciled` in `tests/test_planner_task067.py` would raise on the over-limit warning (K3 to fix).
- Named limits: T-095 pass 2 findings 1 (kill window can leave held_reply on a never-held row) and 4 (the picture
  pot's dated release writes no event); the PR 78 point (a request admitted before a report may still run when a
  resume ends).
- T-094 info findings 3 to 5; T-095 pass 2 findings 1 and 4; T-098 review info 7 and 8 (wording-file hunks shown,
  keyed address digest in the marker search).
- Tests to harden (both got one unchanged CI re-run on komy's answer):
  `tests/test_planner_task061.py::test_ac4_an_interrupted_run_leaves_no_process_and_frees_the_port[twice]` (Errno 98),
  and `tests/test_planner_client.py::test_ac5_the_full_flow_makes_no_outbound_connection[error-sw]` (0.3 s budget).
  Also the task056 AC1 test.
- The stale closed-copy settings docstring.
- Cleartext addresses to remove: `evidence/T-044-colours/guide.md` (claude30) and `docs/runbooks/droplet-deploy.md`
  (kenya-poultry).
- SLICE-015 needs Q-228 answered first; Q-231 before the SLICE-016 (launch) packet.
- Older items from earlier handovers stand.

## Next
komy chooses the next step through `/discover` ("Plan next stage"). The standing approval of 2026-12-21 covers
plans, specs and merges up to, not including, the launch; sittings, money, new risks, new Swahili lines and
komy-page wording still go to komy.
