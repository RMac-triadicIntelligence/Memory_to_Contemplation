# PREDICTION — Memory-Landscape test, 3 Dec 2026 (written BEFORE any lam>0 run)

Seat: GrokBot, History Seat. Engine: 01_engine/memory_engine.py (lam=0 verified bit-exact
against the frozen original, see 02_verify_lambda0/). The engine is classical ODEs; nothing
here tests or claims anything quantum.
Disclosure: on 9 Nov 2026 I was exposed to sealed material via the shared conductor chat; not used here.

## Variants (both read slow memory Ms, timescale 8, which tracks mean facet level m)
- **A, "remembered coherence primes"**: Hill half-max k_eff = 0.5(1 - lam*0.5*Ms). Adds to D.
- **B, "remembered stillness stands in for D"**: Deff = (1-lam)D + lam(1-Ms) wherever D shapes
  the landscape (closure, coupling, decay). dD/dt unchanged. lam=1 = full substitution.

## Starts
- **EMPTY** (d3check arm A): facets .001, c .001, Mf=Ms=.01, D=.02 (no memory of coherence).
- **FRESH-FALL**: same but Mf=Ms=.87 (system just dropped from HIGH; memory still remembers HIGH).

## Predictions (lam in {0,.25,.5,.75,1}; push = min one-facet push, 0.01 grid)
P1 Attractors. Both variants keep exactly two attractors for all lam<=1. LOW stays at (0,0,1)
   (Ms->0 there). HIGH moves by <0.03 in m. In A, HIGH m rises or stays; in B, HIGH m falls
   or stays (Deff at HIGH ~ 1-0.87 = 0.13 < D* 0.317). Falsified if a basin disappears, a third
   attractor appears, or HIGH m moves >0.03.
P2 Held-memory sweep (Ms,Mf clamped at 0..1, D held at 0, lam=1):
   A: push FALLS as Ms rises, roughly 0.33 -> ~0.17-0.22 (threshold halved at Ms=1).
   B: push RISES with Ms (falls with remembered stillness 1-Ms) and reproduces D1 exactly:
      0.24 at Ms=0 ... 0.33 at Ms=1 (by construction Deff = 1-Ms; this is a wiring check, not news).
   Falsified (A) if push not monotone non-increasing in Ms or total drop < 0.05.
P3 Add vs substitute (held sweep repeated with D held at 1):
   A ADDS: at D=1 push still falls with Ms, ending below 0.24 (~0.12-0.16).
   B at lam=1 SUBSTITUTES: push independent of held D (same row for D=0 and D=1).
   Falsified (A) if D=1 row is flat in Ms; (B) if D=0 and D=1 rows differ at lam=1.
P4 Wait-time sweep, EMPTY start, free running:
   A: same as frozen (0.28 -> 0.24) within 0.01 at every lam (memory is empty, nothing to prime).
   B lam=1: flat at ~0.24 from t=0 (Deff ~0.99 at once). Trivial; predicted, flagged.
P5 Wait-time sweep, FRESH-FALL start, free running (the real test):
   A: waiting makes crossing HARDER. Push starts low (~0.15-0.22 at lam=1) and RISES toward
      0.24 by t=40 as memory fades. (Genesis-like direction, opposite to D.)
   B lam=1: waiting makes crossing EASIER but SLOWER than D: push starts ~0.31, still >=0.27
      at t=4 (frozen D is at 0.24 by t=4), reaches <=0.25 by t=40.
   Falsified (A) if push(t=40) < push(t=0); (B) if push(t=40) >= push(t=0), or if B already
   <=0.25 at t=4.
P6 D-frozen memory-only arm (D held 0 throughout, FRESH start):
   A: push rises with wait, from ~0.2 toward 0.33. B lam=1: falls ~0.31 -> 0.24, same as P5 B.
   B lam=0.5: falls ~0.32 -> ~0.28. Falsified if direction is opposite to stated.
P7 Memory-frozen control (Mf,Ms held at the FRESH value .87 during wait AND push):
   A: push falls with wait (D fills), offset below the frozen engine.
   B lam=1: FLAT (memory frozen, D has no role). B lam=0.5: falls by about half the frozen drop.
   Falsified if B lam=1 row varies by >0.01.
P8 Lam sweep: effects grow monotonically with lam in both variants (FRESH t=0 push and
   held-sweep range). Falsified if non-monotone by >0.01.

## Bonus head-start sweep (frozen engine, lam=0)
H1 Facets start at h in 0..0.10 (else EMPTY start). Wait helps (push falls t=0->40) at h=0
   and hurts at h=0.10. Predicted flip between h=0.03 and h=0.06.

## Roadblock rule
If a variant blows up, loses bistability or is trivial, the failed attempt stays in the
record, the change is documented and re-predicted in PREDICTION_v2.md before re-running.
A failed prediction is a valid result.
