"""B2F (Back to Future) Extended Application Icons (36 apps).

Standalone 3D skeuomorphic physical objects & sculpted dimensional emblems
matching the B2F Mac OS X / KDE Classic design language.
"""
import math
from materials import (
    camera_lens,
    cast_shadow,
    drop_shape,
    enamel_grad,
    gear_path,
    glass_orb,
    lin,
    rad,
    sphere_grad,
    star_pts,
    wrap_svg,
)


def _sculpted_coin(cx, cy, r, hex_col, glyph_svg, ring="url(#chrome)"):
    """3D beveled metallic-rimmed sculpted enamel emblem/medallion (distinct from flat tiles)."""
    defs = enamel_grad("c_face", hex_col)
    body = (
        cast_shadow(cx, cy + r + 4, r * 0.84, 5.8)
        + f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{ring}" stroke="#2f3642" stroke-opacity="0.65" stroke-width="1.3"/>'
        + f'<circle cx="{cx}" cy="{cy}" r="{r*0.86:.1f}" fill="url(#c_face)" stroke="#0e1a30" stroke-opacity="0.45" stroke-width="1.2"/>'
        + glyph_svg
        + f'<ellipse cx="{cx}" cy="{cy - r*0.42:.1f}" rx="{r*0.58:.1f}" ry="{r*0.24:.1f}" fill="url(#sheen)"/>'
    )
    return wrap_svg(body, defs)


