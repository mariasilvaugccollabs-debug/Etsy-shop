"""Builds Etsy listing images, Pinterest pins and the buyer delivery PDF as HTML pages."""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
TEMPLATE_LINK = "https://canva.link/ujouhptpwkzehct"

RED, PINK, LIGHT, CREAM, DARK = "#C8102E", "#E8507A", "#F6C6D0", "#FFF6F1", "#8E0E22"
BURG, ICY = "#6D1A36", "#CFE3EE"

FONTS = ('<link href="https://fonts.googleapis.com/css2?family=Shrikhand&family=Playfair+Display:ital,wght@0,500;1,400'
         '&family=Montserrat:wght@500;700&display=block" rel="stylesheet">')

BASE_CSS = f"""
*{{box-sizing:border-box;margin:0;padding:0}}
body{{font-family:Montserrat,sans-serif;color:{DARK}}}
.canvas{{position:relative;overflow:hidden;background:{CREAM}}}
.stripes{{background:repeating-linear-gradient(45deg,{RED} 0 34px,{LIGHT} 34px 68px)}}
.stripes-icy{{background:repeating-linear-gradient(45deg,{BURG} 0 34px,{ICY} 34px 68px)}}
.card{{position:absolute;box-shadow:0 30px 60px rgba(90,10,25,.28),0 6px 14px rgba(90,10,25,.18);border-radius:6px}}
.script{{font-family:Shrikhand,serif;color:{RED};line-height:1}}
.serif{{font-family:'Playfair Display',serif;font-style:italic}}
.caps{{font-weight:700;letter-spacing:.18em;text-transform:uppercase}}
.pill{{display:inline-block;background:{RED};color:#fff;border-radius:999px;font-weight:700;letter-spacing:.12em;text-transform:uppercase}}
.center{{position:absolute;left:0;right:0;text-align:center}}
"""


def img(n):
    return f"src/p{n}.png"


def card(n, left, top, w, rot=0, z=1):
    return (f'<img class="card" src="{img(n)}" style="left:{left}px;top:{top}px;width:{w}px;'
            f'transform:rotate({rot}deg);z-index:{z}">')


def page(w, h, body, extra_css=""):
    return (f'<!DOCTYPE html><html><head><meta charset="utf-8">{FONTS}<style>{BASE_CSS}{extra_css}'
            f'html,body{{width:{w}px;height:{h}px}}</style></head><body>'
            f'<div class="canvas" style="width:{w}px;height:{h}px">{body}</div></body></html>')


def sparkle(x, y, s, c):
    return (f'<svg style="position:absolute;left:{x}px;top:{y}px" width="{s}" height="{s}" viewBox="0 0 10 10">'
            f'<path d="M5 0C5.75 4.25 5.75 4.25 10 5 5.75 5.75 5.75 5.75 5 10 4.25 5.75 4.25 5.75 0 5 4.25 4.25 4.25 4.25 5 0Z" fill="{c}"/></svg>')


S = 2000  # Etsy square listing image

listing = {}

# 1. Hero
listing["01_hero"] = page(S, S, f"""
<div class="stripes" style="position:absolute;inset:0"></div>
<div style="position:absolute;inset:56px;background:{CREAM};border-radius:40px"></div>
<div class="center caps" style="top:150px;font-size:44px;color:{PINK}">Editable Canva Template</div>
<div class="center script" style="top:225px;font-size:128px">Christmas Photo Card</div>
{card(2, 1020, 560, 660, 6, 1)}
{card(1, 330, 520, 760, -4, 2)}
<div class="center" style="top:1700px">
  <span class="pill" style="font-size:38px;padding:26px 48px;margin:0 10px">Edit in Canva</span>
  <span class="pill" style="font-size:38px;padding:26px 48px;margin:0 10px;background:{PINK}">5x7 · Front + Back</span>
  <span class="pill" style="font-size:38px;padding:26px 48px;margin:0 10px;background:{DARK}">Instant Download</span>
</div>
{sparkle(180,260,60,PINK)}{sparkle(1760,300,46,RED)}{sparkle(200,1560,44,RED)}{sparkle(1780,1580,60,PINK)}
""")

