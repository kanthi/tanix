"""Tanix Kiwi icon theme generator (tanix-icon-theme-kiwi).

Inspired by Kiwi-Project/Kiwi-Default-Icons (Bubble-dark & Kiwi Liquid Gel):
  - Apps: Glossy macOS/Kiwi bubble squircles (128x128 viewBox, smooth rx=30
    superellipse-feel), deep vibrant bubble gradients with a luminous curved
    liquid-glass dome reflection, colored inner specular rim, bottom ambient
    color bounce, and crisp luminous glyphs.
  - Places: Iconic Kiwi / macOS aqua-blue translucent folders with crisp
    frosted glass front flaps, specular top edge, and etched glass emblems,
    plus sleek anodized aluminum drives and translucent mesh trash bin.
  - Status: Clean macOS/Kiwi menu-bar glyphs via gen_status_all (mode="kiwi").

Pure Qt SVG Tiny: gradients, paths, basic shapes, transforms, opacity only.
No <filter>, <mask>, <clipPath>, or <pattern>.
"""
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from glyphs_48 import APPS_48
from gen_minimal_and_3d import FOLDER_EMBLEMS


def _hex_to_rgb(h):
    h = h.lstrip("#")
    return tuple(int(h[i : i + 2], 16) for i in (0, 2, 4))


def _rgb_to_hex(rgb):
    return "#" + "".join(f"{max(0, min(255, round(c))):02x}" for c in rgb)


def _mix(a, b, t):
    ca, cb = _hex_to_rgb(a), _hex_to_rgb(b)
    return _rgb_to_hex(tuple(x + (y - x) * t for x, y in zip(ca, cb)))


def _luminance(hex_color):
    r, g, b = _hex_to_rgb(hex_color)
    return 0.299 * r + 0.587 * g + 0.114 * b


def _recolor_silhouette(markup, color):
    out = markup.replace("FG", color)
    out = re.sub(r'(fill|stroke)="#[0-9a-fA-F]{3,6}"', rf'\1="{color}"', out)
    return out


# Kiwi-style vibrant macOS/Bubble-dark palette overrides for flagship apps
KIWI_PALETTE = {
    "system-file-manager": ("#38bdf8", "#0284c7", "#0369a1"),
    "utilities-terminal": ("#2c2f36", "#181a1f", "#0d0f12"),
    "internet-web-browser": ("#38bdf8", "#2563eb", "#1d4ed8"),
    "firefox": ("#fb923c", "#ea580c", "#9a3412"),
    "chromium": ("#60a5fa", "#2563eb", "#1e40af"),
    "vscode": ("#38bdf8", "#007acc", "#075985"),
    "docker": ("#38bdf8", "#0ea5e9", "#0369a1"),
    "kubernetes": ("#60a5fa", "#326ce5", "#1e3a8a"),
    "spotify": ("#4ade80", "#1db954", "#15803d"),
    "discord": ("#818cf8", "#5865f2", "#3730a3"),
    "obsidian": ("#a78bfa", "#7c3aed", "#4c1d95"),
    "preferences-system": ("#94a3b8", "#475569", "#1e293b"),
    "plasmadiscover": ("#38bdf8", "#007aff", "#1d4ed8"),
    "start-here-kde-plasma": ("#34d399", "#059669", "#065f46"),
}


