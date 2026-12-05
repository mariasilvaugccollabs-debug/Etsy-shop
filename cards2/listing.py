"""Etsy listing images (2000x2000) + Pinterest pins (1000x1500) for the 3 whimsical cards, in the shop's brand style."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "brand"))
import doodles as D  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "listing")
CHERRY, BLUSH, GOLD, FOREST, IVORY = "#B3122E", "#F3C9CF", "#C9A45C", "#234A35", "#FBF6EF"

CARDS = {
    "merry_little_christmas": dict(name="Merry Little Christmas", bg=IVORY, accent=CHERRY, photos="1 photo front · 3 photos back"),
    "tis_the_season": dict(name="'Tis the Season", bg="#F3E6DA", accent=CHERRY, photos="1 photo front · 3 photos back"),
    "merry_and_cozy": dict(name="Merry &amp; Cozy", bg="#F6EBE0", accent="#A3202B", photos="1 photo front · 2 photos back"),
}

FONTS = ('<link href="https://fonts.googleapis.com/css2?family=Ms+Madi&family=Cormorant+Garamond:ital,wght@1,500'
         '&family=Montserrat:wght@500;600;700&display=block" rel="stylesheet">')
CSS = f"""*{{box-sizing:border-box;margin:0;padding:0}}body{{font-family:Montserrat,sans-serif;color:{FOREST}}}
.cv{{position:relative;overflow:hidden}}
.card{{position:absolute;box-shadow:0 30px 60px rgba(70,20,20,.25),0 6px 14px rgba(70,20,20,.15);border-radius:4px}}
.script{{font-family:'Ms Madi',cursive;color:{CHERRY};line-height:1}}
.serif{{font-family:'Cormorant Garamond',serif;font-style:italic;font-weight:500}}
.caps{{font-weight:600;text-transform:uppercase}}
.c{{position:absolute;left:0;right:0;text-align:center}}
.pill{{display:inline-block;border:2px solid {CHERRY};color:{CHERRY};border-radius:999px;font-weight:600;text-transform:uppercase;background:#fff}}
"""


def deco(w, h, items):
    return (f'<svg style="position:absolute;left:0;top:0" width="{w}" height="{h}" viewBox="0 0 {w} {h}">{D.DEFS}'
            + "".join(items) + "</svg>")


def page(w, h, bg, body):
    return (f'<!DOCTYPE html><html><head><meta charset="utf-8">{FONTS}<style>{CSS}html,body{{width:{w}px;height:{h}px}}</style>'
            f'</head><body><div class="cv" style="width:{w}px;height:{h}px;background:{bg}">'
            f'<svg style="position:absolute;left:0;top:0" width="{w}" height="{h}">{D.DEFS}{D.paper(w, h)}</svg>{body}</div></body></html>')


def img(n, i):
    return f"../out/preview_{n}_{i}.png"


def card(n, i, x, y, w, rot=0, z=1):
    return f'<img class="card" src="{img(n, i)}" style="left:{x}px;top:{y}px;width:{w}px;transform:rotate({rot}deg);z-index:{z}">'


def sparkles(pts, c=GOLD, w=3):
    return deco(2000, 2000, [D.sparkle(x, y, r, c, w) for x, y, r in pts])


def build(n, c):
    S = 2000
    pages = {}
    pages["01_hero"] = page(S, S, c["bg"], f"""
<div class="c caps" style="top:130px;font-size:40px;color:{CHERRY}">Editable Canva Template</div>
<div class="c script" style="top:190px;font-size:170px">{c['name']}</div>
<div class="c serif" style="top:400px;font-size:56px">Christmas photo card · 5x7 · front &amp; back</div>
{card(n, 2, 1040, 600, 640, 5, 1)}{card(n, 1, 330, 560, 740, -4, 2)}
<div class="c" style="top:1770px">
 <span class="pill" style="font-size:34px;padding:22px 44px;margin:0 10px">Edit in Canva</span>
 <span class="pill" style="font-size:34px;padding:22px 44px;margin:0 10px">Print or send digitally</span>
 <span class="pill" style="font-size:34px;padding:22px 44px;margin:0 10px">Instant download</span></div>
{deco(S, S, [D.bow(190, 520, 2.6, CHERRY, BLUSH, 3), D.ornament(1830, 560, 50, CHERRY, BLUSH, 470)])}
{sparkles([(150, 1500, 26), (1850, 1450, 32), (1800, 180, 24), (200, 160, 20), (1000, 1700, 16)])}""")

    pages["02_front_back"] = page(S, S, c["bg"], f"""
<div class="c script" style="top:120px;font-size:150px">Front &amp; Back</div>
<div class="c serif" style="top:320px;font-size:54px">{c['photos']} + your own message</div>
{card(n, 1, 170, 470, 790)}{card(n, 2, 1040, 470, 790)}
<div class="caps" style="position:absolute;left:170px;width:790px;top:1630px;text-align:center;font-size:38px;color:{CHERRY}">Front</div>
<div class="caps" style="position:absolute;left:1040px;width:790px;top:1630px;text-align:center;font-size:38px;color:{CHERRY}">Back</div>
<div class="c caps" style="top:1790px;font-size:32px">Everything is editable: photos · text · colours · fonts</div>
{sparkles([(110, 300, 24), (1890, 260, 28), (1000, 1720, 14)])}""")

    rows = [("Photos", "drag &amp; drop your own"), ("Greeting &amp; names", "change every word"),
            ("Colours &amp; fonts", "make it yours"), ("Size", "5x7 in, fits A7 envelopes"),
            ("Canva account", "free account works")]
    rowhtml = "".join(f'<div style="display:flex;align-items:baseline;gap:30px;margin:0 0 54px">'
                      f'<span class="script" style="font-size:88px;width:640px">{a}</span>'
                      f'<span class="serif" style="font-size:56px">{b}</span></div>' for a, b in rows)
    pages["03_what_you_get"] = page(S, S, c["bg"], f"""
<div class="c caps" style="top:150px;font-size:40px;color:{CHERRY}">What you can edit</div>
<div style="position:absolute;left:150px;top:330px">{rowhtml}</div>
{card(n, 1, 1300, 820, 560, 6)}
{deco(S, S, [D.bow(1580, 800, 1.8, CHERRY, BLUSH, 3)])}
{sparkles([(1800, 300, 26), (1200, 1800, 20), (120, 1850, 22)])}""")

    steps = [("1", "Download", "the PDF right after purchase"), ("2", "Open", "the template link in Canva"),
             ("3", "Personalise", "photos, names &amp; message"), ("4", "Print or send", "as PDF, PNG or JPG")]
    st = "".join(f'<div style="position:absolute;left:{170 + i * 430}px;top:760px;width:380px;text-align:center">'
                 f'<div class="script" style="font-size:200px;color:{GOLD}">{a}</div>'
                 f'<div class="script" style="font-size:96px;margin-top:20px">{b}</div>'
                 f'<div class="serif" style="font-size:48px;margin-top:24px">{t}</div></div>' for i, (a, b, t) in enumerate(steps))
    pages["04_how_it_works"] = page(S, S, c["bg"], f"""
<div class="c caps" style="top:200px;font-size:40px;color:{CHERRY}">How it works</div>
<div class="c script" style="top:290px;font-size:150px">Ready in minutes</div>
{st}
<div class="c serif" style="top:1560px;font-size:52px">No design skills needed · works on phone, tablet or computer</div>
{deco(S, S, [D.squiggle(700, 560, 1300, 560, GOLD, amp=12, waves=5, w=3), D.present(160, 1700, 150, 116, CHERRY, '#9DBF8F', '#C8102E'),
             D.candy_cane(1780, 1650, 2.2, CHERRY)])}
{sparkles([(1800, 240, 26), (180, 220, 22)])}""")

    pages["05_digital"] = page(S, S, c["bg"], f"""
<div class="c script" style="top:150px;font-size:150px">Send it digitally</div>
<div class="c serif" style="top:350px;font-size:54px">WhatsApp · email · Instagram, or print at home</div>
<div style="position:absolute;left:1060px;top:560px;width:620px;height:1260px;border-radius:90px;background:#1d1d1f;padding:28px;
 box-shadow:0 30px 60px rgba(0,0,0,.25)"><div style="width:100%;height:100%;border-radius:66px;background:#EFE6DE;overflow:hidden;display:flex;align-items:center">
 <img src="{img(n, 1)}" style="width:100%;display:block"></div></div>
{card(n, 1, 320, 640, 640, -5)}
{sparkles([(240, 1700, 26), (1880, 600, 28), (900, 1850, 18)])}""")

    for k in ("pin_01", "pin_02"):
        pass
    P = (1000, 1500)
    pages["pin_01"] = page(*P, c["bg"], f"""
<div class="c caps" style="top:70px;font-size:26px;color:{CHERRY}">Editable Christmas Photo Card</div>
<div class="c script" style="top:120px;font-size:92px">{c["name"]}</div>
{card(n, 1, 200, 330, 600, -3)}
<div class="c caps" style="top:1300px;font-size:26px">Canva template · 5x7 · instant download</div>
{deco(*P, [D.bow(140, 330, 1.5, CHERRY, BLUSH, 2.5), D.sparkle(880, 300, 20, GOLD, 2.5), D.sparkle(120, 1220, 16, GOLD, 2.5)])}""")
    pages["pin_02"] = page(*P, c["bg"], f"""
<div class="c script" style="top:80px;font-size:104px">Last-minute</div>
<div class="c script" style="top:200px;font-size:104px">Christmas cards</div>
{card(n, 2, 520, 470, 420, 5, 1)}{card(n, 1, 70, 440, 460, -4, 2)}
<div class="c serif" style="top:1180px;font-size:40px">Edit in Canva in 10 minutes,</div>
<div class="c serif" style="top:1235px;font-size:40px">then print or send it today</div>
<div class="c caps" style="top:1360px;font-size:24px;color:{CHERRY}">MaridigitalshopCo on Etsy</div>
{deco(*P, [D.sparkle(900, 120, 18, GOLD, 2.5), D.sparkle(90, 1300, 16, GOLD, 2.5)])}""")
    d = os.path.join(OUT, n)
    os.makedirs(d, exist_ok=True)
    for k, html in pages.items():
        open(os.path.join(d, k + ".html"), "w").write(html.replace("../out/", "../../out/"))


for n, c in CARDS.items():
    build(n, c)
print("ok")
