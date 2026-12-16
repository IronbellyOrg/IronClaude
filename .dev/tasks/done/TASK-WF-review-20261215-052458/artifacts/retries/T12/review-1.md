70944aa28d9548463a180a79f514482ee6387a7f tree=e1503836d67d7dcd36122d3b99544bd670fde1a6
T12.AC1 met see the review of the first pass
T12.AC2 met see the review of the first pass
T12.AC3 met see the review of the first pass
F1.1 sev=blocking trigger=B2 ac=scope at=src/superclaude/skills/sc-release-testing-protocol/SKILL.md:64 anchor="make the private working folder with `WORK=$(mktemp -d)`" chk=n,y,n,n family=wave0-private-folder fix=tell the session to print the folder path and use it in full in later steps, because a shell variable does not last between commands first=start origin=new: the text never says to print the path, and $WORK is empty in a later command, so $WORK/evidence.md would resolve to /evidence.md
