"""Shared 3D skeuomorphic materials, lighting, and Qt-SVG-Tiny primitives for B2F (Back to Future).

Design language:
- Standalone 3D physical objects (no uniform rounded-square tile wrapper).
- Top-left studio lighting with warm/cool specular highlights, beveled edges,
  rich realistic materials (brushed aluminum, chrome, gunmetal, brass, optical
  glass, aqua enamel, ivory paper, leather, wood), and grounded multi-pass shadows.
- Strictly Qt SVG Tiny compatible: <defs>, gradients, <path>, <rect>, <circle>,
  <ellipse>, <polygon>, <g>, opacity, transforms ONLY.
  NO <filter>, <mask>, <clipPath>, <pattern>, or <text>.
"""
import math

# Standard gradient palette shared across icons via COMMON_DEFS.
# Each icon file also defines any custom local gradients with unique IDs.
COMMON_DEFS = (
    # Brushed aluminum & chrome
    '<linearGradient id="alu" x1="0" y1="0" x2="0.15" y2="1">'
    '<stop offset="0" stop-color="#f7f9fc"/>'
    '<stop offset="0.32" stop-color="#dfe4ec"/>'
    '<stop offset="0.68" stop-color="#bcc4cf"/>'
    '<stop offset="1" stop-color="#8d96a4"/>'
    '</linearGradient>'
    '<linearGradient id="aluH" x1="0" y1="0" x2="1" y2="0.1">'
    '<stop offset="0" stop-color="#cdd4de"/>'
    '<stop offset="0.28" stop-color="#f6f8fb"/>'
    '<stop offset="0.55" stop-color="#aeb7c4"/>'
    '<stop offset="0.82" stop-color="#ebeff5"/>'
    '<stop offset="1" stop-color="#9ca5b3"/>'
    '</linearGradient>'
    '<linearGradient id="chrome" x1="0" y1="0" x2="0" y2="1">'
    '<stop offset="0" stop-color="#ffffff"/>'
    '<stop offset="0.38" stop-color="#dce2ea"/>'
    '<stop offset="0.52" stop-color="#9ca4b0"/>'
    '<stop offset="0.78" stop-color="#e8edf3"/>'
    '<stop offset="1" stop-color="#7c8592"/>'
    '</linearGradient>'
    '<linearGradient id="gunmetal" x1="0" y1="0" x2="0.2" y2="1">'
    '<stop offset="0" stop-color="#666e7b"/>'
    '<stop offset="0.4" stop-color="#3c424c"/>'
    '<stop offset="0.85" stop-color="#1e2228"/>'
    '<stop offset="1" stop-color="#121418"/>'
    '</linearGradient>'
    '<linearGradient id="obsidian" x1="0" y1="0" x2="0" y2="1">'
    '<stop offset="0" stop-color="#363c46"/>'
    '<stop offset="0.45" stop-color="#191d24"/>'
    '<stop offset="1" stop-color="#0a0c10"/>'
    '</linearGradient>'
    # Warm metals
    '<linearGradient id="brass" x1="0" y1="0" x2="0.2" y2="1">'
    '<stop offset="0" stop-color="#fff4c4"/>'
    '<stop offset="0.35" stop-color="#edc056"/>'
    '<stop offset="0.65" stop-color="#a87318"/>'
    '<stop offset="0.9" stop-color="#e5b343"/>'
    '<stop offset="1" stop-color="#87580c"/>'
    '</linearGradient>'
    '<linearGradient id="copper" x1="0" y1="0" x2="0.2" y2="1">'
    '<stop offset="0" stop-color="#ffd5b8"/>'
    '<stop offset="0.4" stop-color="#df8149"/>'
    '<stop offset="0.8" stop-color="#8f421a"/>'
    '<stop offset="1" stop-color="#ba6231"/>'
    '</linearGradient>'
    # Paper, ivory, leather, wood
    '<linearGradient id="ivory" x1="0" y1="0" x2="0.1" y2="1">'
    '<stop offset="0" stop-color="#ffffff"/>'
    '<stop offset="0.65" stop-color="#f4f0e6"/>'
    '<stop offset="1" stop-color="#d8d1c2"/>'
    '</linearGradient>'
    '<linearGradient id="kraft" x1="0" y1="0" x2="0.2" y2="1">'
    '<stop offset="0" stop-color="#e6be8a"/>'
    '<stop offset="0.55" stop-color="#c49154"/>'
    '<stop offset="1" stop-color="#8c5f2c"/>'
    '</linearGradient>'
    '<linearGradient id="leather" x1="0" y1="0" x2="0.15" y2="1">'
    '<stop offset="0" stop-color="#b86c3a"/>'
    '<stop offset="0.5" stop-color="#84451f"/>'
    '<stop offset="1" stop-color="#4d240d"/>'
    '</linearGradient>'
    # Vibrant Mac OS X / Aqua & KDE 3 enamels
    '<linearGradient id="aqua" x1="0" y1="0" x2="0.15" y2="1">'
    '<stop offset="0" stop-color="#8ce4ff"/>'
    '<stop offset="0.35" stop-color="#28a8f4"/>'
    '<stop offset="0.75" stop-color="#0c66cc"/>'
    '<stop offset="1" stop-color="#064294"/>'
    '</linearGradient>'
    '<linearGradient id="cobalt" x1="0" y1="0" x2="0.15" y2="1">'
    '<stop offset="0" stop-color="#60a4ff"/>'
    '<stop offset="0.4" stop-color="#2266e0"/>'
    '<stop offset="0.85" stop-color="#113894"/>'
    '<stop offset="1" stop-color="#091f5c"/>'
    '</linearGradient>'
    '<linearGradient id="crimson" x1="0" y1="0" x2="0.15" y2="1">'
    '<stop offset="0" stop-color="#ff808a"/>'
    '<stop offset="0.35" stop-color="#e62b3b"/>'
    '<stop offset="0.8" stop-color="#9e0e20"/>'
    '<stop offset="1" stop-color="#6b0612"/>'
    '</linearGradient>'
    '<linearGradient id="amber" x1="0" y1="0" x2="0.15" y2="1">'
    '<stop offset="0" stop-color="#ffe675"/>'
    '<stop offset="0.4" stop-color="#ff9918"/>'
    '<stop offset="0.85" stop-color="#cc5800"/>'
    '<stop offset="1" stop-color="#913800"/>'
    '</linearGradient>'
    '<linearGradient id="emerald" x1="0" y1="0" x2="0.15" y2="1">'
    '<stop offset="0" stop-color="#98f7a6"/>'
    '<stop offset="0.38" stop-color="#2bc958"/>'
    '<stop offset="0.8" stop-color="#0d8835"/>'
    '<stop offset="1" stop-color="#065920"/>'
    '</linearGradient>'
    '<linearGradient id="amethyst" x1="0" y1="0" x2="0.15" y2="1">'
    '<stop offset="0" stop-color="#dcb8ff"/>'
    '<stop offset="0.38" stop-color="#9554ec"/>'
    '<stop offset="0.82" stop-color="#5b22b3"/>'
    '<stop offset="1" stop-color="#3a107a"/>'
    '</linearGradient>'
    '<linearGradient id="teal" x1="0" y1="0" x2="0.15" y2="1">'
    '<stop offset="0" stop-color="#9cf7f2"/>'
    '<stop offset="0.38" stop-color="#1cbec4"/>'
    '<stop offset="0.82" stop-color="#087882"/>'
    '<stop offset="1" stop-color="#044c54"/>'
    '</linearGradient>'
    # Optical glass & sheen overlays
    '<linearGradient id="sheen" x1="0" y1="0" x2="0" y2="1">'
    '<stop offset="0" stop-color="#ffffff" stop-opacity="0.68"/>'
    '<stop offset="0.48" stop-color="#ffffff" stop-opacity="0.16"/>'
    '<stop offset="0.52" stop-color="#ffffff" stop-opacity="0.0"/>'
    '<stop offset="1" stop-color="#ffffff" stop-opacity="0.0"/>'
    '</linearGradient>'
    '<linearGradient id="glassTint" x1="0" y1="0" x2="0.6" y2="1">'
    '<stop offset="0" stop-color="#d8f5ff" stop-opacity="0.62"/>'
    '<stop offset="0.45" stop-color="#60b8f0" stop-opacity="0.22"/>'
    '<stop offset="1" stop-color="#104480" stop-opacity="0.38"/>'
    '</linearGradient>'
    '<radialGradient id="opticLens" cx="0.38" cy="0.34" r="0.62">'
    '<stop offset="0" stop-color="#60f0d8" stop-opacity="0.85"/>'
    '<stop offset="0.35" stop-color="#185a98" stop-opacity="0.92"/>'
    '<stop offset="0.68" stop-color="#3c1a68" stop-opacity="0.96"/>'
    '<stop offset="1" stop-color="#080c18"/>'
    '</radialGradient>'
    '<radialGradient id="specularDot" cx="0.35" cy="0.32" r="0.55">'
    '<stop offset="0" stop-color="#ffffff" stop-opacity="0.85"/>'
    '<stop offset="0.45" stop-color="#ffffff" stop-opacity="0.18"/>'
    '<stop offset="1" stop-color="#ffffff" stop-opacity="0"/>'
    '</radialGradient>'
)


