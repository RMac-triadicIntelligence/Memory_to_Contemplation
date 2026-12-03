#!/usr/bin/env python3
"""Run 2 follow-up (PREDICTION_v2.md, sha fb2b22d5...): wait clock restarted at landing (first t on the
0.25 grid with m<0.01). Same engine, gains, kicks, push rule as run_two_trace.py."""
import json, sys, hashlib
from pathlib import Path
from multiprocessing import Pool
import numpy as np
ROOT=Path(__file__).resolve().parent.parent; sys.path.insert(0,str(ROOT/"01_engine"))
import two_trace_engine as me
assert hashlib.sha256((ROOT/"PREDICTION_v2.md").read_bytes()).hexdigest()=="fb2b22d5afa9a1ed435464bd79219443388e5852199e7dfa5a43ade8294f18f9"
R=json.loads((Path(__file__).parent/"results.json").read_text())
TIMES=(0.,.5,1.,2.,3.,4.,6.,8.,12.,20.,30.,40.,60.)
CORNERS=[(1.,1.),(1.,0.),(0.,1.),(0.,0.)]; KAPPAS=(.90,.95,.99)
fall={(tuple(r[1]),r[2]):r for r in R if r[0]=="fall"}
def landing(l,k):
    _,_,_,x0,end,t,X=fall[(l,k)]; X=np.array(X); m=X[:4].mean(0); i=int(np.argmax(m<.01))
    return float(t[i]), X[:,i]
def t_push(a):
    l,k,t=a; tl,x=landing(l,k); f=me.make_f(*l); z0=me.logit(x)
    zt=me.run(f,z0,0,t) if t>0 else z0.copy()
    return ("push_land",list(l),k,tl,x.tolist(),t,me.min_push(f,zt,t))
if __name__=="__main__":
    with Pool(8) as p: res=p.map(t_push,[(l,k,t) for l in CORNERS for k in KAPPAS for t in TIMES],chunksize=1)
    (Path(__file__).parent/"results_v2.json").write_text(json.dumps(res))
    names={(1.,1.):"BOTH",(1.,0.):"FAST-only",(0.,1.):"SLOW-only",(0.,0.):"FROZEN"}
    C={(tuple(r[1]),r[2],r[5]):r for r in res}
    def ehe(p):
        i=int(np.argmax(p)); return 0<i<len(p)-1 and p[i]-p[0]>=.02-1e-9 and p[i]-p[-1]>=.02-1e-9
    def noninc(p): return all(p[i+1]<=p[i]+.01+1e-9 for i in range(len(p)-1))
    print(" LANDING-CLOCK WAIT SWEEPS  t since landing = "+" ".join(f"{t:g}" for t in TIMES))
    P={}
    for l,n in names.items():
        for k in KAPPAS:
            r0=C[(l,k,0.)]; p=[C[(l,k,t)][6] for t in TIMES]; P[(l,k)]=p
            print(f"  {n:9s} k={k}: land t={r0[3]:.2f} (Mf={r0[4][5]:.3f} Ms={r0[4][6]:.3f} D={r0[4][7]:.3f} m={np.mean(r0[4][:4]):.4f}) | "+" ".join(f"{x:.2f}" for x in p)+f"  EHE={ehe(p)}")
    V={}
    b=P[((1.,1.),.99)]
    V["R1a BOTH k=.99 EHE (lands at t=0)"]=ehe(b)
    V["R1b BOTH k=.90,.95: no EHE, p0 in [.23,.28], non-increasing, p60 in [.22,.24]"]=all((not ehe(P[((1.,1.),k)])) and .23-1e-9<=P[((1.,1.),k)][0]<=.28+1e-9 and noninc(P[((1.,1.),k)]) and .22-1e-9<=P[((1.,1.),k)][-1]<=.24+1e-9 for k in (.90,.95))
    V["R2 FAST-only no EHE; k=.90/.95 range<=.02"]=all(not ehe(P[((1.,0.),k)]) for k in KAPPAS) and all(max(P[((1.,0.),k)])-min(P[((1.,0.),k)])<=.02+1e-9 for k in (.90,.95))
    V["R3 SLOW-only no EHE, non-increasing"]=all((not ehe(P[((0.,1.),k)])) and noninc(P[((0.,1.),k)]) for k in KAPPAS)
    V["R4 FROZEN no EHE; k=.90/.95 within [.22,.26]"]=all(not ehe(P[((0.,0.),k)]) for k in KAPPAS) and all(.22-1e-9<=min(P[((0.,0.),k)]) and max(P[((0.,0.),k)])<=.26+1e-9 for k in (.90,.95))
    print(" VERDICTS (v2)")
    for k,v in V.items(): print(f"  {'HOLDS' if v else 'FAILS'}  {k}")
