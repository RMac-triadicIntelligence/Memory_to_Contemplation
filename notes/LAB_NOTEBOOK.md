# Lab notebook · from externally timed rescue to learned timing
Retrospective assembly from the packets, recorded outputs and conversation of 3 December 2026. Experiment order below follows the discussion. GrokBot and ChatGPT worked in overlapping clock time. All times within experiments are simulation units. Named clocks in original logs retain their source time zones.

## 1 · Can memory move the crossing threshold?

GrokBot started with the frozen eight-coordinate dwelling engine: four facet levels, closure, fast and slow memory, and dwelling. LOW and HIGH are numerical regimes defined by facet levels. “Push” is a one-facet increment measured in hundredths. A crossing requires mean facets above 0.5 after 80 more time units. In Run 1 both variants read slow memory. A used it to lower the Hill activation threshold. B used its complement as a substitute for dwelling. With both starting facets and dwelling fixed, A made a recent high-memory state easier to rescue, while B initially made it harder.

ChatGPT verified the source manifest and full prediction digest, ran the supplied baseline checker, regenerated 412 tasks, regenerated the figures and compared raw results. At zero feedback, five modes at 2,000 sampled states per mode gave zero discrepancy in the equations. All 403 reported push thresholds agreed. The console analyses matched byte for byte. The largest raw numerical discrepancy was 9.992e-16. The nine independent census settings found two endpoint clusters each. A finite census cannot exhaust the possible attractors.

Printed result: 14 HOLDS and 1 FAILS. The empty-memory prediction P4A failed its binary-float tolerance. Two entries differ from baseline by exactly one decimal grid step, at waits 1 and 2. The supplied comparison reads a binary difference slightly above 0.01. The raw threshold differences remain real at the measured resolution. P2B's code accepts either sweep direction; the observed ordered data rise as predicted. Several other verdicts are wiring checks. In the Dheld0 rows the stored D coordinate and the value actually passed to the equations differ by design.

The comparison that prompted the next build held the starting state fixed except for memory. In Run 1 A, immediate push was 0.15 with high initial memory and 0.28 with nearly empty initial memory. Both reached 0.24 at wait 40. The high memory was assigned by hand. In the frozen head-start test, a head start of 0.03 produced 0.24 immediately, 0.22 after a short wait, and 0.24 at wait 40. An endpoints-only comparison would have hidden that timing window.

Evidence: work/history/ contains the supplied report and source; work/replay/comparison.txt contains the independent raw comparison. work/replay/analysis_output.txt contains every verdict and threshold row.

## 2 · Can the engine generate the memory that changes its recovery?

ChatGPT built one trajectory per model from initial facet levels of 0.60 and memory of 0.01. After 200 time units the system had reached HIGH. A single external shock multiplied all four facets by 0.01. Kept and reset copies shared the exact post-shock body state; reset changed just the two memories to 0.01 once. Both then evolved freely. All six unassisted arms reached LOW. The primary comparison used the same model on both sides. Some cross-model contrasts also include small differences in settled HIGH states.

| Model | Immediate push with memory kept | Immediate push after reset | Both at wait 40 |
|---|---:|---:|---:|
| A · slow memory primes facets | 0.13 | 0.26 | 0.24 |
| B · slow stillness substitutes for dwelling | 0.31 | 0.23 | 0.24 |
| Zero-feedback control | 0.26 | 0.26 | 0.24 |

All five prespecified predictions held. All 492 logged integrations reached the target time. The 42 winners crossed and the adjacent lower grid points missed. All 42 winners were still HIGH at 160. The minimum search assumes a monotone threshold, as in the parent code. The numerical test imposed the shock. This result establishes trajectory-generated memory in recovery after one shock size.

Evidence: work/actual_fall/PREDICTIONS.md, results.json, thresholds.csv, run_output.txt. Its prediction and engine digest were local. The runner was subsequently written against those rules.

## 3 · Why two memories and two clocks changed the question

GrokBot wired fast memory to facet priming and slow memory to the dwelling substitute. Each gain could vary independently. It sampled 25 gain pairs, three all-facet shocks, and 13 waits. The initial sweep measured from the instant of the shock. After predictions Q3 and Q4 failed, a separately recorded follow-up restarted the clock at the first sampled mean facet level below 0.01. Reusing observed trajectories makes that follow-up conditional on the original data.

At the strongest shock, minimum push with both gains at full strength rose from 0.20 to 0.27 (first at time 2, also times 3 and 4), then fell to 0.23. GrokBot had predicted a peak of at least 0.28 and a later first peak. With the 95% shock the curve rose from 0.15 to 0.25 before landing, then reached 0.23. With the 90% shock the rise from 0.07 to 0.23 lacked a qualifying interior peak. The full two-trace arm landed at 0, 7.75 and 13.25 units after the 99%, 95% and 90% shocks, respectively. Seven of nine original scored predictions held; five follow-up checks held. The calendar receipts in the packet are described as pending. Their bytes are preserved.

ChatGPT verified all 45 manifest entries and both prediction hashes, rescored the saved primary grid, and reran all 78 full-gain thresholds (three shocks × two clocks × 13 waits). All 78 matched. This was a targeted replay of the model of central interest. The saved 25-setting census and other grid arms came from the GrokBot run. Seven zero-feedback thresholds and seven slow-only thresholds matched the corresponding actual-fall rows.

