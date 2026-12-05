"""Whimsical hand-drawn Christmas photo card collection (5x7 in = 480x672 units).

Each page = under-deco (opaque bg + doodles), photos, over-deco (doodles that sit on top of photos), live text.
Modes:
  preview -> everything as vector + sample photos   (PNG for the user / listing)
  canva   -> deco layers embedded as PNG images, photos as plain rects, text live   (PDF for Canva import)
"""
import base64
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "brand"))
import doodles as D  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
W, H = 480, 672
CHERRY, BLUSH, GOLD, FOREST, IVORY, SAGE = "#B3122E", "#F3C9CF", "#C9A45C", "#234A35", "#FBF6EF", "#9DBF8F"
FONTS = ('<link href="https://fonts.googleapis.com/css2?family=Dancing+Script:wght@500&family=Cormorant+Garamond:ital,wght@1,500'
         '&family=Montserrat:wght@600&display=block" rel="stylesheet">')


def T(x, y, s, fam, size, fill, extra="", anchor="middle"):
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-family="{fam}" font-size="{size}" fill="{fill}" {extra}>{s}</text>'


def script(x, y, s, size, fill=CHERRY, anchor="middle"):
    return T(x, y, s, "Dancing Script", size, fill, 'font-weight="500"', anchor)


def serif(x, y, s, size, fill=FOREST, anchor="middle"):
    return T(x, y, s, "Cormorant Garamond", size, fill, 'font-style="italic" font-weight="500"', anchor)


def caps(x, y, s, size, fill=CHERRY, anchor="middle"):
    return T(x, y, s, "Montserrat", size, fill, 'font-weight="600"', anchor)


def block(x, y0, lines, lh=1.3):
    """stacked centred lines with even spacing so Canva imports them as one tidy text box."""
    out, y = [], y0
    for i, (fn, txt, size, col) in enumerate(lines):
        if i:
            y += max(size * lh, 22) if fn is caps else size * lh
        out.append(fn(x, round(y, 1), txt, size, col))
    return out


def uri(path, mime="image/jpeg"):
    return f"data:{mime};base64," + base64.b64encode(open(path, "rb").read()).decode()


def stripes(c1, c2, w=24):
    """vertical candy stripes as ONE compound path, inside the page."""
    d = "".join(f"M{x},0 H{min(x + w, W)} V{H} H{x} Z " for x in range(0, W, 2 * w))
    return f'<rect width="{W}" height="{H}" fill="{c1}"/><path d="{d}" fill="{c2}"/>'


def linen(c):
    return (f'<rect width="{W}" height="{H}" fill="{c}"/>'
            f'<filter id="ln"><feTurbulence type="fractalNoise" baseFrequency="0.9 0.025" numOctaves="2" seed="3"/>'
            f'<feColorMatrix values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 0.10 0"/><feComposite in2="SourceGraphic" operator="in"/></filter>'
            f'<rect width="{W}" height="{H}" fill="#fff" filter="url(#ln)"/>')


# ====================================================================== 1. Merry Little Christmas (whimsical scribble)
def mlc_front():
    ph = [(62, 58, 356, 330, 10, "main.jpg")]
    under = [f'<rect width="{W}" height="{H}" fill="{IVORY}"/>', D.paper(W, H),
             D.scribble_frame(46, 42, 388, 362, GOLD, wobble=5, loops=True, sw=1.6)]
    over = [D.bow(240, 50, 1.15, CHERRY, BLUSH, 1.8)]
    for x, y, r in [(52, 455, 10), (430, 440, 8), (408, 616, 9), (70, 620, 7), (36, 230, 7), (446, 300, 9)]:
        under.append(D.sparkle(x, y, r, GOLD, 1.5))
    under += [D.asterisk(90, 420, 7, GOLD), D.asterisk(395, 470, 6, GOLD), D.dot(118, 455, 2.5, GOLD), D.dot(360, 430, 2, GOLD),
              D.ornament(440, 540, 15, CHERRY, BLUSH, 470), D.holly(52, 590, 0.75, FOREST, SAGE, "#C8102E")]
    text = block(240, 466, [(script, "Have yourself a", 34, CHERRY), (script, "merry little Christmas", 40, CHERRY),
                            (serif, "love, The Smiths", 22, FOREST), (caps, "2026", 10, GOLD)], 1.45)
    under.append(D.squiggle(180, 600, 300, 600, GOLD, amp=4, waves=4, w=1.4))
    return under, ph, over, text


