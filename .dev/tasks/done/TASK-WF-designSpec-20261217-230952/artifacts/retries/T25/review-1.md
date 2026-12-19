49e40656e7679325aecc6b1aeec91f597992c7d1 81e66d1d8cece3f2b11ae9ee05f9e0b2d9c506f1
AC marks (reviewer; line numbers counted from the files):
- T25.AC1 unmet (F1.1). T25.AC1@tests/cli/test_install_hooks.py:1033
- T25.AC2 met. T25.AC2@src/superclaude/cli/install_hooks.py:105-107
- T25.AC3 met. T25.AC3@src/superclaude/hooks/hooks.json:211-230
F1.1 sev=blocking trigger=B1 ac=T25.AC1 at=tests/cli/test_install_hooks.py:1033 anchor="`uv run pytest tests/hooks/ tests/cli/test_install_hooks.py -v` passes." chk=y,n,n,n family=install-hooks-stop-list-assertions fix=update the three tests to expect the extra `~/.claude/hooks/ask-format-check.sh stop` Stop registration: change the `len(stop_list) == 2` check at line 1033 to 3, and add the ask-format-check Stop registration to the lists at lines 1277 and 1294; then run the file covers="`uv run pytest tests/hooks/ tests/cli/test_install_hooks.py -v` passes." first=start origin=new: adding a second `Stop` entry to src/superclaude/hooks/hooks.json breaks three installer tests (five cases) that assume `worker-stop-guard.sh` is the only framework Stop entry: line 1033 `assert len(stop_list) == 2`, line 1277 `assert stop_list == [orca_stop, _WORKER_STOP_REG]`, line 1294 `assert ... ["Stop"] == [_WORKER_STOP_REG]`.
F1.1 resolved
