"""Deterministic quantitative layer (scoring-protocol A.1) for the two reviewer cards.

Standard library only. Reads variant-N-original.md beside this folder, writes quant-scores.json.
Run twice: the output must be identical (determinism check in the caller).
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

BASE = Path(__file__).resolve().parents[1]
VARIANTS = ["variant-1", "variant-2"]

# Source requirements: what the reviewer brief (reviewer-briefs/reviewer-N.md) asks of a card.
# An item matches when ANY of its phrase patterns appears (case-insensitive).
REQUIREMENTS = {
    "R1 audits the plan against the spec for concrete defects": [
        r"\bplan:\d+",
        r"\bTask \d+\b.*\b(says|requires|asks)\b",
    ],
    "R2 cites repo or plan facts with file and line": [
        r"\w+\.(py|md|json):\d+",
        r"`[\w/\.\-]+\.(py|md):\d+",
    ],
    "R3 ends with a fenced findings-v2 block": [r"```findings-v2"],
    "R4 grades by consequence (blocking, MAJOR, MINOR)": [
        r"\bblocking\b",
        r"\bMAJOR\b",
        r"\bMINOR\b",
    ],
    "R5 states what was and was not checked": [
        r"not checked",
        r"what i checked",
        r"what held up",
        r"ran no shell",
    ],
    "R6 gives a recommendation naming a target": [
        r"## Recommendations",
        r"recommend",
        r"the plan should",
        r"needs to",
    ],
    "R7 verifies repo claims by reading the files": [
        r"\bRead\b",
        r"re-?read",
        r"\bchecked\b",
        r"verified",
    ],
    "R8 reviews coverage of the spec by the plan or matrix": [
        r"coverage",
        r"REQ-\d+",
        r"all five",
    ],
    "R9 closes with a reviewer_model_self_report line": [r"reviewer_model_self_report"],
}

VAGUE = [
    r"\bappropriate\b",
    r"\bas needed\b",
    r"\bproperly\b",
    r"\badequate\b",
    r"\bshould consider\b",
    r"\bmight\b",
    r"\bvarious\b",
    r"\betc\.",
    r"\bbest practices?\b",
    r"\bindustry standard\b",
]
CONCRETE = [r"\d", r"`[^`]+`", r"\w+\.(py|md|sh)\b", r":\d+"]

# Intra-variant contradictions found by the Step 1 scan (diff-analysis.md): X-003 sits inside variant-1
# (it says the T1 card's line numbers do not match, then uses the same numbers); X-004 sits inside variant-2
# (table grades MEDIUM, findings block grades MAJOR with blocking true).
INTRA_CONTRADICTIONS = {"variant-1": 1, "variant-2": 1}


def body_lines(text: str) -> list[str]:
    out = []
    for line in text.splitlines():
        s = line.strip()
        if not s or s.startswith("#") or s.startswith("---") or s.startswith("<!--"):
            continue
        out.append(s)
    return out


def metrics(name: str, text: str, max_sections: int) -> dict:
    lines = body_lines(text)
    matched = [
        k
        for k, pats in REQUIREMENTS.items()
        if any(re.search(p, text, re.I | re.S) for p in pats)
    ]
    rc = len(matched) / len(REQUIREMENTS)

    claims = [
        ln for ln in lines if re.search(r"`|\d", ln)
    ]  # scorable claims: lines with a checkable token
    ic = 1 - INTRA_CONTRADICTIONS[name] / max(1, len(claims))

    concrete = sum(1 for ln in lines if any(re.search(p, ln) for p in CONCRETE))
    vague = sum(1 for ln in lines if any(re.search(p, ln, re.I) for p in VAGUE))
    sr = concrete / (concrete + vague) if concrete + vague else 1.0

    headings = {
        m.group(1).strip().lower() for m in re.finditer(r"^#{2,6}\s+(.+)$", text, re.M)
    }
    refs = re.findall(r"\((?:see|See) ([^)]+)\)|\bsee ([A-Z][A-Za-z ]+)", text)
    names = [(a or b).strip().rstrip(".").lower() for a, b in refs]
    resolved = [n for n in names if any(n == h or n in h or h in n for h in headings)]
    dc = (
        len(resolved) / len(names) if names else 1.0
    )  # vacuous when no internal reference exists

    sections = len(re.findall(r"^##\s+", text, re.M))
    sc = sections / max_sections

    quant = rc * 0.30 + ic * 0.25 + sr * 0.15 + dc * 0.15 + sc * 0.15
    return {
        "RC": round(rc, 6),
        "RC_matched": matched,
        "IC": round(ic, 6),
        "claims": len(claims),
        "SR": round(sr, 6),
        "concrete_lines": concrete,
        "vague_lines": vague,
        "DC": round(dc, 6),
        "internal_refs": len(names),
        "internal_refs_resolved": len(resolved),
        "SC": round(sc, 6),
        "sections": sections,
        "quant_score": round(quant, 6),
    }


def main() -> int:
    texts = {
        v: (BASE / f"{v}-original.md").read_text(encoding="utf-8") for v in VARIANTS
    }
    max_sections = max(len(re.findall(r"^##\s+", t, re.M)) for t in texts.values())
    result = {v: metrics(v, t, max_sections) for v, t in texts.items()}
    (BASE / "quant-scores.json").write_text(
        json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8"
    )
    print(json.dumps({v: result[v]["quant_score"] for v in VARIANTS}))
    return 0


if __name__ == "__main__":
    sys.exit(main())
