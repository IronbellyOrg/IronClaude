"""Assemble scoring-record.json from the two judge passes, the re-evaluation and quant.json.

Stdlib only. Reads files; writes only scoring-record.json. The selected base is the highest
combined score among eligible candidates; if the top two are within 0.05 the script stops, because
the debate-performance tiebreaker is then needed (a judgment step, not done here).
"""
import json
import sys
from pathlib import Path

FOLDER = Path(sys.argv[1])
ADV = FOLDER / "adversarial"
ROUNDS = ADV / "rounds"
DIM = {
    "COMP": "Completeness",
    "CORR": "Correctness",
    "STR": "Structure",
    "CLR": "Clarity",
    "RISK": "Risk Coverage",
    "INV": "Invariant & Edge Case Coverage",
}
ORDER = [f"{p}-{i}" for p in DIM for i in range(1, 6)]
cands = json.loads((ADV / "candidate-inputs.json").read_text())
quant = json.loads((ROUNDS / "quant.json").read_text())
reeval = json.loads((ROUNDS / "reeval.json").read_text())


def load(path):
    rows = {r["id"]: r for r in json.loads(path.read_text())}
    assert list(rows) and set(rows) == set(ORDER), path
    return [{k: rows[i][k] for k in ("id", "claim", "evidence", "verdict")} for i in ORDER]


variants = []
for n, cid in enumerate(cands, start=1):
    p1 = load(ROUNDS / f"pass-1-variant-{n}.json")
    p2 = load(ROUNDS / f"pass-2-variant-{n}.json")
    m1 = {r["id"]: r for r in p1}
    m2 = {r["id"]: r for r in p2}
    dis = [i for i in ORDER if m1[i]["verdict"] != m2[i]["verdict"]]
    re_rows = {r["id"]: r for r in reeval.get(cid, [])}
    assert set(re_rows) == set(dis), (cid, sorted(re_rows), dis)
    recon = []
    for i in dis:
        r = re_rows[i]
        recon.append({
            "id": i,
            "claim": r["claim"],
            "evidence": r["evidence"],
            "verdict": r["verdict"],
            "pass_1_evidence": m1[i]["evidence"],
            "pass_2_evidence": m2[i]["evidence"],
        })
    final = {i: (re_rows[i] if i in re_rows else m1[i]) for i in ORDER}
    sub = {d: 0 for d in DIM.values()}
    for i in ORDER:
        sub[DIM[i.split("-")[0]]] += final[i]["verdict"] == "MET"
    total = sum(sub.values())
    qual = total / 30
    q = quant[cid]["quant_score"] if "quant_score" in quant.get(cid, {}) else quant["variants"][cid]["quant_score"]
    inv = sub[DIM["INV"]]
    variants.append({
        "id": cid,
        "pass_1": p1,
        "pass_2": p2,
        "reconciliation": recon,
        "subtotals": sub,
        "total_met": total,
        "denominator": 30,
        "qual_score": qual,
        "quant_score": q,
        "variant_score": (q + qual) / 2,
        "eligible": inv >= 1,
    })

suspended = all(v["subtotals"][DIM["INV"]] == 0 for v in variants)
for v in variants:
    v["eligible"] = suspended or v["subtotals"][DIM["INV"]] >= 1
elig = sorted((v for v in variants if v["eligible"]), key=lambda v: -v["variant_score"])
margin = elig[0]["variant_score"] - elig[1]["variant_score"]
print("ranking:", [(v["id"], round(v["variant_score"], 6), v["total_met"]) for v in elig])
print("margin:", margin)
if margin < 0.05:
    sys.exit("top two within 0.05: tiebreaker needed (debate performance), stopping")
record = {
    "schema": "adversarial-scoring/1",
    "variants": variants,
    "floor_suspended": suspended,
    "floor_warning": "Edge case floor suspended: no variant meets minimum coverage" if suspended else None,
    "selected_base": elig[0]["id"],
}
(ADV / "scoring-record.json").write_text(json.dumps(record, indent=2) + "\n")
print("selected_base:", record["selected_base"])
