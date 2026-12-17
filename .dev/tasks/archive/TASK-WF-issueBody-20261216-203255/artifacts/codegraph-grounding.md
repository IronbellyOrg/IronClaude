# Codegraph grounding

## Run state

- index_state: fresh (codegraph_status: 5939 files, 0 added, 0 modified, 0 removed since the index at 2026-12-16T20:13:45Z)
- checked_at: 2026-12-16T20:33:00Z
- worktree_root: this worktree (the checkout the run started in)
- projectPath: the worktree root
- access: MCP tools listed and answered
- note: the index holds no shell-script symbols (`codegraph_search build_rows` found only an unrelated Python function), so graph:no-symbols applies to every `.sh` lookup; Grep and Read were used for the shell scripts

## Resolved symbols

- `build_rows` (record.sh:654), `read_results` (record.sh:674), `compute_carry` (record.sh:732), `read_waivers` (record.sh:641), `compute_build` (record.sh:789), `cmd_build` (record.sh:816), `cmd_post` (record.sh:864): read in full
- `read_subs` (common.sh:255), `append_row` (common.sh:367), `expand_rows` (common.sh:387): read in full
- `cmd_propose` (file-tests.sh:370, jq call at 407), `cmd_rows` (file-tests.sh:818, calls `expand_rows` at 849)
- `FINAL_JQ` (record.sh:502 heredoc), `PRINT_JQ` (record.sh:569 heredoc), `PROPOSE_JQ` (file-tests.sh:306)
- tests: `world` fixture, `arm_build`, `run_build`, `run_post` in tests/skills/test_release_testing_record.py; `rehearsal_problems`, `REPO_NAMED` in tests/skills/test_release_testing_step_files.py

## Dependents

- `build_rows`: called only by `compute_build` (record.sh:808); `compute_build` is called by `cmd_build` (820) and `cmd_post` (870); a test pins `text.count("compute_build\n") == 2` (test_release_testing_record.py:3041), so no new line may be a bare `compute_build` call
- `expand_rows`: called by `build_rows` (record.sh:655) and `cmd_rows` (file-tests.sh:849); `append_row` is called only by `expand_rows`
- `cmd_propose`: the jq failure path sets `TEAM_STATE=invalid` (file-tests.sh:408-410); a test fakes a jq that exits 3 when it sees `--slurpfile` (test_release_testing_file_tests.py:555) to prove that path
- `rehearsal_problems` is used by the rehearsal tests of test_release_testing_step_files.py (lines 656 to 702)
- prior art for the same fix: the pr-submit scripts already moved comment JSON to `--slurpfile`, pinned by tests/pr_submit/test_static_grep.py (lines 335 to 338 and 384)

## Pre-check

Checked with `test -f` and `grep -c` (graph:no-symbols for shell scripts, Grep and Read used): all 14 files the 8 tasks name exist (the seven allowed files, `promote.sh`, `tests/skills/release_testing_fakes.py`, `tests/pr_submit/test_static_grep.py`, `templates/catalogue.md`, `src/superclaude/pr_submit/fsm.py`, `orca_worktree.py`); `worktree_same_repo` is defined once in `fsm.py`; `W-ORCA-LIST-FAILED` appears 3 times in `orca_worktree.py`. Dependents listed above are each named by a task (`compute_build` by Task 2 and 3, `expand_rows` by Task 4, `cmd_propose` by Task 4). No dependent of the touched symbols is left unnamed; `promote.sh` only uses `--argjson n "$PR"` (a pull request number, fixed size) and needs no change.
