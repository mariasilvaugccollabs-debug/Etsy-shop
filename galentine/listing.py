"""Listing images (1500x1125 @2x) and pins (1000x1500) for the Galentine's games. python3 listing.py && node listing_render.js"""
import os
RED, PINK, ROSE, INK, CREAM = "#C8364E", "#F4B6C2", "#E87A8E", "#4A2C32", "#FFF9F5"
FONTS = ('<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,600;1,500;1,600'
         '&family=Dancing+Script:wght@700&family=Montserrat:wght@500;600;700;800&display=block" rel="stylesheet">')
CSS = f"""*{{box-sizing:border-box;margin:0;padding:0}}body{{font-family:Montserrat;color:{INK}}}
.pg{{position:relative;overflow:hidden;background:{CREAM}}}.abs{{position:absolute}}
.sheet{{position:absolute;box-shadow:0 14px 34px rgba(120,40,60,.28);border-radius:4px}}
.dance{{font-family:'Dancing Script';color:{RED};line-height:1}}.kick{{letter-spacing:.3em;text-transform:uppercase;font-weight:700;color:{ROSE}}}
.serif{{font-family:'Cormorant Garamond';font-style:italic}}
.card{{background:rgba(255,249,245,.94);border-radius:28px;box-shadow:0 10px 30px rgba(120,40,60,.18)}}
.badge{{position:absolute;border-radius:50%;background:{RED};color:#fff;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;
box-shadow:0 8px 20px rgba(120,40,60,.3);border:4px dashed #fff;outline:6px solid {RED}}}"""


def pp(n):
    return f"../out/prev/p{n:02d}.png"


def sheet(n, x, y, w, deg=0, z=1):
    return f'<img class="sheet" src="{pp(n)}" style="left:{x}px;top:{y}px;width:{w}px;transform:rotate({deg}deg);z-index:{z}">'


def img(f, x, y, w, deg=0, z=5):
    return f'<img class="abs" src="../assets/{f}" style="left:{x}px;top:{y}px;width:{w}px;transform:rotate({deg}deg);z-index:{z}">'


def doc(body, w, h, bg="Paper_02_Pink_Gingham"):
    bgs = f"background:url(../assets/{bg}.jpg) center/{min(w, h) * 0.9:.0f}px" if bg else ""
    return (f'<!DOCTYPE html><html><head><meta charset="utf-8">{FONTS}<style>{CSS}</style></head><body>'
            f'<div class="pg" style="width:{w}px;height:{h}px;{bgs}">{body}</div></body></html>')


def title_card(x, y, w, h, kick, title, sub, ts=88):
    return (f'<div class="card abs" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;display:flex;flex-direction:column;align-items:center;'
            f'justify-content:center;text-align:center;z-index:3;padding:20px"><div class="kick" style="font-size:17px">{kick}</div>'
            f'<div class="dance" style="font-size:{ts}px;margin:10px 0">{title}</div><div class="serif" style="font-size:27px">{sub}</div></div>')


def badge(x, y, d, big, small):
    return (f'<div class="badge" style="left:{x}px;top:{y}px;width:{d}px;height:{d}px;z-index:9"><div style="font-family:Cormorant Garamond;font-weight:600;'
            f'font-size:{d * .36:.0f}px;line-height:1">{big}</div><div style="font-size:{d * .1:.0f}px;font-weight:700;letter-spacing:.15em">{small}</div></div>')


W, H = 1500, 1125
IMGS = {}
# 1 hero
IMGS["01_hero"] = doc(
    sheet(2, 70, 260, 430, -9) + sheet(11, 1000, 250, 430, 8) + sheet(10, 300, 330, 430, -3, 2) + sheet(18, 770, 330, 430, 4, 2)
    + title_card(380, 60, 740, 330, "Printable party pack", "Galentine's Games", "10 games for the sweetest girls' night", 104)
    + img("Bow_Satin_Pink.png", 330, 20, 190, -14) + img("Cherries.png", 1010, 250, 120, 10) + badge(1240, 40, 200, "25", "PAGES")
    + f'<div class="card abs" style="left:420px;top:960px;width:660px;height:110px;z-index:6;display:flex;align-items:center;justify-content:center;'
      f'font-size:22px;font-weight:700;letter-spacing:.14em;color:{RED}">PRINT AT HOME · US LETTER &amp; A4</div>', W, H)
