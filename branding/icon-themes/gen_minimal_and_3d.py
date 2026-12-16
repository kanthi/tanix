"""Generator for tanix-minimal (flat) and tanix-minimal-3d (glossy 3D bevel) themes.

Generates:
  - 145 canonical scalable/apps icons
  - 24 canonical scalable/places icons (folders, drives, trash, network)
  - All corresponding symlinks and index.theme

Pure Qt SVG Tiny: gradients, paths, basic shapes, transforms, opacity only.
"""
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from glyphs_48 import APPS_48


def _hex_to_rgb(h):
    h = h.lstrip("#")
    return tuple(int(h[i : i + 2], 16) for i in (0, 2, 4))


def _rgb_to_hex(rgb):
    return "#" + "".join(f"{max(0, min(255, round(c))):02x}" for c in rgb)


def _mix(hex_a, hex_b, t):
    a, b = _hex_to_rgb(hex_a), _hex_to_rgb(hex_b)
    return _rgb_to_hex(tuple(x + (y - x) * t for x, y in zip(a, b)))


def _recolor_flat_shadow(markup, color):
    """Turn all fill/stroke colors in a glyph into a single silhouette color for 3D shadow/highlight."""
    out = markup.replace("FG", color)
    out = re.sub(r'(fill|stroke)="#[0-9a-fA-F]{3,6}"', rf'\1="{color}"', out)
    return out


def render_minimal_app(base_color, glyph_markup):
    body = glyph_markup.replace("FG", "#fcfcfc")
    top_tint = _mix(base_color, "#ffffff", 0.08)
    bot_tint = _mix(base_color, "#000000", 0.06)
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" width="48" height="48" viewBox="0 0 48 48">'
        '<defs>'
        f'<linearGradient id="bg" x1="0" y1="4" x2="0" y2="44" gradientUnits="userSpaceOnUse">'
        f'<stop offset="0" stop-color="{top_tint}"/><stop offset="1" stop-color="{bot_tint}"/></linearGradient>'
        '<linearGradient id="hl" x1="0" y1="4" x2="0" y2="44" gradientUnits="userSpaceOnUse">'
        '<stop offset="0" stop-color="#fff" stop-opacity=".18"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>'
        '</defs>'
        '<rect x="4" y="5" width="40" height="40" rx="10" fill="#000" opacity=".22"/>'
        '<rect x="4" y="4" width="40" height="40" rx="10" fill="url(#bg)"/>'
        '<rect x="4" y="4" width="40" height="40" rx="10" fill="url(#hl)"/>'
        f'{body}'
        '</svg>\n'
    )


def render_3d_app(base_color, glyph_markup):
    c_top = _mix(base_color, "#ffffff", 0.28)
    c_bot = _mix(base_color, "#000000", 0.22)
    c_ledge = _mix(base_color, "#000000", 0.44)
    sh_body = _recolor_flat_shadow(glyph_markup, "#000")
    hl_body = _recolor_flat_shadow(glyph_markup, "#fff")
    fg_body = glyph_markup.replace("FG", "url(#gl)")
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" width="48" height="48" viewBox="0 0 48 48">'
        '<defs>'
        f'<linearGradient id="face" x1="0" y1="4" x2="0" y2="44" gradientUnits="userSpaceOnUse">'
        f'<stop offset="0" stop-color="{c_top}"/><stop offset=".5" stop-color="{base_color}"/><stop offset="1" stop-color="{c_bot}"/></linearGradient>'
        '<radialGradient id="spot" cx="14" cy="10" r="30" gradientUnits="userSpaceOnUse">'
        '<stop offset="0" stop-color="#fff" stop-opacity=".30"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient>'
        '<linearGradient id="rim" x1="0" y1="4" x2="0" y2="44" gradientUnits="userSpaceOnUse">'
        '<stop offset="0" stop-color="#fff" stop-opacity=".75"/><stop offset=".25" stop-color="#fff" stop-opacity=".08"/>'
        '<stop offset=".75" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".35"/></linearGradient>'
        '<linearGradient id="gloss" x1="0" y1="4" x2="0" y2="24" gradientUnits="userSpaceOnUse">'
        '<stop offset="0" stop-color="#fff" stop-opacity=".42"/><stop offset="1" stop-color="#fff" stop-opacity=".04"/></linearGradient>'
        '<linearGradient id="gl" x1="0" y1="12" x2="0" y2="36" gradientUnits="userSpaceOnUse">'
        '<stop offset="0" stop-color="#ffffff"/><stop offset=".55" stop-color="#eef1f4"/><stop offset="1" stop-color="#c9d0d7"/></linearGradient>'
        '</defs>'
        '<rect x="3" y="6.5" width="42" height="40.5" rx="12" fill="#000" opacity=".08"/>'
        '<rect x="3.5" y="6" width="41" height="39.5" rx="11" fill="#000" opacity=".12"/>'
        '<rect x="4" y="5.5" width="40" height="39" rx="10" fill="#000" opacity=".18"/>'
        f'<rect x="4" y="5.5" width="40" height="40" rx="10" fill="{c_ledge}"/>'
        '<rect x="4" y="4" width="40" height="40" rx="10" fill="url(#face)"/>'
        '<rect x="4" y="4" width="40" height="40" rx="10" fill="url(#spot)"/>'
        '<rect x="4.75" y="4.75" width="38.5" height="38.5" rx="9.25" fill="none" stroke="url(#rim)" stroke-width="1.5"/>'
        f'<g transform="translate(0 1.4)" opacity=".38">{sh_body}</g>'
        f'<g transform="translate(0 -.5)" opacity=".35">{hl_body}</g>'
        f'{fg_body}'
        '<path d="M4.6 14A10 10 0 0 1 14 4h20a10 10 0 0 1 9.4 10v4.5C37 22 31 23 24 23s-13-1-19.4-4.5z" fill="url(#gloss)"/>'
        '</svg>\n'
    )


