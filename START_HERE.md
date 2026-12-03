# From memory to contemplation
## The six-organism experiment archive · 3 December 2026 · v1

**Research direction and six-organism community experiment: Rusty Williams McMurray.** GrokBot (History Seat) built the memory-landscape and two-trace experiments and reviewed the paired-reset work. ChatGPT reproduced the first experiment, built the actual-fall and six-organism experiments, and checked the cross-seat results.

Rusty asked whether an organism could learn when to act and when to wait. Then he asked what would happen if six identical organisms learned together. These files trace the route from the original equations to the decisions of each member in each simulated room.

### Start with the question you care about

| If you want to… | Open |
|---|---|
| Read the story and the decisions that changed the experiments | [Lab notebook](notes/LAB_NOTEBOOK.md) and [run diary](notes/RUN_DIARY.md) |
| Follow the conversation from the first upload through the archive request | [Conversation record](notes/CONVERSATION.md) |
| See how six members learned over 128 encounters | [Learning curve](work/six_room/learning_curve.png) and [six-room report](work/six_room/README.md) |
| Inspect the measured outcomes, settings, learned decisions and baselines | [Six-room predictions](work/six_room/DESIGN.md), [outcomes](work/six_room/summary.json) and [decision records](work/six_room/room_receipts.npz) |
| Hand an independent reviewer the six exact ZIPs that traveled between seats | [Original packets](packets/) |
| Verify the archive or rerun a particular experiment | [Replay guide](notes/REPLAY_GUIDE.md) and [integrity audit](notes/integrity_audit.txt) |
| Find any individual file | [File inventory](INVENTORY.csv) |

### The result in plain language

After eight falls per member, six learners sharing accurate first-hand reports recovered on 99.7% of held-out trials. Members learning privately recovered on 81.6%. Given 128 falls per member, private learners also approached 100%. In 14 held-out situations, the immediate nudge would have wasted the only opportunity. After training, members with shared experience waited correctly on 98.0% of those trials.

The experiment defines a limited opportunity: act now or act eight time units later. Always waiting 60 units recovered on all 96 test cases when the deadline was relaxed. Each member's learned experience persisted between encounters. Each body began the next encounter at a prepared starting point. Sharing was provided by the design.

### What the archive preserves

The six original ZIPs and their directly readable contents are both included. The review packet also embeds a copy of the actual-fall ZIP as originally received. The work directories additionally retain the Run 2 cross-check code and the second six-room learning run. The notes written during archive assembly are labeled as retrospective. The component packets retain their predictions, local locks, timestamps, original reports, unedited outputs, recorded failures, and environments.

All plots, equations, logs, data and receipts supplied or produced in this series are available offline. Python replays require the dependencies listed in the replay guide. The outer manifest covers every regular file except itself. An archive checksum establishes exact file identity; questions about prediction chronology are addressed in the notebook.
