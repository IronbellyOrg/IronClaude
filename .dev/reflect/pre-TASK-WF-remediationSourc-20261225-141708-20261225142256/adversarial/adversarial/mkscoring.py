"""Build scoring-record.json from the two evaluation passes (verdicts and evidence below).

Pass 1 read the cards in input order (card 1, card 2); pass 2 in reverse order.
A row is (verdict, evidence); a tuple of two rows means the passes differed and the
third element is the final (verdict, evidence) of the explicit re-evaluation.
"""
import json
import sys
from pathlib import Path

d = Path(sys.argv[1])
quant = json.loads((d / "quant.json").read_text())
M, N = "MET", "NOT MET"
DIMS = {
    "COMP": "Completeness", "CORR": "Correctness", "STR": "Structure",
    "CLR": "Clarity", "RISK": "Risk Coverage", "INV": "Invariant & Edge Case Coverage",
}
DESC = {
    "COMP-1": "Covers all explicit requirements from source input",
    "COMP-2": "Addresses edge cases and failure scenarios",
    "COMP-3": "Includes dependencies and prerequisites",
    "COMP-4": "Defines success/completion criteria",
    "COMP-5": "Specifies what is explicitly out of scope",
    "CORR-1": "No factual errors or hallucinated claims",
    "CORR-2": "Technical approaches are feasible with stated constraints",
    "CORR-3": "Terminology used consistently and accurately throughout",
    "CORR-4": "No internal contradictions",
    "CORR-5": "Claims supported by evidence or rationale within the document",
    "STR-1": "Logical section ordering",
    "STR-2": "Consistent hierarchy depth (no orphaned subsections)",
    "STR-3": "Clear separation of concerns between sections",
    "STR-4": "Navigation aids present",
    "STR-5": "Follows conventions of the artifact type",
    "CLR-1": "Unambiguous language",
    "CLR-2": "Concrete rather than abstract",
    "CLR-3": "Each section has a clear purpose",
    "CLR-4": "Acronyms and domain terms defined on first use",
    "CLR-5": "Actionable next steps or decision points clearly identified",
    "RISK-1": "Identifies at least 3 risks with probability and impact assessment",
    "RISK-2": "Provides mitigation strategy for each identified risk",
    "RISK-3": "Addresses failure modes and recovery procedures",
    "RISK-4": "Considers external dependencies and their failure scenarios",
    "RISK-5": "Includes monitoring or validation mechanism for risk detection",
    "INV-1": "Addresses boundary conditions for collections (empty, single-element, maximum size)",
    "INV-2": "Handles state variable interactions across component boundaries",
    "INV-3": "Identifies guard condition gaps",
    "INV-4": "Covers count divergence scenarios",
    "INV-5": "Considers interaction effects when features or components combine",
}
NONE1 = "No evidence found — searched sections: verdict line, F1 to F4, Checked and sound, Findings block"
NONE2 = "No evidence found — searched sections: status table, Findings 1 and 2, Checked and found sound, Findings block"

