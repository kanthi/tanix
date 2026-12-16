"""Extended Tanix Glass icon generator (145 apps + 24 places + 84 status).

Imports the 49 original handcrafted frosted-glass disc icons from
branding/glass-icons/gen_glass.py, adds 96 bespoke frosted-glass thin-line
app glyphs and 24 frosted-glass place glyphs in the exact same design language.

Pure Qt SVG Tiny: gradients, paths, basic shapes, transforms, opacity only.
"""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
GLASS_DIR = os.path.join(HERE, "..", "glass-icons")
sys.path.insert(0, HERE)
sys.path.insert(0, GLASS_DIR)

import gen_glass as base_glass
from gen_glass import C, D, L, O, R, S, T, arc, disc, glyph, tanix_mark

GLASS_APPS = dict(base_glass.ICONS)


def gicon(name, tint):
    def reg(fn):
        GLASS_APPS[name] = (tint, fn)
        return fn
    return reg


def _star(cx, cy, ro, ri, n=5):
    pts = []
    for i in range(n * 2):
        r = ro if i % 2 == 0 else ri
        a = math.radians(i * 180 / n)
        pts.append(f"{cx + r*math.sin(a):.1f} {cy - r*math.cos(a):.1f}")
    return "M" + "L".join(pts) + "Z"


# ------------------------------------------------------------------ 36 Extended Apps
@gicon("com.system76.CosmicWorkspaces", "sky")
def _():
    return R(38, 42, 30, 24, 5, .1) + O("M54 58h30a5 5 0 0 1 5 5v14a5 5 0 0 1-5 5H54a5 5 0 0 1-5-5V63a5 5 0 0 1 5-5z") + R(49, 58, 40, 24, 5, .2)


@gicon("com.system76.CosmicAppLibrary", "slate")
def _():
    return "".join(R(x, y, 10, 10, 3, .18) for y in (41, 57, 73) for x in (43, 59, 75))


@gicon("docker", "sky")
def _():
    boxes = "".join(R(x, y, 8, 7, 1.5, .2) for x, y in ((52, 43), (63, 43), (41, 53), (52, 53), (63, 53), (74, 53)))
    return boxes + S("M38 64h52c-2.5 13-11 20-26 20S40 77 38 64z", .14) + D(76, 72, 2.2)


@gicon("git", "orange")
def _():
    return L("M50 45v34M50 62c0-10 28-6 28-16") + C(50, 45, 5.5, .22) + C(78, 46, 5.5, .22) + C(50, 79, 5.5, .22)


@gicon("blender", "orange")
def _():
    return (S("M64 38L88 51 64 64 40 51Z", .2) + S("M40 51L64 64V87L40 74Z", .1) + S("M88 51L64 64V87L88 74Z", .26))


@gicon("obsidian", "violet")
def _():
    return S("M64 37L85 59 64 87 43 59Z", .14) + L("M64 37V87M43 59L64 64 85 59")


@gicon("tailscale", "slate")
def _():
    lit = {(1, 0), (1, 1), (1, 2), (2, 1)}
    out = ""
    for r in range(3):
        for c in range(3):
            cx, cy = 46 + c * 18, 44 + r * 18
            out += C(cx, cy, 4.5, .45 if (r, c) in lit else .08)
    return out


@gicon("wireshark", "cyan")
def _():
    return L("M38 78c10 0 15-32 37-35-7 12-5 25 3 35h10") + S("M46 78c7-10 12-26 27-32-5 11-3 23 3 32z", .16)


@gicon("firefox", "orange")
def _():
    return C(64, 62, 23, .12) + S("M82 50c7 12 1 32-18 33-17 1-24-15-19-29 3-8 11-12 19-10-8 3-11 13-5 20 6 7 18 2 23-14z", .22)


@gicon("spotify", "green")
def _():
    return C(64, 62, 24, .12) + L("M48 54c10-3.5 23-2.5 32 2M51 63c8.5-2.6 19.5-1.8 27 1.8M54 72c6.5-2 15.5-1.4 21 1.4")


@gicon("discord", "violet")
def _():
    return (S("M46 47c6-4 30-4 36 0l5 22c-5 5.5-12 7-17 6l-2.5-5h-7L58 75c-5 1-12-.5-17-6z", .14)
            + D(55.5, 61, 3.4) + D(72.5, 61, 3.4))


