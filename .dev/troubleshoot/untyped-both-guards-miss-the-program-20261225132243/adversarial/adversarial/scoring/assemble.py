"""Build scoring-record.json from pass-1.json, pass-2.json and reconcile.json.

Run with no reconcile.json present to list the disagreements only.
reconcile.json: {"variant-N": {"CRIT-ID": {"claim": ..., "evidence": ..., "verdict": ...}}}
"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).parent
ORDER = json.loads((HERE.parent / "candidate-inputs.json").read_text())
DIMS = {
    "COMP": "Completeness", "CORR": "Correctness", "STR": "Structure",
    "CLR": "Clarity", "RISK": "Risk Coverage", "INV": "Invariant & Edge Case Coverage",
}
IDS = [f"{p}-{i}" for p in DIMS for i in range(1, 6)]
# quantitative layer, computed in base-selection.md (RC, IC, SR, DC, SC)
QUANT = {
    "variant-1": 0.30 * 1 + 0.25 * (1 - 1 / 20) + 0.15 * 1 + 0.15 * 1 + 0.15 * 1,
    "variant-2": 0.30 * 1 + 0.25 * 1 + 0.15 * 1 + 0.15 * 1 + 0.15 * 1,
    "variant-3": 0.30 * 1 + 0.25 * (1 - 1 / 18) + 0.15 * 1 + 0.15 * (1 / 3) + 0.15 * 1,
}
p1 = json.loads((HERE / "pass-1.json").read_text())
p2 = json.loads((HERE / "pass-2.json").read_text())
for name, p in (("pass-1", p1), ("pass-2", p2)):
    for v in ORDER:
        got = [r["id"] for r in p[v]]
        assert sorted(got) == sorted(IDS), f"{name} {v}: ids differ {set(got) ^ set(IDS)}"
rec_path = HERE / "reconcile.json"
rec = json.loads(rec_path.read_text()) if rec_path.exists() else None
variants = []
for v in ORDER:
    a = {r["id"]: r for r in p1[v]}
    b = {r["id"]: r for r in p2[v]}
    diff = [i for i in IDS if a[i]["verdict"] != b[i]["verdict"]]
    if rec is None:
        for i in diff:
            print(f"{v} {i}\n  P1 {a[i]['verdict']}: {a[i]['evidence']}\n  P2 {b[i]['verdict']}: {b[i]['evidence']}")
        continue
    assert sorted(rec.get(v, {})) == sorted(diff), f"{v}: reconcile ids {sorted(rec.get(v, {}))} != {sorted(diff)}"
    recon = [
        {"id": i, **rec[v][i], "pass_1_evidence": a[i]["evidence"], "pass_2_evidence": b[i]["evidence"]}
        for i in diff
    ]
    final = {i: (rec[v][i]["verdict"] if i in diff else a[i]["verdict"]) for i in IDS}
    sub = {d: sum(final[f"{p}-{n}"] == "MET" for n in range(1, 6)) for p, d in DIMS.items()}
    total = sum(sub.values())
    variants.append({
        "id": v, "pass_1": [a[i] for i in IDS], "pass_2": [b[i] for i in IDS], "reconciliation": recon,
        "subtotals": sub, "total_met": total, "denominator": 30, "qual_score": total / 30,
        "quant_score": QUANT[v], "variant_score": (QUANT[v] + total / 30) / 2,
    })
if rec is None:
    sys.exit(0)
suspended = all(x["subtotals"][DIMS["INV"]] == 0 for x in variants)
for x in variants:
    x["eligible"] = suspended or x["subtotals"][DIMS["INV"]] >= 1
best = max((x for x in variants if x["eligible"]), key=lambda x: x["variant_score"])
record = {
    "schema": "adversarial-scoring/1", "variants": variants, "floor_suspended": suspended,
    "floor_warning": "Edge case floor suspended: no variant meets minimum coverage" if suspended else None,
    "selected_base": best["id"],
}
(HERE.parent / "scoring-record.json").write_text(json.dumps(record, indent=1) + "\n")
for x in variants:
    print(x["id"], x["subtotals"], x["total_met"], round(x["quant_score"], 6), round(x["variant_score"], 6), x["eligible"])
print("selected", best["id"])
