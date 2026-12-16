#!/usr/bin/env python3
"""Slice Nano Banana sprite sheets into Qt-SVG-Tiny-compliant icons for tanix-icon-theme-sint.

Usage:
  python3 branding/icon-themes/slice_sint_sheets.py \
    --sheet1 ~/Downloads/sint-sheet1.png \
    --sheet2 ~/Downloads/sint-sheet2.png \
    --sheet3 ~/Downloads/sint-sheet3.png \
    --size 256

Requires Pillow (`pip install pillow`) — if missing, falls back to macOS `sips`
or prompts to install Pillow into `.venv-icons`.
"""

from __future__ import annotations

import argparse
import base64
import io
import os
import sys
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import List, Tuple

REPO = Path(__file__).resolve().parents[2]
SINT_ROOT = REPO / "modules" / "tanix" / "assets" / "icons" / "tanix-icon-theme-sint" / "scalable"
BACKUP_SINT = REPO / "branding" / "icons-backup-2026-12-09" / "tanix-icon-theme-sint" / "scalable"
PREVIEW_HTML = REPO / "branding" / "icon-themes" / "sint-nb3-preview.html"

SHEET1_GRID: Tuple[int, int, List[Tuple[str, str]]] = (
    3,
    3,
    [
        ("apps", "system-file-manager"),
        ("apps", "utilities-terminal"),
        ("apps", "firefox"),
        ("apps", "accessories-text-editor"),
        ("apps", "accessories-calculator"),
        ("apps", "preferences-system"),
        ("apps", "plasmadiscover"),
        ("apps", "utilities-system-monitor"),
        ("apps", "office-calendar"),
    ],
)

SHEET2_GRID: Tuple[int, int, List[Tuple[str, str]]] = (
    3,
    3,
    [
        ("apps", "multimedia-video-player"),
        ("apps", "spectacle"),
        ("apps", "calamares"),
        ("apps", "gparted"),
        ("apps", "filelight"),
        ("apps", "ark"),
        ("apps", "wireshark"),
        ("apps", "sint-overview"),
        ("places", "folder"),
    ],
)

SHEET3_GRID: Tuple[int, int, List[Tuple[str, str]]] = (
    2,
    2,
    [
        ("places", "folder-downloads"),
        ("places", "network-server"),
        ("places", "user-trash"),
        ("places", "user-trash-full"),
    ],
)


def strip_outer_white(cell, threshold: int = 244):
    """Flood-fill opaque outer white background to alpha=0 if image lacks transparency."""
    from collections import deque

    cell = cell.convert("RGBA")
    w, h = cell.size
    px = cell.load()
    corners = [(0, 0), (w - 1, 0), (0, h - 1), (w - 1, h - 1)]
    if all(px[x, y][3] < 10 for x, y in corners):
        return cell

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
    return cell


def trim_and_center(cell, target_size: int, pad_ratio: float = 0.08):
    """Trim transparent padding around icon, center on square canvas, and resize."""
    from PIL import Image

    cell = strip_outer_white(cell)
    bbox = cell.getbbox()
    cropped = cell.crop(bbox) if bbox else cell

    inner = int(round(target_size * (1.0 - 2.0 * pad_ratio)))
    cw, ch = cropped.size
    scale = min(inner / max(cw, 1), inner / max(ch, 1))
    nw, nh = max(1, int(round(cw * scale))), max(1, int(round(ch * scale)))
    resized = cropped.resize((nw, nh), Image.Resampling.LANCZOS)

    canvas = Image.new("RGBA", (target_size, target_size), (0, 0, 0, 0))
    ox = (target_size - nw) // 2
    oy = (target_size - nh) // 2
    canvas.paste(resized, (ox, oy), resized)
    return canvas


def write_qt_svg(img, target_svg: Path, size: int) -> None:
    buf = io.BytesIO()
    img.save(buf, format="PNG", optimize=True)
    b64 = base64.b64encode(buf.getvalue()).decode("ascii")
    svg = (
        f'<svg xmlns="http://www.w3.org/2000/svg" '
        f'width="{size}" height="{size}" viewBox="0 0 {size} {size}">\n'
        f'  <image width="{size}" height="{size}" '
        f'href="data:image/png;base64,{b64}"/>\n'
        f"</svg>\n"
    )
    target_svg.parent.mkdir(parents=True, exist_ok=True)
    target_svg.write_text(svg, encoding="utf-8")
    ET.parse(target_svg)


