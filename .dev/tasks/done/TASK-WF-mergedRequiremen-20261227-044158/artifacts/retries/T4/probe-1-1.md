a4953a948db31cd28b5d04982f83eb11e5483f94
family=readback-coverage
form: a listed field with no value assertion
search: grep -n -E "assert " .dev/eval-workspaces/exp-readiness-verdict/tests/test_queries.py
before: few field assertions
coupled: the made-up reply in GitHub.__init__
family=timeout-unhandled
form: an exception from the runner that send() does not turn into ReadFailed
search: grep -n "TimeoutExpired" .dev/eval-workspaces/exp-readiness-verdict/collect.py
before: no hit
coupled: read loop in main
family=red-evidence
form: no saved failing run
search: grep -n "exit code" .dev/tasks/to-do/TASK-WF-mergedRequiremen-20261227-044158/artifacts/t4-red.md
before: file absent
coupled: none
