528e15658d23ab3bf95352fa932c2331af313b67
family: failure-event-lost-on-unprintable-exception
defect form: a log event is built with str(exc) and no guard, so an exception whose __str__ raises loses the event
command: grep -n -F -e 'str(exc)' src/superclaude/cli/eval/runner.py tests/cli/eval/test_runner_class.py
before:
src/superclaude/cli/eval/runner.py:646:                    "message": str(exc),
src/superclaude/cli/eval/runner.py:977:                    "message": str(exc),
src/superclaude/cli/eval/runner.py:1125:                    "message": str(exc),
src/superclaude/cli/eval/runner.py:1191:                    "message": str(exc),
src/superclaude/cli/eval/runner.py:1242:                        "message": str(exc),
coupled sites: the on_harness_failure callback in EvalRunner._execute_once is the only site this task added; the other hits build teardown_error and executor_cancel_error events, were present at the task start and are outside this task (the plan keeps teardown_error as it is).
after:
src/superclaude/cli/eval/runner.py:646:                    "message": str(exc),
src/superclaude/cli/eval/runner.py:974:                message = str(exc)
src/superclaude/cli/eval/runner.py:1132:                    "message": str(exc),
src/superclaude/cli/eval/runner.py:1198:                    "message": str(exc),
src/superclaude/cli/eval/runner.py:1249:                        "message": str(exc),
