#!/usr/bin/env bash
# Build a Tanix ISO inside the OrbStack builder and copy it to $TANIX_OUT
# (default ~/Workspace/FusionVMs/tanix). Run on macOS from anywhere.
#
#   ./scripts/build-iso.sh                    # Workstation dev ISO (cool/fast zstd-3, 2 cores)
#   ./scripts/build-iso.sh server             # Server dev ISO (cool/fast zstd-3, 2 cores)
#   ./scripts/build-iso.sh --release          # Workstation release ISO (zstd-19)
#   ./scripts/build-iso.sh server --release   # Server release ISO (xz 100%)
#
# The ISO is kept outside the app folder on purpose: `path:.` copies the
# whole app folder into the Nix store on every build, so a 3 GB ISO (or a
# test VM) inside it would be copied again each time.
set -euo pipefail

export PATH="/opt/homebrew/bin:/usr/local/bin:$PATH"

cd "$(dirname "$0")/.."
APP="$PWD"
MACHINE="${TANIX_BUILDER:-tanix-builder}"
# Limit how hard the build pushes the Mac: default 2 cores keeps heat/fans low.
# Raise via TANIX_BUILD_CORES=4 (or 6) for faster builds.
CORES="${TANIX_BUILD_CORES:-2}"
NIX="nice -n 10 nix --extra-experimental-features 'nix-command flakes' --max-jobs 1 --cores $CORES"

VARIANT="workstation"
RELEASE="${TANIX_RELEASE:-0}"
for arg in "$@"; do
  case "$arg" in
    workstation|desktop) VARIANT="workstation" ;;
    server) VARIANT="server" ;;
    --release) RELEASE=1 ;;
    -h|--help)
      echo "usage: $0 [workstation|server] [--release]"
      exit 0
      ;;
    *)
      echo "usage: $0 [workstation|server] [--release]" >&2
      exit 1
      ;;
  esac
done

if [ "$RELEASE" = "1" ]; then
  case "$VARIANT" in
    workstation) TARGET="iso-workstation"; COMP_LABEL="release: zstd-19" ;;
    server)      TARGET="iso-server"; COMP_LABEL="release: xz 100%" ;;
  esac
else
  case "$VARIANT" in
    workstation) TARGET="iso-workstation-dev"; COMP_LABEL="dev/cool: zstd-3" ;;
    server)      TARGET="iso-server-dev"; COMP_LABEL="dev/cool: zstd-3" ;;
  esac
fi

if pgrep -qx vmware-vmx >/dev/null 2>&1; then
  echo "Note: VMware Fusion VM is running; run ./scripts/fusion-vm.sh stop to reduce heat."
fi
echo "Building $TARGET ($COMP_LABEL, $CORES cores, nice -n 10)..."

OUT="${TANIX_OUT:-$HOME/Workspace/FusionVMs/tanix}"
mkdir -p "$OUT"

# `path:.` makes Nix read the folder as it is on disk, so untracked or
# uncommitted files are included.
# The result link points into the builder's own /nix/store, which macOS
# cannot see, so the ISO is copied out next to it.
orb -m "$MACHINE" bash -lc "
  set -euo pipefail
  cd '$APP'
  result=\$($NIX build path:.#$TARGET --no-link --print-out-paths -L)
  cp -fL \$result/iso/*.iso '$OUT/'
  chmod u+w '$OUT'/*.iso
"

ls -lht "$OUT"/*.iso
