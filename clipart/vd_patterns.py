"""20 seamless Valentine digital papers. Each fn -> svg body for a 300x300 tile.

Seamless: every motif is drawn once as a string, then repeated at the 8 neighbouring
tile offsets, so anything crossing an edge reappears on the opposite edge.
Pattern fills use periods that divide 300 exactly.
"""
import math

from vd_core import P, INK, R, pat, heart, fancy_bow, blob, shape, stroke, spk, text, circ, rot, line, smooth, wash
import vd_illus as I

T = 300


def bg(c):
    return f'<rect width="{T}" height="{T}" fill="{c}"/>'


def paper_grain():
    """very soft paper texture, tiled seamlessly via stitchTiles."""
    return (f'<filter id="grain" x="0" y="0" width="1" height="1"><feTurbulence type="fractalNoise" baseFrequency=".9" '
            f'numOctaves="2" stitchTiles="stitch" result="n"/><feColorMatrix type="matrix" values="0 0 0 0 0.45 0 0 0 0 0.3 '
            f'0 0 0 0 0.3 0 0 0 0.06 0"/></filter><rect width="{T}" height="{T}" filter="url(#grain)"/>')


def wrap(svg):
    return "".join(f'<g transform="translate({dx},{dy})">{svg}</g>' for dx in (-T, 0, T) for dy in (-T, 0, T))


def at(x, y, k, body, deg=0, c=100):
    """place a 200-canvas illustration body centred on (x,y) at scale k."""
    return f'<g transform="translate({x:.1f},{y:.1f}) rotate({deg:.1f}) scale({k}) translate({-c},{-c})">{body}</g>'


def tossed(n, make, jitter=0.32, half_drop=True):
    """n x n jittered grid; make(x, y, i, deg) -> svg."""
    o, cell, i = "", T / n, 0
    for r in range(n):
        for q in range(n):
            x = (q + 0.5 + (0.5 if half_drop and r % 2 else 0)) * cell + R.uniform(-jitter, jitter) * cell
            y = (r + 0.5) * cell + R.uniform(-jitter, jitter) * cell
            o += wrap(make(x % T, y, i, R.uniform(-25, 25)))
            i += 1
    return o


def filled(f, op=1):
    return f'<rect width="{T}" height="{T}" fill="{f}" opacity="{op}" filter="url(#wc)"/>'


# ----------------------------------------------------------------- papers
def gingham(a, b, s=30):
    def f():
        return bg(a) + filled(pat("gingham", a, b, s)) + paper_grain()
    return f


def tossed_hearts():
    cols = [P["red"], P["pink"], P["cherry"], P["baby"]]
    return bg(P["blush"]) + tossed(6, lambda x, y, i, d: heart(x, y, 1.15 + 0.35 * (i % 3), cols[i % 4], w=1.4, deg=d)) + paper_grain()


def bows():
    cols = [P["pink"], P["red"], P["baby"]]
    return bg(P["cream"]) + tossed(4, lambda x, y, i, d: f'<g transform="rotate({d * 0.5:.1f} {x:.1f} {y:.1f})">'
                                   + fancy_bow(x, y - 10, 0.62, cols[i % 3], w=1.4) + '</g>', 0.2) + paper_grain()


def cherries():
    return bg(P["cream"]) + tossed(4, lambda x, y, i, d: at(x, y, 0.34, I.cherry_pair(100, 105), d), 0.22) + paper_grain()


