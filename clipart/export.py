"""work2/raw -> final/Valentine_Watercolor_Clipart/<folders> (cropped, resized, 300 DPI, optimised)."""
import json, os, io
from multiprocessing import Pool
import imagequant
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__))
WORK = os.environ.get("WORK", "work2")
OUT = os.path.join(HERE, os.environ.get("FINAL", "final"), os.environ.get("PACKNAME", "Valentine_Watercolor_Clipart"))
_E = lambda k, d: int(os.environ.get(k, d))
FOLD = dict(illus=("01_Illustrations", _E("ILL", 2100)), word=("02_Word_Art", _E("WRD", 3000)), frame=("03_Frames_Tags_Borders", _E("FRM", 2200)),
            paper=("04_Digital_Papers_12x12", 3600))

def name(m):
    k, n, *rest = m["id"].split("_")
    return f"{n}_" + "_".join(w.capitalize() for w in rest)

def crop(im, pad=24):
    bb = im.getchannel("A").point(lambda a: 255 if a > 6 else 0).getbbox()
    im = im.crop(bb)
    c = Image.new("RGBA", (im.width + 2 * pad, im.height + 2 * pad), (0, 0, 0, 0)); c.paste(im, (pad, pad))
    return c

def one(m):
    folder, L = FOLD[m["kind"]]
    d = os.path.join(OUT, folder); os.makedirs(d, exist_ok=True)
    im = Image.open(os.path.join(HERE, WORK, "raw", m["id"] + ".png"))
    if m["kind"] == "paper":
        im = im.convert("RGB").resize((L, L), Image.LANCZOS)
        p = os.path.join(d, "Paper_" + name(m) + ".jpg")
        im.save(p, "JPEG", quality=78, dpi=(300, 300), optimize=True, progressive=True)
        return p
    im = crop(im.convert("RGBA"))
    k = L / max(im.size)
    im = im.resize((round(im.width * k), round(im.height * k)), Image.LANCZOS)
    q = imagequant.quantize_pil_image(im, dithering_level=0.5, max_colors=256, min_quality=50, max_quality=88)
    p = os.path.join(d, name(m) + ".png")
    q.save(p, "PNG", optimize=True, dpi=(300, 300))
    return p

if __name__ == "__main__":
    items = json.load(open(os.path.join(HERE, WORK, "items.json")))
    with Pool(os.cpu_count()) as pool:
        out = pool.map(one, items)
    print(len(out), "files")
