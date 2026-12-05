"""Etsy listing images (1500x1125 css -> 3000x2250) + Pinterest pins (1000x1500) for the Valentine pack."""
import os, glob, random
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__))
F = os.path.join(HERE, "final", "Valentine_Watercolor_Clipart")
TH = os.path.join(HERE, "work2", "thumbs"); os.makedirs(TH, exist_ok=True)
L = os.path.join(HERE, "work2", "listing"); os.makedirs(L, exist_ok=True)

def th(rel, px=700):
    out = os.path.join(TH, rel.replace("/", "__"))
    if not os.path.exists(out):
        im = Image.open(os.path.join(F, rel)); im.thumbnail((px, px)); im.save(out)
    return "file://" + out

def I(n): return glob.glob(f"{F}/01_*/{n:02d}_*")[0].split(F + "/")[1]
def Wd(n): return glob.glob(f"{F}/02_*/{n:02d}_*")[0].split(F + "/")[1]
def Fr(n): return glob.glob(f"{F}/03_*/{n:02d}_*")[0].split(F + "/")[1]
def Pa(n): return glob.glob(f"{F}/04_*/Paper_{n:02d}_*")[0].split(F + "/")[1]

FONTS = ('<link href="https://fonts.googleapis.com/css2?family=Dancing+Script:wght@700&family=Shrikhand'
         '&family=Cormorant+Garamond:ital,wght@1,500;1,600&family=Montserrat:wght@500;600;700;800&display=block" rel="stylesheet">')
CSS = """*{box-sizing:border-box;margin:0;padding:0}body{font-family:Montserrat,sans-serif;color:#7A1426}
.pg{position:relative;overflow:hidden;background:#FFF5F2}
.abs{position:absolute}.c{text-align:center}
.script{font-family:'Dancing Script',cursive;color:#C8102E;font-weight:700;line-height:1}
.retro{font-family:Shrikhand;color:#D7263D;line-height:1}
.caps{font-weight:700;letter-spacing:.22em;text-transform:uppercase}
.serif{font-family:'Cormorant Garamond',serif;font-style:italic;font-weight:600}
.pill{display:inline-block;background:#C8102E;color:#fff;border-radius:999px;font-weight:700;letter-spacing:.14em;text-transform:uppercase}
.grid{display:grid;align-items:center;justify-items:center}.grid img{max-width:100%;max-height:100%;object-fit:contain}
.cell{width:100%;height:100%;display:flex;align-items:center;justify-content:center}
.sh{filter:drop-shadow(0 6px 10px rgba(122,20,38,.18))}
.gingham{background-color:#fff;background-image:linear-gradient(90deg,rgba(240,127,160,.35) 50%,transparent 50%),linear-gradient(rgba(240,127,160,.35) 50%,transparent 50%);background-size:40px 40px}"""

def page(name, w, h, body, bg=""):
    open(os.path.join(L, name + ".html"), "w").write(
        f"<!DOCTYPE html><html><head><meta charset='utf-8'>{FONTS}<style>{CSS}</style></head><body>"
        f"<div class='pg' style='width:{w}px;height:{h}px;{bg}'>{body}</div></body></html>")

def im(rel, x, y, w, deg=0, extra="", cls="sh"):
    return f"<img class='abs {cls}' src='{th(rel)}' style='left:{x}px;top:{y}px;width:{w}px;transform:rotate({deg}deg);{extra}'>"

def badge(x, y, d=190, top="151", bot="files"):
    return (f"<div class='abs c' style='left:{x}px;top:{y}px;width:{d}px;height:{d}px;border-radius:50%;background:#C8102E;color:#fff;"
            f"display:flex;flex-direction:column;align-items:center;justify-content:center;transform:rotate(-8deg);box-shadow:0 8px 18px rgba(122,20,38,.25)'>"
            f"<div style='font-family:Shrikhand;font-size:{d*0.36}px;line-height:1'>{top}</div><div class='caps' style='font-size:{d*0.085}px;margin-top:6px'>{bot}</div></div>")

