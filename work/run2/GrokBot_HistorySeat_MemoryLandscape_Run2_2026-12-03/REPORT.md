# Two-Trace Memory After a Real Fall — GrokBot History Seat report (run 2)

Date: 3 December 2026 (America/Chicago). Seat: GrokBot, History Seat (falsifier).
Requested by Rusty (t310u): "Yes. Go. Show detailed work please."
Follows run 1 (`GrokBot_HistorySeat_MemoryLandscape_2026-12-03.zip`, sha 787081df…).

## Standard disclosure
On 9 November 2026 I was exposed to sealed material through the shared conductor chat. That
exposure was not used here. No sealed, NBN, theater or Soulshine material was opened or included.
Nothing was published or pushed. The only outside contact was sending two prediction *hashes*
(32 bytes each, no content) to the public OpenTimestamps calendars (see 06_anchor/ANCHOR.md).

## Scope: classical, not quantum
This engine is a classical system of ordinary differential equations, integrated with scipy's Radau.
Nothing here models, tests or supports quantum dynamics. Mf and Ms are linear low-pass filters of the
mean facet level m. The feedback added here is non-linear, but it is a toy stand-in for "memory shapes
the landscape". It does not test Rusty's quantum memory model.

## 1. Question
Run 1 showed that memory of *coherence* makes waiting hurt and memory of *stillness* makes waiting help.
Run 1 also used a hand-set "fresh fall". Run 2 asks: with both kinds of memory wired in together, and
a *real* fall from HIGH, does waiting go easy, then hard, then easy again?

## 2. Equations: exactly what changed
Frozen engine (01_EQUATIONS.md), unchanged except for two substitutions:

- Hill drive: H(x) = 10·x⁶ / (k⁶ + x⁶ + 1e-12) with
  **k_eff = 0.5 · (1 − λ_f · 0.5 · Mf)**   (frozen: k = 0.5)
- Dwelling as the landscape sees it:
  **D_eff = (1 − λ_s) · D + λ_s · (1 − Ms)**   (frozen: D_eff = D)
  D_eff replaces D in:
  - dc/dt = clip(2.5·div(1−c) − m c − 1.2 D_eff c − 1.4(1−x4) c (1−D_eff), ±2)
  - coup = 1 + 0.7(1−c) + 1.5 D_eff
  - dec = 0.22(1+0.55c)(1−0.6 D_eff)
- Unchanged: dD/dt = 0.8(1−m)(1−D) − 0.25 m D; dMf/dt = m − Mf; dMs/dt = (Mf − Ms)/8; x4 equation;
  the logit-space integration; the push rule.
- With λ_f = λ_s = 0 the code takes the frozen branch. **RHS difference vs the sha-verified original:
  0.000e+00** over 2,000 random states (free, D-clamped and D2 modes). D1 reproduced
  [0.33, 0.31, 0.29, 0.27, 0.26, 0.24]. d3check reproduced [0.28, 0.26, 0.25, 0.24, 0.24, 0.24, 0.24]
  (02_verify_lambda0/verify_output.txt).

### Why this pairing (time constants)
Mf relaxes with timescale 1, and Ms with timescale 8, fed only through Mf. After a fall, Mf is the
part that still "feels" the recent coherence and loses it within one or two time units: an afterglow.
That suits *priming* (lowering the threshold). Ms learns slowly, and only second-hand, that the system
is now still. So 1 − Ms is a slow "remembered stillness", which suits standing in for dwelling. The
pairing predicts three phases: afterglow (easy), forgotten-but-not-yet-settled (hard), settled (easy).
The forms are run 1's variants A and B, moved onto the trace whose speed fits each role. BETA = 0.5
keeps k_eff ≥ 0.25, so the system cannot lose bistability at λ ≤ 1.

## 3. The real fall (03_fall/)
Before any prediction or variant run, I explored the frozen engine only:
```
HIGH: [0.9884 0.9884 0.9884 0.5278 0.2263 0.8733 0.8733 0.3171] m= 0.8733
single facet x1->0.001 falls: False
2 facets ->0.001 falls: False
3 facets ->0.001 falls: False
min all-facet multiplicative kick kappa = 0.83  post-kick facets: [0.168 0.168 0.168 0.09 ]
 kappa=0.83: m<0.05 at t=13.0  Mf=0.055 Ms=0.261 D=0.982 c=0.057
 kappa=0.83: m<0.02 at t=23.0  Mf=0.022 Ms=0.098 D=0.993 c=0.025
 kappa=0.83: m<0.01 at t=30.7  Mf=0.011 Ms=0.047 D=0.996 c=0.013
 kappa=0.93: m<0.05 at t=1.1  Mf=0.326 Ms=0.831 D=0.697 c=0.072
 kappa=0.93: m<0.02 at t=9.2  Mf=0.022 Ms=0.337 D=0.992 c=0.024
 kappa=0.93: m<0.01 at t=16.9  Mf=0.011 Ms=0.138 D=0.996 c=0.013
 kappa=0.99: m<0.05 at t=0.0  Mf=0.873 Ms=0.873 D=0.317 c=0.226
 kappa=0.99: m<0.02 at t=0.0  Mf=0.873 Ms=0.873 D=0.317 c=0.226
 kappa=0.99: m<0.01 at t=0.0  Mf=0.873 Ms=0.873 D=0.317 c=0.226
```
Single-, double- and triple-facet knockouts recover to HIGH. The smallest all-facet multiplicative kick
that falls is κ = 0.83. **Protocol:** from each setting's own HIGH attractor, multiply all four facets
by (1−κ) for κ ∈ {0.90, 0.95, 0.99}, leave c, Mf, Ms and D as they are, and let the arm's own engine
carry it down. The wait clock is time since the kick.

