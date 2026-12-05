"""Listing images (1500x1125 @2x) and pins (1000x1500) for the NYE kit. python3 listing.py && node listing_render.js"""
import os
import build as B
from build import fan, diamond, spark, icon, STAR, FAN, COUPE, BALL, CLOCK, INK, IVORY, GOLD, SOFT, GRAD, DEFS, YEAR

FONTS = B.FONTS
CSS = f"""*{{box-sizing:border-box;margin:0;padding:0}}body{{font-family:'Josefin Sans';color:{SOFT}}}
.pg{{position:relative;overflow:hidden;background:radial-gradient(ellipse at 50% 40%,#1B3B35 0%,{INK} 70%)}}.abs{{position:absolute}}
.sheet{{position:absolute;box-shadow:0 18px 40px rgba(0,0,0,.55);border-radius:3px}}
.gold{{background:{GRAD};-webkit-background-clip:text;background-clip:text;color:transparent}}
.bod{{font-family:'Bodoni Moda';font-weight:500}}
.kick{{letter-spacing:.42em;text-transform:uppercase;font-weight:600;color:#D9BE7C}}
.plate{{background:{INK};border:2px solid #C9A65C;outline:1px solid #C9A65C;outline-offset:-9px;box-shadow:0 14px 36px rgba(0,0,0,.5)}}
.badge{{position:absolute;border-radius:50%;background:{GRAD};color:{INK};display:flex;flex-direction:column;align-items:center;justify-content:center;
text-align:center;box-shadow:0 10px 24px rgba(0,0,0,.5)}}"""


def rays(w, h, cy=1.1, op=.06):
    return f'<svg class="abs" style="left:0;top:0;width:{w}px;height:{h}px" viewBox="0 0 {w} {h}">{fan(w / 2, h * cy, h * 1.6, 26, 180, 360, 0, "#E8CD86", op)}</svg>'


def pp(n):
    return f"../out/prev/p{n:02d}.png"


def sheet(n, x, y, w, deg=0, z=1):
    return f'<img class="sheet" src="{pp(n)}" style="left:{x}px;top:{y}px;width:{w}px;transform:rotate({deg}deg);z-index:{z}">'


def doc(body, w, h):
    return (f'<!DOCTYPE html><html><head><meta charset="utf-8">{FONTS}<style>{CSS}</style></head><body>{DEFS}'
            f'<div class="pg" style="width:{w}px;height:{h}px">{rays(w, h)}{body}</div></body></html>')


def plate(x, y, w, h, kick, title, sub="", ts=80, z=6):
    return (f'<div class="plate abs" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;z-index:{z};display:flex;flex-direction:column;'
            f'align-items:center;justify-content:center;text-align:center;padding:16px">'
            + (f'<div class="kick" style="font-size:15px">{kick}</div>' if kick else "")
            + f'<div class="bod gold" style="font-size:{ts}px;line-height:1.05;margin:6px 0">{title}</div>'
            + (f'<div class="bod" style="font-style:italic;font-size:25px;color:{SOFT}">{sub}</div>' if sub else "") + '</div>')


def badge(x, y, d, big, small):
    return (f'<div class="badge" style="left:{x}px;top:{y}px;width:{d}px;height:{d}px;z-index:9"><div class="bod" style="font-weight:700;'
            f'font-size:{d * .38:.0f}px;line-height:1">{big}</div><div style="font-size:{d * .095:.0f}px;font-weight:700;letter-spacing:.2em">{small}</div></div>')


def banner(x, y, w, chars, pw=74, sag=40, z=5):
    """hanging pennant banner along a gentle curve"""
    n = len(chars)
    o = f'<svg class="abs" style="left:{x}px;top:0;width:{w}px;height:{y + sag + 20}px;z-index:{z}"><path d="M0 {y} Q{w / 2} {y + 2 * sag} {w} {y}" fill="none" stroke="#C9A65C" stroke-width="2"/></svg>'
    for i, c in enumerate(chars):
        t = (i + .5) / n; px = t * w; py = y + 2 * sag * t * (1 - t); ang = (1 - 2 * t) * -9
        mid = (icon(STAR, pw * .006, INK) if c == "*" else
               f'<span class="bod gold" style="font-size:{pw * .62:.0f}px;font-weight:700;line-height:1">{c}</span>')
        o += (f'<div class="abs" style="left:{x + px - pw / 2:.0f}px;top:{py - 4:.0f}px;width:{pw}px;height:{pw * 1.33:.0f}px;z-index:{z};transform:rotate({ang:.1f}deg);transform-origin:50% 0">'
              f'<svg viewBox="0 0 100 133" style="position:absolute;inset:0;width:100%;height:100%;filter:drop-shadow(0 6px 8px rgba(0,0,0,.5))">'
              f'<polygon points="0,0 100,0 100,100 50,133 0,100" fill="#0B1513"/><polygon points="6,6 94,6 94,97 50,126 6,97" fill="none" stroke="url(#g)" stroke-width="2"/>'
              f'{fan(50, 6, 16, 5, 0, 180, 4)}</svg><div style="position:absolute;left:0;right:0;top:{pw * .22:.0f}px;height:{pw * .8:.0f}px;display:flex;align-items:center;justify-content:center">{mid}</div></div>')
    return o


