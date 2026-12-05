"""Generic pack builder: python3 build_pack.py <pack> [illus words frames patterns]
modules: <pack>_core (page, reset, seed, FONTS), <pack>_illus.ILLUS, <pack>_words.WORDS, <pack>_frames.FRAMES, <pack>_patterns.PATTERNS
output: work_<pack>/items/*.html + items.json  (render: WORK=work_<pack> node render2.js)"""
import importlib, json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))

def build(pack, groups):
    C = importlib.import_module(f"{pack}_core")
    out = os.path.join(HERE, f"work_{pack}"); d = os.path.join(out, "items"); os.makedirs(d, exist_ok=True)
    spec = dict(illus=("ILLUS", "illus"), words=("WORDS", "word"), frames=("FRAMES", "frame"), patterns=("PATTERNS", "paper"))
    meta = []
    for g in groups:
        M = importlib.import_module(f"{pack}_{g}")
        lst, kind = spec[g]
        for i, (n, fn) in enumerate(getattr(M, lst), 1):
            C.reset(); C.seed(i * 7 + len(kind))
            r = fn()
            body, w, h = (r, 200, 200) if isinstance(r, str) else r
            if kind == "paper": w = h = 300
            iid = f"{kind}_{i:02d}_{n}"
            open(os.path.join(d, iid + ".html"), "w").write(C.page(body, w, h, C.FONTS))
            scale = 12 if kind == "paper" else (15 if kind == "illus" else round(3600 / max(w, h), 2))
            meta.append(dict(id=iid, kind=kind, w=w, h=h, scale=scale))
    p = os.path.join(out, "items.json")
    old = [m for m in json.load(open(p)) if m["kind"] not in {x["kind"] for x in meta}] if os.path.exists(p) else []
    json.dump(old + meta, open(p, "w"))
    print(len(meta), "built;", len(old + meta), "total")

if __name__ == "__main__":
    build(sys.argv[1], sys.argv[2:] or ["illus"])
