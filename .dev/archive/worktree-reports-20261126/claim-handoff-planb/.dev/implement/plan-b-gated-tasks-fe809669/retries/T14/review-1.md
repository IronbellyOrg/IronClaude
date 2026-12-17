fbaf488bd19966f5cecd45ddca1e34d45455242c 261afa04d1dc70b03f5dd94466471dd66d47e3b1
T14.AC1: met tests/hooks/test_launch_level_guard_worker.py:248
T14.AC2: met src/superclaude/hooks/scripts/launch-level-guard.sh:474
T14.AC3: unmet src/superclaude/hooks/scripts/launch-level-guard.sh:479 (F1.1)
T14.AC4: met tests/hooks/test_launch_level_guard_worker.py:347
T14.AC5: met tests/hooks/test_launch_level_guard_l2_tokens.py:149
F1.1 sev=blocking trigger=B1 ac=T14.AC3 at=src/superclaude/hooks/scripts/launch-level-guard.sh:479-482 anchor="a bound worker running `orchestration send --to dispatch:<other worker>` and one addressed to `@all` are each blocked" chk=y,n,n,n family=address-rule-word-forms fix=ESCAPE when the command text holds a dollar sign, brace or backtick in the orchestration send or ask branch first=A1 origin=new: brace expansion, variable expansion and command substitution put a --to the guard never sees onto the real command line (--{to=dispatch:x,}, X=to then --$X, backtick echo)