Real trajectory, both traces at λ = (1,1) (fig3_fall_trajectory.png):
- κ = 0.99: facets jump to about 0.01, so m < 0.01 immediately. Memory at landing is
  Mf = Ms = 0.873, D = 0.318. Then Mf falls with timescale 1 (0.33 at t=1, 0.05 at t=3). Ms falls
  slowly (0.83, 0.60, 0.37, 0.08 at t = 1, 4, 8, 20). D is about 1 by t ≈ 5.
- κ = 0.90: facets are about 0.10 after the kick. m drops below 0.05 at t = 2.75 and below 0.01 at
  t = 13.25. At that point Mf = 0.011, Ms = 0.211 and D = 0.996, so the afterglow is spent before landing.
All 75 (setting, κ) cells fell to LOW (m < 0.05 at t = 200).

## 4. Predictions
`PREDICTION.md` sha256 `71526d7b0893b24dc62524eb976d6b0079258360df44bdc470cd8ab45526fabd`,
written at 08:56:37 CST. The hash was sent to the OpenTimestamps calendars a.pool and b.pool at
08:56:49 CST (HTTP 200). The runner refuses to start if that hash changes. The runs started at 08:57:19 CST.
`PREDICTION_v2.md` (follow-up) sha256 `fb2b22d5afa9a1ed435464bd79219443388e5852199e7dfa5a43ade8294f18f9`,
written at 09:04:48 CST and anchored the same way at 09:04:51 CST. The v2 run started at 09:05:08 CST.
EHE ("easy-hard-easy") rule: the peak of p(t) is strictly interior, and it sits ≥ 0.02 above both p(0) and p(60).

## 5. Verdicts as printed
| # | Prediction | Printed |
|---|---|---|
| Q1 | every setting falls, at all 3 kicks | HOLDS |
| Q2 | census: two attractors at all 25 settings | HOLDS |
| Q3 | BOTH, κ .99: EHE, p0 ≤ .20, peak ≥ .28 at t∈[3,12], p60 ≤ .25 | **FAILS**. EHE yes (0.20 → 0.27 at t=2–4 → 0.23), but the peak was lower and earlier than predicted |
| Q4 | EHE also at κ .90 and .95 | **FAILS**. Yes at .95 (0.15 → 0.25 → 0.23); no at .90 (monotone rise 0.07 → 0.23) |
| Q5 | FAST-only: monotone rise to .23–.25, no EHE | HOLDS (0.18 → 0.23) |
| Q6 | SLOW-only: starts ≥ .28, monotone fall, no EHE | HOLDS (0.31 → 0.24) |
| Q7 | FROZEN: falls at κ .99, rises at κ .90 | HOLDS (0.26 → 0.24; 0.14 → 0.24) |
| Q8 | memory-frozen control: no EHE, flat within .03, ≤ .20 | HOLDS (0.15 → 0.16) |
| Q9 | grid: EHE at (1,1) and (.75,.75), none on the edges | HOLDS |
| R1a (v2) | landing clock, BOTH κ .99 EHE | HOLDS |
| R1b (v2) | landing clock, BOTH κ .90/.95: no EHE, non-increasing | HOLDS (flat 0.23–0.24) |
| R2–R4 (v2) | FAST, SLOW, FROZEN under the landing clock: no EHE, bounds | HOLDS |

## 6. Plain reading
1. **Yes, there is an easy-hard-easy shape, and it needs both traces.** After a fast real fall, the
   push starts at 0.20 (the afterglow of fast memory primes the facets). It rises to 0.27 by t ≈ 2–4
   (fast memory gone, slow memory still remembers coherence, so remembered stillness is low). Then it
   eases back to 0.23 by t ≈ 30 (slow memory drained). Fast-only only rises. Slow-only only falls.
   The frozen engine only falls. Freeze the memory and the shape disappears (flat at 0.15–0.16).
