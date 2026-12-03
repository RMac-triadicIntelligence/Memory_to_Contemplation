"""Validate the saved evidence and render the paired recovery curves."""
import csv
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

root = Path(__file__).resolve().parent
result = json.loads((root/"results.json").read_text())
columns = ["model","arm","wait","push","facet_mean","closure","fast_memory","slow_memory",
           "dwelling","lower_mean_80","winner_mean_80","winner_high_160"]
summary = []
for model,p in result["prepared"].items():
    high = np.array(p["high"])
    kept,reset = (np.array(p["arms"][arm]["states"][0]) for arm in ("kept","reset"))
    assert np.allclose(kept[:4],high[:4]*.01,rtol=1e-12,atol=0)
    assert np.array_equal(kept[4:],high[4:])
    assert np.array_equal(kept[[0,1,2,3,4,7]],reset[[0,1,2,3,4,7]])
    assert np.allclose(reset[5:7],.01)
    for log in p["log"]:
        assert log["success"]
for r in result["thresholds"]:
    model,arm,t = (r[k] for k in ("model","arm","wait"))
    a = result["prepared"][model]["arms"][arm]
    x = a["states"][a["times"].index(t)]
    assert all(log["success"] for log in r["log"])
    steps = r["grid_steps"]
    if steps is not None:
        assert r["boundary_ok"]
    summary.append([model,arm,t,None if steps is None else steps/100,sum(x[:4])/4,*x[4:],
                    r.get("lower_mean"),r.get("winner_mean"),r.get("persistent")])
with (root/"thresholds.csv").open("w",newline="") as handle:
    writer = csv.writer(handle)
    writer.writerow(columns)
    writer.writerows(summary)

fig,axes = plt.subplots(1,3,figsize=(11,3.9),sharey=True)
for ax,model,title in zip(axes,("A","B","zero"),("A · coherence primes","B · stillness substitutes","Zero feedback control")):
    for arm,color,marker,style in (("kept","#135e73","o","-"),("reset","#b54a24","x","--")):
        rows = [r for r in summary if r[0]==model and r[1]==arm]
        ax.plot([r[2] for r in rows],[r[3] for r in rows],color=color,marker=marker,
                linestyle=style,label="Earned memory" if arm=="kept" else "Reset memory")
    ax.set_title(title,fontsize=11)
    ax.set_xscale("symlog",linthresh=2)
    ax.set_xticks([0,1,2,4,8,20,40],["0","1","2","4","8","20","40"])
    ax.set_xlabel("Wait after shock (model time)")
    ax.grid(alpha=.2)
axes[0].set_ylabel("Minimum one-facet push")
axes[0].legend(frameon=False,fontsize=9)
fig.tight_layout()
fig.savefig(root/"recovery.png",dpi=160)
