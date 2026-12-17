fbaf488bd19966f5cecd45ddca1e34d45455242c 4bd296f4bc5fd7078f863045ee19beae0d095348
F1.1 resolved
F2.1 resolved
F2.2 resolved
T14.AC1: met tests/hooks/test_launch_level_guard_worker.py:345-350
T14.AC2: unmet (reviewer listed F3.1; parent attaches F3.1 to T14.AC3 only) tests/hooks/test_launch_level_guard_worker.py:484-487
T14.AC3: unmet src/superclaude/hooks/scripts/launch-level-guard.sh:455-476 (F3.1)
T14.AC4: met tests/hooks/test_launch_level_guard_worker.py:490-498
T14.AC5: met src/superclaude/hooks/scripts/launch-level-guard.sh:1
F3.1 sev=blocking trigger=B1 ac=T14.AC3 at=src/superclaude/hooks/scripts/launch-level-guard.sh:455-476 anchor="a bound worker running `orchestration send --to dispatch:<other worker>` and one addressed to `@all` are each blocked" chk=y,n,n,n family=orca-verb-parse fix=do not take the verb from the first two non-dash words when a flag may consume the next word; treat the call as send/ask or ESCAPE unless the raw command is the plain orca verb form first=A3 origin=new: the word loop skips every dash word and takes the first two remaining words as verb and subverb, so orca --foo status orchestration send --to dispatch:x is read as status and allowed; orca --foo status orchestration dispatch x and orca --foo status worktree create were also allowed
