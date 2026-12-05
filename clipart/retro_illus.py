"""Retro groovy Valentine illustrations (200x200 canvas)."""
import math

from retro_core import (P, INK, W, R, shape, dshape, line, hl, dot, circle, heart, heart_shine, sparkle, face, limb, glove,
                        shoe, text, heart_pts, circ, rot, rrect, smooth, pat, clip, D, F, S)


# ----------------------------------------------------------------- heart characters
def _hc(cx, cy, s, c, kind="smile", deg=0):
    return heart(cx, cy, s, c, deg=deg) + heart_shine(cx, cy, s, deg) + face(cx, cy + 4 * s, s / 2.9, kind)


def walking_heart():
    o = limb([(78, 128), (72, 150), (66, 172)]) + limb([(122, 128), (128, 150), (138, 170)])
    o += shoe(64, 176, P["butter"], -1) + shoe(140, 174, P["butter"], 1)
    o += limb([(52, 90), (36, 104), (30, 84)]) + limb([(148, 90), (164, 78), (172, 60)])
    o += glove(28, 80, 9, -20) + glove(174, 56, 9, 20)
    return o + _hc(100, 72, 3.6, P["red"], "open")


def waving_heart():
    o = limb([(70, 132), (68, 172)]) + limb([(130, 132), (132, 172)])
    o += shoe(64, 176, P["hot"], -1) + shoe(136, 176, P["hot"], 1)
    o += limb([(50, 96), (34, 118), (40, 132)]) + limb([(150, 92), (172, 80), (176, 52)])
    o += glove(42, 134, 9, 160) + glove(176, 46, 9, 0)
    return o + _hc(100, 76, 3.6, P["pink"], "smile")


def heart_eyes():
    return _hc(100, 80, 4.6, P["hot"], "heart_eyes") + sparkle(28, 40, 12) + sparkle(176, 150, 9, P["pink"])


def winking_heart():
    return _hc(100, 80, 4.6, P["red"], "wink") + sparkle(170, 36, 12)


def kissy_heart():
    o = _hc(96, 84, 4.4, P["pink"], "kiss")
    return o + heart(168, 52, 0.9, P["red"], 3, 15) + heart(182, 82, 0.6, P["hot"], 2.6, 20)


def heart_flower():
    o = limb([(70, 132), (66, 174)]) + limb([(130, 132), (134, 174)]) + shoe(62, 178, P["red"], -1) + shoe(138, 178, P["red"], 1)
    o += line([(150, 100), (166, 70), (164, 30)], 3.4, INK)
    o += _daisy(164, 30, 0.55, P["butter"], P["white"])
    o += limb([(50, 98), (40, 120), (56, 126)]) + limb([(148, 98), (164, 96)]) + glove(166, 92, 9, 10) + glove(58, 126, 9, 150)
    return o + _hc(100, 80, 3.6, P["hot"], "happy")


def heart_balloon_buddy():
    o = line([(150, 98), (158, 60), (150, 40)], 2.4)
    o += heart(150, 22, 1.7, P["red"], 3.4) + heart_shine(150, 22, 1.7)
    o += limb([(70, 132), (68, 174)]) + limb([(130, 132), (132, 174)]) + shoe(64, 178, P["lilac"], -1) + shoe(136, 178, P["lilac"], 1)
    o += limb([(148, 98), (154, 104)]) + glove(156, 100, 9, 0) + limb([(52, 98), (40, 118), (44, 130)]) + glove(44, 134, 9, 170)
    return o + _hc(100, 82, 3.6, P["pink"], "open")


def cherry_buddies():
    o = line([(70, 110), (88, 60), (110, 30)], 4) + line([(132, 116), (122, 64), (110, 30)], 4)
    o += shape([(110, 30), (128, 16), (150, 20), (140, 34), (122, 36)], P["green"], 3.6)
    o += circle(66, 136, 34, P["red"]) + circle(136, 140, 34, P["cherry"])
    o += hl([(44, 126), (48, 114), (58, 108)]) + hl([(114, 130), (118, 118), (128, 112)])
    return o + face(66, 140, 0.95, "smile") + face(136, 144, 0.95, "happy")


