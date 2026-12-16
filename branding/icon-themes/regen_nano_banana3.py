#!/usr/bin/env python3
"""Re-create all Tanix icon themes with Gemini Nano Banana 2.1 (gemini-nano-banana-2.1).

Generates high-craft PNG icons via the Gemini Interactions API, removes solid
outer backgrounds when needed, and wraps each downscaled icon in a
Qt-SVG-Tiny-compliant `.svg` (zero <filter>, <mask>, <clipPath>, or <pattern>
tags) so every theme remains 100% `.svg` with all existing symlinks and
monochrome `.ColorScheme-Text` status/ icons preserved.

Usage:
  python3 -m venv .venv-icons && source .venv-icons/bin/activate
  pip install --upgrade google-genai pillow
  export GEMINI_API_KEY="your-paid-gemini-api-key"

  # Dry-run inventory & cost estimate across all 7 themes:
  python3 branding/icon-themes/regen_nano_banana3.py --dry-run

  # Regenerate the default active theme first (22 icons, ~$0.74):
  python3 branding/icon-themes/regen_nano_banana3.py --themes tanix-icon-theme-sint

  # Regenerate all 7 themes (1,072 canonical app + place icons, resumable):
  python3 branding/icon-themes/regen_nano_banana3.py --themes all --workers 4 --resume
"""

from __future__ import annotations

import argparse
import base64
import concurrent.futures
import io
import json
import os
import sys
import time
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Dict, List, Optional, Tuple

REPO = Path(__file__).resolve().parents[2]
ICONS_ROOT = REPO / "modules" / "tanix" / "assets" / "icons"
BACKUP_ROOT = REPO / "branding" / "icons-backup-2026-12-09"
CACHE_ROOT = REPO / "branding" / "icon-themes" / ".nb3-cache"
PREVIEW_HTML = REPO / "branding" / "icon-themes" / "nano-banana-preview.html"

MODEL_ID = "gemini-nano-banana-2.1"
FORBIDDEN_TAGS = {"filter", "mask", "clipPath", "pattern"}

# Theme art-direction specs matching each Tanix theme's established design language
THEME_STYLES: Dict[str, Dict[str, str]] = {
    "tanix-icon-theme-sint": {
        "label": "Tanix Sint (Obsidian Freeform 2.5D)",
        "style": (
            "Freeform 2.5D standalone physical-object desktop icon for an obsidian-dark "
            "Linux desktop (accent #3584E4, matte graphite #1E222B, brushed aluminum, "
            "subtle sapphire edge rim light). No outer squircle box or tile background—just "
            "the sculpted object floating cleanly on a true transparent background with soft "
            "studio top-left lighting, crisp bevels, and high contrast at 48px."
        ),
        "skip_names": "sint-menubar",  # Keep monochrome top-bar icon as vector SVG
    },
    "b2f": {
        "label": "Tanix B2F (Neo-Skeuomorphic 3D)",
        "style": (
            "Neo-skeuomorphic 3D standalone physical object desktop icon with rich tactile "
            "materials (brushed titanium, ceramic ivory, anodized cobalt/tangerine/gold accents, "
            "polished glass optics). No enclosing tile or frame—standalone 3D object centered on "
            "a true transparent background with crisp studio highlights and grounded micro-depth."
        ),
        "skip_names": "",
    },
    "tanix-icon-theme-kiwi": {
        "label": "Tanix Kiwi (Modern Glossy Squircle)",
        "style": (
            "Modern macOS-inspired rounded squircle app icon with smooth layered gradients, "
            "soft specular top sheen, subtle inner rim lighting, and a bold centered 3D-extruded "
            "symbol. Crisp silhouette on a true transparent background, vibrant yet refined palette."
        ),
        "skip_names": "kiwi-menubar,pear-menubar",
    },
    "tanix-minimal-skue": {
        "label": "Tanix Minimal Skue (Skeuomorphic Tray)",
        "style": (
            "Tactile skeuomorphic desktop icon: a deep sculpted rounded-square tray with soft "
            "metallic bezel, recessed inner well, and a detailed 3D hero object resting inside "
            "with realistic specular reflections. Centered on a true transparent background."
        ),
        "skip_names": "",
    },
    "tanix-glass": {
        "label": "Tanix Glass (Frosted Tinted Glass Disc)",
        "style": (
            "Frosted translucent tinted-glass circular disc icon with a luminous refracted outer "
            "rim, subtle milky inner bevel, delicate top-left glass specular sheen, and a crisp "
            "engraved/floating central glyph. Centered on a true transparent background."
        ),
        "skip_names": "",
    },
    "tanix-minimal-3d": {
        "label": "Tanix Minimal 3D (Beveled 3D Squircle)",
        "style": (
            "Clean minimalist 3D beveled squircle desktop icon with smooth satin-gloss surface, "
            "soft pillowed edges, gentle ambient occlusion, and a bold geometric raised central "
            "emblem. Centered on a true transparent background."
        ),
        "skip_names": "",
    },
    "tanix-minimal": {
        "label": "Tanix Minimal (Clean Flat Geometric)",
        "style": (
            "Ultra-crisp modern flat geometric squircle desktop icon with harmonious two-tone "
            "matte surfaces, razor-sharp edges, high-contrast minimal central symbol, and zero "
            "photoreal clutter. Centered on a true transparent background."
        ),
        "skip_names": "",
    },
}

