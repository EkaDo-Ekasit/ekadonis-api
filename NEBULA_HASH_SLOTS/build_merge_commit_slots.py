#!/usr/bin/env python3
"""Append-only SHA-256 slots for all Git merge commits in one repository."""
import argparse, hashlib, json, os, re, sys, time
from pathlib import Path
from urllib.request import Request, urlopen
from urllib.error import HTTPError, URLError
from urllib.parse import quote

API="https://api.github.com"
DOMAIN=b"NEBULA_MERGE_COMMIT_SLOT_V1\0"
HEX=re.compile(r"^[0-9a-f]{64}$")
WIDTH=32
def canon(x): return json.dumps(x,sort_keys=True,separators=(",",":"),ensure_ascii=False).encode()
def digest(p): return hashlib.sha256(DOMAIN+canon(p)).hexdigest()

def payload(repo,item):
    parents=item.get("parents")
    if not isinstance(parents,list) or len(parents)<2: return None
    c=item.get("commit") or {}; tree=(c.get("tree") or {}).get("sha"); sha=item.get("sha")
    if not isinstance(sha,str) or not re.fullmatch(r"[0-9a-f]{40,64}",sha): raise ValueError("FAIL_CLOSED: invalid commit SHA")
    if not isinstance(tree,str) or not re.fullmatch(r"[0-9a-f]{40,64}",tree): raise ValueError("FAIL_CLOSED: invalid tree SHA")
    ps=[p.get("sha") for p in parents]
    if any(not isinstance(x,str) or not re.fullmatch(r"[0-9a-f]{40,64}",x) for x in ps): raise ValueError("FAIL_CLOSED: invalid parent SHA")
    return {"schema":"NEBULA_MERGE_COMMIT_SLOT_PAYLOAD_V1","repository":repo,"commit_sha":sha,"tree_sha":tree,"parent_shas":ps,"message":c.get("message",""),"author_date":(c.get("author") or {}).get("date"),"committer_date":(c.get("committer") or {}).get("date")}

def verify(manifest,binary):
    known={}; offset=0
    if manifest.exists():
        with manifest.open(encoding="utf-8") as mf:
            blob=binary.open("rb") if binary.exists() else open(os.devnull,"rb")
            with blob:
                for n,line in enumerate(mf,1):
                    if not line.strip(): raise ValueError("FAIL_CLOSED: blank manifest line")
                    row=json.loads(line); p=row.get("payload"); h=row.get("sha256")
                    if not isinstance(p,dict) or not isinstance(h,str) or not HEX.fullmatch(h) or digest(p)!=h or row.get("slot_id")!="merge-commit-sha256-slot:"+h: raise ValueError("FAIL_CLOSED: manifest hash mismatch line "+str(n))
                    if row.get("offset")!=offset or row.get("width")!=32 or row.get("bits")!=256 or blob.read(32).hex()!=h: raise ValueError("FAIL_CLOSED: slot binary/layout mismatch line "+str(n))
                    key=p.get("commit_sha")
                    if key in known: raise ValueError("FAIL_CLOSED: duplicate merge commit")
                    known[key]=p; offset+=32
    if (binary.stat().st_size if binary.exists() else 0)!=offset: raise ValueError("FAIL_CLOSED: orphan/truncated binary bytes")
    return known

def append(payloads,manifest,binary):
    old=verify(manifest,binary); pending=[]
    for p in payloads:
        k=p["commit_sha"]
        if k in old:
            if old[k]!=p: raise ValueError("FAIL_CLOSED: recorded commit metadata changed "+k)
        else: old[k]=p; pending.append(p)
    offset=binary.stat().st_size if binary.exists() else 0; rows=[]
    if pending:
        binary.parent.mkdir(parents=True,exist_ok=True)
        with binary.open("ab") as f:
            for p in pending:
                h=digest(p); f.write(bytes.fromhex(h))
                rows.append({"schema":"NEBULA_MERGE_COMMIT_HASH_SLOT_V1","slot_id":"merge-commit-sha256-slot:"+h,"sha256":h,"width":32,"bits":256,"offset":offset,"payload":p})
                offset+=32
            f.flush(); os.fsync(f.fileno())
        with manifest.open("ab") as f:
            for r in rows:f.write(canon(r)+b"\n")
            f.flush();os.fsync(f.fileno())
    verify(manifest,binary)
    return {"merge_commit_count_seen":len(payloads),"new_slots":len(pending),"existing_slots_reused":len(payloads)-len(pending)}

def list_commits(repo,token,max_pages):
    out=[]; seen=set()
    for page in range(1,max_pages+1):
        url=f"{API}/repos/{quote(repo,safe='/')}/commits?per_page=100&page={page}"
        req=Request(url,headers={"Accept":"application/vnd.github+json","Authorization":"Bearer "+token,"X-GitHub-Api-Version":"2022-11-28","User-Agent":"NEBULA-Merge-Hash-Slots"})
        try:
            with urlopen(req,timeout=45) as res: data=json.loads(res.read().decode())
        except (HTTPError,URLError,TimeoutError) as e: raise RuntimeError("GitHub commits API failed: "+str(e))
        if not isinstance(data,list): raise ValueError("FAIL_CLOSED: commits response is not a list")
        for x in data:
            s=x.get("sha")
            if s and s not in seen: seen.add(s);out.append(x)
        if len(data)<100:return out
        time.sleep(.08)
    raise ValueError("FAIL_CLOSED: pagination limit reached; refusing incomplete history")

def main():
    a=argparse.ArgumentParser();a.add_argument("--repository",default=os.getenv("GITHUB_REPOSITORY"));a.add_argument("--token",default=os.getenv("GITHUB_TOKEN"));a.add_argument("--output-dir",default="audit-output");a.add_argument("--max-pages",type=int,default=10000);z=a.parse_args()
    if not z.repository or "/" not in z.repository or not z.token: raise ValueError("FAIL_CLOSED: repository/token missing")
    commits=list_commits(z.repository,z.token,z.max_pages); ps=[p for x in commits if (p:=payload(z.repository,x)) is not None]
    d=Path(z.output_dir); result=append(ps,d/"merge_hash_slots.jsonl",d/"merge_hash_slots.bin")
    result.update({"repository":z.repository,"commits_scanned":len(commits),"merge_commits_found":len(ps),"complete_history":True})
    print(json.dumps(result,sort_keys=True))
if __name__=="__main__":
    try:main()
    except (OSError,ValueError,KeyError,TypeError,json.JSONDecodeError,RuntimeError) as e: print(str(e),file=sys.stderr);sys.exit(2)
