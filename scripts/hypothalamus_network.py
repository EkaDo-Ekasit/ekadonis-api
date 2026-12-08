#!/usr/bin/env python3
"""Qualitative hypothalamus network demonstrator; not a physiological simulator."""
import argparse, json, math
from pathlib import Path
DEFAULT_SPEC=Path("research/hypothalamus/NETWORK_MODEL.json")

def load_graph(path=DEFAULT_SPEC):
    spec=json.loads(Path(path).read_text(encoding="utf-8"))
    if spec.get("mode")!="SIMULATION_ONLY": raise ValueError("Only SIMULATION_ONLY graphs accepted")
    nodes={n["id"]:n for n in spec["nodes"]}
    for e in spec["edges"]:
        if e["from"] not in nodes or e["to"] not in nodes or e["sign"] not in (-1,1):
            raise ValueError("Invalid edge or endpoint: "+str(e))
    return spec,nodes,spec["edges"]

def simulate(steps=12,perturbations=None,graph_path=DEFAULT_SPEC):
    spec,nodes,edges=load_graph(graph_path); perturbations=perturbations or {}
    unknown=set(perturbations)-set(nodes)
    if unknown: raise ValueError("Unknown node(s): "+", ".join(sorted(unknown)))
    if any(not -1<=float(v)<=1 for v in perturbations.values()):
        raise ValueError("Inputs must be normalized to [-1,1]")
    incoming={k:[] for k in nodes}
    for e in edges: incoming[e["to"]].append(e)
    state={k:0.0 for k in nodes}; history=[dict(state)]
    for _ in range(steps):
        nxt={}
        for key in nodes:
            total=float(perturbations.get(key,0.0))
            for e in incoming[key]: total+=e["sign"]*0.25*state[e["from"]]
            nxt[key]=max(-1.0,min(1.0,0.75*state[key]+0.25*math.tanh(total)))
        state=nxt; history.append(dict(state))
    return {"module":spec["module"],"mode":spec["mode"],"interpretation":"QUALITATIVE_ILLUSTRATION_NOT_MEASUREMENT","steps":steps,"history":history}

def self_test():
    r=simulate(4,{"LIGHT_INPUT":1.0})
    assert len(r["history"])==5 and r["history"][-1]["SCN"]>0
    assert all(-1<=v<=1 for frame in r["history"] for v in frame.values())
    for bad in ({"NOT_A_NODE":1},{"LIGHT_INPUT":2}):
        try: simulate(1,bad)
        except ValueError: pass
        else: raise AssertionError("Invalid input was not rejected")
    print("PASS: bounded propagation, light-to-SCN influence and invalid-input guards.")
    print("NOTICE: coefficients are illustrative; no physiological calibration is claimed.")

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--steps",type=int,default=12)
    p.add_argument("--input",action="append",default=[],metavar="NODE=VALUE")
    p.add_argument("--self-test",action="store_true")
    a=p.parse_args()
    if a.self_test: self_test()
    else:
        inputs={}
        for item in a.input:
            k,v=item.split("=",1); inputs[k]=float(v)
        print(json.dumps(simulate(a.steps,inputs),indent=2))
