"""Extended straight-facing 2.5D Obsidian & Sapphire icon builders for tanix-icon-theme-sint.

Covers all remaining canonical apps (133) and places (19) from catalog.py so
tanix-icon-theme-sint reaches 100% parity (149 apps + sint-overview + sint-menubar
+ 24 places) in a cohesive straight-facing 2.5D style.

Strict Qt SVG Tiny compliance: gradients, paths, basic shapes, transforms, opacity only.
"""

from __future__ import annotations

import math
import re
from typing import Callable, Dict, Tuple


def _hex_to_rgb(h: str) -> Tuple[int, int, int]:
    h = h.lstrip("#")
    if len(h) == 3:
        h = "".join(c * 2 for c in h)
    return tuple(int(h[i : i + 2], 16) for i in (0, 2, 4))  # type: ignore[return-value]


def _rgb_to_hex(rgb: Tuple[float, float, float]) -> str:
    return "#" + "".join(f"{max(0, min(255, round(c))):02x}" for c in rgb)


def _mix(a: str, b: str, t: float) -> str:
    ca, cb = _hex_to_rgb(a), _hex_to_rgb(b)
    return _rgb_to_hex(tuple(x + (y - x) * t for x, y in zip(ca, cb)))


def _luminance(h: str) -> float:
    r, g, b = _hex_to_rgb(h)
    return 0.299 * r + 0.587 * g + 0.114 * b


def _recolor_silhouette(markup: str, color: str) -> str:
    out = markup.replace("FG", color)
    out = re.sub(r'(fill|stroke)="#[0-9a-fA-F]{3,6}"', rf'\1="{color}"', out)
    return out


def render_sint_medallion(base_color: str, glyph_48_markup: str) -> str:
    """Straight-facing 2.5D obsidian & brushed-titanium physical medallion for APPS_48 glyphs."""
    # Lift very dark base colors slightly so the anodized accent ring stays legible on obsidian
    lum = _luminance(base_color)
    ring_hi = _mix(base_color, "#ffffff", 0.34 if lum < 60 else 0.22)
    ring_lo = _mix(base_color, "#3584e4", 0.28 if lum < 50 else 0.12)

    # Scale 48x48 glyph centered at (24,24) -> (64,61) with factor 2.22
    sc = 2.22
    tx = 64.0 - 24.0 * sc
    ty = 61.0 - 24.0 * sc

    sh_body = _recolor_silhouette(glyph_48_markup, "#060912")
    fg_body = glyph_48_markup.replace("FG", "url(#gMetal)")

    return f"""  <ellipse cx="64" cy="115" rx="40" ry="7" fill="url(#gShadow)" fill-opacity="0.94"/>
  <!-- 2.5D brushed-titanium lower bezel rim -->
  <circle cx="64" cy="64" r="46" fill="url(#gMetalV)" stroke="#4c5568" stroke-width="1.2"/>
  <!-- Anodized colored accent ring -->
  <circle cx="64" cy="60.5" r="45.5" fill="url(#gDarkFront)" stroke="{ring_hi}" stroke-width="2.4"/>
  <circle cx="64" cy="60.5" r="42.5" fill="none" stroke="{ring_lo}" stroke-width="1.2" stroke-opacity="0.55"/>
  <!-- Recessed matte-obsidian inner dish -->
  <circle cx="64" cy="60.5" r="39.5" fill="#131722" stroke="#2d3444" stroke-width="1"/>
  <!-- Subtle studio dome reflection -->
  <path d="M27,54 A38,38 0 0,1 101,54 C84,61 44,61 27,54 Z" fill="url(#gGlass)"/>
  <!-- Sculpted hero glyph with soft contact shadow -->
  <g transform="translate({tx:.1f} {ty + 2.4:.1f}) scale({sc})" opacity="0.45">{sh_body}</g>
  <g transform="translate({tx:.1f} {ty:.1f}) scale({sc})">{fg_body}</g>"""


def render_sint_folder_variant(emblem_48_markup: str) -> str:
    """Straight-facing 2.5D cobalt folder with centered debossed + luminous 48x48 emblem."""
    # Emblem in FOLDER_EMBLEMS is centered around (24, 28) -> map to (64, 75.5) with scale 2.35
    sc = 2.35
    tx = 64.0 - 24.0 * sc
    ty = 75.5 - 28.0 * sc
    emb_dk = emblem_48_markup.replace("EM", "#14448c")
    emb_hi = emblem_48_markup.replace("EM", "#c2eeff")
    return (
        f'    <g transform="translate({tx:.1f} {ty + 2.2:.1f}) scale({sc})" opacity="0.55">{emb_dk}</g>\n'
        f'    <g transform="translate({tx:.1f} {ty:.1f}) scale({sc})">{emb_hi}</g>'
    )


