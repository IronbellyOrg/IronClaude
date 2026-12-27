# Codegraph grounding

## Run state

- index_state: not fresh (changes since index unknown, indexing in progress, 5507 references pending)
- access: mcp
- checked_at: 2026-12-27T10:30:00Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1668
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1668
- token: graph:stale (Grep, Glob and Read used instead)

## Resolved symbols

- `final_release_decision`, `FinalEvidence`: src/superclaude/pr_submit/merge_guard.py
- `codex_wait_outcome`, `codex_review_state`, `codex_security_review`, `codex_severity_hint`: src/superclaude/pr_submit/reviewers.py
- `finding_from_comment`, `remap_severity`: src/superclaude/pr_submit/severity_router.py
- `DetectionContract.for_arming`: src/superclaude/pr_submit/detection.py
- collector output shape: .dev/eval-workspaces/exp-readiness-verdict/collect.py (`read_pull`, `main`)

## Dependents

The plan adds files and changes no existing symbol, so no caller needs updating.

## Pre-check

- Files and symbols the tasks name exist; events.py and replay.py are new.
