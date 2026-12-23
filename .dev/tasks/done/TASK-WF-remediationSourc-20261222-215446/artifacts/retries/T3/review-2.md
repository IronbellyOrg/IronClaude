f956b3ae21096ba1b3eaa67f6c741e3054bc4876 tree=4274027e14673ad3509c210fdb95a837eaa8744a
F1.1 resolved
F1.2 resolved
- T3.AC1: met. src/superclaude/cli/asks/decision_commands.py:1068-1082 replaces the gate with _relay_gate, and :1070 keeps the sole-open path. The test at tests/asks/test_decision_matching.py:2179 covers both layouts with 5 and 255 unrelated open asks.
- T3.AC2: met. src/superclaude/cli/asks/decision_match.py:315-363 and decision_commands.py:1058-1060 give the refusal logic; each detail has its own test (tests/asks/test_decision_matching.py:2224 to :2403).
- T3.AC3: met. decision_commands.py:988-991 raises not_owner_record; tests/asks/test_decision_matching.py:2476 covers the three paths.
- T3.AC4: met. decision_commands.py:1184-1187 merges _Stop.extra into the refusal output only; tests at test_decision_matching.py:2449, :2416, :2436 and :2179.
- T3.AC5: met. tests/asks/test_decision_matching.py:1119, :1269 and :1283 only add candidates checks.
- T3.AC6: met. tests/asks/test_decision_matching.py:2503-2541 covers the refused-then-clarified exchange; :2544 covers --withdraw and --corrects.
- T3.AC7: unmet, because of finding F2.1.
- T3.AC8: met. failing-first.log lines 716-796 show 26 failures, all AssertionError, none from imports.
- T3.AC9: met. decision_commands.py:1116-1124 leaves the command's arguments and options unchanged.
F2.1 sev=blocking trigger=B1 ac=T3.AC7 at=.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-215446/artifacts/t3-replay.log:7 anchor="shows the same sha256 of each live file's byte prefix (the size recorded at copy time) before and after" chk=y,n,n,n family=replay-copy-time-size fix=In t3-replay.log, record the live transcript's byte size at the moment each copy was made (forward and reverted separately). Then hash that prefix of the live transcript before and after the run, once per copy. covers="record each live file's byte size at copy time" first=A1 origin=late: The log gives only "size now: 105502452 bytes" at line 7 and one transcript prefix at line 214. The two transcript copies are different sizes on disk (forward 105401127 bytes, reverted 105421392 bytes) and hash differently, so the live file grew between the copies. One "size now" value is therefore not the copy-time size of both. Line 278 still says "(size at copy time)".
F2.1 resolved
