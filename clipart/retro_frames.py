"""Retro frames, labels and borders."""
import math
from retro_core import (P, INK, W, R, shape, dshape, line, hl, dot, circle, heart, heart_shine, sparkle, face, text, heart_pts,
                        circ, rot, rrect, smooth, pat, F, S)
import retro_illus as I


def wavy_ring(cx, cy, r, amp, n, c, w=W):
    pts = [(cx + (r + amp * math.sin(n * a)) * math.cos(a), cy + (r + amp * math.sin(n * a)) * math.sin(a))
           for a in [i * 2 * math.pi / (n * 8) for i in range(n * 8)]]
    return shape(pts, c, w)


def flower_frame():
    o = wavy_ring(150, 150, 118, 10, 12, P["pink"]) + circle(150, 150, 96, P["cream"], 4.4)
    for i in range(8):
        a = i * math.pi / 4 + math.pi / 8
        o += flower_head(150 + 118 * math.cos(a), 150 + 118 * math.sin(a), 1.5, i)
    return o, 300, 300


def scallop_badge():
    pts = []
    for i in range(96):
        a = i * 2 * math.pi / 96
        r = 132 + 7 * math.cos(24 * a)
        pts.append((150 + r * math.cos(a), 150 + r * math.sin(a)))
    o = shape(pts, P["hot"]) + circle(150, 150, 108, P["cream"], 4.4)
    return o + sparkle(36, 36, 16) + sparkle(266, 262, 12), 300, 300


def starburst():
    pts = []
    for i in range(40):
        a = i * 2 * math.pi / 40
        r = 140 if i % 2 == 0 else 116
        pts.append((150 + r * math.cos(a), 150 + r * math.sin(a)))
    return shape(pts, P["butter"], curvy=False) + circle(150, 150, 96, P["white"], 4.4), 300, 300


def checker_heart_frame():
    outer = smooth(heart_pts(150, 140, 8.8, 50), closed=True)
    inner = smooth(list(reversed(heart_pts(150, 144, 6.4, 50))), closed=True)
    f = pat("checker", P["white"], P["red"], 24)
    o = f'<path d="{outer} {inner}" fill="{f}" fill-rule="evenodd" transform="translate(1.4,1.4)" filter="url(#grain)"/>'
    return o + S(outer, W) + S(inner, W), 300, 300


def wavy_rect(c, c2):
    def f():
        pts = []
        for i in range(120):
            t = i / 120
            if t < .25:
                x, y = 20 + 260 * t / .25, 30
            elif t < .5:
                x, y = 280, 30 + 240 * (t - .25) / .25
            elif t < .75:
                x, y = 280 - 260 * (t - .5) / .25, 270
            else:
                x, y = 20, 270 - 240 * (t - .75) / .25
            k = 6 * math.sin(i / 120 * 2 * math.pi * 14)
            pts.append((x + (k if x in (20, 280) else 0), y + (k if y in (30, 270) else 0)))
        o = shape(pts, c) + shape(rrect(44, 54, 212, 192, 18, 4), c2, 4.4, curvy=False)
        return o + heart(256, 52, 1.8, P["red"], 4, 20) + sparkle(40, 250, 14), 300, 300
    return f


def arch_window():
    o = dshape("M40,280 L40,130 A110,110 0 0 1 260,130 L260,280 Z", P["hot"])
    o += dshape("M62,262 L62,134 A88,88 0 0 1 238,134 L238,262 Z", P["cream"], 4.4)
    return o + heart(150, 26, 1.6, P["red"], 4) + sparkle(270, 40, 14), 300, 300


def ticket():
    o = dshape("M20,90 L280,90 L280,130 A20,20 0 0 0 280,170 L280,210 L20,210 L20,170 A20,20 0 0 0 20,130 Z", P["red"])
    o += f'<rect x="44" y="108" width="212" height="84" fill="none" stroke="{P["cream"]}" stroke-width="3" stroke-dasharray="8 6"/>'
    return o + text(150, 146, "ADMIT ONE", 26, P["white"], "Bungee", 2.6, shadow=False) + text(150, 180, "to my heart", 22, P["butter"], "Pacifico", 0, shadow=False), 300, 300