def render_kiwi_app(name, base_color, glyph_48_markup):
    """Render a 128x128 Kiwi Bubble / Liquid Gel squircle app icon."""
    if name in KIWI_PALETTE:
        c_top, c_mid, c_bot = KIWI_PALETTE[name]
    else:
        lum = _luminance(base_color)
        if lum < 68:
            # Bubble-dark obsidian tile with subtle colored aura
            c_top = _mix(base_color, "#ffffff", 0.22)
            c_mid = _mix(base_color, "#0b0d14", 0.18)
            c_bot = _mix(base_color, "#05060a", 0.52)
        else:
            # Vibrant Kiwi Liquid Gel bubble gradient
            c_top = _mix(base_color, "#ffffff", 0.26)
            c_mid = base_color
            c_bot = _mix(base_color, "#090d1a", 0.34)

    rim_hi = _mix(c_top, "#ffffff", 0.72)
    rim_lo = _mix(c_mid, "#ffffff", 0.35)
    glow_bot = _mix(c_top, "#ffffff", 0.45)

    # Scale 48x48 glyph cleanly into 128x128 center (64, 62) with factor 2.28
    sc = 2.28
    tx = 64.0 - 24.0 * sc
    ty = 62.0 - 24.0 * sc

    sh_body = _recolor_silhouette(glyph_48_markup, "#060913")
    fg_body = glyph_48_markup.replace("FG", "url(#pglyph)")

    # Special kiwi-accented triad emblem for start-here-kde-plasma
    extra = ""
    if name == "start-here-kde-plasma":
        fg_body = (
            '<path d="M24 13c-1.8 0-3.2 1.2-3.8 2.8-3.8 1.4-6.2 5.2-6.2 9.5 0 5.5 4.2 10.2 10 10.2s10-4.7 10-10.2c0-4.3-2.4-8.1-6.2-9.5-.6-1.6-2-2.8-3.8-2.8z" fill="url(#pglyph)"/>'
            '<path d="M24 13c1-2.5 3-3.5 5-3.5-.4 2.2-2.2 3.8-5 3.5z" fill="#a7f3d0"/>'
            '<polygon points="24,20.5 28.5,28.2 19.5,28.2" fill="none" stroke="#059669" stroke-width="1.9" stroke-linejoin="round"/>'
        )
        sh_body = _recolor_silhouette(fg_body, "#060913")

    return (
        '<svg xmlns="http://www.w3.org/2000/svg" width="48" height="48" viewBox="0 0 128 128">'
        '<defs>'
        f'<linearGradient id="pbg" x1="0" y1="10" x2="0" y2="118" gradientUnits="userSpaceOnUse">'
        f'<stop offset="0" stop-color="{c_top}"/><stop offset=".48" stop-color="{c_mid}"/><stop offset="1" stop-color="{c_bot}"/>'
        '</linearGradient>'
        '<radialGradient id="pdome" cx="44" cy="24" r="76" gradientUnits="userSpaceOnUse">'
        '<stop offset="0" stop-color="#ffffff" stop-opacity=".46"/>'
        '<stop offset=".45" stop-color="#ffffff" stop-opacity=".12"/>'
        '<stop offset="1" stop-color="#ffffff" stop-opacity="0"/>'
        '</radialGradient>'
        f'<radialGradient id="pbounce" cx="64" cy="116" r="52" gradientUnits="userSpaceOnUse">'
        f'<stop offset="0" stop-color="{glow_bot}" stop-opacity=".36"/>'
        '<stop offset="1" stop-color="#ffffff" stop-opacity="0"/>'
        '</radialGradient>'
        f'<linearGradient id="prim" x1="0" y1="10" x2="0" y2="118" gradientUnits="userSpaceOnUse">'
        f'<stop offset="0" stop-color="{rim_hi}" stop-opacity=".88"/>'
        '<stop offset=".28" stop-color="#ffffff" stop-opacity=".20"/>'
        '<stop offset=".75" stop-color="#000000" stop-opacity=".08"/>'
        f'<stop offset="1" stop-color="{rim_lo}" stop-opacity=".42"/>'
        '</linearGradient>'
        '<linearGradient id="pgel" x1="0" y1="10" x2="0" y2="64" gradientUnits="userSpaceOnUse">'
        '<stop offset="0" stop-color="#ffffff" stop-opacity=".44"/>'
        '<stop offset=".7" stop-color="#ffffff" stop-opacity=".08"/>'
        '<stop offset="1" stop-color="#ffffff" stop-opacity="0"/>'
        '</linearGradient>'
        '<linearGradient id="pglyph" x1="0" y1="12" x2="0" y2="36" gradientUnits="userSpaceOnUse">'
        '<stop offset="0" stop-color="#ffffff"/><stop offset=".65" stop-color="#f2f6fc"/><stop offset="1" stop-color="#d5e1f0"/>'
        '</linearGradient>'
        '</defs>'
        # Soft multi-layered floating bubble drop shadow
        '<rect x="10" y="16" width="108" height="106" rx="28" fill="#000000" opacity=".10"/>'
        '<rect x="11" y="14" width="106" height="106" rx="26" fill="#000000" opacity=".16"/>'
        '<rect x="12" y="13" width="104" height="105" rx="25" fill="#000000" opacity=".18"/>'
        # Main Kiwi / macOS superellipse-proportioned bubble squircle (22.5% radius)
        '<rect x="10" y="10" width="108" height="108" rx="25" fill="url(#pbg)"/>'
        '<rect x="10" y="10" width="108" height="108" rx="25" fill="url(#pdome)"/>'
        '<rect x="10" y="10" width="108" height="108" rx="25" fill="url(#pbounce)"/>'
        # Curved Liquid Gel upper dome reflection (kept behind glyph for razor-sharp contrast)
        '<path d="M11 35A24 24 0 0 1 35 11h58a24 24 0 0 1 24 24v7c-16 8-35 11-53 11s-37-3-53-11z" fill="url(#pgel)"/>'
        # Crisp inner glass rim + subtle dark hairline outer edge (pops on both light & dark docks)
        '<rect x="11.5" y="11.5" width="105" height="105" rx="23.5" fill="none" stroke="url(#prim)" stroke-width="2"/>'
        '<rect x="10" y="10" width="108" height="108" rx="25" fill="none" stroke="#000000" stroke-opacity=".18" stroke-width="1"/>'
        # Glyph soft shadow + razor-sharp foreground
        f'<g transform="translate({tx:.1f} {ty+3:.1f}) scale({sc:.3f})" opacity=".32">{sh_body}</g>'
        f'<g transform="translate({tx:.1f} {ty:.1f}) scale({sc:.3f})">{fg_body}</g>'
        f'{extra}'
        '</svg>\n'
    )


