e303ac1f48ac2dc09a99b2c080f7d718a111b442
family single-writer (from review r1-1, F1.1)
defect form: a task other than 1 and 2 edits src/superclaude/cli/review/decide/commands.py
search command: git grep -n -F -e "Preflight a run in one of two modes" -- src/superclaude/cli/review/decide/commands.py
before-output: src/superclaude/cli/review/decide/commands.py:184:        "Preflight a run in one of two modes. Panel mode (standard, deep, quick-*): "
coupled sites: the help text itself (now to come from preflight.py HELP), tests/review/decide/test_preflight.py::test_help_documents_both_modes, the one-line summary of the preflight entry in commands.py
after: git grep -n -F -e "Preflight a run in one of two modes" -- src/superclaude/cli/review/decide/commands.py -> (no hits)