def slice_sheet(path: Path, cols: int, rows: int, mapping: List[Tuple[str, str]], size: int) -> List[Tuple[str, str]]:
    from PIL import Image

    sheet = Image.open(path).convert("RGBA")
    w, h = sheet.size
    cw, ch = w / cols, h / rows
    written: List[Tuple[str, str]] = []

    for idx, (cat, name) in enumerate(mapping):
        r, c = divmod(idx, cols)
        box = (int(round(c * cw)), int(round(r * ch)), int(round((c + 1) * cw)), int(round((r + 1) * ch)))
        icon = trim_and_center(sheet.crop(box), size)
        out_svg = SINT_ROOT / cat / f"{name}.svg"
        write_qt_svg(icon, out_svg, size)
        written.append((cat, name))
        print(f"  wrote {cat}/{name}.svg ({out_svg.stat().st_size // 1024} KB)")
    return written


def write_preview(written: List[Tuple[str, str]]) -> Path:
    cards = []
    for cat, name in written:
        old_rel = f"../icons-backup-2026-12-09/tanix-icon-theme-sint/scalable/{cat}/{name}.svg"
        new_rel = f"../../modules/tanix/assets/icons/tanix-icon-theme-sint/scalable/{cat}/{name}.svg"
        has_old = (BACKUP_SINT / cat / f"{name}.svg").exists()
        old_html = f'<img src="{old_rel}" alt="old {name}"/>' if has_old else '<div class="none">New</div>'
        cards.append(
            f'<div class="card"><div class="pair">'
            f'<div><span>Before</span>{old_html}</div>'
            f'<div><span>NB3</span><img src="{new_rel}" alt="new {name}"/></div>'
            f'</div><div class="lbl">{cat}/{name}</div></div>'
        )
    html = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8"/>
<meta name="viewport" content="width=device-width, initial-scale=1"/>
<title>Tanix Sint — Nano Banana 3 Icon Upgrade</title>
<style>
  body {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif; background: #12151c; color: #e6edf7; margin: 16px; }}
  .grid {{ display: grid; grid-template-columns: repeat(auto-fill, minmax(220px, 1fr)); gap: 12px; }}
  .card {{ background: #191d27; border: 1px solid #262c3a; border-radius: 14px; padding: 12px; text-align: center; }}
  .pair {{ display: flex; justify-content: space-around; align-items: center; gap: 10px; }}
  .pair span {{ display: block; font-size: 11px; color: #94a3b8; margin-bottom: 4px; }}
  .pair img {{ width: 96px; height: 96px; object-fit: contain; }}
  .none {{ width: 96px; height: 96px; line-height: 96px; color: #64748b; font-size: 12px; }}
  .lbl {{ margin-top: 8px; font-family: ui-monospace, SFMono-Regular, monospace; font-size: 11px; color: #cbd5e1; }}
</style>
</head>
<body>
<h1>Tanix Sint Icons — Before vs Nano Banana 3</h1>
<div class="grid">{"".join(cards)}</div>
</body>
</html>
"""
    PREVIEW_HTML.write_text(html, encoding="utf-8")
    return PREVIEW_HTML


def main() -> int:
    parser = argparse.ArgumentParser(description="Slice Nano Banana sprite sheets into tanix-icon-theme-sint SVGs.")
    parser.add_argument("--sheet1", type=Path, help="Path to Sheet 1 (3x3 core apps).")
    parser.add_argument("--sheet2", type=Path, help="Path to Sheet 2 (3x3 media/system/folder).")
    parser.add_argument("--sheet3", type=Path, help="Path to Sheet 3 (2x2 places/trash).")
    parser.add_argument("--size", type=int, default=256, help="Output icon resolution inside SVG (default: 256).")
    args = parser.parse_args()

    try:
        import PIL  # noqa: F401
    except ImportError:
        print("Pillow is required. Install it with: python3 -m pip install pillow", file=sys.stderr)
        return 1

    written: List[Tuple[str, str]] = []
    for arg, spec in ((args.sheet1, SHEET1_GRID), (args.sheet2, SHEET2_GRID), (args.sheet3, SHEET3_GRID)):
        if arg:
            cols, rows, mapping = spec
            print(f"Slicing {arg} ({cols}x{rows})...")
            written.extend(slice_sheet(arg, cols, rows, mapping, args.size))

    if not written:
        parser.print_help()
        return 2

    preview = write_preview(written)
    print(f"Done! {len(written)} icons updated. Preview: {preview}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
