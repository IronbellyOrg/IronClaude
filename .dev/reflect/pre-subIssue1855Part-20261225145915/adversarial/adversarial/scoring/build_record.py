"""Assemble scoring-record.json from the two pass files, the re-evaluated disagreements and quant.json."""
import json
import sys
from pathlib import Path

D = Path(sys.argv[1])
ORDER = json.loads((D / "candidate-inputs.json").read_text())
DIMS = {
    "COMP": "Completeness", "CORR": "Correctness", "STR": "Structure",
    "CLR": "Clarity", "RISK": "Risk Coverage", "INV": "Invariant & Edge Case Coverage",
}
# Re-evaluation of each criterion where the passes disagree (explicit comparison of both evidences); verdict is final.
RECONCILE = {
    "variant-2": {
        "COMP-1": {
            "claim": "Covers all explicit requirements from source input is not met in variant-2",
            "evidence": "variant-2-original.md:49 says it compared all seven acceptance checks and that 'The remaining acceptance areas have corresponding tasks', but it gives no line evidence for that clearance and has no finding on the reader case file, the layout acceptance check 4 names; its own advocate conceded the miss (debate/round1-advocate-2.md:25). A stated comparison without evidence does not show coverage, so pass 2 stands.",
            "verdict": "NOT MET",
        },
        "CORR-3": {
            "claim": "Terminology used consistently and accurately throughout is met in variant-2",
            "evidence": "variant-2-original.md:37 'F3. Medium, non-blocking' and :63 severity MAJOR with blocking false and a claim that starts 'Medium:'. In the findings block format a MAJOR finding that is not blocking is how a Medium finding is written, so the two lines say the same thing; the other grade words and task names match between headings and block (:16, :27, :61-62). Pass 2 stands.",
            "verdict": "MET",
        },
    },
}

p1 = json.loads((D / "scoring/pass-1.json").read_text())["variants"]
p2 = json.loads((D / "scoring/pass-2.json").read_text())["variants"]
quant = json.loads((D / "scoring/quant.json").read_text())

variants = []
for vid in ORDER:
    a = {r["id"]: r for r in p1[vid]}
    b = {r["id"]: r for r in p2[vid]}
    recon, final = [], {}
    for key, row in a.items():
        if row["verdict"] != b[key]["verdict"]:
            r = dict(RECONCILE[vid][key], id=key, pass_1_evidence=row["evidence"], pass_2_evidence=b[key]["evidence"])
            recon.append(r)
            final[key] = r["verdict"]
        else:
            final[key] = row["verdict"]
    subtotals = {name: 0 for name in DIMS.values()}
    for key, verdict in final.items():
        subtotals[DIMS[key.split("-")[0]]] += verdict == "MET"
    total = sum(subtotals.values())
    q = quant[vid]["quant_score"]
    variants.append({
        "id": vid, "pass_1": p1[vid], "pass_2": p2[vid], "reconciliation": recon,
        "subtotals": subtotals, "total_met": total, "denominator": 30,
        "qual_score": total / 30, "quant_score": q, "variant_score": (q + total / 30) / 2,
        "eligible": subtotals["Invariant & Edge Case Coverage"] >= 1,
    })
suspended = all(v["subtotals"]["Invariant & Edge Case Coverage"] == 0 for v in variants)
if suspended:
    for v in variants:
        v["eligible"] = True
best = max((v for v in variants if v["eligible"]), key=lambda v: v["variant_score"])
record = {
    "schema": "adversarial-scoring/1", "variants": variants, "floor_suspended": suspended,
    "floor_warning": "Edge case floor suspended: no variant meets minimum coverage" if suspended else None,
    "selected_base": best["id"],
}
(D / "scoring-record.json").write_text(json.dumps(record, indent=1) + "\n")
for v in variants:
    print(v["id"], v["subtotals"], v["total_met"], round(v["quant_score"], 4), round(v["variant_score"], 4), v["eligible"], len(v["reconciliation"]))
print("selected", best["id"])
