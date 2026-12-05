"""Hand-drawn style SVG doodles: wobbly lines, curls, sparkles, bows, ornaments, holly, presents."""
import math
import random

R = random.Random(7)


def smooth(pts, closed=False):
    """Catmull-Rom through points -> cubic bezier path."""
    n = len(pts)
    get = (lambda i: pts[i % n]) if closed else (lambda i: pts[min(max(i, 0), n - 1)])
    segs = n if closed else n - 1
    d = f"M{pts[0][0]:.1f},{pts[0][1]:.1f} "
    for i in range(segs):
        p0, p1, p2, p3 = get(i - 1), get(i), get(i + 1), get(i + 2)
        c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6)
        c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
        d += f"C{c1[0]:.1f},{c1[1]:.1f} {c2[0]:.1f},{c2[1]:.1f} {p2[0]:.1f},{p2[1]:.1f} "
    return d + ("Z" if closed else "")


def jitter(pts, a):
    return [(x + R.uniform(-a, a), y + R.uniform(-a, a)) for x, y in pts]


def line(d, c, w=1.6, op=1):
    return (f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" '
            f'stroke-linejoin="round" opacity="{op}"/>')


def wash(d, c, op=0.55):
    """watercolour-ish fill: soft, slightly see-through, with a darker rim."""
    return (f'<path d="{d}" fill="{c}" opacity="{op}" filter="url(#wc)"/>')


DEFS = '''<defs>
<filter id="wc" x="-20%" y="-20%" width="140%" height="140%">
  <feTurbulence type="fractalNoise" baseFrequency="0.035" numOctaves="3" seed="4" result="n"/>
  <feDisplacementMap in="SourceGraphic" in2="n" scale="6" result="d"/>
  <feGaussianBlur in="d" stdDeviation="0.6"/>
</filter>
<filter id="paper" x="0" y="0" width="100%" height="100%">
  <feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="2" seed="2"/>
  <feColorMatrix values="0 0 0 0 0.45  0 0 0 0 0.35  0 0 0 0 0.3  0 0 0 0.06 0"/>
  <feComposite in2="SourceGraphic" operator="in"/>
</filter>
</defs>'''


def paper(w, h):
    return f'<rect width="{w}" height="{h}" fill="#fff" filter="url(#paper)"/>'


# ---------------------------------------------------------------- small marks
def sparkle(x, y, r, c, w=1.4):
    q = r * 0.18
    d = (f"M{x},{y-r} C{x+q},{y-q} {x+q},{y-q} {x+r},{y} C{x+q},{y+q} {x+q},{y+q} {x},{y+r} "
         f"C{x-q},{y+q} {x-q},{y+q} {x-r},{y} C{x-q},{y-q} {x-q},{y-q} {x},{y-r} Z")
    return line(d, c, w)


def asterisk(x, y, r, c, w=1.3):
    o = []
    for k in range(4):
        a = k * math.pi / 4 + R.uniform(-0.1, 0.1)
        o.append(line(f"M{x-r*math.cos(a):.1f},{y-r*math.sin(a):.1f} L{x+r*math.cos(a):.1f},{y+r*math.sin(a):.1f}", c, w))
    return "".join(o)


def dot(x, y, r, c):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="{c}" stroke-width="1.2"/>'


def curl(x, y, s, c, w=1.5, flip=1):
    """little spiral curl like ribbon ends."""
    pts = []
    for i in range(26):
        t = i / 25 * 2.6 * math.pi
        r = s * (1 - i / 32)
        pts.append((x + flip * r * math.cos(t), y + r * math.sin(t) * 0.8 + i * s * 0.05))
    return line(smooth(pts), c, w)


def squiggle(x1, y1, x2, y2, c, amp=8, waves=3, w=1.5):
    pts = []
    n = waves * 6
    dx, dy = x2 - x1, y2 - y1
    L = math.hypot(dx, dy)
    nx, ny = -dy / L, dx / L
    for i in range(n + 1):
        t = i / n
        o = amp * math.sin(t * waves * 2 * math.pi)
        pts.append((x1 + dx * t + nx * o, y1 + dy * t + ny * o))
    return line(smooth(jitter(pts, 0.8)), c, w)


