76370d233255fecb2bb5bb83e84c36e107db0871
family: builder-command-incomplete
defect form: a command line recorded in the task's record leaves out the environment variables the program it starts needs, so the line followed as written does not do what the record says.
command: grep -n -e 'T5_OUT' -e 'T5_RECORD' -e 'Command that ran the builder' .dev/tasks/to-do/TASK-WF-part3Of8OfIssue-20261227-011934/artifacts/t5-count-check.md
before:
9:- Command that ran the builder: `uv run pytest /tmp/ic1673/p6/t5/test_t5_made_up.py -q -p no:cacheprovider --rootdir /tmp/ic1673/p6/t5`, result `1 passed in 0.81s`.
coupled sites: none in the touched file. The other command line of the record (line 16, the check-counts line) needs no variable: it names the folder in its arguments. The builder file /tmp/ic1673/p6/t5/test_t5_made_up.py (lines 17 and 18) is outside the repository and is not changed.
after:
9:- Command that ran the builder, in `/home/coder/workspaces/worktrees/IronClaude/issue-1673`: `PYTHONDONTWRITEBYTECODE=1 T5_OUT=/tmp/ic1673-t5.oAFwoTuD/made-up T5_RECORD=/tmp/ic1673/p6/t5/record.json uv run pytest /tmp/ic1673/p6/t5/test_t5_made_up.py -q -p no:cacheprovider --rootdir /tmp/ic1673/p6/t5`, result `1 passed in 0.81s`. (the line goes on; it now names both variables)
