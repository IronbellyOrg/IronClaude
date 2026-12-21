"""Wave 5 finalisation: REPORT.md, return-contract.yaml, metrics.json, last-pass memory, runs.jsonl.
Values are copied from run artifacts; the two timestamps are real date readings taken during the run."""
import datetime
import json
import pathlib
import re

import yaml

ROOT = pathlib.Path("/home/coder/workspaces/worktrees/IronClaude/issue-1153")
O = ROOT / ".dev/reflect/pre-remediationSourc-20261220234450"
R = ".dev/reflect/pre-remediationSourc-20261220234450"
PKG = ".dev/tasks/to-do/TASK-WF-remediationSourc-20261220-234135"
now = datetime.datetime.now(datetime.timezone.utc)
STARTED = datetime.datetime(2026, 12, 20, 23, 46, 23, tzinfo=datetime.timezone.utc)  # first `date -u` reading of the run
wall_ms = int((now - STARTED).total_seconds() * 1000)
cm = (O / "artifacts/coverage-matrix.yaml").read_text()
tree = re.search(r"input_tree_sha256: (\w+)", cm).group(1)
tl_sha = re.search(r"tasklist_sha256: (\w+)", cm).group(1)
sp_sha = re.search(r"spec_sha256: (\w+)", cm).group(1)
snap_count = int(re.search(r"file_count: (\d+)", (O / "artifacts/input-snapshot.yaml").read_text()).group(1))
mv = yaml.safe_load((O / "adversarial/merged-verdict.yaml").read_text())
counts = {"blocking": 0, "label_high": 0, "medium": 0, "note": 0}
for f in mv["merged_findings"]:
    counts[f["grade"]] += 1
unm_p = ["REQ-1153001", "REQ-1153002"]
unm_u = re.search(r"unmapped_requirements_union: (\[.*\])", cm).group(1)
unm_u = [x.strip(" '") for x in unm_u.strip("[]").split(",")]
CONF = 0.73  # mean of the two calibrated reviewer cards (0.75, 0.71)

header = {
    "contract_version": "1.9.0", "status": "success", "mode": "pre", "tier_reached": 2, "confidence_calibrated": CONF,
    "citations_total": 90, "citations_revalidated": 90, "citations_dropped": 0, "citations_inferred": 0,
    "citation_budget_policy": "full_reread", "coverage_degraded": "parsed-sparse",
}
draft = (O / "REPORT.md.draft").read_text()
head, tail = draft.split("## Recommendations", 1)
footer = """## Validator notes

The evidence validator re-read all 90 citations (every one, although the total is above 20 and policy would allow sampling) and dropped none. A zero-drop pass on a report of this size is an audit flag, not a clean signal (`zero-drop-flag: true` in audit.log). Four citations were kept with a note:

- M4: `tests/pr_submit/test_conflict_sync_protocol.py:724-746` scans only the fenced lines of conflict-mechanical.md and conflict-intent.md, so the first-word failure is real for Task 4 and cannot occur for Task 3's inline SKILL.md prose; recommendation R-004 for Task 3 is harmless but not test-driven. The placement bound "after line 176 and before line 185" is looser than the plan's "before the Every step 10 failure paragraph at line 179".
- M5: `tests/skills/test_worker_contract.py:5229` supports the stale-key side; the missing-key side is lines 3299-3306.
- M9: `tests/pr_submit/test_merge_guard_scenarios.py:127-130` is a precedent for JSON parsing in the driver, not a read of the fake gh output.

## Inferred-claim audit

- `citations_inferred: 0`
- Inferred-fraction: `0 / 90` = 0.00

"""
body = head + footer + "## Recommendations" + tail
report = "```yaml\n" + yaml.safe_dump(header, sort_keys=False) + "```\n\n" + body
(O / "REPORT.md").write_text(report)

