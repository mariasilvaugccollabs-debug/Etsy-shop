"""Shared helpers for the Valentine clip art pack: palette, painterly primitives, pattern fills, page builder."""
import math
import random

import paint  # noqa: F401  (patches doodles with the painterly wash/line)
import doodles as D

smooth, sparkle, squiggle, bow = D.smooth, D.sparkle, D.squiggle, D.bow
wash, line = paint._wash, paint._line

P = dict(
    cherry="#C8102E", red="#D7263D", burgundy="#7A1426", pink="#F07FA0", baby="#F8BBCB", blush="#FDE3EA",
    cream="#FBF1E3", butter="#F6DE8D", sage="#9CB894", leaf="#6F9A6A", coral="#F08A6E", gold="#D6AE62",
    brown="#7A4A36", choc="#5A3428", pearl="#FFF8F0", sky="#BFD7EA", lilac="#D9C2E6", white="#FFFFFF",
    ink="#7A1426", black="#2B2326", silver="#D9D4D6",
)
INK = P["ink"]
W = 2.4

# ----------------------------------------------------------------- per-item defs (patterns, clip paths)
_DEFS = []
_N = [0]


def reset():
    _DEFS.clear()
    _N[0] = 0


def _id(p):
    _N[0] += 1
    return f"{p}{_N[0]}"


def pat(kind, a, b, s=12, rot=0):
    """pattern fill -> 'url(#id)'. kinds: gingham, dots, stripes, checker, hearts."""
    i = _id("pt")
    if kind == "gingham":
        body = (f'<rect width="{s}" height="{s}" fill="{a}"/><rect width="{s/2}" height="{s}" fill="{b}" opacity=".45"/>'
                f'<rect width="{s}" height="{s/2}" fill="{b}" opacity=".45"/>')
    elif kind == "dots":
        body = f'<rect width="{s}" height="{s}" fill="{a}"/><circle cx="{s/2}" cy="{s/2}" r="{s*0.18}" fill="{b}"/>'
    elif kind == "stripes":
        body = f'<rect width="{s}" height="{s}" fill="{a}"/><rect width="{s/2}" height="{s}" fill="{b}"/>'
    elif kind == "checker":
        body = (f'<rect width="{s}" height="{s}" fill="{a}"/><rect width="{s/2}" height="{s/2}" fill="{b}"/>'
                f'<rect x="{s/2}" y="{s/2}" width="{s/2}" height="{s/2}" fill="{b}"/>')
    elif kind == "hearts":
        hp = smooth(heart_pts(s / 2, s / 2, s * 0.022), closed=True)
        body = f'<rect width="{s}" height="{s}" fill="{a}"/><path d="{hp}" fill="{b}"/>'
    else:
        raise ValueError(kind)
    _DEFS.append(f'<pattern id="{i}" patternUnits="userSpaceOnUse" width="{s}" height="{s}" '
                 f'patternTransform="rotate({rot})">{body}</pattern>')
    return f"url(#{i})"


def clip(d):
    i = _id("cl")
    _DEFS.append(f'<clipPath id="{i}"><path d="{d}"/></clipPath>')
    return f"url(#{i})"


def page(body, w, h, fonts=""):
    return (f'<!DOCTYPE html><html><head><meta charset="utf-8">{fonts}<style>html,body{{margin:0;background:transparent}}'
            f'svg{{display:block;overflow:visible}}</style></head><body><svg xmlns="http://www.w3.org/2000/svg" '
            f'xmlns:xlink="http://www.w3.org/1999/xlink" width="{w}" height="{h}" viewBox="0 0 {w} {h}">'
            f'{paint.PAINT_DEFS}<defs>{"".join(_DEFS)}</defs>{body}</svg></body></html>')


FONTS = ('<link href="https://fonts.googleapis.com/css2?family=Ms+Madi&family=Dancing+Script:wght@700'
         '&family=Shrikhand&family=Cormorant+Garamond:ital,wght@1,600&family=Montserrat:wght@600;800&display=block" rel="stylesheet">')

# ----------------------------------------------------------------- geometry
R = random.Random(1)


def seed(n):
    R.seed(n)
    D.R.seed(n)


def J(pts, a=1.0):
    return [(x + R.uniform(-a, a), y + R.uniform(-a, a)) for x, y in pts]


def poly(pts):
    return "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts) + " Z"


def rot(pts, cx, cy, deg):
    a = math.radians(deg)
    c, s = math.cos(a), math.sin(a)
    return [(cx + (x - cx) * c - (y - cy) * s, cy + (x - cx) * s + (y - cy) * c) for x, y in pts]


def scale(pts, cx, cy, sx, sy=None):
    sy = sx if sy is None else sy
    return [(cx + (x - cx) * sx, cy + (y - cy) * sy) for x, y in pts]


def heart_pts(cx, cy, s, n=36, t0=0, t1=2 * math.pi, closed=True):
    out = []
    rng = n if closed else n + 1
    for i in range(rng):
        t = t0 + (t1 - t0) * i / n
        x = 16 * math.sin(t) ** 3
        y = -(13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t))
        out.append((cx + x * s, cy + (y + 2.5) * s))
    return out


def circ(cx, cy, rx, ry=None, n=28, a0=0, a1=2 * math.pi, closed=True):
    ry = rx if ry is None else ry
    rng = n if closed else n + 1
    return [(cx + rx * math.cos(a0 + (a1 - a0) * i / n), cy + ry * math.sin(a0 + (a1 - a0) * i / n)) for i in range(rng)]


