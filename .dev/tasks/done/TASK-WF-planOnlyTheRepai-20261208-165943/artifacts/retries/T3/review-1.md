start=9406790b0e6e0862ed105c5f6d0d4daf008e1efa tree=143a5bc36e3a2e95fe0fdc057f53637a89c6a3c2
T3.AC1 met tests/swarm/test_e2e_user_guide.py:134-200,tests/swarm/test_resume_context.py:733-843
T3.AC2 met tests/swarm/test_resume_context.py:773-806,tests/swarm/test_resume_context.py:822-843
T3.AC3 met tests/swarm/test_e2e_user_guide.py:145-194,tests/swarm/test_resume_context.py:797-837
T3.AC4 met tests/swarm/test_resume_context.py:846-904
T3.AC5 unmet F3.1 tests/swarm/test_resume_context.py:89-134,tests/swarm/test_resume_context.py:786-790,tests/swarm/test_resume_context.py:821-830
F3.1 sev=blocking trigger=B1 ac=T3.AC5 at=artifacts/reference-availability.log:2 anchor="Save commands, results, boundary observations and the per-field availability matrix in ./artifacts/reference-availability.log" chk=y,n,n,n family=required-evidence-location fix=Append the retained boundary observations and per-field availability matrix to reference-availability.log, keeping the existing snapshots and separate JSON evidence intact. first=A1 origin=new: The entire log contains only its heading, the test command, aggregate results and a restoration/lint note. Boundary observations and the availability matrix are saved separately, not in the AC's expressly named log; the log does not even identify those separate evidence files. This is an evidence-packaging omission, not a failure of the covered CLI behavior.
F3.1 resolved
