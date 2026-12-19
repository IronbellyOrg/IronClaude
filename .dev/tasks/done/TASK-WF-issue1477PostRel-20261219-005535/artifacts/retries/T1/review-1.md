67ee2e2117a893878538d0e8745a4002880eb9f2 start; reviewed tree=d05132ae927d94d0109de7c89cfb8c03c5af2ce6
T1.AC1 met src/superclaude/skills/sc-post-release-protocol/refs/fan-out-pattern.md:12
T1.AC2 met src/superclaude/skills/sc-post-release-protocol/refs/fan-out-pattern.md:12
T1.AC3 met src/superclaude/skills/sc-post-release-protocol/refs/fan-out-pattern.md:37,38
F1.1 sev=blocking trigger=B4 ac=scope at=tests/skills/test_post_release_contract.py:461 anchor="One small test for the new behaviour, added to an existing test file." chk=n,n,n,y family=stale-test-pins-removed-text fix=drop the asserts that pin the removed wording (plan Task 2) first=A1 origin=new: the test still asserts removed text, so it fails against the live file
