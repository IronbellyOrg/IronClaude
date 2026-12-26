# Codegraph grounding

## Run state

- index_state: fresh (0 added, 0 modified, 0 removed since the index)
- checked_at: 2026-12-25T14:18:12Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1853
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1853
- access: mcp (search, node, callers and impact tools listed)
- tokens: none. Limit: the two guard scripts are shell and the index lists no shell language, so they were resolved by Read and Grep (the floor), which is normal evidence.

## Resolved symbols

| Name | Where | How |
|---|---|---|
| GUARD_VERSION_LINE | src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:1022 | codegraph search, then Read |
| launch guard word loop and send check | src/superclaude/hooks/scripts/launch-level-guard.sh lines 584, 600, 628, 643, 645, 650; version line 10 | Read of lines 540 to 681 |
| worktree guard name test | src/superclaude/hooks/scripts/require-orca-worktree-agent.sh line 145 (refusal at line 102) | Read of lines 88 to 153 |
| launch guard test helpers `_run`, `_bind`, `_bash`, `HOOK`, `WORDS` | tests/hooks/test_launch_level_guard.py lines 134, 150, 1858, 35, 434 | Grep |
| worker test rows `HEARTBEAT`, `ASK`, the many-words timing test | tests/hooks/test_launch_level_guard_worker.py lines 33, 37, 99 | Grep |
| worktree guard test helpers `_run`, `_bash`, `HOOK`, `BLOCK_MESSAGE` | tests/hooks/test_require_orca_worktree_agent.py lines 41, 51, 21, 31 | Grep |
| version pins in tests | tests/hooks/test_launch_level_guard.py lines 267, 4930, 4931; tests/skills/test_issue_orca_worktree.py lines 1491, 2314, 2320, 2326, 2332, 2338, 2496 | Grep |
| version sentences in documents | docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:230, docs/developer-guide/branch-protection.md:133, docs/developer-guide/release-pipeline.md:56, docs/user-guide/freshness-hooks.md:62 | Grep |
| plugin copies | plugins/superclaude/hooks/scripts/launch-level-guard.sh (version line 10), plugins/superclaude/hooks/scripts/require-orca-worktree-agent.sh | Grep; no plugin copy of orca_worktree.py holds the version constant |

## Dependents

| Symbol | Dependent | Where | Kind |
|---|---|---|---|
| GUARD_VERSION_LINE | enforcement_preflight | src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:1138 (reads the constant at lines 1169 and 1170, confirmed by Read) | direct, reference |
| GUARD_VERSION_LINE | check_enforcement | src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:2093 | two or more hops, definition only |
| launch guard script text | plugin copy equality tests | tests/hooks/test_launch_level_guard.py:4929, tests/hooks/test_launch_level_guard_l2_tokens.py:151, tests/cli/test_install_hooks.py:1204 | text equality |
| launch guard version line | staging parity check | tests/identity/test_staging_parity.py (compares the installed stamp with the source stamp) | text |
| test names | trial list | tests/ci_support/trials/S-04.txt:4373 names test_the_guard_and_its_mirror_carry_stamp_six_and_agree | name |

An empty answer for tests in the index does not mean no test depends on the constant: tests reach it through the guard text they write.

## Pre-check

Checked 2026-12-25 with Grep, Glob and Read (no new readiness check). Plan: ./TASK-WF-remediationSourc-20261225-141708.md, 7 tasks.

| Task | Files named exist | Symbols and lines resolve | Dependents real |
|---|---|---|---|
| 1 | yes: tests/hooks/test_launch_level_guard.py, tests/hooks/test_launch_level_guard_worker.py, .dev/issues/1853/task1-1816-tests.patch | `_run`, `_bash`, `_bind`, `_bind_worker`, `_allowed`, `_assert_decision`; the three named tests at worker file lines 99, 189, 308 | n/a (tests) |
| 2 | yes: tests/hooks/test_require_orca_worktree_agent.py | `BLOCKED` 57, `ALLOWED` 101, `BLOCK_MESSAGE` 31, `test_blocked` 129, `test_allowed` 137 | n/a |
| 3 | yes: both test files | pins at 267, 4930, 4931; 1491, 2314 to 2338, 2496 (Grep today) | S-04.txt lists the stamp test name, so the name stays |
| 4 | yes: source and plugin launch guard | lines 10, 584, 600, 628, 643, 645, 650 (Read earlier in this run) | plugin equality tests at test_launch_level_guard.py:4929, test_launch_level_guard_l2_tokens.py, tests/cli/test_install_hooks.py; tests/identity/test_staging_parity.py; hooks.json:67 and :150 register the script |
| 5 | yes: source and plugin worktree guard; probe3.py and probe4.py | line 145, refusal line 102 | hooks.json:110 registers the script; tests/cli/test_install_hooks.py |
| 6 | yes: orca_worktree.py | `GUARD_VERSION_LINE` 1022, read at 1169 and 1170 | enforcement_preflight, check_enforcement |
| 7 | yes: four documents | version sentences at 230, 133, 56, 62; defect rows 1696 and 2044 name all three program names | none |

Dependents of the touched symbols that no task names: none found. Other documents that mention `orca-ide` (docs/developer-guide/lifecycle-matrix.md:61, docs/developer-guide/paid-tests.md:81, docs/user-guide/observer.md:9 and :228, docs/user-guide/run-ledger.md:11) were not read for a guard-version or guard-coverage claim; Task 7's search step covers version sentences only.

Count: 7 tasks checked, 0 missing files, 0 unresolved symbols, 0 unnamed dependents, 1 note (the five documents above).