def love_letter():
    o = limb([(70, 150), (66, 180)]) + limb([(130, 150), (134, 180)]) + shoe(62, 184, P["red"], -1) + shoe(138, 184, P["red"], 1)
    o += limb([(30, 110), (18, 132)]) + glove(18, 138, 9, 170) + limb([(170, 110), (184, 92)]) + glove(186, 86, 9, 10)
    o += shape([(28, 60), (172, 60), (172, 152), (28, 152)], P["cream"], curvy=False)
    o += line([(28, 60), (100, 112), (172, 60)], W, curvy=False)
    o += heart(100, 104, 1.3, P["red"], 3.2)
    return o + face(100, 134, 0.9, "smile", cheeks=True)


def potion_cup():
    """retro mug with a face and steam hearts"""
    o = shape([(48, 80), (152, 80), (146, 166), (54, 166)], P["pink"], curvy=False)
    o += S("M150,98 C182,98 182,146 146,144", W)
    o += shape([(48, 80), (152, 80), (152, 90), (48, 90)], P["white"], 3.4, curvy=False)
    o += hl([(62, 104), (62, 140)], 3.4)
    o += heart(80, 46, 1.0, P["red"], 3.2, -15) + heart(118, 30, 1.3, P["hot"], 3.2, 10)
    return o + face(100, 124, 1.0, "happy")


def groovy_daisy():
    return line([(100, 120), (96, 160), (100, 196)], 4.4) + _leaf(98, 168, 68, 150) + _daisy(100, 80, 1.0, P["butter"], P["white"], "smile")


def _daisy(cx, cy, s, center, petal, kind=None, n=8):
    o = ""
    for i in range(n):
        a = i * 2 * math.pi / n
        px, py = cx + 38 * s * math.cos(a), cy + 38 * s * math.sin(a)
        pts = rot([(px - 20 * s, py), (px, py - 15 * s), (px + 22 * s, py), (px, py + 15 * s)], px, py, math.degrees(a))
        o += shape(pts, petal, 3.6 * max(s, 0.6))
    o += circle(cx, cy, 26 * s, center, 3.8 * max(s, 0.6))
    if kind:
        o += face(cx, cy, s * 0.95, kind)
    return o


def _leaf(x1, y1, x2, y2, c=None):
    mx, my = (x1 + x2) / 2, (y1 + y2) / 2
    dx, dy = x2 - x1, y2 - y1
    L = math.hypot(dx, dy)
    nx, ny = -dy / L * 12, dx / L * 12
    return shape([(x1, y1), (mx + nx, my + ny), (x2, y2), (mx - nx * 0.5, my - ny * 0.5)], c or P["green"], 3.6)


def disco_heart():
    o = heart(100, 82, 4.4, "#E9E4EE")
    d = smooth(heart_pts(100, 82, 4.4, 40), closed=True)
    cl = clip(d)
    tiles = ""
    cols = [P["pink"], P["bubble"], P["lilac"], P["white"], P["hot"], "#D9D3E0"]
    for x in range(20, 190, 13):
        for y in range(40, 200, 13):
            tiles += f'<rect x="{x}" y="{y}" width="12" height="12" fill="{cols[R.randrange(6)]}"/>'
    o += f'<g clip-path="{cl}" filter="url(#grain)">{tiles}</g>' + S(d, W)
    return o + sparkle(34, 34, 14, P["white"]) + sparkle(170, 150, 10, P["white"]) + sparkle(178, 40, 8, P["butter"])


def checker_heart():
    d = smooth(heart_pts(100, 82, 4.4, 40), closed=True)
    return dshape(d, pat("checker", P["white"], P["hot"], 22, 0)) + heart_shine(100, 82, 4.4)


