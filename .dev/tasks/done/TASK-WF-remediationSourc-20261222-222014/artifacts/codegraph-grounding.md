# Codegraph grounding (sc:workflow run for issue 1622, final package)

Chain of packages: TASK-WF-remediationSourc-20261222-204010 (first plan), -214210 (regenerated), -214955 (repaired after review 2), then this one (repaired after the coordinator's findings C1 and C2). The readiness check is made once per run; the run state is the one recorded by the first package (checked 2026-12-22T20:40:10Z) and was not repeated. The earlier packages keep the full artifact in their archive folders; the symbols, dependents and docs lines are unchanged. The repair added only lookups of the hook's `l2_git` (launch-level-pre-push.sh:266-270, Read), `l2_tick`, `l2_run` and the test helpers `git_stub`, `calls_made`, `full_calls`, `split_call` and `STUB_HEAD` (tests/hooks/test_launch_level_pre_push.py:2357-2417, Read).

## Run state

- index_state: fresh; checked_at: 2026-12-22T20:40:10Z; access: mcp
- worktree_root and projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1622
- tokens: graph:empty for the shell language (codegraph indexes no shell functions); the hook was read with Read and Grep (the permanent floor)

## Resolved symbols

Same as the first package, plus: l2_git launch-level-pre-push.sh:266, l2_tick :309, l2_run :327 (Read).

## Dependents

Same as the first package. The two new calls of Task 8 (`ls-remote --get-url` and `ls-remote --refs`) run through `l2_git`, whose option order puts a leading `-c <value>` before the subcommand; `split_call` in the tests already skips `-c <value>`.

## Pre-check

Files and symbols named by the repaired text exist (read in this repair). No dependents of touched symbols are left unnamed.
