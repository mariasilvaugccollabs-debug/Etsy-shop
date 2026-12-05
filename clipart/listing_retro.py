import random
from listing_pack import Pack
INK = "#2B1016"
FONTS = ('<link href="https://fonts.googleapis.com/css2?family=Shrikhand&family=Bungee&family=Pacifico&family=Lilita+One'
         '&family=Montserrat:wght@600;700;800&display=block" rel="stylesheet">')
CSS = f"""*{{box-sizing:border-box;margin:0;padding:0}}body{{font-family:Montserrat,sans-serif;color:{INK}}}
.pg{{position:relative;overflow:hidden;background:#FFF1DE}}.abs{{position:absolute}}.c{{text-align:center}}
.rt{{font-family:Shrikhand;color:#FF4F8B;-webkit-text-stroke:4px {INK};paint-order:stroke fill;text-shadow:6px 7px 0 {INK};line-height:1}}
.bu{{font-family:Bungee;letter-spacing:.06em}}.pa{{font-family:Pacifico;color:#E8283C}}
.pill{{display:inline-block;background:#E8283C;color:#fff;border:4px solid {INK};border-radius:999px;font-family:Bungee;box-shadow:4px 5px 0 {INK}}}
.grid{{display:grid;align-items:center;justify-items:center}}.cell{{width:100%;height:100%;display:flex;align-items:center;justify-content:center}}
.sh{{filter:drop-shadow(0 5px 8px rgba(43,16,22,.15))}}
.chk{{background-color:#fff;background-image:linear-gradient(45deg,#FF4F8B 25%,transparent 25%,transparent 75%,#FF4F8B 75%),linear-gradient(45deg,#FF4F8B 25%,transparent 25%,transparent 75%,#FF4F8B 75%);background-size:50px 50px;background-position:0 0,25px 25px}}
.stk{{filter:drop-shadow(4px 0 0 #fff) drop-shadow(-4px 0 0 #fff) drop-shadow(0 4px 0 #fff) drop-shadow(0 -4px 0 #fff) drop-shadow(0 5px 8px rgba(0,0,0,.18))}}"""
K = Pack("final_retro", "Retro_Valentine_Clipart", FONTS, CSS)
I, Wd, Fr, Pa, im = K.I, K.Wd, K.Fr, K.Pa, K.im
NI, NW, NF, NP = K.count("01"), K.count("02"), K.count("03"), K.count("04")
TOT = NI + NW + NF + NP
W, H = 1500, 1125
band = lambda top: f"<div class='abs chk' style='left:0;right:0;{top};height:50px;border-top:4px solid {INK};border-bottom:4px solid {INK}'></div>"

def badge(x, y, d, a, b):
    return (f"<div class='abs c' style='left:{x}px;top:{y}px;width:{d}px;height:{d}px;border-radius:50%;background:#FFD45E;border:5px solid {INK};"
            f"box-shadow:6px 7px 0 {INK};display:flex;flex-direction:column;align-items:center;justify-content:center;transform:rotate(-10deg)'>"
            f"<div class='rt' style='font-size:{d*0.34}px;color:#E8283C;-webkit-text-stroke:3px {INK};text-shadow:none'>{a}</div>"
            f"<div class='bu' style='font-size:{d*0.1}px;margin-top:4px'>{b}</div></div>")

def title(t, sub, top=70, size=84):
    return (f"<div class='abs c' style='left:0;right:0;top:{top}px'><div class='rt' style='font-size:{size}px'>{t}</div>"
            f"<div class='bu' style='font-size:22px;margin-top:20px;color:#E8283C'>{sub}</div></div>")

# 01 hero
hero = [(I(1), 60, 110, 300, -6), (I(12), 1150, 100, 270, 8), (I(8), 90, 700, 270, -4), (I(21), 1180, 680, 250, 6),
        (I(23), 430, 110, 190, -8), (I(26), 900, 100, 220, 6), (I(19), 450, 880, 220, -6), (I(43), 900, 860, 200, 8),
        (I(3), 50, 440, 200, -10), (I(14), 700, 900, 160, 0)]
