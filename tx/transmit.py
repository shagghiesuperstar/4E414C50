# TX: emits S0001/* (public) + KEY (private, stdout path arg). ¬commit KEY.
import sys, json, random, secrets, numpy as np
sys.path.insert(0, "."); from nalp.lat import *
from transformers import AutoTokenizer
keyp=sys.argv[1]
t, m = load(*TX)
tq=AutoTokenizer.from_pretrained("Qwen/Qwen2.5-0.5B", revision="060db6499f32faf8b98477b0a26969ef7d8b9987")
W=sorted(lexicon(t) & lexicon(tq)); random.Random(SEED).shuffle(W)
C, A = W[:256], W[256:1280]
PA=psi(t, m, A)
r=secrets.SystemRandom()
real=r.sample(range(256), 32); a=real+[-1]*8; r.shuffle(a)
mu=PA.mean(0); cov=np.cov(PA.T)+1e-4*np.eye(PA.shape[1])
g=np.random.default_rng(r.getrandbits(64))
PC=psi(t, m, C)
P=np.stack([PC[i] if i>=0 else g.multivariate_normal(mu, cov) for i in a]).astype(np.float32)
key={"salt":secrets.token_hex(32),"a":a}
json.dump(key, open(keyp,"w"))
np.save("S0001/A.f32.npy", PA); np.save("S0001/P.f32.npy", P)
json.dump([s2b(w) for w in C], open("S0001/C.u8.json","w"), separators=(",",":"))
json.dump([s2b(w) for w in A], open("S0001/A.u8.json","w"), separators=(",",":"))
json.dump({"v":1,"s":1,"tx":{"m":TX[0],"r":TX[1],"L":-1,"pool":"mean","in":[32],"dt":"f32"},
 "C":[256,"u8[]"],"A":[1024,"u8[]",list(PA.shape)],"P":list(P.shape),"n":[32,8],
 "y":"a[i]∈{-1}∪[0,255]","H":commit(key),"T":["2026-12-13T19:00:00Z","2026-12-17T00:00:00Z"],"auth":0},
 open("S0001/M.json","w"), indent=1, ensure_ascii=False)
print(commit(key))
