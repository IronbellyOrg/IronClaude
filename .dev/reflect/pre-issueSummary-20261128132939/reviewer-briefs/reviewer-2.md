# Reviewer 2 brief (persona: qa, model class: haiku), UC-1 pre-execution review

Review the plan against its spec. Read-only: do not run commands, do not edit files. Return findings only, as text.

Spec: /home/coder/workspaces/worktrees/IronClaude/issue-766/.dev/tasks/to-do/TASK-WF-issueSummary-20261128-132804/source.md
Plan: /home/coder/workspaces/worktrees/IronClaude/issue-766/.dev/tasks/to-do/TASK-WF-issueSummary-20261128-132804/TASK-WF-issueSummary-20261128-132804.md

## Codegraph run state
index_state: stale (interrupted index); do NOT call codegraph. Use Grep and Read only. worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-766

## Tier 1 card slice
The spec has no ID-labelled requirements. Plan has 8 tasks in 5 phases. The spec requires that two open decisions (tail-only evidence override; cursor paging vs ten fixed templates) be carried as explicit decision items and not settled.

## Coverage matrix slice (you own it)
Check every test and acceptance criterion in the spec's last paragraph (line 44) against Tasks 1-8: revised cap and tail tests, 101/250 workers and several Runs, malformed/repeated cursors, duplicate ids, timeouts/partial coverage, quoted and relative prose paths, no worktree, shared worktrees, independently proven finished rows and contradictory evidence, sequential vs parallel comparison, sweep suite plus adjacent ledger tests plus repository gates, coordinator live check.

## Grounding hunks
- tests: tests/sweep/test_probes_allowlist.py (`test_60_rows_give_50_worker_show_and_bound_reached_10` line 1137, `test_two_runs_of_40_rows_get_25_shows_each` 1170, `test_collect_worker_list_source_rows_and_truncated` 1247, `test_relative_report_dir_resolves_against_the_worker_worktree` 1747); tests/sweep/test_classify.py (`test_path_b_incomplete_tail_has_no_session_start` 1405, `test_relative_report_dir_names_the_contract_under_the_worker_worktree` 1698)
- src/superclaude/cli/sweep/probes.py:49-60 ten templates; 1087-1105 path regexes; src/superclaude/cli/sweep/classify.py:570-591, 609-628, 952-961
- Read each file before citing any file:line.

## Task for you
Find concrete defects in the plan: acceptance criteria that are untestable or cannot fail, missing test cases from the spec's verification list, tasks that depend on an unmade owner ruling without saying so, wrong test or file names. For each: plan section or file:line, the consequence, and a grade Blocking / Medium / Note (Blocking only if correcting it changes a named decision, a required deliverable is missing, or following it would lose data or break a safety boundary). Tag unverified claims [INFERRED]. A zero-finding result is valid; say what you checked.
