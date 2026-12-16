# Tanix Sint KDE Plasma theme.
#
# Obsidian matte dark theme built purely from stock KDE Plasma 6 parts and
# self-contained theme assets under ./assets:
#
#   - Obsidian black wallpaper with diagonal charcoal grain curve (`Tanix-sint`)
#   - Matte `#08090C` top bar (monochrome glyph, active app, Global Menu, Places,
#     Actions, pixel-aligned monochrome status icons, Spotlight, Sint Control Center,
#     and compact single-line Date & Time clock)
#   - Centered floating matte dock (`#17191E`, 1px `#2C3039` hairline, swapped
#     default pinned apps, running indicator dot, Downloads folder, Trash)
#   - KDE default right-side window controls (`ButtonsOnLeft=M`, `ButtonsOnRight=IAX`)
#   - Freeform 2.5D object icon theme (`tanix-icon-theme-sint`, authored SVGs
#     matching the Sint design language with Breeze fallback; ready for upstream
#     singularityos-lab/iride + singularityos-lab/singularity-themes SVG layering)
#   - Dedicated `tanix-sint` matte Plasma Style, `SintDark` / `SintLight` color
#     schemes, and `org.tanix.sint.{dark,light}` Global Themes
{
  config,
  lib,
  pkgs,
  ...
}:

