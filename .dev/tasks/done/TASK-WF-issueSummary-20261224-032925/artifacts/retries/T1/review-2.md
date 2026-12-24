da345207abe6805747b51d175402367053affda6 1dda6d86067eb7d58f39f9fad07a5ec83ffeb468
T1.AC1 met tests/skills/test_issue_jev_forms.py:43-67
T1.AC2 met tests/skills/test_issue_jev_forms.py:75-183
T1.AC3 met .dev/issues/1731/research/jevforms.py:9-33
F2.1 sev=blocking trigger=B4 ac=scope at=.dev/issues/1731/research/jevforms.py:90 anchor="taken after code fences and HTML comments are removed" chk=n,n,n,y family=code-fence-removal fix=let the opening fence follow a list marker, do not treat a backtick line with another backtick after the opening run as a fence, and add one test case for each first=A2 origin=fix-induced: a fence opened after a list marker is not seen, and a line starting with inline triple backticks is read as an opening fence
F1.1 resolved
F1.2 resolved
F1.1 resolved
F1.2 resolved
F2.1 resolved
