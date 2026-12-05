"""Cute critter Valentines in coloured pencil (200x200)."""
import math

from cute_core import (P, INK, W, R, shape, dshape, oval, line, heart, spark, dot, cheek, fill, pen, text, mix, heart_pts,
                       circ, rot, rrect, smooth, D)

HX, HY = 100, 84  # head centre


def eyes(kind="dot", y=86, dx=16):
    o = ""
    for sx in (-1, 1):
        x = HX + sx * dx
        if kind == "happy":
            o += pen(f"M{x-4.5},{y+1} Q{x},{y-5} {x+4.5},{y+1}", INK, 2.4, 1)
        else:
            o += dot(x, y, 4.4, "#2E2422") + dot(x - 1.4, y - 1.6, 1.4, "#FFFFFF")
    return o


def mouth(y=100, kind="w"):
    if kind == "w":
        return pen(f"M{HX-6},{y} Q{HX-3},{y+4} {HX},{y} Q{HX+3},{y+4} {HX+6},{y}", INK, 1.8, 1)
    if kind == "smile":
        return pen(f"M{HX-7},{y} Q{HX},{y+7} {HX+7},{y}", INK, 1.9, 1)
    return ""


def face(y=86, nose="#5A3B33", kind="dot", nose_r=(4.2, 3.2), mouth_kind="w", cheeks=True):
    o = eyes(kind, y)
    if cheeks:
        o += cheek(HX - 27, y + 11) + cheek(HX + 27, y + 11)
    if nose:
        o += oval(HX, y + 9, *nose_r, nose, 1.2, shade=False)
    return o + mouth(y + 14, mouth_kind)


def head_base(c, rx=46, ry=40):
    return oval(HX, HY, rx, ry, c)


def body_base(c, belly=None):
    o = oval(80, 176, 14, 9, c) + oval(120, 176, 14, 9, c)
    o += shape([(66, 150), (70, 124), (100, 112), (130, 124), (134, 150), (124, 176), (76, 176)], c)
    if belly:
        o += oval(100, 152, 20, 18, belly, 1.4)
    return o


def arms(c, prop):
    if prop in ("heart", "letter", "bouquet", "cupcake", "choc"):
        return oval(84, 146, 10, 8, c, deg=-30) + oval(116, 146, 10, 8, c, deg=30)
    if prop == "balloon":
        return oval(72, 144, 8, 12, c, deg=15) + oval(126, 128, 9, 8, c, deg=-30)
    return oval(72, 144, 8, 12, c, deg=15) + oval(128, 144, 8, 12, c, deg=-15)


def prop_draw(prop):
    if prop == "heart":
        return heart(100, 132, 1.55, P["red"]) + line([(86, 128), (88, 122)], "#FFFFFF", 2.4, op=0.8)
    if prop == "letter":
        o = shape([(74, 124), (126, 124), (126, 158), (74, 158)], P["cream"], curvy=False)
        return o + line([(74, 124), (100, 144), (126, 124)], mix(P["cream"], INK, .6), 1.6, False) + heart(100, 142, 0.45, P["red"], 1.2)
    if prop == "bouquet":
        o = ""
        for x, c, d in [(86, P["pink"], -18), (100, P["red"], 0), (114, P["lilac"], 18)]:
            o += line([(100, 152), (x, 128)], P["leaf"], 2.2)
            o += tulip(x, 128, 0.62, c, d)
        return o + shape([(82, 134), (118, 134), (108, 164), (92, 164)], P["butter"], curvy=False)
    if prop == "balloon":
        return line([(126, 128), (140, 80), (148, 50)], INK, 1.3) + heart(150, 36, 1.5, P["pink"]) + line([(136, 30), (138, 24)], "#FFFFFF", 2.4, op=.8)
    if prop == "cupcake":
        o = shape([(84, 136), (116, 136), (112, 160), (88, 160)], P["sky"], curvy=False)
        o += shape([(80, 138), (84, 124), (100, 116), (116, 124), (120, 138)], P["blush"])
        return o + oval(100, 112, 5, 5, P["red"], 1.4)
    if prop == "choc":
        return heart(100, 134, 1.6, P["rose"]) + heart(100, 135, 1.1, P["pink"], 1.4) + oval(100, 132, 4, 4, P["choc"], 1.2)
    return ""


