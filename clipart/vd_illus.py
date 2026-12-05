"""80 Valentine illustrations, 200x200 canvas each."""
import math

from vd_core import (P, INK, W, pat, clip, J, poly, rot, scale, heart_pts, circ, rrect, fill, outline, shape, heart,
                     blob, stroke, shine, spk, pearl, pearls_along, text, fancy_bow, smooth, line, wash, R, bow, squiggle)


# =============================================================== HEARTS
def h_red():
    return heart(100, 100, 5.2, P["red"]) + shine([(58, 70), (64, 58), (76, 52)])


def h_gingham():
    return heart(100, 100, 5.2, pat("gingham", P["blush"], P["red"], 14)) + fancy_bow(100, 52, 1.0, P["red"])


def h_dots():
    return heart(100, 100, 5.2, pat("dots", P["pink"], P["white"], 16)) + shine([(58, 70), (64, 58), (76, 52)])


def h_stripes():
    return heart(100, 100, 5.2, pat("stripes", P["white"], P["cherry"], 16, 45), deg=-6)


def h_checker():
    return heart(100, 100, 5.2, pat("checker", P["blush"], P["pink"], 22, 0), deg=5)


def h_pearls():
    o = heart(100, 100, 5.2, P["baby"])
    return o + pearls_along(heart_pts(100, 100, 5.2, 120), 4.2, 9.5) + heart(100, 102, 2, P["red"], w=1.8)


def h_doily():
    o = ""
    pts = heart_pts(100, 100, 5.6, 64)
    for i, (x, y) in enumerate(pts):
        if i % 2 == 0:
            o += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="7" fill="#FFFFFF" stroke="#E4D8CE" stroke-width="1"/>'
    o += fill(heart_pts(100, 100, 5.4), P["white"], 1)
    for x, y in heart_pts(100, 100, 4.6, 40):
        o += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="2" fill="none" stroke="#D9CBBE" stroke-width="1"/>'
    return o + heart(100, 102, 3.4, P["pink"], w=1.8)


def h_glossy():
    o = heart(100, 100, 5.2, P["cherry"], op=0.75)
    o += shine([(52, 78), (56, 60), (70, 50), (84, 52)], 7, 0.65) + shine([(48, 94), (49, 88)], 6, 0.6)
    return o + spk([(160, 40, 10), (172, 66, 5)], P["gold"])


def h_face():
    o = heart(100, 100, 5.2, P["pink"])
    o += f'<path d="M74,96 q6,-8 12,0" fill="none" stroke="{INK}" stroke-width="3" stroke-linecap="round"/>'
    o += f'<path d="M114,96 q6,-8 12,0" fill="none" stroke="{INK}" stroke-width="3" stroke-linecap="round"/>'
    o += line("M92,108 C96,116 104,116 108,108", INK, 3)
    return o + f'<ellipse cx="68" cy="110" rx="9" ry="5" fill="{P["red"]}" opacity=".35"/><ellipse cx="132" cy="110" rx="9" ry="5" fill="{P["red"]}" opacity=".35"/>'


def wing(cx, cy, flip):
    p = [(0, 0), (30, -20), (58, -28), (64, -14), (56, -6), (60, 4), (48, 10), (50, 20), (30, 18), (10, 12)]
    pts = [(cx + flip * x, cy + y) for x, y in p]
    o = shape(pts, P["white"], "#C9B8B0", 1.8, 0.95)
    for a, b in [((14, 2), (46, -16)), ((14, 8), (44, 4)), ((12, 12), (32, 15))]:
        o += line(f"M{cx+flip*a[0]},{cy+a[1]} L{cx+flip*b[0]},{cy+b[1]}", "#C9B8B0", 1.6, 0.8)
    return o


def h_winged():
    return wing(122, 90, 1) + wing(78, 90, -1) + heart(100, 100, 3.3, P["red"]) + shine([(78, 86), (82, 78), (90, 74)], 3)


def h_cluster():
    o = ""
    for x, y, s, c, d in [(70, 80, 2.6, P["baby"], -14), (125, 70, 2.2, P["red"], 12), (100, 125, 3.0, P["pink"], 4),
                          (150, 125, 1.4, P["coral"], 20), (50, 135, 1.3, P["cherry"], -20), (140, 165, 1.0, P["baby"], 0)]:
        o += heart(x, y, s, c, deg=d, w=2)
    return o + spk([(40, 50, 8), (165, 40, 7), (95, 40, 5)])


def h_lace_bow():
    return heart(100, 108, 4.6, pat("dots", P["red"], P["baby"], 14)) + fancy_bow(100, 52, 1.3, P["baby"], kind="gingham", c2=P["pink"])


# =============================================================== BOWS
def b_satin():
    return fancy_bow(100, 72, 2.2, P["baby"], w=2.6) + shine([(70, 50), (60, 56)], 3.5, 0.7) + shine([(130, 50), (140, 56)], 3.5, 0.7)


def b_gingham():
    return fancy_bow(100, 72, 2.2, P["red"], kind="gingham", c2=P["white"], w=2.6)


def b_dots():
    return fancy_bow(100, 72, 2.2, P["cherry"], kind="dots", c2=P["white"], w=2.6)


def b_pearls():
    o = fancy_bow(100, 72, 2.2, P["cream"], w=2.6)
    o += pearls_along([(60 + i * 4, 120 + 18 * math.sin(i / 3)) for i in range(21)], 3.4, 6.5)
    return o + pearl(100, 74, 9)


# =============================================================== FRUIT
def cherry_pair(cx, cy, s=1.0, bowc=None):
    o = stroke([(cx - 25 * s, cy + 15 * s), (cx - 15 * s, cy - 30 * s), (cx + 12 * s, cy - 70 * s)], P["leaf"], 2.8 * s)
    o += stroke([(cx + 28 * s, cy + 20 * s), (cx + 22 * s, cy - 25 * s), (cx + 12 * s, cy - 70 * s)], P["leaf"], 2.8 * s)
    o += shape([(cx + 12 * s, cy - 70 * s), (cx + 30 * s, cy - 88 * s), (cx + 55 * s, cy - 84 * s), (cx + 45 * s, cy - 65 * s), (cx + 25 * s, cy - 62 * s)], P["sage"], INK, 1.8)
    o += line(f"M{cx+15*s},{cy-70*s} L{cx+45*s},{cy-76*s}", P["leaf"], 1.4, 0.8)
    o += blob(cx - 28 * s, cy + 30 * s, 27 * s, 26 * s, P["cherry"], op=0.72) + blob(cx + 30 * s, cy + 36 * s, 27 * s, 26 * s, P["cherry"], op=0.72)
    o += shine([(cx - 44 * s, cy + 22 * s), (cx - 40 * s, cy + 12 * s), (cx - 32 * s, cy + 8 * s)], 4 * s) + shine([(cx + 14 * s, cy + 28 * s), (cx + 18 * s, cy + 18 * s), (cx + 26 * s, cy + 14 * s)], 4 * s)
    if bowc:
        o += fancy_bow(cx + 10 * s, cy - 58 * s, 0.75 * s, bowc, kind="gingham", c2=P["white"], w=1.8)
    return o


