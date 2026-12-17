# Description given to /sc:issue --create

Stop /sc:reflect from defaulting its orchestrator model to Opus

## Problem

`superclaude reflect run` falls back to the Claude Code alias `opus` when `ANTHROPIC_MODEL` is not set: `_DEFAULT_MODEL = "opus"` at `src/superclaude/cli/reflect/commands.py` line 37, used at line 365 (`model = os.environ.get("ANTHROPIC_MODEL", "").strip() or _DEFAULT_MODEL`). In a ccsession tier workspace `opus` resolves to `claude-gw-tier1a`, whose first model is Claude Opus 5.5, the priciest model in Tiers 1 to 4 (`src/superclaude/skills/ccsession-tag/MODEL-TIERS.md`). The standing owner rule is never to default to Opus.

A policy test pins the default: `test_reflect_default_model_is_an_alias` in `tests/skills/test_model_alias_policy.py` asserts `commands._DEFAULT_MODEL in ALIASES` (the aliases `opus`, `sonnet`, `haiku`, `inherit`).

## What we want

Reflect's default orchestrator model is no longer Opus. A person who wants Opus on a run can still get it by setting `ANTHROPIC_MODEL`. The owner decided this on 2026-11-27 as decision D11 of the brainstorm on issues 915 and 916 ("change it", through a separate issue so it stays outside those two).

## Constraints

- Keep reflect's alias-only launch contract separate from gateway dispatch: reflect launches with an alias, and the three `ANTHROPIC_DEFAULT_*_MODEL` variables decide the tier (`src/superclaude/cli/reflect/runner.py` counts them in `count_model_aliases` for the Tier-2 reviewer-diversity decision). The change must not break that count.
- The replacement default is a choice to make with the owner (for example `sonnet`, or the caller's model). Not decided here.
- `tests/skills/test_model_alias_policy.py` and `docs/testing/v5.0.0/user/D12-reflect.md` (which expects the alias default) must match the new default.

## Related (not in scope here)

- Issue 915 (agent calls accept ccsession model ids) and sub-issue 916 (agent refactor); the owner decisions are recorded in the comment at https://github.com/IronbellyOrg/IronClaude/issues/915#issuecomment-7228132969.
- UNVERIFIED observation: the `sc-adversarial-protocol` skill text names "opus preferred" for its debate orchestrator and `model: "opus or sonnet (highest available)"` for its merge executor. Whether that is a real launch value or prose is not known; owner decision D12 accepted per-call aliases in skills as exceptions.
- Issue 384 (aliases, closed), issue 546 (model-policy hook, closed not planned).
