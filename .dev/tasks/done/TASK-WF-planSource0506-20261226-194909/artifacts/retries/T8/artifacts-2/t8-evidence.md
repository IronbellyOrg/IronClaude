# Task 8: evidence check of the staged files

Command, run in the checkout after the size record was staged: `uv run superclaude evidence check --staged`

Result: exit code 0, and the command printed nothing (no staged file breaks the rule on long generated records).

Staged at that time: the 104 files listed in `./t8-scope.md` plus `./t8-scope.md` itself. This file was written
after the check and is staged by the last `git add .dev/tasks/` of Task 8; it is 8 lines long.