def tulip(cx, cy, s, c, deg=0):
    p = [(0, 0), (-12, -6), (-14, -26), (-6, -20), (0, -30), (6, -20), (14, -26), (12, -6)]
    return shape(rot([(cx + x * s, cy + y * s) for x, y in p], cx, cy, deg), c, 1.6)


# ----------------------------------------------------------------- species: (behind, head, front) layers
def bear(c=P["bear"]):
    behind = oval(62, 52, 14, 14, c) + oval(138, 52, 14, 14, c) + oval(62, 53, 7, 7, P["tan"], 1.2) + oval(138, 53, 7, 7, P["tan"], 1.2)
    head = head_base(c) + oval(100, 100, 16, 12, P["tan"], 1.4) + face(84, "#4A2F27")
    return c, P["tan"], behind, head


def bunny(c=P["bunny"]):
    behind = ""
    for sx, d in ((-1, -10), (1, 10)):
        behind += oval(100 + sx * 20, 34, 11, 30, c, deg=d) + oval(100 + sx * 20, 36, 5.5, 22, P["pink"], 1.2, deg=d)
    head = head_base(c) + face(86, P["pink"], nose_r=(3.6, 2.8))
    return c, P["white"], behind, head


def kitty(c=P["ginger"]):
    behind = ""
    for sx in (-1, 1):
        behind += shape([(100 + sx * 44, 70), (100 + sx * 40, 34), (100 + sx * 16, 52)], c, curvy=False)
        behind += shape([(100 + sx * 38, 62), (100 + sx * 37, 44), (100 + sx * 24, 54)], P["pink"], 1.2, curvy=False)
    head = head_base(c)
    for dx in (-8, 0, 8):
        head += line([(100 + dx, 46), (100 + dx * 1.1, 56)], mix(c, INK, .45), 2.2)
    head += oval(100, 100, 14, 9, P["cream"], 1.2, shade=False)
    for sx in (-1, 1):
        head += line([(100 + sx * 30, 98), (100 + sx * 48, 94)], INK, 1.2) + line([(100 + sx * 30, 103), (100 + sx * 48, 105)], INK, 1.2)
    head += face(84, P["rose"], nose_r=(3.4, 2.6))
    return c, P["cream"], behind, head


def fox(c=P["fox"]):
    behind = shape([(130, 168), (166, 150), (186, 120), (176, 96), (160, 126), (136, 140)], c)
    behind += shape([(176, 96), (186, 120), (178, 116), (168, 108)], P["white"], 1.2)
    for sx in (-1, 1):
        behind += shape([(100 + sx * 44, 72), (100 + sx * 46, 26), (100 + sx * 14, 50)], c, curvy=False)
        behind += shape([(100 + sx * 45, 36), (100 + sx * 46, 26), (100 + sx * 38, 32)], P["choc"], 1.2, curvy=False)
    head = head_base(c)
    head += shape([(56, 92), (80, 88), (100, 100), (120, 88), (144, 92), (130, 116), (100, 124), (70, 116)], P["white"], 1.4)
    head += face(84, "#3A2A26")
    return c, P["white"], behind, head


def frog(c=P["frog"]):
    behind = ""
    head = oval(HX, 90, 52, 34, c)
    for sx in (-1, 1):
        head += oval(100 + sx * 24, 58, 15, 14, c) + oval(100 + sx * 24, 58, 9, 9, P["white"], 1.2, shade=False)
        head += dot(100 + sx * 24, 59, 4.6, "#2E2422") + dot(100 + sx * 24 - 1.5, 57.4, 1.5, "#FFF")
    head += cheek(68, 98, 7) + cheek(132, 98, 7) + pen("M84,98 Q100,112 116,98", INK, 2, 1)
    return c, "#DDE9B0", behind, head


def duck(c=P["duck"]):
    behind = ""
    head = head_base(c, 44, 40)
    head += line([(98, 46), (94, 34), (102, 30)], mix(c, INK, .5), 2.4) + line([(104, 46), (108, 36)], mix(c, INK, .5), 2.4)
    head += eyes("dot", 82, 17) + cheek(70, 96) + cheek(130, 96)
    head += oval(100, 98, 15, 7, P["beak"], 1.6) + line([(88, 98), (112, 98)], mix(P["beak"], INK, .5), 1.2)
    return c, None, behind, head


