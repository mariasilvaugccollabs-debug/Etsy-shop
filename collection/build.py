"""Aesthetic Christmas photo card collection (5x7in = 480x672 px), front + back each, for PDF import into Canva.

Rules from the first card: every shape inside the page, each text line its own <text>, no letter-spacing,
photo areas are plain filled shapes.
"""
import os

W, H = 480, 672
HERE = os.path.dirname(os.path.abspath(__file__))


def txt(x, y, s, fam, size, fill, extra="", anchor="middle"):
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-family="{fam}" font-size="{size}" fill="{fill}" {extra}>{s}</text>'


def it(x, y, s, size, fill, anchor="start"):  # elegant italic serif
    return txt(x, y, s, "Cormorant Garamond", size, fill, 'font-style="italic" font-weight="500"', anchor)


def caps(x, y, s, fill, size=9, anchor="start"):
    return txt(x, y, s, "Montserrat", size, fill, 'font-weight="600"', anchor)


def rect(x, y, w, h, fill, rx=0, extra=""):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" {extra}/>'


def spark(x, y, r, c):
    q = r * 0.15
    return (f'<path d="M{x},{y-r} C{x+q},{y-q} {x+q},{y-q} {x+r},{y} C{x+q},{y+q} {x+q},{y+q} {x},{y+r} '
            f'C{x-q},{y+q} {x-q},{y+q} {x-r},{y} C{x-q},{y-q} {x-q},{y-q} {x},{y-r} Z" fill="{c}"/>')


def photo_label(x, y, fill, label="YOUR PHOTO"):
    return txt(x, y, label, "Montserrat", 10, fill, 'font-weight="600" opacity="0.65"')


# ================================================================ 1. The Holiday Issue (editorial magazine cover)
ISSUE = dict(ink="#FFFFFF", burg="#6B1E2E", cream="#F5EFE6", photo="#9A8A82", dark="#2B1B1B")


def issue_front(p):
    o = [rect(0, 0, W, H, p["photo"])]
    o.append(photo_label(240, 340, p["ink"], "YOUR FULL-BLEED PHOTO"))
    o.append(caps(240, 52, "HOLIDAY ISSUE  ·  NO. 26  ·  DECEMBER", p["ink"], 9, "middle"))
    o.append(txt(240, 128, "THE SMITHS", "Playfair Display", 70, p["ink"]))
    o.append(rect(40, 146, 400, 1, p["ink"]))
    o.append(it(40, 560, "Merry", 50, p["ink"]))
    o.append(it(40, 608, "Christmas", 50, p["ink"]))
    o.append(caps(40, 638, "A YEAR IN REVIEW  ·  LOVE FROM ALL OF US", p["ink"]))
    o.append(caps(440, 638, "2026", p["ink"], 9, "end"))
    return o


def issue_back(p):
    o = [rect(0, 0, W, H, p["cream"])]
    o.append(caps(40, 64, "IN THIS ISSUE", p["burg"]))
    o.append(caps(440, 64, "THE SMITHS · 2026", p["burg"], 9, "end"))
    o.append(rect(40, 76, 400, 1, p["burg"]))
    o.append(rect(40, 96, 232, 300, p["photo"]))
    o.append(rect(284, 96, 156, 144, p["photo"]))
    o.append(rect(284, 252, 156, 144, p["photo"]))
    for x, y in [(156, 250), (362, 172), (362, 328)]:
        o.append(photo_label(x, y, p["ink"], "PHOTO"))
    o.append(it(40, 448, "Our year, in a few pages", 34, p["burg"]))
    lines = ["Emma started school, James ran his first", "half-marathon and Max learned to say",
             "&#8220;cookie&#8221;. Thank you for being part of it."]
    for i, l in enumerate(lines):
        o.append(txt(40, 482 + i * 22, l, "Playfair Display", 14, p["dark"], "", "start"))
    o.append(rect(40, 572, 400, 1, p["burg"]))
    o.append(txt(40, 606, "The Smiths", "Playfair Display", 22, p["burg"], "", "start"))
    o.append(caps(440, 604, "EMMA · JAMES · LILY · MAX", p["burg"], 9, "end"))
    return o


# ================================================================ 2. Merry Little Christmas (film / photo-dump)
FILM = dict(paper="#F4EEE4", red="#A3182B", frame="#FFFFFF", photo="#DDD3C8", dark="#3A2A24", shadow="#E3D9CC")