def lin(gid, stops, x1=0, y1=0, x2=0, y2=1, user_space=False):
    """Build a linearGradient XML string."""
    u = ' gradientUnits="userSpaceOnUse"' if user_space else ""
    st = "".join(
        f'<stop offset="{o}" stop-color="{c}"'
        + (f' stop-opacity="{op}"' if op is not None else "")
        + "/>"
        for item in stops
        for o, c, op in [(item[0], item[1], item[2] if len(item) > 2 else None)]
    )
    return f'<linearGradient id="{gid}" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}"{u}>{st}</linearGradient>'


def rad(gid, stops, cx=0.5, cy=0.5, r=0.5, fx=None, fy=None, user_space=False):
    """Build a radialGradient XML string."""
    u = ' gradientUnits="userSpaceOnUse"' if user_space else ""
    f = f' fx="{fx}" fy="{fy}"' if fx is not None else ""
    st = "".join(
        f'<stop offset="{o}" stop-color="{c}"'
        + (f' stop-opacity="{op}"' if op is not None else "")
        + "/>"
        for item in stops
        for o, c, op in [(item[0], item[1], item[2] if len(item) > 2 else None)]
    )
    return f'<radialGradient id="{gid}" cx="{cx}" cy="{cy}" r="{r}"{f}{u}>{st}</radialGradient>'


