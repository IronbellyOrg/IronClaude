"""Wave 5 (run 2): render REPORT.md, return-contract.yaml and metrics.json from validated artifacts."""
import json
import re
import sys
from pathlib import Path

OUT = Path(sys.argv[1])
ABS = Path(sys.argv[2])  # absolute repo root
PK = ".dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027"
PLAN = f"{PK}/TASK-WF-designSpecRegen1-20261213-071027.md"
cm = json.loads((OUT / "artifacts" / "coverage-matrix.json").read_text())
summary, matrix = cm["summary"], cm["matrix"]
merged = (OUT / "adversarial" / "merged-output.md").read_text()
snap = (OUT / "artifacts" / "input-snapshot.yaml").read_text()
tree_sha = re.search(r"input_tree_sha256: (\w+)", snap).group(1)
file_shas = dict(re.findall(r"path: (\S+)\n    sha256: (\w+)", snap))

body = merged[merged.index("# Reflect Reviewer card"):]
body = "\n".join(l for l in body.splitlines() if not l.startswith("<!--"))
body = body.replace("# Reflect Reviewer card: Tier 2 merged review (UC-1, pre-execution)",
                    "## Merged review (Tier 2, adversarial merge of two calibrated reviewer cards)")
body = body.replace("\n## Merged review\n", "\n", 1)
body = re.sub(r"^### (What was checked|What holds|Findings|Changes not made)$", r"### \1", body, flags=re.M)
fixes = [
    ("- P:68: task 3 leaves its `medium-ids` refusal test", "- [INFERRED] P:68: task 3 leaves its `medium-ids` refusal test"),
    ("- Result: the count reads as unreadable", "- [INFERRED] Result: the count reads as unreadable"),
    ("- `src/superclaude/output-styles/pragmatic.md:320`: S3 says", "- [INFERRED] `src/superclaude/output-styles/pragmatic.md:320`: S3 says"),
]
for a, b in fixes:
    assert a in body, a
    body = body.replace(a, b, 1)
block = body[body.index("## Findings block"):]
body = body[:body.index("## Findings block")].rstrip()

recs, n = [], 0
for m in re.finditer(r"^#### (F\d+) \((Blocking|Medium|Note)[^)]*\):.*?\n(.*?)(?=^#### F|^### |\Z)", body, re.M | re.S):
    fid, grade, text = m.group(1), m.group(2), m.group(3)
    fx = re.search(r"^- Fix: (.*)$", text, re.M)
    if not fx:
        continue
    n += 1
    pr = {"Blocking": "P0", "Medium": "P1", "Note": "P2"}[grade]
    recs.append((pr, n, fid, fx.group(1)))
recs.sort(key=lambda r: (r[0], r[1]))
rec_txt = "\n".join(
    f"### Recommendation R-{i:03d}: Resolve {fid} ({pr})\n\n- **File:** `{PLAN}`\n- **Change:** {fx}\n"
    f"- **Verifier:** re-read the changed plan lines and re-run the plan review: {fid} is not raised again.\n"
    f"- **Linked deviation(s):** none (UC-1 gap {fid})\n- **Priority:** {pr}\n"
    for i, (pr, _, fid, fx) in enumerate(recs, 1))

inf = [r for r in matrix if r["source"] == "inferred"]
tab = ["| INF id | Verbatim quote | Citation (file:line) | Match result |", "|---|---|---|---|"]
for r in inf:
    q = r["quote"].replace("|", "\\|").replace("\n", " ")
    res = ("task %s (containment %.2f)" % (r["best_task"], r["ratio"])) if r["match_method"] != "none" else "UNMATCHED (best ratio %.2f, task %s)" % (r["ratio"], r["best_task"])
    tab.append(f"| {r['requirement_id']} | {q} | {PK}/source.md:{r['line']} | {res} |")

hdr = """```yaml
contract_version: 1.9.0
status: partial
mode: pre
tier_reached: 2
confidence_calibrated: 0.71       # mean of the two blind-calibrated reviewer cards (0.72, 0.70); the Tier 1 card calibrated 0.73
citations_total: 52
citations_revalidated: 52
citations_dropped: 1
citations_inferred: 3
citation_budget_policy: full_reread
coverage_degraded: parsed-sparse
```"""

