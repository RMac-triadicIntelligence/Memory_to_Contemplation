"""Generate the paired physics outcomes. Only the chosen outcome reaches a learner."""
import json
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np
from scipy.integrate import solve_ivp
import two_trace_engine as engine

ROOT = Path(__file__).resolve().parent
F = engine.make_f(1, 1)
REF_WAITS = [0, .5, 1, 2, 3, 4, 6, 8, 12, 20, 30, 40, 60]


def evolve(z, times):
    times = sorted(set(times))
    sol = solve_ivp(F, (0, times[-1]), z, t_eval=times, method="Radau",
                    rtol=1e-8, atol=1e-10, max_step=.5)
    if not sol.success or sol.t[-1] != times[-1] or not np.isfinite(sol.y).all():
        raise RuntimeError(sol.message)
    return dict(zip(times, sol.y.T))


def recovery(z):
    pushed = z.copy()
    pushed[0] = engine.logit(min(.98, engine.sig(pushed[0]) + .24))
    return float(engine.sig(evolve(pushed, [80])[80])[:4].mean())


def trial(job):
    split, index, high, severity, age, regime = job
    kicked = high.copy()
    kicked[:4] *= 1-severity
    delays = REF_WAITS if split == "reference" else [0, 8, 60]
    states = evolve(engine.logit(kicked), [age+d for d in delays]+[200])
    return dict(split=split, index=index, severity=severity, age=age, regime=regime,
                observation=engine.sig(states[age]).tolist(),
                no_help_mean_200=float(engine.sig(states[200])[:4].mean()),
                delays=delays, final_means=[recovery(states[age+d]) for d in delays])


def main():
    initial = engine.z_of(.6,.6,.6,.6,.1,.01,.01,.02)
    settled = evolve(initial,[120,200])
    high = engine.sig(settled[200])
    assert high[:4].mean()>.8 and abs(high-engine.sig(settled[120])).max()<1e-6
    jobs = []
    for split,seed in [("train",31017),("test",31018)]:
        rng = np.random.default_rng(seed)
        for s,(lo,hi) in enumerate([(.90,.96),(.975,.995)]):
            for a,(young,old) in enumerate([(0,.5),(9,13)]):
                for j in range(24):
                    jobs.append((split,48*s+24*a+j,high,rng.uniform(lo,hi),
                                 rng.uniform(young,old),2*s+a))
    jobs.append(("reference",0,high,.99,0,-1))
    with ProcessPoolExecutor(max_workers=8) as pool:
        cases = list(pool.map(trial,jobs,chunksize=1))
    for c in cases:
        assert c["no_help_mean_200"] < .01
    train = {(c["severity"],c["age"]) for c in cases if c["split"]=="train"}
    test = {(c["severity"],c["age"]) for c in cases if c["split"]=="test"}
    assert len(train)==len(test)==96 and train.isdisjoint(test)
    assert [v>.5 for v in cases[-1]["final_means"]]==[True,True,False,False,False,False,False,False,False,True,True,True,True]
    (ROOT/"physics.json").write_text(json.dumps(dict(high=high.tolist(),cases=cases),indent=2))
    print("96 training, 96 held-out and 1 reference fall passed; 13/13 reference outcomes reproduced.")


if __name__ == "__main__":
    main()
