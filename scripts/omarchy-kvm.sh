#!/usr/bin/env bash
# Boot a Tanix x86_64 ISO on the remote `omarchy` KVM host and open its VNC
# display on macOS via Screen Sharing (prefers LAN 192.168.68.200, falls back
# to Tailscale 100.73.202.115).
#
# Usage:
#   ./scripts/omarchy-kvm.sh                  # download latest live-lite x86_64 ISO & boot
#   ./scripts/omarchy-kvm.sh /path/to.iso     # upload local ISO to omarchy & boot
#   ./scripts/omarchy-kvm.sh stop             # stop running Tanix KVM VM & SSH tunnel
set -euo pipefail

LAN_HOST="${OMARCHY_LAN_HOST:-192.168.68.200}"
TS_HOST="${OMARCHY_TS_HOST:-100.73.202.115}"
VNC_DISPLAY="${OMARCHY_VNC_DISPLAY:-1}"   # :1 -> TCP port 5901
VNC_PORT=$((5900 + VNC_DISPLAY))
VNC_PASS="${OMARCHY_VNC_PASS:-tanix}"
REMOTE_DIR="~/tanix-vm"
ISO_NAME="${TANIX_ISO_NAME:-tanix-live-lite-latest-x86_64.iso}"

# Prefer LAN when at the desk; fall back to Tailscale when away.
if [[ -n "${OMARCHY_HOST:-}" ]]; then
  HOST="${OMARCHY_HOST}"
elif ssh -o ConnectTimeout=2 -o BatchMode=yes "${LAN_HOST}" true 2>/dev/null; then
  HOST="${LAN_HOST}"
else
  HOST="${TS_HOST}"
fi

if [[ "${1:-}" == "stop" ]]; then
  ssh "${HOST}" "cd ${REMOTE_DIR} && if [ -f ./qemu.pid ]; then kill \$(cat ./qemu.pid) 2>/dev/null || true; rm -f ./qemu.pid; fi; killall qemu-system-x86_64 2>/dev/null || true"
  pkill -f "ssh -fN -L ${VNC_PORT}:127.0.0.1:${VNC_PORT}" 2>/dev/null || true
  echo "Stopped Tanix KVM VM on ${HOST} and closed local VNC tunnel."
  exit 0
fi

echo "Using omarchy host: ${HOST}"
ssh "${HOST}" "mkdir -p ${REMOTE_DIR}"

if [[ -n "${1:-}" && -f "${1}" ]]; then
  ISO_NAME="$(basename "$1")"
  echo "Uploading ${1} to ${HOST}:${REMOTE_DIR}/${ISO_NAME}..."
  scp "$1" "${HOST}:${REMOTE_DIR}/${ISO_NAME}"
else
  echo "Downloading ${ISO_NAME} from GitHub Releases onto ${HOST}..."
  ssh "${HOST}" "
    set -euo pipefail
    cd ${REMOTE_DIR}
    export PATH=\"\$HOME/.local/share/mise/shims:\$PATH\"
    gh release download latest -R kanthi/tanix -p '${ISO_NAME}*' --clobber
    if [ ! -f '${ISO_NAME}' ] && ls '${ISO_NAME}'.part-* >/dev/null 2>&1; then
      cat '${ISO_NAME}'.part-* > '${ISO_NAME}'
    fi
  "
fi

echo "Starting KVM VM on ${HOST} (VNC password: ${VNC_PASS})..."
ssh "${HOST}" "
  set -euo pipefail
  cd ${REMOTE_DIR}
  if [ -f ./qemu.pid ]; then kill \$(cat ./qemu.pid) 2>/dev/null || true; rm -f ./qemu.pid; fi
  killall qemu-system-x86_64 2>/dev/null || true
  sleep 1
  cp -f /usr/share/OVMF/OVMF_VARS_4M.fd ./OVMF_VARS.fd
  [ -f ./tanix-disk.qcow2 ] || qemu-img create -f qcow2 ./tanix-disk.qcow2 20G
  nohup qemu-system-x86_64 \
    -name tanix-vm \
    -pidfile ./qemu.pid \
    -enable-kvm \
    -cpu host \
    -smp 4 \
    -m 4096 \
    -drive if=pflash,format=raw,readonly=on,file=/usr/share/OVMF/OVMF_CODE_4M.fd \
    -drive if=pflash,format=raw,file=./OVMF_VARS.fd \
    -drive file=./tanix-disk.qcow2,if=virtio,format=qcow2 \
    -cdrom ./${ISO_NAME} \
    -boot d \
    -vga std \
    -object secret,id=vncpass,data=${VNC_PASS} \
    -vnc 0.0.0.0:${VNC_DISPLAY},password-secret=vncpass \
    -usb -device usb-tablet \
    -nic user,model=virtio-net-pci \
    > ./qemu.log 2>&1 < /dev/null &
  sleep 2
  echo \"QEMU PID: \$(cat ./qemu.pid)\"
"

# Tunnel VNC over SSH so it works identically on LAN (no firewall changes) and Tailscale.
pkill -f "ssh -fN -L ${VNC_PORT}:127.0.0.1:${VNC_PORT}" 2>/dev/null || true
ssh -fN -L "${VNC_PORT}:127.0.0.1:${VNC_PORT}" "${HOST}"
sleep 1

echo "Opening macOS Screen Sharing: vnc://127.0.0.1:${VNC_PORT} (password: ${VNC_PASS})"
open "vnc://:${VNC_PASS}@127.0.0.1:${VNC_PORT}"
