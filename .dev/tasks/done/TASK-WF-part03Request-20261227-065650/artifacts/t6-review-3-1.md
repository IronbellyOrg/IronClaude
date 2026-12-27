**Earlier blocking findings**

- F2.1 resolved. `.dev/eval-workspaces/exp-find-then-disprove/LEFT-OUT-RULES.md:88` now says only that `DBPASSWORD` and `DBpassword` are not matched. This agrees with `ftd/protect.py:65-72` and the saved runs in `artifacts/t6-doc-checks.md`.
- F2.2 resolved. `LEFT-OUT-RULES.md:86` now excepts blank lines and bare code-fence lines in both the find and disprove sentences. This agrees with `ftd/reply.py:260` and `ftd/reply.py:326`.

**Acceptance criteria** (paths are under `.dev/eval-workspaces/exp-find-then-disprove/` unless they start with `artifacts/`)

- **T6.AC1 met.** `tests/test_arm_b_purity.py:151-167` checks the `import os` copy, the `formats.read_records` copy and the added model name. `artifacts/t6-all-tests.md:8` records 849 tests passing.
- **T6.AC2 met.** `README.md:25-34` names each new file. `LEFT-OUT-RULES.md:71-93` records decisions D1 to D12 and the limits of both readers. I compared the statements about modules with `ftd/reply.py:247-336`, `ftd/protect.py:46-97`, `ftd/hunks.py:35-50`, `ftd/disprove.py:53-84` and `ftd/grade.py:24-36`, and found none false.
- **T6.AC3 met.** All five records are there: `artifacts/t6-all-tests.md:2`, `artifacts/t6-lint.md:2`, `artifacts/t6-verify-sync.md:2`, `artifacts/t6-ruff.md:2` and `artifacts/t6-make-test.md:5`. The sync check of the local mirror failed (exit code 2), and it is recorded as a failure.
- **T6.AC4 met.** `artifacts/t6-counts.md:23-26` gives 1209 added, 13 deleted and 1222 total, under 1,500, with no changed tracked paths out of scope.
- **T6.AC5 met.** `artifacts/t6-red.md:9-14` shows the new test file failing on the README check.

**The coordinator's added instruction** was carried out. The protection now matches `access_control` and `HTTPUnauthorized`, each has a test (`tests/test_protect.py:153-161`), and `LEFT-OUT-RULES.md:76` records the change. It also matches a few related spellings, such as `access-control` and `HTTPToken`. Those only protect more findings, and the same line says they were added.

**Findings:** none.

All paths are relative to `/home/coder/workspaces/worktrees/IronClaude/issue-1671/`; the task records are in `.dev/tasks/to-do/TASK-WF-part03Request-20261227-065650/artifacts/`.

Not checked: I ran no code, so the test, lint and count results come from the saved records and from reading the source.
