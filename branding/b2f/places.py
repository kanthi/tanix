"""B2F (Back to Future) Places icons (24 canonical places).

Provides both:
  1. Rich 128x128 hero SVGs (scalable, 32, 48, 64, 128, 256)
  2. Pixel-snapped 16x16 and 22x22 small-LOD SVGs for sharp sidebars, menus,
     and Dolphin compact views.
"""
from materials import (
    cast_shadow,
    drop_shape,
    enamel_grad,
    folder_small,
    lin,
    rad,
    sculpted_folder,
    star_pts,
    wrap_svg,
)


def _embossed(path_d, dx=0, dy=1.4, fill="url(#ivory)", stroke="#082452"):
    """Embossed / sculpted 3D badge on a folder front."""
    return (
        f'<path d="{path_d}" fill="#04193d" opacity="0.45" transform="translate(0 {dy:.1f})"/>'
        f'<path d="{path_d}" fill="{fill}" stroke="{stroke}" stroke-opacity="0.48" stroke-width="1.1" stroke-linejoin="round"/>'
    )


def _trash_hero(full=False):
    """Translucent frosted glass wastebasket (inspired by the dock reference)."""
    defs = (
        lin(
            "gl_body",
            [
                (0, "#ffffff", 0.58),
                (0.22, "#d8f0ff", 0.42),
                (0.55, "#8cb8dc", 0.30),
                (0.82, "#c8e4f8", 0.46),
                (1, "#6b93b8", 0.55),
            ],
            x1=0,
            y1=0,
            x2=1,
            y2=0,
        )
        + lin(
            "gl_rim",
            [
                (0, "#ffffff", 0.92),
                (0.45, "#cfe8fa", 0.72),
                (1, "#8aaec9", 0.78),
            ],
            x1=0,
            y1=0,
            x2=1,
            y2=0,
        )
        + lin("gl_hi", [(0, "#ffffff", 0.75), (1, "#ffffff", 0.0)], x1=0, y1=0, x2=1, y2=0)
        + lin("gl_in", [(0, "#46688a", 0.48), (1, "#1e324a", 0.22)])
        + lin("p_red", [(0, "#ff7878"), (1, "#c82333")])
        + lin("p_blue", [(0, "#70c8ff"), (1, "#1a6ad4")])
        + lin("p_gold", [(0, "#ffe87a"), (1, "#e89818")])
    )
    trash_contents = ""
    if full:
        trash_contents = (
            # Crumpled colorful papers & folded sheets inside upper glass basket
            '<path d="M36 32L48 16L62 24L54 44L34 40Z" fill="url(#ivory)" stroke="#5b6572" stroke-opacity="0.45" stroke-width="1"/>'
            '<path d="M56 26L72 13L88 26L78 44L56 42Z" fill="url(#p_blue)" stroke="#144480" stroke-opacity="0.45" stroke-width="1"/>'
            '<path d="M48 29L64 19L74 34L60 46L44 38Z" fill="url(#p_gold)" stroke="#8c540a" stroke-opacity="0.45" stroke-width="1"/>'
            '<path d="M74 28L92 20L96 36L82 46L70 38Z" fill="url(#p_red)" stroke="#7a101c" stroke-opacity="0.45" stroke-width="1"/>'
            '<path d="M32 34L44 26L56 36L48 48L32 42Z" fill="url(#ivory)" stroke="#626a75" stroke-opacity="0.4" stroke-width="0.9"/>'
        )
    # Tapered glass vessel
    body = (
        cast_shadow(64, 114, 34, 6.0)
        # Inner cavity ellipse
        + '<ellipse cx="64" cy="31" rx="34" ry="8.5" fill="url(#gl_in)" stroke="#ffffff" stroke-opacity="0.55" stroke-width="1.2"/>'
        + trash_contents
        # Front glass wall
        + '<path d="M30 31L37 104A27 7 0 0 0 91 104L98 31A34 8.5 0 0 1 30 31Z" '
        + 'fill="url(#gl_body)" stroke="#4c6b8a" stroke-opacity="0.55" stroke-width="1.2" stroke-linejoin="round"/>'
        # Vertical specular glass streaks
        + '<path d="M37 37L42 103L49 105L45 38Z" fill="url(#gl_hi)" opacity="0.65"/>'
        + '<path d="M76 38L73 105L78 104L82 37Z" fill="#ffffff" opacity="0.28"/>'
        # Bottom thick glass base
        + '<path d="M37 101A27 6.5 0 0 0 91 101L90.5 105A26.5 6.8 0 0 1 37.5 105Z" fill="#d9eeff" opacity="0.65"/>'
        + '<ellipse cx="64" cy="104" rx="27" ry="6.2" fill="none" stroke="#ffffff" stroke-opacity="0.5" stroke-width="1.1"/>'
        # Crisp bright glass top rim
        + '<path d="M30 31A34 8.5 0 0 0 98 31A34 8.5 0 0 0 30 31Z" fill="none" stroke="url(#gl_rim)" stroke-width="2.2"/>'
        + '<path d="M33 34A31 7 0 0 0 95 34" fill="none" stroke="#ffffff" stroke-opacity="0.72" stroke-width="1.2"/>'
    )
    return wrap_svg(body, defs)


