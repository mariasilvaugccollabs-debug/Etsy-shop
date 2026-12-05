"""Canva-import PDFs v2: background = 1 image, every doodle = its own small image, photo slots = separate shapes,
text = live text (Dancing Script / Cormorant Garamond / Montserrat).

  python3 canva2.py jobs     -> work/items/*.html (one per background/doodle) + work/items.json
  node canva2_render.js items
  python3 canva2.py compose  -> work/<card>__canva2.html
  node canva2_render.js pdf  -> out/<card>.pdf
"""
import json
import os
import sys

from PIL import Image

import build as B

HERE = os.path.dirname(os.path.abspath(__file__))
ITEMS = os.path.join(HERE, "work", "items")
BG_COUNT = {"merry_little_christmas": 2, "tis_the_season": 3, "merry_and_cozy": 1}
SLOT_COLORS = ["#E7DDD3", "#E3D8CD", "#EBE2D9", "#DFD3C7"]  # different fills keep Canva from merging slots
SCALE = 4


def pages():
    for name, fns in B.CARDS.items():
        for k, fn in enumerate(fns):
            yield name, k + 1, fn()


def jobs():
    os.makedirs(ITEMS, exist_ok=True)
    meta = []
    for name, k, (under, ph, over, text) in pages():
        n = BG_COUNT[name]
        groups = [("bg", "".join(under[:n]))] + [("u", x) for x in under[n:] if x] + [("o", x) for x in over if x]
        for i, (kind, svgbody) in enumerate(groups):
            iid = f"{name}_{k}_{kind}{i:02d}"
            html = (f'<!DOCTYPE html><html><head><style>html,body{{margin:0;background:transparent}}svg{{display:block}}</style>'
                    f'</head><body>{B.svg(svgbody)}</body></html>')
            open(os.path.join(ITEMS, iid + ".html"), "w").write(html)
            meta.append(dict(id=iid, card=name, page=k, kind=kind))
    json.dump(meta, open(os.path.join(HERE, "work", "items.json"), "w"))
    print(len(meta), "items")


def compose():
    meta = json.load(open(os.path.join(HERE, "work", "items.json")))
    for name, fns in B.CARDS.items():
        out = []
        for k, fn in enumerate(fns, 1):
            under, ph, over, text = fn()
            its = [m for m in meta if m["card"] == name and m["page"] == k]
            body = []

            def place(m):
                im = Image.open(os.path.join(ITEMS, m["id"] + ".png"))
                if m["kind"] == "bg":
                    return f'<image href="{B.uri(os.path.join(ITEMS, m["id"] + ".png"), "image/png")}" x="0" y="0" width="{B.W}" height="{B.H}"/>'
                bb = im.getbbox()
                if not bb:
                    return ""
                x0, y0, x1, y1 = [max(0, v - 6) if j < 2 else v + 6 for j, v in enumerate(bb)]
                x1, y1 = min(x1, im.width), min(y1, im.height)
                crop = im.crop((x0, y0, x1, y1))
                p = os.path.join(ITEMS, m["id"] + "_crop.png")
                crop.save(p)
                return (f'<image href="{B.uri(p, "image/png")}" x="{x0 / SCALE:.2f}" y="{y0 / SCALE:.2f}" '
                        f'width="{(x1 - x0) / SCALE:.2f}" height="{(y1 - y0) / SCALE:.2f}"/>')

            body += [place(m) for m in its if m["kind"] in ("bg", "u")]
            for i, (x, y, w, h, rx, _src) in enumerate(ph):
                body.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{SLOT_COLORS[i % 4]}"/>')
            body += [place(m) for m in its if m["kind"] == "o"]
            body += text
            out.append("".join(body))
        html = (f'<!DOCTYPE html><html><head><meta charset="utf-8">{B.FONTS}<style>@page{{size:5in 7in;margin:0}}'
                f'html,body{{margin:0;padding:0}}.pg{{width:5in;height:7in;overflow:hidden;page-break-after:always}}'
                f'svg{{display:block}}</style></head><body>'
                + "".join(f'<div class="pg"><svg xmlns="http://www.w3.org/2000/svg" width="{B.W}" height="{B.H}" '
                          f'viewBox="0 0 {B.W} {B.H}">{p}</svg></div>' for p in out) + "</body></html>")
        open(os.path.join(HERE, "work", name + "__canva2.html"), "w").write(html)
    print("composed")


if __name__ == "__main__":
    {"jobs": jobs, "compose": compose}[sys.argv[1]]()