contract = {
    "contract_version": "1.9.0", "status": "success", "mode": "pre", "tier_reached": 2,
    "report_path": str(O / "REPORT.md"), "audit_log_path": str(O / "audit.log"),
    "confidence_calibrated": CONF, "escalation_rule_matched": 4, "onboarding_ran": False,
    "coverage_pct": 0.0, "coverage_pct_union": 0.6522, "coverage_undefined": False, "coverage_degraded": "parsed-sparse",
    "unmapped_requirements": unm_p, "unmapped_requirements_union": unm_u,
    "best_practice_grade": None, "implementation_coverage_pct": None, "missing_implementations": [],
    "hierarchy_slice_path": None, "hierarchy_coverage_pct": None,
    "tasklist_completion_pct": None, "deviation_count_by_class": {"authorized": 0, "necessary": 0, "drift": 0, "regression": 0},
    "deviation_register_path": None, "grounding_gaps_path": None, "third_party_api_verified": False,
    "verification_ran": False, "verification_invocations": 0, "verification_failures": 0, "verification_regressions_detected": 0,
    "verification_skip_reason": None,
    "input_sha256": {"tasklist": tl_sha, "spec": sp_sha}, "input_tree_sha256": tree, "input_tree_file_count": snap_count,
    "input_tree_snapshot_path": str(O / "artifacts/input-snapshot.yaml"), "input_drift_detected": False, "input_drift_diff": None,
    "citations_total": 90, "citations_revalidated": 90, "citations_dropped": 0, "citations_dropped_extrapolated": 0, "citations_inferred": 0,
    "citation_budget_policy": "full_reread", "evidence_validator_ran": True, "citation_revalidation_at_promotion": False,
    "reviewer_cards": [str(O / "reviewer-cards/reviewer-1-card.yaml"), str(O / "reviewer-cards/reviewer-2-card.yaml")],
    "reviewer_briefs_materialized": 2,
    "adversarial_artifacts_dir": str(O / "adversarial/adversarial"), "adversarial_convergence_score": 0.8,
    "adversarial_unavailable": False, "merge_method": "adversarial",
    "t2_model_class_diversity": "degraded", "t2_vendor_diversity": "single", "t2_effective_diversity": "model-only",
    "calibrator_diversity": "full",
    "remediation_offered": False, "remediation_accepted": None, "task_file_path": None, "remediation_task_path": None,
    "remediation_plan_path": None, "handoff_memory_key": None, "finding_counts": counts,
    "cannot_validate_without_user_input": False, "regression_present": False, "unauthorized_deviation_present": False,
    "blocked_by_low_confidence": False, "spec_is_wrong": False, "user_decision_required": False, "needs_human_decision": False,
    "per_task_verdicts": [], "interaction_effects_scanned": False, "interaction_effects_findings": 0,
    "budget_forced_tier_downgrade": False, "budget_forced_stop": False, "budget_check_skipped": True, "forced_tier": None,
    "promotion_action": "not-applicable", "promotion_adapter": None, "promotion_source": None, "promotion_destination": None,
    "promotion_log_path": None, "promotion_gate_passed": None, "promotion_skip_reason": None, "promotion_fail_reason": None,
    "promotion_override_used": None, "promotion_rollback_command": None, "promotion_checkpoint_path": None,
    "promotion_cross_fs": False, "promotion_pending": False,
    "telemetry": {
        "wave_durations_ms": None, "token_usage": None, "wall_clock_ms": wall_ms,
        "started_at": STARTED.strftime("%Y-%m-%dT%H:%M:%SZ"), "finished_at": now.strftime("%Y-%m-%dT%H:%M:%SZ"),
        "reviewer_models": ["claude-sonnet-5-5", "claude-haiku-5-5"], "reviewer_personas": ["analyzer", "qa"],
        "reviewer_vendors": ["anthropic", "anthropic"], "degraded_components": [], "fallback_path": None,
        "executor_class_source": "unknown", "executor_class_resolved": False, "executor_exclusion_degraded": False,
        "memory_hits": 0, "memory_misses": 2, "memory_retention_actions": 0,
        "memory_persist_failed": "partial: last-pass written to the untracked .superclaude store; the tracked docs/memory/reflect deviation-patterns file was not written because it would add an unrelated file to the issue 1153 pull request",
        "verify_blocked": False, "verify_blocked_reason": None, "verify_timeout_hit": False, "verify_flaky_suspected": False,
        "handoff_memory_written": False, "handoff_payload_size_bytes": 0, "handoff_persist_failed": False,
        "type_hierarchy_invoked": False, "summarize_changes_invoked": False, "references_extended_info_used": False,
        "zero_drop_flag": True,
        "t2_engine_requested": "panel", "t2_engine_effective": "panel", "panel_fallback_reason": None, "t2_floor_unmet": False,
        "identity_source": "requested-pinned", "identity_mismatch_suspected": True,
        "judge_identity": "unknown", "judge_class_collision": "unknown", "debate_skipped_similar": False,
        "cluster_agreement": None, "calibration_coverage": "8/8", "anchor_replaced": False,
        "manifest_path": str(O / "panel/manifest.json"), "reviewers_requested": 3, "reviewers_resolved": 2, "reviewers_complete": 2,
        "panel_shortfall_2_of_3": False, "findings_block_compliance_rate": 1.0,
        "adversarial_status": "partial", "convergence_status": "BLOCKED_BY_INVARIANTS",
        "unaddressed_invariants": ["INV-001", "INV-007"], "reviewer_isolation": "disabled",
    },
}
(O / "return-contract.yaml").write_text(yaml.safe_dump(contract, sort_keys=False, width=200, allow_unicode=True))

