# Six organisms learning when to act

Experiment proposed by Rusty Williams McMurray. ChatGPT designed and ran this six-member extension using the two-trace body from GrokBot's History Seat Run 2.

## What happened

Six identical members shared what each had sensed, which action each took, and whether recovery followed. After eight encounters per member the truthful-sharing rooms recovered on 99.73% of held-out trials. Six private learners reached 81.57% at that point. The early sharing advantage averaged 10.54 percentage points across the five prespecified checkpoints; all 24 matched room seeds had a positive advantage. At round 128 the private group averaged 99.78% and the sharing group 99.65%. The gain was faster acquisition. Shuffled messages reached 90.38% at round 128. During live training, all six recovered in 61.72% of the first 16 rounds with sharing, versus 26.30% with private learning (384 room-rounds per condition). Live training includes exploration.

At each learner's first opportunity, the two actions were to spend a single +0.24 push immediately or spend it eight units later. On 25 of the 96 new falls only immediate action succeeded. On 14 only waiting succeeded. On 57 either worked. After training the truthful room took the successful action 99.78% and 97.97% of the time in the two exclusive groups. Both actions are evaluated at the same decision tick; actual shock age varies. Always acting now scored 85.42%, always waiting eight scored 73.96%. If the deadline was relaxed, always waiting 60 scored 100%. The result depends on the finite opportunity window.

| Completed rounds | Private | Shared | Shuffled peer reports |
|---:|---:|---:|---:|
| 0 | 79.68% | 79.68% | 79.68% |
| 1 | 80.01% | 80.60% | 80.60% |
| 2 | 79.84% | 88.80% | 80.59% |
| 4 | 80.22% | 96.72% | 83.67% |
| 8 | 81.57% | 99.73% | 86.55% |
| 16 | 91.27% | 99.78% | 87.80% |
| 32 | 97.01% | 99.65% | 87.85% |
| 64 | 99.63% | 99.71% | 89.16% |
| 128 | 99.78% | 99.65% | 90.38% |

All five locally locked predictions held under the scoring rules in DESIGN.md. The synchronized-clone check is a symmetry control. It passed all 128 rounds. At every round the members took identical actions when their observation histories and random choices also matched.

## How to interpret a room

Six individual bodies have matching equations and initial state. Each round each member experiences a fall from the same settled HIGH state. Its learned experience persists between falls. The six interact through a built-in channel that shares direct experience after each completed round. Everyone is free to spend their own nudge. The experimenter built the sharing channel, the two available actions, the learning rule and the evaluation horizon. No specialized roles, invented language, endogenous decision to communicate, physical coupling, or uninterrupted bodily life is demonstrated. With full truthful sharing, six reports enter each member's history per round. A single learner given that same pool has access to the same information.

The same 96 held-out cases were used at every checkpoint. Evaluation produced no learner updates. The 24 seeds vary training histories, exploration and tie-breaking; they do not constitute 24 independent draws of the physical test set. Cases were deliberately drawn from four prespecified regimes. The two-trace feedback gains and the environment distribution were fixed. The learner decides from its eight body coordinates using a five-nearest-neighbor estimate of the outcomes of each action. It is given no timing rule or target label. Shock ages, regime identifiers, the unseen action's outcome and absolute time are unavailable to it. The simulator precomputes the deterministic body outcomes once per case. Integer case references in the receipts are storage indices for measured state vectors, never numeric policy features.

## Replay

Use Python with NumPy, SciPy and Matplotlib. The distributed runtime versions are recorded in environment.txt. From this directory run:

```sh
sha256sum -c SHA256SUMS
sha256sum -c LOCK.sha256
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python physics.py
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python room.py
python score.py
```

The first command checks the distributed files before replay. The simulations check solver success, landing without help, separation of the training and test sets, the original fixed-budget result at all 13 waits, and matched assignments across arms. Scoring verifies training outcomes against the saved physics. DESIGN.md and the two-trace engine were hashed locally before the simulations. The runner was written after the design lock.

## Evidence

- physics.json contains the settled HIGH state, case definitions and body states at decision time, unassisted endpoints and measured rescue outcomes. Cases are indexed separately within each split.
- room_receipts.npz contains arm, seed and checkpoint labels. Training arrays are ordered condition, seed, round, member. Test actions are ordered condition, seed, checkpoint, member, held-out case. Action 0 spends now; action 1 spends after eight. sync_* arrays cover the synchronized control.
- learning_curve.csv gives each room seed's recovery at each checkpoint. summary.json gives baselines, condition means, exclusive-case accuracy, paired early differences, group-wide recovery and all verdicts.
- learning_curve.png plots the held-out recovery curves.
