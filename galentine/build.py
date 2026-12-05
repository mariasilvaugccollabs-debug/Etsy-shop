"""Galentine's party games: printable PDF pages (watercolor style). python3 build.py -> out/games_letter.html, out/games_a4.html"""
import random, os

SIZES = dict(letter=("8.5in", "11in"), a4=("210mm", "297mm"))
FONTS = ('<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,600;1,500;1,600'
         '&family=Dancing+Script:wght@700&family=Montserrat:wght@500;600;700&display=block" rel="stylesheet">')
RED, PINK, ROSE, INK, CREAM = "#C8364E", "#F4B6C2", "#E87A8E", "#4A2C32", "#FFF9F5"


def css(w, h):
    return f"""@page{{size:{w} {h};margin:0}}*{{box-sizing:border-box;margin:0;padding:0}}
body{{font-family:Montserrat;color:{INK};-webkit-print-color-adjust:exact}}
.page{{width:{w};height:{h};position:relative;overflow:hidden;background:{CREAM};page-break-after:always;padding:.55in .6in .5in}}
.page:before{{content:"";position:absolute;inset:.22in;border:1.5px solid {PINK};border-radius:14px}}
.page:after{{content:"";position:absolute;inset:.29in;border:.75px dashed {PINK};border-radius:10px}}
.deco{{position:absolute;z-index:1}}.in{{position:relative;z-index:2;height:100%;display:flex;flex-direction:column}}
h1{{font-family:'Dancing Script';color:{RED};font-size:52pt;text-align:center;line-height:1;margin-top:.12in}}
.kick{{font-size:9pt;letter-spacing:.32em;text-transform:uppercase;text-align:center;color:{ROSE};font-weight:700}}
.sub{{font-family:'Cormorant Garamond';font-style:italic;font-size:14pt;text-align:center;margin:.06in 0 .16in}}
.line{{border-bottom:1px solid {PINK};flex:1;min-width:.5in;height:1.1em;display:inline-block}}
.row{{display:flex;align-items:flex-end;gap:.1in}}
.q{{font-size:10.5pt;padding:.075in 0;border-bottom:1px dotted {PINK};display:flex;gap:.12in;align-items:flex-end}}
.n{{font-family:'Cormorant Garamond';font-weight:600;color:{RED};font-size:13pt;width:.28in;flex:none}}
.grow{{flex:1;display:flex;flex-direction:column;justify-content:space-evenly}}
.foot{{font-size:7.5pt;text-align:center;color:{ROSE};letter-spacing:.2em;text-transform:uppercase;margin-top:.08in}}
"""


def page(body, deco=()):
    d = "".join(f'<img class="deco" src="../assets/{f}.png" style="{st}">' for f, st in deco)
    return f'<div class="page">{d}<div class="in">{body}</div></div>'


def head(kick, title, sub=""):
    fs = "52pt" if len(title) <= 17 else ("44pt" if len(title) <= 21 else "38pt")
    return f'<div class="kick">{kick}</div><h1 style="font-size:{fs}">{title}</h1>' + (f'<div class="sub">{sub}</div>' if sub else '<div style="height:.14in"></div>')


def name_score(total=None):
    s = f'<span style="margin-left:.3in">Score</span><span class="line" style="flex:none;width:.6in"></span>/ {total}' if total else ""
    return f'<div class="row" style="font-size:10pt;margin-bottom:.12in">Name<span class="line"></span>{s}</div>'


TL = ("top:.1in;left:.1in;width:1.05in;transform:rotate(-12deg)")
TR = ("top:.1in;right:.1in;width:1.05in;transform:rotate(12deg)")
BL = ("bottom:.1in;left:.1in;width:1.15in")
BR = ("bottom:.1in;right:.1in;width:1.15in")

# ---------------------------------------------------------------- content
BINGO = ["has been to a concert this year", "can do a cartwheel", "has a pet", "is wearing pink", "read a book this month",
         "has never seen Titanic", "speaks two or more languages", "has a tattoo", "drinks coffee every day",
         "has known the host 10+ years", "loves pineapple on pizza", "has a winter birthday", "cried at a movie this year",
         "can whistle a tune", "has met a celebrity", "has travelled solo", "knows every word to a 90s song",
         "owns 10+ pairs of shoes", "baked something this week", "is an only child", "carries a lucky charm",
         "went to school with the host", "prefers the beach to the mountains", "has a secret talent"]
