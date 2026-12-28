1e69c83c1abd4532f86b71e466d8468cd3c93353
No earlier blocking findings (this is the first review).

**Acceptance criteria** (paths are under `/home/coder/workspaces/worktrees/IronClaude/issue-1672/.dev/eval-workspaces/exp-proof-checks/`):

- **T1.AC1: met.**
  - `repro_first/check.py:21-37` names a missing file, list or field.
  - `repro_first/check.py:53-64` returns the three lists and swaps a refused bug for one of the same kind, so the mix is kept.
  - The test at `tests/test_repro_first.py:73-79` covers a swap among the scored bugs, not a swap of the pilot bug.
- **T1.AC2: met.** `repro_first/check.py:63` writes the refused bug ids and reasons.
- **T1.AC3: unmet** (F1.1, F1.2, F1.3).
  - `repro_first/symptom.py:7-10`.
  - The empty-body case with a title is tested at `tests/test_repro_first.py:102-111`, and `screen` returns the reason at `repro_first/check.py:44-46`.
- **T1.AC4: met.** `repro_first/session.py:22-34`, tested at `tests/test_repro_first.py:122-131`.

**Findings**

F1.1 ac=T1.AC3 at=/home/coder/workspaces/worktrees/IronClaude/issue-1672/.dev/eval-workspaces/exp-proof-checks/repro_first/symptom.py:7 anchor="Text under a \"Fix approach\" or a cause heading and pull request numbers are removed" chk=y,n,n,n family=heading-plural fix=accept plurals in the heading words (causes?, solutions?, proposals?, approaches, analyses) and add a test with "### 4. Root causes" covers="a cause heading": The heading pattern ends each word at a word boundary, so "## Root causes" or "## Possible causes" does not match, and the cause text stays in the bug report both test sessions get. This project's own full issue template uses "### 4. Root causes" (`/home/coder/workspaces/worktrees/IronClaude/issue-1672/src/superclaude/core/ISSUE-FULL.md:144`).

F1.2 ac=T1.AC3 at=/home/coder/workspaces/worktrees/IronClaude/issue-1672/.dev/eval-workspaces/exp-proof-checks/repro_first/symptom.py:10 anchor="a text that names a changed function or gives a line number, is refused" chk=y,n,n,n family=line-number-forms fix=also match "#L12" (and "line: 12") and add a test with a GitHub file link covers="gives a line number, is refused": A GitHub file link such as `blob/abc/src/x.py#L12` gives a line number but is accepted. The pattern only knows `.py:12` and `line 12`.

F1.3 ac=T1.AC3 at=/home/coder/workspaces/worktrees/IronClaude/issue-1672/.dev/eval-workspaces/exp-proof-checks/repro_first/symptom.py:9 anchor="pull request numbers are removed" chk=y,n,n,n family=pr-number-forms fix=accept "PRs 12", "pull requests 12", "PR-12" and a bare "pull/12", with a test covers="pull request numbers are removed": These four forms survive the cut. A surviving "pull/12" matters most: Task 3 marks a session broken when its record contains `pull/<pr>`, so the prompt itself could trigger that.

F1.4 ac=T1.AC3 at=/home/coder/workspaces/worktrees/IronClaude/issue-1672/.dev/eval-workspaces/exp-proof-checks/repro_first/symptom.py:7 anchor=none chk=n,n,n,n family=heading-overcut fix=treat a bold line as a heading only when the bold text itself holds the word and stands as a label: Medium. Any line that starts with bold text and has "fix" or "cause" anywhere later on it, such as "**Note** this can cause data loss", is treated as a heading. Everything from there on is dropped, which can remove real symptom text.

F1.5 ac=T1.AC2 at=/home/coder/workspaces/worktrees/IronClaude/issue-1672/.dev/eval-workspaces/exp-proof-checks/repro_first/check.py:60 anchor=none chk=n,n,n,n family=refused-lost-on-error fix=write refused.json before raising, or put the reasons in the error: Medium. When no reserve bug of the needed kind is left, the error is raised before `refused.json` is written, so the refusal reasons are lost.

I did not run anything, so the "14 passed" result comes from `/home/coder/workspaces/worktrees/IronClaude/issue-1672/.dev/tasks/to-do/TASK-WF-reproRunner-20261228-163211/artifacts/t1-test.md`, and the regex gaps come from reading the patterns. Without git I also could not check that no protected file was changed.
