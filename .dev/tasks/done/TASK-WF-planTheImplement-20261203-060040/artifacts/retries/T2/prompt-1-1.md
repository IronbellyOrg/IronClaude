624710b9318d4a0a191f7f8741c4d0000148f3e7
Review one task for spec compliance.

Task brief: ## Task 2: Add unit tests `tests/sweep/test_scope.py`

Depends on: Task 1

Create `tests/sweep/test_scope.py` with pytest tests of `src/superclaude/cli/sweep/scope.py`, using `tmp_path` folders only (no Orca, no git subprocess). Cover these groups, one or more tests each:
- A `.git` folder: known scope, `main` is the root, `worktree_folder` is `root.parent / "worktrees" / root.name`.
- A pointer file with an absolute `gitdir:` target and one with a relative target: `main` comes from `<X>/.git/worktrees/<name>`.
- A root that lies outside M and W (the pointer file belongs to a checkout made like `git worktree add ../x`, so the root is a sibling of M): `folders` includes the root and `contains(root)` is true, and `contains` of a path inside the root is true.
- Unknown identity, one test per `reason`: no `.git` at all (`.git not readable`); an unreadable `.git` pointer simulated by `monkeypatch.setattr(Path, "open", ...)` raising `PermissionError` for that file (never by file permission bits, which a root user and some containers ignore) (`.git not readable`); a pointer file over 4096 bytes (`.git pointer too large`); a pointer whose target is submodule-shaped such as `<X>/.git/modules/x`, or `gitdir: /nonexistent` (`.git pointer has an unexpected shape`); a valid pointer shape whose `<X>/.git` is not a folder (`main checkout .git not found`). Each asserts `folders == (root,)`.
- `contains`: inside M, inside W, the prefix sibling `worktrees/<name>-x`, a symlink inside W that points outside, a `..` path that escapes, and a path inside W that does not exist (true).
- `path_of_ident`: `<id>::/abs`, no `::`, a relative path after `::`, a NUL byte, None.
- `ledger_entry_in_scope`: missing, empty and unparseable `live_worktree_ids` give true; ids inside the scope give true; ids all outside give false; a mix gives true.

Acceptance criteria (ids):
T2.AC1: `uv run pytest tests/sweep/test_scope.py -q` passes.
T2.AC2: Removing the `is_relative_to` containment from `ProjectScope.contains` (replacing it with a string prefix test) makes the prefix-sibling test fail, and removing the root from `folders` makes the outside-root test fail.
Global constraints: - The sweep stays read-only: no new subprocess, no entry added to `ALLOWED_ORCA` or `ALLOWED_GIT` in `src/superclaude/cli/sweep/probes.py`, no new flag on `superclaude sweep run`, no new key anywhere in the JSON v1 output (the golden tests in `tests/sweep/test_cli_contract.py` pin the exact key sets, for example the 12 top-level keys and `scope` = `{runs, root, worktrees}`).
- `probes.collect(ctx, runs, root, budget)` keeps its signature. `ledger.py`, `classify.py` and the `worktree ps` / `worker-list` call order in `collect` are not changed.
- Edit source files under `src/superclaude/`, `tests/` and `docs/` only. Run `make sync-dev` for the `.claude/` copies and never stage anything under `.claude/`. Do not commit anything under `.dev/issues/`.
- Python commands use UV (`uv run pytest`, `uv run python -c`); never bare `python` or `pip`.
- Project identity rule used everywhere: a path belongs to the project when its resolved path is inside the project's main checkout M, its Orca worktree folder W (`W = M.parent / "worktrees" / M.name`) or is the `--root` itself (the root may be a linked worktree that lies outside both, for example one made with `git worktree add ../x`); a repo id never admits a path alone; anything that cannot be tied to the project is foreign and is not read.
- Trust rule for Runs: a Run named with `--run` is always printed (the person asked for it) and is read for its `worker-list` only unless it is tied; a Run from the ledger is kept only when at least one of its worker rows has a path inside the scope (it is tied); the bound Run (the one `bind_run` found) is trusted even when untied. Ready Tasks that have no worker are published for the bound Run only.
- The design that this plan implements is the local file `.dev/issues/1103/design/design-spec.md` (not committed); every task below repeats the rules it needs.
Start sha: 624710b9318d4a0a191f7f8741c4d0000148f3e7
Diff against the start snapshot: The diff is saved in the file /tmp/impl1103_diff_T2.txt; read it. Touched files (Task 2 created): tests/sweep/test_scope.py (new, untracked; read the live file too). The code under test is src/superclaude/cli/sweep/scope.py (Task 1, unchanged by this task).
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
