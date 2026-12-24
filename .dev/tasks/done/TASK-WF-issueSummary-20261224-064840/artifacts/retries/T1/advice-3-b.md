model: gpt-6.1-sol family: gpt rung: T1 launch: opus family-fallback: no verified GPT spawn path on this install
outcome: ready

**One kind of text is ambiguous, and no rule on the text alone can settle it.** `a.py::t[x] -> b.py::u[y]` is a rename line. It is also a legal single id whose parameter is `x] -> b.py::u[y`. This happens only when a parameter contains `] -> <path>.py::<name>[`.
- **Treatment:** read it as a rename. The task brief defines a rename as an entry with a full node id on both sides, and AC1 needs this reading. AC2 then holds for every id that can't also be read as two full ids. Review 2 marked AC2 met with this same limit written in the docstring (review-2.md:4, attempt-2.diff:16-17).
- **More than one possible split:** use the first one.
- **Bracket counts:** they can't settle it either, because lone brackets are legal. `test_z[[a] -> b.py::c[d]]` is therefore also read as a rename, although attempt 2 kept it plain.
- **In practice:** a search of `/home/coder/workspaces/worktrees/IronClaude/issue-1691/tests` for `] -> <path>.py::` found only attempt 2's own test example, and that one isn't ambiguous under the new rule.

| AC | why earlier attempts missed it (path:line) | change |
|---|---|---|
| T1.AC1 | Attempt 2 requires equal counts of `[` and `]` on each side (`/home/coder/workspaces/worktrees/IronClaude/issue-1691/.dev/tasks/to-do/TASK-WF-issueSummary-20261224-064840/artifacts/retries/T1/attempt-2.diff:21`). Real ids break that: the value `a[b` (`/home/coder/workspaces/worktrees/IronClaude/issue-1691/tests/release_prep/test_parity.py:61`) goes into an id at line 91 of that file. The helper then returns None (`/home/coder/workspaces/worktrees/IronClaude/issue-1691/.dev/tasks/to-do/TASK-WF-issueSummary-20261224-064840/artifacts/retries/T1/review-2.md:8`). The 83 passing tests had no such case (`/home/coder/workspaces/worktrees/IronClaude/issue-1691/.dev/tasks/to-do/TASK-WF-issueSummary-20261224-064840/artifacts/retries/T1/extras-2.log:4`). | Count no brackets. Match the whole entry with one pattern that allows any text inside a parameter. Test the helper with and without a tab reason, and with a lone `[` and a lone `]`. |
| T1.AC2 | Attempt 1 read `test_z[[a] -> b.py::c]` as a rename (`/home/coder/workspaces/worktrees/IronClaude/issue-1691/.dev/tasks/to-do/TASK-WF-issueSummary-20261224-064840/artifacts/retries/T1/review-1.md:7`). The cause is that the name part bans `[` but not `]`, so `c]` passes as a test name. Attempt 2 kept that pattern (`/home/coder/workspaces/worktrees/IronClaude/issue-1691/.dev/tasks/to-do/TASK-WF-issueSummary-20261224-064840/artifacts/retries/T1/attempt-2.diff:9`) and hid the fault with the count. | Ban both `[` and `]` in the path and name parts. `b.py::c]` is then not an id, so the entry stays plain. `test_z[a -> b.py::c]` stays plain because its left side has an unclosed parameter. A whole-file entry has no `::`, so it stays plain. |
| T1.AC3 | The duplicate check only sees lines the helper recognises (`/home/coder/workspaces/worktrees/IronClaude/issue-1691/.dev/tasks/to-do/TASK-WF-issueSummary-20261224-064840/artifacts/retries/T1/attempt-2.diff:42`). Two lone-bracket rename lines that share an id therefore raised nothing (`/home/coder/workspaces/worktrees/IronClaude/issue-1691/.dev/tasks/to-do/TASK-WF-issueSummary-20261224-064840/artifacts/retries/T1/review-2.md:8`). | Write the same check on old ids and new ids, fed by the corrected helper. Add lone-bracket cases for a shared old id and a shared new id, and assert exit code 2. |
| T1.AC4 | Not missed: marked met (`/home/coder/workspaces/worktrees/IronClaude/issue-1691/.dev/tasks/to-do/TASK-WF-issueSummary-20261224-064840/artifacts/retries/T1/review-2.md:6`). | Keep the signature and the entry-to-reason result. Leave `_cmd_check` and the existing test alone. |
| T1.AC5 | Not missed: marked met (`/home/coder/workspaces/worktrees/IronClaude/issue-1691/.dev/tasks/to-do/TASK-WF-issueSummary-20261224-064840/artifacts/retries/T1/review-2.md:7`). | Use only the entry text. Read no runtime id, record or environment value. |

differs-by: a closing bracket is banned in the path and name parts, so the shape of the id alone decides and brackets are never counted; attempt 1 banned only `[`, and attempt 2 kept that pattern and added a count.

steps:
1. In `/home/coder/workspaces/worktrees/IronClaude/issue-1691/scripts/ci_selection.py`, directly above `load_expected`, add the pattern and helper below. The lazy `.*?` is what picks the first possible split.
   ```python
   _NODE_ID = r"[^\s\[\]]+\.py::[^\s\[\]]+(?:\[.*?\])?"
   RENAME_LINE = re.compile(rf"({_NODE_ID}) -> ({_NODE_ID})")


   def _rename(entry: str) -> tuple[str, str] | None:
       match = RENAME_LINE.fullmatch(entry)
       return (match[1], match[2]) if match else None
   ```
2. Give `_rename` a docstring with three facts: both sides must be full node ids, and brackets inside a parameter need not match. A parameter that contains `] -> path.py::name[` can't be told from a rename line and is read as one. If several splits fit, the first is used. Don't claim that a plain id always stays plain.
3. In `load_expected`, keep the reading loop as it is, with the whole text as the key. After the loop, collect the pairs from `_rename`. Raise `InputError`, naming the file and the repeated id, if any old id or any new id appears in more than one pair. Update the docstring with the rename form and this error.
4. In `/home/coder/workspaces/worktrees/IronClaude/issue-1691/tests/ci_support/test_selection_check.py`, after `test_the_expected_file_is_read_with_a_tab_before_the_reason`, add a test that loads one file and checks both the returned dictionary and `_rename` for each entry:
   - **Renames:** no parameters and no reason; `[a -> b]` on both sides with a tab reason; `test_x['a[b'] -> test_y['a[b']`; and the same with a lone `]`. Write full `.py::` ids on both sides.
   - **Plain (None):** `test_z[a -> b.py::c]`, `test_z[[a] -> b.py::c]` and `tests/b/test_b.py`.
   - **Ambiguous:** `a.py::t[x] -> b.py::u[y]` returns two ids, with a one-line comment saying this is deliberate.
5. Add a parametrized test for two rename lines that share an old id or a new id, each with plain names and with a lone `[` in the shared id. Assert `InputError` from `load_expected`, and exit code 2 from `cli.main` with `check --phase compare --expected`.
6. Run `uv run pytest tests/ci_support/test_selection_check.py`, then `uv run ruff check` on the two changed files. Confirm the diff doesn't touch `_cmd_check`, `check_compare` or the existing `load_expected` test.

Not checked: I had no way to run code, so I only traced the pattern by hand against the examples above.

Remaining risk: two plain ids that both contain the ambiguous text and share a first or second half would stop the command with exit code 2. That is a visible error, not a wrongly accepted test.
