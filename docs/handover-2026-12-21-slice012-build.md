# Handover 2026-12-21 (evening): SLICE-012 building starts at TASK-048

The previous session finished the picture trial and re-planned around a model change. A new session continues from this note.

## Where things stand

- **Branch:** all work is on `claude/lucid-curie-wz63i0` in claude30. It contains the earlier `claude/practical-noether-gos9ko` work plus everything below. Not yet merged to main.
- **Model change (done).** OpenAI switches gpt-image-2 off on 2027-02-10.
  - komy chose **gpt-image-2.6-flare** (DEC-046, supersedes DEC-035), with `complexity` **medium** (Q-214) and one sunburst comparison picture (Q-215).
  - Requirements v041 approved: picture money rules Q-216 to Q-222, including stop-all over budget, automatic later pictures and one rule for short plan money.
  - Design v036 approved by komy as architect, data-owner and risk-owner, with RISK-217 and RISK-228 accepted.
  - Delivery v018 approved.
- **Handoff v051 authorized** by komy (product-owner, risk-owner) and exported at commit 290b0c9.
  - Packet: `.discovery/I-002/baselines/handoff/v051/artifacts/07-execution-handoff.md`.
  - Base-sha: e9ba68db22d30f3dc37f810c0cd66e1b08e8ebfc. kenya-poultry main was still there on 2026-12-21.
- **TASK-047 / T-076 (SPIKE-012) done:** independent evidence review PASS, tester PASS, all 6 ACs met. Evidence is in `evidence/I002-TASK-047/`; `report.md` holds the decisions for TASK-050.
  - Chosen output: jpeg with compression 40; all 10 main pictures are 187–231 KB.
  - Each picture takes about 7 s and costs USD 0.035. Total spend was USD 1.56.
  - K3: komy said "Go on". The marker found 0/23 pictures with numbers or sizes and 23/23 with regular post or rafter rows (RISK-227, accepted).
  - K4: komy found none of the Swahili labels misspelled, so labels stay in the farmer's language (Q-167).
  - K9: hold **KES 6** per picture and limit **KES 20** per plan, at KES 130 per USD, confirmed by komy.
  - S15: TASK-050 reuses the instruction texts and sent forms in `evidence/I002-TASK-047/instructions.md` byte for byte.
- **Key gone:** komy removed the api.openai.com network secret and deleted the key, and the usage page showed about USD 1.56. This environment can no longer reach api.openai.com. **Do not re-allow it.** Building tasks may start (Q-223).
- **Standing approval up to launch:** `docs/standing-approval-2026-12-21-to-launch.md`. The lead approves specs and merges after review, tester and CI pass. Money, accounts, tablet sittings, new risks and the launch still go to komy.

## Update 2026-12-22

- TASK-048 (T-077) is merged as kenya-poultry PR 63 at 501bff4. komy read the K5 Swahili wording and allowed four existing test-line changes; the details are in T-077's Decisions log.
- The kenya-poultry branch `claude/lucid-curie-wz63i0` is at main 501bff4. Use it for the next task.
- Picture hold KES 6 and plan limit KES 20 (komy, K9). The "no pictures" mark already exists on Plan (migration 0017), and TASK-049 reuses it.
- The OpenCode server must run as a tracked background job (2 h limit); detached processes are killed. A full-suite run takes about 50 minutes, so start PostgreSQL first with `pg_ctlcluster 16 main start`.

## Next