def confetti(w, h, n=40, seed=3):
    import random
    r = random.Random(seed); o = ""
    for _ in range(n):
        x, y, s = r.uniform(0, w), r.uniform(0, h), r.uniform(6, 18)
        o += f'<svg class="abs" style="left:{x:.0f}px;top:{y:.0f}px;width:{s:.0f}px;height:{s:.0f}px;z-index:3;opacity:.85" viewBox="0 0 100 100">{spark(50, 50, 48)}</svg>'
    return o


W, H = 1500, 1125
HNY = list("HAPPY") + ["*"] + list("NEW") + ["*"] + list("YEAR")
IMGS = {}
IMGS["01_hero"] = doc(
    banner(80, 30, 1340, HNY, 78, 34) + confetti(W, 330, 26)
    + sheet(2, 90, 400, 400, -8) + sheet(17, 1010, 400, 400, 8) + sheet(5, 330, 450, 400, -2, 2) + sheet(10, 770, 450, 400, 3, 2)
    + plate(330, 210, 840, 270, "Printable party kit", "New Year's Eve", f"everything you need to ring in {YEAR}", 92, 7)
    + badge(1240, 180, 190, "27", "PAGES")
    + f'<div class="plate abs" style="left:450px;top:1010px;width:600px;height:80px;z-index:7;display:flex;align-items:center;justify-content:center;'
      f'font-size:20px;font-weight:600;letter-spacing:.3em;color:#D9BE7C">PRINT AT HOME · US LETTER &amp; A4</div>', W, H)
th = "".join(f'<img src="{pp(n)}" style="width:166px;box-shadow:0 5px 12px rgba(0,0,0,.5);border-radius:2px">' for n in range(1, 28))
IMGS["02_inside"] = doc(
    f'<div class="abs" style="left:110px;top:26px;width:1280px;text-align:center"><div class="kick" style="font-size:16px">Everything inside</div>'
    f'<div class="bod gold" style="font-size:70px;margin:4px 0 20px">27 Printable Pages</div>'
    f'<div style="display:grid;grid-template-columns:repeat(7,166px);gap:12px 0;justify-content:space-between">{th}</div></div>', W, H)
IMGS["03_games"] = doc(
    sheet(5, 60, 130, 420, -5) + sheet(10, 540, 100, 420, 0, 2) + sheet(15, 1020, 130, 420, 5)
    + plate(250, 890, 1000, 190, "", "Party games for the whole table", "Bingo · Traditions Trivia · Would You Rather · Toast or Tell", 54), W, H)
IMGS["04_signs_invites"] = doc(
    sheet(2, 70, 120, 440, -5) + sheet(4, 530, 90, 440, 0, 2) + sheet(3, 990, 120, 440, 5)
    + plate(300, 890, 900, 190, "", "Signs &amp; invitations", "welcome sign · bar sign · fill-in invitations", 58), W, H)
IMGS["05_decor"] = doc(
    banner(60, 40, 1380, list("CHEERS") + ["*"] + list(YEAR), 82, 30) + sheet(20, 110, 300, 420, -5) + sheet(18, 540, 270, 420, 0, 2) + sheet(21, 970, 300, 420, 5)
    + plate(300, 900, 900, 180, "", "Decorate your party", "banner · cupcake toppers · photo booth props · food tents", 56), W, H)
IMGS["06_keepsakes"] = doc(
    sheet(12, 60, 130, 420, -5) + sheet(13, 540, 100, 420, 0, 2) + sheet(14, 1020, 130, 420, 5)
    + plate(250, 890, 1000, 190, "", "Look back, look ahead", f"Year in Review · {YEAR} Predictions · Resolution cards", 58), W, H)
