# Tanix Kiwi KDE Plasma theme.
#
# Inspired by Kiwi (macOS Tahoe / Liquid Gel aesthetic on KDE Plasma 6),
# built purely from stock Plasma 6 components and self-contained assets:
#
#   - Slim translucent top global menu bar (Tanix Kiwi menu, active app
#     Global Menu, System Tray, single-line Date & Time clock)
#   - Centered floating Liquid Gel pill dock (Launchpad-style Application
#     Dashboard, pinned & running apps, Downloads folder stack, Trash)
#   - Left-side window controls (close, minimize, maximize)
#   - Tanix Kiwi icon theme (`tanix-icon-theme-kiwi`) by default
#   - Dedicated `tanix-kiwi` Liquid Gel Plasma Style
#   - Custom `TanixKiwiDark` and `TanixKiwiLight` color schemes
#   - Both "Tanix Kiwi Dark" (`org.tanix.kiwi.dark`) and "Tanix Kiwi Light"
#     (`org.tanix.kiwi.light`) Global Themes switchable in System Settings
{
  config,
  lib,
  pkgs,
  ...
}:

let
  cfg = config.tanix.kiwi;
  plasma = config.services.desktopManager.plasma6.enable;
  branding = config.tanix.branding;
  security = branding.wallpaper == "security";
  darkAccent = if security then branding.accentColor else "10,132,255";
  darkWall = if security then "Tanix-security" else "Tanix-dark";

  kiwiPreviewSvg =
    {
      bg0,
      bg1,
      bg2,
      barBg,
      barFg,
      winBg,
      winBar,
      dockBg,
      accent,
    }:
    pkgs.writeText "tanix-kiwi-preview.svg" ''
      <svg xmlns="http://www.w3.org/2000/svg" width="800" height="500" viewBox="0 0 800 500">
        <defs>
          <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
            <stop offset="0" stop-color="${bg0}"/>
            <stop offset="0.55" stop-color="${bg1}"/>
            <stop offset="1" stop-color="${bg2}"/>
          </linearGradient>
        </defs>
        <rect width="800" height="500" fill="url(#bg)"/>
        <!-- Top Kiwi translucent global menu bar -->
        <rect x="0" y="0" width="800" height="24" fill="${barBg}" fill-opacity="0.72"/>
        <circle cx="15" cy="12" r="5.5" fill="#10B981"/>
        <rect x="30" y="9" width="30" height="6" rx="3" fill="${barFg}" fill-opacity="0.88"/>
        <rect x="68" y="9" width="22" height="6" rx="3" fill="${barFg}" fill-opacity="0.55"/>
        <rect x="98" y="9" width="24" height="6" rx="3" fill="${barFg}" fill-opacity="0.55"/>
        <rect x="720" y="9" width="62" height="6" rx="3" fill="${barFg}" fill-opacity="0.82"/>
        <!-- macOS / Kiwi window with left traffic lights -->
        <rect x="128" y="68" width="544" height="332" rx="14" fill="${winBg}" fill-opacity="0.95" stroke="${barFg}" stroke-opacity="0.14" stroke-width="1"/>
        <path d="M142 68 H658 A14 14 0 0 1 672 82 V102 H128 V82 A14 14 0 0 1 142 68 Z" fill="${winBar}"/>
        <circle cx="150" cy="85" r="5.2" fill="#FF5F56"/>
        <circle cx="167" cy="85" r="5.2" fill="#FFBD2E"/>
        <circle cx="184" cy="85" r="5.2" fill="#27C93F"/>
        <rect x="148" y="122" width="136" height="258" rx="10" fill="${barFg}" fill-opacity="0.06"/>
        <rect x="160" y="138" width="112" height="22" rx="6" fill="${accent}" fill-opacity="0.28"/>
        <rect x="304" y="132" width="210" height="14" rx="4" fill="${barFg}" fill-opacity="0.24"/>
        <rect x="304" y="162" width="336" height="10" rx="4" fill="${barFg}" fill-opacity="0.12"/>
        <rect x="304" y="184" width="290" height="10" rx="4" fill="${barFg}" fill-opacity="0.12"/>
        <!-- Centered floating Liquid Gel pill dock -->
        <rect x="210" y="428" width="380" height="56" rx="18" fill="${dockBg}" fill-opacity="0.72" stroke="#FFFFFF" stroke-opacity="0.28" stroke-width="1.2"/>
        <rect x="228" y="439" width="34" height="34" rx="9" fill="#10B981"/>
        <rect x="272" y="439" width="34" height="34" rx="9" fill="#0EA5E9"/>
        <rect x="316" y="439" width="34" height="34" rx="9" fill="#EA580C"/>
        <rect x="360" y="439" width="34" height="34" rx="9" fill="#1F242D"/>
        <rect x="404" y="439" width="34" height="34" rx="9" fill="#7C3AED"/>
        <rect x="448" y="439" width="34" height="34" rx="9" fill="#007AFF"/>
        <line x1="494" y1="442" x2="494" y2="470" stroke="${barFg}" stroke-opacity="0.25" stroke-width="1.5"/>
        <rect x="506" y="439" width="32" height="34" rx="9" fill="#38BDF8"/>
        <rect x="546" y="439" width="30" height="34" rx="9" fill="#CBD5E1"/>
      </svg>
    '';

  darkPreview = kiwiPreviewSvg {
    bg0 = "#071126";
    bg1 = "#112D63";
    bg2 = "#0C3D4A";
    barBg = "#14161D";
    barFg = "#F5F5F7";
    winBg = "#1C1D22";
    winBar = "#262830";
    dockBg = "#181B24";
    accent = "#0A84FF";
  };

  lightPreview = kiwiPreviewSvg {
    bg0 = "#DBEAFE";
    bg1 = "#BFDBFE";
    bg2 = "#CCFBF1";
    barBg = "#F5F5F7";
    barFg = "#1D1D1F";
    winBg = "#FFFFFF";
    winBar = "#F2F2F7";
    dockBg = "#F5F5F7";
    accent = "#007AFF";
  };

  # KiwiOS-inspired macOS Dark & Light KDE color schemes
  kiwiColorSchemes = pkgs.runCommand "tanix-kiwi-color-schemes" { } ''
    mkdir -p $out/share/color-schemes

    cat > $out/share/color-schemes/TanixKiwiDark.colors << 'EOF'
    [ColorEffects:Disabled]
    Color=56,56,56
    ColorAmount=0
    ColorEffect=0
    ContrastAmount=0.65
    ContrastEffect=1
    IntensityAmount=0.1
    IntensityEffect=2

    [ColorEffects:Inactive]
    ChangeSelectionColor=true
    Color=112,111,110
    ColorAmount=0.025
    ColorEffect=2
    ContrastAmount=0.1
    ContrastEffect=2
    Enable=false
    IntensityAmount=0
    IntensityEffect=0

    [Colors:Button]
    BackgroundAlternate=46,49,60
    BackgroundNormal=38,41,50
    DecorationFocus=${darkAccent}
    DecorationHover=64,156,255
    ForegroundActive=${darkAccent}
    ForegroundInactive=152,158,170
    ForegroundLink=90,200,250
    ForegroundNegative=255,69,58
    ForegroundNeutral=255,159,10
    ForegroundNormal=245,245,247
    ForegroundPositive=48,209,88
    ForegroundVisited=191,90,242

    [Colors:Complementary]
    BackgroundAlternate=26,29,36
    BackgroundNormal=20,22,28
    DecorationFocus=${darkAccent}
    DecorationHover=64,156,255
    ForegroundActive=${darkAccent}
    ForegroundInactive=152,158,170
    ForegroundLink=90,200,250
    ForegroundNegative=255,69,58
    ForegroundNeutral=255,159,10
    ForegroundNormal=245,245,247
    ForegroundPositive=48,209,88
    ForegroundVisited=191,90,242

    [Colors:Header]
    BackgroundAlternate=28,31,38
    BackgroundNormal=32,35,43
    DecorationFocus=${darkAccent}
    DecorationHover=64,156,255
    ForegroundActive=${darkAccent}
    ForegroundInactive=152,158,170
    ForegroundLink=90,200,250
    ForegroundNegative=255,69,58
    ForegroundNeutral=255,159,10
    ForegroundNormal=245,245,247
    ForegroundPositive=48,209,88
    ForegroundVisited=191,90,242

    [Colors:Selection]
    BackgroundAlternate=0,112,224
    BackgroundNormal=${darkAccent}
    DecorationFocus=${darkAccent}
    DecorationHover=64,156,255
    ForegroundActive=255,255,255
    ForegroundInactive=232,242,255
    ForegroundLink=255,255,255
    ForegroundNegative=255,105,97
    ForegroundNeutral=255,179,64
    ForegroundNormal=255,255,255
    ForegroundPositive=48,209,88
    ForegroundVisited=218,143,255

    [Colors:Tooltip]
    BackgroundAlternate=34,37,45
    BackgroundNormal=28,31,38
    DecorationFocus=${darkAccent}
    DecorationHover=64,156,255
    ForegroundActive=${darkAccent}
    ForegroundInactive=152,158,170
    ForegroundLink=90,200,250
    ForegroundNegative=255,69,58
    ForegroundNeutral=255,159,10
    ForegroundNormal=245,245,247
    ForegroundPositive=48,209,88
    ForegroundVisited=191,90,242

    [Colors:View]
    BackgroundAlternate=26,28,35
    BackgroundNormal=20,21,26
    DecorationFocus=${darkAccent}
    DecorationHover=64,156,255
    ForegroundActive=${darkAccent}
    ForegroundInactive=152,158,170
    ForegroundLink=90,200,250
    ForegroundNegative=255,69,58
    ForegroundNeutral=255,159,10
    ForegroundNormal=245,245,247
    ForegroundPositive=48,209,88
    ForegroundVisited=191,90,242

    [Colors:Window]
    BackgroundAlternate=34,37,45
    BackgroundNormal=28,30,36
    DecorationFocus=${darkAccent}
    DecorationHover=64,156,255
    ForegroundActive=${darkAccent}
    ForegroundInactive=152,158,170
    ForegroundLink=90,200,250
    ForegroundNegative=255,69,58
    ForegroundNeutral=255,159,10
    ForegroundNormal=245,245,247
    ForegroundPositive=48,209,88
    ForegroundVisited=191,90,242

    [General]
    ColorScheme=TanixKiwiDark
    Name=Tanix Kiwi Dark
    shadeSortColumn=true

    [WM]
    activeBackground=34,36,44
    activeBlend=245,245,247
    activeForeground=245,245,247
    inactiveBackground=26,28,34
    inactiveBlend=152,158,170
    inactiveForeground=152,158,170
    EOF

    cat > $out/share/color-schemes/TanixKiwiLight.colors << 'EOF'
    [ColorEffects:Disabled]
    Color=56,56,56
    ColorAmount=0
    ColorEffect=0
    ContrastAmount=0.65
    ContrastEffect=1
    IntensityAmount=0.1
    IntensityEffect=2

    [ColorEffects:Inactive]
    ChangeSelectionColor=true
    Color=112,111,110
    ColorAmount=0.025
    ColorEffect=2
    ContrastAmount=0.1
    ContrastEffect=2
    Enable=false
    IntensityAmount=0
    IntensityEffect=0

    [Colors:Button]
    BackgroundAlternate=229,229,234
    BackgroundNormal=242,242,247
    DecorationFocus=0,122,255
    DecorationHover=10,132,255
    ForegroundActive=0,122,255
    ForegroundInactive=110,110,115
    ForegroundLink=0,113,227
    ForegroundNegative=255,59,48
    ForegroundNeutral=255,149,0
    ForegroundNormal=29,29,31
    ForegroundPositive=52,199,89
    ForegroundVisited=175,82,222

    [Colors:Complementary]
    BackgroundAlternate=235,235,240
    BackgroundNormal=245,245,247
    DecorationFocus=0,122,255
    DecorationHover=10,132,255
    ForegroundActive=0,122,255
    ForegroundInactive=110,110,115
    ForegroundLink=0,113,227
    ForegroundNegative=255,59,48
    ForegroundNeutral=255,149,0
    ForegroundNormal=29,29,31
    ForegroundPositive=52,199,89
    ForegroundVisited=175,82,222

    [Colors:Header]
    BackgroundAlternate=235,235,240
    BackgroundNormal=242,242,247
    DecorationFocus=0,122,255
    DecorationHover=10,132,255
    ForegroundActive=0,122,255
    ForegroundInactive=110,110,115
    ForegroundLink=0,113,227
    ForegroundNegative=255,59,48
    ForegroundNeutral=255,149,0
    ForegroundNormal=29,29,31
    ForegroundPositive=52,199,89
    ForegroundVisited=175,82,222

    [Colors:Selection]
    BackgroundAlternate=0,104,217
    BackgroundNormal=0,122,255
    DecorationFocus=0,122,255
    DecorationHover=10,132,255
    ForegroundActive=255,255,255
    ForegroundInactive=232,242,255
    ForegroundLink=255,255,255
    ForegroundNegative=255,105,97
    ForegroundNeutral=255,179,64
    ForegroundNormal=255,255,255
    ForegroundPositive=52,199,89
    ForegroundVisited=218,143,255

    [Colors:Tooltip]
    BackgroundAlternate=242,242,247
    BackgroundNormal=255,255,255
    DecorationFocus=0,122,255
    DecorationHover=10,132,255
    ForegroundActive=0,122,255
    ForegroundInactive=110,110,115
    ForegroundLink=0,113,227
    ForegroundNegative=255,59,48
    ForegroundNeutral=255,149,0
    ForegroundNormal=29,29,31
    ForegroundPositive=52,199,89
    ForegroundVisited=175,82,222

    [Colors:View]
    BackgroundAlternate=245,245,247
    BackgroundNormal=255,255,255
    DecorationFocus=0,122,255
    DecorationHover=10,132,255
    ForegroundActive=0,122,255
    ForegroundInactive=110,110,115
    ForegroundLink=0,113,227
    ForegroundNegative=255,59,48
    ForegroundNeutral=255,149,0
    ForegroundNormal=29,29,31
    ForegroundPositive=52,199,89
    ForegroundVisited=175,82,222

    [Colors:Window]
    BackgroundAlternate=238,238,242
    BackgroundNormal=245,245,247
    DecorationFocus=0,122,255
    DecorationHover=10,132,255
    ForegroundActive=0,122,255
    ForegroundInactive=110,110,115
    ForegroundLink=0,113,227
    ForegroundNegative=255,59,48
    ForegroundNeutral=255,149,0
    ForegroundNormal=29,29,31
    ForegroundPositive=52,199,89
    ForegroundVisited=175,82,222

    [General]
    ColorScheme=TanixKiwiLight
    Name=Tanix Kiwi Light
    shadeSortColumn=true

    [WM]
    activeBackground=242,242,247
    activeBlend=29,29,31
    activeForeground=29,29,31
    inactiveBackground=232,232,237
    inactiveBlend=110,110,115
    inactiveForeground=110,110,115
    EOF
  '';

  kiwiPlasmaStyle = pkgs.runCommand "tanix-kiwi-plasma-style" { } ''
    mkdir -p $out/share/plasma/desktoptheme
    cp -r ${./assets/plasma/desktoptheme/tanix-kiwi} $out/share/plasma/desktoptheme/tanix-kiwi
  '';

  # Both Tanix Kiwi Dark and Tanix Kiwi Light Global Theme packages.
  kiwiGlobalThemes =
    pkgs.runCommand "tanix-kiwi-global-themes"
      {
        nativeBuildInputs = [ pkgs.resvg ];
      }
      ''
        install_theme() {
          local id="$1"
          local name="$2"
          local desc="$3"
          local scheme="$4"
          local wall="$5"
          local preview="$6"
          local accent="$7"
          local dir="$out/share/plasma/look-and-feel/$id"

          mkdir -p "$dir/contents/layouts" "$dir/contents/previews"

          cat > "$dir/metadata.json" <<EOF
        {
          "KPackageStructure": "Plasma/LookAndFeel",
          "KPlugin": {
            "Id": "$id",
            "Name": "$name",
            "Description": "$desc",
            "License": "MIT"
          },
          "X-Plasma-APIVersion": "2"
        }
        EOF

          cat > "$dir/contents/defaults" <<EOF
        [kdeglobals][KDE]
        widgetStyle=Breeze
        LookAndFeelPackage=$id

        [kdeglobals][General]
        ColorScheme=$scheme
        AccentColor=$accent

        [kdeglobals][Icons]
        Theme=tanix-icon-theme-kiwi

        [plasmarc][Theme]
        name=tanix-kiwi

        [Wallpaper]
        Image=$wall

        [kcminputrc][Mouse]
        cursorTheme=breeze_cursors

        [kwinrc][org.kde.kdecoration2]
        library=org.kde.breeze
        theme=Breeze
        ButtonsOnLeft=XIA
        ButtonsOnRight=

        [KSplash]
        Theme=org.tanix.splash
        EOF

          ${
            if security then
              ''sed 's|"applications:org.kde.discover.desktop"|"applications:org.wireshark.Wireshark.desktop"|g' ${./assets/kiwi-layout.js} > "$dir/contents/layouts/org.kde.plasma.desktop-layout.js"''
            else
              ''cp ${./assets/kiwi-layout.js} "$dir/contents/layouts/org.kde.plasma.desktop-layout.js"''
          }
          resvg --width 800 "$preview" "$dir/contents/previews/preview.png"
        }

        install_theme \
          "org.tanix.kiwi.dark" \
          "Tanix Kiwi Dark" \
          "KDE Plasma desktop with global menu bar, Liquid Gel dock, dark palette, and Tanix Kiwi icons" \
          "TanixKiwiDark" \
          "${darkWall}" \
          "${darkPreview}" \
          "${darkAccent}"

        install_theme \
          "org.tanix.kiwi.light" \
          "Tanix Kiwi Light" \
          "KDE Plasma desktop with global menu bar, Liquid Gel dock, light palette, and Tanix Kiwi icons" \
          "TanixKiwiLight" \
          "Tanix-light" \
          "${lightPreview}" \
          "10,132,255"
      '';

  # Native Plasma 6 Control Center plasmoid (org.tanix.controlcenter) + helper
  # script using ONLY stock NixOS/Plasma tools (zero third-party dependencies).
  kiwiControlCenterHelper = pkgs.writeShellScriptBin "tanix-cc-helper" ''
    export PATH="${lib.makeBinPath [
      pkgs.networkmanager
      pkgs.bluez
      pkgs.wireplumber
      pkgs.systemd
      pkgs.kdePackages.plasma-workspace
      pkgs.kdePackages.kconfig
      pkgs.kdePackages.systemsettings
      pkgs.kdePackages.kde-cli-tools
      pkgs.python3
      pkgs.coreutils
      pkgs.gnugrep
      pkgs.gawk
    ]}:$PATH"

    cmd="''${1:-status}"
    case "$cmd" in
      status)
        python3 - << 'PY'
