model: claude-opus-5-5 family: claude rung: top launch: opus
outcome: ready

| AC | why the earlier attempt missed it, or met it (path:line) | change |
|---|---|---|
| T6.AC1 | Met (review-2.md:4; tests at attempt-2.diff:873-936, 970-974 and 1008-1021). F2.1 still breaks real panel runs: the last panel folder is counted with `parents[3]` (attempt-2.diff:612), which is the `cli` folder. `src/superclaude/cli/review/decide/eval/freeze.py:60` sits at the same depth and correctly uses `parents[4]`. The tests passed (extras-2.log:2) only because of the git-ignored `.claude/skills` copy (review-2.md:8). | Keep the asserts and their tests. Use `parents[4]`, and run the real-panel tests with no installed copy in reach. |
| T6.AC2 | Missed (review-2.md:5, review-2.md:10). The check keeps the last row for a model id (attempt-2.diff:272), but the record copies the first (attempt-2.diff:462-466). An `unknown` row followed by a good row therefore exits 0. Refusal of a mismatched earlier record already works. | Replace both lookups with one function that requires exactly one row per model id and returns the rows the record stores. Leave `ref_is_valid` alone. |
| T6.AC3 | Met (review-2.md:6). Resolving happens only inside the panel branch (attempt-2.diff:378-392), and a test proves it (attempt-2.diff:1131-1142). F2.2 also affects direct runs, because their record is written with a link-following write (attempt-2.diff:475). | Keep the branch. The record write changes as in step 3. |
| T6.AC4 | Met (review-2.md:7). The help text lives in `preflight.py` (attempt-2.diff:49-55) and is attached in `decide_cmd.py` (attempt-2.diff:704-709). This also keeps F1.1 resolved (review-2.md:3). | Restore unchanged. Do not touch `commands.py` or `contract.py`. |

differs-by: every fact and every write has one strict source (one graded smoke row feeds both verdict and record, one existing safe writer writes both files, and only into the request's own folder), where the earlier attempt used separate lookups, direct writes and a second output path.

steps:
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

Left out: F2.4 (a seat file with no model line) and F2.5 (limits of the hook scan) stay logged as non-blocking notes.
Not checked: I ran no tests. One remaining limit is that agents set to `haiku` or `claude-gw-tier1b` with no named model are checked only for being served, not for which model answered (attempt-2.diff:251-256). Neither review objected to that.
