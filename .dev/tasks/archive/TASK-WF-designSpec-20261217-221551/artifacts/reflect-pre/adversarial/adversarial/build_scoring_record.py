"""Build scoring-record.json (schema adversarial-scoring/1) for the reviewer-card comparison.

Run: uv run --no-project python -I build_scoring_record.py   (writes beside this file)
"""

import json
from pathlib import Path

HERE = Path(__file__).resolve().parent

CRITERIA = {
    "COMP-1": ("Completeness", "Covers all explicit requirements from source input"),
    "COMP-2": ("Completeness", "Addresses edge cases and failure scenarios"),
    "COMP-3": ("Completeness", "Includes dependencies and prerequisites"),
    "COMP-4": ("Completeness", "Defines success/completion criteria"),
    "COMP-5": ("Completeness", "Specifies what is explicitly out of scope"),
    "CORR-1": ("Correctness", "No factual errors or hallucinated claims"),
    "CORR-2": ("Correctness", "Technical approaches are feasible with stated constraints"),
    "CORR-3": ("Correctness", "Terminology used consistently and accurately throughout"),
    "CORR-4": ("Correctness", "No internal contradictions"),
    "CORR-5": ("Correctness", "Claims supported by evidence or rationale within the document"),
    "STR-1": ("Structure", "Logical section ordering"),
    "STR-2": ("Structure", "Consistent hierarchy depth"),
    "STR-3": ("Structure", "Clear separation of concerns between sections"),
    "STR-4": ("Structure", "Navigation aids present"),
    "STR-5": ("Structure", "Follows conventions of the artifact type"),
    "CLR-1": ("Clarity", "Unambiguous language"),
    "CLR-2": ("Clarity", "Concrete rather than abstract"),
    "CLR-3": ("Clarity", "Each section has a clear purpose"),
    "CLR-4": ("Clarity", "Acronyms and domain terms defined on first use"),
    "CLR-5": ("Clarity", "Actionable next steps or decision points clearly identified"),
    "RISK-1": ("Risk Coverage", "Identifies at least 3 risks with probability and impact assessment"),
    "RISK-2": ("Risk Coverage", "Provides mitigation strategy for each identified risk"),
    "RISK-3": ("Risk Coverage", "Addresses failure modes and recovery procedures"),
    "RISK-4": ("Risk Coverage", "Considers external dependencies and their failure scenarios"),
    "RISK-5": ("Risk Coverage", "Includes monitoring or validation mechanism for risk detection"),
    "INV-1": ("Invariant & Edge Case Coverage", "Addresses boundary conditions for collections"),
    "INV-2": ("Invariant & Edge Case Coverage", "Handles state variable interactions across component boundaries"),
    "INV-3": ("Invariant & Edge Case Coverage", "Identifies guard condition gaps"),
    "INV-4": ("Invariant & Edge Case Coverage", "Covers count divergence scenarios"),
    "INV-5": ("Invariant & Edge Case Coverage", "Considers interaction effects when features or components combine"),
}
DIMENSIONS = [
    "Completeness",
    "Correctness",
    "Structure",
    "Clarity",
    "Risk Coverage",
    "Invariant & Edge Case Coverage",
]
M, N = "MET", "NOT MET"

