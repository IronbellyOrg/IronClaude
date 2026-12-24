7c2d8de09744d710429b63d69d1d453b8adecf61 25f0017f12ff12ab25dd59895bc538624ba9bbca
T2.AC1 unmet src/superclaude/skills/sc-issue-protocol/scripts/comment_scan.py:118 (F1.1)
T2.AC2 met .dev/tasks/to-do/TASK-WF-issueSummary-20261224-202441/artifacts/t2-red.log:1-10
T2.AC3 met tests/skills/test_issue_post_guards.py:481-516
T2.AC4 met tests/skills/test_issue_post_guards.py:474
T2.AC5 met tests/skills/test_issue_post_guards.py:484-503
T2.AC6 met tests/skills/test_issue_post_guards.py:396-524
F1.1 sev=blocking trigger=B1,B4 ac=T2.AC1 at=src/superclaude/skills/sc-issue-protocol/scripts/comment_scan.py:118 anchor="for a quoted name before a colon" chk=y,n,n,y family=quoted-key-own-quote fix=Read the quote marks up to named.end() after the joiner matches, drop the own-quote special case, add catching tests with prefixed quoted keys. covers="a quoted name's own quotes do not count" first=A1 origin=new: a prefixed quoted key (db_password) leaves its opening quote counted as open, so a value starting with a space or punctuation is skipped.
F1.2 sev=blocking trigger=B4 ac=scope at=src/superclaude/skills/sc-issue-protocol/scripts/comment_scan.py:129 anchor="after a double or single quote, the text up to the next same mark on the same line" chk=n,n,n,y family=value-reach fix=Do not cut a quoted value short of its closing mark; add a test with a long quoted value that has an early space. first=A1 origin=new: a quoted value longer than 500 characters with an early space or comma falls back to the unquoted reading and is missed.
