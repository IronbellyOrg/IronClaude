d815d4a822fba0f9b5463e3bcd90801fe338b5eb ef04f8890b04ed1780b2f9cb59f2768bb078fb47
T1.AC1 met tests/pr_submit/test_contract_setup_evidence.py:519
T1.AC2 unmet (F1.1) tests/pr_submit/test_contract_setup_evidence.py:535
T1.AC3 met tests/pr_submit/test_contract_setup_evidence.py:568
T1.AC4 met tests/pr_submit/test_contract_setup_questions.py:325
F1.1 sev=blocking trigger=B1 ac=T1.AC2 at=tests/pr_submit/test_contract_setup_evidence.py:544 anchor="`validate_candidate` with the derived expectation passes for each" chk=y,n,n,n family=validate-pass-not-asserted fix=add repo and pr_number metadata to the payload and assert report.passed first=A1 origin=new: the test only checks that no blocker mentions the classifier; without repository and number the report fails, so the test passes while validate_candidate does not.
