"""Deterministic quantitative layer (scoring-protocol A.1) for two reviewer cards. Usage: quant.py <artifacts-dir>"""
import json
import re
import sys
from pathlib import Path

A = Path(sys.argv[1])
VAGUE = re.compile(r"\b(appropriate|as needed|properly|adequate|should consider|might|various|etc\.|best practices|industry standard)\b", re.I)
SOURCE_REQS = [f"F{i}" for i in range(1, 13)]  # the 12 Tier 1 findings both reviewers were told to grade
out = {}
texts = {}
for n in (1, 2):
    t = (A / f"variant-{n}-original.md").read_text()
    texts[n] = t
    # RC: Tier 1 findings answered by a verdict row
    answered = set(re.findall(r"\{id: (F\d+),", t)) | set(re.findall(r"^\s*- id: (F\d+)\s*$", t, re.M))
    rc = len([r for r in SOURCE_REQS if r in answered]) / len(SOURCE_REQS)
    # IC: claims = findings + verdict rows; contradictions counted by the orchestrator (0 found, see notes)
    claims = len(re.findall(r"^\s*- id: R\d-\d+", t, re.M)) + len(re.findall(r"\{id: F\d+,", t)) + len(re.findall(r"^\s*- id: F\d+\s*$", t, re.M))
    contradictions = 0
    ic = 1 - contradictions / claims
    # SR
    concrete = len(re.findall(r"`[^`]+`", t)) + len(re.findall(r"\bTask \d+\b", t)) + len(re.findall(r"line_start", t))
    vague = len(VAGUE.findall(t))
    sr = concrete / (concrete + vague)
    # DC: internal finding-id references that resolve to a defined id
    defined = set(re.findall(r"\bid: (R\d-\d+)", t)) | answered
    refs = [r for r in re.findall(r"\b(R\d-\d+|F\d+)\b", t)]
    internal = [r for r in refs]
    resolved = [r for r in internal if r in defined]
    dc = len(resolved) / len(internal) if internal else 1.0
    # SC: top-level keys
    keys = re.findall(r"^([a-z_0-9]+):", t, re.M)
    out[n] = dict(RC=rc, IC=ic, SR=sr, DC=dc, sections=len(keys), claims=claims, concrete=concrete, vague=vague, refs=len(internal), resolved=len(resolved))
mx = max(v["sections"] for v in out.values())
for n, v in out.items():
    v["SC"] = v["sections"] / mx
    v["quant_score"] = round(0.30 * v["RC"] + 0.25 * v["IC"] + 0.15 * v["SR"] + 0.15 * v["DC"] + 0.15 * v["SC"], 6)
(A / "quant.json").write_text(json.dumps(out, indent=1) + "\n")
print(json.dumps(out, indent=1))