def render_kiwi_place(name):
    """Render a 128x128 Kiwi / macOS Aqua Liquid Gel place icon."""
    if name in FOLDER_EMBLEMS:
        em = FOLDER_EMBLEMS[name]
        # Scale 48x48 folder emblem (centered around 24,28) into 128x128 folder front (64,74)
        sc = 2.45
        tx = 64.0 - 24.0 * sc
        ty = 75.0 - 28.0 * sc
        em_hi = em.replace("EM", "#ffffff")
        em_dk = em.replace("EM", "#075985")
        return (
            '<svg xmlns="http://www.w3.org/2000/svg" width="48" height="48" viewBox="0 0 128 128">'
            '<defs>'
            '<linearGradient id="pfb" x1="0" y1="20" x2="0" y2="108" gradientUnits="userSpaceOnUse">'
            '<stop offset="0" stop-color="#38bdf8"/><stop offset="1" stop-color="#0284c7"/>'
            '</linearGradient>'
            '<linearGradient id="pff" x1="0" y1="36" x2="0" y2="112" gradientUnits="userSpaceOnUse">'
            '<stop offset="0" stop-color="#93e2ff"/><stop offset=".35" stop-color="#5cc8fa"/><stop offset="1" stop-color="#1d8fe1"/>'
            '</linearGradient>'
            '<linearGradient id="pfg" x1="0" y1="36" x2="0" y2="72" gradientUnits="userSpaceOnUse">'
            '<stop offset="0" stop-color="#ffffff" stop-opacity=".55"/><stop offset="1" stop-color="#ffffff" stop-opacity="0"/>'
            '</linearGradient>'
            '</defs>'
            '<ellipse cx="64" cy="112" rx="46" ry="7" fill="#000000" opacity=".18"/>'
            '<ellipse cx="64" cy="112" rx="34" ry="4.5" fill="#000000" opacity=".24"/>'
            # Back folder plate with macOS/Kiwi curved tab
            '<path d="M16 32a12 12 0 0 1 12-12h21c5 0 8 2 11 6l4 5h36a12 12 0 0 1 12 12v54a12 12 0 0 1-12 12H28a12 12 0 0 1-12-12z" fill="url(#pfb)"/>'
            # Soft frosted paper sheet peeking out
            '<rect x="22" y="34" width="84" height="14" rx="5" fill="#ffffff" opacity=".82"/>'
            # Front translucent aqua flap
            '<path d="M12 48a12 12 0 0 1 12-12h80a12 12 0 0 1 12 12l-3 50a12 12 0 0 1-12 12H27a12 12 0 0 1-12-12z" fill="url(#pff)"/>'
            '<path d="M13 48a11 11 0 0 1 11-11h80a11 11 0 0 1 11 11v12c-16 6-34 8-51 8s-35-2-51-8z" fill="url(#pfg)"/>'
            '<path d="M24 37.5h80" stroke="#ffffff" stroke-opacity=".85" stroke-width="2.2" stroke-linecap="round"/>'
            '<path d="M26 106h76" stroke="#075985" stroke-opacity=".28" stroke-width="2" stroke-linecap="round"/>'
            f'<g transform="translate({tx:.1f} {ty+2:.1f}) scale({sc:.3f})" opacity=".48">{em_hi}</g>'
            f'<g transform="translate({tx:.1f} {ty:.1f}) scale({sc:.3f})" opacity=".55">{em_dk}</g>'
            '</svg>\n'
        )

    if name == "drive-harddisk":
        return (
            '<svg xmlns="http://www.w3.org/2000/svg" width="48" height="48" viewBox="0 0 128 128">'
            '<defs>'
            '<linearGradient id="pdt" x1="0" y1="22" x2="0" y2="86" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="#f8fafc"/><stop offset=".6" stop-color="#dbe2ea"/><stop offset="1" stop-color="#b6c2cf"/></linearGradient>'
            '<linearGradient id="pdf" x1="0" y1="82" x2="0" y2="108" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="#64748b"/><stop offset="1" stop-color="#273142"/></linearGradient>'
            '</defs>'
            '<ellipse cx="64" cy="112" rx="46" ry="7" fill="#000" opacity=".22"/>'
            '<path d="M26 24h76a10 10 0 0 1 10 9l5 52a10 10 0 0 1-10 11H21a10 10 0 0 1-10-11l5-52a10 10 0 0 1 10-9z" fill="url(#pdt)" stroke="#ffffff" stroke-width="1.6"/>'
            '<rect x="13" y="82" width="102" height="24" rx="9" fill="url(#pdf)"/>'
            '<rect x="28" y="91" width="34" height="6" rx="3" fill="#0f172a"/>'
            '<circle cx="96" cy="94" r="4.5" fill="#4ade80"/>'
            '<circle cx="96" cy="94" r="8" fill="#4ade80" opacity=".24"/>'
            '</svg>\n'
        )

    if name == "drive-removable-media-usb":
        return (
            '<svg xmlns="http://www.w3.org/2000/svg" width="48" height="48" viewBox="0 0 128 128">'
            '<defs>'
            '<linearGradient id="pum" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#f8fafc"/><stop offset=".5" stop-color="#cbd5e1"/><stop offset="1" stop-color="#94a3b8"/></linearGradient>'
            '<linearGradient id="pub" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#60c5ff"/><stop offset=".5" stop-color="#0284c7"/><stop offset="1" stop-color="#075985"/></linearGradient>'
            '</defs>'
            '<ellipse cx="64" cy="114" rx="28" ry="5.5" fill="#000" opacity=".22"/>'
            '<rect x="46" y="16" width="36" height="28" rx="4" fill="url(#pum)" stroke="#94a3b8" stroke-width="1.4"/>'
            '<rect x="53" y="23" width="7" height="7" rx="1.2" fill="#334155"/><rect x="68" y="23" width="7" height="7" rx="1.2" fill="#334155"/>'
            '<rect x="36" y="42" width="56" height="68" rx="14" fill="url(#pub)" stroke="#ffffff" stroke-opacity=".45" stroke-width="1.8"/>'
            '<path d="M44 50v52" stroke="#ffffff" stroke-opacity=".48" stroke-width="3.2" stroke-linecap="round"/>'
            '<circle cx="64" cy="92" r="5" fill="#ffffff" opacity=".8"/>'
            '</svg>\n'
        )

    if name == "drive-optical":
        return (
            '<svg xmlns="http://www.w3.org/2000/svg" width="48" height="48" viewBox="0 0 128 128">'
            '<defs><linearGradient id="pcd" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ffffff"/><stop offset=".5" stop-color="#d5dee8"/><stop offset="1" stop-color="#9aa7b8"/></linearGradient></defs>'
            '<ellipse cx="64" cy="112" rx="42" ry="6.5" fill="#000" opacity=".22"/>'
            '<circle cx="64" cy="62" r="46" fill="url(#pcd)" stroke="#ffffff" stroke-width="2"/>'
            '<path d="M64 16a46 46 0 0 1 33 14L64 62z" fill="#38bdf8" opacity=".45"/>'
            '<path d="M64 108a46 46 0 0 1-33-14l33-32z" fill="#a78bfa" opacity=".45"/>'
            '<circle cx="64" cy="62" r="16" fill="#94a3b8" stroke="#ffffff" stroke-width="2"/>'
            '<circle cx="64" cy="62" r="7.5" fill="#e2e8f0"/>'
            '</svg>\n'
        )

    # user-trash & user-trash-full (Kiwi sleek translucent frosted bin)
    full = name == "user-trash-full"
    papers = (
        '<path d="M40 32l7-14 14 5-3 11z" fill="#e2e8f0" stroke="#cbd5e1" stroke-width="1"/>'
        '<path d="M54 33l9-17 17 5-6 14z" fill="#ffffff" stroke="#cbd5e1" stroke-width="1"/>'
        '<path d="M70 34l9-13 11 6-6 9z" fill="#f1f5f9" stroke="#cbd5e1" stroke-width="1"/>'
    ) if full else ""
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" width="48" height="48" viewBox="0 0 128 128">'
        '<defs>'
        '<linearGradient id="ptb" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#f8fafc"/><stop offset=".35" stop-color="#e2e8f0"/><stop offset=".78" stop-color="#b4c0cf"/><stop offset="1" stop-color="#d8e1ec"/></linearGradient>'
        '<linearGradient id="pti" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#64748b"/><stop offset="1" stop-color="#94a3b8"/></linearGradient>'
        '</defs>'
        '<ellipse cx="64" cy="114" rx="36" ry="6.5" fill="#000" opacity=".22"/>'
        '<ellipse cx="64" cy="30" rx="35" ry="10" fill="#f1f5f9" stroke="#cbd5e1" stroke-width="1.4"/>'
        '<ellipse cx="64" cy="30.5" rx="30" ry="7.2" fill="url(#pti)"/>'
        f'{papers}'
        '<path d="M29 30c0 6 70 6 70 0l-8 76c-1 6-53 6-54 0z" fill="url(#ptb)" stroke="#94a3b8" stroke-width="1.3"/>'
        '<path d="M45 40l4 62M57 42l2 62M71 42l-2 62M83 40l-4 62" stroke="#64748b" stroke-opacity=".30" stroke-width="2.2" stroke-linecap="round"/>'
        '<path d="M35 39l6 63" stroke="#ffffff" stroke-opacity=".75" stroke-width="3.6" stroke-linecap="round"/>'
        '<path d="M31 30.5c4 6 62 6 66 0" fill="none" stroke="#ffffff" stroke-opacity=".9" stroke-width="2" stroke-linecap="round"/>'
        '</svg>\n'
    )


