"""Compare gpt-6.1-sol holdout re-scores (batch a + b) with original scores, script bands and labels.
Inputs: scores-holdout.json and scores-holdout-b.json in this folder.
Run from the repository root: uv run python .dev/issues/923/rescore/compare-all12.py"""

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

new = {}
for f in ("scores-holdout.json", "scores-holdout-b.json"):
    new.update(json.load(open(Path(__file__).resolve().parent / f)))
assert len(new) == 12, len(new)
assert all(rows[i]["split"] == "holdout" for i in new)
assert {i for i, r in rows.items() if r["split"] == "holdout"} == set(new)


def same(a, b):
    return a == b or (a == "Trivial" and b == "Simple")


def run(items):
    out = []
    for item in items:
        sc = new[item]
        r = rows[item]
        nb = band(dict(zip(FACTORS, sc)))
        ob = band(dict(zip(FACTORS, r["orig"])))
        assert ob == r["computed"], (item, ob, r["computed"])
        d = [b - a for a, b in zip(r["orig"], sc)]  # new minus orig
        out.append(
            dict(item=item, kind=r["kind"], new=sc, orig=r["orig"], new_sum=sum(sc), orig_sum=r["sum"], new_band=nb,
                 script_band=ob, ref=r["reference"], diffs=d,
                 eq=sum(1 for x in d if x == 0), w1=sum(1 for x in d if abs(x) <= 1),
                 new_eq_script=nb == ob, new_eq_script_t=same(nb, ob), new_eq_ref=nb == r["reference"], new_eq_ref_t=same(nb, r["reference"]),
                 script_eq_ref=ob == r["reference"],
                 new_ref_dist=abs(ORDER.index(nb) - ORDER.index(r["reference"])),
                 new_script_dist=abs(ORDER.index(nb) - ORDER.index(ob)),
                 script_ref_dist=abs(ORDER.index(ob) - ORDER.index(r["reference"]))))
    return out


def summary(tag, out):
    n = len(out)
    print(f"== {tag} (n={n})")
    print(" new=script strict", sum(o["new_eq_script"] for o in out), " trivial=simple", sum(o["new_eq_script_t"] for o in out), " within1", sum(o["new_script_dist"] <= 1 for o in out))
    print(" new=label strict", sum(o["new_eq_ref"] for o in out), " trivial=simple", sum(o["new_eq_ref_t"] for o in out), " within1", sum(o["new_ref_dist"] <= 1 for o in out))
    print(" script=label", sum(o["script_eq_ref"] for o in out), " within1", sum(o["script_ref_dist"] <= 1 for o in out))
    print(" factors equal", sum(o["eq"] for o in out), "/", 7 * n, " within1", sum(o["w1"] for o in out), "/", 7 * n)
    for fi, f in enumerate(FACTORS):
        ds = [o["diffs"][fi] for o in out]
        print(f"  {f}: differs {sum(1 for x in ds if x)} of {n}; by 2+: {sum(1 for x in ds if abs(x) >= 2)}; new higher {sum(1 for x in ds if x > 0)}, lower {sum(1 for x in ds if x < 0)}")


b_items = ["438", "551", "571", "573", "607", "610", "926"]
a_items = ["290", "320", "324", "375", "387"]
ob = run(b_items)
for o in ob:
    print(o["item"], o["kind"], "new", o["new"], o["new_sum"], o["new_band"], "| orig", o["orig"], o["orig_sum"], o["script_band"], "| ref", o["ref"], "| eq", o["eq"], "w1", o["w1"], "diffs", o["diffs"])
summary("batch b", ob)
oa = run(a_items)
summary("batch a", oa)
allo = run(sorted(new, key=int))
summary("all 12", allo)
print("per reference band (all 12): ref -> new band counts")
for refb in ("Simple", "Medium", "Complex"):
    sub = [o for o in allo if o["ref"] == refb]
    print(" ", refb, len(sub), {b: sum(1 for o in sub if o["new_band"] == b) for b in ORDER}, "script:", {b: sum(1 for o in sub if o["script_band"] == b) for b in ORDER})
print("new band distribution all 12:", {b: sum(1 for o in allo if o["new_band"] == b) for b in ORDER})
print("ref distribution all 12:", {b: sum(1 for o in allo if o["ref"] == b) for b in ORDER})
print("sums new", sorted(o["new_sum"] for o in allo))