def place_drive_harddisk() -> str:
    """Straight-facing 2.5D brushed-titanium & obsidian external/internal SSD/HDD bay."""
    return """  <ellipse cx="64" cy="113" rx="46" ry="7" fill="url(#gShadow)" fill-opacity="0.94"/>
  <g stroke-linejoin="round" stroke-linecap="round">
    <!-- Straight-on 2.5D brushed-titanium top deck -->
    <polygon points="24,34 104,34 114,76 14,76" fill="url(#gMetal)" stroke="#707b90" stroke-width="1.2"/>
    <circle cx="30" cy="40" r="2" fill="#525c70"/>
    <circle cx="98" cy="40" r="2" fill="#525c70"/>
    <circle cx="22" cy="70" r="2" fill="#525c70"/>
    <circle cx="106" cy="70" r="2" fill="#525c70"/>
    <!-- Subtle etched center drive disc emblem on top deck -->
    <circle cx="64" cy="55" r="14" fill="none" stroke="#6c778b" stroke-width="1.3" stroke-opacity="0.55"/>
    <circle cx="64" cy="55" r="4.5" fill="#5b6578" fill-opacity="0.55"/>
    <!-- Front matte-obsidian drive face -->
    <rect x="14" y="76" width="100" height="23" rx="4.5" fill="url(#gDarkFront)" stroke="#525c70" stroke-width="1.3"/>
    <!-- Drive vent slots & luminous sapphire status LED -->
    <line x1="25" y1="87.5" x2="55" y2="87.5" stroke="#0b0e14" stroke-width="3.6"/>
    <rect x="82" y="85.5" width="20" height="4" rx="2" fill="#62b8ff"/>
  </g>"""


def place_drive_usb() -> str:
    """Straight-facing 2.5D brushed-steel & matte-obsidian USB flash drive."""
    return """  <ellipse cx="64" cy="115" rx="30" ry="6" fill="url(#gShadow)" fill-opacity="0.94"/>
  <g stroke-linejoin="round" stroke-linecap="round">
    <!-- Brushed-steel USB-A connector plug -->
    <rect x="44" y="14" width="40" height="28" rx="3" fill="url(#gMetal)" stroke="#5b6578" stroke-width="1.3"/>
    <rect x="50" y="21" width="9" height="8" rx="1.2" fill="#181c24"/>
    <rect x="69" y="21" width="9" height="8" rx="1.2" fill="#181c24"/>
    <!-- Brushed-titanium collar ring -->
    <rect x="36" y="40" width="56" height="7" rx="2" fill="url(#gMetalV)" stroke="#525c70" stroke-width="1.1"/>
    <!-- Main matte-obsidian chassis -->
    <rect x="36" y="45" width="56" height="62" rx="10" fill="url(#gDarkFront)" stroke="#5c667a" stroke-width="1.4"/>
    <!-- Subtle vertical grip plate -->
    <rect x="44" y="54" width="40" height="36" rx="5" fill="#1b202b" stroke="#3c4456" stroke-width="1"/>
    <!-- Luminous sapphire USB status pill -->
    <rect x="52" y="69" width="24" height="6" rx="3" fill="url(#gBlueGlow)" stroke="#9ee0ff" stroke-width="0.9"/>
    <!-- Lanyard loop hole -->
    <circle cx="64" cy="98" r="3.4" fill="#0d1016" stroke="#5b6578" stroke-width="1"/>
  </g>"""


def place_drive_optical() -> str:
    """Straight-facing 2.5D brushed-titanium & holographic sapphire optical disc."""
    return """  <ellipse cx="64" cy="115" rx="40" ry="7" fill="url(#gShadow)" fill-opacity="0.94"/>
  <g stroke-linejoin="round" stroke-linecap="round">
    <circle cx="64" cy="63" r="46" fill="#2b313f" stroke="#4c5568" stroke-width="1"/>
    <!-- Metallic disc body -->
    <circle cx="64" cy="60" r="46" fill="url(#gMetal)" stroke="#6c778b" stroke-width="1.3"/>
    <!-- Iridescent sapphire data-track sheen wedges -->
    <path d="M64,60 L26,34 A45,45 0 0,1 64,15 Z" fill="#3584e4" fill-opacity="0.28"/>
    <path d="M64,60 L102,86 A45,45 0 0,1 64,105 Z" fill="#3584e4" fill-opacity="0.28"/>
    <path d="M64,60 L44,19 A45,45 0 0,1 86,21 Z" fill="#a2ddff" fill-opacity="0.34"/>
    <!-- Precision inner clamping ring & dark spindle hole -->
    <circle cx="64" cy="60" r="16" fill="#202531" stroke="#7c8799" stroke-width="1.2"/>
    <circle cx="64" cy="60" r="8" fill="#101319" stroke="#9aa6ba" stroke-width="1.1"/>
  </g>"""


