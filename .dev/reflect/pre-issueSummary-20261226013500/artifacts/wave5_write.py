"""Wave 5 writers: return-contract.yaml, audit.log, metrics.json (and one runs.jsonl line with --runs).

Timestamps of audit rows are the modification times of the evidence files, read from disk.
"""
import datetime
import json
import os
import sys

OUT = os.path.abspath(sys.argv[1])
ROOT = os.path.abspath(os.path.join(OUT, "..", "..", ".."))
REL = os.path.relpath(OUT, ROOT)
PKG = ".dev/tasks/to-do/TASK-WF-issueSummary-20261226-012023"
TREE = "525234a3984c057d63b33ac04606bd39b4460f26e8503ec0fd988bf8260e6f13"
NOW = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def mtime(rel):
    p = os.path.join(OUT, rel)
    if not os.path.exists(p):
        return NOW
    t = datetime.datetime.fromtimestamp(os.path.getmtime(p), datetime.timezone.utc)
    return t.strftime("%Y-%m-%dT%H:%M:%SZ")


CONTRACT = f"""contract_version: "1.9.0"
status: success
mode: pre
tier_reached: 2
report_path: {OUT}/REPORT.md
audit_log_path: {OUT}/audit.log
confidence_calibrated: 0.72
escalation_rule_matched: 4
onboarding_ran: false

# UC-1
coverage_pct: 1.0
coverage_pct_union: 0.6842
coverage_undefined: false
coverage_degraded: parsed-sparse
unmapped_requirements: []
unmapped_requirements_union: [INF-003, INF-004, INF-007, INF-009, INF-010, INF-011]
best_practice_grade: 4
implementation_coverage_pct: null
missing_implementations: []
hierarchy_slice_path: null
hierarchy_coverage_pct: null

# UC-2 (not applicable in pre mode)
tasklist_completion_pct: null
deviation_count_by_class: {{authorized: 0, necessary: 0, drift: 0, regression: 0}}
deviation_register_path: null
grounding_gaps_path: null
third_party_api_grounding: []
third_party_api_verified: false
verification_ran: false
verification_invocations: 0
verification_failures: 0
verification_regressions_detected: 0
verification_skip_reason: null
runtime_surface_requirements: []
runtime_surface_sweep_ran: false
runtime_surface_ledger_path: null
runtime_surface_unreached: 0
runtime_surface_degraded: false
unreached_surfaces: []
reuse_sweep_ran: false
reuse_audit_path: null
reuse_miss_blocking: 0
reuse_miss_advisory: 0
reuse_verdict_count_by_type: {{reuse_by_import: 0, mirror_shape: 0, extract_shared: 0, distinct: 0}}
reuse_grounding_gap_count: 0
neighbour_search_sampled: false
neighbour_search_degraded: false
max_overlap_score: null

# Input integrity
input_sha256:
  tasklist: b9e211111af12006cf70a5b968a3bd63d5ad3e5f411767f6c9ed0434213081b7
  spec: 7c0d49a52aef6d36c21677eab1fb88b2a3458e76f0d50e00df7541fdda510c71
input_tree_sha256: {TREE}
input_tree_file_count: 43
input_tree_snapshot_path: {OUT}/artifacts/input-snapshot.yaml
input_drift_detected: false
input_drift_diff: null

# Hallucination guard
citations_total: 33
citations_revalidated: 33
citations_dropped: 0
citations_dropped_extrapolated: 0
citations_inferred: 1
citation_budget_policy: sampled
evidence_validator_ran: true
citation_revalidation_at_promotion: false

# Tier 2 artifacts
reviewer_cards:
  - {OUT}/reviewer-cards/reviewer-1-card.yaml
  - {OUT}/reviewer-cards/reviewer-2-card.yaml
adversarial_artifacts_dir: {OUT}/adversarial/adversarial
adversarial_convergence_score: 1.0
adversarial_unavailable: false
merge_method: adversarial
t2_model_class_diversity: full
t2_vendor_diversity: single
t2_effective_diversity: model-only
calibrator_diversity: degraded

# Tier 3
remediation_offered: false
remediation_accepted: null
task_file_path: null
remediation_task_path: null
remediation_plan_path: null
handoff_memory_key: null
finding_counts: {{blocking: 1, label_high: 0, medium: 2, note: 4}}

# Flags
cannot_validate_without_user_input: false
regression_present: false
unauthorized_deviation_present: false
blocked_by_low_confidence: false
spec_is_wrong: false
user_decision_required: false
needs_human_decision: false

per_task_verdicts: []
interaction_effects_scanned: false
interaction_effects_findings: 0

budget_forced_tier_downgrade: false
budget_forced_stop: false
budget_check_skipped: true
forced_tier: null

promotion_action: not-applicable
promotion_adapter: null
promotion_source: null
promotion_destination: null
promotion_log_path: null
promotion_gate_passed: null
promotion_skip_reason: null
promotion_fail_reason: null
promotion_override_used: null
promotion_rollback_command: null
promotion_checkpoint_path: null
promotion_cross_fs: false
promotion_pending: false

# Telemetry (non-stable)
reviewer_models: [claude-sonnet-5-6, claude-haiku-5-5]
reviewer_personas: [analyzer, qa]
reviewer_vendors: [anthropic, anthropic]
degraded_components: [env-aliases]
fallback_path: null
executor_class_source: unknown
executor_class_resolved: false
executor_exclusion_degraded: false
memory_hits: 2
memory_misses: 0
memory_retention_actions: 0
handoff_memory_written: false
handoff_payload_size_bytes: 0
handoff_persist_failed: false
type_hierarchy_invoked: false
summarize_changes_invoked: false
references_extended_info_used: false
telemetry:
  t2_engine_requested: panel
  t2_engine_effective: panel
  panel_fallback_reason: null
  t2_floor_unmet: false
  identity_source: observed
  identity_mismatch_suspected: true
  judge_identity: unknown
  judge_class_collision: unknown
  debate_skipped_similar: false
  cluster_agreement: 0.47
  calibration_coverage: "7/7"
  anchor_replaced: false
  manifest_path: {OUT}/panel/manifest.json
  reviewers_requested: 3
  reviewers_resolved: 2
  reviewers_complete: 2
  panel_shortfall_2_of_3: false
  findings_block_compliance_rate: 1.0
"""

