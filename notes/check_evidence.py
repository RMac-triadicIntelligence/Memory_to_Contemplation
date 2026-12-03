"""Archive assembly checks. Run from anywhere with NumPy installed."""
import difflib
import hashlib
import json
from pathlib import Path
from zipfile import ZipFile

import numpy as np

root=Path(__file__).resolve().parents[1]
work=root/"work"
packets=root/"packets"
grokr1=next((work/"history").glob("GrokBot*"))
grokr2=next((work/"run2").glob("GrokBot*"))
namespaces={
    "GrokBot_HistorySeat_MemoryLandscape_2026-12-03":(work/"history",None),
    "Memory_Landscape_Replay_2026-12-03":(work/"replay",None),
    "Actual_Fall_Memory_Recovery_v1":(work,None),
    "GrokBot_HistorySeat_MemoryLandscape_Run2_2026-12-03":(work/"run2",None),
    "GrokBot_HistorySeat_ChatGPTActualFall_Review_2026-12-03":(work/"grok_actual_review",None),
    "Six_Organism_Act_or_Wait_v1":(work,None)
}
assert {p.stem for p in packets.glob("*.zip")} == set(namespaces)
for name,(where,_) in namespaces.items():
    p=packets/(name+".zip")
    with ZipFile(p) as z:
        assert z.testzip() is None
        files=[i for i in z.infolist() if not i.is_dir()]
        for item in files:
            assert z.read(item)==(where/item.filename).read_bytes(),item.filename
    print(f"Packet {p.name} | {len(files)} regular files match expanded copies | SHA256 {hashlib.sha256(p.read_bytes()).hexdigest()}")
for m in sorted(work.rglob("SHA256SUMS")):
    count=0
    for line in m.read_text().splitlines():
        digest,raw=line.split(maxsplit=1)
        target=m.parent/raw.lstrip("*")
        assert hashlib.sha256(target.read_bytes()).hexdigest()==digest,target
        count+=1
    print(f"Original manifest {m.relative_to(root)}: {count} matching hashes")
assert (grokr1/"03_runs/analysis_output.txt").read_bytes()==(work/"replay/analysis_output.txt").read_bytes()
assert (grokr2/"04_runs/analysis_output.txt").read_bytes()==(work/"run2/analysis.txt").read_bytes()
print("Both historical analysis text comparisons match byte for byte.")
actual=work/"actual_fall"; review=work/"grok_actual_review/01_rerun"
a=json.loads((actual/"results.json").read_text()); b=json.loads((review/"rerun_results.json").read_text())
print("Actual-fall environments",a.pop("versions"),b.pop("versions"))
assert a==b
assert (actual/"thresholds.csv").read_bytes()==(review/"rerun_thresholds.csv").read_bytes()
delta=list(difflib.unified_diff((actual/"run_output.txt").read_text().splitlines(),(review/"rerun_output.txt").read_text().splitlines()))
assert [l for l in delta if l.startswith("+") and not l.startswith("+++")]==["+exit 0"]
assert not [l for l in delta if l.startswith("-") and not l.startswith("---")]
print("All actual-fall result fields outside versions equal. CSV byte-identical. Only stdout difference is GrokBot's added exit 0.")
six=work/"six_room"; second=work/"six_check"
with np.load(six/"room_receipts.npz",allow_pickle=False) as x,np.load(second/"room_receipts.npz",allow_pickle=False) as y:
    assert set(x.files)==set(y.files)
    for k in x.files: np.testing.assert_array_equal(x[k],y[k])
    print("Six-room independent learning replay exact for all arrays:",", ".join(x.files))
    print("Three-arm live decision records:",x["train_actions"].size)
    print("Held-out choices (repeated evaluations of 96 cases):",x["test_actions"].size)
for k in ["physics.json","summary.json","learning_curve.csv"]:
    assert (six/k).read_bytes()==(second/k).read_bytes()
print("Six-room physics input, summaries and per-seed CSV exact between original and learning replay.")
