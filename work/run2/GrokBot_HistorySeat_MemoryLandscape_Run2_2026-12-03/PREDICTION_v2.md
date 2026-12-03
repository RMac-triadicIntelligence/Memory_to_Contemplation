# PREDICTION v2 — landing clock (written after run 2 printed Q3 and Q4 FAILS, before this follow-up ran)

Why v2: run 2's printed verdicts stand (Q3 FAILS, Q4 FAILS). The easy-hard-easy (EHE) shape appeared at
kappa .99 and .95 but not at .90, peaking at 0.27 around t=2-4, earlier and lower than predicted.
Diagnosis: at kappa=.90 the kick leaves facets at ~0.10 and the fall takes ~3 units to reach m<.05
(~13 to reach m<.01), longer than fast memory's timescale (1). By the time the system has really landed,
the afterglow is spent, and the transit's head start (run 1: >0.03 makes waiting hurt) dominates the
early curve. The "easy" phase therefore needs a fall faster than the fast memory.
Test (no retuning; same engine, gains, kicks, push rule): restart the wait clock at LANDING, defined
as the first trajectory time (0.25 grid) with m < 0.01, and run the same 13-point sweep from that state.

R1 BOTH (1,1): kappa .99 lands at t=0 -> identical to run 2 (EHE). kappa .95 and .90: NO EHE; p(0) in
   [0.23, 0.28]; non-increasing within 0.01 to p(60) in [0.22, 0.24].
R2 FAST-only (1,0): no EHE at any kappa; under the landing clock kappa .90/.95 range <= 0.02.
R3 SLOW-only (0,1): no EHE; non-increasing within 0.01.
R4 FROZEN (0,0): no EHE; within [0.22, 0.26] throughout for kappa .90/.95.
Falsified if EHE appears for (1,1) at kappa .90 or .95 under the landing clock, or any other bound above fails.
Interpretation if it holds: EHE is a property of a FAST fall (faster than fast memory), not of falling as such.
