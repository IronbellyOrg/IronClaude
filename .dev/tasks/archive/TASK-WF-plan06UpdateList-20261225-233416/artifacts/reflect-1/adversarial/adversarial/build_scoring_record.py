"""Build scoring-record.json for this debate (judge passes 1 and 2, reconciliation).

Pass 1 scored reviewer-1-card then reviewer-2-card; pass 2 scored them in reverse.
Each entry: id -> (pass1 verdict, pass1 evidence[, pass2 verdict, pass2 evidence,
reconciled verdict, reconciled evidence]). Two-item entries mean both passes agreed.
"""

import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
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
    "COMP-1": (N, "'Spec units audited: 12 (4 required changes, 1 special case, 2 acceptance checks, 5 listed tests)': no pass over the source's safety and process rules; conceded in round2-variant-1 (Response to criticisms, item 3)."),
    "COMP-2": (M, "Row 3: an unreadable file as the only problem; row 5: the failures that install_skill_command returns itself."),
    "COMP-3": (M, "Row 1: 'The list-target test still fails until Task 3 and the import-path test until Task 5.'"),
    "COMP-4": (M, "'Verdict: FAIL, with 4 blocking and 2 minor findings' and 'Fix the four blocking findings in the plan, then review it again.'"),
    "COMP-5": (M, "'Not run: no test, installer or command (read-only)' and 'I did not run or count its concern about how the by-hand command is put together'."),
    "CORR-1": (N, "Row 4 says the criterion 'cannot catch a problem with this change there'; the same test file loads the real command line in a new process (tests/cli/test_coordinator_standing_branch.py:621-665 through src/superclaude/cli/__init__.py). Conceded by the card's own advocate in both rounds."),
    "CORR-2": (M, "Smallest fixes 1, 2, 3 and 6 were accepted as workable by both Round 2 advocates (round2-variant-2, table column 'First rebuttal's change')."),
    "CORR-3": (N, "Rows 3 and 4 say 'Blocking' in the text and MEDIUM in the Severity column; row 3 names the clause 'Missing' where the behaviour is in plan line 99 (conceded, round1-variant-1 Concessions 2 and 3)."),
    "CORR-4": (N, "Blocking rows carry the severity MEDIUM.",
               M, "The header ('4 blocking and 2 minor'), the table and the findings block agree on which findings block; the label mix is one of terms.",
               M, "No two statements of the card exclude each other; the label mix is already counted under CORR-3."),
    "CORR-5": (M, "Every row has an Evidence cell, for example 'src/superclaude/cli/main.py:540-548; src/superclaude/cli/doctor.py:362-367'."),
    "STR-1": (M, "Header, Deviations, smallest fixes, Adherence summary, Notes, Findings block."),
    "STR-2": (M, "Four H2 sections, no orphaned subsection."),
    "STR-3": (M, "Deviations hold the defects, 'Smallest fixes' the changes, Notes what was checked and what was not run."),
    "STR-4": (M, "The fixes are numbered like the table rows (1 to 6) and the block ids F1 to F6 follow the same order."),
    "STR-5": (M, "Header block, deviation table, adherence summary, fenced findings-v2 block and a self-report line."),
    "CLR-1": (M, "Direct wording: 'a plain `superclaude doctor` will not name the unreadable file. Details print only with `--verbose`'."),
    "CLR-2": (M, "Concrete references: plan lines 69, 99, 140, 48, 126, 66, 41; main.py:540-548; '32 of 32 selected'."),
    "CLR-3": (M, "Each section has one job (see STR-3)."),
    "CLR-4": (M, "Plain words; the one option it uses is explained in place ('`-k` also matches the file name')."),
    "CLR-5": (M, "'Smallest fixes' gives one change per finding, the first as a ready filter expression."),
    "RISK-1": (N, "No evidence found - a severity per row, no likelihood for any risk."),
    "RISK-2": (M, "'Smallest fixes' 1 to 6: one mitigation for each of the six findings."),
    "RISK-3": (M, "Row 3: code that adds the new line only in the missing-skill branch 'reports \"passed\" when the unreadable file is the only problem'."),
    "RISK-4": (N, "No evidence found - nothing on a program outside the repository; the real codegraph program that the unstubbed list test starts was not seen (searched Deviations and Notes)."),
    "RISK-5": (M, "Fix 2: 'Add one assertion on `warnings`'; fix 3: 'assert `passed is False`'; fix 5: 'assert a single mark on a \"Skill not found\" run'."),
    "INV-1": (M, "Row 3 and fix 3: the commands folder where bad.md is the only problem."),
    "INV-2": (M, "Row 1: which tests are still red at the end of Task 2, Task 3 and Task 5."),
    "INV-3": (M, "Row 3: 'no check shows that an unreadable file alone makes the skills check fail'; row 5: no check on returned failures."),
    "INV-4": (M, "'The step-wrapper count is 9 today and 18 after Task 2' and '32 of 32 selected'."),
    "INV-5": (M, "Row 1: the tests Task 1 adds combined with the filter of Task 2 give a check that cannot pass."),
}

