# Tanix agent worklog

**Repo / Working Path:** `/Users/king/Workspace/Repos/tanix`

## 2026-11-14: project created

**Request:** "add two new apps called Tanix (Nix Based custom desitro) and Tanux ( Fedora based custom linux distro)". The user also said: do not commit anything; remind them when a commit seems necessary.
**Choice:** the build definition is a NixOS flake (planned; nothing written yet).

**Done**
- Scaffolded `apps/tanix/` per the incubator rules: README, `docs/product.md` (goals, scope, open questions), stack `.gitignore` (built images, build folders, secrets), `.env.example`, this worklog.
- Root README catalog row added.

**Status:** spec only. No build files yet, so no lockfile yet. Nothing committed.

**Next steps**
1. Answer the open questions in `docs/product.md`, mainly desktop, target architecture and the build host (these Macs are Apple Silicon, so builds need a Linux VM or CI).
2. Add the first build definition and its lockfile, then build a VM image.

## 2026-11-15 and 2026-11-16: first flake, installer, branding, tested in a VM

**Requests, in order (all from the user; still: do not commit)**
1. Build on macOS with OrbStack; one ISO that both live-boots and installs with a GUI installer like NixOS has; several desktops in the Calamares installer; custom branding and wallpapers; document it all, and document the same for `apps/tanux/`.
2. Add a "Server only (minimal)" choice next to the desktops.
3. "can i see the test vm booting".
4. Boot menu colours: "classic white on black".
5. The MacBook was overheating: find a way with less load.
6. Add "Server (Webserver - Caddy)"; remove all desktops except Hyprland and KDE; KDE gets a macOS-like layout "using defaults only without externals" plus Tanix wallpapers; add a "Security Edition (like kali but minimal - will decide what goes into it)".
7. Asked whether this can move to GitHub with automatic ISO builds, whether free GitHub allows it, and whether Cloudflare's free tier is better; then: "For now only latest build, single iso would be good, untill I get all i want right".

**Decisions**
- Builder: OrbStack machine `tanix-builder` (NixOS, arm64). Flakes are off by default there, so scripts pass `--extra-experimental-features`. `apps/tanix` is untracked, so flake refs use `path:.`.
- Channel `nixos-26.05`, pinned in `flake.lock` (my choice of stable; the user did not pick). aarch64 only so far; `iso-x86_64` is defined and never built.
- The ISO is the stock NixOS "graphical Calamares Plasma 6" image plus the Tanix module and an overlay on the installer.
- Installed systems are plain (non-flake) NixOS configs in `/etc/nixos`, importing a copy of `modules/tanix` at `/etc/nixos/tanix`.
- Security Edition = the KDE choice + `tanix.security.enable`. The tool list in `modules/tanix/security.nix` is intentionally empty; the user will decide. Basing it on KDE was my assumption.

**Files**
- `flake.nix`, `flake.lock`: outputs `packages.<system>.iso`, `installer-extensions`, `nixosModules.tanix`, `overlays.installer`.
- `modules/iso.nix`: ISO name, volume label, white-on-black GRUB theme (`bootMenuTheme`), `/etc/tanix`, no screen locking in the live session, and `nixpkgs.flake.setNixPath = false` (see "Bugs found").
- `modules/tanix/default.nix` + `assets/`: os-release, logo icon, Plymouth logo, wallpapers, the KDE layout script, window buttons left, Hyprland wallpaper service. `modules/tanix/security.nix`: Security Edition options.
- `installer/`: overlay (`default.nix`), `patches/tanix-installer.patch`, `config/packagechooser.conf` (5 choices), `branding/tanix/`.
- `scripts/`: `setup-builder.sh`, `build-iso.sh`, `check-desktops.sh` + `check_desktops.py`, `fusion-vm.sh`, `vnc_input.py`.
- `docs/`: `building.md`, `installer.md`, `branding.md`, `product.md`, `screenshots/`.

**Bugs found by testing and fixed**
- Enlightenment did not evaluate in the pinned nixpkgs (moot now: removed with the other desktops).
- Install failed with "experimental Nix feature 'flakes' is disabled": a flake-built system sets `NIX_PATH` to `flake:nixpkgs`, which the installer's plain `nixos-install` cannot use. Fixed in `modules/iso.nix`.
- With no GRUB theme, the ISO draws unselected menu entries in black, unreadable on a dark background. Replaced by a proper theme.
- A GRUB `label` with id `__timeout__` showed its placeholder text literally; a `progress_bar` works.
- The Plasma lock screen appeared during a long install; locking is now off in the live session.

**Verified (2026-11-16, VMware Fusion, arm64)**
- ISO boots; boot menu, live KDE session with the Tanix layout and wallpaper, installer branding and the 5-choice System page all seen on screen (see `docs/screenshots/`).
- Full install of **Server: Minimal**: completed, booted from disk, login worked, os-release says Tanix, `/etc/nixos/tanix` imported, sshd active, no display manager.
- Full install of **Server: Web (Caddy)**: completed, caddy and sshd active, `curl -I localhost` answers `Server: Caddy`.
- `./scripts/check-desktops.sh`: all 5 choices evaluate.

**Not verified**
- Installs of KDE Plasma, Hyprland and Security Edition. Unknowns: whether the KDE layout applies on an installed system (seen only in the live session), whether the Hyprland `swaybg` service starts, whether the global menu shows for real apps.
- The x86_64 ISO. Real hardware. Plymouth logo (only a spinner was seen during boot).

**Test setup notes (cost real time; keep)**
- Fusion: attach the ISO as a disk, not a CD (as a CD the live system got CD read errors mid-install and died, leaving a half-configured system with no password). Use bridged networking and the vmxnet3 card. `scripts/fusion-vm.sh` does all three.
- `vmcli ... MKS captureScreenshot` works for screenshots. `vmcli MKS sendKeyEvent/sendKeySequence` was unreliable; `scripts/vnc_input.py` over the VM's VNC port works for mouse and keys.
- Do not test under QEMU emulation in the builder: it pins 8 cores and overheated the Mac. A QEMU process was once left running by a failed `pkill -f` (the pattern matched the calling shell); kill by PID.
- `replaceDependencies` in `installer/default.nix` avoids recompiling Calamares on every installer change.
- Disk: after two days of rebuilds the builder's nix store had grown to 95 GB (every ISO build leaves a 3 GB image behind). `nix-collect-garbage` inside the builder freed 93 GB on 2026-11-16; the next build re-downloads its tools. OrbStack hands the space back to macOS gradually, not at once.
- A Fusion VM "Tanix test" may still exist in `build/vm` (the user was exploring it); `./scripts/fusion-vm.sh stop` powers it off.

