"""Valentine watercolour-doodle clip art: 50 illustrations + 25 word arts, each in 2 colourways = 150 PNGs.

  python3 valentine.py         -> work/items/*.html + work/items.json
  node render.js               -> out/png/<colourway>/*.png  (transparent, cropped)
"""
import json
import math
import os
import random
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "brand"))
import doodles as D  # noqa: E402
from doodles import smooth, line, wash, bow, sparkle, squiggle  # noqa: E402


# ------------------------------------------------------------------ painterly rendering (gouache / watercolour)
PAINT_DEFS = '''<defs>
<filter id="wc" x="-15%" y="-15%" width="130%" height="130%" color-interpolation-filters="sRGB">
  <feTurbulence type="fractalNoise" baseFrequency="0.04" numOctaves="3" seed="4" result="n"/>
  <feDisplacementMap in="SourceGraphic" in2="n" scale="4.5" xChannelSelector="R" yChannelSelector="G" result="shape"/>
  <feTurbulence type="fractalNoise" baseFrequency="0.012 0.06" numOctaves="3" seed="9" result="strk"/>
  <feColorMatrix in="strk" type="matrix" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 2.2 -0.7" result="strkA"/>
  <feComponentTransfer in="shape" result="light"><feFuncR type="linear" slope="0.78" intercept="0.22"/><feFuncG type="linear" slope="0.78" intercept="0.22"/><feFuncB type="linear" slope="0.78" intercept="0.22"/></feComponentTransfer>
  <feComposite in="shape" in2="strkA" operator="in" result="strokes"/>
  <feMerge result="body"><feMergeNode in="light"/><feMergeNode in="strokes"/></feMerge>
  <feMorphology in="shape" operator="erode" radius="1.3" result="inner"/>
  <feGaussianBlur in="inner" stdDeviation="1.4" result="innerb"/>
  <feComposite in="shape" in2="innerb" operator="out" result="edge"/>
  <feComponentTransfer in="edge" result="edgeDark"><feFuncR type="linear" slope="0.8"/><feFuncG type="linear" slope="0.8"/><feFuncB type="linear" slope="0.8"/><feFuncA type="linear" slope="0.6"/></feComponentTransfer>
  <feMerge result="painted"><feMergeNode in="body"/><feMergeNode in="edgeDark"/></feMerge>
  <feTurbulence type="fractalNoise" baseFrequency="0.35" numOctaves="2" seed="2" result="grain"/>
  <feColorMatrix in="grain" type="matrix" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 -0.45 1.18" result="grainA"/>
  <feComposite in="painted" in2="grainA" operator="in"/>
</filter>
<filter id="brush" x="-10%" y="-10%" width="120%" height="120%">
  <feTurbulence type="fractalNoise" baseFrequency="0.08" numOctaves="2" seed="6" result="n"/>
  <feDisplacementMap in="SourceGraphic" in2="n" scale="2" result="d"/>
  <feTurbulence type="fractalNoise" baseFrequency="0.5" numOctaves="1" seed="3" result="g"/>
  <feColorMatrix in="g" type="matrix" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 -0.8 1.4" result="gA"/>
  <feComposite in="d" in2="gA" operator="in"/>
</filter>
</defs>'''


def _wash(d, c, op=0.55):
    return f'<path d="{d}" fill="{c}" opacity="{min(1, op + 0.35):.2f}" filter="url(#wc)"/>'


def _line(d, c, w=1.6, op=1):
    if c.upper() == "#FFFFFF":
        return (f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" '
                f'stroke-linejoin="round" opacity="{op*0.85:.2f}" filter="url(#brush)"/>')
    return (f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w*0.62:.2f}" stroke-linecap="round" '
            f'stroke-linejoin="round" opacity="{op*0.55:.2f}" filter="url(#brush)"/>')


D.wash, D.line, D.DEFS = _wash, _line, PAINT_DEFS
wash, line = _wash, _line

HERE = os.path.dirname(os.path.abspath(__file__))
W = 2.4  # base stroke

WAYS = {
    "red": dict(ink="#7A1426", main="#D7263D", soft="#F29CAB", pale="#FBD3DA", gold="#C9A45C", green="#7FA878",
                brown="#6B3E2E", cream="#F3DDBE", text="#B3122E"),
    "pink": dict(ink="#A8385E", main="#F07FA0", soft="#F8BBCB", pale="#FDE3EA", gold="#E2B36A", green="#9CC59A",
                 brown="#8A5A44", cream="#F6E3C8", text="#E0577F"),
}


def J(pts, a=1.0):
    return D.jitter(pts, a)


def poly(pts):
    return "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts) + " Z"


def heart_pts(cx, cy, s, n=34):
    out = []
    for i in range(n):
        t = i / n * 2 * math.pi
        x = 16 * math.sin(t) ** 3
        y = -(13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t))
        out.append((cx + x * s, cy + (y + 2.5) * s))
    return out


def rot(pts, cx, cy, deg):
    a = math.radians(deg)
    return [(cx + (x - cx) * math.cos(a) - (y - cy) * math.sin(a), cy + (x - cx) * math.sin(a) + (y - cy) * math.cos(a)) for x, y in pts]


