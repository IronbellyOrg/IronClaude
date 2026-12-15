efd7db1e7ea0845ab1445925a8d9cba9c08b046b tree=480e33d22519fe04cad2f49e302aa41dcfed2e44
Earlier blocking findings: F1.1 resolved.
AC marks (reviewer): T7.AC1 met (select.md:17-32, rule 9 also covers the stale branch at selection.py:179); T7.AC2 met (20 words, vocabulary.json:197-220); T7.AC3 met (select.md:7-9, iteration_moves count 0).
F2.1 sev=note trigger=none ac=scope at=src/superclaude/skills/sc-iteration-plan-protocol/refs/select.md:18 anchor=src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/rulings.py:82-97 chk=n,n,n,n family=ruling-kinds fix=add that a ruling a later one corrects is ignored first=A2 origin=new: "the latest ruling" does not say that select reads only the rulings still in force (read_effective drops rows named in a later supersedes).
