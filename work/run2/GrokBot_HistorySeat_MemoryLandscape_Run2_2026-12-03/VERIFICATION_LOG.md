# VERIFICATION LOG — Memory-Landscape run 2, 3 Dec 2026 (times CST, box clock)
Environment: Python 3.13.5, numpy 2.5.5, scipy 1.18.1, matplotlib 3.11.2

08:53     Copied frozen originals (00_frozen_copy/) and the run-1 engine (00_run1_engine_copy/, sha 2c7a56dd...). Sources unmodified.
08:54     01_engine/two_trace_engine.py written (two documented substitutions; frozen branch when both gains are 0).
08:55     02_verify_lambda0: RHS diff 0.000e+00 (5 modes; the free_B/clamp0.5_B rows are duplicates kept from the run-1 script). D1 MATCH, d3check MATCH. Wall 25.5 s.
08:55     03_fall/explore_frozen_fall.py (frozen engine ONLY): HIGH located; 1/2/3-facet knockouts recover; min all-facet kick 0.83.
08:56:37  PREDICTION.md written. sha256 71526d7b0893b24dc62524eb976d6b0079258360df44bdc470cd8ab45526fabd
08:56:49  Hash sent to the a.pool and b.pool OpenTimestamps calendars, HTTP 200 (06_anchor/). Hash only.
08:57:19  04_runs/run_two_trace.py started (asserts the prediction hash). 1,232 tasks, exit 0, wall 6m32s (ended 09:03:51).
09:04     analyze.py -> analysis_output.txt: Q3 FAILS, Q4 FAILS, others HOLD. Verdicts not edited.
09:04:48  PREDICTION_v2.md written after the diagnosis. sha256 fb2b22d5afa9a1ed435464bd79219443388e5852199e7dfa5a43ade8294f18f9. Anchored 09:04:51 (HTTP 200 both).
09:05:08  run_v2_landing_clock.py (asserts the v2 hash; reuses run-2 fall trajectories; same engine and push rule). 156 pushes, exit 0, wall 44 s. All R checks HOLD.
09:06     05_plots/make_plots.py -> fig1, fig2, fig3 (heatmap titles shortened once for legibility; data unchanged).
Determinism: Radau with fixed tolerances; census seed 20261130.
Nothing published or pushed.
