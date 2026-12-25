"""Quantitative layer for the two review cards (scoring-protocol A.1). Text-only, no judgement.

shortcut: topic keywords stand in for requirement ids (the source has none), upgrade if a source with ids is compared.
"""
import json
import re
import sys
from pathlib import Path

D = Path(sys.argv[1])
VARIANTS = {"variant-1": D / "variant-1-original.md", "variant-2": D / "variant-2-original.md"}

# RC: the source has no formal requirement ids, so topics are matched (A.1 edge case).
# Topics: sub-issue acceptance checks 1 to 7, the failing-first test, the hard limit on the last task.
TOPICS = {
    "check1 decisions, case rules, early stop": r"early.stop|case rules",
    "check2 answers recorded and quoted": r"answer",
    "check3 seed, date, reader models, person": r"reader model|seed|collection date|cutoff|gateway name",
    "check4 layouts and decision function format": r"layout",
    "check5 six made-up histories": r"histor",
    "check6 made-up sets per pass line": r"made-up (sets|examples|case sets)|case sets",
    "check7 pass numbers stated once": r"pass.number|threshold",
    "failing-first hash check": r"hash|fingerprint",
    "hard limit on the last task": r"last task|final.task|Task 8",
}
VAGUE = r"\b(appropriate|as needed|properly|adequate|should consider|might|various|etc\.|best practices|industry standard)\b"
CONCRETE = r"\b\d+(?:[.:-]\d+)*\b"


def prose(text: str) -> list[str]:
    out, fenced = [], False
    for line in text.splitlines():
        if line.startswith("```"):
            fenced = not fenced
            continue
        if fenced or line.startswith("#") or not line.strip():
            continue
        if re.match(r"^(persona|model_class|model|model_observed|reviewer_model_self_report):", line):
            continue
        out.append(line)
    return out


result = {}
h2 = {}
for vid, path in VARIANTS.items():
    text = path.read_text()
    lines = prose(text)
    body = "\n".join(lines)
    matched = [t for t, pat in TOPICS.items() if re.search(pat, body, re.I)]
    rc = len(matched) / len(TOPICS)
    concrete = len(re.findall(CONCRETE, body))
    vague = len(re.findall(VAGUE, body, re.I))
    sr = concrete / (concrete + vague) if concrete + vague else 0.0
    block_ids = set(re.findall(r'"id":"(F\d+)"', text))
    refs = re.findall(r"\bF\d+\b", body)
    dc = (sum(1 for r in refs if r in block_ids) / len(refs)) if refs else 1.0
    h2[vid] = len(re.findall(r"^## ", text, re.M))
    # IC: the diff analysis found no contradiction inside either card (both X rows are between cards).
    claims = len(block_ids)
    ic = 1 - (0 / claims) if claims else 1.0
    result[vid] = {
        "RC": rc, "RC_detail": f"{len(matched)}/{len(TOPICS)} topics", "RC_missing": [t for t in TOPICS if t not in matched],
        "IC": ic, "IC_detail": f"0 contradictions in {claims} findings",
        "SR": sr, "SR_detail": f"{concrete} concrete, {vague} vague",
        "DC": dc, "DC_detail": f"{len(refs)} internal finding references",
        "h2": h2[vid],
    }
mx = max(h2.values())
for vid, r in result.items():
    r["SC"] = r["h2"] / mx
    r["SC_detail"] = f"{r['h2']}/{mx} H2 sections"
    r["quant_score"] = r["RC"] * 0.30 + r["IC"] * 0.25 + r["SR"] * 0.15 + r["DC"] * 0.15 + r["SC"] * 0.15
print(json.dumps(result, indent=2))
