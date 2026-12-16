"""Master build & verification script for all 4 Tanix icon themes.

Builds:
  - modules/tanix/assets/icons/tanix-minimal
  - modules/tanix/assets/icons/tanix-minimal-3d
  - modules/tanix/assets/icons/tanix-glass
  - modules/tanix/assets/icons/tanix-minimal-skue

Verifies:
  1. Every SVG across all 4 themes parses as valid XML.
  2. Zero unsupported Qt SVG Tiny tags (<filter>, <mask>, <clipPath>, <pattern>).
  3. Zero broken symlinks.
  4. Exact 100% parity (identical canonical SVGs and identical symlinks) across all 4 themes.
  5. Generates branding/icon-themes/preview.html for side-by-side visual inspection.
"""
import os
import sys
import xml.etree.ElementTree as ET

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", ".."))
ICONS_ROOT = os.path.join(REPO, "modules", "tanix", "assets", "icons")
BACKUP_SKUE = os.path.join(REPO, "branding", "icons-backup-2026-11-30", "tanix-minimal-skue")

sys.path.insert(0, HERE)

from catalog import (
    ALL_APPS,
    ALL_PLACES,
    EXTRA_APP_LINKS,
    EXTRA_PLACE_LINKS,
    load_baseline_links,
)
from gen_glass_all import build_glass_theme
from gen_minimal_and_3d import build_minimal_and_3d
from gen_kiwi_all import build_kiwi_theme
from gen_skue_all import build_skue_theme


THEMES = [
    "tanix-icon-theme-kiwi",
    "tanix-minimal",
    "tanix-minimal-3d",
    "tanix-glass",
    "tanix-minimal-skue",
]
FORBIDDEN_TAGS = ("filter", "mask", "clipPath", "pattern")


def clean_stale_entries(theme_dir, valid_apps, valid_app_links, valid_places, valid_place_links):
    """Remove any leftover symlinks or files not in the unified catalog."""
    for cat, canon, links in (
        ("apps", set(valid_apps), set(valid_app_links)),
        ("places", set(valid_places), set(valid_place_links)),
    ):
        d = os.path.join(theme_dir, "scalable", cat)
        if not os.path.isdir(d):
            continue
        allowed = {n + ".svg" for n in (canon | links)}
        for f in os.listdir(d):
            if f not in allowed:
                os.unlink(os.path.join(d, f))


def verify_all():
    snapshots = {}
    xml_errors = []
    tiny_violations = []
    broken_links = []

    for t in THEMES:
        tdir = os.path.join(ICONS_ROOT, t)
        snapshots[t] = {}
        for cat in ("apps", "places", "status"):
            d = os.path.join(tdir, "scalable", cat)
            files = set()
            links = {}
            for f in sorted(os.listdir(d)):
                p = os.path.join(d, f)
                if os.path.islink(p):
                    tgt = os.readlink(p)
                    links[f] = tgt
                    if not os.path.exists(os.path.join(d, tgt)):
                        broken_links.append((t, cat, f, tgt))
                elif f.endswith(".svg"):
                    files.add(f)
                    try:
                        tree = ET.parse(p)
                        for elem in tree.getroot().iter():
                            tag = elem.tag.split("}")[-1]
                            if tag in FORBIDDEN_TAGS:
                                tiny_violations.append((t, cat, f, tag))
                    except Exception as e:
                        xml_errors.append((t, cat, f, str(e)))
            snapshots[t][cat] = (files, links)

    # Check exact parity across all 4 themes
    parity_diffs = []
    ref = snapshots[THEMES[0]]
    for t in THEMES[1:]:
        for cat in ("apps", "places", "status"):
            if snapshots[t][cat][0] != ref[cat][0]:
                only_t = snapshots[t][cat][0] - ref[cat][0]
                only_r = ref[cat][0] - snapshots[t][cat][0]
                parity_diffs.append((t, cat, "files", only_t, only_r))
            if snapshots[t][cat][1] != ref[cat][1]:
                parity_diffs.append((t, cat, "links", len(snapshots[t][cat][1]), len(ref[cat][1])))

    return snapshots, xml_errors, tiny_violations, broken_links, parity_diffs


def write_preview_html(snapshots):
    apps = sorted(f[:-4] for f in snapshots[THEMES[0]]["apps"][0])
    places = sorted(f[:-4] for f in snapshots[THEMES[0]]["places"][0])
    status = sorted(f[:-4] for f in snapshots[THEMES[0]]["status"][0])

    rel_base = "../../modules/tanix/assets/icons"

    def section(title, cat, items):
        rows = []
        for name in items:
            cells = "".join(
                f'<td><img src="{rel_base}/{t}/scalable/{cat}/{name}.svg" alt="{name}" loading="lazy"/></td>'
                for t in THEMES
            )
            rows.append(f'<tr><td class="name">{name}</td>{cells}</tr>')
        return (
            f'<h2>{title} ({len(items)})</h2>'
            '<table><thead><tr><th>Icon Name</th>'
            + "".join(f"<th>{t}</th>" for t in THEMES)
            + '</tr></thead><tbody>'
            + "\n".join(rows)
            + '</tbody></table>'
        )

    html = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8"/>