def build_kiwi_theme(out_dir, app_links, place_links):
    from catalog import ALL_PLACES, index_theme_text
    from gen_status_all import write_status_theme

    apps_dir = os.path.join(out_dir, "scalable", "apps")
    places_dir = os.path.join(out_dir, "scalable", "places")
    status_dir = os.path.join(out_dir, "scalable", "status")
    os.makedirs(apps_dir, exist_ok=True)
    os.makedirs(places_dir, exist_ok=True)
    os.makedirs(status_dir, exist_ok=True)

    with open(os.path.join(out_dir, "index.theme"), "w", encoding="utf-8") as fh:
        fh.write(
            index_theme_text(
                "Tanix Kiwi",
                "glossy bubble squircles, aqua folders, and Liquid Gel status icons; everything else falls back to Breeze",
                follows_color=True,
            )
        )

    for app_name, (col, markup) in APPS_48.items():
        p = os.path.join(apps_dir, app_name + ".svg")
        if os.path.islink(p):
            os.unlink(p)
        with open(p, "w", encoding="utf-8") as fh:
            fh.write(render_kiwi_app(app_name, col, markup))

    for alias, target in app_links.items():
        if alias in APPS_48 or target not in APPS_48:
            continue
        p = os.path.join(apps_dir, alias + ".svg")
        if os.path.lexists(p):
            os.unlink(p)
        os.symlink(target + ".svg", p)

    for pl in ALL_PLACES:
        p = os.path.join(places_dir, pl + ".svg")
        if os.path.islink(p):
            os.unlink(p)
        with open(p, "w", encoding="utf-8") as fh:
            fh.write(render_kiwi_place(pl))

    for alias, target in place_links.items():
        if alias in ALL_PLACES or target not in ALL_PLACES:
            continue
        p = os.path.join(places_dir, alias + ".svg")
        if os.path.lexists(p):
            os.unlink(p)
        os.symlink(target + ".svg", p)

    write_status_theme(status_dir, "kiwi")