# ------------------------------------------------------------------ 24 Places (Flat & 3D)
FOLDER_EMBLEMS = {
    "folder": "",
    "user-home": '<path d="M24 22.5l-6.5 5.2h1.8v6h3.2v-3.5h3v3.5h3.2v-6h1.8z" fill="EM"/>',
    "user-desktop": '<rect x="17.5" y="23" width="13" height="8.5" rx="1.2" fill="none" stroke="EM" stroke-width="1.8"/><path d="M21 34h6M24 31.5V34" stroke="EM" stroke-width="1.8" stroke-linecap="round"/>',
    "folder-documents": '<path d="M19.5 22.5h6l3 3v8.5h-9z" fill="none" stroke="EM" stroke-width="1.7" stroke-linejoin="round"/><path d="M21.5 27.5h5M21.5 30.5h3.5" stroke="EM" stroke-width="1.5" stroke-linecap="round"/>',
    "folder-downloads": '<path d="M24 22.5v8.5M20 27.5l4 4 4-4M18.5 34h11" fill="none" stroke="EM" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"/>',
    "folder-music": '<path d="M21.5 31.5v-7.5l7-1.6v7.4" fill="none" stroke="EM" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/><circle cx="20" cy="32" r="2" fill="EM"/><circle cx="27" cy="30.2" r="2" fill="EM"/>',
    "folder-pictures": '<rect x="17.5" y="23" width="13" height="10" rx="1.4" fill="none" stroke="EM" stroke-width="1.7"/><circle cx="21.2" cy="26.2" r="1.2" fill="EM"/><path d="M18.5 32l3.8-4 2.8 2.6 2-2.2 2.4 3.6z" fill="EM"/>',
    "folder-videos": '<rect x="17.5" y="23" width="13" height="10" rx="1.4" fill="none" stroke="EM" stroke-width="1.7"/><polygon points="22.5,25.6 27.2,28 22.5,30.4" fill="EM"/>',
    "folder-development": '<path d="M20.5 25l-3 3 3 3M27.5 25l3 3-3 3M25 24l-2 8" fill="none" stroke="EM" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>',
    "folder-publicshare": '<circle cx="24" cy="25.5" r="2.4" fill="EM"/><path d="M19 33c0-3 10-3 10 0" fill="none" stroke="EM" stroke-width="1.9" stroke-linecap="round"/>',
    "folder-templates": '<path d="M18.5 33L29.5 23v10z" fill="none" stroke="EM" stroke-width="1.8" stroke-linejoin="round"/>',
    "folder-cloud": '<path d="M19 32h9.5a2.8 2.8 0 0 0 .3-5.5 4 4 0 0 0-7.5-.9A3.1 3.1 0 0 0 19 32z" fill="none" stroke="EM" stroke-width="1.8" stroke-linejoin="round"/>',
    "folder-favorites": '<polygon points="24,22 25.8,25.8 30,26.3 26.9,29.1 27.7,33.2 24,31.2 20.3,33.2 21.1,29.1 18,26.3 22.2,25.8" fill="EM"/>',
    "folder-recent": '<circle cx="24" cy="28" r="5.2" fill="none" stroke="EM" stroke-width="1.7"/><path d="M24 25v3l2.2 1.5" fill="none" stroke="EM" stroke-width="1.7" stroke-linecap="round"/>',
    "folder-games": '<path d="M20 25h8a2.5 2.5 0 0 1 2.4 2l.6 3.5a1.5 1.5 0 0 1-2.5 1.3L27 30.5h-6l-1.5 1.3a1.5 1.5 0 0 1-2.5-1.3l.6-3.5A2.5 2.5 0 0 1 20 25z" fill="none" stroke="EM" stroke-width="1.7"/><circle cx="27" cy="27.8" r="1" fill="EM"/>',
    "folder-locked": '<path d="M21.5 26.5v-1.8a2.5 2.5 0 0 1 5 0v1.8" fill="none" stroke="EM" stroke-width="1.7"/><rect x="19.5" y="26.5" width="9" height="6.5" rx="1.4" fill="EM"/>',
    "folder-root": '<path d="M26.5 23.2l-5 9.6" stroke="EM" stroke-width="2.2" stroke-linecap="round"/>',
    "folder-remote": '<circle cx="24" cy="28" r="5.2" fill="none" stroke="EM" stroke-width="1.6"/><path d="M18.8 28h10.4M24 22.8c-1.8 2-1.8 8.4 0 10.4 1.8-2 1.8-8.4 0-10.4z" fill="none" stroke="EM" stroke-width="1.4"/>',
    "network-server": '<rect x="18" y="23.5" width="12" height="4" rx="1" fill="EM"/><rect x="18" y="29" width="12" height="4" rx="1" fill="EM"/>',
}


