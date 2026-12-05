"""Pinterest pins (1000x1500), party-scene style: marble table, confetti, cream label card with a big black headline.
python3 listing.py && python3 pins_v2.py && node listing_render.js"""
import os, random
from listing import pp, sheet, crop, banner, HNY, spark, icon, COUPE, STAR, DEFS, GRAD, INK, IVORY, SOFT, PW, PH

FONTS = ('<link href="https://fonts.googleapis.com/css2?family=Bodoni+Moda:ital,opsz,wght@0,6..96,600;0,6..96,800;0,6..96,900;1,6..96,700'
         '&family=Josefin+Sans:wght@400;600;700&display=block" rel="stylesheet">')
EMER, CREAM = "#123B33", "#FBF4E2"
CSS = f"""*{{box-sizing:border-box;margin:0;padding:0}}body{{font-family:'Josefin Sans'}}
.pg{{position:relative;overflow:hidden;width:{PW}px;height:{PH}px}}.abs{{position:absolute}}
.sheet{{position:absolute;border-radius:4px;box-shadow:0 22px 44px rgba(0,0,0,.45),0 4px 10px rgba(0,0,0,.25)}}
.h{{font-family:'Bodoni Moda';font-weight:900;line-height:.98;letter-spacing:-.01em}}
.k{{font-weight:700;letter-spacing:.28em;text-transform:uppercase}}"""


def doc(body, bg):
    return (f'<!DOCTYPE html><html><head><meta charset="utf-8">{FONTS}<style>{CSS}</style></head><body>{DEFS}'
            f'<div class="pg" style="background:{bg}">{body}</div></body></html>')


def cta(y, bg, fg, text="Instant download"):
    return (f'<div class="abs k" style="left:0;right:0;top:{y}px;bottom:0;background:{bg};color:{fg};display:flex;align-items:center;'
            f'justify-content:center;font-size:40px;gap:20px;z-index:9">{text} <span style="font-size:52px;letter-spacing:0">&rarr;</span></div>')


def marble():
    return ('<svg class="abs" style="left:0;top:0;width:100%;height:100%" viewBox="0 0 1000 1500"><filter id="m"><feTurbulence type="fractalNoise" '
            'baseFrequency=".004 .012" numOctaves="5" seed="7"/><feColorMatrix values="0 0 0 0 .75  0 0 0 0 .8  0 0 0 0 .76  0 0 0 -2.6 1.45"/></filter>'
            '<rect width="1000" height="1500" fill="#0E1E1B"/><rect width="1000" height="1500" filter="url(#m)" opacity=".22"/></svg>')


def party_confetti(n=70, seed=4, area=(0, 0, 1000, 1500)):
    r = random.Random(seed); x0, y0, x1, y1 = area; o = ""
    for _ in range(n):
        x, y, s, a = r.uniform(x0, x1), r.uniform(y0, y1), r.uniform(10, 26), r.uniform(0, 180)
        kind = r.random()
        shape = (f'<circle cx="50" cy="50" r="46" fill="url(#g)"/>' if kind < .45 else
                 f'<rect x="10" y="35" width="80" height="30" fill="url(#g)"/>' if kind < .8 else spark(50, 50, 48))
        o += (f'<svg class="abs" style="left:{x:.0f}px;top:{y:.0f}px;width:{s:.0f}px;height:{s:.0f}px;transform:rotate({a:.0f}deg);z-index:2;'
              f'filter:drop-shadow(0 3px 3px rgba(0,0,0,.45))" viewBox="0 0 100 100">{shape}</svg>')
    for i in range(3):  # curly streamers
        x, y = r.uniform(0, 850), r.uniform(y0, y1 - 150)
        o += (f'<svg class="abs" style="left:{x:.0f}px;top:{y:.0f}px;width:170px;height:120px;z-index:2;filter:drop-shadow(0 3px 3px rgba(0,0,0,.4))" viewBox="0 0 170 120">'
              f'<path d="M5 60 C25 5 45 115 65 60 S105 5 125 60 S160 110 165 70" fill="none" stroke="url(#g)" stroke-width="7" stroke-linecap="round"/></svg>')
    return o


def glass(x, y, s, deg=0):
    return (f'<svg class="abs" style="left:{x}px;top:{y}px;width:{s}px;height:{s}px;z-index:5;transform:rotate({deg}deg);'
            f'filter:drop-shadow(0 16px 18px rgba(0,0,0,.55))" viewBox="0 0 100 100">{COUPE.replace("{bg}", "#0E1E1B")}</svg>')