body = band("top:0") + band("bottom:0") + "".join(im(*h) for h in hero)
body += ("<div class='abs c' style='left:280px;right:280px;top:330px'>"
         "<div class='bu' style='font-size:30px;color:#E8283C'>RETRO GROOVY</div>"
         "<div class='rt' style='font-size:128px;margin-top:14px'>Valentine</div>"
         "<div class='pa' style='font-size:72px;margin-top:6px'>Clipart Bundle</div>"
         "<div style='margin-top:34px'><span class='pill' style='font-size:22px;padding:14px 30px'>PNG · 300 DPI · Commercial use</span></div></div>")
body += badge(1150, 400, 180, TOT, "FILES")
K.page("01_hero", W, H, body)

half = 28
K.page("02_illustrations_a", W, H, band("bottom:0") + title(f"{NI} Illustrations", "cute characters · hearts · retro objects", 50, 76)
       + K.grid([I(n) for n in range(1, half + 1)], 7, 178, 60, 60, 220))
K.page("03_illustrations_b", W, H, band("bottom:0") + title("& Even More", "groovy flowers · candy hearts · vinyl · cowgirl", 50, 76)
       + K.grid([I(n) for n in range(half + 1, NI + 1)], 8, 178, 50, 50, 220))
K.page("04_word_art", W, H, band("bottom:0") + title(f"{NW} Retro Phrases", "lover girl · hot stuff · not today cupid · anti valentine club", 50, 76)
       + K.grid([Wd(n) for n in range(1, NW + 1)], 4, 172, 50, 50, 215))
K.page("05_frames", W, H, band("bottom:0") + title(f"{NF} Frames & Borders", "badges · tv frame · ticket · bunting", 50, 76)
       + K.grid([Fr(n) for n in range(1, NF + 1)], 4, 196, 120, 120, 215))
K.page("06_papers", W, H, band("bottom:0") + title(f"{NP} Digital Papers", "seamless · 12x12 in · checkers · wavy · leopard", 50, 76)
       + K.papers(range(1, NP + 1), 6, 110, 110, 240, 30))

# 07 mockups: tee + mug + stickers
tee = (f"<svg class='abs' style='left:60px;top:200px' width='560' height='620' viewBox='0 0 560 620'>"
       f"<path d='M180,20 C220,60 340,60 380,20 L520,80 L560,220 L460,250 L450,600 L110,600 L100,250 L0,220 L40,80 Z' fill='#FFD3E2' "
       f"stroke='{INK}' stroke-width='5' stroke-linejoin='round'/><path d='M180,20 C220,70 340,70 380,20' fill='none' stroke='{INK}' stroke-width='5'/></svg>")
tee += im(I(1), 240, 330, 200, 0, cls="") + im(Wd(1), 170, 520, 340, 0, cls="")
mug = (f"<div class='abs' style='left:690px;top:400px;width:300px;height:340px;background:#fff;border:5px solid {INK};border-radius:20px 20px 40px 40px;box-shadow:6px 7px 0 {INK}'></div>"
       f"<div class='abs' style='left:960px;top:470px;width:100px;height:170px;border:22px solid #fff;outline:5px solid {INK};border-radius:60px;z-index:-0'></div>")
