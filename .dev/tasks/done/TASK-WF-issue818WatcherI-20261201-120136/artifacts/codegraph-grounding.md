# Codegraph grounding

## Run state

- index_state: stale (codegraph_status listed about 100 files pending sync and 8567 unresolved references from an interrupted index run)
- checked_at: 2026-12-01T12:01Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/Coordinator (where the lookups ran, by mistake; the package was moved to /home/coder/workspaces/worktrees/IronClaude/issue-818, same commit 27739540c, so every cited line is the same there)
- access: mcp (status only used)
- token: graph:stale
- Consequence: no codegraph lookup was used; Grep, Glob and Read did every lookup. The change is Markdown only and codegraph indexes no Markdown.

## Resolved symbols

- Files named by the source, all Read or Grep-confirmed on branch ironbelly/issue-818-w10 at 27739540c:
  - docs/designs/issue-watcher-setup.md: lines 266, 585, 619, 623, 626, 628, 629, 633, 635, 642, 647, 669, 674, 677 hold the text the design edits E1 to E10 replace; headings 8.5 (264), 8.6 (270), 14.1 (580), 14.1.1 (589), 14.2 (621), 15.1 (633), 15.3 (663), 17 (702).
  - docs/designs/issue-watcher.md: lines 33, 673, 860, 865 hold the text of edits E11 to E14.
  - docs/designs/issue-pipeline-fu1.md: line 83 (precondition a, reads /proc/<pid>/environ), line 85 (Failure means), line 149 and 151 (record, worker bypass observed 2026-11-17).
  - docs/designs/issue-watcher-live-test.md: does not exist (Glob empty); the plan must not create it.
  - docs/designs/issue-watcher-status-pipelines.md lines 68 and 70 already use the id R19 (checked by the brainstorm; R19 is not used in the runbook itself).

## Dependents

- No source code symbol changes. Code lines the docs cite and that must stay byte-identical: src/superclaude/cli/issue_watch/launch.py (launch_argv 12 elements, retry_argv 14 elements, GOVERNED_LEVELS_ALLOWED), pinned by tests/issue_watch/test_launch.py and tests/issue_watch/test_security_invariants.py.
- No test pins the 14.2 sentences (brainstorm E29, grep of tests/ empty).

## Pre-check

- Files named by the 9 tasks exist and the quoted anchor sentences resolve (Grep and Read, by the plan author and again by the reviewer). No test pins the 14.2 sentences. Dependents no task names: none found. Result: 0 unresolved.
