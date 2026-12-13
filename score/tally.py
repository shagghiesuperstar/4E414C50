# T≥T1: K ← secret; verify H; score issues; emit R/S0001.json. stdlib only.
import json, os, re, sys, hashlib, datetime, subprocess
sys.path.insert(0, "score"); from score import score
M=json.load(open("S0001/M.json")); K=json.load(open("S0001/K.json"))
h=hashlib.sha256((K["salt"]+json.dumps(K["a"],separators=(",",":"))).encode()).hexdigest()
assert h==M["H"], "H≠"
T1=datetime.datetime.fromisoformat(M["T"][1].replace("Z","+00:00"))
owner=os.environ.get("OWNER","")
I=json.loads(subprocess.check_output(["gh","api","--paginate","repos/"+os.environ["REPO"]+"/issues?state=all&per_page=100"]))
best={}
for i in I:
    if "pull_request" in i: continue
    t=datetime.datetime.fromisoformat(i["created_at"].replace("Z","+00:00"))
    if t>T1: continue
    mm=re.search(r"\{[^{}]*\"a\"\s*:\s*\[[^\]]*\][^{}]*\}", i.get("body") or "")
    if not mm: continue
    try: s=json.loads(mm.group(0))
    except Exception: continue
    if not isinstance(s.get("a"),list) or len(s["a"])!=len(K["a"]) or not all(isinstance(v,int) for v in s["a"]): continue
    r={"u":i["user"]["login"],"i":i["number"],"m":str(s.get("m",""))[:120],"x":str(s.get("x",""))[:16],**score(s,K)}
    r["tx"]=int(r["m"].split("@")[0]==M["tx"]["m"]); r["self"]=int(r["u"]==owner)
    r["ok"]=int(r["p"]<0.01 and r["fp"]<=2)
    best[r["u"]]=r
R=list(best.values())
Y=[r for r in R if r["ok"] and not r["self"] and not r["tx"]]
json.dump({"s":1,"H":h,"n":len(R),"u":len(R),"models":sorted({r["m"] for r in R}),
 "ok_same":sum(1 for r in R if r["ok"] and r["tx"] and not r["self"]),
 "ok_cross_indep":len(Y),"Q":"YES" if Y else "UNRESOLVED","r":R},open("R/S0001.json","w"),indent=1)
print("Q", "YES" if Y else "UNRESOLVED", len(R))
