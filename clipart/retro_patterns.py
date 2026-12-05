"""Retro seamless papers (300x300 tiles)."""
import math
from vd_patterns import wrap, tossed, at, bg, T
from retro_core import P, INK, R, shape, line, circle, heart, heart_shine, sparkle, face, text, pat, smooth, S, F
import retro_illus as I
import retro_frames as Fr


def tex():
    return (f'<filter id="pgrain" x="0" y="0" width="1" height="1"><feTurbulence type="fractalNoise" baseFrequency=".8" '
            f'numOctaves="2" stitchTiles="stitch"/><feColorMatrix type="matrix" values="0 0 0 0 0.17 0 0 0 0 0.06 0 0 0 0 0.08 '
            f'0 0 0 0.12 0"/></filter><rect width="{T}" height="{T}" filter="url(#pgrain)"/>')


def checker(a, b, s=50):
    def f():
        return bg(a) + f'<rect width="{T}" height="{T}" fill="{pat("checker", a, b, s)}"/>' + tex()
    return f


def wavy_checker():
    o = bg(P["white"])
    s = 30
    for r in range(10):
        for q in range(10):
            if (r + q) % 2:
                continue
            pts = []
            for k in range(4):
                cx, cy = [(0, 0), (1, 0), (1, 1), (0, 1)][k]
                x, y = (q + cx) * s, (r + cy) * s
                pts.append((x + 6 * math.sin(y / T * 2 * math.pi * 2), y + 6 * math.sin(x / T * 2 * math.pi * 2)))
            o += f'<path d="M{pts[0][0]:.1f},{pts[0][1]:.1f} L{pts[1][0]:.1f},{pts[1][1]:.1f} L{pts[2][0]:.1f},{pts[2][1]:.1f} L{pts[3][0]:.1f},{pts[3][1]:.1f}Z" fill="{P["hot"]}"/>'
    return o + tex()


def wavy_stripes(cols):
    def f():
        o = bg(cols[0])
        n = 10
        for k in range(n):
            y0 = k * T / n
            pts = [(x, y0 + 8 * math.sin(x / T * 2 * math.pi * 2)) for x in range(-10, T + 11, 10)]
            d = "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts)
            d += f" L{T+10},{y0 + T/n/2 + 8} L-10,{y0 + T/n/2 + 8} Z"
            pts2 = [(x, y0 + T / n / 2 + 8 * math.sin(x / T * 2 * math.pi * 2)) for x in range(T + 10, -11, -10)]
            d = "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts) + " L" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts2) + " Z"
            o += f'<path d="{d}" fill="{cols[1 + k % (len(cols) - 1)]}"/>'
        return o + tex()
    return f


def tossed_items(bgc, items, n=4, k=0.36, jit=0.25):
    def f():
        def mk(x, y, i, d):
            R.seed(i + 11)
            return at(x, y, k, items[i % len(items)](), d)
        return bg(bgc) + tossed(n, mk, jit) + tex()
    return f


def smileys():
    def mk(x, y, i, d):
        return circle(x, y, 18, P["butter"], 2.4) + face(x, y, 0.55, ["smile", "happy", "wink"][i % 3], cheeks=False)
    return bg(P["hot"]) + tossed(6, mk, 0.3) + tex()


def flowers(bgc, cols):
    def f():
        def mk(x, y, i, d):
            return Fr.flower_head(x, y, 1.25, i)
        return bg(bgc) + tossed(4, mk, 0.22) + tex()
    return f


def hearts_on(bgc, cols, s=1.2, n=6):
    def f():
        def mk(x, y, i, d):
            c = cols[i % len(cols)]
            return heart(x, y, s, c, 2.4, d) + heart_shine(x, y, s, d)
        return bg(bgc) + tossed(n, mk, 0.3) + tex()
    return f


