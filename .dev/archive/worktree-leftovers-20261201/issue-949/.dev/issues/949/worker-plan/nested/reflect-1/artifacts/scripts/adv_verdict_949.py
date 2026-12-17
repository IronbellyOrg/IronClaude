"""Write merged-verdict.yaml and the adversarial return contracts from on-disk artifacts (copy, never invent)."""
import re
import sys

import yaml

ROOT = ".dev/issues/949/worker-plan/nested/reflect-1"
ADVD = f"{ROOT}/nested/adversarial-1"
ADV = f"{ADVD}/adversarial"

rows = []
for line in open(f"{ADVD}/merged-review-card.md", encoding="utf-8"):
    if re.match(r"\| (M-F\d+|\(not a defect\)) ", line):
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        rows.append({"id": cells[0], "claim": cells[1][:240], "evidence": cells[2][:200], "grade": cells[3]})


def klass(g):
    g = g.lower()
    if g.startswith("blocking"):
        return "blocking"
    if g.startswith("medium"):
        return "medium"
    if g.startswith("note"):
        return "note"
    return "not-a-defect"


counts = {"blocking": 0, "medium": 0, "note": 0, "not-a-defect": 0}
for r in rows:
    r["class"] = klass(r["grade"])
    counts[r["class"]] += 1

verdict = {
    "merge_method": "adversarial",
    "verdict": "FAIL",
    "verdict_basis": f"{counts['blocking']} Blocking findings (any Blocking finding fails a review)",
    "convergence_score": 0.9032,
    "convergence_basis": "28 of 31 diff points agreed by at least 2 of 3 advocates (18 content, 7 contradiction, 3 shared-assumption); 3 structural points adjudicated by the judge as form-only",
    "base_variant": "V3 (reviewer-3 refactorer card; sonnet-class advocate)",
    "combined_scores": {"V1": 0.7677, "V2": 0.8667, "V3": 0.8667},
    "tiebreaker": "level 1, debate performance: points won V3 11, V2 6, V1 4",
    "source_cards": [
        f"{ROOT}/reviewer-cards/reviewer-1-card.md",
        f"{ROOT}/reviewer-cards/reviewer-2-card.md",
        f"{ROOT}/reviewer-cards/reviewer-3-card.md",
    ],
    "card_calibrated_confidence": {"reviewer-1": 0.71, "reviewer-2": 0.78, "reviewer-3": 0.78},
    "judge_identity": "unknown",
    "judge_class_collision": "unknown",
    "invariant_adjudication": "judge-only: 5 HIGH unaddressed probe items were adjudicated by the orchestrator against read plan and source lines, with no advocate round",
    "finding_counts_merged": counts,
    "merged_output_path": f"{ADVD}/merged-review-card.md",
    "findings": rows,
}
with open(f"{ADV}/merged-verdict.yaml", "w", encoding="utf-8") as f:
    yaml.safe_dump(verdict, f, sort_keys=False, allow_unicode=True, width=200)

own = {
    "return_contract": {
        "merged_output_path": f"{ADVD}/merged-review-card.md",
        "convergence_score": 0.9032,
        "artifacts_dir": ADV,
        "status": "partial",
        "base_variant": "V3 (reviewer-3 refactorer card)",
        "unresolved_conflicts": 3,
        "fallback_mode": False,
        "failure_stage": None,
        "invocation_method": "skill-direct",
        "unaddressed_invariants": [
            {"id": "INV-001", "category": "state_variables", "assumption": "A handoff reaches settled, so rule L stops blocking later claims", "severity": "HIGH", "adjudicated_as": "Medium (M-F10)"},
            {"id": "INV-002", "category": "state_variables", "assumption": "Creating the intent before the progress update does not make a later refusal fatal", "severity": "HIGH", "adjudicated_as": "Medium (M-F12)"},
            {"id": "INV-003", "category": "collection_boundaries", "assumption": "A Wave 7 failure can be recorded as outcome failed", "severity": "HIGH", "adjudicated_as": "Medium (M-F13)"},
        ],
        "partial_reason": "invariant gate cleared by judge adjudication instead of a further debate round; 3 structural diff points had no advocate position",
    }
}
with open(f"{ADV}/return-contract.yaml", "w", encoding="utf-8") as f:
    yaml.safe_dump(own, f, sort_keys=False, allow_unicode=True, width=200)

print(counts, len(rows))
sys.exit(0)
