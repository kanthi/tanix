"""B2F (Back to Future) Flagship Application Icons (49 core apps).

Every icon is a standalone 3D skeuomorphic physical object (no uniform box tray)
with rich materials, top-left lighting, specular highlights, and grounded shadows,
drawn purely with Qt-SVG-Tiny compatible primitives.
"""
import math
import os
import sys

_TRIAD_SRC = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "triad", "src"))
if _TRIAD_SRC not in sys.path:
    sys.path.insert(0, _TRIAD_SRC)

from triad import TRIAD, mark as triad_mark, size_of as triad_size_of

from materials import (
    camera_lens,
    cast_shadow,
    drop_shape,
    enamel_grad,
    gear_path,
    glass_orb,
    lin,
    rad,
    sector_path,
    sphere_grad,
    star_pts,
    tilted_pad,
    wrap_svg,
)


def _badge_orb(cx, cy, r, hex_col, inner=""):
    return glass_orb(cx, cy, r, hex_col, inner)


def build_flagship_apps():
    """Return {name: svg_str} for all 49 FLAGSHIP_APPS."""
    apps = {}

    # 1. accessories-calculator: tilted brushed-aluminum pocket calculator
    apps["accessories-calculator"] = wrap_svg(
        cast_shadow(64, 114, 38, 5.8)
        + drop_shape("M24 14H104A10 10 0 0 1 114 24V104A10 10 0 0 1 104 114H24A10 10 0 0 1 14 104V24A10 10 0 0 1 24 14Z", 1.2, 2.5)
        + '<rect x="18" y="14" width="92" height="100" rx="11" fill="url(#alu)" stroke="#404854" stroke-width="1.4"/>'
        + '<path d="M26 16H102" stroke="#ffffff" stroke-opacity="0.85" stroke-width="1.6" stroke-linecap="round"/>'
        # Recessed backlit emerald LCD
        + '<rect x="26" y="23" width="76" height="24" rx="4" fill="url(#lcd_bg)" stroke="#2c3a32" stroke-width="1.2"/>'
        + '<path d="M28 24.5H100L90 36H28Z" fill="#ffffff" opacity="0.16"/>'
        # Digital 7-seg readout "128" path
        + '<path d="M62 29V41M68 29H76V35H68V41H76M82 29H90V41H82ZM82 35H90" fill="none" stroke="#183822" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/>'
        # 3D raised pill keys (3x4 + tall orange '=' key)
        + "".join(
            f'<rect x="{26+c*19.5}" y="{54+r*14}" width="16" height="11" rx="3" fill="url(#{"amber" if (c==3 and r>=2) else ("gunmetal" if c==3 else "ivory")})" stroke="#454d59" stroke-opacity="0.6" stroke-width="1"/>'
            + f'<path d="M{28+c*19.5} {55.5+r*14}H{40+c*19.5}" stroke="#ffffff" stroke-opacity="0.65" stroke-width="1"/>'
            for r in range(4)
            for c in range(4)
            if not (c == 3 and r == 3)
        )
        + '<rect x="84.5" y="82" width="16" height="25" rx="3" fill="url(#amber)" stroke="#7a3406" stroke-width="1.1"/>'
        # Crisp vector symbols on operator keys (+, -, =, and clean keypad dots)
        + '<path d="M92.5 57V62M90 59.5H95 M90 73.5H95 M89.5 92.5H95.5M89.5 96.5H95.5" stroke="#ffffff" stroke-width="1.8" stroke-linecap="round"/>'
        + "".join(f'<rect x="{30+c*19.5}" y="{58+r*14}" width="8" height="3" rx="1" fill="#6b7482" opacity="0.55"/>' for r in range(4) for c in range(3)),
        lin("lcd_bg", [(0, "#a8e090"), (1, "#70b060")]),
    )

    # 2. accessories-text-editor: tilted ivory ruled pad + cobalt/gold fountain pen
    pen_svg = (
        '<g transform="rotate(-30 82 64)">'
        + '<path d="M76 22H88V92L82 108L76 92Z" fill="#000" opacity="0.22" transform="translate(2 3)"/>'
        + '<rect x="76" y="20" width="12" height="66" rx="4" fill="url(#cobalt)" stroke="#091f52" stroke-width="1.1"/>'
        + '<rect x="76" y="34" width="12" height="5" fill="url(#brass)"/>'
        + '<path d="M77 86H87L82 104Z" fill="url(#brass)" stroke="#5c3c08" stroke-width="0.9"/>'
        + '<circle cx="82" cy="95" r="1.4" fill="#182030"/>'
        + '<path d="M78.5 22V84" stroke="#ffffff" stroke-opacity="0.45" stroke-width="1.4"/>'
        + "</g>"
    )
    _, pad_body = tilted_pad("", "#d83844", pen_svg)
    apps["accessories-text-editor"] = wrap_svg(pad_body)

    # 3. applications-games: sculpted arcade joystick on beveled base
    apps["applications-games"] = wrap_svg(
        cast_shadow(64, 114, 46, 6.5)
        + '<path d="M18 68L32 54H96L110 68V94Q110 104 100 104H28Q18 104 18 94Z" fill="url(#gunmetal)" stroke="#0f1218" stroke-width="1.4"/>'
        + '<path d="M18 68L32 54H96L110 68Z" fill="url(#alu)" stroke="#3e4654" stroke-width="1.2"/>'
        + '<path d="M22 68H106" stroke="#ffffff" stroke-opacity="0.55" stroke-width="1.2"/>'
        # Chrome joystick shaft + ruby ball top
        + '<ellipse cx="46" cy="61" rx="13" ry="5" fill="#181c22" stroke="#5c6472" stroke-width="1"/>'
        + '<rect x="42.5" y="32" width="7" height="29" rx="3" fill="url(#chrome)" stroke="#3c4452" stroke-width="1"/>'
        + '<circle cx="46" cy="26" r="14" fill="url(#ruby_ball)" stroke="#5c0810" stroke-width="1.2"/>'
        + '<ellipse cx="41" cy="20" rx="5.5" ry="3.2" fill="#ffffff" opacity="0.65" transform="rotate(-25 41 20)"/>'
        # Glossy arcade buttons on deck
        + '<ellipse cx="76" cy="61" rx="7" ry="4" fill="url(#cobalt)" stroke="#0c265e" stroke-width="1"/>'
        + '<ellipse cx="92" cy="59" rx="7" ry="4" fill="url(#emerald)" stroke="#0c5222" stroke-width="1"/>'
        # Front bezel indicator dots
        + '<circle cx="34" cy="84" r="3" fill="#ff5252"/><circle cx="44" cy="84" r="3" fill="#ffd240"/>',
        rad("ruby_ball", [(0, "#ff9aa2"), (0.35, "#e62434"), (0.85, "#820814"), (1, "#4a0208")], cx=0.36, cy=0.32, r=0.65),
    )

    # 4. applications-graphics: sculpted mahogany artist palette + paint dabs + sable brush
    apps["applications-graphics"] = wrap_svg(
        cast_shadow(64, 114, 44, 6.2)
        + drop_shape("M58 22C88 18 112 36 110 64C108 92 84 108 54 104C38 102 36 86 44 76C50 68 38 62 28 64C16 66 14 48 24 36C32 26 44 24 58 22Z", 1.2, 2.5)
        + '<path d="M58 22C88 18 112 36 110 64C108 92 84 108 54 104C38 102 36 86 44 76C50 68 38 62 28 64C16 66 14 48 24 36C32 26 44 24 58 22Z" fill="url(#wood_pal)" stroke="#47240d" stroke-width="1.4"/>'
        # Thumb hole
        + '<ellipse cx="32" cy="50" rx="6.5" ry="5" fill="#1d140e" fill-opacity="0.45" stroke="#5c3014" stroke-width="1.2"/>'
        # Glossy paint blobs
        + '<circle cx="54" cy="36" r="8" fill="url(#crimson)" stroke="#680812" stroke-width="0.9"/>'
        + '<circle cx="77" cy="34" r="7.5" fill="url(#amber)" stroke="#7c3e06" stroke-width="0.9"/>'
        + '<circle cx="94" cy="50" r="8" fill="url(#emerald)" stroke="#085220" stroke-width="0.9"/>'
        + '<circle cx="91" cy="73" r="8" fill="url(#aqua)" stroke="#083c7c" stroke-width="0.9"/>'
        + '<circle cx="69" cy="88" r="8" fill="url(#amethyst)" stroke="#380c72" stroke-width="0.9"/>'
        + "".join(f'<circle cx="{x-2}" cy="{y-2.5}" r="2.2" fill="#fff" opacity="0.65"/>' for x, y in ((54, 36), (77, 34), (94, 50), (91, 73), (69, 88)))
        # Angled paintbrush
        + '<g transform="rotate(36 66 64)">'
        + '<path d="M62 12L66 10L70 12L69 78H63Z" fill="#000" opacity="0.22" transform="translate(2 2)"/>'
        + '<path d="M63 14H69L68 62H64Z" fill="url(#cobalt)" stroke="#091f52" stroke-width="1"/>'
        + '<rect x="62.5" y="62" width="7" height="10" fill="url(#chrome)" stroke="#3f4654" stroke-width="0.9"/>'
        + '<path d="M62.5 72H69.5C70 81 67 87 66 90C65 87 62 81 62.5 72Z" fill="#462814"/>'
        + '<path d="M63 82C65 86 67 86 69 82C68 87 66 90 66 90C66 90 64 87 63 82Z" fill="#2cc2ff"/>'
        + "</g>",
        rad("wood_pal", [(0, "#ebb67c"), (0.55, "#bf7c42"), (1, "#7c471b")], cx=0.35, cy=0.3, r=0.72),
    )

    # 5. ark: sealed kraft parcel crate with heavy golden zipper
    apps["ark"] = wrap_svg(
        cast_shadow(64, 114, 46, 6.2)
        + '<path d="M22 36L64 16L106 36V90L64 110L22 90Z" fill="url(#kraft)" stroke="#5c3a14" stroke-width="1.3" stroke-linejoin="round"/>'
        + '<path d="M22 36L64 16L106 36L64 56Z" fill="#e8c38c" stroke="#5c3a14" stroke-width="1.1" stroke-linejoin="round"/>'
        + '<path d="M64 56L106 36V90L64 110Z" fill="#9c6c34" stroke="#5c3a14" stroke-width="1.1" stroke-linejoin="round"/>'
        # Golden zipper running down front edge
        + '<rect x="59" y="54" width="10" height="54" rx="2" fill="#3a250e"/>'
        + "".join(
            f'<rect x="60" y="{57+i*5}" width="5" height="3" rx="0.8" fill="url(#brass)"/>'
            f'<rect x="64" y="{59.5+i*5}" width="5" height="3" rx="0.8" fill="url(#brass)"/>'
            for i in range(9)
        )
        # Heavy brass zipper pull
        + '<rect x="56" y="47" width="16" height="12" rx="3" fill="url(#brass)" stroke="#583808" stroke-width="1.1"/>'
        + '<path d="M60 59H68L67 74Q64 77 61 74Z" fill="url(#brass)" stroke="#583808" stroke-width="1.1"/>'
        + '<circle cx="64" cy="69" r="2.2" fill="#3a250e"/>',
    )

    # 6. calamares: brushed aluminum drive with glowing emerald-aqua 3D plunge arrow
    apps["calamares"] = wrap_svg(
        cast_shadow(64, 114, 46, 6.0)
        + '<path d="M16 68L28 56H100L112 68V98Q112 104 106 104H22Q16 104 16 98Z" fill="url(#alu)" stroke="#3e4652" stroke-width="1.3"/>'
        + '<path d="M16 68L28 56H100L112 68Z" fill="#f3f6fa" stroke="#3e4652" stroke-width="1.1"/>'
        + '<rect x="24" y="76" width="80" height="18" rx="4" fill="url(#gunmetal)" stroke="#141820" stroke-width="1"/>'
        + '<rect x="30" y="83" width="50" height="4.5" rx="2" fill="#0d1117"/>'
        + '<circle cx="94" cy="85" r="3.4" fill="#46e88a"/>'
        # Hovering 3D emerald-aqua download/install arrow
        + drop_shape("M52 14H76V46H92L64 78L36 46H52Z", 1.2, 2.8)
        + '<path d="M52 14H76V46H92L64 78L36 46H52Z" fill="url(#inst_arr)" stroke="#084028" stroke-width="1.4" stroke-linejoin="round"/>'
        + '<path d="M54 16H74M54 48H39L64 75L89 48H74" fill="none" stroke="#ffffff" stroke-opacity="0.45" stroke-width="1.4" stroke-linecap="round"/>',
        lin("inst_arr", [(0, "#8cf7c8"), (0.45, "#1bc47d"), (1, "#0b6e58")]),
    )

    # 7. com.obsproject.Studio: gunmetal & chrome mechanical 3-blade shutter lens
    apps["com.obsproject.Studio"] = wrap_svg(
        cast_shadow(64, 114, 42, 6.0)
        + '<circle cx="64" cy="62" r="48" fill="url(#gunmetal)" stroke="#0a0c10" stroke-width="1.4"/>'
        + '<circle cx="64" cy="62" r="42" fill="url(#chrome)" stroke="#242932" stroke-width="1.2"/>'
        + '<circle cx="64" cy="62" r="37" fill="url(#obsidian)"/>'
        # Three sculpted spiral iris blades
        + '<path d="M64 26A36 36 0 0 1 94 45C78 40 68 50 64 62C56 46 54 32 64 26Z" fill="url(#alu)" stroke="#1c2028" stroke-width="1"/>'
        + '<path d="M95 80A36 36 0 0 1 64 98C76 88 73 72 64 62C82 64 94 69 95 80Z" fill="url(#alu)" stroke="#1c2028" stroke-width="1"/>'
        + '<path d="M33 80A36 36 0 0 1 33 44C40 58 53 64 64 62C54 76 44 85 33 80Z" fill="url(#alu)" stroke="#1c2028" stroke-width="1"/>'
        + '<circle cx="64" cy="62" r="10" fill="url(#crimson)" stroke="#ffffff" stroke-opacity="0.6" stroke-width="1.2"/>'
        + '<circle cx="61" cy="59" r="3" fill="#ffffff" opacity="0.65"/>',
    )

    # 8. elisa: glossy black vinyl LP sliding from vivid prismatic sleeve
    apps["elisa"] = wrap_svg(
        cast_shadow(64, 114, 46, 6.2)
        # Vinyl record peeking out on right
        + '<circle cx="78" cy="62" r="38" fill="url(#obsidian)" stroke="#090b0f" stroke-width="1.3"/>'
        + '<circle cx="78" cy="62" r="31" fill="none" stroke="#424a58" stroke-opacity="0.55" stroke-width="0.9"/>'
        + '<circle cx="78" cy="62" r="24" fill="none" stroke="#424a58" stroke-opacity="0.55" stroke-width="0.9"/>'
        + '<circle cx="78" cy="62" r="13" fill="url(#amber)" stroke="#7a3406" stroke-width="1"/>'
        + '<circle cx="78" cy="62" r="3.5" fill="#181c24"/>'
        # Vivid sleeve on left
        + '<rect x="14" y="20" width="68" height="84" rx="5" fill="url(#el_slv)" stroke="#1b1438" stroke-width="1.3"/>'
        + '<path d="M16 22H80" stroke="#ffffff" stroke-opacity="0.6" stroke-width="1.4"/>'
        + '<circle cx="48" cy="62" r="18" fill="#ffffff" fill-opacity="0.22"/>'
        + '<path d="M44 50L60 46V70A5 5 0 1 1 55 65V54L47 56V73A5 5 0 1 1 42 68Z" fill="#ffffff"/>',
        lin("el_slv", [(0, "#ff7854"), (0.45, "#d8347a"), (1, "#3828a8")], x1=0, y1=0, x2=1, y2=1),
    )

    # 9. filelight: chrome ring + concentric luminous radial sector arcs
    apps["filelight"] = wrap_svg(
        cast_shadow(64, 114, 42, 6.0)
        + '<circle cx="64" cy="62" r="47" fill="url(#alu)" stroke="#485260" stroke-width="1.4"/>'
        + '<circle cx="64" cy="62" r="41" fill="#1c222d"/>'
        + f'<path d="{sector_path(64, 62, 18, 39, 0, 128)}" fill="url(#cobalt)"/>'
        + f'<path d="{sector_path(64, 62, 18, 39, 132, 232)}" fill="url(#amber)"/>'
        + f'<path d="{sector_path(64, 62, 18, 39, 236, 308)}" fill="url(#emerald)"/>'
        + f'<path d="{sector_path(64, 62, 18, 39, 312, 356)}" fill="url(#crimson)"/>'
        + f'<path d="{sector_path(64, 62, 29, 39, 12, 95)}" fill="#70d2ff" opacity="0.55"/>'
        + '<circle cx="64" cy="62" r="18" fill="url(#chrome)" stroke="#3c4452" stroke-width="1.2"/>'
        + '<circle cx="64" cy="62" r="8" fill="url(#gunmetal)"/>'
        + '<path d="M26 36A44 44 0 0 1 92 26" fill="none" stroke="#ffffff" stroke-opacity="0.52" stroke-width="2" stroke-linecap="round"/>',
    )

    # 10. gparted: silver HDD platter + colorful partition sectors + actuator arm
    apps["gparted"] = wrap_svg(
        cast_shadow(64, 114, 44, 6.0)
        + '<circle cx="64" cy="62" r="47" fill="url(#chrome)" stroke="#444e5e" stroke-width="1.4"/>'
        + f'<path d="{sector_path(64, 62, 14, 42, -20, 120)}" fill="url(#aqua)" stroke="#08285c" stroke-width="1"/>'
        + f'<path d="{sector_path(64, 62, 14, 42, 124, 218)}" fill="url(#crimson)" stroke="#5c0812" stroke-width="1"/>'
        + f'<path d="{sector_path(64, 62, 14, 42, 222, 300)}" fill="url(#emerald)" stroke="#08481e" stroke-width="1"/>'
        + f'<path d="{sector_path(64, 62, 14, 42, 304, 336)}" fill="url(#amber)" stroke="#6e3204" stroke-width="1"/>'
        + '<circle cx="64" cy="62" r="14" fill="url(#alu)" stroke="#454e5c" stroke-width="1.2"/>'
        + '<circle cx="64" cy="62" r="6" fill="url(#gunmetal)"/>'
        # Bronze actuator arm from bottom-left
        + '<path d="M22 96L54 68L58 72L32 104Z" fill="url(#brass)" stroke="#583808" stroke-width="1.1"/>'
        + '<circle cx="27" cy="99" r="7" fill="url(#chrome)" stroke="#454e5c" stroke-width="1.1"/>',
    )

    # 11. gwenview: multi-coated optical camera lens
    ld, lb = camera_lens(64, 62, 47)
    apps["gwenview"] = wrap_svg(lb, ld)

    # 12. help-browser: classic crimson & ivory life preserver buoy with rope
    apps["help-browser"] = wrap_svg(
        cast_shadow(64, 114, 42, 6.0)
        + '<circle cx="64" cy="62" r="45" fill="none" stroke="url(#ivory)" stroke-width="20"/>'
        + '<circle cx="64" cy="62" r="45" fill="none" stroke="#8a94a4" stroke-opacity="0.45" stroke-width="21.5"/>'
        + '<circle cx="64" cy="62" r="45" fill="none" stroke="url(#ivory)" stroke-width="19"/>'
        # Four vibrant crimson quadrant bands
        + f'<path d="{sector_path(64, 62, 35, 55, -24, 24)}" fill="url(#crimson)" stroke="#5c0812" stroke-width="1"/>'
        + f'<path d="{sector_path(64, 62, 35, 55, 66, 114)}" fill="url(#crimson)" stroke="#5c0812" stroke-width="1"/>'
        + f'<path d="{sector_path(64, 62, 35, 55, 156, 204)}" fill="url(#crimson)" stroke="#5c0812" stroke-width="1"/>'
        + f'<path d="{sector_path(64, 62, 35, 55, 246, 294)}" fill="url(#crimson)" stroke="#5c0812" stroke-width="1"/>'
        # Braided grab rope loop & chrome collars
        + '<circle cx="64" cy="62" r="50" fill="none" stroke="#d8b578" stroke-width="3" stroke-dasharray="14 10"/>'
        + '<path d="M27 38A42 42 0 0 1 92 28" fill="none" stroke="#ffffff" stroke-opacity="0.58" stroke-width="2.2" stroke-linecap="round"/>',
    )

    # 13. htop: gunmetal dual-meter hardware monitor with colorful LED bars
    apps["htop"] = wrap_svg(
        cast_shadow(64, 114, 44, 6.0)
        + '<rect x="14" y="20" width="100" height="86" rx="10" fill="url(#alu)" stroke="#3e4654" stroke-width="1.4"/>'
        + '<rect x="20" y="26" width="88" height="74" rx="5" fill="url(#obsidian)" stroke="#080a0e" stroke-width="1.2"/>'
        + "".join(
            f'<rect x="27" y="{34+i*12}" width="74" height="6" rx="2" fill="#202630"/>'
            f'<rect x="27" y="{34+i*12}" width="{w}" height="6" rx="2" fill="url(#{col})"/>'
            for i, (w, col) in enumerate([(58, "emerald"), (42, "aqua"), (64, "amber"), (34, "emerald"), (50, "crimson")])
        )
        + '<path d="M22 28L76 28L40 98H22Z" fill="#ffffff" opacity="0.08"/>',
    )

    # 14. hwinfo: sapphire glass jewel plaque + brushed chrome ring + crisp serif 'i'
    od, ob = _badge_orb(64, 62, 46, "#1c7ef0", '<circle cx="64" cy="40" r="6.5" fill="#ffffff"/><rect x="58.5" y="53" width="11" height="35" rx="5.5" fill="#ffffff"/>')
    apps["hwinfo"] = wrap_svg(
        cast_shadow(64, 114, 40, 5.8)
        + '<circle cx="64" cy="62" r="49" fill="url(#chrome)" stroke="#485260" stroke-width="1.3"/>'
        + ob,
        od,
    )

    # 15. inkscape: snow-capped obsidian mountain prism + chrome calligraphy nib + ink drop
    apps["inkscape"] = wrap_svg(
        cast_shadow(64, 114, 44, 6.0)
        + drop_shape("M64 16L110 88Q114 96 104 98L64 106L24 98Q14 96 18 88Z", 1.2, 2.6)
        + '<path d="M64 16L110 88Q114 96 104 98L64 106L24 98Q14 96 18 88Z" fill="url(#obsidian)" stroke="#090c12" stroke-width="1.4" stroke-linejoin="round"/>'
        # Snow cap highlight
        + '<path d="M64 16L82 44L72 41L64 50L55 41L46 44Z" fill="url(#ivory)" stroke="#5c6878" stroke-width="0.9" stroke-linejoin="round"/>'
        # Diagonal silver nib overlapping right
        + '<g transform="rotate(-32 84 74)">'
        + '<path d="M74 44H94L98 86L84 108L70 86Z" fill="url(#chrome)" stroke="#3e4652" stroke-width="1.2" stroke-linejoin="round"/>'
        + '<path d="M84 78V106" stroke="#182030" stroke-width="1.5"/>'
        + '<circle cx="84" cy="76" r="3.5" fill="#182030"/>'
        + "</g>"
        + '<circle cx="34" cy="96" r="8" fill="url(#aqua)" stroke="#09295c" stroke-width="1.1"/>'
        + '<circle cx="31.5" cy="93.5" r="2.2" fill="#ffffff" opacity="0.75"/>',
    )

    # 16. internet-chat: paired 3D aqua & ivory glossy speech bubbles
    apps["internet-chat"] = wrap_svg(
        cast_shadow(64, 114, 44, 6.0)
        # Back ivory bubble
        + '<path d="M44 20H98A16 16 0 0 1 114 36V66A16 16 0 0 1 98 82H84L92 96L68 82H44A16 16 0 0 1 28 66V36A16 16 0 0 1 44 20Z" fill="url(#ivory)" stroke="#5b6678" stroke-width="1.2"/>'
        # Front glossy aqua bubble
        + drop_shape("M28 38H80A16 16 0 0 1 96 54V82A16 16 0 0 1 80 98H42L24 110L29 96A16 16 0 0 1 12 82V54A16 16 0 0 1 28 38Z", 1.2, 2.4)
        + '<path d="M28 38H80A16 16 0 0 1 96 54V82A16 16 0 0 1 80 98H42L24 110L29 96A16 16 0 0 1 12 82V54A16 16 0 0 1 28 38Z" fill="url(#aqua)" stroke="#092e68" stroke-width="1.3"/>'
        + '<ellipse cx="54" cy="49" rx="32" ry="7.5" fill="url(#sheen)"/>'
        + "".join(f'<circle cx="{36+i*18}" cy="69" r="5" fill="#ffffff" opacity="0.92"/>' for i in range(3)),
    )

    # 17. internet-mail: tilted ivory airmail envelope with stamp & wax seal
    apps["internet-mail"] = wrap_svg(
        cast_shadow(64, 112, 46, 6.0)
        + '<g transform="rotate(-6 64 62)">'
        + drop_shape("M14 28H114V96H14Z", 1.2, 2.6)
        + '<rect x="14" y="28" width="100" height="68" rx="6" fill="url(#ivory)" stroke="#556072" stroke-width="1.3"/>'
        # Flap & bottom crease
        + '<path d="M16 94L52 60M112 94L76 60" stroke="#c2cad6" stroke-width="1.3"/>'
        + '<path d="M16 30L64 68L112 30" fill="#f9f7f2" stroke="#8a96a8" stroke-width="1.2" stroke-linejoin="round"/>'
        # Cobalt postage stamp top-right
        + '<rect x="87" y="35" width="19" height="22" rx="1.5" fill="url(#cobalt)" stroke="#ffffff" stroke-width="1.5"/>'
        + '<circle cx="96.5" cy="46" r="5" fill="#70d2ff" opacity="0.8"/>'
        # Crimson wax seal at center flap
        + '<circle cx="64" cy="66" r="11" fill="url(#crimson)" stroke="#5c0812" stroke-width="1.1"/>'
        + '<circle cx="64" cy="66" r="6.5" fill="none" stroke="#ff9aa2" stroke-opacity="0.6" stroke-width="1.1"/>'
        + "</g>",
    )

    # 18. internet-web-browser: faceted sapphire crystal globe + chrome orbital ring + compass needle
    gd, gb = glass_orb(
        64,
        62,
        43,
        "#1b86f5",
        '<ellipse cx="64" cy="62" rx="20" ry="42" fill="none" stroke="#ffffff" stroke-opacity="0.48" stroke-width="1.6"/>'
        '<path d="M22 62H106M27 42H101M27 82H101" fill="none" stroke="#ffffff" stroke-opacity="0.45" stroke-width="1.5"/>',
    )
    apps["internet-web-browser"] = wrap_svg(
        cast_shadow(64, 114, 42, 6.0)
        + gb
        # Tilted polished chrome orbital ring
        + '<ellipse cx="64" cy="62" rx="52" ry="15" fill="none" stroke="url(#chrome)" stroke-width="5" transform="rotate(-26 64 62)"/>'
        # Compass needle center
        + '<g transform="rotate(38 64 62)">'
        + '<polygon points="64,34 71,62 57,62" fill="url(#crimson)" stroke="#4c060e" stroke-width="0.9"/>'
        + '<polygon points="64,90 71,62 57,62" fill="url(#ivory)" stroke="#454e5c" stroke-width="0.9"/>'
        + '<circle cx="64" cy="62" r="4.5" fill="url(#brass)" stroke="#583808" stroke-width="0.9"/>'
        + "</g>",
        gd,
    )

    # 19. kate: feathered cobalt/teal quill over cream folded scroll
    apps["kate"] = wrap_svg(
        cast_shadow(64, 114, 44, 6.0)
        + drop_shape("M22 24H86L96 34V102H22Z", 1.2, 2.5)
        + '<path d="M22 24H84L98 38V102H22Z" fill="url(#ivory)" stroke="#545e6e" stroke-width="1.2" stroke-linejoin="round"/>'
        + '<path d="M84 24V38H98Z" fill="#d4ccb8" stroke="#646e7e" stroke-width="1"/>'
        + "".join(f'<path d="M32 {42+i*11}H76" stroke="#8da4c2" stroke-width="1.6" stroke-linecap="round"/>' for i in range(5))
        # Sculpted cobalt/aqua quill pen
        + '<path d="M46 92C52 60 74 26 112 14C106 42 84 72 54 88Z" fill="url(#aqua)" stroke="#082d66" stroke-width="1.3" stroke-linejoin="round"/>'
        + '<path d="M46 92L106 20" stroke="url(#ivory)" stroke-width="2" stroke-linecap="round"/>'
        + '<path d="M42 98L48 86L55 91Z" fill="url(#brass)" stroke="#583808" stroke-width="1"/>',
    )

    # 20. kclock: pearl-silver & velvet periwinkle-indigo tactile stopwatch chronograph
    apps["kclock"] = wrap_svg(
        cast_shadow(64, 114, 38, 5.8)
        # Sculpted top winding bow ring, crown & diagonal side pushers
        + '<circle cx="64" cy="14" r="7" fill="none" stroke="url(#chrome)" stroke-width="2.6"/>'
        + '<rect x="57" y="13" width="14" height="7" rx="2.5" fill="url(#chrome)" stroke="#3b4352" stroke-width="1.2"/>'
        + '<rect x="60.5" y="19" width="7" height="6" fill="url(#alu)" stroke="#404856" stroke-width="1"/>'
        + '<path d="M90 25L98 17L105 24L97 32Z" fill="url(#chrome)" stroke="#3b4352" stroke-width="1.2" stroke-linejoin="round"/>'
        + '<path d="M38 25L30 17L23 24L31 32Z" fill="url(#alu)" stroke="#3b4352" stroke-width="1.1" stroke-linejoin="round"/>'
        # Soft pearl-white pillowy bezel + periwinkle-indigo gradient dial
        + '<circle cx="64" cy="65" r="44" fill="url(#kc_rim)" stroke="#485578" stroke-width="1.4"/>'
        + '<circle cx="64" cy="65" r="37" fill="url(#kc_dial)" stroke="#232c6e" stroke-width="1.2"/>'
        # Embossed outer ring & minute ticks
        + '<circle cx="64" cy="65" r="29" fill="none" stroke="#c8dcff" stroke-opacity="0.45" stroke-width="2.4"/>'
        + "".join(
            f'<line x1="{64+24*math.sin(a):.1f}" y1="{65-24*math.cos(a):.1f}" x2="{64+29*math.sin(a):.1f}" y2="{65-29*math.cos(a):.1f}" stroke="#eef4ff" stroke-opacity="{0.95 if i % 3 == 0 else 0.55}" stroke-width="{2.2 if i % 3 == 0 else 1.4}" stroke-linecap="round"/>'
            for i in range(12)
            for a in [i * math.pi / 6]
        )
        # Tactile embossed sapphire hand & sweep needle
        + '<path d="M64 65V42M64 65L79 74" stroke="#ffffff" stroke-width="3.6" stroke-linecap="round"/>'
        + '<path d="M64 65L47 49" stroke="#5ce2ff" stroke-width="1.8" stroke-linecap="round"/>'
        + '<circle cx="64" cy="65" r="4.8" fill="url(#ivory)" stroke="#232c6e" stroke-width="1.2"/>'
        + '<ellipse cx="56" cy="43" rx="22" ry="10" fill="url(#sheen)"/>',
        lin("kc_rim", [(0, "#ffffff"), (0.55, "#e6ecfc"), (1, "#aab8de")])
        + lin("kc_dial", [(0, "#6fa8ff"), (0.48, "#4b60ee"), (1, "#2a2b94")]),
    )

    # 21. kdeconnect: silver phone + monitor + wireless arcs
    apps["kdeconnect"] = wrap_svg(
        cast_shadow(64, 114, 44, 6.0)
        + '<rect x="14" y="24" width="66" height="54" rx="7" fill="url(#alu)" stroke="#3e4654" stroke-width="1.3"/>'
        + '<rect x="19" y="29" width="56" height="42" rx="3" fill="url(#aqua)"/>'
        + '<path d="M40 78H54L57 90H37Z" fill="url(#chrome)" stroke="#485260" stroke-width="1"/>'
        + '<rect x="74" y="38" width="38" height="68" rx="7" fill="url(#gunmetal)" stroke="#0f1218" stroke-width="1.3"/>'
        + '<rect x="78" y="45" width="30" height="52" rx="2" fill="url(#cobalt)"/>'
        + '<circle cx="93" cy="101.5" r="2.2" fill="#cfd6e2"/>'
        + '<path d="M52 50A12 12 0 0 1 68 50M46 44A20 20 0 0 1 74 44" fill="none" stroke="#ffffff" stroke-width="2.6" stroke-linecap="round"/>',
    )

    # 22. kdenlive: cinema clapperboard + glowing sapphire film frame
    apps["kdenlive"] = wrap_svg(
        cast_shadow(64, 114, 44, 6.0)
        # Hinged angled clapper arm
        + '<g transform="rotate(-14 20 42)">'
        + '<rect x="18" y="28" width="94" height="14" rx="3" fill="url(#obsidian)" stroke="#090b0f" stroke-width="1.2"/>'
        + "".join(f'<polygon points="{24+i*18},28 {34+i*18},28 {28+i*18},42 {18+i*18},42" fill="url(#ivory)"/>' for i in range(5))
        + "</g>"
        # Main slate body
        + '<rect x="18" y="42" width="92" height="62" rx="6" fill="url(#gunmetal)" stroke="#0d1016" stroke-width="1.3"/>'
        + '<rect x="24" y="48" width="80" height="50" rx="3" fill="url(#cobalt)"/>'
        + '<polygon points="56,60 78,73 56,86" fill="url(#ivory)" stroke="#082452" stroke-width="1"/>'
        + '<circle cx="24" cy="42" r="4" fill="url(#chrome)"/>',
    )

    # 23. keepassxc: brushed steel & emerald vault padlock
    apps["keepassxc"] = wrap_svg(
        cast_shadow(64, 114, 38, 5.8)
        + '<path d="M38 54V38A26 26 0 0 1 90 38V54" fill="none" stroke="url(#chrome)" stroke-width="12" stroke-linecap="round"/>'
        + '<path d="M38 54V38A26 26 0 0 1 90 38V54" fill="none" stroke="#454e5c" stroke-opacity="0.55" stroke-width="13" stroke-linecap="round" opacity="0.25"/>'
        + '<rect x="24" y="52" width="80" height="56" rx="10" fill="url(#alu)" stroke="#3e4654" stroke-width="1.4"/>'
        + '<path d="M30 54H98" stroke="#ffffff" stroke-opacity="0.85" stroke-width="1.5"/>'
        + '<circle cx="64" cy="80" r="19" fill="url(#emerald)" stroke="#06451a" stroke-width="1.2"/>'
        + '<circle cx="64" cy="76" r="4.5" fill="#ffffff"/>'
        + '<path d="M61 78H67L68.5 90H59.5Z" fill="#ffffff"/>',
    )

    # 24. kmenuedit: cream index menu card + brass pencil
    apps["kmenuedit"] = wrap_svg(
        cast_shadow(64, 114, 42, 6.0)
        + '<rect x="20" y="18" width="76" height="90" rx="7" fill="url(#ivory)" stroke="#4d5666" stroke-width="1.3"/>'
        + '<path d="M20 25Q20 18 27 18H89Q96 18 96 25V36H20Z" fill="url(#cobalt)"/>'
        + "".join(
            f'<circle cx="32" cy="{48+i*15}" r="3.5" fill="url(#aqua)"/>'
            f'<rect x="42" y="{45.5+i*15}" width="{42 if i%2==0 else 32}" height="5" rx="2.5" fill="#9aa5b6"/>'
            for i in range(4)
        )
        + '<g transform="rotate(34 88 76)">'
        + '<rect x="82" y="34" width="12" height="56" rx="2" fill="url(#amber)" stroke="#703404" stroke-width="1"/>'
        + '<rect x="82" y="26" width="12" height="9" rx="2" fill="url(#crimson)"/>'
        + '<polygon points="82,90 94,90 88,104" fill="#f3dfc0" stroke="#5a4528" stroke-width="0.9"/>'
        + "</g>",
    )

    # 25. krdc: paired desktop cinema displays with glowing connection bridge
    apps["krdc"] = wrap_svg(
        cast_shadow(64, 114, 44, 6.0)
        + '<rect x="14" y="20" width="64" height="48" rx="6" fill="url(#alu)" stroke="#3e4654" stroke-width="1.2"/>'
        + '<rect x="19" y="25" width="54" height="36" rx="2" fill="url(#cobalt)"/>'
        + '<rect x="50" y="48" width="64" height="48" rx="6" fill="url(#alu)" stroke="#3e4654" stroke-width="1.3"/>'
        + '<rect x="55" y="53" width="54" height="36" rx="2" fill="url(#aqua)"/>'
        + '<path d="M72 96H92L95 106H69Z" fill="url(#chrome)" stroke="#485260" stroke-width="1"/>'
        + '<path d="M36 42H62M56 36L62 42L56 48" fill="none" stroke="#ffffff" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/>',
    )

    # 26. ktorrent: aqua swirling droplet orb + crisp downward velocity arrow
    kd, kb = glass_orb(
        64,
        62,
        46,
        "#12a4e8",
        '<path d="M56 36H72V64H84L64 88L44 64H56Z" fill="url(#ivory)" stroke="#083268" stroke-width="1.2" stroke-linejoin="round"/>',
    )
    apps["ktorrent"] = wrap_svg(cast_shadow(64, 114, 40, 5.8) + kb, kd)

    # 27. kwalletmanager: stitched leather bifold wallet with cards + gold clasp
    apps["kwalletmanager"] = wrap_svg(
        cast_shadow(64, 114, 44, 6.0)
        + '<rect x="18" y="24" width="76" height="44" rx="6" fill="url(#emerald)" stroke="#08481e" stroke-width="1.1" transform="rotate(-6 56 46)"/>'
        + '<rect x="28" y="22" width="70" height="44" rx="6" fill="url(#ivory)" stroke="#5b6575" stroke-width="1.1" transform="rotate(4 63 44)"/>'
        + '<rect x="14" y="40" width="100" height="66" rx="10" fill="url(#leather)" stroke="#361808" stroke-width="1.4"/>'
        + '<rect x="19" y="45" width="90" height="56" rx="7" fill="none" stroke="#e2a870" stroke-opacity="0.48" stroke-width="1.2" stroke-dasharray="4 3"/>'
        # Clasp strap + brass snap
        + '<path d="M84 62H116V84H84A11 11 0 0 1 84 62Z" fill="url(#leather)" stroke="#361808" stroke-width="1.2"/>'
        + '<circle cx="86" cy="73" r="6" fill="url(#brass)" stroke="#5c3a06" stroke-width="1.1"/>',
    )

    # 28. kweather: glossy golden 3D sun + sculpted frosted cumulus cloud
    apps["kweather"] = wrap_svg(
        cast_shadow(64, 114, 44, 6.0)
        + '<circle cx="48" cy="48" r="24" fill="url(#sun_g)" stroke="#a85606" stroke-width="1.1"/>'
        + '<ellipse cx="42" cy="39" rx="11" ry="5" fill="#ffffff" opacity="0.45" transform="rotate(-24 42 39)"/>'
        + drop_shape("M36 96H96A16 16 0 0 0 98 64A22 22 0 0 0 56 56A18 18 0 0 0 36 96Z", 1.2, 2.4)
        + '<path d="M36 96H96A16 16 0 0 0 98 64A22 22 0 0 0 56 56A18 18 0 0 0 36 96Z" fill="url(#ivory)" stroke="#687890" stroke-width="1.3"/>'
        + '<ellipse cx="68" cy="59" rx="18" ry="7" fill="#ffffff" opacity="0.72"/>',
        sphere_grad("sun_g", "#ffaa14"),
    )

    # 29. libreoffice-calc: tilted ivory ledger + 3D bar chart rising
    _, calc_pad = tilted_pad(
        "",
        "#189c48",
        '<rect x="38" y="66" width="12" height="24" rx="2" fill="url(#cobalt)" stroke="#092458" stroke-width="0.9"/>'
        '<rect x="55" y="52" width="12" height="38" rx="2" fill="url(#amber)" stroke="#6b3406" stroke-width="0.9"/>'
        '<rect x="72" y="42" width="12" height="48" rx="2" fill="url(#emerald)" stroke="#08481e" stroke-width="0.9"/>',
    )
    apps["libreoffice-calc"] = wrap_svg(calc_pad)

    # 30. libreoffice-impress: cobalt tabletop lectern with vibrant pie chart slide (inspired by ref 2 craft!)
    apps["libreoffice-impress"] = wrap_svg(
        cast_shadow(64, 114, 34, 5.2)
        # Chrome stand & base
        + '<ellipse cx="64" cy="107" rx="24" ry="6.5" fill="url(#chrome)" stroke="#485260" stroke-width="1.1"/>'
        + '<rect x="60" y="62" width="8" height="44" fill="url(#chrome)" stroke="#485260" stroke-width="1"/>'
        # Tilted glossy cobalt lectern board
        + '<path d="M22 20H106L114 64H14Z" fill="url(#cobalt)" stroke="#091f52" stroke-width="1.3" stroke-linejoin="round"/>'
        + '<path d="M14 64H114L112 69H16Z" fill="#0d2e75" stroke="#081c45" stroke-width="1"/>'
        + '<path d="M25 22H103" stroke="#ffffff" stroke-opacity="0.55" stroke-width="1.4"/>'
        # Crisp presentation slide with pie chart
        + '<path d="M30 25H98L103 58H25Z" fill="url(#ivory)" stroke="#556478" stroke-width="0.9"/>'
        + f'<path d="{sector_path(50, 42, 0, 12, 0, 130)}" fill="#e63040"/>'
        + f'<path d="{sector_path(50, 42, 0, 12, 130, 240)}" fill="#2098f0"/>'
        + f'<path d="{sector_path(50, 42, 0, 12, 240, 360)}" fill="#28c458"/>'
        + '<path d="M68 35H92M68 42H94M68 49H86" stroke="#64748b" stroke-width="2.2" stroke-linecap="round"/>',
    )

    # 31. libreoffice-writer: hardcover cobalt tome with ivory pages & crisp ink lines
    apps["libreoffice-writer"] = wrap_svg(
        cast_shadow(64, 114, 42, 6.0)
        + '<rect x="24" y="18" width="82" height="90" rx="7" fill="url(#cobalt)" stroke="#091e4f" stroke-width="1.3"/>'
        + '<rect x="24" y="18" width="14" height="90" rx="5" fill="#0d2b70"/>'
        + '<rect x="34" y="23" width="66" height="80" rx="3" fill="url(#ivory)" stroke="#5c687a" stroke-width="1"/>'
        + "".join(f'<path d="M42 {35+i*11}H90" stroke="#476694" stroke-width="2.2" stroke-linecap="round"/>' for i in range(6)),
    )

    # 32. multimedia-video-player: glossy sapphire crystalline play prism
    vd, vb = glass_orb(
        64,
        62,
        46,
        "#1b74e8",
        '<path d="M52 40L88 62L52 84Z" fill="url(#ivory)" stroke="#08285c" stroke-width="1.3" stroke-linejoin="round"/>',
    )
    apps["multimedia-video-player"] = wrap_svg(cast_shadow(64, 114, 40, 5.8) + vb, vd)

    # 33. nix-snowflake (Tanix manual): royal-blue leather reference book + chrome Triad emblem
    apps["nix-snowflake"] = wrap_svg(
        cast_shadow(64, 114, 42, 6.0)
        + '<rect x="24" y="16" width="82" height="94" rx="7" fill="url(#cobalt)" stroke="#091e4f" stroke-width="1.4"/>'
        + '<rect x="24" y="16" width="16" height="94" rx="4" fill="#091f56"/>'
        + '<rect x="92" y="22" width="12" height="82" rx="2" fill="url(#ivory)"/>'
        + '<path d="M30 22V104" stroke="#6ea8ff" stroke-opacity="0.45" stroke-width="1.5"/>'
        # Embossed chrome triad emblem
        + '<path d="M56 42H76V49H69V63H63V49H56Z M46 58L63 68L59 74L53 70L46 82L40 79Z M82 58L65 68L69 74L75 70L82 82L88 79Z" fill="url(#chrome)" stroke="#081a44" stroke-width="0.9"/>',
    )

    # 34. office-calendar: tilted 3D tear-off calendar pad with chrome rings & large '30' path
    _, cal_pad = tilted_pad(
        "",
        "#d92b3a",
        # Twin chrome spiral loops at top
        '<path d="M40 12V24M56 10V22M72 8V20M88 6V18" stroke="url(#chrome)" stroke-width="4" stroke-linecap="round"/>'
        # Crisp bold vector "30"
        + '<path d="M42 54C42 48 56 48 56 56C56 61 50 63 46 63C52 63 58 66 58 74C58 82 42 83 41 76" fill="none" stroke="#1e2838" stroke-width="5.5" stroke-linecap="round" stroke-linejoin="round"/>'
        + '<ellipse cx="75" cy="66" rx="10" ry="15" fill="none" stroke="#1e2838" stroke-width="5.5" transform="rotate(-7 75 66)"/>',
    )
    apps["office-calendar"] = wrap_svg(cal_pad)

    # 35. okular: open ivory manuscript + brass-rimmed glass magnifying loupe
    apps["okular"] = wrap_svg(
        cast_shadow(64, 114, 44, 6.0)
        + '<path d="M16 26C36 22 54 26 64 34C74 26 92 22 112 26V92C92 88 74 92 64 100C54 92 36 88 16 92Z" fill="url(#ivory)" stroke="#525d6e" stroke-width="1.3" stroke-linejoin="round"/>'
        + '<path d="M64 34V100" stroke="#a6b0bf" stroke-width="1.4"/>'
        + "".join(f'<path d="M24 {42+i*10}H54M74 {42+i*10}H102" stroke="#8ea0b8" stroke-width="2" stroke-linecap="round"/>' for i in range(4))
        # Glass magnifier over right page
        + '<path d="M84 74L108 98" stroke="url(#gunmetal)" stroke-width="8" stroke-linecap="round"/>'
        + '<circle cx="70" cy="60" r="22" fill="url(#glassTint)" stroke="url(#brass)" stroke-width="5.5"/>'
        + '<path d="M56 50A16 16 0 0 1 78 46" fill="none" stroke="#ffffff" stroke-opacity="0.75" stroke-width="2.4" stroke-linecap="round"/>',
    )

    # 36. org.kde.qrca: brushed aluminum scanner + raised QR cubes + ruby scan line
    qr_cells = [(r, c) for r in range(5) for c in range(5) if (r, c) in {(0,0),(0,1),(0,2),(1,0),(2,0),(2,1),(2,2),(0,4),(1,4),(3,1),(3,3),(4,0),(4,2),(4,4)}]
    apps["org.kde.qrca"] = wrap_svg(
        cast_shadow(64, 114, 42, 6.0)
        + '<rect x="18" y="16" width="92" height="92" rx="12" fill="url(#alu)" stroke="#3e4654" stroke-width="1.4"/>'
        + '<rect x="25" y="23" width="78" height="78" rx="6" fill="url(#ivory)" stroke="#5c6678" stroke-width="1"/>'
        + "".join(
            f'<rect x="{31+c*13.5}" y="{29+r*13.5}" width="11" height="11" rx="2" fill="url(#obsidian)"/>'
            for r, c in qr_cells
        )
        + '<rect x="22" y="59" width="84" height="5" rx="2.5" fill="url(#crimson)" opacity="0.88"/>',
    )

    # 37. partitionmanager: brushed steel drive housing cutaway with blue/teal disk platters
    apps["partitionmanager"] = wrap_svg(
        cast_shadow(64, 114, 44, 6.0)
        + '<rect x="18" y="16" width="92" height="96" rx="10" fill="url(#alu)" stroke="#3c4452" stroke-width="1.4"/>'
        + '<circle cx="64" cy="56" r="32" fill="url(#chrome)" stroke="#525d6e" stroke-width="1.2"/>'
        + f'<path d="{sector_path(64, 56, 10, 30, 0, 210)}" fill="url(#aqua)"/>'
        + f'<path d="{sector_path(64, 56, 10, 30, 210, 315)}" fill="url(#emerald)"/>'
        + '<circle cx="64" cy="56" r="10" fill="url(#alu)" stroke="#4c5666" stroke-width="1.1"/>'
        + '<rect x="26" y="92" width="76" height="12" rx="4" fill="url(#gunmetal)"/>'
        + '<rect x="29" y="94.5" width="44" height="7" rx="2.5" fill="url(#aqua)"/>',
    )

    # 38. plasmadiscover: frosted aqua shopping tote/box with rope handles & sapphire emblem
    apps["plasmadiscover"] = wrap_svg(
        cast_shadow(64, 114, 42, 6.0)
        + '<path d="M44 34V24A20 20 0 0 1 84 24V34" fill="none" stroke="#78664a" stroke-width="7.5" stroke-linecap="round"/>'
        + '<path d="M44 34V24A20 20 0 0 1 84 24V34" fill="none" stroke="#f6eedc" stroke-width="5" stroke-linecap="round"/>'
        + '<path d="M22 34H106L112 104Q112 110 104 110H24Q16 110 16 104Z" fill="url(#aqua)" stroke="#082f68" stroke-width="1.4" stroke-linejoin="round"/>'
        + '<path d="M22 34H106L108 46H20Z" fill="#70d4ff" opacity="0.5"/>'
        + '<circle cx="64" cy="72" r="18" fill="url(#ivory)" stroke="#0a3a7a" stroke-width="1.2"/>'
        + '<path d="M56 72H72M64 64V80" stroke="#1870e0" stroke-width="4" stroke-linecap="round"/>',
    )

    # 39. preferences-desktop-emoticons: glossy 3D golden smiley sphere (warm amber shading)
    sd, sb = glass_orb(
        64,
        62,
        46,
        "#ffd024",
        '<ellipse cx="48" cy="52" rx="5.2" ry="7.8" fill="#462204"/>'
        '<ellipse cx="80" cy="52" rx="5.2" ry="7.8" fill="#462204"/>'
        '<ellipse cx="38" cy="67" rx="6" ry="3.5" fill="#ff7840" opacity="0.45"/>'
        '<ellipse cx="90" cy="67" rx="6" ry="3.5" fill="#ff7840" opacity="0.45"/>'
        '<path d="M43 72C49 85 79 85 85 72" fill="none" stroke="#462204" stroke-width="5" stroke-linecap="round"/>',
        dark_hex="#c86804",
    )
    apps["preferences-desktop-emoticons"] = wrap_svg(cast_shadow(64, 114, 40, 5.8) + sb, sd)

    # 40. preferences-system: interlocking machined steel & cobalt precision gears
    g_big = gear_path(52, 56, 40, 31, teeth=10)
    g_small = gear_path(90, 86, 24, 18, teeth=8, rot=22.5)
    apps["preferences-system"] = wrap_svg(
        cast_shadow(64, 114, 42, 6.0)
        + drop_shape(g_big, 1.2, 2.4)
        + f'<path d="{g_big}" fill="url(#alu)" stroke="#3e4654" stroke-width="1.3" stroke-linejoin="round"/>'
        + '<circle cx="52" cy="56" r="22" fill="url(#chrome)" stroke="#525d6e" stroke-width="1.1"/>'
        + '<circle cx="52" cy="56" r="11" fill="url(#cobalt)" stroke="#091f52" stroke-width="1.2"/>'
        + drop_shape(g_small, 1.0, 2.0)
        + f'<path d="{g_small}" fill="url(#brass)" stroke="#5c3a06" stroke-width="1.2" stroke-linejoin="round"/>'
        + '<circle cx="90" cy="86" r="8" fill="url(#gunmetal)"/>',
    )

    # 41. skanpage: angled flatbed scanner with lifted lid & glowing cyan scan bar
    apps["skanpage"] = wrap_svg(
        cast_shadow(64, 114, 44, 6.0)
        + '<path d="M18 60L32 48H96L110 60V100Q110 106 104 106H24Q18 106 18 100Z" fill="url(#alu)" stroke="#3e4654" stroke-width="1.3"/>'
        + '<path d="M26 54H102L96 84H32Z" fill="url(#obsidian)"/>'
        + '<path d="M36 52H92L88 80H40Z" fill="url(#ivory)" stroke="#626e80" stroke-width="0.9"/>'
        + '<rect x="30" y="64" width="68" height="4.5" rx="2" fill="#46e8ff"/>'
        # Lifted top scanner cover
        + '<path d="M26 48L40 16H94L102 48Z" fill="url(#chrome)" stroke="#485260" stroke-width="1.2" stroke-linejoin="round"/>',
    )

    # 42. spectacle: retro two-tone silver & black rangefinder camera
    ld2, lb2 = camera_lens(66, 68, 26)
    apps["spectacle"] = wrap_svg(
        cast_shadow(64, 114, 46, 6.0)
        + '<rect x="14" y="34" width="100" height="70" rx="10" fill="url(#gunmetal)" stroke="#0f1218" stroke-width="1.4"/>'
        + '<path d="M14 44Q14 34 24 34H104Q114 34 114 44V52H14Z" fill="url(#alu)" stroke="#3e4654" stroke-width="1.2"/>'
        + '<rect x="28" y="25" width="18" height="9" rx="2" fill="url(#chrome)" stroke="#485260" stroke-width="1"/>'
        + '<rect x="82" y="38" width="18" height="10" rx="2.5" fill="url(#aqua)" stroke="#092452" stroke-width="1"/>'
        + '<circle cx="102" cy="30" r="4" fill="url(#crimson)"/>'
        + lb2,
        ld2,
    )

    # 43. start-here-kde-plasma: borderless 3D isometric Tanix Triad
    _triad_h = 98
    _triad_w, _ = triad_size_of(TRIAD, _triad_h)
    _triad_defs, _triad_body, _ = triad_mark(
        "blue",
        64 - _triad_w / 2,
        59 - _triad_h / 2,
        _triad_h,
        "tanixtriad",
    )
    apps["start-here-kde-plasma"] = wrap_svg(
        cast_shadow(64, 113, 34, 4.6) + _triad_body,
        _triad_defs,
    )

    # 44. system-file-manager: sleek brushed-aluminum & aqua open filing portfolio drawer
    apps["system-file-manager"] = wrap_svg(
        cast_shadow(64, 114, 46, 6.2)
        + '<path d="M18 32Q18 22 28 22H100Q110 22 110 32V98Q110 106 102 106H26Q18 106 18 98Z" fill="url(#alu)" stroke="#3c4452" stroke-width="1.4"/>'
        # Tabbed glowing folders inside upper bay
        + '<path d="M24 30H48L53 36H104V52H24Z" fill="url(#amber)" stroke="#7c3e06" stroke-width="1"/>'
        + '<path d="M24 38H58L63 44H104V60H24Z" fill="url(#emerald)" stroke="#084c20" stroke-width="1"/>'
        + '<path d="M24 46H68L73 52H104V68H24Z" fill="url(#aqua)" stroke="#08326e" stroke-width="1"/>'
        # Front beveled brushed-steel drawer faceplate with chrome pull handle
        + '<rect x="14" y="56" width="100" height="50" rx="8" fill="url(#cobalt)" stroke="#091e4f" stroke-width="1.4"/>'
        + '<path d="M20 58H108" stroke="#ffffff" stroke-opacity="0.65" stroke-width="1.5" stroke-linecap="round"/>'
        + '<rect x="44" y="74" width="40" height="10" rx="5" fill="url(#chrome)" stroke="#243044" stroke-width="1.2"/>',
    )

    # 45. text-editor-code: angled dark-slate code terminal slab with glowing syntax tokens
    apps["text-editor-code"] = wrap_svg(
        cast_shadow(64, 114, 44, 6.0)
        + '<rect x="16" y="18" width="96" height="88" rx="10" fill="url(#alu)" stroke="#3e4654" stroke-width="1.3"/>'
        + '<rect x="22" y="24" width="84" height="76" rx="5" fill="url(#obsidian)"/>'
        + '<path d="M46 46L33 62L46 78M82 46L95 62L82 78" fill="none" stroke="#5ce2ff" stroke-width="5.5" stroke-linecap="round" stroke-linejoin="round"/>'
        + '<path d="M70 40L58 84" stroke="#ffd24c" stroke-width="5.5" stroke-linecap="round"/>',
    )

    # 46. tools-report-bug: sculpted crimson enamel mechanical ladybird
    apps["tools-report-bug"] = wrap_svg(
        cast_shadow(64, 114, 38, 5.8)
        + '<path d="M30 48L18 42M30 66L16 68M34 86L20 94 M98 48L110 42M98 66L112 68M94 86L108 94" stroke="#262c36" stroke-width="4.5" stroke-linecap="round"/>'
        + '<circle cx="64" cy="36" r="18" fill="url(#gunmetal)" stroke="#0a0c10" stroke-width="1.2"/>'
        + '<ellipse cx="64" cy="68" rx="34" ry="38" fill="url(#crimson)" stroke="#520610" stroke-width="1.4"/>'
        + '<path d="M64 38V106" stroke="#181c24" stroke-width="3"/>'
        + '<circle cx="48" cy="58" r="6" fill="#181c24"/><circle cx="80" cy="58" r="6" fill="#181c24"/>'
        + '<circle cx="46" cy="80" r="5" fill="#181c24"/><circle cx="82" cy="80" r="5" fill="#181c24"/>'
        + '<ellipse cx="52" cy="48" rx="14" ry="6" fill="#ffffff" opacity="0.28" transform="rotate(-24 52 48)"/>',
    )

    # 47. utilities-system-monitor: brushed aluminum telemetry scope with glowing green pulse
    apps["utilities-system-monitor"] = wrap_svg(
        cast_shadow(64, 114, 44, 6.0)
        + '<rect x="14" y="20" width="100" height="86" rx="10" fill="url(#alu)" stroke="#3e4654" stroke-width="1.4"/>'
        + '<rect x="20" y="26" width="88" height="74" rx="5" fill="url(#obsidian)"/>'
        + '<path d="M22 62H40L48 40L58 84L68 50L75 62H106" fill="none" stroke="#3cff88" stroke-width="4.2" stroke-linecap="round" stroke-linejoin="round"/>'
        + '<path d="M22 28H106L68 62H22Z" fill="#ffffff" opacity="0.08"/>',
    )

    # 48. utilities-terminal: 3/4 brushed-aluminum & dark glass terminal bezel with >_ prompt
    apps["utilities-terminal"] = wrap_svg(
        cast_shadow(64, 114, 46, 6.2)
        + drop_shape("M14 22H114V104H14Z", 1.2, 2.5)
        + '<rect x="14" y="20" width="100" height="86" rx="11" fill="url(#alu)" stroke="#3b4350" stroke-width="1.4"/>'
        + '<path d="M22 22H106" stroke="#ffffff" stroke-opacity="0.85" stroke-width="1.5"/>'
        + '<rect x="21" y="27" width="86" height="72" rx="6" fill="url(#obsidian)" stroke="#080a0e" stroke-width="1.2"/>'
        # Glowing cyan/emerald prompt
        + '<path d="M32 45L48 56L32 67" fill="none" stroke="#42f59b" stroke-width="5.5" stroke-linecap="round" stroke-linejoin="round"/>'
        + '<rect x="54" y="64" width="22" height="5.5" rx="2.5" fill="#5ee0ff"/>'
        + '<path d="M23 29H90L46 74H23Z" fill="#ffffff" opacity="0.09"/>',
    )

    # 49. virt-manager: nested 3D glass & steel compute cube inside chrome cage
    apps["virt-manager"] = wrap_svg(
        cast_shadow(64, 114, 40, 5.8)
        + '<polygon points="64,14 108,38 108,86 64,110 20,86 20,38" fill="none" stroke="url(#chrome)" stroke-width="5" stroke-linejoin="round"/>'
        + '<polygon points="64,26 94,43 64,60 34,43" fill="url(#aqua)" stroke="#092858" stroke-width="1.1"/>'
        + '<polygon points="34,43 64,60 64,96 34,79" fill="url(#cobalt)" stroke="#092858" stroke-width="1.1"/>'
        + '<polygon points="94,43 64,60 64,96 94,79" fill="#0d3580" stroke="#092858" stroke-width="1.1"/>'
        + '<path d="M64 14V60M20 38L64 60L108 38" fill="none" stroke="#ffffff" stroke-opacity="0.35" stroke-width="1.5"/>',
    )

    return apps
