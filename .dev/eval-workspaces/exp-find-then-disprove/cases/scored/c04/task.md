# Task

Print the warning of `eval run` on stderr with and without `--json`

Source item 3. In `eval_run` in `src/superclaude/cli/eval/commands.py` the warning `eval run: WARNING: _NullLifecycleExecutor active — non-production executor selected; run results MUST NOT be treated as authoritative.` is printed with `click.echo(..., err=True)` only when the factory carries the tag and `--json` is not given. The comment block above the condition says that `--json` must suppress it because the test runner mixes stderr into standard output. That is no longer the reason to hide it: the warning goes to stderr, standard output stays valid JSON, and tests read `result.stdout`.

First add the test `test_json_run_prints_the_warning_on_stderr(clean_claude_home, allowlisted_output_dir)` to `tests/cli/eval/test_eval_run.py`: it runs `eval run --suite eval_smoke --output-dir <dir> --json` in process and asserts that `NullLifecycleExecutor` is in `result.stderr` and that `json.loads(result.stdout)` succeeds. Run the file and save the output (the test must fail). Then change the condition to `if no_executor:` (the value Task 3 reads once), keep the warning text unchanged, and rewrite the comment block above it: the warning is printed once per run on stderr, with and without `--json`; the tag is read from the factory without building an executor; a factory without the tag prints no warning.

Constraints:
- Not changed: the rule in `src/superclaude/cli/eval/runner.py` that an empty list of checks is PASS; `src/superclaude/cli/eval/coverage.py`; `src/superclaude/cli/eval/models.py`; the summary schema; `src/superclaude/cli/eval/pty/CHECKLIST.md`, `src/superclaude/cli/eval/pty/PROVENANCE.md`, `NOTICE`. No new field is added to any JSON output. The class `_NullLifecycleExecutor`, the function `_resolve_executor_factory` and its tag `produces_null_executor` stay.
- Not built: a real executor; connecting the checks of a suite file; `--no-mcp`.
- Texts outside the allowed files that describe the warning (`docs/user-guide/eval-pipeline.md`, `src/superclaude/agents/eval-run-reporter.md`, the files of `src/superclaude/skills/sc-cli-eval-protocol/`) are not changed here; the pull request names them as a follow-up.

Acceptance criteria:
- The warning text in `src/superclaude/cli/eval/commands.py` is unchanged, character for character; the condition no longer mentions `as_json`; the comment above it no longer says that `--json` suppresses the warning.
