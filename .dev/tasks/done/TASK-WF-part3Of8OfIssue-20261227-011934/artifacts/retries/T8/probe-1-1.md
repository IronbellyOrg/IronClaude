723a1c197dd18c9afbfdb372bd5c5184a5b788ce
family: expected-count
defect form: the record compares a count that round 1 found with a number the plan uses for something else (60 is the size of the scored set drawn later, not an expected number of first claims), so the sentence states an expectation the plan does not hold.
command: grep -n -e 'about 60' -e 'record of Task 9' .dev/tasks/to-do/TASK-WF-part3Of8OfIssue-20261227-011934/artifacts/t8-round1.md
before:
73:Round 1 found 380 first claims, not about 60. The failed reads and the six counts are in the record of Task 9.
coupled sites: none in the touched file; no other line of t8-round1.md names 60 or an expected number of claims. The same wording must not be used in the later records t9-counts.md and part3-record.md (not written yet).
after:
73:Round 1 found 380 first claims (the lines of `cases.jsonl`). The failed reads and the six counts will be in `./artifacts/t9-counts.md`, the record of Task 9, which is not written yet.
(the one hit comes from the second pattern, "record of Task 9", which the new sentence still holds; no line holds "about 60" any more)
