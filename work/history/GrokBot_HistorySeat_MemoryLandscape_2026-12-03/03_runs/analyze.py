#!/usr/bin/env python3
"""Tabulate results.json; evaluate PREDICTION.md checks mechanically. Prints only."""
import json
from collections import defaultdict
from pathlib import Path
R=json.loads((Path(__file__).parent/"results.json").read_text())
TIMES=(0.,1.,2.,4.,8.,20.,40.); MSV=(0.,.2,.4,.6,.8,1.); LAMS=(0.,.25,.5,.75,1.)
def lamkey(v,l): return ("A",0.) if l==0 else (v,l)
cen={}; held={}; wait={}; head={}
for r in R:
    if r[0]=="census": cen[(r[1],r[2])]=r[3]
    if r[0]=="held": held[(r[1],r[2],r[3],r[4])]=r[5]
    if r[0]=="wait": wait[(r[1],r[2],r[3],r[4],r[5])]=(r[6],r[7])
    if r[0]=="head": head[(r[1],r[2])]=(r[3],r[4])
def fmt(p): return "None" if p is None else f"{p:.2f}"
V={}
print("="*78); print(" CENSUS (120 inits, seed 20261130, settle t=90; drift = max|x(200)-x(90)|)")
for v in "AB":
  for l in LAMS:
    T=cen[lamkey(v,l)]; cl=defaultdict(list); drift=max(d for _,d in T)
    for y,_ in T:
        m=sum(y[:4])/4; cl[(round(m,2),round(y[4],2),round(y[7],2))].append(y[6])
    s="; ".join(f"m={k[0]:.2f} c={k[1]:.2f} D={k[2]:.2f} Ms={sum(x)/len(x):.2f} n={len(x)}" for k,x in sorted(cl.items()))
    print(f" {v} lam={l:.2f}: {len(cl)} clusters | {s} | drift={drift:.1e}")
    V[("cen",v,l)]=sorted(cl.items())
print("="*78); print(" HELD-MEMORY SWEEP (Mf=Ms held, LOW start, D held)")
for v in "AB":
  for l in LAMS:
    for Dh in (0.,1.):
      row=[held[lamkey(v,l)+(Dh,ms)] for ms in MSV]
      print(f" {v} lam={l:.2f} D={Dh:.0f}: "+" ".join(f"Ms={ms:.1f}:{fmt(p)}" for ms,p in zip(MSV,row)))
print("="*78); print(" WAIT-TIME SWEEPS (push at t; D, Ms at t)")
for v in "AB":
  for l in (0.,.5,1.):
    for st in ("EMPTY","FRESH"):
      for arm in ("free","Dheld0","memfrozen"):
        cells=[wait[lamkey(v,l)+(st,arm,t)] for t in TIMES]
        print(f" {v} lam={l:.2f} {st:5s} {arm:9s}: "+" ".join(f"{fmt(p)}" for p,_ in cells)
              +"   | D,Ms@t=4: %.2f,%.2f  @t=40: %.2f,%.2f"%(cells[3][1][7],cells[3][1][6],cells[6][1][7],cells[6][1][6]))
print("   (columns t = 0 1 2 4 8 20 40)")
print("="*78); print(" LAMBDA SWEEP, FRESH free: push(t=0) -> push(t=40)")
for v in "AB":
    print(" "+v+": "+"  ".join(f"lam={l:.2f}: {fmt(wait[lamkey(v,l)+('FRESH','free',0.)][0])}->{fmt(wait[lamkey(v,l)+('FRESH','free',40.)][0])}" for l in LAMS))
print("="*78); print(" HEAD-START SWEEP (frozen engine, lam=0)")
hs=sorted({k[0] for k in head})
for h in hs:
    row=[head[(h,t)][0] for t in TIMES]; d=row[-1]-row[0]
    print(f" h={h:.2f}: "+" ".join(fmt(p) for p in row)+f"   delta(40-0)={d:+.2f} {'HELPS' if d<0 else 'HURTS' if d>0 else 'NEUTRAL'}")
