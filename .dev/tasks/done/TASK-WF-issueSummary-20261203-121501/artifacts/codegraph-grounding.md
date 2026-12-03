# Codegraph grounding

## Run state

- index_state: not fresh (codegraph_status: changes since index unknown, 12619 references pending from an interrupted index run)
- checked_at: 2026-12-03T12:15Z
- worktree_root: this worktree (issue-784)
- projectPath: this worktree
- access mode: Grep, Glob and Read floor
- token: graph:stale

## Resolved symbols

- src/superclaude/skills/sc-coordinator-protocol/SKILL.md (Wave 0 and Wave 1 only on origin/integration; read)
- src/superclaude/skills/sc-closeout-protocol/templates/result.md (closeout YAML block; read)
- tests/skills/test_coordinator_startup_contract.py (static checks over the skill directory; read head)
- tests/skills/test_closeout_protocol.py (imports yaml; result parsing reference)
- refs/return-contract.md, refs/closeout.md and templates/ of the coordinator skill exist only in OPEN PR 1124 (file list read with gh)

## Dependents

- tests/skills/test_coordinator_startup_contract.py walks the whole coordinator skill directory (`_skill_files`), so a new ref or template file is a dependent: its checks must keep passing.
- tests/skills/test_coordinator_guide_load.py reads the same skill directory.

## Pre-check

Floor (Grep/Read), 5 tasks checked. Existing and resolved: closeout template and ref, startup and guide-load tests, SKILL.md, yaml import in the closeout test, Makefile targets. Not yet on the base branch (OPEN PR 1124, planned by the plan itself): refs/return-contract.md, templates/ of the coordinator skill. New files by design: the template, two fixtures, the new test. Unnamed dependents: none found beyond the two coordinator tests listed above.