1. (done) TASK-048. Next: `/feature` TASK-049 (T-078) from packet v051.
   - 2026-12-22: T-078 spec approved (standing approval), senior-dev pass 1 built (6408 passed, 6 skipped locally; patch `.agent-pipeline/logs/T-078/senior-dev-1.patch`, copy in `evidence/I002-TASK-049/`; uncommitted in kenya-poultry). Review Pass 1 CHANGES_REQUESTED, Pass 2 PASS; tester PASS; CI 6415 passed / 7 skipped; merged as PR 64 (1ff3f9e). Carry to TASK-051: switch the settle's Claude release kind to BY_JOB; restore reconcile has no room check; HOLD kind removed (TASK-051 adds what its admission needs).
   - TASK-050 = T-079 done 2026-12-22: spec approved (komy S9 answer A: picture 1 uses the day-old house count); review Pass 1 CHANGES_REQUESTED, Pass 2 PASS; tester PASS; CI 6522 passed / 7 skipped; merged as PR 65 (4e60b0a). komy on house counts (4 for 1,200 layers, 16 for 4,800, unmeasured): "Go on, check later" — include a big-flock plan among the pictures at sitting B. Carry to TASK-051: call picture_status.admit() and map its reason (the connector's gate() NOT_SENT conflates no key / not yet / stopped); 'no picture' (200 without a readable picture) is counted not made; a late answer after the 150 s limit may still be billed; model-value storage can give a duplicate 'model changed' alert under a narrow thread interleaving (review 2 finding 13). Drift base for TASK-051: 4e60b0a.
   - TASK-051 = T-080 done 2026-12-24: spec approved (komy allowed three existing test-line changes; lead scope amendment: views.py passes the Confirm's language); review Pass 1 CHANGES_REQUESTED (a kill between two commits could charge a plan twice; fixed with a `started` mark on the hold), Pass 2 PASS; tester PASS; CI 6561 passed / 7 skipped; merged as PR 66 (01ad49d). Carry to TASK-052: the counted-visit call `pictures.want_missing` must be given the plan's language when the plan has no picture rows (it raises otherwise; review 2 finding 13). Carry to SLICE-016/TASK-053 (rollout): token prices are now in the picture money fingerprint, so a copy whose recorded picture settings predate it admits no picture at all until the re-sizing step runs. Still open: a late billed answer after the 150 s limit; restore reconcile has no room check; a late Confirm under a closed gate appears in no late count. Drift base for TASK-052: 01ad49d.
   - TASK-052 = T-081 done 2026-12-24: spec approved (lead rulings: the Confirm waits only while the picture loop's heartbeat is recent; a retried picture shows "being made"; in print picture 1 starts the page and the drawing follows; browser and gunicorn runs are local scripts in docs/evidence/TASK-052/). komy allowed tests/test_log_limits_deploy.py line 73 (the logs.py fingerprint). Lead ruling: the NFR-002 first-showing count is taken only on a copy where the picture loop has started at least once. Review Pass 1 PASS (pass 3 for a money test, a 104 s wait cap and a block=None fix), Pass 2 PASS; tester PASS; CI 6615 passed / 7 skipped; merged as PR 67 (0fec947). Carry to TASK-054: when picture 1 is made, the print rule overrides the drawing's own page break, so 'the drawing stays on its own page' no longer holds; komy sees the print at sitting B. Limits recorded: redaction on gunicorn-side records is pattern-only; a counted visit concurrent with another skips the retry (skip_locked); Caddy error output was not run here (hosted front-door search is TASK-054 AC2). Still open: a late billed answer after the 150 s limit; restore reconcile has no room check; a late Confirm under a closed gate appears in no late count. Drift base for TASK-053: 0fec947.
   - TASK-053 = T-082 done 2026-12-25: spec approved (lead rulings: evidence under the I002-TASK-053 names, because an older TASK-053 owns the usual ones; AC4 counts a changed test line as allowed when the packet or komy's recorded allowance in T-077, T-078, T-080 or T-081 covers it; the implementer runs the AC2 timed script and the lead re-runs it at the head). Tests and evidence only, no production fix needed. Review Pass 1 PASS (finding 1 rejected: the instruction texts live in client.py, which AC4 checks unchanged); lead AC2 re-run at 0a72302 passed (slowest page 0.050 s, Confirms 104.0-104.1 s); tester PASS; CI 6621 passed / 7 skipped; merged as PR 68 (139123d). Limits recorded: the step-1 'shown' check is English-only by design; the 'before' suite time was worked out, not measured. Still open: a late billed answer after the 150 s limit; restore reconcile has no room check; a late Confirm under a closed gate appears in no late count; token prices in the picture money fingerprint (check at TASK-054); the print carry-forward to TASK-054. Next: sitting B (TASK-032, TASK-054) with komy. Drift base: 139123d.
   - Run the drift check first: kenya-poultry main must equal 501bff4, i.e. e9ba68d plus only this packet's own merges.
   - K5 is done: komy read all of SLICE-012's new Swahili lines added so far. Any new Swahili line in a later task needs komy's reading before that task merges.
2. Then TASK-049 to TASK-053 in order, then sitting B (TASK-032, TASK-054).

## Notes

- The OpenCode server is started by `.claude/hooks/cloud-setup.sh`. If it is down, run it again.
- Comparison page for komy: artifact "Picture trial: Flare results".
- The export commit 290b0c9 lacks the attribution trailer (cosmetic).
- Still open from before:
  - the accent gap, which komy declined to reopen;
  - the packet AC2 labelling error from T-072, to pass back to discovery.
