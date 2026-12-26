1b76e56ff9ec5c63d6e7dde71f152de2cf17479a
family=hook-description (second entry: the control-path list in the row for launch-level-guard.sh)
defect form: a hook table cell lists fewer protected paths than the script matches
command: grep -n -E -e 'the launch-level state|control path' docs/designs/worktree-write-boundary.md
coupled sites: the lines that say only "selected control paths" stay true and are not edited; only the row for launch-level-guard.sh lists the paths one by one
before:
30:- Negative evidence: reading the registrations above and searching the hook files found no general boundary. This is a bounded search of this repository, not proof abo
52:| `launch-level-guard.sh` | hooks.json: UserPromptSubmit, and PreToolUse with a matcher that names Bash, Skill, Agent, Task, Edit, Write, NotebookEdit, Monitor, Workfl
89:The guards that exist today cover output placement, stale reads, launch-level limits for governed sessions (including edits of selected control paths), push checks, ag
after:
30:- Negative evidence: reading the registrations above and searching the hook files found no general boundary. This is a bounded search of this repository, not proof abo
52:| `launch-level-guard.sh` | hooks.json: UserPromptSubmit, and PreToolUse with a matcher that names Bash, Skill, Agent, Task, Edit, Write, NotebookEdit, Monitor, Workfl
89:The guards that exist today cover output placement, stale reads, launch-level limits for governed sessions (including edits of selected control paths), push checks, ag
