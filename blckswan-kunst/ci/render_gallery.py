#!/usr/bin/env python3
"""Build actual offline PNG art from the catalog and pinned original image blobs."""
import hashlib, io, json, re, urllib.request
from pathlib import Path
from PIL import Image
from terminal_grid import render_grid, write_svg

root = Path(__file__).resolve().parents[1]
assets = root / "app/src/main/assets"
out = assets / "rendered"
out.mkdir(exist_ok=True)
works = json.loads((assets / "gallery_v4.json").read_text(encoding="utf-8"))["works"]
sources = json.loads((assets / "image_sources.json").read_text(encoding="utf-8"))
preview_dir = root.parent / "docs/previews"
plates = assets / "plates"
plates.mkdir(exist_ok=True)
featured = {"git-log-graffiti", "hest", "todo-fuck-commit", "ormen-tunge"}
expected = set()
for work in works:
    key = work["id"]
    assert re.fullmatch(r"[a-z0-9-]+", key), key
    typ, art = work["artType"], work.get("art", "")
    assert typ in {"text", "image"}, f"Source-only entry forbidden: {key}"
    assert typ != "text" or art.strip(), f"Empty artwork: {key}"
    assert work.get("sourceUrl", "").startswith("https://"), f"Missing provenance: {key}"
    target = out / (key + ".png")
    expected.add(target.name)
    if typ == "image":
        src = sources[key]
        request = urllib.request.Request(src["url"], headers={"User-Agent": "BLCKSWAN-KUNST/6"})
        with urllib.request.urlopen(request, timeout=60) as response:
            raw = response.read(src["size"] + 1)
        assert len(raw) == src["size"], key
        assert hashlib.sha1(("blob %d\0" % len(raw)).encode() + raw).hexdigest() == src["gitBlob"], key
        with Image.open(io.BytesIO(raw)) as original:
            original.convert("RGBA" if "A" in original.getbands() else "RGB").save(target, "PNG")
    elif typ == "text":
        # Featured PNGs are the exact same local files exhibited in README.
        if key in featured:
            with Image.open(preview_dir / (key + ".png")) as preview:
                preview.load()
                im = preview.copy()
            assert im.size == render_grid(art).size, f"Preview geometry drift: {key}"
        else:
            im = render_grid(art)
        write_svg(im, plates / (key + ".svg"))
        im.resize((im.width * 2, im.height * 2), Image.Resampling.NEAREST).convert("RGB").save(target, "PNG")
    else:
        raise ValueError(typ)
    with Image.open(target) as rendered:
        rendered.verify()
for path in out.glob("*.png"):
    if path.name not in expected:
        path.unlink()
assert len(expected) == len(works) == len(list(out.glob("*.png")))
assert set(sources) == {w["id"] for w in works if w["artType"] == "image"}
print(f"Rendered {len(expected)} offline works; {len(sources)} pinned originals")
