"""Master icon catalog and symlink alias registry for all 4 Tanix icon themes.

Ensures 100% parity across:
  - tanix-minimal        (Minimal flat squircles & flat places/status)
  - tanix-minimal-3d     (Glossy beveled 3D squircles & 3D places/status)
  - tanix-glass          (Frosted tinted glass discs & glass places/status)
  - tanix-minimal-skue   (Skeuomorphic hero objects in deep trays & skue places/status)
"""
import os

# 49 original flagship apps preserved verbatim in tanix-minimal-skue (and matched in all other themes)
FLAGSHIP_APPS = [
    "accessories-calculator",
    "accessories-text-editor",
    "applications-games",
    "applications-graphics",
    "ark",
    "calamares",
    "com.obsproject.Studio",
    "elisa",
    "filelight",
    "gparted",
    "gwenview",
    "help-browser",
    "htop",
    "hwinfo",
    "inkscape",
    "internet-chat",
    "internet-mail",
    "internet-web-browser",
    "kate",
    "kclock",
    "kdeconnect",
    "kdenlive",
    "keepassxc",
    "kmenuedit",
    "krdc",
    "ktorrent",
    "kwalletmanager",
    "kweather",
    "libreoffice-calc",
    "libreoffice-impress",
    "libreoffice-writer",
    "multimedia-video-player",
    "nix-snowflake",
    "office-calendar",
    "okular",
    "org.kde.qrca",
    "partitionmanager",
    "plasmadiscover",
    "preferences-desktop-emoticons",
    "preferences-system",
    "skanpage",
    "spectacle",
    "start-here-kde-plasma",
    "system-file-manager",
    "text-editor-code",
    "tools-report-bug",
    "utilities-system-monitor",
    "utilities-terminal",
    "virt-manager",
]

# 36 existing Skue-extra apps (upgraded in Skue, newly built for Glass, Minimal, Minimal 3D)
EXTENDED_APPS = [
    "alacritty",
    "audacity",
    "bitwarden",
    "blender",
    "burpsuite",
    "chatgpt",
    "claude",
    "com.system76.CosmicAppLibrary",
    "com.system76.CosmicWorkspaces",
    "discord",
    "docker",
    "firefox",
    "gemini",
    "ghidra",
    "ghostty",
    "gimp",
    "git",
    "krita",
    "libreoffice-base",
    "libreoffice-draw",
    "libreoffice-math",
    "neovim",
    "nextcloud",
    "obsidian",
    "ollama",
    "signal-desktop",
    "slack",
    "spotify",
    "steam",
    "syncthing",
    "tailscale",
    "telegram",
    "thunderbird",
    "vlc",
    "wireshark",
    "zed",
]

# 60 brand-new canonical apps built across all 4 themes
NEW_APPS = [
    # Browsers & Web
    "chromium",
    "brave-browser",
    "zen-browser",
    # Terminals & Shells
    "kitty",
    "wezterm",
    "tmux",
    # Code Editors & IDEs
    "vscode",
    "jetbrains-toolbox",
    "emacs",
    "sublime-text",
    "cursor",
    # DevOps, Cloud, Infra & DB
    "kubernetes",
    "terraform",
    "ansible",
    "github",
    "gitlab",
    "postman",
    "dbeaver",
    "grafana",
    "distrobox",
    "qemu",
    "remmina",
    # Security & Networking
    "1password",
    "proton-pass",
    "mullvad-vpn",
    "tor-browser",
    "veracrypt",
    "firewall-config",
    # Communication & Social
    "element-desktop",
    "zoom",
    "mattermost",
    "whatsapp",
    # Productivity & Knowledge
    "notion",
    "anki",
    "zotero",
    "todoist",
    "calibre",
    "xournalpp",
    # Media, Design & Audio/Video
    "figma",
    "davinci-resolve",
    "handbrake",
    "mpv",
    "strawberry",
    "darktable",
    "flameshot",
    "easyeffects",
    # Gaming & Emulation
    "lutris",
    "retroarch",
    "minecraft",
    # System, Backup, Utilities & Session
    "timeshift",
    "bleachbit",
    "missioncenter",
    "localsend",
    "flathub",
    "yubioath",
    "cups",
    "preferences-desktop-theme",
    "preferences-desktop-wallpaper",
    "preferences-system-network",
    "preferences-system-power",
    "system-lock-screen",
    "system-log-out",
    "system-reboot",
    "system-shutdown",
]

ALL_APPS = sorted(set(FLAGSHIP_APPS + EXTENDED_APPS + NEW_APPS))