@gicon("slack", "pink")
def _():
    return (R(48, 39, 9.5, 21, 4.7, .16) + R(66, 42, 21, 9.5, 4.7, .16)
            + R(70.5, 64, 9.5, 21, 4.7, .16) + R(41, 68.5, 21, 9.5, 4.7, .16))


@gicon("telegram", "sky")
def _():
    return S("M38 63l48-20-9 40-15-11-7 7 1-11z", .14) + L("M86 43L56 68")


@gicon("signal-desktop", "sky")
def _():
    return (C(64, 62, 24).replace("<circle", '<circle stroke-dasharray="7 6" stroke-opacity=".6"')
            + S("M48 62a16 16 0 1 1 16 16H49.5l3-6.2A16 16 0 0 1 48 62z", .16))


@gicon("steam", "slate")
def _():
    return L("M39 70l21-3.5 14-15.5") + C(74, 51, 10, .18) + C(74, 51, 3.5, .4) + C(58, 70, 7.5, .18)


@gicon("vlc", "orange")
def _():
    return S("M58 39h12l11 39H47z", .14) + L("M40 83h48M53 53h22M49.5 67h29")


@gicon("gimp", "amber")
def _():
    return (S("M64 43c14 0 24 8.5 24 19s-10 19-24 19-24-8.5-24-19 10-19 24-19z", .12)
            + D(53, 56, 3.2) + D(64, 51, 3.2) + D(75, 56, 3.2) + D(73, 68, 3.2) + C(53, 68, 4.2))


@gicon("krita", "pink")
def _():
    return C(56, 57, 13, .12) + C(72, 57, 13, .12) + C(64, 70, 13, .12) + L("M44 43l28 28")


@gicon("audacity", "sky")
def _():
    return (L("M42 68v-8a22 22 0 0 1 44 0v8") + R(37, 61, 9, 18, 4.5, .2) + R(82, 61, 9, 18, 4.5, .2)
            + L("M50 68l5-12 5 18 5-20 5 18 5-8"))


@gicon("neovim", "green")
def _():
    return S("M44 39h11v46l-11-9z", .14) + S("M73 39l11 9v37H73z", .14) + S("M44 39h11l29 46H73z", .24)


@gicon("zed", "sky")
def _():
    return L("M44 44h40L44 80h40")


@gicon("alacritty", "orange")
def _():
    return S("M64 38l21 44h-10l-11-23-11 23H43z", .16) + S("M64 68l6 12-6 7-6-7z", .26)


@gicon("ghostty", "violet")
def _():
    return S("M44 84V58a20 20 0 0 1 40 0v26l-8-6.5-8 6.5-8-6.5-8 6.5z", .14) + D(57, 58, 3.2) + D(71, 58, 3.2)


@gicon("bitwarden", "sky")
def _():
    return S("M44 40h40v22c0 12.5-20 23-20 23S44 74.5 44 62z", .12) + S("M64 40h20v22c0 12.5-20 23-20 23z", .22)


@gicon("syncthing", "cyan")
def _():
    return (C(64, 62, 22, .1) + L("M64 62l16-11M64 62l-18 6M64 62l10 16")
            + D(64, 62, 4) + D(80, 51, 4) + D(46, 68, 4) + D(74, 78, 4))


@gicon("nextcloud", "sky")
def _():
    return C(45, 62, 8, .12) + C(64, 62, 12.5, .18) + C(83, 62, 8, .12)


@gicon("thunderbird", "sky")
def _():
    return R(38, 44, 52, 36, 6, .12) + L("M41 48l23 18 23-18")


@gicon("libreoffice-base", "pink")
def _():
    return (S("M43 47a21 7.5 0 1 0 42 0 21 7.5 0 1 0-42 0z", .18)
            + L("M43 47v15c0 4.5 42 4.5 42 0V47M43 62v15c0 4.5 42 4.5 42 0V62"))


@gicon("libreoffice-draw", "amber")
def _():
    return C(53, 52, 11, .14) + R(60, 56, 22, 22, 4, .14) + S("M56 59l13 24H43z", .24)


