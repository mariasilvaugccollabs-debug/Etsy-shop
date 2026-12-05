"""New Year's Eve party kit, Neo Deco style. python3 build.py -> out/kit_letter.html, out/kit_a4.html ; node render.js -> PDFs + previews
Style card: emerald-black + gold foil + ivory; Bodoni Moda + Josefin Sans; fans, stepped corners, diamonds. No watercolor, no script fonts."""
import random, os, math

YEAR, OLD = "2027", "2026"
SIZES = dict(letter=(8.5, 11.0), a4=(8.27, 11.69))
FONTS = ('<link href="https://fonts.googleapis.com/css2?family=Bodoni+Moda:ital,opsz,wght@0,6..96,500;0,6..96,700;1,6..96,500'
         '&family=Josefin+Sans:wght@300;400;600;700&display=block" rel="stylesheet">')
INK, EMER, IVORY, GOLD, SOFT = "#0F1C1A", "#123B33", "#F8F3E8", "#B08A3E", "#E7DABA"
GRADL = "linear-gradient(135deg,#6B4E1C 0%,#B48F45 30%,#7E5F26 52%,#BE9A50 74%,#6E521F 100%)"
GRAD = "linear-gradient(135deg,#8C6A2C 0%,#E8CD86 28%,#B28D42 50%,#F5E4AE 72%,#9A7733 100%)"
DEFS = ('<svg width="0" height="0" style="position:absolute"><defs>'
        '<linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#8C6A2C"/><stop offset=".28" stop-color="#E8CD86"/>'
        '<stop offset=".5" stop-color="#B28D42"/><stop offset=".72" stop-color="#F5E4AE"/><stop offset="1" stop-color="#9A7733"/></linearGradient>'
        '</defs></svg>')
W = H = 0  # page size in inches, set per size


def css(w, h):
    return f"""@page{{size:{w}in {h}in;margin:0}}*{{box-sizing:border-box;margin:0;padding:0}}
body{{font-family:'Josefin Sans';color:{INK};-webkit-print-color-adjust:exact;print-color-adjust:exact}}
.page{{width:{w}in;height:{h}in;position:relative;overflow:hidden;background:{IVORY};page-break-after:always}}
.page.dark{{background:{INK};color:{SOFT}}}
.fr{{position:absolute;left:0;top:0;width:100%;height:100%}}
.in{{position:absolute;inset:.6in .55in .5in;display:flex;flex-direction:column;z-index:2}}
.gold{{color:#D2B46E}}
.bod{{font-family:'Bodoni Moda';font-weight:500}}
h1{{font-family:'Bodoni Moda';font-weight:500;font-size:40pt;line-height:1.05;text-align:center;letter-spacing:.01em}}
.kick{{font-size:9pt;letter-spacing:.42em;text-transform:uppercase;text-align:center;font-weight:600;color:{GOLD};margin-bottom:.06in}}
.page:not(.dark) .gold,.card:not(.dark) .gold{{color:#97742F}}
.page:not(.dark) .dark .gold,.dark .gold{{color:#D2B46E}}
.dark .kick{{color:#D9BE7C}}
.sub{{font-family:'Bodoni Moda';font-style:italic;font-size:12.5pt;text-align:center;margin-top:.06in}}
.line{{border-bottom:1px solid {GOLD};flex:1;min-width:.4in;height:1.05em;display:inline-block}}
.row{{display:flex;align-items:flex-end;gap:.1in}}
.q{{font-size:10.5pt;padding:.07in 0;border-bottom:.6pt solid {SOFT};display:flex;gap:.14in;align-items:flex-end}}
.n{{font-family:'Bodoni Moda';font-weight:700;color:{GOLD};font-size:12pt;width:.3in;flex:none}}
.grow{{flex:1;display:flex;flex-direction:column;justify-content:space-evenly}}
.foot{{font-size:7pt;text-align:center;color:{GOLD};letter-spacing:.4em;text-transform:uppercase;margin-top:.06in}}
.cut{{border:1px dashed #C9B58A}}
.card{{position:relative;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;overflow:hidden}}
.card.dark{{background:{INK};color:{SOFT}}}
.card .b1{{position:absolute;inset:.1in;border:1.4pt solid {GOLD}}}.card .b2{{position:absolute;inset:.16in;border:.5pt solid {GOLD}}}
.dark .b1,.dark .b2{{border-color:#C9A65C}}
"""


# ---------------------------------------------------------------- svg pieces (1in = 100 units)
def fan(cx, cy, r, n=11, a0=180, a1=360, r0=0, fill="url(#g)", op=1):
    """sunburst of alternating wedges between angles a0..a1"""
    o, step = "", (a1 - a0) / (2 * n - 1)
    for i in range(0, 2 * n - 1, 2):
        t0, t1 = math.radians(a0 + i * step), math.radians(a0 + (i + 1) * step)
        p = [(cx + r0 * math.cos(t0), cy + r0 * math.sin(t0)), (cx + r * math.cos(t0), cy + r * math.sin(t0)),
             (cx + r * math.cos(t1), cy + r * math.sin(t1)), (cx + r0 * math.cos(t1), cy + r0 * math.sin(t1))]
        o += f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in p)}" fill="{fill}" opacity="{op}"/>'
    return o