def _trash_small(size, full=False):
    """Pixel-snapped small glass wastebasket for 16x16 and 22x22."""
    if size == 16:
        defs = lin("gb", [(0, "#e6f4ff", 0.8), (0.5, "#9ec4e2", 0.55), (1, "#cce8ff", 0.8)], x1=0, y1=0, x2=1, y2=0)
        papers = (
            '<path d="M4 3L7 1.5L10 3.5L12 2L13 4.5H3.5Z" fill="#ffcf54" stroke="#7a4c0a" stroke-width="0.7"/>'
            '<path d="M6.5 4L9 2L11 4.5H6Z" fill="#46a6ff" stroke="#0d4282" stroke-width="0.6"/>'
            if full
            else ""
        )
        body = (
            papers
            + '<ellipse cx="8" cy="4" rx="5" ry="1.5" fill="#4a6c8e" stroke="#ffffff" stroke-width="0.8"/>'
            + '<path d="M3 4L4.2 14Q8 15.3 11.8 14L13 4Q8 5.2 3 4Z" fill="url(#gb)" stroke="#3b5a78" stroke-width="1"/>'
            + '<path d="M5 5.5L5.8 13" stroke="#ffffff" stroke-opacity="0.7" stroke-width="1"/>'
        )
        return wrap_svg(body, defs, size=16)
    defs = lin("gb", [(0, "#eff8ff", 0.85), (0.5, "#9ec4e2", 0.55), (1, "#d8efff", 0.85)], x1=0, y1=0, x2=1, y2=0)
    papers = (
        '<path d="M5.5 4.5L9 2L12.5 4.5L15.5 2.5L17 5.5H5Z" fill="#ffd257" stroke="#7a4c0a" stroke-width="0.8"/>'
        '<path d="M9 5L12 2.5L15 5.5H8.5Z" fill="#4aaaff" stroke="#0d4282" stroke-width="0.8"/>'
        if full
        else ""
    )
    body = (
        papers
        + '<ellipse cx="11" cy="5.5" rx="6.8" ry="2" fill="#496b8c" stroke="#ffffff" stroke-width="0.9"/>'
        + '<path d="M4.2 5.5L5.8 19.2Q11 21 16.2 19.2L17.8 5.5Q11 7.2 4.2 5.5Z" fill="url(#gb)" stroke="#375674" stroke-width="1.1"/>'
        + '<path d="M6.5 7.5L7.6 18" stroke="#ffffff" stroke-opacity="0.72" stroke-width="1.2"/>'
    )
    return wrap_svg(body, defs, size=22)