import glob, json, re, subprocess

def sh(cmd):
    try:
        r = subprocess.run(cmd, capture_output=True, text=True, timeout=1.5)
        return r.stdout.strip()
    except Exception:
        return ""

net_raw = sh(["nmcli", "-t", "-f", "TYPE,STATE,CONNECTION", "dev"])
net_conn, net_lbl = False, "Disconnected"
for line in net_raw.splitlines():
    parts = line.split(":")
    if len(parts) >= 3 and parts[1] == "connected":
        net_conn = True
        net_lbl = parts[2] if parts[2] else ("Wi-Fi" if parts[0] == "wifi" else "Connected")
        break

bt_out = sh(["bluetoothctl", "show"])
if "Controller" not in bt_out:
    bt_on, bt_lbl = False, "Unavailable"
elif "Powered: yes" in bt_out:
    bt_on, bt_lbl = True, "On"
else:
    bt_on, bt_lbl = False, "Off"

dnd_cfg = sh(["kreadconfig6", "--file", "plasmanotifyrc", "--group", "DoNotDisturb", "--key", "Until"])
dnd_on = len(dnd_cfg) > 0 and dnd_cfg != "0"

night_out = sh(["busctl", "--user", "get-property", "org.kde.KWin", "/org/kde/KWin/NightLight",
                "org.kde.KWin.NightLight", "running"])