def rrect(x, y, w, h, r, n=4):
    """rounded rectangle as point list (for smooth=False polys use small steps)."""
    pts = []
    for cx, cy, a0 in [(x + w - r, y + r, -90), (x + w - r, y + h - r, 0), (x + r, y + h - r, 90), (x + r, y + r, 180)]:
        for i in range(n + 1):
            a = math.radians(a0 + 90 * i / n)
            pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    return pts


# ----------------------------------------------------------------- painterly shapes
def fill(pts, c, op=0.62, curvy=True):
    d = smooth(pts, closed=True) if curvy else poly(pts)
    return wash(d, c, op)


def outline(pts, c=INK, w=W, curvy=True, closed=True, jit=0.7, op=1):
    pj = J(pts, jit)
    d = smooth(pj, closed=closed) if curvy else (poly(pj) if closed else "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pj))
    return line(d, c, w, op)


def shape(pts, c, ink=INK, w=W, op=0.62, curvy=True, jit=0.7):
    return fill(pts, c, op, curvy) + outline(pts, ink, w, curvy, True, jit)


def heart(cx, cy, s, c, ink=INK, w=W, deg=0, op=0.62):
    p = heart_pts(cx, cy, s)
    if deg:
        p = rot(p, cx, cy, deg)
    return shape(p, c, ink, w, op, jit=s * 0.2)


def blob(cx, cy, rx, ry, c, ink=INK, w=W, op=0.62):
    return shape(circ(cx, cy, rx, ry), c, ink, w, op)


def stroke(pts, c, w=W, op=1, jit=0.6):
    return line(smooth(J(pts, jit)), c, w, op)


def shine(pts, w=3.5, op=0.75):
    return line(smooth(pts), P["white"], w, op)


def spk(pts, c=None, w=2):
    c = c or P["gold"]
    return "".join(sparkle(x, y, r, c, w) for x, y, r in pts)


def pearl(cx, cy, r):
    return (f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="{P["pearl"]}" stroke="#C9BFB4" stroke-width="{max(0.6, r*0.18):.2f}"/>'
            f'<circle cx="{cx-r*0.35:.1f}" cy="{cy-r*0.35:.1f}" r="{r*0.32:.1f}" fill="#FFFFFF"/>')


def pearls_along(pts, r, step):
    out, acc = [], 0
    last = pts[0]
    out.append(pearl(*last, r))
    for p in pts[1:]:
        d = math.dist(p, last)
        acc += d
        if acc >= step:
            out.append(pearl(*p, r))
            acc = 0
        last = p
    return "".join(out)


def text(x, y, s, c, size, font="Montserrat", weight=700, deg=0, ls=0, style="normal", anchor="middle", extra=""):
    return (f'<text x="{x}" y="{y}" font-family="{font}" font-weight="{weight}" font-style="{style}" font-size="{size}" '
            f'fill="{c}" text-anchor="{anchor}" letter-spacing="{ls}" transform="rotate({deg} {x} {y})" {extra}>{s}</text>')


def _ribbon(center, wdt):
    """filled ribbon strip along a centre line, with a V-notched end."""
    L, Rr = [], []
    for i, (x, y) in enumerate(center):
        a = center[min(i + 1, len(center) - 1)]
        b = center[max(i - 1, 0)]
        dx, dy = a[0] - b[0], a[1] - b[1]
        n = math.hypot(dx, dy) or 1
        nx, ny = -dy / n, dx / n
        ww = wdt * (0.75 + 0.25 * i / (len(center) - 1))
        L.append((x + nx * ww, y + ny * ww))
        Rr.append((x - nx * ww, y - ny * ww))
    ex, ey = center[-1]
    px, py = center[-2]
    notch = (ex - (ex - px) * 0.9, ey - (ey - py) * 0.9)
    return L + [notch] + list(reversed(Rr))


def fancy_bow(cx, cy, s, c, ink=INK, w=2.2, kind=None, c2=None):
    """coquette bow: puffy loops, wide ribbon tails with notched ends, knot. optional pattern fill."""
    f = pat(kind, c, c2 or P["white"], 7 * s / 1.2, 45 if kind == "stripes" else 0) if kind else c
    o = ""
    tf = lambda pts: [(cx + x * s, cy + y * s) for x, y in pts]
    for flip in (-1, 1):
        tail = tf([(flip * 3, 4), (flip * 10, 18), (flip * 12, 34), (flip * 20, 50), (flip * 22, 62)])
        o += shape(_ribbon(tail, 5.2 * s), f, ink, w * 0.8, 0.8, curvy=False, jit=0.3 * s)
    for flip in (-1, 1):
        loop = tf([(0, 0), (flip * 12, -14), (flip * 32, -22), (flip * 44, -12), (flip * 42, 4), (flip * 24, 8)])
        o += shape(loop, f, ink, w, 0.8, jit=0.4 * s)
        o += line(smooth(tf([(flip * 6, -2), (flip * 22, -10), (flip * 34, -8)])), ink, w * 0.7, 0.8)
        o += line(smooth(tf([(flip * 8, 2), (flip * 24, 2)])), ink, w * 0.5, 0.6)
    o += shape(tf([(-7, -6), (7, -6), (8, 6), (-8, 6)]), f, ink, w, 0.9, jit=0.2 * s)
    return o + line(smooth(tf([(-24, -16), (-34, -18)])), "#FFFFFF", 2.4 * s, 0.6)
