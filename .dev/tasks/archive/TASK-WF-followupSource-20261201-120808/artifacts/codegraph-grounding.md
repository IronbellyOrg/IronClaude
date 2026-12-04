# Codegraph grounding (workflow run, regenerated plan)

## Run state

index_state: fresh
access: mcp
checked_at: 2026-12-01T12:01:28Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-790
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-790
The readiness check ran once, for the first plan of this run (package TASK-WF-followupSource-20261201-120109, archived), and is not repeated. Lookups were Grep, Read and Bash reads (graph:unresolved for the shell functions of settle.sh, which the index does not parse).

## Resolved symbols

- src/superclaude/cli/issue_pipeline/brief.py: `_sections`, `_governed`, `build`, `BriefRefused`.
- src/superclaude/cli/issue_pipeline/templates/worker-brief.txt: `[head]` (Outward actions line 18, Relaunch line 19), `[marker]`, `[launch]`, and the other row sections.
- src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh: `issue_out` (line 211), `find_issue` (243, links at 285 to 292), `read_issue` (360), `verdict_load` (544, needs `--dir` and `evidence.md`), `cmd_issue` (750, already_closed branch 791 to 797), `do_close` (685), dispatch near 1188.
- tests: tests/issue_pipeline/test_brief.py (`HEAD` golden lines 21 to 30, equality at 65, signature test at 234, contract-equality test at 312), tests/skills/test_closeout_protocol.py (`make_world` 1102, `run_issue` 1182, `issue_with_verdict` 1199, `writes` 1208, already_closed test 1269, result-template test 3301 to 3343), tests/skills/test_launch_prompt_handoff.py (`test_c9_brief_is_unchanged`, assertion near 211).

## Dependents

- `brief.build` callers outside test_brief.py: tests/hooks/test_launch_level_guard_worker.py (lines 346 to 392), tests/issue_pipeline/test_handoff.py (line 852); both only assert allowed or truthy.
- `issue_out` is used by `find_issue`, `read_issue`, `do_close`, `cmd_issue` and the write helpers; Task 4 changes only its first word through `OUT_KIND` (default `ISSUE`).
- The result template is read by `test_result_template_holds_every_field_and_parses`; refs/result.md must mention each key.
- plugins/superclaude holds no copy of the closeout or issue skills.

## Pre-check

Checked by Grep and Read on 2026-12-01 (reviewers 1 and 2 of the first review also confirmed these names and lines): the files and symbols of the six tasks exist; the five test edits the first review found missing are now named in Tasks 1, 3 and 5; Task 4 names `--dir`, `OUT_KIND` and the `AUDIT` shape. 6 tasks, 0 unresolved names.
