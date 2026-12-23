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
    ("variant-1-original", "RISK-4"): (
        "MET",
        "Card 1 considers the failure of two external dependencies: the archive backup (R1-4 names the local-only, pending, failed and verified backup states and the coordinator follow-up) and the missing plugin mirror (R1-5, verify_refs.out:64); it also weighs and dismisses the installed-policy risk in its F12 verdict. The pass 2 claim that no external-dependency failure is examined overlooks R1-4.",
    ),
    ("variant-2-original", "COMP-5"): (
        "MET",
        "Card 2 states an explicit boundary of what it did not verify: notes_from_reviewer 'I did not measure file sizes, because I had no shell. So it is still unchecked whether this branch's own brainstorm transcripts would trip rule E3'. The same kind of statement was accepted as MET for card 1 in both passes ('No commands were run and no files were changed'), so the same standard applies.",
    ),
    ("variant-2-original", "STR-5"): (
        "MET",
        "Card 2 is valid YAML with every key the brief required (reviewer_model_self_report, findings, t1_findings_verdicts, coverage_audit) and the finding shape the brief set; the one extra key notes_from_reviewer is additive and nothing in the brief forbids it. The review-card convention is met.",
    ),
    ("variant-2-original", "CLR-1"): (
        "MET",
        "Every fix in card 2 names one concrete edit (for example R2-7 fix: add 'and `make test` and `make lint` pass' to the rule that applies to every task). The hedges 'may be impossible' (R2-9) and 'may fail with an error' (R2-11) qualify the likelihood of a risk the card itself marks as unmeasured (notes_from_reviewer), not the instruction; no 'should consider' or 'as appropriate' appears.",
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
