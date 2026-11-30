---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: quick
slug: TASK-WF-issueSummary-20261130-031007
version: "1"
priority: Medium
created_date: "2026-11-30"
---

# Replace the active GLM and Qwen models

Source: ./source.md
Goal: Active profiles, picker entries and packaged review tiers select verified `glm-5.4` and `qwen4-max` in their predecessors' positions, with current references and one shared check for issues 915, 922 and 926.

## Constraints
- Replace exactly `glm-5.3` and `Qwen3.8-max`; preserve unrelated IDs, ordering, tier slots/access, routing code, exact worker pins, review seats and the merged #935/#941 attribution rules. A named ID is not a pin; production fallback and evaluation INVALID rules stay unchanged.
- Preserve frozen fixtures, dated observations, earlier task packages and old benchmark/pricing measurements. Never relabel old metrics as measurements of the new models. Keep GLM-5.3-Flash, Qwen/Qwen3-Max and qwen3-coder-plus untouched.
- Retain configured profile/picker context values of 1,000,000. Maximum backend limits remain UNVERIFIED because gateway metadata supplies none; no giant-context probe, invented metadata or new research framework.
- Coder defaults are coordination only. Do not change the installed environment or another repository; document old deployed IDs and the owner-filed follow-up proposal. Do not claim deployed tiers changed.
- Apply recommended scope answers under the standing rule; retain them in the story and pull request. No plan-approval stop is required. Commit/push/PR happen only after implementation, outside this plan executor; never merge.
- Edit canonical source and the explicitly named plugin mirror only. Sync generated development copies, but never stage generated `.claude/` files or `.dev/issues/`. Always stage `.dev/tasks/`, including this package and its artifacts.

## Phase 1: Consistent packaged model data

## Task 1: Replace the two models and update their regression coverage

Implement the source's live-data boundary in `src/superclaude/skills/ccsession-tag/ccsession-models.json` and `src/superclaude/cli/review/data/review-tiers.default.json`: replace native IDs and current display names in place, leaving unrelated data/order unchanged. Advance the bundled model-data version above `2026-11-11.1` so `models.py:load` does not prefer an equal-version old cache. Advance the review-data version for its content change, retaining its schema and gateway note.

Update package-dependent assertions/fake catalogs in `tests/unit/test_ccsession_tag.py`, `tests/unit/test_ccsession_tiers.py`, `tests/skills/test_model_alias_policy.py`, `tests/review/test_review_panel.py` and `tests/review/test_review_panel_live7.py`. Add the smallest focused cross-data consistency assertion, with current labels/classes/order, retained windows and unrelated Qwen preservation, plus bundled-version precedence over the predecessor cache. Include both old and new IDs in a fake catalog so curation actually selects the new pair. Keep genuine unknown/native/malformed/review-seat rejection cases and exact worker pins. Do not rewrite intentionally historical/synthetic cases solely for string consistency.

Refresh only `tests/review/fixtures/panel-golden-packaged-tiers.json` from the existing deterministic `golden_panel`, `panel.load_tiers`, `panel.sha256_json` and `panel.resolve` path exercised by `tests/review/test_review_panel_reflect_profile.py`; preserve frozen data/golden files unchanged. No new runtime resolver or golden generator is needed. Record targeted test output under `./artifacts/t1-tests.log`.

Acceptance criteria:
- Profiles `glm`/`qwen`, picker show/large-context/display entries and review tiers 2/2b/3 use exact `glm-5.4` / `qwen4-max`, with GLM 5.4 / Qwen 4 Max labels and glm/qwen classes. Relative positions, all unrelated models, stable env slots, aliases and gateway attribution/review-seat note are preserved; old active IDs are absent from those two data files.
- Existing configured profile context/compact windows and picker large-context membership are retained, not presented as measured backend maxima. The newer bundled version wins against a valid cache carrying predecessor-version data through the unchanged loader.
- Runnable focused assertions cover cross-data agreement, aliases/curation with both old and new catalog IDs, retained windows, unrelated IDs and cache precedence. New maintained agent aliases are accepted; real unknown/native/malformed/review-seat IDs and exact owner pins retain rejection/protection coverage.
- Run `uv run pytest tests/unit/test_ccsession_tag.py tests/unit/test_ccsession_tiers.py tests/review tests/skills/test_model_alias_policy.py tests/skills/test_implement_launch_alias.py`; record the actual outcome. Packaged golden hash/resolutions match the existing resolver; frozen fixture/golden files remain byte-identical to HEAD. Resolve any in-scope regression before completion; record unrelated failures honestly without widening the fix.

