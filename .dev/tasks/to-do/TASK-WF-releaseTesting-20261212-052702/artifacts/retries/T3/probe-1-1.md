b53803fe798dd974e52e9170226d28e32c7cd3a3
family: worker-contract-classified-line
defect form: a line of an installed skill file that tests/skills/test_worker_contract.py classifies by its exact text was reworded
command: grep -n -F -e 'Project-field mutation' -e 'only place that writes to GitHub' src/superclaude/skills/sc-issue-protocol/SKILL.md tests/skills/test_worker_contract.py src/superclaude/skills/sc-issue-protocol/refs/prepare.md
before:
src/superclaude/skills/sc-issue-protocol/SKILL.md:92:- The orchestrator (this skill) is the only place that writes to GitHub or ClickUp: `gh issue edit <N> --repo <R> --add-assignee @me`, `gh issue edit <N> --repo <R> --
tests/skills/test_worker_contract.py:4162:        '- The orchestrator (this skill) is the only place that writes to GitHub or ClickUp: `gh issue edit <N> --repo <R> --add-assignee @me`, `gh issue edit <N> --repo <R> --ad
coupled sites: every table entry of test_worker_contract.py whose text starts with a line of sc-issue-protocol/SKILL.md or refs/prepare.md touched by this task
after: the table entry of tests/skills/test_worker_contract.py:4162 now equals src/superclaude/skills/sc-issue-protocol/SKILL.md:92 (same grep, one hit in each file, test_worker_contract passes)
