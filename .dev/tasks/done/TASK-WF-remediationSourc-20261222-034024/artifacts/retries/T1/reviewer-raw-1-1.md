No earlier blocking findings exist, so there are no status lines. I re-ran nothing. I read the test module, both logs and `git status` from disk.

**Per-AC marks**
- T1.AC1 met. Every required test is present:
  - Preview arm: `tests/cli/reflect/test_preview_matches_process.py:181-206`, over depth, reviewers 1-3 and both flags.
  - Real-arm comparison of scorer argv, stdin and brief: `:212-285`.
  - Legacy route with a patched `ClaudeProcess`: `:291-323`.
  - No credentials with the default transport: `:329-351`.
  - Unreadable and 300 KB tasklists: `:357` and `:368`.
  - Options line: `:383`, `:393` and `:414`.
  - Route-predicate truth table: `:466-475`.
  - The docstring at `:10-13` states the stub-transport scorer launch and issue 565.
- T1.AC2 met. The `fake_process` fixture asserts all three guards at `:118-120`. `wait()` sets `returncode = 0` at `:76`. The real arm asserts the call counts at `:238`, `:244` and `:249`. The tests that skip the fake call `_preview_text` or the predicate directly and launch nothing.
- T1.AC3 met. Citations are `.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-034024/artifacts/t1-unfixed-fail.log:1` and `:196`. Line 1 is the command, and line 196 reads `30 failed, 2 passed`.
  - The 12 preview-arm tests fail on `assert "[1/2] REVIEWERS" in text`, and the 6 real-arm tests fail inside `_brief(text)`.
  - The real-arm tests pass the `len(sent) == reviewers` and `len(set(sent)) == 1` asserts first (`test_preview_matches_process.py:238-239`), then fail at `:240`. The real run happened on the unfixed code.
  - The 6 route-predicate tests fail with `no attribute '_uses_ensemble_route'`.
  - The 2 passes are the legacy-route test and the options-line-at-defaults test, neither of which the AC lists as failing.
- T1.AC4 met. `git diff HEAD -- src` is clean and `git status` shows no tracked change. The only new source file is `tests/cli/reflect/test_preview_matches_process.py`. The test module imports `subprocess` only for `PIPE`, `TimeoutExpired` and the not-patched assertion (`:21`, `:112-113`, `:120`). It patches the name `subprocess` inside `process_mod` with a `SimpleNamespace` (`:107-115`), not the shared `Popen`.
- T1.AC5 met. `t1-mypy-baseline.log:1` is the command and the last line is `Found 4 errors in 2 files (checked 2 source files)`. There is no spawn error. The errors are a missing `yaml` stub and `resolve_config` typing in `test_promote_plumbing.py:19`. Both checked files are unchanged, so this is a valid baseline.

**Findings (non-blocking, all four checks `n`)**
F1.1 ac=T1.AC3 at=.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-034024/artifacts/t1-unfixed-fail.log:5 anchor="because the preview prints `/sc:reflect --mode post`" chk=n,n,n,n family=log-truncation fix=optionally re-run with `--tb=short -vv` or `-o truncation_limit_chars=0` so the log shows the full `/sc:reflect --mode post` preview text: Pytest cut the preview text to `/sc:refle...`, so the log never contains `--mode post`. The failures are still proven by the missing `[1/2] REVIEWERS` and `[2/2] SCORER` sections. This is a form gap only.

F1.2 ac=T1.AC5 at=tests/cli/reflect/test_preview_matches_process.py:1 anchor="Before any edit is saved" chk=n,n,n,n family=ordering fix=none needed: The test file's last-write time (03:50:04) is 15 seconds before the mypy log's (03:50:19), so the strict ordering cannot be shown from the files. This does not matter in substance, because mypy only checks `runner.py` and `test_promote_plumbing.py`, which `git` shows unchanged.

**Other notes**
- `FakePopen.__init__` opens a stdin file that nothing closes (`:70`). This is a possible `ResourceWarning`, not a defect.