# Friendly subject descriptions for common Freedesktop icon names
ICON_SUBJECTS: Dict[str, str] = {
    "system-file-manager": "desktop file manager cabinet / sleek blue folder explorer",
    "utilities-terminal": "dark developer command-line terminal window with glowing >_ prompt",
    "accessories-text-editor": "modern code and text editor notepad with sleek stylus pen",
    "accessories-calculator": "precision pocket calculator with tactile keys and crisp display",
    "preferences-system": "precision machined mechanical gear / system control sliders",
    "plasmadiscover": "software store shopping bag / glowing app package cube",
    "utilities-system-monitor": "real-time system telemetry monitor with luminous pulse waveform",
    "office-calendar": "desk calendar block with clean header band and date grid",
    "multimedia-video-player": "cinema media player clapperboard / translucent play prism",
    "spectacle": "precision camera viewfinder lens for capturing screenshots",
    "calamares": "OS system installer downward install arrow onto sleek SSD drive",
    "gparted": "disk partition manager hard drive platter with colored storage slices",
    "filelight": "radial sunburst disk usage analyzer ring chart",
    "ark": "zipped archive package box with metallic zipper pull",
    "firefox": "stylized glowing fox encircling a sapphire globe web browser",
    "wireshark": "sleek metallic shark fin slicing through digital network packet waves",
    "sint-overview": "workspace overview multi-window grid cards fanned in depth",
    "folder": "sleek 2.5D blue desktop folder (#3584E4) with subtle front lip",
    "folder-downloads": "sleek blue desktop folder with embossed downward download arrow",
    "user-trash": "modern sculpted translucent/metallic desktop trash bin",
    "network-server": "sleek stacked rack server blade with subtle glowing blue status LEDs",
    "start-here-kde-plasma": "Tanix 3D isometric interlocking Triad emblem in frost blue",
}


def humanize_icon_name(name: str, category: str) -> str:
    if name in ICON_SUBJECTS:
        return ICON_SUBJECTS[name]
    cleaned = name.replace(".", " ").replace("-", " ").replace("_", " ")
    if category == "places":
        return f"desktop {cleaned} icon"
    return f"desktop application icon representing {cleaned}"


def discover_icons(themes: List[str]) -> List[Tuple[str, str, str, Path]]:
    """Return list of (theme, category, icon_name, svg_path) for canonical SVGs."""
    items: List[Tuple[str, str, str, Path]] = []
    for theme in themes:
        tdir = ICONS_ROOT / theme
        if not tdir.is_dir():
            print(f"[warn] theme directory missing: {tdir}", file=sys.stderr)
            continue
        skip = {s.strip() for s in THEME_STYLES[theme].get("skip_names", "").split(",") if s.strip()}
        for cat in ("apps", "places"):
            cdir = tdir / "scalable" / cat
            if not cdir.is_dir():
                continue
            for entry in sorted(cdir.iterdir()):
                if entry.suffix == ".svg" and not entry.is_symlink():
                    if entry.stem in skip:
                        continue
                    items.append((theme, cat, entry.stem, entry))
    return items