def heart(cx, cy, s, ink, fill, w=W, op=0.6, deg=0, jit=None):
    p = heart_pts(cx, cy, s)
    if deg:
        p = rot(p, cx, cy, deg)
    o = wash(smooth(p, closed=True), fill, op) if fill else ""
    return o + line(smooth(J(p, jit if jit is not None else s * 0.25), closed=True), ink, w)


def circle_pts(cx, cy, rx, ry=None, n=24):
    ry = ry or rx
    return [(cx + rx * math.cos(i / n * 2 * math.pi), cy + ry * math.sin(i / n * 2 * math.pi)) for i in range(n)]


def blob(cx, cy, rx, ry, ink, fill, w=W, op=0.6):
    p = circle_pts(cx, cy, rx, ry)
    return (wash(smooth(p, closed=True), fill, op) if fill else "") + line(smooth(J(p, 0.8), closed=True), ink, w)


def shape(pts, ink, fill, w=W, op=0.6, closed=True, curvy=True, jit=0.8):
    d = smooth(pts, closed=closed) if curvy else poly(pts)
    dj = smooth(J(pts, jit), closed=closed) if curvy else poly(J(pts, jit))
    return (wash(d, fill, op) if fill else "") + line(dj, ink, w)


def text(x, y, s, c, size, font="Montserrat", weight=700, deg=0, ls=0):
    return (f'<text x="{x}" y="{y}" font-family="{font}" font-weight="{weight}" font-size="{size}" fill="{c}" '
            f'text-anchor="middle" letter-spacing="{ls}" transform="rotate({deg} {x} {y})">{s}</text>')


def spk(pts, c, w=2):
    return "".join(sparkle(x, y, r, c, w) for x, y, r in pts)


# ------------------------------------------------------------------ illustrations (200x200 canvas)
def m_heart(C):
    return heart(100, 100, 5, C["ink"], C["main"])


def m_heart_sketch(C):
    return (heart(100, 100, 5, C["ink"], C["pale"], op=0.8) + line(smooth(J(heart_pts(103, 97, 4.8), 1.5), closed=True), C["main"], 1.6, 0.9))


def m_heart_sparkle(C):
    return heart(95, 108, 4.2, C["ink"], C["soft"]) + spk([(160, 50, 14), (40, 45, 9), (165, 150, 8)], C["gold"])


def m_heart_bow(C):
    return heart(100, 108, 4.6, C["ink"], C["main"]) + bow(100, 52, 1.2, C["ink"], C["pale"], 2)


def m_balloon(C):
    st = smooth(J([(100, 128), (96, 150), (106, 170), (98, 195)], 1))
    return line(st, C["ink"], 1.6) + heart(100, 75, 3.6, C["ink"], C["main"]) + f'<path d="M95,129 L105,129 L100,121 Z" fill="{C["main"]}" stroke="{C["ink"]}" stroke-width="1.6"/>' + line("M72,55 C76,45 84,40 92,40", "#FFFFFF", 4, 0.7)


def m_balloons(C):
    o = ""
    for cx, cy, s, f, end in [(65, 70, 2.8, "main", (98, 185)), (135, 65, 2.8, "soft", (102, 185)), (100, 45, 2.9, "pale", (100, 185))]:
        o += line(smooth(J([(cx, cy + 50 * s / 2.8 - 8), ((cx + end[0]) / 2, (cy + end[1]) / 2 + 10), end], 1)), C["ink"], 1.4)
    for cx, cy, s, f, _ in [(65, 70, 2.8, "main", 0), (135, 65, 2.8, "soft", 0), (100, 45, 2.9, "pale", 0)]:
        o += heart(cx, cy, s, C["ink"], C[f])
    return o + bow(100, 180, 0.7, C["ink"], C["main"], 1.6)


def m_heart_arrow(C):
    o = line("M30,165 L170,40", C["ink"], W)
    o += heart(100, 100, 4.2, C["ink"], C["main"], deg=-8)
    o += line("M100,103 L170,40", C["ink"], W)  # front part over the heart
    o += f'<path d="M170,40 L156,44 L166,54 Z" fill="{C["ink"]}"/>'
    for k in range(3):
        o += line(f"M{38-k*6},{158+k*5} l-12,-10 M{38-k*6},{158+k*5} l2,-16", C["ink"], 1.8)
    return o


def m_cupid_arrow(C):
    o = line(smooth(J([(25, 110), (100, 98), (160, 90)], 1)), C["ink"], W)
    o += heart(172, 88, 1.6, C["ink"], C["main"], deg=90)
    for k in range(3):
        x = 30 + k * 9
        o += shape([(x, 109), (x - 10, 92), (x - 2, 92), (x + 6, 108)], C["ink"], C["soft"], 1.4)
        o += shape([(x, 111), (x - 8, 128), (x, 128), (x + 7, 112)], C["ink"], C["soft"], 1.4)
    return o


