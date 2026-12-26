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
    "COMP-1": (N, "'What I checked and found right' lists the gateway step, the command runner, the installed-server checks and the key-handling block, yet the folder-wide acceptance run without an owner (source line 128), the dry-run cases and the unverified stored shape of a gateway entry were not raised; conceded in round2-variant-1 (Response to criticisms, items 4 and 5)."),
    "COMP-2": (M, "F4: 'An old entry may never have held a key, because today a user can decline it (`src/superclaude/cli/install_mcp.py` lines 702-706).'"),
    "COMP-3": (M, "F2: 'This result decides whether Task 5 gets built (lines 46 and 49).'"),
    "COMP-4": (M, "'Reviewer 1 (analyzer) card: FAIL, with 3 blocking and 2 medium findings.'"),
    "COMP-5": (M, "'I ran no tests or commands. I did not check Claude Code's real output or how it stores entries, or `tests/cli/test_install_hooks.py`.'"),
    "CORR-1": (N, "F3: 'Read after the add, it finds the new reference and always suppresses the message' holds only for the default user scope; partly conceded in round2-variant-1 (Response to criticisms, item 2)."),
    "CORR-2": (M, "F1 'Fix: search only `src/`' and F2 'Fix: delete or rename both files before the second run' are the repairs both Round 2 advocates accepted."),
    "CORR-3": (N, "F3 is headed 'Blocking (Missing)' and both advocates settle it as Medium; F4 and F5 are 'Medium' in the text and 'MINOR' in the findings block.",
               M, "'Blocking' in a heading goes with `\"blocking\":true` in the block for F1 to F3, and 'Medium' with `\"blocking\":false` for F4 and F5, without exception.",
               M, "Within the card each word is used one way throughout. The grade of F3 that the debate lowered is a grading error, not a change of terms, and MINOR is the block's own two-step scale for a finding that does not block."),
    "CORR-4": (M, "The header ('FAIL, with 3 blocking and 2 medium findings'), the three 'Blocking' headings and the three `\"blocking\":true` rows of the findings block agree."),
    "CORR-5": (M, "Each finding names its lines: 'Line 166 requires `grep -n \"prompt_for_api_key\" src/ tests/ -r` to print nothing', '`source.md` line 68', '`src/superclaude/cli/install_mcp.py` lines 702-706'."),
    "STR-1": (M, "Verdict line, findings F1 to F5 with the blocking ones first, 'What I checked and found right', limits, findings block."),
    "STR-2": (M, "The five findings are bold paragraphs with one level of bullets; the one H2 heading is 'Findings block'."),
    "STR-3": (M, "Findings, 'What I checked and found right' and the closing limits paragraph are kept apart."),
    "STR-4": (M, "The ids F1 to F5 in the bold headings match the ids of the findings block."),
    "STR-5": (N, "No evidence found - the card has no header lines for mode, tier, verdict and confidence and no 'In plain words' section; it opens with 'I tried to send this card to the team lead, but the launch-level guard hook blocked the message' (searched the whole card)."),
    "CLR-1": (M, "Direct wording: 'In the second run, a leftover file makes the second server look started even if it never started.'"),
    "CLR-2": (M, "Concrete references: lines 166, 137, 42, 46, 49, 135-142 and 152 of the plan, `source.md` line 68, `src/superclaude/cli/recommend/plugin_eval.py` line 49."),
    "CLR-3": (M, "Each finding's heading states the defect in one sentence, for example 'F2, Blocking (Decision): the proof can pass on leftover files.'"),
    "CLR-4": (M, "Terms are explained in place: '`prompt_for_api_key` (the function that asks for a key)'."),
    "CLR-5": (M, "F1 to F3 each end with a line that starts 'Fix:'; the table says 'Fix the three blocking findings in the plan before any code is written.'"),
    "RISK-1": (M, "F2: 'a leftover file makes the second server look started even if it never started'; F4: 'Line 152 would still say a stored key was replaced'; F5: 'the server gets the literal text while the installer reports success'."),
    "RISK-2": (N, "No evidence found - F4 and F5 give no fix (searched both paragraphs); conceded in round2-variant-1 (Response to criticisms, item 3)."),
    "RISK-3": (M, "F5: 'If Claude Code does not fill in the variable there, the server gets the literal text while the installer reports success.'"),
    "RISK-4": (M, "F5 rests on how Claude Code, a program outside the repository, fills in a variable; the limits say 'I did not check Claude Code's real output or how it stores entries'."),
    "RISK-5": (M, "F3: 'Fix: say to read the old entry before removal, and test both success messages.'"),
    "INV-1": (M, "F4: 'An old entry may never have held a key' (an entry with no value)."),
    "INV-2": (M, "F2: files written in the first run are read as the result of the second run: 'nothing clears the files between runs'."),
    "INV-3": (M, "F3: 'Line 152 puts the lookup under \"After a successful add\" and never says to read the old entry before removing it.'"),
    "INV-4": (M, "'its first item (the fresh-install dry-run case already passes today) only breaks line 164 if that test is split into two cases. As one test, it fails today on the older-entry case.'",
              N, "'The seven gateway test cases fail on today's code, as the plan says' checks one count; the dry-run cases of the key-leak test, which pass today, were missed (round2-variant-1, item 5).",
              M, "The card does work through a count that can diverge (one test or two cases against plan line 164), and its reading is the one the debate kept in the repair of that line. That it missed a second such case is counted under COMP-1."),
    "INV-5": (M, "F5: 'The proof uses the user's own settings (lines 43-49), but Task 5 writes the reference for every `--scope`, including `local`.'"),
}

