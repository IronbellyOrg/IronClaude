de8251372d1af205cba39346f038225f29368f15
family=missing-case-test: a case listed in an acceptance bullet has no test.
search: grep -n -F "bare_layout" tests/pr_submit/test_detection_contract.py
before: no line
coupled: none
family=test-git-env: a test runs git with the caller's GIT_ variables.
search: grep -n -F "git" tests/pr_submit/test_contract_setup_pr_submit_integration.py
before: the two "git init" lines
coupled: tests added by later tasks in test_contract_setup_diagnosis.py and tests/cli/reflect/test_contract_status_cli.py
