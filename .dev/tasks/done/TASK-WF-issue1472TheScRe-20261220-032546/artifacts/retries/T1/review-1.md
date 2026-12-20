start=497b95eb14ddd0125ca97c3d69aaa8bd1f7280e7 tree=49dd4fec54c8ecbe32976722777f43ea4d5daa62
T1.AC1 met /home/coder/workspaces/worktrees/IronClaude/issue-1472/src/superclaude/skills/sc-release-pipeline-protocol/SKILL.md:25
T1.AC2 unmet /home/coder/workspaces/worktrees/IronClaude/issue-1472/src/superclaude/skills/sc-release-pipeline-protocol/SKILL.md:56 F2.1
T1.AC3 met /home/coder/workspaces/worktrees/IronClaude/issue-1472/src/superclaude/skills/sc-release-pipeline-protocol/SKILL.md:27
T1.AC4 met /home/coder/workspaces/worktrees/IronClaude/issue-1472/src/superclaude/skills/sc-release-pipeline-protocol/SKILL.md:50
T1.AC5 unmet /home/coder/workspaces/worktrees/IronClaude/issue-1472/src/superclaude/skills/sc-release-pipeline-protocol/SKILL.md:63 F5.1 F5.2
T1.AC6 met /home/coder/workspaces/worktrees/IronClaude/issue-1472/src/superclaude/skills/sc-release-pipeline-protocol/templates/result.md:5

F2.1 sev=blocking trigger=B2 ac=T1.AC2 at=/home/coder/workspaces/worktrees/IronClaude/issue-1472/src/superclaude/skills/sc-release-pipeline-protocol/SKILL.md:56 anchor=/home/coder/workspaces/worktrees/IronClaude/issue-1472/src/superclaude/skills/sc-release-testing-protocol/SKILL.md:104 chk=n,y,n,n family=stage-ownership fix=Say testing reports the template build and a person activates it and updates the workspace, without adding a stop first=A1 origin=new: The pipeline assigns workspace updates to testing, but testing explicitly does neither activation nor workspace updates.
F5.1 sev=blocking trigger=B1 ac=T1.AC5 at=/home/coder/workspaces/worktrees/IronClaude/issue-1472/src/superclaude/skills/sc-release-pipeline-protocol/SKILL.md:63 anchor="Stop on a failed workflow, or when this session's dispatched run (not the daily scheduled run) has ended and no merged or open request matches (read merged first), with one line naming the run link." chk=y,n,n,n family=pin-run-recovery fix=Apply the same terminal checks to recovered and newly dispatched manual runs, naming the run link on failure or a missing request first=A1 origin=new: If the manual run ended while the session was closed and left no request, it is not outstanding and is not a new dispatch. Neither step gives that restart a terminal action. The failure stop also does not require the run link.
F5.2 sev=blocking trigger=B1 ac=T1.AC5 at=/home/coder/workspaces/worktrees/IronClaude/issue-1472/src/superclaude/skills/sc-release-pipeline-protocol/SKILL.md:62 anchor="A Coder pin already equal to the released head is done." chk=y,n,n,n family=pin-already-current fix=Check the current pin before stopping on a historical closed-only match first=A1 origin=new: A closed request stops the restart before it checks whether Coder already has the released commit.
F2.1 resolved
F5.1 resolved
F5.2 resolved
