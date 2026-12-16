#!/usr/bin/env python3
"""Generate pure Qt-SVG-Tiny vector icons for tanix-icon-theme-sint
in a cohesive straight-facing 2.5D Obsidian & Sapphire design language.

Strict Qt SVG Tiny compliance:
  - Pure vector geometry + multi-stop linear/radial gradients only
  - ZERO <filter>, <mask>, <clipPath>, <pattern>, or embedded raster images
  - Preserves monochrome `status/` and `sint-menubar.svg` untouched
  - Generates an interactive before-vs-after + dock/theme showcase HTML
"""

from __future__ import annotations

import math
import os
import sys
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Dict, List, Tuple

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import catalog
from gen_minimal_and_3d import FOLDER_EMBLEMS
from glyphs_48 import APPS_48
from sint_extra_icons import (
    BESPOKE_APPS,
    BESPOKE_PLACES,
    render_sint_folder_variant,
    render_sint_medallion,
)

REPO = Path(__file__).resolve().parents[2]
SINT_ROOT = REPO / "modules" / "tanix" / "assets" / "icons" / "tanix-icon-theme-sint" / "scalable"
BACKUP_SINT = REPO / "branding" / "icons-backup-2026-12-09" / "tanix-icon-theme-sint" / "scalable"
PREVIEW_HTML = REPO / "branding" / "icon-themes" / "sint-nb3-preview.html"
FORBIDDEN_TAGS = {"filter", "mask", "clipPath", "pattern"}


def svg_wrap(defs: str, body: str, vb: str = "0 0 128 128") -> str:
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}">\n'
        f"  <defs>\n{defs}\n  </defs>\n"
        f"{body}\n"
        f"</svg>\n"
    )


def soft_shadow(cx: float = 64, cy: float = 115, rx: float = 40, ry: float = 7, op: float = 0.34) -> str:
    """True feathered radial-gradient ground shadow without SVG <filter>."""
    return (
        f'  <ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" '
        f'fill="url(#gShadow)" fill-opacity="{op / 0.36:.2f}"/>'
    )


COMMON_DEFS = """    <radialGradient id="gShadow" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#05080f" stop-opacity="0.36"/>
      <stop offset="55%" stop-color="#05080f" stop-opacity="0.18"/>
      <stop offset="100%" stop-color="#05080f" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="gDarkTop" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#4e5769"/>
      <stop offset="100%" stop-color="#2a303d"/>
    </linearGradient>
    <linearGradient id="gDarkFront" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#353c4c"/>
      <stop offset="55%" stop-color="#212631"/>
      <stop offset="100%" stop-color="#141820"/>
    </linearGradient>
    <linearGradient id="gDarkSide" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#252b36"/>
      <stop offset="100%" stop-color="#10131a"/>
    </linearGradient>
    <linearGradient id="gMetal" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#f0f4fb"/>
      <stop offset="35%" stop-color="#b6c0cf"/>
      <stop offset="70%" stop-color="#7c8799"/>
      <stop offset="100%" stop-color="#d2dae6"/>
    </linearGradient>
    <linearGradient id="gMetalV" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#e7eef7"/>
      <stop offset="48%" stop-color="#9aa5b6"/>
      <stop offset="100%" stop-color="#5b6576"/>
    </linearGradient>
    <linearGradient id="gBlue" x1="0" y1="0" x2="0.6" y2="1">
      <stop offset="0%" stop-color="#64b3ff"/>
      <stop offset="45%" stop-color="#3584e4"/>
      <stop offset="100%" stop-color="#1c57a8"/>
    </linearGradient>
    <linearGradient id="gBlueGlow" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#a2ddff"/>
      <stop offset="50%" stop-color="#479eff"/>
      <stop offset="100%" stop-color="#2568cc"/>
    </linearGradient>
    <linearGradient id="gGlass" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#ffffff" stop-opacity="0.22"/>
      <stop offset="48%" stop-color="#ffffff" stop-opacity="0.04"/>
      <stop offset="100%" stop-color="#7ec0ff" stop-opacity="0.08"/>
    </linearGradient>"""


def icon_system_file_manager() -> str:
    """Straight-facing 2.5D obsidian 2-drawer filing cabinet with sapphire folders peeking up."""
    body = f"""{soft_shadow(64, 115, 42, 7, 0.34)}
  <g stroke-linejoin="round" stroke-linecap="round">
    <!-- Subtle top depth plane (straight-on perspective) -->
    <polygon points="30,15 98,15 104,24 24,24" fill="url(#gDarkTop)" stroke="#5b6476" stroke-width="1.1"/>
    <!-- Main straight cabinet body -->
    <rect x="24" y="24" width="80" height="84" rx="7" fill="url(#gDarkFront)" stroke="#525c70" stroke-width="1.3"/>
    <!-- Upper open drawer recess -->
    <rect x="30" y="30" width="68" height="36" rx="4" fill="#0e1118" stroke="#363e4f" stroke-width="1"/>
    <!-- Back & front cobalt hanging folders peeking out -->
    <path d="M35,34 L50,34 L54,39 L93,39 L93,52 L35,52 Z" fill="#1d4d96" stroke="#478ae6" stroke-width="0.9"/>
    <path d="M33,40 L53,40 L57,44 L95,44 L95,56 L33,56 Z" fill="url(#gBlue)" stroke="#82c8ff" stroke-width="1"/>
    <!-- Slightly pulled-forward upper drawer face -->
    <rect x="21" y="49" width="86" height="27" rx="5" fill="url(#gDarkFront)" stroke="#626e84" stroke-width="1.3"/>
    <line x1="25" y1="51.5" x2="103" y2="51.5" stroke="#8592a8" stroke-width="1.1" stroke-opacity="0.48"/>
    <!-- Upper drawer label plate & chrome handle -->
    <rect x="52" y="54" width="24" height="8" rx="2" fill="#e1e8f2" stroke="#7d8799" stroke-width="1"/>
    <line x1="57" y1="58" x2="71" y2="58" stroke="#4b5566" stroke-width="1.4"/>
    <line x1="48" y1="68.5" x2="80" y2="68.5" stroke="url(#gMetal)" stroke-width="3.6"/>
    <!-- Lower drawer face -->
    <rect x="30" y="80" width="68" height="22" rx="4" fill="#232834" stroke="#424b5e" stroke-width="1.1"/>
    <line x1="49" y1="91" x2="79" y2="91" stroke="url(#gMetal)" stroke-width="3.4"/>
  </g>"""
    return svg_wrap(COMMON_DEFS, body)


def icon_utilities_terminal() -> str:
    """Straight-facing 2.5D obsidian frosted-glass terminal window with glowing electric-blue >_."""
    defs = COMMON_DEFS + """
    <linearGradient id="gTermBody" x1="0" y1="0" x2="0.8" y2="1">
      <stop offset="0%" stop-color="#2c3342"/>
      <stop offset="55%" stop-color="#181d27"/>
      <stop offset="100%" stop-color="#0f1219"/>
    </linearGradient>
    <linearGradient id="gTermBar" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#535c6e"/>
      <stop offset="100%" stop-color="#353c4b"/>
    </linearGradient>"""
    body = f"""{soft_shadow(64, 114, 46, 7, 0.34)}
  <!-- Bottom 2.5D titanium chassis thickness -->
  <rect x="14" y="26" width="100" height="82" rx="13" fill="#465064" stroke="#2a303d" stroke-width="1"/>
  <!-- Main straight-facing obsidian terminal frame -->
  <rect x="14" y="22" width="100" height="82" rx="13" fill="url(#gTermBody)" stroke="#626d82" stroke-width="1.4"/>
  <!-- Top frosted titlebar band -->
  <path d="M14,35 C14,27 20,22 27,22 L101,22 C108,22 114,27 114,35 L114,41 L14,41 Z" fill="url(#gTermBar)" fill-opacity="0.90"/>
  <!-- Subtle window dots -->
  <circle cx="26" cy="31.5" r="2.3" fill="#7c8799" fill-opacity="0.7"/>
  <circle cx="34" cy="31.5" r="2.3" fill="#7c8799" fill-opacity="0.5"/>
  <circle cx="42" cy="31.5" r="2.3" fill="#7c8799" fill-opacity="0.35"/>
  <!-- Diagonal glass sheen -->
  <polygon points="16,41 72,41 44,102 16,102" fill="url(#gGlass)"/>
  <!-- Soft layered glow behind >_ -->
  <path d="M31,58 L48,70 L31,82" fill="none" stroke="#3584e4" stroke-width="11" stroke-linecap="round" stroke-linejoin="round" stroke-opacity="0.22"/>
  <path d="M55,82 L75,82" fill="none" stroke="#3584e4" stroke-width="10" stroke-linecap="round" stroke-opacity="0.22"/>
  <path d="M31,58 L48,70 L31,82" fill="none" stroke="#62b4ff" stroke-width="7" stroke-linecap="round" stroke-linejoin="round" stroke-opacity="0.45"/>
  <path d="M55,82 L75,82" fill="none" stroke="#62b4ff" stroke-width="6.5" stroke-linecap="round" stroke-opacity="0.45"/>
  <!-- Crisp luminous >_ prompt -->
  <path d="M31,58 L48,70 L31,82" fill="none" stroke="#a8deff" stroke-width="4.4" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M55,82 L75,82" fill="none" stroke="#a8deff" stroke-width="4.4" stroke-linecap="round"/>
  <!-- Top edge highlight -->
  <path d="M26,23.5 L102,23.5" fill="none" stroke="#d0dced" stroke-width="1.1" stroke-opacity="0.55" stroke-linecap="round"/>"""
    return svg_wrap(defs, body)


