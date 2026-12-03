import json, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt, numpy as np
from pathlib import Path
B=Path(__file__).resolve().parent.parent; R=json.loads((B/"04_runs"/"results.json").read_text())
R2=json.loads((B/"04_runs"/"results_v2.json").read_text())
TIMES=(0.,.5,1.,2.,3.,4.,6.,8.,12.,20.,30.,40.,60.); LAMS=(0.,.25,.5,.75,1.)
P={(tuple(r[1]),r[2],r[3],r[4]):r[5] for r in R if r[0]=="push"}
F={(tuple(r[1]),r[2]):r for r in R if r[0]=="fall"}
L={(tuple(r[1]),r[2],r[5]):r[6] for r in R2}
cur=lambda l,k,fr=False:[P[(l,k,t,fr)] for t in TIMES]
tt=np.array(TIMES)+.25
fig,ax=plt.subplots(1,3,figsize=(15,4.3),sharey=True)
for a,k in zip(ax,(.99,.95,.90)):
    for l,n,c in (((1.,1.),"both traces","C3"),((1.,0.),"fast only","C1"),((0.,1.),"slow only","C0"),((0.,0.),"frozen","k")):
        a.plot(tt,cur(l,k),"-o",color=c,ms=4,label=n)
    a.plot(tt,cur((1.,1.),k,True),":",color="C3",label="both, memory frozen")
    a.plot(tt,[L[((1.,1.),k,t)] for t in TIMES],"--",color="C2",label="both, landing clock (v2)")
    a.set_xscale("log"); a.set_title(f"kick kappa={k}  (time since kick, +0.25 offset)"); a.set_xlabel("wait t + 0.25")
ax[0].set_ylabel("min one-facet push LOW->HIGH"); ax[0].legend(fontsize=7)
fig.tight_layout(); fig.savefig(B/"05_plots/fig1_wait_sweeps.png",dpi=130)
fig,ax=plt.subplots(1,3,figsize=(14,4.2))
for a,k in zip(ax,(.99,.95,.90)):
    M=np.zeros((5,5))
    for i,lf in enumerate(LAMS):
        for j,ls in enumerate(LAMS):
            p=cur((lf,ls),k); q=int(np.argmax(p)); M[i,j]=min(p[q]-p[0],p[q]-p[-1]) if 0<q<12 else 0
    im=a.imshow(M,origin="lower",cmap="magma",vmin=0,vmax=.08)
    for i in range(5):
        for j in range(5): a.text(j,i,f"{M[i,j]:.2f}"+("*" if M[i,j]>=.02-1e-9 else ""),ha="center",va="center",color="w" if M[i,j]<.05 else "k",fontsize=8)
    a.set_xticks(range(5),LAMS); a.set_yticks(range(5),LAMS); a.set_xlabel("lam_s (slow: stillness)"); a.set_ylabel("lam_f (fast: coherence)")
    a.set_title(f"kappa={k}: bump (*=EHE)",fontsize=10)
fig.colorbar(im,ax=ax,shrink=.8); fig.savefig(B/"05_plots/fig2_grid_heatmap.png",dpi=130,bbox_inches="tight")
fig,ax=plt.subplots(1,2,figsize=(12,4.2),sharey=True)
for a,k in zip(ax,(.99,.90)):
    r=F[((1.,1.),k)]; t=np.array(r[5]); X=np.array(r[6]); m=X[:4].mean(0)
    a.plot(t,m,"k",label="m (mean facets)"); a.plot(t,X[5],"C1",label="Mf (fast memory)"); a.plot(t,X[6],"C0",label="Ms (slow memory)")
    a.plot(t,X[7],"C2",label="D (dwelling)"); a.plot(t,X[4],"C7",label="c (closure)")
    a.plot(t,.5*(1-.5*X[5]),"C1--",label="k_eff (threshold)"); a.plot(t,1-X[6],"C0--",label="1-Ms = Deff (lam_s=1)")
    i=int(np.argmax(m<.01)); a.axvline(t[i],color="gray",ls=":"); a.text(t[i],.95,f" lands t={t[i]:.2f}",fontsize=8)
    a.set_title(f"Real fall from HIGH, both traces (1,1), kappa={k}"); a.set_xlabel("time since kick")
ax[0].legend(fontsize=7); fig.tight_layout(); fig.savefig(B/"05_plots/fig3_fall_trajectory.png",dpi=130)
