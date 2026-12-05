"""Shop branding for MaridigitalshopCo: icon, big banners (evergreen + Christmas), mini banner."""
import base64
import os
import doodles as D

HERE = os.path.dirname(os.path.abspath(__file__))
CREAM, CHERRY, BLUSH, GOLD, FOREST, INK = "#FBF6EF", "#B3122E", "#F3C9CF", "#C9A45C", "#234A35", "#B3122E"
FONTS = ('<link href="https://fonts.googleapis.com/css2?family=Ms+Madi&family=Cormorant+Garamond:ital,wght@1,500'
         '&family=Montserrat:wght@500;600&display=block" rel="stylesheet">')


def t(x, y, s, fam, size, fill, extra="", anchor="middle"):
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-family="{fam}" font-size="{size}" fill="{fill}" {extra}>{s}</text>'


def script(x, y, s, size, fill=CHERRY, anchor="middle"):
    return t(x, y, s, "Ms Madi", size, fill, "", anchor)


def caps(x, y, s, size, fill=CHERRY, anchor="middle"):
    return t(x, y, s, "Montserrat", size, fill, 'font-weight="600"', anchor)


def img_uri(p):
    return "data:image/png;base64," + base64.b64encode(open(p, "rb").read()).decode()


def svg(w, h, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{w}" height="{h}" '
            f'viewBox="0 0 {w} {h}">{D.DEFS}<rect width="{w}" height="{h}" fill="{CREAM}"/>{D.paper(w, h)}{body}</svg>')


# ---------------------------------------------------------------- icon 500x500 (rendered @2x = 1000)
def icon():
    o = []
    o.append(D.scribble_frame(70, 70, 360, 360, GOLD, wobble=4, loops=False, sw=2))
    o.append(D.bow(250, 128, 1.05, INK, BLUSH, 2))
    o.append(script(250, 318, "Mari", 150))
    o.append(caps(250, 372, "DIGITAL SHOP CO.", 19))
    for x, y, r in [(118, 160, 11), (382, 170, 9), (128, 360, 7), (378, 340, 12)]:
        o.append(D.sparkle(x, y, r, GOLD, 1.8))
    return svg(500, 500, "".join(o))


# ---------------------------------------------------------------- big banner 1680x420 (@2x = 3360x840)
def banner(xmas=False):
    W, H = 1680, 420
    o = []
    cx = W / 2
    o.append(script(cx, 205, "Mari Digital Shop Co.", 128))
    o.append(D.squiggle(cx - 150, 238, cx + 150, 238, GOLD, amp=5, waves=4, w=1.8))
    sub = "CHRISTMAS CARD TEMPLATES  ·  EDIT IN CANVA  ·  INSTANT DOWNLOAD" if xmas else \
        "EDITABLE CANVA TEMPLATES  ·  CARDS  ·  INVITATIONS  ·  INSTANT DOWNLOAD"
    o.append(caps(cx, 284, sub, 17))
    o.append(t(cx, 326, "made with love in Portugal", "Cormorant Garamond", 26, FOREST, 'font-style="italic" font-weight="500"'))
    if xmas:
        # hanging ornaments left + right, gifts, candy cane
        for x, top, y, r, f in [(110, 0, 150, 34, BLUSH), (205, 0, 95, 24, "#9DBF8F"), (290, 0, 62, 18, BLUSH),
                                (1395, 0, 62, 18, BLUSH), (1480, 0, 100, 24, "#9DBF8F"), (1575, 0, 150, 34, BLUSH)]:
            o.append(D.ornament(x, y, r, INK, f, top))
        o.append(D.present(170, 290, 96, 76, INK, "#9DBF8F", "#C8102E"))
        o.append(D.present(282, 312, 70, 54, INK, BLUSH, "#C8102E"))
        o.append(D.candy_cane(380, 262, 1.4, INK))
        o.append(D.mug(1330, 300, 1.1, INK, BLUSH))
        o.append(D.holly(1480, 320, 1.3, FOREST, "#7FA36B", "#C8102E"))
    else:
        o.append(D.bow(250, 170, 1.9, INK, BLUSH, 2))
        o.append(D.bow(1430, 190, 1.5, INK, BLUSH, 2))
        o.append(D.curl(130, 300, 18, GOLD, 1.8))
        o.append(D.squiggle(1500, 330, 1620, 300, GOLD, amp=7, waves=2, w=1.8))
        o.append(D.squiggle(60, 110, 160, 80, GOLD, amp=6, waves=2, w=1.8))
    for x, y, r in [(470, 110, 13), (540, 330, 9), (1150, 100, 11), (1210, 320, 14), (95, 200, 8), (1600, 180, 10),
                    (650, 70, 7), (1040, 360, 7)]:
        o.append(D.sparkle(x, y, r, GOLD, 1.8))
    for x, y in [(600, 380), (1100, 60), (720, 360)]:
        o.append(D.asterisk(x, y, 8, GOLD))
    return svg(W, H, "".join(o))


# ---------------------------------------------------------------- mini banner 1200x160 (rendered @1)
def mini():
    W, H = 1200, 160
    o = [script(600, 92, "Mari Digital Shop Co.", 64),
         caps(600, 130, "EDITABLE CANVA TEMPLATES  ·  INSTANT DOWNLOAD", 13),
         D.bow(150, 70, 0.9, INK, BLUSH, 1.6), D.bow(1050, 70, 0.9, INK, BLUSH, 1.6)]
    for x, y, r in [(260, 50, 8), (940, 110, 8), (320, 120, 6), (880, 45, 6)]:
        o.append(D.sparkle(x, y, r, GOLD, 1.5))
    return svg(W, H, "".join(o))


JOBS = {"shop_icon": (icon(), 500, 500, 2), "banner_evergreen": (banner(False), 1680, 420, 2),
        "banner_christmas": (banner(True), 1680, 420, 2), "mini_banner": (mini(), 1200, 160, 1)}
if __name__ == "__main__":
    for n, (s, w, h, sc) in JOBS.items():
        open(os.path.join(HERE, n + ".html"), "w").write(
            f'<!DOCTYPE html><html><head><meta charset="utf-8">{FONTS}<style>html,body{{margin:0}}svg{{display:block}}</style>'
            f'</head><body data-w="{w}" data-h="{h}" data-s="{sc}">{s}</body></html>')
    print(list(JOBS))
