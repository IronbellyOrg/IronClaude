"""Step 3 combine: position-bias log, final qualitative verdicts, combined score, tiebreaker, base-selection.md.

Usage: uv run --no-project python combine.py <adversarial-dir>
Inputs: scoring/quant.json, scoring/scoring-pass-1.md, scoring/scoring-pass-2.md, debate/tally-round2.json.
Re-evaluated disagreements (the orchestrator read both evidence texts and the files they cite) are in RULINGS.
"""
import json
import re
import sys
from pathlib import Path

adv = Path(sys.argv[1]).resolve()
quant = json.loads((adv / "scoring/quant.json").read_text())
tally = json.loads((adv / "debate/tally-round2.json").read_text())
DIM = {"C": "Completeness", "K": "Correctness", "S": "Structure", "L": "Clarity", "R": "Risk Coverage", "E": "Invariant and Edge Case Coverage"}
NAME = {"A": "Variant A (V1, opus:architect)", "B": "Variant B (V2, sonnet:analyzer)", "C": "Variant C (V3, haiku:backend)"}

# Final verdict of each pass disagreement after re-evaluation with both passes' evidence (comparison prompt of the protocol).
RULINGS = {
    ("C1", "B"): ("NOT MET", "Pass 1 is right: grep of variant 2 finds no statement that it follows IronClaude skill rules R1 to R24, which the seed constraint requires the design to state; pass 2 only shows single-rule citations"),
    ("K1", "A"): ("NOT MET", "Pass 2 is right: variant 1 s12 item 4 says the worktrees row ends 'For a person or a coordinator, never a worker'; HOW-WE-WORK.md line 305 ends 'For a person, never a worker' (checked)"),
    ("L1", "B"): ("MET", "Pass 2 is right on the whole: variant 2 uses no hedged wording and gives exact lines for gates and counts; the open phrase 'config problems that need a ruling' is one loose item, not a pattern"),
    ("L2", "C"): ("NOT MET", "Pass 1 is right: the field table is concrete, but the wave 'Ends when' cells and the test groups name no file, check or fixture, and the seed requires a checkable design"),
}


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
        final[k] = RULINGS[k][0]
assert set(dis) == set(RULINGS), (dis, list(RULINGS))
changed = [k for k in dis if final[k] != p1[k] and final[k] != p2[k]]

sub = {v: {d: sum(1 for k, x in final.items() if k[1] == v and k[0][0] == d and x == "MET") for d in DIM} for v in "ABC"}
qual = {v: sum(sub[v].values()) / 30 for v in "ABC"}
combined = {v: 0.5 * quant[v]["quant"] + 0.5 * qual[v] for v in "ABC"}
rank = sorted("ABC", key=lambda v: -combined[v])
wins = {v: sum(1 for p in tally["points"].values() if p["winner"] == v) for v in "ABC"}
corr = {v: sub[v]["K"] for v in "ABC"}
margin = combined[rank[0]] - combined[rank[1]]
tie = margin < 0.05
base, tb_note = rank[0], "No"
if tie:
    a, b = rank[0], rank[1]
    if wins[a] != wins[b]:
        base = a if wins[a] > wins[b] else b
        tb_note = f"Yes (level 1, debate performance: {a} won {wins[a]} points, {b} won {wins[b]})"
    elif corr[a] != corr[b]:
        base = a if corr[a] > corr[b] else b
        tb_note = "Yes (level 2, correctness criteria)"
    else:
        base, tb_note = min(a, b), "Yes (level 3, input order)"
floor = {v: sub[v]["E"] >= 1 for v in "ABC"}

o = ["Status: complete", "", "# Base Selection", "", "## Quantitative Scoring (50% weight)", "", "Deterministic script `scoring/quant.py` (run twice, identical output; `scoring/quant.md`, `scoring/quant.json`). RC is topic coverage of the seed brief's success criteria, constraints, 12 open questions, 34 gaps and 13 contradictions. All three variants match every topic, so RC saturates at 1.0 and does not separate them (the topic regexes are coarse; the qualitative layer and the debate carry the discrimination). IC counts the contradictions listed in diff-analysis.md (X-001, X-015, X-018 to X-023) against claim words. SR is 1.0 for all three (no hedged wording found). DC and SC are 1.0 (every internal section reference resolves; every variant has 13 sections).", ""]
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
o += ["", "## Position-Bias Mitigation", "", f"Pass 1 evaluated in input order (A, B, C); pass 2 in reverse (C, B, A), by independent agents. Pass 1 totals: " + ", ".join(f"{v}={sum(1 for k, x in p1.items() if k[1] == v and x == 'MET')}" for v in 'ABC') + ". Pass 2 totals: " + ", ".join(f"{v}={sum(1 for k, x in p2.items() if k[1] == v and x == 'MET')}" for v in 'ABC') + f". Disagreements found: {len(dis)} of 90 criterion-variant pairs. Verdicts changed by re-evaluation (neither pass's verdict kept): {len(changed)}.", "",
      "| Criterion | Variant | Pass 1 | Pass 2 | Agreement | Final | Re-evaluation |", "|---|---|---|---|---|---|---|"]
