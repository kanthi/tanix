# The Tanix ISO: one image that boots into a live KDE Plasma session and also
# carries the graphical installer (Calamares).
#
# It builds on the stock NixOS "graphical Calamares Plasma 6" installer image
# and adds the Tanix branding module and the Tanix installer overlay.
{
  config,
  lib,
  pkgs,
  modulesPath,
  ...
}:

{
  imports = [
    "${modulesPath}/installer/cd-dvd/installation-cd-graphical-calamares-plasma6.nix"
    ./tanix
    ./iso-boot-menu.nix
  ];

  # Tanix desktop list and branding inside the installer.
  nixpkgs.overlays = [ (import ../installer) ];

  # The installer copies this folder to /etc/nixos/tanix on the target, so the
  # installed system carries the same branding as the live session.
  environment.etc."tanix".source = ./tanix;

  # A system built from a flake points NIX_PATH at "flake:nixpkgs". The
  # installer runs a plain (non-flake) nixos-install, which then fails with
  # "experimental Nix feature 'flakes' is disabled". Turn that off so the
  # live system finds nixpkgs through the bundled channel, as the stock
  # NixOS ISO does.
  nixpkgs.flake.setNixPath = false;
  nixpkgs.flake.setFlakeRegistry = false;

  # Name servers for the live session. Some internet providers hand out DNS
  # servers over DHCP that fail or give wrong answers, and then neither the
  # browser nor the installer's downloads work. These two public servers are
  # put in front of whatever the network offers.
  #
  # Keep this list at two. Only the first three name servers in
  # /etc/resolv.conf are ever used, so the third place is left for the
  # network's own server, as a fallback on networks that block outside DNS.
  networking.networkmanager.insertNameservers = [
    "1.1.1.1" # Cloudflare
    "9.9.9.9" # Quad9
  ];

  # The live user has no password, so locking the screen only gets in the way
  # (for example in the middle of a long install).
  environment.etc."xdg/kscreenlockerrc".text = ''
    [Daemon]
    Autolock=false
    LockOnResume=false
  '';

  # The live user is "tanix" instead of the stock "nixos". The stock user
  # comes from the installer profile and cannot be removed, only switched
  # off; everything that names it is pointed at "tanix" instead.
  users.users.nixos.enable = false;
  users.users.tanix = {
    isNormalUser = true;
    description = "Tanix live user";
    extraGroups = [
      "wheel"
      "networkmanager"
      "video"
    ];
    initialHashedPassword = "";
  };
  services.displayManager.autoLogin.user = lib.mkForce "tanix";
  services.getty.autologinUser = lib.mkForce "tanix";
  nix.settings.trusted-users = lib.mkForce [
    "root"
    "tanix"
  ];
  services.getty.helpLine = lib.mkForce ''
    The "tanix" and "root" accounts have empty passwords.

    To log in over ssh, set a password with `passwd` (or `sudo passwd` for
    root), or add your public key to /home/tanix/.ssh/authorized_keys.

    To set up a wireless connection, run `nmtui`.
  '';

  # Desktop icons of the live session: the installer and the partition
  # editor. Upstream also puts the NixOS manual here; Tanix leaves it out.
  systemd.tmpfiles.settings."10-installer-desktop" = lib.mkForce {
    "/home/tanix/Desktop".d = {
      user = "tanix";
      group = "users";
      mode = "0755";
    };
    "/home/tanix/Desktop/gparted.desktop"."L+".argument =
      "${pkgs.gparted}/share/applications/gparted.desktop";
    "/home/tanix/Desktop/calamares.desktop"."L+".argument =
      "${pkgs.calamares-nixos}/share/applications/calamares.desktop";
  };

  # Use the Tanix Sint icon theme by default in the live session.
  tanix.desktop.iconTheme = "tanix-icon-theme-sint";

  # Trim KDE Plasma on the live ISO to a bare minimum for faster boot, lower
  # RAM/CPU usage, and a smaller image. Keeps Konsole, Dolphin, Kate,
  # Calamares, GParted and the browser.
  tanix.desktop.extras.enable = false;
  environment.plasma6.excludePackages = lib.mkDefault (with pkgs.kdePackages; [
    ark
    dolphin-plugins
    elisa
    ffmpegthumbs
    gwenview
    khelpcenter
    krdp
    okular
    plasma-browser-integration
    plasma-keyboard
    plasma-workspace-wallpapers
    qtvirtualkeyboard
    spectacle
  ]);
  services.orca.enable = lib.mkOverride 900 false;
  programs.kde-pim.enable = lib.mkOverride 900 false;
  services.printing.enable = lib.mkOverride 900 false;
  # Stop Baloo from indexing the live RAM filesystem.
  environment.etc."xdg/baloofilerc".text = lib.mkDefault ''
    [Basic Settings]
    Indexing-Enabled=false
  '';

  # Safe live-ISO size optimizations (installed systems are unaffected):
  #   - zstd level 19 squashfs cuts ~300-550 MB while keeping fast boot
  #   - disable docs/man/info on the live installer (~80-150 MB)
  #   - skip pre-rendered b2f PNG icon sets & KDE-Modern-Classic tarball on live ISO (~100+ MB)
  isoImage.squashfsCompression = "zstd -Xcompression-level 19";
  documentation.enable = false;
  documentation.nixos.enable = false;
  documentation.man.enable = false;
  documentation.info.enable = false;
  tanix.desktop.slimIsoAssets = true;

  # ISO file name, volume label and boot menu.
  isoImage.edition = "workstation";
  image.baseName = lib.mkOverride 60 "tanix-workstation-${config.system.nixos.label}-${pkgs.stdenv.hostPlatform.system}";
  isoImage.volumeID = "TANIX_WORKSTATION";
  isoImage.appendToMenuLabel = " Workstation Live / Installer";
}
