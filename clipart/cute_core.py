"""Cute critters, coloured-pencil / crayon storybook style."""
import math

import vd_core as C
from vd_core import heart_pts, circ, rot, rrect, J, R, smooth, poly

reset, pat, clip, seed = C.reset, C.pat, C.clip, C.seed

P = dict(red="#E5484D", pink="#F59AAE", blush="#F9D3DB", rose="#D93F63", cream="#FBF3E6", white="#FFFDF9",
         bear="#B98159", tan="#E8C9A2", bunny="#F4EEE8", ginger="#EDA063", grey="#BDB5BA", frog="#9DC487", duck="#F7D56E",
         fox="#EC8A4E", pig="#F5B9BA", brown="#8E6450", choc="#6E4A3B", navy="#4A5674", black="#3E3436", sage="#A8C69A",
         leaf="#79A86E", butter="#F8E1A0", lilac="#CDB8E6", sky="#B6D6EE", orange="#F3A25E", beak="#F2A04A")
INK = "#4A3530"
W = 1.9

DEFS = '''<defs>
<filter id="crayon" filterUnits="userSpaceOnUse" x="-400" y="-400" width="1400" height="1400" color-interpolation-filters="sRGB">
 <feTurbulence type="fractalNoise" baseFrequency="0.035" numOctaves="2" seed="3" result="w"/>
 <feDisplacementMap in="SourceGraphic" in2="w" scale="2.6" xChannelSelector="R" yChannelSelector="G" result="s"/>
 <feTurbulence type="fractalNoise" baseFrequency="0.9 0.18" numOctaves="2" seed="7" result="g"/>
 <feColorMatrix in="g" type="matrix" values="0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 -2.4 2.05" result="ga"/>
 <feComposite in="s" in2="ga" operator="in"/>
</filter>
<filter id="pencil" filterUnits="userSpaceOnUse" x="-400" y="-400" width="1400" height="1400">
 <feTurbulence type="fractalNoise" baseFrequency="0.05" numOctaves="2" seed="4" result="w"/>
 <feDisplacementMap in="SourceGraphic" in2="w" scale="1.8" xChannelSelector="R" yChannelSelector="G" result="s"/>
 <feTurbulence type="fractalNoise" baseFrequency="1.1" numOctaves="1" seed="2" result="g"/>
 <feColorMatrix in="g" type="matrix" values="0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 -1.6 1.75" result="ga"/>
 <feComposite in="s" in2="ga" operator="in"/>
</filter>
</defs>'''

FONTS = ('<link href="https://fonts.googleapis.com/css2?family=Fredoka:wght@500;600;700&family=Gochi+Hand&family=Sniglet:wght@800'
         '&family=Patrick+Hand&display=block" rel="stylesheet">')


def page(body, w, h, fonts=""):
    return (f'<!DOCTYPE html><html><head><meta charset="utf-8">{fonts}<style>html,body{{margin:0;background:transparent}}'
            f'svg{{display:block;overflow:visible}}</style></head><body><svg xmlns="http://www.w3.org/2000/svg" '
            f'xmlns:xlink="http://www.w3.org/1999/xlink" width="{w}" height="{h}" viewBox="0 0 {w} {h}">'
            f'{DEFS}<defs>{"".join(C._DEFS)}</defs>{body}</svg></body></html>')


def mix(c, d="#3B2A26", t=0.5):
    a = [int(c[i:i + 2], 16) for i in (1, 3, 5)]
    b = [int(d[i:i + 2], 16) for i in (1, 3, 5)]
    return "#" + "".join(f"{round(x + (y - x) * t):02X}" for x, y in zip(a, b))


_H = {}


def hatch(c):
    """diagonal coloured-pencil hatching in a darker shade of c."""
    if c not in _H or _H[c] not in "".join(C._DEFS):
        i = C._id("hz")
        dc = mix(c, "#3B2A26", 0.35)
        C._DEFS.append(f'<pattern id="{i}" patternUnits="userSpaceOnUse" width="5" height="5" patternTransform="rotate(38)">'
                       f'<line x1="0" y1="0" x2="0" y2="5" stroke="{dc}" stroke-width="1.1" opacity=".35"/></pattern>')
        _H[c] = i
    return f"url(#{_H[c]})"


# ----------------------------------------------------------------- primitives
def D(pts, curvy=True, closed=True):
    if curvy:
        return smooth(pts, closed=closed)
    return poly(pts) if closed else "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts)


def fill(d, c, op=1, shade=True):
    o = f'<path d="{d}" fill="{c}" opacity="{op}" filter="url(#crayon)"/>'
    if shade:
        o += f'<path d="{d}" fill="{hatch(c)}" filter="url(#crayon)"/>'
    return o


def pen(d, c=INK, w=W, op=0.9):
    return (f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" '
            f'opacity="{op}" filter="url(#pencil)"/>')


def shape(pts, c, w=W, curvy=True, ink=None, shade=True):
    d = D(pts, curvy)
    return fill(d, c, shade=shade) + pen(d, ink or mix(c, INK, 0.6), w)


def dshape(d, c, w=W, ink=None, shade=True):
    return fill(d, c, shade=shade) + pen(d, ink or mix(c, INK, 0.6), w)


def oval(cx, cy, rx, ry, c, w=W, ink=None, deg=0, shade=True):
    p = circ(cx, cy, rx, ry, 30)
    if deg:
        p = rot(p, cx, cy, deg)
    return shape(p, c, w, ink=ink, shade=shade)


def line(pts, c=INK, w=W, curvy=True, op=0.9):
    return pen(D(pts, curvy, False), c, w, op)


def heart(cx, cy, s, c=None, w=W, deg=0):
    c = c or P["red"]
    p = heart_pts(cx, cy, s, 40)
    return shape(rot(p, cx, cy, deg) if deg else p, c, w)


def spark(x, y, r, c=None):
    c = c or P["butter"]
    q = r * 0.22
    d = (f"M{x},{y-r} C{x+q},{y-q} {x+q},{y-q} {x+r},{y} C{x+q},{y+q} {x+q},{y+q} {x},{y+r} "
         f"C{x-q},{y+q} {x-q},{y+q} {x-r},{y} C{x-q},{y-q} {x-q},{y-q} {x},{y-r} Z")
    return dshape(d, c, 1.4, shade=False)


def dot(x, y, r, c):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{c}"/>'


def cheek(x, y, r=6):
    return f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{r:.1f}" ry="{r*0.62:.1f}" fill="{P["pink"]}" opacity=".7" filter="url(#crayon)"/>'


def text(x, y, s, size, c, font="Fredoka", weight=600, deg=0, ls=0, outline=None):
    st = f'stroke="{outline}" stroke-width="{size*0.12:.1f}" paint-order="stroke" stroke-linejoin="round"' if outline else ""
    return (f'<text x="{x}" y="{y}" font-family="{font}" font-weight="{weight}" font-size="{size}" fill="{c}" {st} '
            f'text-anchor="middle" letter-spacing="{ls}" transform="rotate({deg} {x} {y})" filter="url(#crayon)">{s}</text>')
