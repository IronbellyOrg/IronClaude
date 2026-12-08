# Issue 916: caller-override inventory for the 32 `model: inherit` agents

Date: 2026-12-01. Scope: `src/superclaude/skills` and `src/superclaude/commands` (Markdown), plus a Grep of `src/superclaude/cli` (Python).
Question: does any caller pass a per-call `model` that defeats the new `model: inherit` line on one of the 32 agents? A per-call `model` beats the agent's frontmatter.

Method: a sweep by agent name. For each of the 32 agent names the sweep Grepped spawn-style references (`subagent_type`, `agent`, plus the name) in the skills and commands and kept the hits that also mention a model (`.dev/issues/916/sweep-callers.sh`, run 2026-12-01). Hits found by hand outside that pattern are listed too. The list may be incomplete.

## Agents among the 32 that a caller can override

| Agent | Caller (file:line) | How the model reaches the call |
|---|---|---|
| `merge-executor` | `src/superclaude/skills/sc-adversarial-protocol/SKILL.md:1972` | Dispatch text `model: "opus or sonnet (highest available)"`. Owner decision D12 keeps it as a listed exception; not edited. |
| `implement-retry-adviser` | `src/superclaude/skills/sc-implement-protocol/refs/retry.md:187` and `:189` | Every adviser call passes a per-call `model`: `opus` on the primary ladder, the rung's own alias on the fallback ladder (`launch` is the Agent `model` value actually passed). `inherit` never applies on this path. |
| `troubleshoot-analyst` | `src/superclaude/skills/sc-troubleshoot-protocol/SKILL.md:406` and `:414`; `src/superclaude/commands/troubleshoot.md:55` | Conditional: a user-passed `--models` per-tier override is applied to the agents spawned at line 406. With no `--models`, the agent follows its frontmatter. |

## Callers that name none of the 32

- `src/superclaude/skills/sc-recommend/SKILL.md:73`: an unnamed classifier subagent with `model: haiku`.
- `src/superclaude/skills/sc-auggie-review-protocol/SKILL.md:199` and `src/superclaude/commands/auggie-review.md:57` (`--revagent`): concern `auggie-reviewer`, an `opus` owner exception (D6), not one of the 32.
- `src/superclaude/skills/sc-reflect-protocol/SKILL.md:3` mentions `self-review` and a model only in prose; no per-call model.
- Python under `src/superclaude/cli/`: no spawn of a named agent with a per-call model (Grep for `subagent_type`, agent names and `--agent`; the four hits are Orca's `--agent` flag).

## Agents with no model-passing caller found

The other 29 of the 32 (including every `rf-*` agent, `deep-research`, `deep-research-agent`, `debate-orchestrator` and the persona agents) have no caller in the skills, commands or CLI that passes a per-call `model`.

## Residual risk

`CLAUDE_CODE_SUBAGENT_MODEL_FORCE=1` (set together with `CLAUDE_CODE_SUBAGENT_MODEL`) overrides every agent file's `model:` line and any per-call model at runtime, and cannot be inventoried from the repository; `CLAUDE_CODE_SUBAGENT_MODEL` alone ranks below an agent file's `model:` line (`src/superclaude/skills/sc-issue-protocol/refs/tiers.md:35`). `docs/reference/model-aliases.md:72` records that it was not set in the parent session on 2026-11-30. Installed model-setting spawn hooks on a user's machine are also outside this inventory.
