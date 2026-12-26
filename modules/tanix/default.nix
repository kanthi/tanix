# Tanix: branding, the Tanix KDE Plasma desktop layout, and editions.
#
# This one module is used in two places:
#   1. the live/installer ISO (imported by ../iso.nix), and
#   2. every installed system: the installer copies this whole folder to
#      /etc/nixos/tanix and the generated configuration.nix imports it.
#
# Because of (2) it must stay self-contained: only plain nixpkgs packages and
# the files in ./assets. No flake inputs, no overlays.
{
  config,
  lib,
  pkgs,
  ...
}:

let
  cfg = config.tanix.branding;
  desktopCfg = config.tanix.desktop;

  # Wallpapers are kept as SVG and rendered at build time.
  wallpapers =
    pkgs.runCommand "tanix-wallpapers"
      {
        nativeBuildInputs = [ pkgs.resvg ];
      }
      ''
        bg=$out/share/backgrounds/tanix
        mkdir -p $bg $out/share/gnome-background-properties

        # The Security Edition's wallpaper is the dark one in red.
        sed -e 's/#0A1030/#1A0608/g' -e 's/#1A379E/#7A1424/g' -e 's/#3F6BE0/#E03F4F/g' \
          -e 's/#C9D8FF/#FFD0D4/g' -e 's/#9DB5F8/#F2A0A8/g' \
          -e 's/#8AA6F2/#E0707C/g' -e 's/#5370D2/#B22234/g' \
          ${./assets/wallpapers}/tanix-dark.svg > tanix-security.svg

        for variant in dark light security sint; do
          src=${./assets/wallpapers}/tanix-$variant.svg
          [ $variant = security ] && src=tanix-security.svg
          resvg --width 3840 $src $bg/tanix-$variant.png

          # KDE Plasma wallpaper package
          name=Tanix-$variant
          kde=$out/share/wallpapers/$name
          mkdir -p $kde/contents/images
          ln -s $bg/tanix-$variant.png $kde/contents/images/3840x2160.png
          cat > $kde/metadata.json <<EOF
        {
          "KPlugin": {
            "Id": "$name",
            "Name": "Tanix ($variant)",
            "License": "CC-BY-SA-4.0"
          }
        }
        EOF
        done

        # GNOME "Background" settings entry
        cat > $out/share/gnome-background-properties/tanix.xml <<EOF
        <?xml version="1.0"?>
        <!DOCTYPE wallpapers SYSTEM "gnome-wp-list.dtd">
        <wallpapers>
          <wallpaper deleted="false">
            <name>Tanix</name>
            <filename>$bg/tanix-light.png</filename>
            <filename-dark>$bg/tanix-dark.png</filename-dark>
            <options>zoom</options>
            <shade_type>solid</shade_type>
            <pcolor>#1A379E</pcolor>
            <scolor>#0A1030</scolor>
          </wallpaper>
        </wallpapers>
        EOF

        # Curated open-source & public-domain photographic wallpapers (checked & attribution in ATTRIBUTION.md)
        install_photo() {
          local id="$1" title="$2" dims="$3" license="$4" author="$5"
          cp ${./assets/wallpapers}/$id.jpg "$bg/$id.jpg"
          local kde="$out/share/wallpapers/Tanix-$id"
          mkdir -p "$kde/contents/images"
          ln -s "$bg/$id.jpg" "$kde/contents/images/$dims.jpg"
          cat > "$kde/metadata.json" <<META
        {
          "KPlugin": {
            "Authors": [{"Name": "$author"}],
            "Id": "Tanix-$id",
            "Name": "$title",
            "License": "$license"
          }
        }
        META
        }

        install_photo "cosmic-cliffs" "Cosmic Cliffs (JWST)" "3840x2224" "CC0-1.0" "NASA, ESA, CSA, STScI"
        install_photo "arctic-aurora" "Arctic Aurora (Alaska)" "3840x2502" "CC0-1.0" "USAF"
        install_photo "yellowstone-reflection" "Yellowstone Sunrise Reflection" "3840x2560" "CC0-1.0" "National Park Service"
        install_photo "observatory-comet" "Observatory & Comet Tsuchinshan-ATLAS" "3840x2560" "CC-BY-SA-4.0" "Whyistheskyblue1"
        install_photo "bozjyra-cliffs" "Bozjyra Chalk Cliffs" "3840x1920" "CC-BY-SA-4.0" "Максат79"

        for img in ${./assets/wallpapers}/tanux-*.jpg; do
          [ -f "$img" ] || continue
          id="$(basename "$img" .jpg)"
          title="$(printf '%s' "$id" | sed -E 's/-/ /g; s/\b(.)/\u\1/g')"
          install_photo "$id" "$title" "3840x2160" "MIT" "Tanux"
        done
      '';

  wallpaper = "${wallpapers}/share/backgrounds/tanix/tanix-${cfg.wallpaper}.png";
  wallpaperLight = "${wallpapers}/share/backgrounds/tanix/tanix-light.png";
  wallpaperDark = "${wallpapers}/share/backgrounds/tanix/tanix-dark.png";

  # Icon named "tanix", referenced by LOGO= in /etc/os-release and Plasma Kickoff.
  logoIcon = pkgs.runCommand "tanix-logo-icon" { nativeBuildInputs = [ pkgs.resvg ]; } ''
    install -Dm644 ${./assets/tanix-logo.svg} $out/share/icons/hicolor/scalable/apps/tanix.svg
    for size in 16 22 32 48 64 128 256; do
      mkdir -p $out/share/icons/hicolor/''${size}x''${size}/apps
      resvg --width $size ${./assets/tanix-logo.svg} $out/share/icons/hicolor/''${size}x''${size}/apps/tanix.png
    done
    mkdir -p $out/share/pixmaps
    ln -s $out/share/icons/hicolor/256x256/apps/tanix.png $out/share/pixmaps/tanix.png
  '';

  # Boot splash (Plymouth) logo, for Plymouth themes that show one.
  plymouthLogo = pkgs.runCommand "tanix-plymouth-logo.png" { nativeBuildInputs = [ pkgs.resvg ]; } ''
    resvg --width 160 ${./assets/tanix-mark.svg} $out
  '';

  # Boot splash (Plymouth) theme "tanix": the triad turning on the spot.
  # The Security Edition gets the same red swap as its wallpaper.
  security = cfg.wallpaper == "security";
  plymouthTheme =
    pkgs.runCommand "tanix-plymouth-theme"
      {
        nativeBuildInputs = [ pkgs.resvg ];
      }
      ''
        dir=$out/share/plymouth/themes/tanix
        mkdir -p $dir
        for frame in a b; do
          ${
            if security then
              "sed -e 's/#9DB5F8/#F2A0A8/g' -e 's/#5370D2/#B22234/g'"
            else
              "cat"
          } ${./assets/plymouth}/triad-$frame.svg > triad-$frame.svg
          resvg --width 220 triad-$frame.svg $dir/triad-$frame.png
        done
        substitute ${./assets/plymouth/tanix.plymouth} $dir/tanix.plymouth \
          --replace-fail "@themeDir@" "$dir"
        # Background: #0A1030 (navy), or #1A0608 for the Security Edition.
        substitute ${./assets/plymouth/tanix.script} $dir/tanix.script \
          --replace-fail "@bg@" "${if security then "0.102, 0.024, 0.031" else "0.039, 0.063, 0.188"}"
      '';

  # The Tanix Plasma layout, written in Plasma's own desktop scripting
  # language and using only widgets that ship with Plasma:
  #   - a thin bar at the top: launcher, the active window's menu, tray, clock
  #   - a floating dock at the bottom: pinned and running apps as icons
  plasmaLayoutScript = pkgs.writeText "tanix-plasma-layout.js" ''
    var old = panels();
    for (var i = 0; i < old.length; i++) {
      old[i].remove();
    }

    var bar = new Panel;
    bar.location = "top";
    bar.height = 28;
    bar.floating = false;
    var kick = bar.addWidget("org.kde.plasma.kickoff");
    kick.currentConfigGroup = ["General"];
    kick.writeConfig("icon", "tanix");
    kick.reloadConfig();
    bar.addWidget("org.kde.plasma.appmenu");
    bar.addWidget("org.kde.plasma.panelspacer");
    bar.addWidget("org.kde.plasma.systemtray");
    bar.addWidget("org.kde.plasma.digitalclock");

    var dock = new Panel;
    dock.location = "bottom";
    dock.height = 64;
    dock.lengthMode = "fit";
    dock.alignment = "center";
    dock.floating = true;
    dock.hiding = "dodgewindows";
    var tasks = dock.addWidget("org.kde.plasma.icontasks");
    tasks.currentConfigGroup = ["General"];
    tasks.writeConfig("launchers", [
      "applications:org.kde.dolphin.desktop",
      "applications:org.kde.konsole.desktop",
      "applications:firefox.desktop",
      "applications:org.kde.kate.desktop",
      "applications:systemsettings.desktop"
    ]);
    tasks.reloadConfig();
    dock.addWidget("org.kde.plasma.marginsseparator");
    var dl = dock.addWidget("org.kde.plasma.folder");
    dl.currentConfigGroup = ["General"];
    dl.writeConfig("url", "file://__TANIX_DOWNLOADS__");
    dl.writeConfig("useCustomIcon", true);
    dl.writeConfig("icon", "folder-downloads");
    dl.reloadConfig();
    dock.addWidget("org.kde.plasma.trash");
  '';

  # Plasma keeps panels and wallpaper in per-user state, so apply them once
  # per user at first login. Later changes made by the user are left alone.
  # The icon theme is applied the same way: a system-wide default in
  # /etc/xdg/kdeglobals is not enough, because at login Plasma writes the
  # Breeze look-and-feel defaults (Icons Theme=breeze) to
  # ~/.config/kdedefaults/kdeglobals, which takes precedence over /etc/xdg.
  plasmaWallpaperScript = pkgs.writeShellScript "tanix-plasma-setup" ''
    stamp="''${XDG_STATE_HOME:-$HOME/.local/state}/tanix/plasma-setup-done"
    [ -e "$stamp" ] && exit 0
    for attempt in $(seq 1 30); do
      sleep 2
      if ${pkgs.kdePackages.plasma-workspace}/bin/plasma-apply-wallpaperimage ${wallpaper}; then
        ${lib.optionalString config.tanix.kdekute.enable ''
          ${pkgs.kdePackages.plasma-workspace}/bin/plasma-apply-lookandfeel -a org.tanix.kdekute.${config.tanix.desktop.colorScheme} --resetLayout || true
          ${pkgs.kdePackages.plasma-workspace}/bin/plasma-apply-wallpaperimage ${wallpaper} || true
        ''}
        ${lib.optionalString (!config.tanix.kdekute.enable && config.tanix.sint.enable) ''
          ${pkgs.kdePackages.plasma-workspace}/bin/plasma-apply-lookandfeel -a org.tanix.sint.${config.tanix.desktop.colorScheme} --resetLayout || true
          ${pkgs.kdePackages.plasma-workspace}/bin/plasma-apply-wallpaperimage ${wallpaper} || true
        ''}
        ${lib.optionalString (!config.tanix.kdekute.enable && !config.tanix.sint.enable && config.tanix.kiwi.enable) ''
          ${pkgs.kdePackages.plasma-workspace}/bin/plasma-apply-lookandfeel -a org.tanix.kiwi.${config.tanix.desktop.colorScheme} --resetLayout || true
          ${pkgs.kdePackages.plasma-workspace}/bin/plasma-apply-wallpaperimage ${wallpaper} || true
        ''}
        ${lib.optionalString (!config.tanix.kdekute.enable && !config.tanix.sint.enable && !config.tanix.kiwi.enable) ''
          ${pkgs.kdePackages.plasma-workspace}/bin/plasma-apply-colorscheme ${if config.tanix.desktop.colorScheme == "dark" then "BreezeDark" else "BreezeLight"} || true
        ''}
        ${lib.optionalString (!config.tanix.kdekute.enable && !config.tanix.sint.enable && !config.tanix.kiwi.enable && config.tanix.desktop.glassDock) ''
          ${pkgs.kdePackages.plasma-workspace}/bin/plasma-apply-desktoptheme b2f-glass || true
        ''}
        ${pkgs.kdePackages.plasma-workspace}/libexec/plasma-changeicons ${config.tanix.desktop.iconTheme} || true
        ${lib.optionalString (!config.tanix.kdekute.enable && !config.tanix.sint.enable && !config.tanix.kiwi.enable && desktopCfg.macLayout) ''
          dl_dir="$HOME/Downloads"
          mkdir -p "$dl_dir"
          layout=$(cat ${plasmaLayoutScript})
          layout="''${layout//__TANIX_DOWNLOADS__/$dl_dir}"
          ${pkgs.systemd}/bin/busctl --user call org.kde.plasmashell /PlasmaShell \
            org.kde.PlasmaShell evaluateScript s "$layout" || true
        ''}
        mkdir -p "$(dirname "$stamp")"
        touch "$stamp"
        exit 0
      fi
    done
    exit 1
  '';

  plasmaWallpaperAutostart = pkgs.writeTextDir "etc/xdg/autostart/tanix-plasma-wallpaper.desktop" ''
    [Desktop Entry]
    Type=Application
    Name=Tanix desktop setup
    Exec=${plasmaWallpaperScript}
    OnlyShowIn=KDE;
    NoDisplay=true
    X-KDE-autostart-phase=2
  '';

  dm = config.services.desktopManager;
