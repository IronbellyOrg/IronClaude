start=497b95eb14ddd0125ca97c3d69aaa8bd1f7280e7 tree=cf45f5b66971890419e6c0187a84a8d190529a38
F2.1 resolved
F5.1 resolved
F5.2 resolved
F5.3 resolved

T1.AC1 met /home/coder/workspaces/worktrees/IronClaude/issue-1472/src/superclaude/skills/sc-release-pipeline-protocol/SKILL.md:25
T1.AC2 met /home/coder/workspaces/worktrees/IronClaude/issue-1472/src/superclaude/skills/sc-release-pipeline-protocol/SKILL.md:9,15-21,56
T1.AC3 met /home/coder/workspaces/worktrees/IronClaude/issue-1472/src/superclaude/skills/sc-release-pipeline-protocol/SKILL.md:25-44
T1.AC4 met /home/coder/workspaces/worktrees/IronClaude/issue-1472/src/superclaude/skills/sc-release-pipeline-protocol/SKILL.md:48-52
T1.AC5 unmet F5.4 /home/coder/workspaces/worktrees/IronClaude/issue-1472/src/superclaude/skills/sc-release-pipeline-protocol/SKILL.md:62
T1.AC6 met /home/coder/workspaces/worktrees/IronClaude/issue-1472/src/superclaude/skills/sc-release-pipeline-protocol/templates/result.md:5-21 /home/coder/workspaces/worktrees/IronClaude/issue-1472/src/superclaude/skills/sc-release-pipeline-protocol/SKILL.md:69

F5.4 sev=blocking trigger=B1 ac=T1.AC5 at=/home/coder/workspaces/worktrees/IronClaude/issue-1472/src/superclaude/skills/sc-release-pipeline-protocol/SKILL.md:62 anchor="Stop on a failed workflow, or when this session's dispatched run (not the daily scheduled run) has ended and no merged or open request matches (read merged first), with one line naming the run link." chk=y,n,n,n family=pin-run-recovery fix=For a closed-only match with an outstanding pin, check for a finished manual run before stopping and name its link alongside the closed request. Never dispatch again first=A3 origin=new: On restart, if the manual run finished and its request was closed without merging, step 1 stops before step 2 can recover the run link. Neither a merged nor an open request matches, so the required link is missing.
F5.4 resolved
