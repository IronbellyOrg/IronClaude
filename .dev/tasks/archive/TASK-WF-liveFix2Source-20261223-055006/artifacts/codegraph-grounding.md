## Run state
index_state: error (codegraph server disconnected); access: none; checked_at: 2026-12-23T05:34:56Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1599; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1599
graph:absent
## Resolved symbols
Grep and Read: classify.py (RULES, progress_of, classify_all), probes.py (_tail_from_bytes, _transcript), models.py (TranscriptTail, CLASSES), report.py (NEXT_INSPECTION, _shift_brief), contract.py (WATCH_CONSUMED_FIELDS), coord_watch/changes.py and observation.py.
## Dependents
classify_all: commands.py, module.py. CLASSES: classify.py:50-59, report.py:67-68 and :1197, coord_watch/changes.py. TranscriptTail: probes.py, test helper tests/sweep/test_classify.py:178.
## Pre-check
files named: missing=0; symbols: checked by text search; dependents not named by a task: cli/observe (reads the sweep file, names no class).
