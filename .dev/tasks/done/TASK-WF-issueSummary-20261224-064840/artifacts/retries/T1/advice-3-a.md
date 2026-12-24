model: claude-opus-5-6 family: claude rung: top launch: opus
outcome: ready

**Is any input textually ambiguous?** Yes, one kind: an id whose parameter itself holds `] -> <path>.py::<name>[`. For example, `a.py::t[x] -> b.py::u[y]` is the rename of `a.py::t[x]` to `b.py::u[y]`. It is also, character for character, the plain id of test `t` with the parameter `x] -> b.py::u[y`. No rule that sees only the text can separate the two.

**How the rule should treat it:** read it as a rename line. The brief defines a rename line by its form, with a full node id on both sides (plan file, line 30). So AC1 holds for every rename line, and AC2 holds for every plain id whose text is not also a complete rename line. This is not a dispute, because the brief's form rule settles the overlap.

- **The plain reading is not lost.** `load_expected` still keys the entry by its whole text, and `check_compare` looks each id up by that whole text, so a real test with that exact id is still found.
- **A rename line with that text in a parameter can have two valid splits.** The regex takes the last one.
- **Every other lone or nested bracket is unambiguous** under the rule below, for paths without spaces or brackets. I found no Python file path under `tests/` that has either.

In the table, `T1/` stands for `/home/coder/workspaces/worktrees/IronClaude/issue-1691/.dev/tasks/to-do/TASK-WF-issueSummary-20261224-064840/artifacts/retries/T1/`.

| AC | why earlier attempts missed it (path:line) | change |
|---|---|---|
| T1.AC1 | Attempt 2 required as many `[` as `]` on each side (`T1/attempt-2.diff:21`). A real id can hold a lone `[`: the value `a[b` at `/home/coder/workspaces/worktrees/IronClaude/issue-1691/tests/release_prep/test_parity.py:61` becomes an id at line 91 of that file. The helper then returns None for a valid rename line (`T1/review-2.md:8`). | Drop the bracket counts. Match the whole entry against one regex, `(id) -> (id)`, where anything may stand between the first `[` and the final `]` of an id. |
| T1.AC2 | Attempt 1 read `test_z[[a] -> b.py::c]` as a rename (`T1/review-1.md:7`). The cause is that the name part excluded `[` but not `]`, so `c]` passed as a name. Attempt 2 kept that same pattern (`T1/attempt-2.diff:9`) and covered the hole with the counts. | Exclude `]` as well as `[` from the path and name parts. `b.py::c]` is then not a node id, so the entry stays plain without any counting. A whole-file entry has no `::` and stays plain. |
| T1.AC3 | The reuse check only sees lines the helper recognises (`T1/attempt-2.diff:42`). Two lines with lone-bracket ids that share an id were therefore skipped and raised nothing (`T1/review-2.md:8`). The tests used only ids without parameters (`T1/attempt-2.diff:84-92`). | Keep the reuse check as it was. It becomes complete once the helper reads those lines. Add test cases whose shared old id, and shared new id, hold a lone `[`. |
| T1.AC4 | Not missed: marked met at `T1/review-2.md:6`. | Leave the existing test and `_cmd_check` untouched. |
| T1.AC5 | Not missed: marked met at `T1/review-2.md:7`. | None. The helper and `load_expected` read only the expected file, no runtime id. |

differs-by: a closing bracket is forbidden in the path and name parts of an id, and brackets inside a parameter are never counted (attempt 1 allowed `]` in names, attempt 2 allowed it and counted brackets).

steps:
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

Not checked: I traced the regex by hand against these examples and did not run it, because I have only read tools.
Risk: for the ambiguous text, two plain entries that happen to share a side would raise `InputError`. The command then stops with exit 2 and accepts nothing.
