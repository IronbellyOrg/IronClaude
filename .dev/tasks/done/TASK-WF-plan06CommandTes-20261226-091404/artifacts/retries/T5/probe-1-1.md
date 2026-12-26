fcba8f39a57e590a852229d52903ca9cf5273ae6
family: process-boundary-claim
defect form: a docstring says the exit codes 0/1/2/3 are all pinned at the process boundary (by starting the program), while codes 1 and 3 are now tested inside the test process
command: grep -n -i -e "process-boundary" -e "process boundary" -- tests/cli/eval/test_exit_codes.py tests/cli/eval/test_retention_policy.py
before:
tests/cli/eval/test_exit_codes.py:1:"""TEST-008 — process-boundary exit-code semantics for ``superclaude eval run``.
tests/cli/eval/test_exit_codes.py:27:  type). This module pins the same number through the process boundary
tests/cli/eval/test_retention_policy.py:23:  process-boundary exit-code surface (0/1/2/3).
coupled sites: tests/cli/eval/test_exit_codes.py:1 (the title line states the same rule for all four codes; corrected with the flagged line); tests/cli/eval/test_exit_codes.py:27 (speaks of exit code 2 only, which is a real program run; true, left as it is)
after:
tests/cli/eval/test_exit_codes.py:27:  type). This module pins the same number through the process boundary