# 2 everything inside
th = "".join(f'<img src="{pp(n)}" style="width:158px;box-shadow:0 5px 12px rgba(120,40,60,.25);border-radius:3px">' for n in range(1, 26))
IMGS["02_inside"] = doc(
    f'<div class="card abs" style="left:50px;top:40px;width:1400px;height:1045px;padding:30px 40px;text-align:center">'
    f'<div class="kick" style="font-size:16px">Everything inside</div><div class="dance" style="font-size:76px;margin:6px 0 22px">25 Printable Pages</div>'
    f'<div style="display:grid;grid-template-columns:repeat(7,158px);gap:8px 0;justify-content:space-between">{th}</div></div>', W, H)
# 3 bingo
IMGS["03_bingo"] = doc(
    sheet(3, 90, 250, 520, -6) + sheet(4, 890, 250, 520, 6) + sheet(2, 490, 190, 540, 0, 2)
    + title_card(70, 40, 470, 190, "8 unique cards", "Find a Gal Who…", "the ultimate ice-breaker bingo", 60)
    + badge(1200, 40, 190, "8", "CARDS") + img("Heart_Gingham.png", 1080, 860, 150, 12), W, H)
# 4 guessing games
IMGS["04_games"] = doc(
    sheet(10, 60, 170, 440, -5) + sheet(11, 530, 140, 440, 0, 2) + sheet(12, 1000, 170, 440, 5)
    + f'<div class="card abs" style="left:300px;top:900px;width:900px;height:170px;z-index:4;text-align:center;padding-top:22px">'
      f'<div class="dance" style="font-size:64px">Get to know your gals</div><div class="serif" style="font-size:26px;margin-top:8px">Who Knows Her Best · This or That · Most Likely To</div></div>'
    + img("Teacup.png", 40, 40, 170, -8) + img("Latte_Mug.png", 1290, 40, 160, 8), W, H)
# 5 word games
IMGS["05_word_games"] = doc(
    sheet(14, 70, 180, 430, -4) + sheet(15, 535, 150, 430, 0, 2) + sheet(16, 1000, 180, 430, 4)
    + f'<div class="card abs" style="left:300px;top:900px;width:900px;height:170px;z-index:4;text-align:center;padding-top:22px">'
      f'<div class="dance" style="font-size:64px">Word games &amp; laughs</div><div class="serif" style="font-size:26px;margin-top:8px">Word Scramble · Word Search · Bestie Fill-in-the-Blank · answer keys included</div></div>'
    + img("Love_Letter.png", 40, 30, 170, -8) + img("Candy_Heart_Xoxo.png", 1310, 40, 140, 10), W, H)
# 6 cards & awards
IMGS["06_cards_awards"] = doc(
    sheet(17, 90, 160, 470, -5) + sheet(20, 940, 160, 470, 5) + sheet(13, 520, 210, 460, 0, 2)
    + f'<div class="card abs" style="left:300px;top:900px;width:900px;height:170px;z-index:4;text-align:center;padding-top:22px">'
      f'<div class="dance" style="font-size:62px">Cards, awards &amp; questions</div><div class="serif" style="font-size:26px;margin-top:8px">24 Spill the Tea cards · 12 Gal Pal Awards · Would You Rather</div></div>'
    + img("Macarons.png", 40, 30, 180, -8) + img("Ring.png", 1310, 40, 140, 10), W, H)
