4518944aa2669b7de68e62fb51d40df8aedea8d3 7a60748b60f36f49492b4c6bd4351a3f7437ae08
T3.AC1 met: `src/superclaude/cli/issue_watch/cycle.py:724-727`, `tests/issue_watch/test_cli.py:3265-3282`
T3.AC2 met: `src/superclaude/cli/issue_watch/cycle.py:758-764`, `tests/issue_watch/test_cli.py:3310-3317`
T3.AC3 met: `src/superclaude/cli/issue_watch/cycle.py:822-823`, `tests/issue_watch/test_cli.py:3320-3328`
T3.AC4 met: `src/superclaude/cli/issue_watch/cycle.py:826-832`, `tests/issue_watch/test_cli.py:3285-3307`
T3.AC5 unmet (F1.1): `tests/issue_watch/test_cli.py:3310-3317`
T3.AC6 met: `src/superclaude/cli/issue_watch/cli.py:325`

F1.1 sev=blocking trigger=B1 ac=T3.AC5 at=tests/issue_watch/test_cli.py:3310 anchor="with new tests in `test_cycle.py` or `test_cli.py` for each case above" chk=ynnn family=missing-case-test fix=add a test with a local list holding only an excluded id, roles off, one eligible role holder, run `check-config --roles`, assert the warning covers="judged with the config's own roles setting (not the forced-on copy that `check-config --roles` uses)" first=A1 origin=new: No test checks that the warning follows the config's own roles setting when `--roles` forces a role read.
F1.1 resolved