def _drive_harddisk_hero():
    """Machined brushed-aluminum desktop hard drive chassis with glowing status LED."""
    defs = (
        lin("hd_top", [(0, "#f5f7fb"), (0.5, "#d8dfe8"), (1, "#aeb7c4")])
        + lin("hd_front", [(0, "#757e8c"), (0.4, "#4b525e"), (1, "#2a2e36")])
        + lin("hd_slot", [(0, "#101318"), (1, "#262c35")])
    )
    top_d = "M22 44L34 26H94L106 44Z"
    body = (
        cast_shadow(64, 108, 46, 6.2)
        + '<path d="M16 44H112L108 100Q107 104 102 104H26Q21 104 20 100Z" fill="#000" opacity="0.22" transform="translate(0 2.5)"/>'
        # Top angled brushed aluminum lid
        + f'<path d="{top_d}" fill="url(#hd_top)" stroke="#434b57" stroke-opacity="0.55" stroke-width="1.2" stroke-linejoin="round"/>'
        + '<path d="M35 27.5H93" stroke="#ffffff" stroke-opacity="0.85" stroke-width="1.3"/>'
        # Subtle platter emboss ring on top
        + '<ellipse cx="64" cy="35" rx="22" ry="5" fill="none" stroke="#9aa4b4" stroke-opacity="0.45" stroke-width="1.1"/>'
        # Front brushed metallic faceplate
        + '<rect x="16" y="44" width="96" height="54" rx="7" fill="url(#alu)" stroke="#3d4552" stroke-opacity="0.65" stroke-width="1.3"/>'
        + '<path d="M22 45.5H106" stroke="#ffffff" stroke-opacity="0.82" stroke-width="1.5" stroke-linecap="round"/>'
        # Dark recessed drive bezel at bottom
        + '<rect x="21" y="72" width="86" height="20" rx="4" fill="url(#hd_front)" stroke="#181c22" stroke-width="1.1"/>'
        + '<rect x="26" y="79" width="56" height="5" rx="2.5" fill="url(#hd_slot)"/>'
        # Glowing cyan/aqua activity LED
        + '<circle cx="95" cy="81.5" r="5" fill="#1898f8" opacity="0.32"/>'
        + '<circle cx="95" cy="81.5" r="3.2" fill="#5ce2ff" stroke="#0c4c7c" stroke-width="0.9"/>'
        + '<circle cx="94.2" cy="80.6" r="1.1" fill="#ffffff"/>'
        # Corner screws
        + ''.join(f'<circle cx="{x}" cy="{y}" r="2.1" fill="url(#chrome)" stroke="#555e6b" stroke-width="0.7"/>' for x, y in ((24, 51), (104, 51)))
    )
    return wrap_svg(body, defs)


def _drive_usb_hero():
    """Machined brushed-aluminum & glossy blue USB flash drive in 3/4 view."""
    defs = lin("usb_b", [(0, "#70cfff"), (0.45, "#2080e8"), (1, "#0b3d8c")])
    body = (
        cast_shadow(64, 114, 28, 5.2)
        # USB-A metal plug at top
        + '<rect x="44" y="14" width="40" height="24" rx="2.5" fill="url(#chrome)" stroke="#485260" stroke-width="1.2"/>'
        + '<rect x="50" y="20" width="9" height="7" rx="1" fill="#2c323c"/>'
        + '<rect x="69" y="20" width="9" height="7" rx="1" fill="#2c323c"/>'
        + '<path d="M46 15.5H82" stroke="#ffffff" stroke-opacity="0.85" stroke-width="1.2"/>'
        # Aluminum collar
        + '<rect x="37" y="36" width="54" height="10" rx="3" fill="url(#alu)" stroke="#3e4654" stroke-width="1.2"/>'
        # Glossy blue body
        + '<rect x="38" y="45" width="52" height="63" rx="10" fill="url(#usb_b)" stroke="#082452" stroke-opacity="0.65" stroke-width="1.3"/>'
        + '<path d="M46 47H82" stroke="#ffffff" stroke-opacity="0.6" stroke-width="1.4" stroke-linecap="round"/>'
        # Trident USB symbol
        + '<path d="M64 89V59M64 59L59 64M64 59L69 64M64 78C56 77 54 73 54 69M64 73C72 72 74 68 74 65" '
        + 'fill="none" stroke="#ffffff" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/>'
        + '<circle cx="64" cy="91" r="3.5" fill="#ffffff"/>'
        + '<circle cx="54" cy="68" r="2.5" fill="#ffffff"/>'
        + '<rect x="71.5" y="62.5" width="5" height="5" rx="1" fill="#ffffff"/>'
    )
    return wrap_svg(body, defs)