KNOWS = ["Her go-to coffee order", "Her comfort movie", "Her dream travel destination", "Her biggest pet peeve",
         "Her favourite snack", "Her celebrity crush", "Her hidden talent", "Her favourite flower",
         "Her karaoke song", "Her first job", "Her love language", "Her favourite colour",
         "Something she can't live without", "Her zodiac sign", "Where you'll find her on a Saturday"]
THIS = [("Coffee", "Tea"), ("Sunrise", "Sunset"), ("Rom-com", "Thriller"), ("Roses", "Tulips"), ("Pizza", "Sushi"),
        ("Beach", "Mountains"), ("Texting", "Calling"), ("Sweet", "Salty"), ("Night in", "Night out"), ("Heels", "Sneakers"),
        ("Cats", "Dogs"), ("Breakfast", "Dinner"), ("Pink", "Red"), ("Book", "Movie"), ("Bubble bath", "Shower"),
        ("Summer", "Winter"), ("Chocolate", "Vanilla"), ("Dance", "Sing"), ("Plan ahead", "Go with the flow"),
        ("Champagne", "Lemonade")]
MOST = ["cry at a rom-com", "be late to her own party", "text back in three seconds", "adopt five cats",
        "become famous", "plan the next girls' trip", "leave her phone at home", "start a dance party",
        "win a reality show", "give the best advice", "order dessert first", "know all the gossip",
        "fall asleep first at a sleepover", "make friends with the waiter", "have a ten-step skincare routine"]
WYR = [("have a picnic in Paris", "a spa day in Bali"), ("only watch rom-coms for a year", "only listen to love songs for a year"),
       ("get breakfast in bed every day", "host a dinner party every week"), ("talk to animals", "speak every language"),
       ("always be ten minutes early", "always be ten minutes late"), ("give up chocolate for a month", "give up coffee for a month"),
       ("relive your favourite day", "skip your worst one"), ("have a personal stylist", "have a personal chef"),
       ("take a road trip with your besties", "go on a cruise with your besties"), ("never use social media again", "never watch TV again"),
       ("have a theme song when you walk in", "have a laugh track when you tell a joke"), ("win the lottery", "find true love tomorrow")]
SCRAMBLE = ["FRIENDSHIP", "GALENTINE", "BESTIE", "CHOCOLATE", "ROSES", "CUPCAKE", "PARTY", "HEARTS", "SISTERHOOD",
            "SPARKLE", "GIGGLES", "BRUNCH", "CHAMPAGNE", "LIPSTICK", "CONFETTI"]
SEARCH = ["GALENTINE", "FRIENDS", "BESTIE", "LOVE", "HEARTS", "ROSES", "PINK", "BRUNCH", "CUPCAKE", "PARTY",
          "SISTERS", "GIGGLE", "CHERRY", "BOWS", "CANDY", "SWEET"]
TEA = ["What's the best advice a friend has ever given you?", "Which memory with this group makes you laugh the most?",
       "What small thing instantly makes your day better?", "If your life were a movie, what would it be called?",
       "What's on your bucket list for this year?", "What song always gets you dancing?",
       "Who was your first celebrity crush?", "What's the most spontaneous thing you've ever done?",
       "What's your go-to karaoke song?", "Describe your perfect Sunday.", "What's a compliment you'll never forget?",
       "What's the best gift you've ever received?", "Which friend here would survive a zombie apocalypse?",
       "What's a skill you'd love to learn?", "What was your most embarrassing moment at school?",
       "What's your favourite tradition?", "Where would you go on a girls' trip with no budget?",
       "What's something you're proud of this year?", "What's your guilty-pleasure TV show?",
       "What did you want to be when you grew up?", "What's the best date you've ever been on?",
       "Which fictional character are you most like?", "What hobby would you start tomorrow if you had the time?",
       "What makes a friendship last?"]
AWARDS = [("The Hype Woman", "for always cheering the loudest"), ("The Planner", "for keeping this group together"),
          ("The Fashionista", "for always looking fabulous"), ("The Therapist", "for the best advice, free of charge"),
          ("The Snack Queen", "for never arriving empty-handed"), ("The Party Starter", "for getting everyone on the dance floor"),
          ("The Night Owl", "for being the last one standing"), ("The Storyteller", "for the best stories in the group"),
          ("The Bookworm", "for always having a recommendation"), ("The Adventurer", "for saying yes to everything"),
          ("The Foodie", "for knowing every good restaurant in town"), ("Fashionably Late", "for being worth the wait")]
