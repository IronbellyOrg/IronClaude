start=497b95eb14ddd0125ca97c3d69aaa8bd1f7280e7 tree=5e330f654b50ea6654ef2aec50af45a649ce1fe0
F2.1 resolved
F5.1 resolved
F5.2 resolved
T1.AC1 met /home/coder/workspaces/worktrees/IronClaude/issue-1472/src/superclaude/skills/sc-release-pipeline-protocol/SKILL.md:25
T1.AC2 met /home/coder/workspaces/worktrees/IronClaude/issue-1472/src/superclaude/skills/sc-release-pipeline-protocol/SKILL.md:56
T1.AC3 met /home/coder/workspaces/worktrees/IronClaude/issue-1472/src/superclaude/skills/sc-release-pipeline-protocol/SKILL.md:27
T1.AC4 met /home/coder/workspaces/worktrees/IronClaude/issue-1472/src/superclaude/skills/sc-release-pipeline-protocol/SKILL.md:50
T1.AC5 unmet /home/coder/workspaces/worktrees/IronClaude/issue-1472/src/superclaude/skills/sc-release-pipeline-protocol/SKILL.md:62 F5.3
T1.AC6 met /home/coder/workspaces/worktrees/IronClaude/issue-1472/src/superclaude/skills/sc-release-pipeline-protocol/templates/result.md:5
F5.3 sev=blocking trigger=B1 ac=T1.AC5 at=/home/coder/workspaces/worktrees/IronClaude/issue-1472/src/superclaude/skills/sc-release-pipeline-protocol/SKILL.md:62 anchor="Stop on a failed workflow, or when this session's dispatched run (not the daily scheduled run) has ended and no merged or open request matches (read merged first), with one line naming the run link." chk=y,n,n,n family=pin-run-recovery fix=Before waiting on an existing open request, reconcile any matching manual run without dispatching again and stop with its link if it failed first=A2 origin=fix-induced: On restart, an open request jumps directly to step 4. If the manual workflow opened that request and then failed, the pipeline skips the run check and asks the person to merge instead of reporting the failure.
F5.3 resolved
