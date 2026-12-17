"""Build scoring-record.json for this debate (judge passes 1 and 2, reconciliation).

Pass 1 scored reviewer-1-card then reviewer-2-card; pass 2 scored them in reverse.
Each entry: id -> (pass1 verdict, pass1 evidence[, pass2 verdict, pass2 evidence,
reconciled verdict, reconciled evidence]). Two-item entries mean both passes agreed.
"""

import json
from pathlib import Path

M, N = "MET", "NOT MET"
DIMS = {
    "COMP": "Completeness",
    "CORR": "Correctness",
    "STR": "Structure",
    "CLR": "Clarity",
    "RISK": "Risk Coverage",
    "INV": "Invariant & Edge Case Coverage",
}

V1 = {
    "COMP-1": (M, "Line 13: 'Requirements REQ-1252001 to REQ-1252006 each map to a task, in a sensible order.'"),
    "COMP-2": (M, "F1: the off-mode activate exit skips the statusline note; F2: the fresh-session checks are never run."),
    "COMP-3": (M, "Line 11: apply_settings_defaults adds only absent keys, the prerequisite for the no-installer-change constraint; F3 ties Task 5 to Task 4's evidence."),
    "COMP-4": (N, "No evidence found - searched Audit and Findings block; the card has no verdict line or pass rule."),
    "COMP-5": (M, "Line 7: 'I read every file; I ran nothing.'; line 15 calls the cached 5.3.3 hooks 'a lead only'.",
               N, "Line 7 states the method, not a scope; no out-of-scope list in Audit or Findings block.",
               M, "Line 7 'I ran nothing' explicitly excludes runtime checks from the audit and line 15 limits the hook reading to a lead; that is an explicit scope limit."),
    "CORR-1": (N, "F2 says 'Nothing makes the final report mark them unverified' though plan line 76 requires the artifact to say no session ran (conceded in round2-variant-1 (b)); F5 claims a contradiction the debate dropped."),
    "CORR-2": (M, "F1 and F3 point to fixes inside Tasks 4-5 that need no vendor execution (plan line 71).",
               N, "F2's implied remedy is a final report that the plan does not have (round2-variant-1 (b)).",
               M, "A label in Task 4 acceptance is feasible within plan line 71; naming a missing report step is a wording error counted under CORR-1, not an infeasible approach."),
    "CORR-3": (M, "One findings-v2 vocabulary: MAJOR/MINOR with missing-requirement, unpassable-check and contradiction."),
    "CORR-4": (M, "No opposing claims across Audit lines 9-20 and findings F1-F5."),
    "CORR-5": (M, "Every finding carries file and line citations; hooks cited at activate 33-36, subagent 20-22, tracker 117."),
    "STR-1": (M, "Audit facts precede the findings they support."),
    "STR-2": (M, "Two H2 sections, no orphaned subsections."),
    "STR-3": (M, "Verified facts (Audit) are kept apart from defects (Findings block)."),
    "STR-4": (M, "Line 20 cross-reference: 'It also exposes a gap (F1 below).'"),
    "STR-5": (M, "Ends with '## Findings block', a fenced findings-v2 block of JSON lines and a reviewer_model_self_report line; no MINOR finding is blocking."),
    "CLR-1": (N, "F1 'likely goes stale'; F2 'consumer-unknown' left unexplained."),
    "CLR-2": (M, "Concrete file:line citations, e.g. defaults line 15, test lines 138 and 205, guide 451, 452, 609."),
    "CLR-3": (M, "Audit = what holds; Findings block = defects."),
    "CLR-4": (N, "'consumer-unknown' and 'lead' are not defined; REQ ids are not explained."),
    "CLR-5": (N, "No evidence found - searched Audit and Findings block; no verdict line and no stated next step."),
    "RISK-1": (N, "No evidence found - severities are given per finding, but no probability for three or more risks."),
    "RISK-2": (N, "No evidence found - no mitigation stated for any finding."),
    "RISK-3": (N, "F1 names a failure mode (stale paragraph) but no recovery; searched all findings."),
    "RISK-4": (M, "Lines 15-20: the external pinned plugin versus the cached 5.3.3 copy, flagged as a lead and not evidence for v5.4.0."),
    "RISK-5": (M, "F3 and F4 name the validation checks that cannot be applied or are missing (Task 5 evidence check; full suite, lint and sync)."),
    "INV-1": (N, "No evidence found - no empty or zero-evidence case discussed (searched F1-F5)."),
    "INV-2": (M, "F1: the env mode the installer writes controls the activate hook, which governs the statusline nudge state."),
    "INV-3": (M, "F1 cites the off guard at activate lines 33-36 that exits before the nudge."),
    "INV-4": (M, "F3: 'Task 4 has only three sections' versus the larger set of behaviors Task 5 asserts."),
    "INV-5": (M, "F1 (default change combined with the statusline feature) and F5 (Task 2's rule combined with Task 3's edits)."),
}

