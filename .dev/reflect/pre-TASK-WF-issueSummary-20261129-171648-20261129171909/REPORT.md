```yaml
contract_version: 1.9.0
status: partial
mode: pre
tier_reached: 2
confidence_calibrated: 0.8633
citations_total: 54
citations_revalidated: 54
citations_dropped: 0
citations_inferred: 0
citation_budget_policy: full_reread
coverage_degraded: parsed-sparse
finding_counts: {blocking: 1, label_high: 1, medium: 0, note: 1}
```

# Pre-execution model-reference review

## Coverage

Parsed requirement IDs: 0; inferred quote-pinned requirements: 49. The deterministic lexical matcher matched 23/49 (0.4694), leaving 26 unmatched by wording. This is not a count of substantive omissions: the coverage card separately accounts for all 49 requirements and identifies one blocking dependency gap. Its full judged matrix remains in coverage-card.md.

Coverage is inference-assisted (parsed-sparse). The mechanical deviation density is 26/49 (0.5306). No production implementation, new abstract type or runtime surface is proposed. This is a pre-execution review, not proof of an implemented change or a live backend delivery.

Citation shorthand in the requirement table: source.md means .dev/tasks/to-do/TASK-WF-issueSummary-20261129-171648/source.md. The plan is .dev/tasks/to-do/TASK-WF-issueSummary-20261129-171648/TASK-WF-issueSummary-20261129-171648.md. Historical paths in this report remain evidence references if workflow later archives that package.

## Inferred requirements (Pass 2)

