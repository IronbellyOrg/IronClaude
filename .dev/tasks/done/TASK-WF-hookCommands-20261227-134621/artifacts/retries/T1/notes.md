83ce48ba58114faf07a9e17b0467d01c69280320
A1 r1-1 F1.2 note .dev/eval-workspaces/exp-proof-checks/hook_replay/commands.py:76 ac=T1.AC1 n,n,n,n the hand-added `orca skills get orchestration` is also an allowed-test command and is kept as named, not excluded.
A1 r1-1 F1.3 minor .dev/eval-workspaces/exp-proof-checks/tests/test_hook_commands.py:50 ac=T1.AC1 n,n,n,n the guard test does not have more than 40 ordinary commands.
A1 r1-1 F1.4 minor .dev/eval-workspaces/exp-proof-checks/hook_replay/commands.py:93 ac=scope n,n,n,n variants of multi-line allowed commands can be malformed.
A1 r1-1 F1.5 note .dev/eval-workspaces/exp-proof-checks/rules/hook_replay.json:24 ac=scope n,n,n,n the job-identity test file has no `ALLOWED` table, so that hook gets no variants.
A2 r2-1 F2.1 note .dev/eval-workspaces/exp-proof-checks/hook_replay/commands.py:76 ac=T1.AC1 n,n,n,n the added command wins over the excluded rule for `orca skills get orchestration`.
A2 r2-1 F2.2 note .dev/eval-workspaces/exp-proof-checks/rules/hook_replay.json:24 ac=T1.AC1 n,n,n,n the job-identity table name matches no table, so it changes no output.