def mlc_back():
    ph = [(50, 46, 380, 236, 10, "main.jpg"), (50, 298, 184, 150, 10, "b2.jpg"), (246, 298, 184, 150, 10, "b3.jpg")]
    under = [f'<rect width="{W}" height="{H}" fill="{IVORY}"/>', D.paper(W, H),
             D.scribble_frame(36, 34, 408, 428, GOLD, wobble=4, loops=True, sw=1.4)]
    over = [D.bow(52, 300, 0.6, CHERRY, BLUSH, 1.5)]
    for x, y, r in [(60, 520, 8), (420, 515, 9), (240, 650, 6), (446, 210, 7)]:
        under.append(D.sparkle(x, y, r, GOLD, 1.4))
    text = block(240, 512, [(serif, "Wishing you twinkling lights,", 22, CHERRY), (serif, "cosy nights and lots of love.", 22, CHERRY),
                            (script, "The Smiths", 42, CHERRY), (caps, "EMMA · JAMES · LILY · MAX", 9, FOREST)], 1.45)
    return under, ph, over, text


# ====================================================================== 2. 'Tis the Season (pink stripes, retro collage)
def tts_front():
    ph = [(78, 92, 324, 300, 6, "main.jpg")]
    under = [stripes("#F3E6DA", "#E3AEB5"), f'<rect x="44" y="44" width="392" height="584" rx="4" fill="{IVORY}"/>',
             f'<rect x="44" y="44" width="392" height="584" rx="4" fill="#fff" filter="url(#paper)"/>']
    over = [D.squiggle(60, 402, 420, 402, CHERRY, amp=5, waves=7, w=1.6)]
    under += [D.present(62, 528, 64, 50, CHERRY, SAGE, "#C8102E"), D.present(130, 548, 44, 32, CHERRY, BLUSH, "#C8102E"),
              D.candy_cane(392, 520, 0.95, CHERRY), D.holly(360, 588, 0.7, FOREST, SAGE, "#C8102E")]
    over += [D.ornament(96, 92, 16, CHERRY, BLUSH, 56), D.ornament(384, 92, 13, CHERRY, SAGE, 56), D.bow(240, 84, 0.9, CHERRY, BLUSH, 1.6)]
    for x, y, r in [(70, 470, 7), (410, 450, 8), (300, 600, 6), (200, 610, 5)]:
        under.append(D.sparkle(x, y, r, GOLD, 1.4))
    under += [D.curl(420, 500, 9, CHERRY, 1.4), D.curl(70, 440, 9, CHERRY, 1.4, -1)]
    text = block(240, 474, [(script, "'tis the season", 56, CHERRY), (caps, "MERRY CHRISTMAS FROM THE SMITHS", 10, FOREST),
                            (serif, "2026", 18, CHERRY)], 1.8)
    return under, ph, over, text


def tts_back():
    ph = [(72, 74, 336, 206, 6, "main.jpg"), (72, 292, 164, 144, 6, "b2.jpg"), (244, 292, 164, 144, 6, "b3.jpg")]
    under = [stripes("#F3E6DA", "#E3AEB5"), f'<rect x="44" y="44" width="392" height="584" rx="4" fill="{IVORY}"/>',
             f'<rect x="44" y="44" width="392" height="584" rx="4" fill="#fff" filter="url(#paper)"/>',
             D.present(378, 572, 40, 32, CHERRY, SAGE, "#C8102E"), D.candy_cane(66, 552, 0.65, CHERRY)]
    over = [D.bow(240, 72, 0.7, CHERRY, BLUSH, 1.5)]
    for x, y, r in [(120, 600, 6), (330, 470, 7), (150, 470, 6)]:
        under.append(D.sparkle(x, y, r, GOLD, 1.3))
    text = block(240, 492, [(serif, "May your days be merry,", 22, CHERRY), (serif, "your hot cocoa extra sweet.", 22, CHERRY),
                            (script, "love, The Smiths", 34, CHERRY), (caps, "EMMA · JAMES · LILY · MAX", 9, FOREST)], 1.45)
    return under, ph, over, text