def icon_firefox() -> str:
    """Straight-facing sculpted fiery-amber fox curled gracefully around a sapphire glass globe."""
    defs = COMMON_DEFS + """
    <radialGradient id="gGlobe" cx="38%" cy="32%" r="68%">
      <stop offset="0%" stop-color="#96dcff"/>
      <stop offset="38%" stop-color="#3584e4"/>
      <stop offset="80%" stop-color="#153c82"/>
      <stop offset="100%" stop-color="#0b1f4d"/>
    </radialGradient>
    <linearGradient id="gFoxBody" x1="0" y1="0" x2="0.9" y2="1">
      <stop offset="0%" stop-color="#ffbe3b"/>
      <stop offset="48%" stop-color="#f7671a"/>
      <stop offset="100%" stop-color="#c42b10"/>
    </linearGradient>
    <linearGradient id="gFoxTail" x1="0.1" y1="1" x2="0.9" y2="0">
      <stop offset="0%" stop-color="#d4350f"/>
      <stop offset="52%" stop-color="#ff8c1e"/>
      <stop offset="100%" stop-color="#ffe878"/>
    </linearGradient>
    <linearGradient id="gFoxHead" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#ffd154"/>
      <stop offset="55%" stop-color="#ff7c1f"/>
      <stop offset="100%" stop-color="#dd4214"/>
    </linearGradient>"""
    body = f"""{soft_shadow(64, 115, 38, 7, 0.34)}
  <!-- Sapphire glass globe -->
  <circle cx="66" cy="58" r="39" fill="url(#gGlobe)" stroke="#6bc0ff" stroke-width="1.2"/>
  <!-- Stylized continent highlights -->
  <path d="M50,33 C63,26 79,29 87,39 C81,47 71,49 64,57 C57,63 47,57 45,47 Z" fill="#70c4ff" fill-opacity="0.34"/>
  <path d="M73,58 C85,55 94,62 95,74 C85,82 73,82 64,74 Z" fill="#0f285e" fill-opacity="0.52"/>
  <!-- Globe specular highlight -->
  <ellipse cx="59" cy="34" rx="19" ry="10" fill="#ffffff" fill-opacity="0.24"/>
  <!-- Sweeping flame tail wrapping right side -->
  <path d="M51,107 C87,113 116,84 111,46 C108,28 96,18 81,15 C94,25 98,42 92,61 C85,82 67,94 45,92 Z" fill="url(#gFoxTail)"/>
  <path d="M96,74 C108,56 108,35 94,22 C101,37 99,56 88,73 Z" fill="#fff3aa" fill-opacity="0.62"/>
  <!-- Fox curved back & shoulder wrapping left/bottom -->
  <path d="M34,34 C15,52 15,83 35,99 C51,112 75,113 93,100 C73,104 53,96 45,81 C38,68 41,52 51,44 C45,38 40,34 34,34 Z" fill="url(#gFoxBody)"/>
  <path d="M22,66 C22,82 33,97 51,104 C36,94 28,80 28,65 Z" fill="#ffb048" fill-opacity="0.45"/>
  <!-- Sculpted fox head, pointed ear & muzzle -->
  <path d="M31,46 L34,23 L47,34 C53,34 60,37 65,42 C59,46 52,48 44,49 C39,54 33,53 31,46 Z" fill="url(#gFoxHead)"/>
  <polygon points="35,29 35,41 43,36" fill="#ffbe52"/>
  <path d="M46,44 C53,43 59,42 64,42 C59,47 51,49 45,48 Z" fill="#ffebc2" fill-opacity="0.88"/>
  <circle cx="64" cy="42" r="1.6" fill="#2d1610"/>"""
    return svg_wrap(defs, body)


def icon_accessories_text_editor() -> str:
    """Straight-facing 2.5D matte charcoal spiral notepad with cobalt header & brushed stylus."""
    rings = []
    for x0 in (31, 45, 59, 73, 87):
        rings.append(
            f'    <circle cx="{x0}" cy="31" r="2.7" fill="#0d1016"/>\n'
            f'    <path d="M{x0},31 C{x0},19 {x0+7},19 {x0+7},29" fill="none" stroke="url(#gMetal)" stroke-width="3.2" stroke-linecap="round"/>'
        )
    rings_str = "\n".join(rings)
    body = f"""{soft_shadow(62, 115, 42, 7, 0.34)}
  <g stroke-linejoin="round" stroke-linecap="round">
    <!-- Stacked pages depth beneath straight notepad -->
    <rect x="22" y="29" width="74" height="81" rx="8" fill="#141820"/>
    <rect x="22" y="26" width="74" height="81" rx="8" fill="#1e232e"/>
    <!-- Main straight matte charcoal notepad -->
    <rect x="22" y="23" width="74" height="81" rx="8" fill="url(#gDarkFront)" stroke="#556075" stroke-width="1.3"/>
    <!-- Cobalt blue top header band -->
    <path d="M22,31 C22,26 26,23 30,23 L88,23 C92,23 96,26 96,31 L96,38 L22,38 Z" fill="url(#gBlue)" stroke="#7cc2ff" stroke-width="0.9"/>
    <!-- Punched holes & spiral chrome rings -->
{rings_str}
    <!-- Straight ruled notebook lines -->
    <line x1="32" y1="51" x2="86" y2="51" stroke="#535d70" stroke-width="1.5" stroke-opacity="0.65"/>
    <line x1="32" y1="62" x2="86" y2="62" stroke="#535d70" stroke-width="1.5" stroke-opacity="0.65"/>
    <line x1="32" y1="73" x2="86" y2="73" stroke="#535d70" stroke-width="1.5" stroke-opacity="0.65"/>
    <line x1="32" y1="84" x2="86" y2="84" stroke="#535d70" stroke-width="1.5" stroke-opacity="0.65"/>
    <!-- Pen cast shadow -->
    <line x1="80" y1="90" x2="104" y2="48" stroke="#080a10" stroke-width="7.5" stroke-opacity="0.42"/>
    <!-- Brushed-aluminum & obsidian stylus pen -->
    <g transform="translate(94,63) rotate(26)">
      <rect x="-5.5" y="-30" width="11" height="26" rx="4.5" fill="url(#gMetal)" stroke="#5b6578" stroke-width="1"/>
      <rect x="-5.5" y="-6" width="11" height="24" rx="2" fill="url(#gDarkFront)" stroke="#4c566a" stroke-width="1"/>
      <rect x="-5.5" y="-8" width="11" height="3.2" fill="url(#gBlue)"/>
      <polygon points="-5.5,18 5.5,18 0,32" fill="url(#gMetal)" stroke="#5b6578" stroke-width="0.8"/>
      <polygon points="-1.8,27 1.8,27 0,32" fill="#62b4ff"/>
    </g>
  </g>"""
    return svg_wrap(COMMON_DEFS, body)