# 2. Front & back
listing["02_front_back"] = page(S, S, f"""
<div class="center script" style="top:140px;font-size:120px">Front &amp; Back</div>
<div class="center serif" style="top:290px;font-size:52px">1 photo on the front · 3 photos + your message on the back</div>
{card(1, 170, 470, 790)}{card(2, 1040, 470, 790)}
<div class="caps" style="position:absolute;left:170px;width:790px;top:1640px;text-align:center;font-size:40px;color:{PINK}">Front</div>
<div class="caps" style="position:absolute;left:1040px;width:790px;top:1640px;text-align:center;font-size:40px;color:{PINK}">Back</div>
<div class="center caps" style="top:1800px;font-size:34px;color:{DARK}">Everything is editable: photos · text · colours · fonts</div>
""")

# 3. Two colourways
listing["03_two_palettes"] = page(S, S, f"""
<div class="center caps" style="top:140px;font-size:44px;color:{PINK}">Included in your download</div>
<div class="center script" style="top:210px;font-size:130px">2 Colour Palettes</div>
{card(1, 170, 480, 790, -2)}{card(3, 1040, 480, 790, 2)}
<div style="position:absolute;left:170px;width:790px;top:1660px;text-align:center">
  <div class="serif" style="font-size:56px;color:{RED}">Cherry Red &amp; Pink</div></div>
<div style="position:absolute;left:1040px;width:790px;top:1660px;text-align:center">
  <div class="serif" style="font-size:56px;color:{BURG}">Burgundy &amp; Icy Blue</div></div>
""")

# 4. What you get
items = [
    ("Front design", "1 photo, greeting, family name &amp; year"),
    ("Back design", "3 photos, personal message &amp; names"),
    ("2 colour palettes", "Cherry Red &amp; Pink · Burgundy &amp; Icy Blue"),
    ("5x7 inch size", "Fits standard A7 envelopes"),
    ("Canva template link", "Works with a FREE Canva account"),
    ("Step-by-step guide", "Easy instructions included in the PDF"),
]
rows = "".join(
    f'<div style="display:flex;align-items:center;margin-bottom:46px">'
    f'<div style="width:74px;height:74px;border-radius:50%;background:{RED};color:#fff;font-size:40px;font-weight:700;'
    f'display:flex;align-items:center;justify-content:center;flex:none">✓</div>'
    f'<div style="margin-left:36px"><div style="font-size:50px;font-weight:700;color:{DARK}">{t}</div>'
    f'<div class="serif" style="font-size:42px;color:{PINK};margin-top:6px">{d}</div></div></div>'
    for t, d in items)
listing["04_what_you_get"] = page(S, S, f"""
<div class="stripes" style="position:absolute;left:0;top:0;bottom:0;width:860px"></div>
{card(1, 120, 330, 620, -3)}
<div style="position:absolute;left:960px;top:200px;width:960px">
  <div class="script" style="font-size:120px;margin-bottom:80px">What You Get</div>
  {rows}
</div>
""")

# 5. How it works
steps = [
    ("1", "Download", "Get the PDF instantly after purchase and click your template link."),
    ("2", "Edit in Canva", "Drag &amp; drop your photos and change the text. Free account works!"),
    ("3", "Print or Send", "Download as PDF to print, or PNG/JPG to share digitally."),
]
cols = "".join(
    f'<div style="width:560px;text-align:center;margin:0 20px">'
    f'<div class="script" style="width:200px;height:200px;margin:0 auto 50px;border-radius:50%;background:{RED};color:#fff;'
    f'font-size:110px;display:flex;align-items:center;justify-content:center">{n}</div>'
    f'<div style="font-size:60px;font-weight:700;margin-bottom:24px">{t}</div>'
    f'<div class="serif" style="font-size:44px;line-height:1.35;color:{DARK}">{d}</div></div>'
    for n, t, d in steps)
listing["05_how_it_works"] = page(S, S, f"""
<div class="stripes" style="position:absolute;left:0;right:0;top:0;height:60px"></div>
<div class="stripes" style="position:absolute;left:0;right:0;bottom:0;height:60px"></div>
<div class="center script" style="top:230px;font-size:140px">How It Works</div>
<div class="center serif" style="top:420px;font-size:56px">No design skills needed · ready in minutes</div>
<div style="position:absolute;top:700px;left:0;right:0;display:flex;justify-content:center">{cols}</div>
<div class="center" style="top:1640px"><span class="pill" style="font-size:44px;padding:32px 64px">Instant Download · Edit Today</span></div>
""")

