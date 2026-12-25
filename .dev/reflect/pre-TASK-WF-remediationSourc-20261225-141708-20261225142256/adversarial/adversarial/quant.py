"""Quantitative layer for the two variants (deterministic, text only)."""
import json
import re
import sys
from pathlib import Path

d = Path(sys.argv[1])
REQS = [f"REQ-18530{n:02d}" for n in range(1, 11)]
VAGUE = r"\b(appropriate|as needed|properly|adequate|should consider|might|various|etc\.?|best practices|industry standard)\b"
out = {}
texts = {n: (d / f"variant-{n}-original.md").read_text() for n in (1, 2)}
h2 = {n: len(re.findall(r"^## ", t, re.M)) for n, t in texts.items()}
for n, t in texts.items():
    body = "\n".join(ln for ln in t.splitlines() if not re.match(r"^(#|persona:|model|reviewer_model)", ln))
    rc = sum(r in t for r in REQS) / len(REQS)
    concrete = len(re.findall(r"\b\d[\d,.:-]*\b", body))
    vague = len(re.findall(VAGUE, body, re.I))
    sr = concrete / (concrete + vague) if concrete + vague else 0.0
    ids = set(re.findall(r'"id":"(F\d)"', t))
    refs = set(re.findall(r"\bF\d\b", body))
    dc = len(refs & ids) / len(refs) if refs else 1.0
    ic = 1.0  # contradictions inside one card: none found by the Step 1 scan (diff-analysis.md lists only a cross-card one)
    sc = h2[n] / max(h2.values())
    q = rc * 0.30 + ic * 0.25 + sr * 0.15 + dc * 0.15 + sc * 0.15
    out[n] = dict(RC=rc, IC=ic, SR=round(sr, 6), DC=dc, SC=sc, concrete=concrete, vague=vague, h2=h2[n], quant_score=q)
print(json.dumps(out, indent=1))
