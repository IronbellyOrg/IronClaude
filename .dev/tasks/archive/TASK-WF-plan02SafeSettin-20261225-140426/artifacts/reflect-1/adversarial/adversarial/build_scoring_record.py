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
    "COMP-1": (N, "The card made no pass from the source to the plan: it misses the ordering rule (source lines 198-202) and the ban of source line 175 (conceded in round1-variant-1, Concessions, and round2-variant-1, Response to criticisms)."),
    "COMP-2": (M, "F4 (a linked hook script whose file cannot be saved first) and F2 (the read-only folder path of test_case_6_permission_denied)."),
    "COMP-3": (M, "Checked list: 'The callers of the changed functions' and 'Other tests that replace the file copy or the atomic write'."),
    "COMP-4": (N, "No evidence found - searched the whole card; it has no verdict line or pass rule."),
    "COMP-5": (M, "'Not checked: I ran nothing. I only lightly checked the changelog style and the retention test line range.'"),
    "CORR-1": (M, "F1 was confirmed by run output (the shell's grep is /usr/bin/grep and reports the stale compiled files); F2 and F3 were confirmed against install_hooks.py:195-198 and the two documentation lines by both advocates."),
    "CORR-2": (M, "F1's repair ('add -I or --exclude-dir=__pycache__') was run by the judge with -I: no line for a compiled file is printed."),
    "CORR-3": (M, "One vocabulary throughout: 'Blocking' and 'Minor' in the text, MAJOR and MINOR with blocking flags in the findings block.",
               N, "F3 (an incomplete list) carries the category 'contradiction', which is not what it is.",
               M, "The category of one non-blocking finding is loose, but severity and blocking terms are used the same way in the text and in the block; no term changes meaning inside the card."),
    "CORR-4": (M, "No opposing claims between the Checked list and findings 1 to 4."),
    "CORR-5": (M, "Every finding has an 'Evidence' line with file paths and line numbers (for example tests/cli/test_install_hooks.py:144-148, src/superclaude/cli/install_hooks.py:195-198)."),
    "STR-1": (M, "Checked, Findings, On the earlier card, Not checked, then the findings block."),
    "STR-2": (M, "Two H2 sections (Reviewer 1 card, Findings block), no orphaned subsections."),
    "STR-3": (N, "A note about a blocked message and a status table stand before the card."),
    "STR-4": (N, "No evidence found - the numbered findings in the text are not linked to the ids F1 to F4 of the block, and there are no cross-references."),
    "STR-5": (N, "The card opens with a status table and has no verdict, which a review card does not hold (conceded, round1-variant-1 Concessions, last item)."),
    "CLR-1": (M, "Direct wording: 'It does not.', 'the check can fail on a correct change', 'never reaches the changed code'."),
    "CLR-2": (M, "Concrete references: install_hooks.cpython-311.pyc, plan lines 88 and 169, source.md:148."),
    "CLR-3": (M, "Checked = what holds; Findings = the defects; Not checked = the limits."),
    "CLR-4": (M, "Plain words throughout; no undefined code or shorthand in the text."),
    "CLR-5": (M, "F1 states the change: 'add -I or --exclude-dir=__pycache__'.",
              N, "Findings 2, 3 and 4 give a consequence and no change to make.",
              N, "Three of the four findings state no fix; the debate had to write them (round2-variant-1, Agreed fixes 2, 5 and 6)."),
    "RISK-1": (N, "No evidence found - a severity is given per finding, but no likelihood for any risk."),
    "RISK-2": (N, "Findings 2, 3 and 4 state no mitigation; searched all findings."),
    "RISK-3": (M, "F1: the failure mode (the check reports stale compiled files after a correct change) with its repair (-I)."),
    "RISK-4": (M, "F1: pytest's own compiled-file naming ('*-pytest-9.2.0.pyc') and what 'grep -r' does with binary files."),
    "RISK-5": (M, "F1 names a check that gives a wrong answer and F4 a required behaviour with no check."),
    "INV-1": (N, "No evidence found - no empty or single-element case is discussed (searched the Checked list and the findings)."),
    "INV-2": (M, "F1: compiled files left by earlier runs decide the result of a later check."),
    "INV-3": (M, "F2: creating the hooks folder (install_hooks.py:195-198) fails before the changed code is reached."),
    "INV-4": (M, "F3: the plan names two unedited places; the card finds two more."),
    "INV-5": (M, "F1: pytest's compiled-file naming and the recursive search combine to make the check fail."),
}