def icon_accessories_calculator() -> str:
    """Straight-facing 2.5D matte obsidian calculator with brushed titanium rim & glowing LCD."""
    keys = []
    # Straight 4x4 keypad grid: x=33..95, y=49..99
    col_x = [33, 49, 65, 81]
    row_y = [49, 62, 75, 88]
    for r, y in enumerate(row_y):
        for c, x in enumerate(col_x):
            if r >= 2 and c == 3:
                continue  # covered by tall '=' key
            if r == 3 and c == 1:
                continue  # covered by wide '0' key
            w = 29 if (r == 3 and c == 0) else 13
            is_op = (c == 3)
            fill = "#2f3747" if is_op else "#282e3b"
            stroke = "#5c677d" if is_op else "#4c5568"
            keys.append(f'    <rect x="{x}" y="{y}" width="{w}" height="10" rx="2.5" fill="{fill}" stroke="{stroke}" stroke-width="0.9"/>')
            keys.append(f'    <circle cx="{x + w / 2:.1f}" cy="{y + 5:.1f}" r="1.1" fill="#8b97ab" fill-opacity="0.55"/>')

    keys_str = "\n".join(keys)
    body = f"""{soft_shadow(64, 115, 38, 7, 0.34)}
  <g stroke-linejoin="round" stroke-linecap="round">
    <!-- Brushed titanium 2.5D outer chassis bottom extrusion -->
    <rect x="26" y="18" width="76" height="92" rx="11" fill="url(#gMetalV)" stroke="#505868" stroke-width="1.2"/>
    <!-- Main straight-facing matte obsidian calculator body -->
    <rect x="26" y="14" width="76" height="92" rx="11" fill="url(#gDarkFront)" stroke="#707b90" stroke-width="1.3"/>
    <!-- Recessed LCD screen -->
    <rect x="33" y="22" width="62" height="20" rx="4" fill="#0e131b" stroke="#454f63" stroke-width="1.1"/>
    <path d="M33,26 C33,23.5 35,22 37,22 L91,22 C93,22 95,23.5 95,26 L95,32 L33,32 Z" fill="url(#gGlass)"/>
    <!-- Crisp glowing blue LCD digits '00' aligned inside LCD -->
    <rect x="69" y="26" width="8" height="12" rx="2" fill="none" stroke="#62b8ff" stroke-width="2.1"/>
    <rect x="81" y="26" width="8" height="12" rx="2" fill="none" stroke="#62b8ff" stroke-width="2.1"/>
    <!-- Tactile keypad buttons -->
{keys_str}
    <!-- Luminous sapphire tall '=' key -->
    <rect x="81" y="75" width="13" height="23" rx="2.8" fill="url(#gBlue)" stroke="#8ad0ff" stroke-width="1.1"/>
    <line x1="84.5" y1="84.2" x2="90.5" y2="84.2" stroke="#eef7ff" stroke-width="1.8"/>
    <line x1="84.5" y1="88.8" x2="90.5" y2="88.8" stroke="#eef7ff" stroke-width="1.8"/>
  </g>"""
    return svg_wrap(COMMON_DEFS, body)


def icon_preferences_system() -> str:
    """Straight-facing precision-machined brushed-titanium 8-tooth gear with glowing sapphire core."""
    pts = []
    cx, cy = 64.0, 62.0
    r_out, r_in = 49.0, 38.0
    for i in range(8):
        a0 = math.radians(i * 45 - 10)
        a1 = math.radians(i * 45 + 10)
        a2 = math.radians(i * 45 + 16)
        a3 = math.radians(i * 45 + 29)
        for ang, r in ((a0, r_out), (a1, r_out), (a2, r_in), (a3, r_in)):
            pts.append(f"{cx + r * math.cos(ang):.1f},{cy + r * math.sin(ang):.1f}")
    gear_pts = " ".join(pts)

    body = f"""{soft_shadow(64, 115, 38, 7, 0.34)}
  <g stroke-linejoin="round" stroke-linecap="round">
    <polygon points="{gear_pts}" transform="translate(0,4)" fill="#4c5464"/>
    <polygon points="{gear_pts}" fill="url(#gMetal)" stroke="#5b6578" stroke-width="1.3"/>
    <circle cx="64" cy="62" r="29" fill="#181c24" stroke="#4c5568" stroke-width="1.6"/>
    <circle cx="64" cy="62" r="22" fill="none" stroke="#3584e4" stroke-width="8" stroke-opacity="0.30"/>
    <circle cx="64" cy="62" r="22" fill="none" stroke="url(#gBlueGlow)" stroke-width="4.2"/>
    <circle cx="64" cy="62" r="18" fill="url(#gMetalV)" stroke="#6c778b" stroke-width="1"/>
    <circle cx="64" cy="62" r="11.5" fill="#131720" stroke="#9aa6ba" stroke-width="1.1"/>
    <circle cx="64" cy="62" r="35" fill="none" stroke="#ffffff" stroke-width="1" stroke-opacity="0.35"/>
  </g>"""
    return svg_wrap(COMMON_DEFS, body)


def icon_plasmadiscover() -> str:
    """Straight-facing 2.5D frosted-obsidian shopping bag with centered sapphire app block."""
    body = f"""{soft_shadow(64, 115, 42, 7, 0.34)}
  <g stroke-linejoin="round" stroke-linecap="round">
    <!-- Straight bag interior rim -->
    <polygon points="31,45 97,45 93,54 35,54" fill="#131720"/>
    <!-- Symmetric straight-facing 2.5D sapphire package block peeking out -->
    <polygon points="44,16 84,16 88,24 40,24" fill="#90d6ff" stroke="#c8ecff" stroke-width="1"/>
    <rect x="40" y="24" width="48" height="28" rx="3" fill="url(#gBlue)" stroke="#7cc2ff" stroke-width="1"/>
    <!-- Subtle luminous package ribbon / emblem -->
    <rect x="61" y="24" width="6" height="26" fill="#d8f2ff" fill-opacity="0.35"/>
    <!-- Main symmetric straight-facing obsidian shopping bag -->
    <path d="M29,45 L99,45 L105,101 C105,105 102,108 98,108 L30,108 C26,108 23,105 23,101 Z" fill="url(#gDarkFront)" stroke="#556075" stroke-width="1.3"/>
    <!-- Top lip highlight -->
    <line x1="31" y1="46.5" x2="97" y2="46.5" stroke="#8a96ab" stroke-width="1" stroke-opacity="0.5"/>
    <!-- Diagonal frosted sheen across bag -->
    <polygon points="29,45 64,45 46,107 24,107" fill="url(#gGlass)"/>
    <!-- Symmetric eyelets + cord loop handle -->
    <circle cx="48" cy="58" r="3.2" fill="#0d1016" stroke="url(#gMetal)" stroke-width="1.2"/>
    <circle cx="80" cy="58" r="3.2" fill="#0d1016" stroke="url(#gMetal)" stroke-width="1.2"/>
    <path d="M48,58 C48,84 80,84 80,58" fill="none" stroke="#10141c" stroke-width="5.2"/>
    <path d="M48,58 C48,84 80,84 80,58" fill="none" stroke="url(#gMetal)" stroke-width="2.4"/>
  </g>"""
    return svg_wrap(COMMON_DEFS, body)


def icon_utilities_system_monitor() -> str:
    """Straight-facing 2.5D obsidian glass telemetry display on aluminum stand with glowing ECG wave."""
    body = f"""{soft_shadow(64, 115, 36, 6, 0.34)}
  <g stroke-linejoin="round" stroke-linecap="round">
    <!-- Centered brushed aluminum stand neck & pedestal -->
    <rect x="57" y="86" width="14" height="16" fill="url(#gMetalV)" stroke="#525c70" stroke-width="1"/>
    <path d="M43,104 C43,100 50,98 64,98 C78,98 85,100 85,104 L85,107 C85,110 76,111 64,111 C52,111 43,110 43,107 Z" fill="url(#gMetal)" stroke="#5b6578" stroke-width="1"/>
    <!-- Monitor brushed titanium outer bezel (2.5D bottom lip + straight face) -->
    <rect x="14" y="20" width="100" height="72" rx="10" fill="#4c5568"/>
    <rect x="14" y="17" width="100" height="72" rx="10" fill="url(#gMetalV)" stroke="#5c6678" stroke-width="1.2"/>
    <!-- Dark obsidian screen interior -->
    <rect x="20" y="23" width="88" height="60" rx="6" fill="#101520" stroke="#303848" stroke-width="1"/>
    <!-- Subtle telemetry grid lines -->
    <line x1="22" y1="41" x2="106" y2="41" stroke="#28344a" stroke-width="0.8" stroke-opacity="0.55"/>
    <line x1="22" y1="65" x2="106" y2="65" stroke="#28344a" stroke-width="0.8" stroke-opacity="0.55"/>
    <!-- Diagonal glass sheen -->
    <polygon points="20,23 66,23 44,83 20,83" fill="url(#gGlass)"/>
    <!-- Glowing ECG pulse waveform -->
    <polyline points="22,54 39,54 45,42 52,66 60,33 68,72 75,50 82,60 90,54 106,54" fill="none" stroke="#3584e4" stroke-width="8" stroke-opacity="0.28"/>
    <polyline points="22,54 39,54 45,42 52,66 60,33 68,72 75,50 82,60 90,54 106,54" fill="none" stroke="#5ec2ff" stroke-width="4.5" stroke-opacity="0.65"/>
    <polyline points="22,54 39,54 45,42 52,66 60,33 68,72 75,50 82,60 90,54 106,54" fill="none" stroke="#cceeff" stroke-width="2.2"/>
  </g>"""
    return svg_wrap(COMMON_DEFS, body)