def build_prompt(theme: str, category: str, name: str) -> str:
    spec = THEME_STYLES[theme]
    subject = humanize_icon_name(name, category)
    return (
        f"Design a single iconic desktop OS icon for '{name}': {subject}. "
        f"Style: {spec['style']} "
        "Composition: perfectly centered, filling ~84% of a 1:1 square canvas with even "
        "transparent padding so nothing is clipped. No text, no watermarks, no background "
        "checkerboard—true alpha transparency outside the icon silhouette. Must read "
        "instantly at both 256px and 32px."
    )


def _strip_outer_bg(img, threshold: int = 244):
    """Flood-fill opaque outer white background to alpha=0 if PNG lacks alpha."""
    from collections import deque

    img = img.convert("RGBA")
    w, h = img.size
    px = img.load()
    corners = [(0, 0), (w - 1, 0), (0, h - 1), (w - 1, h - 1)]
    if all(px[x, y][3] < 10 for x, y in corners):
        return img

    visited = bytearray(w * h)
    q = deque()
    for x, y in corners:
        r, g, b, a = px[x, y]
        if a > 0 and r >= threshold and g >= threshold and b >= threshold:
            visited[y * w + x] = 1
            q.append((x, y))

    while q:
        x, y = q.popleft()
        px[x, y] = (0, 0, 0, 0)
        for nx, ny in ((x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1)):
            if 0 <= nx < w and 0 <= ny < h:
                idx = ny * w + nx
                if not visited[idx]:
                    r, g, b, a = px[nx, ny]
                    if r >= threshold and g >= threshold and b >= threshold:
                        visited[idx] = 1
                        q.append((nx, ny))
    return img


def png_bytes_to_qt_svg(png_bytes: bytes, size: int) -> str:
    """Strip outer white if opaque, resize to size x size, and wrap in Qt SVG Tiny compliant SVG."""
    from PIL import Image

    img = _strip_outer_bg(Image.open(io.BytesIO(png_bytes)))
    if img.size != (size, size):
        img = img.resize((size, size), Image.Resampling.LANCZOS)

    out = io.BytesIO()
    img.save(out, format="PNG", optimize=True)
    b64 = base64.b64encode(out.getvalue()).decode("ascii")
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" '
        f'width="{size}" height="{size}" viewBox="0 0 {size} {size}">\n'
        f'  <image width="{size}" height="{size}" '
        f'href="data:image/png;base64,{b64}"/>\n'
        f"</svg>\n"
    )


def generate_one(
    client,
    theme: str,
    category: str,
    name: str,
    target_svg: Path,
    size: int,
    image_size: str,
    resume: bool,
    retries: int = 3,
) -> Tuple[str, str]:
    """Generate a single icon with Nano Banana 3 and write Qt-safe SVG."""
    cache_png = CACHE_ROOT / theme / category / f"{name}.png"
    cache_png.parent.mkdir(parents=True, exist_ok=True)

    if resume and cache_png.exists():
        svg_text = png_bytes_to_qt_svg(cache_png.read_bytes(), size)
        target_svg.write_text(svg_text, encoding="utf-8")
        return (f"{theme}/{category}/{name}", "cached")

    prompt = build_prompt(theme, category, name)

    last_err: Optional[Exception] = None
    for attempt in range(1, retries + 1):
        try:
            # Prefer Nano Banana 2.1 Interactions API
            if hasattr(client, "interactions"):
                resp = client.interactions.create(
                    model=MODEL_ID,
                    input=prompt,
                    response_format={
                        "type": "image",
                        "mime_type": "image/png",
                        "aspect_ratio": "1:1",
                        "image_size": image_size,
                    },
                )
                png_bytes = _extract_png_from_interaction(resp)
            else:
                from google.genai import types

                resp = client.models.generate_content(
                    model=MODEL_ID,
                    contents=prompt,
                    config=types.GenerateContentConfig(
                        response_modalities=["IMAGE"],
                    ),
                )
                png_bytes = _extract_png_from_generate_content(resp)

            if not png_bytes:
                raise RuntimeError("No image bytes returned by Nano Banana 3")

            cache_png.write_bytes(png_bytes)
            svg_text = png_bytes_to_qt_svg(png_bytes, size)
            target_svg.write_text(svg_text, encoding="utf-8")
            return (f"{theme}/{category}/{name}", "ok")
        except Exception as exc:
            last_err = exc
            if attempt < retries:
                time.sleep(2.0 * attempt)

    return (f"{theme}/{category}/{name}", f"error: {last_err}")


