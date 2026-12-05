import random
from listing_pack import Pack
INK = "#4A3530"
FONTS = ('<link href="https://fonts.googleapis.com/css2?family=Fredoka:wght@500;600;700&family=Gochi+Hand'
         '&display=block" rel="stylesheet">')
CSS = f"""*{{box-sizing:border-box;margin:0;padding:0}}body{{font-family:Fredoka,sans-serif;color:{INK}}}
.pg{{position:relative;overflow:hidden;background:#FBF3E6}}.abs{{position:absolute}}.c{{text-align:center}}
.fr{{font-family:Fredoka;font-weight:700;color:#D93F63;line-height:1;text-shadow:4px 4px 0 #F9D3DB}}
.gh{{font-family:'Gochi Hand';color:#E5484D;line-height:1}}
.caps{{font-weight:600;letter-spacing:.16em;text-transform:uppercase;color:#B98159}}
.pill{{display:inline-block;background:#F59AAE;color:#fff;border-radius:999px;font-weight:700;letter-spacing:.08em}}
.grid{{display:grid;align-items:center;justify-items:center}}.cell{{width:100%;height:100%;display:flex;align-items:center;justify-content:center}}
.sh{{filter:drop-shadow(0 5px 8px rgba(74,53,48,.13))}}
.gg{{background-color:#fff;background-image:linear-gradient(90deg,rgba(245,154,174,.33) 50%,transparent 50%),linear-gradient(rgba(245,154,174,.33) 50%,transparent 50%);background-size:44px 44px}}
.stk{{filter:drop-shadow(4px 0 0 #fff) drop-shadow(-4px 0 0 #fff) drop-shadow(0 4px 0 #fff) drop-shadow(0 -4px 0 #fff) drop-shadow(0 5px 8px rgba(0,0,0,.15))}}"""
K = Pack("final_cute", "Cute_Critters_Valentine_Clipart", FONTS, CSS)
I, Wd, Fr, Pa, im = K.I, K.Wd, K.Fr, K.Pa, K.im
NI, NW, NF, NP = K.count("01"), K.count("02"), K.count("03"), K.count("04")
TOT = NI + NW + NF + NP
W, H = 1500, 1125

def badge(x, y, d, a, b):
    return (f"<div class='abs c' style='left:{x}px;top:{y}px;width:{d}px;height:{d}px;border-radius:50%;background:#F59AAE;color:#fff;"
            f"display:flex;flex-direction:column;align-items:center;justify-content:center;transform:rotate(-8deg);box-shadow:0 8px 18px rgba(217,63,99,.25)'>"
            f"<div style='font-weight:700;font-size:{d*0.36}px;line-height:1'>{a}</div><div class='caps' style='color:#fff;font-size:{d*0.09}px;margin-top:4px'>{b}</div></div>")

def title(t, sub, top=50, size=80):
    return (f"<div class='abs c' style='left:0;right:0;top:{top}px'><div class='fr' style='font-size:{size}px'>{t}</div>"
            f"<div class='caps' style='font-size:20px;margin-top:16px'>{sub}</div></div>")

hero = [(I(1), 70, 90, 280, -4), (I(3), 1150, 80, 280, 5), (I(9), 80, 700, 270, -3), (I(22), 1170, 690, 260, 4),
        (I(14), 420, 820, 230, -4), (I(17), 860, 820, 230, 4), (I(6), 60, 410, 230, -6), (I(25), 1230, 400, 220, 6),
        (I(40), 450, 60, 160, -8), (I(37), 960, 80, 140, 10)]
body = "".join(im(*h) for h in hero)
body += ("<div class='abs c' style='left:300px;right:300px;top:290px'>"
         "<div class='caps' style='font-size:24px'>coloured pencil style</div>"
         "<div class='fr' style='font-size:116px;margin-top:16px'>Cute Critter</div>"
         "<div class='gh' style='font-size:110px;margin-top:4px'>Valentines</div>"
         "<div style='margin-top:30px'><span class='pill' style='font-size:22px;padding:14px 32px'>PNG · 300 DPI · Commercial use</span></div></div>")
body += badge(1000, 560, 160, TOT, "FILES")
K.page("01_hero", W, H, body)
K.page("02_critters", W, H, title("15 Cute Critters", "bear · bunny · kitty · fox · frog · duck · piggy · mouse · panda · lamb · penguin · hedgehog · puppy · owl · raccoon", 50, 76)
       + K.grid([I(n) for n in range(1, 31)], 8, 200, 50, 50, 210))
K.page("03_couples_and_treats", W, H, title("Couples &amp; Sweet Extras", "6 critter couples · hearts · treats · flowers · love notes", 50, 76)
       + K.grid([I(n) for n in range(31, NI + 1)], 8, 196, 50, 50, 210))
K.page("04_word_art", W, H, title(f"{NW} Punny Phrases", "some bunny loves you · toad-ally in love · hedgehugs", 50, 76)
       + K.grid([Wd(n) for n in range(1, NW + 1)], 4, 180, 50, 50, 215))
