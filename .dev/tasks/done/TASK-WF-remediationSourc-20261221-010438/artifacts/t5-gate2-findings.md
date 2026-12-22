# Gate run 2 (after the coordinator merged origin/integration, HEAD 5843d1b17)

Environment fixes applied in this worktree only: `uv sync --extra dev` (ruff is back), mode 755 on `src/superclaude/hooks/scripts/ask-format-check.sh` and `src/superclaude/skills/sc-release-testing-protocol/scripts/build-template.sh`.

Full run: `.dev/issues/1051/gate2-make-test.log`: `9 failed, 43234 passed, 89 skipped, 8 xfailed in 3486s`. The seven failures of run 1 are gone (the settings-file test, the mode tests, the ruff tests, the timing test).

The nine failures:
- `tests/sweep/test_cli_contract.py::test_a_failing_json_publish_is_one_stderr_line_and_changes_nothing_else`: passed on the rerun (`gate2-rerun9.log`), a load-dependent failure.
- Eight tests of `tests/unit/test_ccsession_tag.py` (`test_orca_ctrl_c_cancels_without_starting_claude`, `test_orca_ctrl_c_while_line_mode_is_off_restores_the_terminal`, `test_ask_ctrl_c_while_line_mode_is_off_exits_130_and_restores`, `test_ask_prints_only_the_name_on_stdout`, `test_ask_default_limit_is_30_seconds_and_shown_in_the_question`, `test_ask_limit_0_waits_for_ever_and_drops_the_limit_from_the_question`, `test_ask_hint_placeholder_follows_the_limit`, `test_ask_ctrl_c_while_pasted_text_is_collected_exits_130_and_restores`). They fail again on every rerun in this worktree (`gate2-rerun9.log`, `gate2-rerun-quiet.log`, `gate2-subset.log`, `gate2-subset-cleanvenv.log`). Error text: the launcher prints "Shim already running on 127.0.0.1:4555 (reusing)" and then a `ConnectionRefusedError` from a Python helper.

Clean-copy check (no git worktree, no stash): the worktree content without my five files, copied to `/tmp/int1051` (HEAD content of the five files, a fresh `uv sync --extra dev`), run there: the whole `tests/unit/test_ccsession_tag.py` gives `508 passed in 224s` (`gate2-clean-copy-ccsession.log`), and the subset `-k "ask_ or ctrl_c"` gives `26 passed in 32s` (`gate2-clean-copy-subset.log`). The same subset run in this worktree with the clean copy's Python environment still fails 8 (`gate2-subset-cleanvenv.log`), so the cause is not the Python environment and not my five files (they are skill scripts and tests of the issue-comment merge, unrelated to the launcher). One of the eight run alone in this worktree passed (32 s).

So these eight do NOT fail identically on a clean copy; they fail only in this worktree path on this machine. A real proxy process (pid 1441, started from `~/.claude/skills/ccsession-tag/`, running about 32 hours) is alive on this machine, and the launcher script's "reuse a running shim" branch is what the failing tests hit. I did not stop that process (it is the machine's own, not mine) and I did not change any test.

Later experiments (the coordinator stopped without answering, so I decided: no stop of the machine's proxy, no test change, no acceptance):
- A plain copy of the clean content placed next to the worktrees (same parent folder, no `.git`, no `.dev`) with the clean copy's Python environment: the subset passes, 26 passed (`gate2-clean-copy-sibling-path.log`). So the folder path is not the cause.
- The same copy with my five changed files laid over it: the subset passes, 26 passed (`gate2-copy-with-my-files.log`). So my change is not the cause.
- Remaining differences between this worktree and those copies: the worktree's `.git` pointer file, the 1.3 GB `.dev` folder, `.codegraph`, `.superclaude`, and caches. None was tested. I removed my temporary sibling copy; `/tmp/int1051` (clean copy and its venv) is still there.

Not verified: why the same tests pass under `/tmp/int1051` and fail under the worktree path; I did not compare the worktree's git metadata or hidden state files.
