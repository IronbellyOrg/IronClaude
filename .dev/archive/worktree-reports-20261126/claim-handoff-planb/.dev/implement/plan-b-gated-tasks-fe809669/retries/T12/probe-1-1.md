3759dffe10745a13b4159eaf774d30d3e3b84c5f
family handoff-recovery (from F1.1, review r1-1)
defect form: the handoff paragraph says that on a reserved adoption row the coordinator reuses the worktree and then runs worker-start, but the adoption helper refuses a second start for a reserved row (uncertain-launch, never start again).
command: git grep -n -F -e "and then runs `worker-start`" -- src/superclaude/commands/issue.md src/superclaude/skills/sc-issue-protocol/SKILL.md src/superclaude/skills/sc-issue-protocol/refs/claim.md tests/skills/test_issue_protocol.py
before:
src/superclaude/commands/issue.md:82:Coordinator handoff for
src/superclaude/skills/sc-issue-protocol/SKILL.md:138:Coordi
src/superclaude/skills/sc-issue-protocol/refs/claim.md:95:Co
coupled sites: the three paragraph copies and the test needles 'adoption row still reserved' and 'reuses the worktree through the script's reuse lookup' in tests/skills/test_issue_protocol.py
