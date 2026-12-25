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
    "COMP-1": (N, "The card made no pass from the source clauses to the plan: it misses the second half of the isolation rule (source line 83), conceded in round1-variant-1 (Concessions) and round2-variant-1 (Response to criticisms, item 2)."),
    "COMP-2": (M, "Row 1: the opt-out fixture with both older pinned plugins switched off; row 4: a recorded commit that differs from the pin makes every run update again."),
    "COMP-3": (M, "'The nine-plus-one split of odd Orca replies against launch.py' and row 5 (two documents that depend on the Orca behaviour)."),
    "COMP-4": (N, "No evidence found - the header says '5 (2 blocking)' but the card has no verdict line or pass rule."),
    "COMP-5": (M, "'Not checked: I ran no tests or code' and 'I did not verify the upstream plugin, its commit, or how Claude Code treats a subfolder source.'"),
    "CORR-1": (M, "All five findings held in both rounds; that the filter selects the opt-out test was confirmed by run output (diff of the debate, observation O1)."),
    "CORR-2": (M, "The fix of row 1 (also switch off the new plugin at test lines 307-311) was accepted by both Round 2 advocates.",
               N, "The first fix of row 2, 'add and not playwright to the filter', does not work without parentheses.",
               N, "The first-named fix of a blocking finding would leave the check unpassable; conceded by the card's own advocate in both rounds. The alternative it names (a second expected failure) works, but an implementer would take the first."),
    "CORR-3": (N, "Rows 4 and 5 say 'Medium' in the text and LOW in the severity column; row 1 is labelled Regression while the summary counts 'Regression: 0'."),
    "CORR-4": (N, "Row 1 is labelled Regression and the summary says 'Regression: 0'.",
               M, "The summary explains it on the same line: '0 as spec units. Row 1 is the broken test behind check 3'.",
               M, "The two statements are reconciled inside the card; the confusing label is already counted under CORR-3."),
    "CORR-5": (M, "Every row has an 'Evidence (file:line)' cell, for example tests/cli/test_install_user_setup.py:304-323 and src/superclaude/cli/install_user_setup.py:474-478."),
    "STR-1": (M, "Header, Deviations, Adherence summary, Notes (Fixes, checked, not checked), Findings block."),
    "STR-2": (M, "Four H2 sections, bold sub-heads only inside Notes, no orphaned subsection."),
    "STR-3": (M, "Deviations hold the defects, Fixes the changes, 'What I checked and found sound' the method, 'Not checked' the limits."),
    "STR-4": (M, "The Fixes and the summary refer to the table by row number ('Row 1', 'Rows 3 and 4')."),
    "STR-5": (M, "Header block, deviation table, adherence summary, fenced findings-v2 block and a self-report line."),
    "CLR-1": (M, "Direct wording: 'so Task 3's acceptance check cannot pass', 'The new pinned Understand-Anything stays on, so the folder is written'."),
    "CLR-2": (M, "Concrete references: test lines 307-311, plan lines 73, 105 and 129, install_user_setup.py:594."),
    "CLR-3": (M, "Each section has one job (see STR-3)."),
    "CLR-4": (M, "Plain words throughout; no undefined code or shorthand in the text."),
    "CLR-5": (M, "'Fixes' gives a change for rows 1 to 4."),
    "RISK-1": (N, "No evidence found - a severity per row, but no likelihood for any risk."),
    "RISK-2": (N, "Row 5 (two documents) has no fix; searched the Fixes list."),
    "RISK-3": (M, "Row 4: the failure mode (every run updates over the network again) with its check (run the installer twice)."),
    "RISK-4": (M, "Row 4 and 'Not checked': what Claude Code records for a plugin taken from a subfolder is outside this repository and unverified."),
    "RISK-5": (M, "Fix for rows 3 and 4: 'have them run the installer twice. The second run should report already installed'."),
    "INV-1": (M, "Row 1 is the empty case: no pinned plugin on must leave no catalogue folder, and the new default makes the set non-empty."),
    "INV-2": (M, "Row 1: the settings written by the merge decide what the plugin step does next (test lines 304-323 against installer lines 474-478)."),
    "INV-3": (N, "No evidence found - no missing guard is named; the isolation rule of source line 83 was missed."),
    "INV-4": (M, "'The settings count of 28', 'The single match for acceptance check 1', 'The nine-plus-one split of odd Orca replies'."),
    "INV-5": (M, "Row 2: the test added in Task 2 and the filter of Task 3 combine into a check that cannot pass."),
}