def wavy_heart():
    d = smooth(heart_pts(100, 82, 4.4, 40), closed=True)
    cl = clip(d)
    o = F(d, P["butter"])
    cols = [P["orange"], P["hot"], P["red"], P["pink"]]
    for k in range(9):
        y = 40 + k * 18
        pts = [(10 + i * 10, y + 7 * math.sin(i / 3)) for i in range(20)]
        o += f'<g clip-path="{cl}">' + S(smooth(pts), 9, cols[k % 4]) + '</g>'
    return o + S(d, W) + heart_shine(100, 82, 4.4)


def melting_heart():
    p = heart_pts(100, 70, 4.0, 40)
    d = smooth(p, closed=True)
    o = ""
    for x, l in [(70, 70), (92, 92), (118, 64), (138, 48)]:
        o += shape([(x - 8, 100), (x + 8, 100), (x + 7, 100 + l), (x, 106 + l), (x - 7, 100 + l)], P["red"], 4)
    o += dshape(d, P["red"]) + heart_shine(100, 70, 4.0)
    return o + face(100, 86, 1.1, "flat")


def lightning_heart():
    o = heart(100, 82, 4.4, P["hot"]) + heart_shine(100, 82, 4.4)
    return o + shape([(104, 52), (84, 100), (100, 100), (92, 140), (122, 86), (104, 86), (114, 52)], P["butter"], 3.6, curvy=False)


def arrow_heart():
    o = line([(20, 150), (180, 40)], 5.4)
    o += shape([(180, 40), (160, 42), (172, 56)], P["butter"], 3.4, curvy=False)
    o += shape([(20, 150), (14, 132), (34, 140)], P["white"], 3) + shape([(30, 143), (24, 125), (44, 133)], P["white"], 3)
    o += heart(100, 82, 4.0, P["red"]) + heart_shine(100, 82, 4.0)
    return o + line([(120, 82), (150, 61)], 5.4)


def smiley():
    return circle(100, 100, 74, P["butter"]) + face(100, 98, 2.4, "smile", cheeks=True) + hl([(48, 80), (56, 60), (72, 46)], 4)


def lips():
    up = [(26, 102), (54, 74), (82, 70), (100, 84), (118, 70), (146, 74), (174, 102), (100, 108)]
    lo = [(26, 102), (100, 108), (174, 102), (148, 136), (100, 148), (52, 136)]
    return shape(lo, P["red"]) + shape(up, P["red"]) + hl([(60, 126), (84, 134), (100, 136)], 4) + hl([(60, 86), (76, 80)], 3)


def heart_glasses():
    o = line([(40, 80), (24, 70), (10, 74)], 4) + line([(160, 80), (176, 70), (190, 74)], 4)
    o += heart(64, 98, 2.4, P["hot"]) + heart(136, 98, 2.4, P["hot"])
    o += line([(86, 92), (100, 86), (114, 92)], 4)
    return o + hl([(50, 92), (48, 104)], 3.2) + hl([(122, 92), (120, 104)], 3.2)


def roller_skate():
    o = shape([(50, 30), (110, 30), (114, 96), (164, 110), (172, 140), (44, 140), (46, 96)], P["pink"])
    o += shape([(40, 136), (176, 136), (176, 150), (40, 150)], P["white"], 4, curvy=False)
    for x in (62, 150):
        o += circle(x, 166, 16, P["butter"]) + dot(x, 166, 5, INK)
    for y in (52, 70, 88):
        o += line([(82, y), (112, y + 2)], 3)
    o += heart(80, 116, 1.0, P["red"], 3)
    return o + shape([(160, 132), (178, 128), (182, 142), (166, 146)], P["red"], 3)


def cassette():
    o = shape(rrect(18, 50, 164, 104, 10, 4), P["hot"], curvy=False)
    o += shape(rrect(34, 64, 132, 46, 6, 3), P["cream"], 3.4, curvy=False)
    o += text(100, 94, "LOVE MIX", 20, P["red"], "Lilita One", 2.2, shadow=False)
    o += shape(rrect(58, 120, 84, 28, 8, 3), P["white"], 3.4, curvy=False)
    for x in (78, 122):
        o += circle(x, 134, 8, P["white"], 3)
    return o + hl([(28, 140), (28, 70)], 3)


