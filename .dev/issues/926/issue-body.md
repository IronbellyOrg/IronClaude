<!-- /sc:issue feature template (simple). Copy to <D>/issue-body.md and fill every placeholder in place. Keep every heading. Write "Not known yet" under a heading when the description and the codebase pass give nothing; never invent a fact. The exception is ## Priority, ## Fix approach and ## Test plan: fill them at every depth from the codebase pass, never write "Not known yet" there, and state any assumption in the section (rules in refs/create.md). -->

## Feature Summary

Replace GLM-5.3 with GLM-5.4 and the old Qwen model with qwen4-max.

## Problem Statement

Not known yet.

## User Story

Not known yet.

## Proposed Solution

Update the configured models to GLM-5.4 and qwen4-max. The actual gateway identifiers and availability are not known yet; verify them before changing configuration.

## Acceptance Criteria

- [ ] The current GLM-5.3 and old Qwen model configuration is updated to the requested replacements using verified gateway identifiers.
- [ ] Relevant picker, profile and tier mappings agree, and existing unrelated model ordering is preserved.

## Out of Scope

Not known yet.

## Components Affected (from `/sc:analyze`)

- `src/superclaude/skills/ccsession-tag/ccsession-models.json:53-67,141-153,168-177`: current profile IDs are `Qwen3.8-max` and `glm-5.3`; both occur in picker lists.
- `src/superclaude/skills/ccsession-tag/MODEL-TIERS.md:11-14,43-45,189-193`: tier lists and coordination with the separate Coder workspace defaults.
- `src/superclaude/skills/sc-issue-protocol/refs/tiers.md:17`: historical explanation of the worker pin; preserve historical facts rather than blindly rewriting them.
- `src/superclaude/cli/review/data/review-tiers.default.json:7-9,20-27`: tier lists, display names and classes use the current IDs.
- `src/superclaude/cli/eval/suites/model_capability_matrix.yaml:28-33`: mentions `qwen3-coder-plus` as an example, not the current Qwen profile; do not assume it is the model to replace.
- `tests/unit/test_ccsession_tiers.py:60-85`: tier fixtures contain both current IDs.

A case-insensitive text search of `src/`, `docs/` and `tests/` found neither `glm-5.4` nor `qwen4-max` (including common separator variants); this does not establish gateway availability. Codegraph: index_state=fresh, checked_at=2026-11-27T19:53:47Z; access=cli, degraded: graph:unlisted; used Grep and Read. Auggie was unavailable.

## Related Issues/PRs

Not known yet. The scout duplicate search found no results.

## Priority

Medium: planned feature to update configured models.

## Fix approach

Repo: IronbellyOrg/IronClaude. Base branch: integration (the project `CLAUDE.md` Git workflow, lines 67 and 73).

Commands, in order: /sc:workflow, /sc:implement, /sc:pr-submit --monitor 3.

Steps, in order:

- Step 1: Verify gateway availability, exact IDs and model window metadata for the requested replacements; inspect current model configuration and Coder workspace defaults referenced by `src/superclaude/skills/ccsession-tag/MODEL-TIERS.md:11-14`. Assumption: the active Qwen model to replace is `Qwen3.8-max`; preserve tier ordering unless the verified configuration requires otherwise.
- Step 2: Update active profiles and picker entries in `src/superclaude/skills/ccsession-tag/ccsession-models.json`, review defaults in `src/superclaude/cli/review/data/review-tiers.default.json`, current tier documentation and applicable fixtures; coordinate the separate Coder defaults as needed rather than claiming this repo controls them. Preserve historical references and unrelated Qwen models. Assumption: the replacement models occupy the existing models' tier positions, subject to verified gateway support.

## Test plan

- Tests to add or change: update `tests/unit/test_ccsession_tiers.py` fixtures and add or adjust checks for profiles, picker entries and review tier mappings. Assumption: existing tier tests are the appropriate starting point; identify any additional affected tests during implementation.
- Regression gate: run `uv run pytest`, `make lint`, and `make verify-sync` after syncing generated development copies as required.
- How a reviewer verifies: run `uv run pytest tests/unit/test_ccsession_tiers.py` and the regression gate; passing tests and checks, plus a verified gateway model listing or live selection of each replacement, establish the update. Assumption: gateway verification is available to the implementer; if unavailable, report it as unverified.

<!-- sc:issue:create template=issue-feature-simple -->