def _drive_optical_hero():
    """Iridescent metallic optical disc (CD/DVD) with prismatic rainbow sheen."""
    defs = (
        rad("disc_base", [(0, "#ffffff"), (0.55, "#dde4ef"), (0.88, "#bcc6d6"), (1, "#8d97a8")], cx=0.38, cy=0.35, r=0.65)
        + lin("prism1", [(0, "#66e8ff", 0.52), (0.5, "#ff7ae2", 0.36), (1, "#ffeb66", 0.45)], x1=0, y1=0, x2=1, y2=1)
        + lin("prism2", [(0, "#7aff98", 0.42), (0.5, "#ffffff", 0.0), (1, "#7094ff", 0.42)], x1=1, y1=0, x2=0, y2=1)
    )
    body = (
        cast_shadow(64, 114, 42, 6.0)
        + '<circle cx="64" cy="62" r="48" fill="url(#disc_base)" stroke="#5b6678" stroke-width="1.3"/>'
        # Rainbow diffraction cones
        + '<path d="M64 62L28 30A47 47 0 0 1 64 15Z" fill="url(#prism1)"/>'
        + '<path d="M64 62L100 94A47 47 0 0 1 64 109Z" fill="url(#prism1)"/>'
        + '<path d="M64 62L98 28A47 47 0 0 1 111 62Z" fill="url(#prism2)"/>'
        + '<path d="M64 62L30 96A47 47 0 0 1 17 62Z" fill="url(#prism2)"/>'
        # Inner clamping ring & transparent center hub
        + '<circle cx="64" cy="62" r="19" fill="#eef3f8" fill-opacity="0.72" stroke="#9aa6b8" stroke-width="1.2"/>'
        + '<circle cx="64" cy="62" r="12" fill="#d8e1ec" fill-opacity="0.5" stroke="#ffffff" stroke-width="1.2"/>'
        + '<circle cx="64" cy="62" r="7.5" fill="#1e2838" fill-opacity="0.22" stroke="#5a6678" stroke-width="1.2"/>'
        + '<path d="M24 38A46 46 0 0 1 92 24" fill="none" stroke="#ffffff" stroke-opacity="0.72" stroke-width="2.2" stroke-linecap="round"/>'
    )
    return wrap_svg(body, defs)


def _network_server_hero():
    """Stacked brushed-aluminum rack/server chassis + glowing aqua globe."""
    defs = lin("srv_led", [(0, "#90ffbe"), (1, "#18b85a")])
    body = (
        cast_shadow(64, 114, 44, 6.0)
        # Rack chassis stack
        + ''.join(
            f'<rect x="18" y="{y}" width="92" height="24" rx="5" fill="url(#alu)" stroke="#3e4652" stroke-width="1.2"/>'
            f'<path d="M22 {y+1.8}H106" stroke="#fff" stroke-opacity="0.8" stroke-width="1.2"/>'
            f'<rect x="25" y="{y+8}" width="46" height="8" rx="2" fill="url(#gunmetal)"/>'
            f'<circle cx="84" cy="{y+12}" r="3" fill="url(#srv_led)" stroke="#0d5228" stroke-width="0.8"/>'
            f'<circle cx="96" cy="{y+12}" r="3" fill="#4dc4ff" stroke="#0d4a7a" stroke-width="0.8"/>'
            for y in (22, 49, 76)
        )
        # Small glowing aqua network globe overlapping lower-right
        + '<circle cx="94" cy="90" r="21" fill="url(#aqua)" stroke="#09295c" stroke-width="1.3"/>'
        + '<ellipse cx="94" cy="90" rx="9.5" ry="20" fill="none" stroke="#ffffff" stroke-opacity="0.65" stroke-width="1.4"/>'
        + '<path d="M74 90H114M77 81H111M77 99H111" fill="none" stroke="#ffffff" stroke-opacity="0.6" stroke-width="1.3"/>'
        + '<ellipse cx="89" cy="81" rx="10" ry="4.5" fill="#ffffff" opacity="0.38"/>'
    )
    return wrap_svg(body, defs)


