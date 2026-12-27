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
text = f"""# Base Selection: reviewer card comparison (review of the plan for issue 1766, part 13)

Judge: the orchestrating session. Pass 1 scored reviewer-1-card then reviewer-2-card; pass 2 scored them in reverse order.

## Quantitative Scoring (50% weight)

The five metric values per card, with the counts behind them, are in scoring-record.json (built by build_scoring_record.py). In short: requirement coverage is the share of the 6 distinct plan defects the two cards raise between them (Task 1 keeps a test that must fail; the wrong read count in Task 2's check; the start state of the Task 3 keep tests; the guide sentence that is not always true; no saved search for the removed underscore names; no test reads the installer's message): reviewer-1-card 6 of 6, reviewer-2-card 2 of 6. Internal consistency: reviewer-1-card has no contradiction in about ten claims; reviewer-2-card has two in about nine (one finding says Medium in its claim and MAJOR in the block; one says literal compliance is impossible while its own repair shows it is not). Both cards have one H2 heading.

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

**Selection rationale.** It raised all six defects the debate kept from the two cards, four of them alone, among them one of the two blocking defects (the wrong read count in Task 2's acceptance check). Its own advocate conceded one repair that does not work as written (the search pattern of F5) and that its flat MINOR label hides the difference between Medium and Note.

**Strengths to preserve.** F1 (Task 1 keeps a test that must fail) and F2 (the read count) as Blocking (Decision); F3 (start state of the Task 3 tests), F4 (the guide sentence), F5 (the name searches) and F6 (the message) as Medium.

**Changes from the debate.** F5's repair becomes one saved search per removed name. F1's repair also moves the name search of plan line 65 into Task 1 and changes plan lines 45, 71 and 76. F3 gains the install record, the registered marketplace and one test case for an unreadable catalog file.

**Strengths to incorporate from reviewer-2-card.** The second half of F1's cause (the removed constant is read at test file line 956) and the three-step labelling (Blocking, Medium, Note). Its F3 concerns the review's own coverage record and gives no finding on the plan; its F4 is kept as a Note for the pull request text.

**Added by the debate, from neither card.** The consequence of Task 3 for later pin withdrawals (Medium), the version pin test left out of the evidence filter (Medium), and Notes on the limits of the kept entry, the fail-first wording, the counting recipe and the installer's description.
"""
(HERE / "base-selection.md").write_text(text, encoding="utf-8")
print("margin", round(margin, 4), "reconciliations", len(recon))
