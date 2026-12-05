"""Listing images + pins for the Wedding Budget Planner. python3 listing.py && node ../galentine/listing_render.js style (local render.js)"""
import os
RED, ROSE, PINK, BLUSH, CREAM, INK = "#C8364E", "#E87A8E", "#F4B6C2", "#FDEEF1", "#FFF9F5", "#4A2C32"
FONTS = ('<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,600;1,500;1,600'
         '&family=Dancing+Script:wght@700&family=Montserrat:wght@500;600;700&display=block" rel="stylesheet">')
CSS = f"""*{{box-sizing:border-box;margin:0;padding:0}}body{{font-family:Montserrat;color:{INK}}}
.pg{{position:relative;overflow:hidden;background:radial-gradient(circle at 30% 20%,#FFFDFB,{BLUSH} 75%)}}.abs{{position:absolute}}
.dance{{font-family:'Dancing Script';color:{RED};line-height:1.05}}.kick{{letter-spacing:.3em;text-transform:uppercase;font-weight:700;color:{ROSE}}}
.serif{{font-family:'Cormorant Garamond';font-style:italic}}
.card{{background:rgba(255,253,251,.95);border-radius:26px;box-shadow:0 10px 30px rgba(120,40,60,.14)}}
.shot{{position:absolute;background:#fff;border-radius:10px;box-shadow:0 16px 40px rgba(120,40,60,.25);border:10px solid #fff;object-fit:cover;object-position:top left}}
.lap{{position:absolute;background:#2E2A2B;border-radius:22px 22px 6px 6px;padding:18px 18px 26px}}
.lap img{{display:block;width:100%;height:100%;object-fit:cover;object-position:top left;border-radius:4px;background:#fff}}
.base{{position:absolute;height:22px;background:linear-gradient(#D9D4D5,#A9A3A5);border-radius:0 0 30px 30px}}
.pill{{position:absolute;background:{RED};color:#fff;border-radius:40px;padding:12px 24px;font-weight:700;font-size:19px;letter-spacing:.06em;box-shadow:0 6px 16px rgba(120,40,60,.3)}}
.note{{position:absolute;background:#fff;border-left:6px solid {RED};border-radius:12px;padding:14px 20px;font-size:20px;font-weight:600;box-shadow:0 8px 20px rgba(120,40,60,.18);max-width:330px;line-height:1.35}}"""


def S(n):
    return f"../prev/shot_{n}.png"


def doc(body, w, h):
    return (f'<!DOCTYPE html><html><head><meta charset="utf-8">{FONTS}<style>{CSS}</style></head><body>'
            f'<div class="pg" style="width:{w}px;height:{h}px">{body}</div></body></html>')


def img(f, x, y, w, deg=0, z=5):
    return f'<img class="abs" src="../../galentine/assets/{f}.png" style="left:{x}px;top:{y}px;width:{w}px;transform:rotate({deg}deg);z-index:{z}">'


def laptop(shot, x, y, w):
    h = w * 0.6
    return (f'<div class="lap" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;z-index:2"><img src="{S(shot)}"></div>'
            f'<div class="base" style="left:{x - w * .06}px;top:{y + h}px;width:{w * 1.12}px;z-index:2"></div>')


def shot(n, x, y, w, h, z=2):
    return f'<img class="shot" src="{S(n)}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;z-index:{z}">'


def title(x, y, w, kick, t, sub, ts=80, al="left"):
    return (f'<div class="abs" style="left:{x}px;top:{y}px;width:{w}px;text-align:{al};z-index:4"><div class="kick" style="font-size:17px">{kick}</div>'
            f'<div class="dance" style="font-size:{ts}px;margin:8px 0">{t}</div><div class="serif" style="font-size:28px">{sub}</div></div>')


