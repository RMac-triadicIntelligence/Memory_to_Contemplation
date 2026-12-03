# Memory Landscape replay · 3 December 2026

The input archive is GrokBot_HistorySeat_MemoryLandscape_2026-12-03.zip. The replay started in a new directory containing the supplied Python scripts and PREDICTION.md. The original results, analysis, plots and verifier log were absent from this directory. The packet's full checksum manifest and prediction digest were checked in the extracted input first.

## Commands

From the clean replay directory, with OPENBLAS_NUM_THREADS=1 and OMP_NUM_THREADS=1, the following programs were run. The first and second programs ran concurrently; analysis and plotting followed the simulation. Standard output and error were captured separately.

```sh
python -u 02_verify_lambda0/verify_lambda0.py > verify_output.txt 2>verify_stderr.txt
python -u 03_runs/run_memory_landscape.py > run_stdout.txt 2>run_stderr.txt
python 03_runs/analyze.py > analysis_output.txt
python 04_plots/make_plots.py > plot_stdout.txt 2>plot_stderr.txt
```

The comparison script accepts the extracted original packet directory and the fresh replay directory as its arguments. It compares task identities, push thresholds, unrounded states and drifts, as well as the bytes of the simulation output and printed reports.

```sh
python compare_replay.py /path/to/extracted_original . > comparison.txt
```

## Reading the experiment

The unedited analysis_output.txt contains the full census, held-memory, wait-time, feedback-gain and head-start sweeps and all 15 verdicts. The loss-of-coherence start sets the four facets to 0.001 and both memory traces to 0.87 by hand. A crossing is scored if the mean facet level exceeds 0.5 at 80 time units after a one-facet push. Push sizes use a 0.01 grid.

The P4A comparator uses binary floating point. A decimal-grid difference of 0.01 can exceed its numeric cutoff. P2B's comparator accepts either ordering of the expected sweep. The raw ordered sequence in comparison.txt can be checked against the prediction that the threshold increases with held memory. In Dheld0 rows, the printed state coordinate D stays at its initial 0.02 while the equations use the clamped value 0. Only the slow trace enters the feedback terms directly; the fast trace drives the slow trace.

The census samples 120 initial states per distinct model/gain setting and groups rounded endpoints. At zero gain the variants share the same equations and census. The packet's full prediction digest was verified against its included sidecar. Its timestamp comes from the packet author's clock.
