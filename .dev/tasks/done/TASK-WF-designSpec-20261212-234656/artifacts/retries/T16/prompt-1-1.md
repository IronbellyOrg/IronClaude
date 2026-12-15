f80fe626327e504564f706b93ea66d9a49f85a9f
Review one task for spec compliance.

Task brief: ## Task 16: Amend FR-012 and name both copies

Depends on: Task 4

Covers: REQ-1330002

Edit `.dev/tasks/done/TASK-WF-designSpec-20261211-122459/source.md` at line 146, the Notes cell of the `ModuleContext` row: replace the clause "a child process it starts gets `cwd=root` (FR-012)" with the amended text from section 9 of `./source.md`: "A module never calls `Path.cwd()` or `_check_root(None)` on the tick path. The worker runs with `/` as its working folder, never a folder at or under the checkout, and a root that holds `/` is refused; the checkout reaches a module only as the absolute `ctx.root`, from the worker's `--root`. A child process a module starts names the checkout in its arguments (`git -C <root>`, Orca by id) and inherits the worker's folder; it is never started with `cwd=root` (FR-012, amended by issue 1330)." Line 166 of that file cites FR-012 for `schedule.is_due` only and stays unchanged. The original row in `.dev/brainstorms/20261211-020327-sweep-engine/merged-requirements.md` (line 291, in the issue-1210 worktree) is another session's untracked file and is not edited.

Also write `./artifacts/fr-012-copies.md` in this package: two lines naming each copy (path and line), saying which one was amended (the tracked `source.md:146`) and which was not (the untracked original), so the pull request body can name both.

Acceptance criteria:
- FR-012 describes the new rule: the amended cell in the tracked design-spec source says the worker runs in `/`, that the checkout reaches a module only as `ctx.root`, and that a child is never started with `cwd=root`.
- `./artifacts/fr-012-copies.md` names both copies and which one is amended.
- Only the one cell of line 146 changed in that file (`git diff` of that file shows one changed line).

AC ids (Ti.ACk):
T16.AC1: FR-012 describes the new rule: the amended cell in the tracked design-spec source says the worker runs in `/`, that the checkout reaches a module only as `ctx.root`, and that a child is never started with `cwd=root`.
T16.AC2: `./artifacts/fr-012-copies.md` names both copies and which one is amended.
T16.AC3: Only the one cell of line 146 changed in that file (`git diff` of that file shows one changed line).
Global constraints: ## Constraints