V2 = {
    "COMP-1": (M, "Line 12: 'I checked all six numbered requirements, the five inferred requirements in the supplied coverage matrix'."),
    "COMP-2": (M, "F2: Task 4 'can finish without verifying fresh-session silence, subagent silence or manual activation.'"),
    "COMP-3": (N, "No evidence found - no task dependency or prerequisite discussed (searched Audit, Deviations, Notes, Findings block)."),
    "COMP-4": (M, "Line 8: '**Verdict**: FAIL, two blocking findings'."),
    "COMP-5": (M, "Line 26: 'This was a plan audit, not verification of the plugin's actual behavior.'"),
    "CORR-1": (N, "Line 20 'Source:16 explicitly requires all four kinds of verification' overstates a worker-estimate line (conceded, round2-variant-2 (a))."),
    "CORR-2": (N, "F2's remedy, live verification, does not fit the plan's no-vendor-execution constraint at plan line 71 (conceded, round2-variant-2 (g))."),
    "CORR-3": (N, "Deviation table uses MEDIUM/LOW and Drift; findings block uses MAJOR/MINOR and missing-requirement/other."),
    "CORR-4": (N, "Header model_class haiku versus self-report 'OpenAI GPT; exact model identifier is not available'."),
    "CORR-5": (M, "Each finding cites source and plan lines, e.g. source 25 and 60-61, plan 71-76."),
    "STR-1": (M, "Verdict, Audit, Deviations, Notes, Findings block in a readable order."),
    "STR-2": (M, "H1 then four H2 sections, no orphaned subsections."),
    "STR-3": (N, "The Deviations table and the findings block restate the same three items with conflicting values."),
    "STR-4": (N, "No evidence found - table rows 1-3 are not linked to F1-F3 and there are no cross-references."),
    "STR-5": (M, "Ends with '## Findings block', a fenced findings-v2 block, a self-report line; no MINOR finding is blocking.",
              N, "Applies the post-execution deviation taxonomy ('Drift', lines 20-22) in a pre-execution review.",
              N, "The brief's format rules are met, but the reflect convention reserves the four-category taxonomy for post-execution audits and lines 20-22 label pre-execution plan gaps 'Drift'; with deviation classification in focus, that breach decides."),
    "CLR-1": (M, "No hedging words (grep for vague indicators found none); 'Blocking (Missing)' is explicit."),
    "CLR-2": (M, "Concrete references: Source:16, Plan:75-76, Brief:16-36."),
    "CLR-3": (M, "Each section has one job: Audit, Deviations, Notes, Findings block."),
    "CLR-4": (N, "'INF-005' and 'Drift' are used without definition."),
    "CLR-5": (M, "Line 8 verdict and F3 'a coverage-record defect, not missing implementation work' state the decision."),
    "RISK-1": (N, "No evidence found - severities only, no probability for any risk."),
    "RISK-2": (N, "No evidence found - no mitigation stated for any finding."),
    "RISK-3": (N, "F2 names a failure mode without a recovery procedure; searched all findings."),
    "RISK-4": (N, "No evidence found - vendor plugin availability and fetch failure are not discussed (searched all sections)."),
    "RISK-5": (M, "F1 names the missing validation gates: the full test suite, lint and sync checks."),
    "INV-1": (M, "F2: Task 4 'permits not checked' and 'can finish without verifying', the zero-evidence case."),
    "INV-2": (N, "No evidence found - no cross-component state discussed (searched all sections)."),
    "INV-3": (M, "F2: the acceptance guard at plan lines 75-76 lets an unverified outcome pass."),
    "INV-4": (M, "Line 20: 'requires all four kinds of verification' versus 'Plan:61 only repeats one installer test run'.",
              N, "A coverage gap, not an off-by-one or range divergence.",
              M, "The standard applied to reviewer-1-card INV-4 (three sections versus more behaviors) counts an explicit count comparison between two enumerations; line 20 makes one (four kinds versus one run)."),
    "INV-5": (N, "No evidence found - no interaction between tasks or components discussed (searched all sections)."),
}

QUANT = {"reviewer-1-card": 0.925, "reviewer-2-card": 0.3 / 3 + 0.25 * 10 / 11 + 0.45}


def row(key, name, verdict, evidence):
    word = "met" if verdict == M else "not met"
    return {"id": key, "claim": f"{key} is {word} in {name}", "evidence": evidence, "verdict": verdict}


def variant(name, table):
    p1, p2, recon, final = [], [], [], {}
    for key, spec in table.items():
        v1, e1 = spec[0], spec[1]
        p1.append(row(key, name, v1, e1))
        if len(spec) == 2:
            p2.append(row(key, name, v1, e1))
            final[key] = v1
            continue
        v2, e2, vr, er = spec[2:]
        p2.append(row(key, name, v2, e2))
        rec = row(key, name, vr, er)
        rec["pass_1_evidence"], rec["pass_2_evidence"] = e1, e2
        recon.append(rec)
        final[key] = vr
    sub = {d: 0 for d in DIMS.values()}
    for key, verdict in final.items():
        sub[DIMS[key.split("-")[0]]] += verdict == M
    total = sum(sub.values())
    qual, quant = total / 30, QUANT[name]
    return {
        "id": name, "pass_1": p1, "pass_2": p2, "reconciliation": recon,
        "subtotals": sub, "total_met": total, "denominator": 30,
        "qual_score": qual, "quant_score": quant, "variant_score": (qual + quant) / 2,
        "eligible": sub["Invariant & Edge Case Coverage"] >= 1,
    }


assert len(V1) == 30 and len(V2) == 30
record = {
    "schema": "adversarial-scoring/1",
    "variants": [variant("reviewer-1-card", V1), variant("reviewer-2-card", V2)],
    "floor_suspended": False,
    "floor_warning": None,
    "selected_base": "reviewer-1-card",
}
out = Path(__file__).resolve().parent / "scoring-record.json"
out.write_text(json.dumps(record, indent=2) + "\n", encoding="utf-8")
for v in record["variants"]:
    print(v["id"], v["subtotals"], v["total_met"], round(v["variant_score"], 6))
