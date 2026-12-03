# Verify and replay

The archive opens into one directory, Memory_to_Contemplation. Commands below start there. Use a disposable copy for numerical replays: several original programs write their results back into the directories containing their code.

## Check integrity before replay

```sh
python verify_archive.py
python notes/check_evidence.py
```

The first command uses only the Python standard library. It checks the exact set of regular files and their SHA-256 against the outer manifest. The second uses NumPy, verifies the six exact component ZIPs against the expanded directories, checks original manifests and compares saved cross-seat results and learning-replay arrays. Its archive-time output is in integrity_audit.txt.

The ordinary Python environment for the ChatGPT runs used Python 3.12.16, NumPy 2.3.5, SciPy 1.17.0 and Matplotlib 3.10.8. GrokBot recorded Python 3.13.5, NumPy 2.5.5, SciPy 1.18.1 and Matplotlib 3.11.2. Source and numerical evidence are included; a Python runtime, dependency wheels and operating system are separate prerequisites. One BLAS thread per process matches the ChatGPT runs.

```sh
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
```

## 1 · First landscape replay

From the archive root on a disposable copy:

```sh
(cd work/replay && python 02_verify_lambda0/verify_lambda0.py > verify_output.txt && python 03_runs/run_memory_landscape.py > run_stdout.txt && python 03_runs/analyze.py > analysis_output.txt && python 04_plots/make_plots.py)
python work/replay/compare_replay.py work/history/GrokBot_HistorySeat_MemoryLandscape_2026-12-03 work/replay
```

The run reports 412 tasks. Compare to work/replay/comparison.txt. The actual historical run ran the verifier and grid concurrently. Sequential execution here uses the same inputs.

## 2 · Paired actual-fall experiment

```sh
(cd work/actual_fall && sha256sum -c INPUTS.sha256 && python actual_fall.py && python summarize.py)
```

Expect F1–F5 HOLDS and 42/42 in both boundary and persistence checks. The review originals, including its separate Python environment's raw results and image, are in work/grok_actual_review/.

## 3 · GrokBot two-trace grid, or the narrower cross-check

To rescore the supplied primary grid:

```sh
python work/run2/GrokBot_HistorySeat_MemoryLandscape_Run2_2026-12-03/04_runs/analyze.py
```

To repeat ChatGPT's full-gain cross-check or the exploratory fixed-budget probe:

```sh
python work/run2/check.py
python notes/fixed_budget_probe.py
```

The first reruns 78 thresholds and compares them to saved data under both clocks. The second re-runs the original 13-point +0.24 probe. Archive-time outputs are in run2_targeted_archive_rerun.txt and fixed_budget_archive_rerun.csv in this notes directory. fixed_budget_reference.csv extracts the separately computed six-room reference outcomes, which used the six-room HIGH preparation. The 13 binary outcomes agree.

To run all of GrokBot's source grid programs on a disposable copy:

```sh
(cd work/run2/GrokBot_HistorySeat_MemoryLandscape_Run2_2026-12-03 && python 02_verify_lambda0/verify_lambda0.py && python 03_fall/explore_frozen_fall.py && python 04_runs/run_two_trace.py && python 04_runs/analyze.py && python 04_runs/run_v2_landing_clock.py && python 05_plots/make_plots.py)
```

The primary analysis prints Q3 FAILS and Q4 FAILS. The landing-clock report prints five HOLDS. The follow-up uses the first grid's trajectories. The historical ChatGPT verification targeted the 78 full-gain thresholds and rescored the supplied full grid. GrokBot's own packet contains its full-grid outputs and its environment log.

## 4 · Six-member room, full pipeline

```sh
(cd work/six_room && sha256sum -c LOCK.sha256 && python physics.py && python room.py && python score.py)
```

For the second learning pass using the already computed physics input:

```sh
(cd work/six_check && python room.py && python score.py)
```

The second pass can run independently from its directory. It uses a copy of physics.json and its own runner, score script and outputs. work/six_room/DESIGN.md fixes the rule, seed schedule and evaluation checkpoints. work/six_room/README.md documents array dimensions and labels. Members' test decisions use 0 for acting now and 1 for waiting eight units. Live training receipts record only the chosen action, its outcome, and the index of the observed case. The physics input holds the full underlying cases.

## Provenance of the archive notes

START_HERE.md, these notes, the fixed-budget probe's archival script, the CSV extracts, the outer inventory and outer checksum verifier were written for this compilation. The conversation reading edition preserves the decisions and substantive replies with some layout and wording edits. All original technical reports, prediction files, verifier outputs and six exchanged packets retain their original bytes. The archive assembly repeated the 78-point and 13-point targeted checks and compared the saved learning arrays; the historical independent learning replay was already present.
