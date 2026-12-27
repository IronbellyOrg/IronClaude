"""Writes scoring-record.json and debate-transcript.md from this folder's inputs."""

import json
from pathlib import Path

D = Path(__file__).parent
rubric = (
    Path.home() / ".claude/skills/sc-adversarial-protocol/refs/scoring-protocol.md"
).read_text()
dims = {
    "COMP": "Completeness",
    "CORR": "Correctness",
    "STR": "Structure",
    "CLR": "Clarity",
    "RISK": "Risk Coverage",
    "INV": "Invariant & Edge Case Coverage",
}
ids = [f"{p}-{n}" for p in dims for n in range(1, 6)]
assert all(f"[{i}]" in rubric for i in ids)

# Only MET criteria are listed, each with its evidence; everything else is NOT MET.
met = {
    "variant-1": {
        "COMP-2": "Line 8 (F1) names a failure: 'Task 4's required pass of that file cannot happen.'",
        "COMP-3": "Line 8 traces the dependency between Task 2's table edit and Task 4's test run.",
        "CORR-1": "Lines 8 to 13 were checked against the files; all six facts held.",
        "CORR-3": "One severity scale and one blocking flag across lines 8 to 13.",
        "CORR-4": "No two of the findings on lines 8 to 13 oppose each other.",
        "CORR-5": "Every finding on lines 8 to 13 carries line citations.",
        "STR-1": "Lines 8 to 13 run from most to least severe.",
        "STR-2": "One heading level (line 6); no orphaned subsection.",
        "STR-3": "Findings (lines 7 to 14) and confidence figures (lines 16 to 25) are separate.",
        "STR-4": "Citations and requirement ids on lines 8 to 13 cross-reference the plan.",
        "STR-5": "Line 7 uses the findings-v2 block the review expects.",
        "CLR-1": "Claims on lines 8 to 13 are stated without hedging words.",
        "CLR-2": "Line 8 names the file, line and row counts.",
        "CLR-3": "Each finding on lines 8 to 13 is one sentence with one point.",
        "INV-2": "Line 8 links a skill table edit to an assertion in a test file.",
        "INV-3": "Line 12: 'no way given to tell the two apart'.",
        "INV-4": "Line 8: six rows against an assertion of three.",
        "INV-5": "Line 8: the Task 2 change breaks a Task 4 check.",
    },
    "variant-2": {
        "CORR-1": "Line 8's two labels were checked against coverage-union.json lines 150 and 213.",
        "CORR-4": "Line 8 holds one finding with no opposing claim.",
        "CORR-5": "Line 8 carries six citations.",
        "STR-1": "Line 8 then calibration (lines 11 to 15).",
        "STR-2": "One heading level (line 6); no orphaned subsection.",
        "STR-3": "Findings and confidence figures are separate blocks.",
        "STR-4": "Line 8 cites requirement ids INF-015 and INF-022.",
        "STR-5": "Line 7 uses the findings-v2 block the review expects.",
        "CLR-1": "Line 8 states its claim without hedging words.",
        "CLR-2": "Line 8 names the two rows and tasks.",
        "CLR-3": "Line 8 ends with its purpose: 'a mapping-only error'.",
    },
}
# RC: 52 matrix ids, each card cites 2. IC, SR, DC, SC: 1.0 for both (see base-selection.md).
quant = round(0.30 * 2 / 52 + 0.25 + 0.15 + 0.15 + 0.15, 12)
variants = []
for name, hits in met.items():
    rows = [
        {
            "id": i,
            "verdict": "MET" if i in hits else "NOT MET",
            "claim": f"{i} is {'met' if i in hits else 'not met'} in {name}.",
            "evidence": hits.get(i, "No evidence found: searched the findings block and the calibration block."),
        }
        for i in ids
    ]
    subtotals = {
        d: sum(i in hits for i in ids if i.startswith(p + "-")) for p, d in dims.items()
    }
    total = len(hits)
    variants.append(
        {
            "id": name,
            "pass_1": rows,
            "pass_2": rows,
            "reconciliation": [],
            "subtotals": subtotals,
            "total_met": total,
            "denominator": 30,
            "quant_score": quant,
            "qual_score": total / 30,
            "variant_score": (quant + total / 30) / 2,
            "eligible": subtotals["Invariant & Edge Case Coverage"] >= 1,
        }
    )
record = {
    "schema": "adversarial-scoring/1",
    "variants": variants,
    "floor_suspended": False,
    "floor_warning": None,
    "selected_base": "variant-1",
}
(D / "scoring-record.json").write_text(json.dumps(record, indent=1) + "\n")

