<!-- /sc:issue feature template (simple). Copy to <D>/issue-body.md and fill every placeholder in place. Keep every heading. Write "Not known yet" under a heading when the description and the codebase pass give nothing; never invent a fact. The exception is ## Priority, ## Fix approach and ## Test plan: fill them at every depth from the codebase pass, never write "Not known yet" there, and state any assumption in the section (rules in refs/create.md). -->

## Feature Summary

Stop `/sc:reflect`'s `superclaude reflect run` wrapper from defaulting its orchestrator to Opus.

## Problem Statement

When `ANTHROPIC_MODEL` is unset or blank, `src/superclaude/cli/reflect/commands.py:37,365` falls back to `opus`. In a ccsession tier workspace that alias resolves to `claude-gw-tier1a`, whose first model is Claude Opus 5.5, the priciest model in Tiers 1 to 4 (`src/superclaude/skills/ccsession-tag/MODEL-TIERS.md`). The standing owner rule is never to default to Opus. The owner decided to change this on 2026-11-27 as decision D11 of the #915/#916 brainstorm, in a separate issue.

## User Story

As an operator running reflect, I want its orchestrator not to default to Opus, so that it follows the owner's model policy.

## Proposed Solution

Choose a non-Opus default with the owner. Preserve explicit `ANTHROPIC_MODEL` precedence, including an explicit request for Opus. Keep the alias-only reflect launch contract separate from gateway dispatch: the three `ANTHROPIC_DEFAULT_*_MODEL` variables select tiers and `count_model_aliases` uses them for the Tier-2 reviewer-diversity decision; do not break that count.

**Open question for the owner:** Should the replacement default be `sonnet` or inherit the caller's model, or another appropriate choice? No choice has been made. If inheritance is chosen, verify how it works through reflect's non-empty model validation and `--model` launch path rather than assuming that an `inherit` string has the desired runtime behavior.

## Acceptance Criteria

- [ ] With `ANTHROPIC_MODEL` unset or blank, reflect no longer defaults to Opus and uses the owner's chosen behavior.
- [ ] Explicit `ANTHROPIC_MODEL=opus` remains usable and takes precedence.
- [ ] Reflect's alias-only launch contract and `count_model_aliases` Tier-2 diversity behavior remain intact.
- [ ] Update the default and the explanatory comment block, policy tests, and D12 manual guide to match the chosen behavior.

## Out of Scope

Issues #915 and #916 are separate work. The unverified observation that `sc-adversarial-protocol` says "opus preferred" for its debate orchestrator and `model: "opus or sonnet (highest available)"` for its merge executor is not in scope; whether this is a real launch value or prose is unknown. Owner decision D12 accepted per-call aliases in skills as exceptions.

## Components Affected (from `/sc:analyze`)

- `src/superclaude/cli/reflect/commands.py:26-37,365` — fallback, explanation and environment precedence.
- `src/superclaude/cli/reflect/runner.py:41-43,291-303,496-506,665` — alias counting and constructed `--model` argument.
- `src/superclaude/cli/reflect/config.py:298-301` — rejects an empty model; relevant if inheritance is chosen.
- `tests/skills/test_model_alias_policy.py:24,176-188` — `test_reflect_default_model_is_an_alias` asserts membership in `ALIASES` (`opus`, `sonnet`, `haiku`, `inherit`), so it currently permits Opus; the D12 test only excludes the old dated model.
- `docs/testing/v5.0.0/user/D12-reflect.md:223-243` — manual default expectation currently shows `--model opus`.

Codegraph and Auggie MCP tools were unavailable; the quick pass used Read and Grep. Static analysis only; no runtime tests were run.

## Related Issues/PRs

- #915 and #916 — brainstorm and agent model-ID work; decision D11: https://github.com/IronbellyOrg/IronClaude/issues/915#issuecomment-7228132969
- #384 — aliases, closed; #546 — model-policy hook, closed not planned.
- #922 — model alias reference documentation.
- #390 — reflect launched through the ccsession shim, closed.

## Priority

Medium: planned feature; setting `ANTHROPIC_MODEL` provides a workaround for the unwanted default.

## Fix approach

Repo: IronbellyOrg/IronClaude. Base branch: integration.

Commands, in order: `/sc:workflow`, then `/sc:implement`, then `/sc:pr-submit --monitor 3`. Assumption: the normal planned implementation workflow is appropriate after the owner chooses the default.

Steps, in order:

- Step 1: Ask the owner to choose the default; inspect `src/superclaude/cli/reflect/config.py` and `runner.py` for the selected option's launch behavior.
- Step 2: Update the fallback and comment in `src/superclaude/cli/reflect/commands.py`, preserving explicit override and alias counting in `runner.py`.
- Step 3: Update `tests/skills/test_model_alias_policy.py`, relevant reflect CLI tests, and `docs/testing/v5.0.0/user/D12-reflect.md` to match; verify the entire regression gate.

## Test plan

- Tests to add or change: strengthen `test_reflect_default_model_is_an_alias` to exclude Opus by default and reflect the chosen option; update `test_d12_manual_test_does_not_pin_the_old_reflect_model` as appropriate. Add CLI coverage for unset and blank override, explicit Opus override, launch argument behavior, and unchanged alias-count diversity. Assumption: use existing reflect test fixtures to avoid live model calls.
- Regression gate: full `uv run pytest`, `make lint`, and `make verify-sync`.
- How a reviewer verifies: run `uv run pytest tests/skills/test_model_alias_policy.py tests/cli/reflect/`, then the regression gate; all pass and the D12 print-command expectation matches the owner-selected default.

<!-- sc:issue:create template=issue-feature-simple -->
