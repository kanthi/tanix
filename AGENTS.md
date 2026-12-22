# Tanix Agent Rules

- **Nix runs in OrbStack (`tanix-builder`), not on macOS:** `nix` is not installed on the macOS host; run Nix evaluations and builds inside the `tanix-builder` OrbStack Linux machine via `./scripts/check-desktops.sh`, `./scripts/build-iso.sh`, or `orb -m tanix-builder bash -lc "..."` (always with `/opt/homebrew/bin:/usr/local/bin` on `PATH` so `orb` resolves).
- **Clean `tanix-builder` every 2 days:** Before or after `tanix-builder` work, ensure the 2-day garbage collection rule is satisfied by running `./scripts/clean-builder.sh --if-due` (or `./scripts/clean-builder.sh` manually after heavy builds) so `nix-collect-garbage -d` + `fstrim` keeps OrbStack disk usage bounded.
- **Keep `tanix-builder` stopped when idle:** Run `orb stop tanix-builder` immediately after `./scripts/build-iso.sh` or `./scripts/check-desktops.sh` finishes unless actively iterating on consecutive builds.
- **Keep builds cool and out of the app directory:** Use `./scripts/build-iso.sh` defaults (`iso-dev`, `2` cores, `nice -n 10`) unless `--release` is requested, and keep ISOs and VMs under `~/Workspace/FusionVMs/tanix`.
- **Never destroy the Fusion VM unasked:** Use `./scripts/fusion-vm.sh` cleanly; never call `vmrun deleteVM` unless explicitly instructed.
