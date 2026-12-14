a740ba9538363e52a9db0ae4b97c90f5643de110
Review one task for spec compliance.

Task brief: ## Task 3: Add `state_base` and make `engine_dir` use it

Edit `src/superclaude/cli/engine/state.py`: add `state_base(state_home: str | os.PathLike | None = None) -> Path` above `engine_dir` (line 129) and change `engine_dir` to return `state_base(state_home) / "superclaude" / "engine" / key`. Source: design spec sections 4.2 and 5.4.

`state_base` takes a non-empty `state_home`, else a non-empty `XDG_STATE_HOME` of the process environment, else `~/.local/state` (the current logic at lines 129-133), and returns `Path(os.path.abspath(...))`. It does no tilde expansion, because no reader of `XDG_STATE_HOME` expands one (`state.py:131`, `src/superclaude/cli/sweep/ledger.py:371`, `src/superclaude/cli/asks/store.py:44`), and does no I/O. The signature of `engine_dir` and of `module_state_path` (line 136) does not change. Dependents that must keep working: `tick_lock` (`src/superclaude/cli/engine/schedule.py:41`), `module_state_path` (`state.py:139`), `engine status` (`src/superclaude/cli/engine/cli.py:96`) and the tests in `tests/engine/test_schedule.py`, `tests/engine/test_state_record.py`, `tests/engine/test_cli.py` and `tests/engine/test_worker.py`.

Add unit tests to `tests/engine/test_state_record.py`: an explicit relative `state_home`, a relative `XDG_STATE_HOME` with no `state_home`, and the default home (HOME moved to `tmp_path`, `XDG_STATE_HOME` unset) each give an absolute `Path`; an explicit value wins over `XDG_STATE_HOME`; an empty `state_home` and an empty `XDG_STATE_HOME` fall through to the next source.

Acceptance criteria:
- `state_base` returns an absolute path in each of the cases above, and `engine_dir(key, state_home)` equals `state_base(state_home) / "superclaude" / "engine" / key`.
- `uv run pytest tests/engine/test_state_record.py tests/engine/test_schedule.py tests/engine/test_cli.py -q` passes with no assertion changed.
- The production diff of this task is about 7 lines in `state.py` and nothing else.

AC ids (Ti.ACk):
T3.AC1: `state_base` returns an absolute path in each of the cases above, and `engine_dir(key, state_home)` equals `state_base(state_home) / "superclaude" / "engine" / key`.
T3.AC2: `uv run pytest tests/engine/test_state_record.py tests/engine/test_schedule.py tests/engine/test_cli.py -q` passes with no assertion changed.
T3.AC3: The production diff of this task is about 7 lines in `state.py` and nothing else.
Global constraints: ## Constraints

- The source is the design spec snapshot `./source.md` (its last section, "Revision 1", lists the review findings this plan answers); tasks cite its section numbers (for example section 4.1) and decision ids (DR-1 to DR-13). Its failure ids F1 to F11 and requirement ids FR-1 to FR-10 are the design's own.
- No safeguard of `_worker_env` or `_clean_loader_vars` in `src/superclaude/cli/engine/worker.py` is removed or weakened; no new environment variable, command option, config file or process start is added to production code.
- `engine tick` stays unscheduled: no task writes a cron line or an installation step.
- Production budget (design DR-10): at most 25 counted lines added to `src/superclaude/cli/engine/worker.py` and about 45 across `worker.py`, `src/superclaude/cli/engine/state.py`, `src/superclaude/cli/engine/cli.py`, `src/superclaude/cli/sweep/commands.py` and `src/superclaude/cli/sweep/module.py`; counted as added non-comment, non-blank lines of `git diff`. It is a drift alarm, not a target.
- Edit only files under `src/superclaude/`, `tests/`, `docs/` and the one design-spec file named in Task 16; never edit mirrors under `.claude/`.
- Python and pytest are run through `uv run` only.
- Evidence a task owns goes under `./artifacts/` in this package. The design spec names `.dev/issues/1330/` for its recorded checks; this plan keeps them in `./artifacts/` (that folder is staged with the package), and the final report links them and names `.dev/issues/1330/` as superseded for them.
Start sha: a740ba9538363e52a9db0ae4b97c90f5643de110
Diff against the start snapshot: 
--- file src/superclaude/cli/engine/state.py ---
--- a/src/superclaude/cli/engine/state.py
+++ b/src/superclaude/cli/engine/state.py
@@ -126,11 +126,19 @@
     return hashlib.sha256(str(Path(root).resolve()).encode("utf-8")).hexdigest()
 
 