def wrap_svg(body, defs="", size=128, viewbox=None):
    """Wrap body and optional extra defs into a standalone Qt-SVG-Tiny SVG."""
    vb = viewbox or f"0 0 {size} {size}"
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{size}" height="{size}" viewBox="{vb}">'
        f"<defs>{COMMON_DEFS}{defs}</defs>"
        f"{body}</svg>\n"
    )


def cast_shadow(cx=64, cy=114, rx=42, ry=6.5, opacity=1.0):
    """Soft grounded 3-layer ambient + contact shadow ellipse (no <filter>)."""
    return (
        f'<ellipse cx="{cx}" cy="{cy+1.2:.1f}" rx="{rx*1.12:.1f}" ry="{ry*1.25:.1f}" fill="#000" opacity="{0.10*opacity:.3f}"/>'
        f'<ellipse cx="{cx}" cy="{cy+0.4:.1f}" rx="{rx*0.86:.1f}" ry="{ry*0.88:.1f}" fill="#000" opacity="{0.18*opacity:.3f}"/>'
        f'<ellipse cx="{cx}" cy="{cy:.1f}" rx="{rx*0.56:.1f}" ry="{ry*0.52:.1f}" fill="#000" opacity="{0.26*opacity:.3f}"/>'
    )


def drop_shape(path_d, dx=1.6, dy=2.8):
    """Layered offset silhouette shadow behind tilted 3D geometry."""
    return (
        f'<path d="{path_d}" fill="#000" opacity="0.10" transform="translate({dx*1.5:.2f} {dy*1.5:.2f})"/>'
        f'<path d="{path_d}" fill="#000" opacity="0.18" transform="translate({dx:.2f} {dy:.2f})"/>'
    )


def star_pts(cx, cy, ro, ri, n=5, rot=0.0):
    """Return SVG path for a star or polygon centered at (cx, cy)."""
    pts = []
    for i in range(n * 2):
        r = ro if i % 2 == 0 else ri
        a = math.radians(i * 180 / n + rot)
        pts.append(f"{cx + r*math.sin(a):.2f} {cy - r*math.cos(a):.2f}")
    return "M" + "L".join(pts) + "Z"


def gear_path(cx, cy, r_outer, r_root, teeth=8, tooth_frac=0.42, rot=0.0):
    """Generate a crisp machined gear silhouette path."""
    pts = []
    step = 2 * math.pi / teeth
    half_t = step * tooth_frac * 0.5
    ramp = step * 0.11
    for i in range(teeth):
        a = i * step + math.radians(rot)
        for ang, r in (
            (a - half_t - ramp, r_root),
            (a - half_t, r_outer),
            (a + half_t, r_outer),
            (a + half_t + ramp, r_root),
        ):
            pts.append(f"{cx + r*math.sin(ang):.2f} {cy - r*math.cos(ang):.2f}")
    return "M" + "L".join(pts) + "Z"