@gicon("libreoffice-math", "slate")
def _():
    return L("M40 67l7 11 10-34h28") + L("M66 57l14 14M80 57L66 71")


@gicon("burpsuite", "orange")
def _():
    return L("M64 38v14l-16 12h16v10l16-12H64v24")


@gicon("ghidra", "red")
def _():
    return S("M64 38l21 12v24L64 86 43 74V50z", .14) + L("M54 57h20M54 67h14")


@gicon("claude", "orange")
def _():
    return L("M64 38v48M40 62h48M47 45l34 34M81 45L47 79") + C(64, 62, 6, .28)


@gicon("chatgpt", "teal")
def _():
    return C(64, 51, 11, .12) + C(53.5, 69, 11, .12) + C(74.5, 69, 11, .12)


@gicon("gemini", "violet")
def _():
    return S("M64 37c2 16 10 23 25 25-15 2-23 9-25 25-2-16-10-23-25-25 15-2 23-9 25-25z", .2)


@gicon("ollama", "slate")
def _():
    return (S("M48 84V59c0-8 4-17 7.5-17 2.8 0 3.8 7 5.8 9h5.4c2-2 3-9 5.8-9 3.5 0 7.5 9 7.5 17v25z", .14)
            + D(58, 63, 2.8) + D(70, 63, 2.8))


# ------------------------------------------------------------------ 60 New Apps
@gicon("chromium", "sky")
def _():
    return C(64, 62, 24, .1) + C(64, 62, 10, .24) + L("M64 52h22M55 67l-11 19M73 67l-11 19")


@gicon("brave-browser", "orange")
def _():
    return S("M44 45l20-7 20 7 4 17-10 21-14 5-14-5-10-21z", .14) + S("M54 57h20l-10 16z", .22)


@gicon("zen-browser", "slate")
def _():
    return C(64, 62, 24, .08) + C(64, 62, 14, .14) + D(64, 62, 4.5)


@gicon("kitty", "violet")
def _():
    return S("M44 42l10 9h20l10-9v29a13 13 0 0 1-13 13H57a13 13 0 0 1-13-13z", .14) + D(56, 63, 3.2) + D(72, 63, 3.2) + S("M64 69l-3.5 4h7z", .3)


@gicon("wezterm", "violet")
def _():
    return L("M38 49l8 27 8-18 8 18 8-27") + L("M76 75h12")


@gicon("tmux", "green")
def _():
    return R(38, 41, 52, 42, 6, .1) + L("M64 41v34M64 59h26M38 75h52")


@gicon("vscode", "sky")
def _():
    return S("M74 38l13 6v36l-13 6-28-24z", .16) + L("M41 51l33 26M41 73l33-26")


@gicon("jetbrains-toolbox", "slate")
def _():
    return S("M64 37l23 13v24L64 87 41 74V50z", .1) + R(51, 49, 26, 26, 3, .2) + L("M57 68h11")


@gicon("emacs", "violet")
def _():
    return C(64, 62, 24, .1) + L("M76 47H55l15 15-16 15h23")


@gicon("sublime-text", "amber")
def _():
    return S("M44 50l40-10v12L44 62z", .2) + S("M44 72l40-10v12L44 84z", .2) + L("M44 62l40 10")


@gicon("cursor", "slate")
def _():
    return S("M46 38l38 22-19 5-8 21z", .18) + L("M65 65l19-5")


@gicon("kubernetes", "sky")
def _():
    return (S("M64 37l22 12.5v25L64 87 42 74.5v-25z", .1) + C(64, 62, 9, .2)
            + L("M64 38v15M64 71v15M43 50l13 7.5M72 66.5l13 7.5M85 50l-13 7.5M56 66.5L43 74"))


@gicon("terraform", "violet")
def _():
    return (S("M41 40l17 9.5v17.5L41 57.5z", .14) + S("M61 51l17 9.5V78L61 68.5z", .22)
            + S("M81 51l7-4v17.5l-7 4z", .18) + S("M61 72l17 9.5-17 6z", .14))


@gicon("ansible", "slate")
def _():
    return C(64, 62, 24, .1) + L("M51 77L64 44l13 33-15.5-10")


