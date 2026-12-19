9347f4ccdb5fe25fb092f423fd9ee5449e8431f4
superseded A1 r1-1 F1.2 note src/superclaude/cli/asks/decision_commands.py:442 ac=T20.AC4 n,n,n,n _owner_record opens the transcript with O_NOFOLLOW but not O_NONBLOCK, so a named pipe given as the transcript path would block the command before the regular-file check
superseded A1 r1-1 F1.3 note src/superclaude/cli/asks/decision_commands.py:611 ac=T20.AC1 n,n,n,n the ledger read and the append are not under one lock; the writer's event_id check keeps a retry safe and no criterion covers two concurrent answers
A3 r3-1 F3.1 note src/superclaude/cli/asks/decision_commands.py:705 ac=T20.AC5 n,n,n,n the exit-3 lock-timeout path is covered only by patching the append result; no test makes a real lock race
