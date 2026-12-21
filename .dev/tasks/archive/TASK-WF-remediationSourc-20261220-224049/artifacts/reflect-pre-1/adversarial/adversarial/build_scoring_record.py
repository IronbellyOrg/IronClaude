"""Builds scoring-record.json for the sc:adversarial run over the three reviewer cards.

Pass 1 evaluates in input order (reviewer 1, 2, 3); pass 2 re-evaluates in reverse order
(3, 2, 1). Evidence cites the cards, the plan, the spec and the files re-read in this run.
Disagreements between the two passes are reconciled with the explicit comparison text below.
The quantitative layer is computed here from the counts documented in base-selection.md.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

SKILL = Path("/home/coder/.claude/skills/sc-adversarial-protocol")
sys.dont_write_bytecode = True  # never write __pycache__ into the skill folder
sys.path.insert(0, str(SKILL / "scripts"))
import validate_scoring as vs  # noqa: E402

HERE = Path(__file__).resolve().parent
R1, R2, R3 = "reviewer-1-card.yaml", "reviewer-2-card.yaml", "reviewer-3-card.yaml"
M, N = "MET", "NOT MET"

# --- Pass 1 verdict + evidence per variant (final rows unless a reconciliation row exists) ---
P1 = {
    R1: {
        "COMP-1": (N, "Covers 2 of the 6 facts a correct merge must settle (R1-F1 pre-fix bullet, R1-F2 stale WORKER-CONTRACT.md:362). Misses the type-check gap (source.md:32), the D2 contract path, the whole-token test and the coverage matrix; checked bullet 7 asserts spec coverage is complete, which source.md:32 refutes."),
        "COMP-2": (M, "checked bullet 2 traces blocked cases: exempt-only, exempt beside E-QA-FAIL, no code at all, E-RESUME-NEEDED with the implement command, a code named only in blocked_question (classify.py:184-186)."),
        "COMP-3": (M, "R1-F1 states that Task 3 depends on Task 2, which depends on Task 1 (plan:62), as the reason the check cannot run in task order."),
        "COMP-4": (M, "Each finding has consequence_if_corrected and suggested_fix; R1-F3 states 'A single extra parameter would be added'."),
        "COMP-5": (M, "R1-F2 states 'The spec and plan both forbid editing that file' (source.md:31, plan:19); checked bullet 6 scopes the consumers that need no change."),
        "CORR-1": (N, "R1-F1 evidence says probe_before.txt lines 1-6 and 12 show policy=frozen for the None cases, but line 12 is the blocked no-code control that stays frozen (probe_before.txt:12); checked bullet 7 'No Drift or Regression' omits source.md:32, which has no task."),
        "CORR-2": (M, "R1-F1 names a non-mutating alternative, 'a temporary copy under ./artifacts/', which stays inside plan:22; R1-F2 and R1-F3 fixes are one-line additions."),
        "CORR-3": (N, "R1-F2 calls the stale sentence 'a Necessary deviation or Authorized expansion', which are post-execution (UC-2) categories used in a pre-execution review; the V1 advocate conceded this (rounds/round2-advocate-v1.md section 1)."),
        "CORR-4": (M, "No finding contradicts another; R1-F1 'also unnecessary' and its Blocking grade are compatible because the spec has no before-fix item and the plan wrote the check."),
        "CORR-5": (M, "Every finding lists file:line evidence (R1-F1: plan:62, plan:68, classify.py:189, probe_before.txt:1) with a traced rationale."),
        "STR-1": (M, "Order is findings R1-F1..R1-F3, then checked, then self-report, matching the card schema."),
        "STR-2": (M, "Flat YAML; every finding uses the same keys (id, grade, blocking_reason, claim, evidence, consequence_if_corrected, suggested_fix)."),
        "STR-3": (M, "Defects (findings) are separated from verified items (checked) and from reviewer_model_self_report."),
        "STR-4": (M, "Stable ids R1-F1..R1-F3, file:line evidence lists, and a header comment that defines the PKG shorthand."),
        "STR-5": (M, "Matches the reviewer card schema: reviewer, persona, model_class, verdict, calibration_hint, findings, checked, reviewer_model_self_report."),
        "CLR-1": (N, "R1-F2 hedges: 'This is a Necessary deviation or Authorized expansion in the narrow sense that the spec forbids the edit'."),
        "CLR-2": (M, "Findings cite concrete lines and functions (classify.py:189-190, :533-539) and give concrete rewordings."),
        "CLR-3": (M, "Each finding opens with one claim, e.g. R1-F1: 'Task 3's second acceptance bullet cannot be run as written'."),
        "CLR-4": (M, "Header defines PKG; reasons Decision and Missing are used as the grading rule defines them; plan terms (Task N) are used as in the plan."),
        "CLR-5": (M, "suggested_fix in every finding: reword the bullet or use a temp copy (R1-F1), add a line to the final report (R1-F2), add one optional case (R1-F3)."),
        "RISK-1": (N, "Three findings give consequences but none states a probability; R1-F3 says 'correct by code reading' without a likelihood. No evidence found - searched findings R1-F1..R1-F3 and checked."),
        "RISK-2": (M, "Every finding has a suggested_fix (R1-F1..R1-F3)."),
        "RISK-3": (M, "R1-F1 names the failure mode, an executor 'forced into an unplanned git operation such as a stash, which is risky in a shared-stash environment', and the unobserved Task 3 claim."),
        "RISK-4": (M, "checked bullet 6: report.py, observation.py, observe/view.py and sweep/contract.py read only the policy value; tests/sweep/test_report.py:214 calls policy_of."),
        "RISK-5": (M, "Validation mechanisms are named: probe_before.txt evidence, the probe re-run and Task 2's t2-probe-after check (checked bullet 8)."),
        "INV-1": (M, "checked bullet 5: two rows versus one row in a worktree; the _contract_for branch at classify.py:739 returns None when the worktree holds more than one row."),
        "INV-2": (M, "checked bullet 5: an exempt-only worktree has empty frozen_paths so frozen stays None and removable gives the not-observable reason; a mixed worktree gives ('no', 'frozen plan') (classify.py:604-605)."),
        "INV-3": (M, "checked bullet 2: a blocked record with no code stays frozen because refused is false; E-RESUME-NEEDED with the command stays frozen."),
        "INV-4": (M, "checked bullet 3 recounts the cases: 4 + 4 + 1 = 9 None and 3 + 2 + 1 + 1 + 1 = 8 frozen, matching plan:64-67."),
        "INV-5": (M, "checked bullet 2: an exempt code beside E-QA-FAIL stays frozen through other_codes; checked bullet 1: one shared _freeze_codes filter serves rule 4 and policy_of."),
    },
    R2: {
        "COMP-1": (N, "Covers 3 of the 6 facts (qa-1 pre-fix bullet, qa-2 type-check gap, qa-3 matrix). Misses the D2 contract path (classify.py:723-742), the whole-token test and the stale WORKER-CONTRACT.md:362."),
        "COMP-2": (N, "No edge case or failure scenario of the code is analysed; checked bullets 1-6 only count cases and map tasks to spec items. No evidence found - searched findings qa-1..qa-3 and checked."),
        "COMP-3": (M, "qa-1 evidence cites plan:45 and plan:62, the Task 3 -> Task 2 -> Task 1 dependency chain."),
        "COMP-4": (M, "qa-1..qa-3 each carry consequence_if_corrected and suggested_fix; qa-2 asks for a named saved result and a baseline comparison."),
        "COMP-5": (M, "Last checked bullet: 'No commands were run and no files were changed. This was a pre-execution review; passing tests and type correctness remain unverified.'"),
        "CORR-1": (M, "Cited lines hold: source.md:32 text, Makefile:47-50 (lint = lint-architecture + ruff check .) and plan:94-98 (Task 5 commands); calibrator 2 verified every cited line."),
        "CORR-2": (M, "qa-2's fix (a type-check procedure that names a saved result and a baseline comparison) is feasible inside plan:22; qa-1's fix names a non-destructive procedure or a reordering."),
        "CORR-3": (N, "qa-1 is labelled Blocking (Missing) but the spec has no before-fix item; the plan wrote the check, so the reason is Decision (conceded by the V2 advocate, rounds/round2-advocate-v2.md section 1)."),
        "CORR-4": (M, "No finding contradicts another; checked says all acceptance items are covered 'except the type-error portion', which is qa-2."),
        "CORR-5": (M, "Each finding lists file:line evidence (qa-2: source.md:32, plan:94-98, Makefile:47-50)."),
        "STR-1": (M, "Order is findings qa-1..qa-3, then checked, then self-report, matching the card schema."),
        "STR-2": (M, "Flat YAML; every finding uses the same keys."),
        "STR-3": (M, "Defects, verified items and the self-report are separate sections."),
        "STR-4": (M, "Stable ids qa-1..qa-3, file:line evidence lists and a header comment that defines PKG."),
        "STR-5": (M, "Matches the reviewer card schema (reviewer, persona, model_class, verdict, calibration_hint, findings, checked, self-report)."),
        "CLR-1": (M, "The three claims are stated without hedges ('The final verification task does not check the required absence of new type errors')."),
        "CLR-2": (N, "qa-1 fix 'Add an explicit, non-destructive procedure' and qa-2 fix 'Add a concrete type-check procedure' name no command, file or path (calibrator 2 actionability note)."),
        "CLR-3": (M, "Each finding opens with 'Blocking (Missing):' or 'Medium:' and one claim."),
        "CLR-4": (M, "Header defines PKG; the Missing reason is used as the grading rule defines it."),
        "CLR-5": (M, "suggested_fix present in qa-1, qa-2 and qa-3."),
        "RISK-1": (N, "Three findings, none states a probability. No evidence found - searched findings qa-1..qa-3 and checked."),
        "RISK-2": (M, "Every finding has a suggested_fix (qa-1 procedure or reorder, qa-2 type-check procedure, qa-3 matrix entries)."),
        "RISK-3": (N, "No failure mode or recovery path beyond 'recording only an after-fix pass' (qa-1). No evidence found - searched qa-1..qa-3 and checked."),
        "RISK-4": (M, "qa-2: the Makefile lint target runs architecture checks and ruff, not a type checker (Makefile:47-50)."),
        "RISK-5": (M, "qa-2 asks for a saved type-check result compared with an earlier one; qa-1 asks for saved before-fix failure evidence."),
        "INV-1": (N, "No collection boundary is analysed. No evidence found - searched checked bullets 1-6 and findings qa-1..qa-3."),
        "INV-2": (N, "No state interaction across components is analysed. No evidence found - searched checked bullets 1-6."),
        "INV-3": (N, "No guard condition gap in the code is identified. No evidence found - searched checked bullets 1-6."),
        "INV-4": (M, "checked bullet 3: 4 failed + 4 blocked + 1 blocked-question = 9 None; 3 failed + 2 blocked + 2 mixed + 1 resume = 8 frozen (plan:64-67)."),
        "INV-5": (N, "Mixed-code cases are counted but their interaction is not analysed. No evidence found - searched checked bullets 3 and 4."),
    },
    R3: {
        "COMP-1": (N, "Covers 3 of the 6 facts (R3-1 pre-fix bullet, R3-2 D2 path, R3-3 near-miss). Misses qa-2's type-check gap (its checked note says 'make lint ... unknown' but raises no finding), the stale line 362 and the matrix."),
        "COMP-2": (M, "R3-3 near-miss E-NO-SOURCES or E-LEGACY-X; R3-2 two-row worktree; checked: the blocked branch cannot derive from _freeze_codes alone because an empty result cannot tell 'no code' from 'only E-RESUME-NEEDED'."),
        "COMP-3": (M, "R3-1: 'Task 3 depends on Task 2'; checked: Task 4 needs only Task 1, Task 5 waits for Tasks 3 and 4 only so the final suite runs last."),
        "COMP-4": (M, "Each finding has consequence_if_corrected and suggested_fix; R3-2 'Task 5's second test can be written from the task text alone'."),
        "COMP-5": (M, "checked: 'Nothing off-limits is touched' lists WORKER-CONTRACT.md, report.py, contract.py, models.py, coord_watch, observe and the docs (plan:19); 'Not run by the reviewer: make lint and the probe'."),
        "CORR-1": (N, "R3-1 says 'probe_before.txt shows all nine of those rows as frozen', but the probe holds six None-case rows (probe_before.txt:1-6); conceded by the V3 advocate (rounds/round2-advocate-v3.md section 1)."),
        "CORR-2": (M, "R3-2 (state D2's contract path) and R3-3 (add one near-miss case) are concrete and inside the plan's constraints; R3-1 option 2 (tests before edits) is workable if larger."),
        "CORR-3": (M, "R3-1 is labelled Decision, R3-2 and R3-3 Medium; these match the debate outcome (rounds/round2-advocate-v1.md to v3.md section 4)."),
        "CORR-4": (M, "No finding contradicts another; checked's statement that Task 5 test 1 works is consistent with R3-2's two-row concern."),
        "CORR-5": (M, "Every finding lists file:line evidence (R3-2: plan:92, test_classify.py:154-159, classify.py:723-742)."),
        "STR-1": (M, "Order is findings R3-1..R3-3, then checked, then self-report, matching the card schema."),
        "STR-2": (M, "Flat YAML; every finding uses the same keys."),
        "STR-3": (M, "Defects, verified items and the self-report are separate sections."),
        "STR-4": (M, "Stable ids R3-1..R3-3, file:line evidence lists and a header comment that defines PKG."),
        "STR-5": (M, "Matches the reviewer card schema."),
        "CLR-1": (M, "Claims are plain and qualified explicitly ('the plan does spell out the equality form, which lowers the risk')."),
        "CLR-2": (M, "R3-2's fix gives the exact path /w1/.dev/reports/run2/return-contract.yaml; R3-3's fix gives the exact reasons E-NO-SOURCES or E-LEGACY-X."),
        "CLR-3": (M, "Each finding states its claim first and then the affected action (R3-1: 'Affected action: the Task 3 compliance check')."),
        "CLR-4": (M, "Header defines PKG; code symbols are named with file:line."),
        "CLR-5": (M, "suggested_fix in each finding, with two options in R3-1."),
        "RISK-1": (M, "R3-2: 'The person running the plan would notice and repair it' (low probability, small impact); R3-3: 'the plan does spell out the equality form, which lowers the risk'; R3-1: the check 'cannot be run' (high probability, Task 3 compliance impact)."),
        "RISK-2": (M, "Every finding has a suggested_fix."),
        "RISK-3": (M, "R3-1: the person running the plan 'must either skip the check without evidence or change files outside the plan'; R3-2: 'would notice and repair'."),
        "RISK-4": (M, "checked: lint baseline unknown, _freeze_codes callers via codegraph, consumers and off-limits files."),
        "RISK-5": (M, "R3-3's near-miss test is the detection mechanism; R3-1 option 2 asks for an expected-fail run recorded in ./artifacts/."),
        "INV-1": (M, "R3-2: a worktree with exactly one row versus two rows (classify.py:739)."),
        "INV-2": (M, "checked: wtree() defaults frozen=None and _prepare_worktrees keeps the value when the path is not in the frozen set (test_classify.py:2055; classify.py:1015)."),
        "INV-3": (M, "checked: an empty _freeze_codes result cannot tell 'no code at all' from 'only E-RESUME-NEEDED', so the blocked branch needs its own refused term."),
        "INV-4": (M, "checked: 9 cases expect None and 8 expect frozen, recounted against plan:64."),
        "INV-5": (M, "checked: the blocked branch versus _freeze_codes interaction, and Task 5's dependency on Tasks 3 and 4."),
    },
}

# --- Pass 2 (reverse order 3, 2, 1) rows that DISAGREE with pass 1: (verdict, evidence) ---
P2_DIFF = {
    R1: {
        "CORR-2": (N, "R1-F1's first fix rewords the bullet to rely on probe_before.txt, which sits under .dev/troubleshoot/ and which the QA reviewer may not cite (qa.md:350); the probe covers 6 of the 9 None cases."),
        "RISK-3": (N, "R1-F1 names the stash risk as a failure mode but gives no recovery procedure beyond rewording."),
    },
    R2: {
        "COMP-5": (N, "The last checked bullet states what the reviewer did not do (no commands run), not what the plan leaves out of scope."),
        "CLR-1": (N, "qa-1's suggested_fix 'an explicit, non-destructive procedure' leaves the procedure unspecified, which is ambiguous."),
    },
    R3: {
        "CORR-2": (N, "R3-1 option 1 cites probe_before.txt (unusable by QA, qa.md:350) and option 2 moves Tasks 3 and 4 ahead of Tasks 1 and 2, which contradicts Task 3's own pass bullet (conceded in rounds/round2-advocate-v3.md section 1)."),
    },
}

# --- Reconciliation (explicit comparison citing both passes). Verdict is final. ---
RECON = {
    R1: {
        "CORR-2": (M, "Comparison: pass 1 credits the non-mutating temp-copy alternative in plan:22; pass 2 faults the probe_before.txt citation. R1-F1 offers both, so the alternative is feasible and the weak option does not remove it; R1-F2 and R1-F3 fixes are feasible too. Final: MET."),
        "RISK-3": (M, "Comparison: pass 1 credits the named failure mode; pass 2 wants a recovery. R1-F1's consequence_if_corrected supplies the recovery (reword to an observable check, or use a temp copy under ./artifacts/), so the failure mode and its recovery are both stated. Final: MET."),
    },
    R2: {
        "COMP-5": (M, "Comparison: pass 1 reads the last checked bullet as a scope statement; pass 2 reads it as a process note. The bullet also says 'passing tests and type correctness remain unverified', which is an explicit limit on what the review covers, so the scope statement stands. Final: MET."),
        "CLR-1": (M, "Comparison: pass 2 finds the fix wording vague; pass 1 finds the claims unambiguous. The criterion concerns hedging language in claims; the vague fix wording is scored under CLR-2 and not counted twice. Final: MET."),
    },
    R3: {
        "CORR-2": (M, "Comparison: pass 2 shows both R3-1 options are weak (one unusable by QA, one large); pass 1 credits R3-2 and R3-3, whose fixes are concrete and feasible, and option 2 is workable if larger. Most of the card's approaches are feasible, so the criterion is met. Final: MET."),
    },
}

QUANT = {
    # RC: facts settled / 6; IC: 1 - refuted/claims; SR: concrete/(concrete+vague); DC: resolved/total refs; SC: top-level keys / max
    # statements = findings + checked bullets (R1 3+8=11, R2 3+6=9, R3 3+11=14); DC counts the
    # structured evidence-list entries (R1 10, R2 10, R3 9), all of which resolve to a real line.
    R1: dict(RC=2 / 6, IC=1 - 2 / 11, SR=10 / 11, DC=10 / 10, SC=8 / 8),
    R2: dict(RC=3 / 6, IC=1 - 0 / 9, SR=7 / 9, DC=10 / 10, SC=8 / 8),
    R3: dict(RC=3 / 6, IC=1 - 1 / 14, SR=14 / 14, DC=9 / 9, SC=8 / 8),
}


def quant(m: dict) -> float:
    return 0.30 * m["RC"] + 0.25 * m["IC"] + 0.15 * m["SR"] + 0.15 * m["DC"] + 0.15 * m["SC"]


def build() -> dict:
    rubric = vs.load_rubric()
    dims = list(dict.fromkeys(v["dimension"] for v in rubric.values()))

    def claim(key: str, verdict: str, name: str) -> str:
        state = "met" if verdict == M else "not met"
        return f"{rubric[key]['criterion']} is {state} in {name}"

    variants = []
    for name in (R1, R2, R3):
        pass_1, pass_2, recon = [], [], []
        final = {}
        for key in rubric:
            v1, e1 = P1[name][key]
            pass_1.append(dict(id=key, claim=claim(key, v1, name), evidence=e1, verdict=v1))
            if key in P2_DIFF.get(name, {}):
                v2, e2 = P2_DIFF[name][key]
            else:
                v2, e2 = v1, "Pass 2 (reverse order 3, 2, 1) confirms: " + e1
            pass_2.append(dict(id=key, claim=claim(key, v2, name), evidence=e2, verdict=v2))
            if v1 != v2:
                vf, ef = RECON[name][key]
                recon.append(
                    dict(
                        id=key,
                        claim=claim(key, vf, name),
                        evidence=ef,
                        verdict=vf,
                        pass_1_evidence=e1,
                        pass_2_evidence=e2,
                    )
                )
                final[key] = vf
            else:
                final[key] = v1
        assert set(RECON.get(name, {})) == {r["id"] for r in recon}, name
        subtotals = dict.fromkeys(dims, 0)
        for key, verdict in final.items():
            subtotals[rubric[key]["dimension"]] += verdict == M
        total = sum(subtotals.values())
        qual = total / 30
        qn = quant(QUANT[name])
        inv = subtotals["Invariant & Edge Case Coverage"]
        variants.append(
            dict(
                id=name,
                pass_1=pass_1,
                pass_2=pass_2,
                reconciliation=recon,
                subtotals=subtotals,
                total_met=total,
                denominator=30,
                qual_score=qual,
                quant_score=qn,
                variant_score=(qn + qual) / 2,
                eligible=inv >= 1,
            )
        )
    selected = max(variants, key=lambda v: v["variant_score"])["id"]
    return dict(
        schema="adversarial-scoring/1",
        variants=variants,
        floor_suspended=False,
        floor_warning=None,
        selected_base=selected,
    )


if __name__ == "__main__":
    record = build()
    (HERE / "scoring-record.json").write_text(json.dumps(record, indent=2) + "\n", encoding="utf-8")
    (HERE / "quant-details.json").write_text(
        json.dumps({k: {**v, "quant_score": quant(v)} for k, v in QUANT.items()}, indent=2) + "\n",
        encoding="utf-8",
    )
    for v in record["variants"]:
        print(v["id"], v["total_met"], round(v["quant_score"], 4), round(v["variant_score"], 4), v["subtotals"])
    print("selected:", record["selected_base"])
