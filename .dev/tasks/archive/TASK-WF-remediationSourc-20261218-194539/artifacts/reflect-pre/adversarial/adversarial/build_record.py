"""Assemble scoring-record.json from pass-1.json, pass-2.json and the orchestrator's reconciliation; run: uv run python -I build_record.py"""
import json

D = "/home/coder/workspaces/worktrees/IronClaude/issue-1452/.dev/tasks/to-do/TASK-WF-remediationSourc-20261218-194539/artifacts/reflect-pre/adversarial/adversarial/"
P1, P2 = json.load(open(D + "pass-1.json")), json.load(open(D + "pass-2.json"))
QUANT = {"variant-1-original": json.load(open(D + "quant-scores.json"))["1"]["quant_score"],
         "variant-2-original": json.load(open(D + "quant-scores.json"))["2"]["quant_score"]}
DIMS = {"Completeness": "COMP", "Correctness": "CORR", "Structure": "STR", "Clarity": "CLR", "Risk Coverage": "RISK", "Invariant & Edge Case Coverage": "INV"}

# Orchestrator reconciliation (explicit comparison of both passes' evidence); every disagreement gets a final verdict + reason
FINAL = {
    ("variant-1-original", "COMP-5"): ("NOT MET", "The card never states what is out of scope; the quoted 'without implementing that rule' restates the spec's prohibition inside a finding and the limitations note is about test runs, not scope."),
    ("variant-1-original", "RISK-4"): ("NOT MET", "Pass 1's own evidence says no genuinely external dependency is covered; F1 and F2 concern in-repo code and the spec."),
    ("variant-1-original", "RISK-5"): ("NOT MET", "The cited corrected test is a fix for one finding, not a monitoring or validation mechanism for detecting risks; the limitations block says nothing was run."),
    ("variant-2-original", "COMP-1"): ("NOT MET", "Pass 1 shows the card misses a verified blocking defect (Task 1 two-ask test cannot pass at sweep level, asks.py:108) that the debate and both advocates confirmed; covering most requirements is not covering all."),
    ("variant-2-original", "CLR-4"): ("NOT MET", "F7 uses INF-009, INF-011 and 'Tier 1 card' without defining them in the card."),
    ("variant-2-original", "RISK-1"): ("NOT MET", "The card grades impact (Blocking, Medium, Note) but states no probability for three risks; one overall self_confidence is not a probability assessment of a risk."),
    ("variant-2-original", "RISK-4"): ("NOT MET", "No finding covers an external dependency or its failure scenario; pass 2 searched F1 to F9."),
}

variants, subtotals_all = [], {}
for vid in ("variant-1-original", "variant-2-original"):
    r1 = {r["id"]: r for r in P1["variants"][vid]}
    r2 = {r["id"]: r for r in P2["variants"][vid]}
    recon, final = [], {}
    for i in r1:
        a, b = r1[i], r2[i]
        if a["verdict"] == b["verdict"]:
            final[i] = a["verdict"]
            continue
        verdict, why = FINAL[(vid, i)]
        final[i] = verdict
        recon.append({"id": i, "claim": "%s: re-evaluated with both passes' evidence side by side. %s" % (i, why),
                      "evidence": "Pass 1 (%s): %s | Pass 2 (%s): %s" % (a["verdict"], a["evidence"], b["verdict"], b["evidence"]),
                      "verdict": verdict, "pass_1_evidence": a["evidence"], "pass_2_evidence": b["evidence"]})
    assert {k[1] for k in FINAL if k[0] == vid} == {x["id"] for x in recon}, "reconciliation rows must match disagreements exactly"
    sub = {name: sum(1 for i, v in final.items() if i.startswith(pref + "-") and v == "MET") for name, pref in DIMS.items()}
    total = sum(sub.values())
    qual = total / 30
    variants.append({"id": vid, "pass_1": P1["variants"][vid], "pass_2": P2["variants"][vid], "reconciliation": recon,
                     "subtotals": sub, "total_met": total, "denominator": 30, "qual_score": qual,
                     "quant_score": QUANT[vid], "variant_score": 0.5 * QUANT[vid] + 0.5 * qual,
                     "eligible": sub["Invariant & Edge Case Coverage"] >= 1})
    subtotals_all[vid] = sub
zero = all(v["subtotals"]["Invariant & Edge Case Coverage"] == 0 for v in variants)
elig = [v for v in variants if v["eligible"] or zero]
sel = max(elig, key=lambda v: v["variant_score"])["id"]
rec = {"schema": "adversarial-scoring/1", "variants": variants, "floor_suspended": zero,
       "floor_warning": "Edge case floor suspended: no variant meets minimum coverage" if zero else None, "selected_base": sel}
json.dump(rec, open(D + "scoring-record.json", "w"), indent=1)
print(json.dumps({v["id"]: {"sub": v["subtotals"], "total": v["total_met"], "qual": round(v["qual_score"], 4), "quant": v["quant_score"], "score": round(v["variant_score"], 4), "eligible": v["eligible"]} for v in variants}, indent=1), "selected", sel)
