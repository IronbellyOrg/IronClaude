7c2d8de09744d710429b63d69d1d453b8adecf61 0138afdded8df96202474e1ca01af8ac2eb084d2
F1.1 resolved
F1.2 resolved
T2.AC1 met tests/skills/test_issue_post_guards.py:468
T2.AC2 met .dev/tasks/to-do/TASK-WF-issueSummary-20261224-202441/artifacts/t2-red.log:13
T2.AC3 unmet tests/skills/test_issue_post_guards.py:496 (F2.1)
T2.AC4 met tests/skills/test_issue_post_guards.py:474
T2.AC5 met tests/skills/test_issue_post_guards.py:494
T2.AC6 met tests/skills/test_issue_post_guards.py:522
F2.1 sev=blocking trigger=B1 ac=T2.AC3 at=tests/skills/test_issue_post_guards.py:496 anchor="a value on a later line, both as a heading followed by a sentence and as a key with a nested block" chk=y,n,n,n family=vacuous-quiet-test fix=Change the nested-block input to an underscore-joined name with nothing after the colon, then an indented child key of four or more characters on the next line. first=A1 origin=late: the nested-block test has its brace on the same line as the name, so it passes without the same-line rule.
F2.2 sev=blocking trigger=B2,B4 ac=scope at=src/superclaude/skills/sc-issue-protocol/scripts/comment_scan.py:132 anchor="otherwise the run of non-space characters" chk=n,y,n,y family=value-reach fix=Let the first name in a run of non-space characters read the whole run, and keep the limit only for later names inside a run already read; correct the comment and add a long unquoted test. first=A1 origin=late: an unquoted value is cut at 500 characters, and an early comma then more than 500 letters then a digit reads as a list of names.
F2.3 sev=minor trigger=none ac=scope at=src/superclaude/skills/sc-issue-protocol/scripts/comment_scan.py:117 anchor=src/superclaude/skills/sc-issue-protocol/scripts/comment_scan.py:117 chk=n,n,n,n family=prefix-copy fix=Take only the one character before the name. first=A1 origin=late: the underscore test copies all the text before every name.