def scribble_frame(x, y, w, h, c, wobble=7, loops=True, sw=1.6):
    """wobbly cloud-ish frame with curly loops at corners, drawn twice for a sketchy feel."""
    out = []
    for pas in range(2):
        pts = []
        n = 40
        for i in range(n):
            t = i / n * 2 * math.pi
            # superellipse-ish around the box
            cx, cy = x + w / 2, y + h / 2
            ex, ey = math.cos(t), math.sin(t)
            px = cx + (w / 2) * math.copysign(abs(ex) ** 0.45, ex)
            py = cy + (h / 2) * math.copysign(abs(ey) ** 0.45, ey)
            bump = wobble * math.sin(i * 1.7 + pas) * (1 if i % 2 else 0.5)
            pts.append((px + bump * ex, py + bump * ey))
        out.append(line(smooth(jitter(pts, 1.5), closed=True), c, sw if pas == 0 else sw * 0.6, 1 if pas == 0 else 0.7))
    if loops:
        for (lx, ly, f) in [(x - 4, y + h * 0.18, -1), (x + w + 4, y + h * 0.72, 1)]:
            out.append(curl(lx, ly, 12, c, sw, f))
    return "".join(out)


# ---------------------------------------------------------------- objects
def bow(cx, cy, s, ink, fill=None, w=1.7):
    """hand-drawn bow: two loops, knot, two wavy tails."""
    o = []
    L = [(0, 0), (-10, -12), (-30, -20), (-42, -10), (-38, 6), (-18, 6), (0, 0)]
    Rr = [(-x, y) for x, y in L]
    T1 = [(-2, 4), (-8, 18), (-6, 30), (-14, 46), (-10, 58)]
    T2 = [(2, 4), (10, 20), (6, 34), (14, 48), (12, 60)]
    tf = lambda pts: [(cx + x * s, cy + y * s) for x, y in pts]
    if fill:
        for P in (L, Rr):
            o.append(wash(smooth(tf(P), closed=True), fill, 0.5))
    for P in (L, Rr):
        o.append(line(smooth(jitter(tf(P), 0.6 * s)), ink, w))
    for P in (T1, T2):
        o.append(line(smooth(jitter(tf(P), 0.5 * s)), ink, w))
    # inner fold lines
    o.append(line(smooth(tf([(-6, -2), (-22, -10), (-32, -8)])), ink, w * 0.6))
    o.append(line(smooth(tf([(6, -2), (22, -10), (32, -8)])), ink, w * 0.6))
    o.append(f'<ellipse cx="{cx}" cy="{cy+1*s}" rx="{5*s}" ry="{4.5*s}" fill="{fill or "none"}" stroke="{ink}" stroke-width="{w}"/>')
    return "".join(o)


def ornament(cx, cy, r, ink, fill, string_top=None, w=1.5):
    o = []
    if string_top is not None:
        o.append(line(smooth(jitter([(cx, string_top), (cx + 2, (string_top + cy - r) / 2), (cx, cy - r - 8)], 1)), ink, 1.1))
    pts = [(cx + r * math.cos(t), cy + r * math.sin(t)) for t in [i / 16 * 2 * math.pi for i in range(16)]]
    o.append(wash(smooth(pts, closed=True), fill, 0.55))
    o.append(line(smooth(jitter(pts, r * 0.03), closed=True), ink, w))
    # highlight + band
    o.append(line(f"M{cx-r*0.55:.1f},{cy-r*0.25:.1f} A{r*0.7:.1f},{r*0.7:.1f} 0 0 1 {cx-r*0.15:.1f},{cy-r*0.62:.1f}", "#FFFFFF", 2.2, 0.8))
    o.append(squiggle(cx - r * 0.92, cy + r * 0.1, cx + r * 0.92, cy + r * 0.1, ink, amp=r * 0.08, waves=3, w=1))
    o.append(f'<rect x="{cx-r*0.22:.1f}" y="{cy-r-7:.1f}" width="{r*0.44:.1f}" height="8" rx="1.5" fill="none" stroke="{ink}" stroke-width="{w}"/>')
    return "".join(o)


