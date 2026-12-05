import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "brand"))
import doodles as D  # noqa
# ------------------------------------------------------------------ painterly rendering (gouache / watercolour)
PAINT_DEFS = '''<defs>
<filter id="wc" x="-15%" y="-15%" width="130%" height="130%" color-interpolation-filters="sRGB">
  <feTurbulence type="fractalNoise" baseFrequency="0.04" numOctaves="3" seed="4" result="n"/>
  <feDisplacementMap in="SourceGraphic" in2="n" scale="4.5" xChannelSelector="R" yChannelSelector="G" result="shape"/>
  <feTurbulence type="fractalNoise" baseFrequency="0.012 0.06" numOctaves="3" seed="9" result="strk"/>
  <feColorMatrix in="strk" type="matrix" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 2.2 -0.7" result="strkA"/>
  <feComponentTransfer in="shape" result="light"><feFuncR type="linear" slope="0.78" intercept="0.22"/><feFuncG type="linear" slope="0.78" intercept="0.22"/><feFuncB type="linear" slope="0.78" intercept="0.22"/></feComponentTransfer>
  <feComposite in="shape" in2="strkA" operator="in" result="strokes"/>
  <feMerge result="body"><feMergeNode in="light"/><feMergeNode in="strokes"/></feMerge>
  <feMorphology in="shape" operator="erode" radius="1.3" result="inner"/>
  <feGaussianBlur in="inner" stdDeviation="1.4" result="innerb"/>
  <feComposite in="shape" in2="innerb" operator="out" result="edge"/>
  <feComponentTransfer in="edge" result="edgeDark"><feFuncR type="linear" slope="0.8"/><feFuncG type="linear" slope="0.8"/><feFuncB type="linear" slope="0.8"/><feFuncA type="linear" slope="0.6"/></feComponentTransfer>
  <feMerge result="painted"><feMergeNode in="body"/><feMergeNode in="edgeDark"/></feMerge>
  <feTurbulence type="fractalNoise" baseFrequency="0.35" numOctaves="2" seed="2" result="grain"/>
  <feColorMatrix in="grain" type="matrix" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 -0.45 1.18" result="grainA"/>
  <feComposite in="painted" in2="grainA" operator="in"/>
</filter>
<filter id="brush" x="-10%" y="-10%" width="120%" height="120%">
  <feTurbulence type="fractalNoise" baseFrequency="0.08" numOctaves="2" seed="6" result="n"/>
  <feDisplacementMap in="SourceGraphic" in2="n" scale="2" result="d"/>
  <feTurbulence type="fractalNoise" baseFrequency="0.5" numOctaves="1" seed="3" result="g"/>
  <feColorMatrix in="g" type="matrix" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 -0.8 1.4" result="gA"/>
  <feComposite in="d" in2="gA" operator="in"/>
</filter>
</defs>'''


def _wash(d, c, op=0.55):
    return f'<path d="{d}" fill="{c}" opacity="{min(1, op + 0.35):.2f}" filter="url(#wc)"/>'


import re as _re
_STRAIGHT = _re.compile(r"^M([-\d.]+),([-\d.]+) L([-\d.]+),([-\d.]+)$")


def _line(d, c, w=1.6, op=1):
    m = _STRAIGHT.match(d.strip())
    if m:  # degenerate bbox (perfectly vertical/horizontal) kills filter output: bend it a hair
        x1, y1, x2, y2 = map(float, m.groups())
        d = f"M{x1},{y1} Q{(x1+x2)/2+1.2},{(y1+y2)/2+1.2} {x2},{y2}"
    if c.upper() == "#FFFFFF":
        return (f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" '
                f'stroke-linejoin="round" opacity="{op*0.85:.2f}" filter="url(#brush)"/>')
    return (f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w*0.62:.2f}" stroke-linecap="round" '
            f'stroke-linejoin="round" opacity="{op*0.55:.2f}" filter="url(#brush)"/>')


D.wash, D.line, D.DEFS = _wash, _line, PAINT_DEFS
wash, line = _wash, _line
