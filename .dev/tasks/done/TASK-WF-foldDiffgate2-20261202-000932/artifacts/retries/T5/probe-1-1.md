c94b6a8c691465b58105319c04f9b11f698cfaa9
family=log-excerpt
defect form: a saved log holds a tail of the output of a command instead of the combined output the task instruction names
search command: grep -n -e 'test_spec_panel_diffgate_fold' -e '^tests/review/' -e 'uv run pytest' .dev/tasks/to-do/TASK-WF-foldDiffgate2-20261202-000932/artifacts/t5-checks.log
before-output over the touched file:
(no hits)
coupled sites: the make lint block, the make sync-dev block and the make verify-sync block of the same log, each saved with tail -N; the pytest block saved with tail -40