def sector_path(cx, cy, r0, r1, a0, a1):
    """Annular sector path, angles in degrees clockwise from top."""
    def p(r, a):
        t = math.radians(a)
        return cx + r * math.sin(t), cy - r * math.cos(t)

    large = 1 if (a1 - a0) % 360 > 180 else 0
    x0, y0 = p(r1, a0)
    x1, y1 = p(r1, a1)
    if r0 <= 0:
        return f"M{cx} {cy}L{x0:.2f} {y0:.2f}A{r1} {r1} 0 {large} 1 {x1:.2f} {y1:.2f}Z"
    x2, y2 = p(r0, a1)
    x3, y3 = p(r0, a0)
    return (
        f"M{x0:.2f} {y0:.2f}A{r1} {r1} 0 {large} 1 {x1:.2f} {y1:.2f}"
        f"L{x2:.2f} {y2:.2f}A{r0} {r0} 0 {large} 0 {x3:.2f} {y3:.2f}Z"
    )


def hex_to_rgb(h):
    h = h.lstrip("#")
    return tuple(int(h[i : i + 2], 16) for i in (0, 2, 4))


def rgb_to_hex(rgb):
    return "#" + "".join(f"{max(0, min(255, round(c))):02x}" for c in rgb)


def mix(a, b, k):
    ca, cb = hex_to_rgb(a), hex_to_rgb(b)
    return rgb_to_hex(tuple(x + (y - x) * k for x, y in zip(ca, cb)))


def enamel_grad(gid, base_hex, x1=0, y1=0, x2=0.15, y2=1):
    """Create a rich 4-stop Aqua/KDE glossy enamel linear gradient from a base hex."""
    c0 = mix(base_hex, "#ffffff", 0.52)
    c1 = mix(base_hex, "#ffffff", 0.14)
    c2 = mix(base_hex, "#000000", 0.24)
    c3 = mix(base_hex, "#000000", 0.48)
    return lin(gid, [(0, c0), (0.36, c1), (0.8, c2), (1, c3)], x1, y1, x2, y2)


def sphere_grad(gid, base_hex):
    """Top-left lit 3D radial sphere gradient."""
    c0 = mix(base_hex, "#ffffff", 0.72)
    c1 = base_hex
    c2 = mix(base_hex, "#000000", 0.34)
    c3 = mix(base_hex, "#000000", 0.62)
    return rad(gid, [(0, c0), (0.28, c1), (0.76, c2), (1, c3)], cx=0.38, cy=0.32, r=0.66)


def glass_orb(cx, cy, r, tint_hex="#38b6ff", inner_svg="", dark_hex=None):
    """Reusable sculpted glossy Aqua glass orb with specular crescent & rim."""
    gid = f"orb_{int(cx)}_{int(cy)}_{int(r)}_{tint_hex.lstrip('#')}"
    dk = dark_hex or mix(tint_hex, "#000000", 0.52)
    c0 = mix(tint_hex, "#ffffff", 0.78)
    c1 = tint_hex
    c2 = mix(tint_hex, dk, 0.72)
    c3 = mix(tint_hex, "#000000", 0.65) if dark_hex is None else mix(dk, "#000000", 0.35)
    defs = rad(gid, [(0, c0), (0.34, c1), (0.82, c2), (1, c3)], cx=0.38, cy=0.30, r=0.68)
    stroke_col = mix(dk, "#000000", 0.45)
    body = (
        f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="url(#{gid})" stroke="{stroke_col}" stroke-opacity="0.55" stroke-width="1.3"/>'
        f"{inner_svg}"
        f'<ellipse cx="{cx - r*0.12:.1f}" cy="{cy - r*0.44:.1f}" rx="{r*0.58:.1f}" ry="{r*0.26:.1f}" fill="url(#sheen)"/>'
        f'<path d="M{cx - r*0.72:.1f} {cy + r*0.42:.1f}A{r*0.84:.1f} {r*0.84:.1f} 0 0 0 {cx + r*0.72:.1f} {cy + r*0.42:.1f}" '
        f'fill="none" stroke="#ffffff" stroke-opacity="0.34" stroke-width="1.6" stroke-linecap="round"/>'
    )
    return defs, body