def piggy(c=P["pig"]):
    behind = ""
    for sx in (-1, 1):
        behind += shape([(100 + sx * 22, 50), (100 + sx * 46, 40), (100 + sx * 40, 72)], c)
    head = head_base(c) + eyes("dot", 82)
    head += cheek(72, 96) + cheek(128, 96)
    head += oval(100, 98, 14, 10, mix(c, P["rose"], .3), 1.6) + oval(95, 98, 2.4, 3.2, mix(c, INK, .55), 0.8, shade=False) + oval(105, 98, 2.4, 3.2, mix(c, INK, .55), 0.8, shade=False)
    head += mouth(113, "smile")
    return c, None, behind, head


def mouse(c=P["grey"]):
    behind = line([(130, 170), (160, 172), (172, 156), (160, 146)], mix(c, INK, .3), 2.4)
    for sx in (-1, 1):
        behind += oval(100 + sx * 40, 50, 22, 22, c) + oval(100 + sx * 40, 51, 13, 13, P["pink"], 1.2)
    head = head_base(c, 44, 38)
    for sx in (-1, 1):
        head += line([(100 + sx * 22, 98), (100 + sx * 42, 94)], INK, 1.1) + line([(100 + sx * 22, 102), (100 + sx * 42, 104)], INK, 1.1)
    head += face(84, P["pink"], nose_r=(3.4, 2.8))
    return c, P["white"], behind, head


def panda(c=P["white"]):
    behind = oval(62, 52, 14, 14, P["black"]) + oval(138, 52, 14, 14, P["black"])
    head = head_base(c)
    for sx in (-1, 1):
        head += oval(100 + sx * 17, 86, 9, 12, P["black"], 1, deg=sx * -30)
        head += dot(100 + sx * 16, 85, 3.6, "#FFFFFF") + dot(100 + sx * 16, 85, 2.2, "#2E2422")
    head += cheek(70, 100) + cheek(130, 100) + oval(100, 97, 4.4, 3.2, "#2E2422", 1, shade=False) + mouth(104)
    return c, None, behind, head


def lamb(c=P["cream"]):
    behind = oval(50, 92, 15, 7, P["tan"], deg=25) + oval(150, 92, 15, 7, P["tan"], deg=-25)
    wool = []
    for i in range(16):
        a = i * 2 * math.pi / 16
        wool.append((100 + 40 * math.cos(a), 84 + 36 * math.sin(a)))
    head = ""
    for x, y in wool:
        head += oval(x, y, 12, 11, P["white"], 1.4)
    head += oval(100, 84, 40, 36, P["white"], 0, shade=False)
    head += oval(100, 92, 27, 25, P["tan"]) + oval(100, 62, 16, 10, P["white"], 1.2)
    head += face(90, "#7A5244", nose_r=(3.6, 2.8))
    return P["white"], None, behind, head


def penguin(c=P["navy"]):
    behind = ""
    head = head_base(c)
    head += dshape(f"M100,62 C84,46 58,58 62,82 C64,100 84,114 100,122 C116,114 136,100 138,82 C142,58 116,46 100,62 Z", P["white"], 1.4)
    head += eyes("dot", 86, 15) + cheek(72, 100) + cheek(128, 100)
    head += shape([(92, 96), (108, 96), (100, 106)], P["beak"], 1.4, curvy=False)
    return c, P["white"], behind, head


def hedgehog(c=P["tan"]):
    behind = ""
    pts = []
    for i in range(29):
        a = math.radians(160 + i * 220 / 28)
        r = 62 if i % 2 == 0 else 48
        pts.append((100 + r * math.cos(a), 100 + r * math.sin(a)))
    behind += shape(pts, P["brown"], curvy=False)
    behind += oval(62, 58, 9, 9, c) + oval(138, 58, 9, 9, c)
    head = head_base(c, 42, 36) + face(86, "#2E2422", nose_r=(4.4, 3.4))
    return c, None, behind, head


def puppy(c=P["white"]):
    behind = ""
    head = head_base(c) + oval(118, 78, 14, 12, P["tan"], 1.2)
    for sx, d in ((-1, 20), (1, -20)):
        head += oval(100 + sx * 46, 92, 12, 26, P["bear"], deg=d)
    head += face(86, "#2E2422", nose_r=(5, 3.8))
    return c, None, behind, head


def owl(c="#B39177"):
    behind = ""
    head = oval(HX, 88, 50, 42, c)
    for sx in (-1, 1):
        head += shape([(100 + sx * 30, 54), (100 + sx * 46, 34), (100 + sx * 46, 62)], c, curvy=False)
        head += oval(100 + sx * 20, 86, 15, 15, P["cream"], 1.4, shade=False)
        head += dot(100 + sx * 20, 87, 6, "#2E2422") + dot(100 + sx * 20 - 2, 85, 2, "#FFF")
    head += shape([(94, 100), (106, 100), (100, 110)], P["beak"], 1.4, curvy=False) + cheek(66, 104) + cheek(134, 104)
    return c, P["cream"], behind, head


