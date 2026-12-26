"""Assemble scoring-record.json (scoring-protocol A.6) from the two judge passes.

Usage: assemble_record.py <adversarial-dir> [--selected <id>]
Reads scoring/pass-1.json, scoring/pass-2.json, scoring/quant.json and, when present,
scoring/reconciliation.json ({variant: [{id, claim, evidence, verdict}]}).
Without a complete reconciliation it prints the disagreements and exits 2.
"""
import json
import sys
from pathlib import Path

adv = Path(sys.argv[1])
sc = adv / "scoring"
ids = json.loads((adv / "candidate-inputs.json").read_text())
p1 = json.loads((sc / "pass-1.json").read_text())["variants"]
p2 = json.loads((sc / "pass-2.json").read_text())["variants"]
quant = json.loads((sc / "quant.json").read_text())
rec_path = sc / "reconciliation.json"
recon_in = json.loads(rec_path.read_text()) if rec_path.exists() else {}

DIMS = {
    "COMP": "Completeness",
    "CORR": "Correctness",
    "STR": "Structure",
    "CLR": "Clarity",
    "RISK": "Risk Coverage",
    "INV": "Invariant & Edge Case Coverage",
}
ORDER = [f"{p}-{i}" for p in DIMS for i in range(1, 6)]

variants, open_items = [], {}
for vid in ids:
    a = {r["id"]: r for r in p1[vid]}
    b = {r["id"]: r for r in p2[vid]}
    assert sorted(a) == sorted(ORDER) == sorted(b), f"{vid}: pass rows are not the 30 ids"
    given = {r["id"]: r for r in recon_in.get(vid, [])}
    recon, final = [], {}
    for cid in ORDER:
        if a[cid]["verdict"] == b[cid]["verdict"]:
            final[cid] = a[cid]["verdict"]
            continue
        if cid not in given:
            open_items.setdefault(vid, []).append(
                {"id": cid, "pass_1": a[cid], "pass_2": b[cid]}
            )
            continue
        g = given[cid]
        recon.append(
            {
                "id": cid,
                "claim": g["claim"],
                "evidence": g["evidence"],
                "verdict": g["verdict"],
                "pass_1_evidence": a[cid]["evidence"],
                "pass_2_evidence": b[cid]["evidence"],
            }
        )
        final[cid] = g["verdict"]
    if vid in open_items:
        continue
    subtotals = {
        name: sum(final[f"{p}-{i}"] == "MET" for i in range(1, 6)) for p, name in DIMS.items()
    }
    total = sum(subtotals.values())
    q = quant[vid]["quant_score"]
    variants.append(
        {
            "id": vid,
            "pass_1": [a[c] for c in ORDER],
            "pass_2": [b[c] for c in ORDER],
            "reconciliation": recon,
            "subtotals": subtotals,
            "total_met": total,
            "denominator": 30,
            "qual_score": total / 30,
            "quant_score": q,
            "variant_score": 0.5 * q + 0.5 * total / 30,
        }
    )

if open_items:
    (sc / "disagreements.json").write_text(json.dumps(open_items, indent=2) + "\n")
    print(json.dumps({v: [x["id"] for x in xs] for v, xs in open_items.items()}))
    sys.exit(2)

inv = "Invariant & Edge Case Coverage"
suspended = all(v["subtotals"][inv] == 0 for v in variants)
for v in variants:
    v["eligible"] = suspended or v["subtotals"][inv] >= 1
eligible = [v for v in variants if v["eligible"]]
selected = sys.argv[sys.argv.index("--selected") + 1] if "--selected" in sys.argv else max(
    eligible, key=lambda v: v["variant_score"]
)["id"]
record = {
    "schema": "adversarial-scoring/1",
    "variants": variants,
    "floor_suspended": suspended,
    "floor_warning": "Edge case floor suspended: no variant meets minimum coverage"
    if suspended
    else None,
    "selected_base": selected,
}
(adv / "scoring-record.json").write_text(json.dumps(record, indent=2) + "\n")
print(
    json.dumps(
        {v["id"]: [v["total_met"], round(v["variant_score"], 6), v["eligible"]] for v in variants}
        | {"selected": selected, "floor_suspended": suspended}
    )
)