| INF id | Verbatim quote | Citation (file:line) | Match result |
|---|---|---|---|
| INF-001 | the three real alias values with `[1m]` | source.md:11 | Task 1 (0.8000) |
| INF-002 | tier and named picker IDs | source.md:11 | Task 1 (1.0000) |
| INF-003 | the Agent-call restriction and caller workarounds | source.md:11 | none (best Task 1 0.4000) |
| INF-004 | failover and served-model evidence | source.md:11 | Task 1 (1.0000) |
| INF-005 | a link to current tier contents | source.md:11 | Task 1 (0.7500) |
| INF-006 | review seat labels that are not tiers | source.md:11 | Task 1 (1.0000) |
| INF-007 | PR #935 for #915 has now shipped the selection policy, agent-file route, named-failover and attribution text; preserve that work and finish the remaining facts instead of rewriting it as pending. | source.md:11 | none (best Task 1 0.5455) |
| INF-008 | Keep the change documentation-only: no agent migration, model-selection behavior, access rules, tier membership, review dispatch or retry behavior changes. | source.md:11 | Task 1 (0.6111) |
| INF-009 | Use stable links and symbols where practical | source.md:11 | none (best Task 1 0.3333) |
| INF-010 | date/recheck counts | source.md:11 | Task 1 (1.0000) |
| INF-011 | do not copy tier-content model names | source.md:11 | Task 1 (0.6667) |
| INF-012 | run the existing model-policy regression test after the edit | source.md:11 | Task 2 (0.7143) |
| INF-013 | Mark #916's actual migration as pending, not the already-shipped #915 policy | source.md:11 | Task 1 (0.8182) |
| INF-014 | the orchestrator will append the story's Decided block separately | source.md:11 | none (best Task 1 0.2857) |
| INF-015 | Preserve the story's `/sc:workflow --depth quick --handoff none` → `/sc:implement` route; the accuracy analysis is evidence for that plan, not a reason to add research, troubleshooting or a new spec stage. | source.md:13 | none (best Task 1 0.3043) |
| INF-016 | These values identify requested tiers, not proven served backends, and must not be generalized to owners without access to those tiers. | source.md:15 | none (best Task 1 0.5455) |
| INF-017 | do not report #916's future converted/inherit counts as already implemented | source.md:15 | none (best Task 1 0.5000) |
| INF-018 | Current #915 policy and route must stay; historical mapping, failover details, precise retry workaround, review-seat explanation and fragile references need the remaining refresh. | source.md:21 | none (best Task 1 0.5000) |
| INF-019 | Read-only source for conditional alias exports ending in `[1m]`; preserve owner-access and inherited-value qualifications. | source.md:22 | Task 1 (0.8571) |
| INF-020 | Configuration does not prove live availability. | source.md:23 | Task 2 (0.6000) |
| INF-021 | Read-only evidence for named fallback, counted/immediate switches, image/effort rejection, context eligibility and sampled served-model logging. No proxy changes. | source.md:24 | Task 1 (0.8000) |
| INF-022 | Link to its tier-table heading instead of duplicating tier-content model names. Preserve #915's added route and attribution section. | source.md:25 | Task 1 (0.6250) |
| INF-023 | Shared with #915/#926; keep any companion wording documentation-only and work sequentially. | source.md:25 | none (best Task 2 0.4545) |
| INF-024 | Six gateway-tier aliases versus three review-seat labels; 14 display-name entries are not a served-model inventory. Preserve #915's gateway note and all runtime data; no alias/model-list changes. | source.md:26 | Task 1 (0.6786) |
| INF-025 | Primary ladder launches all advisers on `opus`, with non-Claude picks marked `family-fallback`; fallback ladder uses the chosen rung's alias. Document this distinction, do not change it. | source.md:27 | none (best Task 1 0.5238) |
| INF-026 | Counts distinct alias-variable values, not independent backends. Describe diversity without asserting or changing reflect's default; #927 owns that change. | source.md:28 | none (best Task 1 0.5556) |
| INF-027 | Read-only policy authority and required regression gate: `uv run pytest tests/skills/test_model_alias_policy.py`. | source.md:29 | none (best Task 1 0.5625) |
| INF-028 | Ordinary agents may use maintained IDs; skill/command frontmatter remains alias-only; exact worker/owner pins stay. | source.md:29 | Task 1 (0.6250) |
| INF-029 | Existing export-substring assertions also match values carrying `[1m]`; no policy relaxation is needed. | source.md:29 | none (best Task 1 0.4615) |
| INF-030 | Dated inventory only. Do not migrate files or insert `inherit`; #916 remains OPEN and owns that work. | source.md:30 | none (best Task 1 0.2308) |
| INF-031 | Its older "not yet in force" language needs explicit reconciliation with shipped #915, not reversal of the merge. | source.md:31 | none (best Task 1 0.2727) |
| INF-032 | None expands #922 into behavior changes. | source.md:32 | none (best Task 1 0.2000) |
| INF-033 | #917 consumes the reference rather than duplicating the alias mapping. | source.md:32 | none (best Task 1 0.5714) |
| INF-034 | Served identity and excluded-tier downstream acceptance remain unverified, as #915 already records. | source.md:39 | none (best Task 1 0.5455) |
| INF-035 | The external evaluation-notes file in another worktree and present local defaults-file line contents are Not known yet. | source.md:39 | none (best Task 1 0.4615) |
| INF-036 | adds one short "decided on 2026-11-27, not yet in force" list quoting D1, D4, D6, D7, D10 and D12 from the issue 915 comments. | source.md:43 | Task 1 (0.6500) |
| INF-037 | The policy sentences about what a primitive may name stay marked pending. | source.md:43 | none (best Task 1 0.2500) |
| INF-038 | No model names of tier contents are copied into the page. | source.md:43 | Task 1 (1.0000) |
| INF-039 | If 915 lands first, the same person rebases. | source.md:43 | none (best Task 1 0.1667) |
| INF-040 | Where the answer says the issue owner decides, Clay decides at the start of the story: record the answer here and in the pull request. | source.md:43 | none (best Task 2 0.2308) |
| INF-041 | #915, #922 and #926 all edit MODEL-TIERS.md and review-tiers.default.json (same owner, Clay): one pull request or run in sequence; #926 records the check once. | source.md:45 | none (best Task 2 0.5000) |
| INF-042 | Preserve the historical block above verbatim. | source.md:49 | none (best Task 1 0.2000) |
| INF-043 | Describe shipped policy as current, and #916's agent migration alone as pending. | source.md:49 | Task 1 (0.9000) |
| INF-044 | Include a short dated decision list with quotes read from #915 comments and distinguish implemented policy from deferred migration; do not undo the merge or claim runtime proof. | source.md:49 | none (best Task 1 0.4500) |
| INF-045 | Use stable symbol/heading links rather than test/source line numbers. Link the tier table rather than copying tier-content model names. | source.md:50 | Task 1 (0.6471) |
| INF-046 | Any agent counts are dated observations, not a migration promise. | source.md:50 | Task 1 (0.6250) |
| INF-047 | Make the smallest documentation-only companion clarifications in MODEL-TIERS.md and the review JSON note: explain suffixed alias requests and review-seat labels without changing tier contents, alias values, model ordering, runtime access or dispatch. Preserve #915's added sections and note. | source.md:51 | Task 1 (0.6452) |
| INF-048 | #926 owns the shared model-tier check; this story runs its targeted model-policy and documentation-related tests, not that later story's broader check. | source.md:51 | Task 2 (0.6471) |
| INF-049 | Record them in this story and the pull request; continue without an open-scope pause. | source.md:52 | none (best Task 2 0.2222) |