# 7 invite & sign
IMGS["07_invite_sign"] = doc(
    sheet(24, 140, 150, 560, -4) + sheet(25, 800, 150, 560, 4)
    + f'<div class="card abs" style="left:360px;top:920px;width:780px;height:150px;z-index:4;text-align:center;padding-top:18px">'
      f'<div class="dance" style="font-size:60px">Invitation &amp; welcome sign</div><div class="serif" style="font-size:25px;margin-top:6px">plus a score sheet to crown the winner</div></div>'
    + img("Envelope_Wax_Seal.png", 30, 30, 200, -10) + img("Tulips_Wrapped.png", 1300, 20, 170, 8), W, H, "Paper_16_Ditsy_Hearts_Cream")
# 8 details
li = "".join(f'<div style="padding:9px 0">♡ {t}</div>' for t in [
    "Find a Gal Who Bingo (8 unique cards)", "Who Knows Her Best?", "This or That", "Most Likely To", "Would You Rather",
    "Love Word Scramble", "Galentine's Word Search", "Bestie Fill-in-the-Blank", "24 Spill the Tea cards", "12 Gal Pal Awards",
    "Fill-in invitation, welcome sign &amp; score sheet", "Host guide &amp; answer keys"])
ho = "".join(f'<div style="display:flex;gap:16px;align-items:center;padding:12px 0"><div class="badge" style="position:static;width:58px;height:58px;outline-width:3px;border-width:2px;font-size:24px;font-weight:700;flex:none">{i}</div><div style="font-size:21px">{t}</div></div>'
             for i, t in enumerate(["Download your 2 PDF files", "Print at home or at a print shop", "Cut, play &amp; celebrate!"], 1))
IMGS["08_details"] = doc(
    f'<div class="card abs" style="left:60px;top:50px;width:820px;height:1025px;padding:46px 56px"><div class="kick" style="font-size:16px">What\'s included</div>'
    f'<div class="dance" style="font-size:66px;margin:8px 0 18px">Galentine\'s Games</div><div style="font-size:25px;font-weight:600;line-height:1.25">{li}</div></div>'
    f'<div class="card abs" style="left:920px;top:50px;width:520px;height:560px;padding:40px 44px"><div class="kick" style="font-size:16px;margin-bottom:12px">How it works</div>{ho}</div>'
    f'<div class="card abs" style="left:920px;top:640px;width:520px;height:435px;padding:40px 44px;font-size:20px;line-height:1.75"><div class="kick" style="font-size:16px;margin-bottom:10px">Details</div>'
    f'♡ US Letter + A4 sizes<br>♡ 25 pages in each PDF<br>♡ Instant digital download<br>♡ Print as many as you need<br>♡ Personal use</div>'
    + img("Heart_Wreath.png", 1290, 470, 160, 8), W, H)
# pins
PW, PH = 1000, 1500
PINS = {
    "pin_01": doc(sheet(2, 60, 520, 470, -7) + sheet(10, 470, 540, 470, 6) + sheet(18, 250, 760, 500, 0, 2)
                  + title_card(90, 80, 820, 400, "Printable party pack", "Galentine's Party Games", "10 games for the sweetest girls' night", 96)
                  + img("Bow_Satin_Pink.png", 40, 30, 200, -14) + badge(760, 380, 190, "25", "PAGES"), PW, PH),
    "pin_02": doc(sheet(3, 50, 480, 560, -5) + sheet(4, 400, 560, 560, 6)
                  + title_card(90, 80, 820, 340, "Galentine's party idea", "Find a Gal Who… Bingo", "the easiest ice-breaker for girls' night", 84)
                  + img("Heart_Gingham.png", 800, 40, 160, 14), PW, PH),
    "pin_03": doc(sheet(17, 50, 470, 520, -5) + sheet(20, 430, 560, 520, 6)
                  + title_card(90, 80, 820, 330, "Girls' night conversation starters", "Spill the Tea Cards", "24 questions + 12 Gal Pal Awards", 88)
                  + img("Teacup.png", 40, 40, 170, -10), PW, PH),
}

if __name__ == "__main__":
    os.makedirs("listing_html", exist_ok=True)
    for k, v in {**IMGS, **PINS}.items():
        open(f"listing_html/{k}.html", "w").write(v)
    print(len(IMGS), "images,", len(PINS), "pins")