V1 = {
    "COMP-1": (N, "No evidence found — the card has no finding on requirements line 104 (path forms of the worktree rows); its advocate conceded the miss in Round 1 Concessions"),
    "COMP-2": (M, "F2: 'A slow new branch would still pass (spec line 77)'"),
    "COMP-3": (M, "F3: 'Task 6 depends only on Task 4 (line 162), but its test run (line 170) includes worktree guard tests that pass only after Task 5'"),
    "COMP-4": (M, "F2: 'Fix: stay under the limit, for example 3,000 repeats (48,019 bytes)'"),
    "COMP-5": ((M, "'Checked and sound (by reading; nothing run)'"), (N, NONE1), (M, "'Checked and sound (by reading; nothing run)' states that running anything was outside the review; terse but explicit")),
    "CORR-1": (M, "Byte counts 80,019, 108,019 and 69,019 and guard lines 537-538 were recomputed and re-read by both advocates (round-1.md) and found right"),
    "CORR-2": (M, "F2 fix '3,000 repeats (48,019 bytes)' is under the 65,536 limit it cites"),
    "CORR-3": (N, "No evidence found — prose calls F3 and F4 'Medium' while the Findings block labels them 'MAJOR'; searched F3, F4 and the block"),
    "CORR-4": (M, "Step 1 contradiction scan found none inside the card (diff-analysis.md lists only the cross-card X-001)"),
    "CORR-5": (M, "Each finding cites lines, e.g. F1 'tests/hooks/test_launch_level_guard_worker.py:93-96' and F2 'launch-level-guard.sh:537-538'"),
    "STR-1": (M, "Verdict line, then findings F1 to F4 by severity, then 'Checked and sound', then '## Findings block'"),
    "STR-2": (M, "One H2 ('## Findings block'); findings are bold labels at one level, no orphaned subsection"),
    "STR-3": (M, "Findings, the 'Checked and sound' list and the machine block are separate parts"),
    "STR-4": (M, "Finding ids F1 to F4 are used in the prose and again in the Findings block"),
    "STR-5": (M, "The findings-v2 block parsed as valid on first parse (panel/notes.md: 2 of 2) and the card ends with reviewer_model_self_report"),
    "CLR-1": ((N, "No evidence found — 'loses no refusal I could trace' and 'Fix them or record a follow-up' leave the claim and the action open; searched F4 and Checked and sound"), (M, "F1: 'Fix: take the timing list out of \"must fail today\"'"), (N, "No evidence found — the hedge 'I could trace' and the either-or fix of F4 remain; searched F4 and Checked and sound")),
    "CLR-2": (M, "F2: '`orca-ide status ` repeated 5,000 times, is 80,019 bytes'"),
    "CLR-3": (M, "Each finding opens with a one-line statement, e.g. 'F1. Blocking (Decision): an acceptance line cannot be met.'"),
    "CLR-4": (N, "No evidence found — 'BIG cutoff' and 'bound worker' are used without definition; searched F1, F2 and the block"),
    "CLR-5": (M, "Every finding ends with a fix line, e.g. F3 'Add Task 5.'"),
    "RISK-1": (N, NONE1),
    "RISK-2": (M, "F1 'Fix: take the timing list out', F2 'Fix: stay under the limit', F3 'Add Task 5', F4 'Fix them or record a follow-up'"),
    "RISK-3": ((M, "F2: 'A slow new branch would still pass'"), (N, NONE1), (N, "No evidence found — F2 names a failure mode but no recovery procedure; searched F1 to F4")),
    "RISK-4": (N, NONE1),
    "RISK-5": (M, "F2 is about the detection mechanism itself: 'The new timing row never times the new code'"),
    "INV-1": (M, "F2: 'The guard refuses commands over 65,536 bytes without checking anything else' (maximum-size boundary)"),
    "INV-2": (M, "F3: the Task 6 run 'includes worktree guard tests that pass only after Task 5' (state carried across tasks)"),
    "INV-3": (M, "F2: the size check at 'launch-level-guard.sh:537-538' pre-empts the word scan"),
    "INV-4": (M, "F2: '5,000 times, is 80,019 bytes' against '3,000 repeats (48,019 bytes)'"),
    "INV-5": (M, "F2: 'The path form skips all four' (path form combined with the size limit)"),
}
V2 = {
    "COMP-1": (N, "No evidence found — the card has no finding on the timing requirement of requirements line 77 (the size cutoff); its advocate conceded the miss in Round 1 Concessions"),
    "COMP-2": (M, "Finding 2: 'lines 94-95 can pass without exercising the remaining rows with paths'"),
    "COMP-3": (N, NONE2),
    "COMP-4": (M, "Finding 2: 'Require both executable forms across the eligible blocked worktree rows.'"),
    "COMP-5": (M, "'No commands or tests were run, and no files were changed. Runtime results remain unverified.'"),
    "CORR-1": (M, "Its two findings were re-read by both advocates and hold as facts (round-1.md: plan lines 82-87 and 94-96, requirements line 104, test lines 90-106); only the grade of finding 2 was disputed"),
    "CORR-2": (M, "Finding 1: 'Separate newly failing rows from rows that already pass.'"),
    "CORR-3": (M, "'Blocking (Decision)' and 'Blocking (Missing)' are used the same way in the prose and in the Findings block claims"),
    "CORR-4": (M, "Step 1 contradiction scan found none inside the card (diff-analysis.md lists only the cross-card X-001)"),
    "CORR-5": (M, "Finding 1 cites 'tests/hooks/test_launch_level_guard_worker.py:90-106' and plan lines 44, 46-50 and 72"),
    "STR-1": (M, "Status table, input paths, findings, 'Checked and found sound', then '## Findings block'"),
    "STR-2": (N, "No evidence found — '### Findings' and '### Checked and found sound' are H3 headings with no H2 parent; searched all headings"),
    "STR-3": (M, "Findings, the 'Checked and found sound' paragraph and the machine block are separate parts"),
    "STR-4": (M, "The status table names the verdict and the next step; 'the second finding' cross-refers to finding 2"),
    "STR-5": (M, "The findings-v2 block parsed as valid on first parse (panel/notes.md: 2 of 2) and the card ends with reviewer_model_self_report"),
    "CLR-1": (N, "No evidence found — 'eligible blocked worktree rows' leaves 'eligible' undefined; searched finding 2 and the block"),
    "CLR-2": (M, "Finding 2: 'Plan lines 82-87 only replace the name in existing rows and add one direct path example'"),
    "CLR-3": (M, "Each finding opens with a bold one-sentence statement of the defect"),
    "CLR-4": (N, "No evidence found — 'path form', 'two-form helper' and 'Orca name' are used without definition; searched findings 1 and 2"),
    "CLR-5": (M, "Status table NEXT row: 'Correct the fail-first acceptance check and complete the worktree guard’s path-form test coverage.'"),
    "RISK-1": (N, NONE2),
    "RISK-2": (M, "Finding 1 ends 'Separate newly failing rows from rows that already pass'; finding 2 ends 'Require both executable forms'"),
    "RISK-3": (N, NONE2),
    "RISK-4": (N, NONE2),
    "RISK-5": (M, "Finding 1 is about the detection evidence itself: 'Source lines 50 and 77 require saved fail-first evidence and timing coverage, not a false claim that timing rows were allowed'"),
    "INV-1": (N, NONE2),
    "INV-2": ((M, "Finding 2: 'Task 1’s two-form helper does not cover Task 2’s separate worktree tests'"), (N, NONE2), (N, "No evidence found — the helper remark is a coverage gap between tasks, not a state interaction; searched findings 1 and 2")),
    "INV-3": (M, "Finding 1: 'The existing timing rows retain a forbidden Git push when the Orca name changes, so those assertions already pass'"),
    "INV-4": (N, NONE2),
    "INV-5": (N, NONE2),
}