One additional test chose a fixed +0.24 nudge after seeing the threshold table. It recovered at 0 and 0.5; missed at every tested wait from 1 through 12; and succeeded at 20, 30, 40 and 60. The same nudge could succeed, fail, then succeed again. Observing only after landing erases part of that history in the 95% case. This became the motivation to put the timing decision inside a learner. The experimenter had chosen each previous intervention time.

Evidence: work/run2/ contains both packets of predictions and the historical cross-check script. notes/run2_targeted_archive_rerun.txt records the archive-time replay. notes/fixed_budget_reference.csv gives the 13 direct outcomes as saved by the six-room reference run.

## 4 · What the cross-seat review corrected

GrokBot reran the actual-fall experiment with a different Python/NumPy/SciPy combination. Comparing its packaged results to the original confirmed zero numerical differences after removing the versions field, matching threshold CSV bytes, and the same verdicts. Its console file appends “exit 0” to the original stdout. The plotted image had different pixels with the plotting-library version change.

B's reset has a specific meaning. Setting its slow trace to 0.01 makes the “stillness” input 0.99, close to maximum. B retained versus reset costs 0.08 immediately; B retained versus zero-feedback costs 0.05, with small model-specific differences in the starting HIGH state. The apparent discrepancy comes from the comparison condition. Zero feedback also ensures that changing the memory has no effect. Passing that control adds confidence in the wiring. These results share a parent engine and a designed feedback sign.

GrokBot suggested varying the fall speed and fast-memory timescale, resetting individual traces separately, and designing a neutral stillness comparison. Those suggestions are proposals. The community experiment below answered Rusty's separate question about learning together.

## 5 · What changed when Rusty put six identical organisms in one room

The “room” was operationally defined as six learners with identical bodies and initially empty notebooks. Each learner receives one opportunity to spend a fixed +0.24 nudge now or eight units later. The opportunity age since shock is hidden. Each policy sees only the eight internal coordinates. It estimates success for each action from its five closest observed prior cases for that action, with smoothing, exploration and tie-breaking. There is no supplied correct-action label. The simulator caches both possible deterministic outcomes but only the chosen consequence enters experience.

Three conditions use the same assignments and random draws within a seed. Private members retain only their own records. Shared members also receive all five first-hand peer records after each round. The shuffled condition keeps the peer's action and outcome together but attaches a different peer's state. Six bodies have distinct histories unless the synchronization control deliberately aligns their cases and choices. Repreparing the body between encounters preserves the learned notebook. No body-to-body force or collective actuator was modeled. Each member had eight own reports and forty peer reports after round eight. Sampling training cases with replacement allows repeats.

The physics used 96 train and 96 held-out cases, each split balanced across four chosen severity/age regimes. Each case settled LOW without help. Across 24 matched training seeds, 128 rounds and three conditions, there are 55,296 live training decision records, plus the separate synchronization control. The 373,248 evaluation choices repeatedly score 96 held-out physical cases across checkpoints, seats, arms and training seeds. They are repeated evaluations of a fixed test set.

| Readout | Result |
|---|---|
| Held-out cases | 25 only immediate succeeds; 14 only wait-eight succeeds; 57 both succeed |
| Best of the two fixed short-window decisions | 85.42% always act now; always wait eight scored 73.96% |
| Shared/private/shuffled after eight encounters each | 99.73% / 81.57% / 86.55% |
| Early paired advantage over private | 10.54 percentage points across five locked checkpoints; positive in 24/24 seeds |
| Early paired advantage over shuffled | 9.29 points; positive in 24/24 seeds |
| Shared/private/shuffled after 128 encounters each | 99.65% / 99.78% / 90.38% |
| Final shared accuracy on exclusive cases | 99.78% where only now works; 97.97% where only waiting works |
| All six recover in live first 16 rounds | 61.72% shared; 26.30% private; 28.39% shuffled |
| All six recover in live last 16 rounds | 88.28% shared; 87.24% private; 49.48% shuffled |
| Relaxed deadline | Always waiting 60 succeeds on all 96 held-out cases |
| Synchronization | Identical cases and identical random choices kept all six truthful clones synchronized throughout 128 rounds |

All five locked predicates held. The synchronization predicate is a control. An independent learning replay against the same computed physics reproduced every recorded choice, training result and test summary. It reused the physics input. The room's robust gain in this design is learning speed relative to isolated learners per member encounter. There are six times as many direct reports available per member per shared round. One centralized reader given exactly the same pool and learning rule would have that information too. Shared reporting was built in. The measurement establishes usable transfer of contextual experience and adaptive timing under this finite deadline. It leaves learned communication, role differentiation, uninterrupted embodied lifetimes and performance on other distributions open.

Evidence: work/six_room/ contains the locked design, environment, physics, policies' realized actions and outcomes, per-seed curves, verdicts, chart and code. work/six_check/ is the separately executed learning replay. The short-window held-out score and the exploratory training-round all-six score have different denominators.

## Closing note

The project moved from a timing window measured by an outside observer, to a member choosing its own moment using experience, to a community accelerating that learning. “Contemplation” is Rusty's research framing. Here the measured operation is a single state-dependent timing decision inside a bounded simulation. The raw evidence lets a later reviewer keep that finding separate from wider hypotheses.
