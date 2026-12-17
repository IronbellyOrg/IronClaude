240be9ea15d18498d9b25b04f54abbc753e46251
Review one task for spec compliance.

Task brief: ## Task 6: Add the fail-closed and boundary tests for `worker_cwd`

Depends on: Task 4

Covers: REQ-1330001

Add tests to `tests/engine/test_worker.py` (design spec sections 7 and 8.3, F1 to F4). Never change the mode of the real `/`; patch `os.stat` as seen from `superclaude.cli.engine.worker` instead. That patch replaces the global `os.stat` (the module does `import os`, `worker.py:24`), so the fake returns the mocked metadata only for the path `/` and calls the real `os.stat` for every other path, which keeps `Path.is_dir`, `mkdir` and the tick lock working.
- `test_worker_cwd_refuses_a_root_that_holds_it`: `worker.run_tick("/", specs=[spec_for("ok")], state_home=<tmp folder>)` raises `UntrustedCwd` with the token `root_holds_cwd`, and `engine_dir(root_key("/"), <tmp folder>)` does not exist.
- Mocked-metadata tests: an owner that is neither 0 nor `os.geteuid()` gives `cwd_not_owned`; mode `0o775` gives `cwd_group_or_other_writable`; owner 0 with mode `0o755` is accepted; an unreadable `/` (the patched `os.stat` raises `OSError` for `/`) makes `run_tick` raise that `OSError` (not `UntrustedCwd`) and starts no worker.
- On every refusal `subprocess.Popen` is never called and no module record is written (patch `subprocess.Popen` to fail the test if called).
- `test_the_lock_is_free_after_a_failed_spawn`: patch `subprocess.Popen` to raise `OSError`, call `run_tick`, expect the exception, then take `schedule.tick_lock(where.key, where.home)` and expect it to succeed.
- A tick through a symlinked root (a symlink to `where.root`) records the same cwd `/` and the same absolute `root` as the real path.
- With a state home inside the checkout the worker cwd is still `/`.

Acceptance criteria:
- Each of the three causes is raised with its own token, the accepted case returns `/`, and an unreadable `/` raises `OSError` and starts no worker.
- A refused or failed tick leaves the tick lock free and writes no module record.
- `uv run pytest tests/engine/test_worker.py -q` passes with no existing assertion changed.

AC ids (Ti.ACk):
T6.AC1: Each of the three causes is raised with its own token, the accepted case returns `/`, and an unreadable `/` raises `OSError` and starts no worker.
T6.AC2: A refused or failed tick leaves the tick lock free and writes no module record.
T6.AC3: `uv run pytest tests/engine/test_worker.py -q` passes with no existing assertion changed.
Global constraints: ## Constraints

- The source is the design spec snapshot `./source.md` (its last section, "Revision 1", lists the review findings this plan answers); tasks cite its section numbers (for example section 4.1) and decision ids (DR-1 to DR-13). Its failure ids F1 to F11 and requirement ids FR-1 to FR-10 are the design's own.
- No safeguard of `_worker_env` or `_clean_loader_vars` in `src/superclaude/cli/engine/worker.py` is removed or weakened; no new environment variable, command option, config file or process start is added to production code.
- `engine tick` stays unscheduled: no task writes a cron line or an installation step.
- Production budget (design DR-10): at most 25 counted lines added to `src/superclaude/cli/engine/worker.py` and about 45 across `worker.py`, `src/superclaude/cli/engine/state.py`, `src/superclaude/cli/engine/cli.py`, `src/superclaude/cli/sweep/commands.py` and `src/superclaude/cli/sweep/module.py`; counted as added non-comment, non-blank lines of `git diff`. It is a drift alarm, not a target.
- Edit only files under `src/superclaude/`, `tests/`, `docs/` and the one design-spec file named in Task 16; never edit mirrors under `.claude/`.
- Python and pytest are run through `uv run` only.
- Evidence a task owns goes under `./artifacts/` in this package. The design spec names `.dev/issues/1330/` for its recorded checks; this plan keeps them in `./artifacts/` (that folder is staged with the package), and the final report links them and names `.dev/issues/1330/` as superseded for them.
Start sha: 240be9ea15d18498d9b25b04f54abbc753e46251
Diff against the start snapshot: 
--- file tests/engine/test_worker.py ---
--- a/tests/engine/test_worker.py
+++ b/tests/engine/test_worker.py
@@ -1122,3 +1122,140 @@
     assert done.returncode == 0
     assert done.stdout == b""
     assert read(where).status == "success"