def matchbox():
    o = shape([(40, 40), (160, 40), (160, 170), (40, 170)], P["red"], curvy=False)
    o += shape([(52, 52), (148, 52), (148, 158), (52, 158)], P["cream"], 3.6, curvy=False)
    o += text(100, 98, "HOT", 30, P["hot"], "Shrikhand", 2.4) + text(100, 130, "STUFF", 22, P["red"], "Shrikhand", 2.2)
    return o + heart(100, 146, 0.6, P["red"], 2.4) + sparkle(30, 30, 11)


def lollipop():
    o = line([(100, 110), (100, 192)], 6) + line([(100, 110), (100, 192)], 3, P["white"])
    o += heart(100, 60, 3.4, P["pink"])
    d = smooth([(100 + 6 * t * math.cos(t * 1.7), 72 + 6 * t * math.sin(t * 1.7)) for t in [i * 0.3 for i in range(1, 22)]])
    o += S(d, 5, P["white"]) + S(d, 2.2, P["hot"])
    o += shape([(80, 118), (100, 108), (120, 118), (124, 132), (100, 124), (76, 132)], P["lilac"], 3.4)
    return o


def love_potion():
    o = shape([(84, 22), (116, 22), (116, 40), (84, 40)], P["brown"], 3.6, curvy=False)
    body = [(88, 40), (112, 40), (112, 70)] + [(100 + 56 * math.cos(a), 120 + 54 * math.sin(a)) for a in [math.radians(x) for x in range(-60, 241, 20)]] + [(88, 70)]
    o += shape(body, P["lilac"])
    o += heart(100, 118, 2.0, P["hot"], 3.6) + hl([(62, 106), (60, 132), (70, 152)], 4)
    return o + sparkle(150, 54, 10) + sparkle(40, 66, 7, P["pink"])


def retro_phone():
    o = shape([(40, 96), (160, 96), (172, 166), (28, 166)], P["red"])
    o += S("M30,90 C30,40 170,40 170,90", 16) + S("M30,90 C30,40 170,40 170,90", 9, P["hot"])
    o += shape([(18, 82), (52, 82), (52, 100), (18, 100)], P["hot"], 4) + shape([(148, 82), (182, 82), (182, 100), (148, 100)], P["hot"], 4)
    o += circle(100, 132, 26, P["cream"], 4)
    for k in range(8):
        a = k * math.pi / 4.6 - 0.8
        o += dot(100 + 17 * math.cos(a), 132 + 17 * math.sin(a), 3.4, INK)
    return o + heart(100, 132, 0.6, P["red"], 2.4)


def cupid_wings():
    o = ""
    for fl in (-1, 1):
        pts = [(100 + fl * 30, 90), (100 + fl * 64, 40), (100 + fl * 92, 44), (100 + fl * 86, 70), (100 + fl * 98, 86),
               (100 + fl * 80, 104), (100 + fl * 90, 120), (100 + fl * 62, 126)]
        o += shape(pts, P["white"])
        o += line([(100 + fl * 56, 74), (100 + fl * 80, 70)], 3) + line([(100 + fl * 56, 96), (100 + fl * 78, 100)], 3)
    return o + heart(100, 84, 2.8, P["red"]) + heart_shine(100, 84, 2.8)


def rainbow():
    o = ""
    for k, c in enumerate([P["red"], P["orange"], P["butter"], P["pink"]]):
        r = 80 - k * 16
        o += S(f"M{100-r},150 A{r},{r} 0 0 1 {100+r},150", 15, INK) + S(f"M{100-r},150 A{r},{r} 0 0 1 {100+r},150", 10, c)
    o += circle(26, 152, 16, P["white"]) + circle(44, 156, 12, P["white"]) + circle(174, 152, 16, P["white"]) + circle(156, 156, 12, P["white"])
    return o + heart(100, 120, 1.3, P["hot"], 3.4)



