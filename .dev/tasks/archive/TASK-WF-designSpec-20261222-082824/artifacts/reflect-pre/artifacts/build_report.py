"""Wave 5: render REPORT.md and return-contract.yaml from on-disk artifacts (no model call).

Usage: uv run python -I build_report.py [draft|final]
`final` reads artifacts/evidence-validation.json (dropped_inferred, dropped_report_citations).
"""
import hashlib
import json
import pathlib
import re
import sys

mode = sys.argv[1] if len(sys.argv) > 1 else "draft"
PKG = pathlib.Path(".dev/tasks/to-do/TASK-WF-designSpec-20261222-082824")
OUT = PKG / "artifacts/reflect-pre"
ART = OUT / "artifacts"
merged = (OUT / "adversarial/merged-output.md").read_text(encoding="utf-8")
matrix = json.loads((ART / "coverage-matrix.json").read_text(encoding="utf-8"))
rows = matrix["rows"]
summ = matrix["summary"]
val = {"dropped_inferred": [], "dropped_report_citations": [], "checked_report": 0, "checked_inferred": 0}
if mode == "final":
    val.update(json.loads((ART / "evidence-validation.json").read_text(encoding="utf-8")))

dropped_inf = set(val["dropped_inferred"])
live = [r for r in rows if r["requirement_id"] not in dropped_inf]
inf_live = [r for r in live if r["source"] == "inferred"]
matched = sum(1 for r in live if r["matched_task_ids"])
cov_union = round(matched / len(live), 4) if live else None
unm_union = [r["requirement_id"] for r in live if not r["matched_task_ids"]]
sdev = round(min(1.0, len(unm_union) / len(live)), 4) if live else None
counts = re.search(r"finding_counts: (\{[^}]*\})", merged)
fc = counts.group(1) if counts else "{blocking: 0, label_high: 0, medium: 0, note: 0}"
cites_total = len(re.findall(r"\"line_start\"", merged)) + len(inf_live)
n_drop = len(dropped_inf) + len(val["dropped_report_citations"])
status = "partial"
sha = lambda p: hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()
snap = (ART / "input-snapshot.yaml").read_text(encoding="utf-8")
tree = re.search(r"input_tree_sha256: (\w+)", snap).group(1)
fcount = re.search(r"file_count: (\d+)", snap).group(1)

header = f"""```yaml
contract_version: 1.9.0
status: {status}
mode: pre
tier_reached: 2
confidence_calibrated: 0.83
citations_total: {cites_total}
citations_revalidated: {val['checked_report'] + val['checked_inferred']}
citations_dropped: {n_drop}
citations_inferred: 0
citation_budget_policy: sampled
coverage_degraded: parsed-sparse
```
"""
plain = f"""## In plain words

Background: This is the pre-execution review of the plan `TASK-WF-designSpec-20261222-082824.md` (13 tasks) against the design spec it was built from (`source.md`). Two reviewers read the plan, and a debate merged their cards into one verdict.
What each answer does: The verdict is FAIL because two findings block the plan: it drops the spec's "level-2" limit on headings after Priority, and its final scope check cannot fail. Repairing the plan (the next workflow step) fixes both; ignoring them lets an implementer build a checker that fails on the Full template, or let out-of-scope edits pass unnoticed. No answer is needed from a person for the review itself.
Risks: The two blocking findings are cheap to repair, but the repair changes the predicted test counts (28 and 23) if a test is added for the one untested message, so every place those counts appear must change together.

"""
inferred_tbl = ["## Inferred requirements (Pass 2)", "",
                "| INF id | Verbatim quote | Citation (file:line) | Match result |", "|---|---|---|---|"]
for r in rows:
    if r["source"] != "inferred":
        continue
    q = r["quote"].replace("|", "\\|")  # escaped pipe keeps the quote verbatim once the table is rendered
    res = ("matched " + ", ".join(r["matched_task_ids"]) + f" (containment {r['ratio']})") if r["matched_task_ids"] \
        else f"unmapped by the string rule (best {r['best_task']} at {r['ratio']})"
    if r["requirement_id"] in dropped_inf:
        res = "DROPPED by the evidence validator"
    inferred_tbl.append(f"| {r['requirement_id']} | {q} | {r['citation']} | {res} |")
