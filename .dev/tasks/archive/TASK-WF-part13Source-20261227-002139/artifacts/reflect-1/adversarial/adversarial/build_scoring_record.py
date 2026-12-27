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
    "COMP-1": (N, "No evidence found - the card gives no requirement-by-requirement coverage (searched the six opening lines) and did not see the loose counting recipe of plan line 119, which came up only in the debate (round2-variant-2, New evidence)."),
    "COMP-2": (M, "F1: 'An unpinned-only user never gets that line, so both mislead.'"),
    "COMP-3": (M, "'Removing the rename entry breaks no reader other than line 490, which the plan replaces.'"),
    "COMP-4": (M, "'no blocking defect; one Medium guide gap and one Note.'"),
    "COMP-5": (M, "'Not checked: no test or lint was run (read-only), and what `claude plugin uninstall` does was not verified.'"),
    "CORR-1": (N, "F1: 'so both mislead' goes too far for the sentence at guide lines 488 to 490, which plan line 111 does not order kept; conceded in round2-variant-1 (Response to criticisms, 1).",
               M, "The facts were confirmed by both advocates: guide line 486 holds the clause, plan line 111 keeps those sentences, defaults line 58 reads 'installs by default'.",
               N, "The criterion asks that no statement be shown false. One half of the first finding was withdrawn by the card's own advocate as overstated."),
    "CORR-2": (M, "'The `wanted` change does what Step C says, adds no install today beyond restoring the lost default, and can be tested': confirmed by both advocates under A-001."),
    "CORR-3": (N, "The opening line says 'one Medium guide gap' and the block carries 'severity':'MAJOR' for the same finding; its category is 'other'."),
    "CORR-4": (M, "The opening line (no blocking defect, one Medium, one Note) and the two 'blocking':false rows agree."),
    "CORR-5": (M, "Each finding names its lines: 'guide:486', 'guide:488-490', 'user_settings_defaults.json:58'."),
    "STR-1": (M, "What was checked, what holds, what was not checked, then the findings block with the Medium finding first."),
    "STR-2": (M, "One H2 heading ('Findings block') and two findings of the same shape under it."),
    "STR-3": (M, "The statements of what holds and the 'Not checked' line are kept apart from the findings."),
    "STR-4": (N, "No evidence found - 'refs' is empty in both findings and nothing points to a requirement row or to the first-pass card (searched the whole card)."),
    "STR-5": (N, "No evidence found - the card has no verdict word (PASS or FAIL) and no lens or grounding line (searched the lines above 'Findings block'); round1-variant-1 concedes 'Variant 1 never writes the word PASS'."),
    "CLR-1": (M, "Direct wording: 'Removing the rename entry breaks no reader other than line 490, which the plan replaces.'"),
    "CLR-2": (M, "Concrete references: guide lines 486 and 488 to 490, defaults line 58, installer line 490, plan lines 111 and 15 to 20."),
    "CLR-3": (M, "Each finding states one defect: the guide sentences (F1), the catalog description (F2)."),
    "CLR-4": (N, "No evidence found - '`wanted`', 'the rename entry', 'the both-copies test' and 'Step B' are used without saying what they are (searched the whole card)."),
    "CLR-5": (N, "No evidence found - F1 names no replacement wording and F2 says only 'the approver should know'; the blind calibration says 'neither states a concrete replacement or plan edit'."),
    "RISK-1": (N, "No evidence found - two risks to the plan are given with their effect (F1, F2); a third is only named as not verified (searched both claims and the opening lines)."),
    "RISK-2": (N, "No evidence found - neither finding gives a repair (searched both claims)."),
    "RISK-3": (M, "'the both-copies test fails after Step B because the removal advice still prints at an old commit': a failure and its cause."),
    "RISK-4": (M, "'what `claude plugin uninstall` does was not verified': the outside program the guide text depends on."),
    "RISK-5": (M, "'Read against the code, the test failures the plan predicts hold' and the change 'can be tested'."),
    "INV-1": (N, "No evidence found - no empty or odd input is examined (an empty work list, a settings value that is not true or false; searched the whole card)."),
    "INV-2": (N, "No evidence found - nothing on what one run leaves behind for the next (searched the whole card)."),
    "INV-3": (M, "F1: 'An unpinned-only user never gets that line': the condition under which the installer prints the advice."),
    "INV-4": (N, "No evidence found - no count of the plan is recounted (eight ids, 27 entries, six and three failing tests; searched the whole card)."),
    "INV-5": (M, "'the both-copies test fails after Step B' (Task 1's steps with a kept test) and 'Removing the rename entry breaks no reader other than line 490' (Task 2 with the installer)."),
}