def camera_lens(cx, cy, r=48, accent="#38d4b0"):
    """Rich multi-coated optical lens (anodized knurled barrel + glass optics)."""
    defs = (
        rad("l_ring", [(0, "#505763"), (0.78, "#22262d"), (0.94, "#111317"), (1, "#07080a")])
        + rad("l_glass", [(0, "#6ef5dc"), (0.28, "#1662a4"), (0.64, "#3b1764"), (0.9, "#0b1120"), (1, "#03050a")], cx=0.36, cy=0.32, r=0.68)
        + rad("l_flare1", [(0, "#7affdf", 0.65), (0.5, "#32a8ff", 0.25), (1, "#32a8ff", 0)], cx=0.5, cy=0.5, r=0.5)
        + rad("l_flare2", [(0, "#ff68c8", 0.55), (0.6, "#9b42f5", 0.2), (1, "#9b42f5", 0)], cx=0.5, cy=0.5, r=0.5)
    )
    b = (
        cast_shadow(cx, cy + r + 4, r * 0.85, 6.0)
        + f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="url(#l_ring)" stroke="#090b0f" stroke-width="1.4"/>'
        + f'<circle cx="{cx}" cy="{cy}" r="{r*0.92:.1f}" fill="none" stroke="#8d96a4" stroke-opacity="0.35" stroke-width="1.2"/>'
        + f'<circle cx="{cx}" cy="{cy}" r="{r*0.82:.1f}" fill="url(#chrome)" stroke="#141820" stroke-width="1"/>'
        + f'<circle cx="{cx}" cy="{cy}" r="{r*0.76:.1f}" fill="#12151c"/>'
        + f'<circle cx="{cx}" cy="{cy}" r="{r*0.64:.1f}" fill="url(#l_glass)" stroke="#626b7a" stroke-width="1.1"/>'
        # Aperture blades hint
        + f'<circle cx="{cx}" cy="{cy}" r="{r*0.34:.1f}" fill="#070a12" fill-opacity="0.72" stroke="#2c3a56" stroke-width="1.2"/>'
        # Optical flares & crisp crescent sheen
        + f'<ellipse cx="{cx - r*0.22:.1f}" cy="{cy - r*0.20:.1f}" rx="{r*0.28:.1f}" ry="{r*0.18:.1f}" fill="url(#l_flare1)" transform="rotate(-28 {cx - r*0.22:.1f} {cy - r*0.20:.1f})"/>'
        + f'<ellipse cx="{cx + r*0.20:.1f}" cy="{cy + r*0.22:.1f}" rx="{r*0.22:.1f}" ry="{r*0.15:.1f}" fill="url(#l_flare2)" transform="rotate(-24 {cx + r*0.20:.1f} {cy + r*0.22:.1f})"/>'
        + f'<path d="M{cx - r*0.48:.1f} {cy - r*0.12:.1f}A{r*0.50:.1f} {r*0.50:.1f} 0 0 1 {cx + r*0.26:.1f} {cy - r*0.44:.1f}" fill="none" stroke="#ffffff" stroke-opacity="0.78" stroke-width="2.6" stroke-linecap="round"/>'
        + f'<circle cx="{cx - r*0.20:.1f}" cy="{cy - r*0.22:.1f}" r="{r*0.09:.1f}" fill="#ffffff" opacity="0.9"/>'
    )
    return defs, b


def tilted_pad(defs_extra="", accent_top="#d9303e", badge_svg=""):
    """Tilted 3D ruled notepad / calendar / document pad (no uniform square wrapper)."""
    body = (
        cast_shadow(64, 114, 42, 6.2)
        + drop_shape("M24 22L94 14L108 100L34 110Z")
        # Thick page edge underneath
        + '<path d="M24 22L34 110L38 113L111 103L108 100L34 110Z" fill="#b8b0a0" stroke="#36322b" stroke-opacity="0.4" stroke-width="0.9"/>'
        + '<path d="M24 22L94 14L108 100L34 110Z" fill="url(#ivory)" stroke="#2c323d" stroke-opacity="0.45" stroke-width="1.2" stroke-linejoin="round"/>'
        # Ruled lines
        + ''.join(
            f'<path d="M{30+i*1.1:.1f} {44+i*10:.1f}L{94+i*1.1:.1f} {36+i*10:.1f}" stroke="#9db7d8" stroke-width="1.1" opacity="0.65"/>'
            for i in range(6)
        )
        + '<path d="M39 32L51 107" stroke="#df6b6b" stroke-width="1.2" opacity="0.6"/>'
        # Gloss top band
        + f'<path d="M24 22L94 14L96.5 31L26.5 39Z" fill="{accent_top}" stroke="#201820" stroke-opacity="0.35" stroke-width="0.9"/>'
        + '<path d="M25.5 23.2L93 15.5" stroke="#ffffff" stroke-opacity="0.55" stroke-width="1.5" stroke-linecap="round"/>'
        + badge_svg
    )
    return defs_extra, body


