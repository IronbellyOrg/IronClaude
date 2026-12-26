start=531d5292976e6b389fd9aad45b58660c8d022d3e tree=b711702a27acf1dbe983225ac11c7d79ca37dce4 review=r1-1
T2.AC1: met, .dev/tasks/to-do/TASK-WF-subIssue1810OfIs-20261225-065906/artifacts/t2-fail.log:61
T2.AC2: met, .dev/tasks/to-do/TASK-WF-subIssue1810OfIs-20261225-065906/artifacts/t2-pass.log:5
T2.AC3: met, src/superclaude/cli/swarm/preflight.py:1347
T2.AC4: met, src/superclaude/cli/swarm/commands.py:1077
T2.AC5: met, src/superclaude/cli/swarm/commands.py:1996
T2.AC6: met, src/superclaude/cli/swarm/commands.py:1058
F1.1 sev=blocking trigger=B2 ac=scope at=tests/swarm/test_prompt_injection_neutralization.py:770 anchor=tests/swarm/test_prompt_injection_neutralization.py:502 chk=n,y,n,n family=test-docstring-claim fix=Reword the docstring at lines 769-770 to say that this test checks the run path with `_neutralize_bypass` replaced by name, and drop "so the mutation test above also covers this path" first=A1 origin=new: The docstring says the older mutation test also covers the run path, but that test (lines 483-511) only calls `wrap_target_with_delimiters` at line 502 and never calls `_assemble_inline_prompt`. This is a wording fault in a test comment only: the new test itself covers the run path, and no code, AC or log depends on the sentence.
