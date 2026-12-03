#!/usr/bin/env python3
"""Memory-landscape engine, 3 Dec 2026 (GrokBot History Seat).

A copy of the frozen 8-variable dwelling engine (00_frozen_copy/, original
sha 8f1dee18...) with ONE optional memory-feedback term and a gain `lam`.
lam = 0 must reproduce the frozen engine exactly (checked in 02_verify_lambda0).
The frozen files are not modified; this is a separate file.

The engine is classical ODEs. Nothing here is quantum.

Variants (each uses slow memory Ms, the timescale-8 trace of mean facet level):
  "A"  remembered coherence primes the facets: Hill half-max k is lowered
       k_eff = 0.5 * (1 - lam * BETA_A * Ms),  BETA_A = 0.5
       (a system that remembers being coherent switches its facets on more easily).
       Memory acts ADDITIVELY alongside D.
  "B"  remembered stillness stands in for dwelling: R = 1 - Ms, and every place
       D acts on the landscape (closure terms, coupling, decay) uses
       Deff = (1 - lam) * D + lam * R.   dD/dt itself is unchanged.
       lam = 1 means memory fully SUBSTITUTES for D.
Clamps (as in the original D-clamp): D_held, mem_held (holds Mf and Ms at the
given pair; their rates are set to 0), facet_held (x1..x4 held, wait arms only).
The logit-space denominator always uses the stored coordinates, as the original.
"""
import numpy as np
from scipy.integrate import solve_ivp

BETA_A = 0.5

def sig(z): z=np.clip(z,-60,60); return 1/(1+np.exp(-z))
def logit(x): x=np.clip(x,1e-9,1-1e-9); return np.log(x/(1-x))
def hill(x,g=10.,k=.5,n=6): return g*(x**n)/(k**n+x**n+1e-12)

def make_f(variant="A", lam=0.0, D_held=None, mem_held=None, facet_held=None, d_in_facets=True):
    lam=float(lam)
    def f(t,z):
        x1,x2,x3,x4,c,Mf,Ms,D=sig(z); xs=np.array([x1,x2,x3,x4,c,Mf,Ms,D])
        if D_held is not None: D=D_held
        if mem_held is not None: Mf,Ms=mem_held
        if facet_held is not None: x1=x2=x3=x4=facet_held
        fa=np.array([x1,x2,x3,x4]); m=fa.mean(); div=fa.std()
        k=.5
        Deff=D
        if lam!=0.0:
            if variant=="A": k=.5*(1-lam*BETA_A*Ms)
            elif variant=="B": Deff=(1-lam)*D+lam*(1-Ms)
            else: raise ValueError(variant)
        s1,s2,s3,s4=hill(x1,k=k),hill(x2,k=k),hill(x3,k=k),hill(x4,k=k)
        dD=0. if D_held is not None else .8*(1-m)*(1-D)-.25*m*D
        dc=np.clip(2.5*div*(1-c)-m*c-1.2*Deff*c-1.4*(1-x4)*c*(1-Deff),-2.,2.)
        Df=Deff if d_in_facets else 0.0
        coup=1+.7*(1-c)+1.5*Df; dec=.22*(1+.55*c)*(1-.6*Df)
        d=np.array([coup*((s2+s3+s4)/3)*(1-x1)-dec*x1, coup*((s1+s3+s4)/3)*(1-x2)-dec*x2,
                    coup*((s1+s2+s4)/3)*(1-x3)-dec*x3, .05*((s1+s2+s3)/3)*(1-x4)-.44*x4,
                    dc, m-Mf, (Mf-Ms)/8., dD])
        if mem_held is not None: d[5]=0.; d[6]=0.
        if facet_held is not None: d[:4]=0.
        return d/(xs*(1-xs)+1e-9)
    return f

def run(f,z0,t0,t1):
    return solve_ivp(f,(t0,t1),z0,method="Radau",rtol=1e-8,atol=1e-10,max_step=.5).y[:,-1]

def min_push(f,z,t0=0.):
    """Identical to the original: bisection on a 0.01 grid, push facet 1,
    flip = mean of 4 facets > 0.5 after 80 time units."""
    x0=sig(z[0])
    def flips(k):
        zz=z.copy(); zz[0]=logit(min(x0+k/100.,.98))
        return sig(run(f,zz,t0,t0+80.))[:4].mean()>.5
    lo,hi=1,96
    if not flips(hi): return None
    while lo<hi:
        mid=(lo+hi)//2
        if flips(mid): hi=mid
        else: lo=mid+1
    return lo/100.

def z_of(x1,x2,x3,x4,c,Mf,Ms,D): return np.array([logit(v) for v in (x1,x2,x3,x4,c,Mf,Ms,D)])
