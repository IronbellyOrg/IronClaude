## Feature Summary

Research and add multi-model capability for the review panel grader and judge. Determine whether smaller model panels can grade as reliably as Opus, and preserve independence between grader and judge.

## Problem Statement

The description reports that the planned Decide skill's deep judge and constant grader both use Claude Sonnet 5.5, so the grade is not independent. The interim choice records the overlap and exempts the grader from the collision warning.

## User Story

As a review panel user, I want independent, reliable grading so that review results can be trusted across reflect, workflow plan reviews, and the planned Decide skill.

## Proposed Solution

Research feasibility, cost and advantages of 2-3 smaller-model grader panels using consensus or an average. Evaluate 1-3 model panels made from 1x or 2x combinations of different tier 1b through tier 5 models, comparing small panels with large models. First determine whether larger models are needed for results as consistent as Opus; then determine whether combinations of smaller models match Opus and at what time and token cost. Use five Opus runs as the gold standard. Cost alone must not remove an option.

If quality and reliability are sub-par and a tier 1b model is needed, use 2-3 grader templates with different models selected from the evaluation: prefer GLM/Qwen if they perform as well as Opus; otherwise choose among Sonnet, Sol and Wonder. Select the grader according to the judge so it is always from a different model family.

## Acceptance Criteria

- [ ] Freeze evaluation scorers, arms and cases by hash before any scored call; record the hashes and results.
- [ ] Establish the gold standard with five Opus runs and compare the requested 1-3 model, 1x or 2x tier 1b through tier 5 combinations, including consensus or average for 2-3 smaller-model graders.
- [ ] Report feasibility, quality, reliability, advantages, elapsed time and token cost, resolving the two hypotheses in the stated order.
- [ ] Add the evaluated multi-model grader and judge capability to the shared review engine; if the fallback is needed, implement the specified 2-3 templates and ensure the grader and judge always use different families.
- [ ] Cover the review engine used by `/sc:reflect` default Tier 2, `/sc:workflow` plan review and planned Decide issue #917.

## Out of Scope

Not known yet.

## Components Affected (from `/sc:analyze`)

- VERIFIED: `src/superclaude/cli/review/panel.py` validates and resolves tier-based panel slots; its reflect profile limits reviewers to three.
- VERIFIED: `src/superclaude/cli/review/panel_cmd.py` exposes panel validation and resolution, with class exclusion and strict distinctness.
- VERIFIED: `tests/review/test_review_panel.py` covers panel schema and tier validation.
- Codegraph: index_state=fresh, checked_at=2026-12-17T19:07:21Z; access=cli; degraded: graph:unlisted. MCP graph and Auggie tools were unavailable; this quick pass used Glob, Grep and Read.

## Related Issues/PRs

- #992 (CLOSED): Related. It covers the shared review panel, but does not establish the same grader-panel evaluation work.
- #917 (OPEN): Decide skill context, Track B section 18.10 item 1, as named in the description.
- #531: Shadow Run Module context, as named in the description; state not known yet.

## Priority

Medium: planned feature.

## Fix approach

Status: proposed at filing; not an approved plan.

Repo: IronbellyOrg/IronClaude. Base branch: integration.

Allowed files: `src/superclaude/cli/review/`, `tests/review/`, and evaluation assets under `tests/review/`; estimated diff under 1,500 changed lines. Assumption: this boundary and estimate suffice until the checked plan identifies the actual integration points. Stop and ask first if work must leave these allowed files, needs a GitHub write, or breaks a test that pins existing wording.

Commands, in order: `/sc:workflow`, `/sc:implement`, `/sc:pr-submit --monitor 3`.

Steps, in order:

1. Inspect `panel.py`, `panel_cmd.py`, and the review consumers to locate grader and judge selection and write a checked plan. Assumption: existing panel slot resolution can be reused where appropriate; the exact integration is not yet verified.
2. Design and hash-freeze scorers, arms and cases in evaluation assets under `tests/review/` before scored calls; run the five Opus baseline runs, then the requested model comparisons in hypothesis order and record results.
3. Implement the evidence-supported capability and, if required, different-family fallback selection in `src/superclaude/cli/review/`; extend `tests/review/` for panel combinations, family separation and regression coverage.

Drawback: the evaluation requires model calls and may leave model selection dependent on observed results.

Rollback: revert the implementation and evaluation changes together.

## Test plan

- [ ] `uv run pytest tests/review/test_review_panel.py -v`: add panel combination and grader-family selection tests, including one that fails before the change; assumption: these tests can be placed in this existing file.
- [ ] `uv run pytest tests/review -v`: run the review engine regression tests and verify evaluation hash-freezing and results checks added there.
- [ ] `uv run pytest`: run the full test suite.
- [ ] `make lint`: pass lint and architecture checks.
- [ ] `make verify-sync`: pass the sync check.
- [ ] `git diff --cached --name-only`: verify staged changes are limited to the allowed files.
- [ ] `uv run pytest tests/review/test_review_panel.py -v`: reviewer confirms the new family-separation and model-panel tests pass; independently inspect recorded hash-frozen evaluation results and the five-run baseline.

<!-- sc:issue:create template=issue-feature-simple -->
