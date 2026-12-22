No earlier blocking findings were given, so there are no status lines to write. I found no blocking finding.

I reran the module on the unchanged `src/` tree and got `30 failed, 2 passed in 1.01s`, which matches the saved log.

| AC | Mark | Citation |
|---|---|---|
| T1.AC1 | met | `tests/cli/reflect/test_preview_matches_process.py:187-212` (preview arm: depth `standard`/`deep` × reviewers 1/2/3 × `--print-command`/`--dry-run`, 12 cases). `:218-289` (real arm compares scorer argv, scorer stdin and reviewer brief to the preview). `:295-327` (legacy route with a patched `runner_mod.ClaudeProcess`). `:333-355` (no credentials, default transport). `:361-381` (unreadable tasklist and a 300 KB tasklist; 7,500 lines of 41 bytes is 307,500 bytes). `:387-464` (options line and header). `:470-479` (route-predicate truth table). |
| T1.AC2 | met | The `fake_process` fixture installs the fake and asserts the three guards at `:118-120`. `FakePopen.wait()` sets `returncode = 0` at `:76`. The real arm asserts `len(fake_process.sent) == reviewers` at `:244`, and 0 or 1 fake calls at `:250` and `:255`, so a vacuous pass is impossible. The legacy, unreadable, large, options-from-config and header tests don't use `fake_process`. They don't install the fake, so they aren't covered by "every test that installs the fake". |
| T1.AC3 | met | The first line of `t1-unfixed-fail.log` is `uv run pytest tests/cli/reflect/test_preview_matches_process.py -q -p no:cacheprovider`. The preview-arm and real-arm tests fail on the missing `[1/2] REVIEWERS` section and the missing `--- reviewer brief ---` marker (log lines 17-54 and 69-104). The `_uses_ensemble_route` test fails with `AttributeError` (log lines 139-164). The `_preview_text` tests fail the same way (log lines 114-134). |
| T1.AC4 | met | `git status --short src tests docs Makefile pyproject.toml` lists only `?? tests/cli/reflect/test_preview_matches_process.py`. |
| T1.AC5 | met | The first line of `t1-mypy-baseline.log` is the required `uv run --extra dev mypy ...` command. The last line is mypy's own result line, `Found 4 errors in 2 files (checked 2 source files)`. There is no spawn error. |

F1.1 ac=T1.AC3 at=.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-034024/artifacts/t1-unfixed-fail.log:17 anchor="the preview prints `/sc:reflect --mode post`" chk=n,n,n,n family=log-truncation fix=none needed [covers=none]: Note only. pytest truncates the preview text to `/sc:refle...` in the log, so the literal `/sc:reflect --mode post` never appears. The failures are still clearly from the old preview, because the section markers are absent.

F1.2 ac=scope at=tests/cli/reflect/test_preview_matches_process.py:143-153 anchor="`resolve_config(tasklist, depth=depth, model=\"opus\", transport=\"stub\", reviewers=n, output_dir=out)`" chk=n,n,n,n family=spec-literal-drift fix=none needed [covers=none]: Note only. `_config` adds `promote=True`, which the spec's real-arm call omits. The CLI default is `--promote` (`src/superclaude/cli/reflect/commands.py:236-239`) and `resolve_config` defaults to `promote=False` (`src/superclaude/cli/reflect/config.py:253`). Passing `True` makes the real-arm config match the CLI preview config. Nothing that is compared depends on promote.

**Delta since the previous review.** The new `_index_of` helper at `:178-181` replaces two inline `.group(1)` calls with the same behaviour, plus an `assert match is not None` so a bad filename reports its path. It changes no assertion semantics.

I checked these against live source and they hold:
- **Config fields:** `tier2_fallback_enabled`, `tier2_fallback_ladder`, `isolate_reviewers`, `executor_model`, `spec_path` and `reachability` exist in `src/superclaude/cli/reflect/models.py:69-116`.
- **Fallback with stub transport:** `config.py:340` forces fallback off for the stub transport, so the header test's `fallback=off` default is right.
- **Header strings:** the `fallback=on (ladder T1Model01 -> T1Model02)` and `Tier 2 ensemble route (preview only: ...)` strings match the plan's own format at plan line 69.

Two assertions can't be proven until the fix lands, so they pass or fail with the later tasks: the empty-brief claim for an unreadable tasklist, and the header strings.

Two tests pass on the unfixed code, as expected: `test_legacy_route_preview_is_unchanged_and_equals_the_launch_prompt` and `test_options_line_absent_at_defaults`.

Files (all under `/home/coder/workspaces/worktrees/IronClaude/issue-563`):
- `tests/cli/reflect/test_preview_matches_process.py`
- `.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-034024/artifacts/t1-unfixed-fail.log`
- `.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-034024/artifacts/t1-mypy-baseline.log`
