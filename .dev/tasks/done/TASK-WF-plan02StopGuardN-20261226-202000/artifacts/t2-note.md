# Task 2: the script asks `orca`, then `orca-ide`

- Tests after the change: `./artifacts/t2-green.md` (94 passed: the identity file with its 14 new tests and `tests/hooks/test_worker_stop_guard.py`). Dependent files, unchanged: `./artifacts/t2-dependents.md` (27 passed).
- `bash -n src/superclaude/hooks/scripts/worker-stop-guard.sh` exits 0.
- The seven lines of the time arithmetic (lines 167 to 173 before the change) stand unchanged at lines 177 to 183 of the script after it; the text is identical line by line.
- Plugin copy: `ls plugins/superclaude/hooks/scripts/*stop-guard*` answers "No such file or directory", so there is no plugin copy to update.
- Version line: line 10 of the script reads `# worker-stop-guard-version: 4`; `tests/hooks/test_worker_stop_guard.py:104` pins 4, and that is the only changed line of that file. The line `Default mode: log ...` moved from line 9 to line 11 so that the version line stays inside the first ten lines.
- Ordered addition (coordinator, messages of 19:33 UTC point 3 and 20:48 UTC points 3 and 4), not in the plan text: the comment that starts with `shortcut:` in section 4b of the script. It says that `orca` keeps its full time limit, so where `orca` hangs `orca-ide` gets about 1 second, or no call at all when `orca` ignores the stop signal.
- With only `orca` on the path the script makes the same calls and writes the same row as before: the 33 identity tests that existed before, and the block and cap test files, pass unchanged.
