1e69c83c1abd4532f86b71e466d8468cd3c93353
**Earlier blocking findings**

F1.1 resolved
F1.2 resolved
F1.3 resolved

- **F1.1 (plural cause headings):** the word list now accepts plurals (`repro_first/symptom.py:7`), and "### 4. Root causes" is tested (`tests/test_repro_first.py:134`).
- **F1.2 ("#L12" links):** these are now refused (`repro_first/symptom.py:12`, test at `tests/test_repro_first.py:148`).
- **F1.3 ("PRs 12", "PR-12", "pull/12"):** all three are now removed (`repro_first/symptom.py:11`, test at `tests/test_repro_first.py:155`).

**Acceptance criteria**

- **T1.AC1 met.** `repro_first/check.py:24-37` names a missing file or field. `check.py:56-69` returns the three lists and swaps a refused bug for one of the same kind. It works with the unchanged prepare step (`proof.py:49-57`). Tests are at `tests/test_repro_first.py:67-99`.
- **T1.AC2 met.** `repro_first/check.py:49-50`, `:64` and `:68` write `refused.json`, including just before the "no reserve bug left" error. Tests are at `tests/test_repro_first.py:79` and `:162-166`.
- **T1.AC3 unmet (F2.1, F2.2).** `repro_first/symptom.py:9-11`. The empty-body, function-name and line-number refusals work, and `screen` returns the reason (`check.py:44-46`).
- **T1.AC4 met.** `repro_first/session.py:22-34`, tested at `tests/test_repro_first.py:122-131`.

The saved test run shows 26 passed (`artifacts/t1-test-2.md:8`), which matches the number of test cases in the file.

**Findings**

F2.1 ac=T1.AC3 at=.dev/eval-workspaces/exp-proof-checks/repro_first/symptom.py:9 anchor="Text under a \"Fix approach\" or a cause heading and pull request numbers are removed" chk=y,n,n,n family=answer-heading-cut fix=turn `\r\n` into `\n` in the body before searching (or allow `\r` before the line end), and add one test with Windows line endings covers="Text under a \"Fix approach\" or a cause heading ... removed": A bold heading such as `**Root cause**` or `**Fix approach**` is not cut when the body has Windows line endings (`\r\n`), which GitHub issues edited in the browser commonly have. The pattern allows only spaces and tabs before the end of the line, so the `\r` stops the match and the answer text reaches the session. `#` headings are not affected. All the tests use plain `\n`, so they pass anyway.

F2.2 ac=T1.AC3 at=.dev/eval-workspaces/exp-proof-checks/repro_first/symptom.py:11 anchor="Text under a \"Fix approach\" or a cause heading and pull request numbers are removed" chk=y,n,n,n family=pr-number-cut fix=let the pattern also take following numbers joined by a comma, "and" or a hyphen after "PRs" or "pull requests", and add one test covers="pull request numbers are removed": In "PRs 12 and 13" or "pull requests 12, 13", only the first number is removed and "13" stays in the text. The practical harm is small, because the session folder has no history or remote to look the number up in.

F2.3 ac=T1.AC3 at=.dev/eval-workspaces/exp-proof-checks/repro_first/symptom.py:9 anchor=none chk=n,n,n,n family=answer-heading-cut fix=decide whether a bold "cause" or "fix" label followed by text on the same line should also cut: `**Root cause:** the sum subtracts` is kept, so the cause reaches the session. The task says "heading" and an inline label is arguably not one, so this does not block.

Paths above are under `/home/coder/workspaces/worktrees/IronClaude/issue-1672/.dev/eval-workspaces/exp-proof-checks/`, except `artifacts/`, which is under `/home/coder/workspaces/worktrees/IronClaude/issue-1672/.dev/tasks/to-do/TASK-WF-reproRunner-20261228-163211/`.

Not checked: I had no shell, so I did not run the tests or the patterns (F2.1 and F2.2 come from reading the patterns), and I could not confirm that no protected file was edited or that the tests were written first.