W, H = 1500, 1125
# 01 hero
hero = [(I(21), 70, 60, 300, -6), (I(18), 1150, 40, 260, 8), (I(50), 80, 690, 250, -4), (I(66), 1180, 640, 250, 6),
        (I(14), 420, 30, 210, -10), (I(37), 900, 40, 200, 6), (I(58), 380, 820, 250, -6), (I(19), 960, 840, 180, 10),
        (I(42), 1310, 400, 120, 16), (I(28), 60, 420, 170, -12), (I(48), 690, 900, 170, 0), (I(9), 1180, 900, 160, -6)]
body = "".join(im(*h) for h in hero)
body += ("<div class='abs c' style='left:300px;right:300px;top:300px'>"
         "<div class='caps' style='font-size:22px;color:#F07FA0'>Watercolor</div>"
         "<div class='retro' style='font-size:118px;margin-top:10px'>Valentine</div>"
         "<div class='script' style='font-size:92px;margin-top:-4px;color:#7A1426'>Clip Art Bundle</div>"
         "<div style='margin-top:30px'><span class='pill' style='font-size:20px;padding:14px 30px'>Coquette · Retro · Sweet</span></div>"
         "<div class='caps' style='font-size:17px;margin-top:26px;color:#7A1426'>PNG · 300 DPI · Transparent · Commercial use</div></div>")
body += badge(1090, 430, 170)
page("01_hero", W, H, body)

def grid_page(name, title, sub, items, cols, rows, cell_h, top=210, pad=70, bg=""):
    cells = "".join(f"<div class='cell'><img class='sh' src='{th(r, 420)}' style='max-width:92%;max-height:92%'></div>" for r in items)
    body = (f"<div class='abs c' style='left:0;right:0;top:46px'><div class='retro' style='font-size:76px'>{title}</div>"
            f"<div class='caps' style='font-size:19px;margin-top:14px;color:#F07FA0'>{sub}</div></div>"
            f"<div class='abs grid' style='left:{pad}px;right:{pad}px;top:{top}px;grid-template-columns:repeat({cols},1fr);"
            f"grid-auto-rows:{cell_h}px'>{cells}</div>")
    page(name, W, H, body, bg)

grid_page("02_illustrations_a", "40 Illustrations", "hearts · bows · fruit · sweets · drinks", [I(n) for n in range(1, 41)], 8, 5, 178)
grid_page("03_illustrations_b", "+40 More", "beauty · retro · love letters · florals · cute extras", [I(n) for n in range(41, 81)], 8, 5, 178)
grid_page("04_word_art", "25 Word Art Phrases", "trendy lettering ready to layer", [Wd(n) for n in range(1, 26)], 5, 5, 172, pad=50)
grid_page("05_frames", "25 Frames, Tags & Borders", "doilies · gift tags · banners · bubbles · wreaths", [Fr(n) for n in range(1, 26)], 5, 5, 176)

# 06 papers
cells = "".join(f"<div style='width:100%;aspect-ratio:1;background:url({th(Pa(n), 400)}) center/cover;border-radius:6px;"
                f"box-shadow:0 6px 14px rgba(122,20,38,.18)'></div>" for n in range(1, 22))
page("06_papers", W, H, "<div class='abs c' style='left:0;right:0;top:46px'><div class='retro' style='font-size:76px'>21 Digital Papers</div>"
     "<div class='caps' style='font-size:19px;margin-top:14px;color:#F07FA0'>seamless · 12x12 in · 300 DPI</div></div>"
     f"<div class='abs' style='left:110px;right:110px;top:220px;display:grid;grid-template-columns:repeat(7,1fr);gap:26px'>{cells}</div>")

# 07 made with this set: card + tag + stickers
pa = th(Pa(1), 900)
card = (f"<div class='abs' style='left:90px;top:150px;width:520px;height:728px;background:url({pa}) center/360px;transform:rotate(-4deg);"
        "box-shadow:0 18px 40px rgba(122,20,38,.25)'></div>"
        + im(Fr(5), 120, 300, 460, -4, cls="") + im(Wd(3), 165, 440, 380, -4, cls="") + im(I(18), 270, 600, 170, -6, cls="")
        + im(I(14), 260, 150, 200, -4, cls=""))