def sculpted_folder(badge_svg="", tab_color="#2a8ae8", front_top="#6dc6ff", front_mid="#227ae0", front_bot="#0d4fa6", back_top="#5aa8f0", back_bot="#1a5eb8"):
    """Classic Mac OS X Aqua / KDE-inspired sculpted 3D bevelled folder."""
    defs = (
        lin("fld_back", [(0, back_top), (1, back_bot)])
        + lin("fld_front", [(0, front_top), (0.35, front_mid), (0.85, front_bot), (1, mix(front_bot, "#001433", 0.35))])
        + lin("fld_rim", [(0, "#ffffff", 0.72), (0.35, "#ffffff", 0.15), (1, "#000000", 0.25)])
    )
    back_d = "M12 30Q12 22 20 22H44Q50 22 54 28L58 32H108Q116 32 116 40V96Q116 104 108 104H20Q12 104 12 96Z"
    front_d = "M10 44Q10 38 18 38H110Q118 38 118 44L114 98Q114 106 106 106H22Q14 106 14 98Z"
    svg = (
        cast_shadow(64, 111, 48, 6.2)
        + drop_shape(back_d, 1.0, 2.2)
        + f'<path d="{back_d}" fill="url(#fld_back)" stroke="#0c2b59" stroke-opacity="0.55" stroke-width="1.2"/>'
        + '<path d="M18 23.5H45" stroke="#ffffff" stroke-opacity="0.65" stroke-width="1.4" stroke-linecap="round"/>'
        # Crisp sheets peeking inside
        + '<rect x="19" y="31" width="90" height="14" rx="3" fill="url(#ivory)" stroke="#5c6b82" stroke-opacity="0.35" stroke-width="0.9"/>'
        + '<path d="M22 33.5H105" stroke="#ffffff" stroke-width="1.1"/>'
        # Front beveled flap
        + f'<path d="{front_d}" fill="url(#fld_front)" stroke="#09234a" stroke-opacity="0.6" stroke-width="1.3"/>'
        # Top specular lip & crease groove
        + '<path d="M15 40.5H113" stroke="#ffffff" stroke-opacity="0.72" stroke-width="1.6" stroke-linecap="round"/>'
        + '<path d="M13 46H115" stroke="#ffffff" stroke-opacity="0.16" stroke-width="1.2"/>'
        + '<path d="M15 103.5H111" stroke="#8ed2ff" stroke-opacity="0.35" stroke-width="1.2" stroke-linecap="round"/>'
        + badge_svg
    )
    return defs, svg


def folder_small(size, badge_svg="", front_top="#6dc6ff", front_bot="#1358b8", back="#2874cc"):
    """Pixel-grid-aligned simplified folder for 16x16 and 22x22 fixed resolutions."""
    if size == 16:
        defs = lin("fs", [(0, front_top), (1, front_bot)])
        body = (
            f'<path d="M1.5 3.5H6L7.5 5H14.5V12.5H1.5Z" fill="{back}" stroke="#0b2854" stroke-width="1" stroke-linejoin="round"/>'
            f'<path d="M1.5 5.5H14.5V13.5H1.5Z" fill="url(#fs)" stroke="#092045" stroke-width="1" stroke-linejoin="round"/>'
            '<path d="M2 6.5H14" stroke="#ffffff" stroke-opacity="0.55" stroke-width="1"/>'
            + badge_svg
        )
        return wrap_svg(body, defs, size=16)
    # 22x22
    defs = lin("fs", [(0, front_top), (1, front_bot)])
    body = (
        f'<path d="M1.5 4.5H8.5L10.5 6.5H20.5V17.5H1.5Z" fill="{back}" stroke="#0b2854" stroke-width="1" stroke-linejoin="round"/>'
        '<rect x="3" y="6" width="16" height="2" fill="#f8f6f0"/>'
        f'<path d="M1.5 7.5H20.5V18.5H1.5Z" fill="url(#fs)" stroke="#092045" stroke-width="1" stroke-linejoin="round"/>'
        '<path d="M2 8.5H20" stroke="#ffffff" stroke-opacity="0.62" stroke-width="1"/>'
        + badge_svg
    )
    return wrap_svg(body, defs, size=22)
