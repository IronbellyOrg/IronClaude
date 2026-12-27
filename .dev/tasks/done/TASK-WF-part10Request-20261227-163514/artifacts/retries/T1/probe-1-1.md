cac3654997245eaa8a43ad24d7d2bc59a9d7ac34
family=text-ahead-of-code
form: a module description that names what the code does not do yet
command: grep -n 'supervisor\|fake process' .dev/eval-workspaces/exp-find-then-disprove/ftd/calls.py .dev/eval-workspaces/exp-find-then-disprove/tests/test_calls.py
before:
.dev/eval-workspaces/exp-find-then-disprove/ftd/calls.py:1:"""One model call of one step of one repeat, through the existing supervisor (SPEC.md FR-14, FR-26, FR-35, FR-38).
.dev/eval-workspaces/exp-find-then-disprove/ftd/calls.py:3:The supervisor and its evidence capture are imported from `src/superclaude/cli/review/decide/eval/`. Each
.dev/eval-workspaces/exp-find-then-disprove/tests/test_calls.py:1:"""One model call through the supervisor (`ftd/calls.py`), with a fake process and a fake proxy."""
coupled: none
after:
.dev/eval-workspaces/exp-find-then-disprove/ftd/calls.py:1:"""One model call of one step of one repeat, through the existing supervisor (SPEC.md FR-14, FR-26, FR-35, FR-38).
