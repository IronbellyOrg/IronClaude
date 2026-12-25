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
    "COMP-1": (N, "The card raises only source lines 123-124 of the delivery rules (F5); source lines 120, 125 and 129 are not addressed (conceded in round1-variant-1, Concessions item 2)."),
    "COMP-2": (M, "F3 (interrupt while the put-back also fails) and F4 (deleting the temp folder fails after a good swap)."),
    "COMP-3": (M, "Audit: the list function 'does not call the lookup that will now use it, so there is no loop'; 'main.py:217 and :413 already treat a false result as a failure'."),
    "COMP-4": (N, "No evidence found - searched Audit and Findings block; the card has no verdict line or pass rule."),
    "COMP-5": (M, "Audit line 1: 'I checked these by reading the code; nothing was run.'",
               N, "That sentence states the method; the card lists nothing as out of scope.",
               M, "'nothing was run' plus 'I inferred this ... I did not observe it' explicitly exclude runtime checks from the audit; that is a stated scope limit."),
    "CORR-1": (M, "F1's mechanism was confirmed against install_skill.py:40-60 and pytest's 30-character folder name by both advocates (round1-variant-2, steelman bullets).",
               N, "F2 is overstated (round1-variant-1, Concessions item 3) and the audit names two tests although only the dangling-link test passes early.",
               M, "F2's claim is conditional ('with a target outside the home') and true as written; the audit says both names contain 'link', which is true, and the finding line claims early passing only for the dangling-link test. No false statement remains."),
    "CORR-2": (M, "F1's repair, asserting 'is a link or a file, not a folder', uses the refusal text the plan already fixes at plan line 80."),
    "CORR-3": (M, "One findings-v2 vocabulary throughout: CRITICAL, MAJOR, MINOR with unpassable-check, contradiction, missing-requirement."),
    "CORR-4": (M, "No opposing claims between the Audit bullets and findings F1-F6."),
    "CORR-5": (M, "Every finding carries plan or source line citations; the audit cites install_skill.py:59-60 and main.py:217, :413."),
    "STR-1": (M, "Audit facts come before the findings they support."),
    "STR-2": (M, "Two H2 sections (Audit, Findings block), no orphaned subsections."),
    "STR-3": (N, "A status table and a note about a blocked message sit between the audit and the findings block."),
    "STR-4": (N, "No evidence found - the audit text does not point to finding ids and there are no cross-references."),
    "STR-5": (N, "The card carries a DONE/NEXT status table and no verdict, which a review card does not hold (conceded, round1-variant-1 Concessions item 5)."),
    "CLR-1": (M, "Direct wording: 'cannot fail', 'Assert is a link or a file, not a folder', 'Require <home>/.claude/skills and seeded files'."),
    "CLR-2": (M, "Concrete references: 'first 30 characters of the test name', 'File exists: <target path>', install_skill.py:59-60."),
    "CLR-3": (M, "Audit = what holds; 'The main fault' = the blocking defect; Findings block = the defects."),
    "CLR-4": (N, "'INF-030', 'INF-040' and 'tmp_path' are used without definition."),
    "CLR-5": (M, "F1, F2, F3 and F5 each state the change to make."),
    "RISK-1": (N, "No evidence found - severities are given per finding, but no probability for any risk."),
    "RISK-2": (N, "F4 and F6 state no mitigation; searched all findings."),
    "RISK-3": (M, "F3: the failure mode (interrupt, put-back fails) with the recovery rule 'never delete the temp folder while it holds old and the target is missing'."),
    "RISK-4": (M, "Audit: pytest's folder naming and Python's copytree behaviour; F4: 'update calls the skills step with no guard (main.py:413)'."),
    "RISK-5": (M, "F1 and F2 name checks that cannot detect a missing fix (the 'link' assertion; the unseeded home)."),
    "INV-1": (M, "Audit: the planned changes for 'every skill failed' and 'no shipped skills' produce the stated results (the empty-list case)."),
    "INV-2": (M, "F4: an unguarded delete in the single-skill installer surfaces through 'update' (main.py:413)."),
    "INV-3": (M, "F1: the assertion guard cannot fail; F3: the keep rule lacks the 'holds old and target missing' guard."),
    "INV-4": (M, "Audit: 'the first 30 characters of the test name' decides the folder name.",
              N, "A length limit used as a fact, not a count or range comparison.",
              N, "The card compares no two counts or ranges; the 30-character limit is evidence for INV-5, not a count divergence."),
    "INV-5": (M, "F1: the test name, pytest's folder naming and the path in the error text combine to make the assertion pass."),
}

