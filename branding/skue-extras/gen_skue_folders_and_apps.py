"""Additional folder (places) and app icons for Tanix Minimal Skue.

Matches the exact design language of gen_skue_extras.py (coloured tray with
sunken well and one glossy object in it; Qt SVG Tiny compatible: gradients,
paths, transforms, opacity only — no filters, masks, clip paths or patterns).

Usage (from apps/tanix):
    python3 branding/skue-extras/gen_skue_folders_and_apps.py modules/tanix/assets/icons/tanix-minimal-skue/scalable
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gen_skue_extras import doc, lin, shadow, tray


# ------------------------------------------------------------------ Places (Folders & Drives)
def folder_icon(emblem="", top_col=("#5b9bff", "#2c6ae0"), front_col=("#7ab4ff", "#3f7ff0", "#1e56c2")):
    t0, t1 = top_col
    f0, f1, f2 = front_col
    s = (
        "<defs>"
        + lin("fback", [(0, t0), (1, t1)], 0, 0, 0, 1)
        + lin("ffront", [(0, f0), (0.45, f1), (1, f2)], 0, 0, 0, 1)
        + lin("fpaper", [(0, "#ffffff"), (1, "#dce6f5")], 0, 0, 0, 1)
        + "</defs>"
    )
    s += shadow(64, 108, 44)
    s += (
        '<path d="M18 32 A10 10 0 0 1 28 22 H48 C52 22 55 24 58 28 L61 32 H100 '
        'A10 10 0 0 1 110 42 V94 A10 10 0 0 1 100 104 H28 A10 10 0 0 1 18 94 Z" '
        'fill="url(#fback)" stroke="#1b4ca8" stroke-opacity="0.45" stroke-width="1.2"/>'
    )
    s += '<rect x="24" y="36" width="80" height="14" rx="4" fill="url(#fpaper)" opacity="0.92"/>'
    s += (
        '<path d="M14 44 A10 10 0 0 1 24 34 H104 A10 10 0 0 1 114 44 L111 96 '
        'A10 10 0 0 1 101 106 H27 A10 10 0 0 1 17 96 Z" '
        'fill="url(#ffront)" stroke="#19459c" stroke-opacity="0.4" stroke-width="1.2"/>'
    )
    s += '<path d="M24 36 H104" stroke="#ffffff" stroke-opacity="0.65" stroke-width="2" stroke-linecap="round"/>'
    s += '<path d="M24 98 H104" stroke="#0d2b66" stroke-opacity="0.22" stroke-width="2" stroke-linecap="round"/>'
    if emblem:
        s += emblem
    return s


def emboss(inner_svg):
    return (
        f'<g transform="translate(0,1.4)" fill="#ffffff" fill-opacity="0.35" stroke="#ffffff" stroke-opacity="0.35">{inner_svg}</g>'
        f'<g fill="#12387d" fill-opacity="0.52" stroke="#12387d" stroke-opacity="0.52">{inner_svg}</g>'
    )


def drive_harddisk():
    s = (
        "<defs>"
        + lin("dtop", [(0, "#f5f7fa"), (0.5, "#dce1e8"), (1, "#b8c0cc")], 0, 0, 0, 1)
        + lin("dfront", [(0, "#68707d"), (1, "#393e47")], 0, 0, 0, 1)
        + "</defs>"
        + shadow(64, 108, 44)
        + '<path d="M24 30 A8 8 0 0 1 32 22 H96 A8 8 0 0 1 104 30 L110 86 A8 8 0 0 1 102 94 H26 A8 8 0 0 1 18 86 Z" fill="url(#dtop)" stroke="#959eab" stroke-width="1.2"/>'
        + '<rect x="18" y="84" width="92" height="18" rx="6" fill="url(#dfront)"/>'
        + '<circle cx="96" cy="93" r="3.5" fill="#4ade80"/>'
        + '<rect x="28" y="90" width="28" height="5" rx="2.5" fill="#23272e"/>'
    )
    return s


def drive_usb():
    s = (
        "<defs>"
        + lin("ubody", [(0, "#5e9eff"), (0.5, "#2b6be0"), (1, "#1846a3")], 0, 0, 1, 0)
        + "</defs>"
        + shadow(64, 112, 24)
        + '<rect x="46" y="18" width="36" height="26" rx="3" fill="url(#chrome)" stroke="#8c95a3" stroke-width="1.2"/>'
        + '<rect x="53" y="25" width="7" height="7" rx="1" fill="#474e59"/>'
        + '<rect x="68" y="25" width="7" height="7" rx="1" fill="#474e59"/>'
        + '<rect x="38" y="42" width="52" height="64" rx="10" fill="url(#ubody)" stroke="#163c8a" stroke-width="1.2"/>'
        + '<path d="M44 48 V100" stroke="#ffffff" stroke-opacity="0.4" stroke-width="3" stroke-linecap="round"/>'
        + '<circle cx="64" cy="92" r="4" fill="#ffffff" opacity="0.65"/>'
    )
    return s


PLACES = {
    "folder": folder_icon(),
    "user-home": folder_icon(
        emboss('<path d="M64 52 L46 67 H51 V84 H60 V74 H68 V84 H77 V67 H82 Z" stroke-width="1" stroke-linejoin="round"/>')
    ),
    "user-desktop": folder_icon(
        emboss(
            '<rect x="46" y="54" width="36" height="24" rx="3" fill="none" stroke-width="3.5"/>'
            '<path d="M56 84 H72 M64 78 V84" fill="none" stroke-width="3.5" stroke-linecap="round"/>'
        )
    ),
    "folder-documents": folder_icon(
        emboss(
            '<path d="M51 52 H69 L77 60 V86 H51 Z" fill="none" stroke-width="3.2" stroke-linejoin="round"/>'
            '<path d="M57 66 H71 M57 73 H71 M57 80 H65" fill="none" stroke-width="2.6" stroke-linecap="round"/>'
        )
    ),
    "folder-downloads": folder_icon(
        emboss('<path d="M64 52 V76 M53 66 L64 78 L75 66 M49 84 H79" fill="none" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>')
    ),
    "folder-music": folder_icon(
        emboss(
            '<path d="M57 78 V57 L77 53 V74" fill="none" stroke-width="3.6" stroke-linecap="round" stroke-linejoin="round"/>'
            '<circle cx="53" cy="79" r="5"/><circle cx="73" cy="75" r="5"/>'
        )
    ),
    "folder-pictures": folder_icon(
        emboss(
            '<rect x="46" y="54" width="36" height="28" rx="3" fill="none" stroke-width="3.2"/>'
            '<circle cx="56" cy="63" r="3"/>'
            '<path d="M48 79 L59 68 L67 75 L73 69 L80 79 Z" stroke-width="1" stroke-linejoin="round"/>'
        )
    ),
    "folder-videos": folder_icon(
        emboss(
            '<rect x="46" y="54" width="36" height="28" rx="3" fill="none" stroke-width="3.2"/>'
            '<path d="M60 62 L72 68 L60 74 Z" stroke-width="1" stroke-linejoin="round"/>'
        )
    ),
    "folder-development": folder_icon(
        emboss('<path d="M56 61 L48 69 L56 77 M72 61 L80 69 L72 77 M67 58 L61 80" fill="none" stroke-width="3.6" stroke-linecap="round" stroke-linejoin="round"/>')
    ),
    "folder-publicshare": folder_icon(
        emboss(
            '<circle cx="64" cy="61" r="6"/><path d="M51 82 C51 74 77 74 77 82" fill="none" stroke-width="3.6" stroke-linecap="round"/>'
        )
    ),
    "folder-templates": folder_icon(
        emboss(
            '<path d="M50 82 L78 54 V82 Z" fill="none" stroke-width="3.4" stroke-linejoin="round"/>'
        )
    ),
    "folder-cloud": folder_icon(
        emboss(
            '<path d="M50 78 H77 A7 7 0 0 0 76 64 A10 10 0 0 0 57 61 A8 8 0 0 0 50 78 Z" fill="none" stroke-width="3.4" stroke-linejoin="round"/>'
        )
    ),
    "network-server": folder_icon(
        emboss(
            '<circle cx="64" cy="69" r="14" fill="none" stroke-width="3"/>'
            '<path d="M50 69 H78 M64 55 C59 61 59 77 64 83 C69 77 69 61 64 55 Z" fill="none" stroke-width="2.4"/>'
        )
    ),
    "drive-harddisk": drive_harddisk(),
    "drive-removable-media-usb": drive_usb(),
}

PLACE_LINKS = {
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
}


# ------------------------------------------------------------------ Apps
def cosmic_workspaces():
    well = (
        '<defs>'
        + lin("cwbg", [(0, "#1d2747"), (1, "#0f1529")], 0, 0, 0, 1)
        + lin("card1", [(0, "#6ee7e7"), (1, "#2a8fa8")], 0, 0, 1, 1)
        + lin("card2", [(0, "#ffffff"), (1, "#d5e4f5")], 0, 0, 0, 1)
        + '</defs>'
        '<rect x="22" y="28" width="84" height="80" rx="13" fill="url(#cwbg)"/>'
        '<rect x="34" y="42" width="44" height="34" rx="7" fill="url(#card1)" opacity="0.88"/>'
        '<rect x="38" y="47" width="16" height="4" rx="2" fill="#ffffff" opacity="0.7"/>'
        + shadow(72, 86, 22)
        + '<rect x="50" y="56" width="44" height="34" rx="7" fill="url(#card2)" stroke="#ffffff" stroke-width="1"/>'
        '<rect x="55" y="62" width="18" height="4" rx="2" fill="#3a6cd8"/>'
        '<rect x="55" y="70" width="34" height="14" rx="3" fill="#dce7f7"/>'
    )
    return tray(("#6288e8", "#3a62c9", "#244296"), ("#2b489c", "#172a61"), "#101e47", well)


def cosmic_app_library():
    well = '<rect x="22" y="28" width="84" height="80" rx="13" fill="#182033"/>'
    colors = [
        "#ff7b6b", "#ffb84d", "#5fd38d",
        "#58a6ff", "#a78bfa", "#f472b6",
        "#38bdf8", "#facc15", "#cbd5e1",
    ]
    idx = 0
    for row in range(3):
        for col in range(3):
            x = 34 + col * 22
            y = 38 + row * 22
            c = colors[idx]
            idx += 1
            well += (
                f'<rect x="{x}" y="{y}" width="16" height="16" rx="4.5" fill="{c}"/>'
                f'<rect x="{x}" y="{y}" width="16" height="8" rx="4.5" fill="url(#gloss)"/>'
            )
    return tray(("#4a5c80", "#2f3d59", "#1d273b"), ("#222c42", "#121826"), "#0d121c", well)


def docker_app():
    well = (
        '<defs>'
        + lin("sea", [(0, "#14487a"), (1, "#0b2a4a")], 0, 0, 0, 1)
        + lin("box1", [(0, "#6bc4ff"), (1, "#2484d6")], 0, 0, 0, 1)
        + lin("box2", [(0, "#9be0ff"), (1, "#3ba1eb")], 0, 0, 0, 1)
        + '</defs>'
        '<rect x="22" y="28" width="84" height="80" rx="13" fill="url(#sea)"/>'
        '<rect x="44" y="42" width="16" height="13" rx="2.5" fill="url(#box2)"/>'
        '<rect x="62" y="42" width="16" height="13" rx="2.5" fill="url(#box1)"/>'
        '<rect x="35" y="57" width="16" height="13" rx="2.5" fill="url(#box1)"/>'
        '<rect x="53" y="57" width="16" height="13" rx="2.5" fill="url(#box2)"/>'
        '<rect x="71" y="57" width="16" height="13" rx="2.5" fill="url(#box1)"/>'
        '<path d="M30 74 H98 C95 88 82 95 62 95 C43 95 32 87 30 74 Z" fill="url(#clay)"/>'
        '<circle cx="80" cy="83" r="3" fill="#14487a"/>'
    )
    return tray(("#52b3f5", "#2486d9", "#155ca3"), ("#1764ab", "#0d3d6b"), "#092b4d", well)


def git_app():
    well = (
        '<rect x="22" y="28" width="84" height="80" rx="13" fill="#2b1712"/>'
        '<path d="M48 44 V88 M48 64 C48 54 78 58 78 46" fill="none" stroke="url(#chrome)" stroke-width="6.5" stroke-linecap="round"/>'
        '<circle cx="48" cy="44" r="8" fill="url(#clay)" stroke="#c94a28" stroke-width="2.5"/>'
        '<circle cx="78" cy="46" r="8" fill="url(#clay)" stroke="#c94a28" stroke-width="2.5"/>'
        '<circle cx="48" cy="88" r="8" fill="url(#clay)" stroke="#c94a28" stroke-width="2.5"/>'
    )
    return tray(("#ff8357", "#e8542a", "#b83614"), ("#9e2d10", "#5e1908"), "#421105", well)


def blender_app():
    well = (
        '<defs>'
        + lin("bltop", [(0, "#ffd28a"), (1, "#ff9933")], 0, 0, 0, 1)
        + lin("blleft", [(0, "#f07b26"), (1, "#c44d10")], 0, 0, 0, 1)
        + lin("blright", [(0, "#5ea8ff"), (1, "#235ec4")], 0, 0, 0, 1)
        + '</defs>'
        '<rect x="22" y="28" width="84" height="80" rx="13" fill="#1b2030"/>'
        + shadow(64, 96, 24)
        + '<polygon points="64,38 92,53 64,68 36,53" fill="url(#bltop)"/>'
        '<polygon points="36,53 64,68 64,96 36,81" fill="url(#blleft)"/>'
        '<polygon points="92,53 64,68 64,96 92,81" fill="url(#blright)"/>'
    )
    return tray(("#ffa54d", "#e3751e", "#b04e0b"), ("#8c3e08", "#4f2204"), "#381803", well)


def obsidian_app():
    well = (
        '<defs>'
        + lin("ob1", [(0, "#c89eff"), (1, "#7b43d6")], 0, 0, 1, 1)
        + lin("ob2", [(0, "#9b64f0"), (1, "#4e2299")], 0, 0, 0, 1)
        + lin("ob3", [(0, "#6d3ac4"), (1, "#2f1163")], 0, 0, 0, 1)
        + '</defs>'
        '<rect x="22" y="28" width="84" height="80" rx="13" fill="#160f26"/>'
        + shadow(64, 96, 20)
        + '<polygon points="64,36 86,58 64,96 42,58" fill="url(#ob2)"/>'
        '<polygon points="64,36 86,58 64,64" fill="url(#ob1)"/>'
        '<polygon points="64,36 42,58 64,64" fill="#b485ff" opacity="0.85"/>'
        '<polygon points="64,64 86,58 64,96" fill="url(#ob3)"/>'
    )
    return tray(("#a474f5", "#713fd1", "#4a2299"), ("#421f87", "#240f4f"), "#180a36", well)


def tailscale_app():
    well = '<rect x="22" y="28" width="84" height="80" rx="13" fill="#181b21"/>'
    lit = {(1, 0), (1, 1), (1, 2), (2, 1)}
    for r in range(3):
        for c in range(3):
            cx = 44 + c * 20
            cy = 48 + r * 20
            if (r, c) in lit:
                well += f'<circle cx="{cx}" cy="{cy}" r="6.5" fill="url(#clay)"/>'
            else:
                well += f'<circle cx="{cx}" cy="{cy}" r="6.5" fill="#464d5c"/>'
    return tray(("#5c6473", "#3d434f", "#262a33"), ("#2a2e38", "#16191f"), "#0f1116", well)


def wireshark_app():
    well = (
        '<defs>'
        + lin("wsbg", [(0, "#194f6e"), (1, "#0c2b3d")], 0, 0, 0, 1)
        + lin("fin", [(0, "#ffffff"), (1, "#a7d5ed")], 0, 0, 0, 1)
        + '</defs>'
        '<rect x="22" y="28" width="84" height="80" rx="13" fill="url(#wsbg)"/>'
        '<path d="M34 84 C46 84 52 46 78 44 C70 58 72 74 82 84 H96" fill="none" stroke="url(#fin)" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>'
        '<path d="M44 84 C52 72 58 52 76 46 C70 60 72 74 80 84 Z" fill="url(#fin)" opacity="0.28"/>'
    )
    return tray(("#4db2d9", "#2184ad", "#115a7a"), ("#136082", "#09354a"), "#062433", well)


def firefox_app():
    well = (
        '<defs>'
        + lin("ffglobe", [(0, "#7c4dff"), (1, "#2a1f7a")], 0, 0, 0, 1)
        + lin("ffflame", [(0, "#ffda57"), (0.5, "#ff7b29"), (1, "#d92b4b")], 0, 0, 1, 1)
        + '</defs>'
        '<rect x="22" y="28" width="84" height="80" rx="13" fill="#181236"/>'
        '<circle cx="64" cy="68" r="24" fill="url(#ffglobe)"/>'
        '<path d="M84 54 C92 68 84 92 64 93 C44 94 35 76 42 58 C46 48 56 44 64 46 C54 50 51 62 58 70 C65 78 79 73 84 54 Z" fill="url(#ffflame)"/>'
    )
    return tray(("#ff9b42", "#e85c25", "#b5283d"), ("#8f2438", "#4d1126"), "#330b1a", well)


def spotify_app():
    well = (
        '<rect x="22" y="28" width="84" height="80" rx="13" fill="#102418"/>'
        '<circle cx="64" cy="68" r="26" fill="#1db954"/>'
        '<path d="M48 60 C58 56 72 57 81 62" fill="none" stroke="#0d1f14" stroke-width="5" stroke-linecap="round"/>'
        '<path d="M51 69 C59 66 70 67 77 71" fill="none" stroke="#0d1f14" stroke-width="4.2" stroke-linecap="round"/>'
        '<path d="M54 77 C60 75 68 76 74 79" fill="none" stroke="#0d1f14" stroke-width="3.6" stroke-linecap="round"/>'
    )
    return tray(("#4be07d", "#1db954", "#128038"), ("#127334", "#093d1b"), "#062912", well)


def discord_app():
    well = (
        '<rect x="22" y="28" width="84" height="80" rx="13" fill="#1f2347"/>'
        '<path d="M42 52 C49 47 79 47 86 52 L92 78 C86 85 78 87 72 86 L69 80 H59 L56 86 C50 87 42 85 36 78 Z" fill="url(#clay)"/>'
        '<circle cx="53" cy="67" r="5" fill="#4752c4"/>'
        '<circle cx="75" cy="67" r="5" fill="#4752c4"/>'
    )
    return tray(("#7b88ff", "#5865f2", "#3b45b8"), ("#3740a8", "#1f2566"), "#141847", well)


def slack_app():
    well = (
        '<rect x="22" y="28" width="84" height="80" rx="13" fill="#2c122e"/>'
        '<rect x="44" y="42" width="11" height="24" rx="5.5" fill="#36c5f0"/>'
        '<rect x="66" y="44" width="24" height="11" rx="5.5" fill="#2eb67d"/>'
        '<rect x="73" y="68" width="11" height="24" rx="5.5" fill="#ecb22e"/>'
        '<rect x="38" y="75" width="24" height="11" rx="5.5" fill="#e01e5a"/>'
    )
    return tray(("#7a377d", "#4a154b", "#2d0b2e"), ("#380f38", "#1f071f"), "#140414", well)


def telegram_app():
    well = (
        '<rect x="22" y="28" width="84" height="80" rx="13" fill="#113652"/>'
        '<path d="M36 67 L88 46 L78 88 L62 76 L54 83 L55 71 Z" fill="url(#clay)"/>'
        '<path d="M88 46 L55 71 L62 76 Z" fill="#b3d9f2"/>'
    )
    return tray(("#52c2ff", "#29a9eb", "#167db8"), ("#1673a8", "#0b4163"), "#072b42", well)


def signal_app():
    well = (
        '<rect x="22" y="28" width="84" height="80" rx="13" fill="#132e63"/>'
        '<circle cx="64" cy="66" r="24" fill="none" stroke="#ffffff" stroke-opacity="0.55" stroke-width="3" stroke-dasharray="7 6"/>'
        '<path d="M46 66 A18 18 0 1 1 64 84 H48 L51 77 A18 18 0 0 1 46 66 Z" fill="url(#clay)"/>'
    )
    return tray(("#5c93ff", "#3a76f0", "#1f53bd"), ("#204ea8", "#102b61"), "#0a1c42", well)


def steam_app():
    well = (
        '<rect x="22" y="28" width="84" height="80" rx="13" fill="#111d30"/>'
        '<path d="M32 76 L58 72 L74 54" fill="none" stroke="url(#chrome)" stroke-width="9" stroke-linecap="round"/>'
        '<circle cx="74" cy="54" r="12" fill="url(#clay)" stroke="#1b2d4a" stroke-width="3"/>'
        '<circle cx="74" cy="54" r="5" fill="#1b2d4a"/>'
        '<circle cx="56" cy="76" r="9" fill="url(#clay)" stroke="#1b2d4a" stroke-width="2.5"/>'
    )
    return tray(("#3b5d85", "#1b3a5c", "#0f2036"), ("#142a45", "#091524"), "#050d17", well)


def vlc_app():
    well = (
        '<rect x="22" y="28" width="84" height="80" rx="13" fill="#26190f"/>'
        '<path d="M36 88 L46 78 H82 L92 88 Z" fill="#e86f15"/>'
        '<path d="M58 40 H70 L82 82 H46 Z" fill="#ff851b"/>'
        '<path d="M55 52 H73 L76 62 H52 Z" fill="url(#clay)"/>'
        '<path d="M50 70 H78 L80 78 H48 Z" fill="url(#clay)"/>'
    )
    return tray(("#ff9f40", "#eb7115", "#b54b07"), ("#943d06", "#542102"), "#3b1601", well)


def gimp_app():
    well = (
        '<rect x="22" y="28" width="84" height="80" rx="13" fill="#26221e"/>'
        '<ellipse cx="64" cy="68" rx="26" ry="20" fill="url(#clay)"/>'
        '<circle cx="52" cy="62" r="4.5" fill="#ef4444"/>'
        '<circle cx="64" cy="56" r="4.5" fill="#f59e0b"/>'
        '<circle cx="76" cy="62" r="4.5" fill="#3b82f6"/>'
        '<circle cx="74" cy="74" r="4.5" fill="#22c55e"/>'
        '<circle cx="52" cy="74" r="5" fill="#26221e"/>'
    )
    return tray(("#8f8273", "#63594e", "#403932"), ("#4a423a", "#29241f"), "#1c1815", well)


def krita_app():
    well = (
        '<rect x="22" y="28" width="84" height="80" rx="13" fill="#1e1b29"/>'
        '<circle cx="54" cy="62" r="16" fill="#ff4da6" opacity="0.85"/>'
        '<circle cx="74" cy="62" r="16" fill="#38bdf8" opacity="0.85"/>'
        '<circle cx="64" cy="76" r="16" fill="#facc15" opacity="0.85"/>'
        '<path d="M40 46 L72 78" stroke="url(#chrome)" stroke-width="6" stroke-linecap="round"/>'
    )
    return tray(("#d966c5", "#9b3cb8", "#5c2185"), ("#561e7a", "#2e0f45"), "#1e092e", well)


def audacity_app():
    well = (
        '<rect x="22" y="28" width="84" height="80" rx="13" fill="#121e3d"/>'
        '<path d="M40 72 V64 A24 24 0 0 1 88 64 V72" fill="none" stroke="url(#chrome)" stroke-width="6" stroke-linecap="round"/>'
        '<rect x="35" y="64" width="10" height="20" rx="5" fill="url(#clay)"/>'
        '<rect x="83" y="64" width="10" height="20" rx="5" fill="url(#clay)"/>'
        '<path d="M48 72 L54 58 L60 80 L66 54 L72 78 L78 66" fill="none" stroke="#ff9f1c" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>'
    )
    return tray(("#4d7cff", "#2352d9", "#133294"), ("#16379c", "#0a1c57"), "#06123b", well)


def neovim_app():
    well = (
        '<rect x="22" y="28" width="84" height="80" rx="13" fill="#11211c"/>'
        '<polygon points="42,42 54,42 54,94 42,84" fill="#38bdf8"/>'
        '<polygon points="74,42 86,52 86,94 74,94" fill="#4ade80"/>'
        '<polygon points="42,42 54,42 86,94 74,94" fill="#22c55e"/>'
    )
    return tray(("#52d681", "#26a65b", "#156e3b"), ("#166b3a", "#0b3d20"), "#072915", well)


def zed_app():
    well = (
        '<rect x="22" y="28" width="84" height="80" rx="13" fill="#131926"/>'
        '<path d="M42 48 H86 L42 88 H86" fill="none" stroke="url(#chrome)" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>'
    )
    return tray(("#5c85d6", "#3157a8", "#1d3773"), ("#203b7a", "#101f42"), "#0a142b", well)


def alacritty_app():
    well = (
        '<rect x="22" y="28" width="84" height="80" rx="13" fill="#17191f"/>'
        '<polygon points="64,38 86,90 74,90 64,65 54,90 42,90" fill="#ff7b29"/>'
        '<polygon points="64,72 70,88 64,96 58,88" fill="#38bdf8"/>'
    )
    return tray(("#4b5263", "#2d323d", "#1a1d24"), ("#21252e", "#111318"), "#0b0c0f", well)


def ghostty_app():
    well = (
        '<rect x="22" y="28" width="84" height="80" rx="13" fill="#181c36"/>'
        '<path d="M42 90 V62 A22 22 0 0 1 86 62 V90 L77 83 L68 90 L60 83 L51 90 Z" fill="url(#clay)"/>'
        '<circle cx="56" cy="62" r="4" fill="#181c36"/>'
        '<circle cx="72" cy="62" r="4" fill="#181c36"/>'
    )
    return tray(("#5865a8", "#353f75", "#1f264d"), ("#242c57", "#121630"), "#0b0e1f", well)


def bitwarden_app():
    well = (
        '<rect x="22" y="28" width="84" height="80" rx="13" fill="#10254a"/>'
        '<path d="M42 44 H86 V68 C86 82 64 94 64 94 C64 94 42 82 42 68 Z" fill="url(#clay)"/>'
        '<path d="M64 49 H80 V68 C80 78 64 87 64 87 Z" fill="#175ddc"/>'
    )
    return tray(("#4a8cff", "#175ddc", "#0f3f9c"), ("#1244a6", "#09255c"), "#06183d", well)


def syncthing_app():
    well = (
        '<rect x="22" y="28" width="84" height="80" rx="13" fill="#0f2c42"/>'
        '<circle cx="64" cy="68" r="22" fill="none" stroke="url(#clay)" stroke-width="4.5"/>'
        '<path d="M64 68 L82 56 M64 68 L44 74 M64 68 L74 86" stroke="url(#clay)" stroke-width="4"/>'
        '<circle cx="64" cy="68" r="5" fill="#ffffff"/>'
        '<circle cx="82" cy="56" r="5" fill="#ffffff"/>'
        '<circle cx="44" cy="74" r="5" fill="#ffffff"/>'
        '<circle cx="74" cy="86" r="5" fill="#ffffff"/>'
    )
    return tray(("#47c3f0", "#1895c9", "#0e648f"), ("#106b96", "#073b54"), "#042638", well)


def nextcloud_app():
    well = (
        '<rect x="22" y="28" width="84" height="80" rx="13" fill="#0b3452"/>'
        '<circle cx="44" cy="68" r="8" fill="none" stroke="url(#clay)" stroke-width="4.5"/>'
        '<circle cx="64" cy="68" r="13" fill="none" stroke="url(#clay)" stroke-width="5"/>'
        '<circle cx="84" cy="68" r="8" fill="none" stroke="url(#clay)" stroke-width="4.5"/>'
    )
    return tray(("#3ba8e8", "#0082c9", "#005a8f"), ("#005f96", "#003554"), "#002338", well)


def thunderbird_app():
    well = (
        '<rect x="22" y="28" width="84" height="80" rx="13" fill="#102b52"/>'
        '<rect x="38" y="48" width="52" height="36" rx="6" fill="url(#clay)"/>'
        '<path d="M40 50 L64 70 L88 50" fill="none" stroke="#2563eb" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"/>'
    )
    return tray(("#4d9eff", "#1f6fe0", "#11479e"), ("#134ba3", "#09295c"), "#061b3d", well)


def libreoffice_base():
    well = (
        '<rect x="22" y="28" width="84" height="80" rx="13" fill="#2e1129"/>'
        '<ellipse cx="64" cy="48" rx="22" ry="8" fill="url(#clay)"/>'
        '<path d="M42 48 V64 C42 69 86 69 86 64 V48" fill="none" stroke="url(#clay)" stroke-width="4"/>'
        '<path d="M42 64 V82 C42 87 86 87 86 82 V64" fill="none" stroke="url(#clay)" stroke-width="4"/>'
    )
    return tray(("#c959b8", "#942b85", "#611757"), ("#69195e", "#380b32"), "#240620", well)


def libreoffice_draw():
    well = (
        '<rect x="22" y="28" width="84" height="80" rx="13" fill="#2e210e"/>'
        '<circle cx="52" cy="56" r="13" fill="#fbbf24"/>'
        '<rect x="60" y="60" width="24" height="24" rx="4" fill="#f97316"/>'
        '<polygon points="56,64 70,88 42,88" fill="url(#clay)"/>'
    )
    return tray(("#f5b942", "#d98816", "#9e5c09"), ("#8f5408", "#4d2c03"), "#331d02", well)


def libreoffice_math():
    well = (
        '<rect x="22" y="28" width="84" height="80" rx="13" fill="#182230"/>'
        '<path d="M42 72 L50 84 L60 48 H84" fill="none" stroke="url(#chrome)" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>'
        '<path d="M66 64 L80 80 M80 64 L66 80" stroke="#60a5fa" stroke-width="5" stroke-linecap="round"/>'
    )
    return tray(("#6b82a3", "#465a78", "#2b394d"), ("#303f54", "#18202b"), "#10151c", well)


def burpsuite_app():
    well = (
        '<rect x="22" y="28" width="84" height="80" rx="13" fill="#211814"/>'
        '<path d="M64 38 V54 L46 68 H64 V80 L82 66 H64 V96" fill="none" stroke="#ff6633" stroke-width="6.5" stroke-linecap="round" stroke-linejoin="round"/>'
    )
    return tray(("#ff884d", "#e8551a", "#a83308"), ("#8f2c07", "#4d1603"), "#330e01", well)


def ghidra_app():
    well = (
        '<rect x="22" y="28" width="84" height="80" rx="13" fill="#241013"/>'
        '<polygon points="64,38 86,52 86,84 64,98 42,84 42,52" fill="none" stroke="url(#chrome)" stroke-width="5"/>'
        '<path d="M54 62 H74 M54 72 H68" stroke="#f87171" stroke-width="5" stroke-linecap="round"/>'
    )
    return tray(("#e05252", "#b32424", "#7a1212"), ("#731111", "#3d0808"), "#290505", well)


def claude_app():
    well = (
        '<rect x="22" y="28" width="84" height="80" rx="13" fill="#2b1a14"/>'
        '<path d="M64 40 V96 M36 68 H92 M44 48 L84 88 M84 48 L44 88" stroke="#f2b89b" stroke-width="6" stroke-linecap="round"/>'
        '<circle cx="64" cy="68" r="8" fill="#d97757"/>'
    )
    return tray(("#e89374", "#cc6b49", "#994528"), ("#8a3e23", "#4d2111"), "#33150a", well)


def chatgpt_app():
    well = (
        '<rect x="22" y="28" width="84" height="80" rx="13" fill="#0d2922"/>'
        '<circle cx="64" cy="54" r="12" fill="none" stroke="url(#clay)" stroke-width="4.5"/>'
        '<circle cx="52" cy="74" r="12" fill="none" stroke="url(#clay)" stroke-width="4.5"/>'
        '<circle cx="76" cy="74" r="12" fill="none" stroke="url(#clay)" stroke-width="4.5"/>'
    )
    return tray(("#3bc9a8", "#10a37f", "#0a7057"), ("#0c6b54", "#063b2e"), "#03261d", well)


def gemini_app():
    well = (
        '<defs>'
        + lin("gem", [(0, "#60a5fa"), (0.5, "#a78bfa"), (1, "#f472b6")], 0, 0, 1, 1)
        + '</defs>'
        '<rect x="22" y="28" width="84" height="80" rx="13" fill="#13162b"/>'
        '<path d="M64 38 C66 56 76 66 94 68 C76 70 66 80 64 98 C62 80 52 70 34 68 C52 66 62 56 64 38 Z" fill="url(#gem)"/>'
    )
    return tray(("#6b8cff", "#4759d9", "#2a3399"), ("#2a328f", "#14184f"), "#0d1036", well)


def ollama_app():
    well = (
        '<rect x="22" y="28" width="84" height="80" rx="13" fill="#1c1f24"/>'
        '<path d="M48 90 V62 C48 54 52 44 56 44 C59 44 60 52 62 54 H66 C68 52 69 44 72 44 C76 44 80 54 80 62 V90 Z" fill="url(#clay)"/>'
        '<circle cx="58" cy="66" r="3" fill="#1c1f24"/>'
        '<circle cx="70" cy="66" r="3" fill="#1c1f24"/>'
    )
    return tray(("#d4d8e0", "#a6adb8", "#767e8a"), ("#6e7682", "#3d424a"), "#282c33", well)


APPS = {
    "com.system76.CosmicWorkspaces": cosmic_workspaces(),
    "com.system76.CosmicAppLibrary": cosmic_app_library(),
    "docker": docker_app(),
    "git": git_app(),
    "blender": blender_app(),
    "obsidian": obsidian_app(),
    "tailscale": tailscale_app(),
    "wireshark": wireshark_app(),
    "firefox": firefox_app(),
    "spotify": spotify_app(),
    "discord": discord_app(),
    "slack": slack_app(),
    "telegram": telegram_app(),
    "signal-desktop": signal_app(),
    "steam": steam_app(),
    "vlc": vlc_app(),
    "gimp": gimp_app(),
    "krita": krita_app(),
    "audacity": audacity_app(),
    "neovim": neovim_app(),
    "zed": zed_app(),
    "alacritty": alacritty_app(),
    "ghostty": ghostty_app(),
    "bitwarden": bitwarden_app(),
    "syncthing": syncthing_app(),
    "nextcloud": nextcloud_app(),
    "thunderbird": thunderbird_app(),
    "libreoffice-base": libreoffice_base(),
    "libreoffice-draw": libreoffice_draw(),
    "libreoffice-math": libreoffice_math(),
    "burpsuite": burpsuite_app(),
    "ghidra": ghidra_app(),
    "claude": claude_app(),
    "chatgpt": chatgpt_app(),
    "gemini": gemini_app(),
    "ollama": ollama_app(),
}

APP_LINKS = {
    # COSMIC Desktop native apps
    "com.system76.CosmicFiles": "system-file-manager",
    "com.system76.CosmicTerm": "utilities-terminal",
    "com.system76.CosmicEdit": "accessories-text-editor",
    "com.system76.CosmicSettings": "preferences-system",
    "com.system76.CosmicStore": "plasmadiscover",
    "com.system76.CosmicPlayer": "multimedia-video-player",
    "com.system76.CosmicScreenshot": "spectacle",
    "com.system76.CosmicLauncher": "start-here-kde-plasma",
    "preferences-system-windows": "com.system76.CosmicWorkspaces",
    # Dedicated app aliases
    "org.mozilla.firefox": "firefox",
    "com.spotify.Client": "spotify",
    "com.discordapp.Discord": "discord",
    "com.slack.Slack": "slack",
    "telegram-desktop": "telegram",
    "org.telegram.desktop": "telegram",
    "org.signal.Signal": "signal-desktop",
    "com.valvesoftware.Steam": "steam",
    "org.videolan.VLC": "vlc",
    "org.gimp.GIMP": "gimp",
    "org.kde.krita": "krita",
    "org.audacityteam.Audacity": "audacity",
    "nvim": "neovim",
    "com.mitchellh.ghostty": "ghostty",
    "com.bitwarden.desktop": "bitwarden",
    "me.kozec.syncthingtk": "syncthing",
    "com.nextcloud.desktopclient.nextcloud": "nextcloud",
    "org.mozilla.Thunderbird": "thunderbird",
    # Containers / Dev / Notes / VPN / Security
    "podman": "docker",
    "podman-desktop": "docker",
    "io.podman_desktop.PodmanDesktop": "docker",
    "gitg": "git",
    "gitkraken": "git",
    "lazygit": "git",
    "org.blender.Blender": "blender",
    "freecad": "blender",
    "md.obsidian.Obsidian": "obsidian",
    "logseq": "obsidian",
    "joplin": "obsidian",
    "notes": "obsidian",
    "network-vpn": "tailscale",
    "wireguard": "tailscale",
    "protonvpn": "tailscale",
    "org.wireshark.Wireshark": "wireshark",
    "nmap": "wireshark",
    "zenmap": "wireshark",
}


def write_set(out_dir, icons, links):
    os.makedirs(out_dir, exist_ok=True)
    for name, body in icons.items():
        p = os.path.join(out_dir, name + ".svg")
        if os.path.islink(p):
            os.unlink(p)
        with open(p, "w", encoding="utf-8") as fh:
            fh.write(doc(body))
    for alias, target in links.items():
        p = os.path.join(out_dir, alias + ".svg")
        if os.path.lexists(p):
            os.remove(p)
        os.symlink(target + ".svg", p)


if __name__ == "__main__":
    base = sys.argv[1] if len(sys.argv) > 1 else "."
    write_set(os.path.join(base, "places"), PLACES, PLACE_LINKS)
    write_set(os.path.join(base, "apps"), APPS, APP_LINKS)
    print(f"Generated {len(PLACES)} places (+{len(PLACE_LINKS)} links) and {len(APPS)} apps (+{len(APP_LINKS)} links)")