# 6. Digital version on a phone
listing["06_digital"] = page(S, S, f"""
<div class="stripes" style="position:absolute;inset:0"></div>
<div style="position:absolute;inset:56px;background:{CREAM};border-radius:40px"></div>
<div style="position:absolute;left:170px;top:260px;width:820px">
  <div class="caps" style="font-size:42px;color:{PINK};margin-bottom:30px">Print it or go digital</div>
  <div class="script" style="font-size:132px;line-height:1.05">Send it in seconds</div>
  <div class="serif" style="font-size:54px;line-height:1.4;margin-top:50px">Share your card on WhatsApp, Messenger, email or Instagram. Perfect for last-minute greetings!</div>
  <div style="margin-top:70px"><span class="pill" style="font-size:38px;padding:26px 50px">PNG · JPG · PDF</span></div>
</div>
<div style="position:absolute;left:1120px;top:200px;width:700px;height:1440px;background:#1f1a1a;border-radius:110px;
            box-shadow:0 40px 80px rgba(60,10,20,.35);padding:34px">
  <div style="width:100%;height:100%;border-radius:80px;overflow:hidden;background:#EFE6DE;position:relative">
    <img src="{img(1)}" style="position:absolute;top:0;left:0;width:100%;height:100%;object-fit:contain">
    <div style="position:absolute;top:30px;left:50%;transform:translateX(-50%);width:200px;height:54px;background:#1f1a1a;border-radius:30px"></div>
  </div>
</div>
""")

# Pinterest pins 1000x1500
P_W, P_H = 1000, 1500
pins = {}
pins["pin_01"] = page(P_W, P_H, f"""
<div class="stripes" style="position:absolute;inset:0"></div>
<div style="position:absolute;inset:30px;background:{CREAM};border-radius:30px"></div>
<div class="center caps" style="top:90px;font-size:30px;color:{PINK}">Editable in Canva</div>
<div class="center script" style="top:140px;font-size:96px;line-height:1">Christmas<br>Photo Card</div>
{card(1, 230, 410, 540, -3)}
<div class="center" style="top:1250px"><span class="pill" style="font-size:30px;padding:22px 40px">Instant Download · 5x7</span></div>
<div class="center serif" style="top:1360px;font-size:36px">Add your photo in minutes ✨</div>
""")
pins["pin_02"] = page(P_W, P_H, f"""
<div class="center script" style="top:80px;font-size:84px;line-height:1.05">Merry &amp; Bright<br>Family Card</div>
{card(1, 70, 360, 430, -4, 2)}{card(2, 500, 400, 430, 4, 1)}
<div class="center serif" style="top:1080px;font-size:42px">Front + back · 4 photos</div>
<div class="center" style="top:1180px"><span class="pill" style="font-size:30px;padding:22px 40px">2 colour palettes included</span></div>
<div class="center caps" style="top:1330px;font-size:28px;color:{PINK}">Print at home or send digitally</div>
""")
pins["pin_03"] = page(P_W, P_H, f"""
<div class="stripes-icy" style="position:absolute;inset:0"></div>
<div style="position:absolute;inset:30px;background:#F7FAFC;border-radius:30px"></div>
<div class="center caps" style="top:90px;font-size:30px;color:#7FA7BF">Burgundy &amp; Icy Blue</div>
<div class="center script" style="top:140px;font-size:90px;line-height:1;color:{BURG}">Last-Minute<br>Christmas Card</div>
{card(3, 230, 410, 540, 3)}
<div class="center" style="top:1250px"><span class="pill" style="font-size:30px;padding:22px 40px;background:{BURG}">Edit in Canva · Free account</span></div>
<div class="center serif" style="top:1360px;font-size:36px;color:{BURG}">Ready to send in 10 minutes</div>
""")