def polaroid(x, y, w, h, rot, p, label="PHOTO", foot=34):
    cx, cy = x + w / 2, y + h / 2
    return [f'<g transform="rotate({rot} {cx} {cy})">',
            rect(x + 3, y + 4, w, h, p["shadow"]),
            rect(x, y, w, h, p["frame"]),
            rect(x + 12, y + 12, w - 24, h - 12 - foot, p["photo"]),
            photo_label(cx, y + (h - foot) / 2 + 6, p["dark"], label),
            '</g>']


def film_front(p):
    o = [rect(0, 0, W, H, p["paper"])]
    o += polaroid(50, 52, 236, 284, -4, p, "YOUR PHOTO")
    o += polaroid(212, 190, 222, 266, 5, p)
    o.append(it(42, 542, "merry little", 56, p["red"]))
    o.append(it(42, 596, "christmas", 56, p["red"]))
    o.append(caps(44, 634, "THE SMITHS  ·  WINTER 2026", p["dark"]))
    o.append(spark(404, 556, 16, p["red"]))
    o.append(spark(378, 596, 7, p["red"]))
    return o


def film_back(p):
    o = [rect(0, 0, W, H, p["paper"])]
    o += polaroid(36, 40, 196, 226, -3, p)
    o += polaroid(248, 48, 196, 226, 3, p)
    o += polaroid(36, 282, 196, 226, 2, p)
    o += polaroid(248, 288, 196, 226, -4, p)
    o.append(it(240, 568, "little moments, big love", 32, p["red"], "middle"))
    o.append(txt(240, 600, "love, The Smiths", "Playfair Display", 15, p["dark"], 'font-style="italic"'))
    o.append(caps(240, 628, "EMMA · JAMES · LILY · MAX", p["dark"], 9, "middle"))
    return o


# ================================================================ 3. Joyeux Noël (European quiet luxury)
NOEL = dict(ivory="#FAF7F2", green="#23392E", gold="#B08D57", photo="#E3DED6", dark="#23392E")


def noel_front(p):
    o = [rect(0, 0, W, H, p["ivory"])]
    o.append(rect(36, 36, 408, 452, p["photo"]))
    o.append(photo_label(240, 266, p["dark"]))
    o.append(it(240, 568, "Joyeux Noël", 64, p["green"], "middle"))
    o.append(rect(222, 590, 36, 1, p["gold"]))
    o.append(caps(240, 620, "WITH LOVE, THE SMITHS", p["green"], 9, "middle"))
    o.append(caps(240, 638, "MMXXVI", p["gold"], 9, "middle"))
    return o


def noel_back(p):
    o = [rect(0, 0, W, H, p["green"])]
    o.append(rect(36, 36, 200, 260, p["photo"]))
    o.append(rect(244, 36, 200, 260, p["photo"]))
    o.append(photo_label(136, 170, p["dark"], "PHOTO"))
    o.append(photo_label(344, 170, p["dark"], "PHOTO"))
    o.append(it(240, 380, "May your days be merry", 30, p["ivory"], "middle"))
    o.append(it(240, 414, "and your table always full.", 30, p["ivory"], "middle"))
    o.append(rect(222, 444, 36, 1, p["gold"]))
    o.append(txt(240, 500, "The Smiths", "Playfair Display", 30, p["ivory"]))
    o.append(caps(240, 528, "EMMA · JAMES · LILY · MAX", p["gold"], 9, "middle"))
    o.append(caps(240, 636, "SEASON&#8217;S GREETINGS  ·  2026", p["ivory"], 8, "middle"))
    return o


CARDS = {
    "holiday_issue": [issue_front(ISSUE), issue_back(ISSUE)],
    "merry_little_christmas": [film_front(FILM), film_back(FILM)],
    "joyeux_noel": [noel_front(NOEL), noel_back(NOEL)],
}


def page(o):
    return (f'<div class="pg"><svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
            + "\n".join(o) + '</svg></div>')


FONT_LINK = ('<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@1,500'
             '&family=Playfair+Display:ital@0;1&family=Montserrat:wght@600&display=block" rel="stylesheet">')

if __name__ == "__main__":
    for name, pages in CARDS.items():
        html = (f'<!DOCTYPE html><html><head><meta charset="utf-8">{FONT_LINK}<style>@page{{size:5in 7in;margin:0}}'
                f'html,body{{margin:0;padding:0}}.pg{{width:5in;height:7in;overflow:hidden;page-break-after:always}}'
                f'svg{{display:block}}</style></head><body>{"".join(page(p) for p in pages)}</body></html>')
        open(os.path.join(HERE, f"{name}.html"), "w").write(html)
    print("built", list(CARDS))