@gicon("github", "slate")
def _():
    return C(64, 62, 21, .14) + L("M51 46l5 6M77 46l-5 6") + D(56.5, 62, 3) + D(71.5, 62, 3)


@gicon("gitlab", "orange")
def _():
    return S("M64 85L40 60l8-19 8 19h16l8-19 8 19z", .16) + L("M56 60l8 25 8-25")


@gicon("postman", "orange")
def _():
    return C(64, 62, 24, .12) + L("M50 74l27-25M61 49h16v16")


@gicon("dbeaver", "amber")
def _():
    return (S("M43 47a21 7.5 0 1 0 42 0 21 7.5 0 1 0-42 0z", .18)
            + L("M43 47v15c0 4.5 42 4.5 42 0V47M43 62v15c0 4.5 42 4.5 42 0V62") + D(76, 70, 3))


@gicon("grafana", "orange")
def _():
    return C(64, 62, 23, .08) + C(64, 62, 12, .18) + D(64, 62, 4)


@gicon("distrobox", "cyan")
def _():
    return S("M64 38l23 12.5L64 63 41 50.5z", .22) + S("M41 50.5L64 63v23L41 73.5z", .1) + S("M87 50.5L64 63v23L87 73.5z", .16)


@gicon("qemu", "orange")
def _():
    return R(38, 42, 52, 40, 7, .1) + L("M49 56h30M49 66h18") + C(76, 70, 5, .24)


@gicon("remmina", "teal")
def _():
    return C(64, 62, 24, .1) + L("M50 52l11 10-11 10M78 52L67 62l11 10")


@gicon("1password", "sky")
def _():
    return C(64, 62, 24, .1) + R(59, 47, 10, 30, 5, .24) + D(64, 62, 3)


@gicon("proton-pass", "violet")
def _():
    return S("M46 43l32 10a6 6 0 0 1 4 5.7v6.6a6 6 0 0 1-4 5.7L46 81a4 4 0 0 1-5-3.8V46.8a4 4 0 0 1 5-3.8z", .16) + C(57, 62, 5, .28)


@gicon("mullvad-vpn", "sky")
def _():
    return S("M64 37l22 9v17c0 12.5-9.5 21.5-22 25-12.5-3.5-22-12.5-22-25V46z", .12) + C(64, 61, 9.5, .25)


@gicon("tor-browser", "violet")
def _():
    return C(64, 62, 24, .08) + L(arc(64, 62, 16, 0, 180)) + L(arc(64, 62, 8.5, 0, 180)) + L("M64 38v48")


@gicon("veracrypt", "teal")
def _():
    return L("M41 44l15 36 12-27h18M68 53l10 27")


@gicon("firewall-config", "red")
def _():
    return S("M64 37l22 9v17c0 12.5-9.5 21.5-22 25-12.5-3.5-22-12.5-22-25V46z", .12) + L("M49 58h30M49 69h30M64 46v38")


@gicon("element-desktop", "teal")
def _():
    return (L(arc(64, 62, 19, -90, 0)) + L(arc(64, 62, 19, 90, 180))
            + L(arc(64, 62, 19, 0, 90)).replace("<path", '<path stroke-opacity=".55"')
            + L(arc(64, 62, 19, 180, 270)).replace("<path", '<path stroke-opacity=".55"'))


@gicon("zoom", "sky")
def _():
    return R(37, 48, 34, 28, 7, .16) + S("M71 57l16-8v26l-16-8z", .22)


@gicon("mattermost", "sky")
def _():
    return L(arc(64, 62, 23, 50, 350)) + D(76, 46, 5.5)


@gicon("whatsapp", "green")
def _():
    return S("M64 38a23 23 0 0 0-20 34.5L40.5 85l13-3.4A23 23 0 1 0 64 38z", .12) + L("M55 53c2 7.5 10.5 16 18 18")


@gicon("notion", "slate")
def _():
    return R(42, 40, 44, 44, 6, .1) + L("M53 75V49l22 26V49")


@gicon("anki", "sky")
def _():
    return S(_star(64, 62, 25, 11), .2)


@gicon("zotero", "red")
def _():
    return L("M45 43h38L45 81h38")


@gicon("todoist", "red")
def _():
    return L("M42 52l12 7 32-18M42 64l12 7 32-18M42 76l12 7 32-18")


