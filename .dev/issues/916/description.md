# Description given to /sc:issue --create

Refactor all agents to use ccsession model IDs instead of CC aliases

## Problem

Agent files under `src/superclaude/agents/` choose their model through Claude Code aliases (policy of issue 384, owner decision 2026-11-05). Counted 2026-11-27: 50 agent files; 12 say `model: sonnet`; 2 say `model: opus` (`auggie-reviewer.md` and `eval-suite-author.md`); 3 pin tier ids (`issue-worker-t1` to `claude-gw-tier1b`, `issue-worker-t2` to `claude-gw-tier2`, `issue-worker-t3` to `claude-gw-tier2b`); 33 have no `model:` line and inherit the caller's model. Because the aliases resolve to only three tiers, an agent cannot be pointed at a specific model and cannot be varied in an eval.

The owner's direction of 2026-11-27: move agents to ccsession model ids so the model of each agent is chosen explicitly and can be varied.

## What we want

Every agent file names its model by a ccsession model id (a tier id such as `claude-gw-tier2`, or a named model id) instead of a Claude Code alias, with a reason recorded for each, and the same for any skill or command that sets a model. The two agents that say `opus` get an explicit decision, because the standing rule is never to default to Opus.

## Depends on

The parent issue, "Allow agent calls to accept ccsession model IDs as well as standard CC model aliases". This refactor cannot start until the parent settles whether and how ids may be used in agent files and agent calls, and what changes in `tests/skills/test_model_alias_policy.py`.

## Risks to settle first

- It reverses part of the 2026-11-05 decision (issue 384) that primitives use aliases; the owner must confirm the new rule.
- A pinned tier that is not served stops with `E-TIER-UNAVAILABLE` and has no alias fallback, so every agent would fail outside a tier workspace unless a fallback is defined.
- A named id can be served by another model of its tier when failover happens; the served model must be recorded.
- Per-model quirks (issue 516 effort rejection, context windows, tool-calling skill) can break agents that work today.
- Start small: convert the agents in the first 3 or 4 model configurations the parent chooses, then widen.

Related: issue 384, 488, 489, 516, 520 and 549.
