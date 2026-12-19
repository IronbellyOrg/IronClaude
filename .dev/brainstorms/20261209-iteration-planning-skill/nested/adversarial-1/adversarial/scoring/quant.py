"""Quantitative layer of base selection (RC, IC, SR, DC, SC), deterministic.

Usage: uv run --no-project python quant.py <adversarial-dir>
Writes <adversarial-dir>/scoring/quant.md and quant.json. Two runs on the same input give identical output.
Adapted from the quant.py of the 20261114 brainstorm run. The source has no formal requirement IDs, so RC
uses topic matching against the seed brief's success criteria, its 12 open questions, the 34 gaps (M1 to M34)
and the 13 contradictions, as the protocol allows.
"""
import json
import re
import sys
from pathlib import Path

adv = Path(sys.argv[1])
out_dir = adv / "scoring"
files = {"A": adv / "variant-1-opus-architect.md", "B": adv / "variant-2-sonnet-analyzer.md", "C": adv / "variant-3-haiku-backend.md"}

REQS = {
    "SC1 skill name and command": r"/sc:iteration-plan",
    "SC1 where it lives": r"src/superclaude/skills/sc-iteration-plan-protocol",
    "SC1 how it is invoked (flags)": r"--resume",
    "SC1 wave table with Ends when": r"Ends when",
    "SC1 scripts named": r"scripts?/|\bverb\b",
    "SC1 templates named": r"Status: incomplete",
    "SC1 config schema (closed keys)": r"closed (key|set)|closed keys",
    "SC1 gates": r"[Gg]ate",
    "SC1 outputs and read-back": r"read[- ]back",
    "SC3 error codes": r"E-ITER",
    "SC3 result block": r"iteration_plan_return|result block|return block",
    "SC3 test list with negative tests": r"negative (test|witness)|paired negative|fails on the old",
    "constraint: IC rules R1 to R24": r"R1 to R24|IC R\d+",
    "constraint: modeled on newest IC skills": r"sc-coordinator-protocol|coordinator structure|coordinator's",
    "constraint: closeout split script decides, model judges": r"sc-closeout-protocol|closeout",
    "constraint: never a worker": r"[Nn]ever a worker|never-as-worker",
    "constraint: DECISION NEEDED line": r"DECISION NEEDED:",
    "constraint: fork rule --repo": r"--repo|names that repository|explicitly name",
    "constraint: no literal branch names": r"(?is)literal.{0,160}branch name|no branch name|branch name.{0,80}(config|identity)",
    "constraint: identity file": r"identity file|identity-file",
    "constraint: owner approval before writes": r"approv",
    "constraint: closed issues skipped": r"closed",
    "constraint: hand edits survive rebuild": r"hand edit|human edit|[Aa]mendment",
    "constraint: resumable on-disk record": r"--resume|resum",
    "constraint: tests ship with the skill": r"(?i)tests/skills|test file|tests ship",
    "constraint: no hard-coded /home paths": r"(?i)hard-?cod|installed path|checkout source path|dual.surface",
    "Q1 name and command shape": r"(?im)\bQ1\b|^\W*1[.)]\s+\W*(skill )?(name|command)",
    "Q2 weights or tiers": r"[Ww]eight",
    "Q3 capacity and rule 12": r"[Cc]apacity",
    "Q4 decisions step": r"[Dd]ecisions (step|agent)",
    "Q5 cross-issue pass": r"[Cc]ross-issue",
    "Q6 worker kinds": r"rf-analyst|analyst and independent QA|worker kinds",
    "Q7 write scope": r"ClickUp",
    "Q8 branch roles": r"branch role|branch-role|role words",
    "Q9 publication home": r"publication|handoff_home",
    "Q10 contradictions settled": r"[Uu]mbrella",
    "Q11 model pin": r"model pin|tier 1a|model policy",
    "Q12 size and driver": r"127",
}
for n in range(1, 35):
    REQS[f"gap M{n}"] = rf"\bM{n}\b"
for n in range(1, 14):
    REQS[f"contradiction {n}"] = ("C", n)

# IC: intra-variant contradictions and cross-variant impossibilities taken from diff-analysis.md rows
# X-001 (V2 and V3 order), X-015 (V2 and V3 timed ladder without the tools), X-018 to X-020 (V2),
# X-021 and X-022 (V3), X-023 (V1). Counts are of those rows per variant.
CONTRA = {
    "A": ["X-023 four waits against the wave 4 review-cap wait"],
    "B": ["X-001 relations before buckets", "X-015 timed ladder without monitor tool", "X-018 questions.tsv two writers", "X-019 overrides.tsv two writers", "X-020 result block last against DECISION NEEDED last"],
    "C": ["X-001 cross-issue before buckets", "X-015 timed ladder without monitor tool", "X-021 fixed time zone in a team-agnostic skill", "X-022 bucket judgment with no template"],
}
CLAIM_RX = r"\b(must|never|refuses?|stops?|exits?|fails?|only|at most|exactly)\b"

