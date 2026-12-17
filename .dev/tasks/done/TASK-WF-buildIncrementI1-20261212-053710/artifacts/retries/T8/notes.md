895f5df52fb0205f23c9328c0459560833ca0020
A1 r1-1 F1.2 medium src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/intake.py:137 ac=scope n,n,n,n consumer-unknown: a 404 on orgs/<org>/issue-fields gives an empty field list, so every watched repository is only marked not watcher-ready
A1 r1-1 F1.3 note src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/state.py:759 ac=scope n,n,n,n the plan hash covers config keys only up to wave 10 and drops config-change rows (needed so a clickup_skill change marks wave 13 only)
A1 r1-1 F1.4 note src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/intake.py:340 ac=scope n,n,n,n unwatched repositories record approver rule not-applicable, outside the yes/no/unknown set
A2 r2-1 F2.1 medium src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py:388 ac=T8.AC1 n,n,n,n consumer-unknown: the branch-role wait prints no E-ITER-ROLE-UNRESOLVED code
A2 r2-1 F2.2 medium src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/intake.py:433 ac=scope n,n,n,n a formatting-only edit of the team file cannot be taken in: plain intake refuses it and --amend finds no changed key and copies nothing
A2 r2-1 F2.3 medium src/superclaude/skills/sc-iteration-plan-protocol/data/vocabulary.json:425 ac=scope n,n,n,n consumer-unknown: the identity file path is an assumption, UNVERIFIED in the requirements
A2 r2-1 F2.4 note src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/intake.py:323 ac=T8.AC1 n,n,n,n approver_rules list in vocabulary.json is never read
A2 r2-1 F2.5 note src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/intake.py:5 ac=scope n,n,n,n docstring names rewrite_run (does not exist) and says two things wait; rulings.py docstring ignores config-change rows
A2 r2-1 F2.6 note tests/skills/iteration_plan/test_intake.py:163 ac=T8.AC3 n,n,n,n test name says files carry no login but facts.json holds the writer login by design
A2 r2-1 F2.7 note src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/intake.py:346 ac=scope n,n,n,n facts.json has one read_at, not a source and time per fact
A2 r2-1 F2.8 note src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py:338 ac=scope n,n,n,n --session-model and the ANTHROPIC_MODEL fallback are extra