## Phase 2: Accurate current references and shared evidence

## Task 2: Publish current model references and one combined check record

Depends on: Task 1

Update current model descriptions in `src/superclaude/skills/ccsession-tag/MODEL-TIERS.md`, its `README.md`, `docs/reference/review-panel-live7.md`, and the current model-ladder explanation in `src/superclaude/skills/sc-implement-protocol/refs/retry.md` plus `plugins/superclaude/skills/sc-implement-protocol/refs/retry.md`. Preserve dated decisions and old score/price rows as historical; mark replacement scores/prices unknown rather than carrying old numbers into current tier summaries. Explain retained context configuration and the unverified maximum limits, and separate desired package contents from old deployed Coder slots. Preserve the #935/#941 named-request attribution and review-seat distinctions.

Preserve `.dev/issues/926/gateway-observations.json` byte-for-byte as `./artifacts/gateway-observations.json`. Preserve the supplied analysis/accuracy evidence as byte-exact supporting snapshots under `./artifacts/claim-evidence/` (analysis, accuracy and scout); keep source.md unchanged. Deliver `./artifacts/model-tier-check.json` as the one combined #915/#922/#926 check record pointing to the gateway observations and actual regression outputs, separating verified catalog/response names from unverified windows/Agent discovery, and making no quality-score claim. Include the Coder follow-up proposal and exact old/new spelling vectors for #917/#924/#10554. Keep `.dev/iterations/iteration-3/stories/926.md` decisions and the later PR aligned; do not file the separate Coder issue.

Run `make sync-dev`, `make verify-sync`, `make lint` and full `uv run pytest`, saving actual outputs under `./artifacts/`. If a required check cannot run or has unrelated failures, preserve the exact failed attempt and cause, limit repairs to this story, and do not label that gate passed. The combined record must be usable by all three stories without repeating the gateway pilot. Do not add a verification-only task: these checks accompany the current-reference and shared-evidence deliverables.

Acceptance criteria:
- All named current references describe the new pair and unchanged relative tier positions, with explicit Coder deployment coordination. Dated old membership and old measured benchmark/price facts remain historical, unrelated variants remain unchanged, and no old metric is attributed to a new model. The retry mirror matches canonical text without changing rung/family rules.
- Retained profile/picker settings and external slot windows are called configured policy, not verified new backend support. Gateway absence of maximum-limit metadata is explicit, as are direct-response versus agent-file/backend-attribution limits. The named-ID-not-pin, evaluation INVALID, `[1m]` convention and review-seat distinctions from #935/#941 remain intact.
- The task package contains byte-identical gateway observations plus claim evidence, and one `model-tier-check.json` names issues 915/922/926, the exact replaced/replacement IDs, static agreement/ordering/history checks, actual targeted/full-suite/lint/sync outcomes, preserved configured windows with maximum support UNVERIFIED, and the owner-filed Coder follow-up proposal. No new gateway smoke is required or duplicated, and source.md remains unchanged.
- Run and retain outputs for sync, verify-sync, lint and full pytest. An unrun/failed check is explicitly unrun/failed with its cause, never silently treated as success. Search/diff confirms only live current descriptions and applicable tests changed; frozen/historical artifacts, runtime code, unrelated model variants, pins and routing behavior are preserved. Stage task artifacts but no generated `.claude/` or `.dev/issues/` files.
