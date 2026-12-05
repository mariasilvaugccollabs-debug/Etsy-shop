"""25 Valentine word arts in 5 trendy styles. Each fn -> (svg body, w, h)."""
from vd_core import P, INK, heart, spk, squiggle, fancy_bow, line, smooth, R

W, H = 600, 300


def _t(x, y, s, c, size, font, weight=400, extra="", style="normal", ls=0):
    return (f'<text x="{x}" y="{y}" font-family="{font}" font-weight="{weight}" font-style="{style}" font-size="{size}" '
            f'fill="{c}" text-anchor="middle" letter-spacing="{ls}" {extra}>{s}</text>')


def retro(txt, c, shadow, size=110):
    """chunky retro lettering with an offset shadow and painted texture."""
    def f():
        o = _t(306, 186, txt, shadow, size, "Shrikhand", extra='opacity=".9"')
        o += _t(300, 180, txt, c, size, "Shrikhand", extra='filter="url(#wc)"')
        o += _t(300, 180, txt, "none", size, "Shrikhand", extra=f'stroke="{shadow}" stroke-width="1.2" opacity=".5"')
        o += spk([(70, 70, 16), (540, 90, 12), (520, 230, 8)], P["gold"], 2.6)
        return o, W, H
    return f


def arched(txt, c, accent, size=72):
    def f():
        o = ('<defs><path id="arc" d="M90,230 A240,200 0 0 1 510,230"/></defs>'
             f'<text font-family="Shrikhand" font-size="{size}" fill="{c}" filter="url(#wc)" text-anchor="middle" letter-spacing="2">'
             f'<textPath href="#arc" startOffset="50%">{txt}</textPath></text>')
        o += heart(300, 220, 2.0, accent, w=2)
        return o, W, H
    return f


def script(txt, c, accent, size=96):
    def f():
        o = _t(300, 170, txt, c, size, "Dancing Script", 700, 'filter="url(#wc)"')
        o += squiggle(170, 215, 430, 215, accent, amp=6, waves=4, w=3.4)
        o += heart(120, 90, 1.3, accent, w=1.8, deg=-15) + heart(486, 82, 1.6, c, w=1.8, deg=15)
        return o, W, H
    return f


def elegant(txt, c, size=110, line2=None):
    def f():
        if line2:
            o = _t(300, 115, txt, c, size, "Ms Madi", extra='filter="url(#wc)"')
            o += _t(300, 245, line2, c, size, "Ms Madi", extra='filter="url(#wc)"')
        else:
            o = _t(300, 185, txt, c, size, "Ms Madi", extra='filter="url(#wc)"')
        o += spk([(60, 80, 14), (548, 70, 11), (560, 210, 7), (48, 220, 7)], P["gold"], 2.4)
        return o, W, H
    return f


def stacked(top, big, c, accent):
    def f():
        o = _t(300, 92, top, accent, 30, "Montserrat", 800, ls=10)
        o += _t(300, 196, big, c, 96, "Dancing Script", 700, 'filter="url(#wc)"')
        o += fancy_bow(300, 238, 0.7, accent, w=1.6)
        return o, W, H
    return f


WORDS = [
    ("lover_girl", arched("lover girl", P["cherry"], P["baby"])),
    ("xoxo", retro("xoxo", P["pink"], P["burgundy"], 130)),
    ("be_mine", script("Be Mine", P["red"], P["pink"])),
    ("galentines_club", stacked("THE", "Galentine's Club", P["pink"], P["red"])),
    ("happy_valentines_day", elegant("Happy", P["cherry"], 104, "Valentine's Day")),
    ("love_bug", retro("Love Bug", P["red"], P["burgundy"], 104)),
    ("hugs_and_kisses", script("Hugs &amp; Kisses", P["cherry"], P["baby"], 84)),
    ("self_love_club", arched("self love club", P["pink"], P["red"], 62)),
    ("sweetheart", elegant("Sweetheart", P["red"], 130)),
    ("cutie_pie", retro("Cutie Pie", P["baby"], P["cherry"], 100)),
    ("hopeless_romantic", stacked("HOPELESS", "Romantic", P["red"], P["pink"])),
    ("be_my_valentine", script("Be My Valentine", P["pink"], P["red"], 76)),
    ("heart_eyes", retro("Heart Eyes", P["coral"], P["burgundy"], 98)),
    ("sending_love", elegant("Sending Love", P["pink"], 116)),
    ("cherry_on_top", arched("cherry on top", P["red"], P["cherry"], 64)),
    ("smitten", script("Smitten", P["red"], P["coral"], 110)),
    ("love_notes", stacked("LITTLE", "Love Notes", P["cherry"], P["baby"])),
    ("forever_yours", elegant("Forever Yours", P["burgundy"], 112)),
    ("crush", retro("Crush", P["red"], P["burgundy"], 140)),
    ("lovestruck", arched("lovestruck", P["coral"], P["pink"], 74)),
    ("sweet_talk", script("Sweet Talk", P["cherry"], P["butter"], 104)),
    ("love_always", elegant("Love Always", P["red"], 120)),
    ("valentine_vibes", stacked("VALENTINE", "Vibes", P["pink"], P["cherry"])),
    ("love_you_more", script("Love You More", P["red"], P["baby"], 84)),
    ("head_over_heels", arched("head over heels", P["cherry"], P["red"], 58)),
]
