9cbd2a082cb113a73ff424406ccc34ff77b9fdf4

family: pr-issue-line
defect form: the file of request statements names a closing word for the issue line where the plan asks for one Refs line with no closing word
command: grep -n -E "Fixes|Refs" .dev/tasks/to-do/TASK-WF-issueSummaryVari-20261226-143157/artifacts/t4-pr-text.md
before:
26:Refs IronbellyOrg/IronClaude#1930
29:The coordinator's approval of 2026-12-26, 14:37Z, asks for this line in the request instead, so the request text carries it and no `Refs` line:
32:Fixes IronbellyOrg/IronClaude#1930
37:- Issue line: the request text says `Fixes`, the plan says `Refs` with no closing word. ...
coupled sites: line 37, the first note under the heading on differences from the plan's wording (same file), states the same thing and is edited with lines 29 to 32.
after:
26:Refs IronbellyOrg/IronClaude#1930