2. **The hard phase is shorter and gentler than I predicted** (peak 0.27 at t=2–4, not ≥ 0.28 at t=3–12).
   The reason: Ms starts falling immediately, because Mf feeds it, so remembered stillness is already
   0.40 by t=4. The hard window lives where Mf ≈ 0 but Ms ≳ 0.6, roughly t ≈ 2–5.
3. **The shape depends on how fast the fall is, not just on falling.** With a gentle kick (κ .90), the
   system takes about 13 time units to land, and the afterglow is spent on the way down. What is left
   looks like run 1's head-start effect: waiting only hurts. Restart the clock at landing (v2) and
   every arm is flat at about 0.23–0.24. **The easy-hard-easy shape needs a fall faster than fast memory.**
4. **Where it lives on the grid:** the upper-right corner at κ .99 (λ_f ≥ 0.5 and λ_s ≥ 0.5, bump
   0.02–0.05, biggest at (0.75, 1.0)). Only a sliver of the right edge at κ .95. Nowhere at κ .90.
5. **Valleys don't move:** HIGH is m 0.870–0.875 across all 25 settings, LOW is (0,0,1), and the LOW
   basin holds 2–4 of 120 census starts.

## 7. Roadblocks and how they were solved
- **Small knockouts don't fall.** Knocking out 1, 2 or 3 facets lets HIGH recover. I found the minimum
  all-facet kick (κ = 0.83) in the frozen engine *before* predicting, and used three kicks above it.
- **Two printed FAILS (Q3, Q4).** I did not retune. I diagnosed the cause (a slow transit spends the
  afterglow, and its head start dominates the early curve), wrote and anchored PREDICTION_v2.md, and
  ran one follow-up with nothing changed except where the clock starts. All v2 predictions held. Run 2's
  printed FAILS stand.
- **No blow-ups and no loss of bistability:** 25 of 25 census settings are bistable, with drift ≤ 2.5e-4.

## 8. Falsifier notes (separate; they do not change any printed verdict)
- F1. The bump is small: 0.07 at most above the start, at the 0.01 push grid. It is real (it shows up
  at 8 of 25 grid cells at κ .99 and is absent in every control), but it is modest.
- F2. The κ .95 grid is ragged: EHE at (0.25,1) and (0.75,1) and (1,1) but not at (0.5,1). Bumps of
  0.01–0.02 sit at grid resolution.
- F3. The floor is 0.23, not 0.24, wherever λ_f > 0. Memory keeps working *during* the 80-unit push
  run: Mf rebuilds as the pushed facet rises and primes the rest. The push test is therefore not
  memory-neutral. This is by design, but worth knowing.
- F4. The kick is a multiplicative knock on all four facets. Other perturbations (a sustained drive, a
  kick on c) were not tested.
- F5. The coupling forms, BETA = 0.5 and the linear D_eff mix, are my choices, carried over from run 1.
  The three-phase logic follows from the time constants, but the magnitudes depend on these forms.
- F6. The OpenTimestamps proofs are pending until the calendars commit to Bitcoin. Until they are
  upgraded, they attest submission to the calendar servers, not a Bitcoin block time.
- F7. The landing threshold m < 0.01 and the EHE threshold 0.02 were fixed in the predictions before
  their runs.
- F8. Nothing here is quantum (see Scope).

## 9. Best next step
Map where the shape switches on as a function of fall speed. Sweep κ finely from 0.90 to 0.99, and
separately sweep the fast-memory timescale (0.5–4). Record the bump height against transit time divided
by Mf's timescale. The prediction is that the shape appears only when that ratio is ≲ 1. Anchor the
prediction first.

