start=8f61570ef0659ad0c4f070a24d40625cf7b615b5 tree=10d30c4ffe4c0b7d2ea59ec14e516dec453bf964
T2.AC1 unmet tests/pr_submit/test_codex_reviews.py:166 (F1.1)
T2.AC2 met tests/pr_submit/test_codex_reviews.py:137-152
T2.AC3 met tests/pr_submit/test_codex_reviews.py:112-125
T2.AC4 met .dev/tasks/to-do/TASK-WF-remediationSourc-20261220-225028/artifacts/t2-test.log:3
F1.1 sev=blocking trigger=B1 ac=T2.AC1 at=tests/pr_submit/test_codex_reviews.py:166 anchor="the new quoted and inline-code first-line cases are the ones it got wrong the other way (it returned `"P1"`)" chk=amiss=y,false=n,harm=n,constraint=n family=ac1-first-line-inline-code-case-missing fix=Add a first-line inline-code body to the rejected-shapes list, give it an id such as inline-code-first-line, and keep the existing security-layout inline-code case. first=start origin=new: The inline-code case sits only in the security layout, where the earlier rule already returned None. No test-file case checks that an inline-code badge on the first line returns None, so t2-fail-before.log:6 describes a body the tests never use.
