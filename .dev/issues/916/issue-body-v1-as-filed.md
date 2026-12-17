<!-- /sc:issue feature template (simple). -->

## Feature Summary

Refactor agents to use explicitly chosen ccsession model IDs rather than Claude Code aliases, allowing each model to be chosen and varied in evaluations. Apply the same rule to skills and commands that set a model.

## Problem Statement

The issue #384 policy of 2026-11-05 uses Claude Code aliases. As counted on 2026-11-27, `src/superclaude/agents/*.md` contains 50 Markdown files: 12 say `model: sonnet`, two say `model: opus` (`auggie-reviewer.md` and `eval-suite-author.md`), three pin tier IDs (`issue-worker-t1` to `claude-gw-tier1b`, `issue-worker-t2` to `claude-gw-tier2`, and `issue-worker-t3` to `claude-gw-tier2b`), and 33 have no `model:` line and inherit the caller's model. The 50-file count includes `README.md`. Because the aliases resolve to only three tiers, an agent cannot be pointed at a specific model and varied in an eval.

The owner's direction of 2026-11-27 is to choose agents' models explicitly using ccsession IDs. Risks to settle first: the owner must confirm the partial reversal of #384; an unserved pinned tier stops with `E-TIER-UNAVAILABLE` without alias fallback, affecting use outside tier workspaces unless fallback is defined; failover can serve a different model of the named ID's tier, so record the model actually served; and model-specific effort rejection (#516), context limits and tool-calling ability can break existing agents.

## User Story

As an agent evaluator, I want each agent's model explicitly selectable and variable, so that evaluations can compare models.

## Proposed Solution

**Depends on #915.** Do not start the refactor until the parent settles whether and how IDs work in agent files and agent calls, and what changes in `tests/skills/test_model_alias_policy.py`.

Give every agent a ccsession tier or named model ID and record the reason for each choice; do the same for any skill or command setting a model. Make explicit decisions for the two current `opus` agents, consistent with the standing rule never to default to Opus. First convert only the agents in the first three or four model configurations selected by the parent, validate them, then widen the conversion.

## Acceptance Criteria

- [ ] The owner confirms the new rule and its partial reversal of #384 before conversion.
- [ ] The decisions from #915 on IDs in agent files and calls and on the model policy tests are settled before the refactor starts.
- [ ] Every agent has an explicit ccsession tier or named model ID and a recorded reason; skills and commands that set a model follow the same rule.
- [ ] `auggie-reviewer.md` and `eval-suite-author.md` each receive an explicit model decision, with no default to Opus.
- [ ] Unserved-tier and non-tier workspace behavior, including whether a fallback is defined, is decided and verified rather than silently assumed.
- [ ] The model actually served is recorded when failover serves a different model from the named ID's tier.
- [ ] The selected models are checked for effort compatibility, context-window needs and tool-calling ability, including the #516 effort risk.
- [ ] The first three or four model configurations chosen by #915 are converted and validated before the conversion widens.

## Out of Scope

Not known yet.

## Components Affected (from `/sc:analyze`)

- `src/superclaude/agents/*.md` — agent definitions; the 50 Markdown files include `README.md`, which is not an agent definition.
- `src/superclaude/skills/sc-bare-review/SKILL.md` — the only `src/superclaude/skills/*/SKILL.md` file with a `model:` line, currently `sonnet`.
- `src/superclaude/commands/*.md` — no `model:` lines found in this direct command-file scope.
- `tests/skills/test_model_alias_policy.py` — enforces aliases and the existing tier-pin exceptions, and includes a specific audit-scanner assertion.
- `docs/reference/model-aliases.md` — documents the existing policy, mapping, exceptions and workspace behavior.

Quick analysis used Glob, Grep and Read; codegraph and Auggie MCP tools were unavailable.

## Related Issues/PRs

#915 (parent; dependency), #384, #488, #489, #516, #520, #549. Scout also identified possible related issues #393, #546, #408, #395, #517, #392, #737, #769, #879, #339, #609, #710, #523, #901, #834, #668, #512, #346 and #655.

## Priority

Medium: planned feature; this work is itself blocked by #915, but no downstream work blocked by this feature is established.

## Fix approach

Repo: IronbellyOrg/IronClaude. Base branch: integration.

Commands, in order: `/sc:workflow`, then `/sc:implement`, then `/sc:pr-submit --monitor 3`.

Steps, in order:

- Step 1: After #915 and owner confirmation, convert only agents in its first three or four selected model configurations in `src/superclaude/agents/*.md`; document their choices and settle the fallback, served-model and compatibility risks.
- Step 2: Widen the conversion to remaining agents and model-setting primitives including `src/superclaude/skills/sc-bare-review/SKILL.md`; update `tests/skills/test_model_alias_policy.py` and `docs/reference/model-aliases.md` to match the parent decision.
- Assumption: the workflow and implementation commands are appropriate once the parent decisions are available; the exact model choices and fallback remain owner/parent decisions.

## Test plan

- Tests to add or change: update `tests/skills/test_model_alias_policy.py` for the agreed ID policy, including its audit-scanner assertion; add coverage for explicit selections, the agreed unserved-tier behavior, served-model recording and model compatibility as applicable to the implementation.
- Regression gate: run the full suite with `uv run pytest`, lint with `make lint`, and synchronization verification with `make verify-sync`.
- How a reviewer verifies: run `uv run pytest tests/skills/test_model_alias_policy.py -v`, the regression gate above, and the implementation's agreed live checks for the first three or four configurations; pass means the checks succeed and recorded served models and fallback behavior match the settled decisions.
- Assumption: live validation is available in a suitable workspace; exact live commands depend on #915 and are not yet determined.

<!-- sc:issue:create template=issue-feature-simple -->