def m_envelope(C):
    b = [(30, 60), (170, 60), (170, 150), (30, 150)]
    o = shape(b, C["ink"], C["pale"], curvy=False, op=0.8)
    o += line(poly(J([(30, 60), (100, 112), (170, 60)], 0.8))[:-2], C["ink"], W)
    o += line(f"M30,150 L84,104 M170,150 L116,104", C["ink"], 1.6)
    return o + heart(100, 110, 1.6, C["ink"], C["main"])


def m_letter(C):
    o = shape([(30, 90), (170, 90), (170, 170), (30, 170)], C["ink"], C["soft"], curvy=False)
    o += shape([(45, 45), (155, 45), (155, 140), (45, 140)], C["ink"], "#FFFFFF", curvy=False, op=0.95)
    for y in (70, 84, 98):
        o += squiggle(60, y, 140, y, C["soft"], amp=1.5, waves=6, w=1.6)
    o += heart(100, 58, 0.9, C["ink"], C["main"], w=1.4)
    o += shape([(30, 90), (100, 135), (170, 90), (170, 170), (30, 170)], C["ink"], C["pale"], curvy=False, op=0.95)
    return o + heart(75, 28, 1.0, C["ink"], C["main"], w=1.6, deg=-15) + heart(130, 20, 0.7, C["ink"], C["soft"], w=1.4, deg=12)


def m_garland(C):
    pts = [(10, 60), (55, 88), (100, 98), (145, 88), (190, 60)]
    o = line(smooth(J(pts, 0.6)), C["ink"], 1.6)
    for i, t in enumerate([0.12, 0.3, 0.5, 0.7, 0.88]):
        x = 10 + 180 * t
        y = 60 + 38 * math.sin(math.pi * t) + 2
        o += line(f"M{x:.1f},{y:.1f} L{x:.1f},{y+10:.1f}", C["ink"], 1.2)
        o += heart(x, y + 26, 1.25, C["ink"], [C["main"], C["soft"], C["pale"]][i % 3], w=1.8)
    return o


def m_wreath(C):
    o = ""
    for i in range(14):
        a = i / 14 * 2 * math.pi
        x, y = 100 + 62 * math.cos(a), 100 + 62 * math.sin(a)
        o += heart(x, y, 0.95 + 0.25 * (i % 2), C["ink"], [C["main"], C["soft"], C["pale"]][i % 3], w=1.6, deg=math.degrees(a) + 90)
    return o + bow(100, 162, 0.9, C["ink"], C["main"], 1.8)


def m_cherries(C):
    o = line(smooth(J([(75, 125), (85, 80), (112, 40)], 0.6)), C["green"], 2.6)
    o += line(smooth(J([(128, 132), (122, 85), (112, 40)], 0.6)), C["green"], 2.6)
    o += shape([(112, 40), (130, 22), (155, 26), (145, 45), (125, 48)], C["ink"], C["green"], 1.8)
    o += blob(72, 140, 27, 26, C["ink"], C["main"]) + blob(130, 146, 27, 26, C["ink"], C["main"])
    return o + line("M58,132 C60,124 66,120 72,120", "#FFFFFF", 3.5, 0.8) + line("M116,138 C118,130 124,126 130,126", "#FFFFFF", 3.5, 0.8)


def m_strawberry(C):
    body = [(100, 175), (70, 150), (52, 110), (58, 72), (100, 62), (142, 72), (148, 110), (130, 150)]
    o = shape(body, C["ink"], C["main"])
    R = random.Random(3)
    for _ in range(16):
        x, y = R.uniform(70, 130), R.uniform(80, 155)
        if abs(x - 100) < (y - 60) * 0.55 + 10:
            o += f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="2" ry="3.2" fill="{C["gold"]}" opacity="0.9"/>'
    for a in (-60, -25, 10, 45):
        rad = math.radians(a - 90)
        tip = (100 + 34 * math.cos(rad), 66 + 22 * math.sin(rad) + 8)
        o += shape([(100, 66), (tip[0] - 7, tip[1] + 4), tip, (tip[0] + 7, tip[1] + 4)], C["ink"], C["green"], 1.6)
    return o + line("M100,66 L102,40", C["green"], 3)


def m_cupcake(C):
    o = shape([(55, 110), (145, 110), (132, 180), (68, 180)], C["ink"], C["soft"], curvy=False)
    for x in range(70, 135, 12):
        o += line(f"M{x},{112} L{x + (x - 100) * 0.12:.1f},{178}", C["ink"], 1.2, 0.7)
    fr = [(45, 112), (52, 90), (75, 78), (82, 60), (100, 50), (118, 60), (125, 78), (148, 90), (155, 112)]
    o += shape(fr, C["ink"], C["pale"], op=0.95)
    o += line(smooth([(62, 100), (90, 92), (138, 100)]), C["ink"], 1.4, 0.7)
    return o + heart(100, 40, 1.7, C["ink"], C["main"])