def diamond(cx, cy, r, fill="url(#g)"):
    return f'<polygon points="{cx},{cy - r} {cx + r * .62},{cy} {cx},{cy + r} {cx - r * .62},{cy}" fill="{fill}"/>'


def spark(cx, cy, r, fill="url(#g)"):
    k = r * .2
    return (f'<path d="M{cx} {cy - r} Q{cx + k} {cy - k} {cx + r} {cy} Q{cx + k} {cy + k} {cx} {cy + r} '
            f'Q{cx - k} {cy + k} {cx - r} {cy} Q{cx - k} {cy - k} {cx} {cy - r}Z" fill="{fill}"/>')


def hline(x0, x1, y, t=1.2):
    return f'<rect x="{x0}" y="{y - t / 2}" width="{x1 - x0}" height="{t}" fill="url(#g)"/>'


def svg(w, h, body, style=""):
    return f'<svg viewBox="0 0 {w} {h}" style="width:{w / 100}in;height:{h / 100}in;{style}">{body}</svg>'


def frame(dark=False, top_fan=True):
    """full-page double frame with stepped Deco corners"""
    w, h, m, m2, s = W * 100, H * 100, 26, 36, 24

    def notched(m):
        p = [(m, m + s), (m + s, m + s), (m + s, m), (w - m - s, m), (w - m - s, m + s), (w - m, m + s), (w - m, h - m - s),
             (w - m - s, h - m - s), (w - m - s, h - m), (m + s, h - m), (m + s, h - m - s), (m, h - m - s)]
        return " ".join(f"{x:.1f},{y:.1f}" for x, y in p)
    o = f'<polygon points="{notched(m)}" fill="none" stroke="url(#g)" stroke-width="2.2"/>'
    o += f'<polygon points="{notched(m2)}" fill="none" stroke="url(#g)" stroke-width=".8"/>'
    for cx, cy in [(m + s / 2, m + s / 2), (w - m - s / 2, m + s / 2), (m + s / 2, h - m - s / 2), (w - m - s / 2, h - m - s / 2)]:
        o += diamond(cx, cy, 7)
    if top_fan:
        bg = INK if dark else IVORY
        o += f'<rect x="{w / 2 - 46}" y="{m - 4}" width="92" height="{m2 - m + 8}" fill="{bg}"/>' + fan(w / 2, m + 5, 34, 7, 180, 360, 9)
        o += f'<rect x="{w / 2 - 30}" y="{h - m2 - 4}" width="60" height="{m2 - m + 8}" fill="{bg}"/>' + diamond(w / 2, h - (m + m2) / 2, 9)
        o += hline(w / 2 - 26, w / 2 - 12, h - (m + m2) / 2, 1) + hline(w / 2 + 12, w / 2 + 26, h - (m + m2) / 2, 1)
    return f'<svg class="fr" viewBox="0 0 {w:.0f} {h:.0f}" preserveAspectRatio="none">{o}</svg>'


def rays_bg(cx_frac=.5, cy_frac=1.05, op=.07):
    w, h = W * 100, H * 100
    return (f'<svg class="fr" viewBox="0 0 {w:.0f} {h:.0f}">{fan(w * cx_frac, h * cy_frac, h * 1.2, 22, 180, 360, 0, "#E8CD86", op)}</svg>')


def divider(w=180):
    c = w / 2
    return svg(w, 16, hline(0, c - 16, 8, 1) + hline(c + 16, w, 8, 1) + diamond(c, 8, 7) + diamond(c - 11, 8, 3) + diamond(c + 11, 8, 3),
               "display:block;margin:.06in auto")


def corner_fans(sz=.42, dark=False):
    """small quarter fans in the 4 corners of a card"""
    s = svg(42, 42, fan(4, 4, 36, 4, 0, 90, 8), "")
    o = ""
    for pos, tr in [("top:.1in;left:.1in", ""), ("top:.1in;right:.1in", "scaleX(-1)"), ("bottom:.1in;left:.1in", "scaleY(-1)"),
                    ("bottom:.1in;right:.1in", "scale(-1,-1)")]:
        o += f'<div style="position:absolute;{pos};width:{sz}in;height:{sz}in;transform:{tr}">{s.replace("width:.42in;height:.42in", f"width:{sz}in;height:{sz}in")}</div>'
    return o


def card(inner, w, h, dark=False, corners=True, pad=".32in"):
    return (f'<div class="card cut{" dark" if dark else ""}" style="width:{w}in;height:{h}in;padding:{pad}">'
            f'<div class="b1"></div><div class="b2"></div>{corner_fans(dark=dark) if corners else ""}'
            f'<div style="position:relative;z-index:2;width:100%">{inner}</div></div>')


