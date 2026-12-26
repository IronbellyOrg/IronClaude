3300cd243ca27902c2a20b71b43ae8900088ab58
family: pr-notes-claim
defect form: a sentence of the notes file states more than the code or the logs show (all fail-log passes are plan-marked; a stub job's count is not reduced at all; every failure before an answer saves a class name)
command: grep -n -e 'before an answer arrives' -e 'reduce the worker count' -e 'The tests that pass in a fail log' -e 'before the code change' .dev/tasks/to-do/TASK-WF-subIssue1812OfIs-20261225-141900/artifacts/pr-notes.md
before:
8:1. A network error is saved by its class name only. When a request to the proxy fails before an answer arrives, the worker's saved error text is now the name of the error class
10:3. A record written with the practice transport (`stub`) can be refused when it is resumed on the real proxy. The first checks do not reduce the worker count of a `stub` job
23:| Task | Fail log (new tests before the code change) | Pass log (after the change) |
32:The tests that pass in a fail log are the ones the plan marks as passing before and after the change.
coupled sites: the last stated limit of the same file repeats behaviour 3 by reference only; no product, test or document file is coupled
after:
8:1. A network error is saved by its class name only. When a request to the proxy fails with a network error before an answer arrives (other than a timeout, which saves empty text as before)
10:3. A record written with the practice transport (`stub`) can be refused when it is resumed on the real proxy. For a `stub` job the first checks reduce the worker count only to the number of listed names, not to the number of usable names
23:| Task | Fail log (run before the code change) | Pass log (after the change) |
32:The tests that pass in a fail log are tests the file already held (the fail runs of Tasks 2 and 4 ran whole test files) plus the new cases the plan marks as passing before and after the change.
