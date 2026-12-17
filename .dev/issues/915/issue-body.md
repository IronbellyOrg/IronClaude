<!-- /sc:issue feature template (simple). -->

## Feature Summary

Allow agent calls to accept ccsession model IDs as well as standard CC model aliases. An agent call and an agent file should be able to name a tier ID or a named model ID; humans and other skills and agents must be able to use it the same way.

## Problem Statement

Today an agent call (the `model` parameter of Claude Code's Agent tool) accepts only the Claude Code aliases `sonnet`, `opus`, `haiku` and `fable`, according to the documented interface. In a ccsession tier workspace the launcher maps `opus` to `claude-gw-tier1a`, `sonnet` to `claude-gw-tier1b`, and `haiku` to `claude-gw-tier2` (owner decision of 2026-11-05, #384). One session can run at most three or four different models through agent calls, while the company gateway serves 13 distinct models in Tiers 1 to 4.

The owner wants to run evals of agent roles across those models before choosing the final model configuration. The first consumer is the Decide module of the review engine. With aliases alone, five agent roles cannot each run on a chosen model.

### Known facts (verified 2026-11-27 unless marked)

- The Agent-call `model` parameter takes only aliases; agent-file frontmatter takes an alias, a full ID or `inherit` (Claude Code sub-agents documentation, read 2026-11-05 as recorded in `docs/reference/model-aliases.md`). The 2026-11-05 probes covered frontmatter and `--model`, not the Agent-call parameter, so whether a ccsession ID can ride on an agent call is UNVERIFIED.
- A named ID is not a pin. The proxy treats a request for model X as "X first, then the other models of X's best tier" (`named_fallback` in `src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py`). Out-of-usage errors switch at once; other server errors switch on the third consecutive failure with a growing 5-minute park. The proxy logs the served model per request (`RESPONSE backend served model=...`). No setting that turns failover off was found.
- Policy: `tests/skills/test_model_alias_policy.py` fails any agent, skill or command `model:` that is not `opus`, `sonnet`, `haiku` or `inherit`, except the three `issue-worker` pins, and allows the text `claude-gw-tier` only in those pins, `src/superclaude/skills/sc-issue-protocol/` and `src/superclaude/skills/ccsession-tag/`. A pinned tier that is not served stops with `E-TIER-UNAVAILABLE`, with no alias fallback. Correction found while drafting: the test's allow-list (`TIER_TEXT_ALLOWED`, `tests/skills/test_model_alias_policy.py` lines 38-44) also allows `src/superclaude/cli/review/data/`, where the review engine's tier file keeps the tier ids.
- Per-model quirks exist: the first model of Tier 2b returns HTTP 400 for the default `medium` effort (#516); context windows differ.
- The owner can use all tier models. Size: start with 3 or 4 of the most likely models and a very small number of configurations, not the full matrix.
- Failover protocols are in the works or already done; their current state and how they interact with this change are UNVERIFIED and are part of the work.

## User Story

As the owner, I want to run agent roles on selected ccsession models, so that I can evaluate them before choosing the final model configuration.

## Proposed Solution

A ccsession model ID is either a tier ID (`claude-gw-tier2`, a failover ladder of models) or a named model ID (`claude-gw-<model>`, which the gateway proxy builds for every non-Claude model). Support these alongside Claude Code aliases for agent calls and agent files, using the smallest supported route established by the investigation.

### Open questions

1. Can an agent call carry a ccsession ID, and if not what is the smallest supported route (env remap of the three aliases, generated agent files, or one `claude -p --model` process per role)?
2. How do the failover protocols affect which model serves a named ID, and how is "requested versus served" recorded?
3. What must change in `tests/skills/test_model_alias_policy.py` if ccsession IDs become allowed in agent calls and agent files?
4. Which 3 or 4 models and which few configurations come first?

## Acceptance Criteria

- [ ] Establish whether an agent call can carry a ccsession ID and implement the smallest supported route, preserving standard aliases.
- [ ] Agent calls and agent files can name tier IDs and named model IDs; humans and other skills and agents can use them the same way.
- [ ] Resolve and document how failover affects named IDs and how requested versus served model is recorded; do not represent a named ID as a pin.
- [ ] Decide and test the necessary alias-policy changes, including existing unavailable-tier behavior and model-specific effort and context constraints.
- [ ] Choose the first 3 or 4 likely models and a very small number of configurations for role evals, including the Decide module as first consumer.

## Out of Scope

The full model/configuration matrix is not the starting scope.

## Components Affected (from `/sc:analyze`)

- `tests/skills/test_model_alias_policy.py` — frontmatter policy and tier-text allow-list.
- `docs/reference/model-aliases.md` — alias mapping, documented Agent-call restriction and probe limits.
- `src/superclaude/agents/*.md` — agent frontmatter; the three issue-worker pins are current exceptions.
- `src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py` — `named_fallback`, error failover and served-model audit.
- `src/superclaude/skills/ccsession-tag/MODEL-TIERS.md` — tier ordering and model windows.
- `src/superclaude/cli/review/data/review-tiers.default.json` — review tiers referenced by the description.

Quick static pass: codegraph index_state=fresh, checked_at=2026-11-27T17:12:30Z; graph lookups unavailable (CLI-only access), so Grep and Read were used; auggie unavailable. No live Agent-call probe was performed.

## Related Issues/PRs

- #384 — aliases; #488 and #489 — tiers; #516 — effort; #520 and #549 — review panel engine.
- #523 — Tier 4 model; #546 — requested-model enforcement; #517 — effort-related proxy failover. These are related candidates, not confirmed duplicates.
- Background analysis: `.dev/brainstorms/20261127-decide-pipeline/model-alias-risk-evaluation.md` (local, not yet committed).

## Priority

Medium: planned feature to enable model-selection evaluations.

## Fix approach

Repo: IronbellyOrg/IronClaude. Base branch: integration.

Commands, in order: `/sc:workflow` for a checked plan, then `/sc:implement` on that plan, then `/sc:pr-submit --monitor 3` when shipping is requested.

Steps, in order:

- Step 1: Probe Agent-call and agent-file support, compare the alternatives, and inspect failover and requested-versus-served evidence in `docs/reference/model-aliases.md` and `src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py`; choose the initial models using `src/superclaude/skills/ccsession-tag/MODEL-TIERS.md`.
- Step 2: Implement the supported route in the affected agent definitions and calling components identified by the probe, update `tests/skills/test_model_alias_policy.py` and `docs/reference/model-aliases.md`, and preserve tier-unavailable behavior. Assumption: the exact calling components and implementation depend on the probe; no route has yet been established.

## Test plan

- Tests to add or change: `tests/skills/test_model_alias_policy.py` for allowed IDs and retained policy boundaries; add route-specific tests for alias compatibility, tier and named IDs, failover attribution and unsupported models. Assumption: exact test location for the calling route depends on the probe.
- Regression gate: `uv run pytest`, `make lint` and `make verify-sync`.
- How a reviewer verifies: run `uv run pytest tests/skills/test_model_alias_policy.py -v` and the regression gate; all pass. Run a live Agent-call/frontmatter probe for the chosen route and compare requested and served models in the proxy audit; record any unavailable environment rather than claiming a pass.

<!-- sc:issue:create template=issue-feature-simple -->