metrics = {
    "metrics_schema_version": "1.0", "run_id": "reflect-pre-remediationSourc-20261220234450", "skill": "sc-reflect", "skill_version": "1.9.0",
    "mode": "pre", "tier_reached": 2, "status": "success", "wave_durations_ms": None, "wall_clock_ms": wall_ms, "token_usage": None,
    "calibration": {"calibrator_diversity": "full", "calibrated_confidence_initial": 0.62, "calibrated_confidence_final": CONF, "calibration_delta": round(CONF - 0.62, 2)},
    "ensemble": {"t2_model_class_diversity": "degraded", "t2_vendor_diversity": "single", "t2_effective_diversity": "model-only", "reviewer_count": 2,
                 "executor_class_resolved": False, "executor_exclusion_degraded": False},
    "evidence_validator": {"ran": True, "citations_total": 90, "citations_revalidated": 90, "citations_dropped": 0, "citations_dropped_extrapolated": 0,
                           "drop_rate": 0.0, "budget_policy": "full_reread"},
    "deviation_counts": {"authorized": 0, "necessary": 0, "drift": 0, "regression": 0, "total": 0},
    "adversarial": {"convergence_score": 0.8, "merge_method": "adversarial", "adversarial_unavailable": False, "fallback_path": None},
    "promotion": {"action": "not-applicable", "gate_conditions_passed": 0, "gate_conditions_total": 9, "cross_fs": False},
    "degraded_components": [], "input_drift_detected": False, "needs_human_decision": False,
}
(O / "metrics.json").write_text(json.dumps(metrics, indent=1))

# best-effort cross-run summary line
runs = ROOT / ".dev/reflect/runs.jsonl"
line = {"run_id": metrics["run_id"], "timestamp": now.strftime("%Y-%m-%dT%H:%M:%SZ"), "skill_version": "1.9.0", "mode": "pre", "tier_reached": 2, "status": "success",
        "wall_clock_ms": wall_ms, "token_usage_total": None, "calibration_delta": metrics["calibration"]["calibration_delta"], "convergence_score": 0.8,
        "evidence_validator_drop_rate": 0.0, "deviation_counts_regression": 0, "promotion_action": "not-applicable"}
with runs.open("a") as f:
    f.write(json.dumps(line) + "\n")

# untracked last-pass memory (the .superclaude store ignores itself)
mem = ROOT / ".superclaude/memory/reflect"
mem.mkdir(parents=True, exist_ok=True)
gi = ROOT / ".superclaude/.gitignore"
if not gi.exists():
    gi.write_text("*\n")
(mem / "last-pass-issue-1153.md").write_text(
    f"## {metrics['run_id']}\n\nUC-1 pre review of the plan for issue 1153: Tier 2, verdict FAIL (1 blocking, 6 medium, 3 note), convergence 0.80 blocked by INV-001 and INV-007.\n"
    "Recurring pattern: a plan that adds tests outside the source's Files list, and acceptance checks that name a file created by a later task.\n"
    f"Report: {R}/REPORT.md\n")
print(json.dumps({"finding_counts": counts, "wall_ms": wall_ms, "unm_u": unm_u}))