def m_cookie(C):
    o = heart(100, 100, 5.2, C["ink"], C["cream"], op=0.9)
    o += line(smooth(J(heart_pts(100, 100, 4.3), 0.5), closed=True), C["main"], 3.2, 0.9)
    R = random.Random(5)
    for _ in range(14):
        x, y = R.uniform(65, 135), R.uniform(70, 125)
        a = R.uniform(0, math.pi)
        o += line(f"M{x:.1f},{y:.1f} l{5*math.cos(a):.1f},{5*math.sin(a):.1f}", R.choice([C["main"], C["soft"], C["gold"]]), 2.4)
    return o


def m_lollipop(C):
    o = line("M100,120 L100,192", C["ink"], 5) + line("M100,120 L100,192", "#FFFFFF", 3)
    o += heart(100, 75, 3.8, C["ink"], C["main"])
    sp = [(100 + r * math.cos(t), 78 + r * math.sin(t)) for t, r in [(i * 0.5, 2 + i * 1.6) for i in range(20)]]
    o += line(smooth(sp), "#FFFFFF", 3, 0.75)
    return o + bow(100, 135, 0.6, C["ink"], C["soft"], 1.6)


def candy(word, size):
    def f(C):
        o = heart(100, 100, 5, C["ink"], C["pale"], op=0.95, deg=-6)
        return o + text(100, 108, word, C["ink"], size, deg=-6, ls=1)
    return f


def m_mug(C):
    o = shape([(55, 75), (135, 75), (130, 170), (60, 170)], C["ink"], C["pale"], op=0.9)
    o += line(smooth(J([(134, 92), (162, 96), (160, 136), (131, 142)], 0.6)), C["ink"], W)
    for k in range(3):
        sx = 78 + k * 17
        o += line(smooth(J([(sx, 66), (sx - 6, 52), (sx + 4, 38), (sx - 3, 24)], 0.8)), C["ink"], 1.6, 0.8)
    return o + heart(95, 122, 2.2, C["ink"], C["main"])


def m_gift(C):
    return D.present(45, 85, 110, 90, C["ink"], C["soft"], C["main"], 2.2)


def tulip(cx, cy, s, C, col):
    p = [(0, 0), (-14, -8), (-16, -30), (-8, -26), (0, -36), (8, -26), (16, -30), (14, -8)]
    pts = [(cx + x * s, cy + y * s) for x, y in p]
    return shape(pts, C["ink"], col, 2) + line(f"M{cx},{cy-24*s} L{cx},{cy-4*s}", C["ink"], 1.2, 0.6)


def m_tulip(C):
    o = line(smooth(J([(100, 190), (98, 130), (100, 85)], 0.6)), C["green"], 3)
    o += shape([(99, 175), (70, 140), (62, 110), (88, 135)], C["ink"], C["green"], 1.6)
    o += shape([(101, 165), (130, 130), (140, 105), (112, 128)], C["ink"], C["green"], 1.6)
    return o + tulip(100, 90, 2.3, C, C["main"])


def rose_head(cx, cy, r, C, col, w=2):
    o = blob(cx, cy, r, r * 0.9, C["ink"], col, w)
    sp = [(cx + rr * math.cos(t), cy + rr * math.sin(t) * 0.9) for t, rr in [(i * 0.55, r * 0.08 + i * r * 0.04) for i in range(20)]]
    return o + line(smooth(J(sp, 0.5)), C["ink"], w * 0.75)


def m_rose(C):
    o = line(smooth(J([(100, 190), (104, 140), (100, 95)], 0.6)), C["green"], 3)
    o += shape([(102, 150), (130, 128), (148, 132), (126, 152)], C["ink"], C["green"], 1.6)
    o += shape([(100, 165), (72, 148), (56, 152), (78, 170)], C["ink"], C["green"], 1.6)
    return o + rose_head(100, 72, 36, C, C["main"], 2.2)


def m_daisy(C):
    o = line(smooth(J([(100, 190), (96, 140), (100, 100)], 0.6)), C["green"], 3)
    o += shape([(97, 160), (70, 140), (62, 125), (90, 145)], C["ink"], C["green"], 1.6)
    for i in range(12):
        a = i / 12 * 360
        p = rot([(100, 78), (92, 50), (100, 34), (108, 50)], 100, 78, a)
        o += shape(p, C["ink"], "#FFFFFF" if i % 2 else C["pale"], 1.6, op=0.95)
    return o + blob(100, 78, 14, 14, C["ink"], C["gold"], 1.8, 0.85)


def m_bouquet(C):
    o = ""
    for x, y, a, col in [(72, 72, -18, C["main"]), (128, 72, 18, C["soft"]), (100, 55, 0, C["main"])]:
        o += line(f"M{x},{y+10} L100,150", C["green"], 2.4)
        o += tulip(x, y, 1.7, C, col)
    o += shape([(60, 110), (140, 110), (108, 190), (92, 190)], C["ink"], C["pale"], curvy=False, op=0.95)
    o += line("M80,112 L98,188 M120,112 L102,188", C["ink"], 1.2, 0.6)
    return o + bow(100, 150, 0.9, C["ink"], C["main"], 1.8)


