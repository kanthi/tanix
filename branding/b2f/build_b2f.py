"""Master builder and validator for the B2F (Back to Future) icon theme.

Builds modules/tanix/assets/icons/b2f/:
  - index.theme (Inherits=KDE-Modern-Classic,kdeclassic,breeze,hicolor)
  - scalable/apps/*.svg      (145 canonical 128x128 hero SVGs + symlinks)
  - scalable/places/*.svg    (24 canonical 128x128 hero SVGs + symlinks)
  - small/16/{apps,places}   (pixel-snapped / small-LOD SVGs for 16x16 PNGs)
  - small/22/{apps,places}   (pixel-snapped / small-LOD SVGs for 22x22 PNGs)
  - 16x16/status, 22x22/status, scalable/status (84 ColorScheme-Text SVGs + links)
  - aliases.tsv              (app & place alias table consumed by plasma.nix)

Fixed-size pixel-perfect PNG directories (16x16, 22x22, 32x32, 48x48, 64x64,
128x128, 256x256) are rendered deterministically with resvg in plasma.nix (and
in branding/b2f verification checks) so /etc/nixos/tanix stays lean without
copying thousands of dereferenced binary PNG aliases.
"""
import os
import re
import sys
import xml.etree.ElementTree as ET

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", ".."))
THEME_DIR = os.path.join(REPO, "modules", "tanix", "assets", "icons", "b2f")
ICON_THEMES_DIR = os.path.join(REPO, "branding", "icon-themes")
BACKUP_SKUE = os.path.join(REPO, "branding", "icons-backup-2026-11-30", "tanix-minimal-skue")

sys.path.insert(0, HERE)
sys.path.insert(0, ICON_THEMES_DIR)

from apps_extended import build_extended_apps
from apps_flagship import build_flagship_apps
from apps_new import build_new_apps
from catalog import (
    ALL_APPS,
    ALL_PLACES,
    EXTRA_APP_LINKS,
    EXTRA_PLACE_LINKS,
    load_baseline_links,
)
from gen_status_all import build_status_set
from places import build_places

FORBIDDEN_TAGS = ("filter", "mask", "clipPath", "pattern", "text")

INDEX_THEME = """[Icon Theme]
Name=B2F (Back to Future)
Comment=Tactile 3D skeuomorphic icons inspired by classic Mac OS X and KDE Classic, built at pixel-perfect resolutions with KDE Modern Classic fallback
Inherits=KDE-Modern-Classic,kdeclassic,breeze,hicolor
Example=system-file-manager
DisplayDepth=32
LinkOverlay=link
LockOverlay=lockoverlay
ShareOverlay=share
ZipOverlay=zip
FollowsColorScheme=true

Directories=16x16/apps,16x16/places,16x16/status,22x22/apps,22x22/places,22x22/status,32x32/apps,32x32/places,48x48/apps,48x48/places,64x64/apps,64x64/places,128x128/apps,128x128/places,256x256/apps,256x256/places,scalable/apps,scalable/places,scalable/status

[16x16/apps]
Size=16
Context=Applications
Type=Fixed

[16x16/places]
Size=16
Context=Places
Type=Fixed

[16x16/status]
Size=16
Context=Status
Type=Fixed

[22x22/apps]
Size=22
Context=Applications
Type=Fixed

[22x22/places]
Size=22
Context=Places
Type=Fixed

[22x22/status]
Size=22
Context=Status
Type=Fixed

[32x32/apps]
Size=32
Context=Applications
Type=Fixed

[32x32/places]
Size=32
Context=Places
Type=Fixed

[48x48/apps]
Size=48
Context=Applications
Type=Fixed

[48x48/places]
Size=48
Context=Places
Type=Fixed

[64x64/apps]
Size=64
Context=Applications
Type=Fixed

[64x64/places]
Size=64
Context=Places
Type=Fixed

[128x128/apps]
Size=128
Context=Applications
Type=Fixed

[128x128/places]
Size=128
Context=Places
Type=Fixed

[256x256/apps]
Size=256
Context=Applications
Type=Fixed

[256x256/places]
Size=256
Context=Places
Type=Fixed

[scalable/apps]
Size=128
Context=Applications
Type=Scalable
MinSize=16
MaxSize=512

[scalable/places]
Size=128
Context=Places
Type=Scalable
MinSize=16
MaxSize=512

[scalable/status]
Size=22
Context=Status
Type=Scalable
MinSize=8
MaxSize=512
"""


