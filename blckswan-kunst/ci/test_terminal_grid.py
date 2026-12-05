#!/usr/bin/env python3
import json
from pathlib import Path
from PIL import Image
from terminal_grid import cell, render_grid
root=Path(__file__).resolve().parents[1]
works={w["id"]:w for w in json.loads((root/"app/src/main/assets/gallery_v4.json").read_text())["works"]}
assert set(cell("█").getdata())=={4}
assert set(cell("░").getdata())=={1}
assert set(cell("▒").getdata())=={2}
assert set(cell("▓").getdata())=={3}
assert list(cell("▀").getdata())==[4]*64+[0]*64
assert list(cell("▄").getdata())==[0]*64+[4]*64
for id in ("git-log-graffiti","hest","todo-fuck-commit","ormen-tunge"):
    path=root.parent/"docs/previews"/(id+".png")
    with Image.open(path) as im:
        im.load()
        assert im.size==render_grid(works[id]["art"]).size, (id,im.size)
        assert im.mode=="P"
        assert len(im.getcolors())<=5
        # Check actual block pixels against original source positions, not just dimensions.
        lines=[s.expandtabs(4).rstrip() for s in works[id]["art"].replace("\r\n","\n").rstrip("\n").split("\n")]
        for y,line in enumerate(lines):
            for x,ch in enumerate(line):
                if ch in "█▀▄▌▐░▒▓":
                    crop=im.crop((16+x*8,16+y*16,24+x*8,32+y*16))
                    assert list(crop.getdata())==list(cell(ch).getdata()), (id,x,y,ch)
    print("Validated PNG:",id)
for w in works.values():
    if w["artType"]=="text":
        assert render_grid(w["art"]).width>32
print("All original text works render on a fixed character grid.")
