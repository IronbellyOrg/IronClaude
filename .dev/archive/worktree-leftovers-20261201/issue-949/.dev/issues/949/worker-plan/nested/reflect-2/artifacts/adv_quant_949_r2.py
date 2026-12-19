"""Deterministic quantitative layer for the issue-949 reviewer-card comparison (no LLM judgment)."""
import json
import re
import sys

ADV = ".dev/issues/949/worker-plan/nested/reflect-2/nested/adversarial-1/adversarial"
# Requirement coverage: of the 18 content points C-001..C-018 in diff-analysis.md, how many the card raised.
RAISED = {
    1: ["C-001", "C-002", "C-003", "C-004", "C-005", "C-009", "C-010", "C-011", "C-012", "C-013", "C-017", "C-018"],
    2: ["C-001", "C-002", "C-003", "C-004", "C-005", "C-006", "C-007", "C-008", "C-009", "C-010", "C-011", "C-012", "C-013", "C-014", "C-018"],
    3: ["C-001", "C-002", "C-003", "C-004", "C-005", "C-006", "C-008", "C-009", "C-010", "C-011", "C-012", "C-013", "C-014", "C-015", "C-016", "C-017", "C-018"],
}
TOTAL_POINTS = 18
# Intra-card contradictions found in diff-analysis.md (X-006 only: V1 summary vs table).
CONTRADICTIONS = {1: 1, 2: 0, 3: 0}
VAGUE = re.compile(r"\b(appropriate|as needed|properly|adequate|should consider|might|various|etc\.|best practices)\b", re.I)

texts = {k: open(f"{ADV}/variant-{k}-original.md", encoding="utf-8").read() for k in (1, 2, 3)}
out = {}
max_sections = max(len(re.findall(r"(?m)^## ", t)) for t in texts.values())
for k, t in texts.items():
    body = "\n".join(l for l in t.splitlines() if not l.startswith("#"))
    concrete = len(re.findall(r"`[^`]+`", body)) + len(re.findall(r"\b\d+(?:\.\d+)?\b", body))
    vague = len(VAGUE.findall(body))
    rows = [l for l in t.splitlines() if re.match(rf"\| R{k}-F\d+ ", l)]
    claims = len(rows)
    defined = {re.match(rf"\| (R{k}-F\d+) ", l).group(1) for l in rows}
    refs = re.findall(rf"\bR{k}-F\d+\b", body)
    resolved = sum(1 for r in refs if r in defined)
    rc = len(RAISED[k]) / TOTAL_POINTS
    ic = 1 - CONTRADICTIONS[k] / claims if claims else 1.0
    sr = concrete / (concrete + vague) if concrete + vague else 0.0
    dc = resolved / len(refs) if refs else 1.0
    sc = len(re.findall(r"(?m)^## ", t)) / max_sections
    quant = 0.30 * rc + 0.25 * ic + 0.15 * sr + 0.15 * dc + 0.15 * sc
    out[k] = {
        "RC": round(rc, 4), "IC": round(ic, 4), "SR": round(sr, 4), "DC": round(dc, 4), "SC": round(sc, 4),
        "quant_score": round(quant, 4), "claims": claims, "concrete": concrete, "vague": vague,
        "refs": len(refs), "resolved": resolved, "raised": len(RAISED[k]),
    }
print(json.dumps(out, indent=2))
sys.exit(0)