K.page("05_frames", W, H, title(f"{NF} Frames, Tags &amp; Borders", "peekaboo signs · hearts · tags · garlands", 50, 76)
       + K.grid([Fr(n) for n in range(1, NF + 1)], 5, 200, 80, 80, 215))
K.page("06_papers", W, H, title(f"{NP} Digital Papers", "seamless · 12x12 in · 300 DPI", 50, 76) + K.papers(range(1, NP + 1), 7, 90, 90, 260, 26))

# ideas: classroom valentine cards + stickers + party tag
card = lambda x, y, deg, n, w: (f"<div class='abs gg' style='left:{x}px;top:{y}px;width:300px;height:420px;border-radius:14px;transform:rotate({deg}deg);"
                                f"box-shadow:0 14px 30px rgba(74,53,48,.2)'></div>" + im(I(n), x + 40, y + 40, 220, deg, cls="") + im(Wd(w), x + 10, y + 270, 280, deg, cls=""))
ideas = card(70, 200, -5, 1, 2) + card(400, 180, 3, 9, 5) + card(730, 210, -2, 4, 1)
stk = "<div class='abs' style='left:1080px;top:180px;width:360px;height:560px;background:#fff;border-radius:22px;transform:rotate(3deg);box-shadow:0 14px 30px rgba(74,53,48,.18)'></div>"
for k, n in enumerate([17, 22, 6, 12, 23, 14, 27, 19]):
    stk += im(I(n), 1105 + (k % 2) * 165, 205 + (k // 2) * 130, 130, random.Random(k).uniform(-8, 8), cls="stk")
lab = lambda x, w, t: f"<div class='abs c caps' style='left:{x}px;width:{w}px;top:820px;font-size:22px'>{t}</div>"
K.page("07_ideas", W, H, "<div class='abs c' style='left:0;right:0;top:50px'><div class='gh' style='font-size:84px'>Classroom valentines &amp; more</div></div>"
       + ideas + stk + lab(70, 960, "kids' valentine cards") + lab(1080, 360, "stickers")
       + "<div class='abs c caps' style='left:0;right:0;top:900px;font-size:15px;color:#D93F63'>example designs made with elements from this set</div>")
txt = (f"<div class='abs' style='left:100px;top:160px;width:700px'><div class='fr' style='font-size:70px'>What you get</div>"
       f"<div style='font-size:30px;line-height:1.75;margin-top:34px;font-weight:500'>"
       f"<b>{NI}</b> illustrations · PNG<br><b>{NW}</b> punny phrases · PNG<br><b>{NF}</b> frames, tags &amp; borders · PNG<br>"
       f"<b>{NP}</b> seamless papers · 12x12 JPG<br><b>Transparent</b> backgrounds · 300 DPI<br><b>Commercial use</b> included</div>"
       f"<div class='caps' style='font-size:16px;margin-top:34px;color:#D93F63'>Canva · Procreate · Cricut · Silhouette · Word</div></div>")
K.page("08_details", W, H, txt + "<div class='abs gg' style='left:860px;top:0;bottom:0;right:0'></div>"
       + im(I(31), 900, 120, 520, 0) + im(Wd(1), 900, 660, 520, -3) + badge(1260, 900, 160, "300", "DPI"))
P = lambda n, b: K.page(n, 1000, 1500, b)
pb = "".join(im(*h) for h in [(I(1), 40, 1000, 300, -4), (I(3), 660, 980, 300, 5), (I(9), 360, 1130, 280, 0),
                                (I(22), 60, 60, 260, -4), (I(17), 680, 60, 260, 4), (I(40), 400, 60, 200, 0)])
P("pin_01", pb + "<div class='abs c' style='left:40px;right:40px;top:400px'><div class='caps' style='font-size:30px'>coloured pencil</div>"
  "<div class='fr' style='font-size:120px;margin-top:16px'>Cute Critter</div><div class='gh' style='font-size:130px'>Valentines</div>"
  f"<div style='margin-top:36px'><span class='pill' style='font-size:28px;padding:16px 38px'>{TOT} PNG files</span></div></div>")
P("pin_02", "<div class='abs c' style='left:0;right:0;top:70px'><div class='gh' style='font-size:100px'>Some Bunny</div>"
  "<div class='fr' style='font-size:78px'>Loves You</div><div class='caps' style='font-size:26px;margin-top:20px'>punny animal valentines</div></div>"
  + K.grid([I(n) for n in [4, 1, 6, 9, 14, 17, 19, 22, 23, 25, 27, 30]], 3, 260, 40, 40, 420))
P("pin_03", "<div class='abs c' style='left:0;right:0;top:70px'><div class='fr' style='font-size:84px'>Classroom</div>"
  "<div class='gh' style='font-size:100px'>Valentine Ideas</div><div class='caps' style='font-size:26px;margin-top:20px'>cute critter clipart for kids</div></div>"
  + card(80, 420, -4, 1, 2).replace("left:80px;top:420px;width:300px;height:420px", "left:80px;top:420px;width:400px;height:560px")
  + card(520, 480, 4, 9, 5).replace("left:520px;top:480px;width:300px;height:420px", "left:520px;top:480px;width:400px;height:560px"))
print("ok", TOT)
