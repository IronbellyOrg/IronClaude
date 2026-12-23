ebc9ca92265b3e8f3a031d84fdfd2b33ddcff978 tree=d8a3ae8c537a8be055cca03f7b0a120e884acaaf

T13.AC1: met (`tests/vcs/test_stage_plan_bulky_evidence.py:74`, `tests/vcs/test_stage_plan_bulky_evidence.py:86`)
T13.AC2: met (`tests/vcs/test_stage_plan_bulky_evidence.py:111`)
T13.AC3: met (`src/superclaude/skills/sc-git-protocol/scripts/vcs_plan.py:1476-1484`, `tests/vcs/test_stage_plan_bulky_evidence.py:212`)
T13.AC4: met (`src/superclaude/skills/sc-git-protocol/SKILL.md:62`, `src/superclaude/skills/sc-git-protocol/refs/commit.md:35`, `tests/skills/test_git_protocol.py:308`)
T13.AC5: met (`src/superclaude/skills/sc-git-protocol/scripts/vcs_plan.py:1476-1481`, `tests/vcs/test_stage_plan_bulky_evidence.py:82`)
T13.AC6: met (`src/superclaude/skills/sc-git-protocol/scripts/vcs_plan.py:1476`, `tests/vcs/test_stage_plan.py:35`)
T13.AC7: met (`src/superclaude/skills/sc-git-protocol/scripts/vcs.py:449`)

F1.1 sev=blocking trigger=B2 ac=scope at=src/superclaude/skills/sc-git-protocol/SKILL.md:92 anchor=src/superclaude/skills/sc-git-protocol/scripts/vcs_plan.py:1061 chk=n,y,n,n family=refusal-token-catalog fix=add `bulky-evidence` to the plan-rules row of the refusal table in SKILL.md and copy the file to the plugin mirror first=A1 origin=new: The table of refusal names says "The helper and the refs use only these" (`SKILL.md:85`), but the planner can now refuse with `bulky-evidence`, which is not in the table.

F1.1 resolved
