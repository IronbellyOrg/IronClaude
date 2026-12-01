# Codegraph grounding

## Run state

- index_state: fresh (codegraph_status: 4476 files, 0 added, 0 modified, 0 removed; latest file indexed 2026-12-01T04:09:38Z)
- checked_at: 2026-12-01T04:11Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-916
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-916
- access: MCP
- tokens: none. The change is Markdown frontmatter plus one test function, so no symbol lookup beyond Grep and Read was needed.

## Resolved symbols

- `tests/skills/test_model_alias_policy.py`: helpers `_frontmatter_model`, `_rel`, `_model_allowed`; constants `ISSUE_WORKER_PINS`, `OWNER_MODEL_PINS`, `ALIASES`.
- `src/superclaude/agents/`: 50 Markdown files; 49 agents plus `README.md`; 17 with a `model:` line, 32 without (Grep `-L '^model:'`).

## Dependents

- `tests/skills/test_task_workspace_lifecycle.py:919-923` requires `plugins/superclaude/agents/implement-retry-adviser.md` to be byte-identical to the source agent: that plugin copy must get the same `model: inherit` line.
- `tests/agents/test_workflow_reviser_readonly.py:51-54` requires the same for `workflow-reviser` (not edited here, stays equal).
- `tests/commands/test_help_text_fixes.py:91` and `tests/skills/test_review_severity_rule.py:429` list `pm-agent.md` files for text checks, not byte equality.
- Caller-override inventory for the 32 agents (revised after the reflect review, finding M1):
  - `src/superclaude/skills/sc-adversarial-protocol/SKILL.md:1965-1976` dispatches `merge-executor` with the text `model: "opus or sonnet (highest available)"` (D12 exception, not edited).
  - `src/superclaude/skills/sc-implement-protocol/refs/retry.md:187` and `:189`: every `implement-retry-adviser` call passes a per-call `model` (`opus` on the primary ladder, the rung alias on the fallback ladder).
  - `src/superclaude/skills/sc-troubleshoot-protocol/SKILL.md:406` and `:414`, `src/superclaude/commands/troubleshoot.md:55`: a `--models` per-tier override reaches `troubleshoot-analyst` only when a user passes it.
  - `src/superclaude/skills/sc-recommend/SKILL.md:73` spawns an unnamed classifier subagent with `model: haiku`; it names none of the 32 agents.
  - `src/superclaude/commands/auggie-review.md:57` and `src/superclaude/skills/sc-auggie-review-protocol/SKILL.md:199` (`--revagent`) concern `auggie-reviewer`, an `opus` owner exception, not one of the 32.
  - Python under `src/superclaude/cli/` has no spawn of a named agent with a per-call model (Grep, 2026-12-01).
  - `CLAUDE_CODE_SUBAGENT_MODEL` and its force form cannot be inventoried from the repository (residual risk stated in the issue).

## Pre-check

Checked 2026-12-01 (Grep and Read, no new readiness check): all 32 agent files named in Tasks 2 to 6 exist and none has a `model:` line yet; `plugins/superclaude/agents/implement-retry-adviser.md` is byte-equal to its source today, so Task 7 is needed after Task 5; `docs/reference/model-aliases.md` line 33 holds the sentence Task 9 replaces; `test_cleanup_audit_docs_match_the_audit_scanner_pin` exists at `tests/skills/test_model_alias_policy.py:302`.
