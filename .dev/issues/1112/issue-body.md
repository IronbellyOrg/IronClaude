<!-- /sc:issue feature template (simple). -->

## Feature Summary

Evaluate confidence-calibrator consistency across repeated reflection-card scoring and models, build a comparable Jev confidence checker, and brainstorm review-panel alternatives.

## Problem Statement

The confidence-calibrator agent re-grades a reflection card on the five-dimension rubric in sc-reflect-protocol Waves 1D and 3C. No measurement of its consistency or accuracy exists. This follows an owner question on 2026-12-03 about how Tier 1 calibration works and how consistent and accurate it is.

## User Story

As the owner, I want measured confidence-checking results and alternatives, so that I can assess consistency, accuracy, speed and cost rather than guess.

## Proposed Solution

Use the same three cards and reflection rubric for repeatable comparisons. For each run record the five dimension scores, mean C, escalation recommendation, tokens, wall time and cost; record failures separately. Judge consistency by the spread across 12 repeats per card per model and agreement across models. Design the measurement and reporting as part of the work, without assuming numeric thresholds. Compare accuracy against a human-graded reference if one is supplied; do not conflate agreement with accuracy.

The reflection rubric names citation grounding, coverage completeness, deviation-classification clarity, risk surface coverage and recommendation actionability. Reflect's section 5 decision also uses structural signals and overrides, so capture the same decision inputs with each card when recording its escalation recommendation. Its calibrator-selection rule prefers a model class disjoint from reviewer classes and records degraded diversity when unavailable.

## Acceptance Criteria

- [ ] Score the same 3 cards 12 times.
- [ ] Repeat this with 8 different models, tier1b models and below.
- [ ] Install and invoke Jev skills to build as identical as possible a confidence checker using Jev instead of an LLM.
- [ ] Brainstorm how the review panel engine could be repurposed to replace confidence-calibrator using single, dual to 3 model panels to accomplish the same results but faster, cheaper and with more reliability.

## Out of Scope

Not known yet.

## Components Affected (from `/sc:analyze`)

- `src/superclaude/agents/confidence-calibrator.md` — installed agent also supports a separate six-dimension troubleshoot rubric; use the reflection rubric for this evaluation and resolve any contract mismatch rather than silently substituting it.
- `src/superclaude/skills/sc-reflect-protocol/SKILL.md` and `src/superclaude/skills/sc-reflect-protocol/refs/reflection-rubric.md` — Waves 1D and 3C, five scoring dimensions, decision inputs and model-diversity rule.
- `src/superclaude/skills/ccsession-tag/ccsession-models.json` and `src/superclaude/skills/ccsession-tag/MODEL-TIERS.md` — ccsession profiles and tier reference; the latter identifies the Coder workspace tier slots.
- `src/superclaude/cli/review/panel.py`, `panel_cmd.py`, `data/review-tiers.default.json` and `data/review-panel.wonsol.json` — panel resolution, tiers and template for the brainstorm.
- Jev plugin and skill installation are covered by #553; typed-question comparisons and safety patterns are described in #609, #611, #612, #994 and #995.

Static quick pass used Glob, Grep and Read because codegraph lookup and Augment/auggie tools were unavailable. Codegraph: index_state=fresh, checked_at=2026-12-03T02:39:17Z; degraded: graph:unlisted; access: CLI readiness only. No tests or live model calls were run.

## Related Issues/PRs

- #602 — refactor confidence-check.
- #553 — default installation of the Jev skill plugin.
- #609, #611 and #612 — Jev preflight, measured comparison and conditional standalone preflight.
- #994 and #995 — Jev and combination evaluation arms.
- #1042 — review engine adversarial debate merge strategy.

## Priority

Medium: planned feature, the Priority rule set's Medium trigger.

## Fix approach

Repo: IronbellyOrg/IronClaude. Base branch: integration.

Commands, in order: `/sc:brainstorm` for the panel alternatives; `/sc:design` for the chosen evaluation and checker design; `/sc:workflow` for the plan; `/sc:implement` for the approved plan; `/sc:pr-submit --monitor 3` after verification.

Steps, in order:

- Step 1: Inspect the reflection protocol, its rubric and the installed calibrator contract. Select and freeze three cards, their supporting evidence and decision inputs; specify run isolation, failures, measurements and comparison methods before scoring. Assumption: accuracy requires a human-graded reference for these three cards; request that reference without assigning its ownership.
- Step 2: Read `ccsession-models.json`, `MODEL-TIERS.md` and the current workspace tier slots, then pick eight available distinct models from tier1b and below; record actual model identities and any unavailable model. Run 12 independent scores per card per model and preserve scores, C, decisions, tokens, elapsed time and cost. Report per-model repeat spread and cross-model agreement without inventing cutoffs.
- Step 3: Follow #553 and the installed TypeSafe skill's instructions to install and invoke Jev, then construct the closest practical checker for the reflection rubric; document differences and compare it using the same cards and measurements. Never record credentials. Owner ruling 2026-12-03: the earlier limit that live Jev runs use public fixtures only is lifted, so the cards need not be public or scrubbed; the budget cap, Claude Code only, no Codex and the key rule still apply.
- Step 4: Brainstorm single-, two- and three-model replacements using the panel resolver and `@wonsol` template as starting points; compare candidate speed, cost, reliability, independence and decision behavior, and record open questions rather than asserting gains.
- Step 5: Implement and document the approved evaluation and checker design, retain auditable results, and submit after the test gates pass. Assumption: the panel work is a brainstorm, not an authorization to replace the production calibrator.

## Test plan

- Tests to add or change: Assumption: add offline tests alongside the eventual evaluation/checker implementation, with mocked model and Jev responses. Verify five scores and arithmetic mean, repeated-run grouping, agreement calculation, decision inputs, failed calls, missing measurements, model selection and reference comparison; ensure the Jev checker exposes differences instead of fabricating missing results.
- Regression gate: run the new offline tests, `uv run pytest`, `make lint` and `make verify-sync`; record failures separately. Offline tests must not make paid or live provider calls.
- How a reviewer verifies: inspect the frozen inputs and human reference if supplied, run records and model identities; recompute means, 12-run spreads and agreement, and verify recorded decisions, tokens, wall time, cost and errors. Review the Jev invocation evidence and the single-, two- and three-model brainstorm; no measured result is presumed before the runs.

<!-- sc:issue:create template=issue-feature-simple -->