# Per criterion: (pass1 verdict, pass1 evidence, pass2 verdict, pass2 evidence[, recon verdict, recon evidence])
V1 = {
    "COMP-1": (N, "No evidence found for REQ-1298001, REQ-1298002 or REQ-1298004 or for the matrix, changed-files gate and submission topics (C-009, C-010, C-011) - searched card keys findings_from_t1_card, new_findings, checked_no_defect and findings F1-F8; only REQ-1298003 is referenced (F1, F2).",
               N, "Rechecked in reverse order: the findings block refs list only REQ-1298003; Task 29's changed-path rule and Task 30's submission coverage (REQ-1298004) are never examined - searched findings F1-F8 and checked_no_defect."),
    "COMP-2": (M, "F1: live logs in the frozen set mean the unchanged-hash and identical-rerun criteria of Tasks 1, 2 and 4 can fail; F3: a top placement in issue-summary.md breaks the pinned lines 8-10.",
               M, "Rechecked: F1 failure scenario (live logs change hash) and F6 failure scenario (launch guard refusing Task 25 commands)."),
    "COMP-3": (M, "F1: blocking Tasks 22, 23 and 27 which depend on Task 4; F8 cites spec 343-345 slice ordering.",
               M, "Rechecked: F5 notes the red-run rule names Tasks 9, 12 and 13 while Task 10 writes the helper sentence (a prerequisite gap)."),
    "COMP-4": (M, "verdict: FAIL with the stated reason slice 0 hash checks (Tasks 1, 2, 4) can fail; checked_no_defect lists the criteria verified as met, e.g. helper-size 9,597 under 9,600.",
               M, "Rechecked: blocking true only on F1 defines what must change for a pass; checked_no_defect states passing criteria such as the 35-path allowed list count."),
    "COMP-5": (N, "No evidence found - searched all card keys and findings F1-F8 for a statement of what the review did not cover; checked_no_defect lists what was checked, not what was excluded.",
               N, "No evidence found - rechecked card and findings block; no out-of-scope or not-checked statement."),
    "CORR-1": (N, "F8 claims the spec puts the constants before B's fixture (source.md:343-345), but spec line 345 says slice 0 comes before the final constants and before B's fixture; the V1 advocate conceded this misreading (round2-variant-1 line 14).",
               N, "Rechecked: F8's attributed spec dependency does not exist at source.md:345; F6 asserts a possible launch-guard refusal the card itself marks unverified and the debate dropped."),
    "CORR-2": (M, "F6 proposes a concrete workaround, the executor may need to run the tests by directory, which is technically feasible.",
               N, "No feasible approach is stated for the blocking F1 or for F4; the only stated approach (F6, run tests by directory) rests on an unverified refusal, and F8 demands an ordering the spec does not impose.",
               N, "Reconciled NOT MET: comparing both passes, F6's workaround addresses a refusal the card marks unverified and the debate dropped (round2-variant-1 line 15, spec line 304 restricts only the probe), so it is not an approach to a stated constraint; no other technical approach appears in the card or findings."),
    "CORR-3": (N, "Severity vocabulary differs for the same finding: card says F2: upheld (medium) and F8 ... Medium, while the findings block gives severity MAJOR for F2 and F8.",
               N, "Rechecked: card F1-F7 use blocking/medium/note while the findings block uses CRITICAL/MAJOR/MINOR for the same ids."),
    "CORR-4": (M, "Verdict reason names only the F1 hash checks and F1 is the only blocking:true finding; F4 and F8 both say the hook is not last and alone. No opposing claims found (IC = 1.0).",
               M, "Rechecked: dispositions F1-F7 match the findings block blocking flags (only F1 true); no claim opposes another."),
    "CORR-5": (M, "Every finding F1-F8 carries citations with plan or spec line ranges, e.g. F1 cites plan lines 34, 41, 51, 74 and source.md 286-288.",
               N, "F6 is self-described as unverified which token matches, and F8's cited source.md 343-345 does not state its claim.",
               N, "Reconciled NOT MET: comparing pass 1 (citations exist) with pass 2 (two claims unsupported), the cited span source.md 343-345 contradicts F8 (spec 345 orders slice 0 before both constants and fixture) and F6 has no supporting evidence by its own wording; citations present are not support."),
    "STR-1": (M, "Order: identity header, verdict, findings_from_t1_card, new_findings, checked_no_defect, self-report, calibration; earlier-card dispositions precede new findings.",
              M, "Rechecked: the findings block follows the card and holds F1-F8 then calibration per_finding."),
    "STR-2": (M, "Two-level YAML hierarchy throughout (key then F-id entries); findings block has one H2, Findings block.",
              M, "Rechecked: no orphaned subsection; every nested entry sits under findings_from_t1_card, new_findings or checked_no_defect."),
    "STR-3": (M, "Separate keys for findings_from_t1_card, new_findings and checked_no_defect.",
              M, "Rechecked: dispositions, new findings and verified non-defects are each in their own key."),
    "STR-4": (M, "findings_block_ref: ../panel/cards/reviewer-1.md cross-references the full findings; finding ids F1-F8 link card lines to block entries.",
              M, "Rechecked: findings_block_ref and per-finding ids act as cross-references."),
    "STR-5": (M, "Follows the reviewer-card form: reviewer, persona, model_class, model, model_observed, mode, verdict, dispositions, new_findings, reviewer_model_self_report, findings_block_ref, calibration; findings in a findings-v2 JSONL block.",
              M, "Rechecked: each findings-v2 entry has id, severity, blocking, category, lens, claim, refs, citations."),
    "CLR-1": (N, "Hedged language: F6 says verification commands may be refused and the executor may need to run the tests by directory; F8 says possibly the hook tests.",
              N, "Rechecked: may and possibly appear in F6 and F8 claims."),
    "CLR-2": (M, "checked_no_defect: helper-size arithmetic (9,486 + 2 + 109 = 9,597, under 9,600); WC-20 pins at tests/skills/test_worker_contract.py:334-336.",
              M, "Rechecked: F2 names tests/sweep/test_report.py and the 35-path allowed list; F3 names lines 8-10."),
    "CLR-3": (M, "Key names state each section's purpose: findings_from_t1_card, new_findings, checked_no_defect.",
              M, "Rechecked: each key can be summarised in one sentence (dispositions, new defects, verified items)."),
    "CLR-4": (N, "Undefined terms on first use: WC-20 pins, slice C, B's fixture, blocking Decision - searched card and findings block for definitions.",
              N, "No definition found for WC-20 or slice C - searched card and findings block."),
    "CLR-5": (M, "F1: upheld (blocking, Decision) marks the decision point; F6 names an action, run the tests by directory.",
              M, "Rechecked: blocking flag on F1 and verdict FAIL identify what must be decided before execution."),
    "RISK-1": (M, "Eight findings each with severity (impact: CRITICAL, MAJOR, MINOR) and a per-finding calibrated probability (calibration per_finding F1 0.80 ... F6 0.35).",
               N, "Calibration values measure confidence that a finding is valid, not the probability the risk occurs; no likelihood of occurrence is stated.",
               M, "Reconciled MET: comparing both passes, each risk (finding) carries an impact grade and a numeric probability (calibration per_finding, e.g. F1 0.80, F6 0.35); in the reviewer-card convention that probability is the likelihood the defect is real, which is the risk probability for a plan review. Eight risks exceed the minimum of 3."),
    "RISK-2": (N, "No mitigation given for F1, F3, F4, F5, F7 or F8 - searched findings block claims; only F6 suggests a workaround.",
               N, "Rechecked: most findings state the defect only; no per-risk mitigation."),
    "RISK-3": (M, "F4: the design's promise that the hook is last and alone in its own commit and revertible with one git revert is not carried by the plan (recovery procedure).",
               M, "Rechecked: F1 failure mode (hash change blocks Tasks 22, 23, 27) and F4 recovery by one git revert."),
    "RISK-4": (M, "F1: logs of other live sessions under ~/.claude/projects change while frozen; F6: launch guard refusal.",
               M, "Rechecked: F7 and F1 address the external ~/.claude/projects logs as an input that can change."),
    "RISK-5": (M, "checked_no_defect lists validations run: 35-path count, helper-size arithmetic, WC-20 pins, test_launch_prompt_handoff.py:240-243.",
               M, "Rechecked: F2 names Task 29's allowed-list check as the detection mechanism."),
    "INV-1": (M, "checked_no_defect: helper-size 9,597 under 9,600 (maximum size bound); F1: the 50 most recently modified logs.",
              M, "Rechecked: maximum-size boundary of the helper (under 9,600) verified."),
    "INV-2": (M, "F1: log state written by other sessions crosses the Task 1 freeze and the Task 2 and 4 hash checks.",
              M, "Rechecked: F1 links the frozen hash state to Tasks 22, 23 and 27."),
    "INV-3": (M, "F2: natural test files are not on the 35-path allowed list that Task 29 enforces; F3: test_issue_estimate_claim_wiring.py pins lines 8-10.",
              M, "Rechecked: F3 identifies the missing placement guard in Task 12."),
    "INV-4": (M, "checked_no_defect: the 35-path allowed list count and 9,486 + 2 + 109 = 9,597, under 9,600 (exclusive bound).",
              M, "Rechecked: count of allowed paths (35) and arithmetic bound verified."),
    "INV-5": (M, "F8: Task 27 edits ask_format.py and possibly the hook tests after the hook tasks, so slice C cannot be last and alone.",
              M, "Rechecked: F3 interaction of the new section with the pinned estimate block."),
}

