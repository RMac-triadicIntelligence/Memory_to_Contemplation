import json, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from pathlib import Path
R=json.loads((Path(__file__).resolve().parent.parent/"03_runs"/"results.json").read_text())
T=(0,1,2,4,8,20,40); W={}; H={}; HD={}
for r in R:
    if r[0]=="wait": W[(r[1],r[2],r[3],r[4],r[5])]=r[6]
    if r[0]=="head": H[(r[1],r[2])]=r[3]
    if r[0]=="held": HD[(r[1],r[2],r[3],r[4])]=r[5]
def row(v,l,st,arm): return [W[(v,l,st,arm,float(t))] for t in T]
fig,ax=plt.subplots(1,2,figsize=(11,4.2))
ax[0].plot(T,row("A",0.,"FRESH","free"),"k-o",label="frozen engine (lam=0): D only")
ax[0].plot(T,row("A",1.,"FRESH","free"),"C3-o",label="A: remembered coherence primes")
ax[0].plot(T,row("A",1.,"FRESH","Dheld0"),"C3--s",label="A, D held 0 (memory only)")
ax[0].plot(T,row("B",1.,"FRESH","free"),"C0-o",label="B: remembered stillness replaces D")
ax[0].plot(T,row("B",1.,"FRESH","memfrozen"),"C0:^",label="B, memory frozen (control)")
ax[0].set_xscale("symlog",linthresh=1); ax[0].set_xlabel("wait time t (fresh fall from HIGH, lam=1)")
ax[0].set_ylabel("min one-facet push to cross LOW->HIGH"); ax[0].set_title("What memory remembers sets the direction"); ax[0].legend(fontsize=7)
MS=(0.,.2,.4,.6,.8,1.)
for Dh,st in ((0.,"-o"),(1.,"--s")):
    ax[1].plot(MS,[HD[("A",1.,Dh,m)] for m in MS],"C3"+st,label=f"A lam=1, D held {Dh:.0f}")
    ax[1].plot(MS,[HD[("B",1.,Dh,m)] for m in MS],"C0"+st,label=f"B lam=1, D held {Dh:.0f}")
ax[1].set_xlabel("slow memory Ms (held)"); ax[1].set_title("Held memory: A adds to D, B substitutes"); ax[1].legend(fontsize=7)
fig.tight_layout(); fig.savefig(Path(__file__).parent/"fig1_memory_crossing.png",dpi=130)
fig,ax=plt.subplots(figsize=(6,4))
hs=sorted({k[0] for k in H})
for h in (0.,.02,.03,.05,.1): ax.plot(T,[H[(h,float(t))] for t in T],"-o",label=f"head start {h:.2f}")
ax.set_xscale("symlog",linthresh=1); ax.set_xlabel("wait time t"); ax.set_ylabel("min push"); ax.set_title("Frozen engine: head start flips waiting at ~0.03")
ax.legend(fontsize=8); fig.tight_layout(); fig.savefig(Path(__file__).parent/"fig2_headstart_sweep.png",dpi=130)
