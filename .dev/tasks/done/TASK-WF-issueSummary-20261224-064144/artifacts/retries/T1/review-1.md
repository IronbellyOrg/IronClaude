02b0b9332ec9361603c088acd4922322d9f893fb 6650f57f4930244eb9b7d61f34426339d60db5c6
T1.AC1: met src/superclaude/cli/sweep/asks.py:68,78,118; src/superclaude/cli/asks/decision_match.py:121
T1.AC2: met src/superclaude/cli/sweep/asks.py:78,118; src/superclaude/cli/asks/decision_match.py:121
T1.AC3: unmet T1.AC3@tests/asks/test_decision_matching.py:234 (F1.1)
F1.1 sev=blocking trigger=B1 ac=T1.AC3 at=tests/asks/test_decision_matching.py:234 anchor="cover those cases" chk=y,n,n,n family=missing-test-cases fix=add a quoted opening and own words followed by a pasted opening to both test files first=A1 origin=new: the added tests omit a quoted typed opening and personal words followed by a pasted typed opening
