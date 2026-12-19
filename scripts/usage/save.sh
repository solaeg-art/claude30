#!/usr/bin/env bash
# Save this cloud session's Claude usage (from ccusage) into usage/sessions/,
# then commit and push it, so the numbers survive after the session ends.
#
# Safe to run many times: each session has one file that is overwritten.
# Usage: bash scripts/usage/save.sh [--no-push]
set -u

ROOT="$(git -C "$(dirname "$0")" rev-parse --show-toplevel 2>/dev/null)" || {
  echo "usage-save: not inside the git project" >&2; exit 1; }
cd "$ROOT" || exit 1

# One stable name per session.
SID="${CLAUDE_CODE_REMOTE_SESSION_ID:-${CLAUDE_CODE_SESSION_ID:-}}"
if [ -z "$SID" ]; then
  SID="$(ls -t "$HOME"/.claude/projects/*/*.jsonl 2>/dev/null | head -1 | xargs -r basename | sed 's/\.jsonl$//')"
fi
[ -n "$SID" ] || SID="host-$(hostname)"
SID="$(printf '%s' "$SID" | tr -c 'A-Za-z0-9_-' '_')"

# Run ccusage (installed, or fetched on the fly).
if command -v ccusage >/dev/null 2>&1; then
  CC=(ccusage)
else
  CC=(npx -y ccusage@latest)
fi
export CCUSAGE_TELEMETRY_DISABLED=1
DAILY="$("${CC[@]}" daily --json 2>/dev/null)" || DAILY=""
if ! printf '%s' "$DAILY" | node -e 'JSON.parse(require("fs").readFileSync(0,"utf8")).daily' >/dev/null 2>&1; then
  echo "usage-save: ccusage gave no usable data; nothing saved" >&2
  exit 0
fi

BRANCH="$(git rev-parse --abbrev-ref HEAD 2>/dev/null || echo unknown)"
FIRST_DAY="$(printf '%s' "$DAILY" | node -e 'const d=JSON.parse(require("fs").readFileSync(0,"utf8")).daily;process.stdout.write((d[0]&&d[0].period)||"unknown")')"
OUT="usage/sessions/${FIRST_DAY}_${SID}.json"
mkdir -p usage/sessions

# Remove an older file for this same session saved under another first day.
for f in usage/sessions/*_"${SID}".json; do
  if [ -e "$f" ] && [ "$f" != "$OUT" ]; then rm -f "$f"; fi
done

printf '%s' "$DAILY" | SID="$SID" BRANCH="$BRANCH" node -e '
  const d = JSON.parse(require("fs").readFileSync(0, "utf8"));
  const out = {
    session: process.env.SID,
    branch: process.env.BRANCH,
    savedAt: new Date().toISOString(),
    source: "ccusage daily --json (cost = estimate at pay-per-use API prices)",
    daily: d.daily,
    totals: d.totals,
  };
  process.stdout.write(JSON.stringify(out, null, 2) + "\n");
' > "$OUT"

# Commit only this session's usage files, leaving any other staged work alone.
git add -A usage/sessions >/dev/null 2>&1
if git diff --cached --quiet -- usage/sessions; then
  echo "usage-save: $OUT unchanged"
  exit 0
fi
git commit -q -m "Save Claude usage for session ${SID}" -- usage/sessions || {
  echo "usage-save: commit failed; file written to $OUT" >&2; exit 0; }
echo "usage-save: saved $OUT"

[ "${1:-}" = "--no-push" ] && exit 0
case "$BRANCH" in
  main|master|HEAD|unknown) echo "usage-save: on $BRANCH, not pushing" ;;
  *) git push -q -u origin "$BRANCH" 2>&1 || echo "usage-save: push failed; will go with the next push" >&2 ;;
esac