def retro_flower(c=P["hot"], center=P["orange"], kind=None):
    def f():
        o = ""
        for i in range(5):
            a = i * 2 * math.pi / 5 - math.pi / 2
            px, py = 100 + 42 * math.cos(a), 96 + 42 * math.sin(a)
            o += circle(px, py, 34, c)
        o += circle(100, 96, 30, center)
        if kind:
            o += face(100, 96, 1.1, kind)
        else:
            o += heart(100, 96, 1.1, P["red"], 3)
        return o + line([(100, 150), (102, 196)], 5) + _leaf(101, 176, 136, 156)
    return f


def mushroom():
    o = shape([(70, 110), (130, 110), (138, 176), (62, 176)], P["cream"])
    o += shape([(20, 112)] + [(100 + 84 * math.cos(a), 112 + 78 * math.sin(a)) for a in [math.radians(x) for x in range(180, 361, 15)]] + [(180, 112)], P["red"])
    for x, y, s in [(64, 70, 1.0), (112, 52, 1.2), (148, 88, 0.8), (98, 92, 0.7)]:
        o += heart(x, y, s, P["white"], 3)
    return o + face(100, 140, 1.0, "smile")


def strawberry():
    pts = [(100, 186), (60, 150), (36, 100), (46, 66), (100, 54), (154, 66), (164, 100), (140, 150)]
    o = shape(pts, P["red"])
    for x, y in [(70, 92), (130, 92), (60, 122), (140, 122), (84, 150), (116, 150), (100, 168)]:
        o += f'<ellipse cx="{x}" cy="{y}" rx="2.6" ry="4" fill="{P["butter"]}"/>'
    for a in (-60, -25, 15, 50):
        o += shape(rot([(92, 60), (100, 26), (108, 60)], 100, 60, a), P["green"], 3.6)
    return o + face(100, 112, 1.0, "happy") + hl([(52, 96), (56, 78)], 3.6)


def ice_cream():
    o = shape([(64, 100), (136, 100), (100, 192)], P["tan"], curvy=False)
    for k in range(4):
        o += line([(70 + k * 18, 104), (96 + k * 10, 160)], 2.6, P["brown"], curvy=False)
    o += shape([(48, 104), (60, 88), (78, 98), (100, 86), (122, 98), (140, 88), (152, 104), (140, 112), (60, 112)], P["pink"])
    o += heart(100, 52, 3.0, P["hot"]) + heart_shine(100, 52, 3.0)
    return o + circle(100, 16, 9, P["cherry"], 3.6) + face(100, 66, 0.8, "happy", cheeks=False)


def milkshake():
    o = line([(110, 60), (124, 8)], 7) + line([(110, 60), (124, 8)], 3.6, P["white"])
    o += shape([(56, 70), (144, 70), (132, 170), (68, 170)], P["pink"], curvy=False)
    o += shape([(50, 56), (60, 42), (80, 48), (100, 36), (120, 48), (140, 42), (150, 56), (150, 70), (50, 70)], P["white"])
    o += heart(100, 112, 1.6, P["red"], 3.4) + shape([(62, 170), (138, 170), (130, 186), (70, 186)], P["hot"], 4, curvy=False)
    return o + circle(88, 30, 9, P["cherry"], 3.6) + hl([(72, 84), (78, 154)], 3.4)


def coffee_cup():
    o = shape([(56, 52), (144, 52), (132, 186), (68, 186)], P["white"], curvy=False)
    o += shape([(50, 34), (150, 34), (150, 54), (50, 54)], P["hot"], 4, curvy=False)
    o += shape([(62, 92), (140, 92), (136, 140), (66, 140)], P["red"], 4, curvy=False)
    return o + text(101, 126, "XOXO", 26, P["white"], "Lilita One", 2.2, shadow=False) + hl([(70, 150), (74, 176)], 3)


def candy_heart(word, c, size=24):
    def f():
        o = heart(100, 82, 4.4, c) + heart_shine(100, 82, 4.4)
        return o + text(100, 112, word, size, P["red"], "Bungee", 0, deg=-6, shadow=False)
    return f


