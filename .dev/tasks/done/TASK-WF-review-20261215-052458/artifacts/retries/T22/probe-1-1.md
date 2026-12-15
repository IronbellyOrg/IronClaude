0d432c3295ac85ca402a5244b18e6ad06656b86c
family: generator-constraint-section-claim
defect form: a pull request body states a fact about which files it changes that the plan contradicts
command: grep -n -E 'record.sh|promote.sh|file-tests.sh|done/TASK' .dev/tasks/to-do/TASK-WF-review-20261215-052458/artifacts/pr-body-scripts.md .dev/tasks/to-do/TASK-WF-review-20261215-052458/artifacts/pr-body-text.md
before: pr-body-text.md said no gate script changes
coupled sites: pr-body-text.md Generator-Constraint paragraph and R-16 bullet; pr-body-scripts.md paragraph
after:
.dev/tasks/to-do/TASK-WF-review-20261215-052458/artifacts/pr-body-scripts.md:11:- A-01: the escalation sentence in `record.sh` states the unit's own rule (at most 2 fix c
.dev/tasks/to-do/TASK-WF-review-20261215-052458/artifacts/pr-body-scripts.md:23:- R-20: `CLAUDE.md` line 152 lists four temporary-checkout exceptions, and `promote.sh` ma
.dev/tasks/to-do/TASK-WF-review-20261215-052458/artifacts/pr-body-scripts.md:29:`promote.sh`, `record.sh` and `file-tests.sh` are gate and validator files: they decide wh
.dev/tasks/to-do/TASK-WF-review-20261215-052458/artifacts/pr-body-scripts.md:30:- The accepted input forms are unchanged: the first line of an evidence file (`FIRST_RE` i
.dev/tasks/to-do/TASK-WF-review-20261215-052458/artifacts/pr-body-text.md:15:- R-16: `refs/record.md` holds the evidence, verdict, escalation and rerun rules once, and th
.dev/tasks/to-do/TASK-WF-review-20261215-052458/artifacts/pr-body-text.md:33:- R-20: the `CLAUDE.md` edit for the fifth temporary-checkout exception belongs to the issue 
.dev/tasks/to-do/TASK-WF-review-20261215-052458/artifacts/pr-body-text.md:39:This pull request changes no executable line of a gate or validator script (`promote.sh`, `re
