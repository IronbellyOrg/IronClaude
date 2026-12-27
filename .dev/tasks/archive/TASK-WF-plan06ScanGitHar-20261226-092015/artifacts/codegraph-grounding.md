# Codegraph grounding for TASK-WF-plan06ScanGitHar-20261226-092015

## Run state

- index_state: fresh (codegraph_status: 6900 files, 0 added, 0 modified, 0 removed since the index)
- checked_at: 2026-12-26T09:20Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1779
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1779
- access: mcp
- Note: the index holds Python, YAML and a few other languages. The shell script and the Markdown files this plan changes are not indexed, so they were resolved with Read and Grep (the floor). No `graph:*` token: the readiness check itself was fresh.

## Resolved symbols

Read in full at commit 311c111e6:

- `src/superclaude/skills/sc-crash-recovery/scripts/bootstrap_scan.sh` (345 lines). Git is called only inside the function `git_state` (lines 188 to 244): `rev-parse --is-inside-work-tree` (197, 198), `config --name-only --get-regexp` (221), `status --porcelain --ignore-submodules=all -- .` (231), `diff --shortstat --ignore-submodules=all --no-ext-diff --no-textconv -- .` (233), `ls-files --others --exclude-standard` (237), `log -1 --format='%ci %h %s'` (239). Line 16 exports `GIT_NO_LAZY_FETCH=1 GIT_OPTIONAL_LOCKS=0`. Lines 189 to 191 hold the five `-c` settings.
- `src/superclaude/skills/sc-crash-recovery/refs/investigators.md` (183 lines). The git-state helper is section `## 4. git-state` (lines 107 to 140): one filter check command (117), six git commands (121 to 126), and the paragraph of flags (128).
- `src/superclaude/skills/sc-crash-recovery/SKILL.md` (162 lines): `allowed-tools` (line 4) pre-approves `Bash(git status *)` and `Bash(git ls-files *)`; the scan step (60 to 79); the investigator table (85 to 91); the shared codebase-search sentence that names `git remote get-url origin` (111).
- `tests/unit/test_crash_recovery_bootstrap.py` (1221 lines): helpers `_scan_env` (37), `_run_scan` (49), `_project` (61), `_repo` (83), `_stand_in` (108), `_named_on_stderr` (121), `_plant` (778), `_skill_text` (1130), `_investigator_prompt` (1134); constants `FILTER_REASON` (1122), `NO_GIT_STATE` (1123).
- `.dev/tasks/done/TASK-WF-plan04CrashRecov-20261225-213615/artifacts/choice2-cost.md` (96 lines): the cost of dropping the git calls, named by the source.

Installed git: version 2.47.3. `git help --config` prints 903 setting names in 98 sections. The manual pages are installed under /usr/share/man (the source for each list entry).

Probe (throwaway folder under /tmp, scratch HOME, removed afterwards; script kept outside the repository): a private git folder that holds a copy of `HEAD`, a settings file written by the probe, and links to `objects`, `refs`, `packed-refs`, `info`, `logs` of the repository answered `status`, `diff --shortstat`, `diff --stat --staged`, `ls-files --others --exclude-standard`, `log`, `stash list` and `branch --show-current` with the same answers a plain call gives, for a repository and for a linked worktree. Programs planted in the repository's settings (`core.fsmonitor`, `filter.<name>.clean`, `diff.external`) started on plain calls (control) and did not start on the private-folder calls. The repository's index file and git folder were unchanged afterwards. `git config --file <the repository's settings file> --name-only --get-regexp ...` read the planted filter name as data.

## Dependents