def m_lips(C):
    up = [(40, 100), (62, 80), (85, 78), (100, 88), (115, 78), (138, 80), (160, 100), (100, 102)]
    lo = [(40, 100), (100, 104), (160, 100), (140, 122), (100, 134), (60, 122)]
    return shape(up, C["ink"], C["main"], op=0.75) + shape(lo, C["ink"], C["main"], op=0.65) + line("M62,116 C80,124 92,126 104,124", "#FFFFFF", 3, 0.6)


def m_ring(C):
    o = blob(100, 128, 46, 44, C["ink"], None, 7) + line(smooth(J(circle_pts(100, 128, 46, 44), 0.4), closed=True), C["gold"], 4.5)
    o += shape([(86, 86), (114, 86), (108, 78), (92, 78)], C["ink"], C["gold"], 1.6, curvy=False)
    o += heart(100, 60, 2.2, C["ink"], C["soft"]) + line("M88,52 L94,46", "#FFFFFF", 2.5, 0.9)
    return o + spk([(140, 40, 10), (58, 45, 7)], C["gold"])


def m_padlock(C):
    o = line(smooth(J([(70, 95), (70, 55), (100, 32), (130, 55), (130, 95)], 0.6)), C["ink"], 6) + line(smooth([(70, 95), (70, 55), (100, 32), (130, 55), (130, 95)]), C["gold"], 3.5)
    o += heart(100, 120, 4, C["ink"], C["main"])
    return o + f'<circle cx="100" cy="112" r="7" fill="{C["ink"]}"/><path d="M96,114 L104,114 L102,132 L98,132 Z" fill="{C["ink"]}"/>'


def m_key(C):
    o = heart(60, 70, 2.6, C["ink"], C["gold"], op=0.7) + f'<circle cx="60" cy="68" r="9" fill="#FFFFFF" stroke="{C["ink"]}" stroke-width="2"/>'
    o += shape([(80, 92), (165, 160), (158, 168), (74, 100)], C["ink"], C["gold"], 2, curvy=False, op=0.7)
    o += shape([(140, 142), (128, 156), (136, 164), (148, 150)], C["ink"], C["gold"], 1.8, curvy=False, op=0.7)
    o += shape([(124, 128), (114, 140), (120, 146), (130, 134)], C["ink"], C["gold"], 1.8, curvy=False, op=0.7)
    return o + bow(60, 108, 0.6, C["ink"], C["main"], 1.5)


def m_bow(C):
    return bow(100, 80, 2.3, C["ink"], C["soft"], 2.6)


def m_kawaii(C):
    o = heart(100, 100, 5, C["ink"], C["main"])
    o += f'<circle cx="80" cy="95" r="5" fill="{C["ink"]}"/><circle cx="120" cy="95" r="5" fill="{C["ink"]}"/>'
    o += f'<circle cx="82" cy="93" r="1.6" fill="#fff"/><circle cx="122" cy="93" r="1.6" fill="#fff"/>'
    o += line("M92,108 C96,115 104,115 108,108", C["ink"], 2.4)
    return o + f'<ellipse cx="68" cy="110" rx="8" ry="5" fill="{C["soft"]}" opacity="0.8"/><ellipse cx="132" cy="110" rx="8" ry="5" fill="{C["soft"]}" opacity="0.8"/>'


def m_glasses(C):
    o = heart(65, 100, 2.4, C["ink"], C["soft"], 3.2, op=0.7) + heart(135, 100, 2.4, C["ink"], C["soft"], 3.2, op=0.7)
    o += line("M90,90 C96,84 104,84 110,90", C["ink"], 3)
    o += line("M28,86 L14,80", C["ink"], 3) + line("M172,86 L186,80", C["ink"], 3)
    return o + line("M52,88 C55,82 60,80 64,80", "#FFFFFF", 3, 0.8) + line("M122,88 C125,82 130,80 134,80", "#FFFFFF", 3, 0.8)


def m_potion(C):
    body = circle_pts(100, 130, 48, 46)
    o = wash(smooth(body, closed=True), C["pale"], 0.6)
    liquid = [(54, 132), (75, 126), (100, 134), (125, 126), (146, 132), (140, 160), (100, 176), (60, 160)]
    o += wash(smooth(liquid, closed=True), C["main"], 0.6)
    o += line(smooth(J(body, 0.6), closed=True), C["ink"], W)
    o += shape([(88, 86), (112, 86), (112, 60), (88, 60)], C["ink"], C["pale"], curvy=False, op=0.6)
    o += shape([(85, 60), (115, 60), (112, 40), (88, 40)], C["ink"], C["cream"], curvy=False, op=0.9)
    o += heart(100, 145, 1.6, C["ink"], "#FFFFFF", 1.6, op=0.9)
    for x, y, s in [(85, 115, 0.5), (112, 108, 0.7), (100, 25, 0.8), (120, 15, 0.5)]:
        o += heart(x, y, s, C["ink"], C["soft"], 1.2)
    return o + line("M64,112 C68,100 76,92 86,90", "#FFFFFF", 4, 0.7)


