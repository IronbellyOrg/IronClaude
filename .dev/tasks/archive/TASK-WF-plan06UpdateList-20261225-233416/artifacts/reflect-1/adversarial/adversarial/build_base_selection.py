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
assert margin >= 0.05, margin
text = f"""# Base Selection: reviewer card comparison (plan review for issue 1766, part 06)

Judge: the orchestrating session. Pass 1 scored reviewer-1-card then reviewer-2-card; pass 2 scored them in reverse order.

## Quantitative Scoring (50% weight)

| Metric (weight) | reviewer-1-card | reviewer-2-card | How it was computed |
|---|---|---|---|
| Requirement coverage (0.30) | 0.8571 | 0.4286 | Share of the 7 distinct points the two cards raise between them (test filter, hidden doctor line, unreadable-file test, coordinator test reason, cross mark, stand-in name, coverage-record omission): 6 and 3 |
| Internal consistency (0.25) | 0.9286 | 1.0000 | One label conflict in about fourteen claims in reviewer-1-card (Blocking in the text, MEDIUM in the column); none in about eight claims in reviewer-2-card |
| Specificity ratio (0.15) | 1.0000 | 1.0000 | Concrete number references against vague words, counted by build_scoring_record.py |
| Dependency completeness (0.15) | 1.0000 | 1.0000 | No unresolved internal reference in either card |
| Section coverage (0.15) | 1.0000 | 0.7500 | H2 sections: 4 and 3 |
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

Margin: {margin:.4f}, which is outside 0.05, so no tiebreaker was applied. The base is reviewer-1-card.

## Selected Base: Variant 1 (reviewer-1-card, persona analyzer)

**Selection rationale.** It found all three defects that stay blocking after the debate, one of them alone (a plain doctor run does not name the unreadable file), each with a fix both Round 2 advocates accept. Its one overstated finding (the coordinator branch tests) and its wrong clause for the unreadable-file test were conceded by its own advocate.

**Strengths to preserve.** F1 (the test filter) and F2 (the hidden doctor line) as blocking; F5 (the cross mark) and F6 (the stand-in name) as Medium.

**Strengths to incorporate from reviewer-2-card.** Its clause and failure story for the unreadable-file test (Decision, a build that fails only on missing skills passes both cases), merged into base F3; its F3 as a Note on the review's own coverage record. Its F1 is the same defect as base F1.
"""
(HERE / "base-selection.md").write_text(text, encoding="utf-8")
print("margin", round(margin, 4), "reconciliations", len(recon))