def love_bug():
    o = line([(84, 54), (70, 22)], 3.4) + line([(116, 54), (130, 22)], 3.4) + heart(70, 20, 0.6, P["hot"], 2.6) + heart(130, 20, 0.6, P["hot"], 2.6)
    o += circle(100, 120, 66, P["red"]) + line([(100, 56), (100, 186)], 4)
    for x, y in [(70, 100), (130, 100), (66, 146), (134, 146)]:
        o += heart(x, y, 0.9, INK, 0)
    o += circle(100, 62, 30, INK, 3) + face(100, 64, 0.85, "smile")
    return o


def heart_lock():
    o = S("M70,92 L70,62 C70,22 130,22 130,62 L130,92", 12) + S("M70,92 L70,62 C70,22 130,22 130,62 L130,92", 6, P["butter"])
    o += heart(100, 112, 3.6, P["hot"]) + heart_shine(100, 112, 3.6)
    return o + circle(100, 124, 8, INK, 2) + shape([(97, 126), (103, 126), (106, 146), (94, 146)], INK, 2, curvy=False)


def key():
    o = heart(56, 100, 2.4, P["butter"]) + heart(56, 100, 1.0, P["white"], 3)
    o += shape([(80, 92), (180, 92), (180, 108), (80, 108)], P["butter"], 4, curvy=False)
    return o + shape([(150, 108), (162, 108), (162, 128), (150, 128)], P["butter"], 3.6, curvy=False) + shape([(168, 108), (180, 108), (180, 122), (168, 122)], P["butter"], 3.6, curvy=False)


def vinyl():
    o = circle(100, 100, 80, INK, 3)
    for r in (64, 50, 38):
        o += f'<circle cx="100" cy="100" r="{r}" fill="none" stroke="#5A3B42" stroke-width="2"/>'
    o += circle(100, 100, 28, P["hot"], 3.4) + text(100, 102, "LOVER", 12, P["white"], "Lilita One", 0, shadow=False)
    return o + dot(100, 112, 3, INK) + hl([(46, 70), (60, 50), (80, 38)], 4, 0.5)


def polaroid():
    o = shape(rot([(40, 24), (164, 24), (164, 182), (40, 182)], 102, 100, -6), P["white"], curvy=False)
    o += shape(rot([(52, 36), (152, 36), (152, 140), (52, 140)], 102, 100, -6), P["pink"], 3.6, curvy=False)
    o += heart(100, 82, 2.2, P["red"], 3.6, -6) + text(100, 168, "you &amp; me", 16, INK, "Pacifico", 0, deg=-6, shadow=False)
    return o + shape(rot([(80, 10), (126, 10), (126, 30), (80, 30)], 102, 20, 8), P["butter"], 3, curvy=False)


def retro_tv():
    o = line([(76, 40), (56, 8)], 4) + line([(124, 40), (146, 8)], 4)
    o += shape(rrect(20, 40, 160, 124, 22, 4), P["orange"], curvy=False)
    o += shape(rrect(34, 54, 104, 96, 16, 4), P["sky"], 4, curvy=False)
    o += heart(86, 102, 2.2, P["hot"], 3.6) + heart_shine(86, 102, 2.2)
    o += circle(160, 76, 8, P["butter"], 3) + circle(160, 104, 8, P["butter"], 3)
    return o + line([(48, 164), (40, 184)], 5) + line([(152, 164), (160, 184)], 5)


def cowgirl_boot():
    o = shape([(70, 20), (128, 20), (126, 120), (176, 140), (182, 172), (60, 174), (64, 110)], P["hot"])
    o += shape([(64, 20), (134, 20), (134, 36), (64, 36)], P["pink"], 4, curvy=False)
    o += heart(98, 84, 1.6, P["red"], 3.4) + sparkle(96, 130, 7, P["white"], 2)
    return o + shape([(60, 170), (100, 170), (100, 186), (60, 186)], P["brown"], 3.6, curvy=False)


def cowgirl_hat():
    o = shape([(14, 118), (40, 100), (70, 112), (130, 112), (160, 100), (186, 118), (150, 140), (50, 140)], P["pink"])
    o += shape([(58, 112), (66, 54), (100, 66), (134, 54), (142, 112)], P["pink"])
    o += shape([(60, 98), (140, 98), (142, 112), (58, 112)], P["red"], 4, curvy=False)
    return o + heart(100, 82, 1.0, P["red"], 3) + sparkle(170, 60, 9)


