da60d87fec2aad1d2ce5c911ca0317f594761cdc
Review one task for spec compliance.

Task brief: Task 4: Prove the fix with real git and `sweep run`. Covers REQ-1278001 (on a checkout that tracks old timestamped reports under `.dev/sweeps/`, `superclaude sweep run --root <checkout>` leaves `git status --porcelain .dev/sweeps` empty apart from the new untracked report files). Create tests/sweep/test_trim_tracked_real_git.py with one test carrying the `integration` mark on the function itself (the guard at tests/sweep/conftest.py:30-33 reads only a function's own marks). Copy or import the isolated git environment of tests/sweep/test_git_config_hole.py (its `_isolated_git` fixture and its `git(...)` helper) and drive `superclaude sweep run --root <checkout>` with the run arguments of the `_run` helper of tests/sweep/test_cli_contract.py. Do not request the `env` or `patch_git` fixtures, because they fake git; build the Orca fake, the clock patch and `sweep_home` directly, in the shapes of tests/sweep/test_cli_contract.py:89-98 and tests/sweep/conftest.py:181-189, and leave `probes._git` real. Create the checkout with `git init` in a fresh folder under `tmp_path`, not `sweep_root.root`, and add `skipif(shutil.which('git') is None)` to the test. Before invoking, bind a Run the way `_bind` does and answer the Run reads the way `_world` does, or pass `--run <id>`; pass `--root` of the fresh checkout; assert the run exits 0 before checking files and `git status`. Build the temporary `git init` checkout with no `.gitignore` copied into it, so `.dev/sweeps/` is not ignored; its `.dev/sweeps/` holds old report-named files (for example `20200101-000000-sweep.md`) that are recorded in the repository history, plus one old report-named file that is not. Write this test before Task 1 changes commands.py, run it, and record the failing output; then apply Task 1. (The orchestrator ran the file against the pre-Task-1 code by swapping commands.py for the version at HEAD and back; the failing output is in the package artifacts and is not for you to read.)
Acceptance criteria:
- T4.AC1: The run exits 0 before any file or status check.
- T4.AC2: After the run, `git status --porcelain .dev/sweeps` in the temporary checkout shows no deleted entry and no untracked entry other than the new report `.md` and `.json` pair and `latest.json`.
- T4.AC3: The committed old report still exists on disk, and the old uncommitted report is gone.
- T4.AC4: The test fails against the code from before Task 1 (the committed file is deleted there), which is the negative witness for the real boundary.
- T4.AC5: The test starts a process only because it carries the `integration` mark, and `uv run pytest tests/sweep/test_trim_tracked_real_git.py -v` passes.
Global constraints: Change only the files named in the tasks: `src/superclaude/cli/sweep/commands.py`, the sweep tests named in the plan, and `docs/developer-guide/sweep-engine.md`. Add no git argument: `probes.ALLOWED_GIT` and its pinned tests stay unchanged. Leave the four committed reports under `.dev/sweeps/` of this repository in place; do not move, delete or untrack them (the test works only in a temporary checkout under tmp_path). A failed or incomplete git check must never permit a deletion.
Start sha: da60d87fec2aad1d2ce5c911ca0317f594761cdc
Diff against the start snapshot: Untracked new file with its full contents on disk: /home/coder/workspaces/worktrees/IronClaude/issue-1278/tests/sweep/test_trim_tracked_real_git.py (read it from disk). No other file changed since the start snapshot. Observed runs reported by the orchestrator (do not run anything): on the fixed code 1 passed; the same file against the code from before Task 1 gives 1 failed, with `assert False where False = is_file()` on the committed `20200101-000000-sweep.md`; ruff check and format are clean.
Codegraph context: index_state: fresh, checked_at: 2026-12-20T23:40:00Z, worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1278, projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1278. Call codegraph only when index_state: fresh, never to widen scope. Dependents not in the diff: the new file imports `RUN`, `RUN_CURRENT` and `_world` from tests/sweep/test_cli_contract.py and the `sweep_home`, `patch_orca` and `fixed_now` fixtures of tests/sweep/conftest.py; none is edited.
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
