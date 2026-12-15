1b5a05c9045a6e0fe23ead248f7ddcc0a2f2a721
Review one task for spec compliance.

Task brief: ## Task 4: Start the worker in `/` through `worker_cwd`

Depends on: Task 2, Task 3

Covers: REQ-1330001

Edit `src/superclaude/cli/engine/worker.py`: add `WORKER_CWD = "/"` beside `WORKER_PATH_VAR` (line 61); add `class UntrustedCwd(ValueError)`; add `worker_cwd(root: str | os.PathLike) -> str`; import `state_base` in the import block of lines 42-51; and wire `run_tick` (line 443). Source: design spec sections 4.1, 5.1 and DR-1 to DR-4.

`worker_cwd` checks in this order and raises `UntrustedCwd` with exactly one of three fixed message tokens: `_inside(WORKER_CWD, root)` (line 424) gives `root_holds_cwd`; an `os.stat(WORKER_CWD).st_uid` that is not in `{0, os.geteuid()}` gives `cwd_not_owned`; `st_mode & 0o022` gives `cwd_group_or_other_writable`; otherwise it returns `WORKER_CWD`. One `os.stat`, no writes. The message never holds a path or an environment value. An `os.stat` that fails (an unreadable `/`) is not turned into one of the tokens: its `OSError` propagates and the controller exits 1 with the class name only. In `run_tick`, after `resolved = Path(root).resolve()` (line 462): `cwd = worker_cwd(resolved)`, then `state_home = state_base(state_home)` (one rebinding, so the lock at line 465, the plan at 470, `worker_argv` at 477 and the summary at 492 read the absolute value with no further edit), then the existing `with tick_lock(...)`; and replace `cwd=resolved` (line 482) by `cwd=cwd`. `run_tick`'s signature, `worker_argv` and `main` do not change. Dependents: `tick_command` (`src/superclaude/cli/engine/cli.py:56`) and the helpers `tick`, `tick_with` and `tools_seen` of `tests/engine/test_worker.py`.

Also change the one existing assertion that pins the old cwd: `tests/engine/test_cli.py:129`, `assert seen == {"root": str(where.root), "cwd": str(where.root)}`, becomes `"cwd": "/"`.

Acceptance criteria:
- The worker starts from a trusted working directory outside the scanned checkout: the `where` fake of `tests/engine/test_cli.py` records `cwd == "/"` and the absolute resolved checkout as `root`, so each module receives the checkout root explicitly.
- A relative executable or startup option placed in the checkout is never used: the proof tests of Task 2 pass in both cleaning modes (every proof case, and the negative control); save `uv run pytest tests/engine/test_worker.py -k "relative_executable_or_startup_file or probe_runs" -q -rs` to `./artifacts/proof-passes-after-change.log`, which shows the five never-skip cases and the negative control passed, and the `bash_env` and `node_options` cases executed (or, where `bash` or `node` is missing on this host, the skip reason).
- Restoring only `cwd=resolved` in the `Popen` call makes the `relative_executable` case fail again (the revert check, run once by hand and noted in the log).
- `uv run pytest tests/engine -q` passes, including the kill-point, overlap, nothing-due (`tests/engine/test_cli.py:101-115`) and `_worker_env` tests with their assertions unchanged.
- The `worker.py` diff of this task and Task 8 together stays within 25 counted added lines.

AC ids (Ti.ACk):
T4.AC1: The worker starts from a trusted working directory outside the scanned checkout: the `where` fake of `tests/engine/test_cli.py` records `cwd == "/"` and the absolute resolved checkout as `root`, so each module receives the checkout root explicitly.
T4.AC2: A relative executable or startup option placed in the checkout is never used: the proof tests of Task 2 pass in both cleaning modes (every proof case, and the negative control); save `uv run pytest tests/engine/test_worker.py -k "relative_executable_or_startup_file or probe_runs" -q -rs` to `./artifacts/proof-passes-after-change.log`, which shows the five never-skip cases and the negative control passed, and the `bash_env` and `node_options` cases executed (or, where `bash` or `node` is missing on this host, the skip reason).
T4.AC3: Restoring only `cwd=resolved` in the `Popen` call makes the `relative_executable` case fail again (the revert check, run once by hand and noted in the log).
T4.AC4: `uv run pytest tests/engine -q` passes, including the kill-point, overlap, nothing-due (`tests/engine/test_cli.py:101-115`) and `_worker_env` tests with their assertions unchanged.
T4.AC5: The `worker.py` diff of this task and Task 8 together stays within 25 counted added lines.
Global constraints: ## Constraints

