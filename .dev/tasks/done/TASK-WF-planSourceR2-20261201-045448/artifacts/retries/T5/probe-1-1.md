3fdd6ac88fa401420e930c2989d59ce14f26373e
## Family anchor-score-mismatch (from review r1-1, findings F1.1, F1.2, F1.3)
defect form: a worked line whose reason matches the anchor of a different score than the one given.
command: grep -n -E 'cannot be undone|hard to change|unsafe command|hard to undo' -- docs/reference/complexity-framework.md
before:
104:| 2 | A mistake reaches other people, or is hard to undo, or is a small outward action or spend |
105:| 3 | A mistake loses data, opens a security hole, spends real money or cannot be undone |
110:| Feature | 1 | Once users script against the output, the layout is hard to change, so a wrong pick costs rework |
112:| Decision | 2 | Deleting artifacts after 30 days cannot be undone and shortens the audit trail |
113:| Question | 2 | A wrong "yes" leaves an unsafe command unblocked |
coupled sites: the five-cases table and the tier check sentence (sums depend on the scores); the question case text.
## Family consumer-misdescribed (from review r1-1, finding F2.1)
defect form: a consumer row that says it reads something its own issue excludes.
command: grep -n -E 'same depth mapping|depth a plan made|The depth of the workflow run' -- docs/reference/complexity-framework.md
before:
216:| Issue 898, workflow passes its depth to reflect | Open | The depth of the workflow run: a quick workflow should request a quick review | Simple gives quick, Medium 
217:| Issue 899, reflect and the acceptance criteria of an issue | Open | The depth a plan made from an issue asks for, so that a simple issue does not fall into the slow
coupled sites: the rows of 898 and 930 (checked against the issues: 898 reads the depth, 930 reads one band).
after:
104:| 2 | A mistake reaches other people, or is hard to undo, or is a small outward action or spend |
105:| 3 | A mistake loses data, opens a security hole, spends real money or cannot be undone |
216:| Issue 898, workflow passes its depth to reflect | Open | The depth of the workflow run: a quick workflow should request a quick review | Simple 