for k in sorted(p1):
    if k in dis:
        o.append(f"| {k[0]} | {k[1]} | {p1[k]} | {p2[k]} | no | {final[k]} | {RULINGS[k][1]} |")
o.append(f"| (86 other pairs) | | | | yes | agreed verdict | none needed |")
o += ["", "## Combined Scoring", "", "| | A | B | C |", "|---|---|---|---|",
      "| quant_score x 0.50 | " + " | ".join(f"{0.5 * quant[v]['quant']:.4f}" for v in "ABC") + " |",
      "| qual_score (met/30) x 0.50 | " + " | ".join(f"{0.5 * qual[v]:.4f} ({sum(sub[v].values())}/30)" for v in "ABC") + " |",
      "| **variant_score** | " + " | ".join(f"**{combined[v]:.4f}**" for v in "ABC") + " |", "",
      f"Ranking: {' > '.join(rank)}. Margin between first and second: {margin * 100:.2f} points ({'inside' if tie else 'outside'} the 5 percent tiebreaker band).",
      f"Tiebreaker applied: {tb_note}. Points won in the debate (round 2 tally, winner by majority): A {wins['A']}, B {wins['B']}, C {wins['C']}, no variant {sum(1 for p in tally['points'].values() if p['winner'] in ('NONE',))}, shared-assumption answers {sum(1 for p in tally['points'].values() if p['winner'] in ('ACCEPT','REJECT','QUALIFY'))}.", ""]
o += [f"## Selected Base: {NAME[base]}", "",
      "### Selection rationale", "",
      f"Variant A leads the combined score ({combined['A']:.4f} against {combined['B']:.4f} for B and {combined['C']:.4f} for C) and wins the tiebreaker on debate performance (71 of 137 points against 41 for B). Its structure is the only one the advocates of B and C accept as dependency-safe (themes before cross-issue analysis, X-001; one writer per run-folder file, X-018 and U-004; every wave's 'Ends when' a named check, C-050). It is the only variant that settles M26 by design (rule 12) and the one with the most gaps designed in; both other advocates conceded the skeleton and asked to take their additions into it.",
      "", "### Strengths to preserve from the base", "",
      "- Wave order and one-writer-per-file discipline; every 'Ends when' a named check; closed reason vocabularies; run-folder state outside every checkout; two files for the team (config) and the run (rulings).",
      "- Config with no literal team, login, organization, repository or branch name; branch roles from the identity file; the 4 waits, 22-check `check map`, apply with read-before-write.",
      "", "### Strengths to incorporate from non-base variants (from the round 2 per-point winners; each is a planned change in the refactoring plan)", ""]
inc = {"B": [], "C": [], "NONE": []}
for i, p in tally["points"].items():
    if p["winner"] in ("B", "C"):
        inc[p["winner"]].append(i)
o += [f"- From Variant B ({len(inc['B'])} points): " + ", ".join(inc["B"]), f"- From Variant C ({len(inc['C'])} points): " + ", ".join(inc["C"]),
      "- Points where no variant is right or the point is not a contest: " + ", ".join(i for i, p in tally["points"].items() if p["winner"] == "NONE"),
      "- Additions the invariant probe requires of the merge (HIGH and MEDIUM UNADDRESSED findings): see `invariant-probe.md`, section 'Recommended additions to the merge'."]
(adv / "base-selection.md").write_text("\n".join(o) + "\n")
(adv / "scoring/combined.json").write_text(json.dumps({"sub": sub, "qual": qual, "combined": combined, "base": base, "margin": margin, "tiebreaker": tb_note, "wins": wins, "floor": floor, "disagreements": [list(k) for k in dis]}, indent=1))
print("\n".join(o[:6]))
print(json.dumps({"qual": qual, "combined": combined, "base": base, "tb": tb_note, "floor": floor, "sub": sub}))
