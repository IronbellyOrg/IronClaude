6d37b9095c08b6841b4ab336448857fd9daffbff
Review one task for spec compliance.

Task brief: ## Task 14: Rewrite the production comments and docstrings that call the checkout the worker's folder

Depends on: Task 4, Task 8, Task 13

Covers: REQ-1330002

Edit comments and docstrings only, no code, in three production files (design spec section 9, last rows):
- `src/superclaude/cli/engine/worker.py`: the comment at lines 62-65 ("The worker runs with cwd = the scanned checkout") becomes "The worker runs in `WORKER_CWD`; -I still ignores every PYTHON* variable and the user site"; the `_worker_env` docstring at lines 331-339 (the phrase "the worker's cwd" at line 335); the comments at lines 343-349, 363-364 and 369-371. Each says which half of a rule is meaning (a relative value keeps the caller's meaning, resolved against the controller's cwd) and which is safety (absolute entries into the checkout are dropped).
- `src/superclaude/cli/engine/contract.py:53`: the docstring of `ModuleContext` becomes "What a module gets for one attempt. A module never reads `Path.cwd()`; the checkout is `root`. A child a module starts names the checkout in its arguments (`git -C root`), never `cwd=root`."
- `src/superclaude/cli/engine/cli.py`: the module docstring (lines 1-6) gains one sentence that the worker runs in `/` and a root that holds `/` exits 1.

Acceptance criteria:
- A search of `src/superclaude/cli/engine` for the phrases "cwd = the scanned checkout", "the checkout as cwd" and "the worker's cwd" finds none that describe the checkout as the worker's folder.
- The docstring of `ModuleContext` states that a child a module starts never gets `cwd=root`, as the amended FR-012 does.
- `uv run pytest tests/engine -q` and `make lint` pass; the diff of this task contains no code change.

AC ids (Ti.ACk):
T14.AC1: A search of `src/superclaude/cli/engine` for the phrases "cwd = the scanned checkout", "the checkout as cwd" and "the worker's cwd" finds none that describe the checkout as the worker's folder.
T14.AC2: The docstring of `ModuleContext` states that a child a module starts never gets `cwd=root`, as the amended FR-012 does.
T14.AC3: `uv run pytest tests/engine -q` and `make lint` pass; the diff of this task contains no code change.
Global constraints: ## Constraints

- The source is the design spec snapshot `./source.md` (its last section, "Revision 1", lists the review findings this plan answers); tasks cite its section numbers (for example section 4.1) and decision ids (DR-1 to DR-13). Its failure ids F1 to F11 and requirement ids FR-1 to FR-10 are the design's own.
- No safeguard of `_worker_env` or `_clean_loader_vars` in `src/superclaude/cli/engine/worker.py` is removed or weakened; no new environment variable, command option, config file or process start is added to production code.
- `engine tick` stays unscheduled: no task writes a cron line or an installation step.
- Production budget (design DR-10): at most 25 counted lines added to `src/superclaude/cli/engine/worker.py` and about 45 across `worker.py`, `src/superclaude/cli/engine/state.py`, `src/superclaude/cli/engine/cli.py`, `src/superclaude/cli/sweep/commands.py` and `src/superclaude/cli/sweep/module.py`; counted as added non-comment, non-blank lines of `git diff`. It is a drift alarm, not a target.
- Edit only files under `src/superclaude/`, `tests/`, `docs/` and the one design-spec file named in Task 16; never edit mirrors under `.claude/`.
- Python and pytest are run through `uv run` only.
- Evidence a task owns goes under `./artifacts/` in this package. The design spec names `.dev/issues/1330/` for its recorded checks; this plan keeps them in `./artifacts/` (that folder is staged with the package), and the final report links them and names `.dev/issues/1330/` as superseded for them.
Start sha: 6d37b9095c08b6841b4ab336448857fd9daffbff
Diff against the start snapshot: 
--- file src/superclaude/cli/engine/worker.py ---
--- a/src/superclaude/cli/engine/worker.py
+++ b/src/superclaude/cli/engine/worker.py
@@ -61,10 +61,11 @@
 _TOKEN_OK = "abcdefghijklmnopqrstuvwxyz0123456789_"
 WORKER_PATH_VAR = "SUPERCLAUDE_ENGINE_PATH"
 WORKER_CWD = "/"  # the worker's working folder: never the scanned checkout (issue 1330)