def icon_office_calendar() -> str:
    """Straight-facing 2.5D matte-charcoal desk calendar with cobalt header & 7-column grid."""
    tiles = []
    for r in range(4):
        y = 51 + r * 13
        for c in range(7):
            if r == 0 and c < 2:
                continue
            if r == 3 and c > 4:
                continue
            x = 25.5 + c * 11.4
            is_active = (r == 2 and c == 3)
            fill = "url(#gBlue)" if is_active else "#343c4c"
            stroke = "#86ccff" if is_active else "#4e586d"
            tiles.append(f'    <rect x="{x:.1f}" y="{y}" width="8.8" height="9.2" rx="2" fill="{fill}" stroke="{stroke}" stroke-width="0.9"/>')
    tiles_str = "\n".join(tiles)

    body = f"""{soft_shadow(64, 115, 44, 7, 0.34)}
  <g stroke-linejoin="round" stroke-linecap="round">
    <!-- Bottom 2.5D thickness bevel -->
    <rect x="18" y="28" width="92" height="82" rx="11" fill="#3a4252"/>
    <!-- Main straight matte obsidian calendar block -->
    <rect x="18" y="24" width="92" height="82" rx="11" fill="url(#gDarkFront)" stroke="#556075" stroke-width="1.3"/>
    <!-- Cobalt blue top header band -->
    <path d="M18,35 C18,28 23,24 29,24 L99,24 C105,24 110,28 110,35 L110,44 L18,44 Z" fill="url(#gBlue)" stroke="#7cc2ff" stroke-width="0.9"/>
    <!-- Punched ring holes + dual brushed chrome binder rings -->
    <circle cx="40" cy="34" r="3.2" fill="#0e1420"/>
    <circle cx="88" cy="34" r="3.2" fill="#0e1420"/>
    <path d="M40,34 C40,18 48,18 48,34" fill="none" stroke="url(#gMetal)" stroke-width="4.5"/>
    <path d="M80,34 C80,18 88,18 88,34" fill="none" stroke="url(#gMetal)" stroke-width="4.5"/>
    <!-- Raised 7-column date grid tiles -->
{tiles_str}
  </g>"""
    return svg_wrap(COMMON_DEFS, body)


def icon_multimedia_video_player() -> str:
    """Straight-facing 2.5D matte-obsidian cinema clapperboard with sapphire stripes & play prism."""
    body = f"""{soft_shadow(64, 115, 44, 7, 0.34)}
  <g stroke-linejoin="round" stroke-linecap="round">
    <!-- Top clapper arm (slightly raised at hinge, straight-facing plane) -->
    <polygon points="22,32 103,16 105,27 24,43" fill="url(#gDarkTop)" stroke="#5a6478" stroke-width="1.1"/>
    <polygon points="39,28.6 52,26 47,38.4 34,41" fill="url(#gBlue)"/>
    <polygon points="69,22.7 82,20.1 77,32.5 64,35.1" fill="url(#gBlue)"/>
    <!-- Straight horizontal clapper hinge bar -->
    <rect x="20" y="42" width="88" height="11" rx="2" fill="#232834" stroke="#4d576b" stroke-width="1.1"/>
    <polygon points="36,42 49,42 44,53 31,53" fill="url(#gBlue)"/>
    <polygon points="66,42 79,42 74,53 61,53" fill="url(#gBlue)"/>
    <!-- Metallic hinge pin -->
    <circle cx="25" cy="44" r="2.8" fill="url(#gMetal)" stroke="#4c5568" stroke-width="0.9"/>
    <!-- Straight clapperboard slate body -->
    <path d="M20,53 L108,53 L108,98 C108,103 104,106 99,106 L29,106 C24,106 20,103 20,98 Z" fill="url(#gDarkFront)" stroke="#556075" stroke-width="1.2"/>
    <line x1="34" y1="72" x2="94" y2="72" stroke="#485266" stroke-width="1.4"/>
    <line x1="34" y1="86" x2="94" y2="86" stroke="#485266" stroke-width="1.4"/>
    <!-- Centered straight-facing translucent beveled sapphire play prism -->
    <path d="M43,58 C43,53 48,50 53,53 L87,73 C91,75.5 91,81.5 87,84 L53,104 C48,107 43,104 43,99 Z" fill="#184e9a" fill-opacity="0.86" stroke="#8ad0ff" stroke-width="1.6"/>
    <path d="M46,60.5 C46,57 49.5,55 53,57 L82,74.5 C85,76.3 85,80.7 82,82.5 L53,100 C49.5,102 46,100 46,96.5 Z" fill="url(#gBlueGlow)" fill-opacity="0.72"/>
    <polygon points="55,67 74,78.5 55,90" fill="#f0f8ff" fill-opacity="0.95"/>
  </g>"""
    return svg_wrap(COMMON_DEFS, body)


def icon_spectacle() -> str:
    """Straight-facing 2.5D precision camera lens with brushed aluminum bezel & sapphire ring."""
    defs = COMMON_DEFS + """
    <radialGradient id="gLensGlass" cx="40%" cy="38%" r="60%">
      <stop offset="0%" stop-color="#6be0ff" stop-opacity="0.90"/>
      <stop offset="35%" stop-color="#2858a8"/>
      <stop offset="72%" stop-color="#131c38"/>
      <stop offset="100%" stop-color="#070a14"/>
    </radialGradient>"""
    body = f"""{soft_shadow(64, 115, 42, 7, 0.34)}
  <!-- Bottom 2.5D barrel thickness -->
  <circle cx="64" cy="64" r="46" fill="#232834" stroke="#454e60" stroke-width="1.2"/>
  <!-- Outer matte knurled gunmetal ring -->
  <circle cx="64" cy="60" r="46" fill="url(#gDarkFront)" stroke="#5b6578" stroke-width="1.4"/>
  <circle cx="64" cy="60" r="42" fill="none" stroke="#6c778b" stroke-width="2.5" stroke-dasharray="3 3"/>
  <!-- Brushed-aluminum front bezel -->
  <circle cx="64" cy="60" r="37" fill="url(#gMetalV)" stroke="#5c667a" stroke-width="1.3"/>
  <!-- Sapphire anodized accent ring -->
  <circle cx="64" cy="60" r="30.5" fill="#131722" stroke="#3584e4" stroke-width="3.2"/>
  <!-- Multi-coated deep optical glass -->
  <circle cx="64" cy="60" r="25" fill="url(#gLensGlass)" stroke="#62b4ff" stroke-width="1"/>
  <circle cx="64" cy="60" r="13.5" fill="#080d1a" stroke="#3b7cd6" stroke-width="1.1"/>
  <!-- Crisp lens specular reflections -->
  <ellipse cx="53" cy="49" rx="8" ry="4.6" fill="#c6eeff" fill-opacity="0.78" transform="rotate(-28 53 49)"/>
  <circle cx="74" cy="71" r="3.4" fill="#88a6ff" fill-opacity="0.60"/>"""
    return svg_wrap(defs, body)


def icon_calamares() -> str:
    """Straight-facing 2.5D brushed-titanium SSD drive bay with centered sapphire install arrow."""
    defs = COMMON_DEFS + """
    <radialGradient id="gSsdGlow" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#4da6ff" stop-opacity="0.52"/>
      <stop offset="65%" stop-color="#3584e4" stop-opacity="0.18"/>
      <stop offset="100%" stop-color="#3584e4" stop-opacity="0"/>
    </radialGradient>"""
    body = f"""{soft_shadow(64, 114, 48, 7, 0.34)}
  <g stroke-linejoin="round" stroke-linecap="round">
    <!-- Straight-on 2.5D brushed-titanium SSD top deck -->
    <polygon points="24,62 104,62 114,82 14,82" fill="url(#gMetal)" stroke="#707b90" stroke-width="1.2"/>
    <!-- Corner screws on top deck -->
    <circle cx="30" cy="67" r="2.1" fill="#525c70"/>
    <circle cx="98" cy="67" r="2.1" fill="#525c70"/>
    <!-- Soft feathered sapphire reflection glow on SSD deck -->
    <ellipse cx="64" cy="72" rx="28" ry="7.5" fill="url(#gSsdGlow)"/>
    <!-- Straight horizontal obsidian SSD front bezel -->
    <rect x="14" y="82" width="100" height="19" rx="4" fill="url(#gDarkFront)" stroke="#4c5568" stroke-width="1.2"/>
    <!-- Drive connector slots & blue status LED -->
    <rect x="24" y="89" width="24" height="5" rx="1.5" fill="#0a0d12"/>
    <rect x="53" y="89" width="12" height="5" rx="1.5" fill="#0a0d12"/>
    <rect x="90" y="89.5" width="12" height="4" rx="2" fill="#62b8ff"/>
    <!-- Centered straight-facing 3D sapphire downward install arrow -->
    <polygon points="55,14 73,14 73,41 87,41 64,69 41,41 55,41" fill="#184c96" stroke="#62b4ff" stroke-width="1" transform="translate(0,2.5)"/>
    <polygon points="55,13 73,13 73,40 87,40 64,68 41,40 55,40" fill="url(#gBlueGlow)" stroke="#9ee0ff" stroke-width="1.2"/>
    <rect x="57" y="15" width="14" height="6" rx="1" fill="#d4f0ff" fill-opacity="0.55"/>
  </g>"""
    return svg_wrap(defs, body)


