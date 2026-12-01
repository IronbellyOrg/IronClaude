ab47cd6fcbb2bfaf3d603508ecc0f2b409daf2df 6e39555699183b4d9493d0a990689a8c8dbdab28
T12.AC1 met tests/skills/test_issue_estimate_filter.py:335
T12.AC2 met tests/skills/test_issue_estimate_filter.py:705-754
T12.AC3 met tests/skills/test_issue_estimate_filter.py:770-804
T12.AC4 met src/superclaude/skills/sc-issue-protocol/SKILL.md:36
F1.1 sev=blocking trigger=B4 ac=scope at=src/superclaude/skills/sc-issue-protocol/scripts/estimate_filter.py:114 anchor="always mask the body's `Effort Estimate (hours)` and `Complexity` lines; mask, line by line, any line that names ... hours" chk=amiss:n,false:n,harm:n,constraint:y family=mask-gaps fix=let _LEAD skip backticks and quotes and let the hours pattern take a qualifier word (man-, person-, working-) first=start origin=new: the label wrapped in backticks, quoted keys and qualified hours forms were not masked in the reviewer's probes.
