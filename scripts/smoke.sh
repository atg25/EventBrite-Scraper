#!/usr/bin/env bash
set -euo pipefail

# Smoke test runner for nyc_ai_events.
#
# Goals:
# - Provide quick confidence checks (API, scrape, auto fallback, negative config)
# - Avoid leaking credentials: token is never echoed; prefer stdin prompt.
#
# Usage:
#   ./scripts/smoke.sh --all
#   ./scripts/smoke.sh --api
#   ./scripts/smoke.sh --scrape
#   ./scripts/smoke.sh --negative
#
# Options:
#   --limit N
#   --python /path/to/python
#

LIMIT=5
PYTHON=""
MODE="all"
SHOW_OUTPUT=0

while [[ $# -gt 0 ]]; do
  case "$1" in
    --all) MODE="all"; shift ;;
    --api) MODE="api"; shift ;;
    --scrape) MODE="scrape"; shift ;;
    --negative) MODE="negative"; shift ;;
    --limit) LIMIT="$2"; shift 2 ;;
    --python) PYTHON="$2"; shift 2 ;;
    --show-output) SHOW_OUTPUT=1; shift ;;
    -h|--help)
      sed -n '1,120p' "$0" | sed 's/^# \{0,1\}//'
      exit 0
      ;;
    *)
      echo "Unknown arg: $1" >&2
      exit 2
      ;;
  esac
done

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$REPO_ROOT"

if [[ -z "$PYTHON" ]]; then
  if [[ -x "$REPO_ROOT/.venv/bin/python" ]]; then
    PYTHON="$REPO_ROOT/.venv/bin/python"
  elif command -v python3 >/dev/null 2>&1; then
    PYTHON="python3"
  else
    echo "Could not find python. Provide --python." >&2
    exit 2
  fi
fi

run_cli() {
  local source="$1"
  shift
  if [[ "$SHOW_OUTPUT" -eq 1 ]]; then
    PYTHONPATH="$REPO_ROOT/src${PYTHONPATH:+:$PYTHONPATH}" \
      "$PYTHON" -m nyc_ai_events.cli --source "$source" --limit "$LIMIT" "$@"
  else
    PYTHONPATH="$REPO_ROOT/src${PYTHONPATH:+:$PYTHONPATH}" \
      "$PYTHON" -m nyc_ai_events.cli --source "$source" --limit "$LIMIT" "$@" >/dev/null
  fi
}

api_smoke() {
  echo "[smoke] API test (source=api)"

  # Prefer token from env if user already set it in the current shell.
  local token="${EVENTBRITE_TOKEN:-}"
  if [[ -z "${token// }" ]]; then
    # Prompt without echo; do not export token globally.
    read -r -s -p "Enter EVENTBRITE_TOKEN (input hidden): " token
    echo
  fi

  if [[ -z "${token// }" ]]; then
    echo "No token provided; skipping API test." >&2
    return 3
  fi

  # Pass token to the subprocess environment only.
  EVENTBRITE_TOKEN="$token" run_cli api
  echo "[smoke] API test OK"
}

auto_smoke() {
  echo "[smoke] Auto mode sanity (source=auto)"

  # Auto will use API if token is configured; else scrape if enabled.
  # We run it with scrape enabled to validate auto path without requiring a token.
  NYC_AI_EVENTS_ENABLE_SCRAPE=1 run_cli auto >/dev/null
  echo "[smoke] Auto mode OK"
}

scrape_smoke() {
  echo "[smoke] Scrape test (source=scrape)"
  # Ensure scrape is enabled for this process.
  NYC_AI_EVENTS_ENABLE_SCRAPE=1 run_cli scrape >/dev/null
  echo "[smoke] Scrape test OK"
}

negative_smoke() {
  echo "[smoke] Negative config test (no token + scrape disabled)"

  set +e
  EVENTBRITE_TOKEN="" NYC_AI_EVENTS_ENABLE_SCRAPE=0 \
    PYTHONPATH="$REPO_ROOT/src${PYTHONPATH:+:$PYTHONPATH}" \
    "$PYTHON" -m nyc_ai_events.cli --source auto --limit "$LIMIT" 1>/dev/null 2>"$REPO_ROOT/.smoke_stderr.txt"
  local code=$?
  set -e

  if [[ $code -ne 2 ]]; then
    echo "Expected exit code 2, got $code" >&2
    echo "stderr:" >&2
    cat "$REPO_ROOT/.smoke_stderr.txt" >&2
    rm -f "$REPO_ROOT/.smoke_stderr.txt"
    return 1
  fi

  if ! grep -q "No sources configured" "$REPO_ROOT/.smoke_stderr.txt"; then
    echo "Expected 'No sources configured' in stderr" >&2
    cat "$REPO_ROOT/.smoke_stderr.txt" >&2
    rm -f "$REPO_ROOT/.smoke_stderr.txt"
    return 1
  fi

  rm -f "$REPO_ROOT/.smoke_stderr.txt"
  echo "[smoke] Negative config test OK"
}

case "$MODE" in
  all)
    # Order: negative first (fast), then scrape/auto, then API (requires token).
    negative_smoke
    scrape_smoke
    auto_smoke
    api_smoke || true
    echo "[smoke] Done"
    ;;
  api)
    api_smoke
    ;;
  scrape)
    scrape_smoke
    ;;
  negative)
    negative_smoke
    ;;
  *)
    echo "Unknown mode: $MODE" >&2
    exit 2
    ;;
esac
