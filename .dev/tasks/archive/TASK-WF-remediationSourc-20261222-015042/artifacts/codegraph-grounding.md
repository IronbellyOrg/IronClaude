# Codegraph grounding

## Run state

- index_state: fresh
- checked_at: 2026-12-22T01:51:00Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1155
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1155
- access: mcp
- tokens: none (the readiness facts were taken in this session by the troubleshoot run: codegraph_status showed 0 added, 0 modified, 0 removed; cli 1.6.2 equals the pin)

## Resolved symbols

- contract_problems: src/superclaude/cli/sweep/classify.py:139-183 (function)
- _STATUS_OUTCOME: src/superclaude/cli/sweep/classify.py:128 (module constant)
- classify: src/superclaude/cli/sweep/classify.py:507 (calls contract_problems at :521)
- WC4_KEYS: src/superclaude/cli/sweep/models.py:27 (tuple of seven keys)
- _contract_from_text: src/superclaude/cli/sweep/probes.py:851 (reader; unchanged)
- _missing_key_cases: tests/sweep/test_classify.py:967 (table generator)
- test_contract_problems_table: tests/sweep/test_classify.py:1090

## Dependents

- Production: classify (classify.py:507, call site :521 read and confirmed); classify_all (classify.py:1043, transitive, definition only).
- Tests: test_contract_problems_table (tests/sweep/test_classify.py:1090); _sweep_check (tests/skills/test_implement_unattended_report.py:1612, uses partial and succeeded contracts that carry all seven keys and one partial contract with the reason line removed at :1648-1652).
- Full list: .dev/troubleshoot/bug-sweep-flags-succeeded-worker-contract-20261222013638/impact/impact.md

## Pre-check

Advisory pre-check, written after the gate passed (2026-12-22):

- Task 1: src/superclaude/cli/sweep/classify.py exists; contract_problems (:139), _STATUS_OUTCOME (:128), the key check (:154-156) and the status read (:157) all resolve; the only production caller is classify (:507, call site :521).
- Task 2: tests/sweep/test_classify.py exists; _missing_key_cases (:967-975), test_contract_problems_table (:978-1097), the blocked empty-question rows (:1039-1056) and test_an_invalid_contract_keeps_its_class_and_gains_the_note (:1099) resolve. tests/skills/test_implement_unattended_report.py :1648-1652 is named in the acceptance criteria.
- Task 3: src/superclaude/core/WORKER-CONTRACT.md exists and the WC-4 bullet is at :34; tests/skills/test_worker_contract.py, test_coordinator_startup_contract.py and test_confirmation_channels.py exist.
- Dependents of the touched symbols that no task names: classify_all (classify.py:1043, transitive, unchanged behaviour) and tests/sweep/test_report.py (reaches contract_problems through classify, builds its own note text). Neither needs a change.
- graph tokens: none.
