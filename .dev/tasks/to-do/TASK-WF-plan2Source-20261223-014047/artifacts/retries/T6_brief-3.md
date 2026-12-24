pick: advice-3-a.md; runner-up: advice-3-b.md; reason: tie, -a
## Task 6: Build resolve, preflight and the smoke-call record
Acceptance criteria:
- T6.AC1: Each assert has a test that makes it fail with the named exit code: `anthropic-only` environment, a skipped slot, a model with no class, a missing seat file, `CLAUDE_CODE_SUBAGENT_MODEL` set; and a test that a zero-decision request exits 21 before any resolve or smoke call; one test per mismatch (template hash, tier-file hash, flag, resolved model) shows exit 22 against the arm's frozen values (M05).
- T6.AC2: A smoke result with served model `unknown` or different from the requested one fails the record with exit 1; a `preflight_ref` with different panel hashes, or a direct-run record used for the other direct configuration, is refused and the run smoke-calls itself.
- T6.AC3: For `direct-t3` the command writes no `panel-resolution.json` and fails only the seat-file and environment asserts (M01).
- T6.AC4: The `preflight` stub of Task 2 is gone and `uv run superclaude review decide preflight --help` documents both modes.
Steps:
1. Restore these four files from the checkpoint. Restore `decide_cmd.py` as it is; the later steps change the other three.
   - `/home/coder/workspaces/worktrees/IronClaude/issue-917/src/superclaude/cli/review/decide/pipeline/preflight.py`
   - `/home/coder/workspaces/worktrees/IronClaude/issue-917/src/superclaude/cli/review/decide/pipeline/resolve.py`
   - `/home/coder/workspaces/worktrees/IronClaude/issue-917/src/superclaude/cli/review/decide_cmd.py`
   - `/home/coder/workspaces/worktrees/IronClaude/issue-917/tests/review/decide/test_preflight.py`
2. In `resolve.py`, `panel_dirs`: change `parents[3]` to `parents[4]`. Keep the search order (given folder, project, home, package). Do not switch to package-only lookup, because Task 9 puts frozen panel copies in a private home folder (plan file line 158).
3. Make both writes safe.
   - In `resolve.py`, import `contract` and have `write_resolution` call `contract._write_atomic(path, text)`. That helper writes a temporary file and renames it, so a planted link is replaced, not followed (`src/superclaude/cli/review/decide/contract.py:538-550`).
   - In `preflight.py`, write `preflight-record.json` with the same call.
   - Remove the now redundant `mkdir` lines, since the helper creates the folder.
4. In `preflight.py`, remove the `--output-dir` option, the `output_dir` parameter of `run_preflight` and the argument passed in `preflight_main`. Use `Path(request["output_dir"])` only. The existing guard already checks that folder and its parents for links before this command runs (`src/superclaude/cli/review/decide/commands.py:89-94` and `207-213`).
5. In `preflight.py`, replace `check_smoke` with `grade_smoke(plan, results) -> (calls, problems)`.
   - If `results` is not an object with a `calls` list of objects, return one problem.
   - For each planned call, collect every row with its `picker_id`. No row is a problem. More than one row is a problem, even if the rows agree, and the message says to keep one row per model id.
   - For the single row, keep the current served-model and status tests, and also treat a `served_model` that is not a string as a problem.
   - Append the finished record entry (`agent`, `picker_id`, `requested_model`, `served_model`, `effort`) to `calls` from that same row.
   - In `run_preflight`, exit 1 with no record when there are problems. Otherwise set the record's `calls` to the returned list and delete the `next(...)` lookup.
6. In `preflight_main`, read the request, frozen and smoke files with `contract._load` instead of `json.loads`. It refuses a repeated key inside one object (`src/superclaude/cli/review/decide/contract.py:628-638`), which could hide an `unknown` in the same way. The existing `ValueError` handler already turns that into exit 2.
7. In `test_preflight.py`, add a fixture that changes to an empty working folder and sets `HOME` to another empty folder. Use it for:
   - a new test that every name in `CONFIG_PANEL` is found inside the imported `superclaude` package's `skills/sc-decide-protocol/panels` folder;
   - the existing real-resolver test and the existing command test that prints the smoke calls.
8. Add these tests to the same file:
   - Duplicate rows, parametrized as unknown then good, good then unknown, and two good rows: each gives exit 1 and no record file.
   - A smoke file with a malformed shape gives exit 1 and no traceback.
   - A link planted at `panel-resolution.json`, and one at `preflight-record.json`, each pointing to an outside file: the outside file is unchanged and the run-folder path is now a regular file. Follow the pattern at `tests/review/decide/eval/test_report.py:174-183`.
   - The command with `--output-dir` exits 2 and writes nothing there.
   - The command with a linked request output folder exits 2.
9. Run `uv run ruff check src/superclaude/cli/review tests/review/decide`, `uv run pytest tests/review -v` and `uv run superclaude review decide preflight --help`. Confirm that `git diff` shows no change from this task in `commands.py` or `contract.py`.
differs-by: every fact and every write has one strict source (one graded smoke row feeds both verdict and record, one existing safe writer writes both files, and only into the request's own folder), where the earlier attempt used separate lookups, direct writes and a second output path.