def holly(cx, cy, s, ink, leaf, berry, w=1.4):
    o = []
    leafpts = [(0, 0), (8, -6), (14, -2), (20, -9), (26, -4), (34, -8), (36, 0), (30, 6), (22, 4), (16, 10), (8, 6)]
    for ang in (-25, 200, 95):
        a = math.radians(ang)
        pts = [(cx + s * (x * math.cos(a) - y * math.sin(a)), cy + s * (x * math.sin(a) + y * math.cos(a))) for x, y in leafpts]
        o.append(wash(smooth(pts, closed=True), leaf, 0.55))
        o.append(line(smooth(jitter(pts, 0.4), closed=True), ink, w))
        o.append(line(f"M{cx:.1f},{cy:.1f} L{cx+s*30*math.cos(a):.1f},{cy+s*30*math.sin(a):.1f}", ink, 0.8))
    for dx, dy in [(-4, -3), (4, -4), (0, 4)]:
        o.append(f'<circle cx="{cx+dx*s:.1f}" cy="{cy+dy*s:.1f}" r="{4.2*s:.1f}" fill="{berry}" stroke="{ink}" stroke-width="1"/>')
    return "".join(o)


def present(x, y, w, h, ink, box, ribbon, wl=1.5):
    o = []
    pts = jitter([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], 1.2)
    d = "M" + " L".join(f"{a:.1f},{b:.1f}" for a, b in pts) + " Z"
    o.append(wash(d, box, 0.6))
    o.append(line(d, ink, wl))
    o.append(f'<rect x="{x+w/2-w*0.07:.1f}" y="{y}" width="{w*0.14:.1f}" height="{h}" fill="{ribbon}" opacity="0.85"/>')
    o.append(f'<rect x="{x}" y="{y+h*0.42:.1f}" width="{w}" height="{h*0.13:.1f}" fill="{ribbon}" opacity="0.85"/>')
    o.append(bow(x + w / 2, y - 2, w / 110, ink, ribbon, 1.2))
    return "".join(o)


def candy_cane(x, y, s, ink, red="#C8102E", w=7):
    d = smooth([(x, y + 70 * s), (x, y + 20 * s), (x + 2 * s, y + 6 * s), (x + 12 * s, y), (x + 22 * s, y + 6 * s), (x + 24 * s, y + 16 * s)])
    return (f'<path d="{d}" fill="none" stroke="{ink}" stroke-width="{w*s+2.4}" stroke-linecap="round"/>'
            f'<path d="{d}" fill="none" stroke="#FFFFFF" stroke-width="{w*s}" stroke-linecap="round"/>'
            f'<path d="{d}" fill="none" stroke="{red}" stroke-width="{w*s}" stroke-dasharray="{4*s} {5*s}" opacity="0.9"/>')


def mug(x, y, s, ink, body, w=1.5):
    o = []
    body_pts = [(x, y), (x + 50 * s, y), (x + 46 * s, y + 56 * s), (x + 4 * s, y + 56 * s)]
    d = smooth(jitter(body_pts + [(x, y)], 0.8))
    o.append(wash("M" + " L".join(f"{a:.1f},{b:.1f}" for a, b in body_pts) + " Z", body, 0.6))
    o.append(line(d, ink, w))
    o.append(line(smooth([(x + 49 * s, y + 12 * s), (x + 64 * s, y + 14 * s), (x + 64 * s, y + 34 * s), (x + 47 * s, y + 38 * s)]), ink, w))
    for k in range(3):
        sx = x + (14 + k * 11) * s
        o.append(line(smooth(jitter([(sx, y - 6 * s), (sx - 4 * s, y - 16 * s), (sx + 3 * s, y - 26 * s), (sx - 2 * s, y - 36 * s)], 0.8)), ink, 1.1, 0.8))
    o.append(bow(x + 25 * s, y + 26 * s, s * 0.35, ink, "#E8A0AA", 1.1))
    return "".join(o)