let
  cfg = config.tanix.sint;
  plasma = config.services.desktopManager.plasma6.enable;
  branding = config.tanix.branding;
  extras = config.tanix.desktop.extras;
  security = branding.wallpaper == "security";
  darkAccent = if security then branding.accentColor else "53,132,228";
  darkAccentHex = if security then "#B22234" else "#3584E4";
  darkWall = if security then "Tanix-security" else "Tanix-sint";

  # Swapped Workstation / Security / Live dock pinned launchers built from real
  # installed .desktop entries (avoids dangling pins on trimmed live ISOs).
  dockLaunchers =
    if security then
      [
        "applications:org.kde.dolphin.desktop"
        "applications:firefox.desktop"
        "applications:org.kde.kate.desktop"
        "applications:org.kde.konsole.desktop"
        "applications:org.wireshark.Wireshark.desktop"
        "applications:systemsettings.desktop"
      ]
    else if extras.enable then
      [
        "applications:org.kde.dolphin.desktop"
        "applications:firefox.desktop"
        "applications:org.kde.kate.desktop"
        "applications:org.kde.kcalc.desktop"
        "applications:org.kde.konsole.desktop"
        "applications:org.kde.discover.desktop"
        "applications:systemsettings.desktop"
      ]
    else
      [
        "applications:org.kde.dolphin.desktop"
        "applications:firefox.desktop"
        "applications:org.kde.kate.desktop"
        "applications:org.kde.konsole.desktop"
        "applications:systemsettings.desktop"
      ];

  sintLayoutScript = pkgs.writeText "tanix-sint-layout.js" (
    builtins.replaceStrings [ "@LAUNCHERS@" ] [ (builtins.toJSON dockLaunchers) ] (
      builtins.readFile ./assets/sint-layout.js
    )
  );

  sintPreviewSvg =
    {
      bg0,
      bgWave,
      barBg,
      barFg,
      winBg,
      winBar,
      dockBg,
      accent,
    }:
    pkgs.writeText "tanix-sint-preview.svg" ''
      <svg xmlns="http://www.w3.org/2000/svg" width="800" height="500" viewBox="0 0 800 500">
        <rect width="800" height="500" fill="${bg0}"/>
        <path d="M 0 390 C 210 350, 390 345, 550 220 C 655 135, 735 65, 800 0 L 800 500 L 0 500 Z" fill="${bgWave}" fill-opacity="0.72"/>
        <!-- Matte top menu bar -->
        <rect x="0" y="0" width="800" height="24" fill="${barBg}" fill-opacity="0.95"/>
        <circle cx="15" cy="12" r="5" fill="none" stroke="${barFg}" stroke-width="2"/>
        <rect x="28" y="9" width="32" height="6" rx="3" fill="${barFg}" fill-opacity="0.90"/>
        <rect x="68" y="9" width="22" height="6" rx="3" fill="${barFg}" fill-opacity="0.48"/>
        <rect x="98" y="9" width="24" height="6" rx="3" fill="${barFg}" fill-opacity="0.48"/>
        <rect x="720" y="9" width="62" height="6" rx="3" fill="${barFg}" fill-opacity="0.82"/>
        <!-- Matte window with KDE default right-side circular buttons -->
        <rect x="128" y="68" width="544" height="332" rx="14" fill="${winBg}" stroke="${barFg}" stroke-opacity="0.14" stroke-width="1"/>
        <path d="M142 68 H658 A14 14 0 0 1 672 82 V102 H128 V82 A14 14 0 0 1 142 68 Z" fill="${winBar}"/>
        <circle cx="614" cy="85" r="7" fill="${barFg}" fill-opacity="0.14"/>
        <circle cx="634" cy="85" r="7" fill="${barFg}" fill-opacity="0.14"/>
        <circle cx="654" cy="85" r="7" fill="${barFg}" fill-opacity="0.22"/>
        <rect x="148" y="122" width="136" height="258" rx="10" fill="${barFg}" fill-opacity="0.04"/>
        <rect x="160" y="138" width="112" height="22" rx="6" fill="${accent}" fill-opacity="0.28"/>
        <rect x="304" y="132" width="210" height="14" rx="4" fill="${barFg}" fill-opacity="0.22"/>
        <rect x="304" y="162" width="336" height="10" rx="4" fill="${barFg}" fill-opacity="0.10"/>
        <rect x="304" y="184" width="290" height="10" rx="4" fill="${barFg}" fill-opacity="0.10"/>
        <!-- Centered floating matte charcoal dock -->
        <rect x="210" y="428" width="380" height="56" rx="18" fill="${dockBg}" stroke="${barFg}" stroke-opacity="0.18" stroke-width="1.2"/>
        <rect x="230" y="439" width="32" height="34" rx="8" fill="#e5e7eb"/>
        <line x1="274" y1="442" x2="274" y2="470" stroke="${barFg}" stroke-opacity="0.18" stroke-width="1.5"/>
        <rect x="286" y="439" width="34" height="34" rx="9" fill="#129ae8"/>
        <rect x="330" y="439" width="34" height="34" rx="9" fill="#f97316"/>
        <rect x="374" y="439" width="34" height="34" rx="9" fill="#f59e0b"/>
        <rect x="418" y="439" width="34" height="34" rx="9" fill="#16a34a"/>
        <rect x="462" y="439" width="34" height="34" rx="9" fill="#2563eb"/>
        <line x1="508" y1="442" x2="508" y2="470" stroke="${barFg}" stroke-opacity="0.18" stroke-width="1.5"/>
        <rect x="520" y="439" width="52" height="34" rx="9" fill="#3b82f6"/>
      </svg>
    '';

  darkPreview = sintPreviewSvg {
    bg0 = "#000000";
    bgWave = "#1c2028";
    barBg = "#08090c";
    barFg = "#f3f4f6";
    winBg = "#191c22";
    winBar = "#20242c";
    dockBg = "#17191e";
    accent = darkAccentHex;
  };

  lightPreview = sintPreviewSvg {
    bg0 = "#f3f4f6";
    bgWave = "#e5e7eb";
    barBg = "#ffffff";
    barFg = "#111827";
    winBg = "#ffffff";
    winBar = "#f3f4f6";
    dockBg = "#f8fafc";
    accent = "#3584e4";
  };

  sintColorSchemes = pkgs.runCommand "tanix-sint-color-schemes" { } ''
    mkdir -p $out/share/color-schemes

    cat > $out/share/color-schemes/SintDark.colors << 'EOF'
    [ColorEffects:Disabled]
    Color=48,52,60
    ColorAmount=0
    ColorEffect=0
    ContrastAmount=0.65
    ContrastEffect=1
    IntensityAmount=0.1
    IntensityEffect=2

    [ColorEffects:Inactive]
    ChangeSelectionColor=true
    Color=96,102,114
    ColorAmount=0.025
    ColorEffect=2
    ContrastAmount=0.1
    ContrastEffect=2
    Enable=false
    IntensityAmount=0
    IntensityEffect=0

    [Colors:Button]
    BackgroundAlternate=48,53,64
    BackgroundNormal=42,46,56
    DecorationFocus=${darkAccent}
    DecorationHover=84,152,236
    ForegroundActive=${darkAccent}
    ForegroundInactive=136,142,154
    ForegroundLink=104,168,244
    ForegroundNegative=239,68,68
    ForegroundNeutral=245,158,11
    ForegroundNormal=243,244,246
    ForegroundPositive=34,197,94
    ForegroundVisited=168,85,247

    [Colors:Complementary]
    BackgroundAlternate=23,25,31
    BackgroundNormal=8,9,12
    DecorationFocus=${darkAccent}
    DecorationHover=84,152,236
    ForegroundActive=${darkAccent}
    ForegroundInactive=136,142,154
    ForegroundLink=104,168,244
    ForegroundNegative=239,68,68
    ForegroundNeutral=245,158,11
    ForegroundNormal=243,244,246
    ForegroundPositive=34,197,94
    ForegroundVisited=168,85,247

    [Colors:Header]
    BackgroundAlternate=27,30,37
    BackgroundNormal=32,36,44
    DecorationFocus=${darkAccent}
    DecorationHover=84,152,236
    ForegroundActive=${darkAccent}
    ForegroundInactive=136,142,154
    ForegroundLink=104,168,244
    ForegroundNegative=239,68,68
    ForegroundNeutral=245,158,11
    ForegroundNormal=243,244,246
    ForegroundPositive=34,197,94
    ForegroundVisited=168,85,247

    [Colors:Selection]
    BackgroundAlternate=41,115,204
    BackgroundNormal=${darkAccent}
    DecorationFocus=${darkAccent}
    DecorationHover=84,152,236
    ForegroundActive=255,255,255
    ForegroundInactive=224,236,255
    ForegroundLink=255,255,255
    ForegroundNegative=252,165,165
    ForegroundNeutral=252,211,77
    ForegroundNormal=255,255,255
    ForegroundPositive=134,239,172
    ForegroundVisited=216,180,254

    [Colors:Tooltip]
    BackgroundAlternate=32,36,44
    BackgroundNormal=23,25,31
    DecorationFocus=${darkAccent}
    DecorationHover=84,152,236
    ForegroundActive=${darkAccent}
    ForegroundInactive=136,142,154
    ForegroundLink=104,168,244
    ForegroundNegative=239,68,68
    ForegroundNeutral=245,158,11
    ForegroundNormal=243,244,246
    ForegroundPositive=34,197,94
    ForegroundVisited=168,85,247

    [Colors:View]
    BackgroundAlternate=27,30,37
    BackgroundNormal=21,24,30
    DecorationFocus=${darkAccent}
    DecorationHover=84,152,236
    ForegroundActive=${darkAccent}
    ForegroundInactive=136,142,154
    ForegroundLink=104,168,244
    ForegroundNegative=239,68,68
    ForegroundNeutral=245,158,11
    ForegroundNormal=243,244,246
    ForegroundPositive=34,197,94
    ForegroundVisited=168,85,247

    [Colors:Window]
    BackgroundAlternate=32,36,44
    BackgroundNormal=25,28,34
    DecorationFocus=${darkAccent}
    DecorationHover=84,152,236
    ForegroundActive=${darkAccent}
    ForegroundInactive=136,142,154
    ForegroundLink=104,168,244
    ForegroundNegative=239,68,68
    ForegroundNeutral=245,158,11
    ForegroundNormal=243,244,246
    ForegroundPositive=34,197,94
    ForegroundVisited=168,85,247

    [General]
    ColorScheme=SintDark
    Name=Tanix Sint Dark
    shadeSortColumn=true

    [WM]
    activeBackground=32,36,44
    activeBlend=243,244,246
    activeForeground=243,244,246
    inactiveBackground=25,28,34
    inactiveBlend=124,130,142
    inactiveForeground=124,130,142
    EOF

    cat > $out/share/color-schemes/SintLight.colors << 'EOF'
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
    BackgroundAlternate=229,231,235
    BackgroundNormal=243,244,246
    DecorationFocus=53,132,228
    DecorationHover=84,152,236
    ForegroundActive=53,132,228
    ForegroundInactive=107,114,128
    ForegroundLink=37,99,235
    ForegroundNegative=220,38,38
    ForegroundNeutral=217,119,6
    ForegroundNormal=17,24,39
    ForegroundPositive=22,163,74
    ForegroundVisited=147,51,234

    [Colors:Complementary]
    BackgroundAlternate=243,244,246
    BackgroundNormal=255,255,255
    DecorationFocus=53,132,228
    DecorationHover=84,152,236
    ForegroundActive=53,132,228
    ForegroundInactive=107,114,128
    ForegroundLink=37,99,235
    ForegroundNegative=220,38,38
    ForegroundNeutral=217,119,6
    ForegroundNormal=17,24,39
    ForegroundPositive=22,163,74
    ForegroundVisited=147,51,234

    [Colors:Header]
    BackgroundAlternate=229,231,235
    BackgroundNormal=243,244,246
    DecorationFocus=53,132,228
    DecorationHover=84,152,236
    ForegroundActive=53,132,228
    ForegroundInactive=107,114,128
    ForegroundLink=37,99,235
    ForegroundNegative=220,38,38
    ForegroundNeutral=217,119,6
    ForegroundNormal=17,24,39
    ForegroundPositive=22,163,74
    ForegroundVisited=147,51,234

    [Colors:Selection]
    BackgroundAlternate=41,115,204
    BackgroundNormal=53,132,228
    DecorationFocus=53,132,228
    DecorationHover=84,152,236
    ForegroundActive=255,255,255
    ForegroundInactive=224,236,255
    ForegroundLink=255,255,255
    ForegroundNegative=254,202,202
    ForegroundNeutral=253,230,138
    ForegroundNormal=255,255,255
    ForegroundPositive=187,247,208
    ForegroundVisited=233,213,255

    [Colors:Tooltip]
    BackgroundAlternate=243,244,246
    BackgroundNormal=255,255,255
    DecorationFocus=53,132,228
    DecorationHover=84,152,236
    ForegroundActive=53,132,228
    ForegroundInactive=107,114,128
    ForegroundLink=37,99,235
    ForegroundNegative=220,38,38
    ForegroundNeutral=217,119,6
    ForegroundNormal=17,24,39
    ForegroundPositive=22,163,74
    ForegroundVisited=147,51,234

    [Colors:View]
    BackgroundAlternate=249,250,251
    BackgroundNormal=255,255,255
    DecorationFocus=53,132,228
    DecorationHover=84,152,236
    ForegroundActive=53,132,228
    ForegroundInactive=107,114,128
    ForegroundLink=37,99,235
    ForegroundNegative=220,38,38
    ForegroundNeutral=217,119,6
    ForegroundNormal=17,24,39
    ForegroundPositive=22,163,74
    ForegroundVisited=147,51,234

    [Colors:Window]
    BackgroundAlternate=229,231,235
    BackgroundNormal=243,244,246
    DecorationFocus=53,132,228
    DecorationHover=84,152,236
    ForegroundActive=53,132,228
    ForegroundInactive=107,114,128
    ForegroundLink=37,99,235
    ForegroundNegative=220,38,38
    ForegroundNeutral=217,119,6
    ForegroundNormal=17,24,39
    ForegroundPositive=22,163,74
    ForegroundVisited=147,51,234

    [General]
    ColorScheme=SintLight
    Name=Tanix Sint Light
    shadeSortColumn=true

    [WM]
    activeBackground=243,244,246
    activeBlend=17,24,39
    activeForeground=17,24,39
    inactiveBackground=229,231,235
    inactiveBlend=107,114,128
    inactiveForeground=107,114,128
    EOF
  '';

  sintPlasmaStyle = pkgs.runCommand "tanix-sint-plasma-style" { } ''
    mkdir -p $out/share/plasma/desktoptheme
    cp -r ${./assets/plasma/desktoptheme/tanix-sint} $out/share/plasma/desktoptheme/tanix-sint
  '';

  # Upstream GPL-3.0 2.5D SVG icon set layered beneath Tanix Sint overrides.
  singularityThemesSrc = pkgs.fetchFromGitHub {
    owner = "singularityos-lab";
    repo = "singularity-themes";
    rev = "5df8ce3316312b624c9727782fb4a212595a0b52";
    hash = "sha256-11lCJoS4abmjL8uL4ZqOJuLMaYeFd/dCHnjWRDM6bSo=";
  };

  # Packages upstream Singularity scalable SVGs (blue-accented folders +
  # KDE ColorScheme-Text symbolic icons) beneath custom Tanix Sint SVG overrides
  # and resolves all aliases.tsv symlinks. Keeps all existing Tanix icon themes
  # completely untouched.
  sintIconTheme =
    pkgs.runCommand "tanix-icon-theme-sint"
      {
        nativeBuildInputs = [ pkgs.python3 ];
      }
      ''
        dst=$out/share/icons/tanix-icon-theme-sint
        mkdir -p "$dst/scalable"
        cp -rd ${singularityThemesSrc}/Singularity/scalable/. "$dst/scalable/"
        cp ${singularityThemesSrc}/LICENSE "$dst/LICENSE.upstream"
        chmod -R u+w "$dst"

        # Recolor upstream folder templates to #3584e4 blue, adapt #2e3436
        # monochrome symbolic SVGs to KDE ColorScheme-Text, and remove any
        # upstream distro-branded filenames before overlaying custom Sint SVGs.
        SINT_DST="$dst" UPSTREAM_SRC="${singularityThemesSrc}" python3 - << 'PY'
        import importlib.util, os, re

        dst = os.environ["SINT_DST"]
        upstream = os.environ["UPSTREAM_SRC"]
        spec = importlib.util.spec_from_file_location(
            "accent_icons", os.path.join(upstream, "tools", "accent-icons.py")
        )
        accent_mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(accent_mod)

        STYLE_TAG = '<style id="current-color-scheme">.ColorScheme-Text{color:#eff0f1;}</style>'

        for root, _, files in os.walk(os.path.join(dst, "scalable")):
            for fn in sorted(files):
                p = os.path.join(root, fn)
                if "sinty" in fn.lower():
                    os.unlink(p)
                    continue
                if os.path.islink(p):
                    if "sinty" in os.readlink(p).lower():
                        os.unlink(p)
                    continue
                if not fn.endswith(".svg"):
                    continue

                with open(p, encoding="utf-8") as fh:
                    txt = fh.read()

                changed = False
                if accent_mod.is_template(p):
                    txt = accent_mod.recolor(txt, "blue")
                    changed = True

                if "#2e3436" in txt.lower():
                    if "current-color-scheme" not in txt:
                        txt = re.sub(r"(<svg\b[^>]*>)", r"\1" + STYLE_TAG, txt, count=1)
                    txt = re.sub(r'fill="#2e3436"', 'class="ColorScheme-Text" fill="currentColor"', txt, flags=re.I)
                    txt = re.sub(r'stroke="#2e3436"', 'class="ColorScheme-Text" stroke="currentColor"', txt, flags=re.I)
                    txt = re.sub(r"#2e3436", "currentColor", txt, flags=re.I)
                    changed = True

                if changed:
                    with open(p, "w", encoding="utf-8") as fh:
                        fh.write(txt)

        # Keep dock/places Trash unified on our custom Sint Trash icon.
        trash_status = os.path.join(dst, "scalable", "status", "user-trash-full.svg")
        if os.path.lexists(trash_status):
            os.unlink(trash_status)
        PY

        # Layer custom Tanix Sint SVGs, index.theme, and aliases.tsv on top.
        cp -rd --remove-destination ${./assets/icons/tanix-icon-theme-sint}/. "$dst/"
        chmod -R u+w "$dst"

        SINT_DST="$dst" python3 - << 'PY'
        import os

        dst = os.environ["SINT_DST"]
        aliases_path = os.path.join(dst, "aliases.tsv")
        if os.path.exists(aliases_path):
            with open(aliases_path, encoding="utf-8") as fh:
                for raw in fh:
                    line = raw.strip()
                    if not line:
                        continue
                    cat, alias, target = line.split("\t")
                    link_path = os.path.join(dst, "scalable", cat, f"{alias}.svg")
                    target_file = f"{target}.svg"
                    target_path = os.path.join(dst, "scalable", cat, target_file)
                    if not os.path.exists(target_path):
                        continue
                    # Force all Sint aliases (apps, places, and 22x22 tray status) over
                    # any colliding upstream Singularity SVGs so every alias resolves to
                    # our straight-facing 2.5D Sint icons.
                    force = cat in ("apps", "places", "status")
                    if os.path.lexists(link_path):
                        if not force:
                            continue
                        os.unlink(link_path)
                    os.symlink(target_file, link_path)
            os.remove(aliases_path)

        # Verify all SVGs parse as valid XML, no broken symlinks exist, and no
        # excluded upstream filenames remain.
        import xml.etree.ElementTree as ET
        broken = []
        for root, _, files in os.walk(dst):
            for fn in files:
                assert "sinty" not in fn.lower(), f"excluded filename {fn}"
                p = os.path.join(root, fn)
                if os.path.islink(p):
                    if not os.path.exists(p):
                        broken.append((p, os.readlink(p)))
                elif fn.endswith(".svg"):
                    ET.parse(p)
        assert not broken, f"broken symlinks in sintIconTheme: {broken}"
        PY
      '';

  sintControlCenter = pkgs.runCommand "tanix-sint-control-center" { } ''
    mkdir -p $out/share/plasma/plasmoids
    cp -r ${./assets/plasma/plasmoids/org.tanix.sint.controlcenter} $out/share/plasma/plasmoids/org.tanix.sint.controlcenter
  '';

  sintGlobalThemes =
    pkgs.runCommand "tanix-sint-global-themes"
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
        Theme=tanix-icon-theme-sint

        [plasmarc][Theme]
        name=tanix-sint

        [Wallpaper]
        Image=$wall

        [kcminputrc][Mouse]
        cursorTheme=breeze_cursors

        [kwinrc][org.kde.kdecoration2]
        library=org.kde.breeze
        theme=Breeze
        ButtonsOnLeft=M
        ButtonsOnRight=IAX

        [KSplash]
        Theme=org.tanix.splash
        EOF

          cp ${sintLayoutScript} "$dir/contents/layouts/org.kde.plasma.desktop-layout.js"
          resvg --width 800 "$preview" "$dir/contents/previews/preview.png"
        }

        install_theme \
          "org.tanix.sint.dark" \
          "Tanix Sint Dark" \
          "Obsidian matte dark Plasma theme with swapped dock apps, matte Control Center, right KDE window buttons, and Tanix Sint icons" \
          "SintDark" \
          "${darkWall}" \
          "${darkPreview}" \
          "${darkAccent}"

        install_theme \
          "org.tanix.sint.light" \
          "Tanix Sint Light" \
          "Clean light Plasma companion theme with matte bar, floating dock, right KDE window buttons, and Tanix Sint icons" \
          "SintLight" \
          "Tanix-light" \
          "${lightPreview}" \
          "53,132,228"
      '';