LETTER = ("Dear {name}, Happy Galentine's Day! You are the most {adjective} friend in the whole {place}. "
          "I still laugh about the time we {verb_past} at the {place2} and you {verb_past2} a {noun}. "
          "Nobody else can {verb} like you do. You make me feel like a {adjective2} {noun2} every single day. "
          "Let's celebrate with {number} {food_plural} and a giant {drink}. "
          "I love you more than {plural_noun}! XOXO, {your_name}")
LABEL = dict(name="friend's name", adjective="adjective", place="place", verb_past="verb, past tense", place2="place",
             verb_past2="verb, past tense", noun="noun", verb="verb", adjective2="adjective", noun2="noun", number="number",
             food_plural="food, plural", drink="drink", plural_noun="plural noun", your_name="your name")


def scramble(w, rnd):
    while True:
        s = list(w); rnd.shuffle(s); s = "".join(s)
        if s != w:
            return s


def wordsearch(words, n=14, seed=7):
    rnd = random.Random(seed)
    while True:
        g = [[None] * n for _ in range(n)]; pos = {}
        ok = True
        for w in sorted(words, key=len, reverse=True):
            for _ in range(400):
                dx, dy = rnd.choice([(1, 0), (0, 1), (1, 1), (1, -1)])
                x0, y0 = rnd.randrange(n), rnd.randrange(n)
                cells = [(x0 + dx * i, y0 + dy * i) for i in range(len(w))]
                if all(0 <= x < n and 0 <= y < n and g[y][x] in (None, w[i]) for i, (x, y) in enumerate(cells)):
                    for i, (x, y) in enumerate(cells):
                        g[y][x] = w[i]
                    pos[w] = cells; break
            else:
                ok = False; break
        if ok:
            break
    used = {c for cs in pos.values() for c in cs}
    for y in range(n):
        for x in range(n):
            if g[y][x] is None:
                g[y][x] = rnd.choice("ABCDEFGHIKLMNOPRSTUVWY")
    return g, used


def grid_html(g, used=None, cell=".38in", fs="14pt"):
    o = f'<div style="display:grid;grid-template-columns:repeat({len(g)},{cell});justify-content:center;margin:.1in 0">'
    for y, r in enumerate(g):
        for x, ch in enumerate(r):
            hi = used and (x, y) in used
            st = f"background:{PINK};border-radius:50%;color:{RED};font-weight:700" if hi else ""
            o += f'<div style="height:{cell};display:flex;align-items:center;justify-content:center;font-size:{fs};font-weight:600;{st}">{ch}</div>'
    return o + "</div>"


