"""Build the B2F Glass Plasma Style (desktoptheme/b2f-glass).

Produces an ultra-transparent Liquid Glass floating capsule dock & top menu bar
matching the user's dock reference images:
  - Airy frosted translucent cool-white/ice glass (lets wallpaper shine through)
  - Smooth capsule pill corners (r=22px on a 62px dock, also fits 28px top bar)
  - Crisp luminous 1px white-ice specular border rim
  - Minimal airy outer drop shadow + subtle translucent vertical divider
"""
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", ".."))
OUT_DIR = os.path.join(REPO, "modules", "tanix", "assets", "plasma", "desktoptheme", "b2f-glass")

METADATA = {
    "KPlugin": {
        "Authors": [{"Name": "Tanix"}],
        "Category": "",
        "Description": "Ultra-transparent Liquid Glass Plasma style for the B2F capsule dock and menu bar",
        "EnabledByDefault": True,
        "Id": "b2f-glass",
        "License": "MIT",
        "Name": "B2F Glass",
        "Version": "1.1.0",
    },
    "X-Plasma-API": "5.0",
}

PLASMARC = """[ContrastEffect]
enabled=true
contrast=0.10
intensity=1.02
saturation=1.40

[AdaptiveTransparency]
enabled=false
"""

COLORS = """[Colors:Window]
BackgroundAlternate=20,38,72
BackgroundNormal=12,26,56
ForegroundActive=126,216,255
ForegroundInactive=200,220,242
ForegroundLink=110,204,255
ForegroundNegative=255,108,124
ForegroundNeutral=255,196,92
ForegroundNormal=250,252,255
ForegroundPositive=96,232,150
ForegroundVisited=196,158,255

[Colors:View]
BackgroundAlternate=18,34,64
BackgroundNormal=10,22,48
ForegroundInactive=190,212,238
ForegroundLink=110,204,255
ForegroundNegative=255,108,124
ForegroundNeutral=255,196,92
ForegroundNormal=250,252,255
ForegroundPositive=96,232,150
ForegroundVisited=196,158,255

[Colors:Button]
BackgroundAlternate=26,56,104
BackgroundNormal=20,42,80
ForegroundInactive=194,216,242
ForegroundLink=110,204,255
ForegroundNegative=255,108,124
ForegroundNeutral=255,196,92
ForegroundNormal=250,252,255
ForegroundPositive=96,232,150
ForegroundVisited=196,158,255

[Colors:Selection]
BackgroundAlternate=26,96,178
BackgroundNormal=32,126,220
ForegroundActive=255,255,255
ForegroundInactive=225,238,252
ForegroundNormal=255,255,255

[Colors:Complementary]
BackgroundAlternate=18,36,68
BackgroundNormal=12,26,56
ForegroundInactive=200,220,242
ForegroundNormal=250,252,255

[General]
ColorScheme=B2F Glass
Name=B2F Glass
"""