def _extract_png_from_interaction(resp) -> Optional[bytes]:
    out_img = getattr(resp, "output_image", None)
    if out_img and getattr(out_img, "data", None):
        data = out_img.data
        return data if isinstance(data, bytes) else base64.b64decode(data)
    outputs = getattr(resp, "outputs", None) or getattr(resp, "steps", None) or []
    for item in outputs:
        data = getattr(item, "data", None)
        if isinstance(data, bytes):
            return data
        if isinstance(data, str):
            return base64.b64decode(data)
        content = getattr(item, "content", None) or []
        for part in content:
            pdata = getattr(part, "data", None)
            if isinstance(pdata, bytes):
                return pdata
            if isinstance(pdata, str):
                return base64.b64decode(pdata)
    return None


def _extract_png_from_generate_content(resp) -> Optional[bytes]:
    for cand in getattr(resp, "candidates", []) or []:
        content = getattr(cand, "content", None)
        for part in getattr(content, "parts", []) or []:
            inline = getattr(part, "inline_data", None)
            if inline and getattr(inline, "data", None):
                data = inline.data
                return data if isinstance(data, bytes) else base64.b64decode(data)
    return None


def verify_themes(themes: List[str]) -> Tuple[int, int, int]:
    xml_errs = tiny_viols = broken_links = 0
    for theme in themes:
        tdir = ICONS_ROOT / theme
        for cat in ("apps", "places", "status"):
            cdir = tdir / "scalable" / cat
            if not cdir.is_dir():
                continue
            for p in cdir.iterdir():
                if p.is_symlink():
                    if not (cdir / os.readlink(p)).exists():
                        broken_links += 1
                elif p.suffix == ".svg":
                    try:
                        tree = ET.parse(p)
                        for elem in tree.getroot().iter():
                            if elem.tag.split("}")[-1] in FORBIDDEN_TAGS:
                                tiny_viols += 1
                    except Exception:
                        xml_errs += 1
    return xml_errs, tiny_viols, broken_links


def write_mobile_preview(items: List[Tuple[str, str, str, Path]]) -> Path:
    """Generate a mobile-friendly HTML before/after comparison page with large icons."""
    by_theme: Dict[str, List[Tuple[str, str]]] = {}
    for theme, cat, name, _ in items:
        by_theme.setdefault(theme, []).append((cat, name))

    sections = []
    for theme, entries in by_theme.items():
        cards = []
        for cat, name in entries:
            old_rel = f"../icons-backup-2026-12-09/{theme}/scalable/{cat}/{name}.svg"
            new_rel = f"../../modules/tanix/assets/icons/{theme}/scalable/{cat}/{name}.svg"
            cards.append(
                f'<div class="card"><div class="pair">'
                f'<div><span>Before</span><img src="{old_rel}" loading="lazy" alt="old {name}"/></div>'
                f'<div><span>NB3</span><img src="{new_rel}" loading="lazy" alt="new {name}"/></div>'
                f'</div><div class="lbl">{cat}/{name}</div></div>'
            )
        sections.append(
            f'<h2>{THEME_STYLES[theme]["label"]} ({len(entries)})</h2>'
            f'<div class="grid">{"".join(cards)}</div>'
        )

    html = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8"/>