in
{
  options.tanix.sint.enable = lib.mkOption {
    type = lib.types.bool;
    default = true;
    description = ''
      Enable the Tanix Sint KDE Plasma theme (pure obsidian dark palette,
      matte top bar and floating dock, swapped pinned launchers, KDE default
      right window buttons, freeform 2.5D Sint icons, and Sint Dark/Light
      Global Themes). Automatically yields if tanix.kdekute.enable is set.
    '';
  };

  config = lib.mkIf (branding.enable && (plasma || config.programs.hyprland.enable)) (
    lib.mkMerge [
      # Make Sint icon theme available on both Plasma and Hyprland.
      {
        environment.systemPackages = [ sintIconTheme ];
        environment.pathsToLink = [ "/share/icons" ];
      }

      (lib.mkIf plasma {
        environment.systemPackages = [
          sintColorSchemes
          sintPlasmaStyle
          sintControlCenter
          sintGlobalThemes
        ];
        environment.pathsToLink = [
          "/share/color-schemes"
          "/share/plasma"
        ];
      })

      (lib.mkIf (plasma && cfg.enable && !config.tanix.kdekute.enable) {
        tanix.desktop.iconTheme = lib.mkDefault "tanix-icon-theme-sint";
        tanix.branding.accentColor = lib.mkIf (!config.tanix.security.enable) (lib.mkDefault "53,132,228");
      })
    ]
  );
}
