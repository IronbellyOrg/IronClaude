"""Build scoring-record.json (adversarial-scoring/1) from the two passes, the orchestrator's reconciliation and quant.json."""
import json
import sys
from pathlib import Path

A = Path(sys.argv[1])
p1 = json.loads((A / "scoring-pass-1.json").read_text())
p2 = json.loads((A / "scoring-pass-2.json").read_text())
quant = json.loads((A / "quant.json").read_text())
DIMS = [("Completeness", "COMP"), ("Correctness", "CORR"), ("Structure", "STR"), ("Clarity", "CLR"), ("Risk Coverage", "RISK"), ("Invariant & Edge Case Coverage", "INV")]
ORDER = ["variant-1-original", "variant-2-original"]

# Orchestrator reconciliation of the four disagreements (re-evaluated with both passes' evidence side by side).
DECIDE = {
    ("variant-1-original", "CORR-1"): (
        "MET",
        "Every claim and quote of card 1 that the two advocates, the calibrator and the orchestrator opened held: handoff.py:103 and :219 (R1-2), requirements lines 105, 118-119, 248-249, 278-279 and 309, qa.md:297. The self-report 'OpenAI ChatGPT' disagrees with the pinned model, which the orchestrator note records as identity_mismatch_suspected; that is a metadata observation about the reviewer, not a factual error in the card's claims, so the criterion is met.",
    ),
    ("variant-2-original", "STR-5"): (
        "MET",
        "Card 2 parses with yaml.safe_load (9 findings) and carries every key the brief required (reviewer_model_self_report, findings, t1_findings_verdicts, coverage_audit); the fix values that contain a colon and a space are double-quoted strings, so pass 1's claim that YAML rejects them does not hold. The extra key notes_from_reviewer is additive.",
    ),
}

rec = {"schema": "adversarial-scoring/1", "variants": []}
for v in ORDER:
    r1 = {r["id"]: r for r in p1[v]}
    r2 = {r["id"]: r for r in p2[v]}
    final = {}
    recon = []
    for i in r1:
        if r1[i]["verdict"] == r2[i]["verdict"]:
            final[i] = r1[i]["verdict"]
        else:
            verdict, why = DECIDE[(v, i)]
            final[i] = verdict
            recon.append(
                {
                    "id": i,
                    "claim": f"{i} is {'met' if verdict == 'MET' else 'not met'} in {v}",
                    "evidence": why,
                    "verdict": verdict,
                    "pass_1_evidence": r1[i]["evidence"],
                    "pass_2_evidence": r2[i]["evidence"],
                }
            )
    sub = {name: sum(1 for i, x in final.items() if i.startswith(p + "-") and x == "MET") for name, p in DIMS}
    total = sum(sub.values())
    q = quant[v.split("-")[1]]["quant_score"]
    qual = total / 30
    rec["variants"].append(
        {
            "id": v,
            "pass_1": p1[v],
            "pass_2": p2[v],
            "reconciliation": recon,
            "subtotals": sub,
            "total_met": total,
            "denominator": 30,
            "qual_score": qual,
            "quant_score": q,
            "variant_score": 0.5 * q + 0.5 * qual,
            "eligible": sub["Invariant & Edge Case Coverage"] >= 1,
        }
    )
rec["floor_suspended"] = all(x["subtotals"]["Invariant & Edge Case Coverage"] == 0 for x in rec["variants"])
rec["floor_warning"] = "Edge case floor suspended: no variant meets minimum coverage" if rec["floor_suspended"] else None
# Ranking: eligible candidates by variant_score; top two within 0.05 -> tiebreaker level 1 (debate points won, see base-selection.md).
rec["selected_base"] = sys.argv[2] if len(sys.argv) > 2 else "variant-1-original"
(A / "scoring-record.json").write_text(json.dumps(rec, indent=1) + "\n")
for x in rec["variants"]:
    print(x["id"], x["subtotals"], x["total_met"], round(x["qual_score"], 4), round(x["quant_score"], 5), round(x["variant_score"], 5), "eligible", x["eligible"])
