2590e3f9fb324b956cfeb188cfe8c7b1999e98c3
family=env-checkout-modes (and env-dev-extra)
defect form: the full-suite log shows failing tests caused by this checkout's environment
search command: grep -c -F -e "FAILED tests" -- .dev/tasks/to-do/TASK-WF-remediationSourc-20261221-012341/artifacts/t6-make-test.log
before-output (over t6-make-test-run1.log, the first run): 6
coupled sites: the log's last lines (the pass or fail count and make_test_rc)
after: 0 (over t6-make-test.log, the rerun after the fix: 42945 passed, make_test_rc=0)