def app_start_here_triad() -> str:
    """Straight-facing 2.5D sculpted brushed-titanium & sapphire Tanix Triad emblem."""
    return """  <ellipse cx="64" cy="115" rx="38" ry="7" fill="url(#gShadow)" fill-opacity="0.94"/>
  <g stroke-linejoin="round" stroke-linecap="round">
    <!-- Obsidian outer ring base -->
    <circle cx="64" cy="63" r="46" fill="#1b202b" stroke="#4c5568" stroke-width="1.2"/>
    <circle cx="64" cy="60" r="46" fill="url(#gDarkFront)" stroke="#626d82" stroke-width="1.4"/>
    <!-- Sculpted sapphire & titanium interlocking triad arcs -->
    <path d="M64,24 A36,36 0 0,1 96,76" fill="none" stroke="url(#gBlueGlow)" stroke-width="10"/>
    <path d="M90,85 A36,36 0 0,1 32,72" fill="none" stroke="url(#gMetal)" stroke-width="10"/>
    <path d="M30,58 A36,36 0 0,1 54,26" fill="none" stroke="url(#gBlue)" stroke-width="10"/>
    <!-- Crisp diagonal triad slash -->
    <line x1="42" y1="38" x2="86" y2="82" stroke="url(#gMetal)" stroke-width="5.5"/>
    <circle cx="64" cy="60" r="7" fill="#141820" stroke="#8ad0ff" stroke-width="2"/>
  </g>"""


def app_cosmic_library() -> str:
    """Straight-facing 2.5D obsidian grid dock holding 9 glowing jewel app tiles."""
    colors = [
        "#ff7b6b", "#ffb84d", "#5fd38d",
        "#58a6ff", "#a78bfa", "#f472b6",
        "#38bdf8", "#facc15", "#e2e8f0",
    ]
    tiles = []
    for idx, col in enumerate(colors):
        r, c = divmod(idx, 3)
        x = 30 + c * 24
        y = 26 + r * 24
        tiles.append(f'    <rect x="{x}" y="{y}" width="19" height="19" rx="4.5" fill="{col}" stroke="#ffffff" stroke-opacity="0.28" stroke-width="0.9"/>')
    tiles_str = "\n".join(tiles)
    return f"""  <ellipse cx="64" cy="115" rx="42" ry="7" fill="url(#gShadow)" fill-opacity="0.94"/>
  <g stroke-linejoin="round" stroke-linecap="round">
    <rect x="18" y="18" width="92" height="92" rx="18" fill="#161a24" stroke="#454e60" stroke-width="1.2"/>
    <rect x="18" y="14" width="92" height="92" rx="18" fill="url(#gDarkFront)" stroke="#5c667a" stroke-width="1.4"/>
{tiles_str}
  </g>"""


def app_cosmic_workspaces() -> str:
    """Straight-facing 2.5D dual obsidian glass workspace frames."""
    return """  <ellipse cx="64" cy="114" rx="44" ry="7" fill="url(#gShadow)" fill-opacity="0.92"/>
  <g stroke-linejoin="round" stroke-linecap="round">
    <rect x="34" y="20" width="76" height="58" rx="9" fill="url(#gDarkTop)" stroke="#626e84" stroke-width="1.3" opacity="0.88"/>
    <path d="M34,29 C34,24 38,20 43,20 L101,20 C106,20 110,24 110,29 L110,33 L34,33 Z" fill="url(#gBlue)" fill-opacity="0.85"/>
    <rect x="18" y="42" width="78" height="60" rx="9" fill="url(#gDarkFront)" stroke="#6c7890" stroke-width="1.4"/>
    <path d="M18,51 C18,46 22,42 27,42 L87,42 C92,42 96,46 96,51 L96,55 L18,55 Z" fill="url(#gBlue)"/>
    <polygon points="20,55 56,55 38,100 20,100" fill="url(#gGlass)"/>
  </g>"""


