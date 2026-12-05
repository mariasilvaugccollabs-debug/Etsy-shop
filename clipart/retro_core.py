"""Retro groovy / riso-print style: flat fills with print grain and slight misregistration,
thick wobbly ink outlines, cartoon faces and rubber-hose limbs."""
import math

import vd_core as C
from vd_core import heart_pts, circ, rot, scale, rrect, J, R, smooth, poly

reset, pat, clip, seed = C.reset, C.pat, C.clip, C.seed

P = dict(red="#E8283C", cherry="#C8102E", hot="#FF4F8B", pink="#FF9DC0", bubble="#FFD3E2", cream="#FFF1DE",
         orange="#FF7F3F", butter="#FFD45E", lilac="#B9A0F0", mint="#9EDDBF", sky="#9CCBF2", brown="#8C4E36",
         white="#FFFFFF", ink="#2B1016", green="#5DBB7A", tan="#F3C79A")
INK = P["ink"]
W = 4.6

DEFS = '''<defs>
<filter id="grain" filterUnits="userSpaceOnUse" x="-400" y="-400" width="1400" height="1400" color-interpolation-filters="sRGB">
 <feTurbulence type="fractalNoise" baseFrequency="0.85" numOctaves="2" seed="5" result="n"/>
 <feColorMatrix in="n" type="matrix" values="0 0 0 0 0.17 0 0 0 0 0.06 0 0 0 0 0.08 0 0 0 9 -5.0" result="dots"/>
 <feComposite in="dots" in2="SourceAlpha" operator="in" result="d2"/>
 <feComponentTransfer in="d2" result="d3"><feFuncA type="linear" slope="0.2"/></feComponentTransfer>
 <feTurbulence type="fractalNoise" baseFrequency="0.02" numOctaves="2" seed="8" result="m"/>
 <feColorMatrix in="m" type="matrix" values="0 0 0 0 1 0 0 0 0 1 0 0 0 0 1 0 0 0 0.9 -0.35" result="mott"/>
 <feComposite in="mott" in2="SourceAlpha" operator="in" result="m2"/>
 <feComponentTransfer in="m2" result="m3"><feFuncA type="linear" slope="0.18"/></feComponentTransfer>
 <feMerge><feMergeNode in="SourceGraphic"/><feMergeNode in="m3"/><feMergeNode in="d3"/></feMerge>
</filter>
<filter id="rough" filterUnits="userSpaceOnUse" x="-400" y="-400" width="1400" height="1400">
 <feTurbulence type="fractalNoise" baseFrequency="0.06" numOctaves="2" seed="2" result="n"/>
 <feDisplacementMap in="SourceGraphic" in2="n" scale="1.6" xChannelSelector="R" yChannelSelector="G"/>
</filter>
</defs>'''

FONTS = ('<link href="https://fonts.googleapis.com/css2?family=Shrikhand&family=Lilita+One&family=Pacifico&family=Bungee'
         '&family=Righteous&family=Chango&family=Montserrat:wght@800&display=block" rel="stylesheet">')

OFF = 1.4  # misregistration of the colour layer


def page(body, w, h, fonts=""):
    return (f'<!DOCTYPE html><html><head><meta charset="utf-8">{fonts}<style>html,body{{margin:0;background:transparent}}'
            f'svg{{display:block;overflow:visible}}</style></head><body><svg xmlns="http://www.w3.org/2000/svg" '
            f'xmlns:xlink="http://www.w3.org/1999/xlink" width="{w}" height="{h}" viewBox="0 0 {w} {h}">'
            f'{DEFS}<defs>{"".join(C._DEFS)}</defs>{body}</svg></body></html>')


# ----------------------------------------------------------------- primitives
def D(pts, curvy=True, closed=True):
    if curvy:
        return smooth(pts, closed=closed)
    return poly(pts) if closed else "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts)


def F(d, c, off=OFF):
    return f'<path d="{d}" fill="{c}" transform="translate({off},{off})" filter="url(#grain)"/>'