ROWS = [
    (0, "0.1", "ok", "artifacts/input-snapshot.yaml"),
    (0, "0.4", "ok", "artifacts/input-snapshot.yaml"),
    (0, "0.5", "warn", "panel/notes.md"),
    (0, "0.7", "ok", None),
    (0, "0.8", "warn", "audit.log"),
    (1, "1A", "ok", "t1-card.md"),
    (1, "1B", "ok", "t1-card.md"),
    (1, "1C", "ok", "t1-card.md"),
    (1, "1D", "ok", "artifacts/t1-calibration.yaml"),
    (2, "2", "warn", "artifacts/tier_decision.yaml"),
    (3, "3A", "ok", "panel/resolution.json"),
    (3, "3B", "ok", "reviewer-briefs"),
    (3, "3C", "warn", "panel/cards"),
    (3, "3D", "ok", "panel/clusters.json"),
    (3, "3.precheck", "warn", "panel/precheck.json"),
    (4, "4", "ok", "adversarial/adversarial/return-contract.yaml"),
    (4, "4.EV-1", "ok", "adversarial/merged-verdict.yaml"),
    (5, "5.0", "ok", "adversarial/adversarial/return-contract.yaml"),
    (5, "5.drift", "ok", "artifacts/input-snapshot.yaml"),
    (5, "5.evidence-validator", "ok", "artifacts/report-draft-src.md"),
    (5, "5.clusters-kept", "ok", "panel/clusters_kept.json"),
    (5, "5.memory", "ok", None),
    (5, "5.publish", "ok", "REPORT.md"),
]
NOTES = {
    "0.5": "3 reviewer slots asked, 2 resolved (slot t5c had no model)",
    "0.7": "memory hit on both files (written by run pre-issueSummary-20261226003905)",
    "2": "order slip: the panel was resolved and its manifest frozen before the Tier 1 calibration and the tier decision were written; the sparse-labelling guard forces Tier 2 whatever the calibration says, so the tier is unchanged",
    "0.8": "this log was written at Wave 5 from the files on disk, not row by row during the run; each timestamp is the evidence file's modification time",
    "3C": "calibrator is on the same model class as reviewer 1 (calibrator_diversity degraded); reviewer 2 pinned claude-haiku-5-5, observed gpt-6.1-sol",
    "3.precheck": "21 citations checked, 4 flagged missing-file (3 are real repository files outside the snapshot, 1 is the reviewer's own brief); all joined the validator's set",
    "5.drift": "input tree hash unchanged, 43 files",
    "5.evidence-validator": "33 of 33 citations kept, 0 dropped; zero-drop-flag: true",
    "5.memory": "docs/memory/reflect/deviation-patterns-issue-1418.md and .superclaude/memory/reflect/last-pass-issue-1418.md written; memory_retention_actions 0",
}