un = summary["unmapped_requirements_union"]
report = f"""# Reflect report: plan TASK-WF-designSpecRegen1-20261213-071027 against its spec (UC-1, pre-execution)

{hdr}

**Verdict: the plan is not ready to execute as written. 3 blocking findings, 6 Medium, 8 Notes** (finding_counts: blocking 3, label_high 0, medium 6, note 8). This is the second review of the plan lineage of issue 1319: the first plan (`TASK-WF-designSpec-20261213-055531`, archived) had 8 blocking, 9 Medium and 3 Note findings; all eight of its blocking findings are fixed in this regenerated plan.

- Plan: `{PLAN}` (21 tasks, 6 phases). Spec: `{PK}/source.md` (255 lines, the design plus the regeneration notes).
- Tier 2 ran (rule 4: S_domains 4; also coverage_degraded parsed-sparse and calibrated C 0.73 below 0.85). Two reviewers on the `@wonsol` panel (analyzer on the sonnet class, qa on the haiku class), blind calibration by an opus-class agent, adversarial merge through `sc-adversarial-protocol` (convergence 1.00 on 17 diff points, status success: no HIGH invariant stayed unaddressed), then the evidence validator re-read all 52 citations of the findings block: 47 verified, 4 partial, 1 dropped.
- Status partial: the validator dropped one citation, and with it the finding F7 (see "Grounding Gaps"). Zero-drop flag: not applicable.

## Coverage (UC-1)

- Parsed requirements: REQ-1319001 to REQ-1319010, all 10 matched on `Covers:` lines (`coverage_pct` 1.0).
- Inferred requirements (Pass 2): {len(inf)} rows, {summary['inferred_matched']} matched, {len(inf) - summary['inferred_matched']} unmatched; `coverage_pct_union` {summary['coverage_pct_union']}; `S_dev_density` {summary['S_dev_density']}; `coverage_degraded: parsed-sparse` (inferred rows outnumber parsed rows, so no Tier 1 stop was allowed).
- Unmatched union rows: {', '.join(un)}. All 19 are wording differences with the plan's tasks, Constraints or Risks sections (the plan covers each; see the Tier 1 card `t1-card.md`); none points at content absent from the plan. The coverage inventory itself skips source line 243 and half of line 247 (finding F14, a limit of this audit).

{body}

## Grounding Gaps

- F7 (dropped by the evidence validator). Original claim: "Task 11 acceptance needs `test_remediation_ref_rows_match_route` to pass, which compares the `R<n>` ids of the ref table with row comments in `route()`, but task 7 never tells the executor to write those comments or in what format." Why dropped: P:119 tells the executor to apply source section 4.1, and `{PK}/source.md:58-72` is the `route()` code with `# R1` to `# R9` on every row; `.dev/brainstorms/20261213-regen-surgical-fix/merged-requirements.md:333` describes the test that reads them. The two other citations of F7 (P:79, P:176) were valid but supported only the dropped claim.

## Validator notes

- 52 citations: 47 VERIFIED, 4 PARTIAL (F3 `{PLAN}:185` shows only the `Depends on` line; F4 `{PLAN}:187` omits lines 90 and 91 of the ref but points at the MR section that covers them; F14 `{PK}/source.md:243` and `:247` show source text only, the matrix claim rests on prose lines), 1 DROPPED (F7 `{PLAN}:119`). Artifact: `artifacts/evidence-validation.md`.
- The validator re-checked F3, F1, F2, F4 and F10 from the primary files and confirmed all five; F3 (the `-k` filter selecting the pin at `tests/skills/test_workflow_remediation.py:1158`) holds fully.
- Overreach corrected in the text above: F4 (now centred on the last sentence of REF line 83; lines 90 and 91 are covered only by the MR pointer and no pin), F15 ("Tasks 2 and 5"), F11 (MR section 4.2 and not section 6); F6, F8 (result bullet) and F17 (first bullet) are tagged [INFERRED].

## Process notes (not findings)

- Executor class not resolved (no `--executor-model`, no `EXECUTOR_MODEL_CLASS`): the anti-self-confirmation guarantee is weakened; the plan's author ran in the same gateway tier as the sonnet-class reviewer.
- Vendor diversity single (all aliases are gateway tiers of one vendor), identity source `requested-pinned`. Reviewer 1 self-reported `claude-gw-tier1b`; reviewer 2 (pinned `claude-haiku-5-5`) self-reported "OpenAI ChatGPT; exact model identifier is not exposed", so `identity_mismatch_suspected: true` and no claim of verified independence; both advocates gave that self-report no weight.
- The panel resolved 2 of 3 requested reviewers (`--env anthropic-only`), which meets the floor of 2. Both findings blocks parsed complete on the first try (`findings_block_compliance_rate` 1.0, no re-ask).
- One finding (F3) was found in Round 2 of the debate by the qa advocate and checked by the orchestrator against the test names; the invariant probe (20 items, 0 HIGH unaddressed) extended it (F6) and produced F8, F9, F10 and four Notes (F15 to F18); one probe item (INV-003) was refuted by the validator (F7).
- Dispatch and collection attempts were recorded in the panel manifest after the reviewers returned.

## Inferred requirements (Pass 2)

Rows are quote-pinned: each quote was sliced verbatim from the cited spec line by `artifacts/coverage_pass.py`. The first 135 rows are those of the first review (source.md lines 1-232 are byte-equal to the first source); rows 136 to 152 were added for the regeneration notes (lines 233-255). No row was dropped by the validator step (the validator's scope was the report's citations; the quote check is deterministic).

{chr(10).join(tab)}

## Inferred-claim audit

- `citations_inferred: 3`
- Inferred-fraction: `3 / 52` = 0.06

## Recommendations

{rec_txt}
{block}
"""
(OUT / "REPORT.md").write_text(report)