def raccoon(c=P["grey"]):
    behind = shape([(126, 168), (160, 160), (184, 132), (172, 116), (152, 140), (132, 150)], c)
    for k, (x, y) in enumerate([(166, 146), (176, 130)]):
        behind += line([(x - 6, y - 8), (x + 8, y + 4)], P["black"], 5)
    for sx in (-1, 1):
        behind += shape([(100 + sx * 42, 66), (100 + sx * 40, 34), (100 + sx * 16, 50)], c, curvy=False)
    head = head_base(c)
    head += dshape("M56,84 C64,70 88,74 100,84 C112,74 136,70 144,84 C136,98 112,96 100,92 C88,96 64,98 56,84 Z", "#5C5357", 1.2)
    head += oval(100, 104, 14, 10, P["white"], 1.2, shade=False)
    head += dot(84, 85, 4.4, "#1F1A1B") + dot(116, 85, 4.4, "#1F1A1B") + dot(82.6, 83.4, 1.4, "#FFF") + dot(114.6, 83.4, 1.4, "#FFF")
    head += oval(100, 98, 4.4, 3.2, "#2E2422", 1, shade=False) + mouth(106) + cheek(70, 102) + cheek(130, 102)
    return c, P["white"], behind, head


SPECIES = dict(bear=bear, bunny=bunny, kitty=kitty, fox=fox, frog=frog, duck=duck, piggy=piggy, mouse=mouse, panda=panda,
               lamb=lamb, penguin=penguin, hedgehog=hedgehog, puppy=puppy, owl=owl, raccoon=raccoon)
LIMB = dict(panda=P["black"], penguin=P["navy"], duck=P["duck"], lamb=P["white"])
FEET = dict(duck=P["beak"], penguin=P["beak"], panda=P["black"], lamb=P["tan"])


def critter_body(sp, prop):
    c, belly, behind, head = SPECIES[sp]()
    lc = LIMB.get(sp, c)
    o = behind
    o += oval(80, 176, 14, 9, FEET.get(sp, lc)) + oval(120, 176, 14, 9, FEET.get(sp, lc))
    o += shape([(66, 150), (70, 124), (100, 112), (130, 124), (134, 150), (124, 176), (76, 176)], P["navy"] if sp == "penguin" else c)
    if belly:
        o += oval(100, 154, 20, 17, belly, 1.4)
    o += head + prop_draw(prop) + arms(lc, prop)
    return o


def critter(sp, prop):
    def f():
        o = critter_body(sp, prop)
        R.seed(len(sp) * 3 + len(prop))
        o += spark(24 + R.uniform(0, 12), 40 + R.uniform(0, 20), 7) + spark(176, 168, 5, P["pink"])
        return o
    return f


def pair(a, b):
    def f():
        o = f'<g transform="translate(-6,34) scale(.62)">{critter_body(a, "none")}</g>'
        o += f'<g transform="translate(82,34) scale(.62)">{critter_body(b, "none")}</g>'
        return o + heart(100, 30, 1.5, P["red"]) + heart(74, 22, 0.6, P["pink"], 1.4, -15) + heart(128, 20, 0.7, P["pink"], 1.4, 15)
    return f


# ----------------------------------------------------------------- decor in the same style
def big_heart(c):
    return lambda: heart(100, 84, 4.4, c, 2.4) + line([(56, 70), (58, 56), (68, 48)], "#FFFFFF", 4, op=.7)


def heart_trio():
    return heart(66, 110, 2.2, P["pink"], deg=-15) + heart(134, 110, 2.2, P["lilac"], deg=15) + heart(100, 70, 2.8, P["red"])


def balloons():
    o = ""
    for x, y, c in [(66, 60, P["pink"]), (134, 56, P["red"]), (100, 36, P["lilac"])]:
        o += line([(x, y + 44), (100, 186)], INK, 1.3) + heart(x, y, 1.9, c)
    return o + shape([(90, 178), (100, 186), (110, 178), (110, 194), (100, 188), (90, 194)], P["butter"], 1.4)


