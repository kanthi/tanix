# Tanix on KDE Plasma, beyond the layout in default.nix:
#
#   - Tanix wallpaper on the login screen (SDDM) and the lock screen
#   - the Tanix accent colour, on Plasma's stock Breeze theme
#   - the B2F ("Back to Future") default icon theme (16..256 px PNGs + SVG),
#     paired with KDE Modern Classic as fallback, plus Tanix Minimal Skue,
#     Tanix Glass, Tanix Minimal 3D, and Tanix Minimal switchable in Settings
#   - the B2F Liquid Glass Plasma Style (`b2f-glass`) for the floating dock
#   - a few extra everyday apps, and Flatpak with Flathub in Discover
#     (both left out of the Security Edition, see security.nix)
{
  config,
  lib,
  pkgs,
  ...
}:

let
  plasma = config.services.desktopManager.plasma6.enable;
  sddm = config.services.displayManager.sddm.enable;
  branding = config.tanix.branding;
  extras = config.tanix.desktop.extras;
  iconTheme = config.tanix.desktop.iconTheme;
  glassDock = config.tanix.desktop.glassDock;
  splash = config.tanix.desktop.splash;
  colorScheme = config.tanix.desktop.colorScheme;
  isDark = colorScheme == "dark";
  sintActive = config.tanix.sint.enable && !config.tanix.kdekute.enable;
  kiwiActive = config.tanix.kiwi.enable && !config.tanix.kdekute.enable && !config.tanix.sint.enable;
  kdeColorScheme =
    if sintActive then
      (if isDark then "SintDark" else "SintLight")
    else if kiwiActive then
      (if isDark then "TanixKiwiDark" else "TanixKiwiLight")
    else if isDark then
      "BreezeDark"
    else
      "BreezeLight";
  breezeSourceScheme = if isDark then "BreezeDark" else "BreezeLight";
  kdeLookAndFeel =
    if config.tanix.kdekute.enable then
      "org.tanix.kdekute.${colorScheme}"
    else if sintActive then
      "org.tanix.sint.${colorScheme}"
    else if kiwiActive then
      "org.tanix.kiwi.${colorScheme}"
    else if isDark then
      "org.kde.breezedark.desktop"
    else
      "org.kde.breeze.desktop";
  gtkPreferDark = if isDark then "1" else "0";
  security = branding.wallpaper == "security";

  kdeglobalsFile =
    pkgs.runCommand "tanix-kdeglobals"
      {
        nativeBuildInputs = [ pkgs.python3 ];
      }
      ''
        SRC_COLORS="${pkgs.kdePackages.breeze}/share/color-schemes/${breezeSourceScheme}.colors" \
        ACCENT="${branding.accentColor}" \
        SCHEME="${kdeColorScheme}" \
        ICON_THEME="${iconTheme}" \
        LNF="${kdeLookAndFeel}" \
        OUT="$out" \
        python3 - << 'PY'
        import os

        header = (
            "[General]\n"
            f"AccentColor={os.environ['ACCENT']}\n"
            f"ColorScheme={os.environ['SCHEME']}\n\n"
            "[Icons]\n"
            f"Theme={os.environ['ICON_THEME']}\n\n"
            "[KDE]\n"
            f"LookAndFeelPackage={os.environ['LNF']}\n\n"
        )

        kept = []
        skip_general = False
        with open(os.environ["SRC_COLORS"], encoding="utf-8") as fh:
            for line in fh:
                s = line.strip()
                if s.startswith("[") and s.endswith("]"):
                    skip_general = (s == "[General]")
                    if skip_general:
                        continue
                if not skip_general:
                    kept.append(line)

        with open(os.environ["OUT"], "w", encoding="utf-8") as fh:
            fh.write(header + "".join(kept).lstrip("\n"))
        PY
      '';

  splashBg = if security then "#1A0608" else "#0A1030";
  splashTrack = if security then "#4A141E" else "#223060";
  splashAccent = if security then "#E03F4F" else "#6A9BFF";

  ksplashEngine = if splash == "tanix" then "KSplashQML" else "none";
  ksplashTheme = if splash == "tanix" then "org.tanix.splash" else "None";

  # KDE Modern Classic (SVG remake of KDE 2/3 "KDE Classic") used as fallback
  # for B2F, preserving upstream license and metadata files.
  kdeModernClassicTarball = pkgs.fetchurl {
    url = "https://github.com/nzoomed/kde-modern-classic/releases/download/0.95/KDE-Modern-Classic-20261109.tar.gz";
    sha256 = "afb30b976d83c1706f87adc1fae10e6e14c5fdb33f59ed33e3567157e3dbe078";
  };

  # Render B2F's fixed-resolution PNG directories (16..256 px) from its
  # small-LOD and hero SVGs, create all resolution aliases, and install alongside
  # KDE Modern Classic and the existing Tanix icon themes.
  iconThemes =
    pkgs.runCommand "tanix-icon-themes"
      {
        nativeBuildInputs = [
          pkgs.resvg
          pkgs.python3
        ];
      }
      ''
        mkdir -p $out/share/icons
        for t in \
          agy-plush agy-plush-dark agy-toka agy-toka-dark \
          cx-frost cx-frost-dark cx-frost-mono cx-frost-mono-dark \
          cx-splash cx-splash-dark cx-splash-mono cx-splash-mono-dark \
          cx-toka cx-toka-dark cx-simple cx-simple-dark \
          tanix-icon-theme-kiwi tanix-minimal tanix-minimal-3d tanix-glass tanix-minimal-skue \
          cx-dimensional cx-modern cx-heritage cx-carbon-hardware cx-carbon cx-dune cx-signal \
          cx-skeu-dark cx-skeu-light cx-skue-sqared-dark cx-skue-sqared-light; do
          cp -rd ${./assets/icons}/$t $out/share/icons/
        done

        # Retain both desktop ID spellings when the source tree was synced from macOS.
        for theme in $out/share/icons/cx-frost*; do
          chmod -R u+w "$theme"
          for size in scalable 16x16 22x22; do
            dir="$theme/$size/apps"
            [ -d "$dir" ] || continue
            for suffix in .svg -symbolic.svg; do
              [ -e "$dir/Alacritty$suffix" ] && ln -sf "Alacritty$suffix" "$dir/alacritty$suffix"
              [ -e "$dir/clock$suffix" ] && ln -sf "clock$suffix" "$dir/org.gnome.Clocks$suffix"
              [ -e "$dir/clock$suffix" ] && ln -sf "clock$suffix" "$dir/org.gnome.clocks$suffix"
            done
          done
        done

        # Center tanix-icon-theme-kiwi status icons into an optical ~14.5px box inside
        # 22x22 slots so tray icons sync cleanly with Spotlight, Control Center, and clock.
        chmod -R u+w $out/share/icons/tanix-icon-theme-kiwi/scalable/status
        KIWI_STATUS=$out/share/icons/tanix-icon-theme-kiwi/scalable/status python3 - << 'PY'
        import glob, os
        for p in glob.glob(os.path.join(os.environ["KIWI_STATUS"], "*.svg")):
            if os.path.islink(p):
                continue
            txt = open(p, encoding="utf-8").read()
            if 'viewBox="0 0 22 22"' in txt:
                txt = txt.replace('viewBox="0 0 22 22"', 'viewBox="-4 -4 30 30"', 1)
                open(p, "w", encoding="utf-8").write(txt)
        PY

        ${lib.optionalString (!config.tanix.desktop.slimIsoAssets) ''
          tar --no-same-owner -xzf ${kdeModernClassicTarball} -C $out/share/icons

          b2f_src=${./assets/icons/b2f}
          b2f_dst=$out/share/icons/b2f
          mkdir -p $b2f_dst/scalable $b2f_dst/16x16 $b2f_dst/22x22
          cp $b2f_src/index.theme $b2f_dst/index.theme
          cp -rd $b2f_src/scalable/. $b2f_dst/scalable/
          cp -rd $b2f_src/16x16/status $b2f_dst/16x16/status
          cp -rd $b2f_src/22x22/status $b2f_dst/22x22/status
          chmod -R u+w $b2f_dst

          B2F_SRC=$b2f_src B2F_DST=$b2f_dst python3 - << 'PY'
          import concurrent.futures, os, subprocess

          src = os.environ["B2F_SRC"]
          dst = os.environ["B2F_DST"]
          sizes = [16, 22, 32, 48, 64, 128, 256]
          jobs = []

          for cat in ("apps", "places"):
              for sz in sizes:
                  os.makedirs(f"{dst}/{sz}x{sz}/{cat}", exist_ok=True)
              scal = f"{src}/scalable/{cat}"
              for fn in sorted(os.listdir(scal)):
                  p = f"{scal}/{fn}"
                  if os.path.islink(p) or not fn.endswith(".svg"):
                      continue
                  stem = fn[:-4]
                  for sz in sizes:
                      small_svg = f"{src}/small/{sz}/{cat}/{fn}"
                      in_svg = small_svg if sz in (16, 22) and os.path.exists(small_svg) else p
                      jobs.append((sz, in_svg, f"{dst}/{sz}x{sz}/{cat}/{stem}.png"))

          def render(job):
              sz, inp, outp = job
              subprocess.run(["resvg", "--width", str(sz), "--height", str(sz), inp, outp], check=True)

          with concurrent.futures.ThreadPoolExecutor(max_workers=4) as ex:
              list(ex.map(render, jobs))

          with open(f"{src}/aliases.tsv", encoding="utf-8") as fh:
              for line in fh:
                  cat, alias, target = line.rstrip("\n").split("\t")
                  for sz in sizes:
                      os.symlink(f"{target}.png", f"{dst}/{sz}x{sz}/{cat}/{alias}.png")
          PY
        ''}
      '';

  b2fGlassStyle = pkgs.runCommand "tanix-b2f-glass-style" { } ''
    mkdir -p $out/share/plasma/desktoptheme
    cp -r ${./assets/plasma/desktoptheme/b2f-glass} $out/share/plasma/desktoptheme/b2f-glass
  '';

  cxPlasmaThemes = pkgs.runCommand "tanix-cx-plasma-themes" { } ''
    mkdir -p $out/share/plasma/desktoptheme $out/share/plasma/look-and-feel $out/share/color-schemes
    for dt in \
      agy-toka-dark agy-toka-light \
      cx-frost-dark cx-frost-light cx-frost-mono-dark cx-frost-mono-light \
      cx-splash-dark cx-splash-light cx-splash-mono-dark cx-splash-mono-light \
      cx-toka-dark cx-toka-light \
      cx-carbon cx-dune cx-signal cx-skeu-dark cx-skeu-light; do
      cp -rd ${./assets/plasma/desktoptheme}/$dt $out/share/plasma/desktoptheme/$dt
    done
    for laf in \
      org.tanux.agy-toka-dark org.tanux.agy-toka-light \
      org.tanux.cx-frost-dark org.tanux.cx-frost-light org.tanux.cx-frost-mono-dark org.tanux.cx-frost-mono-light \
      org.tanux.cx-splash-dark org.tanux.cx-splash-light org.tanux.cx-splash-mono-dark org.tanux.cx-splash-mono-light \
      org.tanux.cx-toka-dark org.tanux.cx-toka-light \
      org.tanux.cx-simple-dark org.tanux.cx-simple-light \
      org.tanux.cx-skeu-dark org.tanux.cx-skeu-light \
      org.tanux.cx-skue-sqared-dark org.tanux.cx-skue-sqared-light; do
      cp -rd ${./assets/plasma/look-and-feel}/$laf $out/share/plasma/look-and-feel/$laf
    done
    cp ${./assets/plasma/desktoptheme/agy-toka-dark/colors} $out/share/color-schemes/AgyTokaDark.colors
    cp ${./assets/plasma/desktoptheme/agy-toka-light/colors} $out/share/color-schemes/AgyTokaLight.colors
    cp ${./assets/plasma/desktoptheme/cx-frost-dark/colors} $out/share/color-schemes/CXFrostDark.colors
    cp ${./assets/plasma/desktoptheme/cx-frost-light/colors} $out/share/color-schemes/CXFrostLight.colors
    cp ${./assets/plasma/desktoptheme/cx-frost-mono-dark/colors} $out/share/color-schemes/CXFrostMonoDark.colors
    cp ${./assets/plasma/desktoptheme/cx-frost-mono-light/colors} $out/share/color-schemes/CXFrostMonoLight.colors
    cp ${./assets/plasma/desktoptheme/cx-splash-dark/colors} $out/share/color-schemes/CXSplashDark.colors
    cp ${./assets/plasma/desktoptheme/cx-splash-light/colors} $out/share/color-schemes/CXSplashLight.colors
    cp ${./assets/plasma/desktoptheme/cx-splash-mono-dark/colors} $out/share/color-schemes/CXSplashMonoDark.colors
    cp ${./assets/plasma/desktoptheme/cx-splash-mono-light/colors} $out/share/color-schemes/CXSplashMonoLight.colors
    cp ${./assets/plasma/desktoptheme/cx-toka-dark/colors} $out/share/color-schemes/CXTokaDark.colors
    cp ${./assets/plasma/desktoptheme/cx-toka-light/colors} $out/share/color-schemes/CXTokaLight.colors
    cp ${./assets/plasma/desktoptheme/cx-skeu-dark/colors} $out/share/color-schemes/CXSkeuDark.colors
    cp ${./assets/plasma/desktoptheme/cx-skeu-light/colors} $out/share/color-schemes/CXSkeuLight.colors
  '';

  # Tanix Plasma boot/login splash screen (org.tanix.splash): replaces the
  # default KDE Breeze gear ksplashqml screen with the borderless turning Triad.
  tanixSplash =
    pkgs.runCommand "tanix-plasma-splash"
      {
        nativeBuildInputs = [ pkgs.resvg ];
      }
      ''
        dir=$out/share/plasma/look-and-feel/org.tanix.splash
        mkdir -p "$dir/contents/splash/images" "$dir/contents/previews"

        for frame in a b; do
          ${
            if security then
              "sed -e 's/#9DB5F8/#F2A0A8/g' -e 's/#5370D2/#B22234/g'"
            else
              "cat"
          } ${./assets/plymouth}/triad-$frame.svg > triad-$frame.svg
          resvg --width 220 triad-$frame.svg "$dir/contents/splash/images/triad-$frame.png"
        done

        cat > "$dir/metadata.json" << 'EOF'
        {
          "KPackageStructure": "Plasma/LookAndFeel",
          "KPlugin": {
            "Id": "org.tanix.splash",
            "Name": "Tanix",
            "Description": "Tanix borderless turning Triad splash screen",
            "License": "MIT"
          },
          "X-Plasma-APIVersion": "2"
        }
        EOF

        cat > "$dir/contents/splash/Splash.qml" << 'EOF'
        import QtQuick

        Rectangle {
            id: root
            color: "${splashBg}"

            property int stage

            Item {
                anchors.centerIn: parent
                width: 220
                height: 280

                Item {
                    id: triadHolder
                    width: 220
                    height: 220
                    anchors.horizontalCenter: parent.horizontalCenter
                    anchors.top: parent.top

                    Image {
                        id: triadA
                        anchors.fill: parent
                        source: "images/triad-a.png"
                        fillMode: Image.PreserveAspectFit
                        smooth: true
                        mipmap: true
                    }

                    Image {
                        id: triadB
                        anchors.fill: parent
                        source: "images/triad-b.png"
                        fillMode: Image.PreserveAspectFit
                        smooth: true
                        mipmap: true
                        opacity: 0
                    }

                    SequentialAnimation {
                        running: true
                        loops: Animation.Infinite
                        PauseAnimation { duration: 500 }
                        ParallelAnimation {
                            NumberAnimation {
                                target: triadHolder
                                property: "rotation"
                                from: 0
                                to: 120
                                duration: 1000
                                easing.type: Easing.InOutCubic
                            }
                            NumberAnimation {
                                target: triadB
                                property: "opacity"
                                from: 0
                                to: 1
                                duration: 1000
                                easing.type: Easing.InOutCubic
                            }
                        }
                        PropertyAction { target: triadHolder; property: "rotation"; value: 0 }
                        PropertyAction { target: triadB; property: "opacity"; value: 0 }
                    }
                }

                Rectangle {
                    id: track
                    width: 180
                    height: 4
                    radius: 2
                    color: "${splashTrack}"
                    anchors.horizontalCenter: parent.horizontalCenter
                    anchors.top: triadHolder.bottom
                    anchors.topMargin: 32

                    Rectangle {
                        height: parent.height
                        radius: 2
                        color: "${splashAccent}"
                        width: parent.width * Math.min(1, Math.max(0.08, root.stage / 6))
                        Behavior on width {
                            PropertyAnimation {
                                duration: 250
                                easing.type: Easing.OutCubic
                            }
                        }
                    }
                }
            }

            OpacityAnimator {
                id: introAnim
                target: root
                from: 0
                to: 1
                duration: 400
                running: true
            }
        }
        EOF

        inner=$(sed -e 's/^<svg[^>]*>//' -e 's/<\/svg>$//' triad-a.svg)
        cat > preview.svg << EOF
        <svg xmlns="http://www.w3.org/2000/svg" width="800" height="500" viewBox="0 0 800 500">
          <rect width="800" height="500" fill="${splashBg}"/>
          <svg x="320" y="140" width="160" height="160" viewBox="-81.99 -15.00 1030.00 1030.00">$inner</svg>
          <rect x="330" y="330" width="140" height="4" rx="2" fill="${splashTrack}"/>
          <rect x="330" y="330" width="76" height="4" rx="2" fill="${splashAccent}"/>
        </svg>
        EOF
        resvg --width 800 preview.svg "$dir/contents/previews/splash.png"
      '';

  # The Breeze login theme reads overrides from theme.conf.user next to it.
  sddmBackground = pkgs.writeTextDir "share/sddm/themes/breeze/theme.conf.user" ''
    [General]
    background=${branding.wallpaperPath}
    type=image
  '';
