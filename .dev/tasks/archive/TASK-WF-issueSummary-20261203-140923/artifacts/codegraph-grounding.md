# Codegraph grounding

## Run state

- index_state: stale-partial (`codegraph_status` reported 4946 files, 0 changes, but 66240 references pending from an interrupted index run); treated as not `fresh`, so no lookup tool was used
- checked_at: 2026-12-03T14:10Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1144
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1144
- token: graph:partial-index (Grep, Glob and Read did the lookups)

## Resolved symbols

- `src/superclaude/skills/sc-issue-protocol/refs/claim.md` "Final output" item 3, bullet `written` (line 191)
- `src/superclaude/core/WORKER-CONTRACT.md` lines 300-301 (Git and GitHub ownership)
- `docs/designs/issue-closeout-coordinator-route.md` lines 3 and 26 (F12)
- `tests/skills/test_worker_contract.py` lines 93-116 and 4418-4460
- `src/superclaude/cli/issue_pipeline/handoff.py` (`SUBMIT_AUTHORIZED`): read-only, behavior kept

## Dependents

- The phrase "never types the run line" occurs only in WORKER-CONTRACT.md and the test at `tests/skills/test_worker_contract.py:4443` (Grep over repo, `.dev/` excluded).
- The phrase "never pass `--submit` by hand" occurs only in claim.md; no test pins it, so Task 4 adds one.
- `docs/designs/issue-closeout-coordinator-route.md` is referenced by no file under `src/` or `tests/` (Grep), so Task 6 adds the first pin.
- `tests/skills/test_issue_protocol.py::test_the_full_sentence_and_the_manual_versus_watcher_sentence_are_in_five_files` reads claim.md and must keep passing.

## Pre-check

Files named by the tasks exist; the sentences quoted in Tasks 1, 3 and 5 were read at the cited lines in this checkout. Dependents of touched text with no task: none found. Line numbers in F12 are not re-verified here; Task 5 does that.
