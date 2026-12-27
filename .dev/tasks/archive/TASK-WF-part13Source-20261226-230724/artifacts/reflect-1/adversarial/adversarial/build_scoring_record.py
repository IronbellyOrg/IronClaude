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
    "COMP-1": (N, "No evidence found - the card lists no requirement-by-requirement coverage (searched the three opening lines), and it did not raise the evidence run that leaves out the version pin test (plan line 142, source line 24) or the consequence for later pin withdrawals (plan line 21); both came up only in the debate (round2-variant-2, N-1; round1-variant-1, E-1)."),
    "COMP-2": (M, "F4: 'Untrue if Ponytail and TypeSafe are both off or claude is absent: the catalog is not rewritten.'"),
    "COMP-3": (M, "F3: 'The quiet second run needs install records.'"),
    "COMP-4": (M, "'Verdict: FAIL, because two acceptance checks cannot pass as written (F1, F2).'"),
    "COMP-5": (M, "'Not checked: nothing was run, and the Claude Code documentation claim behind Task 3 is unverified.'"),
    "CORR-1": (M, "No statement of the card was shown false in the debate: both advocates confirmed F1 to F6 against the code (round1-variant-2, C-001 to C-006), and blind calibration gave 0.90 or more to F1 to F5."),
    "CORR-2": (N, "F5: 'Search understand[-_]anything' finds nothing with the fixed-text option of plan lines 23 and 37; conceded in round2-variant-1 (Positions, C-005).",
               M, "F1: 'Remove that test in Task 1' is the repair both advocates kept, and F2 names the one line that reads the list.",
               N, "The criterion asks that the approaches work as stated. One of the two repairs the card gives does not work as written, and its own advocate conceded it."),
    "CORR-3": (M, "Within the card each word is used one way: 'blocking':true goes with 'unpassable-check' for F1 and F2, and 'MINOR' with 'blocking':false for F3 to F6. That MINOR hides the difference between Medium and Note is a grading weakness (X-001), not a change of terms."),
    "CORR-4": (M, "The verdict line ('two acceptance checks cannot pass as written (F1, F2)') and the two 'blocking':true rows of the findings block agree."),
    "CORR-5": (M, "Each finding names its lines: 'test line 944 fails', 'Only installer line 274 reads it (276 reads current.get)', 'installer line 509'."),
    "STR-1": (M, "Verdict line, relation to the first-pass card, what was not checked, then the findings block with the two blocking findings first."),
    "STR-2": (M, "One H2 heading ('Findings block') and six findings of the same shape under it."),
    "STR-3": (M, "The verdict, the comparison with the first-pass card and the 'Not checked' line are kept apart from the findings."),
    "STR-4": (M, "'its F1-F4 hold in the code (my F1, F5, F3, F6)' cross-references the first-pass card by finding id."),
    "STR-5": (N, "No evidence found - the card has no line for lens or grounding root, no list of what was checked and no write-up per finding (searched the lines above 'Findings block'); round1-variant-2 names this as a weakness and round2-variant-1 accepts it."),
    "CLR-1": (M, "Direct wording: 'so the saved search cannot show two.'"),
    "CLR-2": (M, "Concrete references: test line 944, installer lines 274, 276 and 509, plan lines 37, 53, 76, 91-95 and 115, source line 22."),
    "CLR-3": (M, "Each finding states one defect in its first sentence, for example 'Task 1 keeps the both-copies test but needs all tests green.'"),
    "CLR-4": (N, "No evidence found - '_RENAMED_PLUGINS', 'legacy-tool', 'the both-copies test' and 'the keep tests' are used without saying what they are (searched the whole card)."),
    "CLR-5": (M, "'Verdict: FAIL, because two acceptance checks cannot pass as written (F1, F2)' names what must be repaired; F1 ends 'Remove that test in Task 1.'"),
    "RISK-1": (M, "F1: 'test line 944 fails'; F3: 'With only legacy-tool on, the keep tests pass before the edit'; F4: 'Untrue if Ponytail and TypeSafe are both off or claude is absent'."),
    "RISK-2": (N, "No evidence found - F2, F3, F4 and F6 give no repair (searched the four claims); the blind calibration says 'only F1 and F5 name a clear fix'."),
    "RISK-3": (M, "F4 names the failure case and what then happens: 'the catalog is not rewritten'."),
    "RISK-4": (M, "'claude is absent' (F4) and 'the Claude Code documentation claim behind Task 3 is unverified': the outside program the plan depends on."),
    "RISK-5": (M, "F6: 'The new tests check commands only, never the returned message'; F5: 'Its hyphen search misses UNDERSTAND_ANYTHING_SHA and the test names.'"),
    "INV-1": (N, "No evidence found - no empty or odd input of the planned catalog handling is examined (a missing catalog file, an entry without a name; searched all six claims)."),
    "INV-2": (M, "F3: 'The quiet second run needs install records': what the first run must leave behind for the second."),
    "INV-3": (M, "F3: 'Task 3 tests omit that a shipped pinned plugin must be on (installer line 509)'."),
    "INV-4": (M, "F2: 'Only installer line 274 reads it (276 reads current.get), so the saved search cannot show two.'"),
    "INV-5": (M, "F1: the test kept for Task 2 combined with the defaults edit of Task 1: 'With the plugin out of the defaults the advice still prints'."),
}

