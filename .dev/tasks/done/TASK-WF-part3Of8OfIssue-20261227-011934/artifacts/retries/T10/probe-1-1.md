020e6327763c11d4c9bee8b9382a87c6aeb13679
family=pick-rule-wording form: a sentence says no line of a file has a property, when only the lines of the seeded order were counted.
search: grep -n -i -E 'no line|0 matches' .dev/tasks/to-do/TASK-WF-part3Of8OfIssue-20261227-011934/artifacts/t10-hand-check.md .dev/tasks/to-do/TASK-WF-part3Of8OfIssue-20261227-011934/artifacts/t10-assumptions.md .dev/tasks/to-do/TASK-WF-part3Of8OfIssue-20261227-011934/artifacts/part3-record.md
before: t10-hand-check.md:5, part3-record.md:32
coupled: part3-record.md:32 states the count of read flags over all 380 lines (checked: 0 flagged lines), no change.
after: t10-hand-check.md:5 now says "No line in that order"; part3-record.md:32 unchanged
