# Visual VM Testing on `omarchy` (KVM + VNC)

To avoid putting build/VM load on your Mac while iterating on Tanix branding and live CDs, you can boot `x86_64` ISOs on `omarchy` with KVM and view the live GUI from macOS Screen Sharing.

## Hosts & Connection

- **LAN IP (preferred at desk):** `192.168.68.200` (tunneled over SSH to `localhost:5901` — no firewall changes needed)
- **Tailscale IP (when away):** `100.73.202.115` (works both via SSH tunnel and directly on `vnc://100.73.202.115:5901`)
- **Default VNC password:** `tanix` (override with `OMARCHY_VNC_PASS=...`)

## Quick Start

```sh
# Download latest GitHub `live-lite` x86_64 ISO onto omarchy, boot KVM, and open VNC on macOS
./scripts/omarchy-kvm.sh

# Boot a local x86_64 ISO on omarchy
./scripts/omarchy-kvm.sh /path/to/tanix-live-lite-latest-x86_64.iso

# Stop the KVM VM and close the local SSH tunnel
./scripts/omarchy-kvm.sh stop
```

## Notes

- `scripts/omarchy-kvm.sh` automatically checks if `192.168.68.200` is reachable over SSH; if not, it falls back to Tailscale (`100.73.202.115`).
- QEMU runs with UEFI (`OVMF_CODE_4M.fd`), `-enable-kvm`, 4 vCPUs, 4 GiB RAM, `-vga std`, and a persistent 20 GiB disk at `~/tanix-vm/tanix-disk.qcow2` on `omarchy`.
- You can also connect directly over Tailscale without a tunnel at `vnc://100.73.202.115:5901` (password: `tanix`).