<title>Tanix Icon Themes — Full 4-Theme Showcase</title>
<style>
  body {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif; background: #0f172a; color: #e2e8f0; margin: 24px; }}
  h1 {{ margin-bottom: 4px; }}
  p.sub {{ color: #94a3b8; margin-top: 0; }}
  h2 {{ margin-top: 32px; border-bottom: 1px solid #334155; padding-bottom: 6px; }}
  table {{ border-collapse: collapse; width: 100%; max-width: 960px; }}
  th, td {{ border-bottom: 1px solid #1e293b; padding: 8px 12px; text-align: center; }}
  th {{ position: sticky; top: 0; background: #1e293b; color: #f8fafc; }}
  td.name {{ text-align: left; font-family: ui-monospace, SFMono-Regular, monospace; font-size: 13px; color: #cbd5e1; }}
  img {{ width: 44px; height: 44px; vertical-align: middle; }}
  tr:hover {{ background: #1e293b; }}
  .light {{ background: #e2e8f0; border-radius: 8px; padding: 4px; }}
</style>
</head>
<body>
<h1>Tanix Icon Themes — Full 4-Theme Parity Showcase</h1>
<p class="sub">{len(apps)} Apps &middot; {len(places)} Places &middot; {len(status)} Status &middot; {len(apps)+len(places)+len(status)} canonical icons per theme ({4*(len(apps)+len(places)+len(status))} SVGs total)</p>
{section("Applications", "apps", apps)}
{section("Places", "places", places)}
{section("Status (System Tray)", "status", status)}
</body>
</html>
"""
    preview_path = os.path.join(HERE, "preview.html")
    with open(preview_path, "w", encoding="utf-8") as fh:
        fh.write(html)
    return preview_path


if __name__ == "__main__":
    baseline = load_baseline_links(BACKUP_SKUE)
    app_links = dict(baseline["apps"])
    app_links.update(EXTRA_APP_LINKS)
    # Remove any alias that became a canonical icon
    for a in ALL_APPS:
        app_links.pop(a, None)

    place_links = dict(baseline["places"])
    place_links.update(EXTRA_PLACE_LINKS)
    for p in ALL_PLACES:
        place_links.pop(p, None)

    print(f"Building {len(ALL_APPS)} apps (+{len(app_links)} links) and {len(ALL_PLACES)} places (+{len(place_links)} links) across {len(THEMES)} themes...")

    build_kiwi_theme(os.path.join(ICONS_ROOT, "tanix-icon-theme-kiwi"), app_links, place_links)
    build_minimal_and_3d(
        os.path.join(ICONS_ROOT, "tanix-minimal"),
        os.path.join(ICONS_ROOT, "tanix-minimal-3d"),
        app_links,
        place_links,
    )
    build_glass_theme(os.path.join(ICONS_ROOT, "tanix-glass"), app_links, place_links)
    build_skue_theme(os.path.join(ICONS_ROOT, "tanix-minimal-skue"), BACKUP_SKUE, app_links, place_links)

    for t in THEMES:
        clean_stale_entries(os.path.join(ICONS_ROOT, t), ALL_APPS, app_links, ALL_PLACES, place_links)

    snapshots, xml_errors, tiny_violations, broken_links, parity_diffs = verify_all()

    for t in THEMES:
        a_f, a_l = len(snapshots[t]["apps"][0]), len(snapshots[t]["apps"][1])
        p_f, p_l = len(snapshots[t]["places"][0]), len(snapshots[t]["places"][1])
        s_f, s_l = len(snapshots[t]["status"][0]), len(snapshots[t]["status"][1])
        print(f"  {t:20s}: apps={a_f}+{a_l} links | places={p_f}+{p_l} links | status={s_f}+{s_l} links | total={a_f+p_f+s_f} SVGs + {a_l+p_l+s_l} links")

    print(f"XML errors: {len(xml_errors)}")
    if xml_errors:
        for e in xml_errors[:10]:
            print("  XML ERR:", e)
    print(f"Qt SVG Tiny violations: {len(tiny_violations)}")
    if tiny_violations:
        for v in tiny_violations[:10]:
            print("  TINY VIOL:", v)
    print(f"Broken symlinks: {len(broken_links)}")
    if broken_links:
        for b in broken_links[:10]:
            print("  BROKEN:", b)
    print(f"Parity diffs: {len(parity_diffs)}")
    if parity_diffs:
        for d in parity_diffs[:10]:
            print("  DIFF:", d)

    preview = write_preview_html(snapshots)
    print(f"Preview written to: {preview}")

    if xml_errors or tiny_violations or broken_links or parity_diffs:
        sys.exit(1)