def _panel_svg():
    # 9-slice Plasma 6 panel-background SVG generated from exact Bezier math:
    # - Shadow margin M=14, panel border/radius R=24 (capsule pill for 64px dock
    #   and clean 24<28 fit for 28px top bar), center C=32 -> (38,38)..(70,70).
    # - Uniform crystal fill #eef7ff (0.09) eliminates horizontal bar seams.
    # - Annular-wedge corner shadows with userSpaceOnUse radialGradient never
    #   bleed inside the capsule; 1px-inset Bezier blur mask prevents dark corners.
    k = 24.0 * 0.5522847498
    ks = 23.5 * 0.5522847498
    ko = 38.0 * 0.5522847498
    km = 23.0 * 0.5522847498

    sh_grads = []
    for gid, cx, cy in (
        ("shTL", 38, 38),
        ("shTR", 0, 38),
        ("shBL", 38, 0),
        ("shBR", 0, 0),
    ):
        sh_grads.append(
            f'    <radialGradient id="{gid}" gradientUnits="userSpaceOnUse" '
            f'cx="{cx}" cy="{cy}" fx="{cx}" fy="{cy}" r="38">\n'
            f'      <stop offset="0" stop-color="#000000" stop-opacity="0"/>\n'
            f'      <stop offset="0.6316" stop-color="#000000" stop-opacity="0.15"/>\n'
            f'      <stop offset="0.82" stop-color="#000000" stop-opacity="0.05"/>\n'
            f'      <stop offset="1" stop-color="#000000" stop-opacity="0"/>\n'
            f'    </radialGradient>'
        )

    return f"""<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" width="220" height="152" viewBox="0 0 220 152">
  <defs>
    <linearGradient id="glassSide" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#ffffff" stop-opacity="0.50"/>
      <stop offset="0.5" stop-color="#d8f0ff" stop-opacity="0.22"/>
      <stop offset="1" stop-color="#ffffff" stop-opacity="0.36"/>
    </linearGradient>
    <linearGradient id="shTop" x1="0" y1="1" x2="0" y2="0">
      <stop offset="0" stop-color="#000000" stop-opacity="0.15"/>
      <stop offset="0.5" stop-color="#000000" stop-opacity="0.05"/>
      <stop offset="1" stop-color="#000000" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="shBot" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#000000" stop-opacity="0.15"/>
      <stop offset="0.5" stop-color="#000000" stop-opacity="0.05"/>
      <stop offset="1" stop-color="#000000" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="shLeft" x1="1" y1="0" x2="0" y2="0">
      <stop offset="0" stop-color="#000000" stop-opacity="0.15"/>
      <stop offset="0.5" stop-color="#000000" stop-opacity="0.05"/>
      <stop offset="1" stop-color="#000000" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="shRight" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="#000000" stop-opacity="0.15"/>
      <stop offset="0.5" stop-color="#000000" stop-opacity="0.05"/>
      <stop offset="1" stop-color="#000000" stop-opacity="0"/>
    </linearGradient>
{chr(10).join(sh_grads)}
  </defs>

  <rect id="hint-tile-center" x="0" y="0" width="5" height="5" fill="#ff6600"/>

  <!-- Main 9-slice Liquid Glass capsule (outer 14..94, inner 38..70, border=24) -->
  <g id="center" transform="translate(38,38)">
    <rect x="0" y="0" width="32" height="32" fill="#eef7ff" fill-opacity="0.09"/>
  </g>
  <g id="top" transform="translate(38,14)">
    <rect x="0" y="0" width="32" height="24" fill="#eef7ff" fill-opacity="0.09"/>
    <rect x="0" y="0" width="32" height="1" fill="#ffffff" fill-opacity="0.55"/>
    <rect x="0" y="1" width="32" height="1" fill="#ffffff" fill-opacity="0.14"/>
  </g>
  <g id="bottom" transform="translate(38,70)">
    <rect x="0" y="0" width="32" height="24" fill="#eef7ff" fill-opacity="0.09"/>
    <rect x="0" y="23" width="32" height="1" fill="#ffffff" fill-opacity="0.36"/>
  </g>
  <g id="left" transform="translate(14,38)">
    <rect x="0" y="0" width="24" height="32" fill="#eef7ff" fill-opacity="0.09"/>
    <rect x="0" y="0" width="1" height="32" fill="url(#glassSide)"/>
  </g>
  <g id="right" transform="translate(70,38)">
    <rect x="0" y="0" width="24" height="32" fill="#eef7ff" fill-opacity="0.09"/>
    <rect x="23" y="0" width="1" height="32" fill="url(#glassSide)"/>
  </g>
  <g id="topleft" transform="translate(14,14)">
    <path d="M 0 24 L 24 24 L 24 0 C {24-k:.4f} 0 0 {24-k:.4f} 0 24 Z" fill="#eef7ff" fill-opacity="0.09"/>
    <path d="M 0.5 24 C 0.5 {24-ks:.4f} {24-ks:.4f} 0.5 24 0.5" fill="none" stroke="#ffffff" stroke-opacity="0.55" stroke-width="1"/>
  </g>
  <g id="topright" transform="translate(70,14)">
    <path d="M 0 0 L 0 24 L 24 24 C 24 {24-k:.4f} {k:.4f} 0 0 0 Z" fill="#eef7ff" fill-opacity="0.09"/>
    <path d="M 0 0.5 C {ks:.4f} 0.5 23.5 {24-ks:.4f} 23.5 24" fill="none" stroke="#ffffff" stroke-opacity="0.55" stroke-width="1"/>
  </g>
  <g id="bottomleft" transform="translate(14,70)">
    <path d="M 24 24 L 24 0 L 0 0 C 0 {k:.4f} {24-k:.4f} 24 24 24 Z" fill="#eef7ff" fill-opacity="0.09"/>
    <path d="M 0.5 0 C 0.5 {ks:.4f} {24-ks:.4f} 23.5 24 23.5" fill="none" stroke="#ffffff" stroke-opacity="0.36" stroke-width="1"/>
  </g>
  <g id="bottomright" transform="translate(70,70)">
    <path d="M 0 24 L 0 0 L 24 0 C 24 {k:.4f} {k:.4f} 24 0 24 Z" fill="#eef7ff" fill-opacity="0.09"/>
    <path d="M 23.5 0 C 23.5 {ks:.4f} {ks:.4f} 23.5 0 23.5" fill="none" stroke="#ffffff" stroke-opacity="0.36" stroke-width="1"/>
  </g>

  <!-- Compact margins (keeps top bar sleek and dock icons generous) -->
  <rect id="hint-top-margin" x="52" y="14" width="4" height="4" fill="#ff00ff"/>
  <rect id="hint-bottom-margin" x="52" y="90" width="4" height="4" fill="#ff00ff"/>
  <rect id="hint-left-margin" x="14" y="52" width="12" height="4" fill="#ff00ff"/>
  <rect id="hint-right-margin" x="82" y="52" width="12" height="4" fill="#ff00ff"/>
  <rect id="hint-top-inset" x="52" y="14" width="4" height="0.01" fill="#00ff00"/>
  <rect id="hint-bottom-inset" x="52" y="94" width="4" height="0.01" fill="#00ff00"/>
  <rect id="hint-left-inset" x="14" y="52" width="0.01" height="4" fill="#00ff00"/>
  <rect id="hint-right-inset" x="94" y="52" width="0.01" height="4" fill="#00ff00"/>

  <!-- Thick floating dock margins -->
  <rect id="thick-center" x="38" y="114" width="32" height="24" fill="#eef7ff" fill-opacity="0.09"/>
  <rect id="thick-hint-top-margin" x="52" y="108" width="4" height="6" fill="#800080"/>
  <rect id="thick-hint-bottom-margin" x="52" y="138" width="4" height="6" fill="#800080"/>
  <rect id="thick-hint-left-margin" x="26" y="124" width="12" height="4" fill="#800080"/>
  <rect id="thick-hint-right-margin" x="70" y="124" width="12" height="4" fill="#800080"/>

  <!-- Subtle airy drop shadow (14px outer margin, annular radial corners) -->
  <g id="shadow-center" transform="translate(38,38)"><rect x="0" y="0" width="32" height="32" fill="#000" fill-opacity="0.001"/></g>
  <g id="shadow-top" transform="translate(38,0)">
    <rect x="0" y="0" width="32" height="14" fill="url(#shTop)"/>
    <rect x="0" y="14" width="32" height="24" fill="#000" fill-opacity="0.001"/>
  </g>
  <g id="shadow-bottom" transform="translate(38,70)">
    <rect x="0" y="0" width="32" height="24" fill="#000" fill-opacity="0.001"/>
    <rect x="0" y="24" width="32" height="14" fill="url(#shBot)"/>
  </g>
  <g id="shadow-left" transform="translate(0,38)">
    <rect x="0" y="0" width="14" height="32" fill="url(#shLeft)"/>
    <rect x="14" y="0" width="24" height="32" fill="#000" fill-opacity="0.001"/>
  </g>
  <g id="shadow-right" transform="translate(70,38)">
    <rect x="0" y="0" width="24" height="32" fill="#000" fill-opacity="0.001"/>
    <rect x="24" y="0" width="14" height="32" fill="url(#shRight)"/>
  </g>
  <g id="shadow-topleft" transform="translate(0,0)">
    <path d="M 14 38 L 38 38 L 38 14 C {38-k:.4f} 14 14 {38-k:.4f} 14 38 Z" fill="#000" fill-opacity="0.001"/>
    <path d="M 0 38 L 14 38 C 14 {38-k:.4f} {38-k:.4f} 14 38 14 L 38 0 C {38-ko:.4f} 0 0 {38-ko:.4f} 0 38 Z" fill="url(#shTL)"/>
  </g>
  <g id="shadow-topright" transform="translate(70,0)">
    <path d="M 0 14 L 0 38 L 24 38 C 24 {38-k:.4f} {k:.4f} 14 0 14 Z" fill="#000" fill-opacity="0.001"/>
    <path d="M 0 0 L 0 14 C {k:.4f} 14 24 {38-k:.4f} 24 38 L 38 38 C 38 {38-ko:.4f} {ko:.4f} 0 0 0 Z" fill="url(#shTR)"/>
  </g>
  <g id="shadow-bottomleft" transform="translate(0,70)">
    <path d="M 38 24 L 38 0 L 14 0 C 14 {k:.4f} {38-k:.4f} 24 38 24 Z" fill="#000" fill-opacity="0.001"/>
    <path d="M 14 0 L 0 0 C 0 {ko:.4f} {38-ko:.4f} 38 38 38 L 38 24 C {38-k:.4f} 24 14 {k:.4f} 14 0 Z" fill="url(#shBL)"/>
  </g>
  <g id="shadow-bottomright" transform="translate(70,70)">
    <path d="M 0 24 L 0 0 L 24 0 C 24 {k:.4f} {k:.4f} 24 0 24 Z" fill="#000" fill-opacity="0.001"/>
    <path d="M 24 0 L 38 0 C 38 {ko:.4f} {ko:.4f} 38 0 38 L 0 24 C {k:.4f} 24 24 {k:.4f} 24 0 Z" fill="url(#shBR)"/>
  </g>
  <rect id="shadow-hint-top-margin" x="53" y="0" width="2" height="14" fill="#ff00ff"/>
  <rect id="shadow-hint-bottom-margin" x="53" y="94" width="2" height="14" fill="#ff00ff"/>
  <rect id="shadow-hint-left-margin" x="0" y="53" width="14" height="2" fill="#ff00ff"/>
  <rect id="shadow-hint-right-margin" x="94" y="53" width="14" height="2" fill="#ff00ff"/>
  <rect id="shadow-hint-top-inset" x="53" y="14" width="2" height="24" fill="#00ff00"/>
  <rect id="shadow-hint-bottom-inset" x="53" y="70" width="2" height="24" fill="#00ff00"/>
  <rect id="shadow-hint-left-inset" x="14" y="53" width="24" height="2" fill="#00ff00"/>
  <rect id="shadow-hint-right-inset" x="70" y="53" width="24" height="2" fill="#00ff00"/>

  <!-- Blur mask (1px inset on 24px corners: R_m=23, center 146..178 x 38..70) -->
  <rect id="mask-center" x="146" y="38" width="32" height="32" fill="#000000"/>
  <rect id="mask-top" x="146" y="15" width="32" height="23" fill="#000000"/>
  <rect id="mask-bottom" x="146" y="70" width="32" height="23" fill="#000000"/>
  <rect id="mask-left" x="123" y="38" width="23" height="32" fill="#000000"/>
  <rect id="mask-right" x="178" y="38" width="23" height="32" fill="#000000"/>
  <path id="mask-topleft" d="M 123 38 L 146 38 L 146 15 C {146-km:.4f} 15 123 {38-km:.4f} 123 38 Z" fill="#000000"/>
  <path id="mask-topright" d="M 178 15 L 178 38 L 201 38 C 201 {38-km:.4f} {178+km:.4f} 15 178 15 Z" fill="#000000"/>
  <path id="mask-bottomleft" d="M 146 93 L 146 70 L 123 70 C 123 {70+km:.4f} {146-km:.4f} 93 146 93 Z" fill="#000000"/>
  <path id="mask-bottomright" d="M 178 93 L 178 70 L 201 70 C 201 {70+km:.4f} {178+km:.4f} 93 178 93 Z" fill="#000000"/>
</svg>
"""


