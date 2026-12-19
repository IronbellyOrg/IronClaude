a6e1da0487d54ef890d9329f4e9f2b0cc9107278
family=evidence-row
defect form: a per-entry result is claimed for a group of entries in one sentence, with no row of its own
command: grep -n -E "status exit" .dev/tasks/to-do/TASK-WF-issue1478Release-20261219-004623/artifacts/t5-g06.md
coupled sites: the table of eight entries and the sentence above it
before:
31:cd "$S" ; git status --porcelain --untracked-files=all ; echo "initial status exit=$?"   -> initial status 
38:After each entry the step's check ran on the workspace: `git -C "$S" status --porcelain --untracked-files=a
after: probe re-run: lines 31, 38 and 41-48 hit
