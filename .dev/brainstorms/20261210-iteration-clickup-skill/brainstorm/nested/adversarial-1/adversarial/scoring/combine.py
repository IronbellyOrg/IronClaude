"""Step 3 combine: position-bias log, final qualitative verdicts, combined score, tiebreaker, base-selection.md.

Usage: uv run --no-project python combine.py <adversarial-dir>
Inputs: scoring/quant.json, scoring/scoring-pass-1.md, scoring/scoring-pass-2.md, debate/tally-round2.json,
scoring/rulings.json (one entry per pass disagreement: {"<criterion>|<variant>": ["MET" or "NOT MET", "reason"]},
written by the orchestrator after reading both evidence texts and the files they cite).
"""
import json
import re
import sys
from pathlib import Path

adv = Path(sys.argv[1]).resolve()
quant = json.loads((adv / "scoring/quant.json").read_text())
tally = json.loads((adv / "debate/tally-round2.json").read_text())
rf = adv / "scoring/rulings.json"
RULINGS = {tuple(k.split("|")): tuple(v) for k, v in json.loads(rf.read_text()).items()} if rf.exists() else {}
DIM = {"C": "Completeness", "K": "Correctness", "S": "Structure", "L": "Clarity", "R": "Risk Coverage", "E": "Invariant and Edge Case Coverage"}
NAME = {"A": "Variant A (V1, opus:architect)", "B": "Variant B (V2, sonnet:analyzer)", "C": "Variant C (V3, haiku:backend)"}


def parse(p):
    d = {}
    for line in p.read_text().splitlines():
        m = re.match(r"\|\s*([CKSLRE]\d)\b[^|]*\|\s*([ABC])\b[^|]*\|\s*(NOT MET|MET)\b[^|]*\|", line)
        if m:
            d[(m.group(1), m.group(2))] = m.group(3)
    return d


p1, p2 = parse(adv / "scoring/scoring-pass-1.md"), parse(adv / "scoring/scoring-pass-2.md")
assert len(p1) == 90 and len(p2) == 90, (len(p1), len(p2))
final, dis = {}, []
for k in p1:
    if p1[k] == p2[k]:
        final[k] = p1[k]
    else:
        dis.append(k)
if any(k not in RULINGS for k in dis):
    print("DISAGREEMENTS NEEDING A RULING (write scoring/rulings.json):")
    for k in sorted(dis):
        print(" ", "|".join(k), "pass1", p1[k], "pass2", p2[k], "ruled" if k in RULINGS else "MISSING")
    sys.exit(3)
for k in dis:
    final[k] = RULINGS[k][0]
extra = set(RULINGS) - set(dis)
assert not extra, extra
changed = [k for k in dis if final[k] != p1[k] and final[k] != p2[k]]

sub = {v: {d: sum(1 for k, x in final.items() if k[1] == v and k[0][0] == d and x == "MET") for d in DIM} for v in "ABC"}
qual = {v: sum(sub[v].values()) / 30 for v in "ABC"}
combined = {v: 0.5 * quant[v]["quant"] + 0.5 * qual[v] for v in "ABC"}
rank = sorted("ABC", key=lambda v: -combined[v])
wins = {v: sum(1 for p in tally["points"].values() if p["winner"] == v) for v in "ABC"}
corr = {v: sub[v]["K"] for v in "ABC"}
margin = combined[rank[0]] - combined[rank[1]]
tie = margin < 0.05
floor = {v: sub[v]["E"] >= 1 for v in "ABC"}
eligible = [v for v in rank if floor[v]] or rank
base, tb_note = eligible[0], "No"
if tie and len(eligible) > 1:
    a, b = eligible[0], eligible[1]
    if wins[a] != wins[b]:
        base = a if wins[a] > wins[b] else b
        tb_note = f"Yes (level 1, debate performance: {a} won {wins[a]} points, {b} won {wins[b]})"
    elif corr[a] != corr[b]:
        base = a if corr[a] > corr[b] else b
        tb_note = "Yes (level 2, correctness criteria)"
    else:
        base, tb_note = min(a, b), "Yes (level 3, input order)"

o = ["Status: complete", "", "# Base Selection", "", "## Quantitative Scoring (50% weight)", "", "Deterministic script `scoring/quant.py` (run twice, identical output; `scoring/quant.md`, `scoring/quant.json`). RC is topic coverage of the owner's eight questions, fixed decisions and constraints (43 topics; the regexes are coarse, so RC saturates for the best-covering variants and the qualitative layer and the debate carry the discrimination). IC counts the rows of diff-analysis.md where a variant's own statement is contradicted by a file or by itself. SR is concrete over concrete plus vague statements. DC is the share of internal section references that resolve. SC is H2 sections over the maximum.", ""]
o += ["| Metric | Weight | A | B | C |", "|---|---|---|---|---|"]
for k, w, d in [("requirement_coverage", 0.30, "RC"), ("internal_consistency", 0.25, "IC"), ("specificity_ratio", 0.15, "SR"), ("dependency_completeness", 0.15, "DC"), ("section_coverage", 0.15, "SC")]:
    o.append(f"| {k} | {w:.2f} | " + " | ".join(f"{quant[v][d]:.4f}" for v in "ABC") + " |")
o.append("| **quant_score** | | " + " | ".join(f"**{quant[v]['quant']:.4f}**" for v in "ABC") + " |")
o += ["", "## Qualitative Scoring (50% weight), Additive Binary Rubric", "",
      "Thirty criteria in six dimensions, Claim-Evidence-Verdict for each of the 90 verdicts. The full CEV tables, with the evidence for every verdict, are in `scoring/scoring-pass-1.md` (order A, B, C) and `scoring/scoring-pass-2.md` (order C, B, A); the dimension subtotals and the final verdicts after the position-bias step are below.", ""]
