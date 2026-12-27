# Grounding

## Run state

- index_state: fresh
- checked_at: 2026-12-27T18:19Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1776
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1776
- access: mcp (6597 files indexed, 0 changes since index)

## Resolved symbols

- `src/superclaude/execution/__init__.py`: `intelligent_execute`, `quick_execute`, `safe_execute`, `__all__`
- `src/superclaude/execution/parallel.py`: `ParallelExecutor.execute`, `ParallelExecutor._execute_group`, `TaskStatus`, `Task`
- `src/superclaude/execution/reflection.py`: `ReflectionEngine`, `get_reflection_engine`, `reflect_before_execution`
- `src/superclaude/execution/self_correction.py`: `SelfCorrectionEngine`, `learn_from_failure`

## Dependents

Read with a repository-wide text search (outside `.dev/` and `.claude-audit/`).

- reflection and self_correction: imported only by `execution/__init__.py`, plus `tests/unit/test_reflection_context.py` (imports `ReflectionEngine`)
- parallel: `src/superclaude/cli/swarm/dispatch.py:116` imports `ParallelExecutor, Task` from `superclaude.execution.parallel` and passes `depends_on=[]`; tests under `tests/swarm/` pin the module path
- no hit outside the package for `intelligent_execute`, `safe_execute`, `quick_execute`, `learn_from_failure`, `reflect_before_execution`
- documents naming the two modules: `docs/developer-guide/technical-architecture.md:612` (inside a fence whose hash is pinned by `tests/core/test_project_claude_md_absolute_rules.py`), `docs/generated/contributor-knowledge-base/architecture-guide.md`, `components-guide.md`, `visual-architecture-summary.md`

## Pre-check

All files named by the four tasks exist (checked with ls), except the new tests/unit/test_execution_parallel.py. Symbols resolve as listed above. No dependent of a touched symbol is left unnamed.