def build(name, rows, q):
    p1, p2, rec, final = [], [], [], {}
    for cid, row in rows.items():
        claim = lambda v: f"{DESC[cid]} is {'met' if v == M else 'not met'} in {name}"
        if isinstance(row[0], tuple):
            a, b, f = row
            p1.append({"id": cid, "claim": claim(a[0]), "evidence": a[1], "verdict": a[0]})
            p2.append({"id": cid, "claim": claim(b[0]), "evidence": b[1], "verdict": b[0]})
            rec.append({"id": cid, "claim": claim(f[0]), "evidence": f[1], "verdict": f[0],
                        "pass_1_evidence": a[1], "pass_2_evidence": b[1]})
            final[cid] = f[0]
        else:
            for p in (p1, p2):
                p.append({"id": cid, "claim": claim(row[0]), "evidence": row[1], "verdict": row[0]})
            final[cid] = row[0]
    sub = {dim: sum(v == M for k, v in final.items() if k.startswith(pre + "-")) for pre, dim in DIMS.items()}
    total = sum(sub.values())
    qual = total / 30
    return {"id": name, "pass_1": p1, "pass_2": list(reversed(p2)), "reconciliation": rec, "subtotals": sub,
            "total_met": total, "denominator": 30, "qual_score": qual, "quant_score": q,
            "variant_score": 0.5 * q + 0.5 * qual, "eligible": sub[DIMS["INV"]] >= 1}


variants = [build("reviewer-1-card", V1, quant["1"]["quant_score"]), build("reviewer-2-card", V2, quant["2"]["quant_score"])]
record = {"schema": "adversarial-scoring/1", "variants": variants, "floor_suspended": False, "floor_warning": None,
          "selected_base": max(variants, key=lambda v: v["variant_score"])["id"]}
(d / "scoring-record.json").write_text(json.dumps(record, indent=1, ensure_ascii=False) + "\n")
for v in variants:
    print(v["id"], v["subtotals"], v["total_met"], round(v["variant_score"], 6))
print("selected", record["selected_base"])
