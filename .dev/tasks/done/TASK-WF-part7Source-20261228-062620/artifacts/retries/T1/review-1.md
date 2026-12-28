1d18cff694a78f861a25d10abf39d39c9bc67b6d tree=fa81491a89a31975e3d1d72f953c76588cfc2910
AC marks (reviewer): T1.AC1 to T1.AC6 met; citations: artifacts/t1-test.md:499, artifacts/t1-test-2.md:8, tests/pr_submit/test_static_grep.py:1915, tests/skills/test_worker_contract.py:3300, src/superclaude/skills/sc-pr-submit-protocol/SKILL.md:373, SKILL.md:489.

F1.1 sev=blocking trigger=B4 ac=scope at=tests/pr_submit/test_static_grep.py:1816 anchor="the new forms are present and the old ones absent" chk=n,n,n,y family=missing-presence-test fix=Test that the conflicted-path block has the check, the read and the script call; use the scripts/collect branch. covers="the new forms are present" first=A1 origin=new: No test checks that the new conflicted-path command is present.
