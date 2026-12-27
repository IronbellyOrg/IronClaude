model: gpt-6.1-sol family: gpt rung: T1 launch: opus family-fallback: no verified way to start a GPT model from this session, so the Opus alias served the call
outcome: ready

| AC | why earlier attempts missed it (path:line) | change |
|---|---|---|
| T2.AC1 | Not missed: marked met at `/home/coder/workspaces/worktrees/IronClaude/issue-1170/.dev/tasks/to-do/TASK-WF-issueSummaryR2-20261225-042736/artifacts/retries/T2/review-2.md:2`. The attempt failed on the task's own sentence "It prints exactly one closed word" (`review-2.md:10`). | Rebuild the group, the options and the help text as in `attempt-2.diff:171-199`. |
| T2.AC2 | Not missed: `review-2.md:3`. | Same two refusals and tests (`attempt-2.diff:340-351`), now inside the single error boundary. |
| T2.AC3 | Marked met at `review-2.md:4`, but one unreadable form still escapes. `attempt-2.diff:125` catches only `OSError`, `ValueError`, `RuntimeError` and `YAMLError`. The parser also raises `KeyError` for `!!bool maybe` (`/home/coder/workspaces/worktrees/IronClaude/issue-1170/.venv/lib/python3.11/site-packages/yaml/constructor.py:253`) and `AttributeError` for `!!timestamp soon` (same file, lines 347-348). Found by reading, not by running. | Any error while reading or parsing the result prints `review-unreadable`. Add both texts as test cases. |
| T2.AC4 | Not missed: 75 passed (`extras-2.log:9`). No test covered an error the implementer had not listed. The three error tests (`attempt-2.diff:362-391`) each cover one known site. | Add the boundary tests of step 5, then run the three named files. |
| T2.AC5 | Not missed: `review-2.md:6`. | Touch nothing under the hooks folder or `sc-implement-protocol`. |
| T2.AC6 | Not missed: `review-2.md:7`. | Same deferred registration as `attempt-2.diff:208-210`. |

differs-by: One `try ... except Exception` around the whole decision returns the closed word of the check that was running, and every per-call `try` block is removed. Earlier attempts wrapped each call separately with a list of expected exception types (`attempt-2.diff:64-72`, `83-86`, `94-98`, `106-109`, `113-120`, `123-126`).

steps:
1. Restore the parts no review faulted from `attempt-2.diff`: the G08 entry (lines 9-20), the `main.py` registration (208-210), the catalogue row (224), the registration test (236-244) and the whole plan-check test file (254-528), including its three error tests.

2. In `src/superclaude/cli/coordinator.py`, write `_top` the way the task asks, which is how `/home/coder/workspaces/worktrees/IronClaude/issue-1170/src/superclaude/cli/evidence/cli.py:63` and `:71` do it: read bytes, drop only the final newline, decode with `os.fsdecode`. The failed attempt used `text=True` and `.strip()` instead (`attempt-2.diff:68`, `73`). That caused F3.1, and it would also cut a real trailing space from a folder name. `_top` catches nothing:
   ```python
   def _top(folder: Path) -> Path:
       """The git top level of `folder`, symbolic links resolved. Raises when there is none."""
       done = subprocess.run(
           ["git", "-C", str(folder), "rev-parse", "--show-toplevel"],
           capture_output=True,
           check=True,
       )
       top = os.fsdecode(done.stdout[:-1])
       if not top:
           raise ValueError("no git top level")
       return Path(top).resolve()
   ```

3. Give `_word` one local variable, `on_error`, and one `try` around its whole body, ending in `except Exception: return on_error`. Do not catch `BaseException`. Delete `_PATH_ERRORS` and every other `try`, including the one in `_beside`. Keep the checks and their order exactly as in the task, and set `on_error` just before each group:
   - `"plan-unreadable"`: resolve and read the plan, then `_top(plan_file.parent)`.
   - `"review-not-own-run"`: after the hash format check, for `_top(Path.cwd())` and the comparison with the plan tree.
   - `"review-unreadable"`: resolve the result path, the in-plan-tree, missing and outside-own-tree checks, then read, parse and check for a mapping.
   - `"review-not-own-run"`: the `report_path` and `audit_log_path` checks.
   - `"review-broken"`: everything after that.

   `on_error` is never `"pass"`. `return "pass"` stays the last statement inside the `try`.

4. Leave `plan_check` as it was: it prints the word from `_word` and exits 0 only for `pass`. Add a one-line comment at the `except`: any unexpected error must refuse with a word, never a traceback.

5. Add these tests to `tests/cli/test_coordinator_plan_check.py`:
   - **Boundary test, parametrized.** Use `monkeypatch` to raise `LookupError`, a type no earlier attempt caught, at each stage, and assert the exact word and exit 1. First `_top` call: `plan-unreadable`. Second `_top` call: `review-not-own-run`. `yaml.safe_load`: `review-unreadable`. `_beside`: `review-not-own-run`. `_is_count`: `review-broken`.
   - **F3.1 for real.** Create the worker tree in a folder named `os.fsdecode(b"work\xffer")`, run `git init`, write a plan, and put a passing result in the coordinator's tree. Expect `("pass", 0)`. Skip only if the file system refuses that name (`OSError` on `mkdir`).
   - **Parser errors.** Add `"x: !!bool maybe\n"` and `"x: !!timestamp soon\n"` to the texts of `test_unreadable_result`; both expect `review-unreadable`.
   - **NUL character in the arguments.** In `--plan` expect `plan-unreadable` (pass a fixed 64-character hash, because the `check` helper reads the plan). In `--review` expect `review-unreadable`.

6. Before review, run `grep -n "try:\|except" src/superclaude/cli/coordinator.py`. It must show exactly one `try:` and one `except Exception:`.

7. Run `uv run pytest tests/cli/test_coordinator_plan_check.py tests/cli/test_cli_registration.py tests/skills/test_release_testing_coverage.py -q` and save the output to `./artifacts/t2-test.log`. Then run ruff check and ruff format on the changed Python files, both `--help` commands of T2.AC1, and the `git status` command of T2.AC5.
