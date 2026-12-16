"""B2F (Back to Future) New Application Icons (60 canonical apps).

Completes 100% parity with Tanix's 145-app catalog using standalone 3D objects,
metallic hardware bezels, sculpted enamel crests, and multi-coated optical glass.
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
    sector_path,
    sphere_grad,
    star_pts,
    tilted_pad,
    wrap_svg,
)


def _medal(cx, cy, r, hex_col, inner_svg, ring="url(#chrome)"):
    defs = enamel_grad("m_face", hex_col)
    body = (
        cast_shadow(cx, cy + r + 4, r * 0.84, 5.8)
        + f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{ring}" stroke="#2f3642" stroke-opacity="0.65" stroke-width="1.3"/>'
        + f'<circle cx="{cx}" cy="{cy}" r="{r*0.86:.1f}" fill="url(#m_face)" stroke="#0e1a30" stroke-opacity="0.45" stroke-width="1.2"/>'
        + inner_svg
        + f'<ellipse cx="{cx}" cy="{cy - r*0.42:.1f}" rx="{r*0.58:.1f}" ry="{r*0.24:.1f}" fill="url(#sheen)"/>'
    )
    return wrap_svg(body, defs)


def build_new_apps():
    """Return {name: svg_str} for all 60 NEW_APPS."""
    apps = {}

    # Browsers
    apps["chromium"] = wrap_svg(
        cast_shadow(64, 114, 40, 5.8)
        + '<circle cx="64" cy="62" r="46" fill="url(#aqua)" stroke="#092d64" stroke-width="1.4"/>'
        + '<path d="M64 16A46 46 0 0 1 104 39H64Z" fill="url(#cobalt)"/>'
        + '<path d="M104 39A46 46 0 0 1 64 108L84 74Z" fill="#7ec8ff"/>'
        + '<path d="M64 108A46 46 0 0 1 24 39L44 74Z" fill="#2270d8"/>'
        + '<circle cx="64" cy="62" r="20" fill="url(#ivory)" stroke="#0d2f66" stroke-width="1.2"/>'
        + '<circle cx="64" cy="62" r="14" fill="url(#cobalt)"/>'
        + '<ellipse cx="56" cy="36" rx="22" ry="8" fill="url(#sheen)"/>',
    )

    apps["brave-browser"] = wrap_svg(
        cast_shadow(64, 114, 40, 5.8)
        + '<path d="M22 24H106L98 78L64 108L30 78Z" fill="url(#amber)" stroke="#682204" stroke-width="1.4" stroke-linejoin="round"/>'
        + '<path d="M40 40H88L82 72L64 90L46 72Z" fill="url(#ivory)" stroke="#702804" stroke-width="1"/>'
        + '<path d="M50 50L64 46L78 50L70 64H58Z" fill="url(#crimson)"/>',
    )

    apps["zen-browser"] = _medal(
        64,
        62,
        46,
        "#242836",
        '<circle cx="64" cy="62" r="30" fill="none" stroke="#ffffff" stroke-width="4.5"/>'
        '<circle cx="64" cy="62" r="19" fill="none" stroke="#8cb8ff" stroke-width="3.5"/>'
        '<circle cx="64" cy="62" r="8" fill="#ffffff"/>',
    )

    # Terminals
    apps["kitty"] = wrap_svg(
        cast_shadow(64, 114, 42, 6.0)
        + '<path d="M20 34L32 16L48 30H80L96 16L108 34V92Q108 104 96 104H32Q20 104 20 92Z" fill="url(#gunmetal)" stroke="#0a0c10" stroke-width="1.4" stroke-linejoin="round"/>'
        + '<rect x="28" y="38" width="72" height="54" rx="8" fill="url(#obsidian)"/>'
        + '<circle cx="48" cy="58" r="5" fill="#ffd24c"/><circle cx="80" cy="58" r="5" fill="#ffd24c"/>'
        + '<path d="M56 72L64 78L72 72" fill="none" stroke="#ff94c2" stroke-width="3.2" stroke-linecap="round"/>',
    )

    apps["wezterm"] = wrap_svg(
        cast_shadow(64, 114, 44, 6.0)
        + '<rect x="16" y="20" width="96" height="84" rx="10" fill="url(#cobalt)" stroke="#091f52" stroke-width="1.4"/>'
        + '<rect x="22" y="26" width="84" height="72" rx="5" fill="url(#obsidian)"/>'
        + '<path d="M34 46L44 76L54 54L64 76L74 46" fill="none" stroke="#68d8ff" stroke-width="5.5" stroke-linecap="round" stroke-linejoin="round"/>'
        + '<rect x="78" y="69" width="16" height="6" rx="2" fill="#46f098"/>',
    )

    apps["tmux"] = wrap_svg(
        cast_shadow(64, 114, 44, 6.0)
        + '<rect x="16" y="20" width="96" height="84" rx="10" fill="url(#alu)" stroke="#3e4654" stroke-width="1.4"/>'
        + '<rect x="22" y="26" width="84" height="60" rx="4" fill="url(#obsidian)"/>'
        + '<path d="M64 26V86M64 56H106" stroke="#3cd878" stroke-width="3"/>'
        + '<rect x="22" y="88" width="84" height="10" rx="2" fill="url(#emerald)"/>',
    )

    # Editors / IDEs
    apps["vscode"] = wrap_svg(
        cast_shadow(64, 114, 42, 6.0)
        + '<path d="M84 16L110 28V96L84 108L20 62Z" fill="url(#aqua)" stroke="#092d64" stroke-width="1.4" stroke-linejoin="round"/>'
        + '<path d="M22 42L84 88M22 82L84 36" stroke="url(#ivory)" stroke-width="11" stroke-linecap="round"/>'
        + '<path d="M84 16L110 28V96L84 108Z" fill="url(#cobalt)" stroke="#082452" stroke-width="1.2"/>',
    )

    apps["jetbrains-toolbox"] = wrap_svg(
        cast_shadow(64, 114, 40, 5.8)
        + '<polygon points="64,14 108,38 108,86 64,110 20,86 20,38" fill="url(#obsidian)" stroke="#080a0e" stroke-width="1.4"/>'
        + '<polygon points="64,14 108,38 64,62 20,38" fill="url(#amber)"/>'
        + '<polygon points="20,38 64,62 64,110 20,86" fill="url(#crimson)"/>'
        + '<rect x="44" y="54" width="40" height="40" rx="4" fill="#16181e" stroke="#ffffff" stroke-opacity="0.4" stroke-width="1"/>'
        + '<path d="M52 82H70" stroke="#ffffff" stroke-width="4" stroke-linecap="round"/>',
    )

    apps["emacs"] = _medal(
        64,
        62,
        46,
        "#6846c8",
        '<path d="M40 42H84L52 62H86L44 86H86" fill="none" stroke="#ffffff" stroke-width="6.5" stroke-linecap="round" stroke-linejoin="round"/>',
    )

    apps["sublime-text"] = wrap_svg(
        cast_shadow(64, 114, 40, 5.8)
        + '<rect x="20" y="18" width="88" height="88" rx="14" fill="url(#gunmetal)" stroke="#0c0f14" stroke-width="1.4"/>'
        + '<path d="M36 44L92 28V48L36 64Z M36 62L92 78V98L36 82Z" fill="url(#amber)" stroke="#703404" stroke-width="1.1"/>'
        + '<path d="M36 56L92 40V60L36 76Z" fill="#ffb838" opacity="0.9"/>',
    )

    apps["cursor"] = wrap_svg(
        cast_shadow(64, 114, 40, 5.8)
        + '<polygon points="64,14 108,38 108,86 64,110 20,86 20,38" fill="url(#gunmetal)" stroke="#0c0f14" stroke-width="1.4"/>'
        + '<polygon points="64,22 98,42 64,62 30,42" fill="url(#alu)"/>'
        + '<polygon points="64,62 98,42 98,82 64,102" fill="url(#chrome)"/>'
        + '<polygon points="30,42 64,62 64,102 30,82" fill="#2c323e"/>',
    )

    # DevOps / Infra / DB
    g_k8s = gear_path(64, 62, 46, 39, teeth=7)
    apps["kubernetes"] = wrap_svg(
        cast_shadow(64, 114, 40, 5.8)
        + '<polygon points="64,16 106,38 106,86 64,108 22,86 22,38" fill="url(#cobalt)" stroke="#091f52" stroke-width="1.4"/>'
        + f'<circle cx="64" cy="62" r="26" fill="none" stroke="url(#chrome)" stroke-width="6"/>'
        + '<circle cx="64" cy="62" r="9" fill="url(#chrome)"/>'
        + "".join(
            f'<line x1="64" y1="62" x2="{64+34*math.sin(a):.1f}" y2="{62-34*math.cos(a):.1f}" stroke="url(#chrome)" stroke-width="4.5" stroke-linecap="round"/>'
            for i in range(7)
            for a in [i * 2 * math.pi / 7]
        ),
    )

    apps["terraform"] = wrap_svg(
        cast_shadow(64, 114, 38, 5.8)
        + '<polygon points="22,22 50,37 50,68 22,53" fill="url(#amethyst)" stroke="#2e0a62" stroke-width="1.2"/>'
        + '<polygon points="54,40 82,55 82,86 54,71" fill="url(#amethyst)" stroke="#2e0a62" stroke-width="1.2"/>'
        + '<polygon points="86,55 110,42 110,73 86,86" fill="#5e2eb8" stroke="#2e0a62" stroke-width="1.2"/>'
        + '<polygon points="54,75 82,90 54,106 54,75" fill="url(#amethyst)" stroke="#2e0a62" stroke-width="1.2"/>',
    )

    apps["ansible"] = _medal(
        64,
        62,
        46,
        "#1f242c",
        '<path d="M64 32L88 88L54 64L42 88Z" fill="none" stroke="#ffffff" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>',
    )

    apps["github"] = _medal(
        64,
        62,
        46,
        "#20252e",
        '<path d="M64 30A32 32 0 0 0 54 92V80C46 82 44 76 44 76C42 72 39 71 39 71C36 69 40 69 40 69C44 69 46 73 46 73C50 79 56 77 58 76C58 73 59 71 61 70C50 69 42 64 42 52C42 47 44 43 47 40C46 39 45 34 47 29C47 29 51 28 64 36C77 28 81 29 81 29C83 34 82 39 81 40C84 43 86 47 86 52C86 64 78 69 67 70C69 72 70 75 70 79V92A32 32 0 0 0 64 30Z" fill="#ffffff"/>',
    )

    apps["gitlab"] = wrap_svg(
        cast_shadow(64, 114, 40, 5.8)
        + '<polygon points="64,104 20,70 34,24 50,54 78,54 94,24 108,70" fill="url(#amber)" stroke="#702804" stroke-width="1.4" stroke-linejoin="round"/>'
        + '<polygon points="64,104 50,54 78,54" fill="url(#crimson)"/>'
        + '<polygon points="64,104 20,70 50,54" fill="#ff7828"/>',
    )

    apps["postman"] = wrap_svg(
        cast_shadow(64, 114, 42, 6.0)
        + '<circle cx="66" cy="64" r="38" fill="url(#amber)" stroke="#702804" stroke-width="1.3"/>'
        # Glossy white miniature rocket streaking diagonally (MarsEdit-inspired craft)
        + '<g transform="rotate(42 64 62)">'
        + '<path d="M52 84L44 102L64 94L84 102L76 84Z" fill="#5ce8ff" opacity="0.8"/>'
        + '<path d="M52 52L36 74L52 72Z M76 52L92 74L76 72Z" fill="url(#alu)" stroke="#3e4654" stroke-width="1.1" stroke-linejoin="round"/>'
        + '<path d="M64 14C76 28 78 56 74 84H54C50 56 52 28 64 14Z" fill="url(#ivory)" stroke="#485260" stroke-width="1.3"/>'
        + '<circle cx="64" cy="44" r="8" fill="url(#aqua)" stroke="#092d64" stroke-width="1.2"/>'
        + '</g>',
    )

    apps["dbeaver"] = wrap_svg(
        cast_shadow(64, 114, 38, 5.8)
        + "".join(
            f'<path d="M24 {y}V{y+18}A40 11 0 0 0 104 {y+18}V{y}Z" fill="url(#leather)" stroke="#3c1b08" stroke-width="1.2"/>'
            f'<ellipse cx="64" cy="{y}" rx="40" ry="11" fill="#d8925c" stroke="#3c1b08" stroke-width="1.2"/>'
            for y in (78, 54, 30)
        )
        + '<ellipse cx="64" cy="28" rx="18" ry="5" fill="#ffffff" opacity="0.45"/>',
    )

    apps["grafana"] = _medal(
        64,
        62,
        46,
        "#242834",
        '<circle cx="64" cy="64" r="24" fill="none" stroke="url(#amber)" stroke-width="9"/>'
        '<path d="M64 32V42M88 46L80 52M40 46L48 52M64 64L80 50" fill="none" stroke="#ffffff" stroke-width="4" stroke-linecap="round"/>',
    )

    apps["distrobox"] = wrap_svg(
        cast_shadow(64, 114, 42, 6.0)
        + '<polygon points="64,16 106,38 64,60 22,38" fill="url(#aqua)" stroke="#083268" stroke-width="1.2"/>'
        + '<polygon points="22,38 64,60 64,104 22,82" fill="url(#cobalt)" stroke="#083268" stroke-width="1.2"/>'
        + '<polygon points="106,38 64,60 64,104 106,82" fill="url(#teal)" stroke="#063e48" stroke-width="1.2"/>'
        + '<polygon points="64,34 86,46 64,58 42,46" fill="url(#ivory)" stroke="#083268" stroke-width="1"/>',
    )

    apps["qemu"] = _medal(
        64,
        62,
        46,
        "#ff761a",
        '<rect x="42" y="42" width="44" height="40" rx="6" fill="url(#gunmetal)" stroke="#ffffff" stroke-width="3"/>'
        '<path d="M52 54L62 62L52 70M66 70H76" fill="none" stroke="#ffffff" stroke-width="4" stroke-linecap="round"/>',
    )

    apps["remmina"] = _medal(
        64,
        62,
        46,
        "#1aa868",
        '<path d="M44 46L62 56L44 66 M84 58L66 68L84 78" fill="none" stroke="#ffffff" stroke-width="5.5" stroke-linecap="round" stroke-linejoin="round"/>',
    )

    # Security & Net
    apps["1password"] = wrap_svg(
        cast_shadow(64, 114, 40, 5.8)
        + '<circle cx="64" cy="62" r="46" fill="url(#alu)" stroke="#3e4654" stroke-width="1.4"/>'
        + '<circle cx="64" cy="62" r="36" fill="url(#cobalt)" stroke="#091f52" stroke-width="1.3"/>'
        + '<circle cx="64" cy="62" r="24" fill="url(#ivory)" stroke="#0a2d68" stroke-width="1.4"/>'
        + '<rect x="59" y="44" width="10" height="36" rx="5" fill="#182234"/>'
        + '<circle cx="64" cy="62" r="3.5" fill="#46c8ff"/>',
    )

    apps["proton-pass"] = wrap_svg(
        cast_shadow(64, 114, 40, 5.8)
        + '<path d="M22 32L64 16L106 32V68C106 88 86 102 64 110C42 102 22 88 22 68Z" fill="url(#amethyst)" stroke="#320a68" stroke-width="1.4" stroke-linejoin="round"/>'
        + '<circle cx="64" cy="54" r="12" fill="url(#ivory)"/>'
        + '<path d="M59 62H69L71 80H57Z" fill="url(#ivory)"/>',
    )

    apps["mullvad-vpn"] = _medal(
        64,
        62,
        46,
        "#29487d",
        '<circle cx="64" cy="62" r="24" fill="url(#amber)" stroke="#5c2804" stroke-width="1.2"/>'
        '<circle cx="64" cy="62" r="11" fill="url(#gunmetal)"/>',
    )

    # tor-browser: standalone crimson spy fedora hat + frosted white incognito spectacles (inspired by ref-tw)
    apps["tor-browser"] = wrap_svg(
        cast_shadow(64, 114, 44, 6.0)
        # Crimson velvet spy fedora crown + swept brim
        + '<path d="M32 54L42 22Q54 16 64 20Q74 16 86 22L96 54Z" fill="url(#crimson)" stroke="#520610" stroke-width="1.3" stroke-linejoin="round"/>'
        + '<path d="M35 45H93L95 54H33Z" fill="#2b0c18"/>'
        + '<ellipse cx="64" cy="56" rx="48" ry="12" fill="url(#crimson)" stroke="#520610" stroke-width="1.4"/>'
        # Crisp white incognito glasses below brim
        + '<ellipse cx="44" cy="84" rx="18" ry="15" fill="url(#ivory)" stroke="#383e4a" stroke-width="1.5"/>'
        + '<ellipse cx="84" cy="84" rx="18" ry="15" fill="url(#ivory)" stroke="#383e4a" stroke-width="1.5"/>'
        + '<path d="M60 82H68" stroke="#383e4a" stroke-width="4" stroke-linecap="round"/>'
        + '<circle cx="44" cy="84" r="6" fill="url(#gunmetal)"/>'
        + '<circle cx="84" cy="84" r="6" fill="url(#gunmetal)"/>',
    )

    apps["veracrypt"] = _medal(
        64,
        62,
        46,
        "#1088a8",
        '<path d="M38 42L56 82L72 48L90 48" fill="none" stroke="#ffffff" stroke-width="6.5" stroke-linecap="round" stroke-linejoin="round"/>',
    )

    apps["firewall-config"] = wrap_svg(
        cast_shadow(64, 114, 42, 6.0)
        + '<rect x="18" y="34" width="92" height="72" rx="8" fill="url(#crimson)" stroke="#520610" stroke-width="1.4"/>'
        + '<path d="M18 58H110M18 82H110M48 34V58M80 34V58M64 58V82M40 82V106M88 82V106" stroke="#f0c8c0" stroke-opacity="0.7" stroke-width="2.5"/>'
        + '<path d="M64 14C78 28 84 44 64 56C44 44 50 28 64 14Z" fill="url(#amber)" stroke="#702804" stroke-width="1.2"/>',
    )

    # Comms
    apps["element-desktop"] = _medal(
        64,
        62,
        46,
        "#0dbd8b",
        '<path d="M52 38C66 38 76 48 76 62 M76 86C62 86 52 76 52 62 M40 62C40 48 50 38 64 38 M88 62C88 76 78 86 64 86" fill="none" stroke="#ffffff" stroke-width="5.5" stroke-linecap="round"/>',
    )

    apps["zoom"] = wrap_svg(
        cast_shadow(64, 114, 44, 6.0)
        + '<rect x="14" y="34" width="66" height="56" rx="12" fill="url(#aqua)" stroke="#082f68" stroke-width="1.4"/>'
        + '<path d="M80 50L112 34V90L80 74Z" fill="url(#cobalt)" stroke="#082f68" stroke-width="1.3" stroke-linejoin="round"/>'
        + '<circle cx="44" cy="62" r="17" fill="url(#gunmetal)" stroke="#ffffff" stroke-width="2"/>'
        + '<circle cx="44" cy="62" r="10" fill="url(#opticLens)"/>'
        + '<circle cx="40" cy="58" r="3" fill="#ffffff" opacity="0.8"/>',
    )

    apps["mattermost"] = _medal(
        64,
        62,
        46,
        "#1e5ad8",
        '<path d="M64 34A28 28 0 1 0 88 48" fill="none" stroke="#ffffff" stroke-width="7" stroke-linecap="round"/>'
        '<circle cx="76" cy="40" r="6.5" fill="#ffffff"/>',
    )

    apps["whatsapp"] = wrap_svg(
        cast_shadow(64, 114, 42, 6.0)
        + '<path d="M64 16A46 46 0 0 1 64 108A45 45 0 0 1 39 100L18 106L25 85A46 46 0 0 1 64 16Z" fill="url(#emerald)" stroke="#06451a" stroke-width="1.4" stroke-linejoin="round"/>'
        + '<path d="M46 46C42 54 50 76 74 82L81 73L70 68L65 73C57 69 52 63 50 56L55 51Z" fill="url(#ivory)" stroke="#06451a" stroke-width="1"/>'
        + '<ellipse cx="64" cy="30" rx="28" ry="9" fill="url(#sheen)"/>',
    )

    # Productivity
    apps["notion"] = wrap_svg(
        cast_shadow(64, 114, 40, 5.8)
        + '<path d="M22 24L88 18L106 30V100L40 106L22 94Z" fill="url(#ivory)" stroke="#3c424d" stroke-width="1.4" stroke-linejoin="round"/>'
        + '<path d="M44 42V86M44 42L80 86M80 40V86" fill="none" stroke="#181c24" stroke-width="6.5" stroke-linecap="round" stroke-linejoin="round"/>',
    )

    # anki: standalone fanned brushed-gold metallic flashcards & obsidian clip sleeve
    apps["anki"] = wrap_svg(
        cast_shadow(64, 114, 44, 6.0)
        # Angled obsidian card sleeve base
        + '<path d="M22 68L108 58L100 100Q98 106 90 107L28 107Q20 106 20 98Z" fill="url(#obsidian)" stroke="#080a0e" stroke-width="1.4" stroke-linejoin="round"/>'
        # Back, middle, and front fanned brushed gold-foil flashcards
        + '<rect x="56" y="24" width="44" height="62" rx="6" fill="url(#ak_g2)" stroke="#5c3604" stroke-width="1.2" transform="rotate(24 72 62)"/>'
        + '<rect x="44" y="21" width="44" height="62" rx="6" fill="url(#ak_g1)" stroke="#683e06" stroke-width="1.2" transform="rotate(8 64 60)"/>'
        + '<rect x="30" y="21" width="46" height="64" rx="6.5" fill="#06080c" opacity="0.42" transform="rotate(-10 54 58)"/>'
        + '<rect x="26" y="20" width="46" height="64" rx="6.5" fill="url(#ak_g0)" stroke="#704206" stroke-width="1.3" transform="rotate(-12 50 56)"/>'
        # Metallic foil grain & embossed pearl-ivory 5-point star
        + '<path d="M32 31L68 24M34 40L70 33M36 68L72 61" stroke="#ffffff" stroke-opacity="0.24" stroke-width="1.1"/>'
        + f'<path d="{star_pts(48, 52, 15, 6.2, 5)}" fill="url(#ivory)" stroke="#7a4808" stroke-width="1.1" transform="rotate(-12 48 52)"/>'
        # Front obsidian leather pocket lip overlapping bottom of cards
        + '<path d="M20 74L108 66L102 100Q100 106 92 107H28Q20 106 20 98Z" fill="url(#obsidian)" stroke="#242936" stroke-width="1.2" stroke-linejoin="round"/>'
        + '<path d="M24 76L104 68.5" stroke="#ffffff" stroke-opacity="0.22" stroke-width="1.4" stroke-linecap="round"/>',
        lin("ak_g0", [(0, "#fff4b2"), (0.45, "#e8a62a"), (1, "#a66208")], x1=0, y1=0, x2=1, y2=1)
        + lin("ak_g1", [(0, "#f2cf78"), (0.5, "#cc861c"), (1, "#874d06")], x1=0, y1=0, x2=1, y2=1)
        + lin("ak_g2", [(0, "#d4a64c"), (1, "#703e06")], x1=0, y1=0, x2=1, y2=1),
    )

    apps["zotero"] = wrap_svg(
        cast_shadow(64, 114, 40, 5.8)
        + '<rect x="22" y="16" width="84" height="94" rx="8" fill="url(#crimson)" stroke="#520610" stroke-width="1.4"/>'
        + '<rect x="22" y="16" width="15" height="94" rx="4" fill="#6b0612"/>'
        + '<rect x="92" y="22" width="10" height="82" rx="2" fill="url(#ivory)"/>'
        + '<path d="M46 42H84L46 86H84" fill="none" stroke="url(#ivory)" stroke-width="7.5" stroke-linecap="round" stroke-linejoin="round"/>',
    )

    # todoist: standalone angled warm terracotta leather clipboard + brushed chrome clip & ivory task sheet
    apps["todoist"] = wrap_svg(
        cast_shadow(64, 114, 42, 6.0)
        + '<g transform="rotate(-5 64 64)">'
        + '<rect x="22" y="22" width="84" height="86" rx="9" fill="url(#td_puck)" stroke="#681c0c" stroke-width="1.4"/>'
        # Long angled shadow under ivory checklist sheet
        + '<path d="M35 34H93L102 62V104H44L33 94Z" fill="#461006" opacity="0.28"/>'
        + '<rect x="30" y="30" width="68" height="72" rx="4" fill="url(#ivory)" stroke="#7a2a18" stroke-width="1.1"/>'
        # Brushed chrome spring clip at top
        + '<rect x="44" y="14" width="40" height="17" rx="5" fill="url(#chrome)" stroke="#3e4654" stroke-width="1.2"/>'
        + '<circle cx="64" cy="18" r="3" fill="#2a303a"/>'
        + '<path d="M41 48L56 56L84 42 M41 64L56 72L84 58 M41 80L56 88L84 74" fill="none" stroke="#dc3f24" stroke-width="5.2" stroke-linecap="round" stroke-linejoin="round"/>'
        + '</g>',
        lin("td_puck", [(0, "#f26b48"), (0.55, "#d04426"), (1, "#8f2410")]),
    )

    apps["calibre"] = wrap_svg(
        cast_shadow(64, 114, 44, 6.0)
        + '<rect x="22" y="20" width="24" height="84" rx="4" fill="url(#crimson)" stroke="#520610" stroke-width="1.2"/>'
        + '<rect x="50" y="16" width="26" height="88" rx="4" fill="url(#cobalt)" stroke="#091f52" stroke-width="1.2"/>'
        + '<rect x="80" y="24" width="24" height="80" rx="4" fill="url(#amber)" stroke="#703404" stroke-width="1.2"/>',
    )

    _, xour_pad = tilted_pad(
        "",
        "#3278e8",
        '<path d="M44 50L78 86M78 50L44 86" fill="none" stroke="#2058c8" stroke-width="7" stroke-linecap="round"/>',
    )
    apps["xournalpp"] = wrap_svg(xour_pad)

    # Media / Design
    apps["figma"] = wrap_svg(
        cast_shadow(64, 114, 34, 5.5)
        + '<path d="M44 16H64V48H44A16 16 0 1 1 44 16Z" fill="url(#crimson)" stroke="#520610" stroke-width="1.1"/>'
        + '<path d="M64 16H84A16 16 0 1 1 84 48H64Z" fill="#ff7c68" stroke="#520610" stroke-width="1.1"/>'
        + '<path d="M44 48H64V80H44A16 16 0 1 1 44 48Z" fill="url(#amethyst)" stroke="#2e0a62" stroke-width="1.1"/>'
        + '<circle cx="80" cy="64" r="16" fill="url(#aqua)" stroke="#083268" stroke-width="1.1"/>'
        + '<path d="M44 80H64V96A16 16 0 1 1 44 80Z" fill="url(#emerald)" stroke="#08481e" stroke-width="1.1"/>',
    )

    apps["davinci-resolve"] = _medal(
        64,
        62,
        46,
        "#1b202b",
        '<circle cx="64" cy="44" r="15" fill="url(#crimson)" opacity="0.92"/>'
        '<circle cx="48" cy="72" r="15" fill="url(#emerald)" opacity="0.92"/>'
        '<circle cx="80" cy="72" r="15" fill="url(#aqua)" opacity="0.92"/>'
        '<circle cx="64" cy="62" r="8" fill="url(#chrome)"/>',
    )

    apps["handbrake"] = wrap_svg(
        cast_shadow(64, 114, 42, 6.0)
        + '<circle cx="64" cy="64" r="44" fill="url(#chrome)" stroke="#3e4654" stroke-width="1.4"/>'
        + '<circle cx="64" cy="64" r="34" fill="url(#gunmetal)" stroke="#141820" stroke-width="1.2"/>'
        + '<circle cx="64" cy="64" r="14" fill="url(#alu)" stroke="#3e4654" stroke-width="1.1"/>'
        # Glossy crimson disc brake caliper over upper-right
        + '<path d="M64 16A48 48 0 0 1 110 64H84A24 24 0 0 0 64 40Z" fill="url(#crimson)" stroke="#520610" stroke-width="1.3" stroke-linejoin="round"/>'
        + '<circle cx="94" cy="40" r="3" fill="url(#chrome)"/><circle cx="76" cy="26" r="3" fill="url(#chrome)"/>',
    )

    # mpv: standalone 3D layered translucent warm-tangerine & obsidian shuttle prisms
    apps["mpv"] = wrap_svg(
        cast_shadow(64, 114, 44, 6.0)
        + drop_shape("M50 22L110 62L50 102Z", 1.2, 2.5)
        + '<polygon points="16,28 66,62 16,96" fill="url(#mpv_o2)" stroke="#8c3c04" stroke-opacity="0.45" stroke-width="1.1" stroke-linejoin="round" opacity="0.62"/>'
        + '<polygon points="34,25 88,62 34,99" fill="url(#mpv_o1)" stroke="#7a3004" stroke-opacity="0.65" stroke-width="1.2" stroke-linejoin="round" opacity="0.82"/>'
        + '<polygon points="52,22 110,62 52,102" fill="url(#mpv_o0)" stroke="#3b1602" stroke-width="1.4" stroke-linejoin="round"/>'
        + '<path d="M55 26L104 60" stroke="#ffffff" stroke-opacity="0.48" stroke-width="1.5" stroke-linecap="round"/>',
        lin("mpv_o2", [(0, "#ffd468"), (1, "#ff9618")])
        + lin("mpv_o1", [(0, "#ffa628"), (1, "#d84804")])
        + lin("mpv_o0", [(0, "#46220e"), (0.45, "#241106"), (1, "#120802")]),
    )

    apps["strawberry"] = wrap_svg(
        cast_shadow(64, 114, 34, 5.5)
        + '<path d="M36 40C36 24 92 24 92 40C92 74 74 106 64 106C54 106 36 74 36 40Z" fill="url(#crimson)" stroke="#520610" stroke-width="1.4"/>'
        + '<path d="M44 26L64 36L84 26L72 16L64 24L56 16Z" fill="url(#emerald)" stroke="#08481e" stroke-width="1.2"/>'
        + "".join(f'<circle cx="{x}" cy="{y}" r="2.2" fill="#ffe28a"/>' for x, y in ((50, 48), (64, 46), (78, 48), (54, 64), (72, 64), (64, 82))),
    )

    dt_d, dt_b = camera_lens(64, 62, 46)
    apps["darktable"] = wrap_svg(dt_b, dt_d)

    # flameshot: sculpted multi-layered luminous amber-magenta-ivory flame + chrome crosshair bracket
    apps["flameshot"] = wrap_svg(
        cast_shadow(64, 114, 38, 5.8)
        # Brushed-gunmetal viewfinder crop brackets framing the flame
        + '<path d="M22 40V22H40 M88 22H106V40 M22 84V102H40 M88 102H106V84" fill="none" stroke="url(#gunmetal)" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>'
        # Multi-layered 3D flame body
        + drop_shape("M64 16C88 42 98 68 78 96C66 106 46 104 40 86C34 66 50 42 64 16Z", 1.2, 2.5)
        + '<path d="M64 16C88 42 98 68 78 96C66 106 46 104 40 86C34 66 50 42 64 16Z" fill="url(#fs_f1)" stroke="#5c0c2e" stroke-width="1.3" stroke-linejoin="round"/>'
        + '<path d="M65 36C80 54 84 74 71 90C63 97 51 95 47 84C43 70 54 52 65 36Z" fill="url(#amber)"/>'
        + '<path d="M65 56C74 67 76 79 68 88C63 92 56 90 54 84C52 75 58 66 65 56Z" fill="url(#ivory)"/>',
        lin("fs_f1", [(0, "#ff8a48"), (0.55, "#f03274"), (1, "#721454")]),
    )

    # easyeffects: brushed-gunmetal & obsidian desktop DSP equalizer rack with luminous neon spectrum
    apps["easyeffects"] = wrap_svg(
        cast_shadow(64, 114, 46, 6.2)
        # Sculpted trapezoidal hi-fi rack chassis on machined metal feet
        + '<rect x="20" y="96" width="16" height="9" rx="2" fill="url(#chrome)" stroke="#3b4352" stroke-width="1"/>'
        + '<rect x="92" y="96" width="16" height="9" rx="2" fill="url(#chrome)" stroke="#3b4352" stroke-width="1"/>'
        + '<rect x="12" y="20" width="104" height="80" rx="11" fill="url(#gunmetal)" stroke="#0e1016" stroke-width="1.4"/>'
        + '<rect x="18" y="26" width="92" height="68" rx="7" fill="url(#ee_obs)" stroke="#3b4252" stroke-width="1.1"/>'
        # Glowing segmented neon spectrum halo & colorful vertical equalizer bars
        + '<path d="M40 46A28 28 0 1 1 40 74" fill="none" stroke="url(#ee_ring1)" stroke-width="5" stroke-linecap="round"/>'
        + '<path d="M88 43A28 28 0 0 1 88 77" fill="none" stroke="url(#ee_ring2)" stroke-width="5" stroke-linecap="round"/>'
        + '<rect x="44" y="55" width="4.5" height="10" rx="2.2" fill="#ff5896"/>'
        + '<rect x="51" y="48" width="4.5" height="24" rx="2.2" fill="#ff8448"/>'
        + '<rect x="58" y="41" width="4.5" height="38" rx="2.2" fill="#ffd046"/>'
        + '<rect x="65" y="45" width="4.5" height="30" rx="2.2" fill="#52f2c8"/>'
        + '<rect x="72" y="50" width="4.5" height="20" rx="2.2" fill="#3cd0ff"/>'
        + '<rect x="79" y="55" width="4.5" height="10" rx="2.2" fill="#a868ff"/>'
        # Chrome micro rotary gain knobs & star glint flecks
        + '<circle cx="27" cy="44" r="4.5" fill="url(#chrome)" stroke="#141820" stroke-width="1"/>'
        + '<circle cx="27" cy="76" r="4.5" fill="url(#chrome)" stroke="#141820" stroke-width="1"/>'
        + '<path d="M97 34V40M94 37H100M20 29H106" stroke="#ffffff" stroke-opacity="0.35" stroke-width="1.2" stroke-linecap="round"/>',
        lin("ee_obs", [(0, "#242736"), (0.55, "#131520"), (1, "#090a10")])
        + lin("ee_ring1", [(0, "#ffa63a"), (0.5, "#ff3c9c"), (1, "#983cff")], x1=0, y1=0, x2=0, y2=1)
        + lin("ee_ring2", [(0, "#38f0ff"), (0.55, "#249eff"), (1, "#ff6448")], x1=0, y1=0, x2=0, y2=1),
    )

    # Gaming
    apps["lutris"] = _medal(
        64,
        62,
        46,
        "#f59e0b",
        '<ellipse cx="64" cy="62" rx="28" ry="26" fill="none" stroke="#ffffff" stroke-width="4"/>'
        '<ellipse cx="64" cy="62" rx="12" ry="26" fill="none" stroke="#ffffff" stroke-width="3"/>'
        '<path d="M36 62H92" stroke="#ffffff" stroke-width="3"/>',
    )

    apps["retroarch"] = wrap_svg(
        cast_shadow(64, 114, 44, 6.0)
        + '<rect x="16" y="24" width="96" height="76" rx="10" fill="url(#alu)" stroke="#3e4654" stroke-width="1.3"/>'
        + '<path d="M36 46H92L98 76H30Z" fill="url(#gunmetal)"/>'
        + '<rect x="44" y="54" width="8" height="8" fill="#ffffff"/><rect x="76" y="54" width="8" height="8" fill="#ffffff"/>',
    )

    apps["minecraft"] = wrap_svg(
        cast_shadow(64, 114, 40, 5.8)
        + '<polygon points="64,16 106,38 64,60 22,38" fill="url(#emerald)" stroke="#08481e" stroke-width="1.2"/>'
        + '<polygon points="22,38 64,60 64,104 22,82" fill="url(#leather)" stroke="#3c1b08" stroke-width="1.2"/>'
        + '<polygon points="106,38 64,60 64,104 106,82" fill="#5e3214" stroke="#3c1b08" stroke-width="1.2"/>',
    )

    # System & Session
    apps["timeshift"] = wrap_svg(
        cast_shadow(64, 114, 40, 5.8)
        + '<rect x="56" y="10" width="16" height="10" rx="2.5" fill="url(#chrome)" stroke="#3e4654" stroke-width="1"/>'
        + '<circle cx="64" cy="64" r="44" fill="url(#chrome)" stroke="#3e4654" stroke-width="1.4"/>'
        + '<circle cx="64" cy="64" r="36" fill="url(#crimson)" stroke="#520610" stroke-width="1.2"/>'
        + '<path d="M44 64A20 20 0 1 1 64 84" fill="none" stroke="#ffffff" stroke-width="5.5" stroke-linecap="round"/>'
        + '<polygon points="36,62 52,62 44,75" fill="#ffffff"/>'
        + '<path d="M64 50V66L74 71" fill="none" stroke="#ffffff" stroke-width="4.5" stroke-linecap="round"/>',
    )

    # bleachbit: angled natural-wood & chrome whisk broom with sweeping aqua bristle shine
    apps["bleachbit"] = wrap_svg(
        cast_shadow(64, 114, 42, 6.0)
        + '<g transform="rotate(-18 64 62)">'
        + '<rect x="55" y="10" width="18" height="22" rx="7" fill="url(#cobalt)" stroke="#091f52" stroke-width="1.3"/>'
        + '<rect x="34" y="26" width="60" height="16" rx="6" fill="url(#aqua)" stroke="#083268" stroke-width="1.3"/>'
        + '<rect x="30" y="40" width="68" height="14" rx="4" fill="url(#chrome)" stroke="#3e4654" stroke-width="1.2"/>'
        + '<path d="M30 54H98L108 102H20Z" fill="url(#ivory)" stroke="#4c5c78" stroke-width="1.3" stroke-linejoin="round"/>'
        + '<path d="M30 54L46 102H20Z" fill="#a8e2ff" opacity="0.55"/>'
        + "".join(f'<path d="M{36+i*11} 60L{32+i*11} 98" stroke="#5b9ee0" stroke-width="2.4" stroke-linecap="round"/>' for i in range(6))
        + "</g>"
        + '<path d="M92 34V44M87 39H97 M102 52V60M98 56H106" stroke="#58dcff" stroke-width="2.2" stroke-linecap="round"/>',
    )

    # missioncenter: slanted brushed-aluminum telemetry oscilloscope monitor with live sapphire pulse
    apps["missioncenter"] = wrap_svg(
        cast_shadow(64, 114, 44, 6.0)
        + '<path d="M46 92H82L86 105H42Z" fill="url(#chrome)" stroke="#3e4654" stroke-width="1.2"/>'
        + '<rect x="14" y="20" width="100" height="74" rx="9" fill="url(#alu)" stroke="#3e4654" stroke-width="1.4"/>'
        + '<rect x="20" y="26" width="88" height="62" rx="4" fill="url(#mc_face)" stroke="#0d2252" stroke-width="1.1"/>'
        + '<path d="M22 46H106M22 66H106M48 28V86M80 28V86" stroke="#3888ff" stroke-opacity="0.22" stroke-width="1"/>'
        + '<path d="M24 58H42L51 35L62 79L71 48L78 58H104" fill="none" stroke="#4effa2" stroke-width="4.2" stroke-linecap="round" stroke-linejoin="round"/>'
        + '<path d="M22 28H106L72 56H22Z" fill="#ffffff" opacity="0.10"/>',
        lin("mc_face", [(0, "#1d58c8"), (0.55, "#102d72"), (1, "#091438")]),
    )

    # localsend: grounded 3D parabolic transponder satellite dish + aqua transfer arcs
    apps["localsend"] = wrap_svg(
        cast_shadow(64, 114, 40, 5.8)
        # Stepped brushed-aluminum pedestal base & gimbal yoke
        + '<ellipse cx="64" cy="103" rx="26" ry="7" fill="url(#alu)" stroke="#3e4654" stroke-width="1.2"/>'
        + '<rect x="55" y="76" width="18" height="26" rx="3" fill="url(#chrome)" stroke="#3e4654" stroke-width="1.2"/>'
        + '<path d="M46 74L64 82L82 74" fill="none" stroke="url(#gunmetal)" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>'
        # Parabolic dish exterior shell & inner concave slate-cobalt reflector bowl
        + '<ellipse cx="56" cy="54" rx="36" ry="34" fill="url(#alu)" stroke="#3e4654" stroke-width="1.4" transform="rotate(-24 56 54)"/>'
        + '<ellipse cx="58" cy="52" rx="31" ry="26" fill="url(#ls_bowl)" stroke="#242e42" stroke-width="1.2" transform="rotate(-24 58 52)"/>'
        + '<ellipse cx="60" cy="50" rx="19" ry="15" fill="#182234" opacity="0.65" transform="rotate(-24 60 50)"/>'
        # Triple chrome feedhorn tripod struts & glowing cyan receiver tip
        + '<path d="M42 36L77 42M46 66L77 42M70 68L77 42" stroke="url(#chrome)" stroke-width="2.6" stroke-linecap="round"/>'
        + '<circle cx="77" cy="42" r="5" fill="url(#aqua)" stroke="#083268" stroke-width="1.1"/>'
        + '<path d="M84 26A16 16 0 0 1 98 44M90 16A26 26 0 0 1 110 42" fill="none" stroke="#42e8ff" stroke-width="3.6" stroke-linecap="round"/>',
        lin("ls_bowl", [(0, "#6c7b96"), (0.5, "#364054"), (1, "#1a202c")], x1=0, y1=0, x2=1, y2=1),
    )

    apps["flathub"] = wrap_svg(
        cast_shadow(64, 114, 42, 6.0)
        + '<circle cx="44" cy="44" r="18" fill="url(#aqua)" stroke="#083268" stroke-width="1.2"/>'
        + '<rect x="68" y="26" width="34" height="34" rx="7" fill="url(#cobalt)" stroke="#082452" stroke-width="1.2"/>'
        + '<polygon points="44,70 64,104 24,104" fill="url(#emerald)" stroke="#08481e" stroke-width="1.2"/>'
        + '<polygon points="85,70 103,88 85,106 67,88" fill="url(#amber)" stroke="#703404" stroke-width="1.2"/>',
    )

    apps["yubioath"] = wrap_svg(
        cast_shadow(64, 114, 34, 5.5)
        + '<rect x="44" y="14" width="40" height="24" rx="2.5" fill="url(#brass)" stroke="#5c3a06" stroke-width="1.2"/>'
        + '<rect x="38" y="38" width="52" height="68" rx="9" fill="url(#emerald)" stroke="#06451a" stroke-width="1.4"/>'
        + '<circle cx="64" cy="74" r="18" fill="url(#brass)" stroke="#5c3a06" stroke-width="1.1"/>'
        + '<path d="M56 66L64 76L72 66M64 76V86" fill="none" stroke="#ffffff" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>',
    )

    apps["cups"] = wrap_svg(
        cast_shadow(64, 114, 46, 6.0)
        + '<rect x="34" y="18" width="60" height="32" rx="3" fill="url(#ivory)" stroke="#556072" stroke-width="1.2"/>'
        + '<rect x="16" y="44" width="96" height="44" rx="8" fill="url(#alu)" stroke="#3e4654" stroke-width="1.4"/>'
        + '<rect x="30" y="74" width="68" height="32" rx="3" fill="url(#ivory)" stroke="#556072" stroke-width="1.2"/>'
        + '<circle cx="96" cy="56" r="4" fill="#32e878"/>',
    )

    apps["preferences-desktop-theme"] = _medal(
        64,
        62,
        46,
        "#4844c8",
        '<path d="M42 66L68 40L82 54L56 80H42Z" fill="#ffffff"/>',
    )

    apps["preferences-desktop-wallpaper"] = wrap_svg(
        cast_shadow(64, 114, 44, 6.0)
        + '<rect x="14" y="20" width="100" height="74" rx="7" fill="url(#alu)" stroke="#3e4654" stroke-width="1.3"/>'
        + '<rect x="20" y="26" width="88" height="62" rx="3" fill="url(#aqua)"/>'
        + '<path d="M20 88L46 56L68 74L84 62L108 88Z" fill="url(#cobalt)"/>'
        + '<circle cx="88" cy="42" r="8" fill="#ffe878"/>'
        + '<rect x="44" y="94" width="40" height="12" rx="3" fill="url(#chrome)" stroke="#3e4654" stroke-width="1"/>',
    )

    nd, nb = glass_orb(
        64,
        62,
        46,
        "#1b86f5",
        '<ellipse cx="64" cy="62" rx="20" ry="44" fill="none" stroke="#ffffff" stroke-opacity="0.6" stroke-width="2"/>'
        '<path d="M20 62H108" stroke="#ffffff" stroke-opacity="0.6" stroke-width="2"/>',
    )
    apps["preferences-system-network"] = wrap_svg(cast_shadow(64, 114, 40, 5.8) + nb, nd)

    # preferences-system-power: standalone faceted 3D brushed-gold & amber lightning bolt
    apps["preferences-system-power"] = wrap_svg(
        cast_shadow(64, 114, 34, 5.5)
        + drop_shape("M74 12L30 68H58L46 112L98 54H68Z", 1.2, 2.5)
        + '<polygon points="74,12 30,68 58,68 46,112 98,54 68,54" fill="url(#amber)" stroke="#703004" stroke-width="1.4" stroke-linejoin="round"/>'
        + '<polygon points="74,12 30,68 58,68 68,54" fill="#ffe46b"/>'
        + '<polygon points="68,54 98,54 46,112" fill="#e07408"/>',
    )

    apps["system-lock-screen"] = _medal(
        64,
        62,
        46,
        "#384862",
        '<path d="M52 56V46A12 12 0 0 1 76 46V56" fill="none" stroke="#ffffff" stroke-width="5.5" stroke-linecap="round"/>'
        '<rect x="44" y="56" width="40" height="30" rx="6" fill="url(#brass)"/>',
    )

    apps["system-log-out"] = _medal(
        64,
        62,
        46,
        "#2b78e4",
        '<path d="M52 40H38V84H52M54 62H86M76 50L88 62L76 74" fill="none" stroke="#ffffff" stroke-width="5.5" stroke-linecap="round" stroke-linejoin="round"/>',
    )

    apps["system-reboot"] = _medal(
        64,
        62,
        46,
        "#18a85a",
        '<path d="M84 52A24 24 0 1 0 84 74" fill="none" stroke="#ffffff" stroke-width="6" stroke-linecap="round"/>'
        '<polygon points="74,40 92,40 88,58" fill="#ffffff"/>',
    )

    apps["system-shutdown"] = _medal(
        64,
        62,
        46,
        "#d82838",
        '<path d="M48 44A24 24 0 1 0 80 44M64 34V62" fill="none" stroke="#ffffff" stroke-width="6.5" stroke-linecap="round"/>',
    )

    # --- Additional B2F flagship / neo-skeuomorphic icons ----------------------

    # akregator: standalone 3D tilted ceramic & sapphire parabolic RSS dish on stepped chrome pedestal
    apps["akregator"] = wrap_svg(
        cast_shadow(64, 114, 40, 5.8)
        # Stepped chrome pedestal & articulated yoke
        + '<ellipse cx="58" cy="103" rx="24" ry="6.5" fill="url(#alu)" stroke="#384050" stroke-width="1.2"/>'
        + '<rect x="50" y="76" width="16" height="26" rx="3" fill="url(#chrome)" stroke="#384050" stroke-width="1.2"/>'
        + '<path d="M42 74L58 82L74 74" fill="none" stroke="url(#gunmetal)" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>'
        # Glossy ivory ceramic parabolic outer dish + deep sapphire inner reflector bowl
        + '<ellipse cx="54" cy="54" rx="35" ry="33" fill="url(#ivory)" stroke="#384560" stroke-width="1.4" transform="rotate(-26 54 54)"/>'
        + '<ellipse cx="56" cy="52" rx="29" ry="25" fill="url(#ak_dish)" stroke="#0c2864" stroke-width="1.2" transform="rotate(-26 56 52)"/>'
        + '<ellipse cx="58" cy="50" rx="18" ry="14" fill="#0d2658" opacity="0.55" transform="rotate(-26 58 50)"/>'
        # Chrome tripod struts, amber feedhorn & fiery tangerine RSS signal waves
        + '<path d="M40 36L77 41M44 66L77 41M68 68L77 41" stroke="url(#chrome)" stroke-width="2.6" stroke-linecap="round"/>'
        + '<circle cx="77" cy="41" r="5" fill="url(#amber)" stroke="#702804" stroke-width="1.1"/>'
        + '<path d="M84 26A16 16 0 0 1 98 44M90 16A26 26 0 0 1 110 42" fill="none" stroke="#ff9624" stroke-width="3.6" stroke-linecap="round"/>',
        lin("ak_dish", [(0, "#3db2ff"), (0.5, "#1568e0"), (1, "#0a2a72")], x1=0, y1=0, x2=1, y2=1),
    )

    # kpatience: standalone fanned antique brushed-gold metallic playing cards
    apps["kpatience"] = wrap_svg(
        cast_shadow(64, 114, 44, 6.0)
        + '<rect x="52" y="24" width="46" height="68" rx="6" fill="url(#obsidian)" stroke="#080a0e" stroke-width="1.3" transform="rotate(24 72 62)"/>'
        + '<rect x="40" y="21" width="46" height="68" rx="6" fill="url(#kp_g1)" stroke="#683e06" stroke-width="1.2" transform="rotate(8 62 60)"/>'
        + '<rect x="26" y="22" width="48" height="70" rx="6.5" fill="#06080c" opacity="0.35" transform="rotate(-11 50 58)"/>'
        + '<rect x="22" y="20" width="48" height="70" rx="6.5" fill="url(#kp_g0)" stroke="#704206" stroke-width="1.3" transform="rotate(-13 46 56)"/>'
        + '<path d="M29 31L63 24M31 41L65 34M33 73L67 66" stroke="#ffffff" stroke-opacity="0.24" stroke-width="1.1"/>'
        + '<polygon points="45,38 56,55 45,72 34,55" fill="url(#crimson)" stroke="#480610" stroke-width="1.1" transform="rotate(-13 45 55)"/>',
        lin("kp_g0", [(0, "#fff4b2"), (0.45, "#e8a62a"), (1, "#a66208")], x1=0, y1=0, x2=1, y2=1)
        + lin("kp_g1", [(0, "#f2cf78"), (0.5, "#cc861c"), (1, "#874d06")], x1=0, y1=0, x2=1, y2=1),
    )

    # foliate: standalone 3D sculpted silver-ivory veined botanical leaf with charcoal underside bevel
    apps["foliate"] = wrap_svg(
        cast_shadow(64, 114, 42, 6.0)
        # Sculpted charcoal botanical stem & 3D drop silhouette for crisp contrast
        + drop_shape("M64 14C78 36 80 56 64 80C48 56 50 36 64 14Z", 1.2, 2.2)
        + '<path d="M64 80C46 64 32 48 22 34C42 38 56 54 64 80Z M64 80C82 64 96 48 106 34C86 38 72 54 64 80Z M64 86C40 78 24 68 14 58C34 56 52 66 64 86Z M64 86C88 78 104 68 114 58C94 56 76 66 64 86Z" fill="#22252c" transform="translate(0 2.5)"/>'
        # Five feathered silver-ivory botanical blades + crisp charcoal ribs
        + '<path d="M64 14C78 36 80 56 64 80C48 56 50 36 64 14Z" fill="url(#ivory)" stroke="#242832" stroke-width="1.2"/>'
        + '<path d="M64 80C46 64 32 48 22 34C42 38 56 54 64 80Z" fill="#e6ebf4" stroke="#242832" stroke-width="1.2"/>'
        + '<path d="M64 80C82 64 96 48 106 34C86 38 72 54 64 80Z" fill="#e6ebf4" stroke="#242832" stroke-width="1.2"/>'
        + '<path d="M64 86C40 78 24 68 14 58C34 56 52 66 64 86Z" fill="#cfd7e6" stroke="#242832" stroke-width="1.2"/>'
        + '<path d="M64 86C88 78 104 68 114 58C94 56 76 66 64 86Z" fill="#cfd7e6" stroke="#242832" stroke-width="1.2"/>'
        + '<path d="M64 88C49 90 38 91 28 87C40 82 52 82 64 88Z M64 88C79 90 90 91 100 87C88 82 76 82 64 88Z" fill="#b8c2d4" stroke="#242832" stroke-width="1.1"/>'
        + '<path d="M64 22V104M64 80L29 41M64 80L99 41M64 86L23 62M64 86L105 62" fill="none" stroke="#303642" stroke-width="2.0" stroke-linecap="round"/>'
        + '<path d="M64 42L58 36M64 42L70 36M64 56L56 49M64 56L72 49" fill="none" stroke="#525b6e" stroke-width="1.2" stroke-linecap="round"/>',
    )

    # knotes: sculpted 3D isometric stacked terracotta & matte-ivory peeling sticky-note pad
    apps["knotes"] = wrap_svg(
        cast_shadow(64, 114, 46, 6.2)
        # Warm terracotta thick sculpted desk pad block + 3D layered sheet edges
        + '<path d="M16 42L84 22L112 68L42 104Z" fill="#6d2912" stroke="#4a1808" stroke-width="1.3" stroke-linejoin="round" transform="translate(0 7)"/>'
        + '<path d="M16 42L84 22L112 68L42 104Z" fill="#a84a28" stroke="#5c220e" stroke-width="1.2" stroke-linejoin="round" transform="translate(0 3.5)"/>'
        + '<path d="M16 42L84 22L112 68L42 104Z" fill="url(#kn_clay)" stroke="#5c220e" stroke-width="1.3" stroke-linejoin="round"/>'
        # Long cast shadow under lifted matte-ivory note sheet + brass tack
        + '<path d="M36 44L84 30L106 66L54 94Z" fill="#3a1204" opacity="0.28"/>'
        + '<path d="M26 42L82 26C92 44 98 54 102 62L46 88C40 74 34 58 26 42Z" fill="url(#ivory)" stroke="#7c321a" stroke-width="1.2" stroke-linejoin="round"/>'
        + '<path d="M40 50L78 39M45 61L83 50M50 72L76 64" stroke="#b89882" stroke-width="2.2" stroke-linecap="round"/>'
        + '<circle cx="54" cy="35" r="5.5" fill="url(#brass)" stroke="#5c3806" stroke-width="1.1"/>',
        lin("kn_clay", [(0, "#d86e46"), (0.55, "#b04c28"), (1, "#7c2e14")]),
    )

    # --- Icons inspired by ref-tw collage (standalone 3D physical objects) --

    # kdf: brushed chrome mechanical speedometer / disk benchmark tachometer gauge
    apps["kdf"] = wrap_svg(
        cast_shadow(64, 114, 42, 6.0)
        + '<circle cx="64" cy="64" r="46" fill="url(#chrome)" stroke="#3e4654" stroke-width="1.4"/>'
        + '<circle cx="64" cy="64" r="39" fill="url(#kdf_bg)" stroke="#0d2252" stroke-width="1.2"/>'
        # Cobalt -> Violet -> Tangerine radial speedometer sweep arc
        + f'<path d="{sector_path(64, 64, 24, 37, 210, 320)}" fill="#1896ff"/>'
        + f'<path d="{sector_path(64, 64, 24, 37, 320, 420)}" fill="#8844ff"/>'
        + f'<path d="{sector_path(64, 64, 24, 37, 420, 495)}" fill="#ff6a28"/>'
        + '<circle cx="64" cy="64" r="24" fill="url(#obsidian)"/>'
        # Chrome needle tilted to fast zone + center hub
        + '<path d="M64 64L84 44" stroke="#ff5238" stroke-width="4.5" stroke-linecap="round"/>'
        + '<circle cx="64" cy="64" r="8" fill="url(#chrome)" stroke="#181c24" stroke-width="1.2"/>'
        + '<ellipse cx="56" cy="36" rx="22" ry="8" fill="url(#sheen)"/>',
        lin("kdf_bg", [(0, "#1c387a"), (1, "#0b1430")]),
    )

    # kfontview: sculpted 3D cream-ivory mechanical keycap with engraved 'Aa' glyph
    apps["kfontview"] = wrap_svg(
        cast_shadow(64, 114, 46, 6.2)
        # Beveled lower keycap skirt
        + '<path d="M16 92L24 26Q26 16 36 16H92Q102 16 104 26L112 92Q112 104 100 104H28Q16 104 16 92Z" fill="url(#kfv_sk)" stroke="#5c6270" stroke-width="1.4" stroke-linejoin="round"/>'
        # Top dished ivory key face
        + '<rect x="26" y="20" width="76" height="66" rx="11" fill="url(#ivory)" stroke="#b4bcc8" stroke-width="1.2"/>'
        + '<path d="M32 22H96" stroke="#ffffff" stroke-width="1.6" stroke-linecap="round"/>'
        # Crisp 'Aa' vector glyph paths (Qt SVG Tiny safe)
        + '<path d="M38 66L49 38L60 66M42 57H56" fill="none" stroke="#323b4d" stroke-width="4.4" stroke-linecap="round" stroke-linejoin="round"/>'
        + '<path d="M71 50C75 47 83 47 85 52V66M85 57H75A5 4.8 0 1 0 85 63" fill="none" stroke="#323b4d" stroke-width="4.0" stroke-linecap="round" stroke-linejoin="round"/>',
        lin("kfv_sk", [(0, "#e2e6ee"), (0.6, "#bbc2ce"), (1, "#8d95a3")]),
    )

    # digikam: tilted warm ivory-and-walnut gallery photo frame with archival sepia mountain print
    apps["digikam"] = wrap_svg(
        cast_shadow(64, 114, 44, 6.0)
        + '<g transform="rotate(-4 64 62)">'
        + '<rect x="16" y="20" width="96" height="84" rx="7" fill="url(#ivory)" stroke="#685e50" stroke-width="1.4"/>'
        + '<rect x="25" y="29" width="78" height="58" rx="3" fill="url(#dk_sky)" stroke="#7a6854" stroke-width="1.1"/>'
        + '<circle cx="84" cy="44" r="7" fill="#fff2d2" opacity="0.85"/>'
        + '<polygon points="25,87 52,50 74,87" fill="#6b523d"/>'
        + '<polygon points="56,87 79,56 103,87" fill="#4e3a29"/>'
        + '<polygon points="43,62 52,50 61,62 52,59" fill="#efe2cf"/>'
        + '</g>',
        lin("dk_sky", [(0, "#e6d2b6"), (0.6, "#c8aa86"), (1, "#9c7c58")]),
    )

    # filezilla: sculpted glossy gold-yellow aviator duck with cobalt helmet & chrome goggles
    apps["filezilla"] = wrap_svg(
        cast_shadow(64, 114, 40, 5.8)
        + '<circle cx="64" cy="68" r="38" fill="url(#fz_body)" stroke="#8c5404" stroke-width="1.4"/>'
        # Blue aviator cap helmet
        + '<path d="M26 60A38 38 0 0 1 102 60C92 48 36 48 26 60Z" fill="url(#cobalt)" stroke="#081f52" stroke-width="1.3"/>'
        + '<circle cx="48" cy="52" r="10" fill="url(#chrome)" stroke="#3e4654" stroke-width="1.2"/>'
        + '<circle cx="80" cy="52" r="10" fill="url(#chrome)" stroke="#3e4654" stroke-width="1.2"/>'
        + '<circle cx="48" cy="52" r="6" fill="url(#aqua)"/><circle cx="80" cy="52" r="6" fill="url(#aqua)"/>'
        # Glossy eyes & sculpted tangerine duck bill
        + '<circle cx="48" cy="68" r="4.5" fill="#181c24"/><circle cx="80" cy="68" r="4.5" fill="#181c24"/>'
        + '<ellipse cx="64" cy="83" rx="22" ry="11" fill="url(#amber)" stroke="#702c04" stroke-width="1.3"/>'
        + '<path d="M48 82C56 87 72 87 80 82" fill="none" stroke="#702c04" stroke-width="1.4"/>',
        lin("fz_body", [(0, "#fff078"), (0.55, "#ffc226"), (1, "#d47c08")]),
    )

    # pdfarranger: folded crimson-coral glossy origami PDF document with ivory inside fold
    apps["pdfarranger"] = wrap_svg(
        cast_shadow(64, 114, 42, 6.0)
        + '<path d="M26 16H78L102 40V108H26Z" fill="url(#ivory)" stroke="#5c2028" stroke-width="1.3" stroke-linejoin="round"/>'
        + '<path d="M78 16V40H102Z" fill="#d8ccd0" stroke="#5c2028" stroke-width="1.1" stroke-linejoin="round"/>'
        + '<path d="M26 48H102V108H26Z" fill="url(#crimson)" stroke="#520610" stroke-width="1.3" stroke-linejoin="round"/>'
        + '<path d="M40 78C48 56 66 56 76 76C82 88 70 96 58 86C48 78 44 64 60 56" fill="none" stroke="#ffffff" stroke-width="4.5" stroke-linecap="round"/>',
    )

    # marble: faceted coral-amber-rose 3D geodesic sphere tilted on brushed brass desk meridian
    apps["marble"] = wrap_svg(
        cast_shadow(64, 114, 38, 5.8)
        + '<path d="M36 98H92M64 98V106M48 106H80" stroke="url(#brass)" stroke-width="5" stroke-linecap="round"/>'
        + '<path d="M64 16A46 46 0 0 1 64 98" fill="none" stroke="url(#brass)" stroke-width="5" stroke-linecap="round"/>'
        + '<circle cx="62" cy="57" r="38" fill="url(#mb_g)" stroke="#681838" stroke-width="1.4"/>'
        + '<path d="M32 38Q62 46 94 38M25 57Q62 67 99 57M32 76Q62 84 94 76" fill="none" stroke="#ffffff" stroke-opacity="0.38" stroke-width="2.2"/>'
        + '<ellipse cx="62" cy="57" rx="18" ry="38" fill="none" stroke="#ffffff" stroke-opacity="0.35" stroke-width="2"/>'
        + '<ellipse cx="52" cy="36" rx="16" ry="7" fill="url(#sheen)"/>',
        lin("mb_g", [(0, "#ffd268"), (0.35, "#ff7854"), (0.7, "#e8347c"), (1, "#7c1858")], x1=0, y1=0, x2=1, y2=1),
    )

    # meld: three overlapping stepped frosted mint-sage-emerald comparison cards
    apps["meld"] = wrap_svg(
        cast_shadow(64, 114, 44, 6.0)
        + '<rect x="52" y="20" width="54" height="74" rx="10" fill="#a8ccb4" stroke="#366248" stroke-width="1.2" opacity="0.65"/>'
        + '<rect x="34" y="26" width="54" height="74" rx="10" fill="#68b482" stroke="#184c2c" stroke-width="1.2" opacity="0.82"/>'
        + '<rect x="16" y="32" width="54" height="74" rx="10" fill="url(#emerald)" stroke="#08421a" stroke-width="1.4"/>'
        + '<path d="M26 52H60M26 66H52M26 80H58" stroke="#ffffff" stroke-opacity="0.78" stroke-width="4" stroke-linecap="round"/>',
    )

    return apps