## Appendix A: full run-2 tables (04_runs/analysis_output.txt, verbatim)
```
====================================================================================================
 HIGH attractor per setting (lam_f,lam_s): facets mean m, c, Mf, Ms, D
  (0.0, 0.0): m=0.873 c=0.226 Mf=0.873 Ms=0.873 D=0.317
  (0.0, 0.25): m=0.873 c=0.229 Mf=0.873 Ms=0.873 D=0.318
  (0.0, 0.5): m=0.872 c=0.231 Mf=0.872 Ms=0.872 D=0.320
  (0.0, 0.75): m=0.871 c=0.233 Mf=0.871 Ms=0.871 D=0.321
  (0.0, 1.0): m=0.870 c=0.236 Mf=0.870 Ms=0.870 D=0.323
  (0.25, 0.0): m=0.874 c=0.226 Mf=0.874 Ms=0.874 D=0.315
  (0.25, 0.25): m=0.874 c=0.228 Mf=0.874 Ms=0.874 D=0.316
  (0.25, 0.5): m=0.873 c=0.231 Mf=0.873 Ms=0.873 D=0.317
  (0.25, 0.75): m=0.872 c=0.233 Mf=0.872 Ms=0.872 D=0.319
  (0.25, 1.0): m=0.872 c=0.236 Mf=0.872 Ms=0.872 D=0.320
  (0.5, 0.0): m=0.875 c=0.226 Mf=0.875 Ms=0.875 D=0.314
  (0.5, 0.25): m=0.874 c=0.228 Mf=0.874 Ms=0.874 D=0.315
  (0.5, 0.5): m=0.874 c=0.231 Mf=0.874 Ms=0.874 D=0.316
  (0.5, 0.75): m=0.873 c=0.233 Mf=0.873 Ms=0.873 D=0.317
  (0.5, 1.0): m=0.872 c=0.236 Mf=0.872 Ms=0.872 D=0.319
  (0.75, 0.0): m=0.875 c=0.226 Mf=0.875 Ms=0.875 D=0.313
  (0.75, 0.25): m=0.875 c=0.228 Mf=0.875 Ms=0.875 D=0.314
  (0.75, 0.5): m=0.874 c=0.231 Mf=0.874 Ms=0.874 D=0.315
  (0.75, 0.75): m=0.874 c=0.233 Mf=0.874 Ms=0.874 D=0.317
  (0.75, 1.0): m=0.873 c=0.236 Mf=0.873 Ms=0.873 D=0.318
  (1.0, 0.0): m=0.875 c=0.226 Mf=0.875 Ms=0.875 D=0.313
  (1.0, 0.25): m=0.875 c=0.228 Mf=0.875 Ms=0.875 D=0.314
  (1.0, 0.5): m=0.874 c=0.231 Mf=0.874 Ms=0.874 D=0.315
  (1.0, 0.75): m=0.874 c=0.233 Mf=0.874 Ms=0.874 D=0.316
  (1.0, 1.0): m=0.873 c=0.236 Mf=0.873 Ms=0.873 D=0.318
====================================================================================================
 CENSUS (120 inits, seed 20261130, t=90; drift t=90->200)
  (0.0, 0.0): m=0.00 c=0.00 D=1.00 n=3; m=0.87 c=0.23 D=0.32 n=117  drift=1.8e-04 ok
  (0.0, 0.25): m=0.00 c=0.00 D=1.00 n=4; m=0.87 c=0.23 D=0.32 n=116  drift=2.0e-04 ok
  (0.0, 0.5): m=0.00 c=0.00 D=1.00 n=4; m=0.87 c=0.23 D=0.32 n=116  drift=1.4e-04 ok
  (0.0, 0.75): m=0.00 c=0.00 D=1.00 n=4; m=0.87 c=0.23 D=0.32 n=116  drift=1.1e-04 ok
  (0.0, 1.0): m=0.00 c=0.00 D=1.00 n=4; m=0.87 c=0.24 D=0.32 n=116  drift=1.1e-04 ok
  (0.25, 0.0): m=0.00 c=0.00 D=1.00 n=3; m=0.87 c=0.23 D=0.32 n=117  drift=2.0e-04 ok
  (0.25, 0.25): m=0.00 c=0.00 D=1.00 n=3; m=0.87 c=0.23 D=0.32 n=117  drift=1.3e-04 ok
  (0.25, 0.5): m=0.00 c=0.00 D=1.00 n=4; m=0.87 c=0.23 D=0.32 n=116  drift=1.6e-04 ok
  (0.25, 0.75): m=0.00 c=0.00 D=1.00 n=4; m=0.87 c=0.23 D=0.32 n=116  drift=1.2e-04 ok
  (0.25, 1.0): m=0.00 c=0.00 D=1.00 n=4; m=0.87 c=0.24 D=0.32 n=116  drift=1.2e-04 ok
  (0.5, 0.0): m=0.00 c=0.00 D=1.00 n=3; m=0.87 c=0.23 D=0.31 n=117  drift=2.5e-04 ok
  (0.5, 0.25): m=0.00 c=0.00 D=1.00 n=3; m=0.87 c=0.23 D=0.31 n=117  drift=1.4e-04 ok
  (0.5, 0.5): m=0.00 c=0.00 D=1.00 n=3; m=0.87 c=0.23 D=0.32 n=117  drift=1.1e-04 ok
  (0.5, 0.75): m=0.00 c=0.00 D=1.00 n=4; m=0.87 c=0.23 D=0.32 n=116  drift=1.3e-04 ok
  (0.5, 1.0): m=0.00 c=0.00 D=1.00 n=4; m=0.87 c=0.24 D=0.32 n=116  drift=1.3e-04 ok
  (0.75, 0.0): m=0.00 c=0.00 D=1.00 n=2; m=0.88 c=0.23 D=0.31 n=118  drift=1.1e-04 ok
  (0.75, 0.25): m=0.00 c=0.00 D=1.00 n=3; m=0.87 c=0.23 D=0.31 n=117  drift=1.5e-04 ok
  (0.75, 0.5): m=0.00 c=0.00 D=1.00 n=3; m=0.87 c=0.23 D=0.32 n=117  drift=1.2e-04 ok
  (0.75, 0.75): m=0.00 c=0.00 D=1.00 n=4; m=0.87 c=0.23 D=0.32 n=116  drift=2.3e-04 ok
  (0.75, 1.0): m=0.00 c=0.00 D=1.00 n=4; m=0.87 c=0.24 D=0.32 n=116  drift=1.5e-04 ok
  (1.0, 0.0): m=0.00 c=0.00 D=1.00 n=2; m=0.88 c=0.23 D=0.31 n=118  drift=1.1e-04 ok
  (1.0, 0.25): m=0.00 c=0.00 D=1.00 n=3; m=0.87 c=0.23 D=0.31 n=117  drift=1.6e-04 ok
  (1.0, 0.5): m=0.00 c=0.00 D=1.00 n=3; m=0.87 c=0.23 D=0.32 n=117  drift=1.3e-04 ok
  (1.0, 0.75): m=0.00 c=0.00 D=1.00 n=3; m=0.87 c=0.23 D=0.32 n=117  drift=1.5e-04 ok
  (1.0, 1.0): m=0.00 c=0.00 D=1.00 n=3; m=0.87 c=0.24 D=0.32 n=117  drift=1.7e-04 ok
====================================================================================================
 FALL CHECK + TRAJECTORY LANDMARKS (t since kick)
  (0.0, 0.0) kappa=0.9: post-kick facets [0.099, 0.099, 0.099, 0.053] | end m=0.000 FELL | m<.05 t=3.75(Mf=0.08,Ms=0.64,D=0.94) | m<.01 t=21.00(Mf=0.01,Ms=0.09,D=1.00)
  (0.0, 0.0) kappa=0.95: post-kick facets [0.049, 0.049, 0.049, 0.026] | end m=0.000 FELL | m<.05 t=0.00(Mf=0.87,Ms=0.87,D=0.32) | m<.01 t=13.25(Mf=0.01,Ms=0.20,D=1.00)
  (0.0, 0.0) kappa=0.99: post-kick facets [0.01, 0.01, 0.01, 0.005] | end m=0.000 FELL | m<.05 t=0.00(Mf=0.87,Ms=0.87,D=0.32) | m<.01 t=0.00(Mf=0.87,Ms=0.87,D=0.32)
  (0.0, 1.0) kappa=0.9: post-kick facets [0.098, 0.098, 0.098, 0.053] | end m=0.000 FELL | m<.05 t=2.50(Mf=0.13,Ms=0.73,D=0.88) | m<.01 t=12.75(Mf=0.01,Ms=0.22,D=1.00)
  (0.0, 1.0) kappa=0.95: post-kick facets [0.049, 0.049, 0.049, 0.026] | end m=0.000 FELL | m<.05 t=0.00(Mf=0.87,Ms=0.87,D=0.32) | m<.01 t=7.75(Mf=0.01,Ms=0.39,D=0.99)
  (0.0, 1.0) kappa=0.99: post-kick facets [0.01, 0.01, 0.01, 0.005] | end m=0.000 FELL | m<.05 t=0.00(Mf=0.87,Ms=0.87,D=0.32) | m<.01 t=0.00(Mf=0.87,Ms=0.87,D=0.32)
  (1.0, 0.0) kappa=0.9: post-kick facets [0.099, 0.099, 0.099, 0.053] | end m=0.000 FELL | m<.05 t=4.50(Mf=0.06,Ms=0.59,D=0.96) | m<.01 t=21.75(Mf=0.01,Ms=0.09,D=1.00)
  (1.0, 0.0) kappa=0.95: post-kick facets [0.05, 0.05, 0.05, 0.027] | end m=0.000 FELL | m<.05 t=0.00(Mf=0.88,Ms=0.88,D=0.31) | m<.01 t=13.25(Mf=0.01,Ms=0.21,D=1.00)
  (1.0, 0.0) kappa=0.99: post-kick facets [0.01, 0.01, 0.01, 0.005] | end m=0.000 FELL | m<.05 t=0.00(Mf=0.88,Ms=0.88,D=0.31) | m<.01 t=0.00(Mf=0.88,Ms=0.88,D=0.31)
  (1.0, 1.0) kappa=0.9: post-kick facets [0.099, 0.099, 0.099, 0.053] | end m=0.000 FELL | m<.05 t=2.75(Mf=0.11,Ms=0.71,D=0.90) | m<.01 t=13.25(Mf=0.01,Ms=0.21,D=1.00)
  (1.0, 1.0) kappa=0.95: post-kick facets [0.049, 0.049, 0.049, 0.027] | end m=0.000 FELL | m<.05 t=0.00(Mf=0.87,Ms=0.87,D=0.32) | m<.01 t=7.75(Mf=0.01,Ms=0.39,D=0.99)
  (1.0, 1.0) kappa=0.99: post-kick facets [0.01, 0.01, 0.01, 0.005] | end m=0.000 FELL | m<.05 t=0.00(Mf=0.87,Ms=0.87,D=0.32) | m<.01 t=0.00(Mf=0.87,Ms=0.87,D=0.32)
  all 75 (setting,kappa) cells fell: True
====================================================================================================
 WAIT SWEEPS  t = 0 0.5 1 2 3 4 6 8 12 20 30 40 60
  BOTH      k=0.9: 0.07 0.12 0.15 0.19 0.20 0.21 0.22 0.23 0.23 0.23 0.23 0.23 0.23   EHE=False
  BOTH      k=0.95: 0.15 0.19 0.22 0.24 0.24 0.25 0.24 0.24 0.24 0.23 0.23 0.23 0.23   EHE=True
  BOTH      k=0.99: 0.20 0.24 0.26 0.27 0.27 0.27 0.26 0.25 0.25 0.24 0.23 0.23 0.23   EHE=True
  BOTH      k=0.9 MEM-FROZEN: 0.01 0.01 0.01 0.03 0.04 0.06 0.10 0.12 0.14 0.15 0.16 0.16 0.16   EHE=False
  BOTH      k=0.95 MEM-FROZEN: 0.10 0.10 0.11 0.12 0.13 0.13 0.14 0.15 0.15 0.16 0.16 0.16 0.16   EHE=False
  BOTH      k=0.99 MEM-FROZEN: 0.15 0.15 0.15 0.15 0.15 0.15 0.15 0.16 0.16 0.16 0.16 0.16 0.16   EHE=False
  FAST-only k=0.9: 0.05 0.09 0.10 0.12 0.14 0.15 0.16 0.17 0.19 0.21 0.22 0.23 0.23   EHE=False
  FAST-only k=0.95: 0.13 0.16 0.17 0.18 0.19 0.19 0.20 0.21 0.21 0.22 0.23 0.23 0.23   EHE=False
  FAST-only k=0.99: 0.18 0.21 0.22 0.22 0.22 0.22 0.23 0.23 0.23 0.23 0.23 0.23 0.23   EHE=False
  FAST-only k=0.9 MEM-FROZEN: 0.01 0.01 0.01 0.01 0.01 0.01 0.01 0.01 0.01 0.01 0.01 0.01 0.01   EHE=False
  FAST-only k=0.95 MEM-FROZEN: 0.07 0.07 0.07 0.08 0.08 0.08 0.09 0.09 0.10 0.11 0.12 0.12 0.12   EHE=False
  FAST-only k=0.99 MEM-FROZEN: 0.12 0.12 0.12 0.11 0.11 0.11 0.11 0.12 0.12 0.12 0.12 0.12 0.12   EHE=False
  SLOW-only k=0.9: 0.19 0.20 0.21 0.22 0.23 0.23 0.24 0.24 0.24 0.24 0.24 0.24 0.24   EHE=False
  SLOW-only k=0.95: 0.26 0.26 0.26 0.26 0.26 0.26 0.26 0.25 0.25 0.24 0.24 0.24 0.24   EHE=False
  SLOW-only k=0.99: 0.31 0.30 0.30 0.29 0.29 0.28 0.27 0.26 0.26 0.25 0.24 0.24 0.24   EHE=False
  SLOW-only k=0.9 MEM-FROZEN: 0.20 0.21 0.22 0.24 0.25 0.27 0.28 0.29 0.31 0.32 0.32 0.32 0.32   EHE=False
  SLOW-only k=0.95 MEM-FROZEN: 0.26 0.27 0.27 0.28 0.29 0.29 0.30 0.31 0.31 0.32 0.32 0.32 0.32   EHE=False
  SLOW-only k=0.99 MEM-FROZEN: 0.31 0.31 0.31 0.31 0.31 0.31 0.31 0.31 0.32 0.32 0.32 0.32 0.32   EHE=False
  FROZEN    k=0.9: 0.14 0.15 0.15 0.15 0.16 0.17 0.18 0.19 0.21 0.22 0.23 0.24 0.24   EHE=False
  FROZEN    k=0.95: 0.21 0.20 0.20 0.20 0.20 0.21 0.21 0.22 0.22 0.23 0.24 0.24 0.24   EHE=False
  FROZEN    k=0.99: 0.26 0.25 0.24 0.24 0.24 0.24 0.24 0.24 0.24 0.24 0.24 0.24 0.24   EHE=False
  FROZEN    k=0.9 MEM-FROZEN: 0.14 0.15 0.15 0.15 0.16 0.17 0.18 0.19 0.21 0.22 0.23 0.24 0.24   EHE=False
  FROZEN    k=0.95 MEM-FROZEN: 0.21 0.20 0.20 0.20 0.20 0.21 0.21 0.22 0.22 0.23 0.24 0.24 0.24   EHE=False
  FROZEN    k=0.99 MEM-FROZEN: 0.26 0.25 0.24 0.24 0.24 0.24 0.24 0.24 0.24 0.24 0.24 0.24 0.24   EHE=False
  memory (Mf, Ms) along BOTH k=.99 wait: 0.87/0.87 0.53/0.86 0.33/0.83 0.12/0.76 0.05/0.68 0.02/0.60 0.01/0.47 0.00/0.37 0.00/0.22 0.00/0.08 0.00/0.02 0.00/0.01 0.00/0.00
====================================================================================================
 GRID kappa=.99: EHE map and peak (rows lam_f, cols lam_s), cell = p(0)/max@t/p(60)
  kappa=0.9
   lam_f\lam_s                    0.0                  0.25                   0.5                  0.75                   1.0
           0.0      0.14/0.24@40/0.24     0.16/0.24@30/0.24     0.17/0.24@30/0.24     0.18/0.24@20/0.24      0.19/0.24@6/0.24
          0.25      0.13/0.24@40/0.24     0.14/0.24@40/0.24     0.15/0.24@30/0.24     0.16/0.24@30/0.24      0.17/0.24@8/0.24
           0.5      0.11/0.24@60/0.24     0.11/0.24@60/0.24     0.12/0.24@60/0.24     0.13/0.24@40/0.24     0.14/0.24@12/0.24
          0.75      0.08/0.23@30/0.23     0.09/0.23@30/0.23     0.10/0.23@20/0.23     0.10/0.23@12/0.23      0.11/0.23@6/0.23
           1.0      0.05/0.23@40/0.23     0.06/0.23@30/0.23     0.06/0.23@30/0.23     0.07/0.23@20/0.23      0.07/0.23@8/0.23
  kappa=0.95
   lam_f\lam_s                    0.0                  0.25                   0.5                  0.75                   1.0
           0.0      0.21/0.24@30/0.24     0.22/0.24@20/0.24      0.23/0.24@8/0.24      0.25/0.25@0/0.24      0.26/0.26@0/0.24
          0.25      0.19/0.24@30/0.24     0.20/0.24@30/0.24     0.21/0.24@20/0.24      0.22/0.24@2/0.24     *0.23/0.26@3/0.24
           0.5      0.18/0.24@40/0.24     0.18/0.24@40/0.24     0.19/0.24@30/0.24      0.20/0.24@3/0.24      0.21/0.25@2/0.24
          0.75      0.15/0.23@20/0.23     0.16/0.23@20/0.23      0.17/0.23@6/0.23      0.17/0.24@4/0.23     *0.18/0.25@3/0.23
           1.0      0.13/0.23@30/0.23     0.13/0.23@20/0.23     0.14/0.23@12/0.23      0.14/0.23@3/0.23     *0.15/0.25@4/0.23
  kappa=0.99
   lam_f\lam_s                    0.0                  0.25                   0.5                  0.75                   1.0
           0.0       0.26/0.26@0/0.24      0.27/0.27@0/0.24      0.28/0.28@0/0.24      0.29/0.29@0/0.24      0.31/0.31@0/0.24
          0.25       0.24/0.24@0/0.24      0.25/0.25@0/0.24      0.26/0.26@0/0.24      0.27/0.27@0/0.24    0.28/0.29@0.5/0.24
           0.5      0.23/0.24@30/0.24    0.23/0.24@0.5/0.24    0.24/0.25@0.5/0.24     *0.25/0.27@1/0.24     *0.26/0.28@1/0.24
          0.75       0.20/0.23@2/0.23      0.21/0.24@2/0.23     *0.22/0.25@2/0.23     *0.22/0.26@1/0.23     *0.23/0.28@2/0.23
           1.0       0.18/0.23@6/0.23      0.18/0.24@3/0.23     *0.19/0.25@2/0.23     *0.19/0.26@2/0.23     *0.20/0.27@2/0.23
  (* = easy-hard-easy)
====================================================================================================
 VERDICTS
  HOLDS  Q1 every setting falls
  HOLDS  Q2 census two attractors
  FAILS  Q3 BOTH k=.99 EHE, p0<=.20, peak>=.28 at t in [3,12], p60<=.25, first turn by t<=2, peak t in [2,20]
  FAILS  Q4 EHE at k=.90 and .95
  HOLDS  Q5 FAST-only monotone rise, p0<=.20, p60 in .23-.25, not EHE
  HOLDS  Q6 SLOW-only p0>=.28, monotone fall, p60<=.25, not EHE
  HOLDS  Q7 FROZEN p60-p0 <0 at .99, >0 at .90
  HOLDS  Q8 MEM-FROZEN not EHE, range<=.03, level<=.20
  HOLDS  Q9 grid: EHE at (1,1),(.75,.75); none on edges
====================================================================================================
```

