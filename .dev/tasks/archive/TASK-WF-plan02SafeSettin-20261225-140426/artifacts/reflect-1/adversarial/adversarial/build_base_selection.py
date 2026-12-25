"""Write base-selection.md around the validated scoring block (scoring-block.md)."""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
rec = json.loads((HERE / "scoring-record.json").read_text(encoding="utf-8"))
block = (HERE / "scoring-block.md").read_text(encoding="utf-8").strip()
v1, v2 = rec["variants"]
recon = [
    "| %s | %s | %s | %s | %s | %s |" % (
        r["id"], v["id"],
        next(p["verdict"] for p in v["pass_1"] if p["id"] == r["id"]),
        next(p["verdict"] for p in v["pass_2"] if p["id"] == r["id"]),
        r["verdict"], r["evidence"],
    )
    for v in (v1, v2) for r in v["reconciliation"]
]
margin = abs(v1["variant_score"] - v2["variant_score"])
text = f"""# Base Selection: reviewer card comparison (plan review for sub-issue 1800)

Judge: the orchestrating session. Pass 1 scored reviewer-1-card then reviewer-2-card; pass 2 scored them in reverse order.

## Quantitative Scoring (50% weight)

| Metric (weight) | reviewer-1-card | reviewer-2-card | How it was computed |
|---|---|---|---|
| Requirement coverage (0.30) | 0.6667 | 0.5000 | Share of the 6 distinct real findings of the two cards the card raises (search check, permission-test claim, list of unedited places, failed-save test, ordering rule, ban of source line 175): 4 and 3 |
| Internal consistency (0.25) | 1.0000 | 1.0000 | No two claims inside either card oppose each other |
| Specificity ratio (0.15) | 1.0000 | 1.0000 | Concrete number references against vague words, counted by build_scoring_record.py |
| Dependency completeness (0.15) | 1.0000 | 1.0000 | No unresolved internal reference in either card |
| Section coverage (0.15) | 0.6667 | 1.0000 | H2 sections: 2 and 3 |
| **Quantitative score** | **{v1['quant_score']:.4f}** | **{v2['quant_score']:.4f}** | |

## Qualitative Scoring (50% weight): additive binary rubric

{block}

## Position-Bias Mitigation

Disagreements between the two passes: {len(recon)}. Each was re-evaluated with both passes' evidence; the re-evaluation is final (evidence in scoring-record.json).

| Criterion | Variant | Pass 1 | Pass 2 | Reconciled | Basis |
|-----------|---------|--------|--------|-----------|-------|
{chr(10).join(recon)}

## Combined Scoring

| Variant | Qualitative | Quantitative | Combined |
|---|---|---|---|
| reviewer-1-card | {v1['qual_score']:.4f} | {v1['quant_score']:.4f} | {v1['variant_score']:.4f} |
| reviewer-2-card | {v2['qual_score']:.4f} | {v2['quant_score']:.4f} | {v2['variant_score']:.4f} |

Margin: {margin:.4f}, which is inside 0.05, so the tiebreaker was applied. Level 1 (debate points won): reviewer-1-card won X-001 and X-002, reviewer-2-card won S-001 and C-003, the other four points were qualified or tied: 2 against 2, no decision. Level 2 (correctness criteria met): reviewer-1-card 5, reviewer-2-card 3. The base is reviewer-1-card.

## Selected Base: Variant 1 (reviewer-1-card, persona analyzer)

**Selection rationale.** It found the one defect that makes a named acceptance check give a wrong answer for correct work (the search for the old function name reports stale compiled files), and that finding was confirmed by running the command. Its claims held against the code in both rounds. Its lower structure score (no verdict line, a status table before the card) changes nothing about the plan.

**Strengths to preserve.** F1 (the search check) as blocking; F2 (the false claim about the permission test), F3 (the list of unedited places) and F4 (no test for a failed save of a linked hook script) as Medium.

**Strengths to incorporate from reviewer-2-card.** Its F2 test for the failed save, as made exact in Round 2 (the same gap as base F4, not blocking); its F1 (the ordering rule) as Medium; the one plan point inside its F3 (the ban of source line 175) as Medium, the rest of F3 as a Note on the review's own table; its explicit verdict line.
"""
(HERE / "base-selection.md").write_text(text, encoding="utf-8")
