# I-002 TASK-010 (T-027) relay record

Lead relay of komy's console sitting. Made-up data only; no secrets, no sending-machine address.

- Pre-sitting (lead, 2026-12-09): pex.sh check-drift I-002 clean (main 1edc74c = Base-sha); CI 48205860311 on 1edc74c success.
- Step 1 (about 07:29 UTC): HEAD ead8dee2399bec3b2f54e8ddb97a2b842336e3f1, branch main, status clean. Rollback version ead8dee. (Screenshot not kept: the console banner showed a login address.)
- Step 2: names identical to 2026-12-08 (.env 7, app.env 21); app.env lines 22; sha256 .env a3d5c3b5...ffe1, app.env 8ce4e836...3d5e, first 22 lines 8ce4e836...3d5e (all unchanged since T-013/T-022); no AI key name; none of the four new names present. Screenshot S2.png.
- Steps 3-4: ai credential set False; client LIVE False; admins 0. nakuru_planner tables: django_migrations, planner_plan only (owner nakuru_owner); planner_plan rows 0; django_migrations rows 45. No other table. Screenshot S3-4.png.
- Step 5: banner "Pilot test copy · Made-up data only · Not yet open to farmers" (Farm planner link: confirmation asked).
- Step 6 (about 11:32 local): fast-forward ead8dee..1edc74c (5 files); log settings installed; build ok (WARN buildx not installed, harmless); 'No migrations to apply'; the planner models warning did NOT appear (TASK-011 fix confirmed on the copy); staticfiles.W004 only; worker and web Started, caddy Running, db Healthy; clean-up removed 0 copies, 0 containers, vacuum 0B; 'Updated.'; no error or Traceback. Screenshots S6a.png, S6b.png.
- Step 5 confirmed: no Farm planner link.
- Steps 7-9: HEAD 1edc74c2abb34be9d22b55c2ecaf6cc3997e04ff; caddy and db Up 18 h (db healthy), web and worker Up 5 min. The long create_planner_database line was split by the console (manage.py printed its help; the shell said create_planner_database not found; nothing changed); rerun: 'planner database nakuru_planner already exists'; migrate --database planner: 'No migrations to apply'. Tables django_migrations, planner_plan; plans 0. Screenshots S7-9-64..66.png.
