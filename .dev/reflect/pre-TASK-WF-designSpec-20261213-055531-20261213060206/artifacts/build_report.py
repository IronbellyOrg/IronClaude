"""Wave 5: render REPORT.md, return-contract.yaml and metrics.json from validated artifacts."""
import json
import re
import sys
from pathlib import Path

OUT = Path(sys.argv[1])
ABS = Path(sys.argv[2])  # absolute repo root
PK = ".dev/tasks/to-do/TASK-WF-designSpec-20261213-055531"
PLAN = f"{PK}/TASK-WF-designSpec-20261213-055531.md"
cm = json.loads((OUT / "artifacts" / "coverage-matrix.json").read_text())
summary, matrix = cm["summary"], cm["matrix"]
merged = (OUT / "adversarial" / "merged-output.md").read_text()
snap = (OUT / "artifacts" / "input-snapshot.yaml").read_text()
tree_sha = re.search(r"input_tree_sha256: (\w+)", snap).group(1)
file_shas = dict(re.findall(r"path: (\S+)\n    sha256: (\w+)", snap))

# ---- merged card, cleaned and corrected per the validator's overreach notes ----
body = merged[merged.index("# Reflect Reviewer card"):]
body = "\n".join(l for l in body.splitlines() if not l.startswith("<!--"))
body = body.replace("# Reflect Reviewer card: Tier 2 merged review (UC-1, pre-execution)",
                    "## Merged review (Tier 2, adversarial merge of two calibrated reviewer cards)")
body = re.sub(r"^## (What was checked|Findings|Correctness gaps.*|Changes not made)$", r"### \1", body, flags=re.M)
body = re.sub(r"^### (F\d+ )", r"#### \1", body, flags=re.M)
fixes = [
    ("so the reviser is not given their text.",
     "and the brief wording names one report with no map from k to a path (validator: the text claims no more than that)."),
    ("and M >= 10 never regenerates.",
     "and, at a first review with B == 0, M >= 10 never regenerates (with B > 0 the card count still feeds R8). "
     "P:105 also names the panel path (MAJOR with `blocking` false), so the defect is the fence name and the `anchor` key, not the severity mapping."),
    ("- Issue 905 is not plan work:",
     "- [INFERRED] The OQ-5 half of this finding is an inference: S:217 does not say the plan files the follow-up issue.\n- Issue 905 is not plan work:"),
    ("The broad run is the one that would expose F7. Medium holds because the executor's extras step and the launch gate run tests and lint.",
     "The broad run is the one that would expose F7.\n- [INFERRED] Medium holds because the executor's extras step and the launch gate run tests and lint (not checked by the validator)."),
    ("- P:78: \"the same counts", "- [INFERRED] P:78 (read as including `--fix-cycles 1`): \"the same counts"),
]
for a, b in fixes:
    assert a in body, a
    body = body.replace(a, b, 1)
# the findings block stays as the last fenced block of the report
block = body[body.index("## Findings block"):]
body = body[:body.index("## Findings block")].rstrip()

# ---- recommendations from the Fix lines ----
recs, n = [], 0
for m in re.finditer(r"^#### (F\d+) \((Blocking|Medium|Note)[^)]*\):.*?\n(.*?)(?=^#### F|^### |\Z)", body, re.M | re.S):
    fid, grade, text = m.group(1), m.group(2), m.group(3)
    fx = re.search(r"^Fix: (.*)$", text, re.M)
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

# ---- inferred requirements table ----
inf = [r for r in matrix if r["source"] == "inferred"]
tab = ["| INF id | Verbatim quote | Citation (file:line) | Match result |", "|---|---|---|---|"]
for r in inf:
    q = r["quote"].replace("|", "\\|").replace("\n", " ")
    res = ("task %s (containment %.2f)" % (r["best_task"], r["ratio"])) if r["match_method"] != "none" else "UNMATCHED (best ratio %.2f, task %s)" % (r["ratio"], r["best_task"])
    tab.append(f"| {r['requirement_id']} | {q} | {PK}/source.md:{r['line']} | {res} |")

hdr = f"""```yaml
contract_version: 1.9.0
status: success
mode: pre
tier_reached: 2
confidence_calibrated: 0.79       # mean of the two blind-calibrated reviewer cards (0.80, 0.77); the Tier 1 card calibrated 0.74
citations_total: 63
citations_revalidated: 63
citations_dropped: 0
citations_inferred: 3
citation_budget_policy: full_reread
coverage_degraded: parsed-sparse
```"""

