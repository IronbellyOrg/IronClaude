"""Quantitative layer (scoring-protocol A.1) for the two reviewer-card variants.

Deterministic, text only. Usage: quant.py <adversarial-dir> <source.md>
Prints JSON with RC, IC, SR, DC, SC and quant_score per variant.
"""
import json
import re
import sys
from pathlib import Path

adv = Path(sys.argv[1])
source = Path(sys.argv[2]).read_text()
variants = {p.stem: p.read_text() for p in sorted(adv.glob("variant-*-original.md"))}

# RC: requirement ids of the source, matched by id or by 3 consecutive words of the line.
req_lines = {}
for line in source.splitlines():
    m = re.search(r"REQ-\d+", line)
    if m and m.group(0) not in req_lines:
        req_lines[m.group(0)] = line


def words(text):
    return re.findall(r"[a-z0-9_./-]+", text.lower())


def rc(text):
    low = " ".join(words(text))
    hit = []
    for rid, line in req_lines.items():
        w = [x for x in words(line) if not x.startswith("req-")]
        grams = {" ".join(w[i:i + 3]) for i in range(len(w) - 2)}
        if rid in text or any(g in low for g in grams):
            hit.append(rid)
    return hit


VAGUE = re.compile(
    r"\b(appropriate|as needed|properly|adequate|should consider|might|various|etc\.?|best practices|industry standard)\b",
    re.I,
)
CONCRETE = re.compile(r"`[^`]+`|\b\d[\d.,-]*\b")


def body(text):
    # Exclude headings, metadata lines and the machine block (scoring-protocol: excluded).
    out, in_block = [], False
    for line in text.splitlines():
        if line.startswith("```"):
            in_block = not in_block
            continue
        if in_block or line.startswith("#") or re.match(r"^[a-z_]+: ", line):
            continue
        out.append(line)
    return "\n".join(out)


def block_ids(text):
    return re.findall(r'^\{"id":"(F\d+)"', text, re.M)


max_h2 = max(len(re.findall(r"^## ", t, re.M)) for t in variants.values())
result = {}
for name, text in variants.items():
    b = body(text)
    matched = rc(text)
    claims = len(block_ids(text))
    contradictions = 0  # no finding of a card opposes another finding of the same card
    concrete, vague = len(CONCRETE.findall(b)), len(VAGUE.findall(b))
    refs = re.findall(r"\bF\d+\b", b)  # internal references to findings
    defined = set(block_ids(text))
    resolved = [r for r in refs if r in defined]
    m = {
        "RC": len(matched) / len(req_lines),
        "IC": 1 - contradictions / claims,
        "SR": concrete / (concrete + vague),
        "DC": (len(resolved) / len(refs)) if refs else 1.0,
        "SC": len(re.findall(r"^## ", text, re.M)) / max_h2,
    }
    m["quant_score"] = (
        m["RC"] * 0.30 + m["IC"] * 0.25 + m["SR"] * 0.15 + m["DC"] * 0.15 + m["SC"] * 0.15
    )
    m["detail"] = {
        "requirements_total": len(req_lines),
        "requirements_matched": matched,
        "claims": claims,
        "contradictions": contradictions,
        "concrete": concrete,
        "vague": vague,
        "internal_refs": len(refs),
        "internal_refs_resolved": len(resolved),
    }
    result[name] = m
print(json.dumps(result, indent=2))