V2 = {
    "COMP-1": (M, "Dispositions for all seven Tier 1 findings F1-F7 with reasons; findings refs REQ-1298002 (F5), REQ-1298003 (F9), REQ-1298004 (F10); F8 cites spec spans 75-201, 206-279, 285-319, 325-349.",
               M, "Rechecked: t1_findings_dispositions covers F1-F7 and new findings F8-F10 cover the matrix, changed-files gate and submission topics."),
    "COMP-2": (M, "F1: any selected session that continues changes its hash and blocks the proof; F9: the gate rejects required private working files.",
               M, "Rechecked: F10 failure scenario, the submission requirement can remain undone after every task passes."),
    "COMP-3": (M, "F5: the final gate depends on Task 10; F1: blocks the proof and dependent tasks.",
               M, "Rechecked: F4 notes a later task still changes the shared module after the hook tasks."),
    "COMP-4": (N, "The card verdict lists only failures (unstable log-hash proof, no commit boundaries, incomplete inventory, changed-files gate, submission gaps); no pass condition is stated.",
               M, "F10 defines completion for delivery: the owner's typed go, the monitored submission and a check of the returned URL (REQ-1298004).",
               M, "Reconciled MET: comparing both passes, F10's claim states the three conditions that complete the submission requirement and F4 states the final hook-only commit needed for one-revert removal; these are explicit completion criteria even though the verdict line lists failures."),
    "COMP-5": (N, "No evidence found - searched card keys and findings F1-F10 for what the review did not cover; F7's rejection concerns the plan's scope, not the review's.",
               N, "No evidence found - rechecked; no out-of-scope statement in card or findings block."),
    "CORR-1": (M, "Spot-checked claims hold: F9 matches plan line 403 (every changed path is in the list above or is the task package); F1 matches plan lines 34, 51, 74; F10 matches plan line 412 Covers REQ-1298004 for a text-only task; the INF-003 and INF-006 mapping errors F8 names were confirmed by the other advocate (round2-variant-1 line 26).",
               M, "Rechecked: F5's statement that Task 10 adds the helper sentence matches plan line 140; dispositions F2, F3, F6, F7 were each confirmed in the debate (round2-variant-1 lines 12-16)."),
    "CORR-2": (M, "F1 states the missing approach, no stable-byte snapshot is defined, which the other advocate called the best statement of the repair (round2-variant-1 line 79).",
               M, "Rechecked: F4 names the final hook-only commit for one-revert removal, a feasible commit-split approach."),
    "CORR-3": (M, "Card and findings block use the same severity terms (MAJOR, MINOR) and blocking classes (Decision, Missing) for each finding.",
               M, "Rechecked: F1, F4, F8, F9, F10 labelled MAJOR blocking in both card and block; F5 MINOR in both."),
    "CORR-4": (M, "The verdict's five reasons match the five blocking findings F1, F4, F8, F9, F10; no opposing claims found (IC = 1.0).",
               M, "Rechecked: F5 note says reference error rather than final-gate failure, consistent with blocking false."),
    "CORR-5": (M, "Each finding cites plan or spec lines, e.g. F10 cites plan 406-417 and source.md 397, which states REQ-1298004.",
               M, "Rechecked: F9 cites plan 401-404 and source.md 396; each disposition gives a reason."),
    "STR-1": (M, "Order: identity header, verdict, t1_findings_dispositions, new_findings, self-report, findings block, calibration.",
              M, "Rechecked: earlier-card dispositions precede new findings."),
    "STR-2": (M, "Two-level YAML hierarchy throughout; findings block has one H2, Findings block.",
              M, "Rechecked: no orphaned subsection."),
    "STR-3": (M, "Separate keys t1_findings_dispositions and new_findings.",
              M, "Rechecked: dispositions and new defects are separate."),
    "STR-4": (M, "findings_block_ref: ../panel/cards/reviewer-2.md; card F8 says spans listed in the card, pointing to F8's citations.",
              M, "Rechecked: finding ids link card lines to block entries."),
    "STR-5": (M, "Follows the reviewer-card form: identity fields, verdict, dispositions, new_findings, self-report, findings_block_ref, calibration; findings-v2 JSONL entries with id, severity, blocking, category, lens, claim, refs, citations.",
              M, "Rechecked: same card form as the other candidate, with a findings-v2 block."),
    "CLR-1": (M, "No hedges (might, may, possibly, as appropriate) in card or findings claims; F10: No step requires the owner's typed go.",
              M, "Rechecked: claims are declarative, e.g. F9 the final gate requires every changed path to be allowed."),
    "CLR-2": (M, "F9: Task 29 requires every changed path to be on the allowed list; F10: Task 30 only writes the pull request text.",
              M, "Rechecked: F8 names the 26-entry matrix and the omitted contract kinds."),
    "CLR-3": (M, "Key names state purpose: t1_findings_dispositions, new_findings.",
              M, "Rechecked: each key is summarisable in one sentence."),
    "CLR-4": (N, "Undefined on first use: INF-019 (F4 refs), blocking (Decision) and (Missing) classes - searched card and findings block.",
              N, "No definition found for INF-019 or the Decision and Missing classes."),
    "CLR-5": (M, "Each new finding carries a blocking class (Decision or Missing), and dispositions give a reason, e.g. F2 rejected because existing allowed test files can hold the tests.",
              M, "Rechecked: verdict FAIL with blocking findings identifies the decision points."),
    "RISK-1": (M, "Six findings with severity (MAJOR, MINOR) and per-finding calibrated probability (calibration per_finding F1 0.85, F8 0.55, F10 0.75).",
               N, "Calibration values measure confidence that a finding is valid, not the probability the risk occurs; no likelihood of occurrence is stated.",
               M, "Reconciled MET: comparing both passes, each risk carries an impact grade and a numeric probability (calibration per_finding, e.g. F1 0.85, F8 0.55); in the reviewer-card convention that is the risk probability for a plan review. Six risks exceed the minimum of 3."),
    "RISK-2": (N, "No mitigation given for F4, F5, F8, F9 or F10 - searched findings block claims; F1 only names the missing snapshot.",
               N, "Rechecked: findings state defects; no per-risk mitigation."),
    "RISK-3": (M, "F4: the final hook-only commit needed for one-revert removal (recovery procedure); F1 failure mode blocks the proof.",
               M, "Rechecked: F1 and F4 cover failure mode and rollback."),
    "RISK-4": (M, "F1: any selected session that continues (external writer) changes its hash; F10: owner's typed go, monitored submission and returned URL.",
               M, "Rechecked: F10 names the external submission and URL check."),
    "RISK-5": (M, "F9: lacks an explicit staged-file inventory check; F10: no step verifies the returned URL.",
               M, "Rechecked: F9 and F10 each name a missing detection mechanism."),
    "INV-1": (N, "No evidence found - searched findings F1-F10 for empty, single or maximum-size collection cases; F8's 26-entry matrix is about inventory completeness, not a boundary.",
              N, "No evidence found - rechecked; no collection boundary case."),
    "INV-2": (M, "F1: the proof freezes names and hashes but rereads live originals (state crosses the freeze and the later check).",
              M, "Rechecked: F9 private working files created by earlier tasks meet the final gate."),
    "INV-3": (M, "F9: omits an explicit staged-file inventory check; F10: no step verifies the returned URL.",
              M, "Rechecked: F9 missing staged-file guard."),
    "INV-4": (N, "No evidence found - searched findings for off-by-one or range errors; F8 addresses which contracts are inventoried, not a count bound.",
              M, "F8: its coverage fraction is not whole-spec coverage, a denominator divergence between the 26 entries and the design's contracts.",
              N, "Reconciled NOT MET: comparing both passes, F8's point is inventory completeness of the review instrument (the debate classed it a review-quality note, round2-variant-2 line 34), not an off-by-one or inclusive/exclusive range in the plan; the real count divergence (commit count, INV-009 in invariant-probe.md) is not raised."),
    "INV-5": (M, "F4: a later task still changes the shared module after the hook tasks; F9: earlier tasks' required files collide with the final gate.",
              M, "Rechecked: F4 interaction of Task 27 with the hook slice."),
}