def S(d, w=W, c=INK, fill="none"):
    return (f'<path d="{d}" fill="{fill}" stroke="{c}" stroke-width="{w}" stroke-linecap="round" '
            f'stroke-linejoin="round" filter="url(#rough)"/>')


def shape(pts, c, w=W, curvy=True, closed=True):
    d = D(pts, curvy, closed)
    return F(d, c) + S(d, w)


def dshape(d, c, w=W):
    return F(d, c) + S(d, w)


def line(pts, w=W, c=INK, curvy=True):
    return S(D(pts, curvy, False), w, c)


def hl(pts, w=3.2, op=0.9):
    return (f'<path d="{smooth(pts)}" fill="none" stroke="#FFFFFF" stroke-width="{w}" stroke-linecap="round" '
            f'opacity="{op}"/>')


def dot(x, y, r, c=P["white"], op=1):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{c}" opacity="{op}"/>'


def circle(cx, cy, r, c, w=W, ry=None):
    return shape(circ(cx, cy, r, ry if ry else r, 32), c, w)


def heart(cx, cy, s, c, w=W, deg=0):
    p = heart_pts(cx, cy, s, 40)
    return shape(rot(p, cx, cy, deg) if deg else p, c, w)


def heart_shine(cx, cy, s, deg=0):
    p = [(cx - 10 * s, cy - 3 * s), (cx - 11.5 * s, cy + 1 * s), (cx - 10 * s, cy + 5 * s)]
    return hl(rot(p, cx, cy, deg) if deg else p, max(2.2, s * 0.9))


def sparkle(x, y, r, c=P["butter"], w=2.6):
    q = r * 0.2
    d = (f"M{x},{y-r} C{x+q},{y-q} {x+q},{y-q} {x+r},{y} C{x+q},{y+q} {x+q},{y+q} {x},{y+r} "
         f"C{x-q},{y+q} {x-q},{y+q} {x-r},{y} C{x-q},{y-q} {x-q},{y-q} {x},{y-r} Z")
    return F(d, c, 0) + S(d, w)


def face(cx, cy, s=1.0, kind="smile", cheeks=True):
    """cartoon face centred at (cx, cy)."""
    o = ""
    ex, ey = 11 * s, -2 * s
    if kind in ("heart_eyes",):
        for sx in (-1, 1):
            o += heart(cx + sx * ex, cy + ey, 0.42 * s, P["red"], 2.2 * s)
    elif kind in ("happy", "wink") :
        o += S(f"M{cx-ex-4*s},{cy+ey+1*s} Q{cx-ex},{cy+ey-5*s} {cx-ex+4*s},{cy+ey+1*s}", 2.8 * s)
        if kind == "happy":
            o += S(f"M{cx+ex-4*s},{cy+ey+1*s} Q{cx+ex},{cy+ey-5*s} {cx+ex+4*s},{cy+ey+1*s}", 2.8 * s)
        else:
            o += f'<ellipse cx="{cx+ex}" cy="{cy+ey}" rx="{3.2*s}" ry="{4.4*s}" fill="{INK}"/>' + dot(cx + ex - 1 * s, cy + ey - 1.6 * s, 1.2 * s)
    else:
        for sx in (-1, 1):
            o += f'<ellipse cx="{cx+sx*ex:.1f}" cy="{cy+ey:.1f}" rx="{3.4*s:.1f}" ry="{4.8*s:.1f}" fill="{INK}"/>'
            o += dot(cx + sx * ex - 1.1 * s, cy + ey - 1.8 * s, 1.3 * s)
    if cheeks:
        for sx in (-1, 1):
            o += f'<ellipse cx="{cx+sx*(ex+5*s):.1f}" cy="{cy+5*s:.1f}" rx="{4*s:.1f}" ry="{2.6*s:.1f}" fill="{P["hot"]}" opacity=".55"/>'
    if kind == "open":
        d = f"M{cx-6*s},{cy+4*s} Q{cx},{cy+5*s} {cx+6*s},{cy+4*s} Q{cx+5*s},{cy+13*s} {cx},{cy+13*s} Q{cx-5*s},{cy+13*s} {cx-6*s},{cy+4*s} Z"
        o += f'<path d="{d}" fill="{INK}"/>' + f'<ellipse cx="{cx}" cy="{cy+10.5*s}" rx="{3.2*s}" ry="{2*s}" fill="{P["hot"]}"/>'
    elif kind == "kiss":
        o += S(f"M{cx-1*s},{cy+3*s} q{4*s},{2*s} 0,{4*s} q{4*s},{2*s} 0,{4*s}", 2.4 * s)
    elif kind == "flat":
        o += S(f"M{cx-4*s},{cy+6*s} L{cx+4*s},{cy+6*s}", 2.4 * s)
    else:
        o += S(f"M{cx-6*s},{cy+4*s} Q{cx},{cy+11*s} {cx+6*s},{cy+4*s}", 2.6 * s)
    return o