V2 = {
    "COMP-1": (N, "'All 18 source-listed tests have corresponding task instructions', yet the proof that can pass on leftover files and both defects of the replaced-key message (source line 68) were not seen; conceded in round2-variant-2 (Response to criticisms, items 1 and 2)."),
    "COMP-2": (N, "No evidence found - no edge case or failure of the planned code or of the proof is examined (searched 'Evidence and consequences' and 'Checks completed and limits')."),
    "COMP-3": (M, "F2: 'The plan sends that command to the coordinator, but no task requires examining its returned result or saving its passing evidence.'"),
    "COMP-4": (M, "'verdict: FAIL'."),
    "COMP-5": (M, "'No commands or tests were run, and no files were changed ... Runtime behaviour remains unverified.'"),
    "CORR-1": (M, "No statement of the card was shown false in the debate: F1 and F2 were kept, and for F3 the card itself says 'The plan does deliver both obligations. This is a coverage-record defect, not missing implementation work'. What its advocate conceded are omissions and one loose fix."),
    "CORR-2": (N, "F1: 'Narrow the search to function definitions and calls in product code' was conceded as too loose in round2-variant-2 (Response to criticisms, item 4).",
               M, "The same sentence is workable: the command both advocates agreed searches the product code only.",
               M, "The fix can be carried out as written and the agreed command is one form of it; 'too loose' concerns how exact it is, not whether it works."),
    "CORR-3": (N, "F2 and F3 are headed 'Medium' and carry `\"severity\":\"MAJOR\"` in the findings block; F3 cites the review's own `inferred-requirements.md` with the role `plan`."),
    "CORR-4": (M, "'verdict: FAIL', one heading that says 'Blocking (Decision)' and one `\"blocking\":true` row agree."),
    "CORR-5": (M, "Each finding ends with an 'Evidence:' line with full paths and line numbers, for example plan ':137 and :166'."),
    "STR-1": (M, "Header lines, 'In plain words', 'Evidence and consequences', 'Checks completed and limits', 'Findings block'."),
    "STR-2": (M, "Four H2 sections; the three H3 write-ups all sit under 'Evidence and consequences'."),
    "STR-3": (M, "The findings sit in 'Evidence and consequences'; what was checked and what was not sits in 'Checks completed and limits'."),
    "STR-4": (M, "The ids F1 to F3 in the H3 headings match the ids of the findings block."),
    "STR-5": (M, "Header lines (mode, tier, reviewer, persona, verdict, confidence), 'In plain words' with its three labelled lines, fenced findings-v2 block and a self-report line."),
    "CLR-1": (M, "Direct wording: 'A direct absence assertion necessarily contains the searched name.'"),
    "CLR-2": (M, "Full paths with line numbers for the plan (':137', ':166', ':28', ':182') and the source (':128', ':38', ':137')."),
    "CLR-3": (M, "One subject per H3 heading, for example 'The broader acceptance run has no task-owned result check (F2)'."),
    "CLR-4": (M, "'the attribute named `prompt_for_api_key`, the old key-prompting function'."),
    "CLR-5": (M, "Each finding ends with what to do: 'Give an existing task responsibility for checking and recording it.'"),
    "RISK-1": (N, "No evidence found - two risks to the plan are given with their effect (F1 and F2); F3 concerns the review's own record (searched 'In plain words' and 'Evidence and consequences')."),
    "RISK-2": (M, "F1: 'Narrow the search ...'; F2: 'Give an existing task responsibility ...'; F3: 'Add the omitted obligations and map them to the existing tasks.'"),
    "RISK-3": (N, "No evidence found - no failure of the planned code or of the proof and no recovery from one is examined (searched 'Evidence and consequences')."),
    "RISK-4": (N, "No evidence found - Claude Code, the outside program the plan depends on, appears only in 'Runtime behaviour remains unverified'."),
    "RISK-5": (M, "F2 is about the check itself: 'no task requires examining its returned result or saving its passing evidence'."),
    "INV-1": (N, "No evidence found - no boundary input of the planned code is examined (searched 'Evidence and consequences')."),
    "INV-2": (N, "No evidence found - nothing on what one step leaves behind for the next (the proof files, the old entry before its removal)."),
    "INV-3": (M, "F1: 'The search therefore rejects a correct regression test, even after the implementation and its old callers have been removed': a check that is wider than what it guards."),
    "INV-4": (M, "'All 18 source-listed tests have corresponding task instructions'; 'The final task-owned passing record instead covers six named files.'",
              N, "No evidence found - the plan's count of failing and passing tests before the fix (plan line 164) is not examined.",
              N, "The 18 and the six are coverage totals. No count that could be off by one or differ by how cases are split is examined."),
    "INV-5": (M, "F1: the test required at plan ':137' combined with the search of ':166': 'A direct absence assertion necessarily contains the searched name.'"),
}

# Quantitative layer. RC: share of the 6 distinct plan defects the two cards raise between them (the search
# check that cannot pass, the proof that can pass on leftover files, the replaced-key message without a test
# or read order, the message that can be false, the proof that covers one location, the folder-wide run
# without an owner) that the card raises: 5 and 2. IC: 1 minus contradictions over claims (none found in
# about twelve claims of variant 1; variant 2 says Medium in two headings and MAJOR in the block: two label
# conflicts in about nine claims). DC: no unresolved internal reference in either card. SC: H2 sections over
# the larger count. SR is computed from the card text.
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
RC = {"reviewer-1-card": 5 / 6, "reviewer-2-card": 2 / 6}
IC = {"reviewer-1-card": 12 / 12, "reviewer-2-card": 7 / 9}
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
