6cab0ca50b279ee62c88fc2516f2392a6dc702e9 tree=c58707d7e5911be4be115e11c54f42e852f7fb09
T3.AC1 met: ./artifacts/t3-red.log:15
T3.AC2 met: ./artifacts/t3-green.log:5
T3.AC3 met: src/superclaude/cli/eval/commands.py:1442
T3.AC4 met: src/superclaude/cli/eval/commands.py:1914
T3.AC5 met: tests/cli/eval/test_eval_run.py:756
T3.AC6 met: ./artifacts/t3-dependents.log:2
T3.AC7 met: src/superclaude/cli/eval/commands.py:1438
T3.AC8 met: src/superclaude/cli/eval/commands.py:1681
F1.1 sev=blocking trigger=B2 ac=scope at=src/superclaude/cli/eval/commands.py:1720 anchor=src/superclaude/cli/eval/commands.py:1951 chk=n,y,n,n family=docstring-not-run-overclaim fix=Narrow the sentence to "each spec not skipped by --no-pty is reported with the not-run row (_NOT_RUN) and gets no per-eval HOME" first=A1 origin=new: The new `eval_run` docstring, which is also the `eval run` help text, says that while no executor is connected each spec is reported with the not-run row. With `--no-pty`, a spec tagged `no_pty: skip` gets the `--no-pty` row instead (line 1951); the task brief itself requires that ("The `--no-pty` branch stays first, so its rows keep the reason `--no-pty`").