def limb(pts, w=4.2):
    return S(smooth(pts), w)


def glove(x, y, r=9, deg=0):
    p = rot([(x - r, y), (x - r * 0.7, y - r * 0.9), (x + r * 0.2, y - r * 1.05), (x + r * 0.95, y - r * 0.4),
             (x + r, y + r * 0.5), (x + r * 0.2, y + r), (x - r * 0.8, y + r * 0.7)], x, y, deg)
    return shape(p, P["white"], 2.8) + line(rot([(x - r * 0.2, y - r * 0.2), (x + r * 0.5, y - r * 0.1)], x, y, deg), 1.8)


def shoe(x, y, c=P["red"], flip=1):
    p = [(x - 7 * flip, y - 6), (x + 3 * flip, y - 7), (x + 13 * flip, y - 2), (x + 14 * flip, y + 4), (x - 8 * flip, y + 4)]
    return shape(p, c, 3) + line([(x - 8 * flip, y + 1), (x + 14 * flip, y + 1)], 2, P["white"], curvy=False)


def text(x, y, s, size, c, font="Shrikhand", w=None, deg=0, shadow=True, ls=0, extra=""):
    w = size * 0.11 if w is None else w
    base = (f'font-family="{font}" font-size="{size}" text-anchor="middle" letter-spacing="{ls}" '
            f'transform="rotate({deg} {x} {y})" stroke-linejoin="round" {extra}')
    o = ""
    if shadow:
        o += f'<text x="{x + size*0.05:.1f}" y="{y + size*0.06:.1f}" {base} fill="{INK}" stroke="{INK}" stroke-width="{w}">{s}</text>'
    o += f'<text x="{x}" y="{y}" {base} fill="{c}" stroke="{INK}" stroke-width="{w}" paint-order="stroke" filter="url(#grain)">{s}</text>'
    return o


def wave_path(pid, x0, x1, y, amp, waves=1.0):
    pts = [(x0 + (x1 - x0) * i / 40, y + amp * math.sin(i / 40 * waves * 2 * math.pi)) for i in range(41)]
    return f'<path id="{pid}" d="{smooth(pts)}" fill="none"/>'


def text_on(pid, s, size, c, font="Shrikhand", w=None, ls=0, shadow=True):
    w = size * 0.11 if w is None else w
    base = f'font-family="{font}" font-size="{size}" text-anchor="middle" letter-spacing="{ls}" stroke-linejoin="round"'
    o = ""
    if shadow:
        o += (f'<g transform="translate({size*0.05:.1f},{size*0.06:.1f})"><text {base} fill="{INK}" stroke="{INK}" stroke-width="{w}">'
              f'<textPath href="#{pid}" startOffset="50%">{s}</textPath></text></g>')
    o += (f'<text {base} fill="{c}" stroke="{INK}" stroke-width="{w}" paint-order="stroke" filter="url(#grain)">'
          f'<textPath href="#{pid}" startOffset="50%">{s}</textPath></text>')
    return o