# icons (viewBox 100x100)
COUPE = ('<path d="M18 22 H82 Q80 52 54 56 V84 H70 V90 H30 V84 H46 V56 Q20 52 18 22Z" fill="url(#g)"/>'
         '<path d="M24 28 H76 Q72 46 50 49 Q28 46 24 28Z" fill="{bg}" opacity=".35"/>'
         + "".join(spark(x, y, r) for x, y, r in [(80, 10, 7), (90, 26, 4), (64, 6, 3.5)]))
CLOCK = ('<circle cx="50" cy="50" r="42" fill="none" stroke="url(#g)" stroke-width="5"/>'
         '<circle cx="50" cy="50" r="34" fill="none" stroke="url(#g)" stroke-width="1.2"/>'
         + "".join(f'<rect x="48.5" y="16" width="3" height="{9 if i % 3 == 0 else 5}" fill="url(#g)" transform="rotate({i * 30} 50 50)"/>' for i in range(12))
         + '<rect x="47.5" y="22" width="5" height="30" fill="url(#g)"/><rect x="48.5" y="18" width="3" height="34" fill="url(#g)" transform="rotate(-8 50 50)"/>'
         + '<circle cx="50" cy="50" r="5" fill="url(#g)"/>')
HAT = ('<path d="M30 18 H70 L66 72 H34Z" fill="url(#g)"/><rect x="33" y="58" width="34" height="8" fill="{bg}" opacity=".55"/>'
       '<ellipse cx="50" cy="76" rx="40" ry="9" fill="url(#g)"/>')
BOW = ('<path d="M50 50 L10 28 Q4 50 10 72Z" fill="url(#g)"/><path d="M50 50 L90 28 Q96 50 90 72Z" fill="url(#g)"/>'
       '<rect x="40" y="38" width="20" height="24" rx="4" fill="url(#g)" stroke="{bg}" stroke-width="2"/>')
STAR = f'{spark(50, 50, 46)}{spark(50, 50, 18, "{bg}")}'
TIARA = ('<path d="M10 78 L16 40 L32 58 L50 18 L68 58 L84 40 L90 78Z" fill="url(#g)"/>'
         + diamond(50, 52, 9, "{bg}") + '<rect x="10" y="78" width="80" height="8" fill="url(#g)"/>')
FAN = fan(50, 86, 78, 9, 180, 360, 10) + diamond(50, 86, 8)
BALL = ('<circle cx="50" cy="54" r="38" fill="url(#g)"/>'
        + "".join(f'<rect x="12" y="{30 + i * 10}" width="76" height="1.4" fill="{{bg}}" opacity=".7"/>' for i in range(5))
        + "".join(f'<ellipse cx="50" cy="54" rx="{r}" ry="38" fill="none" stroke="{{bg}}" stroke-width="1.4" opacity=".7"/>' for r in (12, 26))
        + '<rect x="48.5" y="2" width="3" height="14" fill="url(#g)"/>' + spark(34, 40, 6, "#FFF8E0"))


def icon(path, size, bg=IVORY, style=""):
    return f'<svg viewBox="0 0 100 100" style="width:{size}in;height:{size}in;{style}">{path.replace("{bg}", bg)}</svg>'


def page(body, dark=False, fr=True, extra="", top_fan=True):
    return (f'<div class="page{" dark" if dark else ""}">{extra}{frame(dark, top_fan) if fr else ""}'
            f'<div class="in">{body}</div></div>')


def head(kick, title, sub="", fs=40):
    return (f'<div class="kick">{kick}</div><h1 class="gold" style="font-size:{fs}pt">{title}</h1>{divider()}'
            + (f'<div class="sub">{sub}</div>' if sub else "") + '<div style="height:.12in"></div>')


def name_line(score=None):
    s = f'<span style="margin-left:.3in">Score</span><span class="line" style="flex:none;width:.6in"></span>/ {score}' if score else ""
    return f'<div class="row" style="font-size:10pt;margin-bottom:.1in">Name<span class="line"></span>{s}</div>'


def grid(items, cols, gap=".12in", style=""):
    return f'<div style="display:grid;grid-template-columns:repeat({cols},auto);justify-content:center;gap:{gap};{style}">{"".join(items)}</div>'


# ---------------------------------------------------------------- content
BINGO = ["Champagne", "Confetti", "Countdown", "Midnight", "Resolution", "Fireworks", "Party Hat", "Noisemaker", "Sparkler",
         "Disco Ball", "Auld Lang Syne", "Midnight Kiss", "Clock", "Ball Drop", "Bubbly", "Cheers", "Glitter", "Dance Floor",
         "Balloons", "Streamers", "Fresh Start", "Toast", "Tiara", "Top Hat", "Selfie", "Bow Tie", "Sequins", "Goals",
         "Twelve Grapes", "Make a Wish", "Memories", "Calendar", "Party Blower", "Celebrate", "Gold", f"Hello {YEAR}"]