V2 = {
    "COMP-1": (M, "'Spec units audited: 45, comprising the 42 supplied inferred rows and three omitted ordering requirements'; it alone found the dropped half of source line 83."),
    "COMP-2": (M, "F3: the opt-out fixture that disables only two catalogue plugins before asserting that no catalogue exists."),
    "COMP-3": (M, "F5: the safe-settings prerequisite and the two ordering rules; 'Not independently verified: 1, completion of the prerequisite safe-settings work'."),
    "COMP-4": (M, "'Verdict: FAIL' and 'Total deviations: 5, comprising 4 blocking findings and 1 minor coverage-record finding'."),
    "COMP-5": (M, "'I ran no commands, tests, installer steps or network requests' and 'Upstream contents and actual plugin loading remain unchecked.'"),
    "CORR-1": (N, "F2 presents the notice test as part of the filter defect although plan line 105 allows it to fail.",
               M, "The card's own words are 'despite being explicitly allowed to fail until the next task'; what it states about the code and the plan is true.",
               M, "The statements of fact held in both rounds; what was wrong is the grade of F1 and F4, which is counted under CORR-3."),
    "CORR-2": (N, "No evidence found - the card states no fix or approach for any finding (conceded in round1-variant-2 and round2-variant-2)."),
    "CORR-3": (N, "Every row is labelled Drift and MEDIUM in the table while the text of four says 'Blocking' and the block says MAJOR."),
    "CORR-4": (M, "The verdict line (4 blocking, 1 minor) matches the blocking flags of the block; the table label mismatch is counted under CORR-3."),
    "CORR-5": (M, "Every row has an 'Evidence (file:line)' cell with full paths and line numbers."),
    "STR-1": (M, "Header with verdict, Deviations, Adherence summary, Notes, Findings block."),
    "STR-2": (M, "Four H2 sections, no orphaned subsection."),
    "STR-3": (M, "Deviations hold the defects and Notes the method and limits.",
              N, "F5 is a finding about the review's own requirement table, placed among findings on the plan.",
              N, "A finding on a review input sits in the same table as the plan's defects, so the debate had to set it apart (conceded in round2-variant-2)."),
    "STR-4": (M, "The ids F1 to F5 link the table rows to the findings block."),
    "STR-5": (M, "Header block, deviation table, adherence summary, fenced findings-v2 block and a self-report line."),
    "CLR-1": (M, "Direct wording: 'The completion check cannot pass after only the prescribed changes.'"),
    "CLR-2": (M, "Concrete references: source.md:66, plan lines 73, 135 and 139-140, test lines 307-323."),
    "CLR-3": (M, "Each row has one subject and one consequence."),
    "CLR-4": (N, "'Drift', 'INF-022' and 'Authorized expansion: 2' are used without definition or itemisation."),
    "CLR-5": (N, "No evidence found - no finding states a change or a next step."),
    "RISK-1": (N, "No evidence found - no likelihood for any risk."),
    "RISK-2": (N, "No evidence found - no mitigation for any finding."),
    "RISK-3": (M, "F1: 'The plugin can therefore meet every planned completion check without being shown to install or load.'"),
    "RISK-4": (M, "'Upstream contents and actual plugin loading remain unchecked' and the unverified prerequisite work."),
    "RISK-5": (M, "F1 names the missing validation: the fresh installation and plugin-loading check on a disposable workspace."),
    "INV-1": (M, "F3: with the two older catalogue plugins off the catalogue must not be written; a third enabled one changes that."),
    "INV-2": (M, "F4: the process's HOME and path overrides at import time against the home passed as an argument."),
    "INV-3": (M, "F4: 'Passing a temporary home argument and replacing program calls does not set the process's HOME or its other path overrides before import.'"),
    "INV-4": (M, "'45, comprising the 42 supplied inferred rows and three omitted ordering requirements'; 'finding counts and requirement counts differ'."),
    "INV-5": (M, "F2: the browser test added earlier and the migration task's filter combine into a check that cannot pass."),
}

# Quantitative layer. RC: share of the 6 distinct real findings of the two cards the card raises
# (broken opt-out test, test filter, fresh-install check, recorded commit, isolation rule, stale
# documents): 5 and 4. IC: 1 minus contradictions over claims (one label conflict in about twelve
# claims in each card). DC: no unresolved internal reference in either card. SC: H2 sections over the larger count. SR is computed from the card text.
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
RC = {"reviewer-1-card": 5 / 6, "reviewer-2-card": 4 / 6}
IC = {"reviewer-1-card": 11 / 12, "reviewer-2-card": 11 / 12}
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
