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
text = f"""# Base Selection: reviewer card comparison (review of the plan for issue 1766, part 05)

Judge: the orchestrating session. Pass 1 scored reviewer-1-card then reviewer-2-card; pass 2 scored them in reverse order.

## Quantitative Scoring (50% weight)

The five metric values per card, with the counts behind them, are in scoring-record.json (built by build_scoring_record.py). In short: requirement coverage is the share of the 6 distinct plan defects the two cards raise between them (the search check that cannot pass, the proof that can pass on leftover files, the replaced-key message without a test or read order, the message that can be false, the proof that covers one location only, the folder-wide test run without an owner): reviewer-1-card 5 of 6, reviewer-2-card 2 of 6. Internal consistency: reviewer-1-card has no contradiction in about twelve claims; reviewer-2-card has two label conflicts in about nine (two findings headed Medium carry MAJOR in the findings block). Section coverage counts H2 headings, which lowers reviewer-1-card (one H2 heading; its findings are bold paragraphs).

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

**Selection rationale.** It found five of the six defects the debate kept from the two cards, four of them alone, among them one of the two blocking defects (the proof of Task 1 can pass on files left by its first run). Its repairs for the search check and the proof files are the ones both advocates agreed. Its own advocate conceded what it missed (the folder-wide test run without an owner, the dry-run cases, the unverified stored shape of a gateway entry), one overstated sentence and one grade.

**Strengths to preserve.** F1 (the search check that cannot pass) and F2 (the proof files) as Blocking (Decision); F4 (the message can be false) and F5 (the proof covers one location) as Medium.

**Changes from the debate.** F3 (the replaced-key message has no test and no read order) is lowered from Blocking to Medium and merged with F4, because one replacement of plan line 152 and one new test repair both. The sentence of F3 that a read after the add "always" suppresses the message is narrowed to the default user scope. F5's repair is a sentence in the pull request text, not a third stand-in server.

**Strengths to incorporate from reviewer-2-card.** Its F2 (the folder-wide acceptance run has no task that records its result) as Medium. Its F1 is the same finding as the base card's F1; its wording of the reason goes into the repair. Its F3 concerns the review's own coverage record, not the plan, and gives no finding.

**Added by the debate, from neither card.** The dry-run cases and the count of failing tests (first-pass card F1), the unverified stored shape of a gateway entry (first-pass card F3), the temporary home for `tests/cli/test_install_mcp_tavily.py`, and three wording Notes.
"""
(HERE / "base-selection.md").write_text(text, encoding="utf-8")
print("margin", round(margin, 4), "reconciliations", len(recon))