PANEL_SVG = _panel_svg()

LINE_SVG = """<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" width="3" height="1" viewBox="0 0 3 1">
  <g id="vertical-line"><rect x="0" y="0" width="1" height="1" fill="#0a1a38" fill-opacity="0.38"/></g>
  <g id="horizontal-line"><rect x="2" y="0" width="1" height="1" fill="#0a1a38" fill-opacity="0.38"/></g>
</svg>
"""


def _tasks_svg():
    states = {
        "hover": ("#ffffff", 0.06, "#ffffff", 0.16),
        "focus": ("#ffffff", 0.10, "#e0f4ff", 0.24),
        "attention": ("#ff9438", 0.24, "#ffc888", 0.48),
        "minimized": ("#ffffff", 0.0, "#ffffff", 0.0),
        "normal": ("#ffffff", 0.0, "#ffffff", 0.0),
    }
    parts = ['<?xml version="1.0" encoding="UTF-8"?>\n<svg xmlns="http://www.w3.org/2000/svg" width="120" height="120" viewBox="0 0 120 120">']
    for idx, (st, (fill, fop, stroke, sop)) in enumerate(states.items()):
        oy = idx * 24
        for prefix in ("", "south-", "north-", "east-", "west-"):
            ox = 0
            parts.append(f'<g id="{prefix}{st}-center" transform="translate({ox+6},{oy+6})"><rect width="12" height="12" fill="{fill}" fill-opacity="{fop}"/></g>')
            parts.append(f'<g id="{prefix}{st}-top" transform="translate({ox+6},{oy})"><rect width="12" height="6" fill="{fill}" fill-opacity="{fop}"/><rect width="12" height="1" fill="{stroke}" fill-opacity="{sop}"/></g>')
            parts.append(f'<g id="{prefix}{st}-bottom" transform="translate({ox+6},{oy+18})"><rect width="12" height="6" fill="{fill}" fill-opacity="{fop}"/><rect y="5" width="12" height="1" fill="{stroke}" fill-opacity="{sop}"/></g>')
            parts.append(f'<g id="{prefix}{st}-left" transform="translate({ox},{oy+6})"><rect width="6" height="12" fill="{fill}" fill-opacity="{fop}"/><rect width="1" height="12" fill="{stroke}" fill-opacity="{sop}"/></g>')
            parts.append(f'<g id="{prefix}{st}-right" transform="translate({ox+18},{oy+6})"><rect width="6" height="12" fill="{fill}" fill-opacity="{fop}"/><rect x="5" width="1" height="12" fill="{stroke}" fill-opacity="{sop}"/></g>')
            parts.append(f'<g id="{prefix}{st}-topleft" transform="translate({ox},{oy})"><path d="M0 6H6V0A6 6 0 0 0 0 6Z" fill="{fill}" fill-opacity="{fop}"/><path d="M0.5 6A5.5 5.5 0 0 1 6 0.5" fill="none" stroke="{stroke}" stroke-opacity="{sop}" stroke-width="1"/></g>')
            parts.append(f'<g id="{prefix}{st}-topright" transform="translate({ox+18},{oy})"><path d="M0 0V6H6A6 6 0 0 0 0 0Z" fill="{fill}" fill-opacity="{fop}"/><path d="M0 0.5A5.5 5.5 0 0 1 5.5 6" fill="none" stroke="{stroke}" stroke-opacity="{sop}" stroke-width="1"/></g>')
            parts.append(f'<g id="{prefix}{st}-bottomleft" transform="translate({ox},{oy+18})"><path d="M6 6V0H0A6 6 0 0 0 6 6Z" fill="{fill}" fill-opacity="{fop}"/><path d="M0.5 0A5.5 5.5 0 0 0 6 5.5" fill="none" stroke="{stroke}" stroke-opacity="{sop}" stroke-width="1"/></g>')
            parts.append(f'<g id="{prefix}{st}-bottomright" transform="translate({ox+18},{oy+18})"><path d="M0 6V0H6A6 6 0 0 1 0 6Z" fill="{fill}" fill-opacity="{fop}"/><path d="M5.5 0A5.5 5.5 0 0 1 0 5.5" fill="none" stroke="{stroke}" stroke-opacity="{sop}" stroke-width="1"/></g>')
    parts.append("</svg>\n")
    return "\n".join(parts)


