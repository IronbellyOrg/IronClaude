"""Compare blind re-scores (scores-blind.json) with the original scores, bands and labels.
Input: scores-blind.json in this folder  {"item": [Size, Breadth, Unknowns, Consequence, Coupling, Authority, Options]}
Original scores and reference bands come from the Labelled set table of the framework doc.
Run from the repository root: uv run python .dev/issues/923/rescore/compare.py"""

import json
import re
import sys
from pathlib import Path

sys.path.insert(0, "scripts")
from complexity_facts import FACTORS, band  # noqa: E402

ORDER = ["Trivial", "Simple", "Medium", "Complex"]
rows = {}
for line in open("docs/reference/complexity-framework.md"):
    m = re.match(r"\| (\d+) \| (\w+) \| \w[\w-]* \| " + r"(\d) \| " * 7 + r"(\d+) \| (\w+) \| (\w+) \| (\w+) \|", line)
    if m:
        g = m.groups()
        rows[g[0]] = {"kind": g[1], "orig": [int(x) for x in g[2:9]], "sum": int(g[9]), "computed": g[10], "reference": g[11], "split": g[12]}
blind = json.load(open(Path(__file__).resolve().parent / "scores-blind.json"))
out = []
for item, sc in blind.items():
    r = rows[item]
    bb = band(dict(zip(FACTORS, sc)))
    ob = band(dict(zip(FACTORS, r["orig"])))
    assert ob == r["computed"], (item, ob, r["computed"])
    diffs = [abs(a - b) for a, b in zip(sc, r["orig"])]
    out.append(
        {
            "item": item,
            "kind": r["kind"],
            "split": r["split"],
            "blind": sc,
            "orig": r["orig"],
            "blind_sum": sum(sc),
            "orig_sum": r["sum"],
            "blind_band": bb,
            "script_band": ob,
            "reference_band": r["reference"],
            "factor_exact": sum(1 for d in diffs if d == 0),
            "factor_within1": sum(1 for d in diffs if d <= 1),
            "max_diff": max(diffs),
            "blind_eq_script": bb == ob,
            "blind_eq_ref": bb == r["reference"],
            "blind_ref_dist": abs(ORDER.index(bb) - ORDER.index(r["reference"])),
            "blind_script_dist": abs(ORDER.index(bb) - ORDER.index(ob)),
            "script_ref_dist": abs(ORDER.index(ob) - ORDER.index(r["reference"])),
        }
    )
print(json.dumps(out, indent=1))
n = len(out)
print("blind=script", sum(o["blind_eq_script"] for o in out), "/", n)
print("blind=reference", sum(o["blind_eq_ref"] for o in out), "/", n)
print("script=reference", sum(o["script_ref_dist"] == 0 for o in out), "/", n)
print("blind within1 of reference", sum(o["blind_ref_dist"] <= 1 for o in out), "/", n)
print("blind within1 of script", sum(o["blind_script_dist"] <= 1 for o in out), "/", n)
print("factors exact", sum(o["factor_exact"] for o in out), "/", 7 * n, " within1", sum(o["factor_within1"] for o in out), "/", 7 * n)
