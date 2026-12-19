76342b6900d417991ae28080dd22676aa1519e0c
Probe for the failing review r1-1 (review-1.md); written before the fix pass.

family commit-c-path-set
defect form: commit C of the plan holds more than the five hook paths of the task text
command: grep -n -F -e "eight paths" .dev/tasks/to-do/TASK-WF-designSpec-20261217-230952/artifacts/commit-plan.md
before: artifacts/commit-plan.md:10 and the heading line of the commit C paths list ("must list these eight paths")
coupled sites: the statement of the reason (commit-plan.md:10), the check sentence under commit C, the commit C path list; a script that parses the plan (/tmp/sc-implement-review/check30.py) shows C with 8 paths
note: the only file change that meets the AC literally moves three paths into commit B, which leaves commits B and C red until C lands and makes a one-step revert of C leave the tests red; the choice belongs to the owner (relayed by the coordinator), so this family is expected to stay open at the re-review