ALL_PLACES = [
    "folder",
    "user-home",
    "user-desktop",
    "folder-documents",
    "folder-downloads",
    "folder-music",
    "folder-pictures",
    "folder-videos",
    "folder-development",
    "folder-publicshare",
    "folder-templates",
    "folder-cloud",
    "folder-favorites",
    "folder-recent",
    "folder-games",
    "folder-locked",
    "folder-root",
    "folder-remote",
    "network-server",
    "drive-harddisk",
    "drive-removable-media-usb",
    "drive-optical",
    "user-trash",
    "user-trash-full",
]

# Additional app aliases (merged with existing baseline symlinks from tanix-minimal-skue)
EXTRA_APP_LINKS = {
    # Browsers
    "google-chrome": "chromium",
    "chromium-browser": "chromium",
    "org.chromium.Chromium": "chromium",
    "com.google.Chrome": "chromium",
    "vivaldi": "chromium",
    "brave": "brave-browser",
    "com.brave.Browser": "brave-browser",
    "app.zen_browser.zen": "zen-browser",
    "io.github.zen_browser.zen": "zen-browser",
    "librewolf": "firefox",
    # Terminals
    "org.wezfurlong.wezterm": "wezterm",
    "foot": "utilities-terminal",
    "tilix": "utilities-terminal",
    "terminator": "utilities-terminal",
    # Editors & IDEs
    "code": "vscode",
    "code-oss": "vscode",
    "com.visualstudio.code": "vscode",
    "vscodium": "vscode",
    "codium": "vscode",
    "com.vscodium.codium": "vscode",
    "intellij-idea": "jetbrains-toolbox",
    "idea": "jetbrains-toolbox",
    "goland": "jetbrains-toolbox",
    "rustrover": "jetbrains-toolbox",
    "pycharm": "jetbrains-toolbox",
    "webstorm": "jetbrains-toolbox",
    "clion": "jetbrains-toolbox",
    "gnu-emacs": "emacs",
    "org.gnu.emacs": "emacs",
    "subl": "sublime-text",
    "com.sublimetext.three": "sublime-text",
    "cursor-editor": "cursor",
    # DevOps & Infra
    "k9s": "kubernetes",
    "lens": "kubernetes",
    "headlamp": "kubernetes",
    "kubectl": "kubernetes",
    "opentofu": "terraform",
    "tofu": "terraform",
    "github-desktop": "github",
    "io.github.shiftey.Desktop": "github",
    "com.getpostman.Postman": "postman",
    "bruno": "postman",
    "com.usebruno.Bruno": "postman",
    "insomnia": "postman",
    "io.dbeaver.DBeaverCommunity": "dbeaver",
    "pgadmin4": "dbeaver",
    "sqlitebrowser": "dbeaver",
    "datagrip": "dbeaver",
    "prometheus": "grafana",
    "boxbuddy": "distrobox",
    "virtualbox": "qemu",
    "org.gnome.Boxes": "qemu",
    "org.remmina.Remmina": "remmina",
    "rustdesk": "remmina",
    "anydesk": "remmina",
    # Security & Networking
    "com.onepassword.OnePassword": "1password",
    "protonpass": "proton-pass",
    "proton-mail": "proton-pass",
    "mullvad": "mullvad-vpn",
    "net.mullvad.MullvadBrowser": "mullvad-vpn",
    "torbrowser": "tor-browser",
    "org.torproject.torbrowser-launcher": "tor-browser",
    "org.veracrypt.VeraCrypt": "veracrypt",
    "gufw": "firewall-config",
    "ufw": "firewall-config",
    "firewalld": "firewall-config",
    # Comms
    "im.riot.Riot": "element-desktop",
    "element": "element-desktop",
    "us.zoom.Zoom": "zoom",
    "jitsi-meet": "zoom",
    "com.mattermost.Desktop": "mattermost",
    "zulip": "mattermost",
    "whatsapp-desktop": "whatsapp",
    "beeper": "whatsapp",
    # Productivity
    "notion-app": "notion",
    "appflowy": "notion",
    "anytype": "notion",
    "net.ankiweb.Anki": "anki",
    "org.zotero.Zotero": "zotero",
    "com.todoist.Todoist": "todoist",
    "io.github.alainm23.planify": "todoist",
    "com.calibre_ebook.calibre": "calibre",
    "calibre-gui": "calibre",
    "com.github.xournalpp.xournalpp": "xournalpp",
    # Media & Design
    "figma-linux": "figma",
    "penpot": "figma",
    "resolve": "davinci-resolve",
    "fr.handbrake.ghb": "handbrake",
    "ghb": "handbrake",
    "io.mpv.Mpv": "mpv",
    "org.strawberrymusicplayer.strawberry": "strawberry",
    "rhythmbox": "strawberry",
    "lollypop": "strawberry",
    "org.darktable.Darktable": "darktable",
    "rawtherapee": "darktable",
    "org.flameshot.Flameshot": "flameshot",
    "com.github.wwmm.easyeffects": "easyeffects",
    "pavucontrol": "easyeffects",
    "qpwgraph": "easyeffects",
    # Gaming
    "net.lutris.Lutris": "lutris",
    "heroic": "lutris",
    "com.heroicgameslauncher.hgl": "lutris",
    "org.libretro.RetroArch": "retroarch",
    "org.prismlauncher.PrismLauncher": "minecraft",
    "prismlauncher": "minecraft",
    # System & Utilities
    "timeshift-gtk": "timeshift",
    "pika-backup": "timeshift",
    "vorta": "timeshift",
    "org.bleachbit.BleachBit": "bleachbit",
    "stacer": "bleachbit",
    "io.missioncenter.MissionCenter": "missioncenter",
    "net.nokyan.Resources": "missioncenter",
    "org.localsend.localsend_app": "localsend",
    "com.github.tchx84.Flatseal": "flathub",
    "flatseal": "flathub",
    "io.github.flattool.Warehouse": "flathub",
    "com.yubico.yubioath": "yubioath",
    "authenticator": "yubioath",
    "system-config-printer": "cups",
    "printer": "cups",
    "preferences-desktop-color": "preferences-desktop-theme",
    "preferences-desktop-icons": "preferences-desktop-theme",
    "preferences-desktop-appearance": "preferences-desktop-theme",
    "preferences-desktop-display": "preferences-desktop-wallpaper",
    "preferences-system-network-sharing": "preferences-system-network",
    "nm-connection-editor": "preferences-system-network",
    "preferences-system-power-management": "preferences-system-power",
    "system-suspend": "preferences-system-power",
    "lock-screen": "system-lock-screen",
    "application-exit": "system-log-out",
    "system-restart": "system-reboot",
    "gnome-shutdown": "system-shutdown",
}

