"""Assemble scoring-record.json from the two independent scoring passes.

Reads scoring-pass-1.json (input order) and scoring-pass-2.json (reverse order),
adds the orchestrator's reconciliation rows for every disagreement, and computes
subtotals, totals and scores. The record is then checked by validate_scoring.py.
Standard library only. Run from the adversarial/ folder.
"""

import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
ORDER = ["variant-1-original", "variant-2-original"]
DIMENSIONS = {
    "Completeness": "COMP",
    "Correctness": "CORR",
    "Structure": "STR",
    "Clarity": "CLR",
    "Risk Coverage": "RISK",
    "Invariant & Edge Case Coverage": "INV",
}

# Quantitative layer inputs (see base-selection.md for the counting rules).
QUANT = {
    "variant-1-original": dict(RC=3 / 3, IC=1 - 1 / 15, SR=1.0, DC=1.0, SC=9 / 10),
    "variant-2-original": dict(RC=1 / 3, IC=1 - 1 / 8, SR=1.0, DC=1.0, SC=10 / 10),
}
WEIGHTS = dict(RC=0.30, IC=0.25, SR=0.15, DC=0.15, SC=0.15)

# Orchestrator re-evaluation of every criterion on which the two passes disagreed.
RECON = {
    ("variant-1-original", "CORR-1"): (
        "NOT MET",
        "No factual errors or hallucinated claims is NOT MET in variant-1-original: F3 says a whitespace-only name 'falls under neither REQ-1 (non-empty) nor REQ-2 (empty string)', which is false on a literal reading of spec.md:7.",
        "spec.md:7 says REQ-1 applies 'for a non-empty name'; the string '  ' has length 2, so it is non-empty and REQ-1 applies. Both debate advocates conceded this (diff point X-001). The card's 13 and 18 line counts are not counted as an error: they match the Read view, which shows an empty last line.",
    ),
    ("variant-1-original", "CORR-2"): (
        "NOT MET",
        "Technical approaches are feasible with stated constraints is NOT MET in variant-1-original: the card proposes no approach or fix whose feasibility could be judged.",
        "No evidence found - searched the review text and the claims of F1-F4; they name gaps but state no remedy. The same standard is applied to variant-2-original CORR-2 (NOT MET in both of its passes).",
    ),
    ("variant-2-original", "COMP-1"): (
        "MET",
        "Covers all explicit requirements from source input is MET in variant-2-original: the card states a result for both example requirements and for the spec.md:12 constraint.",
        "'Both greeting examples have matching tasks and acceptance checks.' (the two examples are REQ-1 and REQ-2, spec.md:7-8) and F1 on spec.md:12 with refs INF-001.",
    ),
    ("variant-2-original", "COMP-4"): (
        "MET",
        "Defines success/completion criteria is MET in variant-2-original: the card states what it checked and why the verdict is FAIL, the same standard both passes applied to variant-1-original.",
        "'FAIL. ... the plan does not carry forward or verify the ban on third-party packages. Both examples could pass while that constraint is violated.' and 'Sources read: spec.md and tasklist.md of the fixture folder.'",
    ),
    ("variant-2-original", "CORR-5"): (
        "NOT MET",
        "Claims supported by evidence or rationale within the document is NOT MET in variant-2-original: two review-level claims have no support inside the card.",
        "'The coverage matrix captures every requirement-bearing span' points to an artifact outside the card (it exists in t1-card.md:7-24, so the claim is true but unsupported inside the card) and 'Both greeting examples have matching tasks and acceptance checks' carries no line cites; only F1 is cited (spec.md:12, tasklist.md:5-17).",
    ),
}


def main() -> None:
    p1 = json.loads((HERE / "scoring-pass-1.json").read_text(encoding="utf-8"))
    p2 = json.loads((HERE / "scoring-pass-2.json").read_text(encoding="utf-8"))
    variants = []
    for name in ORDER:
        rows1 = {r["id"]: r for r in p1[name]}
        rows2 = {r["id"]: r for r in p2[name]}
        recon = []
        final = {}
        for key, row in rows1.items():
            if row["verdict"] != rows2[key]["verdict"]:
                verdict, claim, evidence = RECON[(name, key)]
                resolved = {
                    "id": key,
                    "claim": claim,
                    "evidence": evidence,
                    "verdict": verdict,
                    "pass_1_evidence": row["evidence"],
                    "pass_2_evidence": rows2[key]["evidence"],
                }
                recon.append(resolved)
                final[key] = resolved
            else:
                final[key] = row
        extra = {k for (n, k) in RECON if n == name} - {r["id"] for r in recon}
        assert not extra, f"unused reconciliation rows for {name}: {extra}"
        subtotals = {
            dim: sum(
                final[k]["verdict"] == "MET" for k in final if k.startswith(prefix + "-")
            )
            for dim, prefix in DIMENSIONS.items()
        }
        total = sum(subtotals.values())
        qual = total / 30
        quant = sum(QUANT[name][m] * w for m, w in WEIGHTS.items())
        inv = subtotals["Invariant & Edge Case Coverage"]
        variants.append(
            {
                "id": name,
                "pass_1": p1[name],
                "pass_2": p2[name],
                "reconciliation": recon,
                "subtotals": subtotals,
                "total_met": total,
                "denominator": 30,
                "qual_score": qual,
                "quant_score": quant,
                "variant_score": (quant + qual) / 2,
                "eligible": None,
                "_inv": inv,
            }
        )
    suspended = all(v["_inv"] == 0 for v in variants)
    for v in variants:
        v["eligible"] = suspended or v.pop("_inv") >= 1
        v.pop("_inv", None)
    eligible = [v for v in variants if v["eligible"]]
    best = max(eligible, key=lambda v: v["variant_score"])
    record = {
        "schema": "adversarial-scoring/1",
        "variants": variants,
        "floor_suspended": suspended,
        "floor_warning": (
            "Edge case floor suspended: no variant meets minimum coverage"
            if suspended
            else None
        ),
        "selected_base": best["id"],
    }
    (HERE / "scoring-record.json").write_text(
        json.dumps(record, indent=2) + "\n", encoding="utf-8"
    )
    for v in variants:
        print(
            v["id"],
            "total_met",
            v["total_met"],
            "qual",
            round(v["qual_score"], 6),
            "quant",
            round(v["quant_score"], 6),
            "combined",
            round(v["variant_score"], 6),
            "eligible",
            v["eligible"],
            v["subtotals"],
        )
    print("selected_base", best["id"], "floor_suspended", suspended)


if __name__ == "__main__":
    main()
