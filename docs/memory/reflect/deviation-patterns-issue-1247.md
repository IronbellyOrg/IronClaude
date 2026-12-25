# Deviation patterns: issue 1247 (pr-submit repository-declared checks)

- 2026-12-25, pre-execution plan review `pre-issue-1247-20261225020635`: FAIL, 3 blocking, 4 medium, 5 note.
- Pattern: a new "mode" that replaces a gate list also dropped a gate the plan promised to keep (the component-sync check). Check every always-on gate against every new mode.
- Pattern: reading a policy file from the base branch without refreshing the local copy makes the check looser when the copy is stale.
- Pattern: a single marker file as the test for "this is a Python repository" turns unrecognised repositories into "no checks".
