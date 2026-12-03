#!/usr/bin/env python3
"""Tabulate run-2 results and evaluate PREDICTION.md Q1-Q9 mechanically. Prints only."""
import json
from collections import defaultdict
from pathlib import Path
import numpy as np
R=json.loads((Path(__file__).parent/"results.json").read_text())
TIMES=(0.,.5,1.,2.,3.,4.,6.,8.,12.,20.,30.,40.,60.); LAMS=(0.,.25,.5,.75,1.); KAPPAS=(.90,.95,.99)
T=lambda l:tuple(l)
cen={}; fall={}; push={}; HIGH={}
for r in R:
    if r[0]=="census": cen[T(r[1])]=r[2]
    if r[0]=="fall": fall[(T(r[1]),r[2])]=r[3:]
    if r[0]=="push": push[(T(r[1]),r[2],r[3],r[4])]=(r[5],r[6])
    if r[0]=="high": HIGH={T(a):b for a,b in r[1]}
f2=lambda p:"None" if p is None else f"{p:.2f}"
def curve(l,k,fr=False): return [push[(l,k,t,fr)][0] for t in TIMES]
def ehe(p):
    if None in p: return False
    i=int(np.argmax(p)); return 0<i<len(p)-1 and p[i]-p[0]>=.02-1e-9 and p[i]-p[-1]>=.02-1e-9
def mono(p,inc): return all((p[i+1]>=p[i]-.01-1e-9) if inc else (p[i+1]<=p[i]+.01+1e-9) for i in range(len(p)-1))
print("="*100); print(" HIGH attractor per setting (lam_f,lam_s): facets mean m, c, Mf, Ms, D")
for l in sorted(HIGH):
    h=HIGH[l]; print(f"  {l}: m={np.mean(h[:4]):.3f} c={h[4]:.3f} Mf={h[5]:.3f} Ms={h[6]:.3f} D={h[7]:.3f}")
print("="*100); print(" CENSUS (120 inits, seed 20261130, t=90; drift t=90->200)")
cen_ok=True; hm0=None
for l in sorted(cen):
    cl=defaultdict(int); dr=max(d for _,d in cen[l])
    for y,_ in cen[l]: cl[(round(np.mean(y[:4]),2),round(y[4],2),round(y[7],2))]+=1
    ks=sorted(cl); hi=[k for k in ks if k[0]>.5]; lo=[k for k in ks if k[0]<.05]
    if l==(0.,0.): hm0=hi[0][0]
    ok=len(ks)==2 and len(hi)==1 and len(lo)==1 and lo[0]==(0.,0.,1.) and abs(hi[0][0]-.873)<=.03
    cen_ok&=ok
    print(f"  {l}: "+"; ".join(f"m={k[0]:.2f} c={k[1]:.2f} D={k[2]:.2f} n={cl[k]}" for k in ks)+f"  drift={dr:.1e} {'ok' if ok else 'CHECK'}")
print("="*100); print(" FALL CHECK + TRAJECTORY LANDMARKS (t since kick)")
fall_ok=True
for (l,k),(x0,end,t,X) in sorted(fall.items()):
    X=np.array(X); m=X[:4].mean(0); t=np.array(t); landed=np.mean(end[:4])<.05; fall_ok&=landed
    def at(th):
        i=np.argmax(m<th); return f"t={t[i]:.2f}(Mf={X[5,i]:.2f},Ms={X[6,i]:.2f},D={X[7,i]:.2f})" if (m<th).any() else "never"
    if l in [(1.,1.),(1.,0.),(0.,1.),(0.,0.)] or not landed:
        print(f"  {l} kappa={k}: post-kick facets {np.round(x0[:4],3).tolist()} | end m={np.mean(end[:4]):.3f} {'FELL' if landed else 'NO FALL'} | m<.05 {at(.05)} | m<.01 {at(.01)}")