def app_vscode() -> str:
    """Straight-facing 2.5D sculpted obsidian & sapphire VS Code folded ribbon."""
    return """  <ellipse cx="64" cy="115" rx="40" ry="7" fill="url(#gShadow)" fill-opacity="0.94"/>
  <g stroke-linejoin="round" stroke-linecap="round">
    <!-- Obsidian 2.5D housing -->
    <rect x="18" y="18" width="92" height="92" rx="18" fill="#161a24"/>
    <rect x="18" y="14" width="92" height="92" rx="18" fill="url(#gDarkFront)" stroke="#5c667a" stroke-width="1.4"/>
    <!-- Sculpted sapphire folded ribbon -->
    <polygon points="82,28 100,37 100,83 82,92 34,47 42,39 82,68" fill="url(#gBlueGlow)" stroke="#9ad8ff" stroke-width="1"/>
    <polygon points="82,28 100,37 42,81 34,73 82,42" fill="url(#gBlue)" stroke="#7cc2ff" stroke-width="0.9"/>
    <polygon points="82,28 100,37 100,83 82,92" fill="#4aa4ff" stroke="#a6ddff" stroke-width="1"/>
  </g>"""


def app_chromium() -> str:
    """Straight-facing 2.5D sculpted glass & anodized-metal Chromium orb."""
    return """  <ellipse cx="64" cy="115" rx="38" ry="7" fill="url(#gShadow)" fill-opacity="0.94"/>
  <circle cx="64" cy="63" r="45" fill="#182236"/>
  <circle cx="64" cy="60" r="45" fill="#3584e4" stroke="#6cc2ff" stroke-width="1.2"/>
  <path d="M64,15 A45,45 0 0,1 103,38 L64,38 Z" fill="#ef4444"/>
  <path d="M103,38 A45,45 0 0,1 64,105 L83.5,71.2 Z" fill="#facc15"/>
  <path d="M64,105 A45,45 0 0,1 25,38 L44.5,71.2 Z" fill="#22c55e"/>
  <circle cx="64" cy="60" r="22" fill="url(#gMetal)" stroke="#d8e4f5" stroke-width="1.2"/>
  <circle cx="64" cy="60" r="15.5" fill="url(#gBlue)" stroke="#90d4ff" stroke-width="1.2"/>
  <ellipse cx="56" cy="33" rx="22" ry="9" fill="#ffffff" fill-opacity="0.22"/>"""


def app_nix_snowflake() -> str:
    """Straight-facing 2.5D sculpted obsidian disc with frosted sapphire Nix snowflake."""
    return """  <ellipse cx="64" cy="115" rx="40" ry="7" fill="url(#gShadow)" fill-opacity="0.94"/>
  <g stroke-linejoin="round" stroke-linecap="round">
    <circle cx="64" cy="64" r="46" fill="url(#gMetalV)" stroke="#4c5568" stroke-width="1.2"/>
    <circle cx="64" cy="60.5" r="45.5" fill="url(#gDarkFront)" stroke="#62b4ff" stroke-width="2.2"/>
    <circle cx="64" cy="60.5" r="39.5" fill="#121722"/>
    <!-- Luminous 6-arm Nix crystal -->
    <g stroke="url(#gBlueGlow)" stroke-width="6.5">
      <line x1="64" y1="29" x2="64" y2="92"/>
      <line x1="36.7" y1="44.7" x2="91.3" y2="76.3"/>
      <line x1="91.3" y1="44.7" x2="36.7" y2="76.3"/>
    </g>
    <g stroke="#d8f2ff" stroke-width="3.2">
      <polyline points="55,35 64,42 73,35" fill="none"/>
      <polyline points="55,86 64,79 73,86" fill="none"/>
      <polyline points="40,54 49,52 46,42" fill="none"/>
      <polyline points="88,67 79,69 82,79" fill="none"/>
      <polyline points="82,42 79,52 88,54" fill="none"/>
      <polyline points="46,79 49,69 40,67" fill="none"/>
    </g>
    <circle cx="64" cy="60.5" r="9.5" fill="#141820" stroke="#9ad8ff" stroke-width="2.6"/>
  </g>"""


