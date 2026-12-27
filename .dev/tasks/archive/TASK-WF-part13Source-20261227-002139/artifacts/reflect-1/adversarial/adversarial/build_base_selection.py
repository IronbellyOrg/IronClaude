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
        r["verdict"], r["evidence"].replace("|", "/"),
    )
    for v in (v1, v2) for r in v["reconciliation"]
]
margin = abs(v1["variant_score"] - v2["variant_score"])
assert margin >= 0.05, margin
assert v1["variant_score"] > v2["variant_score"]
assert v1["eligible"] and not v2["eligible"]
text = f"""# Base Selection: reviewer card comparison (review of the amended plan for issue 1766, part 13)

Judge: the orchestrating session. Pass 1 scored reviewer-1-card then reviewer-2-card; pass 2 scored them in reverse order.

## Quantitative Scoring (50% weight)

The five metric values per card, with the counts behind them, are in scoring-record.json (built by build_scoring_record.py). In short: requirement coverage is the share of the 3 distinct points the two cards raise between them (the guide clause that plan line 111 keeps; the catalog description line; the two rows missing from the review's own table): reviewer-1-card 2 of 3, reviewer-2-card 1 of 3. Internal consistency: reviewer-1-card has one conflict in about eight claims (MAJOR in the block, "Medium" in the opening line); reviewer-2-card has two in about six (the same label conflict, and "meaningful checks" against the guide gap its own advocate conceded). Both cards have one H2 heading.

| | reviewer-1-card | reviewer-2-card |
|---|---|---|
| **Quantitative score** | **{v1['quant_score']:.4f}** | **{v2['quant_score']:.4f}** |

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

Margin: {margin:.4f}, which is outside 0.05, so no tiebreaker was applied. reviewer-2-card meets none of the five invariant and edge-case criteria, so it is not eligible as base under the floor rule. The base is reviewer-1-card.

## Selected Base: Variant 1 (reviewer-1-card, persona analyzer)

**Selection rationale.** It raised the one defect of the plan that the debate kept as Medium (plan line 111 orders a guide clause kept that assumes a pinned copy) and the catalog description line, which the debate kept as a Note for the approver. Its own advocate conceded that the second half of the first finding (the "Run it only after" sentence) is overstated, that the card carries no verdict word and that its label MAJOR does not match its own word Medium.

**Strengths to preserve.** F1, narrowed to the clause at guide line 486, as Medium; F2 as a Note.

**Changes from the debate.** F1 gains its repair: drop the clause and write the last sentence for the case in which both copies are switched on (the wording of round2-variant-1, corrected by round2-variant-2).

**Strengths to incorporate from reviewer-2-card.** The verdict word PASS. Its F1 concerns the review's own coverage table and gives no finding on the plan; it is kept as a Note on the review record.

**Added by the debate, from neither card.** The counting recipe at plan line 119, which read literally gives 31 and not the 27 of plan line 113 (Medium: an acceptance check a checker cannot follow as worded); Notes on the missing start value with both ids on (plan line 46), on the coordinator's answer that plan line 140 records and nothing waits for, and on the new place of this plugin at the end of the install list.
"""
(HERE / "base-selection.md").write_text(text, encoding="utf-8")
print("margin", round(margin, 4), "reconciliations", len(recon))