def main():
    for d in ("widgets", os.path.join("translucent", "widgets")):
        os.makedirs(os.path.join(OUT_DIR, d), exist_ok=True)
    with open(os.path.join(OUT_DIR, "metadata.json"), "w", encoding="utf-8") as fh:
        json.dump(METADATA, fh, indent=2)
        fh.write("\n")
    with open(os.path.join(OUT_DIR, "plasmarc"), "w", encoding="utf-8") as fh:
        fh.write(PLASMARC)
    with open(os.path.join(OUT_DIR, "colors"), "w", encoding="utf-8") as fh:
        fh.write(COLORS)
    for rel in (os.path.join("widgets", "panel-background.svg"), os.path.join("translucent", "widgets", "panel-background.svg")):
        with open(os.path.join(OUT_DIR, rel), "w", encoding="utf-8") as fh:
            fh.write(PANEL_SVG)
    with open(os.path.join(OUT_DIR, "widgets", "line.svg"), "w", encoding="utf-8") as fh:
        fh.write(LINE_SVG)
    with open(os.path.join(OUT_DIR, "widgets", "tasks.svg"), "w", encoding="utf-8") as fh:
        fh.write(_tasks_svg())
    print("b2f-glass desktoptheme updated at:", OUT_DIR)


if __name__ == "__main__":
    main()
