"""Assemble base-selection.md (issue 1420 adversarial comparison). stdlib only.

The scoring cells come only from the validator's rendered block (scoring-block.md); this script
adds the surrounding sections (quantitative details, bias log, combined table, rationale).
"""

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
rec = json.loads((ROOT / "scoring-record.json").read_text())
tb = json.loads((ROOT / "tiebreak.json").read_text())
quant_md = (ROOT / "scoring" / "quant.md").read_text().strip()
block = (ROOT / "scoring-block.md").read_text().strip()
p1 = json.loads((ROOT / "scoring" / "pass-1.json").read_text())
p2 = json.loads((ROOT / "scoring" / "pass-2.json").read_text())

V = {v["id"]: v for v in rec["variants"]}
rank = tb["ranking"]  # id, score, total, corr, inv, eligible
sel = rec["selected_base"]

out = ["# Base Selection Report", "",
       "Blind comparison: variants are named A, B and C; the mapping to model and persona is in `return-contract.yaml` only.", "",
       "## Quantitative Scoring (50% weight)", "", quant_md, "",
       "## Qualitative Scoring (50% weight) - Additive Binary Rubric", "",
       block, "",
       "## Position-Bias Mitigation", "",
       "Pass 1 evaluated the variants in input order (A, B, C); pass 2 evaluated them in reverse order (C, B, A), each by an independent evaluator that did not see the other. Per criterion, an agreed verdict stands; a disagreement was re-evaluated once with both passes' evidence side by side, and that verdict is final.", "",
       "| Criterion | Variant | Pass 1 | Pass 2 | Agreement | Final |", "|---|---|---|---|---|---|"]
n_dis = n_chg = 0
for c in ("A", "B", "C"):
    a = {r["id"]: r for r in p1[c]}
    b = {r["id"]: r for r in p2[c]}
    fin = {r["id"]: r["verdict"] for r in V[c]["reconciliation"]}
    for k in sorted(fin):
        n_dis += 1
        n_chg += fin[k] != a[k]["verdict"]
        out.append(f"| {k} | {c} | {a[k]['verdict']} | {b[k]['verdict']} | disagree | {fin[k]} |")
tot_pairs = 30 * len(V)
out += ["", f"- Disagreements found: {n_dis} of {tot_pairs} criterion-variant pairs ({tot_pairs - n_dis} agreed).",
        f"- Final verdicts that differ from pass 1: {n_chg} (the rest of the {n_dis} differ from pass 2).",
        "- This mitigates position bias; it does not establish factual correctness of the evidence cited.", "",
        "## Combined Scoring", "",
        "| Variant | Quant (50%) | Qual (50%) | Combined | Correctness met | Invariant met | Eligible | Debate points won |",
        "|---|---|---|---|---|---|---|---|"]
for vid, score, total, corr, inv, el in rank:
    v = V[vid]
    out.append(f"| {vid} | {v['quant_score']:.4f} | {v['total_met']}/30 = {v['qual_score']:.4f} | {score:.4f} | {corr}/5 | {inv}/5 | {'yes' if el else 'no'} | {tb['debate_points_won'][vid]} |")
out += ["", f"- Margin between the top two: {tb['margin_top2']:.4f} (below the 0.05 tiebreaker threshold).",
        f"- Tiebreaker applied: yes, level {tb['tiebreaker']['level']} ({tb['tiebreaker']['reason']}): Variant {sel} won {tb['debate_points_won'][sel]} debate points against {max(v for k, v in tb['debate_points_won'].items() if k != sel)} for the next best.",
        "- Edge case floor: every variant meets the 1/5 minimum on Invariant & Edge Case Coverage, so none is ineligible (see the validated block).",
        f"- Selected base by the validated record: Variant {sel}.", ""]

out += [f"## Selected Base: Variant {sel}", "", "### Selection Rationale", "",
        "- Highest combined score (0.9667 against 0.9325 and 0.9295) and the highest qualitative total (28 of 30). It is the only variant that meets all five Correctness criteria after reconciliation (A and B meet four); all three meet all five Completeness criteria.",
        "- It also won the most debate points (19 of 54, against 14 and 12), so the tiebreaker agrees with the score order, not against it.",
        "- Its distinguishing strength in the debate was test-quality and evidence discipline: outcomes recorded as NOT DEMONSTRATED instead of passing by substitution, disjoint primary test manifests for the ten strategies, real benchmark execution, and complete identifier, outcome and multiplicity accounting.",
        "- The quantitative layer barely separates the variants (0.96 to 1.00): its heuristics (grep rules for requirement coverage, specificity and references) cannot see substance, so the ranking rests on the qualitative layer and the debate.", "",
        "### Strengths to Preserve from Base", "",
        "- NOT DEMONSTRATED outcomes and the rule that no design turns an open owner decision into an acceptance rule (the 5x split-counts question stays open).",
        "- Ten code-grounded strategies with disjoint primary manifests, and multi-file manifests for the two scheduling trials.",
        "- Benchmark integrity, duplicate removal only after outcome comparison, tier trigger, owner, failure response and run evidence.",
        "- Counting by execution multiplicity with seven outcome categories; elapsed saving kept apart from total runner work; dependency declaration with recorded versions; mirror, paid-test and offline safeguards.", "",
        "### Strengths to Incorporate from Non-Base Variants", "",
        "From Variant A (architecture):",
        "- The runtime completeness check under both readings (no second collection, ledger as machine input), the partition with one source of truth, automatic placement of new files, a committed frozen timing file, the one-command local shard rerun (Reading A only).",
        "- Swarm exclusion limited to node ids the swarm lanes actually collect; stable check names through a gate job that fails closed; explicit per-shard file lists bound to the exclusion source; the measured budget gate for feasibility.",
        "From Variant B (simplification):",
        "- The four-action ledger (drop, merge, move, reduce) with proof of remaining coverage and a revert path; the landing order (waste first, restructure last) as a merge rule; matched baseline instrumentation; no change mixes a test cut with a CI restructure; no reruns or `continue-on-error`; measure first, report to the owner before any large drop; the reviewer and owner approval split.",
        "From the debate (all three advocates, Round 3):",
        "- The closing requirement text for the four HIGH invariant findings (INV-006 fail-closed aggregation, INV-015 shared exclusion for explicit file lists plus a refusal in the serial hook test, INV-019 no second collection, INV-027 measured budget gate with an owner route) and for the nine MEDIUM ones, as written in `debate/round3-A.md`, `round3-B.md` and `round3-C.md`.",
        "- Unique contributions U-001 to U-009 and U-011 to U-017 (all three advocates voted INCORPORATE); U-010 (fixture inventory) is skipped (3 to 0).", ""]
(ROOT / "base-selection.md").write_text("\n".join(out) + "\n")
print("written", len(out), "lines")
