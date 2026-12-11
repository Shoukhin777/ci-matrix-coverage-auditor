# Created and owned by Shoukhin.
"""Audit required CI matrix coverage using normalized outcomes."""
import argparse
from collections import defaultdict
import json

STATUSES={"success","failure","running","queued","cancelled","skipped"}

def key(axes):
    if not isinstance(axes,dict) or not axes or len(axes)>32:
        raise ValueError("invalid matrix axes")
    if any(not isinstance(k,str) or not k.strip() or not isinstance(v,str) or not v.strip()
           or len(k)>128 or len(v)>128 for k,v in axes.items()):
        raise ValueError("axis names and values must be bounded nonempty strings")
    return tuple(sorted(axes.items()))

def audit(data):
    if not isinstance(data,dict):raise ValueError("object required")
    required=data.get("required");observations=data.get("observations")
    if not isinstance(required,list) or not required or len(required)>10000:
        raise ValueError("invalid required matrix")
    if not isinstance(observations,list) or len(observations)>50000:
        raise ValueError("invalid observation list")
    expected=set()
    for axes in required:
        k=key(axes)
        if k in expected:raise ValueError("duplicate required combination")
        expected.add(k)
    observed=defaultdict(list)
    for obs in observations:
        if not isinstance(obs,dict):raise ValueError("invalid observation")
        k=key(obs.get("axes"));s=obs.get("status")
        if not isinstance(s,str) or s not in STATUSES:
            raise ValueError("invalid observation status")
        observed[k].append(s)
    rows=[]
    for k in sorted(expected):
        values=observed.get(k,[])
        state="missing" if not values else "duplicate" if len(values)>1 else values[0]
        rows.append({"axes":dict(k),"status":state,"observations":sorted(values)})
    unexpected=[{"axes":dict(k),"observations":sorted(observed[k])} for k in sorted(set(observed)-expected)]
    return {"required_count":len(expected),"successful_count":sum(r["status"]=="success" for r in rows),
            "rows":rows,"unexpected":unexpected,
            "passed":not unexpected and all(r["status"]=="success" for r in rows)}

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("file");a=p.parse_args()
    try:
        with open(a.file,encoding="utf-8") as f:data=json.load(f)
        result=audit(data)
        print(json.dumps(result,indent=2))
        return 0 if result["passed"] else 1
    except (OSError,ValueError):p.error("invalid CI matrix inventory")
if __name__=="__main__":raise SystemExit(main())