def tv_frame():
    o = line([(110, 50), (80, 8)], 5) + line([(190, 50), (222, 8)], 5)
    o += shape(rrect(14, 50, 272, 210, 30, 5), P["orange"], curvy=False)
    o += shape(rrect(34, 70, 196, 170, 24, 5), P["cream"], 4.4, curvy=False)
    o += circle(258, 110, 10, P["butter"], 3.4) + circle(258, 146, 10, P["butter"], 3.4)
    return o + line([(60, 260), (48, 288)], 6) + line([(240, 260), (252, 288)], 6), 300, 300


def polaroid_blank():
    o = shape(rot([(40, 16), (260, 16), (260, 290), (40, 290)], 150, 150, -4), P["white"], curvy=False)
    o += shape(rot([(58, 34), (242, 34), (242, 220), (58, 220)], 150, 150, -4), P["bubble"], 4, curvy=False)
    return o + heart(236, 30, 1.6, P["red"], 3.6, 15), 300, 300


def bubble():
    o = shape([(40, 60), (260, 60), (272, 180), (150, 190), (110, 240), (112, 190), (30, 180)], P["pink"])
    return o + hl([(54, 90), (58, 72), (76, 66)], 4) + heart(262, 52, 1.4, P["red"], 3.6, 15), 300, 300


def heart_label():
    o = heart(150, 120, 8.2, P["red"]) + heart(150, 124, 6.4, P["bubble"], 4.4)
    return o + sparkle(36, 40, 14) + sparkle(266, 260, 11), 300, 300


def strip(item, n, w=600, h=150):
    def f():
        o = S(f"M0,40 Q{w/4},64 {w/2},40 T{w},40", 4)
        for i in range(n):
            x = (i + 0.5) * w / n
            y = 40 + 24 * abs(math.sin((x / w) * 2 * math.pi)) * 0
            o += item(x, 62 + 8 * math.sin(i * 1.3), i)
        return o, w, h
    return f


def _flag(x, y, i):
    c = [P["red"], P["pink"], P["butter"], P["hot"]][i % 4]
    return shape([(x - 26, y - 22), (x + 26, y - 22), (x, y + 34)], c, 4, curvy=False) + heart(x, y - 6, 0.5, P["white"], 2.4)


def _heart(x, y, i):
    c = [P["red"], P["hot"], P["pink"]][i % 3]
    return line([(x, y - 22), (x, y - 12)], 2.6) + heart(x, y, 1.3, c, 3.6) + heart_shine(x, y, 1.3)


def flower_head(x, y, k, i):
    c = [P["hot"], P["butter"], P["red"], P["pink"]][i % 4]
    o = ""
    for j in range(5):
        a = j * 2 * math.pi / 5 - math.pi / 2
        o += circle(x + 12 * k * math.cos(a), y + 12 * k * math.sin(a), 10 * k, c, 3)
    return o + circle(x, y, 8 * k, P["orange"] if i % 4 != 1 else P["hot"], 3)


def _flower(x, y, i):
    return flower_head(x, y, 1.0, i)


def checker_border():
    o = shape([(10, 50), (590, 50), (590, 100), (10, 100)], pat("checker", P["white"], P["hot"], 25), 5, curvy=False)
    return o, 600, 150


FRAMES = [
    ("groovy_flower_frame", flower_frame), ("scalloped_badge", scallop_badge), ("starburst_label", starburst),
    ("checkered_heart_frame", checker_heart_frame), ("wavy_frame_pink", wavy_rect(P["hot"], P["cream"])),
    ("wavy_frame_red", wavy_rect(P["red"], P["bubble"])), ("arch_window", arch_window), ("love_ticket", ticket),
    ("retro_tv_frame", tv_frame), ("polaroid_frame", polaroid_blank), ("speech_bubble", bubble), ("heart_label", heart_label),
    ("pennant_bunting", strip(_flag, 8)), ("heart_garland", strip(_heart, 9)), ("flower_border", strip(_flower, 8)),
    ("checker_border", checker_border),
]
