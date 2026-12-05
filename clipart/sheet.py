import sys, glob, os
from PIL import Image
pre, out, cols = sys.argv[1], sys.argv[2], int(sys.argv[3]) if len(sys.argv) > 3 else 10
fs = sorted(glob.glob(f"{os.environ.get('WORK','work2')}/raw/{pre}*.png")); c = 220
rows = (len(fs) + cols - 1) // cols
S = Image.new("RGB", (cols * c, rows * c), "white")
for i, f in enumerate(fs):
    im = Image.open(f).convert("RGBA"); bb = im.getbbox(); im = im.crop(bb) if bb else im; im.thumbnail((c - 14, c - 14))
    S.paste(im, ((i % cols) * c + (c - im.width) // 2, (i // cols) * c + (c - im.height) // 2), im)
S.save(out, quality=88); print(len(fs))