V2 = {
    "COMP-1": (M, "'Read the complete brief, the eight-task plan, its source specification and all 66 inferred coverage rows' and 'Checked requirements omitted from the coverage table'."),
    "COMP-2": (M, "F2: a failed backup of a live linked hook must prevent both the replacement and the permission change."),
    "COMP-3": (M, "F1: the order against the three deliverables that share files (source.md:198-204)."),
    "COMP-4": (M, "'**Verdict: FAIL.** Two blocking findings and one non-blocking finding.'"),
    "COMP-5": (M, "'No files were changed and no tests or installer commands were run. Runtime behavior remains unverified.'"),
    "CORR-1": (N, "'Deviation class: Drift' is wrong on all three findings, and the card says it 'Matched ... all three acceptance checks to plan tasks' although check 3 fails on a correct change (both conceded in round1-variant-2, Concessions)."),
    "CORR-2": (M, "F2's proposed test (make the backup raise an operating-system error, then check bytes, permissions, link, failure and another script) was made exact in round2-variant-2, F-B, and probed in INV-006 and INV-007."),
    "CORR-3": (N, "F3 is headed 'Medium' and carries severity MAJOR in the block; 'Drift' is used for a gap in a plan that has not been built."),
    "CORR-4": (M, "The verdict line (two blocking, one non-blocking) matches the blocking flags of the block.",
               N, "The heading 'Medium' of F3 against MAJOR in the block.",
               M, "That is a label mismatch already counted under CORR-3; no two claims of the card oppose each other."),
    "CORR-5": (M, "Each finding has an 'Evidence' list of file paths with line ranges."),
    "STR-1": (M, "Verdict, What I checked, Findings, limits, then the findings block."),
    "STR-2": (M, "Three H2 sections with H3 findings under one of them, no orphaned subsections."),
    "STR-3": (M, "What I checked holds the method, Findings the defects.",
              N, "F3 mixes gaps of the review's own table with one real gap of the plan (source line 175), and a status table follows the findings.",
              N, "The one plan point of F3 is hidden inside a finding about a review input, so the debate had to pull it out (round1-variant-1 and round1-variant-2, Concessions)."),
    "STR-4": (M, "The finding headings F1, F2 and F3 carry the ids of the findings block."),
    "STR-5": (M, "Verdict line, findings, a fenced findings-v2 block and a self-report line."),
    "CLR-1": (M, "Direct wording: 'acceptance can pass an implementation that catches a backup error and then overwrites the linked file anyway'."),
    "CLR-2": (M, "Concrete references: source.md:198-204, plan lines 62-63 and 158-170."),
    "CLR-3": (M, "Each finding has one subject, a consequence and a change."),
    "CLR-4": (N, "'Deviation class: Drift' and 'INF-027' are used without definition."),
    "CLR-5": (M, "Each finding ends with the change: 'Add the required ordering', 'Add a test that makes the linked-hook backup raise', 'Add explicit rows and mappings'."),
    "RISK-1": (N, "No evidence found - no likelihood for any risk."),
    "RISK-2": (M, "Every finding states a mitigation (see CLR-5)."),
    "RISK-3": (M, "F2: the failure mode (the backup fails, the linked file is overwritten anyway) and the behaviour that must hold."),
    "RISK-4": (M, "F1: three other deliverables touch the same writers and tests."),
    "RISK-5": (M, "F2: acceptance 'can pass' wrong code, so a check is missing."),
    "INV-1": (N, "No evidence found - no empty or single-element case is discussed."),
    "INV-2": (N, "No evidence found - no state shared between components is discussed; F1 is about scheduling."),
    "INV-3": (M, "F2: a failed backup must prevent the replacement and the permission change."),
    "INV-4": (M, "'Matched all sixteen named tests and all three acceptance checks' and 'all 66 inferred coverage rows'."),
    "INV-5": (M, "F1: work on the same writers by three other deliverables.",
              N, "That is an order between pieces of work, not an interaction between components or changes.",
              N, "The card names no two changes or components whose combination misbehaves."),
}

# Quantitative layer. RC: share of the 6 distinct real findings of the two cards the card raises
# (search check, permission-test claim, list of unedited places, failed-save test, ordering rule,
# ban of source line 175). IC: 1 minus contradictions over claims. DC: no unresolved internal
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
RC = {"reviewer-1-card": 4 / 6, "reviewer-2-card": 3 / 6}
IC = {"reviewer-1-card": 1.0, "reviewer-2-card": 1.0}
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