night_on = "true" in night_out.lower()

scheme = sh(["kreadconfig6", "--file", "kdeglobals", "--group", "General", "--key", "ColorScheme"])
light_theme = "light" in scheme.lower()

accent_raw = sh(["kreadconfig6", "--file", "kdeglobals", "--group", "General", "--key", "AccentColor"])
accent_hex = "#3584e4"
try:
    parts = [int(x.strip()) for x in accent_raw.split(",")[:3]]
    if len(parts) == 3:
        accent_hex = "#{:02x}{:02x}{:02x}".format(*parts)
except Exception:
    pass

bat_pct = -1
for p in sorted(glob.glob("/sys/class/power_supply/BAT*/capacity")):
    try:
        bat_pct = int(open(p).read().strip())
        break
    except Exception:
        pass

vol_out = sh(["wpctl", "get-volume", "@DEFAULT_AUDIO_SINK@"])
vol_pct, vol_muted = 75, False
if "Volume:" in vol_out:
    vol_muted = "MUTED" in vol_out
    try:
        val = float(vol_out.split("Volume:")[1].split()[0])
        vol_pct = max(0, min(100, int(round(val * 100))))
    except Exception:
        pass

sink_desc = "Built-in Audio"
sink_insp = sh(["wpctl", "inspect", "@DEFAULT_AUDIO_SINK@"])
for key in ("node.description =", "node.nick =", "device.product.name ="):
    m = re.search(rf'{re.escape(key)}\s*"([^"]+)"', sink_insp)
    if m:
        sink_desc = m.group(1)
        break

