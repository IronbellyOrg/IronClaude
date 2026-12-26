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
q1, q2 = v1["quant_metrics"] if "quant_metrics" in v1 else None, v2.get("quant_metrics")
text = f"""# Base Selection: reviewer card comparison (review of the rebuilt plan for issue 1766, part 07)

Judge: the orchestrating session. Pass 1 scored reviewer-1-card then reviewer-2-card; pass 2 scored them in reverse order.

## Quantitative Scoring (50% weight)

The five metric values per card, with the counts behind them, are in scoring-record.json (built by build_scoring_record.py). In short: requirement coverage is the share of the 6 distinct plan defects the two cards raise between them (linked `.claude`, nested `uv run`, advice words untested, claim wider than the check, `fresh` after a rollback, outside programs in the dependents run): reviewer-1-card 5 of 6, reviewer-2-card 1 of 6. Internal consistency: reviewer-1-card has one label conflict in twelve claims (rows 2 and 3 say Blocking in the text and MEDIUM in the Severity column), reviewer-2-card none in eight.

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

Margin: {margin:.4f}, which is outside 0.05, so no tiebreaker was applied. The base is reviewer-1-card.

## Selected Base: Variant 1 (reviewer-1-card, persona analyzer)

**Selection rationale.** It found five of the six defects the debate kept, four of them alone, among them one of the two safety defects (with `.claude` itself a link, the scaffold check still lets a write into the real folder through). Its repairs for the linked `.claude`, the nested `uv run` and the advice words are the ones both advocates agreed. Its own advocate conceded what it missed (the dependents run starts real outside programs) and two unsupported sentences.

**Strengths to preserve.** F1 (linked `.claude`) as Blocking (Safety); F2 (nested `uv run`) as Blocking (Decision); F4 (claim wider than the check) and F5 (`fresh` after a rollback) as Medium.

**Changes from the debate.** F3 (advice words untested) is lowered from Blocking to Medium. F5's own repair is dropped, because it breaks the fourth call of the plan's reuse test; the limit is recorded instead. The sentence of F1 that the linked-`.claude` case also pins the old check is dropped, and a sixth test case pins the old check instead.

**Strengths to incorporate from reviewer-2-card.** Its F1 (the dependents run of Task 4 starts real outside programs) as Blocking (Safety), with the repair the debate settled (`--deselect` of the one test, in every pytest run on this machine). Its F2 concerns the review's own coverage record, not the plan, and gives no finding.
"""
(HERE / "base-selection.md").write_text(text, encoding="utf-8")
print("margin", round(margin, 4), "reconciliations", len(recon))
