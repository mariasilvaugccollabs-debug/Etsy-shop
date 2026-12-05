#!/usr/bin/env bash
# Build a whole clip art pack with one command:  ./make_pack.sh <pack> [step...]
# steps: build render export guide zip listing   (default: all, in that order)
# Needs: <pack>_core/illus/words/frames/patterns.py, packs/<pack>.env, listing_<pack>.py
set -euo pipefail
cd "$(dirname "$0")"
P=$1; shift
STEPS=${*:-build render export guide zip listing}
set -a; source "packs/$P.env"; set +a
export WORK=work_$P FINAL=final_$P
for s in $STEPS; do
  echo "== $s"
  case $s in
    build)   python3 build_pack.py "$P" illus words frames patterns
             python3 - <<PY   # drop renders of items that no longer exist
import json, os
w = "$WORK"; ids = {m["id"] for m in json.load(open(w + "/items.json"))}
for f in os.listdir(w + "/raw") if os.path.isdir(w + "/raw") else []:
    if f[:-4] not in ids: os.remove(w + "/raw/" + f)
PY
             ;;
    render)  node render2.js ;;
    export)  rm -rf "$FINAL/$PACKNAME"; python3 export.py ;;
    guide)   python3 guide.py && node guide_render.js ;;
    zip)     rm -rf "$FINAL/zips"; python3 package.py; ls -la "$FINAL/zips" ;;
    listing) python3 "listing_$P.py" && node render_listing.js ;;
    *) echo "unknown step $s"; exit 1 ;;
  esac
done