print(f"  all 75 (setting,kappa) cells fell: {fall_ok}")
print("="*100); print(" WAIT SWEEPS  t = "+" ".join(f"{t:g}" for t in TIMES))
names={(1.,1.):"BOTH",(1.,0.):"FAST-only",(0.,1.):"SLOW-only",(0.,0.):"FROZEN"}
for l,n in names.items():
    for k in KAPPAS:
        p=curve(l,k); print(f"  {n:9s} k={k}: "+" ".join(f2(x) for x in p)+f"   EHE={ehe(p)}")
    for k in KAPPAS:
        p=curve(l,k,True); print(f"  {n:9s} k={k} MEM-FROZEN: "+" ".join(f2(x) for x in p)+f"   EHE={ehe(p)}")
print("  memory (Mf, Ms) along BOTH k=.99 wait: "+" ".join(f"{push[((1.,1.),.99,t,False)][1][5]:.2f}/{push[((1.,1.),.99,t,False)][1][6]:.2f}" for t in TIMES))
print("="*100); print(" GRID kappa=.99: EHE map and peak (rows lam_f, cols lam_s), cell = p(0)/max@t/p(60)")
G={}
for k in KAPPAS:
  print(f"  kappa={k}")
  print("   lam_f\\lam_s "+"".join(f"{b:>22}" for b in LAMS))
  for a in LAMS:
    cells=[]
    for b in LAMS:
        p=curve((a,b),k); i=int(np.argmax(p)); e=ehe(p); G[(a,b,k)]=e
        cells.append(f"{'*' if e else ' '}{f2(p[0])}/{f2(p[i])}@{TIMES[i]:g}/{f2(p[-1])}")
    print(f"   {a:>11} "+"".join(f"{c:>22}" for c in cells))
print("  (* = easy-hard-easy)")
print("="*100); print(" VERDICTS")
V={}
V["Q1 every setting falls"]=fall_ok
V["Q2 census two attractors"]=cen_ok
p=curve((1.,1.),.99); i=int(np.argmax(p))
V["Q3 BOTH k=.99 EHE, p0<=.20, peak>=.28 at t in [3,12], p60<=.25, first turn by t<=2, peak t in [2,20]"]=(
    ehe(p) and p[0]<=.20 and p[i]>=.28 and 3<=TIMES[i]<=12 and p[-1]<=.25 and
    any(p[j+1]>p[j] for j in range(TIMES.index(2.))) )
V["Q4 EHE at k=.90 and .95"]=ehe(curve((1.,1.),.90)) and ehe(curve((1.,1.),.95))
p=curve((1.,0.),.99); V["Q5 FAST-only monotone rise, p0<=.20, p60 in .23-.25, not EHE"]=mono(p,True) and p[0]<=.20 and .23-1e-9<=p[-1]<=.25+1e-9 and not ehe(p)
p=curve((0.,1.),.99); V["Q6 SLOW-only p0>=.28, monotone fall, p60<=.25, not EHE"]=p[0]>=.28 and mono(p,False) and p[-1]<=.25 and not ehe(p)
p=curve((0.,0.),.99); q=curve((0.,0.),.90)
V["Q7 FROZEN p60-p0 <0 at .99, >0 at .90"]=(p[-1]-p[0]<0) and (q[-1]-q[0]>0)
p=curve((1.,1.),.99,True); V["Q8 MEM-FROZEN not EHE, range<=.03, level<=.20"]=(not ehe(p)) and max(p)-min(p)<=.03+1e-9 and max(p)<=.20
edge=[G[(a,b,.99)] for a in LAMS for b in LAMS if a==0 or b==0]
V["Q9 grid: EHE at (1,1),(.75,.75); none on edges"]=G[(1.,1.,.99)] and G[(.75,.75,.99)] and not any(edge)
for k,v in V.items(): print(f"  {'HOLDS' if v else 'FAILS'}  {k}")
print("="*100)
