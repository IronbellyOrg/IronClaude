"""Quantitative layer of base selection (scoring-protocol A.1). Deterministic: same input, same output.
Usage (from the adversarial/ folder): uv run python -I scoring/quant.py
Writes scoring/quant.md.

Choices where the protocol leaves room (the source has no formal requirement ids, so RC uses topic matching):
- RC: 10 source requirements taken from the brief (the seven items, the boundary with post-release, the
  Deliberately-left-out list, the Coder item). A requirement is matched when at least 2 of its keywords appear in the variant.
- IC: contradictions = diff-analysis rows X-nnn marked `intra`, attributed to the variant named in the row (hand list below,
  checked against the rows); claims = non-heading lines that contain a digit or a must/never/refuse/only/always/exactly word.
- SR: concrete = numbers + backticked tokens; vague = the protocol's vague words.
- DC: references = `D<n>.<n>` ids, `Decision <n>[.<n>]` ids, and section references (`s<N>`, `section <N>`); resolved = a definition or heading exists.
- SC: H2 count / max H2 count.
"""
import re

VARIANTS = {"V1": "variant-1-architect.md", "V2": "variant-2-analyzer.md", "V3": "variant-3-backend.md"}
INTRA = {"V1": ["X-008"], "V2": ["X-002", "X-003", "X-007", "X-008"], "V3": ["X-005", "X-006"]}
REQS = {
    "R1 promote a commit from daily to staging": ["promot", "match-head-commit", "merge commit"],
    "R2 parent issue and one sub-issue per test": ["sub-issue", "parent", "--parent"],
    "R3 test catalogue as a table in a template file": ["catalogue", "templates/catalogue", "table"],
    "R4 scorecard, pass mark, never-waivable checks (issue 429)": ["scorecard", "pass mark", "waive"],
    "R5 fix loop and which tests rerun": ["fix loop", "rerun", "flow back"],
    "R6 Coder test template pinned to a staging commit": ["coder", "pin", "template"],
    "R7 Release Candidate Record that release reads": ["release candidate record", "record", "go or no-go"],
    "R8 closing issue 429's gate": ["429", "closeout", "closes"],
    "R9 boundary with post-release (D and E guides)": ["post-release", "hand-test", "guide"],
    "R10 Deliberately left out list": ["deliberately left out", "left out", "cut"],
}
VAGUE = ["appropriate", "as needed", "properly", "adequate", "should consider", "might", "various", "etc.", "best practices", "industry standard"]
CLAIM = re.compile(r"\d|\b(must|never|refuse|refuses|only|always|exactly)\b", re.I)

res = {}
for v, fn in VARIANTS.items():
    text = open(fn).read()
    low = text.lower()
    lines = text.splitlines()
    body = [l for l in lines if l.strip() and not l.startswith("#") and not re.match(r"^\|[-| ]+\|$", l.strip())]
    rc_hit = [k for k, kws in REQS.items() if sum(1 for w in kws if w.lower() in low) >= 2]
    rc = len(rc_hit) / len(REQS)
    claims = sum(1 for l in body if CLAIM.search(l))
    ic = 1 - len(INTRA[v]) / claims
    num = len(re.findall(r"\b\d+(?:\.\d+)?\b", "\n".join(body)))
    ent = len(re.findall(r"`[^`\n]+`", "\n".join(body)))
    vague = sum(low.count(w) for w in VAGUE)
    sr = (num + ent) / (num + ent + vague)
    h2 = re.findall(r"^## (\d+)\.", text, re.M)
    h2n = len(re.findall(r"^## ", text, re.M))
    d_def = set(re.findall(r"\*\*D(\d+\.\d+)\b", text))
    d_ref = re.findall(r"\bD(\d+\.\d+)\b", text)
    dec_def = set(re.findall(r"\*\*Decision (\d+(?:\.\d+)?)", text)) | set(re.findall(r"^Decision (\d+(?:\.\d+)?)\b", text, re.M))
    dec_ref = re.findall(r"\bDecision (\d+(?:\.\d+)?)", text)
    sec_ref = re.findall(r"\bs(\d+)\b|\bsection (\d+)\b", text)
    sec_ref = [a or b for a, b in sec_ref]
    resolved = sum(1 for r in d_ref if r in d_def) + sum(1 for r in dec_ref if r in dec_def) + sum(1 for r in sec_ref if r in h2)
    total_refs = len(d_ref) + len(dec_ref) + len(sec_ref)
    dc = resolved / total_refs if total_refs else 1.0
    res[v] = dict(rc=rc, rc_n=f"{len(rc_hit)}/{len(REQS)}", ic=ic, ic_n=f"{len(INTRA[v])} contradictions / {claims} claims",
                  sr=sr, sr_n=f"{num + ent} concrete ({num} numbers, {ent} backticked) / {vague} vague", dc=dc, dc_n=f"{resolved}/{total_refs} refs",
                  h2n=h2n)
mx = max(r["h2n"] for r in res.values())
for v, r in res.items():
    r["sc"] = r["h2n"] / mx
    r["sc_n"] = f"{r['h2n']}/{mx} H2"
    r["q"] = 0.30 * r["rc"] + 0.25 * r["ic"] + 0.15 * r["sr"] + 0.15 * r["dc"] + 0.15 * r["sc"]

out = ["# Quantitative scoring (50% weight), computed by scoring/quant.py", "",
       "| Metric | Weight | V1 (opus:architect) | V2 (sonnet:analyzer) | V3 (haiku:backend) |", "|---|---|---|---|---|"]
for key, name, w in (("rc", "requirement_coverage", 0.30), ("ic", "internal_consistency", 0.25), ("sr", "specificity_ratio", 0.15),
                      ("dc", "dependency_completeness", 0.15), ("sc", "section_coverage", 0.15)):
    out.append(f"| {name} | {w:.2f} | " + " | ".join(f"{res[v][key]:.3f} ({res[v][key + '_n']})" for v in VARIANTS) + " |")
out.append("| **quant_score** | | " + " | ".join(f"**{res[v]['q']:.3f}**" for v in VARIANTS) + " |")
out += ["", "Method notes are in the docstring of `scoring/quant.py`. The intra-variant contradiction list is X-008 (V1), X-002, X-003, X-007, X-008 (V2), X-005, X-006 (V3), from `diff-analysis.md`.", ""]
open("scoring/quant.md", "w").write("\n".join(out))
print("\n".join(out))