in
{
  imports = [
    ./base.nix
    ./plasma.nix
    ./sint.nix
    ./kiwi.nix
    ./kdekute.nix
    ./hyprland.nix
    ./server.nix
    ./security.nix
  ];

  options.tanix.desktop.macLayout = lib.mkOption {
    type = lib.types.bool;
    default = true;
    description = ''
      On KDE Plasma, give new users the Tanix layout: a menu bar at the top,
      a dock at the bottom and window buttons on the left (right-side KDE
      default when tanix.sint.enable is set). Uses only parts that ship with Plasma.
    '';
  };

  options.tanix.branding = {
    enable = lib.mkOption {
      type = lib.types.bool;
      default = true;
      description = "Apply Tanix naming, logo, boot splash and wallpapers.";
    };

    wallpaper = lib.mkOption {
      type = lib.types.enum [
        "dark"
        "light"
        "security"
        "sint"
      ];
      default = "sint";
      description = "Which Tanix wallpaper is the default for desktops that take a single image.";
    };

    accentColor = lib.mkOption {
      type = lib.types.str;
      default = "26,55,158";
      description = "Plasma accent colour as R,G,B. Default: Tanix blue (#1A379E).";
    };

    wallpaperPath = lib.mkOption {
      type = lib.types.str;
      readOnly = true;
      internal = true;
      default = wallpaper;
      description = "The chosen wallpaper image, for the other Tanix modules.";
    };
  };

  config = lib.mkIf cfg.enable (
    lib.mkMerge [
      {
        # Name of the system: /etc/os-release, boot menu entries, login banner.
        system.nixos.distroName = "Tanix";
        system.nixos.distroId = "tanix";
        system.nixos.vendorName = "Tanix";
        system.nixos.vendorId = "tanix";
        system.nixos.extraOSReleaseArgs.LOGO = "tanix";

        # Wallpapers only where there is a desktop to show them; servers and
        # the Tanix Server ISO stay without them.
        environment.systemPackages = [
          logoIcon
        ]
        ++ lib.optional (dm.plasma6.enable || config.programs.hyprland.enable) wallpapers;
        environment.pathsToLink = [
          "/share/backgrounds"
          "/share/wallpapers"
          "/share/gnome-background-properties"
          "/share/icons"
          "/share/pixmaps"
        ];

        # Only takes effect where Plymouth is enabled.
        boot.plymouth.logo = plymouthLogo;
        boot.plymouth.themePackages = [ plymouthTheme ];
        boot.plymouth.theme = "tanix";
      }

      # Desktops (live ISO and installed systems): enable the Tanix Plymouth
      # boot splash cleanly unless the user overrides boot.plymouth.enable.
      (lib.mkIf (dm.plasma6.enable || config.programs.hyprland.enable) {
        boot.plymouth.enable = lib.mkDefault true;
        boot.consoleLogLevel = lib.mkDefault 3;
        boot.kernelParams = lib.mkIf config.boot.plymouth.enable [
          "quiet"
          "splash"
          "udev.log_level=3"
        ];
      })

      # KDE Plasma: wallpaper and (optionally) the Tanix layout
      (lib.mkIf dm.plasma6.enable {
        environment.systemPackages = [ plasmaWallpaperAutostart ];
      })

      # Window buttons: Sint defaults to KDE right-side controls (M / IAX);
      # Kiwi and KDEKute use macOS-style left controls (XIA).
      (lib.mkIf (dm.plasma6.enable && desktopCfg.macLayout) {
        environment.etc."xdg/kwinrc".text =
          if (!config.tanix.kdekute.enable && config.tanix.sint.enable) then
            ''
              [org.kde.kdecoration2]
              ButtonsOnLeft=M
              ButtonsOnRight=IAX
            ''
          else
            ''
              [org.kde.kdecoration2]
              ButtonsOnLeft=XIA
              ButtonsOnRight=
            '';
      })

      # Hyprland draws no wallpaper itself; run swaybg in the session.
      (lib.mkIf config.programs.hyprland.enable {
        systemd.user.services.tanix-wallpaper = {
          description = "Tanix wallpaper";
          partOf = [ "graphical-session.target" ];
          after = [ "graphical-session.target" ];
          wantedBy = [ "graphical-session.target" ];
          serviceConfig = {
            ExecStart = "${pkgs.swaybg}/bin/swaybg --image ${wallpaper} --mode fill";
            Restart = "on-failure";
            RestartSec = 2;
          };
        };
      })
    ]
  );
}