def icon_gparted() -> str:
    """Straight-facing 2.5D brushed-obsidian HDD enclosure with sapphire, teal & amber partitions."""
    body = f"""{soft_shadow(64, 115, 42, 7, 0.34)}
  <g stroke-linejoin="round" stroke-linecap="round">
    <!-- Bottom 2.5D HDD chassis thickness -->
    <rect x="22" y="18" width="84" height="92" rx="10" fill="#141821" stroke="#3c4456" stroke-width="1"/>
    <!-- Straight upright HDD chassis plate -->
    <rect x="22" y="14" width="84" height="92" rx="10" fill="url(#gDarkFront)" stroke="#626d82" stroke-width="1.4"/>
    <!-- Corner screws -->
    <circle cx="29" cy="21" r="1.8" fill="#5b6578"/>
    <circle cx="99" cy="21" r="1.8" fill="#5b6578"/>
    <circle cx="99" cy="99" r="1.8" fill="#5b6578"/>
    <circle cx="29" cy="99" r="1.8" fill="#5b6578"/>
    <!-- Recessed platter bay -->
    <circle cx="64" cy="54" r="30.5" fill="#11151d" stroke="#485266" stroke-width="1.2"/>
    <!-- Brushed-aluminum circular platter -->
    <circle cx="64" cy="54" r="27" fill="url(#gMetal)" stroke="#7c8799" stroke-width="1"/>
    <!-- Concentric partition bands (sapphire, teal, amber) -->
    <path d="M43,54 A21,21 0 0,1 64,33" fill="none" stroke="#3584e4" stroke-width="6.5"/>
    <path d="M68,33.4 A21,21 0 0,1 85,52" fill="none" stroke="#2dd4bf" stroke-width="6.5"/>
    <path d="M84.4,58 A21,21 0 0,1 68,74.5" fill="none" stroke="#f59e0b" stroke-width="6.5"/>
    <!-- Platter center spindle hub -->
    <circle cx="64" cy="54" r="8.5" fill="url(#gMetalV)" stroke="#4c5568" stroke-width="1"/>
    <circle cx="64" cy="54" r="3.4" fill="#232834"/>
    <!-- Tapered titanium actuator arm -->
    <circle cx="35" cy="86" r="7.5" fill="url(#gMetal)" stroke="#4c5568" stroke-width="1.1"/>
    <circle cx="35" cy="86" r="3" fill="#232834"/>
    <polygon points="33,81 40,87 56,64 53,61" fill="url(#gMetal)" stroke="#525c70" stroke-width="0.9"/>
    <polygon points="53,61 56,64 59,58" fill="#62b4ff"/>
  </g>"""
    return svg_wrap(COMMON_DEFS, body)


def icon_filelight() -> str:
    """Straight-facing 2.5D circular radial sunburst disk-usage ring chart."""
    cx, cy = 64.0, 60.0
    r_in = 19.0

    def xy(r: float, deg: float, dy: float = 0.0) -> Tuple[float, float]:
        rad = math.radians(deg)
        return (cx + r * math.cos(rad), cy + dy + r * math.sin(rad))

    def ring_slice(a0: float, a1: float, r_out: float, dy: float, fill: str, stroke: str) -> str:
        p_o0 = xy(r_out, a0, dy)
        p_o1 = xy(r_out, a1, dy)
        p_i1 = xy(r_in, a1, dy)
        p_i0 = xy(r_in, a0, dy)
        return (
            f'  <path d="M{p_o0[0]:.1f},{p_o0[1]:.1f} A{r_out},{r_out} 0 0,1 {p_o1[0]:.1f},{p_o1[1]:.1f} '
            f'L{p_i1[0]:.1f},{p_i1[1]:.1f} A{r_in},{r_in} 0 0,0 {p_i0[0]:.1f},{p_i0[1]:.1f} Z" '
            f'fill="{fill}" stroke="{stroke}" stroke-width="1" stroke-linejoin="round"/>'
        )

    slices = "\n".join([
        ring_slice(200, 266, 39, 0, "#646ee0", "#a4aeff"),
        ring_slice(273, 356, 43, -2, "url(#gBlueGlow)", "#9ad8ff"),
        ring_slice(3, 66, 39, 0, "#3a4356", "#626d82"),
        ring_slice(73, 128, 40, 0, "#a26ef2", "#ceb0ff"),
        ring_slice(135, 193, 40, 0, "#3fd0ee", "#9eeeff"),
    ])

    body = f"""{soft_shadow(64, 114, 42, 7, 0.34)}
  <!-- Straight-facing 2.5D obsidian circular platter base -->
  <circle cx="64" cy="64" r="47" fill="#141821" stroke="#454e60" stroke-width="1.2"/>
  <circle cx="64" cy="60" r="47" fill="#1e2330" stroke="#4c5568" stroke-width="1.2"/>
  <!-- Inner dark center well -->
  <circle cx="64" cy="60" r="19" fill="#10141c" stroke="#3b4354" stroke-width="1.1"/>
  <!-- Radial disk-usage slices -->
{slices}"""
    return svg_wrap(COMMON_DEFS, body)


def icon_ark() -> str:
    """Straight-facing 2.5D matte-obsidian armored archive crate with steel corners & zipper."""
    teeth = []
    for y in range(25, 62, 6):
        teeth.append(f'    <rect x="59.5" y="{y}" width="9" height="3.2" rx="1" fill="#dce5f2"/>')
    teeth_str = "\n".join(teeth)

    body = f"""{soft_shadow(64, 115, 42, 7, 0.34)}
  <g stroke-linejoin="round" stroke-linecap="round">
    <!-- Bottom 2.5D thickness -->
    <rect x="20" y="23" width="88" height="86" rx="11" fill="#141821" stroke="#384050" stroke-width="1"/>
    <!-- Main straight matte-obsidian armored crate -->
    <rect x="20" y="19" width="88" height="86" rx="11" fill="url(#gDarkFront)" stroke="#5b6578" stroke-width="1.3"/>
    <!-- Top lid seam band -->
    <path d="M20,30 C20,24 25,19 31,19 L97,19 C103,19 108,24 108,30 L108,42 L20,42 Z" fill="url(#gDarkTop)" stroke="#4c5568" stroke-width="1.1"/>
    <!-- Brushed steel corner brackets with rivets -->
    <path d="M20,33 L20,28 C20,23 24,19 29,19 L36,19 L36,33 Z" fill="url(#gMetal)" stroke="#5b6578" stroke-width="0.9"/>
    <path d="M92,19 L99,19 C104,19 108,23 108,28 L108,33 L92,33 Z" fill="url(#gMetal)" stroke="#5b6578" stroke-width="0.9"/>
    <path d="M20,91 L36,91 L36,105 L29,105 C24,105 20,101 20,96 Z" fill="url(#gMetal)" stroke="#5b6578" stroke-width="0.9"/>
    <path d="M92,91 L108,91 L108,96 C108,101 104,105 99,105 L92,105 Z" fill="url(#gMetal)" stroke="#5b6578" stroke-width="0.9"/>
    <circle cx="27" cy="26" r="1.4" fill="#3a4252"/>
    <circle cx="101" cy="26" r="1.4" fill="#3a4252"/>
    <circle cx="27" cy="98" r="1.4" fill="#3a4252"/>
    <circle cx="101" cy="98" r="1.4" fill="#3a4252"/>
    <!-- Center vertical zipper track -->
    <rect x="57.5" y="19" width="13" height="46" rx="2" fill="#11151d"/>
{teeth_str}
    <!-- Metallic zipper slider & hanging pull tab -->
    <rect x="58" y="61" width="12" height="10" rx="2.5" fill="url(#gMetal)" stroke="#4c5568" stroke-width="1"/>
    <path d="M60,71 L68,71 L70,89 C70,92 58,92 58,89 Z" fill="url(#gMetal)" stroke="#4c5568" stroke-width="1"/>
    <circle cx="64" cy="83" r="2.4" fill="#232834"/>
  </g>"""
    return svg_wrap(COMMON_DEFS, body)


