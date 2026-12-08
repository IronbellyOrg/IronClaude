afe8ea1b0f57e1fe9736bea25d8d59b98771f074
Review one task for spec compliance.

Task brief: ## Task 1: Create `src/superclaude/cli/sweep/scope.py`

Create the new file `src/superclaude/cli/sweep/scope.py`. It imports only the standard library (`dataclasses`, `os`, `pathlib`), so `models.py` can import it without a cycle.

Define `GIT_POINTER_LIMIT = 4096` (bytes read from a `.git` pointer file).

Define a frozen dataclass `ProjectScope` with the fields `root: Path` (the resolved `--root`), `main: Path | None` (M, the project's main checkout), `worktree_folder: Path | None` (W) and `reason: str | None = None` (why identity is unknown). Add a property `known` (true when `main` is not None) and a property `folders`: when known, the tuple `(root, main, worktree_folder)` without duplicates, all resolved; when unknown, `(root,)`. The root is always the first folder, so a root outside M and W is still inside its own scope. Add a method `contains(path: str | Path) -> bool` that resolves the path without requiring it to exist (a removed worktree's path must still count) and returns true when it is `is_relative_to` one of `folders`; an `OSError`, `RuntimeError` or `ValueError` while resolving returns false. Never use a string prefix test, so `worktrees/Alpha-x` is not inside `worktrees/Alpha`.

Define `project_scope(root: Path) -> ProjectScope`. Resolve `root`. If `root/.git` is a folder, M is `root`. If it is a file, read it with `(root / ".git").open("rb")` and at most `GIT_POINTER_LIMIT + 1` bytes; a longer file or an `OSError` (including `PermissionError`) gives unknown identity. The first line must start with `gitdir:`; the rest, stripped, is a path, resolved against `root` when relative. Accept only the shape `<X>/.git/worktrees/<name>` (`target.parent.name == "worktrees"` and `target.parent.parent.name == ".git"`) and only when `<X>/.git` is a folder; then M is `<X>`. Any other case gives unknown identity. W is `M.parent / "worktrees" / M.name`. When identity is unknown, `main` and `worktree_folder` are None and `reason` is exactly one of: `.git not readable`, `.git pointer too large`, `.git pointer has an unexpected shape`, `main checkout .git not found`.

Define `path_of_ident(ident: str | None) -> str | None`: the text after the first `::` of an identifier shaped `<id>::<absolute path>`, only when it starts with `/` and holds no NUL byte; otherwise None. This is the rule that `_worker_worktree_path` in `src/superclaude/cli/sweep/probes.py` (line 539) already applies to `worker.worktreeId`.

Define `ledger_entry_in_scope(entry: dict, scope: ProjectScope) -> bool`: true when `entry["live_worktree_ids"]` is missing, not a list, empty or yields no usable path (the Run is then judged later by the tie rule of Task 7); otherwise true only when at least one id's path (through `path_of_ident`) is contained in the scope. The ids are written by `ledger.decide` (`src/superclaude/cli/sweep/ledger.py`, line 140) as worker `resource.worktreeId` values.

Acceptance criteria (ids):
T1.AC1: `src/superclaude/cli/sweep/scope.py` exists, imports no other `superclaude` module, and `uv run python -c "import superclaude.cli.sweep.scope"` exits 0.
T1.AC2: `project_scope` on a root with a `.git` folder returns a known scope whose `main` is the root and whose `worktree_folder` is `root.parent / "worktrees" / root.name`; on a root whose `.git` file points at `<X>/.git/worktrees/<name>` (absolute or relative target) it returns `main == <X>` and `folders` holds the root, `<X>` and W; every other shape returns an unknown scope with `folders == (root,)` and one of the four exact `reason` strings.
T1.AC3: `contains` is true for the root even when the root lies outside M and W, false for a prefix sibling folder, for a symlink that resolves outside the folders and for a `..` path that escapes, and true for a path inside W that does not exist.
T1.AC4: `path_of_ident("<id>::/abs/path")` returns `/abs/path`; it returns None for no `::`, a relative path, a NUL byte and None.
Global constraints: - The sweep stays read-only: no new subprocess, no entry added to `ALLOWED_ORCA` or `ALLOWED_GIT` in `src/superclaude/cli/sweep/probes.py`, no new flag on `superclaude sweep run`, no new key anywhere in the JSON v1 output (the golden tests in `tests/sweep/test_cli_contract.py` pin the exact key sets, for example the 12 top-level keys and `scope` = `{runs, root, worktrees}`).
- `probes.collect(ctx, runs, root, budget)` keeps its signature. `ledger.py`, `classify.py` and the `worktree ps` / `worker-list` call order in `collect` are not changed.
- Edit source files under `src/superclaude/`, `tests/` and `docs/` only. Run `make sync-dev` for the `.claude/` copies and never stage anything under `.claude/`. Do not commit anything under `.dev/issues/`.
- Python commands use UV (`uv run pytest`, `uv run python -c`); never bare `python` or `pip`.
- Project identity rule used everywhere: a path belongs to the project when its resolved path is inside the project's main checkout M, its Orca worktree folder W (`W = M.parent / "worktrees" / M.name`) or is the `--root` itself (the root may be a linked worktree that lies outside both, for example one made with `git worktree add ../x`); a repo id never admits a path alone; anything that cannot be tied to the project is foreign and is not read.
- Trust rule for Runs: a Run named with `--run` is always printed (the person asked for it) and is read for its `worker-list` only unless it is tied; a Run from the ledger is kept only when at least one of its worker rows has a path inside the scope (it is tied); the bound Run (the one `bind_run` found) is trusted even when untied. Ready Tasks that have no worker are published for the bound Run only.
- The design that this plan implements is the local file `.dev/issues/1103/design/design-spec.md` (not committed); every task below repeats the rules it needs.
Start sha: afe8ea1b0f57e1fe9736bea25d8d59b98771f074
Diff against the start snapshot: The diff is saved in the file /tmp/impl1103_diff_T1.txt; read it. Touched files (Task 1 created): src/superclaude/cli/sweep/scope.py (new, untracked, full contents in that file; read the live file too).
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