- The source is the design spec snapshot `./source.md` (its last section, "Revision 1", lists the review findings this plan answers); tasks cite its section numbers (for example section 4.1) and decision ids (DR-1 to DR-13). Its failure ids F1 to F11 and requirement ids FR-1 to FR-10 are the design's own.
- No safeguard of `_worker_env` or `_clean_loader_vars` in `src/superclaude/cli/engine/worker.py` is removed or weakened; no new environment variable, command option, config file or process start is added to production code.
- `engine tick` stays unscheduled: no task writes a cron line or an installation step.
- Production budget (design DR-10): at most 25 counted lines added to `src/superclaude/cli/engine/worker.py` and about 45 across `worker.py`, `src/superclaude/cli/engine/state.py`, `src/superclaude/cli/engine/cli.py`, `src/superclaude/cli/sweep/commands.py` and `src/superclaude/cli/sweep/module.py`; counted as added non-comment, non-blank lines of `git diff`. It is a drift alarm, not a target.
- Edit only files under `src/superclaude/`, `tests/`, `docs/` and the one design-spec file named in Task 16; never edit mirrors under `.claude/`.
- Python and pytest are run through `uv run` only.
- Evidence a task owns goes under `./artifacts/` in this package. The design spec names `.dev/issues/1330/` for its recorded checks; this plan keeps them in `./artifacts/` (that folder is staged with the package), and the final report links them and names `.dev/issues/1330/` as superseded for them.
Start sha: 1b5a05c9045a6e0fe23ead248f7ddcc0a2f2a721
Diff against the start snapshot: 
--- file src/superclaude/cli/engine/worker.py ---
--- a/src/superclaude/cli/engine/worker.py
+++ b/src/superclaude/cli/engine/worker.py
@@ -47,6 +47,7 @@
     read_module_state,
     root_key,
     start_attempt,
+    state_base,
     write_module_state,
 )
 
@@ -59,6 +60,7 @@
 WORKER_ENTRY = "superclaude.cli.engine.worker"
 _TOKEN_OK = "abcdefghijklmnopqrstuvwxyz0123456789_"
 WORKER_PATH_VAR = "SUPERCLAUDE_ENGINE_PATH"
+WORKER_CWD = "/"  # the worker's working folder: never the scanned checkout (issue 1330)
 # The worker runs with cwd = the scanned checkout, so it starts as ``python -I -c <boot>``: -I ignores every
 # PYTHON* variable (PYTHONPATH, PYTHONHOME, PYTHONUSERBASE ...), the user site and the cwd, any of which
 # would otherwise resolve inside the checkout before engine code loads. The caller's PYTHONPATH, resolved
@@ -440,6 +442,27 @@
     )
 
 
+class UntrustedCwd(ValueError):
+    """``WORKER_CWD`` cannot be the worker's folder; the message is one fixed token, never a path."""
+
+
+def worker_cwd(root: str | os.PathLike) -> str:
+    """``WORKER_CWD`` when the worker may start there, else ``UntrustedCwd``.
+
+    Refused: a ``root`` that holds ``/`` (``root_holds_cwd``), a ``/`` that is neither root's nor the
+    engine user's (``cwd_not_owned``) and a ``/`` that group or others can write
+    (``cwd_group_or_other_writable``). One ``stat``; an unreadable ``/`` raises its ``OSError``.
+    """
+    if _inside(WORKER_CWD, root):
+        raise UntrustedCwd("root_holds_cwd")
+    top = os.stat(WORKER_CWD)
+    if top.st_uid not in (0, os.geteuid()):
+        raise UntrustedCwd("cwd_not_owned")
+    if top.st_mode & 0o022:
+        raise UntrustedCwd("cwd_group_or_other_writable")
+    return WORKER_CWD
+
+
 def run_tick(
     root: str | os.PathLike,
     *,
@@ -461,6 +484,9 @@
     grace = KILL_GRACE_S if kill_grace_s is None else kill_grace_s
     resolved = Path(root).resolve()
     key = root_key(resolved)
+    cwd = worker_cwd(resolved)
+    # one absolute value for the lock, the plan and the worker
+    state_home = state_base(state_home)
     try:
         with tick_lock(key, state_home) as lock_fd:
             if specs is None:
@@ -479,7 +505,7 @@
             )
             proc = subprocess.Popen(
                 argv,
-                cwd=resolved,
+                cwd=cwd,
                 env=_worker_env(env, resolved),
                 stdin=subprocess.DEVNULL,
                 stdout=subprocess.DEVNULL,

--- file tests/engine/test_cli.py ---
--- a/tests/engine/test_cli.py
+++ b/tests/engine/test_cli.py
@@ -126,7 +126,7 @@
         state.root_key(where.root), "fake", where.xdg
     ).parent
     seen = json.loads((folder / "where.json").read_text())
-    assert seen == {"root": str(where.root), "cwd": str(where.root)}
+    assert seen == {"root": str(where.root), "cwd": "/"}
 
 
 def test_a_held_lock_gives_skipped_overlap_and_reads_nothing(where, fake):

Codegraph context
index_state: fresh
checked_at: 2026-12-12T23:59:05Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1330
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1330
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents of the changed symbol run_tick (rows are leads, call sites not re-confirmed by the orchestrator) that are not in the diff: tick_command (src/superclaude/cli/engine/cli.py:45, the handler of `engine tick`; its refusal output is Task 5, not this task). Test helpers tick, tick_with and tools_seen of tests/engine/test_worker.py call run_tick and were run unchanged: the full tests/engine run is in ./artifacts/t4-run.log (package evidence file, cite it as ./artifacts/t4-run.log:<line>). The proof logs are ./artifacts/proof-passes-after-change.log and ./artifacts/proof-fails-before-change.log in the same package folder, which is /home/coder/workspaces/worktrees/IronClaude/issue-1330/.dev/tasks/to-do/TASK-WF-designSpec-20261212-234656/artifacts/ (you may read those three files; not the retries folder).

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
