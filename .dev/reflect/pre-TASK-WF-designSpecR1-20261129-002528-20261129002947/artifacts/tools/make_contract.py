"""Write return-contract.yaml and metrics.json of the second review from the first run's files.

Every key that differs is replaced by a line below; everything else (the 1.9.0 field set) is kept.
Run: uv run python make_contract.py
"""
import json
import re

R1 = ".dev/reflect/pre-TASK-WF-designSpec-20261128-231131-20261128231644"
R2 = ".dev/reflect/pre-TASK-WF-designSpecR1-20261129-002528-20261129002947"
ROOT = "/home/coder/workspaces/worktrees/IronClaude/issue-721/"

text = open(f"{R1}/return-contract.yaml", encoding="utf-8").read()
text = text.replace(R1.split("/")[-1], R2.split("/")[-1])

unmapped = json.load(open(f"{R2}/artifacts/coverage-matrix.json"))["summary"]["unmapped_requirements_union"]

SUB = {
    "status": 'partial                       # 3 of 60 citations dropped by the evidence validator (all re-read); the review itself is complete',
    "confidence_calibrated": '0.87           # mean of the two blind-calibrated Tier 2 cards (0.86, 0.88); Tier 1 card 0.72',
    "coverage_pct_union": '0.5802            # 47 of 81 inferred rows matched; 35 of the 81 belong to deferred phases P1 to P3 (P0: 38 of 46, 0.8261)',
    "unmapped_requirements_union": json.dumps(unmapped),
    "grounding_gaps_path": 'null             # the three dropped citations are recorded in REPORT.md under Grounding Gaps; no unclassifiable finding',
    "input_sha256": '{tasklist: 936702e3037161af6c412f698681472fb74aa74577e2625be5e5ea5c8bf2e417, spec: ddf011a6c45f641fbf8899ee2d9ef651a1a1d0afb7cef03efeea58c03e408f6f}',
    "input_tree_sha256": '056c12e86cbc88d854e7e0f330f93330ea5e3f3b2e930a5bca27f98d3a35ea1f',
    "citations_total": '60',
    "citations_revalidated": '60',
    "citations_dropped": '3',
    "citations_dropped_extrapolated": '3',
    "adversarial_convergence_score": '0.9565    # diff-point agreement 22 of 23; convergence gate BLOCKED_BY_INVARIANTS (3 HIGH unaddressed)',
    "finding_counts": '{blocking: 5, label_high: 3, medium: 6, note: 2}',
}
for key, val in SUB.items():
    text, n = re.subn(rf"(?m)^{key}:.*$", f"{key}: {val}", text)
    assert n == 1, key
for key, val in {
    "completed_at": "2026-11-29T01:20:00Z",
    "memory_hits": "2",
    "memory_misses": "0",
    "invariant_probe": "{total: 13, unaddressed: 12, high_unaddressed: 3, medium_unaddressed: 9}",
}.items():
    text, n = re.subn(rf"(?m)^(\s+){key}:.*$", rf"\g<1>{key}: {val}", text)
    assert n == 1, key
open(f"{R2}/return-contract.yaml", "w", encoding="utf-8").write(text)

m = json.load(open(f"{R1}/metrics.json"))
m["run_id"] = "20261129002947-preTASKWFdesignSpecR1"
m["calibration"].update(calibrated_confidence_initial=0.72, calibrated_confidence_final=0.87, calibration_delta=0.15)
m["evidence_validator"].update(citations_total=60, citations_revalidated=60, citations_dropped=3,
                               citations_dropped_extrapolated=3, drop_rate=0.05)
m["adversarial"]["convergence_score"] = 0.9565
json.dump(m, open(f"{R2}/metrics.json", "w"), separators=(",", ":"))
print("ok")
