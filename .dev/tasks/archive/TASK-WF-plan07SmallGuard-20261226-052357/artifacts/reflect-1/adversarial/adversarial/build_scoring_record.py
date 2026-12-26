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
    "COMP-1": (N, "'Spec units audited: 29 (3 rules, 2 acceptance checks, 4 planned tests, 9 safety rules, 11 repairs from the first review)' with 'Fully adherent: 26', and for the dependents run only 'the dependent test files passing are unverified': the no-network rule of source line 62 against the run of plan line 149 was missed; conceded in round1-variant-1 (Concessions, first item)."),
    "COMP-2": (M, "Row 1: '`.claude` links to folder D, `project-guidance/refs` links straight to `D/skills/x`, and `D/skills/x/README.md` is a link to somewhere outside'; gap 1: 'the pinned version is rolled back after an upgrade, before the next cleanup'."),
    "COMP-3": (M, "Row 2: 'The command prefix is `uv run env ... HOME=<seeded home>` with the cache-folder variable `XDG_CACHE_HOME` unset, and Task 2 then runs `uv run superclaude ...` under it.'"),
    "COMP-4": (M, "'Verdict: FAIL (3 blocking).'"),
    "COMP-5": (M, "'Not checked: nothing was run (no test, linter, installer or `uv`). The lint results and the dependent test files passing are unverified. Case-insensitive file systems ... were not analysed.'"),
    "CORR-1": (N, "Row 1: 'That case also covers a second hole: all four planned cases pass a build that drops the old check altogether': once the helper is repaired it refuses the linked-`.claude` case alone, so that case does not pin the old check; conceded in round1-variant-1 (Concessions) and round2-variant-1 (Response to criticisms)."),
    "CORR-2": (N, "Gap 1: 'Setting `fresh` true whenever a link actually moves would close it' breaks the fourth call of plan line 54, which re-creates a link and expects `fresh` to stay false; conceded in round1-variant-1 and round2-variant-1.",
               M, "The fixes of rows 1, 2 and 3 (refuse a step under `claude.resolve()`, call `superclaude` directly, assert the advice words) are the repairs both Round 2 advocates agreed; the `fresh` remark sits in a table headed 'advisory, non-gating'.",
               N, "An offered fix that breaks the plan's own test is unworkable whether or not its table is advisory, and the card does not state that limit."),
    "CORR-3": (N, "Row 3 says 'Blocking (Missing)' and both Round 1 advocates and the blind calibrator settle it as Medium; rows 2 and 3 say Blocking in the text and MEDIUM in the Severity column."),
    "CORR-4": (M, "The header ('Verdict: FAIL (3 blocking)'), the three 'Blocking' rows of the table and the three blocking flags of the findings block agree."),
    "CORR-5": (M, "Every row has an Evidence cell, for example 'src/superclaude/cli/init_lite.py:206-216, 233; source.md:25, 111-128, 138'."),
    "STR-1": (M, "Header, Deviations, Correctness gaps, Adherence summary, Notes, Findings block."),
    "STR-2": (M, "Five H2 sections, no orphaned subsection."),
    "STR-3": (M, "Deviations hold the gating defects, 'Correctness gaps (advisory, non-gating)' the one non-gating gap, Notes what was checked and what was not."),
    "STR-4": (M, "Rows 1 to 4 and gap 1 map in order to the block ids F1 to F5."),
    "STR-5": (M, "Header block, deviation table, adherence summary, fenced findings-v2 block and a self-report line."),
    "CLR-1": (M, "Direct wording: 'The new helper compares each step only with the spelled path `<root>/.claude`, never with D, so it passes too. The write then replaces the link inside `.claude/skills/x/`.'"),
    "CLR-2": (M, "Concrete references: plan:80-100, plan:26, 106, 111, plan:61, 139, 146-147, plan:123; `src/superclaude/cli/install_codegraph.py:352, 368-404`."),
    "CLR-3": (M, "Each row has one defect, its consequence and one fix."),
    "CLR-4": (M, "Terms are explained in place: '`fresh`, the mark that keeps the previous version one more run'."),
    "CLR-5": (M, "Rows 1 to 3 each hold a sentence that starts 'Fix:'; row 4 ends 'narrow the sentence, or pass `target`'."),
    "RISK-1": (M, "Gap 1: 'The window is narrow'; row 2: 'The check passes only if the shell already sets `UV_CACHE_DIR`'."),
    "RISK-2": (M, "A fix for each of rows 1 to 4 and for gap 1."),
    "RISK-3": (M, "Row 3: 'A build that prints only \"2 kept agent(s) differ from this version:\" and the names passes every test and criterion'."),
    "RISK-4": (M, "Row 2: the second `uv` 'creates its cache at `<seeded home>/.cache/uv`' and the role of `UV_CACHE_DIR`."),
    "RISK-5": (M, "Row 1: 'a test case uses a linked `.claude`'; row 3: 'also assert `\"superclaude update\" in message`'."),
    "INV-1": (M, "Row 1: `.claude` itself a link, with an outward `README.md` link inside its real folder."),
    "INV-2": (M, "Gap 1: '`fresh` ... stays false, so cleanup removes the newer folder at once' across two runs."),
    "INV-3": (M, "Row 1: the old check follows `README.md` out of D while the helper compares only with the spelled path."),
    "INV-4": (M, "Notes: 'The count of 7 failing and 5 passing cases is right.'"),
    "INV-5": (M, "Row 2: the command prefix combined with the nested `uv run` and the 'same listings before and after' criterion."),
}

