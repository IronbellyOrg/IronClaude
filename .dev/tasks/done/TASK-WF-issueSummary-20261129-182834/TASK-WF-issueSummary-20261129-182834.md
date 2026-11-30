---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: quick
slug: TASK-WF-issueSummary-20261129-182834
version: "1"
priority: Medium
created_date: "2026-11-29"
---

# Refresh the current model environment reference

Source: ./source.md
Goal: Describe verified alias, selection and failover behavior without changing the model environment.

## Constraints

- Preserve the policy, agent-file route and attribution caveats shipped in PR 935 for issue 915. Its policy is current; issue 916's agent migration alone remains pending. Record the historical owner decisions without presenting the superseded pending premise as current.
- Documentation only (F1: except the golden test data named below): no agent migration, proxy/launcher changes, model-selection/access/window/retry/reflect-default changes, new dependencies or live model evaluation. Do not modify policy-test behavior or relax its boundaries.
- Do not copy model names from tier contents into the reference page. Link its maintained tier table instead. Use stable headings/symbols rather than source/test line numbers. Date any retained inventory.
- Limit delivery changes to docs/reference/model-aliases.md, documentation text in src/superclaude/skills/ccsession-tag/MODEL-TIERS.md and the gateway note in src/superclaude/cli/review/data/review-tiers.default.json, plus (F1) test-data regeneration of tests/review/fixtures/panel-golden-packaged-tiers.json only; runtime data and frozen fixtures stay unchanged. All JSON keys/values outside that note remain byte-for-byte unchanged in parsed form. The story decision annotation is already recorded separately.
- The merged PR 935 shared-file changes have been read and there were no open PRs on the shared files. Preserve them. Issue 926 owns the shared model-tier check; this work runs its targeted regression checks. Never merge. Stage .dev/tasks including artifacts, not .dev/issues or generated .claude mirrors.

## Phase 1: Make the reference describe current behavior

## Task 1: Refresh the model environment page

Update docs/reference/model-aliases.md from the launcher exports in src/superclaude/skills/ccsession-tag/ccsession, picker helpers in models.py and ccsession-models.json, named_fallback and retry branches in local-gateway-alias-proxy.py, count_model_aliases in src/superclaude/cli/reflect/runner.py, the Model ladder and Launch alias sections of src/superclaude/skills/sc-implement-protocol/refs/retry.md, tests/skills/test_model_alias_policy.py and issue 915 owner comments. Read these live sources before authoring their facts. Keep the existing Agent-call sentence compatible with tests/skills/test_implement_launch_alias.py:test_alias_set_matches_doc. Remove unsupported local defaults-file specifics and obsolete plan-relative claims.

Acceptance criteria:
- The mapping shows the three actual [1m]-suffixed OPUS/SONNET/HAIKU values observed on 2026-11-29, retaining per-owner access, tier-mode, inherited-value and next-launch refresh qualifications. Tier requests and named picker IDs are distinguished, with current tier contents linked through MODEL-TIERS.md's tier-table heading instead of copied names.
- The page explains immediate-switch versus counted server failures and default park growth, context eligibility, image/effort rejection without parking, gateway-unreachable behavior, named best-tier failover and no-allowed-tier forwarding. Preserve unknown downstream acceptance and requested-versus-served attribution limits, including the lack of log correlation and no proof from model self-identification.
- Preserve the shipped ordinary-agent maintained-ID permission, alias-only skill/command boundary, exact worker/owner exceptions and per-call Agent alias limit/agent-definition workaround. Quote the six requested decisions D1, D4, D6, D7, D10 and D12 from issue 915 comments with stable comment links and a 2026-11-27 decision date; distinguish current policy from pending issue 916 migration. Describe the actual T1-to-T2 worker fallback rather than claiming no worker fallback at all.
- Explain the primary retry ladder's opus launches and family-fallback marker separately from the fallback ladder's rung aliases. Explain that reflect counts distinct environment values, not proved backend diversity, without naming reflect's default. Explain six gateway-tier entries versus three review-seat labels, and date/recheck any agent counts without promising issue 916's future state.
- No brittle source/test line-number citations or unsupported local defaults-file values remain. Existing tests/skills/test_model_alias_policy.py and tests/skills/test_implement_launch_alias.py pass without policy relaxation; source links resolve. Save task-owned verification evidence under ./artifacts/.

## Phase 2: Keep the shared documentation consistent

## Task 2: Clarify alias requests and review-seat labels in the companion references

Depends on: Task 1

In src/superclaude/skills/ccsession-tag/MODEL-TIERS.md add a concise clarification that the launcher's default aliases request tiers using [1m] subject to owner access, that this suffix is not backend identity, and that review seats are not ccsession tiers. In src/superclaude/cli/review/data/review-tiers.default.json append the review-seat-versus-tier distinction to the gateway note only. Preserve the merged PR 935 route, evaluation invalidation and availability caveats. (F1) After the final note edit, regenerate only tests/review/fixtures/panel-golden-packaged-tiers.json; its pinned hash changes by design.

Acceptance criteria:
- Both companion references clearly distinguish review-seat-5a/5b/5c labels (legacy tier5a/tier5b/tier5c data keys) from ccsession tiers. MODEL-TIERS.md explains alias suffix/access without copying or changing tier membership or promising backend identity.
- Parsed review JSON differs from the baseline only at environments.gateway.note; no alias, model list, order, availability, stand-in or launch mapping changes. MODEL-TIERS.md retains PR 935's selection/failover section and unchanged tier contents. No new installed-primitive instruction uses a checkout-only src/superclaude path.
- Run the targeted policy and retry-alias tests and the relevant existing alias-export cases in tests/unit/test_ccsession_tiers.py, plus (F1) tests/review/test_review_panel_reflect_profile.py, whose 3 expected hashes in the golden fixture must match the final note. Confirm documentation-only scope and valid relative file/heading links. Save the observed checks under ./artifacts/; do not claim a live backend probe or issue 926's shared model-tier check ran.