WYR = [("spend New Year's Eve in Times Square", "on a quiet beach"), ("toast with champagne", "with hot chocolate"),
       (f"know all of {YEAR} in advance", "be surprised by every day"), (f"relive your best day of {OLD}", "skip your worst one"),
       ("stay up until sunrise", "be asleep by 12:01"), (f"give up social media for all of {YEAR}", "give up dessert"),
       ("keep ten resolutions for a month", "keep one resolution all year"), ("watch the fireworks from a rooftop", "from a boat"),
       ("celebrate first, in the Pacific", "last, in Hawaii"), ("host the party", "be the guest"),
       ("dance all night", "talk all night"), ("wear sequins", "wear velvet"), ("start fresh in a new city", "in a new job"),
       ("get a midnight kiss", "a midnight slice of pizza")]
TRIVIA = [("In Spain, people eat twelve of these at midnight, one for each chime of the clock.", ["Olives", "Grapes", "Almonds"], 1),
          ("In Denmark, friends leave a pile of these on your doorstep for good luck.", ["Broken plates", "Pine cones", "Coins"], 0),
          ("Hogmanay is the New Year celebration of which country?", ["Ireland", "Norway", "Scotland"], 2),
          ("In Brazil, many people wear this colour on New Year's Eve for peace.", ["White", "Red", "Gold"], 0),
          ("At midnight, Buddhist temples in Japan ring their bells how many times?", ["12", "60", "108"], 2),
          ("In the Philippines, round fruits on the table stand for…", ["Good health", "Coins and wealth", "Love"], 1),
          ("In Greece, people smash this fruit at the front door for luck.", ["Pomegranate", "Lemon", "Fig"], 0),
          ("In what year did the first ball drop in Times Square?", ["1907", "1955", "1888"], 0),
          ("Who wrote the words of 'Auld Lang Syne'?", ["William Shakespeare", "Robert Burns", "Charles Dickens"], 1),
          ("In Colombia, people walk around the block with this, hoping to travel in the new year.", ["A suitcase", "A map", "A passport"], 0),
          ("Which country is among the very first to ring in the New Year?", ["Kiribati", "Iceland", "Canada"], 0),
          ("In Italy, wearing underwear of this colour is said to bring luck.", ["Gold", "Green", "Red"], 2),
          ("In Scotland, the 'first-footer' traditionally brings a lump of…", ["Sugar", "Coal", "Butter"], 1),
          ("In Ecuador, families burn these at midnight to say goodbye to the old year.", ["Old letters", "Effigies", "Calendars"], 1),
          ("In Germany, millions watch this short comedy sketch every New Year's Eve.", ["Dinner for One", "Tea for Two", "Lunch at Eight"], 0)]
REVIEW = [f"My favourite memory of {OLD}", "The song of my year", "The best thing I ate", "My proudest moment", "The biggest lesson I learned",
          "The best place I visited", "My favourite book, show or film", "Something new I tried", "The person who made my year better",
          f"{OLD} in one word"]
PREDICT = ["The host will…", "Someone at this party will…", "The song of the summer will be…", "I will finally…", "I will travel to…",
           "A new hobby I'll pick up…", "The price of a coffee will be…", "The biggest film of the year will be…",
           "Someone here will get…", f"By next New Year's Eve, I will…"]
TELL = [f"What was the best day of your {OLD}?", f"What's one thing you want to learn in {YEAR}?", "Which song was the soundtrack to your year?",
        "What tiny habit changed your year?", f"What was your best trip of {OLD}?", "Who would you like to thank for this year?",
        f"Pick one word for {YEAR}.", "What risk are you glad you took?", f"What are you leaving behind in {OLD}?",
        "What was the best meal of your year?", "Where do you want to be next New Year's Eve?", "What made you laugh hardest this year?",
        "Which goal did you crush this year?", "What was your most memorable New Year's Eve?", f"What do you want more of in {YEAR}?",
        "Which resolution never lasts for you?", f"If {OLD} were a film, what would it be called?", "What small win are you proud of?",
        f"What was your best purchase of {OLD}?", "Who here will keep their resolutions?", "Where would you spend your dream New Year's Eve?",
        "Describe your year in three words.", "What's a compliment you got this year?", "Make a toast to someone in the room!"]
HOURS = [("7:00", "PM", "Let the fun begin"), ("8:00", "PM", "Game on"), ("9:00", "PM", "Snack attack"),
         ("10:00", "PM", "Dance party"), ("11:00", "PM", "Make a wish"), ("12:00", "AM", "Happy New Year!")]
BUBBLES = [f"Cheers to {YEAR}!", "New Year, Same Me", "Pop the Bubbly", "Midnight Kiss Ready", "Resolution: More Sparkle",
           f"Hello {YEAR}", f"Bye Bye {OLD}", "Just Here for the Champagne"]


