"""Build scoring-record.json from the two passes, render and assemble base-selection.md."""

import json
import subprocess
import sys
from pathlib import Path

here = Path(__file__).resolve().parent
ids = json.loads((here / "candidate-inputs.json").read_text())
p1 = json.loads((here / "scoring-pass-1.json").read_text())
p2 = json.loads((here / "scoring-pass-2.json").read_text())
dimensions = {
    "COMP": "Completeness",
    "CORR": "Correctness",
    "STR": "Structure",
    "CLR": "Clarity",
    "RISK": "Risk Coverage",
    "INV": "Invariant & Edge Case Coverage",
}
variants = []
for name in ids:
    second = {row["id"]: row["verdict"] for row in p2[name]}
    assert all(row["verdict"] == second[row["id"]] for row in p1[name])
    sub = {
        label: sum(
            r["verdict"] == "MET" for r in p1[name] if r["id"].split("-")[0] == prefix
        )
        for prefix, label in dimensions.items()
    }
    total = sum(sub.values())
    variants.append(
        {
            "id": name,
            "pass_1": p1[name],
            "pass_2": p2[name],
            "reconciliation": [],
            "subtotals": sub,
            "total_met": total,
            "denominator": 30,
            "qual_score": total / 30,
            "quant_score": 1.0,
            "variant_score": (1.0 + total / 30) / 2,
            "eligible": sub["Invariant & Edge Case Coverage"] >= 1,
        }
    )
record = {
    "schema": "adversarial-scoring/1",
    "variants": variants,
    "floor_suspended": False,
    "floor_warning": None,
    "selected_base": "variant-2-qa-opus",
}
(here / "scoring-record.json").write_text(json.dumps(record, indent=1) + "\n")

validator = str(
    Path.home() / ".claude/skills/sc-adversarial-protocol/scripts/validate_scoring.py"
)
base = [
    sys.executable,
    "-I",
    validator,
    str(here / "scoring-record.json"),
    "--candidates",
    str(here / "candidate-inputs.json"),
]
block = subprocess.run(
    [*base, "--render-report"], capture_output=True, text=True, check=True
).stdout
head = """# Base selection

## Quantitative scoring (50% weight)

The source requirements are the nine items a card had to rule on or report (four earlier
blockers, three card findings, verdict, confidence). The cards are YAML with no H2
headings, so section coverage counts top-level keys.

| Metric | Weight | Variant 1 | Variant 2 | How computed |
|--------|--------|-----------|-----------|--------------|
| Requirement coverage | 0.30 | 1.00 | 1.00 | 9 of 9 items present in each |
| Internal consistency | 0.25 | 1.00 | 1.00 | no contradiction found inside either card |
| Specificity | 0.15 | 1.00 | 1.00 | no listed vague phrase in either card |
| Dependency completeness | 0.15 | 1.00 | 1.00 | every internal finding id resolves |
| Section coverage | 0.15 | 1.00 | 1.00 | 6 of 6 top-level keys |

## Position-bias mitigation

Two separate agents scored in opposite card order, neither seeing the other. 60 of 60
criterion verdicts agreed: 0 disagreements, 0 reconciliations.

"""
tail = """
## Margin and tiebreaker

Variant 2 scores 0.9000, Variant 1 0.8833. The margin (0.0167) is under 0.05, so the
debate tiebreaker applies: Variant 2 won 4 points, Variant 1 won 2. Tiebreaker level 1.

## Selected base: variant-2-qa-opus

- Why: it wins the tiebreak, and its findings and fixes survived the debate except the
  grade of N2.
- Keep: N1 at Medium, N3, QA1 to QA4, the "uncited and proven new" repair fix.
- Take from Variant 1: N2 graded Blocking and the FAIL verdict.
"""
(here / "base-selection.md").write_text(head + block + tail)
final = subprocess.run(
    [*base, "--report", str(here / "base-selection.md")], capture_output=True, text=True
)
print(final.returncode, final.stdout[:600], final.stderr[:600])
if final.returncode == 0:
    (here / "validated-scoring.json").write_text(final.stdout)
