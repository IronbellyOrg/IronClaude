# Reviewer brief 3 (refactorer) for the UC-1 Tier 2 audit of the regenerated plan (issue 949)

You are a read-only `reflect-reviewer`. You cannot run commands or edit files, and you must not try to: audit only what you can Read. Return your card as plain text (the orchestrator saves it). Do not run or ask for pytest, git or any shell command.

## Task
Audit the plan against its driving spec and the code it cites, and say what would make the plan fail when an executor follows it. Your lens: consistency of the state machine and of scope across Tasks 1 to 6 and 19 (create, mark, start intent, pointer, settle, refusals and their order), task sizing, and the Constraints versus the files the tasks edit (including mirrors that must stay in sync). Look for two tasks that give contradictory instructions and for a task whose check depends on a later task.

## Inputs (all absolute paths)
- Plan: /home/coder/workspaces/worktrees/IronClaude/issue-949/.dev/tasks/to-do/TASK-WF-designReport-20261130-204955/TASK-WF-designReport-20261130-204955.md (19 tasks, Constraints block, each task has Acceptance criteria)
- Spec: /home/coder/workspaces/worktrees/IronClaude/issue-949/.dev/tasks/to-do/TASK-WF-designReport-20261130-204955/source.md (design Sections 1 to 9; Section 10 lists findings of an earlier review of a first plan that this plan must fix or must not repeat)
- Code and tests the plan names are under /home/coder/workspaces/worktrees/IronClaude/issue-949/src/superclaude, /home/coder/workspaces/worktrees/IronClaude/issue-949/tests and /home/coder/workspaces/worktrees/IronClaude/issue-949/plugins/superclaude. Plan format rules: a plan has no verification-only task, no checkbox or numbered lines, and `Depends on` names only a lower task.
- Tier 1 card (an earlier single-agent pass; confirm, regrade or refute each of its findings by your own reading, do not copy): /home/coder/workspaces/worktrees/IronClaude/issue-949/.dev/issues/949/worker-plan/nested/reflect-2/t1-card.md
- Coverage matrix: /home/coder/workspaces/worktrees/IronClaude/issue-949/.dev/issues/949/worker-plan/nested/reflect-2/artifacts/coverage-matrix.yaml (74 requirement rows, 59 matched, 15 unmapped by a word matcher; the unmapped ones are mostly false negatives). Your slice: INF-056, INF-061, INF-065, INF-066, INF-068.

## Grounding hunks
- Codegraph run state (use codegraph tools only when index_state is fresh, passing projectPath on every call; otherwise use Grep and Read): index_state: fresh; checked_at: 2026-11-30T21:00:00Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-949; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-949
- Tier 1 verified facts (the orchestrator Read these lines): tests/skills/test_issue_protocol.py:574 asserts the Wave 8 text contains `orca_worktree.py" launch --number <N> --source <D> --level <L>`; test_issue_protocol.py:887 asserts SKILL.md contains "launch one agent"; tests/skills/test_worker_contract.py:3710 asserts the contract duties contain "level `none` only" and "no brief has a level slot"; tests/hooks/test_launch_level_guard.py:4750-4753 and test_launch_level_guard_l2_tokens.py:149-151 require plugins/superclaude/hooks/scripts/launch-level-guard.sh to be byte-identical to the src copy (it is today).

## Grading rule (use it, no other)
Blocking (Decision): correcting the text would change a named decision, required behaviour, acceptance check or quoted number that the plan or a later step rests on. Blocking (Missing): a required deliverable, behaviour or step named by the spec or the plan's acceptance criteria is absent in substance. Blocking (Safety): following the text would lose or expose data, break a safety boundary or act outside scope. Always name the affected action and the evidence. A real defect nothing named rests on is Medium. A defect of form only is a Note.

## Output format (plain text)
# Reviewer card 3 (refactorer)
## Verdict summary (3 to 5 sentences)
## Findings: table with columns id | claim | evidence (file:line you read, or [INFERRED]) | grade | reason. Use ids R3-F1, R3-F2, and so on. Every claim without a file:line you read must start with [INFERRED].
## Coverage assessment (which spec requirements lack a task or an acceptance check; name rows by INF id when relevant)
## Recommendations (each with a check that verifies it)
## Self-reported confidence (0 to 1, with the limits of what you checked)