def m_polaroid(C):
    o = shape(rot([(40, 30), (160, 30), (160, 175), (40, 175)], 100, 100, -4), C["ink"], "#FFFFFF", curvy=False, op=0.95)
    o += shape(rot([(52, 42), (148, 42), (148, 138), (52, 138)], 100, 100, -4), C["ink"], C["pale"], 1.6, curvy=False, op=0.9)
    o += heart(100, 92, 2.4, C["ink"], C["main"])
    o += f'<rect x="80" y="18" width="42" height="18" fill="{C["soft"]}" opacity="0.7" transform="rotate(-8 100 27)"/>'
    return o + text(100, 162, "xoxo", C["ink"], 16, "Dancing Script", 700, -4)


def m_bubble(C):
    p = heart_pts(100, 92, 5)
    o = wash(smooth(p, closed=True), C["pale"], 0.9)
    o += line(smooth(J(p, 1), closed=True), C["ink"], W)
    o += shape([(80, 155), (62, 185), (95, 165)], C["ink"], C["pale"], curvy=False, op=0.9)
    return o + text(100, 100, "love", C["text"], 40, "Dancing Script", 700, -4)


def m_banner(C):
    o = shape([(10, 85), (40, 85), (40, 125), (10, 125), (24, 105)], C["ink"], C["soft"], curvy=False)
    o += shape([(190, 85), (160, 85), (160, 125), (190, 125), (176, 105)], C["ink"], C["soft"], curvy=False)
    o += shape([(30, 72), (170, 72), (170, 116), (30, 116)], C["ink"], C["main"], curvy=False, op=0.7)
    return o + heart(100, 94, 1.3, C["ink"], "#FFFFFF", 1.6, op=0.9)


def wing(cx, cy, flip, C):
    p = [(0, 0), (30, -18), (56, -26), (60, -12), (52, -4), (56, 6), (44, 12), (46, 22), (28, 20), (10, 12)]
    pts = [(cx + flip * x, cy + y) for x, y in p]
    o = shape(pts, C["ink"], "#FFFFFF", 2, op=0.95)
    for a, b in [((14, 2), (44, -14)), ((14, 8), (40, 6)), ((12, 12), (30, 16))]:
        o += line(f"M{cx+flip*a[0]},{cy+a[1]} L{cx+flip*b[0]},{cy+b[1]}", C["ink"], 1.2, 0.6)
    return o


def m_winged(C):
    return wing(122, 92, 1, C) + wing(78, 92, -1, C) + heart(100, 100, 3.2, C["ink"], C["main"])


def m_two_hearts(C):
    return heart(80, 95, 3.4, C["ink"], C["soft"], deg=-12) + heart(122, 110, 3.4, C["ink"], C["main"], deg=12, op=0.55)


def macaron(cx, cy, C, col, deg):
    o = ""
    for dy in (-12, 12):
        p = rot(circle_pts(cx, cy + dy, 36, 11), cx, cy, deg)
        o += shape(p, C["ink"], col, 2, op=0.75)
    p = rot(circle_pts(cx, cy, 33, 5), cx, cy, deg)
    return o + shape(p, C["ink"], "#FFFFFF", 1.6, op=0.95)


def m_macarons(C):
    return macaron(80, 125, C, C["soft"], -8) + macaron(118, 75, C, C["main"], 10)


def m_perfume(C):
    o = shape([(58, 85), (142, 85), (148, 175), (52, 175)], C["ink"], C["pale"], op=0.75)
    o += shape([(85, 85), (115, 85), (115, 68), (85, 68)], C["ink"], C["gold"], curvy=False, op=0.7)
    o += shape([(80, 68), (120, 68), (118, 40), (82, 40)], C["ink"], C["soft"], op=0.8)
    o += line(smooth([(120, 55), (140, 52), (150, 40)]), C["ink"], 1.6) + blob(158, 34, 10, 12, C["ink"], C["main"], 1.8)
    return o + heart(100, 128, 2.6, C["ink"], C["main"]) + line("M68,100 L68,150", "#FFFFFF", 4, 0.7)


def m_chocbox(C):
    o = heart(100, 104, 5.4, C["ink"], C["main"], op=0.75)
    o += line(smooth(J(heart_pts(100, 104, 4.4), 0.6), closed=True), C["ink"], 1.6, 0.8)
    for x, y in [(78, 82), (122, 82), (100, 105), (78, 116) , (122, 116), (100, 140)]:
        o += blob(x, y, 11, 10, C["ink"], C["brown"], 1.4, 0.85)
        o += line(f"M{x-5},{y-1} C{x-2},{y-5} {x+2},{y+3} {x+5},{y-1}", C["cream"], 1.4)
    return o


