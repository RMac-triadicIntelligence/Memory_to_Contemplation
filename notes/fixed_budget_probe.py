"""Archive edition of the exploratory +0.24 probe, using the original Run 2 HIGH initializer."""
from pathlib import Path
import sys

root = Path(__file__).resolve().parents[1]
run_dir = next((root / "work/run2").glob("GrokBot*/04_runs"))
sys.path.insert(0, str(run_dir))
import run_two_trace as run

engine = run.me
f = engine.make_f(1, 1)
z = engine.logit(run.kicked(run.high((1, 1)), .99))
print("wait,push,mean_at_80,regime")
for t in run.TIMES:
    at_wait = engine.run(f,z,0,t) if t else z.copy()
    at_wait[0] = engine.logit(engine.sig(at_wait[0]) + .24)
    final = engine.run(f,at_wait,t,t+80)
    mean = engine.sig(final)[:4].mean()
    print(f"{t},0.24,{mean:.12g},{'HIGH' if mean>.5 else 'LOW'}")