V2 = {
    "COMP-1": (N, "'Checked all five deliverables, five source acceptance checks, task ordering, catalog handling, and the coverage matrix', yet the wrong read count of plan line 76, the guide sentence of plan line 115, the missing name searches and the unchecked message were not seen; conceded in round1-variant-2 ('it missed a second blocker that variant 1 found')."),
    "COMP-2": (N, "No evidence found - no edge case or failure of the planned behaviour is examined; F2 concerns the starting setup of two tests (searched all four claims)."),
    "COMP-3": (M, "F1: 'Move the dependent test removal into Task 1 or combine the tasks'; F3 names 'the prerequisite that part 10 has merged'."),
    "COMP-4": (M, "'Verdict: FAIL. The first task cannot pass its required test run in the order the plan specifies.'"),
    "COMP-5": (M, "'Nothing was changed or run ... Actual plugin loading was not checked.'"),
    "CORR-1": (N, "F4: 'literal source compliance is impossible' overstates: plan line 140 names the new entry as an allowed hit; its own advocate withdrew F4 as a plan finding (round2-variant-2, C-008).",
               M, "The facts of all four findings were confirmed: the constant is read at test line 956, the writer is skipped at installer line 509, the matrix has no row for source lines 31-33, and source lines 16 and 23 do clash.",
               M, "No stated fact is false. What was withdrawn is the weight of F3 and F4 (they are not defects of the plan), which is counted under COMP-1 and the quantitative coverage."),
    "CORR-2": (M, "F1 'Move the dependent test removal into Task 1' and F2 'Specify a fixture that forces a catalog rewrite' are the repairs both advocates kept."),
    "CORR-3": (N, "F2 says 'Medium' in its claim and carries 'severity':'MAJOR' in the block; the test file and the installer are cited with the role 'spec'."),
    "CORR-4": (M, "'Verdict: FAIL', one claim that starts 'Blocking (Decision)' and one 'blocking':true row agree."),
    "CORR-5": (M, "Each finding carries citations with line ranges: plan 41-45 and 53-54, test file 941-956, installer 509-513, source 16, 23 and 31-33."),
    "STR-1": (M, "Verdict, lens, grounding root, what was checked, what was not, then the findings block with the blocking finding first."),
    "STR-2": (M, "One H2 heading ('Findings block') and four findings of the same shape under it."),
    "STR-3": (M, "'Checked all five deliverables ...' and 'Nothing was changed or run ...' are kept apart from the findings."),
    "STR-4": (M, "Each finding lists the requirement rows it belongs to: 'refs':['INF-005','INF-011']."),
    "STR-5": (M, "Verdict line, lens line, grounding root, a statement of what was checked, fenced findings-v2 block and a self-report line; each claim starts with its grade word."),
    "CLR-1": (M, "Direct wording: 'The required whole-file pass cannot occur before Task 2.'"),
    "CLR-2": (M, "Concrete references: plan lines 41-45, 53-54, 91-100 and 137-140, installer lines 509-513, test file lines 941-956."),
    "CLR-3": (M, "Each claim opens with its grade and one defect, for example 'Medium: Task 3's keep tests do not specify an enabled shipped catalog plugin.'"),
    "CLR-4": (N, "No evidence found - 'the shared SHA constant', 'the coverage matrix', 'the current writer' and the INF ids are used without saying what they are (searched the whole card)."),
    "CLR-5": (M, "Every finding ends with what to do: 'Clarify that the new Unreleased entry is an allowed search result; do not remove the required entry.'"),
    "RISK-1": (N, "No evidence found - two risks to the plan are given with their effect (F1 and F2); F3 concerns the review's own record and F4 the source's wording (searched all four claims)."),
    "RISK-2": (M, "F1: 'Move the dependent test removal into Task 1 or combine the tasks'; F2: 'Specify a fixture that forces a catalog rewrite'; F3 and F4 also end with a repair."),
    "RISK-3": (N, "No evidence found - no failure of the planned installer behaviour and no recovery from one is examined (searched all four claims)."),
    "RISK-4": (N, "No evidence found - Claude Code, the outside program the plan depends on, appears only in 'Actual plugin loading was not checked'."),
    "RISK-5": (M, "F2 is about the check itself: 'so the tests exercise preservation and produce the required failing run'."),
    "INV-1": (N, "No evidence found - no empty or odd input of the planned catalog handling is examined (searched all four claims)."),
    "INV-2": (N, "No evidence found - nothing on what one run leaves behind for the next (the install records a quiet second run needs)."),
    "INV-3": (M, "F2: 'With only the stated legacy key, the current writer is skipped and both keep tests already pass.'"),
    "INV-4": (N, "No evidence found - 'The matrix covers 12 source spans' is a coverage total; the count that is wrong in the plan (two reads against one, plan line 76) was not examined.",
              M, "'The matrix covers 12 source spans but omits the separate ban on parallel execution': a count checked against the source.",
              N, "Twelve spans is a coverage total of the review's own record. No count of the plan that could be off by one is examined, and the one that is off was missed."),
    "INV-5": (M, "F1: the constant removed in Task 1 combined with the test kept for Task 2: 'Task 1 removes the shared SHA constant but explicitly retains a test that reads it.'"),
}

# Quantitative layer. RC: share of the 6 distinct plan defects the two cards raise between them (Task 1 keeps a
# test that must fail; the wrong read count in Task 2's check; the start state of the Task 3 keep tests; the
# guide sentence that is not always true; no saved search for the removed underscore names; no test reads the
# message) that the card raises: 6 and 2. IC: 1 minus contradictions over claims (none found in about ten
# claims of variant 1; variant 2 says Medium in one claim and MAJOR in its block, and calls literal compliance
# impossible while its own fix shows it is not: two conflicts in about nine claims). DC: no unresolved internal
# reference in either card. SC: H2 sections over the larger count. SR is computed from the card text.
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
RC = {"reviewer-1-card": 6 / 6, "reviewer-2-card": 2 / 6}
IC = {"reviewer-1-card": 10 / 10, "reviewer-2-card": 7 / 9}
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
          "sr", round(sr(FILES[v["id"]]), 4), "h2", H2[v["id"]], "rc", round(RC[v["id"]], 4), "ic", IC[v["id"]])
