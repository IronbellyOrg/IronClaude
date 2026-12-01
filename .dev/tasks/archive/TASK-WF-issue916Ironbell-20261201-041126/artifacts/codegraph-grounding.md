# Codegraph grounding

## Run state

- index_state: fresh (codegraph_status: 4476 files, 0 added, 0 modified, 0 removed; latest file indexed 2026-12-01T04:09:38Z)
- checked_at: 2026-12-01T04:11Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-916
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-916
- access: MCP
- tokens: none. The change is Markdown frontmatter plus one test function, so no symbol lookup beyond Grep and Read was needed.

## Resolved symbols

- `tests/skills/test_model_alias_policy.py`: helpers `_frontmatter_model`, `_rel`, `_model_allowed`; constants `ISSUE_WORKER_PINS`, `OWNER_MODEL_PINS`, `ALIASES` (read in full up to line 200).
- `src/superclaude/agents/`: 50 Markdown files; 49 agents plus `README.md`; 17 with a `model:` line, 32 without (Grep `-L '^model:'`).

## Dependents

- `tests/skills/test_task_workspace_lifecycle.py:919-923` (`test_adviser_is_bundled_with_the_plugin_and_selected_by_available_type`) requires `plugins/superclaude/agents/implement-retry-adviser.md` to be byte-identical to the source agent: that plugin copy must get the same `model: inherit` line.
- `tests/agents/test_workflow_reviser_readonly.py:51-54` requires the same for `workflow-reviser` (not edited here, stays equal).
- `tests/commands/test_help_text_fixes.py:91` and `tests/skills/test_review_severity_rule.py:429` list `pm-agent.md` files for text checks, not byte equality (to be confirmed by running them).
- Caller-override inventory for the 32 agents (Grep over `src/superclaude/{skills,commands}` for per-call `model` values):
  - `src/superclaude/skills/sc-adversarial-protocol/SKILL.md:1965-1976` dispatches `merge-executor` with the text `model: "opus or sonnet (highest available)"`. A per-call model beats frontmatter, so `model: inherit` on `merge-executor` can be overridden by this caller. It is the D12 listed exception and is not edited.
  - `src/superclaude/skills/sc-recommend/SKILL.md:73` spawns an unnamed classifier subagent with `model: haiku`; it names none of the 32 agents.
  - `src/superclaude/commands/auggie-review.md:57` and `src/superclaude/skills/sc-auggie-review-protocol/SKILL.md:199` (`--revagent`) concern `auggie-reviewer`, an `opus` owner exception, not one of the 32.
  - `CLAUDE_CODE_SUBAGENT_MODEL` and its force form cannot be inventoried from the repository (residual risk stated in the issue).

## Pre-check

Checked 2026-12-01 (Wave 4, Grep and Read, no new readiness check): all 32 agent files named in Tasks 2 to 6 exist and none has a `model:` line yet; `plugins/superclaude/agents/implement-retry-adviser.md` is byte-equal to its source today, so Task 7 is needed after Task 5; `docs/reference/model-aliases.md` line 33 holds the sentence Task 9 replaces; `test_cleanup_audit_docs_match_the_audit_scanner_pin` exists at `tests/skills/test_model_alias_policy.py:302`. No dependent of the touched files is left without a task.
