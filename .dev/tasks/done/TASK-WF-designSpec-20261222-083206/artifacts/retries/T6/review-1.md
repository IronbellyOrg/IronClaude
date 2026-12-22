060ea0a1c5525ad8ff8c6ce2942a6300d492ab8b
reviewed tree: 781461d3f0b7e3d0a743b424c68de356e6bf5bfd (review r1-1, attempt 1)
T6.AC1: met (refs/create.md:134, :123, :124, :128, :137)
T6.AC2: met (refs/create.md:88, :90, :134, :137)
T6.AC3: met on the evidence (artifacts/t6-pass.log:1-2)
T6.AC4: met on the evidence (artifacts/t6-pass.log:3-13)
T6.AC5: met on the evidence (artifacts/line-count.md, artifacts/t6-pass.log:4)
T6.AC6: met (artifacts/t6-fails-before.log, tests/skills/test_issue_protocol.py:3255)
T6.AC7: met (refs/create.md:137)
F1.1 sev=blocking trigger=B4 ac=T6.AC1 at=src/superclaude/skills/sc-issue-protocol/refs/create.md:124 anchor="In every printed line `<path>` is the absolute path of the split file" chk=amiss=n,false=n,harm=n,constraint=y family=printed-path fix=add "with `<path>` the absolute path of the split file" to the new lines at create.md:124 and create.md:128 (new lines only) covers="In every printed line `<path>` is the absolute path of the split file, because the line is run in another checkout where a relative path does not exist" first=A1 origin=new: the two stop-branch print lines name `<path>` with no statement that it is absolute; only step 8 defines it.