def polka(a, b, r=6, step=30):
    def f():
        o = bg(a)
        for yy in range(0, T, step):
            for xx in range(0, T, step):
                x = xx + (step / 2 if (yy // step) % 2 else 0)
                o += wrap(f'<circle cx="{x:.1f}" cy="{yy + step / 2:.1f}" r="{r + R.uniform(-0.6, 0.6):.1f}" fill="{b}" '
                          f'opacity=".85" filter="url(#wc)"/>')
        return o + paper_grain()
    return f


def stripes(a, b, s=30):
    def f():
        return bg(a) + filled(pat("stripes", a, b, s)) + paper_grain()
    return f


def checker(a, b, s=50):
    def f():
        return bg(a) + filled(pat("checker", a, b, s)) + paper_grain()
    return f


def convo_hearts():
    words = ["BE MINE", "XOXO", "LOVE", "CUTIE", "HUGS", "U+ME", "SWEET", "KISS ME"]
    cols = [P["baby"], P["butter"], P["lilac"], P["sky"], "#CFE6C8", P["coral"]]

    def mk(x, y, i, d):
        return at(x, y, 0.26, heart(100, 100, 5, cols[i % len(cols)], op=0.85)
                  + text(100, 106, words[i % len(words)], P["burgundy"], 22, "Montserrat", 800, 0, 1), d)
    return bg(P["blush"]) + tossed(5, mk, 0.18) + paper_grain()


def mixed_icons():
    items = [lambda: heart(100, 100, 4, P["red"]), I.x_lips, I.l_envelope, lambda: I.cherry_pair(100, 105),
             lambda: fancy_bow(100, 90, 1.5, P["pink"]), lambda: I.rose(100, 100, 40, P["red"])]

    def mk(x, y, i, d):
        R.seed(i)
        return at(x, y, 0.26, items[i % len(items)](), d)
    return bg(P["blush"]) + tossed(5, mk, 0.2) + spk_scatter(30, P["gold"]) + paper_grain()


def spk_scatter(n, c):
    o = ""
    for _ in range(n):
        o += wrap(spk([(R.uniform(0, T), R.uniform(0, T), R.uniform(3, 6))], c, 1.4))
    return o


def lips():
    return bg(P["baby"]) + tossed(4, lambda x, y, i, d: at(x, y, 0.3, I.x_lips(), d * 1.2), 0.3) + paper_grain()


def letters():
    def mk(x, y, i, d):
        R.seed(i)
        return at(x, y, 0.3, I.l_envelope(), d) if i % 2 == 0 else heart(x, y, 1.2, P["pink"], w=1.3, deg=d)
    return bg(P["cream"]) + tossed(5, mk, 0.2) + paper_grain()


def strawberries():
    return bg(P["blush"]) + tossed(5, lambda x, y, i, d: at(x, y, 0.3, I.strawberry(100, 100), d), 0.2) + paper_grain()


def tulips():
    cols = [P["pink"], P["red"], P["coral"], P["baby"]]

    def mk(x, y, i, d):
        body = (stroke([(100, 170), (99, 125), (100, 92)], P["leaf"], 3.2) + I.leaf(99, 160, 70, 118, 12)
                + I.tulip(100, 96, 2.2, cols[i % 4]))
        return at(x, y - 6, 0.34, body, d * 0.5)
    return bg(P["cream"]) + tossed(4, mk, 0.2) + paper_grain()


def ditsy_hearts(bgc, cols, n=10, s=0.55):
    def f():
        return bg(bgc) + tossed(n, lambda x, y, i, d: heart(x, y, s, cols[i % len(cols)], cols[i % len(cols)], 0.6, d, 0.9), 0.35) + paper_grain()
    return f


def xoxo():
    def mk(x, y, i, d):
        w = "xoxo"
        return f'<text x="{x:.1f}" y="{y:.1f}" font-family="Shrikhand" font-size="26" fill="{P["red"] if i % 3 else P["cherry"]}" ' \
               f'text-anchor="middle" transform="rotate({d * 0.6:.1f} {x:.1f} {y:.1f})" filter="url(#wc)">{w}</text>'
    return bg(P["baby"]) + tossed(4, mk, 0.1) + paper_grain()


def heart_lattice():
    o = bg(P["blush"])
    step = 50
    for r in range(6):
        for q in range(6):
            x = q * step + (step / 2 if r % 2 else 0)
            y = r * step + step / 2
            c = P["red"] if (q + r) % 3 == 0 else P["pink"]
            o += wrap(heart(x, y, 1.3, c, w=1.2, op=0.8))
    for r in range(6):
        for q in range(6):
            x = q * step + (0 if r % 2 else step / 2)
            o += wrap(spk([(x, r * step + step / 2, 4)], P["gold"], 1.4))
    return o + paper_grain()


def stripe_hearts():
    o = bg(P["cream"]) + filled(pat("stripes", P["cream"], P["baby"], 30), 0.9)
    for r in range(10):
        for q in range(5):
            x = q * 60 + 22.5 + (30 if r % 2 else 0)
            o += wrap(heart(x, r * 30 + 15, 0.5, P["red"], P["red"], 0.6, op=0.9))
    return o + paper_grain()


def roses():
    cols = [P["red"], P["pink"], P["baby"]]

    def mk(x, y, i, d):
        R.seed(i + 3)
        body = I.leaf(100, 100, 150, 70, 14) + I.leaf(100, 100, 52, 140, 12) + I.rose(100, 100, 38, cols[i % 3])
        return at(x, y, 0.34, body, d * 2)
    return bg(P["blush"]) + tossed(4, mk, 0.22) + paper_grain()


def love_notes_night():
    def mk(x, y, i, d):
        return heart(x, y, 0.9 + 0.3 * (i % 2), [P["pink"], P["baby"], P["red"]][i % 3], P["baby"], 1, d, 0.9)
    return bg(P["burgundy"]) + tossed(6, mk, 0.3) + spk_scatter(40, P["butter"]) + paper_grain()


PATTERNS = [
    ("red_gingham", gingham(P["white"], P["red"])),
    ("pink_gingham", gingham(P["white"], P["pink"])),
    ("tossed_hearts", tossed_hearts),
    ("coquette_bows", bows),
    ("cherries", cherries),
    ("red_polka_dots", polka(P["red"], P["baby"])),
    ("pink_candy_stripes", stripes(P["white"], P["baby"])),
    ("pink_checkerboard", checker(P["blush"], P["pink"])),
    ("conversation_hearts", convo_hearts),
    ("valentine_icons", mixed_icons),
    ("kiss_lips", lips),
    ("love_letters", letters),
    ("strawberries", strawberries),
    ("tulips", tulips),
    ("ditsy_hearts_red", ditsy_hearts(P["red"], [P["baby"], P["blush"], P["pink"]])),
    ("ditsy_hearts_cream", ditsy_hearts(P["cream"], [P["red"], P["pink"], P["cherry"]])),
    ("xoxo", xoxo),
    ("heart_lattice", heart_lattice),
    ("striped_hearts", stripe_hearts),
    ("roses", roses),
    ("sweetheart_night", love_notes_night),
]
