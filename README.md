<p align="center">
  <img src="branding/triad/lockups/h-blue-on-navy.svg" alt="Tanix" width="720" />
</p>

<h1 align="center">Tanix</h1>

<p align="center">
  A custom Linux distro built on NixOS. One flake builds one ISO that boots into a live desktop and can install Tanix from there.
</p>

Status: `wip`. The ISO builds and boots (arm64), and a server install was tested end to end in VMware Fusion. The other installer choices are not yet install-tested; see [AGENT_WORKLOG.md](AGENT_WORKLOG.md).

Sibling project: [Tanux](../tanux/), the Fedora-based distro. The two are independent and share no code.

## Branding & Look

Tanix uses the **Tanix Triad** mark — three isometric Ts turning around an empty centre — across the boot menu, Plymouth boot splash, KDE KSplash login screen, Calamares installer, system icon, and wallpapers.

| Live Session & Installer | Boot & Login Splash |
| :---: | :---: |
| ![Tanix live session and installer](docs/screenshots/triad-installer-welcome.png) | ![Tanix Triad boot splash](docs/screenshots/triad-boot-splash.png) |

| Triad Mark (Blue) | App Tile | Triad Mark (Ember) |
| :---: | :---: | :---: |
| <img src="branding/triad/mark/triad-blue.svg" alt="Tanix Triad Blue" width="96" /> | <img src="branding/triad/app/tile-blue-512.png" alt="Tanix App Tile" width="96" /> | <img src="branding/triad/mark/triad-ember.svg" alt="Tanix Triad Ember" width="96" /> |

- **Palette:** Navy `#0A1030`, Deep Blue `#1A379E`, Sky Blue `#6A9BFF`, Frost `#C9D8FF` (plus Ember, Crimson, and Gold variants).
- **Desktop:** **Tanix Sint** dark/light KDE Plasma Look-and-Feel (`tanix-sint` matte style, `tanix-icon-theme-sint` icons, top menu bar, floating dock, and `org.tanix.sint.controlcenter`).
- **Details:** See [docs/branding.md](docs/branding.md) and [branding/triad/README.md](branding/triad/README.md).

## What you get

- **Live session and installer in one Workstation ISO.** It boots into KDE Plasma (Tanix Sint) without touching the disk; the graphical installer (Calamares) opens on top.
- **A choice of system in the installer.** KDE Plasma (Tanix Sint default, with Tanix Kiwi ready in System Settings), KDEKute (minimal KDE with a Cutefish/macOS-style layout, Dark/Light global themes, and Skue icons), Hyprland, four servers (minimal, web with Caddy, containers with Podman, database with PostgreSQL), or the Security Edition (minimal, hardened KDE with curated Kali-style tool categories).
- **Tanix Server ISO** (528 MB, text only). Its boot menu offers the server type (Minimal, Web, FTP, Containers, or Custom with a checklist); a short text installer asks for the disk, host name and user, then installs. Software is downloaded during the install. See [docs/server-iso.md](docs/server-iso.md).
- **A shared base on every system.** Everyday command-line tools, zsh with starship, flakes on, weekly clean-up, zram, optional nightly upgrades (on for servers). See [docs/features.md](docs/features.md).
- **A Tanix desktop.** KDE Plasma arranged with a menu bar on top and a dock at the bottom, built only from stock Plasma parts.
- **Tanix branding.** Name, logo, boot menu, boot splash, installer and wallpapers, on the live session and on installed systems.

## Build it (macOS, Apple Silicon)

Needs [OrbStack](https://orbstack.dev). Nix is not needed on the Mac.

```sh
./scripts/setup-builder.sh     # once: creates the NixOS build machine in OrbStack
./scripts/build-iso.sh         # writes ~/Workspace/FusionVMs/tanix/tanix-workstation-<version>-aarch64-linux.iso
./scripts/build-iso.sh server  # the Tanix Server ISO: tanix-server-<version>-aarch64-linux.iso
./scripts/check-desktops.sh    # checks every installer choice still evaluates
./scripts/fusion-vm.sh         # boots the ISO in a VMware Fusion test VM
```

Details: [docs/building.md](docs/building.md).

## Layout

| Path | What it is |
| --- | --- |
| `flake.nix`, `flake.lock` | Entry point and the pinned NixOS revision (NixOS 26.11) |
| `modules/iso.nix` | The Tanix Workstation ISO: live session, file name, boot menu (installs Desktops, Security Edition, or Server) |
| `modules/iso-server.nix` | The Tanix Server ISO: size cuts, boot menu per server type |
| `modules/iso-boot-menu.nix` | Boot menu look shared by both ISOs |
| `modules/tanix/` | The Tanix module: base, branding, KDE, Hyprland, servers, Security Edition, with artwork and default configs; also copied onto installed systems |
| `installer/` | Changes to the Calamares installer: choices, branding, patch; `installer/server/` is the Server ISO's text installer |
| `scripts/` | Build, check, builder setup and test VM scripts |
| `.github/workflows/` | Automatic ISO build, prepared but not active (see docs/building.md) |
| `branding/` | Tanix Triad mark, lockups, app tiles, icon themes, and branding generators |
| `icon/` | Legacy/variant app icon concepts and exports |
| `docs/` | Documentation, listed below |
| `build/` | Scratch output; ignored by git. ISOs and test VMs go to `~/Workspace/FusionVMs/tanix` instead (see docs/building.md). |

## Documentation

- [docs/product.md](docs/product.md): goals, scope, decisions, open questions.
- [docs/building.md](docs/building.md): building and testing on macOS.
- [docs/omarchy-kvm.md](docs/omarchy-kvm.md): visual VM testing on `omarchy` (KVM + VNC over LAN/Tailscale).
- [docs/features.md](docs/features.md): what each installer choice includes, and the options to change it.
- [docs/installer.md](docs/installer.md): the ISO, the installer's choices, how to add one.
- [docs/server-iso.md](docs/server-iso.md): the Tanix Server ISO and its text installer.
- [docs/branding.md](docs/branding.md): what is branded, where, and how to change it.
- [branding/triad/README.md](branding/triad/README.md): the Tanix Triad mark, lockups, app tiles, and colourways.
- [AGENT_WORKLOG.md](AGENT_WORKLOG.md): current state and history for whoever works on this next.
