6b115c14cb19c985861709b43717ace7c00890da

## family: doc-check-coverage
defect form: a clause of "The result file and the scorer command" with no check in `doc_checks.py`
command: grep -c -F 'say(' .dev/tasks/to-do/TASK-WF-part04Score-20261227-130854/artifacts/doc_checks.py
before: the clauses of P1 to P14 and the two known limits were read one by one; unchecked ones are listed under coupled sites
coupled sites: P1 (not an object, root_hash text), P2 (marker without study), P3 (only grade blocking), P4 (yes catches), P7 (protected is no escape), P9 (scored rows only), P11 (own result is allowed), P12 (false), P13 (stand-ins in totals), P14 (outside fault asks for no call), limit (changed pass rule)
after: each has a `say` line; the saved run prints them all as ok
