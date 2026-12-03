#!/usr/bin/env python3
"""Run 2: two-trace memory after a real fall. Prediction ../PREDICTION.md (sha 71526d7b...)."""
import json, sys, hashlib
from pathlib import Path
from multiprocessing import Pool
import numpy as np
ROOT=Path(__file__).resolve().parent.parent; sys.path.insert(0,str(ROOT/"01_engine"))
import two_trace_engine as me
assert hashlib.sha256((ROOT/"PREDICTION.md").read_bytes()).hexdigest()=="71526d7b0893b24dc62524eb976d6b0079258360df44bdc470cd8ab45526fabd"
TIMES=(0.,.5,1.,2.,3.,4.,6.,8.,12.,20.,30.,40.,60.)
LAMS=(0.,.25,.5,.75,1.)
KAPPAS=(.90,.95,.99)
GRID=[(a,b) for a in LAMS for b in LAMS]
CORNERS=[(1.,1.),(1.,0.),(0.,1.),(0.,0.)]

def high(l):
    f=me.make_f(*l); return me.sig(me.run(f,me.z_of(.9,.9,.9,.9,.2,.87,.87,.3),0,400.))
def kicked(H,kap): x=H.copy(); x[:4]*=(1-kap); return x

def census_inits():
    rng=np.random.default_rng(20261130); V=[]
    for _ in range(60): V.append(rng.uniform(.01,.99,8))
    for _ in range(60): V.append(np.concatenate([rng.uniform(.01,.45,4),rng.uniform(.01,.99,4)]))
    return V
def t_census(l):
    f=me.make_f(*l); T=[]
    for x in census_inits():
        y=me.sig(me.run(f,me.logit(x),0,90.)); y2=me.sig(me.run(f,me.logit(y),0,110.))
        T.append((y.tolist(),float(np.max(np.abs(y2-y)))))
    return ("census",l,T)
def t_fall(a):
    l,kap,H=a; f=me.make_f(*l); x0=kicked(np.array(H),kap)
    end=me.sig(me.run(f,me.logit(x0),0,200.)); t,X=me.traj(f,me.logit(x0),60.,241)
    return ("fall",l,kap,x0.tolist(),end.tolist(),t.tolist(),X.tolist())
def t_push(a):
    l,kap,H,t,frozen=a; x0=kicked(np.array(H),kap); z0=me.logit(x0)
    kw=dict(mem_held=(float(x0[5]),float(x0[6]))) if frozen else {}
    f=me.make_f(*l,**kw)
    zt=me.run(f,z0,0,t) if t>0 else z0.copy()
    return ("push",l,kap,t,frozen,me.min_push(f,zt,t),me.sig(zt).tolist())
def dispatch(j): return globals()[j[0]](j[1])

if __name__=="__main__":
    with Pool(8) as p:
        HS=dict(zip(GRID,p.map(high,GRID)))
        jobs=[("t_census",l) for l in GRID]
        jobs+=[("t_fall",(l,k,HS[l].tolist())) for l in GRID for k in KAPPAS]
        jobs+=[("t_push",(l,k,HS[l].tolist(),t,False)) for l in GRID for k in KAPPAS for t in TIMES]
        jobs+=[("t_push",(l,k,HS[l].tolist(),t,True)) for l in CORNERS for k in KAPPAS for t in TIMES]
        res=p.map(dispatch,jobs,chunksize=1)
    res.append(("high",[(list(l),HS[l].tolist()) for l in GRID]))
    (Path(__file__).parent/"results.json").write_text(json.dumps(res))
    print("tasks done:",len(res))
