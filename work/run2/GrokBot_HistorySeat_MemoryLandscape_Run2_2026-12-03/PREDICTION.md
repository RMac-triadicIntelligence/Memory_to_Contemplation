# PREDICTION — Two-trace memory, real fall (run 2, 3 Dec 2026). Written BEFORE any lam>0 run.

Seat: GrokBot, History Seat. Engine 01_engine/two_trace_engine.py; lam_f=lam_s=0 verified bit-exact
(02_verify_lambda0/). Classical ODEs; nothing quantum is tested or claimed.
Disclosure: exposed to sealed material on 9 Nov 2026 via the shared conductor chat; not used here.

## What was already run before this file (frozen engine only, lam=0): 03_fall/explore_frozen_fall.py
HIGH = facets (.988,.988,.988,.528), c .226, Mf=Ms .873, D .317. Setting 1, 2 or 3 facets to .001 does
NOT fall (recovers). Minimum all-facet multiplicative kick that falls: kappa = 0.83.

## Protocol (fixed now)
- Kick: from HIGH, multiply all four facets by (1-kappa); all other coordinates unchanged.
  kappa in {0.90, 0.95, 0.99} (all above the frozen minimum 0.83). Primary: 0.99.
- Clock: t = time since the kick. Push at t in {0,.5,1,2,3,4,6,8,12,20,30,40,60}; each arm falls
  under its own dynamics (the arm's engine is the world). Push = original bisection (0.01 grid).
- Fall check: m < 0.05 at t=200 with no push; otherwise "no fall" is recorded for that cell.
- Arms are grid corners: both (lam_f=1,lam_s=1), fast-only (1,0), slow-only (0,1), frozen (0,0).
- Shape rule "easy-hard-easy" (EHE): argmax of p(t) is strictly interior AND
  max p - p(0) >= 0.02 AND max p - p(60) >= 0.02.

## Predictions
Q1 Falls: every grid setting falls at every kappa. Falsified by any "no fall".
Q2 Census: exactly two attractors at all 25 grid settings; LOW at (0,0,1); HIGH m within 0.03 of .873.
Q3 BOTH traces, kappa=.99: EHE. p(0) <= 0.20 (fast memory primes); peak >= 0.28 at t in [3,12]
   (fast memory gone, slow memory still says "coherent", so remembered stillness is low);
   p(60) <= 0.25 (slow memory drained). First turn (min -> rise) by t<=2.
   Falsified if not EHE, or peak time outside [2,20].
Q4 EHE also holds for kappa .90 and .95 (shape not sensitive to fall size). Falsified if either fails EHE.
Q5 FAST-only, kappa=.99: monotone rise (non-decreasing within 0.01), from p(0) <= 0.20 to 0.24 +-0.01
   at t=60. Not EHE. Falsified if EHE or p(60) outside .23-.25.
Q6 SLOW-only, kappa=.99: starts high (>= 0.28), monotone fall (non-increasing within 0.01) to <= 0.25
   by t=60. Not EHE.
Q7 FROZEN, kappa=.99: falls from ~0.29 to 0.24 by t<=8 (D fills from .317). kappa=.90: rises
   (head start ~0.10 > the 0.03 flip found in run 1). Neither EHE... for kappa=.90 frozen may still
   show an early dip; only the direction (p(60)-p(0) sign) is predicted: <0 at .99, >0 at .90.
Q8 MEMORY-FROZEN control (Mf,Ms held at post-kick .873 during wait and push, lam 1,1, kappa .99):
   not EHE; range over t <= 0.03; level <= 0.20.
Q9 Grid (5x5, kappa .99): EHE only where both lam_f >= 0.5 and lam_s >= 0.5; never on the
   lam_f=0 or lam_s=0 edges. Falsified by EHE on an edge, or no EHE at (0.5,0.5)-(1,1) corner cells
   other than ... specifically: falsified if (1,1) or (0.75,0.75) lacks EHE, or any edge cell has EHE.

## Why this pairing
Mf relaxes in ~1 time unit, Ms in ~8 and only through Mf. After a fall, Mf is the part that still
"feels" the recent coherence and loses it fast: an afterglow, so it suits priming. Ms is the part that
learns slowly that the system is now still, so 1-Ms suits standing in for dwelling. The pairing
predicts three phases: afterglow (easy), forgotten-but-not-yet-settled (hard), settled (easy).

## Roadblock rule
Failed attempts stay in the record; any change is re-predicted in PREDICTION_v2.md before re-running.
