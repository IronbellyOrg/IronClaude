"""Build candidate-inputs/scoring-record.json for the issue 1420 adversarial comparison (stdlib only).

usage:
  build_record.py disagreements   -> writes scoring/disagreements.json (rows the two passes disagree on)
  build_record.py build           -> reads scoring/reconciliation.json, writes ../scoring-record.json,
                                     ../tiebreak.json and prints the ranking
Inputs: scoring/pass-1.json, scoring/pass-2.json, scoring/quant.json, debate/scoring-matrix-round3.md
"""

import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent  # .../adversarial/adversarial
DIMS = {
    "COMP": "Completeness",
    "CORR": "Correctness",
    "STR": "Structure",
    "CLR": "Clarity",
    "RISK": "Risk Coverage",
    "INV": "Invariant & Edge Case Coverage",
}
CANDS = json.loads((ROOT / "candidate-inputs.json").read_text())
p1 = json.loads((HERE / "pass-1.json").read_text())
p2 = json.loads((HERE / "pass-2.json").read_text())


def by_id(rows):
    return {r["id"]: r for r in rows}


def disagreements(c):
    a, b = by_id(p1[c]), by_id(p2[c])
    return sorted(k for k in a if a[k]["verdict"] != b[k]["verdict"])


mode = sys.argv[1]
if mode == "disagreements":
    out = {}
    for c in CANDS:
        a, b = by_id(p1[c]), by_id(p2[c])
        out[c] = [{"id": k, "pass_1": a[k], "pass_2": b[k]} for k in disagreements(c)]
    (HERE / "disagreements.json").write_text(json.dumps(out, indent=1))
    print({c: len(v) for c, v in out.items()})
    sys.exit(0)

quant = json.loads((HERE / "quant.json").read_text())
rec_path = HERE / "reconciliation.json"
recon = json.loads(rec_path.read_text()) if rec_path.exists() else {}
variants = []
for c in CANDS:
    a, b = by_id(p1[c]), by_id(p2[c])
    dis = disagreements(c)
    rr = by_id(recon.get(c, []))
    if set(rr) != set(dis):
        sys.exit(f"{c}: reconciliation ids {sorted(rr)} != disagreements {dis}")
    rows = []
    for k in dis:
        rows.append(
            {
                "id": k,
                "claim": rr[k]["claim"],
                "evidence": rr[k]["evidence"],
                "verdict": rr[k]["verdict"],
                "pass_1_evidence": a[k]["evidence"],
                "pass_2_evidence": b[k]["evidence"],
            }
        )
    final = {k: (rr[k] if k in rr else a[k]) for k in a}
    sub = {name: 0 for name in DIMS.values()}
    for k, r in final.items():
        sub[DIMS[k.split("-")[0]]] += r["verdict"] == "MET"
    total = sum(sub.values())
    qual = total / 30
    q = quant[c]["quant_score"]
    variants.append(
        {
            "id": c,
            "pass_1": p1[c],
            "pass_2": p2[c],
            "reconciliation": rows,
            "subtotals": sub,
            "total_met": total,
            "denominator": 30,
            "qual_score": qual,
            "quant_score": q,
            "variant_score": (q + qual) / 2,
            "eligible": None,
            "_corr": sub["Correctness"],
            "_inv": sub["Invariant & Edge Case Coverage"],
        }
    )

suspended = all(v["_inv"] == 0 for v in variants)
for v in variants:
    v["eligible"] = suspended or v["_inv"] >= 1

# debate points won per variant (scoring matrix, round 3)
won = {c: 0 for c in CANDS}
for line in (ROOT / "debate" / "scoring-matrix-round3.md").read_text().splitlines():
    m = re.match(r"\| [SCX]-\d+ \| ([ABC]) \|", line)
    if m and m[1] in won:
        won[m[1]] += 1

elig = [v for v in variants if v["eligible"]]
elig.sort(key=lambda v: -v["variant_score"])
tb = {"applied": False, "level": None, "reason": "margin 0.05 or more"}
sel = elig[0]
if len(elig) > 1 and abs(elig[0]["variant_score"] - elig[1]["variant_score"]) < 0.05:
    top2 = elig[:2]
    tb["applied"] = True
    if won[top2[0]["id"]] != won[top2[1]["id"]]:
        sel = max(top2, key=lambda v: won[v["id"]])
        tb.update(level=1, reason="debate points won")
    elif top2[0]["_corr"] != top2[1]["_corr"]:
        sel = max(top2, key=lambda v: v["_corr"])
        tb.update(level=2, reason="correctness criteria met")
    else:
        sel = min(top2, key=lambda v: CANDS.index(v["id"]))
        tb.update(level=3, reason="input order")
record = {
    "schema": "adversarial-scoring/1",
    "variants": [{k: v for k, v in x.items() if not k.startswith("_")} for x in variants],
    "floor_suspended": suspended,
    "floor_warning": "Edge case floor suspended: no variant meets minimum coverage" if suspended else None,
    "selected_base": sel["id"],
}
(ROOT / "scoring-record.json").write_text(json.dumps(record, indent=1))
info = {
    "debate_points_won": won,
    "tiebreaker": tb,
    "ranking": [(v["id"], round(v["variant_score"], 4), v["total_met"], v["_corr"], v["_inv"], v["eligible"]) for v in sorted(variants, key=lambda v: -v["variant_score"])],
    "selected_base": sel["id"],
    "margin_top2": round(abs(elig[0]["variant_score"] - elig[1]["variant_score"]), 4) if len(elig) > 1 else None,
}
(ROOT / "tiebreak.json").write_text(json.dumps(info, indent=1))
print(json.dumps(info))
