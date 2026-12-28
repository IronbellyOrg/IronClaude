model: claude-opus-5-6 family: claude rung: top launch: sonnet
outcome: ready

Citations point into /home/coder/workspaces/worktrees/IronClaude/issue-1442/.dev/tasks/to-do/TASK-WF-part02Regen-20261227-140533/artifacts/retries/T1/

| AC | why earlier attempts missed it, or that they met it | change |
|---|---|---|
| T1.AC1 | Missed (review-2.md:11). The setup leaves every commit on a branch, on the current commit or in the newest stash (attempt-2.md:128-138). So no commit is held only by the reflog (git's local history of where refs pointed), and there is no older stash. The fresh-clone check only prints the log (attempt-2.md:365-369). Its fetch pattern `refs/*` (attempt-2.md:368) does not ask for the bundle's `HEAD` entry, so the detached commit can appear only because the stash points back to it. | In the bundle case, create the two missing kinds of commit. Bundle once as now and once with temporary names, and ask a cleaned fresh clone for each commit id. |
| T1.AC2 | Met (review-2.md:7, extras-2.md:8). | No test change; rerun it. |
| T1.AC3 | Met (review-2.md:8). The `git status` half rested on the brief's statement. | After the rerun, check that `git status --short` shows only the script, its test and the package folder, and that `.gitmodules` is unchanged. |
| T1.AC4 | Met (review-2.md:9). | None. |
| T1.AC5 | Met (review-2.md:10). The other blocking finding is real: the script says it builds two worktrees but builds three (review-2.md:12; attempt-2.md:23, 462-465). | Change "two" to "three". |

differs-by: every unpushed commit gets a temporary ref name inside `modules/.dev` before bundling, and recovery is checked commit by commit after the fresh clone deletes everything no ref holds. The earlier approach trusted `--reflog` and read `log --all`.

steps:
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
