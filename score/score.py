# score(sub, key) → {k: real hits/32, fp: sham→¬-1 /8, fn: real→-1, p: P[X≥k|chance 1/256]}
import json, sys, math
def binom_tail(n,k,p): return sum(math.comb(n,i)*p**i*(1-p)**(n-i) for i in range(k,n+1))
def score(sub, key):
    a,y=sub["a"],key["a"]
    if len(a)!=len(y): return {"err":"len"}
    k=sum(1 for i,j in zip(a,y) if j>=0 and i==j); fp=sum(1 for i,j in zip(a,y) if j<0 and i!=-1)
    fn=sum(1 for i,j in zip(a,y) if j>=0 and i==-1); n=sum(1 for j in y if j>=0)
    return {"k":k,"n":n,"fp":fp,"ns":len(y)-n,"fn":fn,"p":binom_tail(n,k,1/256)}
if __name__=="__main__":
    key=json.load(open(sys.argv[1]))
    for f in sys.argv[2:]: print(f, json.dumps(score(json.load(open(f)),key)))
