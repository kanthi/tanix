# Tanix Security Edition.
#
# Inspired by Kali Linux on KDE Plasma 6:
#   - Minimal hardened Plasma 6 base (same trim as minimalPlasma below)
#   - Hardening: AppArmor, firewall, random MAC addresses, no SSH server,
#     unprivileged dumpcap capture support via programs.wireshark
#   - Crimson dark look (tanix-security wallpaper + crimson accent)
#   - Minimal curated essential security tools grouped into Kali-style
#     numbered categories in KDE's Application Menu (`Security Tools`)
{
  config,
  lib,
  pkgs,
  ...
}:

let
  cfg = config.tanix.security;

  # Kali-style menu categories in Kali's order.
  categories = {
    information-gathering = {
      order = "01";
      title = "Information Gathering";
      icon = "network-workgroup";
      defaultPackages = with pkgs; [
        nmap
        arp-scan
        whois
        bind.dnsutils
      ];
    };
    vulnerability-analysis = {
      order = "02";
      title = "Vulnerability Analysis";
      icon = "security-medium";
      defaultPackages = with pkgs; [
        lynis
        nikto
      ];
    };
    web-application = {
      order = "03";
      title = "Web Application Analysis";
      icon = "applications-internet";
      defaultPackages = with pkgs; [
        ffuf
        sqlmap
        whatweb
      ];
    };
    database-assessment = {
      order = "04";
      title = "Database Assessment";
      icon = "server-database";
      defaultPackages = with pkgs; [
        sqlite
      ];
    };
    password-attacks = {
      order = "05";
      title = "Password Attacks";
      icon = "dialog-password";
      defaultPackages = with pkgs; [
        john
        thc-hydra
      ];
    };
    wireless-attacks = {
      order = "06";
      title = "Wireless Attacks";
      icon = "network-wireless";
      defaultPackages = with pkgs; [
        aircrack-ng
        iw
        macchanger
      ];
    };
    reverse-engineering = {
      order = "07";
      title = "Reverse Engineering";
      icon = "applications-development";
      defaultPackages = with pkgs; [
        radare2
        binwalk
        gdb
      ];
    };
    exploitation = {
      order = "08";
      title = "Exploitation Tools";
      icon = "security-high";
      defaultPackages = with pkgs; [
        exploitdb
        netcat-openbsd
        socat
      ];
    };
    sniffing-spoofing = {
      order = "09";
      title = "Sniffing & Spoofing";
      icon = "network-wired";
      defaultPackages = with pkgs; [
        wireshark
        tcpdump
      ];
    };
    post-exploitation = {
      order = "10";
      title = "Post Exploitation";
      icon = "utilities-terminal";
      defaultPackages = with pkgs; [
        proxychains-ng
      ];
    };
    forensics = {
      order = "11";
      title = "Forensics";
      icon = "edit-find";
      defaultPackages = with pkgs; [
        sleuthkit
        exiftool
        testdisk
      ];
    };
    reporting = {
      order = "12";
      title = "Reporting Tools";
      icon = "accessories-text-editor";
      defaultPackages = [ ];
    };
    social-engineering = {
      order = "13";
      title = "Social Engineering Tools";
      icon = "system-users";
      defaultPackages = [ ];
    };
  };

  # Metadata for launcher generation (display name, primary binary, GUI vs CLI).
  toolMeta = {
    nmap = { name = "Nmap"; bin = "nmap"; gui = false; icon = "network-workgroup"; };
    arp-scan = { name = "ARP Scan"; bin = "arp-scan"; gui = false; icon = "network-workgroup"; };
    whois = { name = "Whois"; bin = "whois"; gui = false; icon = "network-workgroup"; };
    bind = { name = "Dig DNS Lookup"; bin = "dig"; gui = false; icon = "network-workgroup"; };
    lynis = { name = "Lynis Audit"; bin = "lynis"; gui = false; icon = "security-medium"; };
    nikto = { name = "Nikto"; bin = "nikto"; gui = false; icon = "security-medium"; };
    ffuf = { name = "ffuf Web Fuzzer"; bin = "ffuf"; gui = false; icon = "applications-internet"; };
    sqlmap = { name = "SQLMap"; bin = "sqlmap"; gui = false; icon = "applications-internet"; };
    whatweb = { name = "WhatWeb"; bin = "whatweb"; gui = false; icon = "applications-internet"; };
    sqlite = { name = "SQLite3"; bin = "sqlite3"; gui = false; icon = "server-database"; };
    john = { name = "John the Ripper"; bin = "john"; gui = false; icon = "dialog-password"; };
    thc-hydra = { name = "Hydra"; bin = "hydra"; gui = false; icon = "dialog-password"; };
    aircrack-ng = { name = "Aircrack-ng"; bin = "aircrack-ng"; gui = false; icon = "network-wireless"; };
    iw = { name = "iw Wireless"; bin = "iw"; gui = false; icon = "network-wireless"; };
    macchanger = { name = "MAC Changer"; bin = "macchanger"; gui = false; icon = "network-wireless"; };
    radare2 = { name = "Radare2"; bin = "r2"; gui = false; icon = "applications-development"; };
    binwalk = { name = "Binwalk"; bin = "binwalk"; gui = false; icon = "applications-development"; };
    gdb = { name = "GDB Debugger"; bin = "gdb"; gui = false; icon = "applications-development"; };
    exploitdb = { name = "SearchSploit"; bin = "searchsploit"; gui = false; icon = "security-high"; };
    netcat-openbsd = { name = "Netcat"; bin = "nc"; gui = false; icon = "security-high"; };
    socat = { name = "Socat"; bin = "socat"; gui = false; icon = "security-high"; };
    wireshark-qt = { name = "Wireshark"; bin = "wireshark"; gui = true; icon = "org.wireshark.Wireshark"; };
    wireshark = { name = "Wireshark"; bin = "wireshark"; gui = true; icon = "org.wireshark.Wireshark"; };
    tcpdump = { name = "tcpdump"; bin = "tcpdump"; gui = false; icon = "network-wired"; };
    proxychains-ng = { name = "ProxyChains"; bin = "proxychains4"; gui = false; icon = "utilities-terminal"; };
    sleuthkit = { name = "Sleuth Kit (fls)"; bin = "fls"; gui = false; icon = "edit-find"; };
    exiftool = { name = "ExifTool"; bin = "exiftool"; gui = false; icon = "edit-find"; };
    testdisk = { name = "TestDisk"; bin = "testdisk"; gui = false; icon = "edit-find"; };
  };

  categoryOption =
    name: meta:
    lib.mkOption {
      type = lib.types.submodule {
        options = {
          enable = lib.mkOption {
            type = lib.types.bool;
            default = true;
            description = "Install the ${meta.title} tools.";
          };
          packages = lib.mkOption {
            type = lib.types.listOf lib.types.package;
            default = meta.defaultPackages;
            description = "Tools in the ${meta.title} category.";
          };
        };
      };
      default = { };
      description = "${meta.title} tools.";
    };

  availForHost = lib.filter (lib.meta.availableOn pkgs.stdenv.hostPlatform);

  enabledCategories = lib.mapAttrs (
    name: meta:
    meta
    // {
      id = name;
      pkgs = availForHost (lib.optionals cfg.categories.${name}.enable cfg.categories.${name}.packages);
    }
  ) categories;

  # Tools from every enabled category.
  tools = lib.concatMap (c: c.pkgs) (lib.attrValues enabledCategories);

  orderedCategories = lib.sort (a: b: a.order < b.order) (lib.attrValues enabledCategories);

  sanitize = s: lib.replaceStrings [ " " "/" "+" "." ] [ "-" "-" "-" "-" ] (lib.toLower s);

  mkToolEntry =
    cat: pkg:
    let
      pname = pkg.pname or (lib.getName pkg);
      info = toolMeta.${pname} or {
        name = pname;
        bin = pname;
        gui = false;
        icon = "utilities-terminal";
      };
      execLine =
        if info.gui then
          "${info.bin}"
        else
          ''${pkgs.kdePackages.konsole}/bin/konsole -e zsh -ic "${info.bin} --help 2>&1 | head -n 40; echo; echo 'Ready: ${info.bin}'; exec zsh"'';
      slug = sanitize pname;
    in
    {
      filename = "tanix-sec-${cat.order}-${slug}.desktop";
      content = ''
        [Desktop Entry]
        Type=Application
        Name=${info.name}
        Comment=${pkg.meta.description or "${cat.title} security tool"}
        Exec=${execLine}
        Icon=${info.icon}
        Terminal=false
        Categories=X-Tanix-Security;X-Tanix-Sec-${cat.order};
      '';
    };

  securityMenuPkg = pkgs.runCommand "tanix-security-menu" { } ''
    mkdir -p $out/share/desktop-directories $out/share/applications

    cat > $out/share/desktop-directories/tanix-sec.directory <<'EOF'
    [Desktop Entry]
    Type=Directory
    Name=Security Tools
    Icon=security-high
    EOF

    ${lib.concatMapStringsSep "\n" (cat: ''
      cat > $out/share/desktop-directories/tanix-sec-${cat.order}.directory <<'EOF'
      [Desktop Entry]
      Type=Directory
      Name=${cat.order} - ${cat.title}
      Icon=${cat.icon}
      EOF

      ${lib.concatMapStringsSep "\n" (
        entry: ''
          cat > $out/share/applications/${entry.filename} <<'EOF'
          ${entry.content}
          EOF
        ''
      ) (map (p: mkToolEntry cat p) cat.pkgs)}
    '') orderedCategories}
  '';

  securityMenuXml = ''
    <!DOCTYPE Menu PUBLIC "-//freedesktop//DTD Menu 1.0//EN"
      "http://www.freedesktop.org/standards/menu-spec/1.0/menu.dtd">
    <Menu>
      <Name>Applications</Name>
      <Menu>
        <Name>TanixSecurity</Name>
        <Directory>tanix-sec.directory</Directory>
        ${lib.concatMapStringsSep "\n" (cat: ''
          <Menu>
            <Name>TanixSec-${cat.order}</Name>
            <Directory>tanix-sec-${cat.order}.directory</Directory>
            <Include>
              <Category>X-Tanix-Sec-${cat.order}</Category>
            </Include>
          </Menu>
        '') orderedCategories}
      </Menu>
    </Menu>
  '';

  # Optional Plasma parts left out of the Security Edition. Kept: Konsole,
  # Dolphin, Kate, Ark, Spectacle (screenshots for reports), Firefox, and Wireshark.
  minimalPlasma = with pkgs.kdePackages; [
    elisa
    gwenview
    okular
    khelpcenter
    krdp
    plasma-browser-integration
    plasma-workspace-wallpapers
    plasma-keyboard
    qtvirtualkeyboard
    ffmpegthumbs
    dolphin-plugins
  ];
