# Codegraph grounding: TASK-WF-part01RemainderS-20261226-230048

## Run state

- index_state: unknown (the status tool answered "Changes since index: unknown (measurement timed out or failed; do not assume the index is current)" and listed 17 files pending sync)
- checked_at: 2026-12-26T23:01Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1775
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1775
- access: mcp
- tokens: graph:stale. No codegraph lookup was made in this run; every row below was read with Read, Grep and Glob. The files this plan changes are two Bash scripts, a text template and two Markdown documents, which the index does not hold in any case; the three test files are Python and were read directly.

## Resolved symbols

| Named by the source | Resolved to | How |
|---|---|---|
| `worker-brief.txt` line 53 | `src/superclaude/cli/issue_pipeline/templates/worker-brief.txt:53`, the `Report:` line, holds "none of the words orca, tmux, screen, ccsession, install_hooks, git, gh or issue-pipeline" | Read |
| copies of the template | only `src/superclaude/cli/issue_pipeline/templates/worker-brief.txt` (Glob over `src` and `plugins`) | Glob |
| worktree hook header | `src/superclaude/hooks/scripts/require-orca-worktree-agent.sh:4-5`, `:29-33`, `:35-37` | Read |
| worktree hook condition | `:349`, `[ "$WORD" = "orca" ] || exit 0` | Read |
| worktree hook refusal text | `:351-357`; `:352` names only `orca worktree create`; `:353` is the `Use:` line | Read |
| worktree hook version line | none (Grep for `version`, any case: no hit) | Grep |
| `BLOCK_MESSAGE` | `tests/hooks/test_require_orca_worktree_agent.py:32-39` | Read |
| `tests/issue_pipeline/test_brief.py` | `TEMPLATE` `:15`; character test `:126-135`; `test_the_report_line_documents_one_completion_call` `:567-580` | Read |
| user guide | `docs/user-guide/freshness-hooks.md:54-56` (worktree hook), `:97` ("script version 3") | Read |
| design rule Escape | `docs/designs/sc-issue-launch-level-hook.md:178`, starts "**Escape (FR-L-47, FR-L-48).** `orca`: NONE if" | Read |
| stop guard limit comment | `src/superclaude/hooks/scripts/worker-stop-guard.sh:146-153`, `shortcut:` at `:150` | Read |
| comment test | `tests/hooks/test_worker_stop_guard_identity.py:778-782` | Grep |
| neither-shows test | `tests/hooks/test_worker_stop_guard_identity.py:621-627` | Read |

## Dependents

- Refusal text: compared with `==` against `BLOCK_MESSAGE` in `test_blocked`, `test_blocked_second_name` and `test_first_name_create_before_a_second_name_call_stays_blocked` of `tests/hooks/test_require_orca_worktree_agent.py` (recorded in the grounding of the archived package TASK-WF-part0102Source-20261226-203139 at the same commit; the file has not changed since).
- Prefix only: `tests/hooks/test_require_orca_worktree_agent_governed.py:55`.
- Plugin copy byte-equal to the source: `tests/cli/test_install_hooks.py:911-919` (read in this run).
- Template: read by `src/superclaude/cli/issue_pipeline/brief.py:41`; Grep of `tests/issue_pipeline/test_brief.py` for "none of the words", "orca-ide" and "install_hooks, git": no hit, so no existing test pins the word list.
- Old sentence "runs `orca worktree create` without": Grep over `src`, `plugins`, `tests`, `docs`, `scripts` found it in the two scripts (source and plugin copy, lines 4 and 352), the test constant, and old release records under `docs/testing/` (`master-51f0c9a1/sysop/E07-orca-worker-hooks.md:112`, `v6.4.0/sysop/E07-orca-worker-hooks.md:112`), which record past runs and are not changed.
- Other places that name only the first program with `worktree create` and are not changed (follow-up list of the source): `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:296`, `docs/developer-guide/technical-architecture.md:83`, `src/superclaude/core/CLAUDE.md:62` (pinned by `tests/core/test_orca_session_launch_guidance.py:54`), `src/superclaude/skills/ccsession-tag/README.md:429`, `src/superclaude/cli/install_hooks.py:81`.
- Design document: tests read only section 9, section 13 and the `| LL-TAMPER |` row (earlier grounding, same commit).

## Pre-check

Advisory, with Read, Grep and Glob, 2026-12-26.

- Task 1: the three test files exist; `BLOCK_MESSAGE`, `test_the_report_line_documents_one_completion_call`, `NONCE`, `GOVERNED_LEVELS`, `brief.GOVERNED_STAGES`, `test_script_states_the_limit_of_asking_orca_first`, `test_neither_showing_an_open_task_keeps_the_result_of_orca`, `IDE` and `ARGS_FIRST` resolve.
- Task 2: the template, both hook scripts and the stop guard exist and hold the named lines.
- Task 3: both documents exist and hold the named lines; the make targets are the repository's own.
- Result: 3 tasks checked, 0 missing files, 0 unresolved symbols, 0 dependents that a task should name and does not (the old release records and the five other places are named in the source as not changed).
