2f452af2531954fb4128ff926f0f4ff8205a992f
family: false-change-summary
defect form: a sentence in the record that says which parts changed against the earlier record, and leaves out parts that did change
command: grep -n -F -e "changed" .dev/tasks/to-do/TASK-WF-issueSummary-20261226-234254/artifacts/t1-owner-decisions.md
before:
3:Carried forward on 2026-12-27 by the worker session for issue 775 from the record of the first replaced package (`.dev/tasks/to-do/TASK-WF-issueSummary-20261225-041024/artifacts/t1-owner-decisions.md`, written 2026-12-25). Only Q1 and the list of parts changed: the owner answered Q1 on 2026-12-26. Standing is one of: Owner (the owner's own words, quoted), Decide (an answer from the Decide tool or the coordinator), none (no answer). No answer below is assumed.
coupled sites: none (line 3 is the only line of the file that says what changed; no other file of the task repeats the sentence)
after:
(no output: the sentence is gone)