<meta name="viewport" content="width=device-width, initial-scale=1"/>
<title>Tanix Nano Banana 3 Icon Upgrade — Before vs After</title>
<style>
  body {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif; background: #12151c; color: #e6edf7; margin: 16px; }}
  h1 {{ font-size: 1.4rem; margin-bottom: 4px; }}
  p.sub {{ color: #94a3b8; margin-top: 0; font-size: 0.9rem; }}
  h2 {{ margin-top: 28px; border-bottom: 1px solid #262c3a; padding-bottom: 6px; font-size: 1.1rem; }}
  .grid {{ display: grid; grid-template-columns: repeat(auto-fill, minmax(220px, 1fr)); gap: 12px; }}
  .card {{ background: #191d27; border: 1px solid #262c3a; border-radius: 14px; padding: 12px; text-align: center; }}
  .pair {{ display: flex; justify-content: space-around; align-items: center; gap: 10px; }}
  .pair span {{ display: block; font-size: 11px; color: #94a3b8; margin-bottom: 4px; }}
  .pair img {{ width: 88px; height: 88px; object-fit: contain; }}
  .lbl {{ margin-top: 8px; font-family: ui-monospace, SFMono-Regular, monospace; font-size: 11px; color: #cbd5e1; word-break: break-all; }}
</style>
</head>
<body>
<h1>Tanix Icons — Nano Banana 3 Upgrade Showcase</h1>
<p class="sub">{len(items)} canonical icons across {len(by_theme)} theme(s) &middot; Backup: branding/icons-backup-2026-12-09/</p>
{"".join(sections)}
</body>
</html>
"""
    PREVIEW_HTML.write_text(html, encoding="utf-8")
    return PREVIEW_HTML


def main() -> int:
    parser = argparse.ArgumentParser(description="Regenerate Tanix icon themes using Gemini Nano Banana 3.")
    parser.add_argument(
        "--themes",
        nargs="+",
        default=["all"],
        help="Theme directory names or 'all' (default: all).",
    )
    parser.add_argument("--size", type=int, default=256, help="Embedded PNG pixel size inside SVG (default: 256).")
    parser.add_argument("--image-size", default="1K", choices=["1K", "2K"], help="Nano Banana 3 generation resolution.")
    parser.add_argument("--workers", type=int, default=4, help="Parallel API workers (default: 4).")
    parser.add_argument("--resume", action="store_true", help="Reuse cached PNGs from .nb3-cache if present.")
    parser.add_argument("--dry-run", action="store_true", help="List counts and estimated API cost without calling API.")
    args = parser.parse_args()

    themes = list(THEME_STYLES.keys()) if "all" in args.themes else args.themes
    for t in themes:
        if t not in THEME_STYLES:
            print(f"Unknown theme: {t}. Valid: {', '.join(THEME_STYLES)}", file=sys.stderr)
            return 2

    items = discover_icons(themes)
    est_std = len(items) * (0.0336 if args.image_size == "1K" else 0.0504)
    print(f"Model: {MODEL_ID} | Output: {args.size}x{args.size} RGBA PNG wrapped in Qt-safe SVG")
    print(f"Themes ({len(themes)}): {', '.join(themes)}")
    print(f"Canonical icons to regenerate (apps + places, keeping status/ vector SVGs): {len(items)}")
    print(f"Estimated Gemini API cost (@ {args.image_size} standard tier): ~${est_std:.2f} USD")

    if args.dry_run:
        counts: Dict[str, int] = {}
        for t, _, _, _ in items:
            counts[t] = counts.get(t, 0) + 1
        for t in themes:
            print(f"  - {t:24s}: {counts.get(t, 0):4d} icons")
        return 0

    api_key = os.environ.get("GEMINI_API_KEY") or os.environ.get("GOOGLE_API_KEY")
    if not api_key:
        print(
            "ERROR: GEMINI_API_KEY is not set. Export your paid Gemini API key and re-run:\n"
            "  export GEMINI_API_KEY='...'",
            file=sys.stderr,
        )
        return 1

    try:
        from google import genai
        from PIL import Image  # noqa: F401
    except ImportError as exc:
        print(
            f"ERROR: Missing dependency ({exc}). Install with:\n"
            "  pip install --upgrade google-genai pillow",
            file=sys.stderr,
        )
        return 1

    client = genai.Client(api_key=api_key)
    ok = cached = errs = 0

    with concurrent.futures.ThreadPoolExecutor(max_workers=args.workers) as pool:
        futs = [
            pool.submit(
                generate_one,
                client,
                theme,
                cat,
                name,
                path,
                args.size,
                args.image_size,
                args.resume,
            )
            for theme, cat, name, path in items
        ]
        for idx, fut in enumerate(concurrent.futures.as_completed(futs), 1):
            key, status = fut.result()
            if status == "ok":
                ok += 1
            elif status == "cached":
                cached += 1
            else:
                errs += 1
                print(f"[{idx}/{len(items)}] FAIL {key}: {status}", file=sys.stderr)
            if idx % 10 == 0 or idx == len(items):
                print(f"[{idx}/{len(items)}] ok={ok} cached={cached} errs={errs}")

    xml_errs, tiny_viols, broken = verify_themes(themes)
    preview = write_mobile_preview(items)
    print(f"Verification: xml_errors={xml_errs} qt_tiny_violations={tiny_viols} broken_symlinks={broken}")
    print(f"Mobile comparison preview: {preview}")
    return 1 if (errs or xml_errs or tiny_viols or broken) else 0


if __name__ == "__main__":
    raise SystemExit(main())