# ====================================================================== 3. Merry & Cozy (red linen, cream line-art)
def cozy_front():
    ph = [(76, 70, 328, 380, 164, "main.jpg")]  # arch-ish (big rx)
    under = [linen("#A3202B"), D.scribble_frame(62, 56, 356, 408, "#F6E7D3", wobble=3, loops=False, sw=1.5)]
    over = []
    for x, y, r in [(46, 90, 10), (432, 120, 8), (52, 400, 7), (430, 420, 11), (240, 650, 6)]:
        under.append(D.sparkle(x, y, r, "#E9C98F", 1.5))
    under += [D.mug(56, 560, 0.75, "#F6E7D3", "#C9474F"), D.ornament(412, 572, 16, "#F6E7D3", "#C9474F", 520),
              D.asterisk(100, 470, 6, "#E9C98F"), D.asterisk(380, 480, 6, "#E9C98F")]
    over += [D.bow(240, 66, 1.0, "#F6E7D3", "#C9474F", 1.8)]
    text = block(240, 530, [(script, "Merry &amp; Cozy", 58, "#FBF1E3"), (serif, "from our home to yours", 21, "#F6E7D3"),
                            (caps, "THE SMITHS · 2026", 10, "#E9C98F")], 1.6)
    return under, ph, over, text


def cozy_back():
    ph = [(56, 56, 176, 230, 88, "b2.jpg"), (248, 56, 176, 230, 88, "b3.jpg")]
    under = [linen("#A3202B")]
    over = [D.bow(144, 58, 0.6, "#F6E7D3", "#C9474F", 1.5), D.bow(336, 58, 0.6, "#F6E7D3", "#C9474F", 1.5)]
    for x, y, r in [(46, 340, 8), (436, 330, 9), (240, 610, 7), (90, 600, 6), (390, 610, 7)]:
        under.append(D.sparkle(x, y, r, "#E9C98F", 1.4))
    under.append(D.squiggle(180, 560, 300, 560, "#E9C98F", amp=4, waves=4, w=1.4))
    text = block(240, 360, [(serif, "Here&#8217;s to warm blankets,", 24, "#FBF1E3"), (serif, "slow mornings and", 24, "#FBF1E3"),
                            (serif, "the people we love most.", 24, "#FBF1E3"), (script, "The Smiths", 48, "#FBF1E3"),
                            (caps, "EMMA · JAMES · LILY · MAX", 9, "#E9C98F")], 1.45)
    return under, ph, over, text


CARDS = {"merry_little_christmas": [mlc_front, mlc_back], "tis_the_season": [tts_front, tts_back],
         "merry_and_cozy": [cozy_front, cozy_back]}


def svg(body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">{D.DEFS}{body}</svg>')


def photo_vec(i, x, y, w, h, rx, src, mode):
    if mode == "canva":
        return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="#E7DDD3"/>'
    cid = f"c{i}_{x}_{y}"
    return (f'<clipPath id="{cid}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}"/></clipPath>'
            f'<image href="{uri(os.path.join(HERE, "photos", src))}" x="{x}" y="{y}" width="{w}" height="{h}" '
            f'preserveAspectRatio="xMidYMid slice" clip-path="url(#{cid})"/>')


def write(name, body_pages):
    html = (f'<!DOCTYPE html><html><head><meta charset="utf-8">{FONTS}<style>@page{{size:5in 7in;margin:0}}'
            f'html,body{{margin:0;padding:0;background:transparent}}.pg{{width:5in;height:7in;overflow:hidden;page-break-after:always}}'
            f'svg{{display:block}}</style></head><body>' + "".join(f'<div class="pg">{svg(p)}</div>' for p in body_pages)
            + '</body></html>')
    open(os.path.join(HERE, "work", name + ".html"), "w").write(html)


if __name__ == "__main__":
    os.makedirs(os.path.join(HERE, "work"), exist_ok=True)
    stage = sys.argv[1] if len(sys.argv) > 1 else "layers"
    for name, fns in CARDS.items():
        pages = [f() for f in fns]
        if stage == "layers":
            # preview, plus deco layers to be rasterised
            write(name + "__preview", ["".join(u) + "".join(photo_vec(i, *p, "preview") for i, p in enumerate(ph)) + "".join(o) + "".join(t)
                                       for u, ph, o, t in pages])
            for k, (u, ph, o, t) in enumerate(pages):
                write(f"{name}__under{k+1}", ["".join(u)])
                write(f"{name}__over{k+1}", ["".join(o)])
        else:  # canva: embed rasterised deco
            out = []
            for k, (u, ph, o, t) in enumerate(pages):
                ui = uri(os.path.join(HERE, "work", f"{name}__under{k+1}.png"), "image/png")
                oi = uri(os.path.join(HERE, "work", f"{name}__over{k+1}.png"), "image/png")
                out.append(f'<image href="{ui}" x="0" y="0" width="{W}" height="{H}"/>'
                           + "".join(photo_vec(i, *p, "canva") for i, p in enumerate(ph))
                           + f'<image href="{oi}" x="0" y="0" width="{W}" height="{H}"/>' + "".join(t))
            write(name + "__canva", out)
    print(stage, "ok")
