f3e472982d3aacf81a0c5bdb0e15d8091a69909d
Review one task for spec compliance.

Task brief: Task 3: Give the three direct `_trim_history` tests the git fake. In tests/sweep/test_quiet_publication.py, add the `patch_git` fixture parameter to the three tests that call `commands._trim_history(tmp_path, ...)` directly: `test_trim_history_keeps_the_newest_pair_when_it_is_older_than_the_retention`, `test_trim_history_without_keep_newest_still_removes_every_old_pair` and `test_the_newest_pair_is_the_one_with_the_highest_suffix_of_the_latest_second`. Without it the first old file triggers the real git call, which the autouse guard in tests/sweep/conftest.py:34-42 turns into an assertion error. The fake answers `ls-files` with empty bytes, so their existing expectations stay as written. The tick-based tests in the same file go through the `world` fixture of tests/sweep/test_module_stages.py, which already fakes git, and need no edit; tests/sweep/test_project_scope.py needs no edit (run the file and allow `<root>/.dev/sweeps` there only if it fails). Do not edit the other guides or files.
Acceptance criteria:
- T3.AC1: The three tests named above take `patch_git` and keep their assertions unchanged.
- T3.AC2: `uv run pytest tests/sweep/test_quiet_publication.py tests/sweep/test_project_scope.py -v` passes.
- T3.AC3: No test in tests/sweep starts a real process except tests that carry the `integration` mark on the test function itself; the whole-folder run of Task 6 checks it.
Global constraints: Change only the files named in the tasks: `src/superclaude/cli/sweep/commands.py`, the sweep tests named in the plan, and `docs/developer-guide/sweep-engine.md`. Add no git argument: `probes.ALLOWED_GIT` and its pinned tests stay unchanged. Leave the four committed reports under `.dev/sweeps/` in place; do not move, delete or untrack them.
Start sha: f3e472982d3aacf81a0c5bdb0e15d8091a69909d
Diff against the start snapshot: `git diff f3e472982d3aacf81a0c5bdb0e15d8091a69909d -- tests/sweep/test_quiet_publication.py` in /home/coder/workspaces/worktrees/IronClaude/issue-1278 holds three hunks, each changing the parameter line `    tmp_path, fixed_now` to `    tmp_path, fixed_now, patch_git` in the signature of the three tests named above (about lines 196-198, 211-213 and 221-223). Observed run reported by the orchestrator (not for you to rerun): `uv run pytest tests/sweep/test_quiet_publication.py tests/sweep/test_project_scope.py -v` gives 54 passed; ruff check and format are clean. The whole-folder run of Task 6 (`uv run pytest tests/sweep -v`) gives 1399 passed.
Codegraph context: index_state: fresh, checked_at: 2026-12-20T23:40:00Z, worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1278, projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1278. Call codegraph only when index_state: fresh, never to widen scope. Dependents not in the diff: none; the three tests call `commands._trim_history` (src/superclaude/cli/sweep/commands.py:476) which now reads git through `probes._git`.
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
