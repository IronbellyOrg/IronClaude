"""Assemble scoring-record.json (schema adversarial-scoring/1) from the two rubric passes,
the orchestrator's reconciliation verdicts and the quantitative metrics.

Usage: uv run --no-project python -I build_record.py <scoring-dir> <selected-base> > <adv>/scoring-record.json
"""

import json
import sys
from pathlib import Path

DIMS = {"COMP": "Completeness", "CORR": "Correctness", "STR": "Structure", "CLR": "Clarity",
        "RISK": "Risk Coverage", "INV": "Invariant & Edge Case Coverage"}
ORDER = ["reviewer-1-card", "reviewer-2-card"]
QUANT_KEY = {"reviewer-1-card": "variant-1", "reviewer-2-card": "variant-2"}

# Final verdicts for every criterion where the passes disagree (explicit comparison, see base-selection.md).
RECONCILE = {
    ("reviewer-1-card", "CORR-3"): (
        "NOT MET",
        "Re-evaluated with both passes: the sentence 'The Tier 1 card's F1, F2 and F3 are all true. "
        "I found four more blocking defects (F2, F3, F6 and F7 below)' uses the ids F2 and F3 for two "
        "different sets of findings in one paragraph, so terminology is not consistent throughout. "
        "Pass 2's general consistency does not cancel this specific reuse."),
    ("reviewer-1-card", "CLR-1"): (
        "NOT MET",
        "Re-evaluated with both passes: V1-F9's claim 'so the id may shift' is a hedge of the same class "
        "as the listed 'might'. Pass 1 excused it as a calibrated risk statement, but the criterion lists "
        "the hedge class itself, and the same strict reading was applied to Variant 2 (no such hedge found)."),
}


def main():
    folder, selected = Path(sys.argv[1]), sys.argv[2]
    p1 = json.loads((folder / "pass-1.json").read_text())
    p2 = json.loads((folder / "pass-2.json").read_text())
    quant = json.loads((folder / "quantitative-metrics.json").read_text())
    variants = []
    for vid in ORDER:
        a = {r["id"]: r for r in p1[vid]}
        b = {r["id"]: r for r in p2[vid]}
        recon, final = [], {}
        for key in a:
            if a[key]["verdict"] != b[key]["verdict"]:
                verdict, evidence = RECONCILE[(vid, key)]
                row = {"id": key, "claim": f"{key} is {'met' if verdict == 'MET' else 'not met'} in {vid} (reconciled)",
                       "evidence": evidence, "verdict": verdict,
                       "pass_1_evidence": a[key]["evidence"], "pass_2_evidence": b[key]["evidence"]}
                recon.append(row)
                final[key] = verdict
            else:
                final[key] = a[key]["verdict"]
        subtotals = {name: sum(final[k] == "MET" for k in final if k.split("-")[0] == pre)
                     for pre, name in DIMS.items()}
        total = sum(subtotals.values())
        q = quant[QUANT_KEY[vid]]["quant_score"]
        variants.append({"id": vid, "pass_1": p1[vid], "pass_2": p2[vid], "reconciliation": recon,
                         "subtotals": subtotals, "total_met": total, "denominator": 30,
                         "qual_score": total / 30, "quant_score": q,
                         "variant_score": (q + total / 30) / 2,
                         "eligible": subtotals["Invariant & Edge Case Coverage"] >= 1})
    suspended = all(v["subtotals"]["Invariant & Edge Case Coverage"] == 0 for v in variants)
    if suspended:
        for v in variants:
            v["eligible"] = True
    record = {"schema": "adversarial-scoring/1", "variants": variants, "floor_suspended": suspended,
              "floor_warning": "Edge case floor suspended: no variant meets minimum coverage" if suspended else None,
              "selected_base": selected}
    print(json.dumps(record, indent=2))


if __name__ == "__main__":
    main()
