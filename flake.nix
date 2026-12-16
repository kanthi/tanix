{
  description = "Tanix: a custom Linux distro built on NixOS";

  inputs.nixpkgs.url = "github:NixOS/nixpkgs/nixos-26.11";

  outputs =
    { self, nixpkgs }:
    let
      systems = [
        "aarch64-linux"
        "x86_64-linux"
      ];
      forAllSystems = nixpkgs.lib.genAttrs systems;

      mkIso =
        module: system:
        nixpkgs.lib.nixosSystem {
          modules = [
            module
            { nixpkgs.hostPlatform = system; }
          ];
        };
    in
    {
      # Branding module, also copied onto installed systems by the installer.
      nixosModules.tanix = ./modules/tanix;

      # Overlay that turns the NixOS Calamares installer into the Tanix one.
      overlays.installer = import ./installer;

      nixosConfigurations = {
        # Tanix Workstation: graphical live/installer ISO (KDE Plasma, KDEKute,
        # Hyprland, Server presets, and Security Edition via Calamares).
        workstation-iso-aarch64 = mkIso ./modules/iso.nix "aarch64-linux";
        workstation-iso-x86_64 = mkIso ./modules/iso.nix "x86_64-linux";
        # Tanix Server: small text installer with a role checklist.
        server-iso-aarch64 = mkIso ./modules/iso-server.nix "aarch64-linux";
        server-iso-x86_64 = mkIso ./modules/iso-server.nix "x86_64-linux";
        # Tanix Live-Lite: < 2 GB live branding/installer ISO for GitHub Actions.
        live-lite-iso-aarch64 = mkIso ./modules/iso-live-lite.nix "aarch64-linux";
        live-lite-iso-x86_64 = mkIso ./modules/iso-live-lite.nix "x86_64-linux";
      };

      # `nix build .#iso-workstation` (or `.#iso`) builds the Workstation ISO
      # for the build machine.
      packages = forAllSystems (
        system:
        let
          arch = nixpkgs.lib.head (nixpkgs.lib.splitString "-" system);
          workstationIsoSystem = self.nixosConfigurations."workstation-iso-${arch}";
          serverIsoSystem = self.nixosConfigurations."server-iso-${arch}";
          liveLiteIsoSystem = self.nixosConfigurations."live-lite-iso-${arch}";
          fastCompression = {
            isoImage.squashfsCompression = nixpkgs.lib.mkForce "zstd -Xcompression-level 3";
          };
          workstationIsoDevSystem = workstationIsoSystem.extendModules { modules = [ fastCompression ]; };
          serverIsoDevSystem = serverIsoSystem.extendModules { modules = [ fastCompression ]; };
        in
        {
          iso-workstation = workstationIsoSystem.config.system.build.isoImage;
          # Fast/cool local dev builds (lighter zstd-3 squashfs; slightly larger ISO).
          iso-workstation-dev = workstationIsoDevSystem.config.system.build.isoImage;
          # Compatibility aliases for the default Workstation ISO.
          iso = workstationIsoSystem.config.system.build.isoImage;
          iso-dev = workstationIsoDevSystem.config.system.build.isoImage;
          # `nix build .#iso-server`: the Tanix Server ISO.
          iso-server = serverIsoSystem.config.system.build.isoImage;
          iso-server-dev = serverIsoDevSystem.config.system.build.isoImage;
          # `nix build .#iso-live-lite`: < 2 GB live branding ISO for GitHub Actions.
          iso-live-lite = liveLiteIsoSystem.config.system.build.isoImage;
          # The patched installer files on their own, for quick inspection.
          installer-extensions = workstationIsoSystem.pkgs.calamares-nixos-extensions;
          default = self.packages.${system}.iso-workstation;
        }
      );

      formatter = forAllSystems (system: nixpkgs.legacyPackages.${system}.nixfmt);
    };
}