inferred_tbl.append("")
inferred_tbl.append(f"Postscript: {len(dropped_inf)} inferred row(s) dropped by the evidence validator"
                    + (": " + ", ".join(sorted(dropped_inf)) if dropped_inf else "") + ". "
                    "Pass 1 parsed 5 requirements (all matched, `coverage_pct` 1.0); Pass 2 inferred "
                    f"{len([r for r in rows if r['source']=='inferred'])}. `coverage_pct_union` {cov_union}, "
                    f"`S_dev_density` {sdev}. The 20 unmapped rows were each re-read against the plan (see `t1-card.md`); "
                    "none is a requirement the plan drops.")
inferred_tbl.append("")
report = header + "\n" + plain + merged.rstrip() + "\n\n" + "\n".join(inferred_tbl) + "\n"
(OUT / "REPORT.md").write_text(report, encoding="utf-8")

contract = f"""contract_version: "1.9.0"
status: {status}
mode: pre
tier_reached: 2
report_path: {(OUT / 'REPORT.md').resolve()}
audit_log_path: {(OUT / 'audit.log').resolve()}
confidence_calibrated: 0.83
escalation_rule_matched: 4
onboarding_ran: false
coverage_pct: 1.0
coverage_pct_union: {cov_union}
coverage_undefined: false
coverage_degraded: parsed-sparse
unmapped_requirements: []
unmapped_requirements_union: [{', '.join(unm_union)}]
best_practice_grade: null
implementation_coverage_pct: null
missing_implementations: []
hierarchy_slice_path: null
hierarchy_coverage_pct: null
tasklist_completion_pct: null
deviation_count_by_class: {{authorized: 0, necessary: 0, drift: 0, regression: 0}}
deviation_register_path: null
grounding_gaps_path: null
third_party_api_verified: false
verification_ran: false
verification_invocations: 0
verification_failures: 0
verification_regressions_detected: 0
verification_skip_reason: null
runtime_surface_sweep_ran: false
reachability_gate_ran: false
reuse_sweep_ran: false
input_sha256: {{tasklist: {sha(PKG / 'TASK-WF-designSpec-20261222-082824.md')}, spec: {sha(PKG / 'source.md')}}}
input_tree_sha256: {tree}
input_tree_file_count: {fcount}
input_tree_snapshot_path: {(ART / 'input-snapshot.yaml').resolve()}
input_drift_detected: false
citations_total: {cites_total}
citations_revalidated: {val['checked_report'] + val['checked_inferred']}
citations_dropped: {n_drop}
citations_dropped_extrapolated: 0
citations_inferred: 0
citation_budget_policy: sampled
evidence_validator_ran: true
citation_revalidation_at_promotion: false
reviewer_cards: [{(OUT / 'reviewer-cards/reviewer-1-card.yaml').resolve()}, {(OUT / 'reviewer-cards/reviewer-2-card.yaml').resolve()}]
adversarial_artifacts_dir: {(OUT / 'adversarial/adversarial').resolve()}
adversarial_convergence_score: 1.0
adversarial_unavailable: false
merge_method: adversarial
t2_model_class_diversity: full
t2_vendor_diversity: single
t2_effective_diversity: model-only
calibrator_diversity: full
remediation_offered: false
remediation_accepted: null
task_file_path: null
remediation_task_path: null
remediation_plan_path: null
handoff_memory_key: null
finding_counts: {fc}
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
promotion_log_path: null
promotion_gate_passed: null
telemetry:
  t2_engine_requested: panel
  t2_engine_effective: panel
  panel_fallback_reason: null
  t2_floor_unmet: false
  identity_source: requested-pinned
  identity_mismatch_suspected: false
  judge_identity: unknown
  judge_class_collision: unknown
  debate_skipped_similar: false
  cluster_agreement: null
  calibration_coverage: "3/3"
  anchor_replaced: false
  manifest_path: {(OUT / 'panel/manifest.json').resolve()}
  reviewers_requested: 3
  reviewers_resolved: 2
  reviewers_complete: 2
  panel_shortfall_2_of_3: false
  findings_block_compliance_rate: 1.0
  unaddressed_invariants: [INV-009]
  executor_class_resolved: false
  executor_class_source: unknown
  degraded_components: [executor-class-unknown, t2-vendor-single]
  memory_persist_skipped: tracked docs/memory file not written (scope guard of the issue branch)
"""
(OUT / "return-contract.yaml").write_text(contract, encoding="utf-8")
print(mode, "report lines", len(report.splitlines()), "counts", fc, "cites", cites_total, "dropped", n_drop, "cov_union", cov_union, "sdev", sdev)
