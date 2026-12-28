1e69c83c1abd4532f86b71e466d8468cd3c93353
**Earlier blocking findings**

- F2.1 resolved. Windows line endings are converted before the cut (`/home/coder/workspaces/worktrees/IronClaude/issue-1672/.dev/eval-workspaces/exp-proof-checks/repro_first/symptom.py:16`). A test covers it (`/home/coder/workspaces/worktrees/IronClaude/issue-1672/.dev/eval-workspaces/exp-proof-checks/tests/test_repro_first.py:169`).
- F2.2 resolved. Lists joined by "and", a comma or a hyphen are now removed whole (`/home/coder/workspaces/worktrees/IronClaude/issue-1672/.dev/eval-workspaces/exp-proof-checks/repro_first/symptom.py:11`). A test covers it (`/home/coder/workspaces/worktrees/IronClaude/issue-1672/.dev/eval-workspaces/exp-proof-checks/tests/test_repro_first.py:177`).

**Acceptance criteria**

Paths below are under `/home/coder/workspaces/worktrees/IronClaude/issue-1672/.dev/eval-workspaces/exp-proof-checks/`.

- **T1.AC1 met** (returns the three lists, names a missing file or field, keeps the bug mix after a refusal): `/home/coder/workspaces/worktrees/IronClaude/issue-1672/.dev/eval-workspaces/exp-proof-checks/repro_first/check.py:21-37` and `:53-69`.
- **T1.AC2 met** (writes refused bug ids and reasons to `refused.json`): `/home/coder/workspaces/worktrees/IronClaude/issue-1672/.dev/eval-workspaces/exp-proof-checks/repro_first/check.py:49-50`, `:64` and `:68`.
- **T1.AC3 met** (cuts the answer out of the bug text and refuses unusable text with a reason): `/home/coder/workspaces/worktrees/IronClaude/issue-1672/.dev/eval-workspaces/exp-proof-checks/repro_first/symptom.py:14-24` and `repro_first/check.py:44-46`. The case of a title with an emptied body is tested at `tests/test_repro_first.py:102-111`.
- **T1.AC4 met** (session folder has one commit with every file, no remote, no `.dev/`, and the right code version): `/home/coder/workspaces/worktrees/IronClaude/issue-1672/.dev/eval-workspaces/exp-proof-checks/repro_first/session.py:22-34`, tested at `tests/test_repro_first.py:122-131`.

The saved test run reports 32 passed with exit code 0 (`/home/coder/workspaces/worktrees/IronClaude/issue-1672/.dev/tasks/to-do/TASK-WF-reproRunner-20261228-163211/artifacts/t1-test-3.md:8`).

**Findings (both minor notes)**

F3.1 ac=T1.AC3 at=/home/coder/workspaces/worktrees/IronClaude/issue-1672/.dev/eval-workspaces/exp-proof-checks/repro_first/symptom.py:11 anchor="pull request numbers are removed" chk=n,n,n,n family=pr-number-list fix=allow ", and" and "&" between numbers: in "PRs 12, 13, and 14" the 14 stays, and in "PR 12 & 13" the 13 stays. These are uncommon phrasings that no acceptance criterion names.

F3.2 ac=T1.AC3 at=/home/coder/workspaces/worktrees/IronClaude/issue-1672/.dev/eval-workspaces/exp-proof-checks/repro_first/symptom.py:9 anchor=/home/coder/.claude/ISSUE-STANDARD.md:44 chk=n,n,n,n family=bulleted-label fix=also cut at a list item that starts with a bold fix or proposal label: this repository's issue template writes the proposed fix as "- **Proposed.** ...", which is not cut. The criterion names headings only, so this does not block. It is worth a look when the real bug texts are written in part 11.

I had no shell, so I did not run the tests or the pattern cases myself, and did not check against the start commit that the protected files are unchanged.
