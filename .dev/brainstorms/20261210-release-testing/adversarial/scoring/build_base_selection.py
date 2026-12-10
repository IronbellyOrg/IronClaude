"""Build adversarial/base-selection.md from scoring/quant.md, scoring/pass1.md and scoring/pass2.md.
Usage (from adversarial/): uv run python -I scoring/build_base_selection.py
The six cells where the passes disagreed are settled in OVERRIDES (decided by the orchestrator after reading both passes and checking the facts)."""
import re

DIMS = ["Completeness", "Correctness", "Structure", "Clarity", "Risk Coverage", "Invariant and Edge Case Coverage"]
VAR = {"V1": 0, "V2": 1, "V3": 2}
# (dimension, criterion number, variant) -> (final verdict, which pass it sides with, reason)
OVERRIDES = {
    ("Correctness", 1, "V3"): ("MET", 1, "A wrong line number on a true statement (test_release_procedure.py:141-151 for a ban that sits at line 52) is a form slip, and the same shared slip on NEVER_AS_WORKER was not counted against any variant. Pass 2 also called release-procedure.md:24 'not a merge line', but line 24 says 'merged as a merge commit'."),
    ("Clarity", 4, "V2"): ("NOT MET", 1, "V2 defines FSM, FTC, FGC, BRM, I354 and the NW/B/S codes, but uses RB5, RB8 and the G gates (G2, G5 to G7) without expanding them, exactly as V1 and V3 do."),
    ("Invariant and Edge Case Coverage", 1, "V3"): ("MET", 2, "V3 reads sub-issues with `--paginate` (maximum size), keeps skipped rows as `n/a`, and accepts an empty `--extra`. It has no nothing-to-promote guard, which goes into the refactor plan."),
    ("Invariant and Edge Case Coverage", 4, "V3"): ("NOT MET", 2, "V3 section 5 never says whether a waived row stays in the applicable weight, so the 0.90 score has no single counting base. V1 states it (D5.2) and V2 states the opposite rule (rule 3)."),
    ("Invariant and Edge Case Coverage", 5, "V2"): ("MET", 2, "V2's blocking rules run before the score (worked case: score 94.4 and still NO_GO), the same kind of evidence that earned V1 a MET. The R11 and R14 rerun gap is a defect for the refactor plan, not a missing look at interactions."),
    ("Invariant and Edge Case Coverage", 5, "V3"): ("MET", 2, "V3's verdict is a conjunction that ignores the score (a 0.99 cannot hide a B3 failure) and a failed row is blocked-by its bug. The closing of that bug when the fix lands on staging (not the default branch) is a defect for the refactor plan."),
}


def parse(path):
    dim, out = None, {}
    for ln in open(path):
        m = re.match(r"^## (.+)", ln)
        if m:
            name = m.group(1).strip()
            dim = next((d for d in DIMS if name.startswith(d.split(" and ")[0]) or name == d), None)
            continue
        if dim and ln.startswith("|"):
            c = [x.strip() for x in ln.strip().strip("|").split("|")]
            if len(c) == 7 and re.match(r"^\d", c[0]):
                n = int(c[0].split()[0])
                for v, k in VAR.items():
                    out[(dim, n, v)] = (c[1 + 2 * k], c[2 + 2 * k], c[0])
    return out


p1, p2 = parse("scoring/pass1.md"), parse("scoring/pass2.md")
assert len(p1) == len(p2) == 90, (len(p1), len(p2))
final, disputes = {}, []
for key in p1:
    v1, v2 = p1[key][0], p2[key][0]
    if v1 == v2:
        final[key] = (v1, p1[key][1])
    else:
        disputes.append(key)
        verdict, side, why = OVERRIDES[key]
        final[key] = (verdict, (p1 if side == 1 else p2)[key][1])