c = {
    "contract_version": '"1.9.0"', "status": "partial", "mode": "pre", "tier_reached": 2,
    "report_path": str(ABS / OUT / "REPORT.md"), "audit_log_path": str(ABS / OUT / "audit.log"),
    "confidence_calibrated": 0.71, "escalation_rule_matched": 4, "onboarding_ran": "false",
    "coverage_pct": 1.0, "coverage_pct_union": summary["coverage_pct_union"], "coverage_undefined": "false",
    "coverage_degraded": "parsed-sparse", "unmapped_requirements": "[]",
    "unmapped_requirements_union": json.dumps(un),
    "best_practice_grade": "null", "implementation_coverage_pct": "null", "missing_implementations": "[]",
    "hierarchy_slice_path": "null", "hierarchy_coverage_pct": "null",
}
y = "\n".join(f"{k}: {v}" for k, v in c.items()) + f"""
input_sha256:
  tasklist: {file_shas[PLAN]}
  spec: {file_shas[PK + '/source.md']}
input_tree_sha256: {tree_sha}
input_tree_file_count: 3
input_tree_snapshot_path: {ABS / OUT / 'artifacts' / 'input-snapshot.yaml'}
input_drift_detected: false
input_drift_diff: null
citations_total: 52
citations_revalidated: 52
citations_dropped: 1
citations_dropped_extrapolated: 0
citations_inferred: 3
citation_budget_policy: full_reread
evidence_validator_ran: true
citation_revalidation_at_promotion: false
reviewer_cards: [{ABS / OUT / 'reviewer-cards' / 'reviewer-1-card.yaml'}, {ABS / OUT / 'reviewer-cards' / 'reviewer-2-card.yaml'}]
adversarial_artifacts_dir: {ABS / OUT / 'adversarial' / 'adversarial'}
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
finding_counts: {{blocking: 3, label_high: 0, medium: 6, note: 8}}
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
promotion_gate_passed: null
telemetry:
  degraded_components: []
  executor_class_source: unknown
  executor_class_resolved: false
  executor_exclusion_degraded: false
  reviewer_models: [claude-sonnet-5-5, claude-haiku-5-5]
  reviewer_personas: [analyzer, qa]
  reviewer_vendors: [gateway-anthropic, gateway-anthropic]
  zero_drop_flag: false
  t2_engine_requested: panel
  t2_engine_effective: panel
  panel_fallback_reason: null
  t2_floor_unmet: false
  identity_source: requested-pinned
  identity_mismatch_suspected: true
  judge_identity: unknown
  judge_class_collision: unknown
  debate_skipped_similar: false
  cluster_agreement: 0.986
  calibration_coverage: "10/10"
  anchor_replaced: false
  manifest_path: {ABS / OUT / 'panel' / 'manifest.json'}
  reviewers_requested: 3
  reviewers_resolved: 2
  reviewers_complete: 2
  panel_shortfall_2_of_3: false
  findings_block_compliance_rate: 1.0
  memory_hits: 1
  memory_misses: 1
  memory_retention_actions: 0
  unaddressed_invariants: []
"""
(OUT / "return-contract.yaml").write_text(y)
m = {"metrics_schema_version": "1.0", "run_id": "reflect-pre-20261213072218", "skill": "sc-reflect", "skill_version": "1.9.0",
     "mode": "pre", "tier_reached": 2, "status": "partial",
     "evidence_validator": {"ran": True, "citations_total": 52, "citations_revalidated": 52, "citations_dropped": 1,
                            "drop_rate": round(1 / 52, 4), "budget_policy": "full_reread"},
     "adversarial": {"convergence_score": 1.0, "merge_method": "adversarial", "adversarial_unavailable": False, "fallback_path": None},
     "finding_counts": {"blocking": 3, "label_high": 0, "medium": 6, "note": 8}, "degraded_components": [],
     "input_drift_detected": False, "needs_human_decision": False}
(OUT / "metrics.json").write_text(json.dumps(m))
print("report lines:", len(report.splitlines()), "recs:", len(recs))
