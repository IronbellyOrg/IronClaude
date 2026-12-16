"""Deterministic quantitative layer (scoring-protocol A.1) for two review cards.

Usage: uv run --no-project --no-sync python -I quant_metrics.py <t1-card.md> <variant-1> <variant-2>
Prints JSON. Requirements are the 15 quote-pinned INF rows of the Tier 1 coverage matrix
(source.md has no formal requirement ids, so the quoted spans stand in for them).
Contradiction counts come from Step 1 (diff-analysis.md), as A.1 IC step 1-3 allow.
"""

import json
import re
import sys
from pathlib import Path

VAGUE = ["appropriate", "as needed", "properly", "adequate", "should consider", "might",
         "various", "etc.", "best practices", "industry standard"]
INTRA_CONTRADICTIONS = {"variant-1": 0, "variant-2": 1}  # diff-analysis.md S-004 note


def tokens(text):
    return re.findall(r"[a-z0-9]+", text.lower())


def requirements(t1):
    rows = re.findall(r'^\| (INF-\d{3}) \| "(.+?)" \|', t1, re.M)
    assert len(rows) == 15, rows
    return rows


def parts(card):
    body, _, rest = card.partition("## Findings block")
    block = re.search(r"```findings-v2\n(.*?)```", rest, re.S).group(1)
    findings = [json.loads(line) for line in block.splitlines() if line.strip()]
    calib = re.search(r"per_finding: \{(.*?)\}", rest).group(1)
    return body, findings, re.findall(r"(F\d+):", calib)


def metrics(card, reqs, name, max_h2):
    body, findings, calib_ids = parts(card)
    ids = {f["id"] for f in findings}
    seq = " " + " ".join(tokens(card)) + " "
    matched = []
    for rid, quote in reqs:
        q = tokens(quote)
        windows = (" " + " ".join(q[i:i + 3]) + " " for i in range(len(q) - 2))
        if rid in card or any(w in seq for w in windows):
            matched.append(rid)
    rc = len(matched) / len(reqs)
    bullets = [line for line in body.splitlines() if re.match(r"\s*(- |\d+ )", line)]
    claims = len(findings) + len(bullets) + 2  # + header model line + self-report line
    ic = 1 - INTRA_CONTRADICTIONS[name] / claims
    units = [f["claim"] for f in findings] + bullets
    concrete = sum(bool(re.search(r"\d|`|#\d|\.\w{2,4}\b", u)) for u in units)
    vague = sum(any(v in u.lower() for v in VAGUE) for u in units)
    sr = concrete / (concrete + vague)
    refs = [r for line in body.splitlines() if "Tier 1" not in line
            for r in re.findall(r"\b(F\d+)\b", line)] + calib_ids
    rows = re.findall(r"\brow (\d+)\b", body)
    numbered = len(re.findall(r"^\s*- \d+ ", body, re.M))
    resolved = sum(r in ids for r in refs) + sum(int(r) <= numbered for r in rows)
    dc = resolved / (len(refs) + len(rows))
    sc = len(re.findall(r"^\s*## ", card, re.M)) / max_h2
    quant = rc * 0.30 + ic * 0.25 + sr * 0.15 + dc * 0.15 + sc * 0.15
    return {"RC": rc, "RC_matched": matched, "IC": ic, "IC_claims": claims,
            "IC_contradictions": INTRA_CONTRADICTIONS[name], "SR": sr,
            "SR_concrete": concrete, "SR_vague": vague, "SR_units": len(units),
            "DC": dc, "DC_refs": len(refs) + len(rows), "DC_resolved": resolved,
            "SC": sc, "quant_score": quant}


def main():
    t1, v1, v2 = (Path(p).read_text(encoding="utf-8") for p in sys.argv[1:4])
    reqs = requirements(t1)
    max_h2 = max(len(re.findall(r"^\s*## ", v, re.M)) for v in (v1, v2))
    out = {name: metrics(text, reqs, name, max_h2)
           for name, text in (("variant-1", v1), ("variant-2", v2))}
    for m in out.values():  # self-check: every metric and the total stay in [0, 1]
        assert all(0 <= m[k] <= 1 for k in ("RC", "IC", "SR", "DC", "SC", "quant_score")), m
    print(json.dumps(out, indent=2))


if __name__ == "__main__":
    main()
