W, H = 480, 672


def stripes(c1, c2, w=22):
    s = [f'<rect width="{W}" height="{H}" fill="{c2}"/>']
    k = -H
    i = 0
    while k < W + H:
        if i % 2 == 0:
            s.append(f'<polygon points="{k},{H} {k+w},{H} {k+w+H},0 {k+H},0" fill="{c1}"/>')
        k += w
        i += 1
    return "\n".join(s)


def spark(x, y, r, c):
    q = r * 0.15
    p = (f"M{x},{y-r} C{x+q},{y-q} {x+q},{y-q} {x+r},{y} C{x+q},{y+q} {x+q},{y+q} {x},{y+r} "
         f"C{x-q},{y+q} {x-q},{y+q} {x-r},{y} C{x-q},{y-q} {x-q},{y-q} {x},{y-r} Z")
    return f'<path d="{p}" fill="{c}"/>'


def bow(cx, cy, s, main, dark):
    def t(x, y):
        return f"{cx+x*s:.1f},{cy+y*s:.1f}"
    return f'''
<path d="M{t(-8,4)} C{t(-20,22)} {t(-28,40)} {t(-34,56)} L{t(-21,50)} L{t(-14,62)} C{t(-11,44)} {t(-5,24)} {t(4,6)} Z" fill="{dark}"/>
<path d="M{t(8,4)} C{t(20,22)} {t(28,40)} {t(34,56)} L{t(21,50)} L{t(14,62)} C{t(11,44)} {t(5,24)} {t(-4,6)} Z" fill="{dark}"/>
<path d="M{t(-6,-2)} C{t(-30,-38)} {t(-66,-36)} {t(-62,-6)} C{t(-60,14)} {t(-34,22)} {t(-6,6)} Z" fill="{main}"/>
<path d="M{t(6,-2)} C{t(30,-38)} {t(66,-36)} {t(62,-6)} C{t(60,14)} {t(34,22)} {t(6,6)} Z" fill="{main}"/>
<path d="M{t(-10,0)} C{t(-26,-18)} {t(-46,-20)} {t(-48,-8)}" fill="none" stroke="{dark}" stroke-width="{2.2*s:.1f}" stroke-linecap="round"/>
<path d="M{t(10,0)} C{t(26,-18)} {t(46,-20)} {t(48,-8)}" fill="none" stroke="{dark}" stroke-width="{2.2*s:.1f}" stroke-linecap="round"/>
<rect x="{cx-11*s:.1f}" y="{cy-12*s:.1f}" width="{22*s:.1f}" height="{24*s:.1f}" rx="{8*s:.1f}" fill="{dark}"/>
<rect x="{cx-8*s:.1f}" y="{cy-9*s:.1f}" width="{16*s:.1f}" height="{18*s:.1f}" rx="{6*s:.1f}" fill="{main}"/>
'''


def txt(x, y, s, fam, size, fill, extra=""):
    return f'<text x="{x}" y="{y}" text-anchor="middle" font-family="{fam}" font-size="{size}" fill="{fill}" {extra}>{s}</text>'


def front(p):
    o = [stripes(p['s1'], p['s2'])]
    o.append(f'<rect x="24" y="24" width="432" height="624" rx="18" fill="{p["cream"]}"/>')
    o.append(f'<rect x="236" y="24" width="8" height="92" fill="{p["accent"]}"/>')
    o.append(f'<rect x="60" y="112" width="360" height="390" rx="16" fill="{p["photo"]}"/>')
    o.append(txt(240, 312, "YOUR PHOTO HERE", "Montserrat", 12, p["dark"], 'opacity="0.55"'))
    o.append(bow(240, 112, 1.1, p['main'], p['dark']))
    o.append(txt(240, 568, "Merry &amp; Bright", "Shrikhand", 42, p["main"]))
    o.append(txt(240, 603, "with love, The Andersons", "Playfair Display", 18, p["dark"], 'font-style="italic"'))
    o.append(txt(240, 630, "2026", "Montserrat", 11, p["accent"], 'font-weight="600"'))
    for x, y, r, c in [(48, 70, 9, 'accent'), (430, 62, 7, 'main'), (46, 556, 7, 'main'), (436, 548, 9, 'accent'),
                       (90, 628, 5, 'accent'), (392, 628, 6, 'main'), (432, 300, 6, 'accent'), (42, 330, 5, 'accent')]:
        o.append(spark(x, y, r, p[c]))
    return o


def back(p):
    o = [f'<rect width="{W}" height="{H}" fill="{p["cream"]}"/>']
    o.append(f'<rect x="0" y="0" width="{W}" height="14" fill="{p["s1"]}"/>')
    o.append(f'<rect x="0" y="14" width="{W}" height="6" fill="{p["s2"]}"/>')
    o.append(f'<rect x="0" y="{H-14}" width="{W}" height="14" fill="{p["s1"]}"/>')
    o.append(f'<rect x="0" y="{H-20}" width="{W}" height="6" fill="{p["s2"]}"/>')
    o.append(f'<rect x="40" y="56" width="400" height="246" rx="14" fill="{p["photo"]}"/>')
    o.append(f'<rect x="40" y="316" width="193" height="170" rx="14" fill="{p["photo"]}"/>')
    o.append(f'<rect x="247" y="316" width="193" height="170" rx="14" fill="{p["photo"]}"/>')
    for (x, y) in [(240, 184), (136, 406), (343, 406)]:
        o.append(txt(x, y, "PHOTO", "Montserrat", 9, p["dark"], 'opacity="0.55"'))
    o.append(bow(240, 56, 0.7, p['main'], p['dark']))
    o.append(txt(240, 530, "Wishing you a season full of joy,", "Playfair Display", 17, p["dark"], 'font-style="italic"'))
    o.append(txt(240, 554, "laughter and cozy little moments.", "Playfair Display", 17, p["dark"], 'font-style="italic"'))
    o.append(txt(240, 600, "The Andersons", "Shrikhand", 26, p["main"]))
    o.append(txt(240, 626, "EMMA · JAMES · LILY · MAX", "Montserrat", 10, p["accent"], 'font-weight="600"'))
    for x, y, r, c in [(70, 520, 6, 'accent'), (410, 520, 7, 'main'), (90, 600, 5, 'main'), (390, 600, 5, 'accent')]:
        o.append(spark(x, y, r, p[c]))
    return o


cherry = dict(s1="#C8102E", s2="#F6C6D0", cream="#FFF6F1", main="#C8102E", accent="#E8507A", dark="#8E0E22", photo="#F3DCDD")
icy = dict(s1="#6D1A36", s2="#CFE3EE", cream="#F7FAFC", main="#6D1A36", accent="#7FA7BF", dark="#4A1024", photo="#DCE8EF")


def page(o):
    return (f'<div class="pg" data-document-role="page"><svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" '
            f'viewBox="0 0 {W} {H}">' + "\n".join(o) + '</svg></div>')


for name, p in [("cherry", cherry), ("icy", icy)]:
    html = f'''<!DOCTYPE html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Shrikhand&family=Playfair+Display:ital@1&family=Montserrat:wght@600&display=block" rel="stylesheet">
<style>@page{{size:5in 7in;margin:0}}html,body{{margin:0;padding:0}}.pg{{width:5in;height:7in;overflow:hidden;page-break-after:always}}svg{{display:block}}</style></head><body>
{page(front(p))}{page(back(p))}</body></html>'''
    open(f"{name}.html", "w").write(html)