W, H = 1500, 1125
IMGS = {
    "01_hero": doc(title(80, 70, 700, "Excel &amp; Google Sheets", "Wedding Budget Planner", "budget · guests · vendors · checklist", 92)
                   + laptop("dashboard", 430, 420, 960) + img("Rose_Bouquet", 60, 520, 330, -8) + img("Ring", 1230, 70, 190, 10)
                   + '<div class="pill" style="left:90px;top:372px">AUTOMATIC CALCULATIONS</div>'
                   + '<div class="pill" style="left:480px;top:372px;background:#E87A8E">ANY CURRENCY</div>', W, H),
    "02_dashboard": doc(title(70, 50, 900, "Your budget at a glance", "Smart Dashboard", "", 72)
                        + shot("dashboard", 70, 230, 1360, 756)
                        + '<div class="note" style="left:980px;top:60px">Countdown to the big day &amp; planning progress</div>'
                        + '<div class="note" style="left:60px;top:1000px;max-width:520px">See what\'s left in your budget</div>'
                        + '<div class="note" style="left:760px;top:1000px;max-width:640px">Over or on track for every category</div>', W, H),
    "03_expenses": doc(title(70, 50, 1360, "Track every cost", "Expenses Tracker", "estimate · actual · paid · still to pay · due dates", 72, "center")
                       + shot("expenses", 70, 290, 1360, 680)
                       + '<div class="note" style="left:560px;top:1000px;max-width:420px;text-align:center">Overdue payments turn red</div>'
                       + img("Envelope_Wax_Seal", 40, 40, 170, -10) + img("Love_Letter", 1300, 40, 160, 10), W, H),
    "04_guests": doc(title(70, 50, 1360, "RSVPs made easy", "Guest List", "plus ones · meals · tables · gifts · thank-you notes", 72, "center")
                     + shot("guests", 70, 290, 1360, 680)
                     + '<div class="note" style="left:470px;top:1000px;max-width:600px;text-align:center">Head count updates on the Dashboard</div>'
                     + img("Tulips_Wrapped", 40, 30, 160, -10) + img("Heart_Wreath", 1300, 40, 160, 8), W, H),
    "05_vendors_checklist": doc(title(70, 50, 1360, "Stay organised", "Vendors &amp; Checklist", "contacts, deposits, contracts and a 42-task planning timeline", 72, "center")
                                + shot("vendors", 50, 300, 820, 640) + shot("checklist", 900, 300, 560, 760, 3)
                                + img("Cheers", 40, 30, 160, -10) + img("Tiered_Cake", 1300, 40, 150, 8), W, H),
}
li = "".join(f'<div style="padding:8px 0">♡ {t}</div>' for t in [
    "Start Here guide", "Dashboard with countdown &amp; charts", "Budget by category (editable %)", "Expenses tracker with due dates",
    "Guest list with RSVP &amp; meal tracking", "Vendor contacts &amp; contracts", "42-task planning checklist", "Sample rows to show you how"])
ho = "".join(f'<div style="display:flex;gap:16px;align-items:center;padding:12px 0"><div style="width:52px;height:52px;border-radius:50%;background:{RED};color:#fff;'
             f'display:flex;align-items:center;justify-content:center;font-size:22px;font-weight:700;flex:none">{i}</div><div style="font-size:20px">{t}</div></div>'
             for i, t in enumerate(["Download the .xlsx file", "Open it in Excel, or import it into Google Sheets", "Type in the pink cells: the rest is automatic"], 1))
IMGS["06_details"] = doc(
    f'<div class="card abs" style="left:60px;top:50px;width:780px;height:1025px;padding:46px 54px"><div class="kick" style="font-size:16px">What\'s included</div>'
    f'<div class="dance" style="font-size:62px;margin:8px 0 18px">Wedding Budget Planner</div><div style="font-size:24px;font-weight:600;line-height:1.3">{li}</div>'
    f'<div class="serif" style="font-size:22px;margin-top:22px">Works in any currency · no macros · no add-ons</div></div>'
    f'<div class="card abs" style="left:880px;top:50px;width:560px;height:560px;padding:40px 44px"><div class="kick" style="font-size:16px;margin-bottom:10px">How it works</div>{ho}</div>'
    f'<div class="card abs" style="left:880px;top:640px;width:560px;height:435px;padding:40px 44px;font-size:20px;line-height:1.75"><div class="kick" style="font-size:16px;margin-bottom:10px">You will need</div>'
    f'♡ Microsoft Excel, or<br>♡ a free Google account for Google Sheets<br>♡ A computer for the first setup</div>'
    + img("Ring", 1300, 900, 130, 10), W, H)
PW, PH = 1000, 1500
PINS = {
    "pin_01": doc(title(70, 80, 860, "Excel &amp; Google Sheets", "Wedding Budget Planner", "the easiest way to plan your wedding budget", 96, "center")
                  + laptop("dashboard", 90, 470, 820) + img("Rose_Bouquet", 30, 1010, 300, -8) + img("Ring", 740, 1080, 190, 10), PW, PH),
    "pin_02": doc(title(70, 80, 860, "Newly engaged?", "Plan Your Wedding Budget", "budget, guests, vendors &amp; checklist in one spreadsheet", 84, "center")
                  + shot("guests", 40, 470, 720, 430) + shot("expenses", 240, 860, 720, 430, 3) + img("Tulips_Wrapped", 780, 380, 180, 10), PW, PH),
}
if __name__ == "__main__":
    os.makedirs("listing_html", exist_ok=True)
    for k, v in {**IMGS, **PINS}.items():
        open(f"listing_html/{k}.html", "w").write(v)
    print(len(IMGS), "images,", len(PINS), "pins")
