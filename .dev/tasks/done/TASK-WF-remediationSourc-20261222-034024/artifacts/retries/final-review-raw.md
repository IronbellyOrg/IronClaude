issues

- T1.AC1 met: `tests/cli/reflect/test_preview_matches_process.py:187-212` (preview arm), `:218-289` (real arm), `:295-327` (legacy route), `:333-355` (no credentials), `:361-381` (unreadable and 300 KB tasklists), `:387-464` (options line and header), `:470-479` (route-predicate table).
- T1.AC2 met: the `fake_process` fixture asserts all three guards at `:118-120`. `FakePopen.wait()` sets `returncode = 0` at `:76`. The real arm counts fake calls and sends at `:244`, `:250` and `:255`.
- T1.AC3 met: `artifacts/t1-unfixed-fail.log:1` is the command, and `:196` reads `30 failed, 2 passed`. The two passes are the legacy-route test and the defaults options-line test. The truth-table cases fail because `_uses_ensemble_route` is missing. The log truncates the preview to `/sc:refle...` (noted, see below).
- T1.AC4 met: `git diff --name-only` between the T1 and T2 start shas lists only `tests/cli/reflect/test_preview_matches_process.py` outside `.dev/`.
- T1.AC5 met: `artifacts/t1-mypy-baseline.log:1` is the command, and `:10` is `Found 4 errors in 2 files`.
- T2.AC1 met: `src/superclaude/cli/reflect/runner.py:77` (`_TIER2_DEPTHS`), `:595-606` (`_uses_ensemble_route`, the only use of `ClaudeProcess is _ProductionClaudeProcess` at `:604`), `:632` and `:634` (`_audit_once`). `expected_tier` still feeds `derive_verdict` at `:670`.
- T2.AC2 met: `artifacts/t2-reflect-suite.log` ends `389 passed, 32 deselected`, and `artifacts/t2-named-tests.log` shows 19 passed. I ran `tests/cli/reflect` myself and got `421 passed`.
- T2.AC3 met: `artifacts/t2-truth-table.log:13` shows 6 passed, and the test is at `tests/cli/reflect/test_preview_matches_process.py:470-479`.
- T2.AC4 met: the diff changes only the predicate line and the `expected_tier` line. Neither branch body changed, and `_build_prompt` and `_claude_argv_preview` are untouched.
- T3.AC1 met: `artifacts/t3-regression-pass.log:1` is the command, and `:14` is `32 passed`.
- T3.AC2 met: `runner.py:520-591` builds the preview. The argv appears only on the `argv:` line (`:582-586`), and the reviewer brief sits between the two markers. The preview-arm and real-arm tests at `test_preview_matches_process.py:187-289` assert the exclusions and the equality with the real process input.
- T3.AC3 met: `artifacts/t3-reflect-suite.log` shows `1 failed, 420 passed`. The one failure is `test_default_promote_is_on_regression_guard`, which Task 4 edits.
- T3.AC4 met: `runner.py` has no `import subprocess` (grep count 0) and still contains `ClaudeProcess`, `_apply_remediation` and `/sc:implement `. The preview tests assert `not out.exists()`.
- T3.AC5 met: the `run()` print gate at `runner.py:736-744` sits after `preflight(config)` and before `_child_env()` at `:759`, and prints `self._preview_text()`.
- T4.AC1 met: `tests/cli/reflect/test_promote_plumbing.py:11` is the only `patch` import. The three tests wrap their invoke in `patch("superclaude.cli.reflect.runner.ClaudeProcess")` and call `mock_cls.assert_not_called()`. The original assertions are unchanged.
- T4.AC2 met: `artifacts/t4-reflect-suite.log` ends `421 passed`.
- T4.AC3 met: `artifacts/t4-make-lint.log` ends `All checks passed!` and `Errors: 0`.
- T4.AC4 met: `artifacts/t4-mypy.log:1` is the command. Its 4 errors are the same as in `t1-mypy-baseline.log` apart from line numbers, and none names the new test module.
- T5.AC1 met: `docs/guides/reflect-cli-tools-guide.md:135-136`, `:164-172`, `:246`, `:491-493` and `:515`. A grep for "composed" returns nothing.
- T5.AC2 met: `artifacts/t5-docs-parity.log:13` shows 2 passed.
- T5.AC3 met: the diff between the T5 and T6 start shas lists only `docs/guides/reflect-cli-tools-guide.md` outside `.dev/`.
- T6.AC1 met: `artifacts/t6-g03-dryrun.log:1-2` has the command, then `<repo>/.venv/bin/superclaude`. It also shows the `Tier 2 ensemble route (preview only: nothing is launched and no output` line, `dry-run exit=0`, and `.git`, `TASK.md`, `app.txt`. This matches `docs/testing/release/G03-review-reflect.md:129,133-135`.
- T6.AC2 met: `artifacts/t6-release-steps.log` shows 90 passed.
- T6.AC3 met: `artifacts/t6-make-test.log` ends `44433 passed, 91 skipped, 8 xfailed` and `make-test-rc=0` (lines 44628-44629). The log is dated 06:25. All delivered files were last modified by 04:16, so the run covers the final code.
- T6.AC4 met: the diff between the T6 start sha and the working tree lists only `docs/testing/release/G03-review-reflect.md` among the delivery files.
- Scope: `git status --short` and `git diff --name-only 58fbb420…` show only the five plan files. Production edits are confined to `runner.py`.
- Constraints: none of the substrings `subagent`, `Task(`, `import anthropic`, `from anthropic` or `Popen(` appear in `runner.py`. `build_worker_prompt` has no environment read or mkdir. The tests replace only the `subprocess` name inside `process_mod`. I did not run `make test`.