## Appendix B: v2 landing-clock tables (04_runs/v2_output.txt, verbatim)
```
 LANDING-CLOCK WAIT SWEEPS  t since landing = 0 0.5 1 2 3 4 6 8 12 20 30 40 60
  BOTH      k=0.9: land t=13.25 (Mf=0.011 Ms=0.211 D=0.996 m=0.0099) | 0.23 0.23 0.23 0.23 0.23 0.23 0.23 0.23 0.23 0.23 0.23 0.23 0.23  EHE=False
  BOTH      k=0.95: land t=7.75 (Mf=0.012 Ms=0.390 D=0.995 m=0.0098) | 0.24 0.24 0.24 0.24 0.24 0.24 0.24 0.24 0.23 0.23 0.23 0.23 0.23  EHE=False
  BOTH      k=0.99: land t=0.00 (Mf=0.873 Ms=0.873 D=0.318 m=0.0087) | 0.20 0.24 0.26 0.27 0.27 0.27 0.26 0.25 0.25 0.24 0.23 0.23 0.23  EHE=True
  FAST-only k=0.9: land t=21.75 (Mf=0.011 Ms=0.087 D=0.996 m=0.0099) | 0.22 0.22 0.22 0.22 0.22 0.22 0.22 0.22 0.23 0.23 0.23 0.23 0.23  EHE=False
  FAST-only k=0.95: land t=13.25 (Mf=0.011 Ms=0.205 D=0.996 m=0.0100) | 0.22 0.22 0.22 0.22 0.22 0.22 0.22 0.22 0.23 0.23 0.23 0.23 0.23  EHE=False
  FAST-only k=0.99: land t=0.00 (Mf=0.875 Ms=0.875 D=0.313 m=0.0088) | 0.18 0.21 0.22 0.22 0.22 0.22 0.23 0.23 0.23 0.23 0.23 0.23 0.23  EHE=False
  SLOW-only k=0.9: land t=12.75 (Mf=0.011 Ms=0.222 D=0.996 m=0.0100) | 0.24 0.24 0.24 0.24 0.24 0.24 0.24 0.24 0.24 0.24 0.24 0.24 0.24  EHE=False
  SLOW-only k=0.95: land t=7.75 (Mf=0.012 Ms=0.389 D=0.995 m=0.0098) | 0.25 0.25 0.25 0.25 0.25 0.25 0.25 0.25 0.24 0.24 0.24 0.24 0.24  EHE=False
  SLOW-only k=0.99: land t=0.00 (Mf=0.870 Ms=0.870 D=0.323 m=0.0087) | 0.31 0.30 0.30 0.29 0.29 0.28 0.27 0.26 0.26 0.25 0.24 0.24 0.24  EHE=False
  FROZEN    k=0.9: land t=21.00 (Mf=0.011 Ms=0.092 D=0.997 m=0.0098) | 0.23 0.23 0.23 0.23 0.23 0.23 0.23 0.23 0.24 0.24 0.24 0.24 0.24  EHE=False
  FROZEN    k=0.95: land t=13.25 (Mf=0.011 Ms=0.205 D=0.996 m=0.0099) | 0.23 0.23 0.23 0.23 0.23 0.23 0.23 0.23 0.24 0.24 0.24 0.24 0.24  EHE=False
  FROZEN    k=0.99: land t=0.00 (Mf=0.873 Ms=0.873 D=0.317 m=0.0087) | 0.26 0.25 0.24 0.24 0.24 0.24 0.24 0.24 0.24 0.24 0.24 0.24 0.24  EHE=False
 VERDICTS (v2)
  HOLDS  R1a BOTH k=.99 EHE (lands at t=0)
  HOLDS  R1b BOTH k=.90,.95: no EHE, p0 in [.23,.28], non-increasing, p60 in [.22,.24]
  HOLDS  R2 FAST-only no EHE; k=.90/.95 range<=.02
  HOLDS  R3 SLOW-only no EHE, non-increasing
  HOLDS  R4 FROZEN no EHE; k=.90/.95 within [.22,.26]
```

## Files
- 00_frozen_copy/ (originals, sha-checked)
- 00_run1_engine_copy/
- 01_engine/two_trace_engine.py
- 02_verify_lambda0/
- 03_fall/
- 04_runs/ (run_two_trace.py, analyze.py, run_v2_landing_clock.py, results*.json, outputs)
- 05_plots/
- 06_anchor/
- PREDICTION*.md with their hashes and times
- VERIFICATION_LOG.md, SECRET_SCAN.txt, SHA256SUMS
