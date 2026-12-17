# Description given to /sc:issue --create

Allow agent calls to accept ccsession model IDs as well as standard CC model aliases

## Problem

Today an agent call (the `model` parameter of Claude Code's Agent tool) accepts only the Claude Code aliases `sonnet`, `opus`, `haiku` and `fable`. In a ccsession tier workspace the launcher maps three of them to tiers: `opus` to `claude-gw-tier1a`, `sonnet` to `claude-gw-tier1b`, `haiku` to `claude-gw-tier2` (`docs/reference/model-aliases.md`, owner decision of 2026-11-05, issue 384). So one session can run at most three or four different models through agent calls, while the company gateway serves 13 distinct models in Tiers 1 to 4 (`src/superclaude/skills/ccsession-tag/MODEL-TIERS.md`, `src/superclaude/cli/review/data/review-tiers.default.json`).

The owner wants to run evals of agent roles across those models before choosing the final model configuration. The first consumer is the Decide module of the review engine. With aliases alone, five agent roles cannot each run on a chosen model.

## What we want

An agent call, and an agent file, can name a ccsession model id as well as a Claude Code alias. A ccsession model id is either a tier id (`claude-gw-tier2`, a failover ladder of models) or a named model id (`claude-gw-<model>`, which the gateway proxy builds for every non-Claude model). Humans and other skills and agents must be able to use it the same way.

## Known facts (verified 2026-11-27 unless marked)

- The Agent-call `model` parameter takes only aliases; agent-file frontmatter takes an alias, a full id or `inherit` (Claude Code sub-agents documentation, read 2026-11-05 as recorded in `docs/reference/model-aliases.md`). The 2026-11-05 probes covered frontmatter and `--model`, not the Agent-call parameter, so whether a ccsession id can ride on an agent call is UNVERIFIED.
- A named id is not a pin. The proxy treats a request for model X as "X first, then the other models of X's best tier" (`named_fallback` in `src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py`). Out-of-usage errors switch at once; other server errors switch on the third consecutive failure with a growing 5-minute park. The proxy logs the served model per request (`RESPONSE backend served model=...`). No setting that turns failover off was found.
- Policy: `tests/skills/test_model_alias_policy.py` fails any agent, skill or command `model:` that is not `opus`, `sonnet`, `haiku` or `inherit`, except the three `issue-worker` pins, and allows the text `claude-gw-tier` only in those pins, `src/superclaude/skills/sc-issue-protocol/` and `src/superclaude/skills/ccsession-tag/`. A pinned tier that is not served stops with `E-TIER-UNAVAILABLE`, with no alias fallback.
- Per-model quirks exist: the first model of Tier 2b returns HTTP 400 for the default `medium` effort (issue 516); context windows differ.
- The owner can use all tier models. Size: start with 3 or 4 of the most likely models and a very small number of configurations, not the full matrix.
- Failover protocols are in the works or already done; their current state and how they interact with this change are UNVERIFIED and are part of the work.

## Open questions

1. Can an agent call carry a ccsession id, and if not what is the smallest supported route (env remap of the three aliases, generated agent files, or one `claude -p --model` process per role)?
2. How do the failover protocols affect which model serves a named id, and how is "requested versus served" recorded?
3. What must change in `tests/skills/test_model_alias_policy.py` if ccsession ids become allowed in agent calls and agent files?
4. Which 3 or 4 models and which few configurations come first?

Related: issue 384 (aliases, closed), issue 488 and 489 (tiers), issue 516 (effort), issue 520 and 549 (review panel engine, open). Background analysis: the risk evaluation in the owner's Decide work (local file `.dev/brainstorms/20261127-decide-pipeline/model-alias-risk-evaluation.md`, not yet committed).
