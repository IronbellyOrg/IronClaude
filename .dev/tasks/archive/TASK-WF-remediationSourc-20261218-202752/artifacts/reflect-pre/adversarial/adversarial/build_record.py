"""Assemble scoring-record.json from pass-1.json, pass-2.json and the orchestrator's reconciliation; run: uv run python -I build_record.py"""
import json

D = "/home/coder/workspaces/worktrees/IronClaude/issue-1452/.dev/tasks/to-do/TASK-WF-remediationSourc-20261218-202752/artifacts/reflect-pre/adversarial/adversarial/"
P1, P2 = json.load(open(D + "pass-1.json")), json.load(open(D + "pass-2.json"))
Q = json.load(open(D + "quant-scores.json"))
QUANT = {"variant-1-original": Q["1"]["quant_score"], "variant-2-original": Q["2"]["quant_score"]}
DIMS = {"Completeness": "COMP", "Correctness": "CORR", "Structure": "STR", "Clarity": "CLR", "Risk Coverage": "RISK", "Invariant & Edge Case Coverage": "INV"}

# Orchestrator reconciliation (explicit comparison of both passes' evidence); every disagreement gets a final verdict + reason
FINAL = {
    ("variant-1-original", "COMP-5"): ("NOT MET", "The card states no scope boundary of the plan or of its own fix; the quoted 'read-only review; no tests were run' says what the review did, not what is out of scope."),
    ("variant-1-original", "CLR-4"): ("NOT MET", "'Decision-ledger guard' and 'the final task' are used without saying which task (Task 5) or what the guard is; the grade label 'Blocking (Decision)' is not defined in the card."),
    ("variant-1-original", "INV-2"): ("NOT MET", "The finding is about a line count taken once, not about state shared across component boundaries."),
    ("variant-1-original", "INV-3"): ("MET", "The finding names a guard gap: the size check runs once after Task 4 and 'its closing checks never count the final changes again', which is a missing re-validation of a guard condition (plan line 112)."),
    ("variant-1-original", "INV-5"): ("MET", "The finding is an interaction effect: the count taken after Task 4 and the later addition of Task 5 combine to cross the cap (plan lines 112 and 132)."),
    ("variant-2-original", "CORR-1"): ("NOT MET", "F3 cites plan line 198 and the plan has 132 lines (the calibrator and the orchestrator both checked); a citation to a line that does not exist is a factual error, and F7 describes a coverage matrix as part of the plan when it is the review's own artifact."),
    ("variant-2-original", "CORR-2"): ("NOT MET", "F2's first suggested remedy, stop after Task 4 and record Task 5 as deferred, is not supported by the executor, which freezes the plan and requires every task complete (refs/managed-workspace.md:44-48); the debate found the feasible form to be a split by file after Task 5."),
    ("variant-2-original", "CLR-4"): ("NOT MET", "F3 refers to 'the earlier review's finding M12', F7 to 'INF-001', 'INF-018' and 'M15, M16, M22 and M23', and F5 to 'the Tier 1 card' without defining them in the card."),
    ("variant-2-original", "RISK-1"): ("NOT MET", "The card grades impact (Blocking, Medium, Note) but states no probability for three risks; one overall self_confidence is not a probability assessment of a risk."),
}

variants = []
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
zero = all(v["subtotals"]["Invariant & Edge Case Coverage"] == 0 for v in variants)
elig = [v for v in variants if v["eligible"] or zero]
sel = max(elig, key=lambda v: v["variant_score"])["id"]
rec = {"schema": "adversarial-scoring/1", "variants": variants, "floor_suspended": zero,
       "floor_warning": "Edge case floor suspended: no variant meets minimum coverage" if zero else None, "selected_base": sel}
json.dump(rec, open(D + "scoring-record.json", "w"), indent=1)
print(json.dumps({v["id"]: {"sub": v["subtotals"], "total": v["total_met"], "qual": round(v["qual_score"], 4), "quant": v["quant_score"], "score": round(v["variant_score"], 4), "eligible": v["eligible"]} for v in variants}, indent=1), "selected", sel)
