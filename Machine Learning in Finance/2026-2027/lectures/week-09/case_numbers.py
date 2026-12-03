"""Reproduce the worked examples from the supplied Lecture 09 case snapshot."""
import csv
import gzip
import json
import math
import sys
from pathlib import Path

root = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent
data_file = root / "data" / "synthetic_monthly_credit.csv.gz"
with gzip.open(data_file, "rt", encoding="utf-8", newline="") as f:
    raw = list(csv.DictReader(f))
assert len(raw) == 36000
floats = ("utilization", "dti", "ead_eur", "lgd", "gain_if_paid_eur", "loss_if_default_eur",
          "p_logit", "p_tree", "p_recal")
ints = ("application", "segment_B", "delinquent", "y")
rows = [
    {key: (float(row[key]) if row[key] else None) if key in floats
     else (int(row[key]) if row[key] else None) if key in ints else row[key] for key in row}
    for row in raw
]

def sigmoid(x):
    return 1/(1+math.exp(-x))

def update(p, shift):
    return sigmoid(math.log(p/(1-p))+shift)

def value(p, g, l):
    return (1-p)*g - p*l

def group(a):
    n = len(a)
    k = sum(x["y"] for x in a)
    e = sum(x["p_logit"] for x in a)
    return dict(n=n, k=k, e=e, rate=k/n, mean=e/n)

def segment(a):
    return [group([r for r in a if r["segment_B"] == b]) for b in (0, 1)]

def separate(old, new):
    g0, g1 = segment(old), segment(new)
    base = sum(g["k"] for g in g0)
    counterfactual = sum(after["n"]*before["rate"] for before, after in zip(g0,g1))
    after = sum(g["k"] for g in g1)
    mix = counterfactual - base
    conditional = after - counterfactual
    assert len(old) == len(new) == 1000
    assert abs(mix+conditional-(after-base)) < 1e-8
    return dict(old=g0,new=g1,base=base,counterfactual=counterfactual,after=after,
                mix=mix,within=conditional)

def psi(old, new, alpha=.5):
    r = [(n+alpha)/(sum(old)+alpha*len(old)) for n in old]
    c = [(n+alpha)/(sum(new)+alpha*len(new)) for n in new]
    parts = [(q-p)*math.log(q/p) for p,q in zip(r,c)]
    return dict(old=old,new=new,p=r,q=c,parts=parts,total=sum(parts),alpha=alpha)

report = {}
with (root/"results"/"monthly_monitoring.csv").open(newline="", encoding="utf-8") as f:
    report = {r["month"]: r for r in csv.DictReader(f)}

apr = [r for r in rows if r["origin"] == "2023-04"]
may = [r for r in rows if r["origin"] == "2023-05"]
october = [r for r in rows if r["origin"] == "2023-10"]
nov = [r for r in rows if r["origin"] == "2023-11"]
ref = [r for r in rows if "2022-12" <= r["origin"] <= "2023-03"]
cal = [r for r in rows if "2023-11" <= r["origin"] <= "2024-03"]
test = [r for r in rows if "2024-07" <= r["origin"] <= "2024-09"]
assert len(ref)==4000 and len(nov)==1000 and sum(x["y"] for x in nov)==208
assert len(cal)==5000 and len(test)==3000 and sum(x["y"] for x in test)==636

lo, hi = -4., 4.
for _ in range(65):
    mid = (lo+hi)/2
    expected = sum(update(r["p_logit"], mid) for r in cal)
    if expected < sum(r["y"] for r in cal):
        lo = mid
    else:
        hi = mid
a = (lo+hi)/2
assert abs(a-.7497) < 1e-4

def candidate(r):
    p = r["p_logit"]
    g, l = r["gain_if_paid_eur"], r["loss_if_default_eur"]
    return (r["y"] == 1 and .055 <= p <= .075 and 7_000 <= r["ead_eur"] <= 12_500
            and value(p,g,l)>40 and value(update(p,a),g,l)<-35)
def simplicity(r):
    # Prefer probability near 6% and cash amounts close to whole tens of euros.
    p = r["p_logit"]
    g,l = r["gain_if_paid_eur"],r["loss_if_default_eur"]
    return abs(p-.06)*14+abs(g-600)/4000+abs(l-5000)/8000+abs(g-round(g,-1))/80