assert set(disputes) == set(OVERRIDES), (set(disputes) ^ set(OVERRIDES))
tot = {v: sum(1 for k, x in final.items() if k[2] == v and x[0] == "MET") for v in VAR}
sub = {(d, v): sum(1 for k, x in final.items() if k[0] == d and k[2] == v and x[0] == "MET") for d in DIMS for v in VAR}
assert tot == {"V1": 27, "V2": 25, "V3": 26}, tot
qual = {v: tot[v] / 30 for v in VAR}
quant = {"V1": 0.987, "V2": 0.995, "V3": 0.985}  # scoring/quant.md (deterministic, run twice, same output)
final_score = {v: 0.5 * quant[v] + 0.5 * qual[v] for v in VAR}
order = sorted(VAR, key=lambda v: -final_score[v])
margin = final_score[order[0]] - final_score[order[1]]
assert order[0] == "V1" and margin < 0.05

names = {"V1": "V1 (opus:architect)", "V2": "V2 (sonnet:analyzer)", "V3": "V3 (haiku:backend)"}
quant_md = open("scoring/quant.md").read().split("\n\n", 1)[1].split("\n\nMethod notes")[0]
o = ["# Base Selection Report", "",
     "Generated on resume from `scoring/quant.py` (deterministic), `scoring/pass1.md` (forward order) and `scoring/pass2.md` (reverse order). Judges were fresh agents that had not seen the debate files.", "",
     "## Quantitative Scoring (50% weight)", "", quant_md, "",
     "Reading: the five metrics are nearly saturated (all three variants carry every requirement, have almost no vague words and resolve their references), so they separate the variants by 0.01 at most. Section coverage rewards V2 for its extra Section 0. The numbers are real but weak evidence; the qualitative layer and the debate carry the decision.", "",
     "## Qualitative Scoring (50% weight): Additive Binary Rubric", ""]
for d in DIMS:
    o += [f"### {d} (5 criteria)", "", "| Criterion | V1 | Evidence | V2 | Evidence | V3 | Evidence |", "|---|---|---|---|---|---|---|"]
    for n in range(1, 6):
        name = p1[(d, n, "V1")][2]
        cells = []
        for v in VAR:
            verdict, ev = final[(d, n, v)]
            mark = " (settled)" if (d, n, v) in OVERRIDES else ""
            cells += [verdict + mark, ev.replace("|", "/")]
        o.append(f"| {name} | " + " | ".join(cells) + " |")
    o.append("| **Subtotal** | **" + f"{sub[(d, 'V1')]}/5** | | **{sub[(d, 'V2')]}/5** | | **{sub[(d, 'V3')]}/5** | |")
    o.append("")
o += ["### Qualitative Summary", "", "| Dimension | V1 | V2 | V3 |", "|---|---|---|---|"]
for d in DIMS:
    o.append(f"| {d} | {sub[(d, 'V1')]}/5 | {sub[(d, 'V2')]}/5 | {sub[(d, 'V3')]}/5 |")
o.append("| **qual_score** | " + " | ".join(f"**{tot[v]}/30 = {qual[v]:.3f}**" for v in VAR) + " |")
o += ["", "### Edge Case Floor Check", "",
      "| Variant | Invariant and Edge Case Coverage | Eligible as base |", "|---|---|---|"]
for v in VAR:
    o.append(f"| {names[v]} | {sub[('Invariant and Edge Case Coverage', v)]}/5 | yes (floor is 1/5) |")
o += ["", "## Position-Bias Mitigation", "",
      "| Criterion | Variant | Pass 1 | Pass 2 | Agreement | Final |", "|---|---|---|---|---|---|"]
for (d, n, v) in sorted(disputes, key=lambda k: (DIMS.index(k[0]), k[1], k[2])):
    o.append(f"| {d} {n} | {v} | {p1[(d, n, v)][0]} | {p2[(d, n, v)][0]} | DISAGREE | {OVERRIDES[(d, n, v)][0]} (sides with pass {OVERRIDES[(d, n, v)][1]}) |")
o += ["", "Re-evaluation notes (the verdict of the re-evaluation is final):", ""]
for (d, n, v) in sorted(disputes, key=lambda k: (DIMS.index(k[0]), k[1], k[2])):
    o.append(f"- {d} {n}, {v}: {OVERRIDES[(d, n, v)][2]}")