# Delivery PDF (US Letter, 2 pages)
L_W, L_H = 816, 1056
pdf_css = f"""
.pg{{width:{L_W}px;height:{L_H}px;position:relative;overflow:hidden;background:{CREAM};page-break-after:always}}
.btn{{display:inline-block;background:{RED};color:#fff;text-decoration:none;border-radius:999px;font-weight:700;
      letter-spacing:.14em;font-size:20px;padding:22px 44px}}
.step{{display:flex;margin-bottom:22px}}
.num{{flex:none;width:40px;height:40px;border-radius:50%;background:{RED};color:#fff;font-weight:700;font-size:18px;
      display:flex;align-items:center;justify-content:center;margin-right:18px}}
.txt{{font-size:16px;line-height:1.5}}
h2{{font-family:Shrikhand,serif;color:{RED};font-weight:400;font-size:34px;margin:0 0 18px}}
@page{{size:8.5in 11in;margin:0}}
"""
pdf_body = f"""
<div class="pg">
  <div class="stripes" style="position:absolute;inset:0"></div>
  <div style="position:absolute;inset:26px;background:{CREAM};border-radius:22px"></div>
  <div style="position:absolute;left:80px;right:80px;top:80px;text-align:center">
    <div class="caps" style="font-size:15px;color:{PINK}">Thank you for your purchase</div>
    <div class="script" style="font-size:62px;margin-top:14px">Wrapped With Love</div>
    <div class="serif" style="font-size:22px;margin-top:10px">Editable Christmas Photo Card · 5x7</div>
    <div style="margin-top:44px"><a class="btn" href="{TEMPLATE_LINK}">ACCESS YOUR TEMPLATE</a></div>
    <div style="font-size:13px;margin-top:14px;color:{DARK}">or copy this link: <a href="{TEMPLATE_LINK}" style="color:{RED}">{TEMPLATE_LINK}</a></div>
  </div>
  <div style="position:absolute;left:110px;right:110px;top:430px">
    <h2>How to edit your card</h2>
    <div class="step"><div class="num">1</div><div class="txt">Click <b>Access your template</b>. Log in to Canva or create a <b>free account</b>.</div></div>
    <div class="step"><div class="num">2</div><div class="txt">Click <b>Use template</b>. A copy opens in your own Canva account.</div></div>
    <div class="step"><div class="num">3</div><div class="txt">Replace the photos: go to <b>Uploads</b>, upload your photo and <b>drag it onto the sample photo</b>.</div></div>
    <div class="step"><div class="num">4</div><div class="txt">Double-click any text to edit the greeting, names, year and message.</div></div>
    <div class="step"><div class="num">5</div><div class="txt">Pick your palette: pages 1–2 are <b>Cherry Red &amp; Pink</b>, pages 3–4 are <b>Burgundy &amp; Icy Blue</b>. Delete the pages you don't need.</div></div>
    <div class="step"><div class="num">6</div><div class="txt">Click <b>Share → Download</b>: <b>PDF Print</b> for printing, <b>PNG/JPG</b> to send digitally.</div></div>
  </div>
</div>
<div class="pg">
  <div class="stripes" style="position:absolute;left:0;right:0;top:0;height:26px"></div>
  <div class="stripes" style="position:absolute;left:0;right:0;bottom:0;height:26px"></div>
  <div style="position:absolute;left:110px;right:110px;top:90px">
    <h2>Printing tips</h2>
    <div class="txt">• Print on <b>cardstock</b> (250–350 gsm / 80–110 lb) for a premium feel.<br>
    • At home: choose <b>Actual size / 100%</b> and the highest print quality.<br>
    • At a print shop or online printer: upload the <b>PDF Print</b> file and ask for 5x7" cards.<br>
    • Want borderless cards? Download with <b>Crop marks and bleed</b> turned on.</div>
    <h2 style="margin-top:40px">Sending digitally</h2>
    <div class="txt">Download as <b>PNG</b> and share on WhatsApp, Messenger, email or Instagram.</div>
    <h2 style="margin-top:40px">Terms of use</h2>
    <div class="txt">This template is for <b>personal use only</b>. You may print and share your own personalised cards.
    You may not resell, share or distribute the template link or the editable files.</div>
    <h2 style="margin-top:40px">Need help?</h2>
    <div class="txt">Send me a message on Etsy. I'm happy to help!<br>
    If you love your card, a review means the world to a small shop. ❤</div>
  </div>
  <div class="center script" style="bottom:90px;font-size:40px">Merry &amp; Bright!</div>
</div>
"""
delivery = (f'<!DOCTYPE html><html><head><meta charset="utf-8">{FONTS}<style>{BASE_CSS}{pdf_css}</style></head>'
            f'<body>{pdf_body}</body></html>')

os.makedirs(os.path.join(HERE, "html"), exist_ok=True)
for group in (listing, pins):
    for name, html in group.items():
        open(os.path.join(HERE, f"{name}.html"), "w").write(html.replace('src="src/', 'src="src/'))
open(os.path.join(HERE, "delivery.html"), "w").write(delivery)
print("ok", list(listing), list(pins))