@gicon("calibre", "green")
def _():
    return R(41, 40, 13, 44, 3, .14) + R(57.5, 44, 13, 40, 3, .22) + R(74, 41, 13, 43, 3, .14)


@gicon("xournalpp", "sky")
def _():
    return L("M45 43l38 38M83 43L45 81") + D(83, 81, 4.5)


@gicon("figma", "pink")
def _():
    return (C(71, 62, 7.5, .2) + S("M56.5 39H64v15h-7.5a7.5 7.5 0 1 1 0-15z", .14)
            + S("M64 39h7.5a7.5 7.5 0 1 1 0 15H64z", .18) + S("M56.5 54H64v15.5h-7.5a7.7 7.7 0 1 1 0-15.5z", .18)
            + S("M56.5 69.5H64V77a7.5 7.5 0 1 1-7.5-7.5z", .22))


@gicon("davinci-resolve", "slate")
def _():
    return C(64, 48, 11, .16) + C(52, 69, 11, .16) + C(76, 69, 11, .16) + D(64, 62, 4.5)


@gicon("handbrake", "sky")
def _():
    return C(64, 62, 24, .1) + S("M55 49l22 13-22 13z", .24)


@gicon("mpv", "violet")
def _():
    return C(64, 62, 24, .12) + S("M57 50l20 12-20 12z", .24)


@gicon("strawberry", "red")
def _():
    return (S("M64 46c-12 0-19 8.5-17 20.5C49 76.5 57 86 64 88c7-2 15-11.5 17-21.5C83 54.5 76 46 64 46z", .18)
            + L("M55 43l9 6 9-6") + D(59, 61, 2.2) + D(69, 61, 2.2) + D(64, 71, 2.2))


@gicon("darktable", "slate")
def _():
    return C(64, 62, 24, .08) + L("M64 38l8 16M88 62l-16 8M64 86l-8-16M40 62l16-8") + C(64, 62, 7, .24)


@gicon("flameshot", "pink")
def _():
    return S("M64 37c8 11 18 17 18 30a18 18 0 0 1-36 0c0-7 3-12 8-17 0 5.5 3.5 8.5 6.5 8.5-2.5-9 .5-16 3.5-21.5z", .18)


@gicon("easyeffects", "sky")
def _():
    return L("M47 41v42M64 41v42M81 41v42") + C(47, 55, 5.5, .28) + C(64, 71, 5.5, .28) + C(81, 50, 5.5, .28)


@gicon("lutris", "amber")
def _():
    return S("M64 38l23 24-23 24-23-24z", .14) + C(64, 62, 9, .24)


@gicon("retroarch", "slate")
def _():
    return S("M48 48h32l6 20h-6l4 9h-9l-4-6H57l-4 6h-9l4-9h-6z", .14) + D(55, 57, 3) + D(73, 57, 3)


@gicon("minecraft", "green")
def _():
    return (R(42, 40, 44, 44, 6, .12) + R(49, 49, 9, 9, 1.5, .3) + R(70, 49, 9, 9, 1.5, .3)
            + R(59.5, 58, 9, 11, 1.5, .3) + R(53, 66, 22, 8, 1.5, .25))


@gicon("timeshift", "red")
def _():
    return L(arc(64, 62, 21, 30, 325)) + L("M44 43v11h11") + L("M64 51v11l8 5")


@gicon("bleachbit", "cyan")
def _():
    return S("M75 38L58 60 42 79l9 7 19-16 17-22z", .16) + L("M42 79l9 7")


@gicon("missioncenter", "sky")
def _():
    return R(38, 42, 52, 40, 7, .1) + L("M45 71l11-14 9 8 13-17")


@gicon("localsend", "teal")
def _():
    return D(64, 62, 5) + C(64, 62, 14, .08) + C(64, 62, 23).replace("<circle", '<circle stroke-dasharray="12 8"')


@gicon("flathub", "sky")
def _():
    return C(52, 50, 9, .18) + R(66, 41, 18, 18, 4, .18) + S("M52 65l10 18H42z", .22) + S("M75 64l9 9.5-9 9.5-9-9.5z", .22)


