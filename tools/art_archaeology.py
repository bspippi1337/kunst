#!/usr/bin/env python3
"""Public GitHub art archaeology. Discovery only; never publishes or executes repo contents."""
import argparse, collections, json, os, re, subprocess, sys, time, urllib.error, urllib.parse, urllib.request
from pathlib import Path

SEEDS = ("bspippi1337", "ungtb10d", "holdfastfasthold", "blcksec", "blckswan1337", "jegerpippi", "pippianders", "anderspippi")
KEYWORDS = re.compile(r"(?i)\b(art|ascii|ansi|graffiti|kunst|poem|poetry|dikt|sangtekst|lyrics|satire|vits|joke|manifest|tegneserie|comic|logo|ordlek|haiku|song|verse|refrain|oversover|monoblokken|tardis)\b")
GLYPHS = re.compile(r"[\u2500-\u259f\u2800-\u28ff]")
ART_PATH = re.compile(r"(?i)(?:^|/)(?:[^/]*(?:graffiti|ascii|poem|dikt|lyrics|kunst|comic|artwork)[^/]*|[^/]+\.(?:svg|png|jpg|jpeg|webp|gif|txt|md|ans|nfo)|\.[^/]+)$")
def interesting(s):
    return bool(KEYWORDS.search(s) or len(GLYPHS.findall(s)) >= 8 or (s.count("\n") >= 3 and len(s) >= 35))
def redact(s):
    return re.sub(r"(?<!\d)\d{11}(?!\d)", "[11-digit identifier omitted]", s)
def request(path, token):
    url = "https://api.github.com" + path
    headers = {"Accept":"application/vnd.github+json", "User-Agent":"KUNST-archaeology", "X-GitHub-Api-Version":"2022-11-28"}
    if token:
        headers["Authorization"] = "Bearer " + token
    for attempt in range(3):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=headers), timeout=45) as r:
                return json.load(r)
        except urllib.error.HTTPError as e:
            if e.code in (403,429,502,503) and attempt < 2:
                time.sleep(min(15, int(e.headers.get("Retry-After","3"))))
                continue
            raise
def pages(path, token):
    sep = "&" if "?" in path else "?"
    for page in range(1,1001):
        rows = request(path + sep + f"per_page=100&page={page}", token)
        if not isinstance(rows,list):
            raise ValueError("Expected paginated list")
        yield from rows
        if len(rows) < 100:
            return
    raise RuntimeError("Pagination ceiling reached: " + path)
def git(args, directory=None, timeout=180):
    return subprocess.run(["git", "-c", "core.hooksPath=/dev/null", *args], cwd=directory, stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=True, timeout=timeout).stdout.decode("utf-8","replace")
def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--owner", action="append", help="additional user-confirmed GitHub alias")
    p.add_argument("--output", default="art-archaeology-local")
    p.add_argument("--deep", action="store_true", help="mirror all public repo refs and inspect every reachable commit; no checkout")
    p.add_argument("--include-forks", action="store_true", help="include fork histories; candidates need attribution review")
    p.add_argument("--max-repos", type=int, default=0, help="0 = all discovered repositories")
    a=p.parse_args()
    token=os.getenv("GH_TOKEN") or os.getenv("GITHUB_TOKEN")
    seeds=list(dict.fromkeys([*SEEDS, *(a.owner or [])]))
    for s in seeds:
        if not re.fullmatch(r"[A-Za-z0-9-]{1,39}",s): p.error("invalid alias")
    out=Path(a.output).resolve()
    out.mkdir(parents=True, exist_ok=True)
    graph=collections.defaultdict(lambda:{"following":[],"followers":[]})
    repos={}; errors=[]
    for owner in seeds:
        for relation in ("following","followers"):
            try:
                for user in pages(f"/users/{owner}/{relation}",token):
                    graph[user["login"]][relation].append(owner)
            except Exception as e:
                errors.append({"owner":owner,"stage":relation,"error":str(e)})
        try:
            for r in pages(f"/users/{owner}/repos?type=owner",token):
                if not r.get("private"):
                    repos[r["full_name"]]=r
        except Exception as e:
            errors.append({"owner":owner,"stage":"repos","error":str(e)})
    candidates=[{"login":k,**v,"seed":k.lower() in {x.lower() for x in seeds},"shared_links":len(set(v["following"]+v["followers"]))} for k,v in graph.items()]
    candidates.sort(key=lambda x:(-x["shared_links"],x["login"].lower()))
    (out/"accounts.json").write_text(json.dumps({"confirmed_seeds":seeds,"network_candidates_not_verified_owners":candidates},ensure_ascii=False,indent=2),encoding="utf-8")
    inventory=[]; scanned=0
    with (out/"candidates.jsonl").open("w",encoding="utf-8") as result:
        def emit(r):
            result.write(json.dumps(r,ensure_ascii=False)+"\n"); result.flush()
        for name,r in sorted(repos.items()):
            inventory.append({"repo":name,"fork":r.get("fork",False),"branch":r.get("default_branch"),"url":r["html_url"]})
            metadata="\n".join([name,r.get("description") or "", " ".join(r.get("topics") or [])])
            if interesting(metadata): emit({"kind":"repository-metadata","repo":name,"text":redact(metadata),"source":r["html_url"]})
            if not a.deep or r.get("fork") and not a.include_forks: continue
            if a.max_repos and scanned>=a.max_repos: continue
            scanned+=1
            dest=out/"mirrors"/name
            dest.parent.mkdir(parents=True,exist_ok=True)
            print(f"[{scanned}] {name}",file=sys.stderr,flush=True)
            try:
                if not dest.exists():
                    git(["clone","--mirror","--filter=blob:none","--",r["clone_url"],str(dest)],timeout=900)
                else:
                    git(["remote","update","--prune"],dest,timeout=900)
                # All reachable branches and tags, including commits absent from HEAD.
                log=git(["log","--all","--format=%H%x00%aI%x00%B%x1e"],dest,timeout=300)
                for item in log.split("\x1e"):
                    fields=item.strip("\n").split("\x00",2)
                    if len(fields)!=3: continue
                    sha,date,message=fields
                    if interesting(message):
                        emit({"kind":"commit-message","repo":name,"sha":sha,"date":date,"text":redact(message),"source":r["html_url"]+"/commit/"+sha})
                refs=git(["for-each-ref","--format=%(refname)%09%(objectname)%09%(subject)"],dest)
                for line in refs.splitlines():
                    if interesting(line):
                        emit({"kind":"ref-metadata","repo":name,"text":redact(line)})
                paths=git(["log","--all","--format=","--name-only","-z"],dest,timeout=300)
                for path in sorted(set(paths.split("\0"))):
                    path=path.strip("\n")
                    if path and ART_PATH.search(path):
                        emit({"kind":"historical-file-path","repo":name,"path":redact(path)})
            except Exception as e:
                errors.append({"repo":name,"stage":"deep","error":str(e)})
    (out/"repositories.json").write_text(json.dumps(inventory,ensure_ascii=False,indent=2),encoding="utf-8")
    (out/"coverage.json").write_text(json.dumps({"repositories_discovered":len(repos),"deep_attempted":scanned,"errors":errors,"network_candidates":len(candidates)},ensure_ascii=False,indent=2),encoding="utf-8")
    print(f"Discovered {len(repos)} public repositories; {scanned} deep scans attempted; {len(errors)} errors. Review local reports before import.")
if __name__=="__main__":
    main()
