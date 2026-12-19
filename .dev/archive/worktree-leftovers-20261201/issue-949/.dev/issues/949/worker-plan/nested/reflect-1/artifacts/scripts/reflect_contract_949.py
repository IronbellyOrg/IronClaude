"""Write reflect's return-contract.yaml (contract 1.9.0 + worker fields) and absolutise the adversarial contracts."""
import glob
import hashlib
import json
import os
import sys

import yaml

REPO = "/home/coder/workspaces/worktrees/IronClaude/issue-949"
os.chdir(REPO)
R = ".dev/issues/949/worker-plan/nested/reflect-1"
RA = f"{REPO}/{R}"
ADVD = f"{RA}/nested/adversarial-1"
PKG = f"{REPO}/.dev/tasks/to-do/TASK-WF-designReport-20261130-195848"
num = json.load(open(f"{R}/artifacts/report-numbers.json"))
snap = yaml.safe_load(open(f"{R}/artifacts/input-snapshot.yaml"))
sha = {os.path.basename(f["path"]): f["sha256"] for f in snap["file_list"]}


def absify(obj):
    if isinstance(obj, str) and obj.startswith(".dev/"):
        return f"{REPO}/{obj}"
    if isinstance(obj, list):
        return [absify(x) for x in obj]
    if isinstance(obj, dict):
        return {k: absify(v) for k, v in obj.items()}
    return obj


# adversarial contracts: absolute paths
for p in (f"{ADVD}/adversarial/return-contract.yaml", f"{ADVD}/adversarial/merged-verdict.yaml"):
    d = yaml.safe_load(open(p))
    if p.endswith("return-contract.yaml"):
        d["return_contract"] = absify(d["return_contract"])
    else:
        d["source_cards"] = absify(d["source_cards"])
        d["merged_output_path"] = absify(d["merged_output_path"])
    yaml.safe_dump(d, open(p, "w"), sort_keys=False, allow_unicode=True, width=200)

wp = f"{ADVD}/return-contract.yaml"
txt = open(wp).read()
txt = txt.replace(" .dev/", f" {REPO}/.dev/").replace("--compare .dev/", f"--compare {REPO}/.dev/")
txt = txt.replace(",.dev/", f",{REPO}/.dev/").replace("--output .dev/", f"--output {REPO}/.dev/")
open(wp, "w").write(txt)

# files written by this reflect run (everything under the run dir except the report and this contract)
files = sorted(
    p for p in glob.glob(f"{R}/**/*", recursive=True)
    if os.path.isfile(p) and not p.endswith("/REPORT.md") and not p.endswith("reflect-1/return-contract.yaml")
)
artifacts = [f"{REPO}/{p}" for p in files]

cmd = (
    f"/sc:reflect --mode pre --spec {PKG}/source.md --tasklist {PKG}/TASK-WF-designReport-20261130-195848.md "
    f"--unattended --output {RA}/"
)
c = {
    "worker_contract_version": "1",
    "worker_status": "partial",
    "command": cmd,
    "report_path": f"{RA}/REPORT.md",
    "artifacts": artifacts,
    "contract_version": "1.9.0",
    "status": "partial",
    "mode": "pre",
    "tier_reached": 2,
    "audit_log_path": f"{RA}/audit.log",
    "confidence_calibrated": 0.76,
    "escalation_rule_matched": 4,
    "onboarding_ran": False,
    "coverage_pct": None,
    "coverage_pct_union": num["coverage_pct_union"],
    "coverage_undefined": False,
    "coverage_degraded": "parsed-sparse",
    "unmapped_requirements": [],
    "unmapped_requirements_union": num["unmapped_union"],
    "best_practice_grade": 3,
    "implementation_coverage_pct": None,
    "missing_implementations": [],
    "hierarchy_slice_path": None,
    "hierarchy_coverage_pct": None,
    "deviation_register_path": None,
    "grounding_gaps_path": None,
    "input_sha256": {"tasklist": sha["TASK-WF-designReport-20261130-195848.md"], "spec": sha["source.md"]},
    "input_tree_sha256": snap["input_tree_sha256"],
    "input_tree_file_count": snap["file_count"],
    "input_tree_snapshot_path": f"{RA}/artifacts/input-snapshot.yaml",
    "input_drift_detected": False,
    "input_drift_diff": None,
    "citations_total": num["total"],
    "citations_revalidated": num["revalidated"],
    "citations_dropped": len(num["dropped"]),
    "citations_dropped_extrapolated": num["extrapolated"],
    "citations_inferred": 5,
    "citation_budget_policy": "sampled",
    "evidence_validator_ran": True,
    "citation_revalidation_at_promotion": False,
    "reviewer_cards": [f"{RA}/reviewer-cards/reviewer-{i}-card.md" for i in (1, 2, 3)],
    "adversarial_artifacts_dir": f"{ADVD}/adversarial",
    "adversarial_convergence_score": 0.9032,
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
    "finding_counts": num["counts"],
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
yaml.safe_dump(c, open(f"{R}/return-contract.yaml", "w"), sort_keys=False, allow_unicode=True, width=200)
print(len(artifacts), "artifacts;", c["finding_counts"])
sys.exit(0)
