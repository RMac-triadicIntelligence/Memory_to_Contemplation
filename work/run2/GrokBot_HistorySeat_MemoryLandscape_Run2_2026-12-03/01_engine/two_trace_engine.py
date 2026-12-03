#!/usr/bin/env python3
"""Two-trace memory engine, 3 Dec 2026 run 2 (GrokBot History Seat).

Copied from run 1's memory_engine.py (00_run1_engine_copy/, sha 2c7a56dd...) and
changed only as documented here. Frozen originals in 00_frozen_copy/ are untouched.
Classical ODEs. Nothing here is quantum.

Two memory feedbacks, each with its own gain:
  fast trace Mf (timescale 1) remembers COHERENCE -> primes the facets:
      k_eff = 0.5 * (1 - lam_f * BETA * Mf),  BETA = 0.5   (run-1 variant A form, now on Mf)
  slow trace Ms (timescale 8, fed by Mf) remembers STILLNESS -> stands in for D:
      Deff  = (1 - lam_s) * D + lam_s * (1 - Ms)            (run-1 variant B form)
      Deff replaces D in the closure, coupling and decay terms. dD/dt is unchanged.
lam_f = lam_s = 0 is the frozen engine, line for line.
Clamps: D_held, mem_held=(Mf,Ms) (both memory rates set to 0), as in run 1.
"""
import numpy as np
from scipy.integrate import solve_ivp

BETA = 0.5

def sig(z): z=np.clip(z,-60,60); return 1/(1+np.exp(-z))
def logit(x): x=np.clip(x,1e-9,1-1e-9); return np.log(x/(1-x))
def hill(x,g=10.,k=.5,n=6): return g*(x**n)/(k**n+x**n+1e-12)

def make_f(lam_f=0.0, lam_s=0.0, D_held=None, mem_held=None, d_in_facets=True):
    lam_f=float(lam_f); lam_s=float(lam_s)
    def f(t,z):
        x1,x2,x3,x4,c,Mf,Ms,D=sig(z); xs=np.array([x1,x2,x3,x4,c,Mf,Ms,D])
        if D_held is not None: D=D_held
        if mem_held is not None: Mf,Ms=mem_held
        fa=np.array([x1,x2,x3,x4]); m=fa.mean(); div=fa.std()
        k=.5 if lam_f==0.0 else .5*(1-lam_f*BETA*Mf)
        Deff=D if lam_s==0.0 else (1-lam_s)*D+lam_s*(1-Ms)
        s1,s2,s3,s4=hill(x1,k=k),hill(x2,k=k),hill(x3,k=k),hill(x4,k=k)
        dD=0. if D_held is not None else .8*(1-m)*(1-D)-.25*m*D
        dc=np.clip(2.5*div*(1-c)-m*c-1.2*Deff*c-1.4*(1-x4)*c*(1-Deff),-2.,2.)
        Df=Deff if d_in_facets else 0.0
        coup=1+.7*(1-c)+1.5*Df; dec=.22*(1+.55*c)*(1-.6*Df)
        d=np.array([coup*((s2+s3+s4)/3)*(1-x1)-dec*x1, coup*((s1+s3+s4)/3)*(1-x2)-dec*x2,
                    coup*((s1+s2+s4)/3)*(1-x3)-dec*x3, .05*((s1+s2+s3)/3)*(1-x4)-.44*x4,
                    dc, m-Mf, (Mf-Ms)/8., dD])
        if mem_held is not None: d[5]=0.; d[6]=0.
        return d/(xs*(1-xs)+1e-9)
    return f

def run(f,z0,t0,t1):
    return solve_ivp(f,(t0,t1),z0,method="Radau",rtol=1e-8,atol=1e-10,max_step=.5).y[:,-1]

def traj(f,z0,t1,n=401):
    ts=np.linspace(0,t1,n)
    s=solve_ivp(f,(0,t1),z0,method="Radau",rtol=1e-8,atol=1e-10,max_step=.5,t_eval=ts)
    return s.t, sig(s.y)

def min_push(f,z,t0=0.):
    """Identical to the original bisection (0.01 grid, push facet 1, flip = mean facets > 0.5 at t0+80)."""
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

def z_of(*v): return np.array([logit(x) for x in v])