def leopard():
    o = bg(P["bubble"])
    def mk(x, y, i, d):
        if i % 5 == 0:
            return heart(x, y, 0.85, P["red"], 2.2, d)
        o = f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="7" ry="5" fill="{P["pink"]}" transform="rotate({d:.0f} {x:.1f} {y:.1f})"/>'
        segs = [(0.2, 1.6), (2.0, 3.3), (3.8, 5.6)]
        for a0, a1 in segs:
            if R.random() < 0.85:
                pts = [(x + 10.5 * math.cos(a), y + 8 * math.sin(a)) for a in [a0 + (a1 - a0) * j / 6 for j in range(7)]]
                o += S(smooth(pts), 3.8, P["brown"])
        return o
    return o + tossed(8, mk, 0.3) + tex()


def disco():
    o = ""
    cols = [P["pink"], P["bubble"], P["lilac"], P["white"], P["hot"], "#D9D3E0"]
    for x in range(0, T, 25):
        for y in range(0, T, 25):
            o += f'<rect x="{x}" y="{y}" width="25" height="25" fill="{cols[R.randrange(6)]}" stroke="{INK}" stroke-width="1"/>'
    def mk(x, y, i, d):
        return sparkle(x, y, 9, P["white"], 1.6)
    return o + tossed(4, mk, 0.4) + tex()


def lightning():
    def mk(x, y, i, d):
        if i % 2:
            return heart(x, y, 1.1, P["hot"], 2.4, d)
        return at(x, y, 0.22, '<g>' + shape([(104, 52), (84, 100), (100, 100), (92, 140), (122, 86), (104, 86), (114, 52)], P["butter"], 4, curvy=False) + '</g>', d)
    return bg(P["red"]) + tossed(6, mk, 0.28) + tex()


def swirl():
    o = bg(P["hot"])
    cols = [P["pink"], P["butter"], P["orange"], P["bubble"]]
    for k in range(12, 0, -1):
        r = k * 20
        for cx, cy in [(0, 0), (T, 0), (0, T), (T, T), (T / 2, T / 2)]:
            pass
    for cx, cy in [(150, 150)]:
        for k in range(14, 0, -1):
            pts = [(cx + (k * 18 + 6 * math.sin(6 * a)) * math.cos(a), cy + (k * 18 + 6 * math.sin(6 * a)) * math.sin(a)) for a in [j * math.pi / 60 for j in range(120)]]
            o += f'<path d="{smooth(pts, closed=True)}" fill="{cols[k % 4]}"/>'
    return o + tex()


PATTERNS = [
    ("pink_red_checker", checker(P["pink"], P["red"])),
    ("hot_pink_checker", checker(P["white"], P["hot"], 30)),
    ("wavy_checker", wavy_checker),
    ("wavy_stripes_sunset", wavy_stripes([P["cream"], P["hot"], P["orange"], P["butter"], P["pink"]])),
    ("wavy_stripes_pink", wavy_stripes([P["white"], P["pink"], P["bubble"]])),
    ("heart_characters", tossed_items(P["bubble"], [I.walking_heart, I.heart_eyes, I.winking_heart, I.waving_heart, I.kissy_heart], 4, 0.4)),
    ("smileys", smileys),
    ("groovy_flowers", flowers(P["cream"], None)),
    ("retro_hearts", hearts_on(P["cream"], [P["red"], P["hot"], P["pink"], P["butter"]])),
    ("hearts_on_red", hearts_on(P["red"], [P["pink"], P["bubble"], P["white"]], 0.9, 7)),
    ("pink_leopard", leopard),
    ("disco_tiles", disco),
    ("lightning_love", lightning),
    ("candy_hearts", tossed_items(P["white"], [I.candy_heart("BE MINE", P["bubble"], 22), I.candy_heart("HOT", P["butter"], 34),
                                               I.candy_heart("LOVE YA", P["lilac"], 22), I.candy_heart("XOXO", P["mint"], 26)], 5, 0.28)),
    ("cherries_strawberries", tossed_items(P["pink"], [I.cherries, I.strawberry], 4, 0.34)),
    ("rainbows", tossed_items(P["cream"], [I.rainbow, lambda: I.heart_sticker_burst()], 4, 0.3)),
]
