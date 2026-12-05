"""ZIP a pack into <=19 MB parts. usage: FINAL=.. PACKNAME=.. SHORT=.. python3 package.py"""
import os, glob, zipfile
E = os.environ.get
FIN, PN, SH = E("FINAL"), E("PACKNAME"), E("SHORT")
B = f"{FIN}/{PN}"; Z = f"{FIN}/zips"; os.makedirs(Z, exist_ok=True)
pdf = f"{FIN}/READ_ME_Thank_You_and_Terms_of_Use.pdf"
LIM = 19.0e6
groups = [("Illustrations", sorted(glob.glob(B + "/01_*/*"))), ("Word_Art", sorted(glob.glob(B + "/02_*/*"))),
          ("Frames_Borders", sorted(glob.glob(B + "/03_*/*"))), ("Digital_Papers", sorted(glob.glob(B + "/04_*/*")))]
parts = []  # (label, files) greedy, merging small groups
cur_l, cur_f, cur_s = [], [], 0
for name, fs in groups:
    for f in fs:
        s = os.path.getsize(f)
        if cur_s + s > LIM:
            parts.append((cur_l, cur_f)); cur_l, cur_f, cur_s = [], [], 0
        if name not in cur_l: cur_l.append(name)
        cur_f.append(f); cur_s += s
parts.append((cur_l, cur_f))
for i, (labels, fs) in enumerate(parts, 1):
    p = f"{Z}/{SH}_Part{i}_{'_and_'.join(labels)}.zip"
    with zipfile.ZipFile(p, "w", zipfile.ZIP_STORED) as z:
        z.write(pdf, f"{PN}/" + os.path.basename(pdf))
        for f in fs: z.write(f, os.path.relpath(f, FIN))
    print(os.path.basename(p), len(fs), round(os.path.getsize(p) / 1e6, 2), "MB")
