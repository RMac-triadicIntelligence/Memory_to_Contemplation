#!/usr/bin/env python3
"""Memory-landscape runs, 3 Dec 2026. Prediction: ../PREDICTION.md (sha 1ddd8594...).
Results are printed as computed; verdicts are evaluated mechanically at the end."""
import json, sys, hashlib
from pathlib import Path
from multiprocessing import Pool
import numpy as np
ROOT=Path(__file__).resolve().parent.parent; sys.path.insert(0,str(ROOT/"01_engine"))
import memory_engine as me

assert hashlib.sha256((ROOT/"PREDICTION.md").read_bytes()).hexdigest().startswith("1ddd8594")
TIMES=(0.,1.,2.,4.,8.,20.,40.)
LAMS=(0.,.25,.5,.75,1.)
MSV=(0.,.2,.4,.6,.8,1.)
EMPTY=dict(x1=.001,x2=.001,x3=.001,x4=.001,c=.001,Mf=.01,Ms=.01,D=.02)
FRESH=dict(EMPTY,Mf=.87,Ms=.87)
def z(d): return me.z_of(*(d[k] for k in ("x1","x2","x3","x4","c","Mf","Ms","D")))

def census_inits():
    rng=np.random.default_rng(20261130); V=[]
    for _ in range(60): V.append(rng.uniform(.01,.99,8))
    for _ in range(60): V.append(np.concatenate([rng.uniform(.01,.45,4),rng.uniform(.01,.99,4)]))
    return V

def t_census(args):
    v,lam=args; f=me.make_f(v,lam); T=[]
    for x in census_inits():
        y=me.sig(me.run(f,me.logit(x),0,90.)); y2=me.sig(me.run(f,me.logit(y),0,110.))
        T.append((y.tolist(),float(np.max(np.abs(y2-y)))))
    return ("census",v,lam,T)

def t_held(args):
    v,lam,Dh,ms=args
    z0=me.z_of(.001,.001,.001,.001,.001,ms,ms,.5)
    f=me.make_f(v,lam,D_held=Dh,mem_held=(ms,ms))
    return ("held",v,lam,Dh,ms,me.min_push(f,z0))

def t_wait(args):
    v,lam,start,arm,t=args
    s=EMPTY if start=="EMPTY" else FRESH; z0=z(s)
    kw={}
    if arm=="Dheld0": kw=dict(D_held=0.)
    if arm=="memfrozen": kw=dict(mem_held=(s["Mf"],s["Ms"]))
    f=me.make_f(v,lam,**kw)
    zt=me.run(f,z0,0,t) if t>0 else z0.copy(); x=me.sig(zt)
    return ("wait",v,lam,start,arm,t,me.min_push(f,zt,t),x.tolist())

def t_head(args):
    h,t=args
    s=dict(EMPTY,x1=max(h,.001),x2=max(h,.001),x3=max(h,.001),x4=max(h,.001)); z0=z(s)
    f=me.make_f("A",0.)
    zt=me.run(f,z0,0,t) if t>0 else z0.copy()
    return ("head",h,t,me.min_push(f,zt,t),me.sig(zt).tolist())

def dispatch(j):
    return globals()[j[0]](j[1])

if __name__=="__main__":
    tasks=[]
    tasks+=[(t_census,(v,l)) for v in "AB" for l in LAMS if not (v=="B" and l==0)]
    tasks+=[(t_held,(v,l,Dh,ms)) for v in "AB" for l in LAMS for Dh in (0.,1.) for ms in MSV if not (v=="B" and l==0)]
    tasks+=[(t_wait,(v,l,st,arm,t)) for v in "AB" for l in (0.,.5,1.) for st in ("EMPTY","FRESH")
            for arm in ("free","Dheld0","memfrozen") for t in TIMES if not (v=="B" and l==0)]
    tasks+=[(t_wait,(v,l,"FRESH","free",t)) for v in "AB" for l in (.25,.75) for t in (0.,40.)]
    tasks+=[(t_head,(round(h,2),t)) for h in np.arange(0,.1001,.01) for t in TIMES]
    names={"census":t_census,"held":t_held,"wait":t_wait,"head":t_head}
    jobs=[(fn.__name__,a) for fn,a in tasks]
    with Pool(8) as p:
        res=p.map(dispatch,jobs,chunksize=1)
    (Path(__file__).parent/"results.json").write_text(json.dumps(res))
    print("tasks done:",len(res))