def _make_small_app_svg(hero_svg, size):
    """Create a tight-cropped small-LOD SVG for 16px/22px rendering.

    Removes outer bottom cast ellipses and crops viewBox closer to the object
    silhouette so small icons fill the pixel grid cleanly without fuzzy haze.
    """
    s = re.sub(r'<ellipse cx="[^"]+" cy="11[0-9.]+" rx="[^"]+" ry="[^"]+" fill="#000" opacity="0\.[0-9]+"/>', "", hero_svg)
    s = s.replace('width="128" height="128" viewBox="0 0 128 128"', f'width="{size}" height="{size}" viewBox="10 10 108 106"', 1)
    return s


def _write_svg(path, content):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    if os.path.islink(path):
        os.unlink(path)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(content)


def _sync_symlinks(directory, links, canonical_names):
    for alias, target in sorted(links.items()):
        if alias == target or alias in canonical_names or target not in canonical_names:
            continue
        p = os.path.join(directory, alias + ".svg")
        if os.path.lexists(p):
            if os.path.islink(p):
                os.unlink(p)
            else:
                continue
        os.symlink(target + ".svg", p)


def _clean_dir(directory, allowed_names):
    if not os.path.isdir(directory):
        return
    allowed = {n + ".svg" for n in allowed_names}
    for fn in os.listdir(directory):
        if fn not in allowed:
            os.unlink(os.path.join(directory, fn))


def _validate_tree():
    xml_errors = []
    tiny_violations = []
    broken_links = []
    for root, _, files in os.walk(THEME_DIR):
        for fn in sorted(files):
            p = os.path.join(root, fn)
            if os.path.islink(p):
                if not os.path.exists(p):
                    broken_links.append(os.path.relpath(p, THEME_DIR))
            elif fn.endswith(".svg"):
                try:
                    tree = ET.parse(p)
                    for el in tree.getroot().iter():
                        tag = el.tag.split("}")[-1]
                        if tag in FORBIDDEN_TAGS:
                            tiny_violations.append((os.path.relpath(p, THEME_DIR), tag))
                except Exception as e:
                    xml_errors.append((os.path.relpath(p, THEME_DIR), str(e)))
    return xml_errors, tiny_violations, broken_links


