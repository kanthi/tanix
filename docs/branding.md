# Tanix branding

## Where the branding shows up

| Place | What | Defined in |
| --- | --- | --- |
| `/etc/os-release` | `NAME=Tanix`, `ID=tanix`, `ID_LIKE=nixos`, `LOGO=tanix` | `modules/tanix/default.nix` |
| Hostname | Defaults to `tanix` | follows the ID above; the installer also defaults to it |
| ISO file and volume | `tanix-<version>-<arch>.iso`, volume label `TANIX_LIVE` | `modules/iso.nix` |
| ISO boot menu | Classic look: white text on black, title "Tanix", entry "Tanix ... Live / Installer" | `modules/iso.nix` (`bootMenuTheme`) |
| Boot splash (Plymouth) | Theme `tanix`: the triad turning a third of a turn on navy (dark red on the Security Edition), with a password prompt for encrypted disks. Enabled by default on desktop systems (and the ISO); server editions keep it off | `modules/tanix/default.nix`, `assets/plymouth/` |
| KDE login splash (KSplash) | Theme `org.tanix.splash`: borderless turning Tanix Triad with progress bar matching Plymouth (`tanix.desktop.splash = "tanix"` or `"none"`), replacing the default KDE Breeze splash | `modules/tanix/plasma.nix`, `modules/tanix/kdekute.nix` |
| Installed system boot menu | Entries named "Tanix" | follows the name above |
| Logo | The borderless 3D isometric Tanix Triad: three Ts made of cubes turning round an empty centre. Designed in `branding/triad/` | `assets/tanix-logo.svg`, `assets/tanix-mark.svg` |
| System icon | Borderless `tanix` icon (`16..256` px + SVG), used by Kickoff launcher, Calamares, and "About this system" dialogs | `assets/tanix-logo.svg`, `modules/tanix/default.nix` |
| Installer | Window title, sidebar colours and logo, welcome page, slideshow | `installer/branding/tanix/` |
| Wallpapers | Obsidian grain-curve `Tanix-sint` (default), plus triad cube-grid `dark` and `light`, crimson `security`, and 5 curated open-source 4K photos | `assets/wallpapers/`, `default.nix` |
| KDE login and lock screens | The chosen Tanix wallpaper | `modules/tanix/plasma.nix` |
| KDE accent & colour scheme | **Tanix Sint Dark** (`colorScheme = "dark"` default, `org.tanix.sint.dark`, `AccentColor=53,132,228`) + matte obsidian styling (`tanix-sint`), with **Tanix Kiwi**, **CX-Skeu Dark/Light** (`CXSkeuDark` / `CXSkeuLight`, `org.tanux.cx-skeu-*`, `org.tanux.cx-skue-sqared-*`), CX Plasma styles (`cx-carbon`, `cx-dune`, `cx-signal`, `cx-skeu-dark`, `cx-skeu-light`), and crimson Security accents included | `modules/tanix/sint.nix`, `modules/tanix/kiwi.nix`, `modules/tanix/plasma.nix`, `assets/plasma/`, `tanix.desktop.colorScheme` |
| KDE app icons & dock | **Tanix Sint (`tanix-icon-theme-sint`)** straight-facing 2.5D object icons + monochrome status icons are the default icon theme paired with `tanix-sint` matte Plasma style, split-pill `org.tanix.sint.controlcenter` top-bar widget, and floating matte dock (`kickerdash`, swapped `icontasks`, `Downloads`, `Trash`). Preserves `cx-dimensional`, `cx-modern`, `cx-heritage`, `cx-carbon-hardware`, `cx-carbon`, `cx-dune`, `cx-signal`, `cx-skeu-dark`, `cx-skeu-light`, `cx-skue-sqared-dark`, `cx-skue-sqared-light`, `tanix-icon-theme-kiwi`, `b2f`, `KDE-Modern-Classic`, **Tanix Minimal Skue**, **Tanix Glass**, **Tanix Minimal 3D**, and **Tanix Minimal** in System Settings | `assets/icons/`, `assets/plasma/desktoptheme/tanix-sint/`, `assets/plasma/plasmoids/org.tanix.sint.controlcenter/`, `modules/tanix/sint.nix`, `modules/tanix/plasma.nix` |
| Hyprland | Border, bar, lock screen and notification colours | `modules/tanix/assets/hyprland/` |
| Live user | Named `tanix`; no NixOS manual icon on the desktop | `modules/iso.nix` |
| KDE Plasma layout | Matte menu bar on top (monochrome logo, active app, Global Menu, Places, Actions, Tray, Spotlight, Control Center, Clock), centered floating matte dock at bottom, KDE default right-side window buttons | `modules/tanix/assets/sint-layout.js`, `modules/tanix/sint.nix` |