def app_docker() -> str:
    """Straight-facing 2.5D obsidian container ship / whale with glowing sapphire containers."""
    boxes = []
    for x, y in ((42, 34), (56, 34), (28, 48), (42, 48), (56, 48), (70, 48)):
        boxes.append(f'    <rect x="{x}" y="{y}" width="12" height="11" rx="2" fill="url(#gBlueGlow)" stroke="#9ee0ff" stroke-width="0.9"/>')
    boxes_str = "\n".join(boxes)
    return f"""  <ellipse cx="64" cy="115" rx="44" ry="7" fill="url(#gShadow)" fill-opacity="0.94"/>
  <g stroke-linejoin="round" stroke-linecap="round">
    <circle cx="64" cy="64" r="46" fill="url(#gMetalV)" stroke="#4c5568" stroke-width="1.2"/>
    <circle cx="64" cy="60.5" r="45.5" fill="url(#gDarkFront)" stroke="#479eff" stroke-width="2.2"/>
    <circle cx="64" cy="60.5" r="39.5" fill="#121722"/>
{boxes_str}
    <!-- Sleek metallic whale hull -->
    <path d="M26,64 L96,64 C94,81 80,91 58,91 C38,91 28,81 26,64 Z" fill="url(#gMetal)" stroke="#7c8799" stroke-width="1"/>
    <path d="M94,64 C99,58 103,54 102,48 C96,50 93,54 91,60" fill="url(#gMetal)"/>
    <circle cx="38" cy="74" r="2.2" fill="#181c24"/>
  </g>"""


def app_session_action(kind: str) -> str:
    """Straight-facing 2.5D brushed-titanium & obsidian system power/session medallions."""
    palette = {
        "system-shutdown": ("#ef4444", "#fca5a5", '<path d="M64,38 L64,58" stroke="#fca5a5" stroke-width="6.5"/><path d="M47,46 A22,22 0 1,0 81,46" fill="none" stroke="#fca5a5" stroke-width="6.5"/>'),
        "system-reboot": ("#22c55e", "#86efac", '<path d="M82,53 A20,20 0 1,0 79,73" fill="none" stroke="#86efac" stroke-width="6"/><polygon points="84,41 88,57 72,54" fill="#86efac"/>'),
        "system-lock-screen": ("#3584e4", "#9ee0ff", '<path d="M51,57 L51,48 A13,13 0 0,1 77,48 L77,57" fill="none" stroke="url(#gMetal)" stroke-width="5.5"/><rect x="44" y="56" width="40" height="29" rx="6" fill="url(#gBlueGlow)" stroke="#c8ecff" stroke-width="1.2"/><circle cx="64" cy="69" r="3.6" fill="#101520"/>'),
        "system-log-out": ("#f59e0b", "#fde68a", '<path d="M58,40 L44,40 C40,40 38,42 38,46 L38,75 C38,79 40,81 44,81 L58,81" fill="none" stroke="url(#gMetal)" stroke-width="5.5"/><path d="M56,60.5 L86,60.5 M76,50 L87,60.5 L76,71" fill="none" stroke="#fde68a" stroke-width="5.5"/>'),
    }
    ring_col, _, glyph = palette[kind]
    return f"""  <ellipse cx="64" cy="115" rx="40" ry="7" fill="url(#gShadow)" fill-opacity="0.94"/>
  <g stroke-linejoin="round" stroke-linecap="round">
    <circle cx="64" cy="64" r="46" fill="url(#gMetalV)" stroke="#4c5568" stroke-width="1.2"/>
    <circle cx="64" cy="60.5" r="45.5" fill="url(#gDarkFront)" stroke="{ring_col}" stroke-width="2.6"/>
    <circle cx="64" cy="60.5" r="39.5" fill="#131722"/>
    <path d="M27,54 A38,38 0 0,1 101,54 C84,61 44,61 27,54 Z" fill="url(#gGlass)"/>
    {glyph}
  </g>"""


BESPOKE_PLACES: Dict[str, Callable[[], str]] = {
    "drive-harddisk": place_drive_harddisk,
    "drive-removable-media-usb": place_drive_usb,
    "drive-optical": place_drive_optical,
}

BESPOKE_APPS: Dict[str, Callable[[], str]] = {
    "start-here-kde-plasma": app_start_here_triad,
    "com.system76.CosmicAppLibrary": app_cosmic_library,
    "com.system76.CosmicWorkspaces": app_cosmic_workspaces,
    "vscode": app_vscode,
    "chromium": app_chromium,
    "nix-snowflake": app_nix_snowflake,
    "docker": app_docker,
    "system-shutdown": lambda: app_session_action("system-shutdown"),
    "system-reboot": lambda: app_session_action("system-reboot"),
    "system-lock-screen": lambda: app_session_action("system-lock-screen"),
    "system-log-out": lambda: app_session_action("system-log-out"),
}