def envelope():
    o = shape([(24, 58), (176, 58), (176, 152), (24, 152)], P["cream"], curvy=False)
    o += line([(24, 58), (100, 112), (176, 58)], mix(P["cream"], INK, .6), 2, False)
    return o + heart(100, 106, 1.3, P["red"]) + spark(170, 40, 9)


def tulip_bunch():
    o = ""
    for x, c, d in [(70, P["pink"], -20), (100, P["red"], 0), (130, P["lilac"], 20)]:
        o += line([(100, 160), (x, 70)], P["leaf"], 3)
        o += tulip(x, 70, 1.6, c, d)
    o += shape([(66, 120), (134, 120), (116, 190), (84, 190)], P["butter"], curvy=False)
    return o + heart(100, 150, 0.8, P["red"], 1.4)


def cupcake():
    o = shape([(64, 120), (136, 120), (126, 184), (74, 184)], P["sky"], curvy=False)
    for x in (82, 100, 118):
        o += line([(x, 124), (x - 2, 180)], mix(P["sky"], INK, .4), 1.4)
    o += shape([(56, 124), (62, 98), (84, 84), (100, 70), (116, 84), (138, 98), (144, 124)], P["blush"])
    return o + heart(100, 60, 1.3, P["red"]) + spark(40, 50, 8)


def cookie():
    o = heart(100, 84, 4.2, P["tan"], 2.2) + heart(100, 86, 3.4, P["pink"], 1.6)
    for x, y, c in [(80, 80, P["white"]), (112, 74, P["butter"]), (100, 108, P["white"]), (122, 96, P["lilac"])]:
        o += oval(x, y, 4, 2, c, 1, deg=30, shade=False)
    return o


def chocolate_box():
    o = heart(100, 82, 4.4, P["rose"]) + heart(100, 84, 3.4, P["choc"], 1.6)
    for x, y in [(80, 76), (100, 96), (120, 76), (100, 124), (84, 106), (116, 106)]:
        o += oval(x, y, 8, 8, "#8A5A45", 1.4)
    return o


def honey_pot():
    o = shape([(56, 80), (144, 80), (150, 140), (130, 180), (70, 180), (50, 140)], P["butter"])
    o += shape([(60, 66), (140, 66), (140, 84), (60, 84)], P["orange"], curvy=False)
    o += heart(100, 126, 1.6, P["red"]) + text(100, 162, "honey", 18, P["choc"], "Gochi Hand", 400)
    return o + line([(66, 84), (64, 104)], P["orange"], 6) + line([(120, 84), (122, 98)], P["orange"], 6)


def strawberry():
    pts = [(100, 182), (62, 148), (40, 102), (50, 70), (100, 58), (150, 70), (160, 102), (138, 148)]
    o = shape(pts, P["red"])
    for x, y in [(74, 96), (126, 96), (66, 124), (134, 124), (88, 150), (112, 150), (100, 112)]:
        o += oval(x, y, 2.4, 3.6, P["butter"], 0.6, shade=False)
    for a in (-60, -25, 15, 50):
        o += shape(rot([(92, 62), (100, 34), (108, 62)], 100, 62, a), P["leaf"], 1.4)
    return o


def cherries():
    o = line([(70, 120), (92, 64), (120, 36)], P["leaf"], 3.2) + line([(136, 124), (128, 70), (120, 36)], P["leaf"], 3.2)
    o += shape([(120, 36), (142, 22), (166, 28), (154, 44), (132, 44)], P["sage"], 1.6)
    return o + oval(66, 142, 28, 27, P["red"]) + oval(138, 146, 28, 27, P["rose"])


def love_jar():
    o = shape([(56, 60), (144, 60), (150, 180), (50, 180)], P["sky"])
    o += shape([(52, 44), (148, 44), (148, 62), (52, 62)], P["pink"], curvy=False)
    for x, y, c in [(78, 150, P["red"]), (118, 156, P["pink"]), (98, 124, P["lilac"]), (76, 104, P["pink"]), (122, 116, P["red"]), (100, 164, P["lilac"])]:
        o += heart(x, y, 0.8, c, 1.4, R.uniform(-25, 25))
    return o + text(100, 92, "love", 22, P["rose"], "Gochi Hand", 400)


def rainbow():
    o = ""
    for k, c in enumerate([P["pink"], P["orange"], P["butter"], P["sage"], P["sky"]]):
        r = 80 - k * 12
        o += pen(f"M{100-r},150 A{r},{r} 0 0 1 {100+r},150", c, 12, 0.95)
    o += oval(30, 154, 22, 14, P["white"]) + oval(170, 154, 22, 14, P["white"])
    return o + heart(100, 122, 1.0, P["red"])