def audit():
    lines = []
    for wave, step, outcome, ref in ROWS:
        row = {
            "wave": wave,
            "step": step,
            "timestamp": mtime(ref) if ref and ref not in ("audit.log", "REPORT.md") else NOW,
            "outcome": outcome,
            "evidence_ref": os.path.join(REL, ref) if ref else None,
        }
        if step in NOTES:
            row["note"] = NOTES[step]
        lines.append(json.dumps(row))
    return "\n".join(lines) + "\n"


START = datetime.datetime(2026, 12, 26, 1, 35, 0, tzinfo=datetime.timezone.utc)
WALL = int((datetime.datetime.now(datetime.timezone.utc) - START).total_seconds() * 1000)
def _ms(rel):
    return int((os.path.getmtime(os.path.join(OUT, rel)) - START.timestamp()) * 1000)


# wave ends are the modification times of each wave's last evidence file
_E = [0, _ms('artifacts/input-snapshot.yaml'), _ms('artifacts/t1-calibration.yaml'),
      _ms('artifacts/tier_decision.yaml'), _ms('panel/clusters.json'),
      _ms('adversarial/merged-verdict.yaml'), WALL]
_E = [max(a, 0) for a in _E]
DUR = {f'wave_{i}': max(_E[i + 1] - max(_E[:i + 1]), 0) for i in range(6)}
DUR.update({'wave_6': 0, 'wave_7': 0})
METRICS = {
    "metrics_schema_version": "1.0",
    "run_id": "pre-issueSummary-20261226013500",
    "skill": "sc-reflect",
    "skill_version": "1.9.0",
    "mode": "pre",
    "tier_reached": 2,
    "status": "success",
    # durations are estimates from file modification times; waves 6 and 7 did not run
    "wave_durations_ms": DUR,
    "wall_clock_ms": WALL,
    # not measured in this run: no token counter was read
    "token_usage": {"claude_orchestration": 0, "claude_agents": 0, "auggie_offloaded": 0, "total": 0},
    "token_usage_measured": False,
    "calibration": {"calibrator_diversity": "degraded", "calibrated_confidence_initial": 0.77,
                    "calibrated_confidence_final": 0.72, "calibration_delta": -0.05},
    "ensemble": {"t2_model_class_diversity": "full", "t2_vendor_diversity": "single",
                 "t2_effective_diversity": "model-only", "reviewer_count": 2,
                 "executor_class_resolved": False, "executor_exclusion_degraded": False},
    "evidence_validator": {"ran": True, "citations_total": 33, "citations_revalidated": 33,
                           "citations_dropped": 0, "citations_dropped_extrapolated": 0,
                           "drop_rate": 0.0, "budget_policy": "sampled"},
    "deviation_counts": {"authorized": 0, "necessary": 0, "drift": 0, "regression": 0, "total": 0},
    "adversarial": {"convergence_score": 1.0, "merge_method": "adversarial",
                    "adversarial_unavailable": False, "fallback_path": None},
    "promotion": {"action": "not-applicable", "gate_conditions_passed": 0, "gate_conditions_total": 9,
                  "cross_fs": False},
    "degraded_components": ["env-aliases"],
    "input_drift_detected": False,
    "needs_human_decision": False,
}

if "--runs" in sys.argv:
    line = {"run_id": METRICS["run_id"], "timestamp": NOW, "skill_version": "1.9.0", "mode": "pre",
            "tier_reached": 2, "status": "success", "wall_clock_ms": WALL, "token_usage_total": 0,
            "calibration_delta": -0.05, "convergence_score": 1.0, "evidence_validator_drop_rate": 0.0,
            "deviation_counts_regression": 0, "promotion_action": "not-applicable"}
    with open(os.path.join(ROOT, ".dev", "reflect", "runs.jsonl"), "a") as fh:
        fh.write(json.dumps(line) + "\n")
    with open(os.path.join(OUT, "metrics.json"), "w") as fh:
        json.dump(METRICS, fh, indent=2)
        fh.write("\n")
    print("metrics and runs line written, wall_clock_ms", WALL)
else:
    with open(os.path.join(OUT, "return-contract.yaml"), "w") as fh:
        fh.write(CONTRACT)
    with open(os.path.join(OUT, "audit.log"), "w") as fh:
        fh.write(audit())
    print("contract and audit log written under", REL)