IMGS["07_countdown"] = doc(
    sheet(17, 110, 120, 450, -4) + sheet(19, 930, 120, 450, 4) + sheet(16, 540, 170, 430, 0, 2)
    + plate(300, 890, 900, 190, "", "Count down to midnight", "hourly bag tags · photo booth props · conversation cards", 58), W, H)
li = "".join(f'<div style="padding:7px 0"><span class="gold">✦</span>&nbsp; {t}</div>' for t in [
    "Welcome sign &amp; bar sign (8x10)", "Fill-in invitations (5x7, 2 per page)", "New Year's bingo: 8 cards + caller slips",
    "Traditions trivia + answer key", "Would You Rather", f"Year in review &amp; {YEAR} predictions", "Resolution cards",
    "24 Toast or Tell cards", "6 countdown bag tags", "Photo booth props", "12 cupcake toppers &amp; 6 food tent cards",
    f"HAPPY NEW YEAR {YEAR} banner", "Host guide"])
ho = "".join(f'<div style="display:flex;gap:16px;align-items:center;padding:11px 0"><div class="badge" style="position:static;width:54px;height:54px;font-size:24px;font-weight:700;flex:none" >'
             f'<span class="bod" style="font-weight:700">{i}</span></div><div style="font-size:21px">{t}</div></div>'
             for i, t in enumerate(["Download your 2 PDF files", "Print at home or at a print shop", "Cut, decorate &amp; celebrate!"], 1))
IMGS["08_details"] = doc(
    f'<div class="plate abs" style="left:60px;top:50px;width:820px;height:1025px;padding:44px 56px"><div class="kick" style="font-size:15px">What\'s included</div>'
    f'<div class="bod gold" style="font-size:60px;margin:8px 0 14px">New Year\'s Eve Kit</div><div style="font-size:26px;font-weight:400;line-height:1.3">{li}</div></div>'
    f'<div class="plate abs" style="left:920px;top:50px;width:520px;height:540px;padding:40px 44px"><div class="kick" style="font-size:15px;margin-bottom:12px">How it works</div>{ho}</div>'
    f'<div class="plate abs" style="left:920px;top:620px;width:520px;height:455px;padding:40px 44px;font-size:21px;line-height:1.8"><div class="kick" style="font-size:15px;margin-bottom:10px">Details</div>'
    + "".join(f'<span class="gold">✦</span>&nbsp; {t}<br>' for t in ["US Letter + A4 sizes", "27 pages in each PDF", "Instant digital download", "Print as many as you need", "Personal use"])
    + '</div>', W, H)
PW, PH = 1000, 1500
PINS = {
    "pin_01": doc(banner(40, 40, 920, HNY, 56, 26) + confetti(PW, 300, 20, 5) + sheet(2, 60, 640, 440, -7) + sheet(17, 500, 640, 440, 7) + sheet(5, 280, 820, 440, 0, 2)
                  + plate(80, 250, 840, 340, "Printable party kit", "New Year's Eve Party", f"27 pages to ring in {YEAR}", 84, 7) + badge(780, 540, 170, "27", "PAGES"), PW, PH),
    "pin_02": doc(sheet(5, 50, 470, 560, -5) + sheet(6, 400, 560, 560, 6)
                  + plate(80, 80, 840, 330, "New Year's Eve party game", "New Year's Bingo", "8 printable cards + caller slips", 88), PW, PH),
    "pin_03": doc(sheet(17, 50, 470, 540, -5) + sheet(15, 420, 560, 540, 6)
                  + plate(80, 80, 840, 330, "New Year's Eve idea", "Countdown to Midnight", "bag tags for every hour + Toast or Tell cards", 76), PW, PH),
}


# ---------------------------------------------------------------- conversion pins: search-phrase headline, product big and legible, CTA strip
PAGE_AR = 11 / 8.5


def crop(n, x, y, w, h, fx, fy, pw, deg=0, z=2):
    """show part of page n: pw = rendered page width in px, (fx, fy) = top-left of the crop as a fraction of the page"""
    return (f'<div class="sheet" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;z-index:{z};transform:rotate({deg}deg);'
            f'background:url({pp(n)}) {-fx * pw:.0f}px {-fy * pw * PAGE_AR:.0f}px/{pw}px auto no-repeat"></div>')


