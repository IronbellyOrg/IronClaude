d815d4a822fba0f9b5463e3bcd90801fe338b5eb
family: validate-pass-not-asserted
defect form: a test claims validation passes but does not assert report.passed
search: grep -n -E "report\.passed|any\(\"classifier\"" tests/pr_submit/test_contract_setup_evidence.py
before: the new flag test has the classifier-blocker assertion only, no report.passed
coupled sites: none
after: the flag test asserts report.passed with metadata in its payload
