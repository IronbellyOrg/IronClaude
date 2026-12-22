pick: advice-3-a.md; runner-up: advice-3-b.md; reason: tie, -a
## Task 4: Add the test helpers and the optional `cwd` and `check` arguments

Acceptance criteria:
- With the defaults unchanged, the 18 callers of `_orca_no_tty` and 38 callers of `_orca_tty` (listed in `./artifacts/codegraph-grounding.md`) still pass: `uv run pytest tests/unit/test_ccsession_tag.py -k orca -q` reports no failure that was not failing before the change.
- `_coord_repo`, `_seed_repo_label`, `_holder` and `_fake_ps` each have a one-line docstring and are used by at least one test of Task 5, 6 or 7.
- The fake `ps` is written only inside `tmp_path/tools`, so no test changes the real `ps` or the real `PATH` of the test runner.
- A refused launch run through `_orca_no_tty(..., check=False)` gives exit status 75 and no `record.json` without raising `FileNotFoundError`, and the existing callers keep their return values (MF3).

Steps:
1. Start from attempt 2's diff (/home/coder/workspaces/worktrees/IronClaude/issue-925/.dev/tasks/to-do/TASK-WF-designSpec-20261222-030233/artifacts/retries/T4/attempt-2.diff) applied to /home/coder/workspaces/worktrees/IronClaude/issue-925/tests/unit/test_ccsession_tag.py. Read the file fresh before editing.
2. Replace the five-line `_seed_repo_label` docstring (attempt-2.diff:92-96) with one physical line that names the `session` default of SESSION_ID. Leave the signature, the `session = session or SESSION_ID` line and the return value unchanged.
3. In `_fake_ps`, change the key `"no-own-pid"` to `"prints-rows-without-own-pid"` (attempt-2.diff:127) and change the same word in its docstring (attempt-2.diff:123). The docstring stays one line.
4. Check mechanically. First, `grep -n -F -e 'no-own-pid' tests/unit/test_ccsession_tag.py` should match only the new `prints-rows-without-own-pid` lines. Second, for each of `_coord_repo`, `_seed_repo_label`, `_holder` and `_fake_ps`, the line after the `def ...:` line (or after the closing `) -> ...:` line) must open and close `"""` on that same line.
5. Run `uv run ruff check tests/unit/test_ccsession_tag.py`, `uv run ruff format --check tests/unit/test_ccsession_tag.py` and `uv run pytest tests/unit/test_ccsession_tag.py -k orca -q`. Expect the same 118 passes as extras-2.log:23. Then run `make sync-dev`. Never stage a `.claude/` path.

differs-by: check every literal token from the task text (the three mode names, and "one-line" meaning one physical line inside the triple quotes) against the edited file with a mechanical search before handing off. The explanation of the extra `session` argument goes into that one line, not into more docstring lines. Neither earlier attempt did this check, so both findings survived from attempt 1.
