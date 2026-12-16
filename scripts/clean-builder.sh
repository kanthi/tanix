#!/usr/bin/env bash
# Clean unneeded Nix store paths, temp files, and trim disk blocks in the
# OrbStack builder (`tanix-builder`). Designed both for manual use and a 2-day
# periodic cleanup rule.
#
#   ./scripts/clean-builder.sh           # clean immediately and stop if was stopped
#   ./scripts/clean-builder.sh --if-due  # clean only if >= 2 days since last clean
#   ./scripts/clean-builder.sh --auto    # --if-due, and skip if OrbStack app is idle
set -euo pipefail

export PATH="/opt/homebrew/bin:/usr/local/bin:$PATH"

MACHINE="${TANIX_BUILDER:-tanix-builder}"
STATE_DIR="${XDG_STATE_HOME:-$HOME/.local/state}/tanix"
STAMP_FILE="$STATE_DIR/builder-last-cleaned"
INTERVAL_SECS="${TANIX_CLEAN_INTERVAL:-172800}" # 2 days

MODE="now"
case "${1:-}" in
  "") ;;
  --if-due) MODE="if-due" ;;
  --auto)   MODE="auto" ;;
  -h|--help)
    echo "usage: $0 [--if-due | --auto]"
    exit 0
    ;;
  *)
    echo "usage: $0 [--if-due | --auto]" >&2
    exit 1
    ;;
esac

if [ "$MODE" = "auto" ]; then
  pgrep -xq OrbStack || exit 0
fi

if ! command -v orb >/dev/null 2>&1; then
  exit 0
fi

if ! orb list 2>/dev/null | awk '{print $1}' | grep -qx "$MACHINE"; then
  exit 0
fi

if [ "$MODE" != "now" ] && [ -f "$STAMP_FILE" ]; then
  LAST=$(cat "$STAMP_FILE" 2>/dev/null || echo 0)
  NOW=$(date +%s)
  if [ "$((NOW - LAST))" -lt "$INTERVAL_SECS" ]; then
    exit 0
  fi
fi

WAS_STOPPED=0
if orb list 2>/dev/null | awk -v m="$MACHINE" '$1 == m && $2 == "stopped" { found=1 } END { exit !found }'; then
  WAS_STOPPED=1
fi

echo "Cleaning OrbStack builder '$MACHINE'..."
orb -m "$MACHINE" bash -lc '
  set -euo pipefail
  nix-collect-garbage -d
  rm -rf /tmp/tanix-installer-extensions /tmp/nix-* /var/tmp/* 2>/dev/null || true
  rm -rf "$HOME/.cache/nix/fetcher-cache"* "$HOME/.cache/nix/tarball-cache"* 2>/dev/null || true
  sudo fstrim -av || true
'

mkdir -p "$STATE_DIR"
date +%s > "$STAMP_FILE"

if [ "$WAS_STOPPED" = "1" ]; then
  orb stop "$MACHINE" >/dev/null 2>&1 || true
fi

orb list 2>/dev/null | awk -v m="$MACHINE" 'NR==1 || $1 == m'
