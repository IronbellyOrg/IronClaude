8c0ee15f8e57a863f975c1940334e436130dc895
family evidence-not-recorded
defect form: a check line in final-state.log that states an expectation ("none expected") instead of the real output and exit status.
command: grep -n -F -e "none expected" -e "<4 files>" -- .dev/tasks/to-do/TASK-WF-ironclaudeAddend-20261208-015508/artifacts/final-state.log
before:
2:$ grep -nE '^(<<<<<<<|=======|>>>>>>>)' <4 files>
4:$ git diff --quiet -- <4 files>
33:(end: lines above would be untracked or unstaged entries; none expected)
coupled sites: .dev/tasks/to-do/TASK-WF-ironclaudeAddend-20261208-015508/artifacts/local-checks.md (cites final-state.log), T9.AC3 wording.