def headline(y, kick, title, ts=96, sub="", h=None):
    return (f'<div class="abs" style="left:50px;right:50px;top:{y}px;text-align:center;z-index:8">'
            f'<div class="kick" style="font-size:22px">{kick}</div>'
            f'<div class="bod gold" style="font-size:{ts}px;line-height:1.02;margin:10px 0 8px">{title}</div>'
            + (f'<div class="bod" style="font-style:italic;font-size:34px;color:{SOFT}">{sub}</div>' if sub else "") + '</div>')


def cta(y=1372, text="Instant download · Print at home"):
    return (f'<div class="abs" style="left:0;right:0;top:{y}px;height:128px;background:{GRAD};display:flex;align-items:center;justify-content:center;'
            f'gap:22px;z-index:9;color:{INK};font-size:30px;font-weight:700;letter-spacing:.16em;text-transform:uppercase">{text}<span style="font-size:40px">&rarr;</span></div>')


def step(x, y, n, title, txt):
    return (f'<div class="abs" style="left:{x}px;top:{y}px;width:280px;text-align:center;z-index:8">'
            f'<div class="badge" style="position:relative;margin:0 auto;width:84px;height:84px"><span class="bod" style="font-size:44px;font-weight:700">{n}</span></div>'
            f'<div class="bod gold" style="font-size:36px;margin-top:12px">{title}</div><div style="font-size:23px;line-height:1.3;margin-top:4px">{txt}</div></div>')


CHECK = ["Bingo &amp; trivia games", "Invitations &amp; signs", "Banner &amp; cupcake toppers", "Countdown bag tags", "Photo booth props", "Resolution cards"]
PINS2 = {
    "pin_04": doc(headline(60, "New Year's Eve at home", f"27 Printables for Your NYE Party", 84)
                  + f'<div class="plate abs" style="left:70px;top:390px;width:400px;height:560px;padding:40px 34px;z-index:6">'
                  + "".join(f'<div style="font-size:27px;padding:12px 0;border-bottom:1px solid rgba(201,166,92,.35)"><span class="gold">&#10003;</span>&nbsp; {t}</div>' for t in CHECK) + '</div>'
                  + sheet(2, 520, 380, 410, 4, 3) + sheet(5, 500, 860, 430, -3, 2) + sheet(20, 120, 990, 360, -6, 1) + cta(), PW, PH),
    "pin_05": doc(headline(55, "Print tonight, play at midnight", "New Year's Eve Games", 92, "for adults, families &amp; kids")
                  + crop(5, 80, 400, 840, 520, .07, .045, 1000, -2, 3) + crop(10, 140, 860, 780, 470, .06, .2, 1000, 2, 2)
                  + badge(780, 330, 180, "8", "BINGO CARDS") + cta(), PW, PH),
    "pin_06": doc(headline(50, "Easy New Year's Eve idea", "Countdown to Midnight Bags", 80)
                  + crop(17, 105, 300, 790, 711, .088, .088, 960, 0, 3)
                  + step(40, 1060, 1, "Print", "the 6 hourly tags") + step(360, 1060, 2, "Fill", "a bag for every hour") + step(680, 1060, 3, "Open", "one bag each hour until midnight")
                  + cta(), PW, PH),
    "pin_07": doc(headline(330, "Printable party decor", "Ring in 2027 in Art Deco Style", 82)
                  + banner(30, 40, 940, HNY, 56, 30) + confetti(PW, 300, 18, 9)
                  + crop(20, 106, 590, 788, 500, .106, .118, 1000, -2, 2) + crop(18, 171, 1000, 658, 385, .088, .1, 800, 2, 3) + cta(), PW, PH),
    "pin_08": doc(headline(60, "Welcome guests in style", f"New Year's Eve 2027 Welcome Sign", 74)
                  + sheet(2, 190, 330, 620, 0, 3) + badge(760, 300, 190, "27", "PAGES")
                  + f'<div class="abs" style="left:0;right:0;top:1150px;text-align:center;z-index:8;font-size:28px;letter-spacing:.22em;color:#D9BE7C">'
                    f'+ GAMES · INVITATIONS · BANNER · TOPPERS</div>' + cta(), PW, PH),
}
PINS.update(PINS2)

if __name__ == "__main__":
    B.W, B.H = 8.5, 11
    os.makedirs("listing_html", exist_ok=True)
    for k, v in {**IMGS, **PINS}.items():
        open(f"listing_html/{k}.html", "w").write(v)
    print(len(IMGS), "images,", len(PINS), "pins")
