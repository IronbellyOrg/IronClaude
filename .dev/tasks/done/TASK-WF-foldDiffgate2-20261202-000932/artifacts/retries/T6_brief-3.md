pick: advice-3-a.md; runner-up: advice-3-b.md; reason: tie, -a
## Task 6: Check that nothing outside the allowed files changed, then stage the package

Acceptance criteria:
- [T6.AC1] `./artifacts/t6-scope.log` shows the tracked half, the untracked half and the hash half each printing nothing, each with its own exit status captured, and was produced after `MB` was read back from `./artifacts/base-sha.txt` (the log's first line names it).
- [T6.AC2] Placing a copy of `src/superclaude/rules/prompts/document_review_loop_prompts.md` at an untracked path in the worktree makes the untracked half print that path (a scratch check, removed afterwards with `rm -- <that one path>`), so the scope check is shown able to fail.
- [T6.AC3] `git diff --cached --name-only` lists only paths under `.dev/tasks/` (this package and the three superseded packages) and nothing under `.claude/`; the untracked half printed nothing for the superseded packages before staging, which shows the allow-list accepts it.
- [T6.AC4] Hand-off (MF-3): the hand-off text above matches the owner direction quoted at `source.md` line 36 on each point (open with `/sc:pr-submit --monitor 3 --base integration`, `Refs #877` or `Fixes #877` only if it completes the issue, never merge); `test -f` succeeds on both quoted files, `artifacts/retirements.md` and `artifacts/t5-checks.log` in the located package folder.

Steps:
1. Locate PKG and read and guard MB as the Constraints say. Write P/artifacts/t6-handoff.log as attempt 2 did: the source.md:36 quote, the plan line 151 points, `test -f` on retirements.md and t5-checks.log, and the BASE block.
2. Write the scope script to /tmp/impl877/t6_scope.sh. Use attempt 2's script but delete lines 88-93 (the add and the cached listing). It ends at `SCOPE CHECK OK` or exits 1. Copy it to P/artifacts/t6_scope.sh now, before running it, so the halves see it.
3. `: > P/artifacts/t6-stage.log` (empty stub, so its path is in the first staged set).
4. Run the script from the worktree root. It writes only t6-scope.log. Stop if it exits nonzero. Confirm line 1 is the MB line, and that the tracked, untracked and hash halves print `[]` with exit 0.
5. Run one shell block: `git add .dev/tasks`, then redirect into P/artifacts/t6-stage.log: the `staged:` line, the untracked count under .dev/tasks (0), the `git diff --cached --name-only` grouped listing, the count of staged paths outside .dev/tasks/ (0), and the count under .claude/ (0).
6. Run a separate final call: `git add .dev/tasks`, then on stdout only: `git diff --name-only -- .dev/tasks` (must print nothing), `git ls-files --others --exclude-standard -- .dev/tasks | grep -c .` (must be 0), and `git diff --cached --name-only | grep -v '^\.dev/tasks/'` (must print nothing). Do not write any package file after this.
7. Report t6-scope.log lines for AC1 and AC2, t6-stage.log for AC3, t6-handoff.log for AC4, and the step 6 console output as proof that the index matches the working tree. No commit, push or pull request.

differs-by: staging gets its own log, created as an empty stub before staging. The staged set is listed into it, and a final `git add .dev/tasks` comes after every package write. The "nothing unstaged" proof goes to the console, never to a package file. Extras: none (extras-2.log:1).