in
{
  options.tanix.security = {
    enable = lib.mkEnableOption "the Tanix Security Edition";

    categories = lib.mapAttrs categoryOption categories;

    extraPackages = lib.mkOption {
      type = lib.types.listOf lib.types.package;
      default = [ ];
      description = "Tools that fit no category.";
    };
  };

  config = lib.mkIf cfg.enable {
    environment.systemPackages = tools ++ cfg.extraPackages ++ [ securityMenuPkg ];
    environment.pathsToLink = [
      "/share/applications"
      "/share/desktop-directories"
    ];
    environment.etc."xdg/menus/applications-merged/tanix-security.menu".text = securityMenuXml;

    # Unprivileged packet capture capability wrapper for Wireshark/dumpcap.
    programs.wireshark.enable = lib.mkDefault true;

    # Shown as VARIANT in /etc/os-release (beats installation-device mkDefault).
    system.nixos.variantName = lib.mkOverride 900 "Security Edition";
    system.nixos.variant_id = lib.mkOverride 900 "security";

    # Look: crimson dark wallpaper + crimson accent.
    tanix.branding.wallpaper = lib.mkDefault "security";
    tanix.branding.accentColor = lib.mkDefault "178,34,52";

    # Minimal KDE Plasma.
    environment.plasma6.excludePackages = minimalPlasma;
    tanix.desktop.extras.enable = lib.mkDefault false;
    # Plasma switches these on with mkDefault; 900 wins over that and still
    # loses to a plain setting in configuration.nix.
    services.orca.enable = lib.mkOverride 900 false;
    programs.kde-pim.enable = lib.mkOverride 900 false;
    # No file indexing in the background.
    environment.etc."xdg/baloofilerc".text = ''
      [Basic Settings]
      Indexing-Enabled=false
    '';

    # Hardening.
    security.apparmor.enable = true;
    networking.firewall.enable = lib.mkDefault true;
    networking.networkmanager.wifi.macAddress = lib.mkDefault "random";
    networking.networkmanager.ethernet.macAddress = lib.mkDefault "random";
    # Nothing listens on the network unless asked for (beats installation-device mkDefault).
    services.openssh.enable = lib.mkOverride 900 false;
  };
}
