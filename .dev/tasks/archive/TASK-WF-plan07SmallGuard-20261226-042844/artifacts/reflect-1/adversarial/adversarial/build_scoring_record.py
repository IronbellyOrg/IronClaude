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
    "COMP-1": (N, "'Spec units audited: 18 (3 rules, 2 acceptance checks, 4 tests, 9 safety rules)' with 'Fully adherent: 14' and no finding on test homes: the per-test home rule of source line 61 and the criterion of plan line 52 were missed; conceded in round1-variant-1 (Concessions, items 1 and 3)."),
    "COMP-2": (M, "Finding 1: 'Link inside `.claude/`' and 'Linked skills folder'; finding 5: an upgrade that stops 'between renaming the new folder into place and the final receipt write'."),
    "COMP-3": (M, "Finding 2: 'no other listed test reaches this path'; finding 3: 'plan:49 (\"Nothing else in the file changes\") must allow this'."),
    "COMP-4": (M, "'Verdict: FAIL (4 blocking, 1 medium, 2 notes)'."),
    "COMP-5": (M, "'Not checked: nothing was run, so the pass and fail predictions come from reading the code. I did not look up open pull requests (plan:24).'"),
    "CORR-1": (N, "Finding 4: 'the review rule names a missing \"no output written\" check as blocking': no such wording exists; finding 5's scenario is wider than the code allows (install_codegraph.py:273-278 returns early). Both conceded in round1-variant-1 (Concessions, items 4 and 6)."),
    "CORR-2": (M, "The fixes of findings 2, 3, 4 and 5 are the repairs both Round 2 advocates agreed.",
               N, "Finding 1's fix ('also run the same unchanged check on `path.parent`') closes only the first layout; the debate replaced it.",
               M, "The card states that limit itself ('The parent check does not catch this. Either handle it, or say in the plan and changelog that it is not covered'), so no fix it offers is unworkable or presented as more than it is."),
    "CORR-3": (N, "Rows 2, 3 and 4 say 'Blocking (Decision)' in the text and MEDIUM in the Severity column; finding 5 is graded Medium although plan line 86 states the behaviour (raised to blocking by both Round 2 advocates)."),
    "CORR-4": (M, "The header ('4 blocking, 1 medium, 2 notes'), the table text and the blocking flags of the findings block name the same four blocking findings."),
    "CORR-5": (M, "Every row has an Evidence cell, for example '`init_lite.py:206` follows the whole path; `init_lite.py:233` replaces the last entry itself'."),
    "STR-1": (M, "Header, Deviations with one numbered write-up per finding, Adherence summary, Notes, Findings block."),
    "STR-2": (M, "Four H2 sections, no orphaned subsection."),
    "STR-3": (M, "Deviations hold the defects and their fixes; Notes hold what was checked and what was not."),
    "STR-4": (M, "The write-ups are numbered like the table rows (1 to 5) and the block ids F1 to F7 follow the same order."),
    "STR-5": (M, "Header block, deviation table, adherence summary, fenced findings-v2 block and a self-report line."),
    "CLR-1": (M, "Direct wording: 'The check asks where the full target path ends up after following every link. The write does not follow the last link; it replaces that directory entry.'"),
    "CLR-2": (M, "Concrete references: plan:64, plan:42, plan:110, plan:86; `install_codegraph.py:343, 375-380`; `tests/cli/test_install_keep.py:432-434`."),
    "CLR-3": (M, "Each numbered write-up has one defect, its consequence and one fix."),
    "CLR-4": (M, "Terms are explained in place: 'the receipt, the installer's record'; '`fresh` is the flag that keeps the previous version for one more run'."),
    "CLR-5": (M, "Each of the five write-ups ends with a line that starts 'Fix:'."),
    "RISK-1": (N, "No evidence found - a severity per row, no likelihood for any risk (finding 5 says only 'possibly while a session still uses it')."),
    "RISK-2": (M, "A 'Fix:' line for each of findings 1 to 5."),
    "RISK-3": (M, "Finding 4: 'A build can keep today's order (report first) and refuse only inside the scaffold step. It passes every check while writing the report'."),
    "RISK-4": (N, "No evidence found - nothing on the download or the network the codegraph installer depends on (searched Deviations and Notes)."),
    "RISK-5": (M, "Finding 2: 'delete `current` and set `complete` to false, then assert both are restored'; finding 4: 'assert that `.dev/superclaude/context-audit.md` does not exist'."),
    "INV-1": (M, "Finding 1: 'With `--force`, or without it if that link is broken, scaffold text replaces the entry inside `.claude/`'."),
    "INV-2": (M, "Finding 5: 'The receipt then holds `complete=false, fresh=false`' and what the next run does with it."),
    "INV-3": (M, "Finding 1: the check follows the last link while the write replaces it; finding 4: the refusal placed after the report write."),
    "INV-4": (M, "Finding 3: a build that 'lists every skipped file once one differs' against a list that must hold 'exactly the edited file'."),
    "INV-5": (M, "Finding 2: the first install combined with the reuse test ('the `~/.codegraph/current` link already points at the version folder, and the receipt already says complete')."),
}

