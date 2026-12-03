#!/usr/bin/env python3
"""Frozen-engine-only (lam_f=lam_s=0) fall exploration, run BEFORE PREDICTION.md.
Finds HIGH, the minimum kick that drops it to LOW, and the fall trajectory. No memory feedback runs here."""
import sys; from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/"01_engine")); import two_trace_engine as me
import numpy as np
f=me.make_f(0.,0.)
H=me.sig(me.run(f,me.z_of(.9,.9,.9,.9,.2,.87,.87,.3),0,400.))
print("HIGH:",np.round(H,4),"m=",H[:4].mean().round(4))
def kicked(H,kap): x=H.copy(); x[:4]*= (1-kap); return x
def falls(f,H,kap): return me.sig(me.run(f,me.logit(kicked(H,kap)),0,80.))[:4].mean()<.05
# single-facet kick
x=H.copy(); x[0]=.001; print("single facet x1->0.001 falls:", me.sig(me.run(f,me.logit(x),0,80.))[:4].mean()<.05)
for j in (2,3):
    x=H.copy(); x[:j]=.001; print(f"{j} facets ->0.001 falls:", me.sig(me.run(f,me.logit(x),0,80.))[:4].mean()<.05)
lo,hi=1,99
while lo<hi:
    mid=(lo+hi)//2
    if falls(f,H,mid/100): hi=mid
    else: lo=mid+1
print("min all-facet multiplicative kick kappa =",lo/100, " post-kick facets:",np.round(kicked(H,lo/100)[:4],3))
for kap in (lo/100, min(.99,lo/100+.1), .99):
    t,X=me.traj(f,me.logit(kicked(H,kap)),60.,601)
    m=X[:4].mean(0)
    for thr in (.05,.02,.01):
        i=np.argmax(m<thr); print(f" kappa={kap:.2f}: m<{thr} at t={t[i]:.1f}  Mf={X[5,i]:.3f} Ms={X[6,i]:.3f} D={X[7,i]:.3f} c={X[4,i]:.3f}")
