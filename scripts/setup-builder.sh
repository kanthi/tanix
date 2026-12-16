#!/usr/bin/env bash
# Create the OrbStack NixOS machine that builds Tanix. Run on macOS. Safe to re-run.
set -euo pipefail

export PATH="/opt/homebrew/bin:/usr/local/bin:$PATH"

MACHINE="${TANIX_BUILDER:-tanix-builder}"
BUILDER_CPUS="${TANIX_BUILDER_CPUS:-4}"

if ! command -v orb >/dev/null; then
  echo "OrbStack is not installed (https://orbstack.dev)." >&2
  exit 1
fi

if orb list | awk '{print $1}' | grep -qx "$MACHINE"; then
  echo "Builder '$MACHINE' already exists."
else
  orb create nixos "$MACHINE"
fi

orb config set "machine.$MACHINE.cpu" "$BUILDER_CPUS" >/dev/null
orb -m "$MACHINE" bash -lc 'nix --version && uname -m && nproc'