@gicon("yubioath", "green")
def _():
    return C(64, 62, 24, .12) + L("M53 48l11 15 11-15M64 63v15")


@gicon("cups", "slate")
def _():
    return R(50, 39, 28, 14, 3, .12) + R(38, 53, 52, 21, 5, .18) + R(50, 67, 28, 17, 3, .1) + D(80, 61, 2.5)


@gicon("preferences-desktop-theme", "violet")
def _():
    return S("M46 39h36v16a7 7 0 0 1-7 7H53a7 7 0 0 1-7-7z", .18) + L("M64 62v8") + R(59, 70, 10, 15, 4, .22)


@gicon("preferences-desktop-wallpaper", "sky")
def _():
    return R(38, 42, 52, 40, 7, .1) + C(76, 53, 4.5, .28) + L("M41 76l14-15 10 10 7-7 15 12")


@gicon("preferences-system-network", "teal")
def _():
    return C(64, 45, 6, .2) + C(47, 76, 6, .2) + C(81, 76, 6, .2) + L("M64 51v11M64 62l-13 10M64 62l13 10")


@gicon("preferences-system-power", "amber")
def _():
    return S("M68 37L48 64h15l-4 23 21-27H65z", .22)


@gicon("system-lock-screen", "slate")
def _():
    return L("M52 58v-8a12 12 0 0 1 24 0v8") + R(44, 58, 40, 28, 7, .16) + D(64, 71, 3.8)


@gicon("system-log-out", "orange")
def _():
    return L("M60 41H47a6 6 0 0 0-6 6v30a6 6 0 0 0 6 6h13") + L("M58 62h29M77 52l10 10-10 10")


@gicon("system-reboot", "green")
def _():
    return L(arc(64, 62, 21, 45, 340)) + L("M83 39v12H71")


@gicon("system-shutdown", "red")
def _():
    return L(arc(64, 62, 21, 38, 322)) + L("M64 38v22")


# ------------------------------------------------------------------ 24 Frosted-Glass Places
def _glass_folder(emblem="", tint="cyan"):
    body = (
        L("M40 78V45a4 4 0 0 1 4-4h10.5l5 5.5H80a4 4 0 0 1 4 4V56")
        + S("M40 79.5l5.5-20.5A4 4 0 0 1 49.5 56h38a3 3 0 0 1 2.8 3.9L85 77a4.4 4.4 0 0 1-4.2 3H41a1 1 0 0 1-1-.5z", .14)
        + emblem
    )
    return tint, body