def icon_wireshark() -> str:
    """Straight-facing sculpted brushed-gunmetal shark fin slicing through glowing sapphire waves."""
    body = f"""{soft_shadow(64, 113, 46, 7, 0.30)}
  <g stroke-linejoin="round" stroke-linecap="round">
    <path d="M12,84 C32,72 52,94 76,82 C94,74 106,80 118,74" fill="none" stroke="#3584e4" stroke-width="7" stroke-opacity="0.28"/>
    <path d="M12,84 C32,72 52,94 76,82 C94,74 106,80 118,74" fill="none" stroke="#6cc8ff" stroke-width="2.6"/>
    <path d="M26,91 C44,70 46,44 36,20 C68,29 92,55 96,92 C74,96 46,96 26,91 Z" fill="url(#gDarkFront)" stroke="#8b97ab" stroke-width="1.4"/>
    <path d="M39,24 C63,34 83,55 89,86 C78,63 62,42 39,24 Z" fill="url(#gMetal)" fill-opacity="0.52"/>
    <path d="M46,38 C50,52 48,68 41,82" fill="none" stroke="#68748a" stroke-width="1.2" stroke-opacity="0.40"/>
    <path d="M10,93 C36,106 62,83 88,94 C100,100 110,94 118,89" fill="none" stroke="#3584e4" stroke-width="8" stroke-opacity="0.34"/>
    <path d="M10,93 C36,106 62,83 88,94 C100,100 110,94 118,89" fill="none" stroke="#9be2ff" stroke-width="2.8"/>
    <circle cx="52" cy="95" r="2.6" fill="#dcf6ff"/>
    <circle cx="88" cy="94.5" r="2.6" fill="#dcf6ff"/>
  </g>"""
    return svg_wrap(COMMON_DEFS, body)


def icon_sint_overview() -> str:
    """Three straight-facing stacked translucent obsidian-glass desktop windows with sapphire bars."""
    cards = []
    for dx, dy, op in ((14, -18, 0.78), (7, -9, 0.88), (0, 0, 0.96)):
        cards.append(f"""  <g transform="translate({dx},{dy})" opacity="{op}">
    <rect x="14" y="38" width="84" height="64" rx="8" fill="url(#gDarkFront)" stroke="#626e84" stroke-width="1.3"/>
    <path d="M14,46 C14,41 18,38 22,38 L90,38 C94,38 98,41 98,46 L98,50 L14,50 Z" fill="url(#gBlue)" fill-opacity="0.92"/>
    <circle cx="22" cy="44" r="1.8" fill="#d8ecff"/>
    <circle cx="28" cy="44" r="1.8" fill="#a0cdf8"/>
    <circle cx="34" cy="44" r="1.8" fill="#7cb6f2"/>
    <polygon points="16,50 56,50 38,100 16,100" fill="url(#gGlass)"/>
  </g>""")
    body = f"""{soft_shadow(64, 114, 44, 7, 0.32)}
{"".join(cards)}"""
    return svg_wrap(COMMON_DEFS, body)


def _folder_base(extra_front: str = "") -> str:
    """Shared straight-facing 2.5D beveled cobalt-blue (#3584E4) folder geometry."""
    return f"""{soft_shadow(64, 114, 44, 7, 0.34)}
  <g stroke-linejoin="round" stroke-linecap="round">
    <!-- Back cobalt folder plate with straight top-left tab -->
    <path d="M16,28 C16,23 20,20 25,20 L48,20 L56,29 L103,29 C108,29 112,33 112,38 L112,98 C112,103 108,107 103,107 L25,107 C20,107 16,103 16,98 Z" fill="#1e5eb8" stroke="#6cb8ff" stroke-width="1.2"/>
    <!-- Matte graphite inner file pages peeking straight up -->
    <rect x="22" y="34" width="84" height="58" rx="4" fill="#232834" stroke="#485266" stroke-width="1"/>
    <rect x="20" y="38" width="88" height="58" rx="4" fill="#303747" stroke="#5a6478" stroke-width="1"/>
    <!-- Front sculpted cobalt-blue folder flap -->
    <rect x="14" y="44" width="100" height="63" rx="9" fill="url(#gBlue)" stroke="#82c8ff" stroke-width="1.3"/>
    <!-- Top bevel specular highlight -->
    <line x1="21" y1="46.5" x2="107" y2="46.5" stroke="#c8e8ff" stroke-width="1.5" stroke-opacity="0.72"/>
{extra_front}
  </g>"""


def icon_folder() -> str:
    """Straight-facing 2.5D beveled cobalt-blue (#3584E4) folder with matte graphite inner tabs."""
    return svg_wrap(COMMON_DEFS, _folder_base())


def icon_folder_downloads() -> str:
    """Straight-facing 2.5D cobalt-blue folder with centered luminous download arrow."""
    arrow = """    <!-- Embossed downward download arrow centered on front flap -->
    <polygon points="58,58 70,58 70,75 80,75 64,94 48,75 58,75" fill="#14448c" fill-opacity="0.55" transform="translate(0,2.5)"/>
    <polygon points="58,58 70,58 70,75 80,75 64,94 48,75 58,75" fill="#b8ebff" stroke="#eaf8ff" stroke-width="1.1"/>"""
    return svg_wrap(COMMON_DEFS, _folder_base(arrow))


def icon_network_server() -> str:
    """Straight-facing 2.5D 4-bay stacked matte-obsidian rack server in brushed titanium chassis."""
    blades = []
    for i in range(4):
        y = 26 + i * 19
        blades.append(f"""    <g>
      <rect x="27" y="{y}" width="74" height="15" rx="2.5" fill="#1a1f29" stroke="#485266" stroke-width="1"/>
      <line x1="33" y1="{y+7.5}" x2="56" y2="{y+7.5}" stroke="#5b6578" stroke-width="2.2" stroke-dasharray="3 2.5"/>
      <line x1="72" y1="{y+7.5}" x2="86" y2="{y+7.5}" stroke="#62b8ff" stroke-width="2.8"/>
      <circle cx="93" cy="{y+7.5}" r="1.9" fill="#bce6ff"/>
    </g>""")
    blades_str = "\n".join(blades)
    body = f"""{soft_shadow(64, 115, 42, 7, 0.34)}
  <g stroke-linejoin="round" stroke-linecap="round">
    <!-- Subtle top depth plane -->
    <polygon points="26,14 102,14 108,21 20,21" fill="url(#gDarkTop)" stroke="#7c8799" stroke-width="1"/>
    <!-- Brushed titanium outer rack frame -->
    <rect x="20" y="20" width="88" height="88" rx="9" fill="url(#gMetal)" stroke="#5b6578" stroke-width="1.3"/>
    <!-- Recessed dark rack bay -->
    <rect x="24" y="23" width="80" height="81" rx="5" fill="#101319"/>
    <!-- 4 stacked server blades -->
{blades_str}
  </g>"""
    return svg_wrap(COMMON_DEFS, body)


def icon_user_trash(full: bool = False) -> str:
    """Straight-facing 2.5D translucent smoked-glass & brushed-aluminum minimalist desktop trash bin."""
    defs = COMMON_DEFS + """
    <linearGradient id="gSmoked" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#2b313f" stop-opacity="0.86"/>
      <stop offset="28%" stop-color="#606a7e" stop-opacity="0.54"/>
      <stop offset="68%" stop-color="#242a36" stop-opacity="0.78"/>
      <stop offset="100%" stop-color="#485162" stop-opacity="0.84"/>
    </linearGradient>"""
    paper_inside = ""
    paper_top = ""
    if full:
        paper_inside = """  <g opacity="0.55">
    <polygon points="39,54 59,48 70,68 52,78 41,68" fill="#d8e2f0"/>
    <polygon points="58,60 85,52 88,78 65,88 53,74" fill="#b8c4d6"/>
    <polygon points="44,76 68,74 78,94 52,96 42,84" fill="#aab6c8"/>
  </g>"""
        paper_top = """  <g stroke="#8c98ab" stroke-width="0.9" stroke-linejoin="round">
    <polygon points="36,36 46,19 63,24 58,40 40,41" fill="#edf2f9"/>
    <polygon points="46,19 63,24 66,34 52,32" fill="#cfd9e8"/>
    <polygon points="57,38 66,16 86,23 89,38 64,42" fill="#f5f8fc"/>
    <polygon points="66,16 86,23 76,34 62,28" fill="#dbe3ef"/>
    <polygon points="46,38 60,26 76,32 72,42 50,42" fill="#e2e9f4"/>
  </g>"""
    body = f"""{soft_shadow(64, 115, 34, 6, 0.34)}
  <ellipse cx="64" cy="34" rx="36" ry="12" fill="#141820"/>
  <path d="M27,34 A37,13 0 0,1 101,34" fill="none" stroke="url(#gMetal)" stroke-width="4.5"/>
{paper_top}
  <path d="M35,98 C35,109 93,109 93,98 L92,104 C92,115 36,115 36,104 Z" fill="url(#gMetal)" stroke="#5b6578" stroke-width="1"/>
  <ellipse cx="64" cy="99" rx="28" ry="9" fill="#1b202a" stroke="#5b6578" stroke-width="1"/>
{paper_inside}
  <path d="M27,36 L35,99 C35,108 93,108 93,99 L101,36 C101,46 27,46 27,36 Z" fill="url(#gSmoked)" stroke="#6c778b" stroke-width="1.1"/>
  <polygon points="37,45 47,46 51,101 42,100" fill="#ffffff" fill-opacity="0.18"/>
  <path d="M26,34 C26,45 102,45 102,34 L101,42 C101,53 27,53 27,42 Z" fill="url(#gMetal)" stroke="#5b6578" stroke-width="1"/>
  <path d="M27,34 C27,45 101,45 101,34" fill="none" stroke="#f0f5fc" stroke-width="1.4" stroke-opacity="0.75"/>"""
    return svg_wrap(defs, body)