def f_cherries():
    return cherry_pair(100, 105)


def f_cherries_bow():
    return cherry_pair(100, 110, 1.0, P["red"])


def strawberry(cx, cy, s=1.0, body=None):
    pts = [(cx, cy + 55 * s), (cx - 30 * s, cy + 30 * s), (cx - 48 * s, cy - 10 * s), (cx - 42 * s, cy - 38 * s), (cx, cy - 48 * s), (cx + 42 * s, cy - 38 * s), (cx + 48 * s, cy - 10 * s), (cx + 30 * s, cy + 30 * s)]
    o = shape(pts, body or P["red"], op=0.72)
    rr = R.__class__(4)
    for _ in range(18):
        x, y = rr.uniform(cx - 34 * s, cx + 34 * s), rr.uniform(cy - 30 * s, cy + 40 * s)
        if abs(x - cx) < (cy + 55 * s - y) * 0.62 and y > cy - 36 * s:
            o += f'<path d="M{x:.1f},{y:.1f} q1.5,-3 3,0 q-1.5,2.5 -3,0Z" fill="{P["butter"]}" stroke="{P["brown"]}" stroke-width=".5"/>'
    for a in (-70, -35, 0, 35, 70):
        tip = rot([(cx, cy - 48 * s - 26 * s)], cx, cy - 46 * s, a)[0]
        o += shape([(cx - 6 * s, cy - 46 * s), tip, (cx + 6 * s, cy - 46 * s)], P["sage"], INK, 1.6)
    return o + stroke([(cx, cy - 50 * s), (cx + 3 * s, cy - 70 * s)], P["leaf"], 3 * s) + shine([(cx - 30 * s, cy - 18 * s), (cx - 26 * s, cy - 30 * s)], 4 * s)


def f_strawberry():
    return strawberry(100, 108)


def f_choc_strawberry():
    o = strawberry(100, 108)
    dip = [(100, 163), (70, 138), (55, 110), (52, 95), (66, 100), (78, 92), (92, 102), (106, 92), (120, 101), (134, 93), (148, 100), (145, 110), (130, 138)]
    o += shape(dip, P["choc"], P["choc"], 1.6, 0.9)
    for i in range(6):
        o += line(f"M{68+i*13},{122+(i%2)*10} l10,-6", P["baby"], 2.4, 0.9)
    return o


