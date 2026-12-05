"""Critter seamless papers (300x300)."""
import math
from vd_patterns import wrap, tossed, at, bg, T
from cute_core import P, R, heart, spark, oval, shape, pat, line
import cute_illus as I


def tex():
    return (f'<filter id="pgrain" x="0" y="0" width="1" height="1"><feTurbulence type="fractalNoise" baseFrequency=".9 .2" '
            f'numOctaves="2" stitchTiles="stitch"/><feColorMatrix type="matrix" values="0 0 0 0 0.3 0 0 0 0 0.2 0 0 0 0 0.18 '
            f'0 0 0 0.1 0"/></filter><rect width="{T}" height="{T}" filter="url(#pgrain)"/>')


def faces(bgc, species, n=4, k=0.42):
    def f():
        def mk(x, y, i, d):
            R.seed(i)
            sp = species[i % len(species)]
            _, _, behind, head = I.SPECIES[sp]()
            return at(x, y + 6, k, behind + head, d * 0.6, 84)
        return bg(bgc) + tossed(n, mk, 0.22) + tex()
    return f


def critters(bgc, items, n=4, k=0.38):
    def f():
        def mk(x, y, i, d):
            R.seed(i + 5)
            sp, pr = items[i % len(items)]
            return at(x, y, k, I.critter_body(sp, pr), d * 0.4)
        return bg(bgc) + tossed(n, mk, 0.2) + tex()
    return f


def hearts(bgc, cols, n=7, s=0.9):
    def f():
        def mk(x, y, i, d):
            return heart(x, y, s * (0.8 + 0.25 * (i % 3)), cols[i % len(cols)], 1.3, d)
        return bg(bgc) + tossed(n, mk, 0.3) + tex()
    return f


def gingham(a, b):
    def f():
        return bg(a) + f'<rect width="{T}" height="{T}" fill="{pat("gingham", a, b, 30)}" filter="url(#crayon)"/>' + tex()
    return f


def items(bgc, fns, n=4, k=0.3):
    def f():
        def mk(x, y, i, d):
            R.seed(i + 9)
            return at(x, y, k, fns[i % len(fns)](), d)
        return bg(bgc) + tossed(n, mk, 0.22) + tex()
    return f


def polka_hearts():
    o = bg(P["sky"])
    for r in range(6):
        for q in range(6):
            x = q * 50 + (25 if r % 2 else 0)
            o += wrap(heart(x, r * 50 + 25, 0.8, P["white"], 1.2))
    return o + tex()


def stripes():
    o = bg(P["cream"])
    for k in range(10):
        if k % 2:
            o += f'<rect x="{k*30}" y="-5" width="30" height="{T+10}" fill="{P["blush"]}" filter="url(#crayon)"/>'
    for r in range(10):
        for q in range(5):
            o += wrap(heart(q * 60 + 15 + (30 if r % 2 else 0) , r * 30 + 15, 0.4, P["red"], 0.8))
    return o + tex()


PATTERNS = [
    ("critter_faces_cream", faces(P["cream"], ["bear", "bunny", "kitty", "frog", "piggy", "panda", "penguin", "owl"])),
    ("critter_faces_pink", faces(P["blush"], ["duck", "lamb", "hedgehog", "puppy", "bear", "bunny", "kitty", "piggy"])),
    ("critters_with_hearts", critters(P["cream"], [("bear", "heart"), ("bunny", "heart"), ("kitty", "heart"), ("frog", "heart"), ("piggy", "heart")])),
    ("critters_on_blue", critters(P["sky"], [("penguin", "heart"), ("panda", "heart"), ("duck", "heart"), ("lamb", "heart"), ("owl", "heart")])),
    ("crayon_hearts", hearts(P["cream"], [P["red"], P["pink"], P["lilac"]])),
    ("hearts_on_pink", hearts(P["blush"], [P["red"], P["white"], P["rose"]], 8, 0.7)),
    ("pink_gingham", gingham(P["white"], P["pink"])),
    ("blue_gingham", gingham(P["white"], P["sky"])),
    ("sweet_treats", items(P["cream"], [I.cupcake, I.cookie, I.strawberry, I.chocolate_box, I.cherries])),
    ("love_letters", items(P["blush"], [I.envelope, I.love_letter_open, lambda: heart(100, 90, 3, P["red"])], 4, 0.32)),
    ("polka_hearts_blue", polka_hearts),
    ("striped_hearts", stripes),
    ("tulips_and_hearts", items(P["cream"], [I.tulip_bunch, lambda: heart(100, 90, 3, P["pink"]), I.rose], 4, 0.32)),
    ("rainbows_and_clouds", items(P["sky"], [I.rainbow, I.cloud_heart], 4, 0.34)),
]