QUANT = {
    # RC, IC, SR, DC, SC (details in base-selection.md)
    "reviewer-1-card": (9 / 15, 1.0, 14 / 16, 1.0, 15 / 15),
    "reviewer-2-card": (14 / 15, 1.0, 7 / 7, 1.0, 14 / 15),
}
WEIGHTS = (0.30, 0.25, 0.15, 0.15, 0.15)


def rows(table, idx):
    out = []
    for cid, entry in table.items():
        verdict, evidence = entry[idx], entry[idx + 1]
        label = "met" if verdict == M else "not met"
        out.append({"id": cid, "claim": f"{CRITERIA[cid][1]} is {label} in this candidate", "evidence": evidence, "verdict": verdict})
    return out


def variant(name, table):
    p1, p2 = rows(table, 0), rows(table, 2)
    recon, final = [], {}
    for cid, entry in table.items():
        if entry[0] != entry[2]:
            assert len(entry) == 6, cid
            label = "met" if entry[4] == M else "not met"
            recon.append({"id": cid, "claim": f"{CRITERIA[cid][1]} is {label} in this candidate", "evidence": entry[5], "verdict": entry[4], "pass_1_evidence": entry[1], "pass_2_evidence": entry[3]})
            final[cid] = entry[4]
        else:
            assert len(entry) == 4, cid
            final[cid] = entry[0]
    subtotals = {d: sum(1 for c, v in final.items() if CRITERIA[c][0] == d and v == M) for d in DIMENSIONS}
    total = sum(subtotals.values())
    quant = sum(m * w for m, w in zip(QUANT[name], WEIGHTS))
    qual = total / 30
    return {
        "id": name, "pass_1": p1, "pass_2": p2, "reconciliation": recon,
        "subtotals": subtotals, "total_met": total, "denominator": 30,
        "qual_score": qual, "quant_score": quant, "variant_score": (quant + qual) / 2,
        "eligible": subtotals["Invariant & Edge Case Coverage"] >= 1,
    }


variants = [variant("reviewer-1-card", V1), variant("reviewer-2-card", V2)]
assert all(len(t) == 30 for t in (V1, V2))
suspended = all(v["subtotals"]["Invariant & Edge Case Coverage"] == 0 for v in variants)
best = max((v for v in variants if v["eligible"] or suspended), key=lambda v: v["variant_score"])
record = {
    "schema": "adversarial-scoring/1",
    "variants": variants,
    "floor_suspended": suspended,
    "floor_warning": "Edge case floor suspended: no variant meets minimum coverage" if suspended else None,
    "selected_base": best["id"],
}
(HERE / "scoring-record.json").write_text(json.dumps(record, indent=2) + "\n", encoding="utf-8")
for v in variants:
    print(v["id"], v["subtotals"], v["total_met"], round(v["quant_score"], 6), round(v["qual_score"], 6), round(v["variant_score"], 6), v["eligible"])
print("selected", best["id"])
