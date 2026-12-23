3199d6aabc31132e3d38dfe631dd6a08995fb9c9 tree=df91cc41be7abe291080f10e20cb7d07dec7ea9e
T9.AC1 met: `src/superclaude/cli/review/decide/eval/freeze.py:782`, `tests/review/decide/test_decide_arm.py:270`
T9.AC2 met: `src/superclaude/cli/review/decide/eval/runner.py:491`, `tests/review/decide/test_decide_arm.py:233`, `:292`
T9.AC3 met: `tests/review/decide/test_decide_arm.py:323`, `src/superclaude/cli/review/decide/eval/runner_env.py:332`
T9.AC4 met: `src/superclaude/cli/review/decide/eval/runner.py:519`, `tests/review/decide/test_decide_arm.py:303`
T9.AC5 met: `src/superclaude/cli/review/decide/eval/calls.py:171`, `tests/review/decide/test_decide_arm.py:303`
T9.AC6 met, by reading only: `tests/review/decide/eval/test_runner.py:1144`, `tests/review/decide/test_layers.py:100`
F1.1 resolved
F1.2 resolved
F1.3 resolved
F1.4 resolved
F1.5 resolved
F1.6 resolved
F2.5 sev=blocking trigger=B2 ac=scope at=src/superclaude/cli/review/decide/eval/decide_arm.py:479 anchor=src/superclaude/cli/review/decide/eval/proxy.py:217 chk=n,y,n,n family=smoke-log-reuse fix=Give every pre-run test call a new log file, or remember a refusal for that arm and repeat, and test with two cases and a fake proxy that refuses an existing log first=A1 origin=late: After one failed pre-run test call, the next case of the same arm and repeat does not get the promised "None when refused". It reuses the old proxy log path, the real proxy rejects an existing log, and the whole eval run stops with an uncaught error. A rerun hits the same error. The tests miss it because they use one case and a fake proxy that overwrites the log.
F2.6 sev=blocking trigger=B3 ac=scope at=src/superclaude/cli/review/decide/eval/decide_arm.py:64 anchor=src/superclaude/cli/review/decide/eval/decide_arm.py:64 chk=n,n,y,n family=subcommand-read-bypass fix=Allow only the decide subcommands the quick run needs (or deny the call-ledger command and any input path outside the run folder), and add the key-copy attempt to the permission test first=A1 origin=late: The session can copy an answer key and then read it. The allow rule covers every decide command, including the call-ledger command (`models-ledger`). Its `reserve` step followed by `finish --output <key file>` copies any file into `<folder>/outputs/`, which the session may read (`pipeline/models.py:624` and `:422`). The read-deny rules do not apply to what that program opens itself. The same command can also write into any folder. The new permission test never tries this. A later check would mark the cell invalid if the command names the private folder or `keys/`, but only after the model has seen the key.
F2.7 sev=blocking trigger=B2 ac=scope at=src/superclaude/cli/review/decide/eval/decide_arm.py:24 anchor=tests/review/decide/test_decide_permissions.py:212 chk=n,y,n,n family=stale-proof-claim fix=Say that the permission test checks these rules against the installed claude command (skipped in CI) and that Task 11 still checks them live first=A1 origin=late: The module text says the permission rules are "NOT proven by any test here". The latest change added a test that checks several of them.
F2.8 sev=minor trigger=none ac=scope at=src/superclaude/cli/review/decide/eval/decide_arm.py:674 anchor=.dev/issues/917/design-spec.md:152 chk=n,n,n,n family=retry-too-wide fix=Do not retry a session that ended normally with a reply and made no seat call first=A2 origin=fix-induced: A seat with no call rows is recorded as "unserved", so a session that simply did not follow the skill is retried twice. The design allows retries for infrastructure faults only.
F2.9 sev=minor trigger=none ac=scope at=src/superclaude/cli/review/decide/eval/decide_arm.py:57 anchor=.dev/tasks/to-do/TASK-WF-plan2Source-20261223-014047/source.md:353 chk=n,n,n,n family=orchestrator-unchecked fix=Add the orchestrating model to the pre-run test calls, or compare the session's served model with it first=A1 origin=late: Nothing checks that the orchestrating model was really served as `muse-spark-1.3`. The design says the pre-run test calls check it. A silent substitution could put a seat's model in charge.
F2.5 resolved
F2.6 resolved
F2.7 resolved