# ---- mechanical verdicts
print("="*78); print(" VERDICTS")
def W(v,l,st,arm,t): return wait[lamkey(v,l)+(st,arm,t)][0]
out={}
# P1
p1=True; notes=[]
hm0=[k for k,_ in V[("cen","A",0.)] if k[0]>.5][0][0]
for v in "AB":
  for l in LAMS:
    ks=[k for k,_ in V[("cen",v,l)]]
    hi=[k for k in ks if k[0]>.5]; lo=[k for k in ks if k[0]<.05]
    if not(len(ks)==2 and len(hi)==1 and len(lo)==1 and abs(hi[0][0]-hm0)<=.03): p1=False; notes.append(f"{v}{l}:{ks}")
    if lo and lo[0]!=(0.0,0.0,1.0): p1=False; notes.append(f"{v}{l} LOW moved {lo}")
out["P1"]=(p1,notes)
a=[held[("A",1.,0.,ms)] for ms in MSV]
out["P2A"]=(all(a[i+1]<=a[i] for i in range(5)) and a[0]-a[-1]>=.05, a)
b=[held[("B",1.,0.,ms)] for ms in MSV]
out["P2B"]=(b==[.24,.26,.27,.29,.31,.33] or b==[.24,.26,.27,.29,.31,.33][::-1] or b==list(reversed([.33,.31,.29,.27,.26,.24])), b)
a1=[held[("A",1.,1.,ms)] for ms in MSV]
out["P3A"]=(a1[0]-a1[-1]>=.02 and a1[-1]<.24, a1)
out["P3B"]=([held[("B",1.,0.,ms)] for ms in MSV]==[held[("B",1.,1.,ms)] for ms in MSV], None)
e=[W("A",l,"EMPTY","free",t) for l in (.5,1.) for t in TIMES]; f0=[.28,.26,.25,.24,.24,.24,.24]*2
out["P4A"]=(all(abs(x-y)<=.01 for x,y in zip(e,f0)), e)
out["P4B"]=(all(abs(W("B",1.,"EMPTY","free",t)-.24)<=.01 for t in TIMES), [W("B",1.,"EMPTY","free",t) for t in TIMES])
out["P5A"]=(W("A",1.,"FRESH","free",40.)>W("A",1.,"FRESH","free",0.), [W("A",1.,"FRESH","free",t) for t in TIMES])
bb=[W("B",1.,"FRESH","free",t) for t in TIMES]
out["P5B"]=(bb[-1]<bb[0] and bb[3]>=.27 and bb[-1]<=.25, bb)
out["P6A"]=(W("A",1.,"FRESH","Dheld0",40.)>W("A",1.,"FRESH","Dheld0",0.), [W("A",1.,"FRESH","Dheld0",t) for t in TIMES])
out["P6B"]=(W("B",1.,"FRESH","Dheld0",40.)<W("B",1.,"FRESH","Dheld0",0.) and W("B",.5,"FRESH","Dheld0",40.)<W("B",.5,"FRESH","Dheld0",0.),
            ([W("B",1.,"FRESH","Dheld0",t) for t in TIMES],[W("B",.5,"FRESH","Dheld0",t) for t in TIMES]))
mf=[W("A",1.,"FRESH","memfrozen",t) for t in TIMES]
out["P7A"]=(mf[-1]<mf[0], mf)
mb=[W("B",1.,"FRESH","memfrozen",t) for t in TIMES]
out["P7B"]=(max(mb)-min(mb)<=.01, mb)
def mono(seq,dec=True): return all((seq[i+1]<=seq[i]+.01) if dec else (seq[i+1]>=seq[i]-.01) for i in range(len(seq)-1))
sA=[W("A",l,"FRESH","free",0.) for l in LAMS]; sB=[W("B",l,"FRESH","free",0.) for l in LAMS]
out["P8"]=(mono(sA,True) and mono(sB,False), (sA,sB))
hd=[(h,head[(h,40.)][0]-head[(h,0.)][0]) for h in hs]
flip=[h for (h,d),(h0,d0) in zip(hd[1:],hd[:-1]) if d>0 and d0<=0]
out["H1"]=(hd[0][1]<0 and hd[-1][1]>0 and len(flip)>=1 and .03<=flip[0]<=.06, (hd,flip))
for k,(ok,detail) in out.items(): print(f"  {k:4s} {'HOLDS' if ok else 'FAILS'}   {detail}")
print("="*78)
