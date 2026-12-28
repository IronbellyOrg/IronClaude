argv: grep -E 't7scratch|exit=|^error' /tmp/r1442-t7/stepC.log
exit code: 0
result: fail
complete: yes
summary: kind=command kept=33 of=33 truncated=no
raw: .dev/evidence/TASK-WF-part02Regen-20261227-140533/t7-stepC-20261228T084213Z-c6fd7751.log sha256=c6fd7751d0f333c5a70aaebc93cd276e70d0bbf05a3b18f29c2350031094a4bf bytes=2034 lines=33 redactions=0
@@ raw 1-33 sha256=c6fd7751d0f333c5a70aaebc93cd276e70d0bbf05a3b18f29c2350031094a4bf
| t7scratch | t7scratch | integration | yes | n/a | n/a | 0.0 | 1.2 GB | needed | kept | main checkout |
| t7scratch | t7-asis | coder/t7-asis | yes | n/a | n/a | 0.0 | 300.7 MB | none needed | kept | not our repo |
| t7scratch | t7-holding | coder/t7-holding | yes | n/a | n/a | 0.0 | 849.6 MB | needed | kept | not our repo |
| t7scratch | t7-unsaved | coder/t7-unsaved | yes | n/a | n/a | 0.0 | 1.4 GB | needed | kept | not our repo |
.dev: t7scratch/t7scratch: unsaved work
.dev: t7scratch/t7-asis: not fetched, empty
.dev: t7scratch/t7-holding: holding files
.dev: t7scratch/t7-unsaved: unsaved work
exit=0
$ worktree_cleanup.py archive /home/coder/workspaces/worktrees/t7scratch/t7-asis
error: cannot archive: not our repo
| t7scratch | t7-asis | coder/t7-asis | yes | n/a | n/a | 0.0 | 300.7 MB | none needed | kept | not our repo |
exit=64
$ worktree_cleanup.py archive /home/coder/workspaces/worktrees/t7scratch/t7-holding
error: cannot archive: not our repo
| t7scratch | t7-holding | coder/t7-holding | yes | n/a | n/a | 0.0 | 849.6 MB | needed | kept | not our repo |
exit=64
$ worktree_cleanup.py archive /home/coder/workspaces/worktrees/t7scratch/t7-unsaved
error: cannot archive: not our repo
| t7scratch | t7-unsaved | coder/t7-unsaved | yes | n/a | n/a | 0.0 | 1.4 GB | needed | kept | not our repo |
exit=64
$ worktree_cleanup.py retire /home/coder/workspaces/worktrees/t7scratch/t7-asis
error: not removable: not our repo
| t7scratch | t7-asis | coder/t7-asis | yes | n/a | n/a | 0.0 | 300.7 MB | none needed | kept | not our repo |
exit=64
$ worktree_cleanup.py retire /home/coder/workspaces/worktrees/t7scratch/t7-holding
error: not removable: not our repo
| t7scratch | t7-holding | coder/t7-holding | yes | n/a | n/a | 0.0 | 849.6 MB | needed | kept | not our repo |
exit=64
$ worktree_cleanup.py retire /home/coder/workspaces/worktrees/t7scratch/t7-unsaved
error: not removable: not our repo
| t7scratch | t7-unsaved | coder/t7-unsaved | yes | n/a | n/a | 0.0 | 1.4 GB | needed | kept | not our repo |
exit=64
