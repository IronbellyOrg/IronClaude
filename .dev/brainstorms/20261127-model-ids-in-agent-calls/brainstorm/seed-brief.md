---
topic: "Find the best approach to let agent calls (the Agent tool's model parameter) and agent files accept ccsession model ids (tier ids and named ids) as well as the Claude Code aliases, then refactor all agents to use ccsession ids; answer failover, alias-policy test, access, size, mechanism and sub-issue questions (parent issue 915, sub-issue 916)"
domain: code
strategy: systematic
depth: deep
proposals_target: 3
handoff_target: none
created: 2026-11-27T17:23:00Z
---

# Seed Brief: model ids in agent calls

Dialogue note: the owner is not watching, so the Socratic batches were answered from the launch brief and the two issue bodies (915 and 916). No question was put to the owner.

## Problem Statement

Agent calls (the Agent tool `model` parameter) take only the aliases `sonnet`, `opus`, `haiku`, `fable`. In a ccsession tier workspace three of them map to tiers (`opus` to `claude-gw-tier1a[1m]`, `sonnet` to `claude-gw-tier1b[1m]`, `haiku` to `claude-gw-tier2[1m]`), so one session reaches at most three or four models through agent calls while the gateway serves 13 distinct models in Tiers 1 to 4. The owner wants evals of agent roles across those models before choosing the final model configuration, first for the Decide module of the review engine, and then wants all agents to name ccsession ids. The result must work for humans and for other skills and agents.

## Known Context

- Verified 2026-11-27 (details and file:line in the enrichment files): the Agent-call parameter "takes a model alias, not a full model ID or `inherit`" (Claude Code sub-agents docs); agent frontmatter takes an alias, a full id or `inherit`; the env variable `CLAUDE_CODE_SUBAGENT_MODEL` and its `_FORCE` form exist in the docs but have no hit in `src/superclaude`. Whether a ccsession id can ride on an Agent call is UNVERIFIED.
- Agent files: 50 agents (51 files; `README.md` is not an agent). 12 say `sonnet`, 2 say `opus` (`auggie-reviewer.md`, `eval-suite-author.md`), 3 pin tiers, 33 have no `model:` line. One skill (`sc-bare-review`) says `sonnet`; no command sets a model; `plugins/superclaude/agents/workflow-reviser.md` mirrors one.
- Policy test `tests/skills/test_model_alias_policy.py`: a non-pin agent with `model: claude-gw-glm-5.3` fails one test (frontmatter alias check); with `claude-gw-tier2` it fails two (the tier-text allow-list test as well). The full-id Python and `--model` Markdown checks do not touch frontmatter ids.
- Failover (finished): named id means "this model first, then the rest of its best tier"; out-of-usage errors switch at once; other server errors count and the third consecutive one parks the model (5 minutes, doubling to 60); image and effort rejections skip the model for that request without parking; no setting turns failover off except leaving tier mode (`CCSESSION_TIERS=0`). The served model is logged (`RESPONSE backend served model=`) to a shared proxy log with no run id; joining requested to served per run is not built (issue 489 lists it as future work).
- The model-policy hook (issues 546, 551) was dropped, not built.
- Review engine: the `gateway` environment has an empty `launch` map ("dispatch mechanism per model not defined yet"); default review panel is muse-wonder-1.0 (fallback claude-sonnet-5-5), gpt-6.1-sol, muse-ember-1.0.
- Per-process raw ids already work: `src/superclaude/cli/pipeline/process.py` builds `claude -p ... --model <x>`.
- Named picker ids: `claude-gw-muse-wonder-1.0`, `claude-gw-gpt-6.1-sol`, `claude-gw-muse-ember-1.0`, `claude-gw-glm-5.3`, `claude-gw-qwen3.8-max`; Claude models keep their native ids (`claude-sonnet-5-5`, `claude-haiku-5-5`).

## Constraints

- Never default to Opus; choices use `sonnet` and `haiku` aliases for any model this run controls.
- No source edits, no commits, no PR in this run; GitHub writes only the two issues already filed.
- Access is treated as granted; a model that is not served must stop with `E-TIER-UNAVAILABLE`, no alias fallback.
- A named id is not a pin; eval rows must record requested versus served.
- Start small: 3 or 4 models, very few configurations, no full matrix.
- The 2026-11-05 owner decision (issue 384) that primitives use aliases is partly reversed; the owner must confirm.

## Success Criteria

- A proposal that answers all six questions: failover state, exact test impact and migration order, how an unserved model is discovered, the 3 or 4 models and configurations with run arithmetic, the mechanism choice with a minimal test for the Agent-call route, and the scope and order of the 916 refactor with the owner decisions first (including the two `opus` agents).
- Everything unproven is marked UNVERIFIED.
- Written to `merged-requirements.md` with a return contract.

## Open Questions

- Can an Agent call carry a ccsession id at all (minimal test needed)?
- Is `CLAUDE_CODE_SUBAGENT_MODEL` a usable per-run route, and does it work with a gateway id?
- Which new invariants replace the alias check without allowing dated Anthropic ids?
- How is requested versus served joined to a run without a run id in the proxy log?
- What should the two `opus` agents become?

## Enrichment Context

Full artifacts: `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/brainstorms/20261127-model-ids-in-agent-calls/brainstorm/enrichment/codebase-context.md` and `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/brainstorms/20261127-model-ids-in-agent-calls/brainstorm/enrichment/failover-research.md`. Source background: `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/brainstorms/20261127-decide-pipeline/model-alias-risk-evaluation.md` (13 models, risk table, 61-run one-role-at-a-time plan). Enrichment tiers: codebase `primary` (worker agents with Grep and Read, codegraph not used), research `primary` (GitHub reads and Claude Code docs fetch), no web research route run.