def build_places():
    """Return dict of {name: (hero_svg, small_16_svg, small_22_svg)} for all 24 ALL_PLACES."""
    out = {}

    def add_folder(name, badge_hero="", badge_16="", badge_22="", **palette):
        defs, hero = sculpted_folder(badge_hero, **palette)
        s16 = folder_small(16, badge_16)
        s22 = folder_small(22, badge_22)
        out[name] = (wrap_svg(hero, defs), s16, s22)

    # Base folder
    add_folder("folder")

    # Home
    add_folder(
        "user-home",
        badge_hero=_embossed("M64 53L41 72H47V89H58V77H70V89H81V72H87Z"),
        badge_16='<path d="M8 7.5L4.2 10.5H5.5V13H7.2V11H8.8V13H10.5V10.5H11.8Z" fill="#ffffff"/>',
        badge_22='<path d="M11 9.5L6.5 13H8V17H10.2V14H11.8V17H14V13H15.5Z" fill="#ffffff"/>',
    )

    # Desktop (mini sculpted cinema display on folder / standalone monitor)
    dt_defs = lin("dt_scr", [(0, "#5ad4ff"), (0.45, "#1a72de"), (1, "#0a2a6e")])
    dt_hero = (
        cast_shadow(64, 113, 36, 5.5)
        + '<path d="M52 88H76L80 105H48Z" fill="url(#alu)" stroke="#4a5360" stroke-width="1.2"/>'
        + '<rect x="40" y="103" width="48" height="6" rx="3" fill="url(#chrome)" stroke="#4a5360" stroke-width="1.1"/>'
        + '<rect x="14" y="20" width="100" height="72" rx="7" fill="url(#alu)" stroke="#3e4654" stroke-width="1.4"/>'
        + '<rect x="20" y="26" width="88" height="58" rx="3" fill="url(#dt_scr)" stroke="#0a1c42" stroke-width="1.2"/>'
        + '<rect x="20" y="26" width="88" height="6" fill="#ffffff" opacity="0.72"/>'
        + '<rect x="44" y="75" width="40" height="7" rx="2.5" fill="#ffffff" opacity="0.55"/>'
        + '<path d="M22 27L66 27L42 82H22Z" fill="#ffffff" opacity="0.14"/>'
    )
    dt_16 = (
        '<rect x="1.5" y="2.5" width="13" height="9" rx="1.5" fill="#2c82e0" stroke="#182a4a" stroke-width="1"/>'
        '<path d="M6 12H10L11 14H5Z" fill="#c2cad6" stroke="#3c4452" stroke-width="0.9"/>'
    )
    dt_22 = (
        '<rect x="2" y="3" width="18" height="12.5" rx="2" fill="#2c82e0" stroke="#182a4a" stroke-width="1.1"/>'
        '<rect x="3.5" y="4.5" width="15" height="9.5" fill="#52b8ff"/>'
        '<path d="M8.5 16H13.5L15 19H7Z" fill="#cfd6e2" stroke="#3c4452" stroke-width="1"/>'
    )
    out["user-desktop"] = (wrap_svg(dt_hero, dt_defs), wrap_svg(dt_16, size=16), wrap_svg(dt_22, size=22))

    # Documents
    add_folder(
        "folder-documents",
        badge_hero=_embossed("M48 53H70L80 63V91H48Z")
        + '<path d="M70 53V63H80Z" fill="#c8d4e6"/>'
        + '<path d="M54 69H74M54 75H74M54 81H68" stroke="#2260b8" stroke-width="2" stroke-linecap="round"/>',
        badge_16='<rect x="5" y="7" width="6" height="5.5" rx="0.7" fill="#ffffff"/>',
        badge_22='<path d="M7.5 9.5H12.5L14.5 11.5V16.5H7.5Z" fill="#ffffff"/>',
    )

    # Downloads
    add_folder(
        "folder-downloads",
        badge_hero=_embossed("M58 52H70V71H80L64 89L48 71H58Z"),
        badge_16='<path d="M6.8 6.5H9.2V9.5H11L8 12.8L5 9.5H6.8Z" fill="#ffffff"/>',
        badge_22='<path d="M9.5 9H12.5V13H15L11 17L7 13H9.5Z" fill="#ffffff"/>',
    )

    # Music
    add_folder(
        "folder-music",
        badge_hero=_embossed("M56 56L79 52V78A5.5 5.5 0 1 1 74 73V61L60 63.5V81A5.5 5.5 0 1 1 55 76V56Z"),
        badge_16='<path d="M7 7.5L11.5 6.8V11.2A1.4 1.4 0 1 1 10.2 10V8.2L8 8.6V11.8A1.4 1.4 0 1 1 6.8 10.6Z" fill="#ffffff"/>',
        badge_22='<path d="M9 10L15 9V14.8A1.8 1.8 0 1 1 13.4 13.2V10.8L10.4 11.4V15.5A1.8 1.8 0 1 1 8.8 14Z" fill="#ffffff"/>',
    )

    # Pictures
    add_folder(
        "folder-pictures",
        badge_hero=_embossed("M43 56H85V88H43Z")
        + '<path d="M47 84L57 71L66 80L73 74L81 84Z" fill="#2c7ce0"/>'
        + '<circle cx="74" cy="64" r="3.6" fill="#f5a623"/>',
        badge_16='<rect x="4.5" y="7.2" width="7" height="5" rx="0.8" fill="#ffffff"/>',
        badge_22='<rect x="6.5" y="9.5" width="9" height="7" rx="1" fill="#ffffff"/>',
    )

    # Videos
    add_folder(
        "folder-videos",
        badge_hero=_embossed("M44 55H84V88H44Z")
        + '<path d="M58 63L74 71.5L58 80Z" fill="#1860c4"/>'
        + ''.join(f'<rect x="46" y="{y}" width="4" height="4" rx="0.8" fill="#1860c4"/>' for y in (58, 66, 74, 82))
        + ''.join(f'<rect x="78" y="{y}" width="4" height="4" rx="0.8" fill="#1860c4"/>' for y in (58, 66, 74, 82)),
        badge_16='<path d="M6.2 7.2L10.8 9.8L6.2 12.4Z" fill="#ffffff"/>',
        badge_22='<path d="M8.5 9.8L14.8 13L8.5 16.2Z" fill="#ffffff"/>',
    )

    # Development
    add_folder(
        "folder-development",
        badge_hero=_embossed("M53 60L40 72L53 84L57 80L48 72L57 64Z M75 60L88 72L75 84L71 80L80 72L71 64Z M67 57L58 87L62 88L71 58Z"),
        badge_16='<path d="M6.5 7.5L4 9.8L6.5 12.1M9.5 7.5L12 9.8L9.5 12.1" fill="none" stroke="#fff" stroke-width="1.4" stroke-linecap="round"/>',
        badge_22='<path d="M8.8 10L5.5 13L8.8 16M13.2 10L16.5 13L13.2 16" fill="none" stroke="#fff" stroke-width="1.8" stroke-linecap="round"/>',
    )

    # Public share
    add_folder(
        "folder-publicshare",
        badge_hero=_embossed("M56 64A6 6 0 1 1 56 52A6 6 0 1 1 56 64Z M73 66A5.2 5.2 0 1 1 73 55.6A5.2 5.2 0 1 1 73 66Z M43 85C43 76 49 71 56 71C63 71 69 76 69 85Z M68 85C68 78 72 73 78 73C83 73 86 77 86 85Z"),
        badge_16='<circle cx="8" cy="8.5" r="1.8" fill="#fff"/><path d="M4.8 12.8C4.8 11 11.2 11 11.2 12.8Z" fill="#fff"/>',
        badge_22='<circle cx="11" cy="11.2" r="2.2" fill="#fff"/><path d="M6.8 16.8C6.8 14.2 15.2 14.2 15.2 16.8Z" fill="#fff"/>',
    )

    # Templates
    add_folder(
        "folder-templates",
        badge_hero=_embossed("M46 86L82 54V86Z") + '<path d="M63 80H76V67Z" fill="#1862c8"/>',
        badge_16='<path d="M4.5 12.5L11.5 6.5V12.5Z" fill="#ffffff"/>',
        badge_22='<path d="M6.5 16.5L15.5 9V16.5Z" fill="#ffffff"/>',
    )

    # Cloud
    add_folder(
        "folder-cloud",
        badge_hero=_embossed("M46 82H83A9 9 0 0 0 85 64A13 13 0 0 0 60 60A10 10 0 0 0 46 82Z"),
        badge_16='<path d="M4.8 12.2H11.5A2 2 0 0 0 11.8 8.2A2.8 2.8 0 0 0 6.5 7.6A2.2 2.2 0 0 0 4.8 12.2Z" fill="#ffffff"/>',
        badge_22='<path d="M6.8 16H15.8A2.6 2.6 0 0 0 16.2 10.8A3.8 3.8 0 0 0 9 10A2.8 2.8 0 0 0 6.8 16Z" fill="#ffffff"/>',
    )

    # Favorites
    add_folder(
        "folder-favorites",
        badge_hero=_embossed(star_pts(64, 72, 19, 8.2), fill="url(#brass)", stroke="#6b4808"),
        badge_16=f'<path d="{star_pts(8, 9.8, 3.3, 1.4)}" fill="#ffe066"/>',
        badge_22=f'<path d="{star_pts(11, 13, 4.4, 1.9)}" fill="#ffe066"/>',
    )

    # Recent
    add_folder(
        "folder-recent",
        badge_hero=_embossed("M64 53A19 19 0 1 1 63.9 53Z")
        + '<path d="M64 61V72L72 77" fill="none" stroke="#1860c4" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>',
        badge_16='<circle cx="8" cy="9.8" r="2.8" fill="#ffffff"/><path d="M8 8.2V10L9.4 10.8" stroke="#1558b8" stroke-width="1"/>',
        badge_22='<circle cx="11" cy="13" r="3.8" fill="#ffffff"/><path d="M11 10.8V13.2L12.8 14.4" stroke="#1558b8" stroke-width="1.2"/>',
    )

    # Games
    add_folder(
        "folder-games",
        badge_hero=_embossed("M46 62H82A8 8 0 0 1 88 72L84 85A5 5 0 0 1 76 86L70 79H58L52 86A5 5 0 0 1 44 85L40 72A8 8 0 0 1 46 62Z")
        + '<path d="M49 71H57M53 67V75" stroke="#1860c4" stroke-width="2.4" stroke-linecap="round"/>'
        + '<circle cx="75" cy="69" r="2" fill="#e0303c"/><circle cx="80" cy="73" r="2" fill="#1aa850"/>',
        badge_16='<rect x="4.2" y="8" width="7.6" height="4" rx="1.6" fill="#ffffff"/>',
        badge_22='<rect x="6" y="10.8" width="10" height="5.2" rx="2.2" fill="#ffffff"/>',
    )

    # Locked
    add_folder(
        "folder-locked",
        front_top="#7d90aa",
        front_mid="#4d5d73",
        front_bot="#293444",
        back_top="#6a7b94",
        back_bot="#344052",
        badge_hero='<path d="M55 66V60A9 9 0 0 1 73 60V66" fill="none" stroke="url(#chrome)" stroke-width="4.5" stroke-linecap="round"/>'
        + '<rect x="50" y="66" width="28" height="22" rx="4" fill="url(#brass)" stroke="#5c3e08" stroke-width="1.2"/>'
        + '<circle cx="64" cy="75" r="2.8" fill="#3a2504"/><path d="M62.5 76H65.5L66.5 83H61.5Z" fill="#3a2504"/>',
        badge_16='<rect x="5.5" y="8.5" width="5" height="4" rx="0.7" fill="#ffd257"/><path d="M6.5 8.5V7A1.5 1.5 0 0 1 9.5 7V8.5" fill="none" stroke="#ffffff" stroke-width="1"/>',
        badge_22='<rect x="7.8" y="11.5" width="6.4" height="5" rx="0.9" fill="#ffd257"/><path d="M9 11.5V9.5A2 2 0 0 1 13 9.5V11.5" fill="none" stroke="#ffffff" stroke-width="1.2"/>',
    )

    # Root
    add_folder(
        "folder-root",
        front_top="#ff907a",
        front_mid="#d93838",
        front_bot="#8c161c",
        back_top="#e6645a",
        back_bot="#9e1c24",
        badge_hero=_embossed("M71 54L56 89H62L77 54Z"),
        badge_16='<path d="M9.5 6.8L6.5 12.8" stroke="#ffffff" stroke-width="1.6" stroke-linecap="round"/>',
        badge_22='<path d="M13 9.2L9 17" stroke="#ffffff" stroke-width="2" stroke-linecap="round"/>',
    )

    # Remote
    add_folder(
        "folder-remote",
        badge_hero=_embossed("M64 53A18 18 0 1 1 63.9 53Z")
        + '<ellipse cx="64" cy="71" rx="8" ry="17" fill="none" stroke="#1860c4" stroke-width="2"/>'
        + '<path d="M47 71H81M49 63H79M49 79H79" fill="none" stroke="#1860c4" stroke-width="1.8"/>',
        badge_16='<circle cx="8" cy="9.8" r="2.8" fill="#ffffff"/>',
        badge_22='<circle cx="11" cy="13" r="3.8" fill="#ffffff"/><path d="M7.5 13H14.5" stroke="#1860c4" stroke-width="1"/>',
    )

    # Network server
    ns_16 = (
        '<rect x="2" y="2.5" width="12" height="4" rx="1" fill="#c6d0dc" stroke="#36404e" stroke-width="0.9"/>'
        '<rect x="2" y="8" width="12" height="4" rx="1" fill="#c6d0dc" stroke="#36404e" stroke-width="0.9"/>'
        '<circle cx="11" cy="12" r="3" fill="#2290f0" stroke="#0b2f64" stroke-width="0.9"/>'
    )
    ns_22 = (
        '<rect x="2.5" y="3" width="17" height="5" rx="1.2" fill="#d0dae6" stroke="#36404e" stroke-width="1"/>'
        '<rect x="2.5" y="9.5" width="17" height="5" rx="1.2" fill="#d0dae6" stroke="#36404e" stroke-width="1"/>'
        '<circle cx="15" cy="16.5" r="4" fill="#2696f8" stroke="#0b2f64" stroke-width="1"/>'
    )
    out["network-server"] = (_network_server_hero(), wrap_svg(ns_16, size=16), wrap_svg(ns_22, size=22))

    # Harddisk
    hd_16 = (
        '<rect x="2" y="4" width="12" height="9" rx="1.5" fill="#c8d0dc" stroke="#38404e" stroke-width="1"/>'
        '<rect x="3.5" y="9.5" width="9" height="2" fill="#2a303a"/>'
        '<circle cx="11.5" cy="10.5" r="0.9" fill="#46c8ff"/>'
    )
    hd_22 = (
        '<rect x="2.5" y="5.5" width="17" height="12" rx="2" fill="#d2dae6" stroke="#38404e" stroke-width="1.1"/>'
        '<rect x="4" y="13" width="14" height="3" rx="0.8" fill="#2b313c"/>'
        '<circle cx="15.5" cy="14.5" r="1.2" fill="#46d0ff"/>'
    )
    out["drive-harddisk"] = (_drive_harddisk_hero(), wrap_svg(hd_16, size=16), wrap_svg(hd_22, size=22))

    # USB drive
    usb_16 = (
        '<rect x="5" y="1.5" width="6" height="4" fill="#cfd6e0" stroke="#3e4652" stroke-width="1"/>'
        '<rect x="4" y="5.5" width="8" height="9" rx="1.5" fill="#2684e8" stroke="#0c326e" stroke-width="1"/>'
    )
    usb_22 = (
        '<rect x="7" y="2" width="8" height="5" fill="#d5dce6" stroke="#3e4652" stroke-width="1"/>'
        '<rect x="5.5" y="7" width="11" height="13" rx="2" fill="#2684e8" stroke="#0c326e" stroke-width="1.1"/>'
        '<path d="M11 16V10.5M11 10.5L9.5 12M11 10.5L12.5 12" stroke="#fff" stroke-width="1.1" stroke-linecap="round"/>'
    )
    out["drive-removable-media-usb"] = (_drive_usb_hero(), wrap_svg(usb_16, size=16), wrap_svg(usb_22, size=22))

    # Optical
    opt_16 = (
        '<circle cx="8" cy="8" r="6.5" fill="#d8e2f0" stroke="#485468" stroke-width="1"/>'
        '<circle cx="8" cy="8" r="2" fill="#ffffff" stroke="#5b6678" stroke-width="0.9"/>'
    )
    opt_22 = (
        '<circle cx="11" cy="11" r="9" fill="#dce6f4" stroke="#485468" stroke-width="1.1"/>'
        '<path d="M11 11L5.5 5A9 9 0 0 1 11 2Z" fill="#70dcff" opacity="0.55"/>'
        '<circle cx="11" cy="11" r="2.8" fill="#ffffff" stroke="#5b6678" stroke-width="1"/>'
    )
    out["drive-optical"] = (_drive_optical_hero(), wrap_svg(opt_16, size=16), wrap_svg(opt_22, size=22))

    # Trash empty & full
    out["user-trash"] = (_trash_hero(full=False), _trash_small(16, full=False), _trash_small(22, full=False))
    out["user-trash-full"] = (_trash_hero(full=True), _trash_small(16, full=True), _trash_small(22, full=True))

    return out
