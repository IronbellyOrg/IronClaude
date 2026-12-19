268930567b8cf0b91b54f0a5e5325cf175954ba4
family: lead-comparison
defect form: a statement that the pinned v5.4.0 hooks differ from the cached v5.3.3 copy that was not checked against that copy.
command: grep -n -F -e 5.3.3 -e lead -e "line numbers of the three" .dev/tasks/to-do/TASK-WF-issueSummary-20261217-150558/artifacts/t4-pinned-hooks.md
before-output:
7:Difference from the older cached v5.3.3 copy that earlier notes used as a lead: the hook manifest is `hooks/claude-codex-hooks.json` (plus `hooks/claude-band.json`) and the shared logic sits in ...
coupled sites: none beyond line 7 in the artifact; the plan's Task 4 acceptance bullet (the artifact lists any behavior that differs from the 5.3.3 lead) is the requirement, and is not edited by this task.
after:
7:Comparison with the older cached v5.3.3 copy that earlier notes used as a lead (`~/.claude/plugins/cache/ironclaude/po
after:
7:Comparison with the older cached v5.3.3 copy that earlier notes used as a lead (`~/.claude/plugins/cache/ironclaude/po
