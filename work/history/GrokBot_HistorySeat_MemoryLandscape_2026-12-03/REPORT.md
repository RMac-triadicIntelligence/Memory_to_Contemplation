# Memory-Landscape Test — GrokBot History Seat report

Date: 3 December 2026 (America/Chicago). Seat: GrokBot, History Seat (falsifier).
Requested by Rusty (t307u): "draw that up and run the tests ... on your own."

## Standard disclosure
On 9 November 2026 I was exposed to sealed material through the shared conductor chat. That
exposure was not used here. No sealed, NBN, theater or Soulshine material was opened or included.
Nothing in this packet was published or pushed.

## Scope, and what this is not
The engine is a classical system of ordinary differential equations. Nothing here models, tests or
supports any claim about quantum dynamics. The memory traces Mf and Ms in this engine are linear
low-pass filters of mean facet level m (timescales 1 and 8). The *feedback* added here is non-linear
(through the Hill threshold or the closure/coupling/decay terms), but this is not a test of Rusty's
non-linear quantum memory model. It tests one narrower question: if memory is wired into the
landscape, does it carry the crossing effect that dwelling D carries in the frozen engine?

## Setup
- Frozen originals copied read-only into `00_frozen_copy/` (sha-checked; originals untouched).
- `01_engine/memory_engine.py`: the frozen engine plus one gain `lam` and two variants, both reading slow memory Ms:
  - **A, remembered coherence primes**: Hill half-max k = 0.5(1 − lam·0.5·Ms). Acts alongside D.
  - **B, remembered stillness stands in for D**: Deff = (1−lam)·D + lam·(1−Ms) in closure, coupling and decay. dD/dt unchanged. At lam=1, memory fully replaces D.
- **lam=0 check (02_verify_lambda0/)**: RHS difference vs the sha-verified original = **0.000e+00** (bit-exact, 2,000 random states, free, clamped and D2 modes). D1 reproduced 0.33/0.31/0.29/0.27/0.26/0.24; d3check arm A reproduced 0.28/0.26/0.25/0.24/0.24/0.24/0.24. **HOLDS.**
- Prediction `PREDICTION.md` written and hashed before any lam>0 run: sha256 `1ddd859407e55ebf28deda3e742b765b99e2b128da65f190c256fa1a44669aaf`, 2026-12-03 07:56:29 CST (box clock). The runner refuses to start if that hash changes.
- Starts: EMPTY (the d3check start, memory ≈0.01) and FRESH-FALL (same, but Mf=Ms=0.87: the system just dropped from HIGH and still remembers it).
- Min push: the original bisection, one facet, 0.01 grid, flip = mean facets > 0.5 after 80 time units.

## Verdicts as printed (03_runs/analysis_output.txt)
| # | Prediction | Printed |
|---|---|---|
| P1 | Both attractors survive all lam ≤ 1; HIGH moves < 0.03 | HOLDS |
| P2A | A: held memory lowers push (≥0.05 drop) | HOLDS (0.33→0.14) |
| P2B | B: held-memory sweep reproduces D1 (wiring check) | HOLDS (0.24…0.33) |
| P3A | A adds to D (D=1 row still falls, ends < 0.24) | HOLDS (0.24→0.10) |
| P3B | B at lam=1 substitutes (D=0 and D=1 rows identical) | HOLDS |
| P4A | A, EMPTY start: same as frozen within 0.01 | **FAILS** (see F1) |
| P4B | B lam=1, EMPTY start: flat at 0.24 (trivial, predicted) | HOLDS |
| P5A | A, FRESH: waiting makes crossing HARDER | HOLDS (0.15→0.24) |
| P5B | B, FRESH: waiting EASIER but slower than D | HOLDS (0.31→0.29 at t=4→0.24 at t=40) |
| P6A | A memory-only arm (D held 0): push rises | HOLDS (0.17→0.33) |
| P6B | B memory-only arm: push falls (lam 1 and 0.5) | HOLDS (0.31→0.24; 0.32→0.28) |
| P7A | A memory-frozen: push falls with D | HOLDS (0.14→0.12) |
| P7B | B lam=1 memory-frozen: flat | HOLDS (0.32 flat) |
| P8 | Effects grow monotonically with lam | HOLDS |
| H1 | Head-start flip between 0.03 and 0.06 | HOLDS (neutral at 0.03, hurts from 0.04) |