V2 = {
    "COMP-1": (N, "'Supplied inferred requirement rows audited: **48**' with 'Plan-level coverage satisfied: **47**', yet the linked-`.claude` hole, the by-hand criterion that cannot pass and the untested advice words were not seen; conceded in round1-variant-2 (Position summary and Concessions)."),
    "COMP-2": (M, "F1 write-up: 'On Linux, without an existing browser and with `npx` available on the executable search path, that step launches a real browser download.'"),
    "COMP-3": (M, "F1 write-up: 'The plan's environment prefix removes browser-cache overrides and supplies a fresh home, but leaves program discovery unchanged.'"),
    "COMP-4": (M, "'**Verdict: FAIL**'."),
    "COMP-5": (M, "'Verification limits: No command or test was run ... Runtime availability of `npx` was not established ... F1 identifies a reachable, unguarded download path, not an observed download.'"),
    "CORR-1": (N, "'Static inspection found no additional defect in the proposed scaffold guard, four-call reuse test, freshness handling or exact warning-name assertions' does not hold for the guard (C-001) or the freshness rule (C-005); conceded in round1-variant-2 (Position summary)."),
    "CORR-2": (M, "'The plan must explicitly prevent external user-setup actions during this regression run' is workable; the debate carried it out with `--deselect`."),
    "CORR-3": (M, "F1 is 'Blocking (Safety)' with HIGH in the Severity column and stays Blocking (Safety) after the debate; F2 is a Note and stays without a finding on the plan."),
    "CORR-4": (M, "'Total deviations: 1 blocking deviation, plus 1 non-blocking coverage note' matches the table and the two entries of the findings block."),
    "CORR-5": (M, "The F1 row cites `tests/cli/test_install_failures.py:130-139` and `src/superclaude/cli/install_user_setup.py:618-643`, `:669-685`, `:706-715`."),
    "STR-1": (M, "Header, In plain words, Deviations, Adherence summary, Notes, Findings block."),
    "STR-2": (M, "Five H2 sections; the two H3 write-ups sit under Deviations and Notes."),
    "STR-3": (M, "Deviations hold the defect, Notes the coverage note and the verification limits."),
    "STR-4": (M, "The ids F1 and F2 link the table row and the note to the findings block."),
    "STR-5": (M, "Header block, deviation table, adherence summary, fenced findings-v2 block and a self-report line."),
    "CLR-1": (M, "Direct wording: 'A temporary home folder does not make a test offline.'"),
    "CLR-2": (M, "Full paths with line numbers for the plan (line 149), the source (line 62), the test and the installer."),
    "CLR-3": (M, "One subject per finding, with its consequence."),
    "CLR-4": (M, "The 'In plain words' section states the result without special terms."),
    "CLR-5": (M, "F1 ends with what the plan must do; F2 states that it 'does not block execution'."),
    "RISK-1": (M, "'F1 identifies a reachable, unguarded download path, not an observed download', with the conditions under which it happens."),
    "RISK-2": (M, "'The regression run needs an explicit guard against external downloads before execution.'"),
    "RISK-3": (M, "'The test's own assertions can still pass because they inspect the read-only configuration folder, not network activity or the writable browser cache.'"),
    "RISK-4": (M, "The network and `npx`, a program outside the repository, are the subject of F1."),
    "RISK-5": (N, "No evidence found - no check is proposed that would show the run stayed offline (searched Deviations and Notes).",
               M, "'The regression run needs an explicit guard against external downloads before execution.'",
               N, "That sentence asks for a guard; it names no check that could fail when the guard is missing."),
    "INV-1": (N, "No evidence found - no boundary input of the planned code is examined (searched Deviations and Notes)."),
    "INV-2": (N, "No evidence found - nothing on the receipt, the links or any other state between runs."),
    "INV-3": (M, "F1 write-up: the prefix isolates the home but 'leaves program discovery unchanged'."),
    "INV-4": (N, "No evidence found - the counts it gives (48 rows, 47 satisfied) are not checked against anything, and the plan's seven failing and five passing are not examined."),
    "INV-5": (M, "F1 write-up: the test 'replaces only the codegraph installation phase' combined with 'User setup continues through its browser step even when earlier steps return failure.'"),
}

# Quantitative layer. RC: share of the 6 distinct plan defects the two cards raise between them (linked
# `.claude` hole, by-hand run, advice words, claim wider than the check, `fresh` after a rollback, the
# regression run that reaches the network) that the card raises: 5 and 1. IC: 1 minus contradictions over
# claims (variant 1 says Blocking in the text and MEDIUM in the column: one label conflict in about twelve
# claims; none found in about eight claims of variant 2). DC: no unresolved internal reference in either
# card. SC: H2 sections over the larger count. SR is computed from the card text.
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
RC = {"reviewer-1-card": 5 / 6, "reviewer-2-card": 1 / 6}
IC = {"reviewer-1-card": 11 / 12, "reviewer-2-card": 8 / 8}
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