-# The worker runs with cwd = the scanned checkout, so it starts as ``python -I -c <boot>``: -I ignores every
-# PYTHON* variable (PYTHONPATH, PYTHONHOME, PYTHONUSERBASE ...), the user site and the cwd, any of which
-# would otherwise resolve inside the checkout before engine code loads. The caller's PYTHONPATH, resolved
-# by ``_worker_env``, comes back through WORKER_PATH_VAR; the boot adds its absolute entries and runs ``main``.
+# The worker runs in ``WORKER_CWD`` and starts as ``python -I -c <boot>``: -I still ignores every PYTHON*
+# variable (PYTHONPATH, PYTHONHOME, PYTHONUSERBASE ...), the user site and the cwd, any of which could
+# otherwise resolve inside the checkout (through an absolute value) before engine code loads. The caller's
+# PYTHONPATH, resolved by ``_worker_env``, comes back through WORKER_PATH_VAR; the boot adds its absolute
+# entries and runs ``main``.
 _WORKER_BOOT = (
     "import os, sys; "
     f"sys.path[:0] = [p for p in os.environ.get({WORKER_PATH_VAR!r}, '').split(os.pathsep) if os.path.isabs(p)]; "
@@ -333,20 +334,22 @@
     """A copy of ``env`` (or of ``os.environ`` for ``None``) for the worker: ``PYTHONPATH`` carried, ``PATH`` and ``ORCA_CLI_COMMAND`` kept out of ``root``.
 
     The worker runs under ``python -I``, which ignores ``PYTHONPATH``; its boot reads ``WORKER_PATH_VAR``
-    instead (and ``-I`` also drops the user site, so the controller's own is carried the same way). The entries are resolved here, against the controller's cwd and never the scanned checkout
-    (the worker's cwd): empty elements are dropped, and a resolved entry that holds the path separator is
-    dropped (it would split in two). ``WORKER_PATH_VAR`` is always set, to an empty string when there is
-    nothing to carry, so a value inherited from the caller's shell is never trusted. The argument is
-    never changed.
+    instead (and ``-I`` also drops the user site, so the controller's own is carried the same way). Meaning:
+    a relative entry keeps the caller's meaning, so it is resolved here against the controller's cwd (the
+    worker's own folder is ``WORKER_CWD``): empty elements are dropped, and a resolved entry that holds the
+    path separator is dropped (it would split in two). ``WORKER_PATH_VAR`` is always set, to an empty string
+    when there is nothing to carry, so a value inherited from the caller's shell is never trusted. The
+    argument is never changed.
     """
     out = dict(os.environ if env is None else env)
     carried = [_absolute_entries(out.get("PYTHONPATH", "")), _user_site(root)]
     out[WORKER_PATH_VAR] = os.pathsep.join(p for p in carried if p)
-    # The worker's own children (Git, Orca) are found through PATH with the checkout as cwd, so nothing
-    # that lies inside the scanned checkout may be looked up: a relative PATH entry or ORCA_CLI_COMMAND is
-    # resolved here, against the controller's cwd, and every PATH entry (relative or absolute) that then
-    # lies at or under ``root`` is dropped, as is an ORCA_CLI_COMMAND path under it (the sweep's default
-    # ``orca-ide`` is then looked up). A bare command name still goes through the filtered PATH.
+    # The worker's own children (Git, Orca) are found through PATH. Meaning: a relative PATH entry or
+    # ORCA_CLI_COMMAND keeps the caller's meaning, so it is resolved here against the controller's cwd.
+    # Safety: the worker's folder is not the checkout, but that does not stop an absolute path into it, so
+    # every PATH entry (relative or absolute) that then lies at or under ``root`` is dropped, as is an
+    # ORCA_CLI_COMMAND path under it (the sweep's default ``orca-ide`` is then looked up). A bare command
+    # name still goes through the filtered PATH.
     # With nothing left the default path is used, filtered the same way (a root of ``/`` holds ``/bin``);
     # with still nothing, PATH names one entry that is no directory, since an empty PATH means the cwd.
     out["PATH"] = (
@@ -363,7 +366,8 @@
             out["ORCA_CLI_COMMAND"] = orca
     _clean_loader_vars(out, root)
     # Node (the Orca launcher) loads the files named by NODE_OPTIONS (``--require=./x.js``) before it reads
-    # its argv, with the checkout as cwd; nothing the worker needs is carried in it.
+    # its argv; an absolute file inside the checkout would still load whatever the working folder is, and
+    # nothing the worker needs is carried in it.
     out.pop("NODE_OPTIONS", None)
     for name in _CWD_RELATIVE_VARS:
         value = out.get(name)
@@ -372,9 +376,11 @@
     return out
 
 
-# The dynamic loader reads these before any Python code runs, so a relative entry would load a library
-# from the checkout (the worker's cwd). Directory lists split at the path separator; library lists also
-# at blanks, and a library given as a bare name is searched in the loader's own directories.
+# The dynamic loader reads these before any Python code runs. Meaning: a relative entry keeps the caller's
+# meaning, so it is made absolute against the controller's cwd. Safety: an entry inside the checkout is
+# dropped, because the worker's folder does not stop an absolute path into it. Directory lists split at
+# the path separator; library lists also at blanks, and a library given as a bare name is searched in the
+# loader's own directories.
 _LOADER_DIR_VARS = (
     "LD_LIBRARY_PATH",
     "LD_ORIGIN_PATH",

--- file src/superclaude/cli/engine/contract.py ---
--- a/src/superclaude/cli/engine/contract.py
+++ b/src/superclaude/cli/engine/contract.py
@@ -50,7 +50,10 @@
 
 @dataclass(frozen=True)
 class ModuleContext:
-    """What a module gets for one attempt. A module never reads ``Path.cwd()``."""
+    """What a module gets for one attempt. A module never reads ``Path.cwd()``; the checkout is ``root``.
+
+    A child a module starts names the checkout in its arguments (``git -C root``), never ``cwd=root``.
+    """
 
     now: datetime
     deadline: float  # a ``time.monotonic()`` value

--- file src/superclaude/cli/engine/cli.py ---
--- a/src/superclaude/cli/engine/cli.py
+++ b/src/superclaude/cli/engine/cli.py
@@ -2,7 +2,8 @@
 
 Nothing starts ``engine tick`` in Stage 1: no crontab line, no coordinator call and no automation
 change. ``tick`` never reads the working folder (the checkout comes from ``--root``) and prints one
-JSON object. ``status`` writes nothing, repairs nothing and takes no lock.
+JSON object. The worker runs in ``/``, and a root that holds ``/`` exits 1. ``status`` writes nothing,
+repairs nothing and takes no lock.
 """
 
 from __future__ import annotations

Codegraph context
index_state: fresh
checked_at: 2026-12-12T23:59:05Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1330
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1330
call codegraph only when index_state: fresh, never to widen scope
Q2b: comments and docstrings only; no symbol changed. The orchestrator compared the AST of the three files without docstrings against the start tree: all three are code-identical (./artifacts/t14-run.log, which also holds the phrase search, the tests/engine run and make lint; package evidence folder /home/coder/workspaces/worktrees/IronClaude/issue-1330/.dev/tasks/to-do/TASK-WF-designSpec-20261212-234656/artifacts/; you may read it, cite it as ./artifacts/t14-run.log:<line>). The stale comment at the old worker.py line 64 that Task 4's review noted is the first edit of this task.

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
