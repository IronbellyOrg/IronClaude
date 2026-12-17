"""Write merged-verdict.yaml and the adversarial return contract for reflect-2 from on-disk artifacts."""
import re
import sys

import yaml

ROOT = ".dev/issues/949/worker-plan/nested/reflect-2"
ABS = "/home/coder/workspaces/worktrees/IronClaude/issue-949/" + ROOT
ADVD = f"{ROOT}/nested/adversarial-1"
ADV = f"{ADVD}/adversarial"

rows = []
for line in open(f"{ADVD}/merged-review-card.md", encoding="utf-8"):
    if re.match(r"\| (M-F\d+|\(not a defect\)) ", line):
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        rows.append({"id": cells[0], "claim": cells[1][:240], "evidence": cells[2][:200], "grade": cells[3]})


def klass(g):
    g = g.lower()
    for k in ("blocking", "medium", "note"):
        if g.startswith(k):
            return k
    return "not-a-defect"


counts = {"blocking": 0, "medium": 0, "note": 0, "not-a-defect": 0}
for r in rows:
    r["class"] = klass(r["grade"])
    counts[r["class"]] += 1

verdict = {
    "merge_method": "adversarial",
    "verdict": "FAIL",
    "verdict_basis": f"{counts['blocking']} Blocking findings (any Blocking finding fails a review)",
    "convergence_score": 1.0,
    "convergence_basis": "24 of 24 diff points (18 content, 7 contradictions folded into them) carry a joint disposition after Round 2; C-014 and C-015 rest on one advocate plus one verifying read each",
    "base_variant": "V2 (reviewer-2 qa card; haiku-class advocate)",
    "combined_scores": {"V1": 0.7854, "V2": 0.9079, "V3": 0.9062},
    "tiebreaker": "level 1, debate performance: points won V2 7, V3 6, V1 3",
    "source_cards": [
        f"{ABS}/reviewer-cards/reviewer-1-card.md",
        f"{ABS}/reviewer-cards/reviewer-2-card.md",
        f"{ABS}/reviewer-cards/reviewer-3-card.md",
    ],
    "card_calibrated_confidence": {"reviewer-1": 0.83, "reviewer-2": 0.84, "reviewer-3": 0.85},
    "judge_identity": "unknown",
    "judge_class_collision": "unknown",
    "invariant_adjudication": "no HIGH unaddressed probe item (see invariant-probe.md)",
    "finding_counts_merged": counts,
    "merged_output_path": f"{ABS}/nested/adversarial-1/merged-review-card.md",
    "findings": rows,
}
with open(f"{ADV}/merged-verdict.yaml", "w", encoding="utf-8") as f:
    yaml.safe_dump(verdict, f, sort_keys=False, allow_unicode=True, width=200)

own = {
    "return_contract": {
        "merged_output_path": f"{ABS}/nested/adversarial-1/merged-review-card.md",
        "convergence_score": 1.0,
        "artifacts_dir": f"{ABS}/nested/adversarial-1/adversarial",
        "status": "success",
        "base_variant": "V2 (reviewer-2 qa card)",
        "unresolved_conflicts": 0,
        "fallback_mode": False,
        "failure_stage": None,
        "invocation_method": "skill-direct",
        "unaddressed_invariants": [],
    }
}
with open(f"{ADV}/return-contract.yaml", "w", encoding="utf-8") as f:
    yaml.safe_dump(own, f, sort_keys=False, allow_unicode=True, width=200)

print(counts, len(rows))
sys.exit(0)
