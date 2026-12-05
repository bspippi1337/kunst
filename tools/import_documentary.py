#!/usr/bin/env python3
"""Archive the authorized, finished HeyGen documentary; never depend on its expiring CDN URL."""
import hashlib,json,subprocess,urllib.request
from pathlib import Path
root=Path(__file__).resolve().parents[1]
pending=root/"documentary-import.json"
dest=root/"documentary"
dest.mkdir(exist_ok=True)
if not pending.exists():
    print("No pending film import.")
    raise SystemExit(0)
src=json.loads(pending.read_text())
def retrieve(url,target):
    req=urllib.request.Request(url,headers={"User-Agent":"KUNST documentary archiver"})
    with urllib.request.urlopen(req,timeout=120) as r,target.open("wb") as f:
        while chunk:=r.read(1024*1024):
            f.write(chunk)
film=dest/"art-in-the-traces.mp4"
retrieve(src["video"],film)
if film.stat().st_size>=95_000_000:
    tmp=dest/"compressed.mp4"
    subprocess.run(["ffmpeg","-v","error","-y","-i",str(film),"-c:v","libx264","-crf","24","-preset","medium","-c:a","aac","-b:a","128k","-movflags","+faststart",str(tmp)],check=True)
    tmp.replace(film)
assert 10000<film.stat().st_size<95_000_000
probe=json.loads(subprocess.check_output(["ffprobe","-v","error","-show_streams","-show_format","-of","json",str(film)]))
assert any(s["codec_type"]=="video" for s in probe["streams"])
assert any(s["codec_type"]=="audio" for s in probe["streams"])
duration=float(probe["format"]["duration"])
assert 115<duration<122,duration
srt=dest/"art-in-the-traces.en.srt"
retrieve(src["subtitles"],srt)
assert "-->" in srt.read_text(encoding="utf-8-sig")
vtt=dest/"art-in-the-traces.en.vtt"
subprocess.run(["ffmpeg","-v","error","-y","-i",str(srt),str(vtt)],check=True)
sha=hashlib.sha256(film.read_bytes()).hexdigest()
(dest/"SHA256SUMS").write_text(sha+"  art-in-the-traces.mp4\n")
meta={"title":"ART IN THE TRACES | The hidden art of Git","language":"en","duration":duration,"sha256":sha,"bytes":film.stat().st_size,"url":"https://bspippi1337.github.io/kunst/documentary/art-in-the-traces.mp4","path":"documentary/art-in-the-traces.mp4","captions":"documentary/art-in-the-traces.en.vtt","heygenId":src["id"]}
(root/"blckswan-kunst/app/src/main/assets/documentary.json").write_text(json.dumps(meta,indent=2)+"\n")
pending.unlink()
print("Archived",film.stat().st_size,"bytes;",duration,"seconds; SHA256",sha)
