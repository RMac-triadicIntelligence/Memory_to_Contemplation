from pathlib import Path
from concurrent.futures import ProcessPoolExecutor
import sys,json
import numpy as np
root=next(Path(__file__).parent.glob("GrokBot*"))
sys.path.insert(0,str(root/"04_runs"))
import run_two_trace as run
import two_trace_engine as eng
def recompute(args):
    shock,wait,initial=args
    z=eng.logit(np.array(initial)); f=eng.make_f(1,1)
    if wait: z=eng.run(f,z,0,wait)
    return eng.min_push(f,z,wait)
if __name__=="__main__":
    primary=json.loads((root/"04_runs/results.json").read_text())
    follow=json.loads((root/"04_runs/results_v2.json").read_text())
    p={(r[2],r[3]):r[5] for r in primary if r[0]=="push" and r[1]==[1,1] and not r[4]}
    q={(r[2],r[5]):r[6] for r in follow if r[1]==[1,1]}
    h=run.high((1,1)); jobs=[]; expectations=[]
    for k in run.KAPPAS:
        initial=run.kicked(h,k)
        t,x=eng.traj(eng.make_f(1,1),eng.logit(initial),60,241)
        i=np.flatnonzero(x[:4].mean(axis=0)<.01)[0]
        print("shock, landing, Mf and Ms:",k,t[i],x[5:7,i],flush=True)
        for start,lookup in [(initial,p),(x[:,i],q)]:
            for wait in run.TIMES:
                jobs.append((k,wait,start)); expectations.append(lookup[k,wait])
    with ProcessPoolExecutor(max_workers=8) as ex:
        actual=list(ex.map(recompute,jobs))
    for offset in range(0,len(jobs),13):
        print(jobs[offset][0], "kick" if offset%26==0 else "landing",actual[offset:offset+13])
    print("match",sum(a==b for a,b in zip(actual,expectations)),len(actual))
