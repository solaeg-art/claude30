# Reviewer pass 1 — T-100 (I-002 TASK-070, ADR-014's three new startup refusals)

Role: reviewer, read-only. Load your role contract. Task record: /home/user/claude30/.agent-pipeline/tasks/T-100.md (4 ACs,
Constraints, Files in scope, Decisions log incl. the lead's rulings on open questions 2 and 3, komy's K1 receipt for three
komy-page lines, and the implementer's rows). Class: sensitive.
Patch: /home/user/claude30/.agent-pipeline/logs/T-100/whole-1.patch (against kenya-poultry main bd7d908); files: diff-stat.txt.
Packet: /home/user/claude30/.discovery/I-002/baselines/handoff/v056/artifacts/07-execution-handoff.md section TASK-070 and
"Slice-wide fixed decisions" (ADR-014). The kenya-poultry tree may not be readable to you; work from the patch.
Time is limited: keep your analysis short and write the final review early. Do not write out long reasoning.
Check: each of the three settings unset, empty or spaces only keeps the planner closed with the switch on and off, the rest of
the platform unchanged, deletion/sweeps/heartbeat still running (ADR-014); the checks read exactly where the real Claude path
and the address rule read (settings.PLANNER_AI_CREDENTIAL, settings.PLANNER_MODEL, NAKURU_PLANNER_FRONT_DOOR), with no
environment-variable fallback and no settings-file line; PLANNER_MODEL in no settings module; client `LIVE` untouched; komy's
three lines verbatim ("Planner closed: Claude key missing. Setting: PLANNER_AI_CREDENTIAL." / "Planner closed: Claude model
missing. Setting: PLANNER_MODEL." / "Planner closed: front-door setting missing. Setting: NAKURU_PLANNER_FRONT_DOOR.");
no value or 4-character run of one reaches the page or a log; test copies unaffected; no existing test line, Swahili line or
protected path changed; made-up data, no network, no key; evidence holds no address, host, login, key or setting value.
Implementer notes to judge (say for each: acceptable, or a defect with severity):
1. AC3's "supplied as production supplies it, clears with a new web process" holds only for the front door; under lead
   ruling 2 nothing in production supplies the key or model yet, so tests supply them as settings values.
2. The real Claude path now also strips spaces from the key and model, so the check and the path read them the same way.
3. Every production process (web, worker, management commands) logs the warning line at start.
4. Local full suite 7030 passed, 6 skipped (main's run at bd7d908: 6995 passed, 7 skipped); CI at the head is pending.
Numbered findings with severity. End with exactly one line: `VERDICT: PASS` or `VERDICT: CHANGES_REQUESTED`.
