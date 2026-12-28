# Throwaway removal run requested for Task 1

To be run by the coordinator or a person, never by the worker. Everything lives under `/tmp/r1442/impl/orca-fixture` (local folders only; nothing on GitHub).

Run one at a time and send back each full output and exit code:

```bash
orca repo add --path /tmp/r1442/impl/orca-fixture/main
orca worktree rm --worktree path:/tmp/r1442/impl/orca-fixture/fetched
orca worktree rm --worktree path:/tmp/r1442/impl/orca-fixture/deinited
orca worktree rm --worktree path:/tmp/r1442/impl/orca-fixture/cleared
```

- Add no force flag. A refusal is a result that is needed.
- If Orca does not list these worktrees or needs another step, say what was done instead.
- Afterwards remove the throwaway repository from Orca.

What the three worktrees are: `fetched` has a fetched `.dev`; `deinited` had its `.dev` checkout dropped with `deinit -f` only; `cleared` had the checkout dropped and its `modules/.dev` folder removed.
