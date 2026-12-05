#!/usr/bin/env bash
#
# SessionStart hook: prepares a Claude Code cloud session (started from the
# Claude app on a phone/tablet or claude.ai/code) for both teams.
#
#   - Planning team (/discover) needs only bash, sed, awk and sha256sum, which
#     the cloud image already has.
#   - Building team (/feature) dispatches its builder, reviewer and tester
#     through an OpenCode server. This installs OpenCode when missing and, if
#     OPENCODE_API_KEY is set in the cloud environment, starts the server the
#     way .agent-pipeline/bin/oc.sh expects (port file + password file).
#
# Runs only in cloud sessions (CLAUDE_CODE_REMOTE=true). Never fails the
# session: every problem is printed and the hook exits 0.

[ "${CLAUDE_CODE_REMOTE:-}" = "true" ] || exit 0

ROOT="${CLAUDE_PROJECT_DIR:-$(pwd)}"
PORT=4096
say() { printf 'cloud-setup: %s\n' "$*"; }

command -v jq >/dev/null 2>&1 || { apt-get install -y -qq jq >/dev/null 2>&1 || say "jq not installed (the guard hook falls back to sed)"; }

if ! command -v opencode >/dev/null 2>&1; then
  if npm install -g --silent opencode-ai >/dev/null 2>&1; then
    say "installed OpenCode $(opencode --version 2>/dev/null)"
  else
    say "could not install OpenCode (check the environment's network access); /feature workers are unavailable, /discover still works"
    exit 0
  fi
fi

if [ -z "${OPENCODE_API_KEY:-}" ]; then
  say "OPENCODE_API_KEY is not set in this cloud environment; /feature builder/reviewer/tester are unavailable until it is (see HOW-TO-USE.md), /discover works"
  exit 0
fi

up() { [ "$(curl -s -o /dev/null -w %{http_code} --max-time 2 "http://127.0.0.1:$PORT")" != 000 ]; }  # any HTTP answer, incl. 401
if up; then
  say "OpenCode server already running on port $PORT"
  exit 0
fi

PW_FILE="$ROOT/.agent-pipeline/.oc-password"
[ -s "$PW_FILE" ] || { head -c 24 /dev/urandom | od -An -tx1 | tr -d ' \n' > "$PW_FILE"; chmod 600 "$PW_FILE"; }
printf '%s\n' "$PORT" > "$ROOT/.agent-pipeline/.oc-port"
mkdir -p "$ROOT/.agent-pipeline/logs"

( cd "$ROOT" && OPENCODE_PASSWORD="$(cat "$PW_FILE")" OPENCODE_SERVER_PASSWORD="$(cat "$PW_FILE")" nohup opencode serve --port "$PORT" \
    > "$ROOT/.agent-pipeline/logs/opencode-serve.log" 2>&1 & )

for _ in $(seq 1 20); do
  up && { say "OpenCode server started on port $PORT"; exit 0; }
  sleep 1
done
say "OpenCode server did not answer yet; see .agent-pipeline/logs/opencode-serve.log"
exit 0