def coupe(x, y, deg, C):
    p = [(x - 26, y), (x + 26, y), (x + 20, y + 16), (x, y + 22), (x - 20, y + 16)]
    o = shape(rot(p, x, y + 30, deg), C["ink"], C["gold"], 2, op=0.45)
    st = rot([(x, y + 22), (x, y + 62)], x, y + 30, deg)
    o += line(f"M{st[0][0]:.1f},{st[0][1]:.1f} L{st[1][0]:.1f},{st[1][1]:.1f}", C["ink"], 2)
    bs = rot([(x - 16, y + 64), (x + 16, y + 64)], x, y + 30, deg)
    return o + line(smooth([bs[0], ((bs[0][0] + bs[1][0]) / 2, (bs[0][1] + bs[1][1]) / 2 - 3), bs[1]]), C["ink"], 2.2)


def m_cheers(C):
    return coupe(72, 90, -14, C) + coupe(128, 90, 14, C) + heart(100, 45, 1.6, C["ink"], C["main"]) + spk([(70, 50, 8), (132, 48, 7)], C["gold"])


def m_confetti(C):
    R = random.Random(11)
    o = ""
    for _ in range(11):
        x, y = R.uniform(30, 170), R.uniform(30, 170)
        o += heart(x, y, R.uniform(0.8, 1.9), C["ink"], R.choice([C["main"], C["soft"], C["pale"]]), 1.6, deg=R.uniform(-30, 30))
    return o + spk([(R.uniform(30, 170), R.uniform(30, 170), 7) for _ in range(4)], C["gold"])


def m_note(C):
    o = shape(rot([(40, 50), (160, 50), (160, 160), (40, 160)], 100, 100, 5), C["ink"], C["cream"], curvy=False, op=0.8)
    o += line(poly(rot([(40, 105), (160, 105)], 100, 100, 5))[:-2], C["ink"], 1.2, 0.6)
    o += text(100, 92, "you &amp; me", C["text"], 26, "Dancing Script", 700, 5)
    return o + heart(100, 132, 1.6, C["ink"], C["main"])


def m_donut(C):
    o = heart(100, 100, 5.2, C["ink"], C["cream"], op=0.9)
    icing = [(x + random.Random(i).uniform(-2, 2), y) for i, (x, y) in enumerate(heart_pts(100, 98, 4.4, 40))]
    o += wash(smooth(icing, closed=True), C["soft"], 0.85) + line(smooth(icing, closed=True), C["ink"], 1.4, 0.7)
    o += heart(100, 98, 1.2, C["ink"], "#FFFFFF", 1.8, op=1)
    R = random.Random(8)
    for _ in range(16):
        x, y = R.uniform(68, 132), R.uniform(70, 125)
        if abs(x - 100) < 12 and abs(y - 98) < 12:
            continue
        a = R.uniform(0, math.pi)
        o += line(f"M{x:.1f},{y:.1f} l{5*math.cos(a):.1f},{5*math.sin(a):.1f}", R.choice([C["main"], "#FFFFFF", C["gold"]]), 2.4)
    return o


def m_heart_flower(C):
    o = line(smooth(J([(100, 190), (98, 140), (100, 110)], 0.6)), C["green"], 3)
    o += shape([(99, 165), (128, 140), (140, 132), (112, 152)], C["ink"], C["green"], 1.6)
    for i in range(5):
        a = i * 72
        rr = math.radians(a - 90)
        o += heart(100 + 26 * math.cos(rr), 78 + 26 * math.sin(rr), 1.7, C["ink"], C["soft"] if i % 2 else C["main"], 1.8, deg=a)
    return o + blob(100, 78, 11, 11, C["ink"], C["gold"], 1.6, 0.85)


def m_stamp(C):
    pts = []
    for side in range(4):
        for k in range(10):
            t = k / 10
            x, y = [(40 + 120 * t, 35), (160, 35 + 130 * t), (160 - 120 * t, 165), (40, 165 - 130 * t)][side]
            pts.append((x, y))
    d = "M" + " ".join(f"{'A4,4 0 0 1 ' if i else ''}{x:.1f},{y:.1f}" for i, (x, y) in enumerate(pts)) + " Z"
    o = f'<path d="{d}" fill="#FFFFFF" stroke="{C["ink"]}" stroke-width="2"/>'
    o += shape([(52, 47), (148, 47), (148, 153), (52, 153)], C["ink"], C["pale"], 1.6, curvy=False, op=0.9)
    o += heart(100, 92, 2.5, C["ink"], C["main"])
    return o + text(100, 142, "LOVE", C["ink"], 14, ls=3)


