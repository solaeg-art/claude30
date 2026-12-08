# Bug: `pex.sh risk accept` reads an invalidated baseline, so re-accepted risks never match at approval

Found 2026-12-07 on I-002 (design reopened from gate 4 after execution stop S4).

## What happens

1. `pex.sh invalidate I-002 --from-gate 4` marks design v002 `invalidated`, but `Current-design` stays `v002`.
2. Design v005 is frozen, reviewed (PASS) and moved to `design-approval`.
3. The risk owner re-accepts RISK-210 against its new wording: `pex.sh risk accept I-002 RISK-210 ...`.
   `risk_scope()` returns the latest candidate (design v005) **and** the current baseline (design v002, invalidated),
   so `risk_digest` hashes the union of both versions' RISK-210 fields (sha256:5947ed79…).
4. `pex.sh approve I-002 design v005 ...` checks RISK-210 against requirements + design v005 only (sha256:7db55c5c…)
   and refuses: "RISK-210 changed after komy accepted it … its owner accepts the current wording again".
   Accepting again gives the same union digest, so approval can never succeed.

## Fix (one line, `risk_scope()` in scripts/pex/pex.sh)

```diff
-    [ "$v" = "none" ] || [ "$v" = "$(latest_ver "$t")" ] || printf '%s\n' "$(artifacts "$t" "$v")"
+    [ "$v" = "none" ] || [ "$v" = "$(latest_ver "$t")" ] || [ "$(bl_state "$t" "$v")" = "invalidated" ] || printf '%s\n' "$(artifacts "$t" "$v")"
```

The guard hook (`.claude/hooks/pex-guard.sh`) rightly refuses edits to the installed `scripts/pex/*`; the fix belongs in the
toolkit source, then a toolkit update brings it here.

## Applied here (owner-authorized)

2026-12-07: komy answered "Yes, apply this one fix (Recommended)". The one line above was applied to this project's installed
scripts/pex/pex.sh by a one-time script (the guard blocks agent edits of that file by design). The installed file is byte-identical
to the toolkit source at commit 5e73155 with this one line changed; the toolkit's own suite (test/run-all.sh) passes with it.
RISK-014, RISK-210 and RISK-213 were then re-accepted (same receipt) and design v005 approved. Upstream
(MShokry/business-agent-toolkit) still needs the fix: this session has no write access there, and the toolkit has no update path
for an installed project (init.sh never overwrites).