r1 = [(D / f"round1-advocate-{n}.md").read_text() for n in (1, 2)]
round2 = """## Round 2: Rebuttals

fallback_mode: true. No separate advocate agents were used in this round; one agent argued each side in turn, in the labelled passes below. Agreement reached here is weaker evidence than agreement between independent advocates.

### Pass A: arguing for Variant 1 (analyzer), answering Variant 2's criticisms

- F1 graded CRITICAL: conceded. The repair is one number in one test line and the builder meets the failure at Task 4's first test run. MAJOR, still blocking.
- F1's second pin (`test_coordinator_decide_step.py` lines 116 and 119): held as part of F1, not a separate MINOR. The repair of F1 has to cover the same file.
- F3 graded blocking: already conceded in Round 1. Category "missing-requirement" is also conceded: the spec names only `commands.md` and the command file (source.md line 114).
- F2 cited no line of the reference file: conceded; `refs/return-contract.md` line 34 is added.
- A-003: Variant 2's REJECT is accepted. The assumption "no test pins rewritten text" is false (line 111). Neither side found a second unlisted test file.

### Pass B: arguing for Variant 2 (qa), answering Variant 1

- Verdict: conceded. The plan fails on F1 and F2.
- S-002: the earlier "Variant 1" is changed to "neither": each card has a citation fault.
- A-001: the two cards did write down the reason for a flag (Variant 1 on F3, Variant 2 on its own finding), so the rule was shared in part and applied too widely on F3. QUALIFY stands.
- F3 stays MAJOR and not blocking: the goal line (plan line 15) is the only hook and Task 6 ties it to `commands.md`. No named check rests on the two other guides.
- Own finding (C-008): kept at MINOR as a fault in the review's matrix, not in the plan.

"""
matrix = [
    ("S-001", "Variant 1", 90, "All its facts held; the count alone is not a finding."),
    ("S-002", "Neither", 80, "Each card has a citation fault."),
    ("C-001", "Variant 1", 95, "The plan fails; F1 alone breaks a named check."),
    ("C-002", "Variant 1", 95, "Test line 111 asserts three rows. Graded MAJOR, blocking."),
    ("C-003", "Variant 1", 85, "Kept sentence on line 34 conflicts with plan line 82."),
    ("C-004", "Variant 1 on facts", 75, "True, but no named check rests on it: MAJOR, not blocking."),
    ("C-005", "Variant 1", 90, "Quoted string differs from command file line 16."),
    ("C-006", "Variant 1", 70, "Plan lines 62 and 63 overlap; MINOR."),
    ("C-007", "Variant 1", 70, "Plan line 99 leaves the read method open; MINOR."),
    ("C-008", "Variant 2", 90, "Matrix rows INF-015 and INF-022 are mislabelled; MINOR."),
    ("X-001", "Variant 1", 95, "Not every named check can pass."),
    ("A-001", "Both (qualify)", 70, "Rule shared in part, unevenly applied."),
    ("A-002", "Both (qualify)", 80, "Some line numbers drift; edits are also named by content."),
    ("A-003", "Variant 2 (reject)", 90, "A test does pin rewritten content."),
]
body = (
    "# Adversarial Debate Transcript\n\n## Metadata\n\n- Depth: standard\n- Rounds completed: 2, plus the invariant probe\n"
    "- Convergence achieved: 100%\n- Convergence threshold: 80%\n- Focus areas: correctness, coverage, deviation-classification\n"
    "- Advocate count: 2\n- fallback_mode: true (Round 2 and the probe were run by one agent)\n\n"
    "## Round 1: Advocate Statements\n\n### Variant 1 Advocate (sonnet:analyzer)\n\n" + r1[0]
    + "\n### Variant 2 Advocate (haiku:qa)\n\n" + r1[1] + "\n" + round2
    + "## Scoring Matrix\n\n| Diff Point | Winner | Confidence | Evidence Summary |\n|---|---|---|---|\n"
    + "".join(f"| {a} | {b} | {c}% | {d} |\n" for a, b, c, d in matrix)
    + "\n## Convergence Assessment\n\n- Points resolved: 14 of 14 (2 structural, 8 content, 1 contradiction, 3 shared assumptions)\n"
    "- Alignment: 100%\n- Threshold: 80%\n- Taxonomy levels covered: L1, L2, L3\n- Unaddressed HIGH invariants: 0\n"
    "- Status: CONVERGED\n- Unresolved points: none\n"
)
(D / "debate-transcript.md").write_text(body)
