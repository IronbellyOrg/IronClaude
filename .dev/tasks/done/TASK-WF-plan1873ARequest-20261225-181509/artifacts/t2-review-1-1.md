No earlier blocking findings exist (first review), so there are no status lines.

**Acceptance criteria**

- **T2.AC1 (the listed refusal and round-trip tests): met.** `/home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/eval-workspaces/exp-find-then-disprove/tests/test_formats_case_list.py:70-118`. Every listed case is there, and the hand-written refusals check the line number (lines 62-67).
- **T2.AC2 (unknown fields and exact line text): met.** `/home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/eval-workspaces/exp-find-then-disprove/tests/test_formats_case_list.py:121-139`
- **T2.AC3 (the raw line-separator character U+2028 stays in one record): met.** `/home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/eval-workspaces/exp-find-then-disprove/tests/test_formats_case_list.py:142-149`
- **T2.AC4 (failing and passing runs saved): met.** `/home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/tasks/to-do/TASK-WF-plan1873ARequest-20261225-181509/artifacts/t2-red.txt:1-18` and `/home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/tasks/to-do/TASK-WF-plan1873ARequest-20261225-181509/artifacts/t2-green.txt:1-5`. I reran the folder's tests with caches off and got the same 23 passed.
- **T2.AC5 (files opened only in the raw reader and the writer): met.** `/home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/eval-workspaces/exp-find-then-disprove/ftd/formats.py:164` and `:192` are the only two places a file is opened. The checks take and return plain data (`formats.py:22-158`).

**Findings** (all four questions are "no" for each)

F1.1 ac=scope at=/home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/eval-workspaces/exp-find-then-disprove/ftd/formats.py:192 anchor="with open(path, \"w\", encoding=\"utf-8\", newline=\"\") as handle:" chk=n,n,n,n family=failed-write-empties-file fix=build the whole text and encode it to bytes before opening the file, then write the bytes: A text value holding half of a two-part character (such as "\ud800") passes the checks, then fails while being written, after the file has already been emptied. In a temporary folder, a 56-byte file was left at 0 bytes.

F1.2 ac=scope at=/home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/eval-workspaces/exp-find-then-disprove/ftd/formats.py:191 anchor="json.dumps(r, ensure_ascii=False, separators=(\",\", \":\"))" chk=n,n,n,n family=not-a-number-written fix=pass allow_nan=False: A "not a number" value in a field with no fixed type, such as `id`, is accepted, and the writer would store it as `NaN`, which is not valid JSON.

F1.3 ac=scope at=/home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/eval-workspaces/exp-find-then-disprove/ftd/formats.py:43 anchor="if type(value) is bool or value not in allowed:" chk=n,n,n,n family=decimal-accepted-as-integer fix=also require the value's type to match the type of a listed value: The shared listed-value check accepts 1.0 where 1 is listed. No case-list field uses a list of numbers, but the repeat number and ask number in Task 3 (the next formats) would let a decimal through if they use this check alone.

F1.4 ac=scope at=/home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/eval-workspaces/exp-find-then-disprove/ftd/formats.py:37 anchor="`wrong_result` (a non-empty sentence)" chk=n,n,n,n family=blank-text-accepted fix=refuse text that is empty after stripping spaces: A wrong-result sentence made only of spaces is accepted. The test criterion names only the empty string, which is refused.

F1.5 ac=scope at=/home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/eval-workspaces/exp-find-then-disprove/ftd/formats.py:142 anchor="The one table of known format strings, each with the fields of its records." chk=n,n,n,n family=header-outside-table fix=say in the comment that the case-list header's fields are held separately: The table holds only the case fields. The header's fields are a separate definition picked at line 154.

F1.6 ac=scope at=/home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/eval-workspaces/exp-find-then-disprove/tests/test_formats_case_list.py:152 anchor="assert source.count(\"open(\") == 2" chk=n,n,n,n family=test-weaker-than-its-name fix=add a second unknown key at one level, and either check which functions hold the two opens or rename the test: This test only counts two occurrences of `open(`, not which functions they are in. Separately, the "unknown keys follow, sorted" check (line 137) has one unknown key per level, so sorting is never tested. An in-memory run showed the sorting does work, including inside `ruling` and `places`.

Not checked: the total line count (Task 5 measures it) and the four formats that Tasks 3 and 4 add. I changed no repository file; my one temporary folder under `/tmp` was removed.