- `tests/unit/test_crash_recovery_bootstrap.py`: every scan test runs `bootstrap_scan.sh`; the text tests at lines 1141 to 1221 read `SKILL.md` and `refs/investigators.md`. Tests that pin today's helper flags and must be replaced by stricter ones: `test_git_prompt_turns_fsmonitor_off` (1152), `test_git_prompt_checks_for_a_filter_first` (1187), `test_git_prompt_fetches_nothing_and_writes_no_index` (1198), `test_git_prompt_enters_no_nested_repository_and_checks_no_signature` (1206), `test_skill_pre_approves_only_these_tools` (242).
- Tests that pin scan behaviour the new call must keep: `test_worktree_and_subfolder_are_repositories` (562), `test_warning_from_git_does_not_hide_a_repository` (587), `test_refused_repository_is_named_from_a_subfolder` (597), `test_failing_git_status_is_named` (613), `test_output_is_json_for_hostile_text` (633), `test_planted_git_program_is_not_run` (695), `test_planted_git_filter_is_not_run` (727), `test_missing_object_starts_no_remote_program` (786), `test_scan_writes_no_index_and_starts_no_hook` (846), `test_nested_repository_is_never_entered` (882), `test_signed_tip_starts_no_signature_checker` (940), `test_plain_folder_is_not_a_repository` (996), `test_repository_without_commits` (1002), `test_stderr_is_empty_when_nothing_is_wrong` (1012).
- `tests/unit/test_cli_install.py` lines 209 to 213: a list of the skill's installed files; a new file in the skill folder must be added there.
- `tests/skills/test_worker_contract.py` lines 3817 and 3825 and `tests/skills/test_issue_worker_agents.py` line 891 name `SKILL.md` and `refs/investigators.md` of this skill.
- `tests/docs/test_post_release_docs.py` line 695 names the skill folder.
- No Python caller: the scan and the prompts are run by the skill's own text (`SKILL.md` line 62, `refs/investigators.md`).
- Documentation task: `src/superclaude/skills/ccsession-tag/README.md` line 738 and `docs/reference/model-aliases.md` line 186 (read; both say a retired model switches immediately, without the message-request limit of part 05).

## Pre-check

Checked on 2026-12-26 with Grep and Read (the changed files are shell and Markdown, which the index does not hold).

- Files the tasks name that exist: `src/superclaude/skills/sc-crash-recovery/scripts/bootstrap_scan.sh`, `src/superclaude/skills/sc-crash-recovery/refs/investigators.md`, `src/superclaude/skills/sc-crash-recovery/SKILL.md`, `tests/unit/test_crash_recovery_bootstrap.py`, `tests/unit/test_cli_install.py` (the skill's file list is at lines 209 to 213), `tests/skills/test_worker_contract.py`, `tests/skills/test_issue_worker_agents.py`, `src/superclaude/skills/ccsession-tag/README.md`, `docs/reference/model-aliases.md`, `src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py`.
- Files the tasks create (do not exist yet, as intended): `src/superclaude/skills/sc-crash-recovery/refs/git-guard.md`, `src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh`.
- Symbols that resolve: all 14 existing tests Task 3 keeps unchanged, the 5 tests Task 4 replaces or changes, the 3 tests Task 4 keeps, the helpers `_scan_env`, `_project`, `_repo`, `_stand_in`, `_plant`, `_run_scan` and the constants `QUOTING` (1110), `FILTER_REASON` (1122), `NO_GIT_STATE` (1123) of the test file; `_forward_tier` (910), `_is_message_request` (623) and the line `if reason == "retired model" and not self._is_message_request():` (1017) of the gateway helper.
- Dependents no task names: `tests/docs/test_post_release_docs.py` line 695 names the skill folder only (no file list), so it needs no change. Seven test files name `model-aliases.md` or the launcher README (`tests/unit/test_cli_install.py`, `tests/swarm/test_coder_tier_env_2026_10.py`, `tests/skills/test_turn_end_marker.py`, `tests/skills/test_model_alias_policy.py`, `tests/skills/test_implement_launch_alias.py`, `tests/review/test_decide_seat_files.py`, `tests/core/test_orca_session_launch_guidance.py`); Task 6 finds them by search and runs them.
- Count: 10 existing files, 2 new files, 0 names that do not resolve, 0 unnamed dependents that need a change.