V2 = {
    "COMP-1": (M, "'Checked all six tasks, both source acceptance checks, the five required tests, the added install-skill test, and all 42 coverage rows against the source.'",
               N, "It did not see that the 'names the file' behaviour of source line 15 is not delivered for a plain doctor run, nor the source's changelog-commit rule.",
               N, "A pass over the rows that still misses a required behaviour of the source does not cover it; conceded in round1-variant-2 (Concessions 1) and round2-variant-2 (item 4)."),
    "COMP-2": (M, "F2: 'a folder containing an unreadable command and no missing skills would incorrectly pass the health check'."),
    "COMP-3": (M, "F1: 'Task 3 explicitly depends on Task 2'; the tests 'remain failing until Tasks 3 and 5 respectively'."),
    "COMP-4": (M, "'Verdict: FAIL' and 'Findings: 2 blocking, 1 Medium'."),
    "COMP-5": (M, "'No commands were run and no files were changed. Runtime results were assessed only from the supplied evidence.'"),
    "CORR-1": (M, "The facts of all three findings held in both rounds (round1-variant-1, Steelman: 'two blockers, both real')."),
    "CORR-2": (M, "Each 'Required correction' is workable; the one for F2 (keep the mixed case, add a file-only case) is the repair both Round 2 advocates agreed."),
    "CORR-3": (N, "F2 is filed under category 'other' and F3, a finding on a review input, under 'Drift' (conceded, round1-variant-2 Concessions 4 and 5)."),
    "CORR-4": (M, "The verdict line (2 blocking, 1 Medium) matches the blocking flags of the findings block."),
    "CORR-5": (M, "Every finding cites full paths with line numbers, for example doctor.py:357-366 and source.md:42."),
    "STR-1": (M, "Header with verdict, Findings, Coverage and verification notes, Findings block."),
    "STR-2": (M, "Three H2 sections with one H3 per finding, no orphaned subsection."),
    "STR-3": (M, "Findings hold the defects and the notes the method.",
              N, "F3 is a finding about the review's own coverage record, placed among the findings on the plan.",
              N, "A finding on a review input sits beside the plan's defects, so the debate had to set it apart (conceded, round2-variant-2 item 4)."),
    "STR-4": (M, "The ids F1 to F3 link the prose findings to the findings block."),
    "STR-5": (M, "Header block, findings, notes, fenced findings-v2 block and a self-report line."),
    "CLR-1": (M, "Direct wording: 'Task 2 cannot meet its acceptance check after completing only its assigned changes'."),
    "CLR-2": (M, "Concrete references: plan line 69, plan lines 43-44, checks.out:1-4, doctor.py:357-366."),
    "CLR-3": (M, "Each finding has one subject, one consequence and one correction."),
    "CLR-4": (N, "'Drift', 'INF-014' and 'INF-023' are used without a definition."),
    "CLR-5": (M, "Every finding ends with a 'Required correction'."),
    "RISK-1": (N, "No evidence found - no likelihood for any risk."),
    "RISK-2": (M, "A 'Required correction' for each of the three findings."),
    "RISK-3": (M, "F2: 'An implementation could catch unreadable files, add the required message, and still calculate success solely from missing skills.'"),
    "RISK-4": (N, "No evidence found - nothing on a program or service outside the repository (searched Findings and notes)."),
    "RISK-5": (M, "F2: 'Assert that the result is unsuccessful and names the unreadable file.'"),
    "INV-1": (M, "F2: a commands folder that holds an unreadable command and no command with a missing skill."),
    "INV-2": (M, "F1: which tests are red when Task 2 ends, against Tasks 3 and 5."),
    "INV-3": (M, "F2: the result computed 'solely from missing skills', with no guard on the unreadable-file case."),
    "INV-4": (M, "'both the whole-file collection and Task 2 selection collect 32 tests'; 'The 16 automatically unmatched rows'."),
    "INV-5": (M, "F1: the tests of Task 1 combined with the filter of Task 2."),
}

# Quantitative layer. RC: share of the 7 distinct points the two cards raise between them (test filter,
# hidden doctor line, unreadable-file test, coordinator test reason, cross mark, stand-in name, coverage-record
# omission) that the card raises: 6 and 3. IC: 1 minus contradictions over claims (variant 1: one label
# conflict in about fourteen claims; variant 2: none in about eight). DC: no unresolved internal reference
# in either card. SC: H2 sections over the larger count. SR is computed from the card text.
VAGUE = re.compile(r"\b(appropriate|as needed|properly|adequate|should consider|might|various|etc\.?|best practices|industry standard)\b", re.I)
CONCRETE = re.compile(r"\b\d+(?:[-:.]\d+)*\b")


def sr(name):
    text = (HERE / name).read_text(encoding="utf-8")
    concrete, vague = len(CONCRETE.findall(text)), len(VAGUE.findall(text))
    return concrete / (concrete + vague)


def h2(name):
    return len(re.findall(r"^## ", (HERE / name).read_text(encoding="utf-8"), flags=re.M))


FILES = {"reviewer-1-card": "variant-1-original.md", "reviewer-2-card": "variant-2-original.md"}
H2 = {k: h2(v) for k, v in FILES.items()}
RC = {"reviewer-1-card": 6 / 7, "reviewer-2-card": 3 / 7}
IC = {"reviewer-1-card": 13 / 14, "reviewer-2-card": 1.0}
QUANT = {
    k: 0.30 * RC[k] + 0.25 * IC[k] + 0.15 * sr(FILES[k]) + 0.15 * 1.0 + 0.15 * H2[k] / max(H2.values())
    for k in FILES
}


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
    qual, q = total / 30, QUANT[name]
    return {
        "id": name, "pass_1": p1, "pass_2": p2, "reconciliation": recon,
        "subtotals": sub, "total_met": total, "denominator": 30,
        "qual_score": qual, "quant_score": q, "variant_score": (qual + q) / 2,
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
(HERE / "scoring-record.json").write_text(json.dumps(record, indent=2) + "\n", encoding="utf-8")
for v in record["variants"]:
    print(v["id"], v["subtotals"], v["total_met"], round(v["quant_score"], 6), round(v["variant_score"], 6),
          "sr", round(sr(FILES[v["id"]]), 4), "h2", H2[v["id"]])