V2 = {
    "COMP-1": (M, "'Source requirement rows audited: **30**, including the complete source body behind those rows.'",
               N, "It did not see that 'before writing anything' (source line 25) and the link and receipt steps of source line 26 have no check that can fail.",
               N, "A pass over the rows that counts 28 as 'Fully covered in substance' while four required behaviours have no working check does not cover the source; conceded in round1-variant-2 (Concessions, items 1 and 2)."),
    "COMP-2": (N, "No evidence found - no link layout, interrupted run or other edge case is examined (searched Deviations and Notes)."),
    "COMP-3": (M, "F3: 'The plan also forbids other test changes'; F1: 'satisfies both the before-import requirement and the required folder location'."),
    "COMP-4": (M, "'Verdict: **FAIL**, with three blocking findings.'"),
    "COMP-5": (M, "'Nothing was edited or executed. Runtime results and external issue or pull-request status were not independently checked.'"),
    "CORR-1": (N, "'The scaffold checks, verified-copy reuse, broken-copy download guard, missing notes, and changelog work otherwise have explicit delivery instructions' does not hold for findings C-001 to C-005; conceded in round1-variant-2 (Concessions, item 2)."),
    "CORR-2": (M, "Each correction is workable: 'Use the seeded home specified by the source'; 'distinguish permitted reads of shipped resources from prohibited access to real user data' is the reworded plan line 52 both sides agreed."),
    "CORR-3": (N, "Rows F1 to F3 say 'Blocking' in the text and MEDIUM in the Severity column; F1 and F2 are filed 'Blocking (Missing)' and both were settled as Medium (conceded, round1-variant-2 Concessions, items 3 to 5)."),
    "CORR-4": (M, "The opening table ('three blocking findings'), 'Total deviations: 3' and the three blocking flags of the findings block agree."),
    "CORR-5": (M, "Every row cites full paths with line numbers, for example `tests/cli/test_install_keep.py:309-311` and `src/superclaude/cli/install_agents.py:31-39`."),
    "STR-1": (M, "Opening table, header, In plain words, Deviations, Adherence summary, Notes, Findings block."),
    "STR-2": (M, "Five H2 sections, no orphaned subsection."),
    "STR-3": (M, "Deviations hold the defects with their corrections; Notes hold the method and the recommendation."),
    "STR-4": (M, "The ids F1 to F3 link the table rows to the findings block."),
    "STR-5": (M, "Header block, deviation table, adherence summary, fenced findings-v2 block and a self-report line."),
    "CLR-1": (M, "Direct wording: 'The first task cannot meet its acceptance criterion that no test reads outside its temporary folder.'"),
    "CLR-2": (M, "Concrete references: plan lines 22, 34-49, 52 and 69; `source.md:61`, `source.md:69-74`."),
    "CLR-3": (M, "Each row has one subject, one consequence and one correction."),
    "CLR-4": (M, "The 'In plain words' section states the result without special terms."),
    "CLR-5": (M, "Every row ends with a correction, for example 'Use the seeded home specified by the source.'"),
    "RISK-1": (N, "No evidence found - no likelihood for any risk."),
    "RISK-2": (M, "A correction for each of the three findings."),
    "RISK-3": (M, "'Risks: Following the plan would omit two required setup steps and leave one acceptance criterion impossible to satisfy.'"),
    "RISK-4": (N, "No evidence found - nothing on a program or service outside the repository (searched Deviations and Notes)."),
    "RISK-5": (M, "F3: 'Correct this acceptance criterion to distinguish permitted reads of shipped resources from prohibited access to real user data.'"),
    "INV-1": (N, "No evidence found - no boundary input is examined (searched Deviations)."),
    "INV-2": (N, "No evidence found - nothing on the receipt, the links or any other state between runs."),
    "INV-3": (M, "F3: the line between 'permitted reads of shipped resources' and 'prohibited access to real user data'."),
    "INV-4": (N, "No evidence found - the counts it gives (30 rows, 28 covered) are not checked against anything."),
    "INV-5": (M, "F3: the criterion of plan line 52 combined with the required kept-file tests and 'The plan also forbids other test changes'."),
}

# Quantitative layer. RC: share of the 9 distinct plan defects the two cards raise between them (scaffold
# check hole, reuse test, note names, report file, fresh flag, by-hand home, line numbers, per-test home,
# criterion of plan line 52) that the card raises: 7 and 3. IC: 1 minus contradictions over claims (each card
# says Blocking in the text and MEDIUM in the column: one label conflict in about sixteen claims in variant 1,
# one in about ten in variant 2). DC: no unresolved internal reference in either card. SC: H2 sections over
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
RC = {"reviewer-1-card": 7 / 9, "reviewer-2-card": 3 / 9}
IC = {"reviewer-1-card": 15 / 16, "reviewer-2-card": 9 / 10}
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