b_cur = sh(["busctl", "--user", "call", "org.kde.Solid.PowerManagement",
            "/org/kde/Solid/PowerManagement/Actions/BrightnessControl",
            "org.kde.Solid.PowerManagement.Actions.BrightnessControl", "brightness"])
b_max = sh(["busctl", "--user", "call", "org.kde.Solid.PowerManagement",
            "/org/kde/Solid/PowerManagement/Actions/BrightnessControl",
            "org.kde.Solid.PowerManagement.Actions.BrightnessControl", "brightnessMax"])
bright_pct = 80
try:
    cur = int(b_cur.split()[-1])
    mx = int(b_max.split()[-1])
    if mx > 0:
        bright_pct = max(5, min(100, int(round(cur * 100 / mx))))
except Exception:
    pass

media_title, media_artist, media_playing, media_art = "Not Playing", "No active media", False, ""
names = sh(["busctl", "--user", "list", "--acquired", "--no-legend"])
player = ""
for line in names.splitlines():
    tok = line.split()[0] if line.split() else ""
    if tok.startswith("org.mpris.MediaPlayer2."):
        player = tok
        break
if player:
    pst = sh(["busctl", "--user", "get-property", player, "/org/mpris/MediaPlayer2",
              "org.mpris.MediaPlayer2.Player", "PlaybackStatus"])
    media_playing = "playing" in pst.lower()
    meta = sh(["busctl", "--user", "get-property", player, "/org/mpris/MediaPlayer2",
               "org.mpris.MediaPlayer2.Player", "Metadata"])
    tm = re.search(r'"xesam:title"\s+s\s+"([^"]+)"', meta)
    am = re.search(r'"xesam:artist"\s+as\s+\d+\s+"([^"]+)"', meta)
    artm = re.search(r'"mpris:artUrl"\s+s\s+"([^"]+)"', meta)
    if tm:
        media_title = tm.group(1)
    if am:
        media_artist = am.group(1)
    if artm:
        media_art = artm.group(1)

