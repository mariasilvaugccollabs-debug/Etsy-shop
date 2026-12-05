"""Shared listing-image helpers for packs. Import, set CFG, call functions."""
import os, glob
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__))

class Pack:
    def __init__(self, final, packname, fonts, css):
        self.F = os.path.join(HERE, final, packname)
        self.TH = os.path.join(HERE, final, "thumbs"); os.makedirs(self.TH, exist_ok=True)
        self.L = os.path.join(HERE, final, "listing_html"); os.makedirs(self.L, exist_ok=True)
        self.fonts, self.css = fonts, css

    def th(self, rel, px=700):
        out = os.path.join(self.TH, rel.replace("/", "__"))
        if not os.path.exists(out):
            im = Image.open(os.path.join(self.F, rel)); im.thumbnail((px, px)); im.save(out)
        return "file://" + out

    def get(self, folder, n, prefix=""):
        return glob.glob(f"{self.F}/{folder}_*/{prefix}{n:02d}_*")[0].split(self.F + "/")[1]

    def I(self, n): return self.get("01", n)
    def Wd(self, n): return self.get("02", n)
    def Fr(self, n): return self.get("03", n)
    def Pa(self, n): return self.get("04", n, "Paper_")

    def count(self, folder): return len(glob.glob(f"{self.F}/{folder}_*/*"))

    def page(self, name, w, h, body, bg=""):
        open(os.path.join(self.L, name + ".html"), "w").write(
            f"<!DOCTYPE html><html><head><meta charset='utf-8'>{self.fonts}<style>{self.css}</style></head><body>"
            f"<div class='pg' style='width:{w}px;height:{h}px;{bg}'>{body}</div></body></html>")

    def im(self, rel, x, y, w, deg=0, extra="", cls="sh"):
        return f"<img class='abs {cls}' src='{self.th(rel)}' style='left:{x}px;top:{y}px;width:{w}px;transform:rotate({deg}deg);{extra}'>"

    def grid(self, items, cols, cell_h, left, right, top, px=420, fit="92%"):
        cells = "".join(f"<div class='cell'><img class='sh' src='{self.th(r, px)}' style='max-width:{fit};max-height:{fit}'></div>" for r in items)
        return (f"<div class='abs grid' style='left:{left}px;right:{right}px;top:{top}px;grid-template-columns:repeat({cols},1fr);"
                f"grid-auto-rows:{cell_h}px'>{cells}</div>")

    def papers(self, ns, cols, left, right, top, gap=26, px=400):
        cells = "".join(f"<div style='width:100%;aspect-ratio:1;background:url({self.th(self.Pa(n), px)}) center/cover;border-radius:8px;"
                        f"box-shadow:0 6px 14px rgba(0,0,0,.18)'></div>" for n in ns)
        return f"<div class='abs' style='left:{left}px;right:{right}px;top:{top}px;display:grid;grid-template-columns:repeat({cols},1fr);gap:{gap}px'>{cells}</div>"