ILLUS = [
    ("heart", m_heart), ("heart_sketch", m_heart_sketch), ("heart_sparkles", m_heart_sparkle), ("heart_bow", m_heart_bow),
    ("heart_balloon", m_balloon), ("balloon_bunch", m_balloons), ("heart_arrow", m_heart_arrow), ("cupid_arrow", m_cupid_arrow),
    ("envelope", m_envelope), ("love_letter", m_letter), ("heart_garland", m_garland), ("heart_wreath", m_wreath),
    ("cherries", m_cherries), ("strawberry", m_strawberry), ("cupcake", m_cupcake), ("heart_cookie", m_cookie),
    ("lollipop", m_lollipop), ("candy_xo", candy("XO", 34)), ("candy_love", candy("LOVE", 24)), ("candy_be_mine", candy("BE MINE", 16)),
    ("candy_hugs", candy("HUGS", 24)), ("candy_cutie", candy("CUTIE", 21)), ("mug", m_mug), ("gift", m_gift),
    ("tulip", m_tulip), ("rose", m_rose), ("daisy", m_daisy), ("bouquet", m_bouquet), ("lips", m_lips), ("ring", m_ring),
    ("padlock", m_padlock), ("key", m_key), ("bow", m_bow), ("happy_heart", m_kawaii), ("heart_glasses", m_glasses),
    ("love_potion", m_potion), ("polaroid", m_polaroid), ("love_bubble", m_bubble), ("ribbon_banner", m_banner),
    ("winged_heart", m_winged), ("two_hearts", m_two_hearts), ("macarons", m_macarons), ("perfume", m_perfume),
    ("chocolate_box", m_chocbox), ("cheers", m_cheers), ("heart_confetti", m_confetti), ("love_note", m_note),
    ("heart_donut", m_donut), ("heart_flower", m_heart_flower), ("love_stamp", m_stamp),
]

WORDS = [
    ("be_mine", "Be Mine", "Dancing Script"), ("xoxo", "xoxo", "Ms Madi"), ("love_you", "Love You", "Dancing Script"),
    ("happy_valentines_day", "Happy Valentine's Day", "Ms Madi"), ("galentines", "Galentine's", "Dancing Script"),
    ("hugs_and_kisses", "Hugs &amp; Kisses", "Ms Madi"), ("sweetheart", "Sweetheart", "Dancing Script"), ("cutie", "Cutie", "Ms Madi"),
    ("love_bug", "Love Bug", "Dancing Script"), ("be_my_valentine", "Be My Valentine", "Ms Madi"), ("forever_and_always", "Forever &amp; Always", "Dancing Script"),
    ("you_and_me", "You &amp; Me", "Ms Madi"), ("lovestruck", "Lovestruck", "Dancing Script"), ("hey_cupid", "Hey Cupid", "Ms Madi"),
    ("love_is_sweet", "Love is Sweet", "Dancing Script"), ("soulmate", "Soulmate", "Ms Madi"), ("smitten", "Smitten", "Dancing Script"),
    ("head_over_heels", "Head Over Heels", "Ms Madi"), ("sending_love", "Sending Love", "Dancing Script"), ("valentine_vibes", "Valentine Vibes", "Ms Madi"),
    ("love_always", "Love Always", "Dancing Script"), ("sweet_on_you", "Sweet on You", "Ms Madi"), ("my_valentine", "My Valentine", "Dancing Script"),
    ("all_my_love", "All My Love", "Ms Madi"), ("love", "love", "Dancing Script"),
]


def word(txt, font, C, idx):
    size = 64 if font == "Dancing Script" else 78
    if len(txt) > 16:
        size = int(size * 0.8)
    o = text(300, 128, txt, C["text"], size, font, 700 if font == "Dancing Script" else 400)
    deco = idx % 4
    if deco == 0:
        o += heart(300, 175, 1.3, C["ink"], C["main"], 1.6)
    elif deco == 1:
        o += spk([(70, 70, 12), (530, 80, 10), (540, 150, 6)], C["gold"])
    elif deco == 2:
        o += squiggle(200, 168, 400, 168, C["soft"], amp=4, waves=4, w=2.2)
    else:
        o += heart(80, 95, 1.0, C["ink"], C["soft"], 1.4, deg=-15) + heart(520, 90, 1.2, C["ink"], C["main"], 1.4, deg=15)
    return o


FONTS = ('<link href="https://fonts.googleapis.com/css2?family=Ms+Madi&family=Dancing+Script:wght@700'
         '&family=Montserrat:wght@700&display=block" rel="stylesheet">')


def build():
    d = os.path.join(HERE, "work", "items")
    os.makedirs(d, exist_ok=True)
    meta = []
    for way, C in WAYS.items():
        for n, fn in ILLUS:
            D.R.seed(hash(n) % 1000)
            body, w, h = fn(C), 200, 200
            iid = f"{way}__{n}"
            meta.append(dict(id=iid, way=way, name=n, kind="illus", w=w, h=h))
            open(os.path.join(d, iid + ".html"), "w").write(page(body, w, h))
        for i, (n, t, font) in enumerate(WORDS):
            D.R.seed(i)
            body, w, h = word(t, font, C, i), 600, 220
            iid = f"{way}__word_{n}"
            meta.append(dict(id=iid, way=way, name="word_" + n, kind="word", w=w, h=h))
            open(os.path.join(d, iid + ".html"), "w").write(page(body, w, h))
    json.dump(meta, open(os.path.join(HERE, "work", "items.json"), "w"))
    print(len(meta), "items")


def page(body, w, h):
    return (f'<!DOCTYPE html><html><head><meta charset="utf-8">{FONTS}<style>html,body{{margin:0;background:transparent}}'
            f'svg{{display:block;overflow:visible}}</style></head><body><svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
            f'viewBox="0 0 {w} {h}">{D.DEFS}{body}</svg></body></html>')


if __name__ == "__main__":
    build()
