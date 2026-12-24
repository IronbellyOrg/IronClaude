23a60d44b7ebeab849ad14ef5ab2ad7cbf62e437 330c90a0382461887b6f8a1905f150b587460e67
T1.AC1 met tests/skills/test_issue_post_guards.py:384
T1.AC2 met tests/skills/test_issue_post_guards.py:402
T1.AC3 met .dev/tasks/to-do/TASK-WF-issueSummary-20261224-202441/artifacts/t1-red.log:36
T1.AC4 met tests/skills/test_issue_post_guards.py:424
T1.AC5 met src/superclaude/skills/sc-issue-protocol/scripts/comment_scan.py:123
T1.AC6 met src/superclaude/skills/sc-issue-protocol/scripts/comment_scan.py:106
F1.1 sev=blocking trigger=B4 ac=scope at=src/superclaude/skills/sc-issue-protocol/scripts/comment_scan.py:72 anchor="any other digit or symbol means it is not a name" chk=n,n,n,y family=list-rule-extra-marks fix=Strip the asterisk only from the outer edges of the whole value, not from each part; add a catching test with an asterisk beside the inner comma. first=A1 origin=new: an asterisk is stripped from every part, so letters with an asterisk beside the comma read as a list and are not reported.
F1.2 sev=minor trigger=none ac=T1.AC4 at=src/superclaude/skills/sc-issue-protocol/scripts/comment_scan.py:71 anchor=src/superclaude/skills/sc-issue-protocol/scripts/comment_scan.py:71 chk=n,n,n,n family=list-rule-word-split fix=Split on "and" and "or" only when not joined to a word by a hyphen or dot; add a quiet test. first=A1 origin=new: the word split also cuts inside hyphenated names, so a list holding such a name is reported.