print(json.dumps({
    "netStatus": net_lbl,
    "netConnected": net_conn,
    "btStatus": bt_lbl,
    "btOn": bt_on,
    "dndOn": dnd_on,
    "nightOn": night_on,
    "lightTheme": light_theme,
    "accentHex": accent_hex,
    "batteryPct": bat_pct,
    "sinkDesc": sink_desc,
    "volumePct": vol_pct,
    "volumeMuted": vol_muted,
    "brightnessPct": bright_pct,
    "mediaTitle": media_title,
    "mediaArtist": media_artist,
    "mediaPlaying": media_playing,
    "mediaArt": media_art,
}))
PY
        ;;
      open-network)
        kcmshell6 kcm_networkmanagement >/dev/null 2>&1 &
        ;;
      toggle-bt)
        if bluetoothctl show 2>/dev/null | grep -q "Powered: yes"; then
          bluetoothctl power off >/dev/null 2>&1 || true
        else
          bluetoothctl power on >/dev/null 2>&1 || kcmshell6 kcm_bluetooth >/dev/null 2>&1 &
        fi
        ;;
      open-audio)
        kcmshell6 kcm_pulseaudio >/dev/null 2>&1 &
        ;;
      open-power)
        kcmshell6 kcm_powerdevilprofilesconfig >/dev/null 2>&1 &
        ;;
      open-settings)
        systemsettings >/dev/null 2>&1 &
        ;;
      lock-screen)
        loginctl lock-session >/dev/null 2>&1 || true
        ;;
      logout)
        busctl --user call org.kde.LogoutPrompt /LogoutPrompt promptLogout >/dev/null 2>&1 || \
          loginctl terminate-user "$USER" >/dev/null 2>&1 || true
        ;;
      poweroff)
        busctl --user call org.kde.LogoutPrompt /LogoutPrompt promptShutDown >/dev/null 2>&1 || \
          systemctl poweroff >/dev/null 2>&1 || true
        ;;
      set-accent)
        rgb="''${2:-53,132,228}"
        kwriteconfig6 --file kdeglobals --group General --key AccentColor "$rgb" || true
        scheme=$(kreadconfig6 --file kdeglobals --group General --key ColorScheme 2>/dev/null || true)
        [ -n "$scheme" ] && plasma-apply-colorscheme --accent-color "$rgb" "$scheme" >/dev/null 2>&1 || true
        ;;
      open-about)
        kcmshell6 kcm_about-distro >/dev/null 2>&1 &
        ;;
      open-display)
        kcmshell6 kcm_kscreen >/dev/null 2>&1 &
        ;;
      open-files)
        PATH="$PATH:/run/current-system/sw/bin" dolphin >/dev/null 2>&1 &
        ;;
      open-terminal)
        PATH="$PATH:/run/current-system/sw/bin" konsole >/dev/null 2>&1 &
        ;;
      open-editor)
        PATH="$PATH:/run/current-system/sw/bin" kate >/dev/null 2>&1 &
        ;;
      open-screenshot)
        PATH="$PATH:/run/current-system/sw/bin" spectacle >/dev/null 2>&1 &
        ;;
      open-monitor)
        PATH="$PATH:/run/current-system/sw/bin" plasma-systemmonitor >/dev/null 2>&1 &
        ;;
      open-place)
        target="''${2:-home}"
        case "$target" in
          home) uri="$HOME" ;;
          desktop) uri="$(xdg-user-dir DESKTOP 2>/dev/null || echo "$HOME/Desktop")" ;;
          downloads) uri="$(xdg-user-dir DOWNLOAD 2>/dev/null || echo "$HOME/Downloads")" ;;
          documents) uri="$(xdg-user-dir DOCUMENTS 2>/dev/null || echo "$HOME/Documents")" ;;
          pictures) uri="$(xdg-user-dir PICTURES 2>/dev/null || echo "$HOME/Pictures")" ;;
          root) uri="/" ;;
          trash) uri="trash:/" ;;
          *) uri="$HOME" ;;
        esac
        PATH="$PATH:/run/current-system/sw/bin" dolphin "$uri" >/dev/null 2>&1 &
        ;;
      kwin-overview)
        busctl --user call org.kde.kglobalaccel /component/kwin org.kde.kglobalaccel.Component invokeShortcut s "Overview" >/dev/null 2>&1 || true
        ;;
      kwin-desktop)
        busctl --user call org.kde.kglobalaccel /component/kwin org.kde.kglobalaccel.Component invokeShortcut s "Show Desktop" >/dev/null 2>&1 || true
        ;;
      toggle-spotlight)
        busctl --user call org.kde.krunner /App org.kde.krunner.App toggleDisplay >/dev/null 2>&1 || krunner >/dev/null 2>&1 &
        ;;
      toggle-dnd)
        cur=$(kreadconfig6 --file plasmanotifyrc --group DoNotDisturb --key Until 2>/dev/null || true)
        if [ -n "$cur" ] && [ "$cur" != "0" ]; then
          kwriteconfig6 --file plasmanotifyrc --group DoNotDisturb --key Until --delete || true
        else
          kwriteconfig6 --file plasmanotifyrc --group DoNotDisturb --key Until "$(date -d '+8 hours' -Iseconds 2>/dev/null || echo '2099-01-01T00:00:00')" || true
        fi
        ;;
      toggle-night)
        busctl --user call org.kde.KWin /org/kde/KWin/NightLight org.kde.KWin.NightLight toggle >/dev/null 2>&1 || true
        ;;
      toggle-theme)
        scheme=$(kreadconfig6 --file kdeglobals --group General --key ColorScheme 2>/dev/null || true)
        lnf=$(kreadconfig6 --file kdeglobals --group KDE --key LookAndFeelPackage 2>/dev/null || true)
        if echo "$scheme $lnf" | grep -iq "sint"; then
          if echo "$scheme" | grep -iq "light"; then
            plasma-apply-colorscheme SintDark >/dev/null 2>&1 || plasma-apply-colorscheme BreezeDark >/dev/null 2>&1 || true
          else
            plasma-apply-colorscheme SintLight >/dev/null 2>&1 || plasma-apply-colorscheme BreezeLight >/dev/null 2>&1 || true
          fi
        elif echo "$scheme" | grep -iq "light"; then
          plasma-apply-colorscheme TanixKiwiDark >/dev/null 2>&1 || plasma-apply-colorscheme BreezeDark >/dev/null 2>&1 || true
        else
          plasma-apply-colorscheme TanixKiwiLight >/dev/null 2>&1 || plasma-apply-colorscheme BreezeLight >/dev/null 2>&1 || true
        fi
        ;;
      toggle-mute)
        wpctl set-mute @DEFAULT_AUDIO_SINK@ toggle >/dev/null 2>&1 || true
        ;;
      set-volume)
        pct="''${2:-50}"
        wpctl set-volume @DEFAULT_AUDIO_SINK@ "''${pct}%" >/dev/null 2>&1 || true
        ;;
      set-brightness)
        pct="''${2:-80}"
        mx=$(busctl --user call org.kde.Solid.PowerManagement /org/kde/Solid/PowerManagement/Actions/BrightnessControl org.kde.Solid.PowerManagement.Actions.BrightnessControl brightnessMax 2>/dev/null | awk '{print $NF}')
        if [ -n "$mx" ] && [ "$mx" -gt 0 ] 2>/dev/null; then
          val=$(( mx * pct / 100 ))
          busctl --user call org.kde.Solid.PowerManagement /org/kde/Solid/PowerManagement/Actions/BrightnessControl org.kde.Solid.PowerManagement.Actions.BrightnessControl setBrightness i "$val" >/dev/null 2>&1 || true
        fi
        ;;
      media-playpause|media-next|media-prev)
        player=$(busctl --user list --acquired --no-legend 2>/dev/null | awk '/^org\.mpris\.MediaPlayer2\./ {print $1; exit}')
        if [ -n "$player" ]; then
          case "$cmd" in
            media-playpause) method=PlayPause ;;
            media-next) method=Next ;;
            media-prev) method=Previous ;;
          esac
          busctl --user call "$player" /org/mpris/MediaPlayer2 org.mpris.MediaPlayer2.Player "$method" >/dev/null 2>&1 || true
        fi
        ;;
    esac
  '';

  kiwiControlCenter = pkgs.runCommand "tanix-kiwi-control-center" { } ''
    mkdir -p $out/share/plasma/plasmoids
    for p in org.tanix.controlcenter org.tanix.activeapp org.tanix.places org.tanix.tools org.tanix.spotlight; do
      cp -r ${./assets/plasma/plasmoids}/$p $out/share/plasma/plasmoids/$p
    done
  '';
