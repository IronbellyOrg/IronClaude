8b1807a99e64ff8a2a1ad670a56be21149029df4

## Family: local-only-lifts-retire-block

defect form: a recorded backup state other than verified lets a worktree be retired.

command:

```
grep -n -o -E -e 'blocks retire[^.]*|cleanup\.backup[^ ]*|local-only' -- src/superclaude/core/WORKER-CONTRACT.md
```

before:

```
73:local-only
73:local-only
475:cleanup.backup=<verified|pending|failed|local-only>`
475:local-only
475:blocks retire (no `/sc:worktrees retire --apply` while the record reads `pending` or `failed`) and never the commit of a valid summary
```

coupled sites: WORKER-CONTRACT.md line 73 (the worker's line) and the Spool backup record step; tests/skills/test_worker_contract.py.
after:

```
73:local-only
73:local-only
475:cleanup.backup=<verified|pending|failed|local-only>`
475:local-only
475:blocks retire, and so does `local-only`, which says no archive has verified yet: `/sc:worktrees retire --apply` runs only while the record reads `verified`
```