All paths in the right-hand column that start with `assets/` are inside `modules/tanix/`.

![Boot menu](screenshots/boot-menu.png)

The live session with the Tanix KDE layout and the installer:

![Live session](screenshots/installer-welcome.png)

## The branding module

`modules/tanix/` is one NixOS module plus its `assets/` folder. It is used twice:

- by the ISO, so the live session is branded, and
- by every installed system: the installer copies the folder to `/etc/nixos/tanix` and the generated configuration imports it.

Because it is copied onto other machines, it must not depend on anything outside its own folder except nixpkgs.

Options:

| Option | Default | Meaning |
| --- | --- | --- |
| `tanix.branding.enable` | `true` | Turn all Tanix branding off with `false`. |
| `tanix.branding.wallpaper` | `"sint"` | `"sint"`, `"dark"`, `"light"` or `"security"`: the default for desktops that take one image, and for the login and lock screens. |
| `tanix.branding.accentColor` | `"26,55,158"` (`"53,132,228"` with Sint) | Plasma accent colour as R,G,B. |
| `tanix.desktop.macLayout` | `true` | On KDE Plasma, give new users the Tanix layout (`sint-layout.js` when `tanix.sint.enable` is true). `false` keeps Plasma's stock single bottom panel. |
| `tanix.desktop.iconTheme` | `"tanix-icon-theme-sint"` | Default Plasma icon theme (`"tanix-icon-theme-sint"`, `"cx-dimensional"`, `"cx-modern"`, `"cx-heritage"`, `"cx-carbon-hardware"`, `"cx-carbon"`, `"cx-dune"`, `"cx-signal"`, `"cx-skeu-dark"`, `"cx-skeu-light"`, `"cx-skue-sqared-dark"`, `"cx-skue-sqared-light"`, `"tanix-icon-theme-kiwi"`, `"b2f"`, `"KDE-Modern-Classic"`, `"tanix-minimal-skue"`, `"tanix-glass"`, `"tanix-minimal-3d"`, `"tanix-minimal"`, or `"breeze"`). |
| `tanix.sint.enable` | `true` | Enable the Tanix Sint dark/light Look-and-Feel (`org.tanix.sint.dark`/`light`), `tanix-sint` matte Plasma style, `sint-layout.js`, `org.tanix.sint.controlcenter`, and `tanix-icon-theme-sint` icons with KDE right-side window buttons. |
| `tanix.kiwi.enable` | `true` | Installs the Tanix Kiwi Look-and-Feel (`org.tanix.kiwi.dark`/`light`) and yields to `tanix.sint.enable` when Sint is active. |
| `tanix.desktop.glassDock` | `true` | Use the Liquid Gel Plasma style (`tanix-kiwi` when Kiwi is enabled, else `b2f-glass`) on the floating dock and top bar. |
| `tanix.desktop.splash` | `"tanix"` | KDE Plasma KSplash login splash (`"tanix"` or `"none"`). |
| `tanix.desktop.colorScheme` | `"dark"` | Default KDE/GTK color scheme (`"dark"` for Breeze Dark + GTK dark preference, or `"light"`). |
| `tanix.security.enable` | `false` | The Security Edition (set by the installer's Security Edition choice). |
| `tanix.security.categories.<name>.packages` | empty | The tools, per Kali-style category. See [features.md](features.md). |

## Wallpapers

The wallpapers are built into the ISO and installed systems (`/share/backgrounds/tanix/` and Plasma's Wallpaper picker):

- **Tanix SVG wallpapers** rendered to 3840x2160 PNG during the build (`tanix-dark.png`, `tanix-light.png`, `tanix-security.png`).
- **5 curated free-source 4K wallpapers** (`cosmic-cliffs.jpg`, `arctic-aurora.jpg`, `yellowstone-reflection.jpg`, `observatory-comet.jpg`, `bozjyra-cliffs.jpg` — see [ATTRIBUTION.md](../modules/tanix/assets/wallpapers/ATTRIBUTION.md)), also registered as `Tanix-<slug>` Plasma wallpapers.
- `share/gnome-background-properties/tanix.xml` (GNOME; switches between light and dark with the system style)

How the default is set, per desktop:

| Desktop | Mechanism | Status |
| --- | --- | --- |
| KDE Plasma | A small autostart script runs `plasma-apply-wallpaperimage` once per user at first login. Later changes by the user are kept. | Seen working in the live session |
| Hyprland | A `swaybg` user service started with the graphical session | Not yet seen on screen |

An earlier version also set the wallpaper for GNOME, Cinnamon, MATE, Sway and Niri. Those desktops were removed from the installer, and that untested code went with them.

## The KDE Plasma layout

The Tanix KDE desktop is arranged like macOS, using only parts that ship with Plasma (no extra themes, widgets or downloads):

- **Top bar** (28 px): application launcher, the active window's menu (global menu), a spacer, system tray, clock.
- **Dock** (bottom, floating, centred, as wide as its icons): the icons-only task manager. It moves out of the way of windows.
- **Window buttons on the left**, in the order close, minimise, maximise.

How it is applied: the same once-per-user autostart script that sets the wallpaper also runs `plasmaLayoutScript` through Plasma's desktop scripting interface. It removes the stock panel and creates the two above. Because it runs once, anything the user changes afterwards stays changed. The window buttons are a system default in `/etc/xdg/kwinrc`.

Seen working in the live session (2026-11-16). Colours and window style are Plasma's stock Breeze (app icons are Tanix's own, see the table above); making those more macOS-like without external themes is limited to what System Settings offers.

## Changing things

- **New wallpaper:** replace or edit the SVG files in `modules/tanix/assets/wallpapers/`. Keep the two file names, or update the loop in `default.nix`. Avoid text in wallpapers: the build has no fonts available at that step.
- **Logo:** the source is `branding/triad/` (see its README). `python3 branding/triad/src/tanix_assets.py .` (run from the repo root) rewrites `assets/tanix-logo.svg` (the borderless high-contrast `"blue"` triad), `assets/tanix-mark.svg` (the `"frost"` mark alone, transparent), the mark in the centre of both wallpapers, and the two Plymouth images in `assets/plymouth/`. It uses the old cube's exact blues on `tanix-mark.svg`/Plymouth, which the Security Edition's colour swap knows, so keep those hex values if you change colours.
- **Boot & login splash:** Plymouth lives in `assets/plymouth/tanix.script` (`triad-a.svg` / `triad-b.svg`). KDE Plasma's login splash (`org.tanix.splash`) is built in `modules/tanix/plasma.nix` from the same `triad-a.svg` / `triad-b.svg` assets and seeded into `~/.config/ksplashrc` on first login via `/etc/xdg/plasma-workspace/env/10-tanix-ksplash.sh` (disable with `tanix.desktop.splash = "none"`).
- **App icons & integrating custom assets:** Every file inside `modules/tanix/` is bundled into the live ISO (`environment.etc."tanix".source = ./tanix;` in `modules/iso.nix`) and copied to `/etc/nixos/tanix` by Calamares during installation. To add a custom icon theme, put its files under `modules/tanix/assets/icons/<name>/` (or fetch it in `modules/tanix/plasma.nix`), copy it into `$out/share/icons/<name>` inside `iconThemes` in `modules/tanix/plasma.nix`, add `"<name>"` to `options.tanix.desktop.iconTheme`, and set `tanix.desktop.iconTheme = "<name>"` (in `modules/tanix/plasma.nix` and `modules/iso.nix`). Run `python3 branding/b2f/build_b2f.py` to regenerate B2F SVGs after editing `branding/b2f/`.
- **KDE layout:** `plasmaLayoutScript` in `modules/tanix/default.nix`. To see a change on an account that already logged in, delete `~/.local/state/tanix/plasma-setup-done` and log in again.
- **Installer:** `style:` and `images:` in `installer/branding/tanix/branding.desc`, and `installer/default.nix`.
- **Boot menu:** the `bootMenuTheme` block in `modules/iso-boot-menu.nix`. It is a small GRUB theme: colours, title and menu position are in its `theme.txt`.

Colours in use: `#0A1030` (darkest), `#14297A`, `#1A379E`, `#2B4FC0`, `#6A9BFF`, `#9DB5F8`, `#C9D8FF`.

## Not branded yet

- The SDDM login screen on Hyprland systems (stock theme; the Tanix background needs Plasma's Breeze theme). The live session's login manager is never shown (it logs in by itself).
- The installer's links (release notes, support) point at nixos.org, because Tanix has no site of its own.
