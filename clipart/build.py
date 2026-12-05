"""Build the Valentine pack items -> work2/items/*.html + work2/items.json"""
import json, os, sys
import vd_core as C
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "work2")

def build(groups):
    d = os.path.join(OUT, "items"); os.makedirs(d, exist_ok=True)
    meta = []
    for g in groups:
        if g == "illus":
            import vd_illus as M
            for i, (n, fn) in enumerate(M.ILLUS, 1):
                C.reset(); C.seed(i * 7)
                body = fn()
                iid = f"illus_{i:02d}_{n}"
                open(os.path.join(d, iid + ".html"), "w").write(C.page(body, 200, 200, C.FONTS))
                meta.append(dict(id=iid, kind="illus", w=200, h=200, scale=15))
        elif g == "words":
            import vd_words as M
            for i, (n, fn) in enumerate(M.WORDS, 1):
                C.reset(); C.seed(i * 11)
                body, w, h = fn()
                iid = f"word_{i:02d}_{n}"
                open(os.path.join(d, iid + ".html"), "w").write(C.page(body, w, h, C.FONTS))
                meta.append(dict(id=iid, kind="word", w=w, h=h, scale=round(3600 / w, 2)))
        elif g == "frames":
            import vd_frames as M
            for i, (n, fn) in enumerate(M.FRAMES, 1):
                C.reset(); C.seed(i * 13)
                body, w, h = fn()
                iid = f"frame_{i:02d}_{n}"
                open(os.path.join(d, iid + ".html"), "w").write(C.page(body, w, h, C.FONTS))
                meta.append(dict(id=iid, kind="frame", w=w, h=h, scale=round(3600 / max(w, h), 2)))
        elif g == "patterns":
            import vd_patterns as M
            for i, (n, fn) in enumerate(M.PATTERNS, 1):
                C.reset(); C.seed(i * 17)
                body = fn()
                iid = f"paper_{i:02d}_{n}"
                open(os.path.join(d, iid + ".html"), "w").write(C.page(body, 300, 300, C.FONTS))
                meta.append(dict(id=iid, kind="paper", w=300, h=300, scale=12))
    old = []
    p = os.path.join(OUT, "items.json")
    if os.path.exists(p):
        old = [m for m in json.load(open(p)) if m["kind"] not in {x["kind"] for x in meta}]
    json.dump(old + meta, open(p, "w"))
    print(len(meta), "items built;", len(old + meta), "total")

if __name__ == "__main__":
    build(sys.argv[1:] or ["illus"])
