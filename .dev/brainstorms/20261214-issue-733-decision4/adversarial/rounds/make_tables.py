"""Emit the quantitative table and the position-bias log as Markdown (stdout). Read-only, stdlib only."""
import json
import sys
from pathlib import Path

F = Path(sys.argv[1]) / "adversarial"
which = sys.argv[2]
cands = json.loads((F / "candidate-inputs.json").read_text())
if which == "quant":
    q = json.loads((F / "rounds" / "quant.json").read_text())["variants"]
    print("| Metric | Weight | " + " | ".join(cands) + " |")
    print("|---|---|" + "---|" * len(cands))
    for key, w in (("rc", "0.30"), ("ic", "0.25"), ("sr", "0.15"), ("dc", "0.15"), ("sc", "0.15")):
        print(f"| {key} | {w} | " + " | ".join(f"{q[c][key]:.6f}" for c in cands) + " |")
    print("| **quant_score** | | " + " | ".join(f"**{q[c]['quant_score']:.6f}**" for c in cands) + " |")
elif which == "bias":
    dis = json.loads((F / "rounds" / "disagreements.json").read_text())
    rec = json.loads((F / "scoring-record.json").read_text())
    final = {}
    for v in rec["variants"]:
        for r in v["reconciliation"]:
            final[(v["id"], r["id"])] = r["verdict"]
    print("| Criterion | Variant | Pass 1 (forward) | Pass 2 (reverse) | Agreement | Final (re-evaluation) |")
    print("|---|---|---|---|---|---|")
    changed = 0
    n = 0
    for c in cands:
        for r in dis[c]:
            n += 1
            f = final[(c, r["id"])]
            print(f"| {r['id']} | {c} | {r['pass_1']['verdict']} | {r['pass_2']['verdict']} | DISAGREE | {f} |")
    print()
    print(f"Disagreements re-evaluated: {n}")
    # a verdict 'changed' means the re-evaluation matched neither? with two values it always matches one;
    # count how often it sided with pass 2.
    side2 = sum(1 for c in cands for r in dis[c] if final[(c, r['id'])] == r['pass_2']['verdict'])
    print(f"Final verdict equals pass 2 in {side2} cases and pass 1 in {n - side2} cases (a binary verdict cannot differ from both).")
