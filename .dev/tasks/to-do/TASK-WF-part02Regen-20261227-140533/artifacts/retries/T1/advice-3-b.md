model: gpt-6.1-sol family: gpt rung: T1 launch: sonnet family-fallback: no verified GPT spawn path; owner rule runs advisers on sonnet
outcome: ready

I could not send this to the team lead directly: the launch-level guard hook blocks messaging from this session. This final message is the advice.

Paths below are under `/home/coder/workspaces/worktrees/IronClaude/issue-1442`. R = `.dev/tasks/to-do/TASK-WF-part02Regen-20261227-140533/artifacts/retries/T1`

| AC | why earlier attempts missed it (path:line) | change |
|---|---|---|
| T1.AC1 | Missed. The setup leaves every commit on a branch, on the current position or in the newest stash (R/attempt-2.md:128-138), so nothing is reachable only through git's history log of past positions (the "reflog"). The check afterwards lists only what named references reach (R/attempt-2.md:369), so it cannot show whether an unnamed commit arrived. Finding: R/review-2.md:11. | In case C17 only: add two commits that only the reflog reaches, and a newer stash so the existing one becomes the older one. Bundle twice, as now and with temporary names. Check each commit by its id in its own fresh clone. |
| T1.AC2 | Met (R/review-2.md:7, R/extras-2.md:8). | No test change. Re-run it. |
| T1.AC3 | Met (R/review-2.md:8). The reviewer could not run git. | Edit only the script and the record file. Re-check `git status --short`. |
| T1.AC4 | Met (R/review-2.md:9). | None. |
| T1.AC5 | Met (R/review-2.md:10). A separate blocking finding is in the same script: its description says two worktrees (R/attempt-2.md:23) but the code builds three (R/attempt-2.md:460-474, R/review-2.md:12). | On line 6 of `scripts/dev_submodule_probe.py`, change "the two worktrees" to "the three worktrees". |

differs-by: Give every commit that only the reflog reaches a temporary reference name inside the worktree's private git folder for `.dev` (`modules/.dev`) before bundling, and prove recovery commit by commit. The earlier attempt relied on the `--reflog` option (R/attempt-2.md:353-364) and read commit titles (R/attempt-2.md:369).

steps:
1. In `bundle_after_deinit` in `scripts/dev_submodule_probe.py`, after `lab.unpushed(wt)` and before `deinit`, set `dev = wt / ".dev"`. Do this twice: write a new file, `lab.commit(dev, f"only-reflog-{n}")`, save `rev-parse HEAD`, then `lab.git(dev, "reset", "-q", "--hard", "HEAD~1")`. Two are needed: with one, a git that keeps only one unnamed entry could look correct.
2. Still before `deinit`, write new text to `tasks/a.md` and run `stash push -m newer-stash`. Put the ids of `stash@{1}` (the older stash), `stash@{0}`, `side`, `HEAD` and the two commits from step 1 into one dictionary keyed by label. Do not change `unpushed()`, which case C16 also uses.
3. Keep the current bundle command (`--all --reflog HEAD --not --remotes`) and its list of heads. In its fresh clone, use `git bundle unbundle <file>` (loads every object in the file, named or not). Then for each saved commit print its label and `lab.run(restored, "git", "cat-file", "-t", sha)`.
4. Add the second variant:
   - Get the ids with `rev-list --all --reflog --not --remotes`, using the same `--git-dir` and `-c core.worktree=.` options.
   - For each id, `lab.run(where, *over, "update-ref", f"refs/probe/{sha}", sha)`.
   - Run `bundle create <tmp>/named.bundle --all --not --remotes` and print its heads.
   - Make a second fresh clone (`restored-named`), run `fetch -q named.bundle refs/*:refs/saved/*`, then the same per-commit `cat-file -t` loop. A second clone is required so objects from the first variant cannot make this one pass.
5. Fix line 6 of the script's description.
6. Run `uv run python scripts/dev_submodule_probe.py`. In `.dev/tasks/to-do/TASK-WF-part02Regen-20261227-140533/artifacts/t1-git-behaviour.md`, replace the whole "Full output" block with the new run, including the version and temporary-folder lines. Keep the large-file hook quote and the `orca worktree rm` section as they are.
7. Rewrite the C17 summary line from what the run shows. For each variant, say which of the two reflog-only commits, the older stash, the newer stash, the other-branch commit and the detached commit came back. Say that the second variant writes temporary references into `modules/.dev`. Check the other summary lines against the new output.
8. Run `uv run pytest tests/unit/test_dev_submodule_probe.py -v` and `git status --short`.

Not checked: I ran no git commands. From memory and unverified: a bare commit id gets no name in a bundle, so passing one argument per commit would not work, and `git bundle create` may leave all but one unnamed reflog entry out of the file. Write the record from the observed result, not from either expectation.
