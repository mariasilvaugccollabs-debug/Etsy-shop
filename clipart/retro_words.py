"""Retro Valentine word art (600x300)."""
import math
from retro_core import P, INK, text, text_on, wave_path, heart, heart_shine, sparkle, shape, line, circle, pat, rrect, F, S, smooth, hl

W_, H_ = 600, 300
_n = [0]


def _pid():
    _n[0] += 1
    return f"wv{_n[0]}"


def wavy(txt, c, size=96, font="Shrikhand", amp=14, deco=P["butter"]):
    def f():
        pid = _pid()
        k = {"Shrikhand": 0.6, "Chango": 0.78}.get(font, 0.62)
        sz = min(size, 530 / (k * len(txt.replace("&#39;", "'"))))
        o = f'<defs>{wave_path(pid, 30, 570, 190, amp, 1.0)}</defs>' + text_on(pid, txt, round(sz), c, font)
        o += sparkle(46, 70, 18, deco) + sparkle(560, 230, 14, deco) + heart(548, 74, 1.4, P["hot"], 3.4, 15)
        return o, W_, H_
    return f


def stacked(top, big, c, accent, font="Pacifico", size=104):
    def f():
        o = text(300, 92, top, 40, accent, "Bungee", 3.4, ls=6)
        o += text(300, 214, big, size, c, font, size * 0.1)
        o += S("M150,252 C230,236 370,236 450,252", 6) + heart(300, 254, 1.0, accent, 3)
        return o, W_, H_
    return f


def band(txt, c, band_c, size=82, font="Chango"):
    def f():
        sz = min(size, 500 / (0.82 * len(txt)))
        o = shape([(30, 85), (570, 85), (570, 215), (30, 215)], pat("checker", P["white"], band_c, 26), 5, curvy=False)
        o += text(300, 150 + sz * 0.36, txt, round(sz), c, font, sz * 0.13)
        o += heart(36, 88, 1.8, P["red"], 3.8, -20) + heart(564, 212, 1.8, P["red"], 3.8, 20)
        return o, W_, H_
    return f


def badge(top, bottom, c, ring):
    def f():
        o = circle(300, 150, 140, ring, 5) + circle(300, 150, 96, P["cream"], 4.4)
        o += (f'<defs><path id="bt{top[:3]}{bottom[:3]}" d="M182,150 A118,118 0 0 1 418,150"/>'
              f'<path id="bb{top[:3]}{bottom[:3]}" d="M168,150 A132,132 0 0 0 432,150"/></defs>')
        o += text_on(f"bt{top[:3]}{bottom[:3]}", top, 30, P["white"], "Bungee", 3, ls=4, shadow=False)
        o += text_on(f"bb{top[:3]}{bottom[:3]}", bottom, 30, P["white"], "Bungee", 3, ls=4, shadow=False)
        o += heart(300, 140, 3.2, c) + heart_shine(300, 140, 3.2)
        return o + sparkle(452, 52, 16) + sparkle(150, 250, 12), W_, H_
    return f


def bubble(txt, c, size=120, font="Lilita One"):
    def f():
        o = text(300, 200, txt, size, c, font, size * 0.14)
        o += hl([(120, 120), (140, 110)], 6, 0.0)
        o += sparkle(70, 80, 20) + sparkle(540, 90, 14, P["pink"]) + heart(530, 230, 1.5, P["red"], 3.6, 15) + heart(66, 236, 1.1, P["hot"], 3, -15)
        return o, W_, H_
    return f


def two_line(l1, l2, c1, c2, f1="Shrikhand", f2="Pacifico", s1=80, s2=76):
    def f():
        o = text(300, 128, l1, s1, c1, f1, s1 * 0.11) + text(300, 238, l2, s2, c2, f2, s2 * 0.1)
        return o + sparkle(56, 60, 16) + sparkle(548, 250, 13, P["pink"]), W_, H_
    return f


WORDS = [
    ("lover_girl", wavy("Lover Girl", P["hot"], 104)),
    ("hot_stuff", band("HOT STUFF", P["red"], P["pink"], 90)),
    ("xoxo", bubble("XOXO", P["pink"], 150)),
    ("not_today_cupid", two_line("Not Today", "Cupid", P["red"], P["pink"], s2=96)),
    ("anti_valentine_club", badge("ANTI VALENTINE", "CLUB", P["red"], INK)),
    ("cupids_club", badge("CUPID'S CLUB", "EST. 2027", P["hot"], P["red"])),
    ("love_bug", wavy("Love Bug", P["red"], 112, amp=10)),
    ("hey_cutie", stacked("HEY", "Cutie", P["hot"], P["red"])),
    ("sweet_on_you", two_line("Sweet", "on you", P["pink"], P["red"], s1=96, s2=72)),
    ("lucky_in_love", band("LUCKY IN LOVE", P["hot"], P["red"], 70)),
    ("galentines_club", badge("GALENTINE'S", "CLUB", P["pink"], P["red"])),
    ("self_love_era", wavy("Self Love Era", P["lilac"], 96, "Shrikhand", 10, P["pink"])),
    ("heartbreaker", wavy("Heartbreaker", P["red"], 90, amp=12)),
    ("lovesick", bubble("lovesick", P["hot"], 120, "Shrikhand")),
    ("be_mine", stacked("BE", "Mine", P["red"], P["hot"], size=120)),
    ("love_struck", band("LOVE STRUCK", P["pink"], P["red"], 80)),
    ("talk_sweet_to_me", two_line("Talk Sweet", "to me", P["hot"], P["red"], s1=78, s2=78)),
    ("feelin_lovey", wavy("Feelin' Lovey", P["orange"], 88, "Shrikhand", 12, P["hot"])),
    ("love_club", badge("LOVE CLUB", "MEMBERS ONLY", P["red"], P["pink"])),
    ("stay_sweet", stacked("STAY", "Sweet", P["pink"], P["red"], size=118)),
]
