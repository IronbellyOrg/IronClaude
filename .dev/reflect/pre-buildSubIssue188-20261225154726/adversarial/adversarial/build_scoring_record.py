"""Assemble scoring-record.json from the two evaluator pass files.

Usage: build_scoring_record.py <dir> [selected_base]
Reads qual-pass-1.json, qual-pass-2.json, quant.json, optional reconcile.json
({variant: {criterion_id: {claim, evidence, verdict}}}) and candidate-inputs.json.
Prints disagreements that still lack a reconciliation row and exits 1 if any.
"""
import json
import sys
from pathlib import Path

DIMS = {
    "COMP": "Completeness",
    "CORR": "Correctness",
    "STR": "Structure",
    "CLR": "Clarity",
    "RISK": "Risk Coverage",
    "INV": "Invariant & Edge Case Coverage",
}
IDS = [f"{p}-{n}" for p in DIMS for n in range(1, 6)]

d = Path(sys.argv[1])
load = lambda name: json.loads((d / name).read_text())
p1, p2 = load("qual-pass-1.json"), load("qual-pass-2.json")
order = load("candidate-inputs.json")
rec_path = d / "reconcile.json"
rec = json.loads(rec_path.read_text()) if rec_path.exists() else {}

variants, missing = [], []
for vid in order:
    rows1 = {r["id"]: r for r in p1["variants"][vid]["rows"]}
    rows2 = {r["id"]: r for r in p2["variants"][vid]["rows"]}
    assert sorted(rows1) == sorted(IDS) == sorted(rows2), f"bad id set for {vid}"
    final, reconciliation = {}, []
    for cid in IDS:
        a, b = rows1[cid], rows2[cid]
        if a["verdict"] == b["verdict"]:
            final[cid] = a["verdict"]
            continue
        fix = rec.get(vid, {}).get(cid)
        if not fix:
            missing.append((vid, cid, a["verdict"], a["evidence"], b["verdict"], b["evidence"]))
            continue
        final[cid] = fix["verdict"]
        reconciliation.append({
            "id": cid, "claim": fix["claim"], "evidence": fix["evidence"], "verdict": fix["verdict"],
            "pass_1_evidence": a["evidence"], "pass_2_evidence": b["evidence"],
        })
    subtotals = {name: sum(final.get(f"{p}-{n}") == "MET" for n in range(1, 6)) for p, name in DIMS.items()}
    total = sum(subtotals.values())
    quant = load("quant.json")[vid]
    q = quant["RC"] * 0.30 + quant["IC"] * 0.25 + quant["SR"] * 0.15 + quant["DC"] * 0.15 + quant["SC"] * 0.15
    variants.append({
        "id": vid,
        "pass_1": [rows1[c] for c in IDS],
        "pass_2": [rows2[c] for c in IDS],
        "reconciliation": reconciliation,
        "subtotals": subtotals,
        "total_met": total,
        "denominator": 30,
        "qual_score": total / 30,
        "quant_score": q,
        "variant_score": 0.5 * q + 0.5 * total / 30,
    })

if missing:
    for m in missing:
        print("DISAGREE", *m, sep=" | ")
    sys.exit(1)

inv = "Invariant & Edge Case Coverage"
suspended = all(v["subtotals"][inv] == 0 for v in variants)
for v in variants:
    v["eligible"] = suspended or v["subtotals"][inv] >= 1
ranked = sorted((v for v in variants if v["eligible"]), key=lambda v: -v["variant_score"])
selected = sys.argv[2] if len(sys.argv) > 2 else ranked[0]["id"]
record = {
    "schema": "adversarial-scoring/1",
    "variants": variants,
    "floor_suspended": suspended,
    "floor_warning": "Edge case floor suspended: no variant meets minimum coverage" if suspended else None,
    "selected_base": selected,
}
(d / "scoring-record.json").write_text(json.dumps(record, indent=1) + "\n")
for v in variants:
    print(v["id"], v["subtotals"], f"qual={v['qual_score']:.4f} quant={v['quant_score']:.4f} score={v['variant_score']:.4f}")
print("selected_base", selected)
