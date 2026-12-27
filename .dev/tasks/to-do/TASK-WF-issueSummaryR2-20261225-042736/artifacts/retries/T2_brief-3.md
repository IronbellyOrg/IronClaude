pick: advice-3-a.md; runner-up: advice-3-b.md; reason: tie, -a
## Task 2: Add `superclaude coordinator plan-check` and its tests
Acceptance criteria:
- `uv run superclaude coordinator plan-check --help` exits 0 and states the one-account limit; `uv run superclaude --help` lists `coordinator`.
- A test shows that a result file written by the worker and saying the review passed does not permit the build, both inside the worker's worktree and outside it: `plan-check` exits 1 for each.
- A test shows that the coordinator's own passing result for the unchanged plan text exits 0, and that a failed, missing, unreadable, copied or stale result exits 1 with the word listed above.
- `uv run pytest tests/cli/test_coordinator_plan_check.py tests/cli/test_cli_registration.py tests/skills/test_release_testing_coverage.py -q` passes (M2), output saved to `./artifacts/t2-test.log`.
- `git status --short src/superclaude/hooks src/superclaude/skills/sc-implement-protocol` prints nothing.
- Start state: none, reads no runtime id at start: src/superclaude/cli/main.py:608
Steps:
1. After the revert, restore the parts already marked met by applying `/home/coder/workspaces/worktrees/IronClaude/issue-1170/.dev/tasks/to-do/TASK-WF-issueSummaryR2-20261225-042736/artifacts/retries/T2/attempt-2.diff`. Leave `main.py`, `test_cli_registration.py`, `catalogue.md` and `G08-coordination.md` exactly as the diff makes them. The count of 23 in the registration test is correct: I counted the names in the set.

2. In `src/superclaude/cli/coordinator.py`, delete `_PATH_ERRORS` and its comment, add `import os`, and replace `_top` and `_beside` with versions that catch nothing. `src/superclaude/cli/evidence/cli.py:63-71` already reads git's output as bytes in this way.
   ```python
   def _top(folder: Path) -> Path | None:
       """The git top level of `folder`, symbolic links resolved, or None."""
       done = subprocess.run(
           ["git", "-C", str(folder), "rev-parse", "--show-toplevel"],
           capture_output=True,
           check=False,
       )
       if done.returncode or not done.stdout.strip():
           return None
       # Bytes, not text: a path need not be valid UTF-8 or free of end spaces.
       return Path(os.fsdecode(done.stdout.removesuffix(b"\n"))).resolve()


   def _beside(value: object, folder: Path) -> bool:
       """True when `value` is a path whose resolved parent is `folder`."""
       if not isinstance(value, str) or not value:
           return False
       return (folder / value).resolve().parent == folder
   ```

3. Give `_word` one `try` over its whole body and remove every inner `try`/`except`. Keep the order of the checks and every returned word as they are in attempt-2.diff:93-168. The only new statements are the `on_error` lines:
   ```python
   def _word(plan: str, review: str, plan_sha256: str | None) -> str:
       # The word of the step in progress: any error, foreseen or not, prints it.
       on_error = "plan-unreadable"
       try:
           plan_file = Path(plan).resolve()
           plan_bytes = plan_file.read_bytes()
           plan_tree = _top(plan_file.parent)
           # plan_tree None check, then the --plan-sha256 check: unchanged

           on_error = "review-not-own-run"
           own_tree = _top(Path.cwd())
           # own_tree check: unchanged

           on_error = "review-unreadable"
           result = Path(review).resolve()
           # inside plan tree, missing, outside own tree: unchanged, same order
           data = yaml.safe_load(result.read_text(encoding="utf-8"))
           # mapping check: unchanged

           on_error = "review-not-own-run"
           # the two _beside checks: unchanged

           on_error = "review-broken"
           # all remaining checks: unchanged
           return "pass"
       except Exception:  # never a traceback, never a pass
           return on_error
   ```
   Use `except Exception`, not `except BaseException`, so that Ctrl-C still stops the command. `on_error` must never hold `pass`. Leave `plan_check` as it is.

4. In `tests/cli/test_coordinator_plan_check.py`, keep every existing test, including those for the NUL character, the unreadable folder and the deleted folder. Their expected words do not change. Add this fault-injection test, which covers the `UnicodeDecodeError` case that review-2.md:10 asks for:
   ```python
   class Unforeseen(Exception):
       """An error type the command does not know."""


   @pytest.mark.parametrize(
       "error",
       [Unforeseen("x"), UnicodeDecodeError("utf-8", b"\xff", 0, 1, "x")],
       ids=["unforeseen", "decode"],
   )
   @pytest.mark.parametrize(
       ("target", "failing_call", "word"),
       [
           ("subprocess.run", 1, "plan-unreadable"),
           ("subprocess.run", 2, "review-not-own-run"),
           ("yaml.safe_load", 1, "review-unreadable"),
           ("_beside", 1, "review-not-own-run"),
           ("_is_count", 1, "review-broken"),
       ],
   )
   def test_any_error_in_any_step_gives_that_steps_word(
       trees, monkeypatch, target, failing_call, word, error
   ):
       coord, _, plan = trees
       result = write_result(coord / "review")
       owner, _, name = f"superclaude.cli.coordinator.{target}".rpartition(".")
       real = getattr(pkgutil.resolve_name(owner), name)
       calls = 0

       def fake(*args, **kwargs):
           nonlocal calls
           calls += 1
           if calls == failing_call:
               raise error
           return real(*args, **kwargs)

       monkeypatch.setattr(f"{owner}.{name}", fake)
       assert check(monkeypatch, coord, plan, result) == (word, 1)
       assert calls == failing_call
   ```
   Add `import pkgutil` to the imports.

5. Add a test on real folders, which review-2.md:10 says was not confirmed end to end. It must print `pass`, because such a plan does lie in a git tree:
   ```python
   @pytest.mark.parametrize("odd_tree", ["coord", "worker"])
   def test_tree_whose_path_is_not_utf8_still_passes(
       trees, monkeypatch, tmp_path, odd_tree
   ):
       coord, worker, _ = trees
       odd = tmp_path / os.fsdecode(b"odd\xff")
       try:
           (coord if odd_tree == "coord" else worker).rename(odd)
       except OSError:
           pytest.skip("this file system refuses such a name")
       if odd_tree == "coord":
           coord = odd
       else:
           worker = odd
       result = write_result(
           coord / "review", report_path="REPORT.md", audit_log_path=None
       )
       assert check(monkeypatch, coord, worker / "plan.md", result) == ("pass", 0)
   ```

6. Check that the guard is really in one place: `grep -n "except" src/superclaude/cli/coordinator.py` must print exactly one line, the `except Exception` in `_word`.

7. Run `uv run pytest tests/cli/test_coordinator_plan_check.py tests/cli/test_cli_registration.py tests/skills/test_release_testing_coverage.py -q` and save the output to `./artifacts/t2-test.log`. Then run `uv run ruff check` and `uv run ruff format --check` on the two new files, `uv run superclaude coordinator plan-check --help`, `uv run superclaude --help`, and `git status --short src/superclaude/hooks src/superclaude/skills/sc-implement-protocol` (it must print nothing). Because `catalogue.md` belongs to a skill, also run `make sync-dev` and `make verify-sync`, and stage nothing under `.claude/`.

differs-by: The command stops listing error types at each call. One `except Exception` around the whole decision returns a word that is set before each step, so an error nobody foresaw still prints a closed word.