def render_place(name, is_3d=False):
    if name in FOLDER_EMBLEMS:
        em = FOLDER_EMBLEMS[name]
        if not is_3d:
            emb = em.replace("EM", "#0f4b8c")
            return (
                '<svg xmlns="http://www.w3.org/2000/svg" width="48" height="48" viewBox="0 0 48 48">'
                '<rect x="5" y="13" width="38" height="28" rx="4.5" fill="#000" opacity=".18"/>'
                '<path d="M6 14a4 4 0 0 1 4-4h8.5l3.5 3.5H38a4 4 0 0 1 4 4V36a4 4 0 0 1-4 4H10a4 4 0 0 1-4-4z" fill="#2378d6"/>'
                '<rect x="9" y="15.5" width="30" height="5" rx="1.5" fill="#eaf4ff" opacity=".9"/>'
                '<path d="M5 19.5a3.5 3.5 0 0 1 3.5-3.5h31a3.5 3.5 0 0 1 3.5 3.5l-1 17a4 4 0 0 1-4 3.5H10a4 4 0 0 1-4-3.5z" fill="#3daee9"/>'
                f'<g opacity=".72">{emb}</g>'
                '</svg>\n'
            )
        # 3D sculpted glossy folder
        emb_hi = em.replace("EM", "#ffffff")
        emb_dk = em.replace("EM", "#0b3b75")
        return (
            '<svg xmlns="http://www.w3.org/2000/svg" width="48" height="48" viewBox="0 0 48 48">'
            '<defs>'
            '<linearGradient id="fb" x1="0" y1="10" x2="0" y2="40" gradientUnits="userSpaceOnUse">'
            '<stop offset="0" stop-color="#3b8eed"/><stop offset="1" stop-color="#1a5cb8"/></linearGradient>'
            '<linearGradient id="ff" x1="0" y1="16" x2="0" y2="40" gradientUnits="userSpaceOnUse">'
            '<stop offset="0" stop-color="#78cbff"/><stop offset=".45" stop-color="#2ea3f2"/><stop offset="1" stop-color="#176bc4"/></linearGradient>'
            '<linearGradient id="fg" x1="0" y1="16" x2="0" y2="27" gradientUnits="userSpaceOnUse">'
            '<stop offset="0" stop-color="#fff" stop-opacity=".42"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>'
            '</defs>'
            '<rect x="5" y="16" width="38" height="26.5" rx="5.5" fill="#000" opacity=".12"/>'
            '<rect x="6" y="15" width="36" height="26.5" rx="4.5" fill="#000" opacity=".2"/>'
            '<path d="M6 14a4 4 0 0 1 4-4h8.5l3.5 3.5H38a4 4 0 0 1 4 4V36a4 4 0 0 1-4 4H10a4 4 0 0 1-4-4z" fill="url(#fb)"/>'
            '<rect x="9" y="15" width="30" height="5.5" rx="1.6" fill="#ffffff" opacity=".92"/>'
            '<path d="M5 19.5a3.5 3.5 0 0 1 3.5-3.5h31a3.5 3.5 0 0 1 3.5 3.5l-1 17.5a4 4 0 0 1-4 3.5H10a4 4 0 0 1-4-3.5z" fill="#0e4585"/>'
            '<path d="M5 19a3.5 3.5 0 0 1 3.5-3.5h31a3.5 3.5 0 0 1 3.5 3.5l-1 17a4 4 0 0 1-4 3.5H10a4 4 0 0 1-4-3.5z" fill="url(#ff)"/>'
            '<path d="M8.5 16.3h31" stroke="#fff" stroke-opacity=".75" stroke-width="1.2" stroke-linecap="round"/>'
            '<path d="M5.4 19.2a3.2 3.2 0 0 1 3.1-3.2h31a3.2 3.2 0 0 1 3.1 3.2v4.8c-6 2-12 2.5-18.6 2.5s-12.6-.5-18.6-2.5z" fill="url(#fg)"/>'
            f'<g transform="translate(0 .9)" opacity=".4">{emb_hi}</g>'
            f'<g opacity=".65">{emb_dk}</g>'
            '</svg>\n'
        )

    if name == "drive-harddisk":
        if not is_3d:
            return (
                '<svg xmlns="http://www.w3.org/2000/svg" width="48" height="48" viewBox="0 0 48 48">'
                '<rect x="7" y="11" width="34" height="30" rx="5" fill="#000" opacity=".2"/>'
                '<path d="M10 10h28a3 3 0 0 1 3 3l2 20a3 3 0 0 1-3 3H8a3 3 0 0 1-3-3l2-20a3 3 0 0 1 3-3z" fill="#cbd5e1"/>'
                '<rect x="6" y="31" width="36" height="9" rx="3" fill="#475569"/>'
                '<rect x="11" y="34.5" width="12" height="2.4" rx="1.2" fill="#1e293b"/>'
                '<circle cx="36" cy="35.5" r="2" fill="#4ade80"/>'
                '</svg>\n'
            )
        return (
            '<svg xmlns="http://www.w3.org/2000/svg" width="48" height="48" viewBox="0 0 48 48">'
            '<defs>'
            '<linearGradient id="dt" x1="0" y1="10" x2="0" y2="33" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="#f8fafc"/><stop offset="1" stop-color="#b8c4d4"/></linearGradient>'
            '<linearGradient id="df" x1="0" y1="31" x2="0" y2="40" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="#64748b"/><stop offset="1" stop-color="#273142"/></linearGradient>'
            '</defs>'
            '<rect x="6" y="33" width="36" height="9" rx="4" fill="#000" opacity=".25"/>'
            '<path d="M10 10h28a3 3 0 0 1 3 3l2 20a3 3 0 0 1-3 3H8a3 3 0 0 1-3-3l2-20a3 3 0 0 1 3-3z" fill="url(#dt)" stroke="#fff" stroke-opacity=".6" stroke-width="1"/>'
            '<rect x="6" y="31" width="36" height="9" rx="3" fill="url(#df)"/>'
            '<rect x="11" y="34.5" width="12" height="2.4" rx="1.2" fill="#111827"/>'
            '<circle cx="36" cy="35.5" r="2" fill="#4ade80"/>'
            '</svg>\n'
        )

    if name == "drive-removable-media-usb":
        if not is_3d:
            return (
                '<svg xmlns="http://www.w3.org/2000/svg" width="48" height="48" viewBox="0 0 48 48">'
                '<rect x="15" y="19" width="18" height="24" rx="4" fill="#000" opacity=".2"/>'
                '<rect x="18" y="7" width="12" height="11" rx="1.5" fill="#cbd5e1"/>'
                '<rect x="20.5" y="10" width="2.4" height="2.4" fill="#475569"/><rect x="25.1" y="10" width="2.4" height="2.4" fill="#475569"/>'
                '<rect x="15" y="17" width="18" height="24" rx="4" fill="#2563eb"/>'
                '<circle cx="24" cy="34" r="2" fill="#fff" opacity=".7"/>'
                '</svg>\n'
            )
        return (
            '<svg xmlns="http://www.w3.org/2000/svg" width="48" height="48" viewBox="0 0 48 48">'
            '<defs>'
            '<linearGradient id="um" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#f1f5f9"/><stop offset=".5" stop-color="#cbd5e1"/><stop offset="1" stop-color="#94a3b8"/></linearGradient>'
            '<linearGradient id="ub" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#60a5fa"/><stop offset=".5" stop-color="#2563eb"/><stop offset="1" stop-color="#1e40af"/></linearGradient>'
            '</defs>'
            '<rect x="15" y="19" width="18" height="24" rx="4.5" fill="#000" opacity=".24"/>'
            '<rect x="18" y="7" width="12" height="11" rx="1.5" fill="url(#um)"/>'
            '<rect x="20.5" y="10" width="2.4" height="2.4" fill="#334155"/><rect x="25.1" y="10" width="2.4" height="2.4" fill="#334155"/>'
            '<rect x="15" y="17" width="18" height="24" rx="4" fill="url(#ub)" stroke="#fff" stroke-opacity=".35" stroke-width="1"/>'
            '<path d="M18 20v18" stroke="#fff" stroke-opacity=".45" stroke-width="1.6" stroke-linecap="round"/>'
            '<circle cx="24" cy="34" r="2" fill="#fff" opacity=".75"/>'
            '</svg>\n'
        )

    if name == "drive-optical":
        if not is_3d:
            return (
                '<svg xmlns="http://www.w3.org/2000/svg" width="48" height="48" viewBox="0 0 48 48">'
                '<circle cx="24" cy="25" r="17" fill="#000" opacity=".2"/>'
                '<circle cx="24" cy="24" r="17" fill="#cbd5e1"/>'
                '<path d="M24 7a17 17 0 0 1 12 5L24 24z" fill="#93c5fd" opacity=".6"/>'
                '<path d="M24 41a17 17 0 0 1-12-5l12-12z" fill="#c4b5fd" opacity=".6"/>'
                '<circle cx="24" cy="24" r="6" fill="#94a3b8"/><circle cx="24" cy="24" r="3" fill="#eff6ff"/>'
                '</svg>\n'
            )
        return (
            '<svg xmlns="http://www.w3.org/2000/svg" width="48" height="48" viewBox="0 0 48 48">'
            '<defs><linearGradient id="cd" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#f8fafc"/><stop offset=".5" stop-color="#cbd5e1"/><stop offset="1" stop-color="#94a3b8"/></linearGradient></defs>'
            '<circle cx="24" cy="25.5" r="17.5" fill="#000" opacity=".24"/>'
            '<circle cx="24" cy="24" r="17" fill="url(#cd)" stroke="#fff" stroke-width="1.2"/>'
            '<path d="M24 7a17 17 0 0 1 12 5L24 24z" fill="#60a5fa" opacity=".45"/>'
            '<path d="M24 41a17 17 0 0 1-12-5l12-12z" fill="#a78bfa" opacity=".45"/>'
            '<circle cx="24" cy="24" r="6.5" fill="#94a3b8" stroke="#fff" stroke-width="1"/>'
            '<circle cx="24" cy="24" r="3" fill="#e2e8f0"/>'
            '</svg>\n'
        )

    # user-trash & user-trash-full
    full = name == "user-trash-full"
    papers = (
        '<path d="M15 13l3-5 5 2-1 4z" fill="#f8fafc"/>'
        '<path d="M21 13l4-6 6 2-2 5z" fill="#ffffff"/>'
        '<path d="M27 13l3-4 4 2-2 3z" fill="#e2e8f0"/>'
    ) if full else ""
    if not is_3d:
        return (
            '<svg xmlns="http://www.w3.org/2000/svg" width="48" height="48" viewBox="0 0 48 48">'
            '<ellipse cx="24" cy="41.5" rx="12" ry="2.5" fill="#000" opacity=".2"/>'
            '<ellipse cx="24" cy="13" rx="13" ry="3.6" fill="#94a3b8"/>'
            f'{papers}'
            '<path d="M11 13c0 2.2 26 2.2 26 0l-3 26.5c-.3 2-19.7 2-20 0z" fill="#cbd5e1"/>'
            '<path d="M17.5 18l1 18M24 18.5v18M30.5 18l-1 18" stroke="#94a3b8" stroke-width="1.8" stroke-linecap="round"/>'
            '</svg>\n'
        )
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" width="48" height="48" viewBox="0 0 48 48">'
        '<defs>'
        '<linearGradient id="tb" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#f8fafc"/><stop offset=".4" stop-color="#dbe2ec"/><stop offset=".8" stop-color="#a8b3c2"/><stop offset="1" stop-color="#cfd7e3"/></linearGradient>'
        '<linearGradient id="ti" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#475569"/><stop offset="1" stop-color="#94a3b8"/></linearGradient>'
        '</defs>'
        '<ellipse cx="24" cy="42" rx="13" ry="2.8" fill="#000" opacity=".25"/>'
        '<ellipse cx="24" cy="12.5" rx="13" ry="3.8" fill="#e2e8f0" stroke="#94a3b8" stroke-width=".8"/>'
        '<ellipse cx="24" cy="12.8" rx="11.2" ry="2.6" fill="url(#ti)"/>'
        f'{papers}'
        '<path d="M11 12.5c0 2.4 26 2.4 26 0l-3 27c-.3 2.2-19.7 2.2-20 0z" fill="url(#tb)" stroke="#94a3b8" stroke-width=".8"/>'
        '<path d="M17.5 18l1 18M24 18.5v18M30.5 18l-1 18" stroke="#64748b" stroke-opacity=".38" stroke-width="1.6" stroke-linecap="round"/>'
        '<path d="M14 16.5l2 21" stroke="#fff" stroke-opacity=".65" stroke-width="1.8" stroke-linecap="round"/>'
        '</svg>\n'
    )


