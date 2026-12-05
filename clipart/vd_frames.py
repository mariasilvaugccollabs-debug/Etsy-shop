"""25 frames, labels, tags and borders. Each fn -> (svg body, w, h). Centres are left empty for the buyer's text/photo."""
import math

from vd_core import (P, INK, W, pat, J, poly, rot, heart_pts, circ, rrect, fill, outline, shape, heart, blob, stroke,
                     shine, spk, pearl, pearls_along, text, fancy_bow, smooth, line, R)
import vd_illus as I


def scallop(pts, r, c, edge, inner=None):
    """scalloped shape: circles along the outline + filled centre."""
    o = "".join(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{c}" filter="url(#wc)"/>' for x, y in pts)
    o += fill(pts, c, 1)
    o += "".join(line(f"M{x-r*0.7:.1f},{y:.1f} A{r},{r} 0 0 1 {x+r*0.7:.1f},{y:.1f}", edge, 1.6, 0.5) for x, y in pts[::3])
    if inner:
        o += line(smooth(inner, closed=True), edge, 1.4, 0.8)
    return o


def heart_ring():
    o = ""
    for i, (x, y) in enumerate(heart_pts(150, 150, 8.2, 34)):
        o += heart(x, y, 1.1 + 0.3 * (i % 2), [P["red"], P["baby"], P["pink"], P["coral"]][i % 4], w=1.4, deg=R.uniform(-25, 25))
    return o + fancy_bow(150, 68, 1.0, P["red"], kind="gingham", c2=P["white"], w=1.8), 300, 300


def bow_frame():
    o = outline(rrect(40, 60, 220, 220, 24, 6), P["pink"], 7, jit=0.6) + outline(rrect(52, 72, 196, 196, 16, 6), P["baby"], 2.4, jit=0.4)
    return o + fancy_bow(150, 62, 1.5, P["pink"], w=2), 300, 300


def scallop_circle():
    pts = circ(150, 150, 118, 118, 40)
    return scallop(pts, 12, P["blush"], P["pink"], circ(150, 150, 98, 98, 40)) + heart(150, 52, 1.2, P["red"], w=1.4), 300, 300


def scallop_heart():
    pts = heart_pts(150, 150, 8.4, 44)
    return scallop(pts, 11, P["baby"], P["red"], heart_pts(150, 150, 7.2, 40)), 300, 300


def scallop_d(pts, sweep=1, k=1.0):
    """closed path of outward arcs between consecutive points."""
    d = f"M{pts[0][0]:.1f},{pts[0][1]:.1f}"
    for i in range(len(pts)):
        x0, y0 = pts[i]
        x1, y1 = pts[(i + 1) % len(pts)]
        r = math.dist((x0, y0), (x1, y1)) / 2 * k
        d += f" A{r:.1f},{r:.1f} 0 0 {sweep} {x1:.1f},{y1:.1f}"
    return d + " Z"


def _holes(pts, r):
    return "".join(f" M{x - r:.1f},{y:.1f} a{r},{r} 0 1 0 {2 * r},0 a{r},{r} 0 1 0 {-2 * r},0" for x, y in pts)


def _doily(outer, ring1, ring2, inner, c, edge):
    d = scallop_d(outer) + _holes(ring1, 3.4) + _holes(ring2, 2.2) + " " + smooth(inner, closed=True)
    o = f'<path d="{d}" fill="{c}" fill-rule="evenodd" opacity=".95" filter="url(#wc)"/>'
    o += line(scallop_d(outer), edge, 1.2, 0.7) + line(smooth(inner, closed=True), edge, 1.2, 0.7)
    return o


def doily_round():
    o = _doily(circ(150, 150, 128, 128, 40), circ(150, 150, 114, 114, 40), circ(150, 150, 103, 103, 56),
               circ(150, 150, 92, 92, 48), P["baby"], P["pink"])
    return o + spk([(48, 42, 10), (256, 258, 8)], P["gold"], 2), 300, 300


def even(pts, n):
    """resample a closed polyline at equal arc length."""
    P2 = pts + [pts[0]]
    L = [0]
    for i in range(1, len(P2)):
        L.append(L[-1] + math.dist(P2[i - 1], P2[i]))
    out, j = [], 0
    for k in range(n):
        t = L[-1] * k / n
        while L[j + 1] < t:
            j += 1
        f = (t - L[j]) / ((L[j + 1] - L[j]) or 1)
        out.append((P2[j][0] + (P2[j + 1][0] - P2[j][0]) * f, P2[j][1] + (P2[j + 1][1] - P2[j][1]) * f))
    return out


def doily_heart():
    hp = lambda s, n: [p for p in even(heart_pts(150, 146, s, 400), n)]
    far = lambda pts, s: [p for p in pts if math.dist(p, (150, 146 - 2.5 * s)) > 20]
    o = _doily(even(heart_pts(150, 146, 8.8, 400), 50), far(hp(7.8, 46), 7.8), far(hp(7.15, 60), 7.15),
               heart_pts(150, 150, 6.3, 60), P["baby"], P["pink"])
    return o + spk([(40, 40, 10), (262, 250, 8)], P["gold"], 2), 300, 300


def pearl_oval():
    pts = circ(150, 156, 100, 124, 90)
    return pearls_along(pts, 5.2, 10.5) + fancy_bow(150, 36, 1.2, P["baby"], w=1.8), 300, 300


def gingham_card():
    o = shape([(30, 40), (270, 40), (270, 260), (30, 260)], pat("gingham", P["white"], P["red"], 16), curvy=False, op=0.9)
    o += shape(rrect(54, 64, 192, 172, 14, 5), P["cream"], INK, 1.6, op=0.97)
    return o + heart(150, 76, 1.2, P["red"], w=1.4), 300, 300


def checker_heart():
    outer = smooth(heart_pts(150, 150, 8.6, 50), closed=True)
    inner = smooth(list(reversed(heart_pts(150, 152, 6.4, 50))), closed=True)
    f = pat("checker", P["blush"], P["red"], 18)
    o = f'<path d="{outer} {inner}" fill="{f}" fill-rule="evenodd" opacity=".9" filter="url(#wc)"/>'
    o += outline(heart_pts(150, 150, 8.6, 50), INK, 2, jit=0.5) + outline(heart_pts(150, 152, 6.4, 50), INK, 1.6, jit=0.4)
    return o + fancy_bow(150, 64, 1.0, P["baby"], w=1.6), 300, 300


def tag(fillc, accent):
    def f():
        fc = fillc() if callable(fillc) else fillc
        pts = [(110, 40), (190, 40), (230, 90), (230, 270), (70, 270), (70, 90)]
        o = shape(pts, fc, op=0.88, curvy=False)
        o += f'<circle cx="150" cy="78" r="10" fill="#FFFFFF" stroke="{INK}" stroke-width="1.6"/>'
        o += stroke([(150, 72), (140, 40), (160, 14), (150, -6)], P["choc"], 2, 0.8)
        return o + heart(150, 240, 1.0, accent, w=1.4), 300, 300
    return f


def ticket():
    o = shape([(20, 80), (280, 80), (280, 128), (268, 150), (280, 172), (280, 220), (20, 220), (20, 172), (32, 150), (20, 128)], P["red"], curvy=False, op=0.8)
    o += outline(rrect(40, 96, 220, 108, 6, 3), P["cream"], 2.2, jit=0.3)
    o += text(150, 128, "ADMIT ONE", P["cream"], 18, "Montserrat", 800, 0, 4)
    o += text(150, 182, "to my heart", P["cream"], 26, "Dancing Script", 700)
    return o, 300, 300


def banner(c, c2):
    def f():
        o = shape([(10, 110), (60, 110), (60, 170), (10, 170), (30, 140)], c2, curvy=False)
        o += shape([(290, 110), (240, 110), (240, 170), (290, 170), (270, 140)], c2, curvy=False)
        o += shape([(40, 92), (260, 92), (260, 156), (40, 156)], c, curvy=False, op=0.8)
        return o, 300, 240
    return f


def strip(item, n, w=600, h=150):
    def f():
        o = stroke([(10, 30), (150, 60), (300, 68), (450, 60), (590, 30)], INK, 1.6, 0.8)
        for i in range(n):
            t = (i + 0.5) / n
            x = 10 + 580 * t
            y = 30 + 38 * math.sin(math.pi * t)
            o += item(x, y + 30, i)
        return o, w, h
    return f


def _bunting(x, y, i):
    c = [P["red"], P["baby"], pat("gingham", P["white"], P["red"], 8), P["pink"], P["cream"]][i % 5]
    return heart(x, y, 1.5, c, w=1.6)


def _cherry(x, y, i):
    return f'<g transform="translate({x-100*0.45:.1f},{y-110*0.45:.1f}) scale(0.45)">{I.cherry_pair(100, 110)}</g>'


def _bow(x, y, i):
    return fancy_bow(x, y - 10, 0.75, [P["red"], P["baby"]][i % 2], kind="gingham" if i % 2 else None, c2=P["white"], w=1.4)


def scallop_rect():
    pts = []
    for side in range(4):
        for k in range(10):
            t = k / 10
            pts.append([(40 + 220 * t, 70), (260, 70 + 160 * t), (260 - 220 * t, 230), (40, 230 - 160 * t)][side])
    return scallop(pts, 10, P["blush"], P["pink"], rrect(56, 86, 188, 128, 8, 4)), 300, 300


def cloud_bubble():
    pts = circ(150, 130, 112, 78, 14)
    d = scallop_d(pts, 1, 1.05)
    o = shape([(104, 180), (78, 252), (150, 196)], P["baby"], P["pink"], 2, 0.95, curvy=False)
    o += f'<path d="{d}" fill="{P["baby"]}" filter="url(#wc)"/>'
    return o + line(d, P["pink"], 2.2, 0.9), 300, 300


def heart_bubble():
    p = heart_pts(150, 136, 7.6)
    o = shape(p, P["blush"], P["pink"], 2.4, op=0.95)
    return o + shape([(118, 240), (96, 286), (150, 252)], P["blush"], P["pink"], 2, 0.95, curvy=False), 300, 300


def polaroid_blank():
    o = shape(rot([(50, 20), (250, 20), (250, 280), (50, 280)], 150, 150, -4), P["white"], "#B9AAA3", 2, 0.97, curvy=False)
    o += shape(rot([(66, 36), (234, 36), (234, 220), (66, 220)], 150, 150, -4), P["blush"], INK, 1.2, 0.6, curvy=False)
    return o + f'<rect x="124" y="6" width="56" height="22" fill="{P["butter"]}" opacity=".8" transform="rotate(-8 150 17)"/>', 300, 300


def floral_corner():
    o = stroke([(20, 280), (40, 180), (90, 90), (190, 30), (290, 20)], P["leaf"], 2.6)
    for t, side in [(0.1, 1), (0.22, -1), (0.36, 1), (0.5, -1), (0.66, 1), (0.8, -1), (0.92, 1)]:
        x = 20 + 270 * t
        y = 280 - 260 * (1 - (1 - t) ** 2)
        o += I.leaf(x, y, x + side * 26, y - side * 10 - 18, 8)
    for _ in range(16):
        t = R.uniform(0.05, 0.98)
        x = 20 + 270 * t + R.uniform(-14, 14)
        y = 280 - 260 * (1 - (1 - t) ** 2) + R.uniform(-14, 14)
        o += blob(x, y, 3.8, 3.8, P["pink"], w=0.8, op=0.9)
    o += I.rose(48, 200, 26, P["red"]) + I.rose(84, 128, 22, P["baby"]) + I.rose(150, 64, 20, P["pink"]) + I.rose(236, 28, 15, P["red"])
    o += I.tulip(30, 150, 1.0, P["coral"], -30) + I.tulip(200, 70, 0.9, P["baby"], 20)
    return o, 300, 300


def tulip_wreath():
    o = stroke(circ(150, 150, 105, 105, 40) + [circ(150, 150, 105, 105, 40)[0]], P["leaf"], 2.6)
    for i in range(12):
        a = i / 12 * 2 * math.pi
        x, y = 150 + 105 * math.cos(a), 150 + 105 * math.sin(a)
        o += I.leaf(x, y, x + 26 * math.cos(a + 1.9), y + 26 * math.sin(a + 1.9), 8)
        o += I.leaf(x, y, x + 20 * math.cos(a - 1.6), y + 20 * math.sin(a - 1.6), 6)
    for i in range(18):
        a = R.uniform(0, 2 * math.pi)
        o += blob(150 + (105 + R.uniform(-12, 12)) * math.cos(a), 150 + (105 + R.uniform(-12, 12)) * math.sin(a), 3.6, 3.6, P["baby"], w=0.8, op=0.9)
    for i in range(6):
        a = i / 6 * 2 * math.pi + 0.5
        x, y = 150 + 105 * math.cos(a), 150 + 105 * math.sin(a)
        o += I.tulip(x, y + 10, 1.1, [P["pink"], P["red"], P["coral"]][i % 3], math.degrees(a) + 90)
    return o, 300, 300


def stamp_blank():
    pts = []
    for side in range(4):
        for k in range(12):
            t = k / 12
            pts.append([(50 + 200 * t, 30), (250, 30 + 240 * t), (250 - 200 * t, 270), (50, 270 - 240 * t)][side])
    d = "M" + " ".join(f"{'A5,5 0 0 1 ' if i else ''}{x:.1f},{y:.1f}" for i, (x, y) in enumerate(pts)) + " Z"
    o = f'<path d="{d}" fill="#FFFFFF" stroke="#B9AAA3" stroke-width="1.6"/>'
    return o + shape([(64, 44), (236, 44), (236, 256), (64, 256)], P["blush"], INK, 1.4, 0.9, curvy=False), 300, 300


def label_bow():
    o = shape(rrect(30, 110, 240, 90, 45, 6), P["cream"], P["pink"], 2.4, op=0.97)
    o += outline(rrect(40, 120, 220, 70, 35, 6), P["baby"], 1.6, jit=0.3)
    return o + fancy_bow(40, 112, 0.8, P["red"], w=1.6), 300, 300


FRAMES = [
    ("heart_frame_hearts", heart_ring), ("bow_frame", bow_frame), ("scalloped_circle", scallop_circle),
    ("scalloped_heart", scallop_heart), ("lace_doily_round", doily_round), ("lace_doily_heart", doily_heart),
    ("pearl_oval_frame", pearl_oval), ("gingham_card", gingham_card), ("checkered_heart_frame", checker_heart),
    ("gift_tag_red", tag(P["red"], P["baby"])), ("gift_tag_pink", tag(P["baby"], P["red"])),
    ("gift_tag_gingham", tag(lambda: pat("gingham", P["white"], P["pink"], 12), P["red"])), ("love_ticket", ticket),
    ("ribbon_banner_red", banner(P["red"], P["cherry"])), ("ribbon_banner_pink", banner(P["baby"], P["pink"])),
    ("heart_bunting_border", strip(_bunting, 9)), ("cherry_border", strip(_cherry, 7)), ("bow_border", strip(_bow, 7)),
    ("scalloped_label", scallop_rect), ("cloud_speech_bubble", cloud_bubble), ("heart_speech_bubble", heart_bubble),
    ("polaroid_blank", polaroid_blank), ("rose_corner", floral_corner), ("tulip_wreath", tulip_wreath),
    ("bow_label", label_bow),
]