def cloud_heart():
    o = ""
    for x, y, r in [(60, 110, 30), (100, 92, 38), (142, 108, 30), (82, 128, 26), (122, 130, 26)]:
        o += oval(x, y, r, r * 0.9, P["white"], 1.6)
    return o + heart(100, 108, 1.6, P["pink"]) + line([(70, 160), (66, 176)], P["sky"], 3) + line([(100, 166), (98, 184)], P["sky"], 3) + line([(130, 160), (128, 176)], P["sky"], 3)


def rose():
    o = line([(100, 196), (102, 120)], P["leaf"], 3)
    o += shape([(102, 160), (130, 142), (140, 150), (118, 164)], P["sage"], 1.4)
    o += oval(100, 92, 34, 30, P["red"])
    for k, (a0, rr) in enumerate([(3.4, 0.9), (0.2, 0.85), (1.9, 0.7), (4.6, 0.6), (0.9, 0.45)]):
        arc = [(100 + 34 * rr * math.cos(a0 + t / 8 * 2), 92 + 30 * rr * math.sin(a0 + t / 8 * 2)) for t in range(9)]
        o += pen(smooth(arc), "#9E2A3A", 1.8)
    return o


def love_letter_open():
    o = shape([(40, 90), (160, 90), (160, 176), (40, 176)], P["pink"], curvy=False)
    o += shape([(52, 36), (148, 36), (148, 140), (52, 140)], P["white"], curvy=False)
    o += text(100, 74, "I love", 22, P["rose"], "Gochi Hand", 400) + text(100, 100, "you!", 22, P["rose"], "Gochi Hand", 400)
    o += heart(100, 120, 0.8, P["red"], 1.4)
    return o + shape([(40, 90), (100, 140), (160, 90), (160, 176), (40, 176)], P["pink"], curvy=False)


def tiny_hearts():
    o = ""
    for i in range(9):
        a = i * 2 * math.pi / 9
        o += heart(100 + 64 * math.cos(a), 100 + 64 * math.sin(a), 0.7 + 0.2 * (i % 3), [P["red"], P["pink"], P["lilac"]][i % 3], 1.4, R.uniform(-20, 20))
    return o + heart(100, 92, 2, P["rose"])


SP_PROPS = [("bear", "heart"), ("bear", "balloon"), ("bunny", "bouquet"), ("bunny", "heart"), ("kitty", "letter"), ("kitty", "heart"),
            ("fox", "bouquet"), ("fox", "heart"), ("frog", "heart"), ("frog", "balloon"), ("duck", "letter"), ("duck", "heart"),
            ("piggy", "cupcake"), ("piggy", "heart"), ("mouse", "choc"), ("mouse", "heart"), ("panda", "heart"), ("panda", "balloon"),
            ("lamb", "heart"), ("lamb", "bouquet"), ("penguin", "letter"), ("penguin", "heart"), ("hedgehog", "heart"),
            ("hedgehog", "cupcake"), ("puppy", "heart"), ("puppy", "letter"), ("owl", "heart"), ("owl", "letter"),
            ("raccoon", "choc"), ("raccoon", "heart")]

ILLUS = [(f"{sp}_{pr}", critter(sp, pr)) for sp, pr in SP_PROPS]
ILLUS += [("bear_and_bunny", pair("bear", "bunny")), ("kitty_and_puppy", pair("kitty", "puppy")), ("frog_couple", pair("frog", "frog")),
          ("penguin_couple", pair("penguin", "penguin")), ("fox_and_raccoon", pair("fox", "raccoon")), ("duck_and_piggy", pair("duck", "piggy"))]
ILLUS += [("big_heart_red", big_heart(P["red"])), ("big_heart_pink", big_heart(P["pink"])), ("heart_trio", heart_trio),
          ("heart_balloons", balloons), ("envelope", envelope), ("tulip_bouquet", tulip_bunch), ("cupcake", cupcake),
          ("heart_cookie", cookie), ("chocolate_box", chocolate_box), ("honey_pot", honey_pot), ("strawberry", strawberry),
          ("cherries", cherries), ("love_jar", love_jar), ("rainbow", rainbow), ("heart_cloud", cloud_heart), ("rose", rose),
          ("love_note", love_letter_open), ("heart_ring", tiny_hearts)]