V2 = {
    "COMP-1": (N, "'Checked all source deliverables, the amended requirements, proposed tests ... guide changes and closing checks', yet the guide clause plan line 111 keeps and the catalog description were not seen; conceded in round1-variant-2 ('I missed the guide gap')."),
    "COMP-2": (N, "No evidence found - no edge case or failure of the planned behaviour is examined (searched the one claim and the opening lines)."),
    "COMP-3": (M, "F1 names 'the prerequisite that part 10 be merged and the ban on running alongside another part'."),
    "COMP-4": (M, "'PASS. One non-blocking coverage finding.'"),
    "COMP-5": (M, "'No files changed and no tests or commands ran. Runtime results remain unverified because this is a review before implementation.'"),
    "CORR-1": (N, "'The product requirements have tasks and meaningful checks' does not hold for the guide's removal paragraph: no check of plan lines 117 to 121 would fail on the kept clause; conceded in round1-variant-2 (Concessions)."),
    "CORR-2": (M, "F1: 'Record both as coordinator checks, not product tasks' is the handling both advocates kept."),
    "CORR-3": (N, "F1 says 'Medium' in its claim and carries 'severity':'MAJOR' in the block; a file of the review is cited with the role 'plan'."),
    "CORR-4": (M, "'PASS', 'One non-blocking coverage finding' and the one 'blocking':false row agree."),
    "CORR-5": (M, "The finding carries citations with line ranges: source 42 to 48, the coverage table 2 to 15 and 209 to 223."),
    "STR-1": (M, "Verdict, what was reviewed, what was checked, the result, what was not done, then the findings block."),
    "STR-2": (M, "One H2 heading ('Findings block') and one finding under it."),
    "STR-3": (M, "'Checked all source deliverables ...' and 'No files changed and no tests or commands ran' are kept apart from the finding."),
    "STR-4": (N, "No evidence found - 'refs' is empty and nothing points to a requirement row by id (searched the whole card)."),
    "STR-5": (M, "Verdict word, the path of the plan reviewed, a statement of what was checked, a fenced findings-v2 block and a self-report line."),
    "CLR-1": (M, "Direct wording: 'The coverage matrix leaves out two execution conditions.'"),
    "CLR-2": (N, "No evidence found - 'Checked all source deliverables, the amended requirements, proposed tests' names no line of the plan, a test or the code.",
              M, "F1 names source lines 42 to 48 and two line ranges of the coverage table.",
              M, "The one finding the card makes is concrete. That the list of what was checked names no line is counted under COMP-1."),
    "CLR-3": (M, "The one finding states one point and opens with its grade: 'Medium: The coverage matrix omits ...'."),
    "CLR-4": (N, "No evidence found - 'the coverage matrix', 'part 10' and 'the amended requirements' are used without saying what they are (searched the whole card)."),
    "CLR-5": (M, "F1 ends with what to do: 'Record both as coordinator checks, not product tasks.'"),
    "RISK-1": (N, "No evidence found - no risk to the plan is given; F1 concerns the review's own record (searched the whole card)."),
    "RISK-2": (M, "F1 ends with its repair: 'Record both as coordinator checks, not product tasks.'"),
    "RISK-3": (N, "No evidence found - no failure of the planned installer behaviour and no recovery from one is examined (searched the whole card)."),
    "RISK-4": (N, "No evidence found - Claude Code, the outside program the plan depends on, is not mentioned (searched the whole card)."),
    "RISK-5": (N, "No evidence found - 'meaningful checks' is asserted without naming one check (searched the whole card)."),
    "INV-1": (N, "No evidence found - no empty or odd input is examined (searched the whole card)."),
    "INV-2": (N, "No evidence found - nothing on what one run leaves behind for the next (searched the whole card)."),
    "INV-3": (N, "No evidence found - no condition of the installer is examined (searched the whole card)."),
    "INV-4": (N, "No evidence found - 'Its coverage total therefore excludes two source conditions' is a total of the review's own record; no count of the plan is recounted, and the one loose recipe (plan line 119) was not seen."),
    "INV-5": (N, "No evidence found - no combination of two tasks or of a task with existing code is examined (searched the whole card)."),
}

# Quantitative layer. RC: share of the 3 distinct points the two cards raise between them (the guide clause plan
# line 111 keeps; the catalog description line; the two rows missing from the review's table) that the card
# raises: 2 and 1. IC: 1 minus contradictions over claims (variant 1: MAJOR against "Medium" for one finding, in
# about eight claims; variant 2: MAJOR against "Medium", and "meaningful checks" against the guide gap its own
# advocate conceded, in about six claims). DC: no unresolved internal reference in either card. SC: H2 sections
# over the larger count. SR is computed from the card text.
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
RC = {"reviewer-1-card": 2 / 3, "reviewer-2-card": 1 / 3}
IC = {"reviewer-1-card": 7 / 8, "reviewer-2-card": 4 / 6}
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
          "sr", round(sr(FILES[v["id"]]), 4), "h2", H2[v["id"]], "rc", round(RC[v["id"]], 4), "ic", IC[v["id"]],
          "eligible", v["eligible"])