CORE_ICONS: Dict[Tuple[str, str], str] = {
    ("apps", "system-file-manager"): icon_system_file_manager(),
    ("apps", "utilities-terminal"): icon_utilities_terminal(),
    ("apps", "firefox"): icon_firefox(),
    ("apps", "accessories-text-editor"): icon_accessories_text_editor(),
    ("apps", "accessories-calculator"): icon_accessories_calculator(),
    ("apps", "preferences-system"): icon_preferences_system(),
    ("apps", "plasmadiscover"): icon_plasmadiscover(),
    ("apps", "utilities-system-monitor"): icon_utilities_system_monitor(),
    ("apps", "office-calendar"): icon_office_calendar(),
    ("apps", "multimedia-video-player"): icon_multimedia_video_player(),
    ("apps", "spectacle"): icon_spectacle(),
    ("apps", "calamares"): icon_calamares(),
    ("apps", "gparted"): icon_gparted(),
    ("apps", "filelight"): icon_filelight(),
    ("apps", "ark"): icon_ark(),
    ("apps", "wireshark"): icon_wireshark(),
    ("apps", "sint-overview"): icon_sint_overview(),
    ("places", "folder"): icon_folder(),
    ("places", "folder-downloads"): icon_folder_downloads(),
    ("places", "network-server"): icon_network_server(),
    ("places", "user-trash"): icon_user_trash(full=False),
    ("places", "user-trash-full"): icon_user_trash(full=True),
}


def build_all_icons() -> Dict[Tuple[str, str], str]:
    """Build all 174 canonical Sint 2.5D icons (150 apps + 24 places)."""
    icons: Dict[Tuple[str, str], str] = dict(CORE_ICONS)

    # Remaining 19 canonical places (16 folder variants + 3 hardware drives)
    for pname in catalog.ALL_PLACES:
        if ("places", pname) in icons:
            continue
        if pname in BESPOKE_PLACES:
            icons[("places", pname)] = svg_wrap(COMMON_DEFS, BESPOKE_PLACES[pname]())
        elif pname in FOLDER_EMBLEMS:
            em = FOLDER_EMBLEMS[pname]
            icons[("places", pname)] = svg_wrap(
                COMMON_DEFS, _folder_base(render_sint_folder_variant(em))
            )

    # Remaining 133 canonical apps (bespoke 2.5D objects + obsidian medallions)
    for aname in catalog.ALL_APPS:
        if ("apps", aname) in icons:
            continue
        if aname in BESPOKE_APPS:
            icons[("apps", aname)] = svg_wrap(COMMON_DEFS, BESPOKE_APPS[aname]())
        elif aname in APPS_48:
            base_col, glyph = APPS_48[aname]
            icons[("apps", aname)] = svg_wrap(
                COMMON_DEFS, render_sint_medallion(base_col, glyph)
            )
    return icons


ICONS: Dict[Tuple[str, str], str] = build_all_icons()


def sync_aliases_tsv(icons: Dict[Tuple[str, str], str]) -> int:
    """Update tanix-icon-theme-sint/aliases.tsv to cover all app, place, and status aliases."""
    aliases_path = SINT_ROOT.parent / "aliases.tsv"
    existing_status: List[Tuple[str, str, str]] = []
    existing_other: Dict[Tuple[str, str], str] = {}
    if aliases_path.exists():
        for raw in aliases_path.read_text(encoding="utf-8").splitlines():
            if not raw.strip():
                continue
            cat, alias, target = raw.split("\t")
            if cat == "status":
                existing_status.append((cat, alias, target))
            else:
                existing_other[(cat, alias)] = target

    # Merge baseline symlinks from tanix-minimal-skue + catalog EXTRA_*_LINKS
    skue_root = REPO / "modules" / "tanix" / "assets" / "icons" / "tanix-minimal-skue" / "scalable"
    app_links: Dict[str, str] = {}
    place_links: Dict[str, str] = {}

    if (skue_root / "apps").is_dir():
        for p in sorted((skue_root / "apps").iterdir()):
            if p.is_symlink() and p.suffix == ".svg":
                app_links[p.stem] = Path(os.readlink(p)).stem
    app_links.update(catalog.EXTRA_APP_LINKS)

    if (skue_root / "places").is_dir():
        for p in sorted((skue_root / "places").iterdir()):
            if p.is_symlink() and p.suffix == ".svg":
                place_links[p.stem] = Path(os.readlink(p)).stem
    place_links.update(catalog.EXTRA_PLACE_LINKS)

    # Preserve Sint-specific overrides (e.g., start-here -> sint-menubar, org.kde.kate -> accessories-text-editor)
    for (cat, alias), target in existing_other.items():
        if cat == "apps":
            app_links[alias] = target
        elif cat == "places":
            place_links[alias] = target

    # Drop any alias that collides with a canonical .svg or points to a missing target
    canonical_apps = {name for cat, name in icons if cat == "apps"} | {"sint-menubar"}
    canonical_places = {name for cat, name in icons if cat == "places"}

    rows: List[Tuple[str, str, str]] = []
    for alias, target in sorted(app_links.items()):
        if alias in canonical_apps or target not in canonical_apps:
            continue
        rows.append(("apps", alias, target))
    for alias, target in sorted(place_links.items()):
        if alias in canonical_places or target not in canonical_places:
            continue
        rows.append(("places", alias, target))
    rows.extend(existing_status)

    aliases_path.write_text("\n".join("\t".join(r) for r in rows) + "\n", encoding="utf-8")
    return len(rows)


def write_preview() -> Path:
    dock_icons = [
        ("apps", "sint-overview", "Overview"),
        ("apps", "system-file-manager", "Dolphin"),
        ("apps", "firefox", "Firefox"),
        ("apps", "accessories-text-editor", "Kate"),
        ("apps", "accessories-calculator", "KCalc"),
        ("apps", "utilities-terminal", "Konsole"),
        ("apps", "plasmadiscover", "Discover"),
        ("apps", "preferences-system", "Settings"),
        ("places", "folder-downloads", "Downloads"),
        ("places", "user-trash-full", "Trash"),
    ]
    dock_html = []
    for i, (cat, name, label) in enumerate(dock_icons):
        if i in (1, 8):
            dock_html.append('<div class="dock-sep"></div>')
        rel = f"../../modules/tanix/assets/icons/tanix-icon-theme-sint/scalable/{cat}/{name}.svg"
        dot = '<span class="dot"></span>' if name in ("system-file-manager", "utilities-terminal") else ""
        dock_html.append(
            f'<div class="dock-item" title="{label} ({cat}/{name})">'
            f'<img src="{rel}" alt="{label}"/>{dot}</div>'
        )

    cards = []
    for (cat, name) in sorted(ICONS.keys()):
        is_core = "1" if (cat, name) in CORE_ICONS else "0"
        old_rel = f"../icons-backup-2026-12-09/tanix-icon-theme-sint/scalable/{cat}/{name}.svg"
        new_rel = f"../../modules/tanix/assets/icons/tanix-icon-theme-sint/scalable/{cat}/{name}.svg"
        has_old = (BACKUP_SINT / cat / f"{name}.svg").exists()
        old_html = f'<img src="{old_rel}" loading="lazy" alt="old {name}"/>' if has_old else '<div class="none">New</div>'
        cards.append(
            f'<div class="card" data-cat="{cat}" data-core="{is_core}">'
            f'<div class="pair">'
            f'<div class="slot"><span>Before</span><div class="well">{old_html}</div></div>'
            f'<div class="slot"><span>Sint 2.5D</span><div class="well"><img class="sized" src="{new_rel}" loading="lazy" alt="new {name}"/></div></div>'
            f'</div>'
            f'<div class="lbl">{cat}/{name}</div>'
            f'</div>'
        )

    html = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8"/>