**Next steps**
1. Install-test KDE Plasma, Hyprland and Security Edition in Fusion (`./scripts/fusion-vm.sh`, then `disk`).
2. Replace the KDE picture on the System page (still upstream's stock Plasma screenshot) with a screenshot of the Tanix layout.
3. User to decide the Security Edition tool list; put it in `modules/tanix/security.nix`.
4. Automatic builds: the user chose "only latest build, single iso" for now (2026-11-16). `.github/workflows/build-iso.yml` is written (GitHub Actions builds on an arm64 runner, uploads one fixed-name ISO to Cloudflare R2) but has never run, and is inert until the app is extracted to its own repo. Remaining setup is the user's: extract the repo, create the R2 bucket and token, add the GitHub secrets. Steps are in `docs/building.md`. Provider limits quoted there are from memory, unverified.
5. Known gaps: login and lock screens unbranded; live user is `nixos`; "NixOS Manual" icon on the live desktop; installer links point at nixos.org; Breeze colours and icons are stock.
6. A commit is due whenever the user wants one: everything under `apps/tanix` and `apps/tanux` is untracked, and the root `README.md` rows changed.

## 2026-11-17: test VMs cleaned up (and the ISO lost with them)

**Request:** "First clean all the vms used for testing so far".

**Done**
- Deleted with `vmrun deleteVM`: `build/vm` ("Tanix test", suspended, 4 GB) and `~/Workspace/FusionVMs/Tanix Test  64-bit Arm.vmwarevm` (made in the Fusion GUI, 14 MB, empty disk, one snapshot).
- `build/vm-b` ("Tanix test b") was already gone from disk; only its Fusion library entry remained.
- Removed all three entries from Fusion's library file (`~/Library/Application Support/VMware Fusion/vmInventory`) while Fusion was closed.
- Left alone: `FusionVMs/Templates/nixos-minimal-golden` (not a Tanix test VM) and the OrbStack machines `tanix-builder`, `tanux-builder`, `clab` (builders, not test VMs).

**Mistake:** `vmrun deleteVM` also deleted `build/tanix-26.05.20261113.f1e5c35-aarch64-linux.iso`, because both VMs had the ISO attached as a disk and deleteVM removes every attached disk file. There is no ISO now. The builder's store was garbage-collected on 2026-11-16, so there is no copy there either; `./scripts/build-iso.sh` rebuilds it (re-downloads its tools first).

**Rule:** never use `vmrun deleteVM` on these VMs. Power off, then `rm -rf` the VM folder (as `scripts/fusion-vm.sh` already does).

**Status:** no test VMs, no ISO. Source files untouched. Nothing committed.

**Next steps:** rebuild the ISO before any further VM testing; then the 2026-11-16 list still stands.

## 2026-11-17: feature round (all proposed features except the firewall)

**Requests:** "with out testing anything yet, lets discuss adding features to existing ones"; I proposed a list; then "except firewall add propesed features, we shall decide about firewalld later on"; then "For security KDE, lets make KDE as minimal as possible for the base and then later we shall add tools just like in Kali Linux for each catergory".

**Done** (full description in `docs/features.md`)
- New modules in `modules/tanix/`: `base.nix` (tools, flakes, weekly gc + optimise, zram, zsh + starship + fastfetch, `tanix.autoUpgrade`), `plasma.nix` (SDDM + lock screen wallpaper, accent colour, KCalc/Filelight/Partition Manager, Flatpak + Flathub), `hyprland.nix` + `assets/hyprland/*` (config, Waybar, hyprlock, hypridle, mako, cliphist, grim/slurp; copied into ~/.config by a user service), `server.nix` (SSH keys only, fail2ban, `tanix-add-ssh-key`, Tailscale toggle, web/containers/database roles, `tanix-web-setup`, welcome page).
- `security.nix` rewritten: minimal Plasma (excludePackages, no orca/kde-pim/baloo/printing/flatpak/extras), AppArmor, random MAC, no sshd, red wallpaper + accent, 13 empty Kali-style categories.
- `default.nix`: imports the new modules; `security` wallpaper variant (sed recolour of the dark SVG at build time); options `tanix.branding.accentColor` and internal `wallpaperPath`.
- `iso.nix`: live user `tanix` (stock `nixos` user disabled, autologin/getty/trusted-users/helpLine forced), desktop icons without the NixOS manual, Flatpak off in the live session.
- Installer: two new choices `server-containers`, `server-database` (packagechooser.conf, tiles, `TANIX_SERVER_IDS`); server snippets now just set `tanix.server.*`; web server config moved from the patch into `server.nix`; new `cfgtanixupdates` line (`true` for servers, `false` for desktops); Security Edition gets no printing (`tanix_misc()`). Patch regenerated against the pinned upstream `main.py` and checked to re-apply cleanly.
- `scripts/check_desktops.py` updated to match. Docs: new `docs/features.md`; README, installer.md, branding.md, product.md updated.

**My decisions (not asked):** zsh as the default shell (over fish); vim + helix as editors; autoUpgrade written into configuration.nix instead of an installer toggle (Calamares has no simple toggle page); domain/e-mail via `tanix-web-setup` after install (Calamares System page has no text fields); Hyprland keeps SDDM stock theme (greetd not done); tor/proxychains and the wireshark group left for the Security tool decision; web server keeps opening 80/443 (as tested) until the firewall decision.

**Verified:** evaluation only. `./scripts/check-desktops.sh`: all 7 choices ok. The ISO configuration evaluates (`isoImage.drvPath`). The wallpaper derivation builds, and the red security wallpaper looks right. One bug fixed: `services.orca.enable` conflicted with Plasma's mkDefault; now `mkOverride 900`.

**Not verified (nothing installed or booted):** everything at runtime. Riskiest: the live-user rename (activation script, Calamares running as `tanix`), the Hyprland defaults copy racing Hyprland's own placeholder config, SDDM picking up `theme.conf.user`, the lock screen and accent settings via /etc/xdg, Flathub service, keys-only SSH on a fresh server (log in on the console first).

**Status:** no ISO exists (lost on 2026-11-17, see above). Builder stopped again. Nothing committed.

**Next steps**
1. Rebuild the ISO and install-test each choice, starting with the live session (user rename) and KDE.
2. Take the Tanix KDE screenshot for the installer's System page during that test.
3. User: tools per Security category; firewall choice; a Tanix web address for the installer links.
4. A commit is due whenever the user wants one.

## 2026-11-17: "Hyprland Omarchy" edition, documented only

**Request:** "add another edition called "Hyperland Omarch" replicating omarchy hyperland features, start with documenting about it and discuss before adding packages etc".

**Done:** research, then `docs/hyoma.md` (first written as `docs/omarchy-edition.md`) (what Omarchy 3 and 4 contain, a feature-by-feature map to NixOS, three build approaches, seven open decisions). No code, packages or installer changes.

**Key findings:** current Omarchy is 4.x "Quattro" (Quickshell shell, Lua Hyprland config for Hyprland 0.56). The pinned NixOS 26.05 has Hyprland 0.55.4, so Omarchy 4 does not fit stable; every Omarchy 3 component (Walker 2.16.2 + Elephant, SwayOSD, Waybar, mako, hyprlock, hypridle, Foot, lazygit, mise) is in nixpkgs. Several Omarchy default apps are unfree and x86_64-only. Community NixOS ports exist (codingismy11to7/omarchy, henrysipp/omarchy-nix, omnixy).

**My recommendation (awaiting user):** approach A, Omarchy 3 feature set on stable, with Omarchy's MIT dotfiles/themes vendored with attribution.

**Renamed:** the user named the edition **HyOma** ("rename it as HyOma"). Doc moved to `docs/hyoma.md`; planned installer id `hyoma`, label "Desktop: HyOma".

**Next:** user answers the remaining decisions at the end of `docs/hyoma.md`; then module, installer choice, tile, check script, docs.

## 2026-11-17: HyOma built (minimal), ports compared, build output moved

**Requests:** "yes collect existing ports compare it with official omarchy, and then create our own version of it"; then, rescoping: "we are not intending to get app to app similarity from omarchy, i would like to get similar setup, like ai agent tools install options, layout and keybindings to start off. We start with Tanix theme (dark/light) only for now. exclude x64 apps for now. make it minimal usable for first time. we can take it from there. To test the iso use vmware fusion".

**Done**
- Cloned (read-only, scratchpad) official Omarchy v3.8.4 and the ports codingismy11to7/omarchy, henrysipp/omarchy-nix, omnixy; comparison table in `docs/hyoma.md`.
- `modules/tanix/hyoma.nix`: fetches Omarchy v3.8.4 (pinned hash), installs it at `/run/current-system/sw/share/omarchy` with patches: Arch-only commands -> `assets/hyoma/bin` (`hyoma-not-on-nixos`, NixOS `omarchy-update`, `omarchy-pkg-present/missing`, `omarchy-first-run`, `omarchy-launch-wifi` via nmtui); AI submenu replaced (`assets/hyoma/install-ai-menu.sh`: Claude Code, Codex, Gemini CLI, Copilot CLI, OpenCode, Crush, Pi via Omarchy's `omarchy-npx-install`); themes replaced by Tanix + Tanix Light (`assets/hyoma/themes/`); Arch paths fixed; fcitx5 dropped; `cp --no-preserve=mode` for copies out of the store. User service `hyoma-setup` links `~/.local/share/omarchy` and seeds `~/.config` once. Minimal package list, no unfree/x86-only. nix-ld on (for mise's Node.js). SDDM with Omarchy's theme, Flatpak, Elephant and SwayOSD user services.
- Installer: choice `hyoma` ("Desktop: HyOma"), snippet `tanix.hyoma.enable = true; tanix.hyoma.theme = "Tanix";`, tile. Patch regenerated and re-applies.
- `base.nix`: default shell zsh now at priority 900 (HyOma sets bash); Flathub service moved here from plasma.nix (any system with Flatpak on). `hyprland.nix` and the swaybg service skip themselves when HyOma is on.
- **Build output moved out of the app folder** (`scripts/build-iso.sh`, `scripts/fusion-vm.sh`, docs): ISO and test VM now in `~/Workspace/FusionVMs/tanix` (`TANIX_OUT`). Reason: `path:.` copies the whole app folder, `build/` included, into the store on every build; a 3 GB ISO there was re-copied every time (likely the 95 GB of 2026-11-16), and a growing log in `build/` failed one build ("unexpected end-of-file").
- `scripts/vnc_input.py`: `combo` command for key chords (super/ctrl/alt/shift).

**Verified (builder, no VM):** all 8 choices evaluate. The HyOma Omarchy package builds; themes = tanix, tanix-light; AI menu replaced and `bash -n` clean; no `#!/bin/bash` left. `hyoma-setup` run against a throwaway home: links, config copy, bashrc, Walker/Elephant set-up, Tanix theme applied with background; second run keeps user edits; switching to Tanix Light works (first attempt failed: read-only copied theme could not be replaced; fixed with `--no-preserve=mode`).

## 2026-11-17: HyOma first VM test (Fusion), then cleanup

**Install test:** ISO built and booted in Fusion; live user `tanix` and desktop icons (GParted, Install System) correct. Installer System page shows "Desktop: HyOma" with its tile. Install of HyOma (erase disk, no unfree) completed in ~8 min. Installed system boots to SDDM with "Hyprland (uwsm-managed)" preselected, and login works.

**Faults found in the installed HyOma (not yet fixed):**
1. **SDDM shows the stock theme, not Omarchy's.** Log: theme "requires missing .../sddm-wrapped/bin/sddm-greeter". Omarchy's `metadata.desktop` has no `QtVersion=6`, so SDDM looks for the Qt5 greeter. Fix: add `QtVersion=6` to the theme's metadata in the build.
2. **Config error at line 23 of hyprland.conf** (`source = ~/.local/state/omarchy/toggles/hypr/*.conf`, no match). Omarchy's installer creates that folder and copies `default/hypr/toggles/flags.conf` (`install/config/omarchy-toggles.sh`). Fix: do the same in `hyoma-setup`.
3. **First login only: "omarchy-hyprland-monitor-watch: command not found".** uwsm read `~/.config/uwsm/env` (which puts Omarchy's bin on PATH) before `hyoma-setup` had copied it. On the second login it was gone. Fix idea: a system-wide uwsm env (`/etc/xdg/uwsm/env`) or ensure setup runs before uwsm starts.
4. **`xkbcli` missing** (used by `omarchy-menu-keybindings`, i.e. Super+K). Add the package that provides it.
5. **"Learn Keybindings" notice shows on every login**: first-run marker probably not cleared; check `omarchy-first-run`.
6. **No Waybar, and no key binding worked** (Super+Return, Super+K, even Ctrl+Alt+F2 inside Hyprland); mouse worked (notifications dismissable). The same VNC chords work at SDDM and on the console, so input reaches the VM. Cause not found yet. A diagnostics run (`hyprctl` from an autostart script) wrote empty files because the hard reset lost unsynced writes; rerun with `sync` was stopped by the user.
- Harmless noise: Elephant's archlinuxpkgs provider (no pacman), elephant runner `sbin` stats.

**Cleanup (user request "delete all test vms on fusion, also clean all that can be in build server too"):** test VM powered off and its folder `~/Workspace/FusionVMs/tanix/vm` deleted (10 GB; not `vmrun deleteVM`); its entry removed from Fusion's `vmInventory` (backup in the session scratchpad). `~/Workspace/FusionVMs/Templates` untouched. Builder: `nix-collect-garbage -d` (root and user) freed 12.2 GB, store disk 24 GB -> 13 GB used; builder stopped. The ISO `~/Workspace/FusionVMs/tanix/tanix-26.05.20261113.f1e5c35-aarch64-linux.iso` (3.1 GB) was kept.

`scripts/vnc_input.py`: added F1-F12 and `superr`/`meta` modifiers.

**Next:** fix 1-5, find cause of 6 (likely Hyprland not processing binds or crashing parts of the session; get `hyprctl binds` and hyprland.log with `sync`), rebuild, retest. A commit is due whenever the user wants one.

## 2026-11-17: HyOma removed from the goals

**Request:** "remove HyOma for now from the list of out goals and its files".

**Removed:** `modules/tanix/hyoma.nix`, `modules/tanix/assets/hyoma/`, `docs/hyoma.md`, `build/hyoma-eval.nix`, `build/hyoma-setup-test.sh`; the `hyoma` choice in `installer/config/packagechooser.conf`, its tile in `installer/default.nix`, the `cfghyoma` snippet and branch in `installer/patches/tanix-installer.patch` (regenerated from the saved upstream `main.py`, dry-run applies); HyOma conditions in `hyprland.nix` and `default.nix` (swaybg), comments in `base.nix`; mentions in README, `docs/installer.md`, `docs/features.md`. `docs/product.md` "Decided" keeps one line recording that HyOma was built, tested and removed for now.
- Kept: base's zsh default stays at priority 900 (still correct without HyOma); `scripts/vnc_input.py` additions.
- Backup of the removed files (and the docs/modules/installer/scripts as they were): session scratchpad `hyoma-removed/hyoma-files.tgz` (temporary; may be cleared). The fault list from the HyOma VM test above remains in this log if HyOma comes back.

**Verified:** `./scripts/check-desktops.sh`: all 7 choices ok. ISO evaluates. Not rebuilt; the ISO in `~/Workspace/FusionVMs/tanix` still contains HyOma. Builder stopped.

**Next:** rebuild the ISO when next testing. A commit is due whenever the user wants one.

## 2026-11-18: Tanix icon themes, 3D as default

**Request:** "i have a couple of custom icon themes in Downloads called tanix* make them default icons for my tanix, make 3d default with both available in the installer, do not build iso yet".

**Done**
- Sources: `~/Downloads/tanix-minimal.tar.gz` and `tanix-minimal-3d.tar.gz` (inspected: only `index.theme` + SVGs + relative symlinks, no scripts or external links). Extracted to `modules/tanix/assets/icons/tanix-minimal/` and `.../tanix-minimal-3d/`, symlinks kept. Each covers 23 app icon names (Dolphin, Konsole, Kate, Firefox, Discover, System Settings, Gwenview, Okular, Spectacle, KCalc and generic names) and `Inherits=breeze,hicolor`.
- `modules/tanix/plasma.nix`: package `tanix-icon-themes` (both themes in `share/icons`), installed on every Plasma system; new option `tanix.desktop.iconTheme` (enum `tanix-minimal-3d` default, `tanix-minimal`, `breeze`) written as `[Icons] Theme=` in `/etc/xdg/kdeglobals`. Users can switch in System Settings > Icons.
- Docs: `docs/branding.md` (table row, "Changing things"), `docs/features.md` (KDE Plasma section).

**Interpretation (my decision):** "both available in the installer" taken as: both themes ship on the ISO (live session, where the installer runs) and on every installed Plasma system (KDE, Security Edition), 3D active by default, flat selectable in System Settings. No extra Calamares page for picking the icon theme (packagechooser is one choice per page; a second page needs a patch change). Not applied to Hyprland (it has no icon theme set and no Breeze for fallback).

**Verified (builder, evaluation only, no ISO built):** `./scripts/check-desktops.sh`: all 7 choices ok. ISO evaluates; `/etc/xdg/kdeglobals` contains `Theme=tanix-minimal-3d`. The `tanix-icon-themes` package builds, both theme folders present, symlinks intact. `assets/icons` reaches installed systems through the existing `/etc/tanix` copy of `modules/tanix`. Builder stopped.

**Not verified:** how the icons look in Plasma (dock, launcher, Dolphin); whether the Security Edition should keep the blue/purple icons next to its red look.

**Next:** rebuild the ISO when the user asks, check the icons in the live session; optionally an installer page to choose the icon theme. Icons for Hyprland: dropped, user said "forget about hyperland for now" (2026-11-18). A commit is due whenever the user wants one.

## 2026-11-18: ISO rebuilt (icon themes, no HyOma)

**Request:** "build the iso now". `./scripts/build-iso.sh` succeeded; `~/Workspace/FusionVMs/tanix/tanix-26.05.20261113.f1e5c35-aarch64-linux.iso` (3.0 GB) replaced the previous ISO (which still had HyOma). Contains the Tanix icon themes (3D default). Builder stopped. Not booted or tested yet. Hyprland stays in the installer (user: "do not remove it"); only Hyprland icons are dropped.

**Next:** boot in Fusion (`./scripts/fusion-vm.sh`), check icons in the live session and the install choices.

## 2026-11-18: icon themes tested in Fusion, two fixes, ISO rebuilt

**Request:** "once built, test it in vmware fusion".

**First boot (ISO from 10:15):** dock showed stock Breeze icons. Cause: at login Plasma writes the Breeze look-and-feel defaults (`[Icons] Theme=breeze`) to `~/.config/kdedefaults/kdeglobals`, which beats `/etc/xdg/kdeglobals`. Also: every new Konsole showed zsh's "new user" wizard (no `~/.zshrc`).

**Fixes**
- `modules/tanix/default.nix`: the once-per-user Plasma setup script (wallpaper + layout) now also runs `plasma-workspace/libexec/plasma-changeicons <tanix.desktop.iconTheme>`, which writes the user's `~/.config/kdeglobals` and tells running apps. The `/etc/xdg/kdeglobals` default stays as a fallback.
- `modules/tanix/base.nix`: `programs.zsh.shellInit` defines `zsh-newuser-install() { :; }` (in /etc/zshenv) so the wizard never starts.
- `docs/branding.md` notes the per-user apply.

**Second boot (rebuilt ISO, 10:35):** first look showed Breeze Dark icons; the journal showed the user had opened System Settings and picked the Breeze Dark global theme (confirmed by the user), and KDE resets icons when a global theme is applied. After a clean reboot with no input: dock and launcher show Tanix Minimal 3D icons, `~/.config/kdeglobals` has `Theme=tanix-minimal-3d`, Konsole opens without the zsh wizard. All 7 choices evaluate.

**Known behaviour:** choosing a global theme in System Settings (e.g. Breeze Dark) replaces the icons with that theme's (breeze-dark). A Tanix global theme (light/dark, defaulting to the Tanix icons) would fix that; not done.

**Status:** ISO `~/Workspace/FusionVMs/tanix/tanix-26.05.20261113.f1e5c35-aarch64-linux.iso` (10:35 build) has both fixes. Test VM left running (live session; nothing installed). Builder stopped. Not tested: an installed system (first-login apply there is the same script, untested), the flat theme option.

**Next:** install-test KDE from this ISO; optional Tanix global theme; commit when the user wants.

## 2026-11-18: KDE install test from the 10:35 ISO: passed

Installed "Desktop: KDE Plasma" in the Fusion test VM (erase disk, no unfree, test user `tanixt` / `tanixtest`), ~8 min. Installed system boots to SDDM (form appears after a key press/mouse move), login works. First login: Tanix wallpaper, menu bar + dock, **Tanix Minimal 3D icons** in the dock, `~/.config/kdeglobals` `Theme=tanix-minimal-3d`; Konsole opens without the zsh wizard. Observed: the KDE tile on the installer's System page is still the upstream screenshot (known, see earlier next steps). Note for VNC automation: typing into the desktop while the installer has focus changes its language (typed "exit" chose Esperanto).

User asked to stop after this test. Test VM left running on the installed system. Nothing committed.

**Cleanup (user: "stop the vm and delete it too"):** test VM stopped, folder `~/Workspace/FusionVMs/tanix/vm` deleted, its entry removed from Fusion's `vmInventory` (backup in the session scratchpad). ISO (10:35 build) kept. Templates untouched.

## 2026-11-18: Tanix Server ISO (text installer, boot menu per server type)

**Requests:** "lets build a smallest server iso with ssh,web,ftp,containers for now"; then "option to select server types at live iso boot menu, like Server minimal, Server Web, Server Containers, etc"; "in depth is not required at the moment".

**Done** (details in `docs/server-iso.md`)
- `modules/iso-server.nix` (new): minimal NixOS installer image + Tanix module; size cuts (no firmware, ZFS, docs, NetworkManager, polkit, git, tanix.base; xz); live user `tanix`; installer autostarts on tty1; boot menu entries via specialisations (`tanix.role=web|ftp|containers|custom`, default Minimal).
- `installer/server/tanix-install.sh` (new): dialog-based installer (writeShellApplication, shellcheck at build).
- `modules/iso-boot-menu.nix` (new): GRUB theme moved out of `iso.nix`, shared.
- `server.nix`: new `tanix.server.ssh.enable` (default true; SSH/fail2ban now conditional) and `tanix.server.ftp.enable` (vsftpd, local users chrooted, passive 51000-51099, firewall 21; `security.pam.services.vsftpd = { }` because NixOS only defines it for virtual users; without it every login failed).
- `default.nix`: wallpapers installed only with Plasma or Hyprland.
- `flake.nix`: `server-iso-{aarch64,x86_64}`, package `iso-server`. `build-iso.sh [desktop|server]`; `fusion-vm.sh` honours `TANIX_ISO`.
- Docs: README, new `docs/server-iso.md`. `build/server-eval.nix` is a throwaway eval check (ignored by git).

**Verified:** all 7 desktop-installer choices still evaluate; desktop ISO evaluates. Server ISO built: 528 MB. Fusion: full install (all roles) OK, services active; FTP fixed and verified on the test VM by hand; rebuilt ISO shows the 5 boot entries, Web entry preselects Web. Not tested: other entries end to end, SSH key import, x86/BIOS, real hardware. The "Done" dialog -> reboot happened without my input once (likely the user).

**Status:** ISOs in `~/Workspace/FusionVMs/tanix`: desktop (10:35) and server (12:50). Test VM running the server ISO installer (welcome screen, Web). Builder stopped. Nothing committed.

**Next / ideas:** trim Python/Perl from the server ISO; database role in the boot menu; cosmetic dialog widths; desktop ISO not rebuilt since the server.nix/default.nix changes (evaluates fine).

## 2026-11-18: logo concepts (striped T, T-visor helm)

**Request:** a new Tanix logo with a few variations, using two references the user shared: a white mark of converging stripes on an orange-to-purple blurred gradient, and the T-shaped visor of a well-known film helmet. Both are inspiration only: the marks are original shapes, not copies of either.

**Done**
- `icon/concepts/` (new): 10 icon concepts as 1024px SVG + PNG, and 3 bare white marks (SVG, transparent, no tile) for boot splash, docs and wallpapers.
  - Striped T (chevron wings over a tapering stem, cut into stripes): `01` on an ember gradient, `02` on a Tanix-blue gradient, `03` ember-filled on black, `10` Tanix blue on light.
  - T-visor helm (generic rounded helm, T visor with a glass sheen): `04` silver against an orange sun, `05` gunmetal on ember, `06` striped white helm on ember, `09` white helm on Tanix blue.
  - `07` badge with a T-visor cut on Tanix blue; `08` the glass T visor alone on ember.
  - Marks: `mark-stripe-t.svg`, `mark-helm-striped.svg`, `mark-badge.svg`.
- Nothing wired in: `modules/tanix/assets/tanix-logo.svg` (the blue cube), the Plymouth logo and the installer branding are unchanged.

**Status:** checked as rendered contact sheets only, not at 16-32 px. Not committed.

**Next:** the user picks a direction; then replace `tanix-logo.svg`, the Plymouth logo and `installer/branding/tanix/` images, and update `docs/branding.md`.

## 2026-11-18: sizes measured, to-do list added

Measured on the builder: Server ISO 528 MB; installed server software Minimal ~2.0 GiB, all roles ~2.3 GiB (closure sizes; plus ~200 MB NixOS channel and the 512 MB ESP on disk). The test VM's installed disk was wiped when the VM was recreated for the boot-menu test, so not measured on disk. `build/server-eval.nix` now uses `path:` (git mode fails on untracked files).

User asked whether the ISO can install offline: not yet (netinstall). Options and all other open items parked in the new **To-do** section of `docs/product.md` on request ("nothing yet, add all this to to-do"). Nothing started.

**Cleanup (user: "stop build server and vms and delete test-vms"):** builder stopped; test VM stopped, `~/Workspace/FusionVMs/tanix/vm` deleted, its Fusion `vmInventory` entry removed (backup in the session scratchpad). Both ISOs kept. No VMs running.

## 2026-11-18: brand concepts (logo marks, wordmark, lockups, banners)

**Request:** the user clarified Tanix is a distro, so they want a logo and branding, not app-icon tiles.

**Done** (`branding/concepts/`, all generated SVG; banners also as 1920x1080 PNG)
- `marks/`: four one-colour marks, each in ember gradient, blue gradient, white and ink: `ridge` (striped chevron T), `visor` (striped helm with a T visor cut), `hex` (T visor in a hexagon, a nod to Nix), `signal` (the T visor alone, cut by stripes).
- `lockups/`: TANIX wordmark (geometric caps drawn as strokes, so no font dependency) in solid and cut versions, ink and white; five horizontal and three stacked mark + wordmark lockups.
- `banners/`: four full-bleed heroes (ridge on ember, ridge + wordmark on blue, visor against a sun, signal on black).
- Proposed palette: existing Tanix blues (#0A1030, #1A379E, #6A9BFF, #C9D8FF) plus ember #FF7A1A, flame #E0341A, violet #9A2BD8, ink #0B0D12, paper #F5F3EE.
- The earlier app-icon-tile concepts in `icon/concepts/` are kept for now; the brand set supersedes them.

**Status:** checked as rendered sheets only, not at small sizes. Nothing wired in (`modules/tanix/assets/tanix-logo.svg`, Plymouth, installer branding unchanged). Not committed.

**Next:** user picks a mark direction; then apply it to the logo, Plymouth, GRUB theme, installer branding, wallpapers and `docs/branding.md`.

## 2026-11-18: brand concepts, round 2 (trident, bastion, seal)

**Request:** "delete last one that you designed and recreate a complete new ones" from two new references: a red segmented trident breaking into particles over murky teal water, and a gold business card with a blocky shield crest (battlements, a T inside) and a dial.

**Done**
- Deleted the round-1 brand set (ridge/visor/hex/signal marks, its lockups and banners) from `branding/concepts/`.
- New set in `branding/concepts/`, generated SVG (banners also 1920x1080 PNG). All marks are original, built from blocks with clean cuts; no reference logo copied.
  - `marks/`: `trident` (three blades, split twin shaft; centre blade + crossbar read as a T), `bastion` (battlemented shield with a T outline and chevron cuts), `seal` (trident inside a split ring). Each in crimson, gold, ink, white.
  - `lockups/`: TANIX wordmark (stroke-drawn caps, one horizontal cut) in ink, white, gold; four horizontal and three stacked lockups.
  - `banners/`: `01` faceted trident glowing in teal water and breaking into fragments; `02` gold and black business cards; `03` gold bastion on ink; `04` seal on crimson.
- Palette: crimson #E3243B, garnet #A3122A, deep teal #0E2730, teal #2A5A66, gold #D8AE52, pale gold #F4D98A, ink #0E0F12, bone #EFE9DC.
- Design canvas board "Tanix brand concepts" replaced with the new sheet.
- `icon/concepts/` (first-round app-tile concepts) is still there, superseded.

**Status:** checked as rendered sheets at full size only, not at 16-32 px. Nothing wired in (`modules/tanix/assets/tanix-logo.svg`, Plymouth, installer branding unchanged). Not committed.

**Next:** user picks a mark; then test it small, and apply to logo, Plymouth, GRUB theme, installer branding, wallpapers and `docs/branding.md`. Consider deleting `icon/concepts/`.

## 2026-11-19: brand concepts, round 3 (isometric)

**Request:** "Another reference for Tanix": an isometric-grid logo tutorial image (an interlocking cube mark in an orange-pink gradient and purple, plus a pencil sketch of it). Added alongside round 2, which was not deleted.

**Done** (`branding/concepts/isometric/`, generated SVG; banners also 1920x1080 PNG)
- Generator: session scratchpad `gen_brand3.py` + `iso.py` (a small voxel engine: unit cubes, 30° projection, face culling, painter's sort; also a line renderer that skips seams between coplanar faces, and a separate-blocks renderer). Not saved in the repo.
- `marks/`: four original voxel marks; the reference shape was not copied.
  - `tee`: a T whose top is a cross, so it reads as a T from both sides.
  - `triad`: three Ts turning round an empty centre, filling a hexagon.
  - `block`: a 7x7x7 cube with a T cut into each visible face.
  - `stack`: the tee built from separate blocks (packages composing a system).
  - Each in five colourways: ember (gold-orange top, orange-pink gradient left, violet right), blue (existing Tanix blues), crimson (crimson with teal, from round 2), gold, and line (ink outlines on white).
- `lockups/`: four horizontal and three stacked lockups with the round-2 TANIX wordmark.
- `banners/`: `01` ember tee on a violet isometric grid; `02` blueprint, the block as a hatched line drawing on isometric paper; `03` blue triad glowing on navy; `04` loose crimson blocks assembling into the stacked tee.
- Design canvas: new board "Tanix isometric concepts" (`TanixIsometric.dc.html`) next to the round-2 board.

**Status:** checked at full size only. At small sizes, browser downscaling can show faint seams between the cube faces in the flat colourways. If a mark is chosen, the final file should merge coplanar faces into single paths. Nothing wired in. Not committed.

**Next:** user picks a mark from round 2 or 3; then make a merged-path production SVG, test at 16-32 px, and apply it to the logo, Plymouth, GRUB theme, installer branding, wallpapers and `docs/branding.md`.

## 2026-11-19: triad chosen, production files

**Request:** the user picked "Triad" from the isometric round to develop further.

**Done** (`branding/triad/`, see its README)
- **Seam-free geometry:** `src/isomerge.py` splits every visible face into isometric lattice triangles, paints them far to near, then traces merged outlines. Each colourway is now three paths, one per face direction, which fixes the hairline seams the round-3 files showed when scaled down.
- `mark/` (tight viewBox): ember, blue, crimson, gold, line, line-white, mono-ink, mono-white (faces separated by knocked-out lines), solid-ink, solid-white (silhouette).
- `app/`: tiles in ember/violet, blue/navy and ink/paper (SVG plus 1024/512/180 PNG); favicon (SVG, 16-64 PNG, `favicon.ico`).
- `motion/`: animated SVG.
  - `spin-ember` and `spin-blue` turn 120° while the shading follows. The shape is 3-fold symmetric about the view axis, so the loop is seamless; checked with captured frames.
  - `glow-ember` keeps the shape still while the light cycles. Both are boot-splash candidates.
- `lockups/`: 5 horizontal (including mono ink and mono white on transparent) and 3 stacked, with the existing TANIX wordmark.
- `size-test.png`: 16-128 px in six colourways. It reads as a pinwheel at 16 px; solid ink is cleanest there.
  - A chunkier "small" variant (3-cube Ts) was tried and dropped: its arms merge into a blob.
- Generator saved in `src/` (`python3 src/triad.py .` regenerates the SVGs; verified identical). PNG exports are not scripted.
- Design canvas: new board "Tanix triad" (`TanixTriad.dc.html`).

**Status:** nothing wired in (`modules/tanix/assets/tanix-logo.svg`, Plymouth, GRUB, installer branding unchanged). Not committed. Rounds 2 and 3 in `branding/concepts/` and the old `icon/concepts/` are still on disk.

**Next:** on the user's go-ahead, apply the triad: replace `tanix-logo.svg`, build a Plymouth theme from the spin, then do the GRUB theme, installer branding and wallpapers, and update `docs/branding.md`. Decide whether to prune the unchosen concepts before committing.

## 2026-11-19: triad applied to the system

**Request:** "Yes, apply it" (apply the triad to the Tanix logo and boot splash).

**Choice (mine):** the triad is applied in the system's existing blues ("frost": the old cube's exact colours), not the ember colourway, so it matches the accent colour, installer sidebar, icon themes and Hyprland colours. It also keeps the Security Edition's red colour swap working. Switching to ember would mean recolouring the whole theme.

**Done**
- `branding/triad/src/tanix_assets.py` (new) writes into `modules/tanix/assets/`:
  - `tanix-mark.svg`: the mark, transparent. It feeds the installer's product logo and the stock Plymouth logo.
  - `tanix-logo.svg`: the same squircle tile, with the cube swapped for the triad. It is the system icon `tanix` and the installer icon and slideshow image.
  - Wallpapers: the centre cube in `tanix-dark.svg` and `tanix-light.svg` is replaced by the triad; the faint wire-cube grid is kept.
  - `plymouth/triad-a.svg`, `plymouth/triad-b.svg`: flat-colour frames centred on the turning axis.
- New Plymouth theme `tanix` (`assets/plymouth/tanix.plymouth` and `tanix.script`, packaged in `default.nix` as `plymouthTheme`, set with `boot.plymouth.theme`):
  - The triad turns 120° every 1.5 s while frame b fades in over a, so the loop has no jump.
  - Background is navy; the Security Edition gets the same red swap as its wallpaper.
  - It shows a password prompt with `*` bullets (for encrypted disks) and status messages.
- `docs/branding.md` and `branding/triad/README.md` updated.
- GRUB boot menu deliberately untouched: it is plain white on black at the user's request (2026-11-16).

**Verified on the builder** (started for this, stopped afterwards)
- ISO config: `boot.plymouth` is enabled with theme `tanix`.
- ISO initrd builds. NixOS rewrote the theme's paths to its initrd store path, and `script.so` plus the `label-*` text plugins are included.
- Wallpapers (dark, light, security) and the icon render correctly with resvg, the build's renderer.
- `./scripts/check-desktops.sh`: all 7 choices evaluate.

**Not verified**
- The splash on screen: no ISO was built or booted. The Plymouth script was not run, so a script-language mistake would only show at boot. Plymouth then falls back to text.
- The password prompt. The Security Edition's red splash (not built, only evaluated).
- Installed systems don't enable Plymouth (`main.py` has no Plymouth setting), so the splash appears on the ISO only.
- `docs/screenshots/` still show the old cube.

**Status:** not committed.

**Next:** build the ISO and boot it in Fusion to see the splash, wallpaper and installer. Decide whether installed desktop editions should enable Plymouth (`boot.plymouth.enable` plus quiet boot). Then retake the screenshots and commit.

## 2026-11-20: boot test of the triad branding, Tanix Minimal Skue icon theme

**Requests:** "Yes, boot it" (build the ISO and see the splash in Fusion). Mid-task: "Also use skue icon theme too", then "i mean skue icon is available in Downloads folder".

**Done**
- **Icon theme:** installed the user's own theme from `~/Downloads/tanix-minimal-skue.tar.gz` as `modules/tanix/assets/icons/tanix-minimal-skue/` ("Tanix Minimal Skue").
  - It has 16 icons under 31 names. Compared with the other themes it adds Ark, Elisa, KDE Connect, System Monitor and `start-here` (the launcher button).
  - Audited before use: paths stay inside its folder, symlinks are internal, and the SVGs have no scripts, external links, filters or masks.
  - Added `"tanix-minimal-skue"` to `tanix.desktop.iconTheme` (`plasma.nix`). The default stays `tanix-minimal-3d`; the user did not say to change it. `docs/branding.md` updated.
  - I had started drawing my own skeuo theme before the user's clarification; that draft was deleted.
- Restarted the ISO build so it included the theme, then built it, about 3.0 GB.
- Booted the ISO in Fusion (fresh `tanix-test` VM) with a screenshot about every second.
- Screenshots saved to `docs/screenshots/`: `triad-boot-splash.png`, `triad-installer-welcome.png`, `skue-icons-live.png`.

**Seen on screen**
- **Boot splash:** Plymouth theme `tanix` shows the triad on navy, centred, with one frame caught mid-turn and the blend working. It is visible for about 2 s, because the live ISO boots fast.
- **Live session:** the triad wallpaper, and the installer sidebar logo and welcome tile in the triad.
- **Skue theme:** switching the live session to it (`plasma-changeicons tanix-minimal-skue` via KRunner) changed the dock and the launcher button to Skue icons.

**Noticed, not changed**
- Between Plymouth and the desktop, Plasma's own loading screen (KSplash) is the stock black one. Not branded yet.
- The live session's first frames show Plasma's stock wallpaper until the Tanix setup script runs (unchanged behaviour).

**Not verified:** the password prompt, the Security Edition's red splash, an install (installed systems still don't enable Plymouth), and the Skue icons at real dock sizes beyond this screenshot.

**Status:** VM stopped; builder stopped. Not committed.

**Next:** decide whether Skue becomes the default and whether to brand KSplash; then commit.

## 2026-11-20: Skue is the default icon theme

**Request:** "Yes, make default" (Tanix Minimal Skue as the default icon theme).

**Done**
- `modules/tanix/plasma.nix`: `tanix.desktop.iconTheme` now defaults to `"tanix-minimal-skue"`; the header comment and option description list Skue first. Minimal 3D and Minimal stay installed and selectable.
- `docs/branding.md` and `docs/features.md` updated to match.

**Verified:** on the builder (started for this and stopped afterwards), the ISO config evaluates to `tanix-minimal-skue`, and `check-desktops.sh plasma6 security` both evaluate.

**Not verified:** no ISO was rebuilt. The live-session test on 2026-11-20 already showed the Skue icons working after a manual switch. The first-login autostart that applies the default (`plasma-changeicons`) is unchanged code, so the new default should apply the same way, but that hasn't been seen on screen. Existing users keep whatever theme they already have.

**Status:** not committed.

## 2026-11-20: ISO rebuilt with the Skue default

**Request:** "can we test it" (the Skue default), then "thats it for now".

**Done:** `./scripts/build-iso.sh` rebuilt `~/Workspace/FusionVMs/tanix/tanix-26.05.20261113.f1e5c35-aarch64-linux.iso` (3.0 GB, 00:17) with `iconTheme` defaulting to `tanix-minimal-skue`. Booted it in a fresh Fusion `tanix-test` VM.

**Not verified:** the user ended the session before the live desktop was screenshotted, so the Skue default has still not been seen on screen. When stopped, the VM was already powered off.

**Status:** VM off (folder `~/Workspace/FusionVMs/tanix/vm` kept), builder stopped. Nothing committed: triad branding, Plymouth theme, Skue theme and default, screenshots all pending a commit.

**Next:** boot the ISO and confirm Skue icons appear without a manual switch; brand KSplash; decide on Plymouth for installed systems; commit.

## 2026-11-20: disk cleanup

**Request:** "Yes, clean up" (after the user asked what this work takes on disk).

**Done**
- Builder: `nix-collect-garbage -d` (root and user) freed 23.4 GB; store disk 35 GB -> 11 GB used. Builder stopped. The next build re-downloads its tools.
- Deleted test VM folder `~/Workspace/FusionVMs/tanix/vm` (`rm -rf`, not `vmrun deleteVM`) and its Fusion `vmInventory` entry (backup in the session scratchpad).

**Kept:** both ISOs in `~/Workspace/FusionVMs/tanix` (desktop 3.0 GB with the Skue default, server 528 MB), `FusionVMs/Templates`, the `clab` machine.

**Note:** OrbStack still listed `tanix-builder` at 28.1 GB right after; it returns freed space to macOS gradually.

## 2026-11-22: Skue icons for the remaining apps

**Request:** "Create more app icons that would be helpfull to replace default apps on live and first install".

**Done**
- Listed every launcher entry on the ISO (evaluated `environment.systemPackages` on the builder, fetched the packages, read their `.desktop` files). 14 visible apps still used Breeze icons.
- `branding/skue-extras/gen_skue_extras.py` draws 14 new icons in the Skue recipe (the theme's own tray, well and gloss gradients, Qt SVG Tiny only) and writes them plus 25 alias symlinks into `modules/tanix/assets/icons/tanix-minimal-skue/scalable/apps/`. Never replaces the theme's original files.
  - `calamares` (Install System: arrow onto a drive with the triad label; alias `system-installer`), `gparted` (partitioned platter), `partitionmanager` (drive with a resizable partition bar), `filelight` (sunburst), `hwinfo` (Info Center: chip with an "i"), `help-browser` (lifebuoy), `kmenuedit` (menu card and pencil), `kwalletmanager` (leather wallet with cards), `nix-snowflake` (the "NixOS Manual" entry: a Tanix-blue book with the triad), `preferences-desktop-emoticons` (smiley), `org.kde.qrca` (QR code with scan line), `tools-report-bug` (ladybird, crash viewer), `htop` (+ `btop`: terminal with bars), `text-editor-code` (+ `helix`, `gvim`, `vim`: dark editor window). `xterm-color_48x48` links to the terminal icon.
- Checked renders at 64/48/32/22/16 px with resvg. No broken symlinks.
- Design canvas: new board "Skue: more apps" (`TanixSkueExtras.dc.html`).
- `docs/branding.md` updated.

**Note:** `nix-snowflake` is the NixOS logo's icon name. In Tanix only the manual's launcher uses it (os-release LOGO is `tanix`), so it is drawn as a manual. Only the Skue theme has these; Minimal 3D and Minimal still fall back to Breeze for them.

**Not verified:** not seen in Plasma (no ISO rebuilt); Qt's renderer is assumed to match resvg as with the theme's other icons. Builder stopped. Nothing committed.

## 2026-11-22: more Skue app icons and menu bar icons

**Request:** "Create and add more, also add for menu bar icons too".

**Done**
- `branding/skue-extras/gen_skue_more.py`: 19 more app icons, generic objects (no app logos copied) for apps people commonly add: `internet-mail`, `office-calendar`, `multimedia-video-player`, `libreoffice-writer` (also the LibreOffice start centre and OnlyOffice), `libreoffice-calc`, `libreoffice-impress`, `applications-graphics` (Krita, GIMP, KolourPaint), `inkscape`, `internet-chat` (NeoChat, Telegram, Signal, Discord, Element…), `applications-games` (Steam, Lutris, Heroic…), `kdenlive`, `com.obsproject.Studio` (+ Kamoso), `ktorrent` (+ qBittorrent, Transmission), `keepassxc` (+ Bitwarden), `kclock`, `kweather`, `skanpage`, `krdc` (+ Remmina, RustDesk), `virt-manager` (+ Boxes, VirtualBox). Plus about 130 aliases pointing popular app ids (Chrome, Brave, VS Code, Zed, Spotify, Alacritty, kitty, Nautilus, Evince…) at the matching existing Skue icon. Never replaces a real file.
- `branding/skue-extras/gen_skue_status.py`: 74 menu bar status icons in a new `scalable/status` folder (Size 22, Context Status), with -symbolic aliases (246 files and links). Names taken from the Plasma 6.6.6 sources (plasma-pa `AudioIcon::forVolume`, plasma-nm `connectionicon.cpp` + `"-symbolic"` in the panel, bluedevil, notifications and clipboard applets, powerdevil `BatteryIcon.qml` levels 000–100 with `-charging`, speedometer/power profiles, night light `redshift-status-*`, discover `update-*`, media controller). Monochrome via KDE's colour-scheme stylesheet, with a soft shadow and top gloss.
- `index.theme`: `Directories=scalable/apps,scalable/status`, new `[scalable/status]` section, and `FollowsColorScheme=true` (was false; needed so the tray icons take the panel's colour; the full-colour app icons have no stylesheet, so they are unaffected).
- `gen_skue_extras.py` made importable (writing moved under `__main__`).
- Rendered and checked: app icons at full size; status icons on a light bar and on Tanix navy. No broken links. Canvas board "Skue: more apps" extended. `docs/branding.md` updated.

**Not verified:** nothing seen in Plasma (ISO not rebuilt). In particular whether the tray picks the Skue status icons over Breeze's (should, since the current theme is searched before inherited ones) and how the shadow/gloss read at 22 px on the real panel. Not drawn: battery `-profile-*` variants, `-locked` Wi-Fi (aliased to unlocked), input-device batteries. Builder stopped. Nothing committed.

## 2026-11-22: Tanix Glass icon theme

- User asked for icons in the style of a glassy UI shot (pale frosted discs, coloured rim, thin line glyph) for every required or suitable icon, at the same quality.
- New theme `modules/tanix/assets/icons/tanix-glass/` ("Tanix Glass"), drawn entirely by `branding/glass-icons/gen_glass.py` (args: Skue theme folder, Glass theme folder).
  - 49 app icons, the same set as Skue's real files: a tinted disc (10 tints) in a white bevel and groove, a rim gradient that is tinted at the sides and white at the top and bottom, a sheen, a soft shadow, and an original thin line glyph (scaled 0.84, white emboss underneath). The launcher uses the Tanix triad recoloured deep blue so it shows on a pale disc.
  - All 346 Skue alias links mirrored; the script fails if Skue gains a real icon Glass does not draw.
  - 74 tray icons: `gen_skue_status.py` now has a glass style (`TANIX_TRAY_STYLE=glass`): frosted fill with a rim and sheen for objects, no drop shadow on lines, accents and battery levels solid. The Skue output is byte-identical (checked with diff).
- `plasma.nix`: `tanix-glass` added to the `tanix.desktop.iconTheme` enum; default stays `tanix-minimal-skue`.
- `docs/branding.md` updated. Canvas board "Tanix Glass icons" added (artifact version 23).
- Previews are rendered with resvg only. Not yet seen in Plasma; ISO not rebuilt. Nothing committed.

## 2026-11-22: Tanix Glass is the default icon theme

- User chose Tanix Glass as the default. `plasma.nix`: `tanix.desktop.iconTheme` default is now `"tanix-glass"` (header comment and option description updated). Skue, Minimal 3D, Minimal and Breeze stay selectable.
- `docs/branding.md` and `docs/features.md` updated to name Glass as the default.
- Not built or booted: the ISO still carries the Skue default until the next build. Nothing committed.

## 2026-11-22: Export of all Claude Desktop work

- User asked for every asset and artifact made in Claude Desktop, in one zip on their Mac. Wrote `~/Downloads/claude-desktop-export-2026-11-22.zip` (186 MB, 4,701 files; `unzip -t` passes).
  - `artifacts/`: all 13 published artifacts, one folder each, named by title. The three canvases (Myde Vibe App Icons, LORVEN Brand Identity, Details mockups) include every board, `canvas.json`, and all uploaded assets (171 for Myde, 1 font for LORVEN, none for Details), with `/_blob/<id>` links rewritten to local `assets/` paths. Boards still need claude.ai's `support.js` for the canvas view.
  - `repos/`: working copies, including uncommitted work, of `my-vibe-apps-mono`, `ekagra` and `khoop`. Files ignored by .gitignore and `.git` history are left out; khoop's `references/` folder (third-party marketing images) is left out too.
  - `README.md` at the top of the zip lists every artifact with its link.
- This replaces the earlier `~/Downloads/tanix-design-export-2026-11-22.zip`, which only covered Tanix. That file was left in place.
- Built with `scratchpad/exporttools/assemble.py` (session scratchpad, not kept). Nothing committed.

## 2026-11-23: security audit of the Cloudflare R2 upload plan

- Asked for "the Cloudflare security audit" (via another session). Nothing live is on Cloudflare: `kanthi.in` is on GoDaddy DNS and GitHub Pages, and there's no Workers/Pages project, wrangler login or connector. The parent session chose an audit of this app's R2 ISO-upload plan, by reading the code only.
- Wrote `docs/security-audit-r2.md`: 8 findings ranked by severity, each with evidence and a fix.
  - Medium: actions pinned by tag, not SHA; R2 token scope unspecified in the docs; repo-level secrets usable from any branch (use a GitHub Environment limited to `v*` tags); `.sha256` sits next to the ISO, so it can't detect tampering (add attestation or a signature).
  - Low: no `permissions:` block; public `r2.dev` bucket; no `concurrency:` group.
  - Info: upload checksums turned off.
- No secrets were found in the files or the git history. No Cloudflare account was touched. `build-iso.yml` and `docs/building.md` are unchanged (the fixes are proposed, not applied). Nothing committed.

## 2026-11-29: KDEKute installation option (minimal KDE, Cutefish/macOS-style layout, Dark/Light global themes, Skue icons)

**Request:** add an additional installation option called KDEKute in both Tanix and Tanux, based on the Cutefish-style desktop design language (similar to macOS), with both dark and light versions and `skue*` icons already active, built strictly from default minimal KDE without external extensions or plugins; keep existing `Desktop: KDE Plasma` unchanged; one `Desktop: KDEKute` installer choice (Dark default, Light Global Theme + wallpaper ready in System Settings); left window buttons (`XIA`).

**Done**
- **Skue places icons (`branding/skue-extras/gen_skue_places.py`):** added `user-trash.svg` and `user-trash-full.svg` (plus aliases) under `modules/tanix/assets/icons/tanix-minimal-skue/scalable/places/` and registered `scalable/places` in `index.theme`. Rendered both at 128 px with `resvg` and visually checked.
- **`modules/tanix/assets/kdekute-layout.js`:** stock Plasma 6 scripting layout with a slim 26 px top bar (`org.kde.plasma.kicker` with `tanix` icon, `org.kde.plasma.appmenu`, `panelspacer`, `systemtray`, single-line `org.kde.plasma.digitalclock` with `showDate=true`, `dateDisplayFormat=BesideTime`) and a centered floating pill bottom dock (`org.kde.plasma.kickerdash` with `start-here`, `org.kde.plasma.icontasks` pinned to Dolphin/Konsole/Firefox/System Settings/Kate/KCalc, `marginsseparator`, `org.kde.plasma.trash`).
- **`modules/tanix/kdekute.nix`:** new option `tanix.kdekute.enable` (imported in `default.nix`). Excludes non-essential Plasma apps (matching `security.nix`: no Elisa, Gwenview, Okular, KHelpCenter, KRdp, Baloo, Orca, KDE PIM, or Flatpak/extras), adds `kcalc`, defaults `tanix.desktop.iconTheme = "tanix-minimal-skue"`, sets `variant_id = "kdekute"`, and builds two Plasma Look-and-Feel packages (`org.tanix.kdekute.dark` and `org.tanix.kdekute.light`) with `contents/defaults` (`ColorScheme=BreezeDark`/`BreezeLight`, `Theme=tanix-minimal-skue`, `Wallpaper Image=Tanix-dark`/`Tanix-light`, `ButtonsOnLeft=XIA`), `contents/layouts/org.kde.plasma.desktop-layout.js`, and `resvg`-rendered `contents/previews/preview.png`.
- **`modules/tanix/default.nix` & `plasma.nix`:** when `tanix.kdekute.enable` is true, `/etc/xdg/kdeglobals` sets `ColorScheme=BreezeDark` and `LookAndFeelPackage=org.tanix.kdekute.dark`, and first-login autostart applies `org.tanix.kdekute.dark --resetLayout`, wallpaper, `tanix-minimal-skue` icons, and `kdekute-layout.js`. Existing `Desktop: KDE Plasma` layout and defaults remain untouched.
- **Installer (`installer/`):** added `kdekute` ("Desktop: KDEKute") to `config/packagechooser.conf`, added the `kdekute` preview tile in `installer/default.nix`, and regenerated `installer/patches/tanix-installer.patch` cleanly against upstream `main.py` (`cfgkdekute`, `elif` branch, and `kate` in `("plasma6", "security", "kdekute")`).
- **Docs:** updated `README.md`, `docs/installer.md`, and `docs/features.md`.

**Verified (evaluation and derivation builds on `tanix-builder`, no ISO rebuilt or VM booted)**
- `./scripts/check-desktops.sh`: all 8 choices (`plasma6`, `kdekute`, `hyprland`, `server`, `server-web`, `server-containers`, `server-database`, `security`) evaluate cleanly.
- Evaluated NixOS `tanix.kdekute.enable = true` config (`variant=kdekute`, `iconTheme=tanix-minimal-skue`, `extras=false`, `kdeglobals`, `kwinrc`, `baloofilerc`) and built `tanix-kdekute-themes` (`org.tanix.kdekute.dark` and `.light`); visually inspected both preview PNGs and both rendered trash SVGs.
- **Not verified at runtime:** ISO rebuild and VM boot/install test of `Desktop: KDEKute` (actual live Plasma 6 behavior of `kickerdash`, `appmenu`, `icontasks`, `trash`, and switching to `KDEKute Light` in System Settings). Nothing committed.

## 2026-11-29: Live CD ISO built & KDEKute end-to-end install tested in VMware Fusion

**Request:** "Test installation of live cd of Tanix in vmaware fusion".

**Done & Verified (VMware Fusion, arm64)**
- Rebuilt `~/Workspace/FusionVMs/tanix/tanix-26.05.20261113.f1e5c35-aarch64-linux.iso` (3.0 GB).
- Booted the live ISO (`./scripts/fusion-vm.sh`): live KDE session (Tanix Glass icons, unchanged `Desktop: KDE Plasma` layout) and Tanix Calamares installer opened cleanly.
- Selected `Desktop: KDEKute` on the System page (tile + description verified), erased the 30 GB NVMe disk, created test user `tanixt` / `TanixTest123`, and completed the full install (`All done.` in ~4 minutes).
- Booted the installed disk (`./scripts/fusion-vm.sh disk`): SDDM showed the Tanix dark wallpaper and `Tanix Test`; logged into Plasma (Wayland).
- Verified on the installed desktop:
  - `/etc/os-release`: `NAME=Tanix`, `VARIANT=KDEKute`, `VARIANT_ID=kdekute`.
  - `plasma-apply-lookandfeel --list`: includes `org.tanix.kdekute.dark` and `org.tanix.kdekute.light`.
  - Dark mode (`org.tanix.kdekute.dark`): slim 26 px top bar with Tanix Triad menu icon, active Global Menu (`File Edit View Bookmarks Plugins Settings Help Search`), monochrome tray icons; floating bottom pill dock with Skue `start-here` Launchpad, Dolphin, Konsole, Firefox, System Settings, Kate, KCalc, and Skue `user-trash`; left window buttons (`XIA`); Konsole opens cleanly without zsh wizard.
  - Light mode (`plasma-apply-lookandfeel -a org.tanix.kdekute.light --resetLayout`): switched cleanly to `Tanix-light` wallpaper, light translucent top bar (with dark monochrome tray icons), light floating dock with Skue icons preserved, and light window titlebar with left buttons.
- **Clock fix spotted during testing:** on first login, running `evaluateScript` after `plasma-apply-lookandfeel --resetLayout` caused the digital clock to stack date below time (`8:08 PM / 29/11/26`), whereas `plasma-apply-lookandfeel --resetLayout` alone rendered it cleanly on one line (`29/11/26  8:14 PM`) in both Light and Dark tests. Removed the redundant second `evaluateScript` call from `modules/tanix/default.nix` (and mirrored the same cleanup in `apps/tanux/rpm/tanux-desktop-kdekute.spec`). Re-ran `./scripts/check-desktops.sh` after the edit.

**Status:** Fusion test VM stopped (`~/Workspace/FusionVMs/tanix/vm` kept with installed KDEKute disk). Builders stopped. Not rebuilt after the 1-line `default.nix` clock-startup cleanup. Nothing committed.

## 2026-11-30: live ISO defaults to Skue icons and trimmed KDE Plasma

**Request:** "Update the Tanix live ISO with tanix-skeu* icon set as default , see what else can be trimmed with the KDE to make it more efficient and bare minimum"

**Done (`modules/iso.nix`)**
- Set `tanix.desktop.iconTheme = "tanix-minimal-skue";` for the live ISO session.
- Trimmed KDE Plasma on the live ISO to a bare minimum (keeping Konsole, Dolphin, Kate, Calamares, GParted and the browser):
  - `tanix.desktop.extras.enable = false;` (drops `kcalc`, `filelight`, `partition-manager`, and `flatpak`/Discover).
  - `environment.plasma6.excludePackages`: excludes `ark`, `dolphin-plugins`, `elisa`, `ffmpegthumbs`, `gwenview`, `khelpcenter`, `krdp`, `okular`, `plasma-browser-integration`, `plasma-keyboard`, `plasma-workspace-wallpapers`, `qtvirtualkeyboard`, `spectacle`.
  - Disabled `services.orca`, `programs.kde-pim`, `services.printing`, and Baloo file indexing (`xdg/baloofilerc`).

**Verified:** `nixosConfigurations.iso-aarch64` evaluated and rebuilt via `./scripts/build-iso.sh` -> `~/Workspace/FusionVMs/tanix/tanix-26.05.20261113.f1e5c35-aarch64-linux.iso` (3.0 GB; squashfs 2,948.85 MiB).

**Next:** Boot in Fusion (`./scripts/fusion-vm.sh`) to verify the Skue icons and trimmed KDE live session.

## 2026-11-30: COSMIC Desktop added to installer, Skue icons default globally

**Request:** "Also add Cosmic Desktop to the iso, make tanix-skue icon thme default"

**Done**
- `modules/tanix/plasma.nix`: changed `tanix.desktop.iconTheme` default from `"tanix-glass"` to `"tanix-minimal-skue"` (applies to Plasma and COSMIC).
- `modules/tanix/cosmic.nix` (new, imported in `modules/tanix/default.nix`): when `services.desktopManager.cosmic.enable` is true, installs `tanix-icon-themes`, runs a once-per-user `tanix-cosmic-setup` user service to set `com.system76.CosmicTk/v1/icon_theme` and GTK 3/4 `gtk-icon-theme-name` to `tanix.desktop.iconTheme` (`tanix-minimal-skue`), and enables Flatpak if `tanix.desktop.extras.flatpak` is on.
- Installer (`installer/config/packagechooser.conf`, `installer/default.nix`, `installer/patches/tanix-installer.patch`): added `cosmic` ("Desktop: COSMIC") with its preview tile and `cfgcosmic` (`services.displayManager.cosmic-greeter.enable = true; services.desktopManager.cosmic.enable = true;`).

**Verified:** `./scripts/check-desktops.sh cosmic` built `calamares-nixos-extensions` cleanly and evaluated `cosmic` (`ok`). ISO not yet rebuilt with COSMIC.

**Next:** Run `./scripts/build-iso.sh` to bake COSMIC into the live ISO.

## 2026-11-30: expanded Tanix Minimal Skue icon set (folders, COSMIC, dev/security apps)

**Request:** "can you build more icons into skue* theme with similar design language ?"

**Done**
- Added `branding/skue-extras/gen_skue_folders_and_apps.py` reusing `tray`, `doc`, `lin`, `shadow` from `gen_skue_extras.py` (Qt SVG Tiny compatible, no filters/masks).
- Generated **15 place/drive icons** (+13 symlinks) in `modules/tanix/assets/icons/tanix-minimal-skue/scalable/places/`: `folder`, `user-home`, `user-desktop`, `folder-documents`, `folder-downloads`, `folder-music`, `folder-pictures`, `folder-videos`, `folder-development`, `folder-publicshare`, `folder-templates`, `folder-cloud`, `network-server`, `drive-harddisk`, `drive-removable-media-usb`.
- Generated **36 new app icons** (+45 symlinks) in `modules/tanix/assets/icons/tanix-minimal-skue/scalable/apps/`: COSMIC (`CosmicWorkspaces`, `CosmicAppLibrary` + symlinks for `CosmicFiles`, `CosmicTerm`, `CosmicEdit`, `CosmicSettings`, `CosmicStore`, `CosmicPlayer`, `CosmicScreenshot`, `CosmicLauncher`), browsers/comms (`firefox`, `thunderbird`, `discord`, `slack`, `telegram`, `signal-desktop`), media/creative (`spotify`, `vlc`, `gimp`, `krita`, `audacity`, `blender`), dev/terminals (`docker`, `git`, `neovim`, `zed`, `alacritty`, `ghostty`), office/notes (`obsidian`, `libreoffice-base`, `libreoffice-draw`, `libreoffice-math`), sync/VPN/security (`bitwarden`, `syncthing`, `nextcloud`, `tailscale`, `wireshark`, `burpsuite`, `ghidra`), and AI tools (`claude`, `chatgpt`, `gemini`, `ollama`).

**Verified:** XML-parsed all SVGs and checked all symlinks under `scalable/places/` and `scalable/apps/` -> `OK`.

**Next:** Run `./scripts/build-iso.sh` to bake COSMIC + the expanded Skue icon set into the live ISO.

## 2026-11-30: ISO built, COSMIC removed, and KDE Plasma install tested in VMware Fusion

**Requests:** "Build the iso and test it in vmware fusion", then (during COSMIC install testing) "remove Cosmic desktop , just stick to KDE Plasma for me".

**Done**
- Built the initial ISO with `./scripts/build-iso.sh` (`~/Workspace/FusionVMs/tanix/tanix-26.05.20261113.f1e5c35-aarch64-linux.iso`, 3.0 GB), booted it in VMware Fusion, confirmed the trimmed live KDE session with Skue icons active, and started a COSMIC install test.
- On the follow-up request to remove COSMIC and stick to KDE Plasma:
  - Deleted `modules/tanix/cosmic.nix` and removed `./cosmic.nix` from `modules/tanix/default.nix`.
  - Updated `modules/tanix/plasma.nix` `tanix.desktop.iconTheme` description to reference KDE Plasma only (keeping `"tanix-minimal-skue"` as default).
  - Removed `cosmic` from `installer/config/packagechooser.conf` and `tiles` in `installer/default.nix`, and reverted `installer/patches/tanix-installer.patch` to `HEAD` (removing `cfgcosmic` and its `elif` branch).
  - Kept the expanded Skue icon files/symlinks (including unused COSMIC app icon entries) and the trimmed live KDE Plasma configuration (`modules/iso.nix`).

**Verified**
- `./scripts/check-desktops.sh`: all 8 remaining choices (`plasma6`, `kdekute`, `hyprland`, `server`, `server-web`, `server-containers`, `server-database`, `security`) evaluate cleanly (`ok`).
- Rebuilt the ISO via `./scripts/build-iso.sh` -> `~/Workspace/FusionVMs/tanix/tanix-26.05.20261113.f1e5c35-aarch64-linux.iso` (3.0 GB).
- Booted the rebuilt ISO in a fresh Fusion VM (`./scripts/fusion-vm.sh`):
  - Verified the trimmed live KDE Plasma desktop boots with `tanix-minimal-skue` icons active across desktop, top launcher/tray, and dock.
  - Verified the installer System page lists the 8 choices (`Desktop: KDE Plasma` default; COSMIC absent).
  - Completed a full **Desktop: KDE Plasma** install on the 30 GB NVMe disk (test user `tanixt` / `TanixTest123`, Erase disk -> `All done.`).
  - Booted the installed disk (`./scripts/fusion-vm.sh disk`): verified SDDM login screen (blurred Tanix dark wallpaper, `Tanix Test`, Plasma Wayland) and logged into the installed Plasma desktop.
  - Confirmed in Konsole and visually: `/etc/os-release` (`NAME=Tanix`, `ID=tanix`, `PRETTY_NAME="Tanix 26.05 (Yarara)"`), `~/.config/kdeglobals` (`Theme=tanix-minimal-skue`), `/etc/nixos/configuration.nix` (`./tanix`, `services.desktopManager.plasma6.enable = true;`, `tanix.autoUpgrade.enable = false;`), top bar with active global menu + Skue tray icons, centered floating bottom dock with Skue icons, left window buttons, and zsh with starship prompt (no zsh wizard).

**Status:** Fusion test VM stopped (`~/Workspace/FusionVMs/tanix/vm` kept with installed KDE Plasma disk) and `tanix-builder` stopped. Nothing committed.

**Next steps**
1. Optional: test `Desktop: Hyprland` and `Security Edition` installs in Fusion, and capture a Tanix KDE layout screenshot for the installer's KDE Plasma tile.
2. Commit pending changes (or extract `apps/tanix` when ready).

## 2026-12-01: Updated repo to NixOS 26.11 ("Zokor")

**Request:** "Update the repo to latest NixOS version release this week" (NixOS 26.11 "Zokor", released 2026-11-28).

**Done**
- Updated `flake.nix` (`inputs.nixpkgs.url = "github:NixOS/nixpkgs/nixos-26.11"`; switched `formatter` from `nixfmt-rfc-style` to `nixfmt` to clear the 26.11 deprecation warning) and regenerated `flake.lock` via `nix flake update --flake path:.` -> `rev: 8ffbc60b79e394393670d18a3c9a6b3d72aac6eb` (`26.11.20261130.8ffbc60`, 2026-11-30).
- Updated `installer/default.nix` for `calamares-nixos-extensions-0.3.23`, which renamed `branding/nixos/nix-snowflake.svg` to `branding/nixos/nixos-logomark-default-flat-none.svg` (`tanix-installer.patch` applies cleanly unchanged).
- Updated `modules/iso.nix` to override `systemd.tmpfiles.settings."10-installer-desktop"` (with `lib.mkForce`) instead of the removed `system.activationScripts.installerDesktop`, keeping `/home/tanix/Desktop/{gparted,calamares}.desktop` aligned with upstream 26.11 `installation-cd-graphical-calamares-plasma6.nix` (where `users.users.nixos` is disabled).
- Updated `26.05` -> `26.11` in `scripts/check_desktops.py`, `build/server-eval.nix`, `README.md`, and `docs/product.md`. Preserved all uncommitted in-progress `b2f` / glass dock work in the working tree.

**Verified**
- `./scripts/check-desktops.sh`: built `calamares-nixos-extensions-0.3.23` cleanly and passed (`ok`) for all 8 choices (`plasma6`, `kdekute`, `hyprland`, `server`, `server-web`, `server-containers`, `server-database`, `security`) on `26.11.20261130.8ffbc60`.
- Evaluated all 4 `nixosConfigurations` (`iso-aarch64`, `iso-x86_64`, `server-iso-aarch64`, `server-iso-x86_64`): version `26.11.20261130.8ffbc60`, `warnings = []`, valid `.iso.drv` paths.
- Evaluated `formatter.aarch64-linux` / `formatter.x86_64-linux` (`nixfmt-1.5.0`) and `build/server-eval.nix` without errors or warnings; confirmed no stale `26.05` references outside `AGENT_WORKLOG.md`.

**Status & Next steps**
- Evaluates cleanly across all configurations; ISO build (`./scripts/build-iso.sh`) and VMware Fusion boot test on 26.11 have not yet been run. Uncommitted B2F icon theme and `b2f-glass` dock work remains in progress.

## 2026-12-01: Added cool/fast dev ISO build defaults (`iso-dev`, 2 cores, 4-vCPU builder cap)

**Request:** Make local ISO builds cooler and easier on the Apple Silicon Mac until testing and feature freeze, and answer whether Ubuntu can build NixOS ISOs.

**Done**
- Added `iso-dev` and `iso-server-dev` packages to `flake.nix` using `extendModules` with `isoImage.squashfsCompression = lib.mkForce "zstd -Xcompression-level 3"`, keeping `iso` (`zstd -Xcompression-level 19`) and `iso-server` (`xz -Xdict-size 100%`) unchanged for release/CI builds.
- Updated `scripts/build-iso.sh` to default to dev/cool mode (`iso-dev` / `iso-server-dev`), `CORES="${TANIX_BUILD_CORES:-2}"`, and `nice -n 10`, with `--release` (or `TANIX_RELEASE=1`) selecting full compression and a warning if a Fusion VM (`vmware-vmx`) is running.
- Lowered `scripts/check-desktops.sh` default `TANIX_BUILD_CORES` from `4` to `2` with `nice -n 10`.
- Updated `scripts/setup-builder.sh` to cap OrbStack builder vCPUs (`TANIX_BUILDER_CPUS:-4`) via `orb config set machine.<name>.cpu`, and applied `machine.tanix-builder.cpu = 4` immediately.
- Updated `docs/building.md` to document dev vs `--release` modes and core/thermal settings.

**Verified**
- `bash -n scripts/build-iso.sh scripts/check-desktops.sh scripts/setup-builder.sh`: passed.
- `orb config get machine.tanix-builder.cpu` -> `4`; `orb -m tanix-builder nproc` -> `4`.
- Evaluated `packages.aarch64-linux.{iso,iso-dev,iso-server,iso-server-dev}` and `packages.x86_64-linux.{iso-dev,iso-server-dev}`, confirming `-comp zstd -Xcompression-level 3` inside the `iso-dev` squashfs derivation and unchanged release compression on `iso` / `iso-server`.

## 2026-12-01: Fixed `b2f-glass` dock & launchers, built NixOS 26.11 ISO, verified live session, and stopped VM/builder

**Requests:** "Build the latest ISO and test it for me in vmware fusion", then "kill build server and vm for now".

**Done**
- Fixed `branding/b2f/build_dock_theme.py` and regenerated `modules/tanix/assets/plasma/desktoptheme/b2f-glass/` (`widgets/panel-background.svg`, `translucent/widgets/panel-background.svg`, `widgets/tasks.svg`, `plasmarc`):
  - Replaced SVG arc corners with symmetric cubic Beziers (`R=24` pill capsule, `M=14` shadow margin, 1px-inset `R=23` blur mask) and annular `radialGradient` corner shadows to eliminate the bottom-right unblurred triangle and corner shadow seams.
  - Tuned `[ContrastEffect]` (`contrast=0.10`, `intensity=1.02`, `saturation=1.40`), unified crystal glass fill (`#eef7ff` at `0.09`), and softened `focus`/`hover` icon halos in `tasks.svg`.
- Updated `modules/tanix/default.nix` (`plasmaLayoutScript`): set `dock.height = 64` and passed `launchers` as a JS array instead of `.join(",")` so Plasma 6's `KConfigSkeletonItem` (`ItemStringList`) resolves all 5 pinned launchers instead of showing a single green `?` icon.
- Built the NixOS 26.11 dev ISO via `./scripts/build-iso.sh` -> `~/Workspace/FusionVMs/tanix/tanix-26.11.20261130.8ffbc60-aarch64-linux.iso` (`3.4 GB`, `iso-dev`, `zstd-3` on 2 cores with `nice -n 10`).

**Verified**
- Booted `tanix-26.11.20261130.8ffbc60-aarch64-linux.iso` in VMware Fusion (`./scripts/fusion-vm.sh`) and visually confirmed in the live KDE Plasma 6.8 session (`30-2611-live.png`):
  - Auto-login as `tanix`, `GParted` and `Install System` desktop shortcuts present (`systemd.tmpfiles.settings."10-installer-desktop"`), Calamares installer open.
  - Clean `b2f-glass` floating capsule dock with smooth rounded corners on all 4 sides, crisp Liquid Glass translucency, all 5 pinned B2F launchers (`Dolphin`, `Konsole`, `Firefox`, `Kate`, `System Settings`), `Calamares`, `Downloads`, frosted glass `Trash`, and B2F top bar/tray icons.
- Stopped both the Fusion VM (`./scripts/fusion-vm.sh stop` -> `VM stopped`; `~/Workspace/FusionVMs/tanix/vm` and ISO kept) and `tanix-builder` (`orb stop tanix-builder` -> `stopped`).

**Status & Next steps**
- Stopped before completing the full Calamares disk install test per user request. Resume by running `./scripts/fusion-vm.sh` (or installing KDE Plasma from the live ISO) when ready to test an installed 26.11 system.

## 2026-12-01: Borderless Tanix logo & native Tanix Triad Plasma splash (no KDE splash/logo)

**Request:** Explain how to integrate custom icon themes and other custom assets into the ISO, replace KDE boot/login splash with Tanix branding, remove the square border from the Tanix logo, and use the borderless Tanix logo instead of KDE's logo.

**Done**
- **Borderless Tanix logo (`branding/triad/src/tanix_assets.py` -> `modules/tanix/assets/tanix-logo.svg`):** Replaced the rounded-square tile wrapper with a borderless 1024x1024 transparent 3D isometric Tanix Triad (`"blue"` colourway + subtle drop shadow). Used automatically by `tanix` OS logo (`hicolor` 16..256 + SVG), Calamares (`tanix-logo.png`), and Kickoff.
- **B2F launcher & distro icons (`branding/b2f/apps_flagship.py`, `branding/b2f/build_b2f.py` -> `modules/tanix/assets/icons/b2f/`):** Replaced `start-here-kde-plasma` with the borderless 3D isometric Tanix Triad (149 apps, +443 aliases, including `tanix`, `distributor-logo`, `distributor-logo-nixos`, `start-here*`).
- **Default Plymouth & Kickoff (`modules/tanix/default.nix`):**
  - Expanded `logoIcon` sizes to `16 22 32 48 64 128 256` + `scalable`.
  - Configured top-bar `org.kde.plasma.kickoff` icon to `"tanix"` in `plasmaLayoutScript`.
  - Enabled `boot.plymouth.enable = lib.mkDefault true;` cleanly (`quiet`, `splash`, `udev.log_level=3`) on desktop profiles (omitted `boot.initrd.verbose`, which was removed in NixOS 26.11).
- **Tanix Plasma login splash (`modules/tanix/plasma.nix`, `modules/tanix/kdekute.nix`):**
  - Added `tanixSplash` (`org.tanix.splash`) using the turning Triad (`triad-a.png` / `triad-b.png`) + progress bar and `tanix.desktop.splash` option (`"tanix"` default, or `"none"`).
  - Set `/etc/xdg/ksplashrc` (`Engine=KSplashQML`, `Theme=org.tanix.splash`) and `/etc/xdg/plasma-workspace/env/10-tanix-ksplash.sh` to seed `~/.config/ksplashrc` on first login before `startplasma` runs `setupKSplash()`, preventing KDE Breeze's splash from flashing.
  - Updated KDEKute's `[KSplash]` default in `modules/tanix/kdekute.nix` from `org.kde.Breeze` to `org.tanix.splash`.
- **Docs (`docs/branding.md`):** Documented the borderless logo, `org.tanix.splash`, desktop Plymouth defaults, and how to integrate custom icon themes/assets into `modules/tanix/`.

**Verified**
- `python3 branding/triad/src/tanix_assets.py .`: regenerated borderless `modules/tanix/assets/tanix-logo.svg` (valid XML; `tanix-mark.svg`, wallpapers, and `plymouth/` untouched).
- `python3 branding/b2f/build_b2f.py`: `b2f built: 149 apps (+443 aliases), 24 places (+31 aliases), 84 status (+200 aliases)`, `XML errors: 0, Tiny violations: 0, Broken links: 0`.
- `./scripts/check-desktops.sh`: passed (`ok`) across all 8 installer choices on NixOS `26.11.20261130.8ffbc60`.
- Evaluated all 4 `nixosConfigurations` (`iso-aarch64`, `iso-x86_64`, `server-iso-aarch64`, `server-iso-x86_64`), checked `warnings == []`, `plymouthEnable == true`, `plymouthTheme == "tanix"`, `ksplashrc` = `Engine=KSplashQML` / `Theme=org.tanix.splash`, built `tanix-plasma-splash`, `tanix-logo-icon`, and `tanix-icon-themes` (`b2f` with `tanix`/`distributor-logo`/`start-here-kde-plasma`), and visually inspected the rendered PNGs in scratch.
- Stopped `tanix-builder` (`orb stop tanix-builder` -> `stopped`) so the Mac stays cool and idle.

**Status & Next steps**
- Ready to build and test the updated ISO (`./scripts/build-iso.sh` then `./scripts/fusion-vm.sh`) whenever requested; VM and builder remain stopped for now.

## 2026-12-01: Built ISO, booted VMware Fusion VM, and expanded B2F icons from reference

**Requests:**
1. "build the iso and run the vm for me"
2. Shared `media_1796141982054_fa7db484.jpg` ("Additional inspiration for icon theme") -> "create new icons or change existing icons based on earlier ref image given"

**Done**
- **Built ISO & started Fusion VM:**
  - Ran `./scripts/build-iso.sh` (`iso-dev`, `zstd-3`, 2 cores, `nice -n 10`) -> `/Users/king/Workspace/FusionVMs/tanix/tanix-26.11.20261130.8ffbc60-aarch64-linux.iso` (`3.4G`).
  - Stopped `tanix-builder` (`orb stop tanix-builder` -> `stopped`) and launched `./scripts/fusion-vm.sh`.
- **Verified live boot, splashes, borderless logo, and dock in Fusion VM:**
  - Verified Plymouth `tanix` turning Triad boot splash (`32-2611-boot-check.png`) and confirmed clean default reboot handoff to the live KDE Plasma session (`50-default-reboot.png`) after inspecting `display-manager.service`, `plymouth-start.service`, and `plymouth-quit.service`.
  - Verified `/etc/xdg/ksplashrc` and `~/.config/ksplashrc` (`Engine=KSplashQML`, `Theme=org.tanix.splash`) plus live `ksplashqml org.tanix.splash --test` (`43-ksplash-test.png`) showing the turning borderless Tanix Triad with progress bar (zero KDE splash/logo).
  - Visually verified the borderless Tanix Triad logo across Calamares Welcome, top-left Kickoff bar launcher, and dock alongside the `b2f-glass` Liquid Glass dock. Left the Fusion VM running for the user.
- **Upgraded & new B2F neo-skeuomorphic icons (`branding/b2f/apps_flagship.py`, `branding/b2f/apps_new.py`, `branding/b2f/build_b2f.py` -> `modules/tanix/assets/icons/b2f/`):**
  - Replaced initial circular/squircle shapes with true standalone 3D physical-object silhouettes matching existing B2F icons while drawing materials, lighting, and palettes from `media_1796141982054_fa7db484.jpg`:
  - **Upgraded 8 existing icons:** `kclock` (pearl-silver & periwinkle-indigo pocket stopwatch chronograph with suspension bow, crown, and pushers), `mpv` (three free-floating 3D translucent warm tangerine-to-obsidian shuttle prisms + `haruna`/`celluloid`/`smplayer` aliases), `easyeffects` (brushed-gunmetal & obsidian DSP equalizer rack on metal feet with luminous neon spectrum halo and equalizer columns), `anki` (fanned brushed-gold flashcards tucked into an angled obsidian pocket sleeve), `localsend` (grounded 3D parabolic transceiver dish + aqua wave arcs), `flameshot` (multi-layered flame inside gunmetal viewfinder brackets), `missioncenter` (slanted brushed-aluminum telemetry monitor with sapphire pulse grid), and `todoist` (angled terracotta leather clipboard with chrome clip and ivory checklist).
  - **Added 4 new canonical B2F icons + aliases:** `akregator` (standalone tilted ivory-ceramic & sapphire parabolic RSS dish on stepped chrome pedestal with orange broadcast waves), `kpatience` (free-standing fanned brushed antique-gold & obsidian playing cards), `foliate` (standalone sculpted silver-ivory veined botanical leaf with charcoal underside bevel), and `knotes` (3D isometric stacked terracotta sticky-note pad with lifted ivory sheet and brass tack).
  - Updated `build_b2f.py` to support B2F extra canonical icons cleanly while preserving `branding/icon-themes/catalog.py` parity for the 4 legacy themes.

**Verified**
- `python3 branding/b2f/build_b2f.py`: `b2f built: 153 apps (+463 aliases), 24 places (+31 aliases), 84 status (+200 aliases)`, `XML errors: 0, Tiny violations: 0, Broken links: 0`.
- Rendered all 12 standalone 3D icons via `resvg` into `scratch/verify-b2f-ref-icons-v3.png` and visually verified them cleanly; updated `flameshot` brackets to dark gunmetal for higher contrast.
- Rebuilt `/Users/king/Workspace/FusionVMs/tanix/tanix-26.11.20261130.8ffbc60-aarch64-linux.iso` (`3.4G`, `iso-dev`, 2 cores, `nice -n 10`) including `tanix-icon-themes` (`153 apps + 463 aliases`).
- Stopped `tanix-builder` (`orb list` -> `tanix-builder stopped`) and booted the rebuilt ISO cleanly in VMware Fusion (`./scripts/fusion-vm.sh`, verified live desktop at `51-rebuilt-iso-live.png`).

**Status & Next steps**
- Rebuilt NixOS 26.11 ISO with all 12 new/rebuilt standalone B2F icons is live in VMware Fusion (`tanix-test.vmx`), and `tanix-builder` is stopped. Ready for user inspection or a full Calamares disk install test.

## 2026-12-01: Default Breeze Dark theme, `ref-tw` B2F icons, rare 4K wallpapers, fresh VM & `tanix-builder` cleanup

**Requests:**
1. "Make dark theme default theme for live and installation too"
2. "another inspiration for icons , do like earlier see if you can add more into the theme https://pbs.twimg.com/media/HYeAQORXsAAh6R7?format=jpg&name=medium"
3. "Add some rare and good wallpapers for free source to the iso add few and check them , rebuild the iso"
4. "delete the the existing vmware fusion vm and start fresh"
5. "Also clean the builder vm in orb from all unessary things its taking 60GB"

**Done**
- **Default dark theme (`modules/tanix/plasma.nix`, `modules/tanix/default.nix`, `modules/tanix/hyprland.nix`, `installer/branding/tanix/show.qml`, `docs/branding.md`):**
  - Added `tanix.desktop.colorScheme` (`"dark"` | `"light"`, default `"dark"`).
  - Built `/etc/xdg/kdeglobals` (`tanix-kdeglobals`) merging `AccentColor`, `ColorScheme=BreezeDark`, `Icons/Theme=b2f`, and `LookAndFeelPackage=org.kde.breezedark.desktop` with the full `[Colors:*]`, `[ColorEffects:*]`, and `[WM]` sections from `${pkgs.kdePackages.breeze}/share/color-schemes/BreezeDark.colors`.
  - Enabled system-wide GTK dark preference (`gtk-application-prefer-dark-theme=1`) in `/etc/xdg/gtk-{3,4}.0/settings.ini` (for both Plasma and Hyprland).
  - Expanded `/etc/xdg/plasma-workspace/env/10-tanix-defaults.sh` (replacing `10-tanix-ksplash.sh`) so `ksplashrc`, `kdeglobals`, `kdedefaults/package`, and `gtk-{3,4}.0/settings.ini` are seeded once on first login before Plasma/autostart starts, and updated `plasmaWallpaperScript` (`tanix-plasma-setup`) to run `plasma-apply-colorscheme BreezeDark` before applying `b2f-glass` and `b2f`.
  - Updated `installer/branding/tanix/show.qml` to use `SystemPalette` (`sysPalette.text`) and `#6A9BFF` headings so Calamares slideshow text remains readable on dark backgrounds.
- **Additional standalone 3D B2F icons from `ref-tw.jpg` (`branding/b2f/apps_new.py`, `branding/b2f/build_b2f.py` -> `modules/tanix/assets/icons/b2f/`):**
  - **Upgraded 3 existing icons:** `tor-browser` (standalone crimson spy fedora + frosted white incognito glasses, replacing `_medal`), `bleachbit` (cobalt-aqua wood whisk broom with cyan sparkle sweep), and `preferences-system-power` (standalone 3D faceted brushed-gold lightning bolt, replacing `_medal`).
  - **Added 7 new canonical standalone 3D icons (+ aliases):** `kdf` (brushed-chrome radial speedometer tachometer; `org.gnome.DiskUtility`, `gnome-disks`, `kdiskmark`, `baobab`, `qdirstat`), `kfontview` (tilted cream-ivory mechanical keycap `Aa`; `org.kde.kfontview`, `org.gnome.font-viewer`, `font-manager`, `kcharselect`, `org.gnome.Characters`, `preferences-desktop-font`), `digikam` (angled archival framed mountain print; `org.kde.digikam`, `shotwell`, `gthumb`, `nomacs`, `ristretto`), `filezilla` (glossy golden aviator duck with goggles; `org.filezillaproject.Filezilla`, `gftp`, `cyberduck`), `pdfarranger` (crimson origami folded PDF document; `evince`, `org.gnome.Evince`, `org.gnome.Papers`, `atril`, `xpdf`, `qpdfview`), `marble` (faceted coral-rose geodesic desk globe on brass arc; `org.kde.marble`, `org.gnome.Maps`, `josm`), and `meld` (stepped translucent sage-mint-emerald glass cards; `org.gnome.Meld`, `kompare`, `kdiff3`, `kfind`, `catfish`).
- **Curated 5 free-source 4K wallpapers (`modules/tanix/assets/wallpapers/`, `modules/tanix/default.nix`):**
  - Added and visually inspected 5 3840px Wikimedia Commons / Public Domain & CC BY-SA 4.0 wallpapers (`cosmic-cliffs.jpg`, `arctic-aurora.jpg`, `yellowstone-reflection.jpg`, `observatory-comet.jpg`, `bozjyra-cliffs.jpg`) + `ATTRIBUTION.md`, and wired them as `Tanix-<id>` Plasma wallpaper packages in `modules/tanix/default.nix`.
- **Rebuilt ISO, restarted clean Fusion VM, and cleaned `tanix-builder`:**
  - `./scripts/check-desktops.sh`: passed (`ok`) for all 8 installer choices.
  - `./scripts/build-iso.sh` -> `/Users/king/Workspace/FusionVMs/tanix/tanix-26.11.20261130.8ffbc60-aarch64-linux.iso` (`3.4G`).
  - Deleted previous Fusion VM folder via `./scripts/fusion-vm.sh` (`rm -rf ~/Workspace/FusionVMs/tanix/vm`, fresh 30 GB disk) and verified live Breeze Dark session (`Konsole`, `Dolphin`, KWin titlebars, `kdedefaults`, `b2f-glass` dock, all 5 curated wallpapers in `/run/current-system/sw/share/wallpapers/`, and all 11 new 256px B2F icon PNGs).
  - Cleaned `tanix-builder` (`nix-collect-garbage -d` + temp/cache cleanup + `fstrim -av`): freed `52529.78 MiB` (32,803 store paths deleted), reducing `tanix-builder` from `58.9 GB` -> `5.8 GB` (`23G` rootfs used) and left it `stopped`.

**Status & Next steps**
- Fresh VMware Fusion VM (`~/Workspace/FusionVMs/tanix/vm/tanix-test.vmx`) is booted cleanly from the latest `3.4G` ISO, `tanix-builder` is `stopped` at `5.8 GB`. Note: when auto-launched under `pkexec` as `root`, Calamares shows a dark KWin titlebar with a light widget interior because `pkexec` strips `QT_QPA_PLATFORMTHEME` (normal user apps like Konsole/Dolphin/Settings all open in Breeze Dark). Ready for full Calamares install verification or `/root/.config/kdeglobals` wrapper follow-up if dark Calamares interior under `pkexec` is desired.

## 2026-12-02: Tanix Pear default integration, ISO build, & Fusion HiDPI verification

**Requests:**
1. "i just adde *pear theme etc , make it default and create an iso and test in fusion vm too"
2. "restart the vm with proper resolution , the window is optn in macbook pro screen"
3. "shutdown the vm, in current live book the date on top right side is too big compared to rest of icons, also make the top bar similar to macos like in every aspect"
4. "make it a rule to clean tanix-bulder every 2 days to make sure its not taking huge diskspace"
5. "Shutdown the vm"
6. "the manubar status icons are not in sync with date and settings , they are large and not pixel perfect. also need macos topbar like but not exaclty the same functionality on the left side of the meny bard"

**Done**
- **Tanix Pear default & Plasma 6 integration (`modules/tanix/assets/pear-layout.js`, `modules/tanix/pear.nix`, `modules/tanix/plasma.nix`, `installer/config/packagechooser.conf`, `docs/branding.md`):**
  - Confirmed `tanix.pear.enable = true` and `tanix.desktop.iconTheme = "tanix-icon-theme-pear"` as defaults for live and installed Plasma 6 sessions (`kdekute` yields cleanly).
  - Fixed `modules/tanix/assets/pear-layout.js` (`org.kde.plasma.icontasks` `launchers` passed as JS Array without `.join(",")`) so all 6 pinned dock launchers resolve cleanly.
- **macOS-like Top Menu Bar with Tanix functionality & pixel-synced right-side icons (`modules/tanix/pear.nix`, `modules/tanix/plasma.nix`, `modules/tanix/assets/pear-layout.js`, `modules/tanix/assets/plasma/plasmoids/`, `modules/tanix/assets/plasma/desktoptheme/tanix-pear/`, `modules/tanix/assets/icons/tanix-icon-theme-pear/`):**
  - Created borderless monochrome `pear-menubar.svg` (`ColorScheme-Text`) for top-left `org.kde.plasma.kicker` (`28px` panel height with `3px` top/bottom margins -> `22px` content band).
  - Created `org.tanix.activeapp` (bold active app title / `Tanix` when desktop active + window/system popup), `org.tanix.places` (`Places`: Home, Desktop, Downloads, Documents, Pictures, Root Filesystem, Trash), and `org.tanix.tools` (`Actions`: Window Overview, Show Desktop, Terminal, Text Editor, Screenshot, System Monitor, Settings) right before `org.kde.plasma.appmenu`, with extended `tanix-cc-helper` subcommands (`open-place`, `open-about`, `open-display`, `open-editor`, `open-screenshot`, `open-monitor`, `open-files`, `open-terminal`, `kwin-overview`, `kwin-desktop`, `toggle-spotlight`).
  - Created `org.tanix.spotlight` (pure-QML `14x14` vector magnifying glass opening KRunner) and synced `org.tanix.controlcenter` (`14x13` dual toggle switches, `weather-clear-night` Dark Theme icon).
  - Locked System Tray icons (`scaleIconsToFit = false`, `iconSpacing = 1`, `hiddenItems = ["org.kde.plasma.brightness", "org.kde.plasma.mediacontroller"]`) and centered `tanix-icon-theme-pear/scalable/status/*.svg` (`viewBox="-4 -4 30 30"` in `plasma.nix`) to ~14.5px optical height inside `22x22` slots, matching Spotlight, Control Center, and the `10pt` Medium single-line clock (`autoFontAndSize = false`, `fontSize = 10`, `fontWeight = 500`, `customDateFormat = "ddd MMM d "`).
  - Updated `tanix-pear/{translucent/,}widgets/panel-background.svg` (`#0d1018` `fill-opacity="0.46"` frosted glass) and `plasmarc` (`contrast=0.22`, `intensity=0.78`) so white bar text/icons stay crisp over bright wallpapers too.
- **2-day `tanix-builder` cleanup rule (`AGENTS.md`, `scripts/clean-builder.sh`, `docs/building.md`, `~/Library/LaunchAgents/com.tanix.clean-builder.plist`) & Fusion HiDPI (`scripts/fusion-vm.sh`):**
  - Added `scripts/clean-builder.sh` (`nix-collect-garbage -d`, temp/cache trim, `fstrim -av`, stops `tanix-builder` if previously stopped, `--if-due` / `--auto` 2-day guard), `apps/tanix/AGENTS.md` rule, `docs/building.md` docs, and macOS LaunchAgent `com.tanix.clean-builder`.
  - Added SVGA HiDPI settings (`svga.autodetect`, `svga.vramSize`, `svga.maxWidth = "3840"`, `svga.maxHeight = "2400"`, `gui.fitGuestUsingNativeDisplayResolution = "TRUE"`, `gui.applyHostDisplayScalingToGuest = "TRUE"`) to `scripts/fusion-vm.sh`.

**Verified**
- `./scripts/check-desktops.sh`: passed (`ok`) for all 8 installer choices after the final edits.
- `./scripts/build-iso.sh` (`iso-dev`, 2 cores, `nice -n 10`, `zstd-3`): built `/Users/king/Workspace/FusionVMs/tanix/tanix-26.11.20261130.8ffbc60-aarch64-linux.iso` (`3.4G`).
- `scripts/clean-builder.sh` ran cleanly via LaunchAgent bootstrap (`20164 store paths deleted, 19196.35 MiB freed`, trimmed `23.0 GB` -> `15.4 GB`).
- Visual verification in VMware Fusion (`pear-verify-final.png`): verified `[Pear]  Tanix Installer  Places  Actions` on the left and pixel-aligned `[Speaker] [Network] [v] [Spotlight] [Control Center]  Wed Dec 2  11:06 AM` on the right over the smoky frosted bar; earlier boot checks also verified `Control Center` popup (`pear-cc.png`), `2560x1600` (`1.75x` HiDPI via `kscreen-doctor`), and `tanix-cc-helper status` + `kreadconfig6` (`org.tanix.pear.dark`, `tanix-icon-theme-pear`).
- Powered down the Fusion VM (`./scripts/fusion-vm.sh stop` -> `VM is off`) and stopped `tanix-builder` (`orb list` -> `tanix-builder stopped`, `20.2 GB`).

> **Note:** Also updated `modules/iso.nix` and `modules/tanix/pear.nix` + created `modules/iso-security.nix` right below.

## 2026-12-02 (cont.): Tanix Security Edition (Kali-style KDE Plasma + minimal starter toolkit + dedicated ISO)

**Request:**
- "Also create Tanix Security Edition based on the lines of Kali Linux but with minial tools for now. Let Kde be the DE"

**Done**
- **Populated minimal Kali-style toolset & categorized KDE menu (`modules/tanix/security.nix`):**
  - Filled the 13 Kali-style categories in `tanix.security.categories` with lean essential packages (`availableOn hostPlatform`):
    - `01 - Information Gathering`: `nmap`, `arp-scan`, `whois`, `bind.dnsutils` (`dig`)
    - `02 - Vulnerability Analysis`: `lynis`, `nikto`
    - `03 - Web Application Analysis`: `ffuf`, `sqlmap`, `whatweb`
    - `04 - Database Assessment`: `sqlite`
    - `05 - Password Attacks`: `john`, `thc-hydra`
    - `06 - Wireless Attacks`: `aircrack-ng`, `iw`, `macchanger`
    - `07 - Reverse Engineering`: `radare2`, `binwalk`, `gdb`
    - `08 - Exploitation Tools`: `exploitdb`, `netcat-openbsd`, `socat`
    - `09 - Sniffing & Spoofing`: `wireshark`, `tcpdump`
    - `10 - Post Exploitation`: `proxychains-ng`
    - `11 - Forensics`: `sleuthkit`, `exiftool`, `testdisk`
    - `12 - Reporting Tools` & `13 - Social Engineering Tools`: kept empty (Kate + Spectacle included).
  - Generated `tanix-security-menu` (`.directory` category entries + `.desktop` launchers opening CLI tools inside `konsole` with `--help` output ready and GUI tools directly) and merged `/etc/xdg/menus/applications-merged/tanix-security.menu` under `Applications -> Security Tools` in KDE's menu.
  - Enabled `programs.wireshark.enable = lib.mkDefault true` (unprivileged `dumpcap` wrapper), `networking.firewall.enable = lib.mkDefault true`, AppArmor, random MAC addresses, no SSH (`lib.mkOverride 900 false`), and `variantName` / `variant_id` (`lib.mkOverride 900`).
- **Crimson Pear KDE integration (`modules/tanix/pear.nix`):**
  - Updated `pear.nix` so when `tanix.branding.wallpaper == "security"`, `org.tanix.pear.dark` uses `AccentColor=178,34,52` (crimson), `Image=Tanix-security`, and pins `org.wireshark.Wireshark.desktop` in the bottom dock instead of `org.kde.discover.desktop` (`extras.enable = false`).
- **Dedicated Security Edition ISO & docs (`modules/iso-security.nix`, `modules/iso.nix`, `flake.nix`, `scripts/build-iso.sh`, `installer/config/packagechooser.conf`, `docs/{features,installer,building}.md`):**
  - Added `modules/iso-security.nix` (`TANIX_SECURITY`, adds live user `tanix` to `wireshark` group), `iso-security-{aarch64,x86_64}` + `iso-security`/`iso-security-dev` targets in `flake.nix`, `./scripts/build-iso.sh security` support, and updated docs + installer description.

**Verified**
- `./scripts/check-desktops.sh`: passed (`ok`) for all 8 installer choices (`plasma6`, `kdekute`, `hyprland`, `server`, `server-web`, `server-containers`, `server-database`, `security`).
- Evaluated all 6 ISO configurations (`iso-aarch64`, `iso-x86_64`, `iso-security-aarch64`, `iso-security-x86_64`, `server-iso-aarch64`, `server-iso-x86_64`) cleanly (`exit 0`).
- `./scripts/build-iso.sh security` built `/Users/king/Workspace/FusionVMs/tanix/tanix-security-26.11.20261130.8ffbc60-aarch64-linux.iso` (`3.7G`), then stopped `tanix-builder` (`orb list` -> `tanix-builder stopped`, `29.0 GB`).
- Ran `./scripts/clean-builder.sh` (`21096 store paths deleted, 24758.20 MiB freed`, `9.1 GiB` trimmed on `/dev/vdb1`), shrinking `tanix-builder` from `29.0 GB` -> `2.3 GB` (`stopped`) while Fusion remains powered off (`VM is off`).
- Booted `tanix-security-*.iso` in VMware Fusion (`sec-live-1.png`, `sec-kicker-menu.png`): visually verified crimson `Tanix-security` wallpaper, crimson Search/menu focus accents, macOS-like top bar, Wireshark dock icon, and **`Security Tools`** entry in KDE Kicker menu, then shut down the VM (`VM is off`).

**Status & Next steps**
- Security Edition `3.7G` ISO is built, standard `3.4G` ISO is also available, `tanix-builder` is `stopped`, and the Fusion VM is powered off. Submenus inside `Security Tools` (`01`–`13`) were generated cleanly and verified up to the `Security Tools` entry in Kicker; hovering into individual submenus or running a full Calamares Security Edition disk install can be done on next VM test.


## 2026-12-07: Tanix `sint` theme, freeform 2.5D icons, matte Control Center & default ISO wiring (pending upstream SVG layering & build)

**Requests:**
1. Create a new obsidian dark KDE Plasma theme + icons + dock + top bar + matte Control Center named **`sint`** (no occurrences of the excluded upstream word anywhere), present mockup for approval, set as default ISO theme, build ISO, shut down `tanix-builder`, and test in VMware Fusion.
2. Approved mockup choices: keep KDE default right-side window buttons (`ButtonsOnLeft=M`, `ButtonsOnRight=IAX`), author SVG icons matching the mockup while keeping all existing icon themes untouched, also package upstream `singularityos-lab/iride` + `singularityos-lab/singularity-themes` SVGs into Nix underneath custom overrides, and swap default pinned apps.

**Done**
- **Mockup (`sint-mockup.html` artifact):** Created interactive 4-tab HTML/SVG mockup (Desktop & Dock, Control Center split pills, KDE Windows, Sint Icons) and verified zero excluded strings remain.
- **Obsidian Sint theme & global Look-and-Feel (`modules/tanix/sint.nix`, `modules/tanix/default.nix`, `modules/tanix/plasma.nix`, `modules/tanix/kiwi.nix`, `modules/iso.nix`, `installer/config/packagechooser.conf`, `docs/branding.md`):**
  - Added `modules/tanix/sint.nix` (`tanix.sint.enable = true` default; generates `SintDark`/`SintLight` color schemes with `#191C22` window / `#20242C` header / `#3584E4` accent, `org.tanix.sint.{dark,light}` Global Themes with KDE default `ButtonsOnLeft=M` + `ButtonsOnRight=IAX`, `tanix-sint` Plasma style, and `tanix-icon-theme-sint`).
  - Wired `default.nix`, `plasma.nix`, `kiwi.nix`, `modules/iso.nix`, and `installer/config/packagechooser.conf` so **`sint`** is default for live ISO & installed Plasma sessions while leaving `tanix-icon-theme-kiwi`, `b2f`, and all other existing icon themes untouched and selectable (`kiwi.nix` yields cleanly when `tanix.sint.enable` is true).
  - Security Edition preserves crimson wallpaper (`Tanix-security`), crimson accent (`178,34,52`), and `org.wireshark.Wireshark.desktop` dock launcher.
- **Wallpaper, Plasma Style, Layout, & Control Center (`modules/tanix/assets/`):**
  - Added obsidian wave wallpaper `wallpapers/tanix-sint.svg` (rendered to `Tanix-sint` / `tanix-sint.png`).
  - Added matte charcoal Plasma style `plasma/desktoptheme/tanix-sint/` (`panel-background.svg`, `translucent/widgets/panel-background.svg`, `tasks.svg`, `colors`, `metadata.json`).
  - Added `plasma/plasmoids/org.tanix.sint.controlcenter/` (matte `#17191F` card with battery/action strip, 2-column split capsule toggles, accent selector, grouped `#20232B` sliders, and embedded `< Settings` search page) and extended `tanix-cc-helper` in `kiwi.nix` cleanly (`SintDark`/`SintLight` toggling, `batteryPct`, `sinkDesc`, `accentHex`, `lock-screen`, `logout`, `poweroff`, `set-accent`).
  - Added `assets/sint-layout.js` (top bar with `sint-menubar`, active app, Global Menu, Places, Actions, compact tray, Spotlight, Sint Control Center, `Wed, Jun 3 09:42` clock; floating dock with `sint-overview` + dynamically substituted `dockLaunchers` array via `builtins.toJSON`).
- **Freeform 2.5D Sint Icon Theme (`modules/tanix/assets/icons/tanix-icon-theme-sint/`):**
  - Created `index.theme`, `aliases.tsv`, authored freeform 2.5D object app/place SVGs (`sint-menubar`, `sint-overview`, `system-file-manager`, `accessories-text-editor`, `accessories-calculator`, `spectacle`, `utilities-terminal`, `plasmadiscover`, `utilities-system-monitor`, `office-calendar`, `multimedia-video-player`, `firefox`, `preferences-system`, `calamares`, `gparted`, `wireshark`, `ark`, `filelight`, `folder`, `folder-downloads`, `user-trash`, `network-server`), and optically aligned monochrome top-bar status SVGs (`viewBox="-4 -4 30 30"`).

**Completed on 2026-12-07 (Working path: `/Users/king/Workspace/Repos/tanix`)**
- **Upstream `singularityos-lab/singularity-themes` SVG layering (`modules/tanix/sint.nix`, `modules/tanix/assets/icons/tanix-icon-theme-sint/`):**
  - Pinned `singularityos-lab/singularity-themes` rev `5df8ce3316312b624c9727782fb4a212595a0b52` (`hash = "sha256-11lCJoS4abmjL8uL4ZqOJuLMaYeFd/dCHnjWRDM6bSo="`) in `sintIconTheme`.
  - Layered `Singularity/scalable/` across all 11 Freedesktop icon directories (`actions`, `apps`, `categories`, `devices`, `emblems`, `emotes`, `legacy`, `mimetypes`, `places`, `status`, `ui`) beneath our custom `tanix-icon-theme-sint` SVGs (`892` total icons/aliases built; `LICENSE.upstream` GPL-3.0 included; XML-validated and `0` broken symlinks; `*sinty*` filenames excluded).
  - Applied upstream `accent-icons.py` `"blue"` (`#3584e4`) palette to folder templates, adapted upstream `#2e3436` monochrome icons to KDE `.ColorScheme-Text` (`currentColor`), expanded `index.theme` to list all 11 `scalable/*` directories, added `-symbolic` Plasma tray aliases to `aliases.tsv`, and rewrote `sint-menubar.svg` without `<mask>`.
- **Script PATH fix (`scripts/build-iso.sh`, `scripts/check-desktops.sh`, `scripts/setup-builder.sh`):** Added `/opt/homebrew/bin:/usr/local/bin` to `PATH` so `orb` resolves cleanly in non-login shells.
- **Verified & Built:**
  - `./scripts/clean-builder.sh --if-due` (`8769` paths / `1200.23 MiB` freed).
  - `./scripts/check-desktops.sh`: passed (`ok`) across all 8 choices (`plasma6`, `kdekute`, `hyprland`, `server`, `server-web`, `server-containers`, `server-database`, `security`).
  - Built `/Users/king/Workspace/FusionVMs/tanix/tanix-workstation-26.11.20261130.8ffbc60-aarch64-linux.iso` (`3.5G`, `iso-workstation-dev`).
  - Booted and visually inspected live session in VMware Fusion (`SintDark` obsidian theme, top bar with `sint-menubar`, `Tanix Installer`, `Places`, `Actions`, aligned tray icons, `org.tanix.sint.controlcenter` popup, `#3584e4` 2.5D folders & toolbar icons in Dolphin/Konsole, right-side KDE window controls).
  - Powered off Fusion test VM (`~/Workspace/FusionVMs/tanix/vm` preserved on disk) and stopped `tanix-builder`.

**Remaining polish items spotted in Fusion (paused on user request)**
1. **Control Center top-right action strip (`modules/tanix/assets/plasma/plasmoids/org.tanix.sint.controlcenter/contents/ui/main.qml`):** Lines 329–335 use `isMask: true` with non-symbolic color icons (`spectacle`, `preferences-system`, `system-lock-screen`, `system-log-out`, `system-shutdown`), causing `system-shutdown` to render as a solid white disc and the others as silhouettes; switch those (and lines 630/633/634 in Quick Settings) to `-symbolic` names (`accessories-screenshot-symbolic`, `preferences-system-symbolic`, `system-lock-screen-symbolic`, `system-log-out-symbolic`, `system-shutdown-symbolic`, `video-display-symbolic`, `help-about-symbolic`).
2. **Dock Trash icon (`org.kde.plasma.trash`):** Plasma's dock trash widget picked upstream `places/user-trash-symbolic.svg` (white outline) instead of custom `places/user-trash.svg`; check `org.kde.plasma.trash` icon resolution and drop/override `user-trash-symbolic` / `user-trash-full-symbolic` if needed, then rebuild and re-verify in Fusion.
