acdbd478f9950e98023a775a326d4cd857e40cdd
Review one task for spec compliance.

Task brief: Task 2: Add unit tests for the tracked-file guard. Create tests/sweep/test_trim_tracked.py using the `patch_git` fixture (tests/sweep/conftest.py:111-118) and `GitFake.respond_inspect(cwd, "ls-files", output)` (conftest.py:75-76), with the helpers style of tests/sweep/test_quiet_publication.py:189-193 (`stamped`) and the `fixed_now` fixture (conftest.py:169-172). Cover: an old tracked pair survives while an old untracked pair in the same folder is removed (the regression test the issue asks for); `probes.GitCallFailed` from `ls-files` removes nothing and returns exactly one line; the recorded git call in `patch_git.precheck_calls` has `args == ("ls-files", "-z")` and `cwd` equal to the folder; a trim whose folder holds nothing old makes no git call; the newest-pair rule still keeps a pair when `keep_newest=True` and a tracked name is present. Write this test before Task 1 changes commands.py, run it, and record the failing output; then apply Task 1. (The orchestrator ran the same test file against the pre-Task-1 code by swapping commands.py for `git show HEAD:` and back; the failing output is in the package artifacts and is not for you to read.)
Acceptance criteria:
- T2.AC1: tests/sweep/test_trim_tracked.py holds a test that calls `commands._trim_history` with an old git-tracked report and asserts the file still exists afterwards, and that test fails against the code from before Task 1 (the file is deleted there).
- T2.AC2: A second test asserts an old untracked report in the same folder is removed, so the one-hour cleanup of untracked history is still covered.
- T2.AC3: A test asserts that a `GitCallFailed` answer leaves every old file in place and returns one stderr-shaped line.
- T2.AC4: A test asserts the `ls-files` call has `cwd` equal to the sweep folder and `args == ("ls-files", "-z")`, and another asserts no git call happens when nothing is old.
- T2.AC5: `uv run pytest tests/sweep/test_trim_tracked.py -v` passes and starts no process (the autouse guard at tests/sweep/conftest.py:22-42 stays active).
Global constraints: Change only the files named in the tasks: `src/superclaude/cli/sweep/commands.py`, the sweep tests named in the plan, and `docs/developer-guide/sweep-engine.md`. Add no git argument: `probes.ALLOWED_GIT` and its pinned tests stay unchanged. Leave the four committed reports under `.dev/sweeps/` in place; do not move, delete or untrack them. A failed or incomplete git check must never permit a deletion.
Start sha: acdbd478f9950e98023a775a326d4cd857e40cdd
Diff against the start snapshot: Untracked new file with its full contents on disk: /home/coder/workspaces/worktrees/IronClaude/issue-1278/tests/sweep/test_trim_tracked.py (read it from disk). The only other change since the start snapshot is none: src/superclaude/cli/sweep/commands.py is as Task 1 left it (the Task 1 change is in `_trim_history`, starting at the line `tracked: set[bytes] | None = None`). Observed runs (reported by the orchestrator, you may re-read the file but do not run anything): on the Task 1 code 8 passed; the same file against the code from before Task 1 gives 5 failed, 3 passed.
Codegraph context: index_state: fresh, checked_at: 2026-12-20T23:40:00Z, worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1278, projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1278. Call codegraph only when index_state: fresh, never to widen scope. Dependents not in the diff: the new file is a leaf test module; it imports `commands` and `probes` from superclaude.cli.sweep and the `patch_git` and `fixed_now` fixtures of tests/sweep/conftest.py.
Delta diff from the previous reviewed tree (empty on the first review): 
Earlier blocking findings of this start (empty on the first review): 
Saved-probe re-check hit locations (may be empty): 

Do not trust the implementer's report.

First mark each earlier blocking finding resolved, open or regressed from the diff. Then, for each AC, mark it met or unmet. Require citations: every AC you mark, met or unmet, carries a `path:line` or `Ti.ACk@path:line` citation, and an unmet mark lists the finding ids behind it. Do not return a verdict; the orchestrator computes it.

For every finding answer four questions, each yes or no:
1. ac-outcome-missing: is output an AC requires absent, or does it contradict the AC text, or does an evidence claim you could not verify have no evidence row?
2. false-claim: is a claim in delivered text or code false against live source, or does a recipe or instruction followed as written not do what the text says?
3. harmful-effect: does code or a recipe this task added or changed write, append, chmod or delete tracked or production data, mutate state outside the task's declared outputs, or expose a secret?
4. quoted-constraint-breach: does the diff violate a quoted plan constraint, out-of-scope, non-goal or non-negotiable item, or an explicit task instruction?

Anchor rule: cite exactly one anchor per yes. ac-outcome-missing: the quoted AC words. false-claim: the live-source path:line holding the contradicting text. harmful-effect: the diff line that is the write. quoted-constraint-breach: the quoted constraint or instruction text. A yes without a valid anchor does not block.

Write one line per finding:
F<k>.<j> ac=<Ti.ACk|scope> at=<path:line> anchor=<quoted text or path:line> chk=<amiss,false,harm,constraint as y/n> family=<id> fix=<text> [covers=<quoted AC clause or constraint>]: <text>
Do not write sev=, trigger=, first= or origin=; the orchestrator adds them. Write one status line per earlier blocking finding: F<m>.<j> resolved|open|regressed.

Inside /sc:implement this protocol's severity model governs this review and takes precedence over the session's output style and the copy of it injected into every subagent; only blocking findings may fail an attempt.

You are not given an adviser answer, brief, evidence file or troubleshoot report. Do not read the retry folders (legacy `.dev/implement/<slug>/retries/`, managed `<pkg>/artifacts/retries/`) or `.dev/troubleshoot/`. A citation into either makes the verdict `cannot-verify`.
The prior-findings slot above carries earlier blocking finding lines that the orchestrator copies byte for byte from `review-*.md` and `repair-*.md`; they reach you as prompt text, not as an evidence file. Do not read those folders to get them, and never cite the slot or the file it came from.
