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
text = f"""# Base Selection: reviewer card comparison (plan review for sub-issue 1801)

Judge: the orchestrating session. Pass 1 scored reviewer-1-card then reviewer-2-card; pass 2 scored them in reverse order.

## Quantitative Scoring (50% weight)

| Metric (weight) | reviewer-1-card | reviewer-2-card | How it was computed |
|---|---|---|---|
| Requirement coverage (0.30) | 0.8333 | 0.6667 | Share of the 6 distinct real findings of the two cards the card raises (broken opt-out test, test filter, fresh-install check, recorded commit, isolation rule, stale documents): 5 and 4 |
| Internal consistency (0.25) | 0.9167 | 0.9167 | One label conflict in about twelve claims in each card (Medium against LOW; Drift and MEDIUM against Blocking and MAJOR) |
| Specificity ratio (0.15) | 1.0000 | 1.0000 | Concrete number references against vague words, counted by build_scoring_record.py |
| Dependency completeness (0.15) | 1.0000 | 1.0000 | No unresolved internal reference in either card |
| Section coverage (0.15) | 1.0000 | 1.0000 | H2 sections: 4 and 4 |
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

Margin: {margin:.4f}, which is inside 0.05, so the tiebreaker was applied. Level 1 (debate points won): reviewer-1-card won S-002, X-001 and X-002, reviewer-2-card won S-001, the other four points were qualified or accepted by both: 3 against 1. The base is reviewer-1-card.

## Selected Base: Variant 1 (reviewer-1-card, persona analyzer)

**Selection rationale.** It found both defects that make a named acceptance check unpassable (the existing opt-out test the new default plugin breaks, and the filter word that selects a test which must still fail), with the fix for the first, and its grades held in Round 2 on the two contested points. Its lower completeness score (no pass over the source clauses, no verdict line) is made up by the other card.

**Strengths to preserve.** F1 (the broken opt-out test) and F2 (the test filter) as blocking; F3 (the fresh-install check has no runner), F4 (the recorded commit) and F5 (two stale documents) as Medium.

**Strengths to incorporate from reviewer-2-card.** Its F4 (the dropped half of the isolation rule, source line 83) as Medium; its explicit verdict line; its F5 as a Note on the review's own table. Its F1, F2 and F3 are the same defects as base F3, F2 and F1.
"""
(HERE / "base-selection.md").write_text(text, encoding="utf-8")