mug += im(Wd(4), 705, 470, 270, 0, cls="") + im(I(15), 785, 560, 110, 0, cls="")
stk = (f"<div class='abs' style='left:1100px;top:200px;width:340px;height:620px;background:#fff;border:5px solid {INK};border-radius:24px;box-shadow:6px 7px 0 {INK};transform:rotate(3deg)'></div>")
for k, n in enumerate([3, 12, 19, 8, 23, 21, 43, 36]):
    stk += im(I(n), 1130 + (k % 2) * 150, 230 + (k // 2) * 145, 125, random.Random(k).uniform(-10, 10), cls="stk")
lab = lambda x, w, t: f"<div class='abs c bu' style='left:{x}px;width:{w}px;top:870px;font-size:24px'>{t}</div>"
K.page("07_ideas", W, H, band("bottom:0") + "<div class='abs c' style='left:0;right:0;top:50px'><div class='rt' style='font-size:76px'>Make it yours</div></div>"
       + tee + mug + stk + lab(60, 560, "SHIRTS") + lab(690, 360, "MUGS") + lab(1100, 340, "STICKERS")
       + "<div class='abs c' style='left:0;right:0;top:940px;font-size:17px;font-weight:700;color:#E8283C;letter-spacing:.14em'>EXAMPLE DESIGNS MADE WITH ELEMENTS FROM THIS SET</div>")

# 08 details
txt = (f"<div class='abs' style='left:100px;top:150px;width:720px'><div class='rt' style='font-size:72px'>What you get</div>"
       f"<div style='font-size:30px;line-height:1.75;margin-top:36px;font-weight:600'>"
       f"<b style='color:#E8283C'>{NI}</b> illustrations · PNG<br><b style='color:#E8283C'>{NW}</b> retro phrases · PNG<br>"
       f"<b style='color:#E8283C'>{NF}</b> frames &amp; borders · PNG<br><b style='color:#E8283C'>{NP}</b> seamless papers · JPG<br>"
       f"<b>Transparent</b> backgrounds<br><b>300 DPI</b> · about 3000 px<br><b>Commercial use</b> included</div>"
       f"<div class='bu' style='font-size:17px;margin-top:34px;color:#E8283C'>Canva · Procreate · Cricut · Silhouette · Sublimation</div></div>")
K.page("08_details", W, H, txt + f"<div class='abs chk' style='left:880px;top:0;bottom:0;right:0;border-left:5px solid {INK}'></div>"
       + im(I(2), 920, 120, 460, 0) + im(Wd(3), 900, 650, 520, -4) + badge(1250, 880, 170, "300", "DPI"))

# pins
P = lambda n, b: K.page(n, 1000, 1500, b)
pb = "".join(im(*h) for h in [(I(1), 40, 980, 330, -6), (I(12), 640, 960, 320, 8), (I(8), 370, 1140, 260, -4),
                                (I(3), 60, 80, 260, -6), (I(23), 690, 60, 240, 8), (I(26), 400, 70, 220, 0)])
P("pin_01", band("top:420px") + pb + "<div class='abs c' style='left:40px;right:40px;top:520px'><div class='bu' style='font-size:34px;color:#E8283C'>RETRO GROOVY</div>"
  "<div class='rt' style='font-size:150px;margin-top:14px'>Valentine</div><div class='pa' style='font-size:96px'>Clipart PNG</div>"
  f"<div style='margin-top:36px'><span class='pill' style='font-size:26px;padding:16px 36px'>{TOT} files · commercial use</span></div></div>")
P("pin_02", "<div class='abs c' style='left:0;right:0;top:70px'><div class='rt' style='font-size:96px'>Lover Girl</div>"
  "<div class='bu' style='font-size:30px;margin-top:24px;color:#E8283C'>RETRO VALENTINE PHRASES</div></div>"
  + K.grid([Wd(n) for n in [1, 4, 2, 5, 13, 8, 15, 6, 12, 20]], 2, 210, 30, 30, 330) + band("bottom:0"))
P("pin_03", "<div class='abs c' style='left:0;right:0;top:70px'><div class='pa' style='font-size:84px'>Groovy</div>"
  "<div class='rt' style='font-size:96px'>Digital Papers</div><div class='bu' style='font-size:26px;margin-top:22px;color:#E8283C'>CHECKERS · WAVY · LEOPARD</div></div>"
  + K.papers([1, 3, 4, 6, 7, 8, 11, 12, 16], 3, 90, 90, 450, 34) + band("bottom:0"))
print("ok", TOT)
