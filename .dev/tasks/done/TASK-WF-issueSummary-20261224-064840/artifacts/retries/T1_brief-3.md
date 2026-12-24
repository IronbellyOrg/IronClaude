pick: advice-3-a.md; runner-up: advice-3-b.md; reason: tie, -a
## Task 1: Read rename lines from the expected-differences file
Acceptance criteria:
T1.AC1: A rename line with and without a tab reason is read, and the helper returns its two ids.
T1.AC2: A plain node id whose parameter holds ` -> ` and a plain whole-file entry are not treated as renames.
T1.AC3: A file with two rename lines that share an old id, or share a new id, raises `InputError` (the command exits 2).
T1.AC4: The existing test of `load_expected` passes unchanged, and `_cmd_check` (line 1214) needs no change.
T1.AC5: Start state: none, reads no runtime id at start: scripts/ci_selection.py:1151
Steps:
1. Start from the restored files. In `/home/coder/workspaces/worktrees/IronClaude/issue-1691/scripts/ci_selection.py`, directly above `load_expected`, add:
   ```python
   _NODE_ID = r"[^\s\[\]]+\.py::[^\s\[\]]+(?:\[.*\])?"
   RENAME_LINE = re.compile(rf"({_NODE_ID}) -> ({_NODE_ID})")


   def _rename(entry: str) -> tuple[str, str] | None:
       """The (old id, new id) of an ``old-id -> new-id`` entry, or None for any other entry.

       Both sides must be full node ids. Brackets inside a parameter are not counted, because a parameter can hold
       a lone one. An entry whose parameter holds ``] -> path.py::name[`` has the same text as a rename line: it is
       read as one, split at the last place that fits."""
       match = RENAME_LINE.fullmatch(entry)
       return (match[1], match[2]) if match else None
   ```
2. In `load_expected`, add the reuse check and docstring from `T1/attempt-2.diff:31-34` and `T1/attempt-2.diff:42-48` unchanged. Keep the whole entry text as the key.
3. In `/home/coder/workspaces/worktrees/IronClaude/issue-1691/tests/ci_support/test_selection_check.py`, beside `test_the_expected_file_is_read_with_a_tab_before_the_reason`, add the load test from `T1/attempt-2.diff:60-81`. It covers a rename line with and without a reason, `[a -> b]` parameters on both sides, the two plain ids and the whole-file entry.
4. Add a parametrized helper test that expects `_rename(f"{old} -> {new}") == (old, new)` for these parameters on both sides:
   - `['a[b'-False]` (lone `[`)
   - `[a]b]` (lone `]`)
   - `[[a] -> b]` (nested, with an arrow)
5. In the same test group, assert the ambiguous case: `_rename("a.py::t[x] -> b.py::u[y]") == ("a.py::t[x]", "b.py::u[y]")`. Add a one-line comment that a plain id with this text cannot be told apart.
6. Add the reuse test from `T1/attempt-2.diff:84-104`. Extend its parameters so that both the shared-old and shared-new cases also run with ids such as `test_a1[a[b]`. Keep both assertions: `InputError`, and exit code 2 from the command.
7. Run `uv run pytest tests/ci_support/test_selection_check.py` and `uv run ruff check scripts/ci_selection.py tests/ci_support/test_selection_check.py`. Check that the diff touches neither `_cmd_check` nor the existing `load_expected` test.
differs-by: a closing bracket is forbidden in the path and name parts of an id, and brackets inside a parameter are never counted (attempt 1 allowed `]` in names, attempt 2 allowed it and counted brackets).