POSTSCRIPT: The independent evidence-validator re-read all 49 quote rows; all matched and none was dropped. The union counts therefore remain 23 matched and 26 lexical misses out of 49.

## Deviations

### Finding F1: Include the coupled golden fixture and its test

- **Label and grade:** HIGH, Blocking (Decision). Verdict: FAIL for the original plan.
- **Location:** .dev/tasks/to-do/TASK-WF-issueSummary-20261129-171648/TASK-WF-issueSummary-20261129-171648.md:22,44,49.
- **Mapped tasklist item:** Task 2.
- **Spec section:** source.md:51 requires the companion note clarification.
- **Evidence:** src/superclaude/cli/review/panel.py:579-582 hashes the complete parsed object. tests/review/test_review_panel_reflect_profile.py:75-91 pins that hash and the serialized resolutions against tests/review/fixtures/panel-golden-packaged-tiers.json. The plan requires changing the note but excludes that fixture and omits its consumer test.
- **Classification:** Pre-execution plan coverage gap, not an already-executed Drift or Regression.
- **Affected action:** Delivering the required note clarification without breaking the existing pinned-hash acceptance check.
- **Default remediation:** Permit only the coupled packaged-tiers golden regeneration as test data, reconcile the documentation-only scope, and add the pinned-profile test. Regenerate after the final note edit; preserve frozen fixtures and all parsed review JSON outside the note. The hash changes by design.

### Finding F2: Parsed equality wording

- **Label and grade:** LOW, Note. The plan's phrase "byte-for-byte unchanged in parsed form" mixes byte and object equality. The existing parsed-equality acceptance check gives the intended meaning. This changes no outcome and must not trigger a repair.

### Review limits

The adversarial merge completed with measured agreement 1.0, but the same blocker was seeded in all briefs. Comparison agents used the same default model, observed backend/vendor identities are unknown, and calibration diversity is degraded. The three independent calibration values are 0.83, 0.88 and 0.88; their mean is 0.8633. The comparison recorded these scores without weighting its selection formula. Reflect therefore reports partial review quality, not an independent multi-backend validation claim. The real comparison outputs are under merge/adversarial/; adversarial/merged-verdict.yaml is its consumer-location projection.

The six selected baseline checks passed in artifacts/baseline-dependent-tests.log. No product edit or post-edit verification occurred during this pre-review. Medium invariant-probe cautions about regeneration order and documentation-only wording are covered by the F1 repair, not additional blocker counts.

## Inferred-claim audit

- citations_inferred: 0
- Inferred-fraction: 0 (no uncited inferential claim is being used as load-bearing evidence).

## Recommendations

### Recommendation R-001: Repair Task 2 on a private plan copy

- **File:** .dev/tasks/to-do/TASK-WF-issueSummary-20261129-171648/TASK-WF-issueSummary-20261129-171648.md.
- **Change:** Follow workflow's surgical-copy route for F1 only: permit tests/review/fixtures/panel-golden-packaged-tiers.json maintenance and add tests/review/test_review_panel_reflect_profile.py to the checks. Keep runtime selection, frozen fixtures and other JSON data unchanged.
- **Verifier:** Independent changed-lines re-review confirms F1 resolved; after implementation, `uv run pytest tests/review/test_review_panel_reflect_profile.py` passes against the final note and regenerated golden.
- **Linked finding:** F1.
- **Priority:** P1.

The non-blocking wording note is recorded only. The top-level story already authorizes recommended scope answers and continuing without a scope-question pause.
