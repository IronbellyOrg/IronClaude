268930567b8cf0b91b54f0a5e5325cf175954ba4
family: session-start-scope
defect form: a label that says a pinned hook emits nothing with the default off, without the compact case in which the hook re-runs with the live level.
command: grep -n -F -e "emits no rules" -e "writes no flag" .dev/tasks/to-do/TASK-WF-issueSummary-20261217-150558/artifacts/t4-pinned-hooks.md
before-output:
23:Label: supported. With the default `off` the SessionStart hook writes no flag and emits no rules, no map and no statusline note.
coupled sites: line 17 (the Section 1 heading, which states the behavior as the requirement) and line 22 is not a claim; Section 2's label (the limit paragraph) states its own limit and is the model for the wording. No other file states this rule.
after:
23:Label: supported, with one limit. With the default `off`, a startup, resume or clear session start writes no flag and emits no rules, no 