def build_minimal_and_3d(out_minimal, out_3d, app_links, place_links):
    from catalog import ALL_PLACES, index_theme_text
    from gen_status_all import write_status_theme

    for out_dir, is_3d, name, comment, st_mode in (
        (out_minimal, False, "Tanix Minimal", "Minimal flat app, place, and status icons; everything else falls back to Breeze", "minimal"),
        (out_3d, True, "Tanix Minimal 3D", "Skeuomorphic 3D beveled app, place, and status icons; everything else falls back to Breeze", "minimal3d"),
    ):
        apps_dir = os.path.join(out_dir, "scalable", "apps")
        places_dir = os.path.join(out_dir, "scalable", "places")
        status_dir = os.path.join(out_dir, "scalable", "status")
        os.makedirs(apps_dir, exist_ok=True)
        os.makedirs(places_dir, exist_ok=True)
        os.makedirs(status_dir, exist_ok=True)

        with open(os.path.join(out_dir, "index.theme"), "w", encoding="utf-8") as fh:
            fh.write(index_theme_text(name, comment, follows_color=True))

        # Write canonical apps
        for app_name, (col, markup) in APPS_48.items():
            p = os.path.join(apps_dir, app_name + ".svg")
            if os.path.islink(p):
                os.unlink(p)
            svg = render_3d_app(col, markup) if is_3d else render_minimal_app(col, markup)
            with open(p, "w", encoding="utf-8") as fh:
                fh.write(svg)

        # Write app symlinks
        for alias, target in app_links.items():
            if alias in APPS_48 or target not in APPS_48:
                continue
            p = os.path.join(apps_dir, alias + ".svg")
            if os.path.lexists(p):
                os.unlink(p)
            os.symlink(target + ".svg", p)

        # Write canonical places
        for pl in ALL_PLACES:
            p = os.path.join(places_dir, pl + ".svg")
            if os.path.islink(p):
                os.unlink(p)
            with open(p, "w", encoding="utf-8") as fh:
                fh.write(render_place(pl, is_3d=is_3d))

        # Write place symlinks
        for alias, target in place_links.items():
            if alias in ALL_PLACES or target not in ALL_PLACES:
                continue
            p = os.path.join(places_dir, alias + ".svg")
            if os.path.lexists(p):
                os.unlink(p)
            os.symlink(target + ".svg", p)

        # Write status
        write_status_theme(status_dir, st_mode)