# ---------------------------------------------------------------- pages
def pages():
    P = []
    # host guide
    P.append(page(head("Host guide", "Galentine's Games", "Everything you need for the sweetest girls' night") + f"""
<div class="grow" style="font-size:10pt;line-height:1.45">{''.join(f'<div><b style="color:{RED}">{t}</b> · {d}</div>' for t, d in [
 ("Find a Gal Who Bingo", "Give every guest a card. Mingle and write a name in each square. Five in a row wins."),
 ("Who Knows Her Best?", "Pick a guest of honour. Everyone answers, then she reads her own answers out loud. One point per match."),
 ("This or That", "Circle your pick for each pair, then compare with the group. Most matches with the host wins."),
 ("Most Likely To", "Write the name of the friend most likely to do each thing. Read them out and see who gets the most votes."),
 ("Would You Rather", "Read one question at a time. Everyone answers and explains why. No points, only laughs."),
 ("Love Word Scramble", "Unscramble the 15 words. The first guest with every word right wins. Answers are at the back."),
 ("Galentine's Word Search", "Find all 16 hidden words. The words go across, down and diagonally. Answers are at the back."),
 ("Bestie Fill-in-the-Blank", "Without showing the letter, ask a friend for each word in brackets, then read the finished letter out loud."),
 ("Spill the Tea Cards", "Cut out the cards. Take turns drawing one and answering it."),
 ("Gal Pal Awards", "Cut out the awards, write a name on each and hand them out at the end of the night.")])}</div>
<div style="font-size:8.5pt;text-align:center;margin-top:.1in;line-height:1.5">Also inside: a score sheet, answer keys, a fill-in invitation and a welcome sign.<br>
Print on US Letter or A4 paper at 100% scale. Personal use only.</div>""", [("Bow_Satin_Pink", TL), ("Cherries_Bow", TR), ("Macarons", "bottom:.1in;right:.1in;width:.8in")]))
    # bingo cards
    for k in range(8):
        rnd = random.Random(100 + k); b = BINGO[:]; rnd.shuffle(b); b = b[:12] + ["FREE"] + b[12:24]
        cells = "".join(
            (f'<div style="border:1.5px solid {PINK};border-radius:8px;display:flex;align-items:center;justify-content:center;background:#FDE8EC">'
             f'<img src="../assets/Galentines_Club.png" style="width:88%"></div>') if t == "FREE" else
            (f'<div style="border:1.5px solid {PINK};border-radius:8px;padding:.07in;display:flex;flex-direction:column;justify-content:space-between;'
             f'background:#fff;text-align:center"><div style="font-size:8.6pt;line-height:1.25;font-weight:600">{t}</div>'
             f'<div style="border-bottom:1px solid {PINK};height:.2in"></div></div>') for t in b)
        P.append(page(head(f"Card {k + 1} of 8", "Find a Gal Who…", "Mingle, find a friend for each square and write her name. Five in a row wins!")
                      + f'<div style="flex:1;display:grid;grid-template-columns:repeat(5,1fr);grid-template-rows:repeat(5,1fr);gap:.07in;margin:.05in 0 .1in">{cells}</div>',
                      [("Heart_Red", "top:.15in;left:.2in;width:.95in;transform:rotate(-15deg)"), ("Heart_Gingham", "top:.15in;right:.2in;width:.95in;transform:rotate(15deg)")]))
    # who knows her best
    P.append(page(head("How well do you know her?", "Who Knows Her Best?") + name_score(15)
                  + '<div class="row" style="font-size:10pt;margin-bottom:.06in">Guest of honour<span class="line"></span></div><div class="grow">'
                  + "".join(f'<div class="q"><span class="n">{i}</span><span style="width:2.7in;flex:none">{q}</span><span class="line"></span></div>' for i, q in enumerate(KNOWS, 1))
                  + "</div>", [("Teacup", TL), ("Pearl_Locket", TR), ("Tulip", BR)]))
    # this or that
    rows = "".join(f'<div class="q" style="justify-content:center;font-size:11.5pt"><span class="n">{i}</span>'
                   f'<span style="width:2.3in;text-align:right">{a}</span><span style="font-family:Dancing Script;color:{ROSE};font-size:14pt;width:.5in;text-align:center">or</span>'
                   f'<span style="width:2.3in">{b}</span></div>' for i, (a, b) in enumerate(THIS, 1))
    P.append(page(head("Galentine's edition", "This or That", "Circle your pick, then compare answers with your besties") + name_score()
                  + f'<div class="grow">{rows}</div>', [("Latte_Mug", TL), ("Strawberry_Milk", TR), ("Cupcake", BL)]))
    # most likely to
    P.append(page(head("Who in the group is", "Most Likely To…", "Write the name of the friend who fits best") + name_score()
                  + '<div class="grow">' + "".join(f'<div class="q"><span class="n">{i}</span><span style="width:3.1in;flex:none">…{q}</span><span class="line"></span></div>' for i, q in enumerate(MOST, 1))
                  + "</div>", [("Lipstick", TL), ("Heart_Sunglasses", TR), ("Perfume", BR)]))
    # would you rather
    P.append(page(head("Galentine's edition", "Would You Rather…") + '<div class="grow">'
                  + "".join(f'<div class="q" style="font-size:11.5pt;flex-direction:column;align-items:center;gap:.02in;border-bottom-style:dashed">'
                            f'<div>{a}</div><div style="font-family:Dancing Script;color:{RED};font-size:15pt">or</div><div>{b}?</div></div>' if False else
                            f'<div class="q" style="font-size:11pt"><span class="n">{i}</span><span>Would you rather <b>{a}</b> or <b>{b}</b>?</span></div>'
                            for i, (a, b) in enumerate(WYR, 1)) + "</div>", [("Polaroid", TL), ("Camera", TR), ("Heart_Balloons", BL)]))
    # scramble
    rnd = random.Random(3)
    sc = [(scramble(w, rnd), w) for w in SCRAMBLE]
    P.append(page(head("Unscramble the words", "Love Word Scramble") + name_score(15) + '<div class="grow">'
                  + "".join(f'<div class="q" style="font-size:12pt"><span class="n">{i}</span><span style="width:2.3in;flex:none;letter-spacing:.18em;font-weight:700;color:{RED}">{s}</span><span class="line"></span></div>'
                            for i, (s, w) in enumerate(sc, 1)) + "</div>", [("Candy_Heart_Be_Mine", TL), ("Candy_Heart_Xoxo", TR), ("Candy_Jar", BR)]))
    # word search
    g, used = wordsearch(SEARCH)
    words = "".join(f'<span style="width:1.55in;font-size:10pt;font-weight:600;letter-spacing:.08em">♡ {w}</span>' for w in sorted(SEARCH))
    P.append(page(head("Find all 16 words", "Galentine's Word Search") + name_score() + grid_html(g, None, ".42in", "15pt")
                  + f'<div style="display:flex;flex-wrap:wrap;justify-content:center;gap:.06in .1in;margin-top:.12in">{words}</div>',
                  [("Heart_Wreath", TL), ("Butterfly", TR)]))
    # fill-in letter
    txt = LETTER
    for k, lab in LABEL.items():
        txt = txt.replace("{" + k + "}", f'<span style="display:inline-block;min-width:1.35in;border-bottom:1px solid {ROSE};text-align:center;'
                          f'font-size:8.5pt;color:{ROSE};vertical-align:-0.2em;line-height:2.6;padding-top:.06in">{lab}</span>', 1)
    txt = txt.replace("Dear", "Dear").replace(" Happy", "<br><br>Happy").replace("XOXO,", "<br><br>XOXO,")
    P.append(page(head("A love letter to my bestie", "Bestie Fill-in-the-Blank", "Ask a friend for each word in brackets, then read your letter out loud")
                  + f'<div class="grow"><div style="font-family:Cormorant Garamond;font-size:16pt;line-height:2.15;padding:.1in .2in">{txt}</div></div>',
                  [("Love_Letter", TL), ("Envelope_Wax_Seal", TR), ("Love_Stamp", BR)]))
    # tea cards (8 per page)
    for k in range(3):
        cs = TEA[k * 8:(k + 1) * 8]
        cards = "".join(f'<div style="border:1.5px dashed {ROSE};border-radius:12px;display:flex;flex-direction:column;align-items:center;justify-content:center;'
                        f'padding:.15in;text-align:center;background:#fff;position:relative"><img src="../assets/{["Teacup", "Heart_Red", "Cherries", "Bow_Gingham"][i % 4]}.png" style="width:.5in;margin-bottom:.08in">'
                        f'<div style="font-family:Cormorant Garamond;font-weight:600;font-size:13.5pt;line-height:1.25">{q}</div>'
                        f'<div style="position:absolute;bottom:.08in;font-size:6.5pt;letter-spacing:.25em;color:{ROSE}">SPILL THE TEA</div></div>' for i, q in enumerate(cs))
        P.append(page(head(f"Cut out the cards · {k + 1} of 3", "Spill the Tea")
                      + f'<div style="flex:1;display:grid;grid-template-columns:1fr 1fr;grid-template-rows:repeat(4,1fr);gap:.12in;margin-bottom:.08in">{cards}</div>',
                      [("Teacup", "top:.1in;left:.15in;width:1in;transform:rotate(-10deg)"), ("Macarons", "top:.1in;right:.15in;width:1.05in")]))
    # awards (6 per page)
    for k in range(2):
        aw = AWARDS[k * 6:(k + 1) * 6]
        cards = "".join(f'<div style="border:1.5px solid {PINK};border-radius:12px;background:#fff;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;padding:.12in">'
                        f'<img src="../assets/{["Ring", "Heart_Pearls", "Rose_Bouquet", "Disco_Heart", "Coupe_Cherry", "Gift_Box"][i]}.png" style="width:.62in">'
                        f'<div style="font-size:7pt;letter-spacing:.3em;color:{ROSE};font-weight:700;margin-top:.04in">GAL PAL AWARD</div>'
                        f'<div style="font-family:Dancing Script;color:{RED};font-size:25pt;line-height:1.15">{t}</div>'
                        f'<div style="font-family:Cormorant Garamond;font-style:italic;font-size:11.5pt">{s}</div>'
                        f'<div style="width:80%;border-bottom:1px solid {PINK};height:.32in"></div><div style="font-size:7pt;letter-spacing:.2em;margin-top:.03in">AWARDED TO</div></div>'
                        for i, (t, s) in enumerate(aw))
        P.append(page(head(f"Cut out and hand out · {k + 1} of 2", "Gal Pal Awards")
                      + f'<div style="flex:1;display:grid;grid-template-columns:1fr 1fr;grid-template-rows:repeat(3,1fr);gap:.14in;margin-bottom:.08in">{cards}</div>',
                      [("Ribbon_Banner_Pink", "top:.12in;left:.1in;width:1.3in;transform:rotate(-8deg)"), ("Pearl_Strand", "top:.1in;right:.1in;width:1.2in")]))
    # score sheet
    games = ["Bingo", "Knows Her", "This/That", "Scramble", "Search", "Bonus", "Total"]
    th = "".join(f'<th style="font-size:8.5pt;padding:.06in .02in;color:{RED}">{t}</th>' for t in ["Player"] + games)
    trs = "".join("<tr>" + "".join(f'<td style="border:1px solid {PINK};height:.42in;{"width:1.7in" if j == 0 else ""}"></td>' for j in range(8)) + "</tr>" for _ in range(14))
    P.append(page(head("Keep track of the winners", "Score Sheet")
                  + f'<table style="border-collapse:collapse;width:100%;background:#fff"><tr>{th}</tr>{trs}</table>',
                  [("Cheers", TL), ("Heart_Wings", TR)]))
    # answers
    ans = "".join(f'<div style="font-size:10pt;padding:.035in 0"><span class="n" style="display:inline-block">{i}</span>{s} → <b style="color:{RED}">{w}</b></div>'
                  for i, (s, w) in enumerate(sc, 1))
    P.append(page(head("For the host", "Answer Keys") + f'<div style="display:flex;gap:.25in;align-items:flex-start">'
                  f'<div style="flex:1"><div class="kick" style="text-align:left;margin-bottom:.05in">Love Word Scramble</div>{ans}</div>'
                  f'<div><div class="kick" style="margin-bottom:.02in">Word Search</div>{grid_html(g, used, ".24in", "9.5pt")}</div></div>',
                  [("Heart_Key", TR), ("Heart_Padlock", BL)]))
    # invitations (2 per page)
    inv = (f'<div style="flex:1;border:1.5px solid {PINK};border-radius:14px;background:#fff;display:flex;flex-direction:column;align-items:center;justify-content:center;padding:.2in .4in;position:relative;overflow:hidden">'
           f'<img src="../assets/Bow_Satin_Pink.png" style="position:absolute;top:.06in;left:.1in;width:.95in;transform:rotate(-12deg)">'
           f'<img src="../assets/Cherries.png" style="position:absolute;bottom:.08in;right:.1in;width:.85in">'
           f'<div class="kick">You\'re invited to a</div><div style="font-family:Dancing Script;color:{RED};font-size:44pt;line-height:1.05">Galentine\'s Party</div>'
           f'<div style="font-family:Cormorant Garamond;font-style:italic;font-size:13pt;margin-bottom:.12in">wine, snacks, games &amp; my favourite girls</div>'
           + "".join(f'<div class="row" style="width:4.3in;font-size:9.5pt;letter-spacing:.15em;font-weight:600;margin:.05in 0">{t}<span class="line"></span></div>' for t in ["DATE", "TIME", "PLACE", "RSVP"])
           + "</div>")
    P.append(page(f'<div style="flex:1;display:flex;flex-direction:column;gap:.25in;padding:.1in 0">{inv}{inv}</div>'
                  f'<div class="foot">Cut along the borders · two invitations per page</div>'))
    # welcome sign
    P.append(page(f'<div style="flex:1;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center">'
                  f'<div class="kick" style="font-size:13pt">Welcome to</div><img src="../assets/Galentines_Club.png" style="width:85%;margin:.15in 0">'
                  f'<div style="font-family:Cormorant Garamond;font-style:italic;font-size:22pt">grab a drink, find a gal &amp; let the games begin</div></div>',
                  [("Rose_Bouquet", "top:.2in;left:.2in;width:2in;transform:rotate(-10deg)"), ("Tulips_Wrapped", "top:.2in;right:.2in;width:1.9in;transform:rotate(10deg)"),
                   ("Heart_Garland", "bottom:.3in;left:50%;transform:translateX(-50%);width:5.5in")]))
    return P


if __name__ == "__main__":
    os.makedirs("out", exist_ok=True)
    P = pages()
    for k, (w, h) in SIZES.items():
        open(f"out/games_{k}.html", "w").write(f'<!DOCTYPE html><html><head><meta charset="utf-8">{FONTS}<style>{css(w, h)}</style></head><body>{"".join(P)}</body></html>')
    print(len(P), "pages")
