94bf5022511326d7e0dda1e536bdfcc1da2d6fda
## family comment-ahead-of-code (from review r1-1, finding F1.1)

- defect form: a comment or docstring added by Task 1 says that a resumed run already takes its exit code from the table `RUN_STATUS_EXIT_CODES`, while in this tree only the new-run ending calls `_exit_run`; the resume ending still exits 0.
- search command: `grep -n -i -E -e "new or" -e "resumed\) to" -e "RUN_STATUS_EXIT_CODES" -e "_exit_run" -- src/superclaude/cli/swarm/commands.py tests/swarm/test_commands_run.py tests/swarm/test_done_sentinel.py`
- before-output:

```
src/superclaude/cli/swarm/commands.py:228:# The one place that maps the status of a finished ``swarm run`` (new or
src/superclaude/cli/swarm/commands.py:229:# resumed) to its exit code; one entry per ``ResultStatus`` value.
src/superclaude/cli/swarm/commands.py:230:RUN_STATUS_EXIT_CODES: dict[str, int] = {
src/superclaude/cli/swarm/commands.py:890:def _exit_run(contract: Any, output_dir: Path) -> None:
src/superclaude/cli/swarm/commands.py:900:    code = RUN_STATUS_EXIT_CODES[contract.status]
src/superclaude/cli/swarm/commands.py:2625:    _exit_run(result_contract, state_output_dir)
tests/swarm/test_commands_run.py: see the after-output; the test file was not changed by the fix
```

- coupled sites: the docstring of `_exit_run` (commands.py lines 891 to 897), which speaks only of the run that calls it and names no resumed run; the section comment and docstrings of the new tests in `tests/swarm/test_commands_run.py`, which speak of new runs only. Neither needs a change.

- after: src/superclaude/cli/swarm/commands.py:229:# code (read by ``_exit_run``); one entry per ``ResultStatus`` value.
- after: src/superclaude/cli/swarm/commands.py:230:RUN_STATUS_EXIT_CODES: dict[str, int] = {
- after: src/superclaude/cli/swarm/commands.py:890:def _exit_run(contract: Any, output_dir: Path) -> None:
- after: src/superclaude/cli/swarm/commands.py:900:    code = RUN_STATUS_EXIT_CODES[contract.status]
- after: src/superclaude/cli/swarm/commands.py:2625:    _exit_run(result_contract, state_output_dir)
- after: tests/swarm/test_commands_run.py:1199:    assert set(commands.RUN_STATUS_EXIT_CODES) == set(typing.get_args(ResultStatus))
- after: tests/swarm/test_commands_run.py:1200:    assert commands.RUN_STATUS_EXIT_CODES == {"success": 0, "partial": 3, "failed": 1}
- after: the words "new or" and "resumed) to" have no hit left.