def chocolate_box():
    o = heart(100, 82, 4.6, P["red"]) + heart(100, 84, 3.6, P["cherry"], 3.6)
    for x, y in [(78, 76), (100, 96), (122, 76), (100, 128), (82, 108), (118, 108)]:
        o += circle(x, y, 10, P["brown"], 3) + hl([(x - 4, y - 3), (x - 1, y - 6)], 2.2)
    return o + heart_shine(100, 82, 4.6)


def broken_heart():
    o = shape([(100, 50), (86, 74), (104, 94), (88, 118), (100, 166), (52, 128), (26, 84), (34, 46), (70, 34)], P["red"])
    o += shape([(108, 52), (130, 34), (166, 46), (176, 84), (148, 128), (108, 166), (96, 118), (112, 94), (94, 74)], P["red"])
    o += line([(130, 120), (150, 116)], 3, P["white"]) + line([(34, 64), (40, 52)], 3.4, P["white"])
    return o + face(58, 92, 0.7, "flat", cheeks=False) + face(146, 90, 0.7, "flat", cheeks=False)


def magic_ball():
    o = circle(100, 100, 78, INK, 3) + circle(100, 96, 34, "#3B2A63", 3)
    o += shape([(80, 84), (120, 84), (100, 118)], P["sky"], 2.4, curvy=False)
    o += text(100, 98, "YES", 11, INK, "Lilita One", 0, shadow=False)
    return o + hl([(44, 74), (58, 50), (80, 36)], 6, 0.5)


def dice():
    o = shape(rot(rrect(30, 50, 84, 84, 14, 3), 72, 92, -12), P["white"], curvy=False)
    o += shape(rot(rrect(96, 70, 80, 80, 14, 3), 136, 110, 14), P["hot"], curvy=False)
    for x, y in [(52, 74), (90, 84), (72, 96), (54, 112), (92, 120)]:
        o += heart(x, y, 0.45, P["red"], 0)
    for x, y in [(120, 92), (152, 128), (136, 110)]:
        o += heart(x, y, 0.5, P["white"], 0)
    return o


def heart_balloons():
    o = ""
    for x, y, c, d in [(64, 64, P["pink"], -12), (136, 58, P["red"], 10), (100, 34, P["hot"], 0)]:
        o += line([(x, y + 50), (100, 186)], 2.4) + heart(x, y, 2.2, c, 4, d) + heart_shine(x, y, 2.2, d)
    return o + shape([(88, 176), (100, 186), (112, 176), (112, 196), (100, 188), (88, 196)], P["butter"], 3)


def retro_bow():
    o = ""
    for fl in (-1, 1):
        o += shape([(100 + fl * 8, 100), (100 + fl * 26, 140), (100 + fl * 30, 180), (100 + fl * 46, 176), (100 + fl * 36, 138), (100 + fl * 16, 100)], P["hot"], 4)
        o += shape([(100, 96), (100 + fl * 30, 54), (100 + fl * 70, 50), (100 + fl * 78, 84), (100 + fl * 58, 112), (100, 106)], P["hot"])
    o += shape(rrect(84, 82, 32, 34, 10, 3), P["red"], 4, curvy=False)
    return o + hl([(40, 72), (54, 60)], 3.4) + hl([(146, 60), (160, 70)], 3.4)


def cherries():
    o = line([(62, 120), (92, 60), (124, 34)], 4.4) + line([(142, 120), (132, 70), (124, 34)], 4.4)
    o += shape([(124, 34), (146, 16), (172, 22), (160, 40), (136, 42)], P["green"], 3.6)
    o += circle(62, 140, 32, P["red"]) + circle(142, 140, 32, P["red"])
    return o + hl([(42, 130), (46, 116), (56, 110)], 4) + hl([(122, 130), (126, 116), (136, 110)], 4)