EXTRA_PLACE_LINKS = {
    "inode-directory": "folder",
    "folder-blue": "folder",
    "folder-open": "folder",
    "default-folder": "folder",
    "folder-home": "user-home",
    "desktop": "user-desktop",
    "folder-download": "folder-downloads",
    "folder-images": "folder-pictures",
    "folder-code": "folder-development",
    "folder-git": "folder-development",
    "folder-network": "network-server",
    "network-workgroup": "network-server",
    "drive-removable-media": "drive-removable-media-usb",
    "emptytrash": "user-trash",
    "gnome-stock-trash": "user-trash",
    "gnome-stock-trash-full": "user-trash-full",
    "folder-bookmark": "folder-favorites",
    "folder-bookmarks": "folder-favorites",
    "user-bookmarks": "folder-favorites",
    "folder-important": "folder-favorites",
    "folder-saved-search": "folder-recent",
    "document-open-recent": "folder-recent",
    "folder-steam": "folder-games",
    "folder-private": "folder-locked",
    "folder-encrypted": "folder-locked",
    "folder-vault": "folder-locked",
    "folder-system": "folder-root",
    "folder-ssh": "folder-remote",
    "folder-sftp": "folder-remote",
    "media-optical": "drive-optical",
    "drive-cdrom": "drive-optical",
}


def load_baseline_links(backup_skue_dir):
    """Read all existing symlinks from the backed-up tanix-minimal-skue theme."""
    res = {"apps": {}, "places": {}, "status": {}}
    for cat in res:
        d = os.path.join(backup_skue_dir, "scalable", cat)
        if not os.path.isdir(d):
            continue
        for f in sorted(os.listdir(d)):
            p = os.path.join(d, f)
            if os.path.islink(p) and f.endswith(".svg"):
                t = os.readlink(p)
                if t.endswith(".svg"):
                    res[cat][f[:-4]] = t[:-4]
    return res


def index_theme_text(name, comment, follows_color=True):
    fc = "true" if follows_color else "false"
    return f"""[Icon Theme]
Name={name}
Comment={comment}
Inherits=breeze,hicolor
Example=system-file-manager
DisplayDepth=32
LinkOverlay=link
LockOverlay=lockoverlay
ShareOverlay=share
ZipOverlay=zip
FollowsColorScheme={fc}

Directories=scalable/apps,scalable/places,scalable/status

[scalable/apps]
Size=48
Context=Applications
Type=Scalable
MinSize=16
MaxSize=512

[scalable/places]
Size=48
Context=Places
Type=Scalable
MinSize=16
MaxSize=512

[scalable/status]
Size=22
Context=Status
Type=Scalable
MinSize=8
MaxSize=512
"""
