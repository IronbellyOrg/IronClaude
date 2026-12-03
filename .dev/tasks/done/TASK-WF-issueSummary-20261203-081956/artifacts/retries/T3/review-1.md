4244c301de410fdac58975a011d144e933ff0f18 tree=21b0bea799ada00996e29061619b45a568f1a72a
T3.AC1 unmet F3.1 tests/skills/test_coordinator_guide_load.py:85-131 (six scenarios present; line 90 compares after stripping trailing newlines)
T3.AC2 met tests/skills/test_coordinator_guide_load.py:71-75
F3.1 sev=blocking trigger=B1 ac=T3.AC1 at=tests/skills/test_coordinator_guide_load.py:90 anchor="a nonempty guide passes through unchanged (exit 0)" chk=y,n,n,y family=unchanged-output-assertion fix=Compare result.stdout directly with the complete fake output, including its final newline covers="a nonempty guide passes through unchanged (exit 0)" first=A1 origin=new: Stripping trailing newlines lets the success check pass when the loader changes the guide's output.
