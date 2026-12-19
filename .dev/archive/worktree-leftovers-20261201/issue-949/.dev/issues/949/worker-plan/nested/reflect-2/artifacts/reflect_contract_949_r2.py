"""Write the reflect-2 return-contract.yaml (contract 1.9.0 + worker fields)."""
import os
import sys

import yaml

TOP = "/home/coder/workspaces/worktrees/IronClaude/issue-949"
R2 = f"{TOP}/.dev/issues/949/worker-plan/nested/reflect-2"
PKG = f"{TOP}/.dev/tasks/to-do/TASK-WF-designReport-20261130-204955"
ID = "TASK-WF-designReport-20261130-204955"

arts = []
for d, _, fs in os.walk(R2):
    for f in fs:
        p = os.path.join(d, f)
        if p != f"{R2}/return-contract.yaml":
            arts.append(p)
arts.sort()

c = {
    "worker_contract_version": "1",
    "worker_status": "partial",
    "command": f"/sc:reflect --mode pre --spec {PKG}/source.md --tasklist {PKG}/{ID}.md --unattended --output {R2}/",
    "report_path": f"{R2}/REPORT.md",
    "artifacts": arts,
    "contract_version": "1.9.0",
    "status": "partial",
    "mode": "pre",
    "tier_reached": 2,
    "audit_log_path": f"{R2}/audit.log",
    "confidence_calibrated": 0.84,
    "escalation_rule_matched": 4,
    "onboarding_ran": False,
    "coverage_pct": None,
    "coverage_pct_union": 0.7973,
    "coverage_undefined": False,
    "coverage_degraded": "parsed-sparse",
    "unmapped_requirements": [],
    "unmapped_requirements_union": [
        "INF-003", "INF-008", "INF-022", "INF-023", "INF-028", "INF-029", "INF-031", "INF-033",
        "INF-038", "INF-039", "INF-056", "INF-061", "INF-065", "INF-066", "INF-068",
    ],
    "best_practice_grade": 3,
    "implementation_coverage_pct": None,
    "missing_implementations": [],
    "input_sha256": {
        "tasklist": "86d70193c70c6ee45128b3096c3407c5534221e8e26c9eced04fd7788cad2298",
        "spec": "95322cc6366a6db9d7e8e9b7845445f9feb31674c3be134409f51b91c2097c3c",
    },
    "input_tree_sha256": "218c5dd184249eb9fcbea9770288d743d0bb0f897e2509bf75ce4ca5492e3c0e",
    "input_tree_file_count": 2,
    "input_tree_snapshot_path": f"{R2}/artifacts/input-snapshot.yaml",
    "input_drift_detected": False,
    "input_drift_diff": None,
    "citations_total": 41,
    "citations_revalidated": 41,
    "citations_dropped": 1,
    "citations_dropped_extrapolated": 1,
    "citations_inferred": 1,
    "citation_budget_policy": "full",
    "evidence_validator_ran": True,
    "citation_revalidation_at_promotion": False,
    "reviewer_cards": [f"{R2}/reviewer-cards/reviewer-{i}-card.md" for i in (1, 2, 3)],
    "adversarial_artifacts_dir": f"{R2}/nested/adversarial-1/adversarial",
    "adversarial_convergence_score": 1.0,
    "adversarial_unavailable": False,
    "merge_method": "adversarial",
    "t2_model_class_diversity": "full",
    "t2_vendor_diversity": "single",
    "t2_effective_diversity": "model-only",
    "calibrator_diversity": "degraded",
    "remediation_offered": False,
    "remediation_accepted": None,
    "task_file_path": None,
    "remediation_task_path": None,
    "remediation_plan_path": None,
    "handoff_memory_key": None,
    "finding_counts": {"blocking": 7, "label_high": 0, "medium": 7, "note": 2},
    "cannot_validate_without_user_input": False,
    "regression_present": False,
    "unauthorized_deviation_present": False,
    "blocked_by_low_confidence": False,
    "spec_is_wrong": False,
    "user_decision_required": False,
    "needs_human_decision": False,
    "budget_forced_tier_downgrade": False,
    "budget_forced_stop": False,
    "budget_check_skipped": True,
    "forced_tier": None,
    "promotion_action": "not-applicable",
    "promotion_gate_passed": None,
}
with open(f"{R2}/return-contract.yaml", "w", encoding="utf-8") as f:
    yaml.safe_dump(c, f, sort_keys=False, allow_unicode=True, width=250)
print(len(arts))
sys.exit(0)