# =============================================================== SWEETS
def heart_cake(top, side, pipe, cherry=True, bowc=None, h=34, cy=88):
    s = 4.6
    topp = scale(heart_pts(100, cy, s, 48), 100, cy, 1, 0.62)
    n = len(topp)
    lower = [topp[i] for i in range(n // 4, 3 * n // 4 + 1)]          # right extreme -> tip -> left extreme
    band = lower + [(x, y + h) for x, y in reversed(lower)]
    o = shape(band, side, op=0.75) + shape(topp, top, op=0.7)
    # piping: beads on the top edge and on the base, swags on the side
    for i, (x, y) in enumerate(topp):
        if i % 2 == 0:
            o += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4.2" fill="{pipe}" stroke="{INK}" stroke-width=".6" opacity=".95"/>'
    for i, (x, y) in enumerate(lower):
        if i % 2 == 0:
            o += f'<circle cx="{x:.1f}" cy="{y+h:.1f}" r="4.6" fill="{pipe}" stroke="{INK}" stroke-width=".6" opacity=".95"/>'
    for i in range(0, len(lower) - 3, 3):
        (x1, y1), (x2, y2) = lower[i], lower[i + 3]
        o += line(f"M{x1:.1f},{y1+8:.1f} Q{(x1+x2)/2:.1f},{(y1+y2)/2+h*0.7:.1f} {x2:.1f},{y2+8:.1f}", pipe, 3.2, 0.95)
    inner = scale(heart_pts(100, cy, s * 0.72, 30), 100, cy, 1, 0.62)
    o += line(smooth(inner, closed=True), pipe, 2.6, 0.9)
    if cherry:
        for x in (72, 100, 128):
            o += blob(x, cy - 16 + (6 if x == 100 else 0), 8, 7.5, P["cherry"], w=1.4, op=0.8) + line(f"M{x},{cy-22} q3,-10 8,-14", P["leaf"], 1.8)
    if bowc:
        o += fancy_bow(100, cy + 44, 0.75, bowc, w=1.8)
    return o


def s_cake_pink():
    return heart_cake(P["baby"], P["pink"], P["cream"], True)


def s_cake_red():
    return heart_cake(P["red"], P["cherry"], P["blush"], False, P["baby"])


def s_cake_tier():
    o = shape(rrect(55, 110, 90, 60, 8), P["blush"], op=0.8) + shape(circ(100, 110, 45, 10), P["cream"], op=0.9)
    o += shape(rrect(70, 70, 60, 42, 7), P["baby"], op=0.8) + shape(circ(100, 70, 30, 7), P["cream"], op=0.9)
    for x in range(58, 144, 9):
        o += line(f"M{x},{116} Q{x+4.5},{130} {x+9},{116}", P["pink"], 2.4, 0.9)
        o += f'<circle cx="{x}" cy="170" r="3.6" fill="{P["cream"]}" stroke="{INK}" stroke-width=".5"/>'
    for x in range(72, 130, 8):
        o += line(f"M{x},{76} Q{x+4},{88} {x+8},{76}", P["red"], 2.2, 0.9)
    o += blob(100, 58, 9, 8.5, P["cherry"], w=1.4, op=0.85) + line("M100,51 q4,-12 12,-16", P["leaf"], 2)
    return o + shape(circ(100, 176, 62, 7), P["silver"], "#9C9397", 1.6, 0.8)


def s_cupcake():
    o = shape([(58, 112), (142, 112), (130, 178), (70, 178)], pat("stripes", P["blush"], P["pink"], 12), curvy=False)
    fr = [(46, 114), (54, 92), (76, 82), (84, 62), (100, 52), (116, 62), (124, 82), (146, 92), (154, 114)]
    o += shape(fr, P["cream"], op=0.95)
    o += line(smooth([(60, 104), (90, 94), (140, 102)]), P["baby"], 3, 0.8) + line(smooth([(78, 84), (100, 76), (122, 84)]), P["baby"], 3, 0.8)
    for x, y, c in [(70, 100, "coral"), (90, 70, "pink"), (120, 92, "butter"), (132, 104, "sky"), (104, 100, "red"), (80, 88, "sage")]:
        o += f'<rect x="{x}" y="{y}" width="7" height="2.6" rx="1.3" fill="{P[c]}" transform="rotate({R.uniform(-60,60):.0f} {x} {y})"/>'
    return o + blob(100, 44, 9, 8.5, P["cherry"], w=1.4, op=0.85) + line("M100,37 q4,-12 12,-16", P["leaf"], 2)


def s_cookie():
    o = heart(100, 100, 5.2, P["butter"], op=0.75)
    o += line(smooth(J(heart_pts(100, 100, 4.4), 0.4), closed=True), P["pink"], 4, 0.95)
    o += text(100, 106, "xo", P["red"], 34, "Dancing Script", 700, -6)
    return o


def s_donut():
    o = heart(100, 100, 5.2, "#E7B98A", op=0.75)
    ic = [(x + R.uniform(-1.5, 1.5), y + R.uniform(-1.5, 1.5)) for x, y in heart_pts(100, 98, 4.5, 44)]
    o += fill(ic, P["baby"], 0.9) + line(smooth(ic, closed=True), INK, 1.3, 0.7)
    o += heart(100, 96, 1.3, P["white"], w=1.8, op=1)
    for _ in range(22):
        x, y = R.uniform(66, 134), R.uniform(66, 124)
        if math.dist((x, y), (100, 96)) < 16 or abs(x - 100) > (130 - y) * 0.75 + 10:
            continue
        a = R.uniform(0, math.pi)
        o += line(f"M{x:.1f},{y:.1f} l{5*math.cos(a):.1f},{5*math.sin(a):.1f}", R.choice([P["red"], P["white"], P["butter"], P["sky"]]), 2.6)
    return o


def macaron(cx, cy, c, deg):
    o = ""
    for dy in (-11, 11):
        o += shape(rot(circ(cx, cy + dy, 38, 12), cx, cy, deg), c, op=0.8)
    o += shape(rot(circ(cx, cy, 34, 5.5), cx, cy, deg), P["cream"], op=1)
    return o + shine(rot([(cx - 26, cy - 16), (cx - 10, cy - 20)], cx, cy, deg), 3)


def s_macarons():
    return macaron(78, 130, P["baby"], -8) + macaron(122, 88, P["red"], 10) + macaron(92, 54, P["butter"], -4)


def candy(word, c, size):
    def f():
        o = heart(100, 100, 5, c, op=0.85, deg=-6)
        return o + text(100, 108, word, P["burgundy"], size, "Montserrat", 800, -6, 1)
    return f


def s_lollipop():
    o = line("M100,120 L100,192", INK, 6) + line("M100,120 L100,192", P["white"], 4)
    o += heart(100, 76, 3.9, P["baby"], op=0.8)
    sp = [(100 + r * math.cos(t), 80 + r * math.sin(t)) for t, r in [(i * 0.45, 2 + i * 1.5) for i in range(24)]]
    o += line(smooth(sp), P["white"], 6, 0.9) + line(smooth(sp), P["red"], 2.2, 0.7)
    return o + fancy_bow(100, 136, 0.7, P["baby"], kind="gingham", c2=P["pink"], w=1.6)


def s_chocbox():
    o = heart(100, 106, 5.4, P["red"], op=0.78)
    o += line(smooth(heart_pts(100, 106, 4.5), closed=True), P["gold"], 2.4, 0.9)
    for x, y, c in [(78, 86, P["choc"]), (122, 86, P["brown"]), (100, 108, P["choc"]), (78, 120, P["brown"]), (122, 120, P["choc"]), (100, 144, P["brown"])]:
        o += blob(x, y, 11, 10, c, w=1.2, op=0.92)
        o += line(f"M{x-5},{y-1} C{x-2},{y-5} {x+2},{y+3} {x+5},{y-1}", P["baby"], 1.8)
    return o + fancy_bow(140, 58, 0.8, P["baby"], w=1.6)


def s_candy_jar():
    o = ""
    for i in range(16):
        x, y = R.uniform(68, 132), R.uniform(96, 162)
        o += heart(x, y, 1.1, R.choice([P["baby"], P["butter"], P["sage"], P["sky"], P["pink"], P["lilac"]]), w=1.2, deg=R.uniform(-40, 40), op=0.9)
    jar = rrect(58, 74, 84, 102, 22, 6)
    o += line(smooth(jar, closed=True), "#9FB3BD", 2.4, 0.9) + fill(jar, P["sky"], 0.12)
    o += shape(rrect(64, 60, 72, 16, 4), pat("gingham", P["white"], P["red"], 9), curvy=False)
    o += fancy_bow(100, 72, 0.65, P["red"], w=1.5)
    return o + shine([(70, 92), (68, 120), (70, 150)], 4, 0.7)


def s_pizza():
    o = heart(100, 100, 5.3, "#E9B27A", op=0.8)
    o += fill(heart_pts(100, 100, 4.5), P["cherry"], 0.8)
    for _ in range(9):
        x, y = R.uniform(72, 128), R.uniform(74, 124)
        if abs(x - 100) < (138 - y) * 0.7:
            o += blob(x, y, R.uniform(7, 11), R.uniform(5, 8), P["butter"], w=0.8, op=0.85)
    for x, y in [(80, 84), (118, 82), (100, 106), (88, 124), (112, 124)]:
        o += heart(x, y, 0.9, P["red"], w=1.2, op=0.95)
    for x, y, d in [(96, 82, 20), (122, 104, -30), (76, 104, 60)]:
        o += shape(rot([(x - 7, y), (x, y - 4), (x + 7, y), (x, y + 4)], x, y, d), P["leaf"], INK, 1, 0.9)
    return o


# =============================================================== DRINKS
def coupe(x, y, deg, liquid):
    g = "#5E5256"
    bowl = [(x - 32, y), (x - 26, y + 14), (x - 12, y + 22), (x, y + 24), (x + 12, y + 22), (x + 26, y + 14), (x + 32, y)]
    parts = [fill(rot(bowl, x, y + 40, deg), liquid, 0.75), outline(rot(bowl, x, y + 40, deg), g, 2.2),
             outline(rot(circ(x, y, 32, 4, 20), x, y + 40, deg), g, 1.6)]
    st = rot([(x, y + 24), (x, y + 70)], x, y + 40, deg)
    parts.append(line(f"M{st[0][0]:.1f},{st[0][1]:.1f} L{st[1][0]:.1f},{st[1][1]:.1f}", g, 2.6))
    bs = rot([(x - 20, y + 74), (x - 8, y + 70), (x, y + 70), (x + 8, y + 70), (x + 20, y + 74)], x, y + 40, deg)
    parts.append(line(smooth(bs), g, 2.8))
    parts.append(shine(rot([(x - 22, y + 8), (x - 14, y + 16)], x, y + 40, deg), 3))
    return "".join(parts)


def d_coupe():
    o = coupe(100, 80, 0, P["baby"])
    o += blob(124, 74, 9, 8.5, P["cherry"], w=1.4, op=0.85) + line("M124,66 q2,-14 12,-20", P["leaf"], 2)
    for x, y in [(86, 64), (98, 56), (92, 46)]:
        o += f'<circle cx="{x}" cy="{y}" r="2.4" fill="none" stroke="{P["gold"]}" stroke-width="1.2"/>'
    return o + spk([(55, 50, 8), (150, 40, 6)])


def d_cheers():
    o = coupe(70, 86, -16, P["butter"]) + coupe(130, 86, 16, P["baby"])
    return o + heart(100, 42, 1.8, P["red"]) + spk([(64, 46, 9), (138, 40, 8), (100, 70, 6)])


def d_latte():
    o = shape([(52, 88), (148, 88), (140, 168), (60, 168)], P["cream"], op=0.85)
    o += line(smooth(J([(146, 100), (172, 104), (170, 140), (142, 146)], 0.5)), INK, W)
    o += shape(circ(100, 88, 48, 12), "#A9774F", op=0.9) + heart(100, 88, 1.3, P["cream"], w=1, op=1)
    o += heart(100, 128, 1.8, P["red"])
    for k in range(3):
        sx = 80 + k * 20
        o += stroke([(sx, 70), (sx - 6, 56), (sx + 4, 42), (sx - 3, 28)], INK, 1.6, 0.6)
    return o


def d_milk():
    o = shape([(60, 70), (130, 70), (130, 175), (60, 175)], P["blush"], curvy=False, op=0.85)
    o += shape([(130, 70), (152, 58), (152, 160), (130, 175)], P["baby"], curvy=False, op=0.85)
    o += shape([(60, 70), (75, 40), (115, 40), (130, 70)], P["pink"], curvy=False, op=0.8)
    o += shape([(130, 70), (115, 40), (137, 30), (152, 58)], P["baby"], curvy=False, op=0.8)
    o += shape([(75, 40), (115, 40), (115, 30), (75, 30)], P["blush"], curvy=False, op=0.85)
    o += text(95, 102, "strawberry", P["red"], 13, "Dancing Script", 700)
    o += text(95, 120, "MILK", P["burgundy"], 15, "Montserrat", 800, 0, 2)
    return o + strawberry(95, 148, 0.32) + heart(95, 166, 0.5, P["red"], w=1)


def d_teacup():
    o = shape(circ(100, 160, 70, 14), P["white"], "#B8A9A2", 2, 0.95)
    cup = [(44, 92), (156, 92), (146, 132), (120, 154), (80, 154), (54, 132)]
    o += shape(cup, pat("hearts", P["white"], P["baby"], 18), op=0.95)
    o += line(smooth(J([(154, 102), (176, 104), (172, 128), (148, 132)], 0.5)), INK, W)
    o += shape(circ(100, 92, 56, 10), "#C98A6E", op=0.85)
    for x, y, s in [(84, 60, 0.9), (112, 46, 1.2), (94, 30, 0.7)]:
        o += heart(x, y, s, P["pink"], w=1.4)
    return o + line(smooth([(52, 104), (100, 112), (148, 104)]), P["gold"], 2.6, 0.9)


# =============================================================== BEAUTY
def x_lipstick():
    o = shape(rrect(78, 110, 44, 70, 5), P["gold"], op=0.75) + line("M82,130 L118,130", INK, 1.4, 0.7)
    o += shape(rrect(84, 82, 32, 30, 3), P["burgundy"], op=0.6)
    o += shape([(86, 84), (86, 44), (114, 30), (114, 84)], P["cherry"], op=0.8, curvy=False)
    return o + shine([(92, 76), (92, 50)], 3.5) + spk([(140, 50, 9), (60, 60, 6)])


def x_perfume():
    o = heart(100, 120, 3.6, P["baby"], op=0.6) + fill(heart_pts(100, 126, 2.8), P["pink"], 0.55)
    o += shape(rrect(88, 52, 24, 18, 3), P["gold"], op=0.8) + shape(rrect(82, 30, 36, 24, 8), P["blush"], op=0.85)
    o += stroke([(118, 42), (142, 40), (154, 30)], INK, 1.6) + blob(160, 26, 10, 12, P["red"], w=1.8)
    o += fancy_bow(100, 72, 0.6, P["red"], w=1.4)
    return o + shine([(72, 104), (78, 94), (88, 90)], 4)


def x_compact():
    o = shape(circ(100, 72, 48, 46), P["silver"], "#9C9397", 2, 0.4) + fill(circ(100, 72, 42, 40), "#E9F1F6", 0.9)
    o += shine([(74, 56), (90, 44)], 5, 0.8) + shine([(80, 70), (100, 52)], 3, 0.6)
    o += shape(circ(100, 138, 48, 46), P["pink"], op=0.75) + heart(100, 140, 2.2, P["gold"], w=1.6, op=0.7)
    return o + shape(rrect(94, 112, 12, 8, 2), P["gold"], op=0.8)


def x_locket():
    ch = [(100 + 70 * math.cos(a), 60 + 70 * math.sin(a) * 0.9) for a in [math.pi * (0.05 + 0.9 * i / 40) for i in range(41)]]
    ch = [(x, 2 * 60 - y + 60) if False else (x, y) for x, y in ch]
    arc = [(100 - 70 * math.cos(math.pi * i / 40), 30 + 90 * math.sin(math.pi * i / 40)) for i in range(41)]
    o = pearls_along(arc[:16], 4.2, 8) + pearls_along(arc[25:], 4.2, 8)
    o += line(smooth(arc[15:26]), P["gold"], 2, 0.9)
    o += heart(100, 146, 2.6, P["gold"], w=2, op=0.75) + heart(100, 146, 1.6, P["gold"], w=1, op=0.4)
    return o + shine([(84, 136), (88, 128)], 3) + f'<circle cx="100" cy="122" r="4" fill="none" stroke="{P["gold"]}" stroke-width="2"/>'


def x_ring():
    o = line(smooth(J(circ(100, 130, 46, 44), 0.4), closed=True), "#A67F34", 9) + line(smooth(circ(100, 130, 46, 44), closed=True), P["gold"], 6)
    o += shape([(86, 88), (114, 88), (108, 80), (92, 80)], P["gold"], curvy=False, op=0.8)
    o += heart(100, 62, 2.2, P["baby"], op=0.7) + shine([(88, 52), (94, 46)], 2.5)
    return o + spk([(140, 42, 10), (58, 46, 7), (150, 70, 5)])


def x_glasses():
    o = heart(64, 100, 2.5, P["red"], w=4, op=0.45) + heart(136, 100, 2.5, P["red"], w=4, op=0.45)
    o += line("M90,90 C96,84 104,84 110,90", INK, 3.4) + line("M26,86 L12,80", INK, 3.4) + line("M174,86 L188,80", INK, 3.4)
    return o + shine([(50, 88), (54, 80), (62, 78)], 3.5) + shine([(122, 88), (126, 80), (134, 78)], 3.5)


def x_lips():
    up = [(36, 100), (60, 78), (84, 76), (100, 88), (116, 76), (140, 78), (164, 100), (100, 103)]
    lo = [(36, 100), (100, 105), (164, 100), (142, 124), (100, 136), (58, 124)]
    return shape(up, P["cherry"], op=0.8) + shape(lo, P["red"], op=0.75) + shine([(64, 116), (84, 124), (100, 125)], 4, 0.6)


def x_pearl_string():
    pts = [(20 + i * 4, 100 + 30 * math.sin(i / 7)) for i in range(41)]
    return pearls_along(pts, 6, 12) + fancy_bow(100, 70, 0.9, P["baby"], w=1.8)


# =============================================================== RETRO
def r_disco():
    hp = heart_pts(100, 100, 5.2, 60)
    d = smooth(hp, closed=True)
    cp = clip(d)
    tiles = ""
    cols = [P["baby"], P["blush"], P["pink"], P["white"], "#E9A6B8", P["silver"], P["lilac"]]
    for i in range(18):
        for j in range(18):
            x, y = 18 + i * 9.4, 14 + j * 9.4
            tiles += f'<rect x="{x:.1f}" y="{y:.1f}" width="8.6" height="8.6" fill="{R.choice(cols)}"/>'
    o = f'<g clip-path="{cp}">{tiles}</g>' + line(d, INK, 2)
    o += shine([(56, 76), (64, 60), (80, 54)], 7, 0.7)
    return o + spk([(168, 40, 14), (30, 150, 9), (176, 140, 7)], P["white"], 2.4) + spk([(160, 70, 6), (40, 40, 7)])


def r_phone():
    base = [(48, 176), (152, 176), (140, 96), (60, 96)]
    o = shape(base, P["baby"], op=0.8)
    hs = [(30, 98), (36, 74), (60, 60), (100, 56), (140, 60), (164, 74), (170, 98), (150, 96), (140, 80), (100, 76), (60, 80), (50, 96)]
    o += shape(hs, P["pink"], op=0.85)
    o += shape(circ(100, 134, 28, 26), P["cream"], op=0.95)
    for k in range(10):
        a = math.radians(-60 + k * 30)
        if 6 <= k <= 7:
            continue
        o += f'<circle cx="{100+18*math.cos(a):.1f}" cy="{134+17*math.sin(a):.1f}" r="4" fill="{P["baby"]}" stroke="{INK}" stroke-width=".8"/>'
    o += heart(100, 134, 0.7, P["red"], w=1)
    cord = [(152, 150 + 6 * math.sin(i)) for i in range(1)]
    sp = [(154 + 4 * math.cos(t * 2.2) + t * 1.6, 150 + 10 * math.sin(t * 2.2) + t * 0.6) for t in [i * 0.3 for i in range(60)]]
    return o + line(smooth(sp), INK, 1.6, 0.7)


def r_cassette():
    o = shape(rrect(30, 56, 140, 92, 8), P["red"], op=0.75)
    o += shape(rrect(44, 66, 112, 40, 4), P["cream"], op=0.95)
    o += text(100, 84, "love mix", P["cherry"], 17, "Dancing Script", 700)
    o += line("M54,92 L146,92", P["pink"], 1.6, 0.8)
    o += shape(rrect(66, 110, 68, 22, 10), P["white"], op=0.9)
    for x in (82, 118):
        o += f'<circle cx="{x}" cy="121" r="8" fill="{P["choc"]}" opacity=".85"/><circle cx="{x}" cy="121" r="3" fill="#fff"/>'
    o += shape([(62, 148), (138, 148), (130, 136), (70, 136)], P["cherry"], curvy=False, op=0.7)
    return o + "".join(f'<circle cx="{x}" cy="{y}" r="2" fill="{P["gold"]}"/>' for x, y in [(38, 64), (162, 64), (38, 140), (162, 140)])


def r_vinyl():
    o = f'<circle cx="100" cy="100" r="78" fill="{P["black"]}" opacity=".92" filter="url(#wc)"/>'
    for r in range(30, 76, 5):
        o += f'<circle cx="100" cy="100" r="{r}" fill="none" stroke="#5A4E52" stroke-width=".8" opacity=".7"/>'
    o += line("M50,64 A62,62 0 0 1 86,40", "#FFFFFF", 4, 0.35)
    o += f'<circle cx="100" cy="100" r="26" fill="{P["pink"]}" filter="url(#wc)"/>' + heart(100, 100, 1.2, P["red"], w=1.2)
    return o + f'<circle cx="100" cy="100" r="2.4" fill="{P["black"]}"/>'


def r_polaroid():
    o = shape(rot([(40, 28), (160, 28), (160, 176), (40, 176)], 100, 100, -5), P["white"], "#B9AAA3", 2, 0.97, curvy=False)
    o += shape(rot([(52, 40), (148, 40), (148, 138), (52, 138)], 100, 100, -5), pat("gingham", P["blush"], P["pink"], 12), INK, 1.4, 0.8, curvy=False)
    o += heart(100, 90, 2.6, P["red"])
    o += f'<rect x="78" y="16" width="44" height="18" fill="{P["butter"]}" opacity=".75" transform="rotate(-10 100 25)"/>'
    return o + text(100, 162, "you &amp; me", P["burgundy"], 18, "Dancing Script", 700, -5)


def r_stamp():
    pts = []
    for side in range(4):
        for k in range(11):
            t = k / 11
            pts.append([(40 + 120 * t, 32), (160, 32 + 136 * t), (160 - 120 * t, 168), (40, 168 - 136 * t)][side])
    d = "M" + " ".join(f"{'A4,4 0 0 1 ' if i else ''}{x:.1f},{y:.1f}" for i, (x, y) in enumerate(pts)) + " Z"
    o = f'<path d="{d}" fill="#FFFFFF" stroke="#B9AAA3" stroke-width="1.6"/>'
    o += shape([(50, 42), (150, 42), (150, 158), (50, 158)], P["blush"], INK, 1.4, curvy=False, op=0.9)
    o += cherry_pair(98, 96, 0.55)
    return o + text(100, 148, "LOVE · 14¢", P["burgundy"], 11, "Montserrat", 800, 0, 1.5)


def r_boot():
    boot = [(70, 30), (122, 30), (124, 110), (132, 124), (168, 138), (180, 156), (172, 166), (110, 166), (100, 176), (82, 176), (78, 150), (66, 120), (64, 70)]
    o = shape(boot, P["pink"], op=0.8)
    o += shape([(66, 30), (126, 30), (124, 44), (68, 44)], P["baby"], curvy=False, op=0.9)
    for x, y in [(94, 70), (88, 100)]:
        o += heart(x, y, 1.1, P["red"], w=1.4)
    o += line(smooth([(72, 56), (110, 50), (120, 86), (100, 130), (76, 130)]), P["white"], 1.8, 0.8)
    o += shape([(82, 166), (100, 166), (100, 186), (80, 186)], P["choc"], curvy=False, op=0.85)
    return o + spk([(150, 40, 9), (160, 92, 6)])


def r_camera():
    o = shape(rrect(32, 70, 136, 88, 12), P["baby"], op=0.8) + shape(rrect(32, 70, 136, 22, 10), P["cream"], op=0.9)
    o += shape(circ(100, 118, 32, 32), P["black"], op=0.85) + shape(circ(100, 118, 20, 20), "#5A6E86", op=0.8)
    o += shine([(90, 108), (96, 103)], 3.5) + shape(rrect(130, 60, 24, 12, 3), P["red"], op=0.8)
    return o + heart(54, 82, 0.7, P["red"], w=1) + shape(rrect(44, 100, 22, 14, 3), P["white"], op=0.9)


# =============================================================== LETTERS
def wax(cx, cy, r, c):
    pts = [(cx + (r + R.uniform(-2.5, 2.5)) * math.cos(a), cy + (r + R.uniform(-2.5, 2.5)) * math.sin(a)) for a in [i / 16 * 2 * math.pi for i in range(16)]]
    return shape(pts, c, c, 1.4, 0.9) + heart(cx, cy, r * 0.045, c, P["white"], 1.6, op=0.2)


def l_envelope():
    o = shape([(28, 58), (172, 58), (172, 150), (28, 150)], P["cream"], curvy=False, op=0.9)
    o += line(poly(J([(28, 58), (100, 112), (172, 58)], 0.6))[:-2], INK, W)
    o += line("M28,150 L84,106 M172,150 L116,106", INK, 1.5, 0.8)
    return o + wax(100, 110, 16, P["cherry"])


def l_open():
    o = shape([(28, 92), (172, 92), (172, 172), (28, 172)], P["baby"], curvy=False)
    o += shape([(44, 40), (156, 40), (156, 140), (44, 140)], P["white"], curvy=False, op=0.97)
    o += text(100, 70, "my love,", P["cherry"], 18, "Dancing Script", 700)
    for y in (86, 100, 114):
        o += squiggle(60, y, 140, y, P["baby"], amp=1.4, waves=6, w=1.6)
    o += shape([(28, 92), (100, 138), (172, 92), (172, 172), (28, 172)], P["pink"], curvy=False, op=0.85)
    return o + heart(72, 26, 1.1, P["red"], w=1.6, deg=-15) + heart(128, 20, 0.8, P["baby"], w=1.4, deg=12)


def l_stack():
    o = ""
    for i, (c, d) in enumerate([(P["blush"], -10), (P["cream"], 6), (P["baby"], -2)]):
        o += shape(rot([(36, 64 + i * 14), (164, 64 + i * 14), (164, 140 + i * 14), (36, 140 + i * 14)], 100, 110, d), c, curvy=False, op=0.92)
    o += line("M100,90 L100,178", P["red"], 6, 0.85) + line("M38,124 L162,124", P["red"], 6, 0.85)
    return o + fancy_bow(100, 124, 0.9, P["red"], w=1.8)


def l_note():
    o = shape(rot([(40, 48), (160, 48), (160, 160), (40, 160)], 100, 100, 5), pat("gingham", P["white"], P["baby"], 10), curvy=False, op=0.9)
    o += shape(rot([(52, 60), (148, 60), (148, 148), (52, 148)], 100, 100, 5), P["white"], INK, 1.2, curvy=False, op=0.97)
    o += text(100, 100, "be mine?", P["cherry"], 24, "Dancing Script", 700, 5)
    return o + heart(100, 126, 1.3, P["red"], w=1.4) + f'<rect x="84" y="36" width="34" height="16" fill="{P["butter"]}" opacity=".8" transform="rotate(8 100 44)"/>'


def l_garland():
    pts = [(10, 50), (55, 80), (100, 90), (145, 80), (190, 50)]
    o = stroke(pts, INK, 1.6, 0.8)
    cols = [P["red"], P["baby"], pat("gingham", P["white"], P["red"], 8), P["pink"], P["cream"]]
    for i, t in enumerate([0.1, 0.3, 0.5, 0.7, 0.9]):
        x = 10 + 180 * t
        y = 50 + 40 * math.sin(math.pi * t) + 2
        o += heart(x, y + 22, 1.5, cols[i], w=1.8)
    return o


# =============================================================== FLORAL
def tulip(cx, cy, s, c, deg=0):
    p = [(0, 0), (-14, -8), (-17, -32), (-8, -26), (0, -38), (8, -26), (17, -32), (14, -8)]
    pts = rot([(cx + x * s, cy + y * s) for x, y in p], cx, cy, deg)
    return shape(pts, c, w=2, op=0.75) + line(poly(rot([(cx, cy - 26 * s), (cx, cy - 4 * s)], cx, cy, deg))[:-2], INK, 1.2, 0.5)


def leaf(x1, y1, x2, y2, wdt=12, c=None):
    mx, my = (x1 + x2) / 2, (y1 + y2) / 2
    dx, dy = x2 - x1, y2 - y1
    L = math.hypot(dx, dy)
    nx, ny = -dy / L * wdt, dx / L * wdt
    pts = [(x1, y1), (mx + nx, my + ny), (x2, y2), (mx - nx * 0.6, my - ny * 0.6)]
    return shape(pts, c or P["sage"], INK, 1.5, 0.75) + line(f"M{x1:.1f},{y1:.1f} L{x2:.1f},{y2:.1f}", P["leaf"], 1, 0.7)


def fl_tulip():
    o = stroke([(100, 192), (98, 130), (100, 88)], P["leaf"], 3.2)
    o += leaf(99, 178, 64, 118, 14) + leaf(101, 168, 140, 112, 12)
    return o + tulip(100, 92, 2.4, P["pink"])


def rose(cx, cy, r, c):
    o = shape(circ(cx, cy, r, r * 0.9), c, op=0.7)
    dark = "#8E1B2E"
    for k, (a0, rr) in enumerate([(3.4, 0.95), (0.2, 0.92), (1.9, 0.75), (4.6, 0.68), (0.9, 0.55), (2.8, 0.45)]):
        arc = [(cx + r * rr * math.cos(a0 + t / 8 * 2.0), cy + r * rr * 0.9 * math.sin(a0 + t / 8 * 2.0)) for t in range(9)]
        o += line(smooth(arc), dark, 1.8, 0.75)
    o += fill(circ(cx, cy - r * 0.05, r * 0.3, r * 0.25), dark, 0.35)
    sp = [(cx + q * math.cos(t), cy + q * math.sin(t) * 0.85) for t, q in [(i * 0.6, r * 0.05 + i * r * 0.025) for i in range(12)]]
    return o + line(smooth(sp), dark, 1.6, 0.8) + shine([(cx - r * 0.7, cy - r * 0.2), (cx - r * 0.5, cy - r * 0.6)], 3, 0.5)


def fl_rose():
    o = stroke([(100, 192), (104, 140), (100, 96)], P["leaf"], 3.2)
    o += leaf(102, 150, 146, 128, 12) + leaf(101, 166, 56, 150, 12)
    return o + rose(100, 72, 34, P["red"])


def fl_daisy():
    o = stroke([(100, 192), (96, 140), (100, 100)], P["leaf"], 3.2) + leaf(97, 160, 60, 132, 12)
    for i in range(14):
        p = rot([(100, 76), (93, 50), (100, 36), (107, 50)], 100, 76, i / 14 * 360)
        o += shape(p, P["white"], "#BFAFA7", 1.4, 0.97)
    return o + blob(100, 76, 14, 14, P["butter"], w=1.6, op=0.9)


def fl_wrapped():
    o = ""
    for x, y, d, c in [(70, 78, -20, P["red"]), (130, 76, 20, P["baby"]), (90, 60, -6, P["pink"]), (114, 58, 8, P["coral"]), (100, 84, 0, P["cherry"])]:
        o += line(f"M{x},{y+8} L100,150", P["leaf"], 2.4) + tulip(x, y, 1.5, c, d)
    o += shape([(54, 104), (146, 104), (110, 192), (90, 192)], P["cream"], curvy=False, op=0.95)
    for y in range(118, 180, 9):
        o += line(f"M{66+(y-104)*0.4:.0f},{y} L{134-(y-104)*0.4:.0f},{y}", "#B8A99A", 0.8, 0.6)
    o += text(100, 130, "LOVE TIMES", "#8E7F73", 8, "Montserrat", 800, 0, 1)
    return o + fancy_bow(100, 152, 0.9, P["red"], kind="gingham", c2=P["white"], w=1.8)


def fl_bouquet():
    o = ""
    for x, y, c in [(78, 70, P["baby"]), (122, 68, P["red"]), (100, 50, P["pink"]), (100, 86, P["cherry"])]:
        o += line(f"M{x},{y} L100,160", P["leaf"], 2.2)
    o += leaf(100, 110, 50, 88, 10) + leaf(100, 110, 152, 90, 10)
    for x, y, c in [(78, 70, P["baby"]), (122, 68, P["red"]), (100, 50, P["pink"]), (100, 86, P["cherry"])]:
        o += rose(x, y, 19, c)
    o += shape([(66, 116), (134, 116), (112, 190), (88, 190)], P["blush"], curvy=False, op=0.9)
    return o + fancy_bow(100, 140, 0.85, P["burgundy"], w=1.8)


def fl_heart_flower():
    o = stroke([(100, 192), (98, 140), (100, 108)], P["leaf"], 3.2) + leaf(99, 166, 140, 138, 12)
    for i in range(5):
        a = i * 72
        rr = math.radians(a - 90)
        o += heart(100 + 26 * math.cos(rr), 78 + 26 * math.sin(rr), 1.7, P["coral"] if i % 2 else P["pink"], w=1.8, deg=a)
    return o + blob(100, 78, 11, 11, P["butter"], w=1.6, op=0.9)


def fl_sprig():
    o = stroke([(60, 190), (90, 130), (110, 80), (140, 20)], P["leaf"], 2.6)
    for t, side in [(0.15, 1), (0.25, -1), (0.38, 1), (0.5, -1), (0.62, 1), (0.74, -1), (0.86, 1)]:
        x, y = 60 + 80 * t, 190 - 170 * t
        o += leaf(x, y, x + side * 30, y - 16, 8)
    for _ in range(9):
        t = R.uniform(0.1, 0.95)
        x, y = 60 + 80 * t + R.uniform(-14, 14), 190 - 170 * t + R.uniform(-6, 6)
        o += blob(x, y, 4.2, 4.2, P["pink"], w=1, op=0.85)
    return o


def fl_butterfly():
    o = ""
    for flip in (1, -1):
        up = [(100, 100), (100 + flip * 30, 50), (100 + flip * 70, 46), (100 + flip * 70, 88), (100 + flip * 30, 104)]
        lo = [(100, 104), (100 + flip * 40, 112), (100 + flip * 54, 146), (100 + flip * 24, 156), (100 + flip * 6, 128)]
        o += shape(up, pat("dots", P["baby"], P["white"], 12), op=0.85) + shape(lo, P["pink"], op=0.8)
    o += shape(circ(100, 112, 5, 26), P["choc"], op=0.9)
    o += stroke([(98, 88), (90, 64), (82, 56)], INK, 1.4) + stroke([(102, 88), (110, 64), (118, 56)], INK, 1.4)
    return o + heart(82, 54, 0.4, P["red"], w=0.8) + heart(118, 54, 0.4, P["red"], w=0.8)


# =============================================================== MISC
def m_balloons():
    o = ""
    items = [(62, 68, 2.7, P["red"]), (138, 62, 2.7, pat("gingham", P["blush"], P["pink"], 10)), (100, 44, 2.9, P["baby"])]
    for cx, cy, s, c in items:
        o += stroke([(cx, cy + 40), ((cx + 100) / 2, (cy + 185) / 2 + 8), (100, 185)], INK, 1.3, 0.8)
    for cx, cy, s, c in items:
        o += heart(cx, cy, s, c) + shine([(cx - 26, cy - 14), (cx - 22, cy - 26), (cx - 12, cy - 30)], 3)
    return o + fancy_bow(100, 180, 0.7, P["red"], w=1.6)


def m_cupid_arrow():
    o = stroke([(22, 112), (100, 100), (156, 92)], P["gold"], 3.2)
    o += heart(170, 90, 1.7, P["red"], deg=90)
    for k in range(3):
        x = 28 + k * 10
        o += shape([(x, 111), (x - 12, 92), (x - 3, 92), (x + 6, 109)], P["baby"], INK, 1.3, 0.85)
        o += shape([(x, 113), (x - 9, 130), (x, 130), (x + 7, 114)], P["baby"], INK, 1.3, 0.85)
    return o


def m_heart_arrow():
    o = line("M28,168 L172,40", P["gold"], 3.4)
    o += heart(100, 104, 4.2, P["red"], deg=-8)
    o += line("M104,100 L172,40", P["gold"], 3.4) + f'<path d="M172,40 L156,44 L167,55 Z" fill="{P["gold"]}"/>'
    for k in range(3):
        o += line(f"M{36-k*6},{160+k*5} l-12,-10 M{36-k*6},{160+k*5} l2,-16", P["baby"], 2.6)
    return o


def m_gift():
    o = shape([(42, 92), (158, 92), (158, 178), (42, 178)], pat("gingham", P["white"], P["red"], 13), curvy=False, op=0.9)
    o += shape([(36, 74), (164, 74), (164, 96), (36, 96)], pat("gingham", P["white"], P["red"], 13), curvy=False, op=0.95)
    o += f'<rect x="92" y="74" width="16" height="104" fill="{P["baby"]}" opacity=".95" filter="url(#wc)"/>'
    return o + fancy_bow(100, 72, 1.3, P["baby"], w=2)


def m_ladybug():
    o = shape(circ(100, 112, 52, 46), P["red"], op=0.8)
    o += line("M100,70 L100,156", INK, 2)
    for x, y in [(78, 96), (122, 96), (74, 130), (126, 130), (100, 146)]:
        o += heart(x, y, 0.75, P["burgundy"], w=0.8, op=0.95)
    o += shape(circ(100, 68, 22, 16), P["black"], op=0.9)
    o += stroke([(92, 56), (84, 36), (76, 28)], INK, 1.6) + stroke([(108, 56), (116, 36), (124, 28)], INK, 1.6)
    o += heart(74, 26, 0.55, P["pink"], w=1) + heart(126, 26, 0.55, P["pink"], w=1)
    return o + shine([(66, 96), (72, 82), (82, 74)], 4, 0.6)


def m_candles():
    o = ""
    for x, h, c in [(80, 100, P["baby"]), (120, 84, P["red"])]:
        top = 170 - h
        o += shape([(x - 9, 170), (x + 9, 170), (x + 7, top), (x - 7, top)], c, curvy=False, op=0.8)
        o += line(f"M{x},{top} L{x},{top-8}", INK, 1.2)
        o += shape([(x, top - 32), (x - 7, top - 16), (x, top - 6), (x + 7, top - 16)], P["butter"], P["coral"], 1.2, 0.9)
    o += shape([(56, 168), (144, 168), (150, 182), (50, 182)], P["gold"], curvy=False, op=0.75)
    return o + spk([(150, 50, 7), (50, 70, 6)])


def m_potion():
    body = circ(100, 132, 46, 44)
    o = fill(body, P["blush"], 0.55)
    liq = [(56, 134), (76, 128), (100, 136), (124, 128), (144, 134), (138, 160), (100, 176), (62, 160)]
    o += fill(liq, P["pink"], 0.8) + outline(body, INK, W)
    o += shape([(88, 88), (112, 88), (112, 62), (88, 62)], P["blush"], curvy=False, op=0.6)
    o += shape([(85, 62), (115, 62), (112, 42), (88, 42)], "#C9A27A", curvy=False, op=0.9)
    o += shape(rrect(70, 112, 60, 26, 4), P["cream"], op=0.95) + text(100, 130, "love potion", P["cherry"], 13, "Dancing Script", 700)
    for x, y, s in [(84, 104, 0.45), (112, 98, 0.6), (100, 28, 0.8), (120, 16, 0.5)]:
        o += heart(x, y, s, P["baby"], w=1.2)
    return o + shine([(64, 116), (68, 102), (78, 94)], 4)


def m_lock():
    o = line(smooth(J([(70, 96), (70, 56), (100, 32), (130, 56), (130, 96)], 0.5)), "#8F7240", 7) + line(smooth([(70, 96), (70, 56), (100, 32), (130, 56), (130, 96)]), P["gold"], 4)
    o += heart(100, 122, 4, P["red"]) + shine([(70, 104), (74, 94), (84, 90)], 3.5)
    return o + f'<circle cx="100" cy="114" r="7" fill="{INK}"/><path d="M96,116 L104,116 L102,134 L98,134 Z" fill="{INK}"/>'


def m_key():
    o = heart(58, 66, 2.6, P["gold"], op=0.75) + heart(58, 64, 1.1, P["white"], P["gold"], 1.2, op=1)
    o += shape([(78, 88), (166, 160), (158, 168), (72, 96)], P["gold"], curvy=False, op=0.75)
    o += shape([(142, 142), (130, 156), (138, 164), (150, 150)], P["gold"], curvy=False, op=0.75)
    o += shape([(126, 128), (116, 140), (122, 146), (132, 134)], P["gold"], curvy=False, op=0.75)
    return o + fancy_bow(58, 102, 0.6, P["red"], kind="gingham", c2=P["white"], w=1.5)


def m_wreath():
    o = ""
    for i in range(16):
        a = i / 16 * 2 * math.pi
        x, y = 100 + 60 * math.cos(a), 98 + 60 * math.sin(a)
        o += leaf(x, y, x + 22 * math.cos(a + 1.9), y + 22 * math.sin(a + 1.9), 7)
    for i in range(10):
        a = i / 10 * 2 * math.pi + 0.3
        o += heart(100 + 60 * math.cos(a), 98 + 60 * math.sin(a), 1.0, [P["red"], P["baby"], P["pink"]][i % 3], w=1.4, deg=math.degrees(a) + 90)
    return o + fancy_bow(100, 160, 1.0, P["red"], kind="gingham", c2=P["white"], w=1.8)


def m_mailbox():
    o = shape([(98, 196), (106, 196), (106, 120), (98, 120)], P["choc"], curvy=False, op=0.85)
    o += shape([(40, 120), (40, 80), (60, 56), (140, 56), (160, 80), (160, 120)], P["red"], op=0.8)
    o += shape([(40, 80), (60, 56), (80, 80), (80, 120), (40, 120)], P["cherry"], op=0.7)
    o += shape([(160, 64), (166, 64), (166, 100), (160, 100)], P["gold"], curvy=False, op=0.9)
    o += shape([(150, 64), (172, 64), (172, 76), (150, 76)], P["gold"], curvy=False, op=0.9)
    o += shape(rot([(70, 52), (110, 52), (110, 78), (70, 78)], 90, 65, -12), P["cream"], curvy=False, op=0.95)
    return o + heart(90, 64, 0.7, P["red"], w=1) + heart(120, 98, 1.4, P["baby"], w=1.6)


ILLUS = [
    ("heart_red", h_red), ("heart_gingham", h_gingham), ("heart_polka_dot", h_dots), ("heart_striped", h_stripes),
    ("heart_checkered", h_checker), ("heart_pearls", h_pearls), ("heart_doily", h_doily), ("heart_glossy", h_glossy),
    ("heart_happy_face", h_face), ("heart_wings", h_winged), ("heart_cluster", h_cluster), ("heart_dots_bow", h_lace_bow),
    ("bow_satin_pink", b_satin), ("bow_gingham", b_gingham), ("bow_polka_dot", b_dots), ("bow_pearls", b_pearls),
    ("cherries", f_cherries), ("cherries_bow", f_cherries_bow), ("strawberry", f_strawberry), ("strawberry_chocolate", f_choc_strawberry),
    ("vintage_heart_cake_pink", s_cake_pink), ("vintage_heart_cake_red", s_cake_red), ("tiered_cake", s_cake_tier),
    ("cupcake", s_cupcake), ("heart_cookie", s_cookie), ("heart_donut", s_donut), ("macarons", s_macarons),
    ("candy_heart_be_mine", candy("BE MINE", P["baby"], 16)), ("candy_heart_xoxo", candy("XOXO", P["butter"], 21)),
    ("candy_heart_love", candy("LOVE", P["sage"], 23)), ("candy_heart_cutie", candy("CUTIE", P["lilac"], 20)),
    ("candy_heart_hugs", candy("HUGS", P["sky"], 22)), ("lollipop", s_lollipop), ("chocolate_box", s_chocbox),
    ("candy_jar", s_candy_jar), ("heart_pizza", s_pizza),
    ("coupe_cherry", d_coupe), ("cheers", d_cheers), ("latte_mug", d_latte), ("strawberry_milk", d_milk), ("teacup", d_teacup),
    ("lipstick", x_lipstick), ("perfume", x_perfume), ("compact_mirror", x_compact), ("pearl_locket", x_locket),
    ("ring", x_ring), ("heart_sunglasses", x_glasses), ("lips", x_lips), ("pearl_strand", x_pearl_string),
    ("disco_heart", r_disco), ("rotary_phone", r_phone), ("cassette", r_cassette), ("vinyl_record", r_vinyl),
    ("polaroid", r_polaroid), ("love_stamp", r_stamp), ("cowgirl_boot", r_boot), ("camera", r_camera),
    ("envelope_wax_seal", l_envelope), ("love_letter", l_open), ("letter_stack", l_stack), ("love_note", l_note),
    ("heart_garland", l_garland),
    ("tulip", fl_tulip), ("rose", fl_rose), ("daisy", fl_daisy), ("tulips_wrapped", fl_wrapped), ("rose_bouquet", fl_bouquet),
    ("heart_flower", fl_heart_flower), ("berry_sprig", fl_sprig), ("butterfly", fl_butterfly),
    ("heart_balloons", m_balloons), ("cupid_arrow", m_cupid_arrow), ("heart_arrow", m_heart_arrow), ("gift_box", m_gift),
    ("love_bug", m_ladybug), ("candles", m_candles), ("love_potion", m_potion), ("heart_padlock", m_lock),
    ("heart_key", m_key), ("heart_wreath", m_wreath),
]
