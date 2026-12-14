b569293116e6fd7d32406a70a843fb5707fd7ded tree=fb7d607952f766809cc2326989d07524549142c0
F1.1 resolved
F1.2 resolved
T7.AC1 met src/superclaude/skills/sc-implement-protocol/refs/unattended.md:1
T7.AC2 met plugins/superclaude/skills/sc-implement-protocol/refs/unattended.md:127
T7.AC3 met src/superclaude/skills/sc-implement-protocol/refs/unattended.md:1
T7.AC4 met src/superclaude/skills/sc-implement-protocol/refs/unattended.md:146
F2.1 sev=blocking trigger=B2 ac=scope at=src/superclaude/skills/sc-implement-protocol/refs/unattended.md:142 anchor=src/superclaude/commands/implement.md:110 chk=n,y,n,n family=nested-result fix=Make the two files agree: add the Nested invocations clause of the command's Unattended mode section to the replaced clauses of section 9 of refs/unattended.md, or change implement.md:110 to say a blocked, failed or missing impact contract counts as graph:absent instead of is read by the nested-result rule covers="a nested `blocked`, `failed` or missing contract counts as `graph:absent`" first=start origin=inherited: the reference says the impact call is the one nested call exempt from the nested-result stop, but the command file still says each nested contract is read by the nested-result rule of WORKER-CONTRACT.md, which stops the caller on a nested blocked.
F2.1 resolved
