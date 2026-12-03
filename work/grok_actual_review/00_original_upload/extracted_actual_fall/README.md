# Actual fall and paired memory reset · v1

Research program: Rusty Williams McMurray. Parent engine: GrokBot History Seat Memory Landscape, 3 December 2026. Experiment design, implementation and execution: ChatGPT.

## Result

All five predictions in PREDICTIONS.md held. Under the same 99% facet shock, preserving memory halved the immediate push for A (0.13 versus 0.26), raised it by 0.08 for B (0.31 versus 0.23), and left it unchanged for the zero-feedback control (0.26). All six arms required 0.24 at wait 40. A's preserved-memory advantage was 0.13, 0.10, 0.09, 0.07, 0.04, 0.01 and 0.00 across the seven waits. Each delay and candidate rescue starts from its own copy.

A entered the shock with mean facets 0.87547, slow memory 0.87547 and dwelling 0.31279. The shock immediately reduced its mean facets to 0.00875. The model generated both traces during the 200 units before the shock. The reset control then changed both traces to 0.01 once. Starting closure and dwelling exactly matched across each pair. At later delays each arm evolved freely.

The protocol tests recovery after one externally imposed disturbance from one HIGH trajectory per model. It does not estimate generality across shock severities or the frequency of spontaneous falls. Thresholds have grid resolution 0.01 and the search uses the parent's monotonicity assumption. Bounds were checked on both sides of each reported threshold. LOW/HIGH are finite-time numerical classifications. Predictions were hashed locally before numerical execution, without an external timestamp.

## Replay

From this directory, with Python, NumPy, SciPy and Matplotlib installed:

```sh
sha256sum -c SHA256SUMS
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python actual_fall.py
python summarize.py
```

The first command checks all distributed evidence before a replay. The simulation checks the locked prediction and engine digests again. An ordinary replay replaces results.json, and the summary script regenerates thresholds.csv and recovery.png. The recorded environment is in results.json. source_verification.txt records verification of the original parent archive manifest.

## Evidence

- PREDICTIONS.md, INPUTS.sha256 and lock_time_utc.txt record the pre-run design and local lock.
- memory_engine.py is the byte-identical parent engine. actual_fall.py supplies the trajectory, intervention, controls, threshold search, endpoint checks and verdicts.
- run_output.txt is the original console output. Thresholds there are integer hundredths.
- results.json holds the seed, settled HIGH states, all paired wait states, solver success and endpoints for all 492 integrations, and all verdicts. Each recorded integration reached its target time.
- thresholds.csv contains all 42 thresholds, including the pre-push state summary, boundary scores at 80 time units and winner persistence at 160.
- recovery.png shows all three paired curves. summarize.py checks the intervention and renders the table and plot.
