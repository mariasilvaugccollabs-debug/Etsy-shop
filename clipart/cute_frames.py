"""Crayon frames, tags and borders."""
import math
from cute_core import P, INK, shape, dshape, oval, line, heart, spark, text, heart_pts, circ, smooth, mix, fill, pen
import cute_illus as I


def heart_frame(c, inner):
    def f():
        o = heart(150, 136, 8.6, c, 2.4) + heart(150, 140, 6.6, inner, 2)
        return o + spark(36, 40, 14) + spark(266, 262, 10, P["pink"]), 300, 300
    return f


def cloud_frame():
    o = ""
    for i in range(18):
        a = i * 2 * math.pi / 18
        o += oval(150 + 112 * math.cos(a), 150 + 96 * math.sin(a), 30, 28, P["white"], 1.8)
    o += oval(150, 150, 112, 96, P["white"], 0, shade=False)
    return o + oval(150, 150, 96, 80, P["sky"], 1.6), 300, 300


def scallop_label(c):
    def f():
        pts = []
        for i in range(96):
            a = i * 2 * math.pi / 96
            r = 128 + 7 * math.cos(20 * a)
            pts.append((150 + r * math.cos(a), 150 + r * 0.8 * math.sin(a)))
        o = shape(pts, c) + oval(150, 150, 106, 84, P["cream"], 1.8)
        return o + heart(150, 44, 1.4, P["red"]), 300, 300
    return f


def tag(c):
    def f():
        o = shape([(110, 40), (190, 40), (230, 90), (230, 270), (70, 270), (70, 90)], c, curvy=False)
        o += oval(150, 78, 10, 10, P["white"], 1.6, shade=False)
        o += line([(150, 72), (140, 40), (160, 14), (150, -6)], P["rose"], 2)
        return o + heart(150, 236, 1.0, P["red"]), 300, 300
    return f


def note_paper():
    o = shape([(40, 30), (260, 30), (260, 270), (40, 270)], P["white"], curvy=False)
    for y in range(80, 260, 26):
        o += line([(56, y), (244, y)], P["sky"], 1.2, False)
    o += line([(80, 40), (80, 262)], P["pink"], 1.4, False)
    return o + shape([(120, 18), (180, 18), (180, 42), (120, 42)], P["butter"], curvy=False), 300, 300


def strip(item, n, w=600, h=150):
    def f():
        o = line([(0, 40), (150, 58), (300, 40), (450, 58), (600, 40)], INK, 1.6)
        for i in range(n):
            o += item((i + 0.5) * w / n, 70 + 8 * math.sin(i * 1.3), i)
        return o, w, h
    return f


def _heart(x, y, i):
    return line([(x, y - 26), (x, y - 14)], INK, 1.2) + heart(x, y, 1.3, [P["red"], P["pink"], P["lilac"]][i % 3])


def _flag(x, y, i):
    return shape([(x - 26, y - 26), (x + 26, y - 26), (x, y + 30)], [P["pink"], P["butter"], P["sky"], P["lilac"]][i % 4], curvy=False) + heart(x, y - 10, 0.5, P["red"], 1.2)


def critter_corner():
    o = f'<g transform="translate(150,110) scale(.75)">{I.critter_body("bear", "none")}</g>'
    o += shape([(20, 200), (280, 200), (280, 290), (20, 290)], P["cream"], curvy=False)
    return o + heart(60, 200, 1.0, P["red"]), 300, 300


def peek_frame(sp):
    def f():
        o = f'<rect x="30" y="110" width="240" height="180" fill="{P["cream"]}"/>' + shape([(30, 110), (270, 110), (270, 290), (30, 290)], P["cream"], curvy=False)
        o = f'<g transform="translate(70,0) scale(.8)">{I.critter_body(sp, "none")}</g>' + o
        o += oval(118, 112, 12, 9, I.SPECIES[sp]()[0]) + oval(182, 112, 12, 9, I.SPECIES[sp]()[0])
        return o + heart(250, 140, 1.2, P["red"]), 300, 300
    return f


FRAMES = [
    ("heart_frame_red", heart_frame(P["red"], P["white"])), ("heart_frame_pink", heart_frame(P["pink"], P["cream"])),
    ("cloud_frame", cloud_frame), ("scalloped_label_pink", scallop_label(P["pink"])), ("scalloped_label_lilac", scallop_label(P["lilac"])),
    ("gift_tag_pink", tag(P["blush"])), ("gift_tag_blue", tag(P["sky"])), ("note_paper", note_paper),
    ("bear_peek_sign", peek_frame("bear")), ("bunny_peek_sign", peek_frame("bunny")), ("kitty_peek_sign", peek_frame("kitty")),
    ("heart_garland", strip(_heart, 9)), ("pennant_bunting", strip(_flag, 8)),
]
