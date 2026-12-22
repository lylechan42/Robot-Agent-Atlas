"""Recount the public GripDeck data without rerunning the policy."""
import csv
import hashlib
from collections import Counter
from pathlib import Path
from urllib.request import urlopen
from math import comb

base="https://raw.githubusercontent.com/sfliucug-tech/Skydive-GripDeck/4e94e931c6806bfc0042725e0bd8aaea682fbb3e/study/"
def fetch(filename,expected):
    path=Path(__file__).with_name("data")/("Skydive-GripDeck_study_"+filename)
    raw=path.read_bytes() if path.exists() else urlopen(base+filename,timeout=60).read()
    if hashlib.sha256(raw).hexdigest()!=expected:
        raise ValueError(filename+" checksum mismatch")
    return list(csv.DictReader(raw.decode("utf-8-sig").splitlines()))

episodes=fetch("metrics.csv","cbeb8bccb719c3330a62f0b225ca7235dde3dbb9fffbbf8f0761acd6e956c194")
audit=fetch("retention.csv","c7cded15c1ddad833db1da71c6cc5b245d8802fa5b747ab7db3904af839fe802")
retained={r["episode"]:r["retained"] for r in audit}
assert set(retained)=={r["episode"] for r in episodes if r["stable"]=="True"}
assert len(retained)==len(audit)==241 and len(episodes)==280
print("all phases, held after initial success",Counter(retained.values()))
by_mode={}
for mode in ["step","point"]:
    subset=[r for r in episodes if r["stage"]=="C" and r["mode"]==mode]
    d={(r["task"],r["seed"]):r for r in subset}
    assert len(subset)==len(d)==84 and len({k[0] for k in d})==14
    by_mode[mode]=d
    print("held-out",mode,"commands, sustained, hold outcomes",sum(int(r["count"]) for r in subset),sum(r["stable"]=="True" for r in subset),Counter(retained.get(r["episode"],"failed") for r in subset))
step,point=by_mode["step"],by_mode["point"]
assert step.keys()==point.keys()
print("matching digests",sum(a["digest"]==point[k]["digest"] for k,a in step.items()))
for desc,fn in [("sustained",lambda r:r["stable"]=="True"),("retained, censoring counted as failure",lambda r:retained.get(r["episode"])=="retained")]:
    counts=Counter((fn(a),fn(point[k])) for k,a in step.items())
    gains,losses=counts[False,True],counts[True,False]
    n=gains+losses
    p=min(1.0,2*sum(comb(n,i) for i in range(min(gains,losses)+1))/2**n)
    print(desc,"point only, step only, both, neither, exact McNemar p",gains,losses,counts[True,True],counts[False,False],round(p,5))