- The source is the design spec snapshot `./source.md` (its last section, "Revision 1", lists the review findings this plan answers); tasks cite its section numbers (for example section 4.1) and decision ids (DR-1 to DR-13). Its failure ids F1 to F11 and requirement ids FR-1 to FR-10 are the design's own.
- No safeguard of `_worker_env` or `_clean_loader_vars` in `src/superclaude/cli/engine/worker.py` is removed or weakened; no new environment variable, command option, config file or process start is added to production code.
- `engine tick` stays unscheduled: no task writes a cron line or an installation step.
- Production budget (design DR-10): at most 25 counted lines added to `src/superclaude/cli/engine/worker.py` and about 45 across `worker.py`, `src/superclaude/cli/engine/state.py`, `src/superclaude/cli/engine/cli.py`, `src/superclaude/cli/sweep/commands.py` and `src/superclaude/cli/sweep/module.py`; counted as added non-comment, non-blank lines of `git diff`. It is a drift alarm, not a target.
- Edit only files under `src/superclaude/`, `tests/`, `docs/` and the one design-spec file named in Task 16; never edit mirrors under `.claude/`.
- Python and pytest are run through `uv run` only.
- Evidence a task owns goes under `./artifacts/` in this package. The design spec names `.dev/issues/1330/` for its recorded checks; this plan keeps them in `./artifacts/` (that folder is staged with the package), and the final report links them and names `.dev/issues/1330/` as superseded for them.
Start sha: f80fe626327e504564f706b93ea66d9a49f85a9f
Diff against the start snapshot: 
--- file .dev/tasks/done/TASK-WF-designSpec-20261211-122459/source.md ---
--- a/.dev/tasks/done/TASK-WF-designSpec-20261211-122459/source.md
+++ b/.dev/tasks/done/TASK-WF-designSpec-20261211-122459/source.md
@@ -143,7 +143,7 @@
 |---|---|---|
 | `Allowlist` (frozen dataclass) | `orca: tuple[tuple[str, ...], ...]`, `git: tuple[...]`, `check_orca: Callable | None`, `check_git: Callable | None` | The sweep holds `probes.ALLOWED_ORCA` and `probes.ALLOWED_GIT` as the same objects, not copies. |
 | `ModuleSpec` (frozen) | `name`, `module`, `trigger` (`"engine-tick"` or `"orca-automation"`), `cadence_s`, `timeout_s`, `allowlist` | Sweep: `engine-tick`, 300, 100.0. Asks: `orca-automation`, 300, 120.0 (today's `net.PRECHECK_TIMEOUT_S`). No `command` and no `state_files` field: no Stage 1 caller reads them (FR-025). |
-| `ModuleContext` (frozen) | `now`, `deadline` (`time.monotonic()` value), `root` (resolved checkout), `state_dir`, `params` | A module never calls `Path.cwd()` or `_check_root(None)` on the tick path; a child process it starts gets `cwd=root` (FR-012). |
+| `ModuleContext` (frozen) | `now`, `deadline` (`time.monotonic()` value), `root` (resolved checkout), `state_dir`, `params` | A module never calls `Path.cwd()` or `_check_root(None)` on the tick path. The worker runs with `/` as its working folder, never a folder at or under the checkout, and a root that holds `/` is refused; the checkout reaches a module only as the absolute `ctx.root`, from the worker's `--root`. A child process a module starts names the checkout in its arguments (`git -C <root>`, Orca by id) and inherits the worker's folder; it is never started with `cwd=root` (FR-012, amended by issue 1330). |
 | `ModuleOutput` (frozen) | `ok`, `payload` (JSON-ready dict or None), `reason`, `exit_code` | `exit_code` is what the calling command exits with: `check`'s 0 or 1 for asks. |
 | `Module` (Protocol) | `gather(ctx)`, `ingest(raw, ctx)`, `process(rows, ctx)`, `output(result, ctx)` | No base class, no metaclass, no decorator registration. In Stage 1 `ingest` is the identity for both modules (the split is FU-3). |
 

--- file .dev/tasks/to-do/TASK-WF-designSpec-20261212-234656/artifacts/fr-012-copies.md ---
--- a/.dev/tasks/to-do/TASK-WF-designSpec-20261212-234656/artifacts/fr-012-copies.md
+++ b/.dev/tasks/to-do/TASK-WF-designSpec-20261212-234656/artifacts/fr-012-copies.md
@@ -0,0 +1,4 @@
+# FR-012 copies (issue 1330)
+
+- Amended: `.dev/tasks/done/TASK-WF-designSpec-20261211-122459/source.md:146` (tracked in this repository), the Notes cell of the `ModuleContext` row; it now says the worker runs in `/`, the checkout reaches a module only as `ctx.root`, and a child is never started with `cwd=root`.
+- Not amended: `.dev/brainstorms/20261211-020327-sweep-engine/merged-requirements.md:291`, the original FR-012 row, found in the issue-1210 worktree at `/home/coder/workspaces/worktrees/IronClaude/issue-1210/` (another session's untracked file, not in this repository); it keeps the old wording until its owner decides.

Codegraph context
index_state: fresh
checked_at: 2026-12-12T23:59:05Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1330
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1330
call codegraph only when index_state: fresh, never to widen scope
Q2b: documentation only; no code symbol. Source of the amended text: section 9 of ./source.md in the package (/home/coder/workspaces/worktrees/IronClaude/issue-1330/.dev/tasks/to-do/TASK-WF-designSpec-20261212-234656/source.md). `git diff --numstat` of the amended file is in ./artifacts/t16-run.log in the package artifacts folder (you may read it): one added and one removed line. Line 166 of the amended file (FR-012 cited for schedule.is_due) is unchanged. The other FR-012 copy is outside this repository (the issue-1210 worktree, /home/coder/workspaces/worktrees/IronClaude/issue-1210/.dev/brainstorms/20261211-020327-sweep-engine/merged-requirements.md line 291, untracked there); you may read it to confirm it exists but the plan forbids editing it.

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