<meta name="viewport" content="width=device-width, initial-scale=1"/>
<title>Tanix Sint — Straight-Facing 2.5D Obsidian Icon Theme Showcase</title>
<style>
  :root {{
    --bg: #0c0e14;
    --card: #151822;
    --well: #1b202c;
    --border: #262c3b;
    --fg: #eef3fa;
    --muted: #8b96aa;
    --accent: #3584e4;
  }}
  body.light {{
    --bg: #eef2f7;
    --card: #ffffff;
    --well: #f4f7fb;
    --border: #d8e0ec;
    --fg: #111827;
    --muted: #64748b;
  }}
  * {{ box-sizing: border-box; }}
  body {{
    font-family: -apple-system, BlinkMacSystemFont, "Inter", "Segoe UI", sans-serif;
    background: var(--bg);
    color: var(--fg);
    margin: 0;
    padding: 24px;
    transition: background .2s ease, color .2s ease;
  }}
  .wrap {{ max-width: 1220px; margin: 0 auto; }}
  header {{
    display: flex;
    flex-wrap: wrap;
    justify-content: space-between;
    align-items: center;
    gap: 16px;
    margin-bottom: 20px;
  }}
  h1 {{ font-size: 1.45rem; margin: 0 0 4px; letter-spacing: -0.02em; }}
  p.sub {{ color: var(--muted); margin: 0; font-size: 0.88rem; }}
  .controls {{ display: flex; flex-wrap: wrap; gap: 8px; align-items: center; }}
  button {{
    background: var(--card);
    color: var(--fg);
    border: 1px solid var(--border);
    border-radius: 10px;
    padding: 7px 12px;
    font-size: 12px;
    font-weight: 600;
    cursor: pointer;
  }}
  button.active {{
    background: var(--accent);
    border-color: var(--accent);
    color: #fff;
  }}
  .dock-stage {{
    background: radial-gradient(ellipse at 50% 0%, #1d2536 0%, #090b10 75%);
    border: 1px solid #242a38;
    border-radius: 20px;
    padding: 26px 20px 18px;
    margin-bottom: 24px;
    display: flex;
    flex-direction: column;
    align-items: center;
    gap: 12px;
  }}
  .dock-label {{
    font-size: 11px;
    text-transform: uppercase;
    letter-spacing: 0.08em;
    color: #94a3b8;
  }}
  .dock {{
    display: flex;
    align-items: center;
    gap: 10px;
    padding: 10px 14px;
    background: rgba(23, 25, 30, 0.92);
    border: 1px solid #2c3039;
    border-radius: 18px;
    box-shadow: 0 18px 40px rgba(0,0,0,0.55);
    overflow-x: auto;
    max-width: 100%;
  }}
  .dock-item {{
    position: relative;
    width: 48px;
    height: 48px;
    display: flex;
    align-items: center;
    justify-content: center;
    flex: 0 0 auto;
    transition: transform .16s ease;
  }}
  .dock-item:hover {{ transform: translateY(-5px) scale(1.12); }}
  .dock-item img {{ width: 46px; height: 46px; object-fit: contain; }}
  .dock-item .dot {{
    position: absolute;
    bottom: -6px;
    width: 4px;
    height: 4px;
    border-radius: 50%;
    background: #62b4ff;
  }}
  .dock-sep {{ width: 1px; height: 32px; background: rgba(255,255,255,0.14); flex: 0 0 auto; }}
  .grid {{
    display: grid;
    grid-template-columns: repeat(auto-fill, minmax(248px, 1fr));
    gap: 14px;
  }}
  .card {{
    background: var(--card);
    border: 1px solid var(--border);
    border-radius: 16px;
    padding: 14px;
    text-align: center;
  }}
  .pair {{ display: flex; justify-content: space-between; align-items: center; gap: 10px; }}
  .slot {{ flex: 1; }}
  .slot span {{ display: block; font-size: 11px; color: var(--muted); margin-bottom: 6px; font-weight: 600; }}
  .well {{
    height: 108px;
    border-radius: 12px;
    background: var(--well);
    border: 1px solid var(--border);
    display: flex;
    align-items: center;
    justify-content: center;
  }}
  .well img {{ width: 88px; height: 88px; object-fit: contain; }}
  body[data-size="48"] .well img.sized {{ width: 48px; height: 48px; }}
  body[data-size="24"] .well img.sized {{ width: 24px; height: 24px; }}
  .none {{ color: var(--muted); font-size: 12px; }}
  .lbl {{
    margin-top: 10px;
    font-family: ui-monospace, SFMono-Regular, Menlo, monospace;
    font-size: 11.5px;
    color: var(--fg);
    opacity: 0.88;
  }}
</style>
</head>
<body data-size="88">
<div class="wrap">
  <header>
    <div>
      <h1>Tanix Sint — Straight-Facing 2.5D Obsidian Icons ({len(ICONS)} icons)</h1>
      <p class="sub">Pure Qt SVG Tiny vector icons &middot; Straight-on orthographic 2.5D &middot; Before vs Fixed Sint 2.5D</p>
    </div>
    <div class="controls">
      <button id="themeBtn" onclick="document.body.classList.toggle('light'); this.textContent = document.body.classList.contains('light') ? 'Dark Surface' : 'Light Surface';">Light Surface</button>
      <button class="sizeBtn active" onclick="setSize('88', this)">88px</button>
      <button class="sizeBtn" onclick="setSize('48', this)">48px Dock</button>
      <button class="sizeBtn" onclick="setSize('24', this)">24px Menu</button>
      <button class="catBtn active" onclick="setCat('all', this)">All ({len(ICONS)})</button>
      <button class="catBtn" onclick="setCat('core', this)">Core ({len(CORE_ICONS)})</button>
      <button class="catBtn" onclick="setCat('apps', this)">Apps ({sum(1 for c, _ in ICONS if c == 'apps')})</button>
      <button class="catBtn" onclick="setCat('places', this)">Places ({sum(1 for c, _ in ICONS if c == 'places')})</button>
    </div>
  </header>

  <section class="dock-stage">
    <div class="dock-label">Live Sint Matte Dock Preview (#17191E &middot; 48px icons)</div>
    <div class="dock">{"".join(dock_html)}</div>
  </section>

  <div class="grid">{"".join(cards)}</div>
</div>
<script>
  const params = new URLSearchParams(location.search);
  if (params.get('theme') === 'light') {{
    document.body.classList.add('light');
    document.getElementById('themeBtn').textContent = 'Dark Surface';
  }}
  function setSize(sz, btn) {{
    document.body.setAttribute('data-size', sz);
    document.querySelectorAll('.sizeBtn').forEach(b => b.classList.remove('active'));
    btn.classList.add('active');
  }}
  function setCat(cat, btn) {{
    document.querySelectorAll('.catBtn').forEach(b => b.classList.remove('active'));
    if (btn) btn.classList.add('active');
    document.querySelectorAll('.card').forEach(c => {{
      const show = cat === 'all' || (cat === 'core' ? c.dataset.core === '1' : c.dataset.cat === cat);
      c.style.display = show ? '' : 'none';
    }});
  }}
  const initCat = params.get('cat');
  if (initCat) {{
    const btn = document.querySelector(`.catBtn[onclick*="'${{initCat}}'"]`);
    setCat(initCat, btn);
  }}
</script>
</body>
</html>
"""
    PREVIEW_HTML.write_text(html, encoding="utf-8")
    return PREVIEW_HTML


def main() -> int:
    xml_errs = 0
    tiny_viols = 0
    total_bytes = 0

    for (cat, name), content in ICONS.items():
        out = SINT_ROOT / cat / f"{name}.svg"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(content, encoding="utf-8")
        total_bytes += out.stat().st_size
        try:
            tree = ET.parse(out)
            for elem in tree.getroot().iter():
                tag = elem.tag.split("}")[-1]
                if tag in FORBIDDEN_TAGS:
                    tiny_viols += 1
                    print(f"TINY VIOL: {cat}/{name}.svg has <{tag}>", file=sys.stderr)
        except Exception as e:
            xml_errs += 1
            print(f"XML ERR: {cat}/{name}.svg: {e}", file=sys.stderr)

    alias_count = sync_aliases_tsv(ICONS)
    preview = write_preview()
    print(f"Generated {len(ICONS)} pure vector SVGs ({total_bytes / 1024:.1f} KB total) | {alias_count} aliases")
    print(f"XML errors: {xml_errs} | Qt SVG Tiny violations: {tiny_viols}")
    print(f"Preview written to: {preview}")
    return 1 if (xml_errs or tiny_viols) else 0


if __name__ == "__main__":
    raise SystemExit(main())
