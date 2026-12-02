# Codegraph grounding (workflow run)

## Run state

index_state: fresh
access: mcp
checked_at: 2026-12-01T12:01:28Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-790
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-790
Lookups this run were Grep, Read and Bash reads of the named files (the source names files, not symbols, and the closeout script is shell, which the index does not parse). Token: graph:unresolved for shell functions of settle.sh (not indexed as symbols).

## Resolved symbols

- src/superclaude/cli/issue_pipeline/brief.py: `_sections`, `_governed`, `build(issue, stage, route, nonce, level)`, `BriefRefused`, constants `STAGES`, `ROUTES`, `LEVELS`, `GOVERNED_STAGES`, `_NONCE`.
- src/superclaude/cli/issue_pipeline/templates/worker-brief.txt: sections `[head]`, `[marker]`, `[research]`, `[spec-design]`, `[spec-brainstorm]`, `[plan]`, `[debug]`, `[launch]`. The head has no `Secrets:` line; the contract template (section 5 of src/superclaude/core/WORKER-CONTRACT.md, line 382) does, since pull request 1017.
- src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh: `cmd_issue` (line 750), `do_close` (line 685), `verdict_load` (544), `write_not_done` (729), `scan_marker` (332), `read_issue` (360), `cmd_evidence` (847), `cmd_check` (122), dispatch at lines 1189-1193. The `already_closed` outcome exists at lines 686, 695 and 797 and the early return at 797 happens before any done-check, so a Fixes-closed issue is never judged for remaining items.
- tests/skills/test_closeout_protocol.py: `test_issue_closed_is_already_final_and_never_closed_twice` (line 1269) pins `links=closing how=already_closed reason=COMPLETED` with no write call.

## Dependents

- `brief.build` callers: tests/issue_pipeline/test_brief.py (the contract equality test at line 312 compares five fixed lines), tests/hooks/test_launch_level_guard_worker.py (lines 346 to 392), tests/issue_pipeline/test_handoff.py (line 852), tests/skills/test_launch_prompt_handoff.py (line 209: `assert "Secrets:" not in brief.build(452, "plan")`, a pin from pull request 1017 that this follow-up must turn into a positive check).
- worker-brief.txt is read only through `brief._sections`.
- settle.sh is called by src/superclaude/skills/sc-closeout-protocol/SKILL.md waves 2 and 3, and exercised by tests/skills/test_closeout_protocol.py, tests/commands/test_closeout_command.py and mentioned in tests/skills/test_worker_contract.py.
- plugins/superclaude holds no copy of the closeout or issue skills (no match in a listing).

## Pre-check

Checked by Grep and Read on 2026-12-01: every file the six tasks name exists (worker-brief.txt, brief.py, WORKER-CONTRACT.md, the closeout skill's settle.sh, SKILL.md, refs/settle.md, refs/result.md, templates/result.md, the test files). The shell functions parse_pr, resolve_repo, find_issue, read_issue and verdict_load exist in settle.sh, the test helpers make_world, run_issue, writes and issue_with_verdict exist in tests/skills/test_closeout_protocol.py, and render_prompt of orca_worktree.py has the round_no and prior_prs validation Task 3 copies. Open: the exact verdict-file fields that give the remaining-criteria count (Task 4 reads verdict_load first); `links=` is built near line 217 of settle.sh. tests/commands/test_closeout_command.py is run by Tasks 4 and 5 but not edited. 6 tasks, 0 unresolved names.
