#!/usr/bin/env bash
# oc-api.sh — stand-in for the `opencode api` subcommand, which current
# OpenCode releases (checked: 1.19.6) no longer ship. The server's HTTP API
# (/api/session, /api/model, ...) is unchanged, so this calls it with curl.
#
# Usage: oc-api.sh METHOD PATH [--param key=value ...] --server URL
# Auth:  HTTP basic "opencode:$OPENCODE_PASSWORD" when OPENCODE_PASSWORD is set.
# Exit:  non-zero on connection failure or any HTTP status >= 400.
set -euo pipefail

[ $# -ge 2 ] || { echo "usage: oc-api.sh METHOD PATH [--param k=v ...] --server URL" >&2; exit 2; }
METHOD="$1"; API_PATH="$2"; shift 2
SERVER=""
PARAMS=()
while [ $# -gt 0 ]; do
  case "$1" in
    --server) SERVER="${2:?--server needs a URL}"; shift 2 ;;
    --param)  PARAMS+=(--data-urlencode "${2:?--param needs key=value}"); shift 2 ;;
    *) echo "oc-api.sh: unknown argument: $1" >&2; exit 2 ;;
  esac
done
[ -n "$SERVER" ] || { echo "oc-api.sh: --server is required" >&2; exit 2; }

AUTH=()
[ -n "${OPENCODE_PASSWORD:-}" ] && AUTH=(-u "opencode:$OPENCODE_PASSWORD")

URL="${SERVER%/}$API_PATH"
case "$METHOD" in
  GET)
    exec curl -sSf ${AUTH[@]+"${AUTH[@]}"} -G ${PARAMS[@]+"${PARAMS[@]}"} "$URL" ;;
  POST|PUT|PATCH|DELETE)
    [ ${#PARAMS[@]} -eq 0 ] || { echo "oc-api.sh: --param is supported for GET only" >&2; exit 2; }
    exec curl -sSf ${AUTH[@]+"${AUTH[@]}"} -X "$METHOD" \
      -H 'Content-Type: application/json' -d '{}' "$URL" ;;
  *) echo "oc-api.sh: unsupported method: $METHOD" >&2; exit 2 ;;
esac
