2768e1e6b58a4c5c6c03ec18616f8cdf5396ee87 05eff9912a43cc2450b4a5fc4d44a6f80585a469
T6.AC1 met T6.AC1@src/superclaude/skills/sc-issue-protocol/scripts/precedent_lookup.py:239
T6.AC2 met T6.AC2@tests/skills/test_issue_precedent.py:141
T6.AC3 unmet T6.AC3@src/superclaude/skills/sc-issue-protocol/scripts/precedent_lookup.py:171 findings=F1.1
T6.AC4 unmet T6.AC4@src/superclaude/skills/sc-issue-protocol/scripts/precedent_lookup.py:342 findings=F1.2
F1.1 sev=blocking trigger=B2 ac=T6.AC3 at=src/superclaude/skills/sc-issue-protocol/scripts/precedent_lookup.py:171 anchor=src/superclaude/skills/sc-issue-protocol/scripts/precedent_lookup.py:136 chk=amiss=n,false=y,harm=n,constraint=n family=regex-dollar-anchor fix=Use fullmatch for every pattern and add trailing-newline fixtures first=A1 origin=new: A path or value with a trailing newline passes the patterns that end in a dollar sign.
F1.2 sev=blocking trigger=B2 ac=T6.AC4 at=src/superclaude/skills/sc-issue-protocol/scripts/precedent_lookup.py:342 anchor=src/superclaude/skills/sc-issue-protocol/scripts/precedent_lookup.py:334 chk=amiss=n,false=y,harm=n,constraint=n family=gh-write-gate-gaps fix=Allow only an explicit list of read flags and refuse every other flag first=A1 origin=new: Forms with the value attached (-ftitle=x, --raw-field=x, --input=file) pass the read-only gate.