V2 = {
    "COMP-1": (M, "Audit: 'I checked the full source against all 44 coverage rows, not just the unmatched rows.'"),
    "COMP-2": (N, "No evidence found - searched Audit and Findings block; no failure scenario of the replace steps is examined (conceded, round2-variant-2 Response item 2)."),
    "COMP-3": (M, "F3: the pre-start check of issue 1787; F1: merging origin/integration before every commit."),
    "COMP-4": (M, "'**Verdict: FAIL.** Two required delivery steps are missing.'"),
    "COMP-5": (M, "'No commands or tests were run, and nothing was changed. Runtime behavior remains unverified because this is a pre-execution review.'"),
    "CORR-1": (N, "F2 says the plan 'does not deliver ... the three evidence items', but the logs are produced at plan lines 53, 69, 98 and 117 (conceded, round1-variant-2 Concessions item 3)."),
    "CORR-2": (M, "F1's remedy is one constraint line ('add explicit commit constraints')."),
    "CORR-3": (M, "'Blocking (Missing)' and MAJOR are used the same way in F1 and F2."),
    "CORR-4": (M, "The verdict line (two missing delivery steps, one further omission) matches the findings block (two blocking, one not)."),
    "CORR-5": (M, "Each audit bullet ends with 'Evidence:' and file:line ranges; each finding cites source and plan lines."),
    "STR-1": (M, "Verdict, audit bullets, limits, then the findings block."),
    "STR-2": (M, "Two H2 sections, no orphaned subsections."),
    "STR-3": (M, "Audit holds what is delivered; the findings block holds the defects; nothing else is on the card."),
    "STR-4": (N, "No evidence found - the verdict's 'two required delivery steps' is not linked to F1 and F2."),
    "STR-5": (M, "Ends with '## Findings block', a fenced findings-v2 block and a self-report line; no MINOR finding is blocking."),
    "CLR-1": (M, "No hedging words; 'Blocking (Missing)' is explicit."),
    "CLR-2": (M, "Concrete references: source.md:104-115, plan lines 38-49, install_skill.py:26-37."),
    "CLR-3": (M, "Each audit bullet has one subject: the tests, the acceptance checks, the coverage rows."),
    "CLR-4": (N, "'INF-040', 'INF-037' and 'coverage matrix' are used without definition."),
    "CLR-5": (M, "F1: 'add explicit commit constraints'; F3: 'Add the missing coverage row and identify the check's evidence'."),
    "RISK-1": (N, "No evidence found - no probability for any risk."),
    "RISK-2": (N, "F2 states the gap with no mitigation; searched all findings."),
    "RISK-3": (N, "No evidence found - no failure mode with a recovery procedure (searched Audit and Findings block)."),
    "RISK-4": (M, "F3: issue 1787 'changes the same source lookup'; F1: the development branch must be merged before every commit."),
    "RISK-5": (M, "F2: the failing lines in the pull request and the three closing evidence items are the validation record that would be missing.",
               N, "F2 is about publishing evidence, not about detecting a risk.",
               M, "The failing-before and passing-after lines are the mechanism that shows the tests detect the defect; a finding that names their absence from the delivery addresses validation."),
    "INV-1": (N, "No evidence found - no empty or single-element case discussed (searched Audit and Findings block)."),
    "INV-2": (N, "No evidence found - no cross-component state discussed."),
    "INV-3": (M, "F1: 'Task 5 being last does not enforce either required action', a missing guard on commit order."),
    "INV-4": (M, "Audit compares counts between source and plan: 'All twelve required tests', 'The three source acceptance checks', 'all 44 coverage rows'."),
    "INV-5": (N, "No evidence found - no interaction between tasks or components discussed."),
}

# Quantitative layer. RC: share of the 8 distinct real findings of the two cards
# (diff-analysis U-001 to U-007 plus the shared merge-rule finding) the card raises.
# IC: no contradiction inside either card. DC: no unresolved internal reference.
# SC: both cards have two H2 sections. SR is computed from the card text below.
VAGUE = re.compile(r"\b(appropriate|as needed|properly|adequate|should consider|might|various|etc\.?|best practices|industry standard)\b", re.I)
CONCRETE = re.compile(r"\b\d+(?:[-:.]\d+)*\b")


def sr(name):
    text = (HERE / name).read_text(encoding="utf-8")
    concrete, vague = len(CONCRETE.findall(text)), len(VAGUE.findall(text))
    return concrete / (concrete + vague)


def quant(rc, name):
    return 0.30 * rc + 0.25 * 1.0 + 0.15 * sr(name) + 0.15 * 1.0 + 0.15 * 1.0


QUANT = {
    "reviewer-1-card": quant(6 / 8, "variant-1-original.md"),
    "reviewer-2-card": quant(3 / 8, "variant-2-original.md"),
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
    print(v["id"], v["subtotals"], v["total_met"], round(v["quant_score"], 6), round(v["variant_score"], 6))
