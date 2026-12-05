"""Pin redesign samples: big, short, high-contrast headlines. python3 pins_v2.py && node listing_render.js"""
import os, random
from listing import pp, crop, confetti, spark, icon, COUPE, STAR, DEFS, GRAD, INK, IVORY, SOFT, PW, PH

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


# ---- A: light, huge black headline
def A(kick, title, ts, sub, body):
    return doc(f'<div class="abs" style="left:60px;right:60px;top:60px;text-align:center;z-index:8">'
               f'<div class="k" style="font-size:34px;color:#8A6A2C">{kick}</div>'
               f'<div class="h" style="font-size:{ts}px;color:{INK};margin-top:14px">{title}</div>'
               f'<div style="font-size:40px;font-weight:600;color:{EMER};margin-top:16px">{sub}</div></div>'
               f'<div class="abs" style="left:0;right:0;top:560px;height:820px;background:{EMER}"></div>' + body + cta(1380, INK, "#E8CD86"), CREAM)


# ---- B: party flat-lay
def B(kick, title, ts, sub, body, seed=4):
    return doc(marble() + party_confetti(60, seed) + body + label_card(70, 60, 860, kick, title, ts, sub) + cta(1380, GRAD, INK), "#0E1E1B")


S = {
    "pin_v2A_games": A("Printable party games", "New Year's<br>Eve Games", 150, "Bingo · Trivia · Would You Rather",
                   crop(5, 90, 620, 820, 520, .07, .045, 1000, -3, 5) + crop(10, 150, 990, 720, 360, .06, .2, 1000, 2, 4)),
    "pin_v2B_games": B("Printable party games", "New Year's<br>Eve Games", 140, "Bingo · Trivia · Would You Rather",
                   crop(5, 60, 560, 600, 400, .07, .045, 760, -6, 3) + crop(10, 380, 880, 560, 460, .06, .2, 760, 5, 3)
                   + glass(700, 470, 260, 12) + glass(40, 1010, 230, -10)),
    "pin_v2A_countdown": A("Easy New Year's Eve idea", "Countdown<br>Bags", 148, "Open one every hour until midnight",
                       crop(17, 105, 610, 790, 711, .088, .088, 960, 0, 5)),
    "pin_v2B_countdown": B("Easy New Year's Eve idea", "Countdown<br>Bags", 140, "Open one every hour until midnight",
                       crop(17, 120, 560, 760, 684, .088, .088, 924, -3, 3) + glass(720, 1050, 250, 10), seed=9),
}

if __name__ == "__main__":
    os.makedirs("listing_html", exist_ok=True)
    for k, v in S.items():
        open(f"listing_html/{k}.html", "w").write(v)
    print(len(S))
