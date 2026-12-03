#!/usr/bin/env python3
"""lam_f=lam_s=0 check (adapted from run 1 verify_lambda0.py): RHS vs the sha-verified original make_f, then D1 and d3check arm A numbers."""
import hashlib, sys, types
from pathlib import Path
import numpy as np
HERE=Path(__file__).resolve().parent; ROOT=HERE.parent
sys.path.insert(0,str(ROOT/"01_engine")); import two_trace_engine as me
ORIG=ROOT/"00_frozen_copy"/"99996ee0ecf454ba9a4131bf3fa1c1a88b6f3b8fec9393e2a6c4aeb6be2cf29e.py"
data=ORIG.read_bytes(); sha=hashlib.sha256(data).hexdigest()
assert sha=="8f1dee187c242ece81f6a05e47ea997a1e6cdea5b14cdc8c2861e746617bed9e", sha
src=data.decode(); src=src[:src.find('\nprint("="*70)')]
mod=types.ModuleType("orig"); exec(compile(src,str(ORIG),"exec"),mod.__dict__)
print("original sha256:",sha)
rng=np.random.default_rng(20261203)
Z=[me.logit(rng.uniform(.001,.999,8)) for _ in range(2000)]
worst={}
for name,fo,fm in [("free",mod.make_f(),me.make_f(0.,0.)),("free_B",mod.make_f(),me.make_f(0.,0.)),
                   ("clamp0.5",mod.make_f(clamp=.5),me.make_f(0.,0.,D_held=.5)),
                   ("clamp0.5_B",mod.make_f(clamp=.5),me.make_f(0.,0.,D_held=.5)),
                   ("D2",mod.make_f(clamp=.5,d_in_facets=False),me.make_f(0.,0.,D_held=.5,d_in_facets=False))]:
    worst[name]=max(float(np.max(np.abs(fo(0,z)-fm(0,z)))) for z in Z)
    print(f"RHS max |diff| {name:12s} over 2000 states: {worst[name]:.3e}")
ok_rhs=all(v==0.0 for v in worst.values())
LOW=mod.LOW; Ds=(0.0,0.2,0.4,0.6,0.8,1.0)
D1_exp=[.33,.31,.29,.27,.26,.24]
for v in ("two-trace",):
    got=[me.min_push(me.make_f(0.,0.,D_held=d),LOW) for d in Ds]
    print(f"D1 lam=0 variant {v}: {got}  expected {D1_exp}  {'MATCH' if got==D1_exp else 'MISMATCH'}")
    ok_rhs = ok_rhs and got==D1_exp
zA=me.z_of(.001,.001,.001,.001,.001,.01,.01,.02); f=me.make_f(0.,0.)
A_exp=[.28,.26,.25,.24,.24,.24,.24]; got=[]
for t in (0.,1.,2.,4.,8.,20.,40.):
    z=me.run(f,zA,0,t) if t>0 else zA.copy(); got.append(me.min_push(f,z,t))
print(f"d3check arm A lam=0: {got} expected {A_exp} {'MATCH' if got==A_exp else 'MISMATCH'}")
ok_rhs = ok_rhs and got==A_exp
print("LAMBDA0 REPRODUCES FROZEN ENGINE:", "HOLDS" if ok_rhs else "FAILS")
