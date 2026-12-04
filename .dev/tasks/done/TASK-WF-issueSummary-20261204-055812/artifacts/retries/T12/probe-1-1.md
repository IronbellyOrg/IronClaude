f455c72fd850d7a7a12c83926ebbe95790ee0b9e
## family generic-five-agent-wording (review r1-1)
defect form: a lens-set or gate sentence that names an agent allocation ("3 rf-qa + 2 rf-qa-qualitative") where the task asks for generic wording that only keeps the five-agent count
command: git grep -n -E -e '3 rf-qa' -e '3$' -- src/superclaude/templates/modularization-template-review (the pattern '3 rf-qa' also catches a count that wraps to the next line; the four sites were found by reading the lines around "5-agent" and "task-integrity gate")
before:
qa-research-depth_report_template.md:61-62 (Agent 5 of the 5-agent research-gate lens set (3 rf-qa + 2 rf-qa-qualitative))
qa-research-evidence_report_template.md:61-62 (Agent 3 ... (3 rf-qa + 2 rf-qa-qualitative))
qa-research-gap_report_template.md:61-62 (Agent 4 ... (3 rf-qa + 2 rf-qa-qualitative))
qa-task-research-alignment_report_template.md:60-61 (task-integrity gate (3 rf-qa + 2 rf-qa-qualitative), as an rf-qa lens)
after: the parenthetical allocations are removed, "5-agent" and "5th agent" stay (see the T12 log, section "family probe")
after-note: the single probe hit is an untouched file and an agent name, not an allocation (see the T12 log)
