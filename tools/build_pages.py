#!/usr/bin/env python3
"""Package the same original-art archive as Android for GitHub Pages."""
import json, shutil, subprocess, sys
from pathlib import Path
from PIL import Image
root=Path(__file__).resolve().parents[1]
android=root/"blckswan-kunst"
assets=android/"app/src/main/assets"
out=root/"_site"
subprocess.run([sys.executable,str(android/"ci/render_gallery.py")],check=True)
if out.exists(): shutil.rmtree(out)
shutil.copytree(root/"web",out)
target=out/"assets"
target.mkdir(exist_ok=True)
gallery=json.loads((assets/"gallery_v4.json").read_text(encoding="utf-8"))
works=gallery["works"]
assert works and len({w["id"] for w in works})==len(works)
assert all(w["artType"] in ("text","image") for w in works)
assert all(w["artType"]!="text" or w["art"].strip() for w in works)
for w in works:
    p=assets/"rendered"/(w["id"]+".png")
    with Image.open(p) as im:
        im.verify()
shutil.copytree(assets/"rendered",target/"rendered")
shutil.copytree(assets/"brand",target/"brand")
shutil.copytree(assets/"plates",target/"plates")
(target/"gallery.json").write_text(json.dumps(gallery,ensure_ascii=False),encoding="utf-8")
if (assets/"documentary.json").exists(): shutil.copy2(assets/"documentary.json",target/"documentary.json")
if (root/"documentary").exists(): shutil.copytree(root/"documentary",out/"documentary")
(out/".nojekyll").touch()
print(f"Verified {len(works)} original works; static Pages site at {out}")
