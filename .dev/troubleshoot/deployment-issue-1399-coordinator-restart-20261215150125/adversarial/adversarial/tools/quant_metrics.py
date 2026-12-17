"""Deterministic quantitative layer (scoring-protocol A.1) for the three issue-1399 fix proposals.

Standard library only. Reads variant-N-original.md beside this folder, writes quant-scores.json.
Run twice: the output must be identical (determinism check in the caller).
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

BASE = Path(__file__).resolve().parents[1]
VARIANTS = ["variant-1", "variant-2", "variant-3"]

# Source requirements: owner's wanted behaviour and acceptance (issue-summary.md REQ-1399001..005).
# Each item matches when ANY of its phrase patterns appears (case-insensitive).
REQUIREMENTS = {
    "R1 previous COORD session resumed": [
        r"\bresum",
        r"previous (coordinator|session)",
        r"standing session",
    ],
    "R2 no new session when one exists": [
        r"no new session",
        r"never launch",
        r"creates? nothing",
        r"create nothing",
        r"launch nothing",
        r"never `?create`?",
    ],
    "R3 at most one automatic creation, then re-use": [
        r"at most (once|one)",
        r"limit of 1",
        r"limit is 1",
        r"re-?use",
        r"only once",
    ],
    "R4 coordinator owns ALL worktrees under the Run": [
        r"\bowned\b",
        r"ownership",
        r"under (the|one) run",
        r"all worktrees",
    ],
    "R5 consolidated at restart": [r"consolidat"],
    "R6 acceptance session 2471fb62": [r"2471fb62"],
    "R7 Coder issues 516, 531, 552 closed together on one branch": [
        r"\b516\b.*\b531\b.*\b552\b",
        r"close coder",
    ],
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

# Intra-variant contradictions found by the Step 1 scan (diff-analysis.md X-NNN list): none sits inside one
# variant's own text, so each count is 0 (cross-variant conflicts X-001..X-003 are not intra-variant).
INTRA_CONTRADICTIONS = {"variant-1": 0, "variant-2": 0, "variant-3": 0}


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