in
{
  options.tanix.desktop.iconTheme = lib.mkOption {
    type = lib.types.enum [
      "agy-plush-dark"
      "agy-plush"
      "agy-toka-dark"
      "agy-toka"
      "cx-frost-dark"
      "cx-frost"
      "cx-frost-mono-dark"
      "cx-frost-mono"
      "cx-splash-dark"
      "cx-splash"
      "cx-splash-mono-dark"
      "cx-splash-mono"
      "cx-toka-dark"
      "cx-toka"
      "cx-simple-dark"
      "cx-simple"
      "tanix-icon-theme-sint"
      "tanix-icon-theme-kiwi"
      "cx-dimensional"
      "cx-modern"
      "cx-heritage"
      "cx-carbon-hardware"
      "cx-carbon"
      "cx-dune"
      "cx-signal"
      "cx-skeu-dark"
      "cx-skeu-light"
      "cx-skue-sqared-dark"
      "cx-skue-sqared-light"
      "b2f"
      "KDE-Modern-Classic"
      "tanix-minimal-3d"
      "tanix-minimal"
      "tanix-minimal-skue"
      "tanix-glass"
      "breeze"
    ];
    default = "tanix-icon-theme-sint";
    description = ''
      Default icon theme on KDE Plasma: "tanix-icon-theme-sint" (straight-facing
      2.5D object icons paired with crisp monochrome status icons, default),
      "cx-dimensional", "cx-modern", "cx-heritage", "cx-carbon-hardware",
      "cx-carbon", "cx-dune", "cx-signal", "cx-skeu-dark", "cx-skeu-light",
      "cx-skue-sqared-dark", "cx-skue-sqared-light", "tanix-icon-theme-kiwi",
      "b2f", "KDE-Modern-Classic", "tanix-minimal-skue", "tanix-glass",
      "tanix-minimal-3d", "tanix-minimal", or stock "breeze".
      All themes are installed so users can switch in System Settings.
    '';
  };

  options.tanix.desktop.slimIsoAssets = lib.mkOption {
    type = lib.types.bool;
    default = false;
    description = "Omit heavy live-ISO-only extras (pre-rendered b2f PNGs and KDE-Modern-Classic fallback tarball) to shrink ISO size. Installed systems keep all themes.";
  };

  options.tanix.desktop.glassDock = lib.mkOption {
    type = lib.types.bool;
    default = true;
    description = "Use the translucent Liquid Glass Plasma style (`tanix-kiwi` / `b2f-glass`) for the floating dock and top bar.";
  };

  options.tanix.desktop.splash = lib.mkOption {
    type = lib.types.enum [
      "tanix"
      "none"
    ];
    default = "tanix";
    description = ''
      KDE Plasma startup splash screen shown after login while Plasma loads:
      "tanix" shows the borderless turning Tanix Triad (`org.tanix.splash`),
      and "none" disables the Plasma splash screen completely. Replaces the
      default KDE Breeze splash.
    '';
  };

  options.tanix.desktop.colorScheme = lib.mkOption {
    type = lib.types.enum [
      "dark"
      "light"
    ];
    default = "dark";
    description = ''
      Default desktop color scheme for live and installed systems: "dark"
      (SintDark / TanixKiwiDark / BreezeDark + dark GTK preference) or
      "light" (SintLight / TanixKiwiLight / BreezeLight).
    '';
  };

  options.tanix.desktop.extras = {
    enable = lib.mkOption {
      type = lib.types.bool;
      default = true;
      description = "Install the extra Tanix desktop apps (calculator, disk usage, partition manager).";
    };
    flatpak = lib.mkOption {
      type = lib.types.bool;
      default = extras.enable;
      defaultText = lib.literalExpression "config.tanix.desktop.extras.enable";
      description = "Enable Flatpak with the Flathub store, shown in Discover.";
    };
  };

  config = lib.mkIf (branding.enable && plasma) (
    lib.mkMerge [
      {
        environment.etc."xdg/kscreenlockerrc".text = ''
          [Greeter][Wallpaper][org.kde.image][General]
          Image=file://${branding.wallpaperPath}
        '';

        environment.etc."xdg/kdeglobals".source = kdeglobalsFile;

        environment.etc."xdg/gtk-3.0/settings.ini".text = ''
          [Settings]
          gtk-application-prefer-dark-theme=${gtkPreferDark}
          gtk-icon-theme-name=${iconTheme}
        '';

        environment.etc."xdg/gtk-4.0/settings.ini".text = ''
          [Settings]
          gtk-application-prefer-dark-theme=${gtkPreferDark}
          gtk-icon-theme-name=${iconTheme}
        '';

        environment.etc."xdg/ksplashrc".text = ''
          [KSplash]
          Engine=${ksplashEngine}
          Theme=${ksplashTheme}
        '';

        # Startplasma runs scripts in plasma-workspace/env/ before ksplashqml,
        # plasmashell, and XDG autostart apps (including Calamares), so seeding
        # missing user defaults here guarantees dark mode, Tanix splash, and
        # B2F icons apply on frame zero without overwriting later user edits.
        environment.etc."xdg/plasma-workspace/env/10-tanix-defaults.sh" = {
          mode = "0755";
          text = ''
            cfg_dir="''${XDG_CONFIG_HOME:-$HOME/.config}"
            mkdir -p "$cfg_dir/kdedefaults" "$cfg_dir/gtk-3.0" "$cfg_dir/gtk-4.0"

            if [ ! -e "$cfg_dir/ksplashrc" ]; then
              printf '%s\n' '[KSplash]' 'Engine=${ksplashEngine}' 'Theme=${ksplashTheme}' > "$cfg_dir/ksplashrc"
            fi

            if [ ! -e "$cfg_dir/kdeglobals" ]; then
              cp "${kdeglobalsFile}" "$cfg_dir/kdeglobals"
              chmod 644 "$cfg_dir/kdeglobals"
            fi

            if [ ! -e "$cfg_dir/kdedefaults/package" ]; then
              printf '%s\n' '${kdeLookAndFeel}' > "$cfg_dir/kdedefaults/package"
            fi

            for gtk_dir in gtk-3.0 gtk-4.0; do
              if [ ! -e "$cfg_dir/$gtk_dir/settings.ini" ]; then
                printf '%s\n' \
                  '[Settings]' \
                  'gtk-application-prefer-dark-theme=${gtkPreferDark}' \
                  'gtk-icon-theme-name=${iconTheme}' \
                  > "$cfg_dir/$gtk_dir/settings.ini"
              fi
            done
          '';
        };

        environment.systemPackages = [
          iconThemes
          cxPlasmaThemes
          tanixSplash
        ];
        environment.pathsToLink = [
          "/share/plasma"
          "/share/color-schemes"
        ];
      }

      (lib.mkIf (!config.tanix.kdekute.enable && glassDock) {
        environment.systemPackages = [ b2fGlassStyle ];
        environment.etc."xdg/plasmarc".text = ''
          [Theme]
          name=${if sintActive then "tanix-sint" else if kiwiActive then "tanix-kiwi" else "b2f-glass"}
        '';
      })

      (lib.mkIf sddm {
        environment.systemPackages = [ sddmBackground ];
        environment.pathsToLink = [ "/share/sddm" ];
      })

      (lib.mkIf extras.enable {
        environment.systemPackages = with pkgs.kdePackages; [
          kcalc
          filelight
        ];
        programs.partition-manager.enable = true;
      })

      (lib.mkIf extras.flatpak {
        # With Flatpak on, the Plasma module also installs Discover. The
        # Flathub store is added in base.nix.
        services.flatpak.enable = true;
      })
    ]
  );
}
