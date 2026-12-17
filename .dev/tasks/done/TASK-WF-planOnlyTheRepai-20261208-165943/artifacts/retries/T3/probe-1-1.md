start=9406790b0e6e0862ed105c5f6d0d4daf008e1efa
family=required-evidence-location
Defect form: the specified log lacks the per-case boundary evidence that exists in a separate generated matrix.
Command: grep -n -F -e '"observation"' .dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability.log .dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability-matrix.json
before: artifacts/probe-T3-before.log:1-59 contains 59 matrix hits, zero required-log hits (full exact grep stdout retained there).
Coupled sites: reference-availability.log (required destination), reference-availability-matrix.json (existing generated source), reference-availability/*/reference-boundary.json and confinement-boundary.json (retained observations).
after: artifacts/probe-T3-after.log:1-118 contains 59 required-log hits and 59 matrix hits, including all 56 availability cases and the three confinement cases. Full exact grep stdout retained there.
