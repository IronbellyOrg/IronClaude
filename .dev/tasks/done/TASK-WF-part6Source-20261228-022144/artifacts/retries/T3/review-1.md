65b0b62517164331ad305d3eeb5f9c5a134800f1 5991ff9554b8acf5e992160b68e7bd8f1382a5a2
T3.AC1 met tests/pr_submit/test_static_grep.py:1684
T3.AC2 met tests/pr_submit/test_static_grep.py:1715
T3.AC3 met tests/pr_submit/test_pr_open_check.py:31
T3.AC4 met src/superclaude/skills/sc-pr-submit-protocol/SKILL.md:359
T3.AC5 met tests/pr_submit/test_static_grep.py:1745
T3.AC6 met tests/skills/test_worker_contract.py:4178
T3.AC7 met src/superclaude/skills/sc-pr-submit-protocol/SKILL.md:363
F1.1 sev=blocking trigger=B4 ac=scope at=tests/pr_submit/test_static_grep.py:1658 anchor="a document that passes the repository without the Repository lines sentence" chk=n,n,n,y family=repo-sentence-scan fix=require the sentence about naming the repository first=A1 origin=new: the folder sentence also satisfies the pattern.
F1.2 sev=blocking trigger=B4 ac=scope at=src/superclaude/skills/sc-pr-submit-protocol/refs/conflict-mechanical.md:337 anchor="A command printed for a person to run carries the checked name written out as `<checked-owner/name>`, never a variable." chk=n,n,n,y family=printed-command-variable fix=write the checked name out first=A1 origin=new: a printed command holds a variable.
F1.3 sev=blocking trigger=B4 ac=scope at=src/superclaude/skills/sc-pr-submit-protocol/refs/conflict-mechanical.md:159 anchor="A command printed for a person to run carries the checked name written out as `<checked-owner/name>`, never a variable." chk=n,n,n,y family=printed-command-variable fix=write the checked name out and let the scan accept that form first=A1 origin=new: a named command holds a variable.
F1.4 sev=blocking trigger=B4 ac=scope at=tests/pr_submit/test_static_grep.py:1455 anchor="No guard, check or halt is weakened; every existing failure reason stays." chk=n,n,n,y family=worktree-excuse fix=remove the folder excuse and mark the span first=A1 origin=new: the folder variable counts as read anywhere in the document.