in
{
  options.tanix.kiwi.enable = lib.mkOption {
    type = lib.types.bool;
    default = true;
    description = ''
      Enable the Tanix Kiwi KDE Plasma theme (global menu bar,
      floating Liquid Gel dock, left window buttons, Tanix Kiwi icons, and
      Tanix Kiwi Dark/Light Global Themes). Automatically yields if
      tanix.kdekute.enable is set.
    '';
  };

  config = lib.mkIf (branding.enable && plasma) (
    lib.mkMerge [
      # Always install the Kiwi themes, Plasma Style, Color Schemes, and native
      # Control Center plasmoid so users can use or switch to them anytime.
      {
        environment.systemPackages = [
          kiwiColorSchemes
          kiwiPlasmaStyle
          kiwiGlobalThemes
          kiwiControlCenter
          kiwiControlCenterHelper
        ];
        environment.pathsToLink = [
          "/share/color-schemes"
          "/share/plasma"
        ];
      }

      (lib.mkIf (cfg.enable && !config.tanix.kdekute.enable && !config.tanix.sint.enable) {
        tanix.desktop.iconTheme = lib.mkDefault "tanix-icon-theme-kiwi";
        tanix.branding.wallpaper = lib.mkIf (!config.tanix.security.enable) (lib.mkDefault "dark");
      })
    ]
  );
}