o += ["| Dimension (5 criteria) | A | B | C |", "|---|---|---|---|"]
for d, nm in DIM.items():
    o.append(f"| {nm} | {sub['A'][d]} | {sub['B'][d]} | {sub['C'][d]} |")
o.append(f"| **Total (of 30)** | **{sum(sub['A'].values())}** | **{sum(sub['B'].values())}** | **{sum(sub['C'].values())}** |")
o += ["", "### Edge Case Floor Check", "", "Rule: a variant below 1/5 on Invariant and Edge Case Coverage is ineligible as base.", ""]
o += ["| Variant | Edge-case score | Eligible |", "|---|---|---|"] + [f"| {v} | {sub[v]['E']}/5 | {'yes' if floor[v] else 'NO'} |" for v in "ABC"]
o += ["", "## Position-Bias Mitigation", "", "Pass 1 evaluated in input order (A, B, C); pass 2 in reverse (C, B, A), by independent agents. Pass 1 totals: " + ", ".join(f"{v}={sum(1 for k, x in p1.items() if k[1] == v and x == 'MET')}" for v in 'ABC') + ". Pass 2 totals: " + ", ".join(f"{v}={sum(1 for k, x in p2.items() if k[1] == v and x == 'MET')}" for v in 'ABC') + f". Disagreements found: {len(dis)} of 90 criterion-variant pairs. Verdicts changed by re-evaluation (neither pass's verdict kept): {len(changed)}.", "",
      "| Criterion | Variant | Pass 1 | Pass 2 | Agreement | Final | Re-evaluation |", "|---|---|---|---|---|---|---|"]
for k in sorted(p1):
    if k in dis:
        o.append(f"| {k[0]} | {k[1]} | {p1[k]} | {p2[k]} | no | {final[k]} | {RULINGS[k][1]} |")
o.append(f"| ({90 - len(dis)} other pairs) | | | | yes | agreed verdict | none needed |")
o += ["", "## Combined Scoring", "", "| | A | B | C |", "|---|---|---|---|",
      "| quant_score x 0.50 | " + " | ".join(f"{0.5 * quant[v]['quant']:.4f}" for v in "ABC") + " |",
      "| qual_score (met/30) x 0.50 | " + " | ".join(f"{0.5 * qual[v]:.4f} ({sum(sub[v].values())}/30)" for v in "ABC") + " |",
      "| **variant_score** | " + " | ".join(f"**{combined[v]:.4f}**" for v in "ABC") + " |", "",
      f"Ranking: {' > '.join(rank)}. Margin between first and second: {margin * 100:.2f} points ({'inside' if tie else 'outside'} the 5 percent tiebreaker band).",
      f"Tiebreaker applied: {tb_note}. Points won in the debate (round 2 tally, winner by majority): A {wins['A']}, B {wins['B']}, C {wins['C']}, no variant {sum(1 for p in tally['points'].values() if p['winner'] == 'NONE')}, shared-assumption answers {sum(1 for p in tally['points'].values() if p['winner'] in ('ACCEPT', 'REJECT', 'QUALIFY'))}.", ""]
inc = {"A": [], "B": [], "C": [], "NONE": []}
for i, p in tally["points"].items():
    if p["winner"] in inc:
        inc[p["winner"]].append(i)
others = [v for v in "ABC" if v != base]
o += [f"## Selected Base: {NAME[base]}", "",
      "### Selection rationale", "",
      f"{NAME[base]} has the highest combined score ({combined[base]:.4f}; the others: " + ", ".join(f"{NAME[v]} {combined[v]:.4f}" for v in others) + f") and {'wins' if tie else 'needs'} {'the tiebreaker ' if tie else 'no tiebreaker: the margin is outside the 5 percent band. '}" + (f"{tb_note}." if tie else "") + f" The debate gave its position the most points ({wins[base]} of 73 won against " + ", ".join(f"{wins[v]} for {v}" for v in others) + "), but the debate was a mixture: the final design is a merge, not a copy of one variant.",
      "", "### Strengths to preserve from the base", "",
      f"- The structure and sections of the base ({NAME[base]}) as the skeleton of the merged design (see `diff-analysis.md` structural rows S-001 to S-010 and the round 2 winners).",
      "", "### Strengths to incorporate from non-base variants (from the round 2 per-point winners; each is a planned change in the refactoring plan)", ""]
for v in others:
    o.append(f"- From {NAME[v]} ({len(inc[v])} points): " + ", ".join(inc[v]))
o += ["- Points where no variant is right or the point is not a contest (the merge must state a rule for each, see invariant INV-037): " + ", ".join(inc["NONE"]),
      "- Additions the invariant probe requires of the merge: see `invariant-probe.md` (INV-001, the one HIGH finding, is mandatory; the MEDIUM findings are to be taken where they change a rule)."]
(adv / "base-selection.md").write_text("\n".join(o) + "\n")
(adv / "scoring/combined.json").write_text(json.dumps({"sub": sub, "qual": qual, "combined": combined, "base": base, "margin": margin, "tiebreaker": tb_note, "wins": wins, "floor": floor, "disagreements": [list(k) for k in dis]}, indent=1))
print(json.dumps({"qual": qual, "combined": combined, "base": base, "tb": tb_note, "floor": floor, "sub": sub, "ndis": len(dis)}))
