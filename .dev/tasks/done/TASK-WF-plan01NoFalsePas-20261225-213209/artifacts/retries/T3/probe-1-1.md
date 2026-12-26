6cab0ca50b279ee62c88fc2516f2392a6dc702e9
family: docstring-not-run-overclaim
defect form: a docstring says that with no executor every spec gets the not-run row, without the exception for specs skipped by --no-pty.
command: grep -n -e "not-run row" -e "no spec runs" -- src/superclaude/cli/eval/commands.py
before:
1393:    ``run_one`` returns the not-run row (:data:`_NOT_RUN`) first. Its
1424:    The tag selects the one-shot WARNING and the not-run row
1478:       not-run row (:data:`_NOT_RUN`) first.
1721:    no spec runs: each is reported with the not-run row (``_NOT_RUN``)
coupled sites: 1393 (docstring of _NullLifecycleExecutor) and 1478 (docstring of _run_one_spec) state the same rule; 1424 says only that the tag selects the row and needs no change.
after:
1393:    ``run_one`` returns the ``--no-pty`` row or the not-run row
1425:    The tag selects the one-shot WARNING and the not-run row
1479:       ``--no-pty`` row or the not-run row (:data:`_NOT_RUN`) first.
1722:    no spec runs: each spec not skipped by ``--no-pty`` is reported with
1723:    the not-run row (``_NOT_RUN``) and gets no per-eval HOME.
