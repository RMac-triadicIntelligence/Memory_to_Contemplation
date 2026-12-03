"""Trajectory-derived HIGH, one shock, and paired memory retention/reset."""
import hashlib
import json
import platform
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np
import scipy
from scipy.integrate import solve_ivp
import memory_engine as me

ROOT = Path(__file__).resolve().parent
WAITS = [0, 1, 2, 4, 8, 20, 40]
MODELS = {"A": ("A", 1), "B": ("B", 1), "zero": ("A", 0)}
SEED = [.60, .60, .60, .60, .10, .01, .01, .02]


def integrate(f, z, start, stop, label, log, times=None):
    result = solve_ivp(f, (start, stop), z, method="Radau", rtol=1e-8, atol=1e-10,
                       max_step=.5, t_eval=times)
    if not result.success or result.t[-1] != stop or not np.isfinite(result.y).all():
        raise RuntimeError((label, result.message, result.t[-1]))
    log.append(dict(label=label, start=start, stop=stop, success=result.success,
                    endpoint=me.sig(result.y[:, -1]).tolist(), nfev=result.nfev))
    return result.y


def prepare(model):
    f = me.make_f(*MODELS[model])
    history = []
    z = integrate(f, me.logit(SEED), 0, 200, "grow HIGH", history, [120, 200])
    high = me.sig(z[:, -1])
    high_drift = float(max(abs(high-me.sig(z[:, 0]))))
    high_ok = bool(high[:4].mean() > .80 and high_drift < 1e-6)
    evidence = dict(high=high.tolist(), high_120=me.sig(z[:, 0]).tolist(),
                    high_drift=high_drift, high_ok=high_ok, arms={}, log=history)
    fall = z[:, -1].copy()
    fall[:4] = me.logit(.01 * high[:4])
    assert np.array_equal(fall[4:], z[4:, -1])
    for arm in ("kept", "reset"):
        start = fall.copy()
        if arm == "reset":
            start[5:7] = me.logit(.01)
        times = WAITS + [120, 200]
        states = integrate(f, start, 0, 200, "unassisted " + arm, history, times)
        x = me.sig(states)
        settled = x[:, -2:]
        drift = float(max(abs(settled[:, 1] - settled[:, 0])))
        low_ok = bool((settled[:4].mean(axis=0) < .01).all()
                      and (settled[5:7] < .01).all() and (settled[7] > .99).all()
                      and drift < 1e-5)
        evidence["arms"][arm] = dict(low_ok=low_ok, drift=drift, times=times,
                                      states=x.T.tolist(), logit_states=states.T.tolist())
    return evidence


def measure(job):
    model, arm, wait, initial = job
    z = np.asarray(initial)
    f = me.make_f(*MODELS[model])
    history = []

    def endpoint(k, duration, label):
        pushed = z.copy()
        if k:
            pushed[0] = me.logit(min(.98, me.sig(z[0]) + k/100))
        final = integrate(f, pushed, wait, wait+duration, f"{label} k={k}", history)[:, -1]
        return float(me.sig(final)[:4].mean())

    if endpoint(0, 80, "unassisted") > .5:
        winner = 0
    elif endpoint(96, 80, "upper bound") <= .5:
        winner = None
    else:
        lo, hi = 1, 96
        while lo < hi:
            mid = (lo+hi)//2
            if endpoint(mid, 80, "bisect") > .5:
                hi = mid
            else:
                lo = mid+1
        winner = lo
    row = dict(model=model, arm=arm, wait=wait, grid_steps=winner, log=history)
    if winner is not None:
        win = endpoint(winner, 80, "confirm winner")
        lower = endpoint(winner-1, 80, "confirm lower") if winner else None
        row.update(winner_mean=win, lower_mean=lower, boundary_ok=win>.5 and (lower is None or lower<=.5),
                   persistent=endpoint(winner, 160, "persistence")>.5)
    return row


def main():
    for name, digest in [("PREDICTIONS.md","e6ff2ade6f9245e6e8e215687420b88f3cb52a7e546d543917a16f12efdee242"),
                         ("memory_engine.py","2c7a56dd9a2f442ca57c04c150eeee2dc56263892492c1a9c57419a3af296bc5")]:
        if hashlib.sha256((ROOT/name).read_bytes()).hexdigest() != digest:
            raise ValueError("Input hash mismatch: " + name)
    prepared = {model:prepare(model) for model in MODELS}
    eligible = {m:p["high_ok"] and all(a["low_ok"] for a in p["arms"].values()) for m,p in prepared.items()}
    print("Eligibility by model", eligible, flush=True)
    jobs = [(m, arm, t, data["logit_states"][i]) for m,p in prepared.items() if eligible[m]
            for arm,data in p["arms"].items() for i,t in enumerate(WAITS)]
    with ProcessPoolExecutor(max_workers=8) as pool:
        rows = list(pool.map(measure, jobs))
    grid = {(r["model"], r["arm"], r["wait"]):r["grid_steps"] for r in rows}

    def gap(model,t):
        return grid[model,"kept",t] - grid[model,"reset",t]

    def scorable(model, times):
        return eligible[model] and all(grid[model,arm,t] is not None for t in times for arm in ("kept","reset"))

    verdicts = dict(F1=all(eligible.values()),
                    F2=gap("A",0)<=-5 if scorable("A",[0]) else None,
                    F3=gap("B",0)>=4 if scorable("B",[0]) else None,
                    F4=all(abs(gap(m,40))<=1 for m in ("A","B")) if all(scorable(m,[40]) for m in ("A","B")) else None,
                    F5=all(gap("zero",t)==0 for t in WAITS) if scorable("zero",WAITS) else None)
    result = dict(coordinates=["x1","x2","x3","x4","closure","fast_memory","slow_memory","dwelling"],
                  versions=dict(python=platform.python_version(),numpy=np.__version__,scipy=scipy.__version__),
                  seed=SEED, prepared=prepared, thresholds=rows, verdicts=verdicts)
    (ROOT/"results.json").write_text(json.dumps(result, indent=2, allow_nan=False)+"\n")
    print("Wait", WAITS)
    for m in MODELS:
        for arm in ("kept","reset"):
            print(m, arm, [grid.get((m,arm,t)) for t in WAITS], "(hundredths)")
    for name,ok in verdicts.items():
        print(name, "UNTESTED" if ok is None else "HOLDS" if ok else "FAILS")
    print("Successful integrations",sum(len(p["log"]) for p in prepared.values())+sum(len(r["log"]) for r in rows))
    print("Adjacent boundaries confirmed",sum(r.get("boundary_ok",False) for r in rows),"/",len(rows))
    print("Winners still HIGH at 160",sum(r.get("persistent",False) for r in rows),"/",len(rows))


if __name__ == "__main__":
    main()