tag = (im(Fr(12), 680, 120, 300, 8) + im(I(64), 770, 330, 110, 8, cls="") + im(Wd(9), 690, 470, 250, 8, cls=""))
sticker = ("<div class='abs' style='left:1010px;top:150px;width:420px;height:600px;background:#fff;border-radius:22px;transform:rotate(3deg);"
           "box-shadow:0 18px 40px rgba(122,20,38,.2)'></div>")
for k, n in enumerate([28, 50, 26, 42, 75, 33, 71, 9, 19]):
    x, y = 1040 + (k % 3) * 130, 190 + (k // 3) * 180
    sticker += im(I(n), x, y, 118, random.Random(k).uniform(-8, 8),
                  "filter:drop-shadow(0 0 0 #fff) drop-shadow(3px 3px 0 #fff) drop-shadow(-3px -3px 0 #fff) drop-shadow(0 4px 6px rgba(0,0,0,.15))", "")
lab = lambda x, t: f"<div class='abs c caps' style='left:{x}px;width:420px;top:950px;font-size:20px'>{t}</div>"
page("07_ideas", W, H, card + tag + sticker + lab(140, "cards") + lab(620, "gift tags") + lab(1010, "stickers")
     + "<div class='abs c' style='left:0;right:0;top:36px'><div class='script' style='font-size:84px'>Create something sweet</div></div>"
     + "<div class='abs c caps' style='left:0;right:0;top:1020px;font-size:15px;color:#F07FA0'>example designs made with elements from this set</div>")

# 08 details
txt = ("<div class='abs' style='left:110px;top:170px;width:640px'>"
       "<div class='retro' style='font-size:70px'>What you get</div>"
       "<div style='font-size:31px;line-height:1.7;margin-top:30px'>"
       "<b>80</b> illustrations · transparent PNG<br><b>25</b> word art phrases · transparent PNG<br>"
       "<b>25</b> frames, tags &amp; borders · transparent PNG<br><b>21</b> seamless papers · 12x12 in JPG<br>"
       "<b>300 DPI</b> · high resolution<br><b>5 ZIP files</b> · instant download<br><b>Commercial use</b> included</div>"
       "<div class='caps' style='font-size:16px;margin-top:40px;color:#F07FA0'>Canva · Procreate · Cricut · Photoshop · Silhouette</div></div>")
page("08_details", W, H, txt + "<div class='abs gingham' style='left:860px;top:0;bottom:0;right:0'></div>"
     + im(I(21), 930, 120, 470, 0) + im(Wd(1), 900, 640, 520, -4) + badge(1240, 860, 170, "300", "dpi"))

# 09 closeup texture
page("09_texture", W, H, "<div class='abs c' style='left:0;right:0;top:46px'><div class='script' style='font-size:84px'>Soft watercolor texture</div>"
     "<div class='caps' style='font-size:19px;margin-top:10px;color:#F07FA0'>layer on any background</div></div>"
     "<div class='abs' style='left:60px;top:220px;width:680px;height:840px;background:#F8BBCB;border-radius:24px'></div>"
     "<div class='abs gingham' style='left:760px;top:220px;width:680px;height:840px;border-radius:24px'></div>"
     + im(I(22), 120, 300, 560, 0) + im(I(66), 820, 280, 560, 0, cls="")) 

# pins 1000x1500
def pin(name, body): page(name, 1000, 1500, body)
pb = "".join(im(*h) for h in [(I(21), 40, 960, 330, -6), (I(18), 640, 950, 320, 8), (I(14), 360, 1090, 280, -4), (I(50), 60, 60, 240, -6),
                                (I(66), 700, 40, 260, 8), (I(37), 400, 40, 200, 0)])
pin("pin_01", pb + "<div class='abs c' style='left:60px;right:60px;top:380px'><div class='caps' style='font-size:28px;color:#F07FA0'>Watercolor</div>"
    "<div class='retro' style='font-size:140px;margin-top:10px'>Valentine</div><div class='script' style='font-size:110px;color:#7A1426'>Clip Art</div>"
    "<div style='margin-top:36px'><span class='pill' style='font-size:28px;padding:18px 40px'>151 files · PNG</span></div></div>")
cells = "".join(f"<div class='cell'><img class='sh' src='{th(I(n), 420)}' style='max-width:90%;max-height:90%'></div>"
                for n in [21, 18, 50, 66, 14, 58, 28, 37, 42, 19, 9, 51, 33, 75, 64, 71])
pin("pin_02", "<div class='abs c' style='left:0;right:0;top:70px'><div class='script' style='font-size:96px'>Coquette Valentine</div>"
    "<div class='retro' style='font-size:90px;margin-top:6px'>Clipart</div></div>"
    f"<div class='abs grid' style='left:50px;right:50px;top:380px;grid-template-columns:repeat(4,1fr);grid-auto-rows:240px'>{cells}</div>")
print("ok")

# ---- extra pins
cells = "".join(f"<div class='cell'><img class='sh' src='{th(Wd(n), 420)}' style='max-width:94%;max-height:90%'></div>" for n in [1, 4, 2, 15, 6, 11, 13, 19, 16, 23])
pin("pin_03", "<div class='abs c' style='left:0;right:0;top:70px'><div class='caps' style='font-size:26px;color:#F07FA0'>Valentine word art</div>"
    "<div class='retro' style='font-size:86px;margin-top:10px'>Trendy Phrases</div><div class='script' style='font-size:64px;color:#7A1426'>PNG clipart</div></div>"
    f"<div class='abs grid' style='left:40px;right:40px;top:400px;grid-template-columns:repeat(2,1fr);grid-auto-rows:200px'>{cells}</div>")
cells = "".join(f"<div style='width:100%;aspect-ratio:1;background:url({th(Pa(n), 400)}) center/cover;border-radius:8px;"
                f"box-shadow:0 6px 14px rgba(122,20,38,.18)'></div>" for n in [1, 3, 4, 5, 9, 10, 14, 18, 21])
pin("pin_04", "<div class='abs c' style='left:0;right:0;top:70px'><div class='script' style='font-size:92px'>Valentine</div>"
    "<div class='retro' style='font-size:84px'>Digital Papers</div><div class='caps' style='font-size:24px;margin-top:16px;color:#F07FA0'>seamless · 12x12 · gingham · hearts · bows</div></div>"
    f"<div class='abs' style='left:90px;right:90px;top:430px;display:grid;grid-template-columns:repeat(3,1fr);gap:34px'>{cells}</div>")
card = (f"<div class='abs' style='left:200px;top:300px;width:600px;height:840px;background:url({pa}) center/400px;transform:rotate(-3deg);"
        "box-shadow:0 20px 44px rgba(122,20,38,.25)'></div>"
        + im(Fr(5), 240, 480, 520, -3, cls="") + im(Wd(3), 290, 640, 420, -3, cls="") + im(I(18), 410, 820, 190, -5, cls="")
        + im(I(14), 390, 300, 220, -3, cls=""))
pin("pin_05", "<div class='abs c' style='left:0;right:0;top:70px'><div class='script' style='font-size:84px'>DIY Valentine Card</div>"
    "<div class='caps' style='font-size:24px;margin-top:14px;color:#F07FA0'>made with watercolor clipart</div></div>" + card
    + "<div class='abs c' style='left:0;right:0;bottom:90px'><span class='pill' style='font-size:24px;padding:16px 36px'>coquette · gingham · cherries</span></div>")
pb = "".join(im(*h) for h in [(I(50), 70, 330, 260, -8), (I(51), 660, 300, 270, 8), (I(52), 80, 1050, 300, -6), (I(53), 640, 1040, 280, 6),
                                (I(54), 380, 1140, 240, -4), (I(56), 400, 280, 200, 4)])
pin("pin_06", pb + "<div class='abs c' style='left:60px;right:60px;top:640px'><div class='caps' style='font-size:28px;color:#F07FA0'>Retro</div>"
    "<div class='retro' style='font-size:120px'>Lover Girl</div><div class='script' style='font-size:84px;color:#7A1426'>Valentine Clipart</div></div>"
    + "<div class='abs c caps' style='left:0;right:0;top:80px;font-size:26px'>disco hearts · cassettes · vinyl · polaroids</div>")
print("pins ok")
