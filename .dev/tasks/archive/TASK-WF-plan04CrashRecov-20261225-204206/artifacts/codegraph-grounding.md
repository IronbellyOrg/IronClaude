# Codegraph grounding

## Run state

- index_state: fresh (0 added, 0 modified, 0 removed since the index)
- checked_at: 2026-12-25T20:42:06Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1779
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1779
- access: MCP (`codegraph_status`, `codegraph_node`); CLI version 1.6.2
- tokens: `graph:empty` for the shell script and the Markdown files (the index holds Python, YAML and a few other languages; `bootstrap_scan.sh`, `SKILL.md` and `refs/investigators.md` are not indexed). Those were resolved with Grep and Read.

## Resolved symbols

| Named by the source | Resolved to | How |
|---|---|---|
| `bootstrap_scan.sh` | `src/superclaude/skills/sc-crash-recovery/scripts/bootstrap_scan.sh` (177 lines): `mtime_of` 41-48, `count_in` 50-54, `count_md_in` 57-61, `recent_files` 64-68, `recent_sessions` 71-75, `git_state` 78-90, `sprints_state` 93-123, `task_state` 126-140, list building 143-148, final block 150-177; folder name line 37; error text line 28 | Read |
| `parse_session_log.py` | `src/superclaude/skills/sc-crash-recovery/scripts/parse_session_log.py`: `main` line 20, `_summarize_input` line 107 | `codegraph_node` (symbols only), then Read |
| `SKILL.md` | `src/superclaude/skills/sc-crash-recovery/SKILL.md` (151 lines): pre-approved tools line 4, `--all` lines 25, 36, 53, scan call line 60, result list 62-65, skip rule 67 and 75-81, fallback table 138-145 | Read |
| `refs/investigators.md` | `src/superclaude/skills/sc-crash-recovery/refs/investigators.md` (171 lines): prompts at 15-41 (pipeline-artifacts), 53-70 (claude-sessions), 107-126 (git-state); parser call line 60; six git lines 111-116 | Read |
| the launcher's rule | `src/superclaude/skills/ccsession-tag/scan_sessions.py` line 44 (`SANITIZE`: every byte that is not an ASCII letter or digit becomes `-`) | Read |
| test file | `tests/unit/test_crash_recovery_bootstrap.py` (296 lines); the two pinned folder-name expectations are now at lines 196 and 248 (the source's "lines 53 and 112" are the numbers from before sub-issue 1) | Read |

The line numbers the source gives for `bootstrap_scan.sh` (31, 37-69, 72-84, 99-107, 126) are those from before sub-issue 1 was merged; the table above holds the current ones.

## Dependents

- `parse_session_log.py`: no other indexed file depends on it (`codegraph_node`). Its one caller is the claude-sessions prompt, `src/superclaude/skills/sc-crash-recovery/refs/investigators.md` line 60 (Grep).
- `bootstrap_scan.sh`: called by `src/superclaude/skills/sc-crash-recovery/SKILL.md` line 60 and tested by `tests/unit/test_crash_recovery_bootstrap.py` (Grep). `tests/unit/test_cli_install.py` lines 209-213 list the skill's files by name; no file is added or removed, so that list stays right.
- Lines of the skill's Markdown pinned by other tests: `tests/skills/test_worker_contract.py` lines 3801-3807 (the `SKILL.md` line that starts "- **No artifacts found anywhere**") and 3809-3812 (the line `- git -C <PROJECT_PATH> stash list` of `refs/investigators.md`); `tests/skills/test_issue_worker_agents.py` line 891 (a digest of the `SKILL.md` line that starts "The synthesis output should "). None of these lines is edited by the plan.
- Documents that cite line numbers of the skill (`docs/developer-guide/session-memory.md` line 80, `docs/reference/complexity-consumer-inventory.md` line 699) are out of scope in the source.
- `plugins/superclaude/` holds no copy of this skill (Grep found none).

## Probe (scratch folder, temporary home)

Run on 2026-12-25 with git 2.47.3, bash 5.2.37, GNU sed 4.9, in a fresh folder under `/tmp` with `HOME` set to a scratch folder:

- A program planted through `core.fsmonitor` runs on a plain `git status` and on a plain `git diff --shortstat`; with `-c core.fsmonitor=false` neither runs it. So the control step of the git settings test passes on this machine.
- In a subfolder of a repository, `git rev-parse --is-inside-work-tree` prints `true`, and `git status --porcelain -- .` lists only that subfolder's change (one entry instead of two).
- A commit title with a backslash, a quote and a tab comes back unchanged from `git log --format=%s`.
- A linked working copy has `.git` as a file.
- `sort -z` and `sed -z -n '1,2p'` keep NUL-ended entries whole, also one that holds a line end.

## Pre-check

Checked after the Wave 3 gate (full gate passed: 6 phases, 6 tasks numbered 1 to 6, each phase has a task, every `Depends on` names a lower task, no checkbox or numbered line, no absolute path, every deliverable, acceptance check and failing-first row of the source is covered by a task).

- Files named by the tasks: all five exist (`bootstrap_scan.sh`, `parse_session_log.py`, `SKILL.md`, `refs/investigators.md`, `tests/unit/test_crash_recovery_bootstrap.py`), and so do the files only read (`src/superclaude/skills/ccsession-tag/scan_sessions.py`, `tests/sweep/test_git_config_hole.py`, `tests/skills/test_worker_contract.py`, `tests/skills/test_issue_worker_agents.py`, `tests/unit/test_cli_install.py`).
- Symbols named by the tasks resolve: the eight functions of the scan at the line ranges above; `main` of the parser; the test helpers `_scan_env` (line 32), `_run_scan` (line 44), `_project` (line 55); the existing tests `test_skill_pre_approves_only_these_tools` (line 168), `test_bootstrap_scan_resolves_session_logs_from_home` (line 191), `test_bootstrap_scan_empty_and_large_inventories` (line 221).
- Dependents no task names: none found beyond those listed under Dependents (the two out-of-scope documents are named in the plan's Constraints).
- Count: 5 changed files, 10 files or symbols checked, 0 missing.
