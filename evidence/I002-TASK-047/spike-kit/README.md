# SPIKE-012 kit (T-076 / TASK-047)

Saved copy of the run script. No key is held here or in the copy; the script sends the dummy
`Authorization: Bearer PLACEHOLDER-NOT-A-KEY` and the session proxy adds komy's real key for
api.openai.com. Standard library only.

Rebuild: `mkdir -p /home/user/spike-012 && cp /home/user/claude30/evidence/I002-TASK-047/spike-kit/*.py /home/user/spike-012/`
Offline proof (no network): `python3 /home/user/spike-012/offline_proof.py`
Docs and skeletons: `python3 run_spike.py docs`. Live commands need `--live`. (spike_settings.py:
model, fields and prices come from SRC-067).
Run state (`/home/user/spike-012/state`) is not saved here.

Commands (from /home/user/spike-012): probe, run --ladder, supp --round N, sunburst --round N, export --round N,
review --round N, report --round N [--kes-rate R], scan <folders>. Model gpt-image-2.6-flare, complexity medium.