def envelope():
    o = shape([(20, 52), (180, 52), (180, 156), (20, 156)], P["pink"], curvy=False)
    o += line([(20, 52), (100, 112), (180, 52)], W, curvy=False) + line([(20, 156), (76, 104)], 3.4, curvy=False) + line([(180, 156), (124, 104)], 3.4, curvy=False)
    return o + heart(100, 110, 1.4, P["red"], 3.6) + sparkle(178, 34, 10)


def strawberry_milk():
    o = shape([(56, 70), (144, 70), (144, 186), (56, 186)], P["white"], curvy=False)
    o += shape([(56, 70), (78, 34), (122, 34), (144, 70)], P["pink"], curvy=False)
    o += shape([(78, 34), (122, 34), (122, 18), (78, 18)], P["pink"], 4, curvy=False)
    o += shape([(56, 120), (144, 120), (144, 186), (56, 186)], P["pink"], 4, curvy=False)
    return o + face(100, 150, 1.0, "happy") + text(100, 102, "MILK", 18, P["hot"], "Lilita One", 0, shadow=False)


def heart_sticker_burst():
    pts = []
    for i in range(32):
        a = i * 2 * math.pi / 32
        r = 82 if i % 2 == 0 else 68
        pts.append((100 + r * math.cos(a), 100 + r * math.sin(a)))
    o = shape(pts, P["butter"], curvy=False)
    return o + heart(100, 88, 2.6, P["red"]) + heart_shine(100, 88, 2.6) + face(100, 100, 0.9, "smile", cheeks=False)


ILLUS = [
    ("walking_heart", walking_heart), ("waving_heart", waving_heart), ("heart_eyes", heart_eyes), ("winking_heart", winking_heart),
    ("kissy_heart", kissy_heart), ("heart_with_flower", heart_flower), ("heart_balloon_buddy", heart_balloon_buddy),
    ("cherry_buddies", cherry_buddies), ("love_letter", love_letter), ("love_mug", potion_cup), ("groovy_daisy", groovy_daisy),
    ("disco_heart", disco_heart), ("checkered_heart", checker_heart), ("wavy_heart", wavy_heart), ("melting_heart", melting_heart),
    ("lightning_heart", lightning_heart), ("arrow_heart", arrow_heart), ("smiley", smiley), ("lips", lips),
    ("heart_sunglasses", heart_glasses), ("roller_skate", roller_skate), ("cassette", cassette), ("hot_stuff_matches", matchbox),
    ("lollipop", lollipop), ("love_potion", love_potion), ("retro_phone", retro_phone), ("cupid_wings", cupid_wings),
    ("rainbow", rainbow), ("groovy_flower_pink", retro_flower()), ("groovy_flower_face", retro_flower(P["pink"], P["butter"], "happy")),
    ("groovy_flower_red", retro_flower(P["red"], P["pink"])), ("heart_mushroom", mushroom), ("strawberry", strawberry),
    ("ice_cream", ice_cream), ("milkshake", milkshake), ("xoxo_coffee", coffee_cup),
    ("candy_heart_be_mine", candy_heart("BE MINE", P["bubble"], 22)), ("candy_heart_hot", candy_heart("HOT", P["butter"], 34)),
    ("candy_heart_love_ya", candy_heart("LOVE YA", P["lilac"], 22)), ("candy_heart_xoxo", candy_heart("XOXO", P["mint"], 26)),
    ("love_bug", love_bug), ("heart_lock", heart_lock), ("heart_key", key), ("lover_vinyl", vinyl), ("polaroid", polaroid),
    ("retro_tv", retro_tv), ("cowgirl_boot", cowgirl_boot), ("cowgirl_hat", cowgirl_hat), ("chocolate_box", chocolate_box),
    ("broken_heart", broken_heart), ("lucky_dice", dice), ("heart_balloons", heart_balloons),
    ("retro_bow", retro_bow), ("cherries", cherries), ("envelope", envelope), ("strawberry_milk", strawberry_milk),
    ("heart_burst_sticker", heart_sticker_burst),
]
