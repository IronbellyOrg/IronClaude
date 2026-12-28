1e69c83c1abd4532f86b71e466d8468cd3c93353
**Earlier blocking findings**

- F1.1 resolved. `.venv-old`, `.venv.bak` and `.venv/../src` now mark the session broken (`session.py:161-167`; tests at `test_repro_first.py:467-473`).
- F1.2 resolved. The transcript now goes through the reader that refuses a linked file or folder (`session.py:133`, `session.py:234`; tests at `test_repro_first.py:476-488`).

Base folder for the short names above: `/home/coder/workspaces/worktrees/IronClaude/issue-1672/.dev/eval-workspaces/exp-proof-checks/` (`session.py` is in `repro_first/`, the test file in `tests/`).

**Acceptance criteria** (`E` = that base folder)

- T3.AC1 met. The session gets only a built environment, with its own folder first on the Python import path: `E/repro_first/session.py:187-188`, `E/repro_first/session.py:210-211`, `E/tests/test_repro_first.py:291-304`.
- T3.AC2 met: `E/repro_first/arm_a.md:1`, `E/repro_first/arm_b.md:3`, `E/repro_first/session.py:109-110`, `E/tests/test_repro_first.py:307-316`.
- T3.AC3 met: `E/repro_first/session.py:126-128`, `E/repro_first/session.py:231-233`, `E/repro_first/session.py:75-85`, `E/repro_first/check.py:202`, `E/tests/test_repro_first.py:319-357`, `E/tests/test_repro_first.py:448-464`.
- T3.AC4 met: `E/repro_first/session.py:159-176`, `E/tests/test_repro_first.py:365-393`, `E/tests/test_repro_first.py:467-473`.
- T3.AC5 unmet (F2.1): `E/repro_first/session.py:135`, `E/repro_first/session.py:242`. The tested cases (token, password line, linked files) do pass.
- T3.AC6 met: `E/repro_first/session.py:88-106`, `E/repro_first/session.py:235-240`, `E/tests/test_repro_first.py:433-445`.
- T3.AC7 met. No running-session id is read at start: `E/proof.py:192`, `E/repro_first/session.py:198-246`.

**Findings**

F2.1 ac=T3.AC5 at=/home/coder/workspaces/worktrees/IronClaude/issue-1672/.dev/eval-workspaces/exp-proof-checks/repro_first/session.py:135 anchor="only the exact gateway token values are replaced"; /home/coder/workspaces/worktrees/IronClaude/issue-1672/.dev/eval-workspaces/exp-proof-checks/repro_first/session.py:135 chk=y,y,n,n family=saved-test-altered fix=read the test file whole and decode and write it with errors="surrogateescape" (as `exp-autonomy-suite/sandbox.py:328-332` does), and add a test with a non-UTF-8 byte and a file over 200,000 bytes covers="In the saved `test_repro.py` only the exact gateway token values are replaced": The saved test is cut off at 200,000 bytes, and any byte that is not valid UTF-8 is swapped for a placeholder character. The note at `session.py:250-251` says the test "keeps every byte but a gateway value", which is false. Both inputs are unlikely from a real session. The scoring step reads the saved file through the same reader (`repro.py:20`, part of Task 2), so it has the same limit.

F2.2 ac=T3.AC4 at=/home/coder/workspaces/worktrees/IronClaude/issue-1672/.dev/eval-workspaces/exp-proof-checks/repro_first/session.py:161 anchor=none chk=n,n,n,n family=venv-dotdot fix=normalise each matched path and ignore it if it still lies under `.venv`: Medium. A path that uses `..` but stays inside `.venv` (such as `.venv/bin/../lib`), or contains `/...`, still marks the session broken. It errs on the safe side, and the criterion does not say how to judge such spellings.

F2.3 ac=scope at=/home/coder/workspaces/worktrees/IronClaude/issue-1672/.dev/eval-workspaces/exp-proof-checks/repro_first/session.py:138 anchor=none chk=n,n,n,n family=reader-not-reused fix=none needed: Note, a necessary departure. The plan says to reuse the other suite's result reader, but the code has its own. That reader returns only cost, turns and refusals (`exp-autonomy-suite/run.py:299-303`), not the error type or token counts needed here.

F2.4 ac=T3.AC3 at=/home/coder/workspaces/worktrees/IronClaude/issue-1672/.dev/eval-workspaces/exp-proof-checks/repro_first/session.py:128 anchor=none chk=n,n,n,n family=edit-compare-method fix=none needed, or also compare file permissions: Note. The plan's decision on edits says to compare with the first commit id. The code compares file fingerprints taken before the session, so a change to file permissions alone is not caught.

F2.5 ac=T3.AC3 at=/home/coder/workspaces/worktrees/IronClaude/issue-1672/.dev/eval-workspaces/exp-proof-checks/repro_first/session.py:102 anchor=none chk=n,n,n,n family=proxy-start-window fix=record as a known limit: Note. A stop signal that arrives while the local proxy is still starting leaves that proxy running. The gap is inside the reused startup code under `src/`, which this plan may not edit (`proxy.py:232-249`).

F2.6 ac=T3.AC1 at=/home/coder/workspaces/worktrees/IronClaude/issue-1672/.dev/eval-workspaces/exp-proof-checks/tests/test_repro_first.py:296 anchor=none chk=n,n,n,n family=pytest-command-form fix=call `pytest` in the test: Note. The test runs `python -m pytest`, not the `pytest` command the criterion names. The same import path setting applies to both.

I had no shell, so I did not run the tests (the saved run shows 77 passed), diff the files that must not change, or check that the fake program is marked executable.