def main():
    apps = {}
    apps.update(build_flagship_apps())
    apps.update(build_extended_apps())
    apps.update(build_new_apps())

    missing_apps = set(ALL_APPS) - set(apps)
    if missing_apps:
        sys.exit(f"Missing canonical apps: {sorted(missing_apps)}")
    canonical_apps = sorted(apps)

    places = build_places()
    missing_places = set(ALL_PLACES) - set(places)
    if missing_places:
        sys.exit(f"Missing canonical places: {sorted(missing_places)}")

    baseline = load_baseline_links(BACKUP_SKUE)
    app_links = dict(baseline["apps"])
    app_links.update(EXTRA_APP_LINKS)
    app_links.update({
        "tanix": "start-here-kde-plasma",
        "distributor-logo": "start-here-kde-plasma",
        "distributor-logo-nixos": "start-here-kde-plasma",
        "start-here-symbolic": "start-here-kde-plasma",
        "start-here-kde-symbolic": "start-here-kde-plasma",
        "start-here-kde-plasma-symbolic": "start-here-kde-plasma",
        # Extra B2F canonical icon aliases
        "org.kde.akregator": "akregator",
        "internet-news-reader": "akregator",
        "feedreader": "akregator",
        "newsboat": "akregator",
        "liferea": "akregator",
        "rss": "akregator",
        "org.kde.kpat": "kpatience",
        "kpat": "kpatience",
        "aisleriot": "kpatience",
        "solitaire": "kpatience",
        "com.github.johnfactotum.Foliate": "foliate",
        "fbreader": "foliate",
        "bookworm": "foliate",
        "org.gnome.Books": "foliate",
        "leafpad": "foliate",
        "featherpad": "foliate",
        "org.kde.knotes": "knotes",
        "gnote": "knotes",
        "bijiben": "knotes",
        "org.gnome.Notes": "knotes",
        "simplenote": "knotes",
        "haruna": "mpv",
        "org.kde.haruna": "mpv",
        "io.github.celluloid_player.Celluloid": "mpv",
        "smplayer": "mpv",
        # Ref-tw standalone 3D icon aliases
        "org.gnome.DiskUtility": "kdf",
        "gnome-disks": "kdf",
        "kdiskmark": "kdf",
        "baobab": "kdf",
        "qdirstat": "kdf",
        "org.kde.kfontview": "kfontview",
        "org.gnome.font-viewer": "kfontview",
        "font-manager": "kfontview",
        "kcharselect": "kfontview",
        "org.gnome.Characters": "kfontview",
        "preferences-desktop-font": "kfontview",
        "org.kde.digikam": "digikam",
        "shotwell": "digikam",
        "org.gnome.Shotwell": "digikam",
        "gthumb": "digikam",
        "nomacs": "digikam",
        "ristretto": "digikam",
        "org.filezillaproject.Filezilla": "filezilla",
        "gftp": "filezilla",
        "cyberduck": "filezilla",
        "com.github.jeromerobert.pdfarranger": "pdfarranger",
        "evince": "pdfarranger",
        "org.gnome.Evince": "pdfarranger",
        "org.gnome.Papers": "pdfarranger",
        "atril": "pdfarranger",
        "xpdf": "pdfarranger",
        "qpdfview": "pdfarranger",
        "org.kde.marble": "marble",
        "org.gnome.Maps": "marble",
        "josm": "marble",
        "org.gnome.Meld": "meld",
        "kompare": "meld",
        "kdiff3": "meld",
        "kfind": "meld",
        "catfish": "meld",
    })
    for a in canonical_apps:
        app_links.pop(a, None)

    place_links = dict(baseline["places"])
    place_links.update(EXTRA_PLACE_LINKS)
    for p in ALL_PLACES:
        place_links.pop(p, None)

    os.makedirs(THEME_DIR, exist_ok=True)
    with open(os.path.join(THEME_DIR, "index.theme"), "w", encoding="utf-8") as fh:
        fh.write(INDEX_THEME)

    # Apps
    apps_scal = os.path.join(THEME_DIR, "scalable", "apps")
    apps_16 = os.path.join(THEME_DIR, "small", "16", "apps")
    apps_22 = os.path.join(THEME_DIR, "small", "22", "apps")
    for name in canonical_apps:
        svg = apps[name]
        _write_svg(os.path.join(apps_scal, name + ".svg"), svg)
        _write_svg(os.path.join(apps_16, name + ".svg"), _make_small_app_svg(svg, 16))
        _write_svg(os.path.join(apps_22, name + ".svg"), _make_small_app_svg(svg, 22))
    _sync_symlinks(apps_scal, app_links, set(canonical_apps))
    _clean_dir(apps_scal, set(canonical_apps) | set(app_links))
    _clean_dir(apps_16, set(canonical_apps))
    _clean_dir(apps_22, set(canonical_apps))

    # Places
    places_scal = os.path.join(THEME_DIR, "scalable", "places")
    places_16 = os.path.join(THEME_DIR, "small", "16", "places")
    places_22 = os.path.join(THEME_DIR, "small", "22", "places")
    for name in ALL_PLACES:
        hero, s16, s22 = places[name]
        _write_svg(os.path.join(places_scal, name + ".svg"), hero)
        _write_svg(os.path.join(places_16, name + ".svg"), s16)
        _write_svg(os.path.join(places_22, name + ".svg"), s22)
    _sync_symlinks(places_scal, place_links, set(ALL_PLACES))
    _clean_dir(places_scal, set(ALL_PLACES) | set(place_links))
    _clean_dir(places_16, set(ALL_PLACES))
    _clean_dir(places_22, set(ALL_PLACES))

    # Status (16x16, 22x22, scalable — keeps ColorScheme-* adaptive CSS)
    status_icons, status_links = build_status_set("minimal3d")
    for subdir, sz in (("scalable/status", None), ("22x22/status", 22), ("16x16/status", 16)):
        sdir = os.path.join(THEME_DIR, subdir)
        for name, svg in status_icons.items():
            out_svg = svg if sz is None else svg.replace('width="22" height="22"', f'width="{sz}" height="{sz}"', 1)
            _write_svg(os.path.join(sdir, name + ".svg"), out_svg)
        _sync_symlinks(sdir, status_links, set(status_icons))
        _clean_dir(sdir, set(status_icons) | set(status_links))

    # Write aliases.tsv for plasma.nix multi-resolution PNG builder
    with open(os.path.join(THEME_DIR, "aliases.tsv"), "w", encoding="utf-8") as fh:
        for alias, target in sorted(app_links.items()):
            if alias != target and alias not in canonical_apps and target in canonical_apps:
                fh.write(f"apps\t{alias}\t{target}\n")
        for alias, target in sorted(place_links.items()):
            if alias != target and alias not in ALL_PLACES and target in ALL_PLACES:
                fh.write(f"places\t{alias}\t{target}\n")

    xml_err, tiny_viol, broken = _validate_tree()
    print(
        f"b2f built: {len(canonical_apps)} apps (+{len(app_links)} aliases), "
        f"{len(ALL_PLACES)} places (+{len(place_links)} aliases), "
        f"{len(status_icons)} status (+{len(status_links)} aliases)"
    )
    print(f"XML errors: {len(xml_err)}, Tiny violations: {len(tiny_viol)}, Broken links: {len(broken)}")
    if xml_err or tiny_viol or broken:
        for item in (xml_err + tiny_viol + broken)[:15]:
            print("  ERR:", item)
        sys.exit(1)


if __name__ == "__main__":
    main()
