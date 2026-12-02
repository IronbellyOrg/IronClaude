# Codegraph grounding (workflow run, surgically repaired plan)

## Run state

index_state: fresh
access: mcp
checked_at: 2026-12-01T12:01:28Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-790
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-790
The readiness check ran once for this run (first package TASK-WF-followupSource-20261201-120109, archived); it is not repeated.

## Resolved symbols

Same files and symbols as the grounding note of the regenerated plan (archived package TASK-WF-followupSource-20261201-120808, `artifacts/codegraph-grounding.md`): brief.py (`_sections`, `_governed`, `build`), worker-brief.txt, settle.sh (`issue_out`, `find_issue`, `read_issue`, `verdict_load`, `cmd_issue` with the PRJ pull request fetch near line 780, `do_close`), and the tests named in the plan.

## Dependents

Added by the repair of finding F1: tests/skills/test_worker_contract.py `test_every_write_verb_hit_is_classified` keys each `gh pr` and `gh api` hit of settle.sh on its exact stripped text, so Task 4 moves the existing `gh pr view` line unchanged into a helper.

## Pre-check

Checked by Grep and Read on 2026-12-01: every file and symbol the six tasks name exists; the F1 test and the moved line were read by the reviser. 6 tasks, 0 unresolved names.