def build_extended_apps():
    """Return {name: svg_str} for all 36 EXTENDED_APPS."""
    apps = {}

    # alacritty: faceted flame/prism metallic 'A' blade
    apps["alacritty"] = wrap_svg(
        cast_shadow(64, 114, 34, 5.5)
        + drop_shape("M64 14L104 102H86L64 52L42 102H24Z", 1.2, 2.5)
        + '<path d="M64 14L104 102H86L64 52L42 102H24Z" fill="url(#amber)" stroke="#703004" stroke-width="1.3" stroke-linejoin="round"/>'
        + '<path d="M64 14L64 52L42 102H24Z" fill="#ffb838" opacity="0.55"/>'
        + '<polygon points="64,62 76,92 64,110 52,92" fill="url(#aqua)" stroke="#092d64" stroke-width="1.2" stroke-linejoin="round"/>',
    )

    # audacity: studio over-ear headphones + glowing electric blue audio waveform
    apps["audacity"] = wrap_svg(
        cast_shadow(64, 114, 44, 6.0)
        + '<path d="M26 68V52A38 38 0 0 1 102 52V68" fill="none" stroke="url(#chrome)" stroke-width="9" stroke-linecap="round"/>'
        + '<path d="M36 22A38 38 0 0 1 92 22" fill="none" stroke="url(#leather)" stroke-width="12" stroke-linecap="round"/>'
        + '<rect x="14" y="56" width="18" height="36" rx="9" fill="url(#gunmetal)" stroke="#0d1016" stroke-width="1.2"/>'
        + '<rect x="96" y="56" width="18" height="36" rx="9" fill="url(#gunmetal)" stroke="#0d1016" stroke-width="1.2"/>'
        + '<path d="M38 72L44 58L50 86L57 46L64 94L71 48L78 84L84 60L90 72" fill="none" stroke="url(#amber)" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>',
    )

    # bitwarden: machined steel & sapphire shield vault badge
    apps["bitwarden"] = wrap_svg(
        cast_shadow(64, 114, 38, 5.8)
        + '<path d="M22 22H106V62C106 88 86 104 64 112C42 104 22 88 22 62Z" fill="url(#chrome)" stroke="#3b4350" stroke-width="1.4" stroke-linejoin="round"/>'
        + '<path d="M30 30H98V60C98 81 82 95 64 102C46 95 30 81 30 60Z" fill="url(#cobalt)" stroke="#091f52" stroke-width="1.2"/>'
        + '<path d="M64 30H98V60C98 81 82 95 64 102Z" fill="url(#ivory)"/>'
        + '<ellipse cx="64" cy="40" rx="26" ry="8" fill="url(#sheen)"/>',
    )

    # blender: 3D tangerine/amber studio sphere + chrome orbital axes
    apps["blender"] = wrap_svg(
        cast_shadow(64, 114, 42, 6.0)
        + '<path d="M58 20L98 54M24 58H64M30 88L58 66" stroke="url(#amber)" stroke-width="11" stroke-linecap="round"/>'
        + '<circle cx="68" cy="64" r="32" fill="url(#amber)" stroke="#703004" stroke-width="1.3"/>'
        + '<circle cx="68" cy="64" r="19" fill="url(#ivory)" stroke="#7a4210" stroke-width="1.1"/>'
        + '<circle cx="68" cy="64" r="10" fill="url(#cobalt)" stroke="#082452" stroke-width="1"/>'
        + '<ellipse cx="60" cy="45" rx="14" ry="5" fill="#ffffff" opacity="0.35" transform="rotate(-22 60 45)"/>',
    )

    # burpsuite: glossy tangerine interception radar & swept shield
    apps["burpsuite"] = _sculpted_coin(
        64,
        62,
        46,
        "#ff761a",
        '<path d="M64 30V44L44 62H64V80L46 94 M64 94V80L84 62H64V44L82 30" fill="none" stroke="#ffffff" stroke-width="5.5" stroke-linecap="round" stroke-linejoin="round"/>',
    )

    # chatgpt: sculpted emerald woven rosette knot
    apps["chatgpt"] = _sculpted_coin(
        64,
        62,
        46,
        "#12a67a",
        "".join(
            f'<ellipse cx="64" cy="46" rx="12" ry="20" fill="none" stroke="#ffffff" stroke-width="4" transform="rotate({i*60} 64 62)"/>'
            for i in range(6)
        ),
    )

    # claude: warm terracotta/coral sculpted 10-ray ceramic sunburst
    apps["claude"] = wrap_svg(
        cast_shadow(64, 114, 40, 5.8)
        + drop_shape(star_pts(64, 62, 48, 17, 10), 1.2, 2.4)
        + f'<path d="{star_pts(64, 62, 48, 17, 10)}" fill="url(#cl_sun)" stroke="#68280e" stroke-width="1.2" stroke-linejoin="round"/>'
        + '<circle cx="64" cy="62" r="14" fill="#ffe2cf" opacity="0.45"/>',
        rad("cl_sun", [(0, "#ffd2b8"), (0.45, "#e07248"), (1, "#9a3b18")], cx=0.38, cy=0.32, r=0.68),
    )

    # CosmicAppLibrary: sculpted 3x3 metallic/aqua jewel blocks
    apps["com.system76.CosmicAppLibrary"] = wrap_svg(
        cast_shadow(64, 114, 42, 6.0)
        + "".join(
            f'<rect x="{22+c*30}" y="{20+r*30}" width="24" height="24" rx="6" fill="url(#{cols[r*3+c]})" stroke="#182438" stroke-opacity="0.5" stroke-width="1.2"/>'
            f'<path d="M{25+c*30} {22+r*30}H{43+c*30}" stroke="#ffffff" stroke-opacity="0.65" stroke-width="1.2"/>'
            for r in range(3)
            for c in range(3)
            for cols in [["aqua","emerald","amber","cobalt","crimson","amethyst","teal","alu","cobalt"]]
        )
    )

    # CosmicWorkspaces: overlapping 3D frosted glass workspace panes
    apps["com.system76.CosmicWorkspaces"] = wrap_svg(
        cast_shadow(64, 114, 44, 6.0)
        + '<rect x="16" y="22" width="66" height="50" rx="8" fill="url(#cobalt)" stroke="#091f52" stroke-width="1.3"/>'
        + '<rect x="46" y="50" width="66" height="50" rx="8" fill="url(#aqua)" stroke="#092d64" stroke-width="1.3"/>'
        + '<path d="M52 52H106" stroke="#ffffff" stroke-opacity="0.65" stroke-width="1.5"/>',
    )

    # discord: standalone 3D sculpted cobalt-indigo gaming controller pod
    apps["discord"] = wrap_svg(
        cast_shadow(64, 114, 44, 6.0)
        + '<path d="M32 34C48 26 80 26 96 34L108 82C98 98 84 102 74 98L68 86H60L54 98C44 102 30 98 20 82Z" fill="url(#cobalt)" stroke="#0e1a58" stroke-width="1.5" stroke-linejoin="round"/>'
        + '<path d="M36 38C50 32 78 32 92 38" fill="none" stroke="#ffffff" stroke-opacity="0.45" stroke-width="2" stroke-linecap="round"/>'
        + '<circle cx="48" cy="64" r="9.5" fill="url(#ivory)" stroke="#182468" stroke-width="1.2"/>'
        + '<circle cx="80" cy="64" r="9.5" fill="url(#ivory)" stroke="#182468" stroke-width="1.2"/>'
        + '<circle cx="48" cy="65" r="4" fill="#182468"/><circle cx="80" cy="65" r="4" fill="#182468"/>',
    )

    # docker: 3D cargo barge carrying stacked colorful steel shipping containers
    apps["docker"] = wrap_svg(
        cast_shadow(64, 114, 46, 6.0)
        + "".join(
            f'<rect x="{x}" y="{y}" width="16" height="14" rx="2" fill="url(#{col})" stroke="#0a2854" stroke-width="1"/>'
            for x, y, col in ((46, 28, "aqua"), (64, 28, "amber"), (28, 44, "cobalt"), (46, 44, "emerald"), (64, 44, "aqua"), (82, 44, "crimson"))
        )
        + '<path d="M16 62H112C108 86 92 98 64 98C34 98 18 86 16 62Z" fill="url(#cobalt)" stroke="#081d48" stroke-width="1.4"/>'
        + '<path d="M22 65H106" stroke="#ffffff" stroke-opacity="0.55" stroke-width="1.4"/>'
        + '<circle cx="88" cy="76" r="4" fill="#ffffff"/>',
    )

    # firefox: fiery sculpted amber-crimson spiral wave sweeping gracefully over sapphire globe
    fd, fb = glass_orb(64, 62, 38, "#1668e6")
    apps["firefox"] = wrap_svg(
        cast_shadow(64, 114, 42, 6.0)
        + fb
        + '<path d="M98 42C112 60 104 92 78 103C50 115 20 96 18 68C16 48 30 28 52 22C38 34 36 58 50 72C66 88 92 80 94 56C94 50 96 46 98 42Z" fill="url(#ff_flame)" stroke="#7a1c04" stroke-width="1.3" stroke-linejoin="round"/>'
        + '<path d="M24 66C24 88 48 106 74 98" fill="none" stroke="#ffd870" stroke-opacity="0.55" stroke-width="2" stroke-linecap="round"/>',
        fd + lin("ff_flame", [(0, "#ffe466"), (0.45, "#ff7818"), (1, "#c81c28")]),
    )

    # gemini: twin sculpted crystalline four-point sapphire/amethyst stars
    apps["gemini"] = wrap_svg(
        cast_shadow(64, 114, 40, 5.8)
        + drop_shape(star_pts(56, 66, 42, 12, 4), 1.2, 2.4)
        + f'<path d="{star_pts(56, 66, 42, 12, 4)}" fill="url(#gem_g)" stroke="#16286e" stroke-width="1.3" stroke-linejoin="round"/>'
        + f'<path d="{star_pts(94, 34, 20, 6, 4)}" fill="url(#aqua)" stroke="#0c326e" stroke-width="1.1" stroke-linejoin="round"/>',
        lin("gem_g", [(0, "#8ee2ff"), (0.5, "#3a78ff"), (1, "#9a48ff")], x1=0, y1=0, x2=1, y2=1),
    )

    # ghidra: sculpted scarlet armored dragon crest over steel gear
    g_gh = gear_path(64, 62, 46, 36, teeth=10)
    apps["ghidra"] = wrap_svg(
        cast_shadow(64, 114, 42, 6.0)
        + f'<path d="{g_gh}" fill="url(#chrome)" stroke="#3e4654" stroke-width="1.3"/>'
        + '<circle cx="64" cy="62" r="28" fill="url(#crimson)" stroke="#520610" stroke-width="1.3"/>'
        + '<path d="M52 48C64 40 76 48 76 62C76 74 62 80 54 72C62 70 64 60 56 56Z" fill="url(#ivory)"/>',
    )

    # ghostty: translucent glowing aqua-glass CRT terminal ghost badge
    apps["ghostty"] = wrap_svg(
        cast_shadow(64, 114, 38, 5.8)
        + '<path d="M26 56A38 38 0 0 1 102 56V102L88 92L74 104L64 92L54 104L40 92L26 102Z" fill="url(#cobalt)" stroke="#082054" stroke-width="1.4" stroke-linejoin="round"/>'
        + '<path d="M40 52L54 62L40 72" fill="none" stroke="#62f2ff" stroke-width="5.5" stroke-linecap="round" stroke-linejoin="round"/>'
        + '<rect x="64" y="69" width="20" height="5.5" rx="2.5" fill="#ffffff"/>'
        + '<ellipse cx="64" cy="36" rx="24" ry="10" fill="url(#sheen)"/>',
    )

    # gimp: wooden artist palette + crimson/amber bristles + charcoal stylus
    apps["gimp"] = wrap_svg(
        cast_shadow(64, 114, 44, 6.0)
        + '<ellipse cx="64" cy="64" rx="46" ry="38" fill="url(#leather)" stroke="#3c1b08" stroke-width="1.4" transform="rotate(-12 64 64)"/>'
        + '<circle cx="44" cy="48" r="7.5" fill="url(#crimson)"/><circle cx="66" cy="40" r="7.5" fill="url(#amber)"/><circle cx="88" cy="50" r="7.5" fill="url(#aqua)"/><circle cx="86" cy="74" r="7.5" fill="url(#emerald)"/>'
        + '<path d="M26 92L88 22L96 29L34 99Z" fill="url(#chrome)" stroke="#3e4654" stroke-width="1.1"/>'
        + '<path d="M20 100L28 88L36 96Z" fill="#2c241e"/>',
    )

    # git: sculpted coral-crimson branching rail switch diamond
    apps["git"] = wrap_svg(
        cast_shadow(64, 114, 40, 5.8)
        + drop_shape("M64 14L112 62L64 110L16 62Z", 1.2, 2.5)
        + '<path d="M64 14L112 62L64 110L16 62Z" fill="url(#crimson)" stroke="#5c0810" stroke-width="1.4" stroke-linejoin="round"/>'
        + '<path d="M48 34L80 66M64 46V84" fill="none" stroke="#ffffff" stroke-width="6.5" stroke-linecap="round"/>'
        + '<circle cx="64" cy="48" r="7" fill="url(#ivory)" stroke="#5c0810" stroke-width="1.2"/>'
        + '<circle cx="64" cy="84" r="7" fill="url(#ivory)" stroke="#5c0810" stroke-width="1.2"/>'
        + '<circle cx="82" cy="66" r="7" fill="url(#ivory)" stroke="#5c0810" stroke-width="1.2"/>',
    )

    # krita: fanned glossy cyan/magenta/yellow swatches behind silver digital stylus
    apps["krita"] = wrap_svg(
        cast_shadow(64, 114, 44, 6.0)
        + '<circle cx="64" cy="62" r="44" fill="url(#kr_grad)" stroke="#242938" stroke-width="1.4"/>'
        + '<path d="M26 30L68 68L58 78L20 36Z" fill="url(#chrome)" stroke="#3e4654" stroke-width="1.1"/>'
        + '<path d="M64 65L76 74C79 81 74 88 66 86C62 84 61 72 64 65Z" fill="#1e2430"/>',
        lin("kr_grad", [(0, "#ff58a8"), (0.5, "#32b4ff"), (1, "#ffe042")], x1=0, y1=0, x2=1, y2=1),
    )

    # libreoffice-base: stacked amethyst metallic database cylinders
    apps["libreoffice-base"] = wrap_svg(
        cast_shadow(64, 114, 38, 5.8)
        + "".join(
            f'<path d="M24 {y}V{y+18}A40 11 0 0 0 104 {y+18}V{y}Z" fill="url(#amethyst)" stroke="#340a6e" stroke-width="1.2"/>'
            f'<ellipse cx="64" cy="{y}" rx="40" ry="11" fill="#c79aff" stroke="#340a6e" stroke-width="1.2"/>'
            for y in (78, 54, 30)
        )
        + '<ellipse cx="56" cy="28" rx="22" ry="5" fill="#ffffff" opacity="0.55"/>',
    )

    # libreoffice-draw: Sketch-inspired faceted golden diamond prism
    apps["libreoffice-draw"] = wrap_svg(
        cast_shadow(64, 114, 40, 5.8)
        + drop_shape("M36 24H92L112 52L64 106L16 52Z", 1.2, 2.5)
        + '<polygon points="36,24 92,24 112,52 64,106 16,52" fill="url(#amber)" stroke="#703404" stroke-width="1.3" stroke-linejoin="round"/>'
        + '<polygon points="36,24 92,24 76,52 52,52" fill="#ffe678"/>'
        + '<polygon points="16,52 52,52 64,106" fill="#f0820c"/>'
        + '<polygon points="112,52 76,52 64,106" fill="#c85800"/>'
        + '<polygon points="52,52 76,52 64,106" fill="#ffc228"/>',
    )

    # libreoffice-math: brushed steel drafting plaque with sculpted radical/pi symbols
    apps["libreoffice-math"] = wrap_svg(
        cast_shadow(64, 114, 40, 5.8)
        + '<rect x="18" y="18" width="92" height="92" rx="14" fill="url(#gunmetal)" stroke="#10141c" stroke-width="1.4"/>'
        + '<path d="M28 66L38 66L48 90L62 34H98" fill="none" stroke="url(#chrome)" stroke-width="6.5" stroke-linecap="round" stroke-linejoin="round"/>'
        + '<path d="M70 54H94M76 54V82M88 54V82" fill="none" stroke="#60d4ff" stroke-width="4.5" stroke-linecap="round"/>',
    )

    # neovim: sculpted faceted emerald & sapphire 3D 'N' ribbon
    apps["neovim"] = wrap_svg(
        cast_shadow(64, 114, 40, 5.8)
        + '<polygon points="24,24 44,14 44,108 24,96" fill="url(#aqua)" stroke="#083268" stroke-width="1.2" stroke-linejoin="round"/>'
        + '<polygon points="84,14 104,24 104,96 84,108" fill="url(#emerald)" stroke="#08481e" stroke-width="1.2" stroke-linejoin="round"/>'
        + '<polygon points="44,14 84,108 104,96 44,14" fill="#32d68a" opacity="0.9"/>'
        + '<polygon points="24,24 84,108 84,82 44,14" fill="url(#cobalt)" stroke="#082452" stroke-width="1.1" stroke-linejoin="round"/>',
    )

    # nextcloud: sculpted glossy aqua rings chain
    apps["nextcloud"] = _sculpted_coin(
        64,
        62,
        46,
        "#0082c9",
        '<circle cx="35" cy="62" r="11" fill="none" stroke="#ffffff" stroke-width="5.5"/>'
        '<circle cx="64" cy="62" r="18" fill="none" stroke="#ffffff" stroke-width="6.5"/>'
        '<circle cx="93" cy="62" r="11" fill="none" stroke="#ffffff" stroke-width="5.5"/>',
    )

    # obsidian: faceted 3D glowing amethyst crystal shard
    apps["obsidian"] = wrap_svg(
        cast_shadow(64, 114, 34, 5.5)
        + drop_shape("M64 14L100 50L78 108L34 94L26 48Z", 1.2, 2.6)
        + '<polygon points="64,14 100,50 64,62 26,48" fill="#c08eff" stroke="#2d0c62" stroke-width="1.2" stroke-linejoin="round"/>'
        + '<polygon points="26,48 64,62 78,108 34,94" fill="url(#amethyst)" stroke="#2d0c62" stroke-width="1.2" stroke-linejoin="round"/>'
        + '<polygon points="100,50 64,62 78,108" fill="#461888" stroke="#2d0c62" stroke-width="1.2" stroke-linejoin="round"/>',
    )

    # ollama: sculpted glossy ivory ceramic mascot head silhouette
    apps["ollama"] = wrap_svg(
        cast_shadow(64, 114, 38, 5.8)
        + '<path d="M40 28L46 14L54 32H74L82 14L88 28C98 34 102 48 102 68C102 92 86 106 64 106C42 106 26 92 26 68C26 48 30 34 40 28Z" fill="url(#ivory)" stroke="#485260" stroke-width="1.4" stroke-linejoin="round"/>'
        + '<circle cx="50" cy="56" r="5" fill="#18202c"/><circle cx="78" cy="56" r="5" fill="#18202c"/>'
        + '<ellipse cx="64" cy="70" rx="14" ry="10" fill="#e6e0d4"/>'
        + '<path d="M58 68L64 74L70 68" fill="none" stroke="#2c323e" stroke-width="2.6" stroke-linecap="round"/>',
    )

    # signal-desktop: sculpted sky-blue speech bubble inside dashed chrome ring
    apps["signal-desktop"] = _sculpted_coin(
        64,
        62,
        46,
        "#3a76f0",
        '<circle cx="64" cy="62" r="30" fill="none" stroke="#ffffff" stroke-opacity="0.7" stroke-width="2.8" stroke-dasharray="7 5"/>'
        '<path d="M44 62A20 20 0 1 1 64 82H45L49 74A20 20 0 0 1 44 62Z" fill="#ffffff"/>',
    )

    # slack: interlocking glossy colorful 3D capsule tubes
    apps["slack"] = wrap_svg(
        cast_shadow(64, 114, 42, 6.0)
        + '<rect x="44" y="18" width="16" height="40" rx="8" fill="url(#aqua)" stroke="#083268" stroke-width="1.1"/>'
        + '<rect x="68" y="24" width="40" height="16" rx="8" fill="url(#emerald)" stroke="#08481e" stroke-width="1.1"/>'
        + '<rect x="68" y="66" width="16" height="40" rx="8" fill="url(#amber)" stroke="#6b3404" stroke-width="1.1"/>'
        + '<rect x="20" y="66" width="40" height="16" rx="8" fill="url(#crimson)" stroke="#520610" stroke-width="1.1"/>'
        + '<circle cx="36" cy="48" r="8" fill="url(#aqua)" stroke="#083268" stroke-width="1"/>'
        + '<circle cx="76" cy="52" r="8" fill="url(#emerald)" stroke="#08481e" stroke-width="1"/>'
        + '<circle cx="92" cy="74" r="8" fill="url(#amber)" stroke="#6b3404" stroke-width="1"/>'
        + '<circle cx="52" cy="92" r="8" fill="url(#crimson)" stroke="#520610" stroke-width="1"/>',
    )

    # spotify: brushed-aluminum & emerald studio acoustic speaker cube
    apps["spotify"] = wrap_svg(
        cast_shadow(64, 114, 42, 6.0)
        + '<rect x="18" y="16" width="92" height="92" rx="18" fill="url(#gunmetal)" stroke="#0d1118" stroke-width="1.4"/>'
        + '<circle cx="64" cy="62" r="36" fill="url(#chrome)" stroke="#38404e" stroke-width="1.2"/>'
        + '<circle cx="64" cy="62" r="30" fill="url(#emerald)" stroke="#06451a" stroke-width="1.2"/>'
        + '<path d="M44 53C57 47 73 48 85 55M47 64C58 59 72 60 82 65M50 74C59 71 69 71 77 76" fill="none" stroke="#082412" stroke-width="4.5" stroke-linecap="round"/>',
    )

    # steam: machined chrome piston crank inside dark sapphire medallion
    apps["steam"] = _sculpted_coin(
        64,
        62,
        46,
        "#1a4b8c",
        '<circle cx="78" cy="48" r="14" fill="none" stroke="#ffffff" stroke-width="5"/>'
        '<circle cx="78" cy="48" r="6" fill="#ffffff"/>'
        '<path d="M36 74L56 80L78 54" fill="none" stroke="#ffffff" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>'
        '<circle cx="56" cy="80" r="9" fill="url(#chrome)" stroke="#0c2246" stroke-width="1.2"/>',
    )

    # syncthing: rotating silver arrow rings over glossy sky sphere
    apps["syncthing"] = _sculpted_coin(
        64,
        62,
        46,
        "#1898d8",
        '<circle cx="64" cy="62" r="24" fill="none" stroke="#ffffff" stroke-opacity="0.7" stroke-width="3.2"/>'
        '<circle cx="64" cy="38" r="5" fill="#ffffff"/><circle cx="42" cy="70" r="5" fill="#ffffff"/><circle cx="86" cy="70" r="5" fill="#ffffff"/>'
        '<path d="M64 38L64 62L42 70M64 62L86 70" stroke="#ffffff" stroke-width="3"/>',
    )

    # tailscale: precision brushed steel ball-bearing grid
    apps["tailscale"] = wrap_svg(
        cast_shadow(64, 114, 42, 6.0)
        + '<rect x="18" y="16" width="92" height="92" rx="18" fill="url(#gunmetal)" stroke="#0c0f14" stroke-width="1.4"/>'
        + "".join(
            f'<circle cx="{38+c*26}" cy="{36+r*26}" r="8.5" fill="{"#ffffff" if (r,c) in {(1,0),(1,1),(1,2),(2,1)} else "#4c5462"}" stroke="#12161e" stroke-width="1"/>'
            for r in range(3)
            for c in range(3)
        ),
    )

    # telegram: standalone 3D folded sky-blue & ivory origami paper glider
    apps["telegram"] = wrap_svg(
        cast_shadow(64, 114, 42, 5.8)
        + drop_shape("M14 58L112 20L92 104L58 76L44 92L46 68Z", 1.2, 2.6)
        + '<path d="M14 58L112 20L46 68Z" fill="url(#aqua)" stroke="#092d64" stroke-width="1.3" stroke-linejoin="round"/>'
        + '<path d="M112 20L92 104L58 76Z" fill="url(#cobalt)" stroke="#092d64" stroke-width="1.3" stroke-linejoin="round"/>'
        + '<path d="M112 20L46 68L44 92L58 76Z" fill="url(#ivory)" stroke="#092d64" stroke-width="1.2" stroke-linejoin="round"/>',
    )

    # thunderbird: sculpted blue carrier bird wrapping a sealed airmail letter (Twitterrific-inspired wing shading)
    apps["thunderbird"] = wrap_svg(
        cast_shadow(64, 114, 42, 6.0)
        + '<path d="M22 46C34 22 68 18 92 32C84 40 76 46 72 52C88 52 104 60 102 74C94 94 58 106 34 88C18 76 14 60 22 46Z" fill="url(#cobalt)" stroke="#081d4a" stroke-width="1.4" stroke-linejoin="round"/>'
        + '<path d="M28 52C40 34 62 32 76 42C62 48 54 56 48 66C36 66 28 60 28 52Z" fill="url(#aqua)" opacity="0.85"/>'
        + '<circle cx="80" cy="36" r="4" fill="#ffffff"/><circle cx="81" cy="36" r="2" fill="#101824"/>'
        + '<polygon points="94,36 108,40 94,46" fill="url(#amber)" stroke="#703404" stroke-width="0.9"/>'
        + '<rect x="44" y="68" width="44" height="28" rx="4" fill="url(#ivory)" stroke="#3e4b5e" stroke-width="1.2"/>'
        + '<path d="M44 68L66 84L88 68" fill="none" stroke="#1860c4" stroke-width="1.6"/>',
    )

    # vlc: sculpted glossy orange & white striped traffic cone on angled base
    apps["vlc"] = wrap_svg(
        cast_shadow(64, 114, 44, 6.0)
        + '<path d="M18 92L32 76H96L110 92L98 106H30Z" fill="url(#amber)" stroke="#703004" stroke-width="1.4" stroke-linejoin="round"/>'
        + '<path d="M40 88L56 20Q64 14 72 20L88 88Z" fill="url(#amber)" stroke="#703004" stroke-width="1.4" stroke-linejoin="round"/>'
        + '<path d="M51 42H77L80 54H48Z M44 66H84L86 78H42Z" fill="url(#ivory)" stroke="#703004" stroke-width="1"/>'
        + '<path d="M53 26L46 84" stroke="#ffffff" stroke-opacity="0.48" stroke-width="3" stroke-linecap="round"/>',
    )

    # wireshark: translucent aqua shark fin slicing a glossy ocean crest
    apps["wireshark"] = _sculpted_coin(
        64,
        62,
        46,
        "#1888d8",
        '<path d="M32 78C46 78 52 38 78 36C70 50 70 66 80 78H96" fill="url(#ivory)" stroke="#082858" stroke-width="1.3" stroke-linejoin="round"/>',
    )

    # zed: precision machined brushed-steel Z-frame prism
    apps["zed"] = wrap_svg(
        cast_shadow(64, 114, 42, 6.0)
        + '<rect x="18" y="16" width="92" height="92" rx="14" fill="url(#cobalt)" stroke="#091f52" stroke-width="1.4"/>'
        + '<path d="M38 38H90L38 86H90" fill="none" stroke="url(#chrome)" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>'
        + '<ellipse cx="64" cy="28" rx="34" ry="8" fill="url(#sheen)"/>',
    )

    return apps