def label_card(x, y, w, kick, title, ts, sub=""):
    return (f'<div class="abs" style="left:{x}px;top:{y}px;width:{w}px;background:{CREAM};padding:34px 30px 30px;text-align:center;z-index:8;'
            f'box-shadow:0 18px 40px rgba(0,0,0,.5);outline:3px solid #C9A65C;outline-offset:-14px">'
            f'<div class="k" style="font-size:30px;color:#8A6A2C">{kick}</div>'
            f'<div class="h" style="font-size:{ts}px;color:{INK};margin-top:10px">{title}</div>'
            + (f'<div style="font-size:36px;font-weight:600;color:{EMER};margin-top:12px">{sub}</div>' if sub else "") + '</div>')


# ---- B: party flat-lay
def B(kick, title, ts, sub, body, seed=4):
    return doc(marble() + party_confetti(60, seed) + body + label_card(70, 60, 860, kick, title, ts, sub) + cta(1380, GRAD, INK), "#0E1E1B")


def badge(x, y, d, big, small):
    return (f'<div class="abs" style="left:{x}px;top:{y}px;width:{d}px;height:{d}px;border-radius:50%;background:{GRAD};color:{INK};z-index:9;'
            f'display:flex;flex-direction:column;align-items:center;justify-content:center;box-shadow:0 12px 26px rgba(0,0,0,.5)">'
            f'<div class="h" style="font-size:{d * .4:.0f}px">{big}</div><div class="k" style="font-size:{d * .1:.0f}px;letter-spacing:.18em">{small}</div></div>')


S = {
    "pin_01": B("27 printable pages", "New Year's Eve<br>Party Kit", 98, "Games · Decor · Invitations",
                sheet(2, 60, 560, 400, -8, 3) + sheet(17, 540, 560, 400, 7, 3) + sheet(5, 290, 700, 420, -1, 4)
                + glass(690, 1130, 240, 12) + badge(760, 430, 180, "27", "PAGES"), seed=1),
    "pin_02": B("Printable party game", "New Year's<br>Bingo", 128, "8 cards + caller slips",
                crop(5, 60, 560, 640, 420, .07, .045, 800, -5, 3) + crop(6, 300, 900, 640, 420, .07, .53, 800, 4, 4)
                + glass(730, 520, 230, 12), seed=2),
    "pin_03": B("NYE conversation game", "Toast or Tell<br>Cards", 118, "24 questions to ring in 2027",
                crop(15, 70, 580, 600, 560, .05, .2, 820, -4, 3) + crop(16, 380, 820, 560, 520, .08, .1, 820, 5, 4)
                + glass(40, 1080, 240, -10), seed=3),
    "pin_04": B("For a party at home", "NYE Party<br>Printables", 140, "27 pages · print tonight",
                sheet(20, 50, 600, 330, -12, 3) + sheet(4, 620, 590, 330, 11, 3) + sheet(18, 200, 700, 330, -4, 4)
                + sheet(2, 470, 720, 330, 5, 5) + glass(390, 1140, 220, 0), seed=5),
    "pin_05": B("Printable party games", "New Year's<br>Eve Games", 140, "Bingo · Trivia · Would You Rather",
                crop(5, 60, 560, 600, 400, .07, .045, 760, -6, 3) + crop(10, 380, 880, 560, 460, .06, .2, 760, 5, 3)
                + glass(700, 470, 260, 12) + glass(40, 1010, 230, -10)),
    "pin_06": B("Easy New Year's Eve idea", "Countdown<br>Bags", 140, "Open one every hour until midnight",
                crop(17, 120, 560, 760, 684, .088, .088, 924, -3, 3) + glass(720, 1050, 250, 10), seed=9),
    "pin_07": B("Art Deco black &amp; gold", "Printable<br>NYE Decor", 140, "Banner · Toppers · Photo props",
                crop(20, 60, 560, 640, 410, .106, .118, 810, -5, 3)
                + crop(18, 330, 930, 600, 355, .088, .1, 735, 4, 4) + glass(740, 500, 220, 12), seed=7),
    "pin_08": B("New Year's Eve party", "Welcome<br>Sign 2027", 124, "+ games, banner &amp; toppers",
                sheet(2, 230, 540, 540, -2, 3) + glass(20, 1060, 260, -12) + glass(740, 560, 230, 12), seed=8),
}

if __name__ == "__main__":
    os.makedirs("listing_html", exist_ok=True)
    for k, v in S.items():
        open(f"listing_html/{k}.html", "w").write(v)
    print(len(S))
