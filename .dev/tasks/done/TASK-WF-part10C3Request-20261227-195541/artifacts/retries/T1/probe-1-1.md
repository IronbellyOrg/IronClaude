31349c1290122624057791874f2f36ed1b35d29c
family=evidence-file
form: the passing-run file holds a failed run
before:
command: head -n 3 .dev/tasks/to-do/TASK-WF-part10C3Request-20261227-195541/artifacts/t1-green.md
argv: uv run pytest .dev/eval-workspaces/exp-find-then-disprove/ -q -p no:cacheprovider
exit code: 1
result: fail
after:
command: head -n 3 .dev/tasks/to-do/TASK-WF-part10C3Request-20261227-195541/artifacts/t1-green.md
argv: uv run pytest .dev/eval-workspaces/exp-find-then-disprove/ -q -p no:cacheprovider
exit code: 0
result: pass
