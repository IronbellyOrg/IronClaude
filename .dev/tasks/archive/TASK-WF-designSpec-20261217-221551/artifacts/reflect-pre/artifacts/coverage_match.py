"""Wave 1B matcher for the UC-1 reflect run (deterministic, no model). Run: uv run --no-project python -I <this file>."""
import json
import re

PKG = ".dev/tasks/to-do/TASK-WF-designSpec-20261217-221551"
OUT = PKG + "/artifacts/reflect-pre/artifacts"
SPEC = open(PKG + "/source.md", encoding="utf-8").read().splitlines()
PLAN = open(PKG + "/TASK-WF-designSpec-20261217-221551.md", encoding="utf-8").read()
STOP = set(
    "a an the and or but nor of to in on at by for from with as is are was were be been being it its this that these those "
    "not no only never one two if then than so such into onto up out over under also can may must shall will would should "
    "each any all both either which who whom what when where while there their his her they them we you i do does did has have had".split()
)


def words(text):
    return {w for w in re.findall(r"[a-z0-9]+", text.casefold()) if len(w) >= 2 and w not in STOP}


# tasklist items: the Constraints block and each task section
items = {}
parts = re.split(r"^(?=## (?:Task \d+:|Constraints))", PLAN, flags=re.M)
for part in parts:
    m = re.match(r"## (Task \d+|Constraints)", part)
    if m:
        items[m.group(1)] = part

# parsed rows (Pass 1): REQ-<n> ids defined in the spec body, matched by exact id in the tasklist
spec_text = "\n".join(SPEC)
parsed_ids = sorted(set(re.findall(r"\bREQ-\d+\b", "\n".join(SPEC[391:398]))))
matrix = []
for rid in parsed_ids:
    hit = [k for k, v in items.items() if re.search(r"\b" + rid + r"\b", v)]
    matrix.append({"id": rid, "source": "parsed", "method": "exact" if hit else "none", "tasks": hit})

rows = json.load(open(OUT + "/inferred-rows.json", encoding="utf-8"))
valid, dropped = [], []
for r in rows:
    line = SPEC[r["line"] - 1]
    if r["quote"] not in line:
        dropped.append(r["id"])
        continue
    qw = words(r["quote"])
    best = ("none", 0.0)
    for k, v in items.items():
        ratio = len(qw & words(v)) / len(qw)
        if ratio > best[1]:
            best = (k, ratio)
    ok = best[1] >= 0.6
    matrix.append({"id": r["id"], "source": "inferred", "method": "containment" if ok else "none",
                   "tasks": [best[0]] if ok else [], "best": best[0], "ratio": round(best[1], 3), "line": r["line"]})
    valid.append(r["id"])

parsed = [m for m in matrix if m["source"] == "parsed"]
inferred = [m for m in matrix if m["source"] == "inferred"]
pm = sum(1 for m in parsed if m["method"] != "none")
im = sum(1 for m in inferred if m["method"] != "none")
res = {
    "parsed_total": len(parsed), "parsed_mapped": pm,
    "coverage_pct": round(pm / len(parsed), 4) if parsed else None,
    "inferred_total": len(inferred), "inferred_mapped": im,
    "coverage_pct_union": round((pm + im) / (len(parsed) + len(inferred)), 4),
    "unmapped_union": [m["id"] for m in matrix if m["method"] == "none"],
    "S_dev_density": round((len(parsed) + len(inferred) - pm - im) / (len(parsed) + len(inferred)), 4),
    "dropped_invalid_quotes": dropped,
    "coverage_degraded": "parsed-sparse" if len(inferred) > len(parsed) else None,
    "matrix": matrix,
}
json.dump(res, open(OUT + "/coverage-matrix.json", "w", encoding="utf-8"), indent=1)
print(json.dumps({k: v for k, v in res.items() if k != "matrix"}))
for m in matrix:
    print(m["id"], m["source"], m["method"], m["tasks"], m.get("best", ""), m.get("ratio", ""))
