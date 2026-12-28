pick: advice-3-a.md; runner-up: advice-3-b.md; reason: tie, -a
## Task 1: Observe how git and pre-commit behave with a submodule, in throwaway repositories

Acceptance criteria:
T1.AC1: `./artifacts/t1-git-behaviour.md` states the observed result of every case with its command, exit code and output, and names the git version.
T1.AC2: `uv run pytest tests/unit/test_dev_submodule_probe.py -v` passes; the test runs the script and checks that every case printed a result and that the temporary directory is gone.
T1.AC3: `git status --short` of this repository shows no change outside the new script, its test and this package's `./artifacts/`; `.gitmodules` is unchanged.
T1.AC4: `./artifacts/owner-answers.md` holds the go for throwaway submodules, quoted, with its date.
T1.AC5: Start state: none, reads no runtime id at start: scripts/dev_submodule_probe.py:1

Steps:
1. In `/home/coder/workspaces/worktrees/IronClaude/issue-1442/scripts/dev_submodule_probe.py` line 6, change "the two worktrees" to "the three worktrees".
2. Change only `bundle_after_deinit`, not `unpushed()`, so the removal case (C16) stays as it is. Right after `lab.unpushed(wt)`:
   ```python
   dev = wt / ".dev"
   detached = lab.git(dev, "rev-parse", "HEAD")
   lab.write(dev / "tasks/gone.md", "reset away\n")
   lab.commit(dev, "only-reflog")
   reflog_only = lab.git(dev, "rev-parse", "HEAD")
   lab.git(dev, "reset", "-q", "--hard", "HEAD~1")
   lab.write(dev / "tasks/a.md", "stashed again\n")
   lab.git(dev, "stash", "push", "-q", "-m", "newer-stash")
   lost = {
       "only-on-side": lab.git(dev, "rev-parse", "side"),
       "only-detached": detached,
       "only-reflog": reflog_only,
       "older stash": lab.git(dev, "rev-parse", "stash@{1}"),
       "newer stash": lab.git(dev, "rev-parse", "stash@{0}"),
   }
   ```
3. Add one helper, `restore(lab, bundle, name, lost)`, running everything through `lab.run`:
   - `git bundle list-heads <bundle>`
   - `git clone -q dev.git <name>`
   - in the clone, `git fetch -q <bundle> refs/*:refs/saved/*`
   - then `git gc -q --prune=now`
   - then, for each entry, print `-- <label>` and run `git cat-file -t <id>`
4. Call it for the existing bundle (`--all --reflog HEAD --not --remotes`) with the name `restored-plain`. It replaces the current list-heads, clone, fetch and log lines.
5. Name the commits in `modules/.dev` (run from `where`, with the `over` prefix):
   - Run and print `rev-list --all --reflog --not --remotes`, and capture the ids with `lab.git(where, *over[1:], ...)`.
   - For each id, `lab.run(where, *over, "update-ref", f"refs/probe-saved/{sha}", sha)`.
   - Create a second bundle file with the same arguments and call `restore(..., "restored-named", lost)`.
6. Run `uv run pytest tests/unit/test_dev_submodule_probe.py -v`.
7. Run `uv run python scripts/dev_submodule_probe.py` once, with output to a file under `/tmp`.
   - In `/home/coder/workspaces/worktrees/IronClaude/issue-1442/.dev/tasks/to-do/TASK-WF-part02Regen-20261227-140533/artifacts/t1-git-behaviour.md`, replace the whole "Full output" block with that run, since every commit id changes.
   - Check the other one-line results against it.
   - Leave the Orca removal section alone, because `keep()` does not change.
8. Rewrite the C17 line from what that run printed.
   - Say for each of the five commits whether it came back from the plain bundle and from the named one.
   - Say that naming them needs `update-ref` in `modules/.dev`, which Task 2 (worktree removal) will have to allow.
   - What I expect but have not observed: the plain bundle names neither the reflog-only commit nor the older stash, and both are gone after the clean-up. The named bundle keeps all five. The detached commit survives the plain bundle only as a stash's parent.
   - If the run differs, write what it printed.

Not checked: I ran no git commands, so the expected behaviour in step 8 comes from my knowledge of git, and the script run has to settle it.

differs-by: every unpushed commit gets a temporary ref name inside `modules/.dev` before bundling, and recovery is checked commit by commit after the fresh clone deletes everything no ref holds. The earlier approach trusted `--reflog` and read `log --all`.
