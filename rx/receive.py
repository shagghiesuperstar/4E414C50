# RX: python rx/receive.py [model] [rev] [ctl]   model=TX ⇒ same; else cross(ridge|A).  ctl∈{0,perm}
import sys, json, numpy as np
sys.path.insert(0, "."); from nalp.lat import *
M=json.load(open("S0001/M.json")); P=np.load("S0001/P.f32.npy"); PA=np.load("S0001/A.f32.npy")
C=[b2s(x) for x in json.load(open("S0001/C.u8.json"))]; A=[b2s(x) for x in json.load(open("S0001/A.u8.json"))]
name=sys.argv[1] if len(sys.argv)>1 else TX[0]; rev=sys.argv[2] if len(sys.argv)>2 else TX[1]; ctl=sys.argv[3] if len(sys.argv)>3 else "0"
t,m=load(name,rev); RC=psi(t,m,C)
if (name,rev)==TX and ctl=="0":
    S=unit(P)@unit(RC).T; a=[int(i) if s>0.999 else -1 for i,s in zip(S.argmax(1),S.max(1))]; x="same"
else:
    RA=psi(t,m,A); X=PA.copy()
    if ctl=="perm": X=X[np.random.default_rng(1).permutation(len(X))]
    mx,my=X.mean(0),RA.mean(0); lam=10.0
    def fit(Xa,Ya): return np.linalg.solve((Xa-mx).T@(Xa-mx)+lam*np.eye(Xa.shape[1]),(Xa-mx).T@(Ya-my))
    # τ: held-out anchor calibration (top1 cos vs sham)
    h=np.arange(len(X))%5==0; Wh=fit(X[~h],RA[~h]); Th=unit(RA-my)
    sh=np.random.default_rng(2).multivariate_normal(X[~h].mean(0),np.cov(X[~h].T)+1e-4*np.eye(X.shape[1]),h.sum())
    s_real=(unit((X[h]-mx)@Wh)@Th.T).max(1); s_sham=(unit((sh-mx)@Wh)@Th.T).max(1)
    tau=float((np.median(s_real)+np.median(s_sham))/2)
    W=fit(X,RA); S=unit((P-mx)@W)@unit(RC-my).T
    a=[int(i) if s>tau else -1 for i,s in zip(S.argmax(1),S.max(1))]; x="cross" if ctl=="0" else "ctl:"+ctl
print(json.dumps({"v":1,"s":1,"m":f"{name}@{rev}","x":x,"a":a},separators=(",",":")))