**Findings**

1. T1 saved prompt `artifacts/retries/T1/prompt-1-1.md` is missing a template line.
   - The line `Delta diff from the previous reviewed tree (empty on the first review):` is absent. The labels run from line 21 (Diff) straight to line 22 (Earlier blocking findings), and `prompt-1-2.md:22` has the line.
   - Answers: ac-outcome-missing n, false-claim n, harmful-effect n, quoted-constraint-breach y.
   - Anchor: "may not add, remove or reword any criterion" (`~/.claude/skills/sc-implement-protocol/refs/qa.md:319`) and your instruction that a removed non-blank line is `issues`.
   - `prompt-1-2.md` is template-exact and the T1 complete line follows it. The defective file still has to go through the saved-prompt recovery, which moves it to `superseded-prompts/`.
2. T6 saved prompt `artifacts/retries/T6/prompt-6-1.md:25` has a reworded template line.
   - It reads "every AC you mark carries a `path:line`…". The template at `qa.md:334` reads "every AC you mark, met or unmet, carries a `path:line`…". The T2 to T5 prompts have the full wording.
   - Answers: ac-outcome-missing n, false-claim n, harmful-effect n, quoted-constraint-breach y.
   - Anchor: the same `qa.md:319` text. The T6 criteria themselves are met, as listed above. The template difference is the only blocker.

I compared the non-slot lines of all seven saved prompts with the template. Only these two differ, apart from the slot-content note below. All seven have the start sha on line 1 and the slots in order.

**Notes checked** (all `noted`, four answers `n`)
- `retries/T1/notes.md` lines 2-5, where F1.1 is the `/sc:refle...` log truncation and F1.2 is the file-time ordering and the extra `promote=True` argument in `_config`. The reasons for failure still show: the preview starts `claude … /sc:refle…`, the assertion fails on the missing `[1/2] REVIEWERS`, and the `_preview_text` AttributeError is also in the log.
- `retries/T5/notes.md` line 2 (guide line 193 still true) and line 3. Line 3 is the diff text that lost its last two lines in the typed reviewer message. That is slot content, not template text, and `prompt-5-1.md` holds the full diff, so it is not a template difference.
- `retries/T6/notes.md` line 2, marked `superseded`, so history only. I confirmed the second `make test` run it points to (`44433 passed`, rc=0).

`artifacts/hc5-review.md` does not exist yet. The plan expects that, so the pipeline-hardening verdict stays `blocked`.
