cfb6621d3deb3b5f7fe5944fb8f38942153d5272
reviewed-tree=51b98f68101873d0078bd8f198608a2991f38ba1 ref=r1-1
attempt=A1

AC marks: T6.AC1 met @src/superclaude/skills/sc-release-prep-protocol/SKILL.md:1-61; T6.AC2 met @SKILL.md:15,24-27; T6.AC3 met @SKILL.md:27; T6.AC4 unmet @Makefile:422-430 (F1.1)
F1.1 sev=blocking trigger=B1 ac=T6.AC4 at=Makefile:422-430 anchor="`make lint-architecture` passes with the new folder" chk=y,n,n,n family=missing-paired-command fix=add src/superclaude/commands/release-prep.md with an Activation section first=start origin=new: lint-architecture Check 2 needs the paired command file, which is the file of Task 7 (plan order: Task 7 depends on Task 6).
F1.1 resolved (r2-1)