## Key numbers
- Census (120 inits, seed 20261130): exactly two attractors at every lam in both variants. LOW stays (0,0,1). HIGH m 0.87 (A lam=1: 0.88). LOW basin count 1–4 of 120. Drift t=90→200 ≤ 2e-4.
- FRESH wait sweep, lam=1 (t = 0,1,2,4,8,20,40):
  - frozen (lam=0): 0.28 0.26 0.25 0.24 0.24 0.24 0.24
  - A free: 0.15 0.15 0.15 0.17 0.20 0.23 0.24; A memory-only: 0.17 0.18 0.19 0.22 0.26 0.31 0.33
  - B free: 0.31 0.31 0.30 0.29 0.27 0.25 0.24; B memory-only: identical; B memory frozen: 0.32 flat
- Lam sweep, FRESH t=0 push: A 0.28/0.25/0.21/0.18/0.15; B 0.28/0.29/0.30/0.30/0.31 (lam 0→1). All reach 0.24 at t=40.
- Head-start sweep (frozen engine): change in push t=0→40 is −0.04, −0.03, −0.02, 0.00, +0.01, +0.02, +0.03, +0.05, +0.06, +0.07, +0.09 for h = 0.00…0.10.

## Plain reading
1. Memory *can* carry the crossing effect. In B with D held at zero, memory alone lowers the push from 0.31 to 0.24, the same endpoint dwelling reaches. Freeze memory and the effect vanishes.
2. What memory remembers sets the direction. Remembering *stillness* (B) makes waiting help. Remembering *coherence* (A) makes waiting hurt: a fresh fall is easy to undo (0.15), and it gets harder as the memory fades (0.24, or 0.33 without D). That is the Genesis direction, now produced by memory instead of by sinking.
3. Memory is slow. B takes until t≈20–40 to do what D does by t=4, because Ms has timescale 8.
4. Memory moves the ridge, not the valleys. The attractors barely move. What changes is how high the crossing ridge is.
5. A adds to D; B (at lam=1) replaces D.
6. Bonus: a head start of about 0.03 is the tipping point. Below it, waiting helps; above it, waiting hurts. Between 0.02 and 0.06 the curve dips then rises: a short wait helps, a long wait hurts.

## Roadblocks and how they were handled
- **Trivial result, predicted in advance.** With the d3check EMPTY start, memory is already ≈0, so B at lam=1 is flat at 0.24 from t=0 (P4B). This was foreseen before running, and the FRESH-FALL start was built into the original prediction to give memory something to forget. No re-prediction was needed.
- **No blow-ups, no loss of bistability** at any lam ≤ 1. Variant A was capped by design (k never below 0.25 at lam ≤ 1). Larger lam in A would drive k toward 0 when Ms is high and could erase LOW. That was not run here.
- **One printed FAILS (P4A)** comes from my own check's float tolerance (see F1). It is reported as printed, and the check was not retuned.

## Falsifier notes (separate; they do not change any printed verdict)
- F1. P4A printed FAILS. The largest deviation is A lam=1, EMPTY, t=1: 0.25 vs frozen 0.26, exactly one 0.01 grid step. In floating point, 0.26−0.25 = 0.010000000000000009 > 0.01. Taken literally, the prose of P4 ("within 0.01") would hold. A small real effect is also present: EMPTY memory is 0.01, not 0, so k is lowered by 0.25%. The verdict stays FAILS as printed.
- F2. P2B and P3B are wiring checks by construction (Deff = 1−Ms at lam=1). They are not discoveries.
- F3. Both couplings (BETA_A = 0.5, the linear mix in B) are my design choices. Other couplings could give other magnitudes. The direction result (stillness-memory helps, coherence-memory hurts) follows from the sign of what Ms tracks, and I expect it to be robust, but it was tested only for these two forms.
- F4. The FRESH-FALL start is artificial: facets 0.001 and D 0.02 with memory 0.87 is not a point on a real trajectory falling from HIGH. A trajectory-consistent fall is the obvious next check.
- F5. The prediction timestamp comes from the box clock only. It was not anchored externally.
- F6. Mf feeds nothing in either variant. Only Ms was wired in.
- F7. Push resolution is 0.01. Differences of 0.01 are one grid step.
- F8. Nothing here is quantum. Memory in this engine is a classical linear filter of m.

## Best next step
A trajectory-consistent fall: kick HIGH down into LOW, then run the same wait sweep. Add a two-trace variant in which Mf remembers coherence and Ms remembers stillness, to see whether waiting gives a U-shaped curve (easy, then hard, then easy). Anchor that prediction publicly before running.
