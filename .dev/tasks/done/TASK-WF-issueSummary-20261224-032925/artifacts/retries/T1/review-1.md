da345207abe6805747b51d175402367053affda6 a85505d701e46222e5e1413775fce696e316ffe3
T1.AC1 met tests/skills/test_issue_jev_forms.py:43, tests/skills/test_issue_jev_forms.py:57
T1.AC2 unmet tests/skills/test_issue_jev_forms.py:103, .dev/issues/1731/research/jevforms.py:78 (F1.1, F1.2)
T1.AC3 met .dev/issues/1731/research/jevforms.py:9
F1.1 sev=blocking trigger=B4 ac=T1.AC2 at=.dev/issues/1731/research/jevforms.py:78 anchor="taken after code fences and HTML comments are removed" chk=n,n,n,y family=code-fence-removal fix=remove fences that start on their own line, both backtick and tilde, ending at a matching fence or the end of the body; add a tilde case and a never-closed case first=A1 origin=new: only closed triple-backtick pairs are removed
F1.2 sev=blocking trigger=B1 ac=T1.AC2 at=tests/skills/test_issue_jev_forms.py:103 anchor="the texts of `F`" chk=y,n,n,n family=shorter-wording-coverage fix=assert every text of form F equals the task text first=A1 origin=new: the test checks 2 of 12 texts