# ---------------------------------------------------------------- pages
def pages():
    P = []
    # 1 host guide
    items = [("Welcome sign &amp; bar sign", "8x10 signs to frame or prop up"), ("Fill-in invitations", "Two 5x7 invitations per page"),
             ("New Year's Eve bingo", "Eight cards and cut-out caller slips"), ("Traditions trivia", "15 questions from around the world, answer key included"),
             ("Would you rather", "14 questions for the whole table"), (f"{OLD} year in review", "Look back on your year"),
             (f"{YEAR} predictions", "Seal them and open them next New Year's Eve"), ("Resolution cards", "Two per page"),
             ("Toast or Tell cards", "24 conversation cards"), ("Countdown bag tags", "One for every hour until midnight"),
             ("Photo booth props", "Signs and shapes to tape to sticks"), ("Cupcake toppers", "Twelve 2-inch circles"),
             ("Food tent cards", "Write in your menu"), (f"Happy New Year {YEAR} banner", "Twenty pennants")]
    lis = "".join(f'<div style="display:flex;gap:.14in;align-items:baseline;padding:.045in 0;border-bottom:.6pt solid {SOFT}">'
                  f'<span class="bod gold" style="font-size:13pt;width:.3in">{i:02d}</span><b style="font-weight:600;width:2.5in">{t}</b>'
                  f'<span style="font-weight:300">{d}</span></div>' for i, (t, d) in enumerate(items, 1))
    P.append(page(head("Your party kit", "New Year's Eve", "Everything you need to ring in " + YEAR, 44)
                  + f'<div class="grow" style="font-size:10pt">{lis}</div>'
                  + '<div style="font-size:8.5pt;text-align:center;margin-top:.12in;line-height:1.6;font-weight:300">'
                    'Print at 100% scale (&ldquo;actual size&rdquo;) on US Letter or A4 paper. Use white cardstock for signs, cards and toppers.<br>'
                    'Cut along the dashed lines. For personal use only.</div>'))
    # 2 welcome sign (dark)
    P.append(page(f'<div style="flex:1;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center">'
                  f'<div class="kick" style="font-size:12pt">Welcome to our</div>'
                  f'<div class="bod gold" style="font-size:44pt;font-style:italic;margin:.1in 0">New Year\'s Eve</div>'
                  f'<div class="bod gold" style="font-size:150pt;font-weight:700;line-height:.95">{YEAR}</div>{divider(260)}'
                  f'<div style="font-size:12pt;letter-spacing:.5em;text-transform:uppercase;margin-top:.15in">Party</div>'
                  f'{icon(BALL, 1.4, INK, "margin-top:.35in")}</div>', dark=True, extra=rays_bg()))
    # 3 bar sign (light)
    P.append(page(f'<div style="flex:1;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center">'
                  f'{icon(COUPE, 2.0)}<div class="kick" style="font-size:12pt;margin-top:.3in">Grab a glass</div>'
                  f'<div class="bod gold" style="font-size:66pt;line-height:1">Cheers</div>'
                  f'<div class="bod" style="font-size:24pt;font-style:italic;margin:.1in 0">to {YEAR}</div>{divider(260)}'
                  f'<div style="font-size:11pt;letter-spacing:.3em;text-transform:uppercase;margin-top:.2in;font-weight:300">Bubbles · Toasts · Good times</div></div>'))
    # 4 invitations (2 per page, 7x5)
    inv = card(f'<div class="kick" style="font-size:8pt">You are invited to</div><div class="bod gold" style="font-size:34pt;font-style:italic;line-height:1.1">'
               f'Ring in {YEAR}</div>{divider(150)}<div style="font-size:8.5pt;letter-spacing:.3em;text-transform:uppercase;margin-bottom:.1in">a New Year\'s Eve party</div>'
               + "".join(f'<div class="row" style="font-size:9.5pt;margin:.13in .6in 0;color:{SOFT}"><span style="width:.7in;text-align:left;letter-spacing:.18em;text-transform:uppercase;font-size:8pt">{k}</span><span class="line" style="border-color:#C9A65C"></span></div>'
                         for k in ["Date", "Time", "Place", "RSVP"]), 7, 4.95, dark=True, pad=".3in .4in")
    P.append(page(f'<div style="flex:1;display:flex;flex-direction:column;align-items:center;justify-content:space-evenly">{inv}{inv}</div>', fr=False))
    # 5-8 bingo (2 per page)
    cards = []
    for k in range(8):
        rnd = random.Random(2027 + k); b = BINGO[:]; rnd.shuffle(b); b = b[:12] + ["FREE"] + b[12:24]
        cells = "".join(
            (f'<div class="dark" style="background:{INK};display:flex;flex-direction:column;align-items:center;justify-content:center">'
             f'{icon(STAR, .3, INK)}<span class="bod gold" style="font-size:12pt;font-weight:700">{YEAR}</span></div>') if t == "FREE" else
            f'<div style="border:.8pt solid {GOLD};display:flex;align-items:center;justify-content:center;text-align:center;font-size:8.5pt;font-weight:600;'
            f'line-height:1.15;padding:.03in;text-transform:uppercase;letter-spacing:.06em">{t}</div>' for t in b)
        cards.append(f'<div style="height:4.55in;display:flex;flex-direction:column;align-items:center">'
                     f'<div style="display:flex;align-items:baseline;gap:.15in"><span class="bod gold" style="font-size:26pt">New Year\'s Bingo</span>'
                     f'<span class="kick" style="margin:0">Card {k + 1}</span></div>'
                     f'<div style="display:grid;grid-template-columns:repeat(5,1.2in);grid-template-rows:repeat(5,.72in);gap:.04in;margin-top:.08in">{cells}</div></div>')
    for k in range(0, 8, 2):
        P.append(page(f'<div style="flex:1;display:flex;flex-direction:column;justify-content:space-between;align-items:center">{cards[k]}'
                      f'<div style="width:100%;border-top:1px dashed #C9B58A"></div>{cards[k + 1]}</div>', top_fan=False))
    # 9 caller slips
    slips = [f'<div class="cut" style="width:1.15in;height:.9in;display:flex;align-items:center;justify-content:center;text-align:center;'
             f'font-size:8.5pt;font-weight:600;text-transform:uppercase;letter-spacing:.06em;padding:.05in;line-height:1.2">{t}</div>' for t in BINGO]
    P.append(page(head("For the host", "Bingo Caller Slips", "Cut out the slips and put them in a hat or glass. Draw one at a time and read it out. "
                       "Players mark the word if it is on their card. The first to get five in a row shouts &ldquo;Happy New Year!&rdquo;", 32)
                  + f'<div style="flex:1;display:flex;align-items:center;justify-content:center">{grid(slips, 6, "0")}</div>'))
    # 10 trivia
    tq = "".join(f'<div class="q" style="flex-direction:column;align-items:stretch;gap:.03in;padding:.045in 0"><div style="display:flex;gap:.12in">'
                 f'<span class="n">{i}</span><span style="font-size:9.5pt">{q}</span></div><div style="display:flex;gap:.35in;padding-left:.42in;font-size:9pt;font-weight:300">'
                 + "".join(f'<span><b style="color:{GOLD};font-weight:700">{"ABC"[j]}</b>&nbsp; {o}</span>' for j, o in enumerate(opts)) + '</div></div>'
                 for i, (q, opts, _) in enumerate(TRIVIA, 1))
    P.append(page(head("Around the world", "New Year Traditions Trivia", "", 30) + name_line(15) + f'<div class="grow">{tq}</div>'))
    # 11 would you rather
    P.append(page(head("New Year's Eve edition", "Would You Rather…", "Read one out, everyone picks a side, then explain why!", 36)
                  + '<div class="grow">' + "".join(f'<div class="q" style="font-size:10.5pt"><span class="n">{i}</span><span>Would you rather <b style="font-weight:600">{a}</b> or <b style="font-weight:600">{b}</b>?</span></div>'
                                                   for i, (a, b) in enumerate(WYR, 1)) + '</div>'))
    # 12 year in review
    P.append(page(head("Looking back", f"My {OLD} in Review", "", 36) + name_line()
                  + '<div class="grow">' + "".join(f'<div class="q" style="flex-direction:column;align-items:stretch;gap:.02in"><div style="display:flex;gap:.12in"><span class="n">{i:02d}</span>'
                                                   f'<span style="font-size:10pt;font-weight:600;letter-spacing:.04em">{q}</span></div><span class="line" style="margin-left:.42in;height:.3in;border-color:{SOFT}"></span></div>'
                                                   for i, q in enumerate(REVIEW, 1)) + '</div>'))
    # 13 predictions
    P.append(page(head("Seal it, open it next New Year's Eve", f"My {YEAR} Predictions", "", 36) + name_line()
                  + '<div class="grow">' + "".join(f'<div class="q"><span class="n">{i:02d}</span><span style="width:2.6in;flex:none">{q}</span><span class="line"></span></div>'
                                                   for i, q in enumerate(PREDICT, 1)) + '</div>'
                  + f'<div style="display:flex;justify-content:center;gap:.4in;font-size:9pt;margin-top:.1in;letter-spacing:.2em;text-transform:uppercase">'
                    f'<span>Sealed on 31.12.{OLD}</span><span>Open on 31.12.{YEAR}</span></div>'))
    # 14 resolutions (2 per page)
    res = card(f'<div class="kick" style="font-size:8pt">Hello {YEAR}</div><div class="bod gold" style="font-size:30pt;line-height:1.1">My Resolutions</div>{divider(150)}'
               + "".join(f'<div class="row" style="font-size:10pt;margin:.09in .3in 0"><span class="bod" style="color:{GOLD};font-weight:700;width:.25in">{i}</span><span class="line"></span></div>' for i in range(1, 6))
               + f'<div class="row" style="font-size:8pt;margin:.16in .3in 0;letter-spacing:.2em;text-transform:uppercase"><span>Signed</span><span class="line"></span></div>', 7, 4.95)
    P.append(page(f'<div style="flex:1;display:flex;flex-direction:column;align-items:center;justify-content:space-evenly">{res}{res}</div>', fr=False))
    # 15-16 toast or tell cards (12 per page)
    for half in (0, 1):
        cs = [f'<div class="card cut{" dark" if (i + half) % 2 else ""}" style="width:2.35in;height:2.15in;padding:.22in">'
              f'<div class="b1"></div><div style="position:relative;z-index:2"><div class="kick" style="font-size:6.5pt;letter-spacing:.3em">Toast or Tell</div>'
              f'{divider(80)}<div class="bod" style="font-size:12pt;line-height:1.3;margin-top:.06in">{t}</div></div></div>'
              for i, t in enumerate(TELL[half * 12:half * 12 + 12])]
        P.append(page((head("Conversation cards", "Toast or Tell", "Draw a card and answer it, or skip it by raising your glass and making a toast!", 32) if half == 0 else "")
                      + f'<div style="flex:1;display:flex;align-items:center;justify-content:center">{grid(cs, 3, "0")}</div>', fr=half == 0))
    # 17 countdown tags
    tg = [card(f'{icon(CLOCK if i < 5 else BALL, .7, INK)}<div class="kick" style="font-size:7pt;margin-top:.08in">Open at</div>'
               f'<div class="bod gold" style="font-size:34pt;font-weight:700;line-height:1">{t}<span style="font-size:14pt"> {ap}</span></div>{divider(110)}'
               f'<div style="font-size:9pt;letter-spacing:.22em;text-transform:uppercase">{m}</div>', 3.5, 3.15, dark=True, pad=".2in")
          for i, (t, ap, m) in enumerate(HOURS)]
    P.append(page(f'<div style="text-align:center;font-size:8pt;letter-spacing:.3em;text-transform:uppercase;color:{GOLD};margin-bottom:.1in">'
                  f'Countdown bag tags · fill a bag for every hour until midnight</div><div style="flex:1;display:flex;align-items:center;justify-content:center">{grid(tg, 2, "0")}</div>', fr=False))
    # 18-19 photo booth props
    bb = [f'<div class="cut" style="width:3.5in;height:2.05in;display:flex;align-items:center;justify-content:center;padding:.12in">'
          f'<div class="{"dark" if i % 3 != 1 else ""}" style="width:100%;height:100%;background:{INK if i % 3 != 1 else IVORY};border:2pt solid {GOLD};outline:.6pt solid {GOLD};outline-offset:-.08in;'
          f'display:flex;align-items:center;justify-content:center;text-align:center;padding:.15in;border-radius:{"1in" if i % 2 else "0"}">'
          f'<span class="bod gold" style="font-size:{22 if len(t) < 18 else 18}pt;line-height:1.15;font-weight:700">{t}</span></div></div>' for i, t in enumerate(BUBBLES)]
    P.append(page(f'<div style="text-align:center;font-size:8pt;letter-spacing:.3em;text-transform:uppercase;color:{GOLD};margin-bottom:.1in">'
                  f'Photo booth props · cut out and tape to a stick</div><div style="flex:1;display:flex;align-items:center;justify-content:center">{grid(bb, 2, "0")}</div>', fr=False))
    shp = [icon(p, s) for p, s in [(HAT, 2.6), (BOW, 2.6), (COUPE, 2.6), (TIARA, 2.6), (CLOCK, 2.4), (STAR, 2.4)]]
    shp = [f'<div style="width:3.5in;height:2.75in;display:flex;align-items:center;justify-content:center">{s}</div>' for s in shp]
    P.append(page(f'<div style="text-align:center;font-size:8pt;letter-spacing:.3em;text-transform:uppercase;color:{GOLD};margin-bottom:.1in">'
                  f'Photo booth props · cut around each shape and tape to a stick</div><div style="flex:1;display:flex;align-items:center;justify-content:center">{grid(shp, 2, "0")}</div>', fr=False))
    # 20 cupcake toppers (2in circles)
    designs = [f'<span class="bod gold" style="font-size:24pt;font-weight:700">{YEAR}</span>', icon(COUPE, 1.05, INK), icon(STAR, 1.0, INK),
               f'<span class="bod gold" style="font-size:20pt;font-style:italic">Cheers</span>', icon(CLOCK, 1.15, INK),
               icon(FAN, 1.1, INK), f'<span class="bod gold" style="font-size:12pt;line-height:1.1;letter-spacing:.06em">HAPPY<br>NEW YEAR</span>', icon(BALL, 1.15, INK)]
    tops = [f'<div class="dark" style="width:2in;height:2in;border-radius:50%;background:{INK};display:flex;align-items:center;justify-content:center;text-align:center;'
            f'border:1px dashed #C9B58A;box-shadow:inset 0 0 0 .07in {INK},inset 0 0 0 .085in {GOLD},inset 0 0 0 .13in {INK},inset 0 0 0 .14in {GOLD}">{designs[i % 8]}</div>' for i in range(12)]
    P.append(page(f'<div style="text-align:center;font-size:8pt;letter-spacing:.3em;text-transform:uppercase;color:{GOLD};margin-bottom:.1in">'
                  f'Cupcake toppers · 2 inch circles · use a 2" circle punch or scissors</div><div style="flex:1;display:flex;align-items:center;justify-content:center">{grid(tops, 3, ".25in .35in")}</div>', fr=False))
    # 21 food tent cards (6 per page, fold in half)
    tent = (f'<div class="cut" style="width:3.5in;height:3.1in;display:flex;flex-direction:column">'
            f'<div style="height:1.55in;border-bottom:1px dashed #C9B58A;display:flex;align-items:center;justify-content:center;transform:rotate(180deg)">'
            f'{icon(FAN, .7)}</div><div style="height:1.55in;padding:.16in .25in;display:flex;flex-direction:column;align-items:center;justify-content:center;position:relative">'
            f'<div style="position:absolute;inset:.1in;border:1pt solid {GOLD}"></div><div class="kick" style="font-size:6.5pt">On the menu</div>'
            f'<span class="line" style="width:100%;flex:none;height:.4in"></span><span class="line" style="width:70%;flex:none;height:.3in;border-color:{SOFT}"></span></div></div>')
    P.append(page(f'<div style="text-align:center;font-size:8pt;letter-spacing:.3em;text-transform:uppercase;color:{GOLD};margin-bottom:.1in">'
                  f'Food tent cards · cut out, write your dish, fold along the middle line</div><div style="flex:1;display:flex;align-items:center;justify-content:center">{grid([tent] * 6, 2, "0")}</div>', fr=False))
    # 22-26 banner pennants (4 per page)
    letters = list("HAPPY") + ["✦"] + list("NEW") + ["✦"] + list("YEAR") + list(YEAR)
    letters += ["fan"] * (20 - len(letters))
    pens = []
    for c in letters:
        mid = (icon(FAN, 1.7, INK) if c == "fan" else icon(STAR, 1.5, INK) if c == "✦" else
               f'<span class="bod gold" style="font-size:120pt;font-weight:700;line-height:1">{c}</span>')
        pens.append(f'<div class="dark" style="width:3.45in;height:4.6in;position:relative">'
                    f'<svg viewBox="0 0 355 475" style="position:absolute;inset:0;width:100%;height:100%"><polygon points="2,2 353,2 353,360 177,473 2,360" fill="{INK}" stroke="#C9B58A" stroke-dasharray="6 4"/>'
                    f'<polygon points="16,16 339,16 339,352 177,456 16,352" fill="none" stroke="url(#g)" stroke-width="3"/>'
                    f'<polygon points="25,25 330,25 330,347 177,445 25,347" fill="none" stroke="url(#g)" stroke-width="1"/>'
                    f'{fan(177, 25, 46, 6, 0, 180, 10)}<circle cx="45" cy="50" r="6" fill="none" stroke="#C9B58A"/><circle cx="310" cy="50" r="6" fill="none" stroke="#C9B58A"/></svg>'
                    f'<div style="position:absolute;left:0;right:0;top:.7in;height:3in;display:flex;align-items:center;justify-content:center">{mid}</div></div>')
    for k in range(0, 20, 4):
        P.append(page(f'<div style="flex:1;display:flex;align-items:center;justify-content:center">{grid(pens[k:k + 4], 2, ".08in .1in")}</div>', fr=False))
    # 27 answer key
    key = "".join(f'<div class="q" style="font-size:10pt"><span class="n">{i}</span><span style="flex:1">{q}</span>'
                  f'<b style="font-weight:700;color:{GOLD};white-space:nowrap">{"ABC"[a]} · {opts[a]}</b></div>' for i, (q, opts, a) in enumerate(TRIVIA, 1))
    P.append(page(head("For the host", "Trivia Answer Key", "", 34) + f'<div class="grow">{key}</div>'
                  + f'<div class="foot" style="margin-top:.15in">Happy New Year · {YEAR}</div>'))
    return P


if __name__ == "__main__":
    os.makedirs(os.path.join(os.path.dirname(__file__) or ".", "out"), exist_ok=True)
    for k, (w, h) in SIZES.items():
        W, H = w, h
        html = (f'<!DOCTYPE html><html><head><meta charset="utf-8">{FONTS}<style>{css(w, h)}</style></head><body>{DEFS}'
                + "".join(pages()) + "</body></html>")
        open(os.path.join(os.path.dirname(__file__) or ".", "out", f"kit_{k}.html"), "w").write(html)
    print("ok")