+
+
+# --- the worker's working folder is refused when it cannot be trusted (issue 1330) ----------------
+
+
+@pytest.fixture
+def no_worker(monkeypatch):
+    def refuse(*args, **kw):
+        raise AssertionError("a worker was started")
+
+    monkeypatch.setattr(subprocess, "Popen", refuse)
+
+
+def patch_root_stat(monkeypatch, *, uid=0, mode=0o40755, error=None):
+    """Make ``os.stat("/")`` report this metadata; every other path keeps the real answer."""
+    real = os.stat
+
+    def fake(path, *args, **kw):
+        if str(path) != "/":
+            return real(path, *args, **kw)
+        if error is not None:
+            raise error
+        return type("S", (), {"st_uid": uid, "st_mode": mode})()
+
+    monkeypatch.setattr(os, "stat", fake)
+
+
+def tick_ok(where, root=None, **kw):
+    return worker.run_tick(
+        where.root if root is None else root,
+        specs=[spec_for("ok")],
+        refs=["fake_modules:S_ok"],
+        state_home=where.home,
+        env=ENV,
+        **kw,
+    )
+
+
+def test_worker_cwd_refuses_a_root_that_holds_it(tmp_path, no_worker):
+    with pytest.raises(worker.UntrustedCwd) as refused:
+        worker.run_tick("/", specs=[spec_for("ok")], state_home=tmp_path)
+
+    assert str(refused.value) == "root_holds_cwd"
+    assert not state.engine_dir(state.root_key("/"), tmp_path).exists()
+
+
+@pytest.mark.parametrize(
+    ("uid", "mode", "token"),
+    [
+        (os.geteuid() + 4242, 0o40755, "cwd_not_owned"),
+        (0, 0o40775, "cwd_group_or_other_writable"),
+        (0, 0o40757, "cwd_group_or_other_writable"),
+        (os.geteuid() + 4242, 0o40777, "cwd_not_owned"),  # the owner is checked first
+    ],
+)
+def test_worker_cwd_gives_one_token_per_cause(
+    where, monkeypatch, no_worker, uid, mode, token
+):
+    patch_root_stat(monkeypatch, uid=uid, mode=mode)
+
+    with pytest.raises(worker.UntrustedCwd) as refused:
+        tick_ok(where)
+
+    assert str(refused.value) == token
+    assert not where.path.exists()  # no module record
+    assert not state.engine_dir(where.key, where.home).exists()  # and no lock file
+
+
+@pytest.mark.parametrize("uid", [0, os.geteuid()])
+def test_worker_cwd_accepts_a_slash_owned_by_root_or_the_engine_user(
+    where, monkeypatch, uid
+):
+    patch_root_stat(monkeypatch, uid=uid, mode=0o40755)
+
+    assert worker.worker_cwd(where.root) == "/"
+
+
+def test_an_unreadable_slash_raises_its_os_error_and_starts_no_worker(
+    where, monkeypatch, no_worker
+):
+    patch_root_stat(monkeypatch, error=PermissionError(13, "denied"))
+
+    with pytest.raises(OSError) as failed:
+        tick_ok(where)
+
+    assert not isinstance(failed.value, worker.UntrustedCwd)
+    assert not where.path.exists()
+
+
+def test_the_lock_is_free_after_a_failed_spawn(where, monkeypatch):
+    trusted_root_or_skip()
+
+    def cannot_start(*args, **kw):
+        raise OSError("no spawn")
+
+    monkeypatch.setattr(subprocess, "Popen", cannot_start)
+    with pytest.raises(OSError):
+        tick_ok(where)
+
+    # TickBusy would be raised here if the lock were still held
+    with schedule.tick_lock(where.key, where.home):
+        pass
+
+
+def test_a_tick_through_a_symlinked_root_records_the_same_cwd_and_root(where, tmp_path):
+    trusted_root_or_skip()
+    link = tmp_path / "link"
+    link.symlink_to(where.root)
+
+    result = worker.run_tick(
+        link,
+        specs=[spec_for("where")],
+        refs=["fake_modules:S_where"],
+        state_home=where.home,
+        env=ENV,
+    )
+
+    assert ran_ok(result)
+    seen = json.loads((where.path.parent / "where.json").read_text())
+    assert seen == {"root": str(where.root.resolve()), "cwd": "/"}
+
+
+def test_a_state_home_inside_the_checkout_leaves_the_cwd_at_slash(where):
+    trusted_root_or_skip()
+    inside = where.root / ".state"
+
+    result = worker.run_tick(
+        where.root,
+        specs=[spec_for("where")],
+        refs=["fake_modules:S_where"],
+        state_home=inside,
+        env=ENV,
+    )
+
+    assert ran_ok(result)
+    folder = state.module_state_path(where.key, "fake", inside).parent
+    assert json.loads((folder / "where.json").read_text())["cwd"] == "/"

Codegraph context
index_state: fresh
checked_at: 2026-12-12T23:59:05Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1330
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1330
call codegraph only when index_state: fresh, never to widen scope
Q2b: this task adds tests only; no production symbol changed. The code under test (worker_cwd, UntrustedCwd, run_tick) is in src/superclaude/cli/engine/worker.py (Task 4, already reviewed). The full run of tests/engine/test_worker.py is in ./artifacts/t6-run.log (package evidence file under /home/coder/workspaces/worktrees/IronClaude/issue-1330/.dev/tasks/to-do/TASK-WF-designSpec-20261212-234656/artifacts/; you may read it, cite it as ./artifacts/t6-run.log:<line>). The AC clause "no existing assertion changed" is checked by the diff: it only adds lines after the last existing test.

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
