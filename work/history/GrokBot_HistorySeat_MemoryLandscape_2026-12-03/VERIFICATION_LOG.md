# VERIFICATION LOG — Memory-Landscape, 3 Dec 2026 (times CST, box clock)

Environment: Python 3.13.5, numpy 2.5.5, scipy 1.18.1, matplotlib 3.11.2

07:54:57  Copied frozen originals into 00_frozen_copy/. sha256 identical to the sources:
          99996ee0....py 8f1dee18...; attractor_structure_test.py aad5835c...; engine_rebuild.py 81ab9dd3...; 01_EQUATIONS.md 1e2c4634...
          The originals in /workspace/engine-rebuild-2026-11-30/ were not modified.
07:55     02_verify_lambda0/verify_lambda0.py: RHS diff 0.000e+00 in all 5 modes; D1 MATCH (A,B); d3check arm A MATCH. HOLDS. Wall 39.5 s.
07:56:29  PREDICTION.md written. sha256 1ddd859407e55ebf28deda3e742b765b99e2b128da65f190c256fa1a44669aaf. No lam>0 run before this.
07:56:56  03_runs/run_memory_landscape.py started (asserts the prediction hash). 412 tasks, 8 processes, exit 0, wall 2m31s, stderr held only the timing.
07:59:56  03_runs/analyze.py -> analysis_output.txt. 14 HOLDS, 1 FAILS (P4A, see REPORT F1). Verdicts were not edited.
08:00     04_plots/make_plots.py -> fig1, fig2.
Determinism: Radau with fixed tolerances; the census uses seed 20261130 (same as the 30 Nov census).
Secret scan: see SECRET_SCAN.txt (run on the folder and on the final zip, including nested archives).
Nothing published or pushed.