o += ["", f"Disagreements re-evaluated: {len(disputes)} of 90 criterion-variant pairs (the two passes agreed on the other 84).",
      f"Final verdicts that differ from pass 1: {sum(1 for k in disputes if OVERRIDES[k][1] == 2)}; from pass 2: {sum(1 for k in disputes if OVERRIDES[k][1] == 1)}.", "",
      "## Combined Scoring", "",
      "| Variant | Quant (x0.50) | Qual (x0.50) | **Final Score** | Debate Tiebreaker |", "|---|---|---|---|---|"]
wins = {"V1": "18 single-variant wins; named in 27 of 29 merge points", "V2": "4 single-variant wins; named in 22 merge points", "V3": "13 single-variant wins; named in 22 merge points"}
for v in VAR:
    o.append(f"| {names[v]} | {0.5 * quant[v]:.4f} | {0.5 * qual[v]:.4f} | **{final_score[v]:.4f}** | {wins[v]} |")
o += ["", f"**Margin**: {margin * 100:.2f} percentage points between V1 and {order[1]} (below the 5% threshold)",
      "**Tiebreaker applied**: Yes, level 1 (debate performance). V1 won 18 points outright against V3's 13 and V2's 4, and its parts were named in 27 of the 29 points that ended in a merge. Levels 2 and 3 were not needed (V1 also has the most correctness criteria met, 5 of 5).", "",
      "## Selected Base: Variant 1 (opus:architect)", "",
      "### Selection Rationale", "",
      "- V1 leads on the combined score (0.9435 against V3 0.9258 and V2 0.9142) and wins the tiebreaker by points won in the debate.",
      "- It is the only variant that keeps inside the brief's own size rule without needing a written exception: 12 files, 3 scripts, SKILL.md at most 127 lines, command at most 100. V2 asks for 14 files and 4 scripts, and V3 asks for scripts of 450, 600 and 450 lines.",
      "- It has the fewest internal contradictions (one, X-008, against four in V2 and two in V3) and the only hand-checked score arithmetic (93.3 recomputed correct).",
      "- All three advocates, after Round 2, moved toward V1's layout on the shape of the skill, the catalogue families and the three-part decision rule (see `debate/votes-final-raw.md`).", "",
      "### Strengths to Preserve from Base", "",
      "1. One re-entrant command with no state file; GitHub is the state (D1.2).",
      "2. The 12-file layout with three scripts, and the size ceilings (D1.3).",
      "3. The catalogue families U, Q, S, M, A with `blocks` hard/yes/no and `when` every/paths columns (section 4).",
      "4. The three-part decision rule with blocking parts evaluated before the score (D5.3), and a per-commit waiver comment (D5.4).",
      "5. Boundaries section in each sub-issue body (D3.3), the `RECORD ok` one-line contract (D8.4), and the Registration list (section 10).", "",
      "### Strengths to Incorporate from Non-Base Variants", "",
      "1. From V3: refusal tokens per promotion step and a `check` that runs before any write, with staging an ancestor of the chosen commit and `allow_merge_commit` read (V3 section 2); `INCOMPLETE` as its own verdict word; `check` reads the live staging head itself; `criteria n/N` equals the checkbox count; the `parent-link` comment on the promotion PR; failed row blocked-by its bug.",
      "2. From V2: the data-limit paragraph (what 3 tags and 1 defect list can and cannot support); row R13 (scan the skill's own evidence for secrets before posting); a waiver cap of 2; head-bound rows always rerun; `UNKNOWN`, never GO, on a read failure; author equals parent author and recompute from row comments.",
      "3. From the fault-finder (Round 2.5): fixes for INV-001, INV-002, INV-007 and INV-016, which the debate did not settle (see `refactor-plan.md`).", ""]
open("base-selection.md", "w").write("\n".join(o))
print("OK totals", tot, "scores", {v: round(final_score[v], 4) for v in VAR}, "margin", round(margin, 4), "disputes", len(disputes))
