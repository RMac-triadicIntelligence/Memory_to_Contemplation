import csv
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

root=Path(__file__).resolve().parent
cases=json.loads((root/"physics.json").read_text())["cases"]
test=[c for c in cases if c["split"]=="test"]
train=[c for c in cases if c["split"]=="train"]
receipts=np.load(root/"room_receipts.npz",allow_pickle=False)
arms=receipts["arms"].tolist()
p=receipts["test_actions"]
checkpoints=receipts["checkpoints"].tolist()
truth=np.array([c["final_means"] for c in test])>.5
train_truth=np.array([c["final_means"] for c in train])>.5
np.testing.assert_array_equal(train_truth[receipts["train_cases"],receipts["train_actions"]],
                              receipts["train_outcomes"])
assert p.shape==(3,24,9,6,96)
success=truth[np.arange(len(test)),p]
per_seed=success.mean(axis=(3,4))
avg=per_seed.mean(axis=1)
a,b=truth[:,0],truth[:,1]
only_a=a & ~b
only_b=b & ~a
fixed=max(a.mean(),b.mean())
counts={"only_now":int(only_a.sum()),"only_wait":int(only_b.sum()),"both":int((a&b).sum()),"neither":int((~a&~b).sum())}
exclusive=[]
for group in (only_a,only_b):
    exclusive.append(float(success[1,:,-1][:,:,group].mean()) if group.any() else None)

def paired_summary(delta):
    return {"mean":float(delta.mean()),"range":[float(delta.min()),float(delta.max())],
            "better":int((delta>1e-12).sum()),"tied":int((abs(delta)<=1e-12).sum()),
            "worse":int((delta < -1e-12).sum())}

early=[checkpoints.index(i) for i in [1,2,4,8,16]]
early_means=per_seed[:,:,early].mean(axis=2)
vs_private=paired_summary(early_means[1]-early_means[0])
vs_shuffled=paired_summary(early_means[1]-early_means[2])
verdicts=dict(P1=bool(avg[1,-1]-fixed>=.05),P2=bool(vs_private["mean"]>=.02),
              P3=bool(vs_shuffled["mean"]>=.02), P4=min(exclusive)>=.75 if None not in exclusive else None,
              P5=bool((np.ptp(receipts["sync_actions"],axis=1)==0).all()))
examples=[]
for group in (only_a,only_b):
    if not group.any():
        continue
    i=int(np.flatnonzero(group)[0]); c=test[i]
    examples.append(dict(index=i,severity=c["severity"],age=c["age"],now_success=bool(a[i]),
        wait_success=bool(b[i]),chosen_now_fraction=float((p[1,:,-1,:,i]==0).mean())))
all_six=receipts["train_outcomes"].all(axis=-1)
report=dict(checkpoints=checkpoints,counts=counts,benchmarks=dict(always_now=float(a.mean()),
    always_wait8=float(b.mean()),best_fixed=float(fixed),oracle=float((a|b).mean()),
    always_wait60=float(truth[:,2].mean())), held_out_success=dict(zip(arms,avg.tolist())),
    early_private_comparison=vs_private,early_shuffled_comparison=vs_shuffled,
    exclusive_success=exclusive,examples=examples,verdicts=verdicts,
    all_six_training_success={arm:{"first16":float(all_six[i,:,:16].mean()),"last16":float(all_six[i,:,-16:].mean())}
                              for i,arm in enumerate(arms)})
(root/"summary.json").write_text(json.dumps(report,indent=2)+"\n")
with (root/"learning_curve.csv").open("w",newline="") as f:
    w=csv.writer(f);w.writerow(["condition","training_seed","completed_rounds","held_out_recovery"])
    for i,arm in enumerate(arms):
        for j,seed in enumerate(receipts["seeds"]):
            for k,t in enumerate(checkpoints):
                w.writerow([arm,int(seed),t,per_seed[i,j,k]])
fig,ax=plt.subplots(figsize=(8,4.5))
for ix,(name,color,label) in enumerate(zip(arms,["#475569","#007568","#b44826"],["Private experience","Shared experience","Shuffled peer reports"])):
    ax.plot(checkpoints,avg[ix]*100,color=color,label=label,marker="o",ms=4)
ax.axhline(100*fixed,ls=":",color="#262626",label="Best fixed timing")
ax.set_xscale("symlog",linthresh=1)
ax.set_xticks(checkpoints,[str(t) for t in checkpoints]);ax.set_ylim(0,101)
ax.set_xlabel("Completed rounds per member");ax.set_ylabel("Recovery on 96 held-out falls (%)")
ax.grid(alpha=.2);ax.legend(frameon=False,fontsize=9,loc="lower right")
fig.tight_layout(); fig.savefig(root/"learning_curve.png",dpi=160)
print(json.dumps(report,indent=2))