GLASS_PLACES = {
    "folder": _glass_folder(),
    "user-home": _glass_folder(L("M57 73v-6l7-5 7 5v6"), "sky"),
    "user-desktop": _glass_folder(R(56, 61, 16, 11, 2, .2) + L("M61 75h6"), "sky"),
    "folder-documents": _glass_folder(L("M58 62h12M58 68h12M58 74h8"), "sky"),
    "folder-downloads": _glass_folder(L("M64 60v13M59 69l5 5 5-5"), "cyan"),
    "folder-music": _glass_folder(L("M60 74V62l10-2v12") + D(58, 74, 2.5) + D(68, 72, 2.5), "pink"),
    "folder-pictures": _glass_folder(D(69, 64, 2.2) + L("M55 75l5-6 4 4 3-3 5 5"), "teal"),
    "folder-videos": _glass_folder(S("M60 62l10 6-10 6z", .3), "red"),
    "folder-development": _glass_folder(L("M59 64l-4 4 4 4M69 64l4 4-4 4"), "violet"),
    "folder-publicshare": _glass_folder(C(64, 64, 3.2, .25) + L("M57 75c1-4 13-4 14 0"), "teal"),
    "folder-templates": _glass_folder(L("M57 74l14-12v12z"), "amber"),
    "folder-cloud": _glass_folder(L("M57 73h14a3.5 3.5 0 0 0 .4-7 5 5 0 0 0-9.6-1A4 4 0 0 0 57 73z"), "cyan"),
    "folder-favorites": _glass_folder(S(_star(64, 68, 7.5, 3.3), .3), "amber"),
    "folder-recent": _glass_folder(C(64, 68, 6.5, .15) + L("M64 64v4l3 2"), "sky"),
    "folder-games": _glass_folder(L("M57 68h6M60 65v6") + D(69, 67, 2) + D(72, 70, 2), "violet"),
    "folder-locked": _glass_folder(R(58, 66, 12, 9, 2, .25) + L("M61 66v-3a3 3 0 0 1 6 0v3"), "slate"),
    "folder-root": _glass_folder(L("M67 61l-6 14"), "slate"),
    "folder-remote": _glass_folder(C(64, 68, 6.5, .15) + L("M57.5 68h13"), "cyan"),
    "network-server": ("teal", R(41, 42, 46, 16, 4, .14) + R(41, 66, 46, 16, 4, .14) + D(78, 50, 2.5) + D(78, 74, 2.5) + L("M49 50h14M49 74h14")),
    "drive-harddisk": ("slate", R(38, 43, 52, 38, 7, .12) + L("M38 69h52") + L("M46 75h16") + D(80, 75, 2.8)),
    "drive-removable-media-usb": ("sky", R(52, 38, 24, 15, 3, .1) + R(45, 53, 38, 33, 7, .16) + D(64, 76, 3)),
    "drive-optical": ("violet", C(64, 62, 24, .12) + C(64, 62, 8, .22) + L("M64 38a24 24 0 0 1 17 7")),
    "user-trash": ("slate", L("M43 47h42M54 47v-6a3 3 0 0 1 3-3h14a3 3 0 0 1 3 3v6") + S("M47 47l3 36a4 4 0 0 0 4 4h20a4 4 0 0 0 4-4l3-36z", .12) + L("M57 56v22M64 56v22M71 56v22")),
    "user-trash-full": ("sky", L("M43 49h42M49 49l6-10 9 4 8-5 7 11") + S("M47 49l3 34a4 4 0 0 0 4 4h20a4 4 0 0 0 4-4l3-34z", .22) + L("M57 58v20M64 58v20M71 58v20")),
}


def render_glass_svg(tint, body_markup, is_start_here=False):
    t = T[tint]
    body = disc(t) + glyph(t, body_markup)
    if is_start_here:
        body += tanix_mark(64, 62, 58)
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="48" height="48" viewBox="0 0 128 128">{body}</svg>\n'


def build_glass_theme(out_dir, app_links, place_links):
    from catalog import index_theme_text
    from gen_status_all import write_status_theme

    apps_dir = os.path.join(out_dir, "scalable", "apps")
    places_dir = os.path.join(out_dir, "scalable", "places")
    status_dir = os.path.join(out_dir, "scalable", "status")
    os.makedirs(apps_dir, exist_ok=True)
    os.makedirs(places_dir, exist_ok=True)
    os.makedirs(status_dir, exist_ok=True)

    with open(os.path.join(out_dir, "index.theme"), "w", encoding="utf-8") as fh:
        fh.write(
            index_theme_text(
                "Tanix Glass",
                "Frosted glass discs with thin line glyphs across apps, places, and status; everything else falls back to Breeze",
                follows_color=True,
            )
        )

    for name, (tint, fn) in GLASS_APPS.items():
        p = os.path.join(apps_dir, name + ".svg")
        if os.path.islink(p):
            os.unlink(p)
        with open(p, "w", encoding="utf-8") as fh:
            fh.write(render_glass_svg(tint, fn(), is_start_here=(name == "start-here-kde-plasma")))

    for alias, target in app_links.items():
        if alias in GLASS_APPS or target not in GLASS_APPS:
            continue
        p = os.path.join(apps_dir, alias + ".svg")
        if os.path.lexists(p):
            os.unlink(p)
        os.symlink(target + ".svg", p)

    for name, (tint, body) in GLASS_PLACES.items():
        p = os.path.join(places_dir, name + ".svg")
        if os.path.islink(p):
            os.unlink(p)
        with open(p, "w", encoding="utf-8") as fh:
            fh.write(render_glass_svg(tint, body))

    for alias, target in place_links.items():
        if alias in GLASS_PLACES or target not in GLASS_PLACES:
            continue
        p = os.path.join(places_dir, alias + ".svg")
        if os.path.lexists(p):
            os.unlink(p)
        os.symlink(target + ".svg", p)

    write_status_theme(status_dir, "glass")
