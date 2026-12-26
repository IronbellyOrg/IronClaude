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
text = f"""# Base Selection: reviewer card comparison (plan review for issue 1766, part 07)

Judge: the orchestrating session. Pass 1 scored reviewer-1-card then reviewer-2-card; pass 2 scored them in reverse order.

## Quantitative Scoring (50% weight)

| Metric (weight) | reviewer-1-card | reviewer-2-card | How it was computed |
|---|---|---|---|
| Requirement coverage (0.30) | 0.7778 | 0.3333 | Share of the 9 distinct plan defects the two cards raise between them (scaffold check hole, reuse test, note names, report file, fresh flag, by-hand home, line numbers, per-test home, criterion of plan line 52): 7 and 3 |
| Internal consistency (0.25) | 0.9375 | 0.9000 | Each card says Blocking in the text and MEDIUM in the Severity column: one label conflict in about sixteen claims in reviewer-1-card, one in about ten in reviewer-2-card |
| Specificity ratio (0.15) | 1.0000 | 1.0000 | Concrete number references against vague words, counted by build_scoring_record.py |
| Dependency completeness (0.15) | 1.0000 | 1.0000 | No unresolved internal reference in either card |
| Section coverage (0.15) | 0.8000 | 1.0000 | H2 sections: 4 and 5 |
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

**Selection rationale.** It found five of the six defects that are blocking after the debate, four of them alone, among them the one safety defect (the scaffold check can still let a write into `.claude/` through). Its fixes for the reuse test, the note names, the report file and the `fresh` flag are the repairs both Round 2 advocates agreed. Its own advocate conceded what it missed (the criterion of plan line 52, the per-test home) and one unsupported sentence.

**Strengths to preserve.** F1 (scaffold check hole) as Blocking (Safety); F2 (reuse test), F3 (note names) and F4 (report file) as Blocking (Decision); F7 (line numbers) as a Note.

**Changes from the debate.** F5 (the `fresh` flag) is raised from Medium to Blocking (Decision). The fix of F1 is replaced by the one-link-at-a-time helper of the second rebuttal. F6 (the by-hand home) is raised from a Note to Medium.

**Strengths to incorporate from reviewer-2-card.** Its F3 (the criterion of plan line 52 cannot pass) as Blocking (Decision); its F1 (per-test home) as Medium, lowered from Blocking; its F2 is the same defect as base F6 and is counted once.
"""
(HERE / "base-selection.md").write_text(text, encoding="utf-8")
print("margin", round(margin, 4), "reconciliations", len(recon))