CONCRETE = [
    r"\b\d+(\.\d+)?\s?(ms|KB|MB|%|h|s|min|minutes|seconds|lines|files)\b",
    r"\b[\w./-]+\.(py|sh|json|md|jsonl|tsv):\d+",
    r"\bE-ITER-[A-Z-]+\b",
    r"\bG\d+\b",
    r"\bM\d{1,2}\b",
]
VAGUE = [r"as appropriate", r"as needed", r"\bproperly\b", r"\badequate", r"should consider", r"\bmight\b", r"\bvarious\b", r"\betc\.", r"best practices?", r"\bprobably\b", r"\bsomewhat\b"]


def count(patterns, text):
    return sum(len(re.findall(p, text, flags=re.I | re.M)) for p in patterns)


res = {}
sec_counts = {}
for v, p in files.items():
    sec_counts[v] = len(re.findall(r"^## ", p.read_text(), flags=re.M))
mx = max(sec_counts.values())
for v, p in files.items():
    t = p.read_text()
    sec11 = re.search(r"^## 11\..*?(?=^## 12\.)", t, flags=re.M | re.S)
    sec11 = sec11.group(0) if sec11 else ""
    mk = re.search(r"(?im)^\**\s*(11\.2|the 13 contradictions|contradictions numbered)", sec11)
    ctab = sec11[mk.start():] if mk else sec11
    def hit(k, rx):
        if isinstance(rx, tuple):
            return re.search(rf"(?m)^\|\s*(?:C|X)?{rx[1]}\b", ctab) is not None
        return re.search(rx, t, flags=re.M) is not None
    matched = [k for k, rx in REQS.items() if hit(k, rx)]
    rc = len(matched) / len(REQS)
    claims = len(re.findall(CLAIM_RX, t, flags=re.I))
    ic = 1 - len(CONTRA[v]) / claims
    conc, vag = count(CONCRETE, t), count(VAGUE, t)
    sr = conc / (conc + vag)
    heads = set(re.findall(r"^## (\d+)\.", t, flags=re.M))
    # internal references only: "section N" not preceded by a source key (PR, P, IC, SB, CC, ID, dA..dH, H, R, E, digest)
    sec_refs = set()
    for m in re.finditer(r"\bsections?\s(\d{1,2})\b", t, flags=re.I):
        before = t[max(0, m.start() - 10):m.start()]
        if re.search(r"(\bPR|\bP|\bIC|\bSB|\bCC|\bID|\bd[A-H]|\bH|\bR|\bE|digest|PA|PB|SA)\s*$", before):
            continue
        sec_refs.add(m.group(1))
    total_refs = len(sec_refs)
    resolved = len(sec_refs & heads)
    dc = resolved / total_refs if total_refs else 1.0
    sc = sec_counts[v] / mx
    q = 0.30 * rc + 0.25 * ic + 0.15 * sr + 0.15 * dc + 0.15 * sc
    res[v] = dict(RC=rc, IC=ic, SR=sr, DC=dc, SC=sc, quant=q, rc_missing=[k for k in REQS if k not in matched], contradictions=CONTRA[v], claims=claims, concrete=conc, vague=vag, refs=total_refs, resolved=resolved, sections=sec_counts[v], bytes=len(t.encode()))

lines = ["# Quantitative scoring (50% weight), deterministic", "", "| Metric | Weight | Variant A (V1 opus architect) | Variant B (V2 sonnet analyzer) | Variant C (V3 haiku backend) |", "|---|---|---|---|---|"]
for k, w, d in [("requirement_coverage", 0.30, "RC"), ("internal_consistency", 0.25, "IC"), ("specificity_ratio", 0.15, "SR"), ("dependency_completeness", 0.15, "DC"), ("section_coverage", 0.15, "SC")]:
    lines.append(f"| {k} | {w:.2f} | " + " | ".join(f"{res[v][d]:.4f}" for v in "ABC") + " |")
lines.append("| **quant_score** | | " + " | ".join(f"**{res[v]['quant']:.4f}**" for v in "ABC") + " |")
lines += ["", "## Detail", ""]
for v in "ABC":
    r = res[v]
    lines.append(f"- {v}: RC {len(REQS) - len(r['rc_missing'])}/{len(REQS)} topics matched (missing: {r['rc_missing'] or 'none'}); IC {len(r['contradictions'])} contradictions over {r['claims']} claim words: {r['contradictions']}; SR concrete {r['concrete']} vs vague {r['vague']}; DC resolved {r['resolved']}/{r['refs']} section references; SC {r['sections']} H2 sections (max {mx}); {r['bytes']} bytes.")
out_dir.mkdir(exist_ok=True)
(out_dir / "quant.md").write_text("\n".join(lines) + "\n")
(out_dir / "quant.json").write_text(json.dumps(res, indent=1))
print("\n".join(lines[:9]))
