import hashlib
import json
import sys
from collections import Counter, defaultdict
from decimal import Decimal
from pathlib import Path

original, replay = map(Path, sys.argv[1:3])
source = original / "03_runs/results.json"
fresh = replay / "03_runs/results.json"

def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

print("SHA-256 of packaged results.json", sha(source))
print("SHA-256 of replayed results.json", sha(fresh))
for folder, name in [("02_verify_lambda0","verify_output.txt"), ("03_runs","run_stdout.txt"), ("03_runs","analysis_output.txt")]:
    print(name, "byte-identical:", (original / folder / name).read_bytes() == (replay / name).read_bytes())

a, b = [json.loads(p.read_text()) for p in (source,fresh)]
assert len(a) == len(b)
counts = Counter()
differences = defaultdict(list)
pushes = 0
verdicts = Counter()
empty_a = {}
hold = defaultdict(list)
for old,new in zip(a,b):
    kind = new[0]
    counts[kind] += 1
    if kind == "census":
        assert old[:3] == new[:3] and len(old[3]) == len(new[3])
        for (x,d),(y,e) in zip(old[3],new[3]):
            assert len(x) == len(y)
            differences["census coordinate"].extend(abs(i-j) for i,j in zip(x,y))
            differences["census drift"].append(abs(d-e))
    else:
        offset = {"head":3,"held":5,"wait":6}[kind]
        assert old[:offset] == new[:offset]
        pushes += 1
        verdicts[old[offset] == new[offset]] += 1
        if kind in ("head","wait"):
            assert len(old[-1]) == len(new[-1])
            differences["pre-push coordinate"].extend(abs(i-j) for i,j in zip(old[-1],new[-1]))
        if kind=="wait" and new[1]=="A" and new[3:5]==["EMPTY","free"]:
            empty_a[(new[2],new[5])] = Decimal(str(new[6]))
        if kind=="held":
            _,v,l,d,m,p = new
            hold[v,l,d].append((m,p))
print("Task breakdown:", dict(counts))
print("Identical push thresholds:", verdicts[True], "/", pushes)
for metric,deltas in differences.items():
    print(metric, "values compared:", len(deltas), "changed:", sum(d != 0 for d in deltas), "max abs diff:", max(deltas))
print("Census, unrounded HIGH represented by the median HIGH endpoint, drift across all starts")
from statistics import median
for row in b:
    if row[0] == "census":
        _,v,l,pts = row
        levels = [sum(x[:4])/4 for x,d in pts]
        print(v,l,"LOW",sum(m < .05 for m in levels),"HIGH",sum(m>.5 for m in levels),
              "HIGH m",format(median(m for m in levels if m>.5),".9f"),"max drift",format(max(d for x,d in pts),".6g"))
print("P4A nonzero decimal-grid differences vs baseline at same wait:")
for (l,t),p in sorted(empty_a.items()):
    d = p-empty_a[0.,t]
    if d:
        print("lambda",l,"time",t,"push",p,"baseline",empty_a[0.,t],"difference",d)
print("Full-strength B, held memory 0 to 1, D=0:", sorted(hold["B",1.,0.]))