report = f"""# Reflect report: plan TASK-WF-designSpec-20261213-055531 against its spec (UC-1, pre-execution)

{hdr}

**Verdict: the plan is not ready to execute as written. 8 blocking findings, 9 Medium, 3 Notes** (finding_counts: blocking 8, label_high 0, medium 9, note 3).

- Plan: `{PLAN}` (18 tasks, 8 phases). Spec: `{PK}/source.md`.
- Tier 2 ran (rule 4: S_domains 4; also coverage_degraded parsed-sparse and calibrated C 0.74 below 0.85). Two reviewers on the `@wonsol` panel (analyzer on the sonnet class, qa on the haiku class), blind calibration by an opus-class agent, adversarial merge through `sc-adversarial-protocol` (convergence 1.00 on 23 diff points; status partial: three HIGH invariants were verified and merged as findings F4, F7 and F8), then the evidence validator re-read all 63 citations: 60 verified, 3 partial, 0 dropped.
- Zero-drop flag: the validator found no dropped citation, so this is flagged for spot check (`zero-drop-flag: true`); it also found three overreaching claims, which are corrected below (F4, F6, F8) or tagged [INFERRED] (F6, F10, F20).

## Coverage (UC-1)

- Parsed requirements: REQ-1319001 to REQ-1319010, all 10 matched on `Covers:` lines (`coverage_pct` 1.0).
- Inferred requirements (Pass 2): {len(inf)} rows, {summary['inferred_matched']} matched, {len(inf) - summary['inferred_matched']} unmatched; `coverage_pct_union` {summary['coverage_pct_union']}; `S_dev_density` {summary['S_dev_density']}; `coverage_degraded: parsed-sparse` (inferred rows outnumber parsed rows, so no Tier 1 stop was allowed).
- Unmatched union rows: {', '.join(summary['unmapped_requirements_union'])}. Six of them point at real content absent from the plan (INF-007, 125, 129, 130, 134, 135: follow-up issue, order, risks, OQ-1, OQ-2 notes, issue 905); the rest are wording differences with the plan's Constraints or tasks.

{body}

## Validator notes

- 63 citations: 60 VERIFIED, 3 PARTIAL (F4 `.dev/reflect/pre-designSpecRev1-20261211172120/REPORT.md:186-188` stops before the first finding line; F6 `{PK}/source.md:217` does not say who files the issue; F20 `{PLAN}:78` is an interpretation), 0 DROPPED. Artifact: `artifacts/evidence-validation.md`.
- The validator re-checked F7, F4 and F1 from the primary files and confirmed all three.
- Overreach corrected in the text above: F8 ("one-report wording and no path map" instead of "the reviser is not given their text"), F4 (the M >= 10 consequence holds at a first review with B == 0), F6 (OQ-5 half marked [INFERRED]).

## Process notes (not findings)

- Executor class not resolved (no `--executor-model`, no `EXECUTOR_MODEL_CLASS`): the anti-self-confirmation guarantee is weakened; the plan's author ran in the same gateway tier as the sonnet-class reviewer.
- Vendor diversity single (all aliases are gateway tiers of one vendor), identity source `requested-pinned`; reviewer self-reports (claude-gw-tier1b, claude-gw-tier2) differ from the pinned ids (claude-sonnet-5-5, claude-haiku-5-5), so `identity_mismatch_suspected: true`; no claim of verified independence.
- The panel resolved 2 of 3 requested reviewers (`--env anthropic-only`), which meets the floor of 2. Reviewer 1's first findings block failed the parser (an 11-character quote and a stray empty fence); one bounded re-ask returned a valid block (`findings_block_compliance_rate` 0.5). Messaging a running agent is blocked in this session, so the re-ask ran as a fresh reviewer-class agent given the card path (recorded in `panel/notes.md`).
- Dispatch and collection attempts were recorded in the panel manifest after the reviewers returned.

## Inferred requirements (Pass 2)

Rows are quote-pinned: each quote was sliced verbatim from the cited spec line by `artifacts/coverage_pass.py`. No row was dropped by the validator step (the validator's scope was the report's citations; the quote check is deterministic).

{chr(10).join(tab)}

## Inferred-claim audit

- `citations_inferred: 3`
- Inferred-fraction: `3 / 63` = 0.05

## Recommendations

{rec_txt}
{block}
"""
(OUT / "REPORT.md").write_text(report)

# ---- return contract ----
c = {
    "contract_version": '"1.9.0"', "status": "success", "mode": "pre", "tier_reached": 2,
    "report_path": str(ABS / OUT / "REPORT.md"), "audit_log_path": str(ABS / OUT / "audit.log"),
    "confidence_calibrated": 0.79, "escalation_rule_matched": 4, "onboarding_ran": "false",
    "coverage_pct": 1.0, "coverage_pct_union": summary["coverage_pct_union"], "coverage_undefined": "false",
    "coverage_degraded": "parsed-sparse", "unmapped_requirements": "[]",
    "unmapped_requirements_union": json.dumps(summary["unmapped_requirements_union"]),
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
citations_total: 63
citations_revalidated: 63
citations_dropped: 0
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
finding_counts: {{blocking: 8, label_high: 0, medium: 9, note: 3}}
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
  zero_drop_flag: true
  t2_engine_requested: panel
  t2_engine_effective: panel
  panel_fallback_reason: null
  t2_floor_unmet: false
  identity_source: requested-pinned
  identity_mismatch_suspected: true
  judge_identity: unknown
  judge_class_collision: unknown
  debate_skipped_similar: false
  cluster_agreement: 0.5657
  calibration_coverage: "19/19"
  anchor_replaced: false
  manifest_path: {ABS / OUT / 'panel' / 'manifest.json'}
  reviewers_requested: 3
  reviewers_resolved: 2
  reviewers_complete: 2
  panel_shortfall_2_of_3: false
  findings_block_compliance_rate: 0.5
  memory_hits: 0
  memory_misses: 2
  memory_retention_actions: 0
  unaddressed_invariants: [INV-001, INV-002, INV-003]
"""
(OUT / "return-contract.yaml").write_text(y)
print("report lines:", len(report.splitlines()), "recs:", len(recs))
