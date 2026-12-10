# Bounded amendment grounding

## Run state
index_state: fresh
access: mcp
checked_at: 2026-12-09T19:53:52Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1162
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1162

## Resolved symbols
Actual Read confirmed commands.py::_saved_artifacts:829-848 and its assemblies at 2268 and 3027, reduce.py::reduce_wave3:536-704, reflect/ensemble.py::run_tier2_ensemble call at 404-419, tests/cli/reflect/test_ensemble_stub_integration.py::_run:108-122 and positive witness:141-169. Observer test at tests/observe/test_sweepfile.py:326-366, reader lock at observe/sweepfile.py:140-193 and publisher at sweep/commands.py:375-433. No source edit during planning.

## Dependents
Grep of production src finds exactly three real reduce_wave3 calls: commands.py fresh/resume and reflect/ensemble.py. Each complete call was read. The reducer's explicit bundle passthrough and no-emission tests in tests/swarm/test_reduce.py remain mandatory, together with existing CLI availability/confinement/lifecycle/retention cases and reflect ensemble tests. The observer reader/publisher paths are read-only investigation scope, not permission to repair them.

## Pre-check
Two tasks, two phases; every named source/test/previous evidence path was found. Exact scoped observer failure and own-environment provenance were read. The three actual production reduction calls and existing fixture seams are grounded, not invented. Publication remains conditional on genuine gates, distinct from the amendment's compliance/archive result. Plan schema-min: frontmatter and two task AC blocks present, no checkboxes or numbered task-like lines, source exists, paths canonical/package-relative.
