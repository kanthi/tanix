# Lightweight Tanix Live CD ISO (< 2 GB) for GitHub Actions releases and
# branding / live-session testing. Keeps GRUB branding, Plymouth splash,
# SDDM, minimal KDE Plasma (Tanix Sint), wallpapers, icon themes, and
# Calamares, while dropping heavy live-only apps and hardware firmware blobs.
{ lib, pkgs, ... }:

{
  imports = [ ./iso.nix ];

  isoImage.isoBaseName = lib.mkForce "tanix-live-lite";
  # XZ with 100% dict size compresses ~18-25% smaller than zstd-19 to stay under
  # GitHub Releases' 2 GiB single-asset limit.
  isoImage.squashfsCompression = lib.mkForce "xz -Xdict-size 100%";

  # Drop large hardware firmware blobs (~400-600 MB) and ZFS (~60 MB) not needed in VM testing.
  hardware.enableRedistributableFirmware = lib.mkForce false;
  boot.supportedFilesystems.zfs = lib.mkForce false;

  # Drop docs/manuals, Firefox (~250-300 MB), and alternate DE presets (keep Sint default).
  documentation.enable = lib.mkForce false;
  documentation.nixos.enable = lib.mkForce false;
  documentation.doc.enable = lib.mkForce false;
  programs.firefox.enable = lib.mkForce false;
  tanix.kiwi.enable = lib.mkForce false;
  tanix.kdekute.enable = lib.mkForce false;

  # Keep only Calamares on the live desktop (drop gparted).
  systemd.tmpfiles.settings."10-installer-desktop" = lib.mkForce {
    "/home/tanix/Desktop".d = {
      user = "tanix";
      group = "users";
      mode = "0755";
    };
    "/home/tanix/Desktop/calamares.desktop"."L+".argument =
      "${pkgs.calamares-nixos}/share/applications/calamares.desktop";
  };

  environment.plasma6.excludePackages = lib.mkForce (
    with pkgs.kdePackages;
    [
      ark
      dolphin
      dolphin-plugins
      elisa
      ffmpegthumbs
      gwenview
      kate
      khelpcenter
      krdp
      okular
      plasma-browser-integration
      plasma-keyboard
      plasma-workspace-wallpapers
      qtvirtualkeyboard
      spectacle
    ]
  );
}