focal = min((r for r in nov if candidate(r)),key=simplicity)
anchor = {**focal, "post":update(focal["p_logit"],a)}
p, g, l = focal["p_logit"],focal["gain_if_paid_eur"],focal["loss_if_default_eur"]
anchor.update({"paid_weight":(1-p)*g,"lost_weight":p*l,"before_ev":value(p,g,l),
               "after_ev":value(anchor["post"],g,l),"cutoff":g/(g+l)})

def pick(target, y, low=0, high=1):
    return min((r for r in nov if r["y"]==y and r["application"]!=focal["application"]
                and low<r["p_logit"]<high),key=lambda r: abs(r["p_logit"]-target))
rank4 = [pick(.20,1,low=.14), pick(.10,0,low=.08,high=.12), focal, pick(.03,0,high=.045)]
assert [r["y"] for r in rank4] == [1,0,1,0]
assert all(a["p_logit"]>b["p_logit"] for a,b in zip(rank4,rank4[1:]))
loss_pair = [focal,rank4[1]]

bands = []
edges = [0,.05,.08,.12,.18,.27,1]
for l,h in zip(edges,edges[1:]):
    subset = [r for r in nov if l < r["p_logit"] <= h]
    if subset:
        bands.append({**group(subset),"lower":l,"upper":h})
assert sum(x["n"] for x in bands)==1000 and sum(x["k"] for x in bands)==208

u_cols = [f"u_count_{i}" for i in range(5)]
ref_report = [report[r] for r in report if "2022-12" <= r <= "2023-03"]
ref_u = [sum(int(v[c]) for v in ref_report) for c in u_cols]
may_u = [int(report["2023-05"][c]) for c in u_cols]
nov_u = [int(report["2023-11"][c]) for c in u_cols]
old_b = sum(x["y"] for x in ref)
u_may = psi(ref_u,may_u)
u_nov = psi(ref_u,nov_u)
y_nov = psi([len(ref)-old_b,old_b],[1000-208,208])
assert abs(u_may["total"]-float(report["2023-05"]["u_psi"])) < 1e-9
assert abs(u_nov["total"]-float(report["2023-11"]["u_psi"])) < 1e-9
assert abs(y_nov["total"]-float(report["2023-11"]["y_psi"])) < 1e-9

def describe(r):
    g,l = r["gain_if_paid_eur"],r["loss_if_default_eur"]
    return {**r,"ev":value(r["p_recal"],g,l),"cutoff":g/(g+l)}

h = [describe(r) for r in test]
lowest = min((r for r in h if r["origin"]=="2024-07" and r["ev"]>20),
             key=lambda r: abs(r["p_recal"]-.065)+abs(r["ev"]-50)/30000)
higher = min((r for r in h if r["origin"]=="2024-07" and r["p_recal"]>lowest["p_recal"]+.007
              and r["ev"]>lowest["ev"]+100),
             key=lambda r: abs(r["p_recal"]-.08)+abs(r["ev"]-260)/30000)

with (root/"results"/"policy_comparison.csv").open(newline="",encoding="utf-8") as f:
    pol=[{k:float(v) if k!="policy" else v for k,v in x.items()} for x in csv.DictReader(f)]
with (root/"results"/"holdout_metrics.csv").open(newline="",encoding="utf-8") as f:
    scores=list(csv.DictReader(f))

case = {
    "focus":anchor, "rank4":rank4, "pair":loss_pair, "bands":bands,
    "months":{k:{**group(v),"groups":segment(v)} for k,v in [("apr",apr),("may",may),("oct",october),("nov",nov),("ref",ref),("cal",cal),("test",test)]},
    "mix_apr_may":separate(apr,may), "risk_oct_nov":separate(october,nov),
    "util_may":u_may, "util_nov":u_nov, "target_nov":y_nov,
    "a":a,"odds_mult":math.exp(a),"later_examples":[lowest,higher],
    "monthly":{k:report[k] for k in ("2023-04","2023-05","2023-10","2023-11")},
    "policy":pol,"scores":scores,
}
print(json.dumps(case,ensure_ascii=False,indent=2))
