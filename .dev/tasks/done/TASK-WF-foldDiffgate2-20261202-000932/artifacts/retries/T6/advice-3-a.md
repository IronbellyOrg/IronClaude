model: claude-opus-5-5 family: claude rung: top launch: opus
outcome: ready
| AC | why earlier attempts missed it (path:line) | change |
| T6.AC1 | Met in attempt 2 once F1.1 (the hash half had no exit status) was fixed (review-2.md:2, review-2.md:3). The checks themselves are fine. | Keep the three halves, each with its META exit-status line, and keep the MB line as line 1. Take staging out of the scope log completely. |
| T6.AC2 | Met (review-2.md:2). | Keep scratch demo 1 (untracked copy detected, then `rm -- "$SCR"`) and demo 2. |
| T6.AC3 | Both attempts wrote a package file after the last `git add .dev/tasks`. Attempt 1 wrote t6-handoff.log after staging (review-2.md:4, F1.2). Attempt 2 staged inside the block that was still writing t6-scope.log, so log lines 20-28 stayed unstaged (review-2.md:5). A log cannot record a staging step that happens after the log is written. | Make one final `git add .dev/tasks` the last write to the package. Put the staging evidence in its own log, create that log's path before the first add so the staged-path listing names it, and print the post-final-add check to the console only. |
| T6.AC4 | Met (review-2.md:2) with t6-handoff.log. Under the old order it was still written after staging (review-2.md:4). | Write it before any staging. |
differs-by: staging gets its own log, created as an empty stub before staging. The staged set is listed into it, and a final `git add .dev/tasks` comes after every package write. The "nothing unstaged" proof goes to the console, never to a package file. Extras: none (extras-2.log:1).
steps:
1. Locate PKG and read and guard MB as the Constraints say. Write P/artifacts/t6-handoff.log as attempt 2 did: the source.md:36 quote, the plan line 151 points, `test -f` on retirements.md and t5-checks.log, and the BASE block.
2. Write the scope script to /tmp/impl877/t6_scope.sh. Use attempt 2's script but delete lines 88-93 (the add and the cached listing). It ends at `SCOPE CHECK OK` or exits 1. Copy it to P/artifacts/t6_scope.sh now, before running it, so the halves see it.
3. `: > P/artifacts/t6-stage.log` (empty stub, so its path is in the first staged set).
4. Run the script from the worktree root. It writes only t6-scope.log. Stop if it exits nonzero. Confirm line 1 is the MB line, and that the tracked, untracked and hash halves print `[]` with exit 0.
5. Run one shell block: `git add .dev/tasks`, then redirect into P/artifacts/t6-stage.log: the `staged:` line, the untracked count under .dev/tasks (0), the `git diff --cached --name-only` grouped listing, the count of staged paths outside .dev/tasks/ (0), and the count under .claude/ (0).
6. Run a separate final call: `git add .dev/tasks`, then on stdout only: `git diff --name-only -- .dev/tasks` (must print nothing), `git ls-files --others --exclude-standard -- .dev/tasks | grep -c .` (must be 0), and `git diff --cached --name-only | grep -v '^\.dev/tasks/'` (must print nothing). Do not write any package file after this.
7. Report t6-scope.log lines for AC1 and AC2, t6-stage.log for AC3, t6-handoff.log for AC4, and the step 6 console output as proof that the index matches the working tree. No commit, push or pull request.
