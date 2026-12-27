83ce48ba58114faf07a9e17b0467d01c69280320 tree=none
T1.AC1 unmet (F1.1) .dev/eval-workspaces/exp-proof-checks/hook_replay/commands.py:17
T1.AC2 met .dev/eval-workspaces/exp-proof-checks/hook_replay/commands.py:44
T1.AC3 met .dev/eval-workspaces/exp-proof-checks/tests/test_hook_commands.py:69
T1.AC4 met .dev/eval-workspaces/exp-proof-checks/hook_replay/commands.py:52-55
F1.1 sev=blocking trigger=B1 ac=T1.AC1 at=.dev/eval-workspaces/exp-proof-checks/hook_replay/commands.py:17 anchor="a command naming the guarded program is taken however many ordinary ones there are" chk=y,n,n,n family=fence-length fix=match an opening fence of three or more backticks and close on the same run first=A1 origin=unknown: shell blocks opened with four backticks are never read (docs/testing/v6.4.0/user/D14-review-cli.md:255 and :298).