+def state_base(state_home: str | os.PathLike | None = None) -> Path:
+    """The absolute folder that holds ``superclaude/engine``: ``state_home``, else ``$XDG_STATE_HOME``, else ``~/.local/state``.
+
+    A relative value is made absolute against the process's own cwd. No tilde is expanded (no
+    reader of ``XDG_STATE_HOME`` expands one) and nothing is read from disk.
+    """
+    home = state_home or os.environ.get("XDG_STATE_HOME")
+    return Path(os.path.abspath(home or Path.home() / ".local" / "state"))
+
+
 def engine_dir(key: str, state_home: str | os.PathLike | None = None) -> Path:
     """``$XDG_STATE_HOME/superclaude/engine/<root-key>/`` (the engine writes nowhere else)."""
-    home = state_home or os.environ.get("XDG_STATE_HOME")
-    base = Path(home) if home else Path.home() / ".local" / "state"
-    return base / "superclaude" / "engine" / key
+    return state_base(state_home) / "superclaude" / "engine" / key
 
 
 def module_state_path(

--- file tests/engine/test_state_record.py ---
--- a/tests/engine/test_state_record.py
+++ b/tests/engine/test_state_record.py
@@ -298,3 +298,50 @@
     assert interrupted.last_success_at == previous.last_success_at
     assert interrupted.last_complete_scan_at == previous.last_complete_scan_at
     assert interrupted.failure_count == 4
+
+
+# --- the state base is always an absolute path (issue 1330) ---------------------------------
+
+
+def test_an_explicit_relative_state_home_gives_an_absolute_base(tmp_path, monkeypatch):
+    monkeypatch.chdir(tmp_path)
+
+    assert state.state_base("rel") == tmp_path / "rel"
+
+
+def test_a_relative_xdg_state_home_gives_an_absolute_base(tmp_path, monkeypatch):
+    monkeypatch.chdir(tmp_path)
+    monkeypatch.setenv("XDG_STATE_HOME", "rel")
+
+    assert state.state_base() == tmp_path / "rel"
+
+
+def test_the_default_home_gives_an_absolute_base(tmp_path, monkeypatch):
+    monkeypatch.setenv("HOME", str(tmp_path))
+    monkeypatch.delenv("XDG_STATE_HOME", raising=False)
+
+    assert state.state_base() == tmp_path / ".local" / "state"
+
+
+def test_an_explicit_state_home_wins_over_xdg_state_home(tmp_path, monkeypatch):
+    monkeypatch.setenv("XDG_STATE_HOME", str(tmp_path / "xdg"))
+
+    assert state.state_base(tmp_path / "mine") == tmp_path / "mine"
+
+
+def test_empty_values_fall_through_to_the_next_source(tmp_path, monkeypatch):
+    monkeypatch.setenv("HOME", str(tmp_path))
+    monkeypatch.setenv("XDG_STATE_HOME", str(tmp_path / "xdg"))
+    assert state.state_base("") == tmp_path / "xdg"
+
+    monkeypatch.setenv("XDG_STATE_HOME", "")
+    assert state.state_base("") == tmp_path / ".local" / "state"
+
+
+def test_the_engine_folder_is_under_the_state_base(tmp_path, monkeypatch):
+    monkeypatch.chdir(tmp_path)
+
+    assert (
+        state.engine_dir("k", "rel")
+        == state.state_base("rel") / "superclaude" / "engine" / "k"
+    )

Codegraph context
index_state: fresh
checked_at: 2026-12-12T23:59:05Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1330
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1330
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents of the changed symbol engine_dir (rows are leads, call sites not re-confirmed by the orchestrator) that are not in the diff: tick_lock (src/superclaude/cli/engine/schedule.py:30), module_state_path (src/superclaude/cli/engine/state.py:144, same file, unchanged). The helper tests of tests/engine/test_schedule.py, tests/engine/test_cli.py and tests/engine/test_worker.py use engine_dir through these.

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
