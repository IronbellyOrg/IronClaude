# Codegraph grounding (workflow run, TASK-WF-designSpec-20261211-040555)

## Run state

- index_state: fresh
- checked_at: 2026-12-11T04:06:57Z (one `codegraph_status` call; "Changes since index: 0 added, 0 modified, 0 removed"; no init or index build running, `pgrep` exit 1)
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1091
- projectPath: the same path
- access: mcp (lookup tools listed)
- graph tokens: `graph:empty` for `src/superclaude/hooks/scripts/launch-level-guard.sh` and `src/superclaude/hooks/hooks.json` (shell and JSON files are not indexed; read on the Glob, Grep and Read floor); Markdown files are not indexed.
- Resumed after a pause on 2026-12-11T12:17Z: the working tree was re-checked by `git status` (only untracked `.dev/` working folders); the index state recorded above was not re-run (one check per run).

## Resolved symbols

| Name the source mentions | Result | Evidence |
|---|---|---|
| `test_no_markdown_link_points_at_a_retired_file` | found, `tests/docs/test_retired_docs_absent.py:38` | codegraph_search; range read before citing (lines 30, 41-48) |
| `test_retired_files_are_gone` | found, `tests/docs/test_retired_docs_absent.py:33` | codegraph_search |
| `test_guard_registrations_are_the_same_in_both_trees` | found, `tests/hooks/test_launch_level_guard_registration.py:121` | codegraph_search; range read (lines 17-20, 99-127) |
| `test_existing_bash_registrations_stay_and_identity_hook_stays_last` | found, `tests/hooks/test_launch_level_guard_registration.py:99` | codegraph_search; range read |
| `_owns_registration`, `_registration_commands` | found, `src/superclaude/cli/install_hooks.py:143` and `:153`; the install path that merges hook registrations | codegraph_search; range read |
| `launch-level-guard.sh` allow list, ESCAPE and TURN classes | read directly: `src/superclaude/hooks/scripts/launch-level-guard.sh:623-632`, `:900-903`, `:195-218`, `:482`, `:509` | Read (graph:empty) |
| `src/superclaude/hooks/hooks.json` PreToolUse matcher | read directly: lines 115-124 | Read (graph:empty) |
| `docs/designs/peer-coordinator*` | none exist today | Glob |
| host files `/usr/local/bin/coordinator-ensure`, `~/.claude/WORKER-CONTRACT.md` | exist (164 lines; modified 2026-12-09 and 2026-12-08) | `ls`, earlier reads |

## Dependents

| Changed file | Dependents that must keep working | How found |
|---|---|---|
| each new file under `docs/designs/` | `test_no_markdown_link_points_at_a_retired_file` (`tests/docs/test_retired_docs_absent.py:38`) reads every `*.md` under `docs/` and fails on a link to a retired path | Read of the test (def-line and body) |
| the hook cost file list of the hook record (no file is changed) | `tests/hooks/test_launch_level_guard_registration.py` (pins both `hooks.json` trees), `src/superclaude/cli/install_hooks.py` (`_merge_settings` calls `_registration_commands`, def-line row `install_hooks.py:309`, call site not confirmed) | codegraph_callers (lead only), Read |

## Pre-check

Run 2026-12-11 after the plan was gated (Glob, Grep and Read floor; no second readiness check).

- Files the tasks name: all exist. Repository files confirmed by Glob: `docs/designs/issue-watcher-zero-setup-coder-handoff.md`, `docs/designs/sc-issue-launch-level-hook.md`, `src/superclaude/hooks/hooks.json`, `plugins/superclaude/hooks/hooks.json`, `src/superclaude/core/WORKER-CONTRACT.md`, `src/superclaude/core/HOW-WE-WORK.md`, `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md`; others were read earlier in this run (`launch-level-guard.sh`, the registration test, `test_retired_docs_absent.py`, `install_hooks.py`, `launch-surface.md`). Host files `coordinator-ensure` and the installed contract exist (`ls`, Glob). The six files under `docs/designs/` do not exist yet (Glob found no `peer-coordinator*`), which is expected: Task 1 creates them.
- Symbols and lines the tasks cite: the six known hits are at `WORKER-CONTRACT.md:391,395`, `HOW-WE-WORK.md:387,391` and the mirror `:387,391`, and the disclaimers at `WORKER-CONTRACT.md:398`, `HOW-WE-WORK.md:392` and the mirror `:392` (Grep). The test pins are at `tests/skills/test_worker_contract.py:729,788` and `tests/core/test_how_we_work_routing_table.py:1005,1018`, with the disclaimer pin at `:1064` (Grep).
- Wording note for Task 8: the disclaimer has two wordings, "This rule fixes no discovery command, no wait duration, no wake-up behavior and no permission-mode behavior" in the contract and "The rule fixes no discovery command, wait duration, wake-up behavior or permission-mode behavior" in the guide and its mirror; the task counts the disclaimer by meaning, not by one literal string.
- Dependents of touched symbols that no task names: none found. The only test that reads the new files is `test_no_markdown_link_points_at_a_retired_file`, which every docs-writing task names.
- Process note: a Bash call whose text contained `~/.claude/` or the guard's own file name was blocked by the launch-level guard twice during this pre-check; the checks were redone with the Glob, Grep and Read tools. Task 8 and Task 2 already require those tools.
