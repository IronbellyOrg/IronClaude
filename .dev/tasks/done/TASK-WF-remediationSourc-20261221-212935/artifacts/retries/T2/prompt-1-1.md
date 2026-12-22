124db3562b73f5ce11bec20833c36cf77473d8ff
Review one task for spec compliance.

Task brief: 
## Task 2: Treat a dead session's scheduled_tasks.lock as generated, with proc_root threaded through

Depends on: Task 1

Edit scripts/worktree_cleanup.py. Add the parameter proc_root="/proc" as the last parameter of gather_facts (line 1428) and assess (line 4747), and pass it from _assess_all (line 4825), _one_worktree (line 5172) and the re-check inside remove_worktree (line 4247) so the second read uses the same process folder as the first. In the helper added by Task 1, move the exact path .claude/scheduled_tasks.lock from ignored_unknown to ignored_generated only when: the file is a regular non-symlink file of at most 4096 bytes owned by the running user (os.getuid), it parses as JSON with an int pid above 0 that is not a bool, the folder proc_root/<os.getpid()> exists (so proc_root is real), and os.stat of proc_root/<pid> raises FileNotFoundError (any other error means unknown). Do not use procStart or machineHash. Everything else, including a live pid, a reused pid, a missing key, a wrong type, invalid JSON and any other .lock file, stays in ignored_unknown. Update the two test stubs that replace gather_facts so they accept an extra keyword (tests/worktree_cleanup/test_removal.py line 502 headless and tests/worktree_cleanup/test_verbs.py line 630 facts: signature (runner, wt, orca=None, **kw)). Rewrite the pin at tests/skills/test_closeout_protocol.py lines 6018 to 6021 (it asserts that scheduled_tasks never appears in the script) so it asserts the name is absent from BUILD_OUTPUT_NAMES, BUILD_OUTPUT_PATHS and inspect.getsource(classify_status), and keep the behaviour test that a live lock stays refused; do not build the name from parts to hide it.

Acceptance criteria:
- tests/worktree_cleanup/test_claimed_state.py holds a dead-lock table test using make_fake_proc with a "live" pid that does not exist in the real /proc (assert that precondition): own pid present and lock pid absent gives generated and removable; lock pid present, reused pid, pid key missing, "123", true, 0, -5, 1.5, null, invalid JSON, empty file, symlink, directory, oversize file, a lock owned by another user, proc_root missing, proc_root without the own pid, proc_root a regular file, .claude/other.lock with a dead pid and sub/.claude/scheduled_tasks.lock all stay refused; before the change the first case fails with ignored local state: .claude/scheduled_tasks.lock.
- A retire-path test drives main with proc_root set and tests/worktree_cleanup/test_pipeline.py's open_terminals on_close: the first read has no process for the lock pid, on_close creates it, and the result is kept with changed since the terminals were closed, no xargs command and the lock file still present; the test fails if the re-check at line 4247 still reads the real /proc.
- The same pattern for the settings file: on_close writes an extra key and the re-check keeps the worktree.
- The rewritten tests/skills/test_closeout_protocol.py test passes and still proves that a live lock is never whitelisted.
- tests/worktree_cleanup/test_removal.py and test_verbs.py tests that use the two stubs pass with the new keyword.

AC ids (in source order):
T2.AC1: tests/worktree_cleanup/test_claimed_state.py holds a dead-lock table test using make_fake_proc with a "live" pid that does not exist in the real /proc (assert that precondition): own pid present and lock pid absent gives generated and removable; lock pid present, reused pid, pid key missing, "123", true, 0, -5, 1.5, null, invalid JSON, empty file, symlink, directory, oversize file, a lock owned by another user, proc_root missing, proc_root without the own pid, proc_root a regular file, .claude/other.lock with a dead pid and sub/.claude/scheduled_tasks.lock all stay refused; before the change the first case fails with ignored local state: .claude/scheduled_tasks.lock.
T2.AC2: A retire-path test drives main with proc_root set and tests/worktree_cleanup/test_pipeline.py's open_terminals on_close: the first read has no process for the lock pid, on_close creates it, and the result is kept with changed since the terminals were closed, no xargs command and the lock file still present; the test fails if the re-check at line 4247 still reads the real /proc.
T2.AC3: The same pattern for the settings file: on_close writes an extra key and the re-check keeps the worktree.
T2.AC4: The rewritten tests/skills/test_closeout_protocol.py test passes and still proves that a live lock is never whitelisted.
T2.AC5: tests/worktree_cleanup/test_removal.py and test_verbs.py tests that use the two stubs pass with the new keyword.
Global constraints: 
## Constraints

- All production code changes are in scripts/worktree_cleanup.py. The script is standalone: it imports only the standard library and never imports from src/superclaude.
- Fail closed everywhere: a value that cannot be read or checked keeps the worktree or refuses the save, as the script's module docstring says.
- The design sources are the files in .dev/troubleshoot/bug-worktree-archive-refuses-claimed-worktrees-20261221191203/ (REPORT.md, adversarial/merged-output.md with amendments A1 to A16 and the implementer notes, candidate-fixes.md, tier2-quality-engineer-hypothesis.md sections B to E, coordinator-addenda.md). A task that says "per the design" means those files; where they differ, the amendments in merged-output.md win.
- --skip is a person-only flag, like --as: the coordinator route stays archive then retire --apply with no new flag; no document may tell the coordinator or a worker to pass --skip.
- Existing guards in the suite stay true: no .remove( call in the script (tests/worktree_cleanup/test_runner.py AST guard), no literal .env or hosts.yml in the script, no new em dashes or en dashes in the script or any tests/worktree_cleanup file, new notes avoid the words listed in tests/worktree_cleanup/test_safety.py.
- The baseline before any change is 946 passed for tests/worktree_cleanup; every task keeps that suite green apart from the exact-text and stub edits it names.
- The pull request body lists every design choice that is not an owner ruling under the words "agent default, not an owner ruling": the generated-folder table and its four entries, the ranking by extension and size, the table key, the output styles byte compare, the not-saved glob list, the URL-password check outside .dev, the Orca linked issue exclusion and the single-digit issue number gap.
Start sha: 124db3562b73f5ce11bec20833c36cf77473d8ff
Diff against the start snapshot: 
diff --git a/scripts/worktree_cleanup.py b/scripts/worktree_cleanup.py
index fd103bcb0..8413d3f4a 100644
--- a/scripts/worktree_cleanup.py
+++ b/scripts/worktree_cleanup.py
@@ -116,6 +116,9 @@ CLAIM_SETTINGS: tuple[dict[str, Any], ...] = (
 # `make sync-dev` copies `src/superclaude/output-styles/NAME` to `.claude/output-styles/NAME`.
 OUTPUT_STYLES_SOURCE = "src/superclaude/output-styles"
 OUTPUT_STYLES_MAX_BYTES = 1024 * 1024
+# A session's own lock file; it is generated only while the process it names is gone.
+SESSION_LOCK_PATH = ".claude/scheduled_tasks.lock"
+SESSION_LOCK_MAX_BYTES = 4096
 
 EXIT_OK = 0
 EXIT_USAGE = 64
@@ -1402,8 +1405,49 @@ def _is_claim_settings(data: bytes | None) -> bool:
         return False
 
 
-def _is_generated_claude_file(worktree: str, rel: str) -> bool:
+def _is_dead_session_lock(worktree: str, rel: str, proc_root: str) -> bool:
+    """True when the lock names a process that no longer exists (fail closed otherwise).
+
+    ``proc_root`` counts only when it is a real process folder, shown by this process's own
+    entry being in it; then "no such entry" for the lock's pid means the process is gone.
+    """
+    full = os.path.join(worktree, *PurePosixPath(rel).parts)
+    try:
+        if os.lstat(full).st_uid != os.getuid():
+            return False
+    except OSError:
+        return False
+    data = _read_small_regular(full, SESSION_LOCK_MAX_BYTES)
+    if data is None:
+        return False
+    try:
+        doc = json.loads(
+            data.decode("utf-8"),
+            object_pairs_hook=_no_duplicate_keys,
+            parse_constant=_reject_json_constant,
+        )
+    except (ValueError, RecursionError):
+        return False
+    pid = doc.get("pid") if isinstance(doc, dict) else None
+    if not isinstance(pid, int) or isinstance(pid, bool) or pid <= 0:
+        return False
+    try:
+        os.stat(os.path.join(proc_root, str(os.getpid())))
+    except OSError:
+        return False
+    try:
+        os.stat(os.path.join(proc_root, str(pid)))
+    except FileNotFoundError:
+        return True
+    except OSError:
+        return False
+    return False
+
+
+def _is_generated_claude_file(worktree: str, rel: str, proc_root: str) -> bool:
     parts = PurePosixPath(rel).parts
+    if rel == SESSION_LOCK_PATH:
+        return _is_dead_session_lock(worktree, rel, proc_root)
     if rel == CLAIM_SETTINGS_PATH:
         return _is_claim_settings(
             _read_small_regular(
@@ -1422,15 +1466,18 @@ def _is_generated_claude_file(worktree: str, rel: str) -> bool:
     return False
 
 
-def accept_generated_claude_state(worktree: str, state: LocalState) -> None:
-    """Move the claim's settings file and the sync-dev output styles to ``ignored_generated``.
+def accept_generated_claude_state(
+    worktree: str, state: LocalState, proc_root: str = "/proc"
+) -> None:
+    """Move the claim's settings file, the sync-dev output styles and a dead session's lock
+    to ``ignored_generated``.
 
     Judged by content, so a person's own file of the same name stays in ``ignored_unknown``.
     A file that cannot be read or checked also stays there (fail closed).
     """
     keep: list[str] = []
     for path in state.ignored_unknown:
-        if _is_generated_claude_file(worktree, path):
+        if _is_generated_claude_file(worktree, path, proc_root):
             state.ignored_generated.append(path)
         else:
             keep.append(path)
@@ -1520,6 +1567,7 @@ def gather_facts(
     runner: Runner,
     wt: GitWorktree,
     orca: OrcaWorktree | None = None,
+    proc_root: str = "/proc",
 ) -> WorktreeFacts:
     """Read the facts of one worktree. Every failed read is a note, never an exception."""
     facts = WorktreeFacts(worktree=wt)
@@ -1554,7 +1602,7 @@ def gather_facts(
     )
     facts.state = classify_status(out) if out is not None else None
     if facts.state is not None:
-        accept_generated_claude_state(wt.path, facts.state)
+        accept_generated_claude_state(wt.path, facts.state, proc_root)
     out = read(["git", "log", "-1", "--format=%ct"], "git log")
     if out is not None and out.strip().isdigit():
         facts.last_commit_ts = float(out.strip())
@@ -4337,7 +4385,7 @@ def remove_worktree(
     # 3. check again: a terminal may have been working
     # A fact that cannot be read is a lookup failure (failed, exit 69); a fact that was read
     # and differs is a change (kept).
-    again = gather_facts(runner, wt, orca)
+    again = gather_facts(runner, wt, orca, proc_root=proc_root)
     unreadable = ""
     if not again.present:
         unreadable = "the folder could not be read"
@@ -4848,6 +4896,7 @@ def assess(
     orca_known: bool = True,
     reason: str | None = None,
     fetch: bool = False,
+    proc_root: str = "/proc",
 ) -> Entry:
     """Read every fact of one worktree and apply the eight rules.
 
@@ -4855,7 +4904,7 @@ def assess(
     label is read, and the local-only commits are counted (after a ``git fetch --prune
     origin`` when ``fetch`` is true, else from the refs fetched last time).
     """
-    facts = gather_facts(runner, wt, orca)
+    facts = gather_facts(runner, wt, orca, proc_root=proc_root)
     inp = RuleInputs(
         facts=facts,
         now=now,
@@ -4921,7 +4970,9 @@ def _assess_all(
     scan = scan_processes(proc_root)
     own = [cwd, os.path.abspath(__file__)]
     return [
-        assess(runner, cfg, wt, orca, scan, now, own, found.orca_known)
+        assess(
+            runner, cfg, wt, orca, scan, now, own, found.orca_known, proc_root=proc_root
+        )
         for wt, orca in found.worktrees
     ]
 
@@ -5274,6 +5325,7 @@ def _one_worktree(
         found.orca_known,
         reason=args.reason,
         fetch=bool(args.apply),
+        proc_root=proc_root,
     )
     row = table_row(entry.inp, entry.decision, entry.repo_name)
     d = entry.decision
diff --git a/tests/skills/test_closeout_protocol.py b/tests/skills/test_closeout_protocol.py
index 481068317..84eb830cd 100644
--- a/tests/skills/test_closeout_protocol.py
+++ b/tests/skills/test_closeout_protocol.py
@@ -6015,7 +6015,31 @@ def test_handback_clear_travels_from_the_command_to_the_script(
     assert term_run(scratch).lines == [TERM_RELEASED]
 
 
-def test_the_cleanup_script_never_names_the_scheduled_tasks_lock() -> None:
-    """The lock file is never whitelisted (issue 881): the archive and retire refusal on it
-    stays visible until the terminal is released."""
-    assert "scheduled_tasks" not in CLEANUP_SCRIPT.read_text(encoding="utf-8")
+def test_the_scheduled_tasks_lock_is_never_whitelisted_by_name(
+    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
+) -> None:
+    """A live session's lock is never whitelisted (issue 881): the archive and retire refusal
+    on it stays visible until the session is gone. Issue 1342 lets the script accept the lock
+    only by content (a dead process), so the name is in no list of generated names and not in
+    the status classifier, and a lock whose process is alive stays refused."""
+    import importlib.util
+    import inspect
+
+    spec = importlib.util.spec_from_file_location("cleanup_script_pin", CLEANUP_SCRIPT)
+    assert spec is not None and spec.loader is not None
+    script = importlib.util.module_from_spec(spec)
+    monkeypatch.setitem(sys.modules, spec.name, script)
+    spec.loader.exec_module(script)
+    assert "scheduled_tasks.lock" not in script.BUILD_OUTPUT_NAMES
+    assert not any(
+        "scheduled_tasks" in part for p in script.BUILD_OUTPUT_PATHS for part in p
+    )
+    assert "scheduled_tasks" not in inspect.getsource(script.classify_status)
+    (tmp_path / ".claude").mkdir()
+    (tmp_path / ".claude" / "scheduled_tasks.lock").write_text(
+        json.dumps({"pid": os.getpid()}), encoding="utf-8"
+    )
+    state = script.LocalState(ignored_unknown=[".claude/scheduled_tasks.lock"])
+    script.accept_generated_claude_state(str(tmp_path), state)  # the real /proc: alive
+    assert state.ignored_unknown == [".claude/scheduled_tasks.lock"]
+    assert state.ignored_generated == []
diff --git a/tests/worktree_cleanup/test_claimed_state.py b/tests/worktree_cleanup/test_claimed_state.py
index 30a93368e..2108a6e3b 100644
--- a/tests/worktree_cleanup/test_claimed_state.py
+++ b/tests/worktree_cleanup/test_claimed_state.py
@@ -18,8 +18,9 @@ from pathlib import Path
 
 import pytest
 
-from .conftest import ROOT, git_in
+from .conftest import ROOT, git_in, make_fake_proc
 from .test_facts import facts_for, write
+from .test_pipeline import open_terminals
 from .test_verbs import World
 
 NOW = 2_000_000_000.0
@@ -279,3 +280,206 @@ def test_claim_settings_constant_matches_the_writer(
     write(path / SETTINGS, json.dumps({**written, "extra": 1}))
     state, rule5, _ = judged(wc, runner_cls, throwaway_repo, path)
     assert state.ignored_unknown == [SETTINGS]
+
+
+# -- Task 2: a dead session's scheduled_tasks.lock --------------------------------------------
+LOCK = ".claude/scheduled_tasks.lock"
+OTHER_LOCK = ".claude/other.lock"
+NESTED_LOCK = "sub/.claude/scheduled_tasks.lock"
+# above the kernel's largest pid (2**22), so neither exists in the real /proc
+LIVE_PID, DEAD_PID = 4_200_001, 4_200_002
+
+
+def lock_doc(pid=DEAD_PID, **extra) -> bytes:
+    return json.dumps({"pid": pid, "sessionId": "s", **extra}).encode()
+
+
+def prepare_locks(repo):
+    exclude = repo.main / ".git" / "info" / "exclude"
+    with exclude.open("a", encoding="utf-8") as handle:
+        handle.write(f"{LOCK}\n{OTHER_LOCK}\n{NESTED_LOCK}\n")
+
+
+def proc_with(tmp_path, *pids, name="proc"):
+    return str(make_fake_proc(tmp_path / name, {p: None for p in (os.getpid(), *pids)}))
+
+
+def judged_proc(wc, runner_cls, repo, path, proc):
+    runner = runner_cls()
+    found = wc.discover_worktrees(runner, [wc.OrcaRepo("r", str(repo.main), "example")])
+    entry = next(
+        w for w in found.worktrees if os.path.realpath(w.path) == os.path.realpath(path)
+    )
+    facts = wc.gather_facts(runner, entry, proc_root=proc)
+    return facts.state, wc._rule5(inputs_for(wc, facts)), inputs_for(wc, facts)
+
+
+def test_the_precondition_of_the_lock_tests_holds():
+    assert not os.path.exists(f"/proc/{LIVE_PID}")
+    assert not os.path.exists(f"/proc/{DEAD_PID}")
+
+
+def test_a_lock_of_a_dead_process_is_generated_and_removable(
+    wc, runner_cls, throwaway_repo, tmp_path
+):
+    prepare_locks(throwaway_repo)
+    path = throwaway_repo.add_worktree("dead")
+    put(path, LOCK, lock_doc())
+    proc = proc_with(tmp_path, LIVE_PID)
+    state, rule5, inp = judged_proc(wc, runner_cls, throwaway_repo, path, proc)
+    assert state.ignored_unknown == [] and state.ignored_generated == [LOCK]
+    assert rule5 is None
+    assert wc.decide(inp).decision == "removable"
+
+
+def _symlink(path, tmp_path):
+    valid = put(tmp_path, "elsewhere/lock.json", lock_doc())
+    (path / ".claude").mkdir(exist_ok=True)
+    (path / LOCK).symlink_to(valid)
+
+
+def _folder(path, tmp_path):
+    put(path, LOCK + "/inner.json", lock_doc())
+
+
+BAD_LOCKS = {
+    "live-process": lambda p, t: put(p, LOCK, lock_doc(LIVE_PID)),
+    "reused-pid-looks-live": lambda p, t: put(p, LOCK, lock_doc(LIVE_PID)),
+    "pid-key-missing": lambda p, t: put(p, LOCK, b'{"sessionId": "s"}'),
+    "pid-string": lambda p, t: put(p, LOCK, b'{"pid": "123"}'),
+    "pid-true": lambda p, t: put(p, LOCK, b'{"pid": true}'),
+    "pid-zero": lambda p, t: put(p, LOCK, b'{"pid": 0}'),
+    "pid-negative": lambda p, t: put(p, LOCK, b'{"pid": -5}'),
+    "pid-float": lambda p, t: put(p, LOCK, b'{"pid": 1.5}'),
+    "pid-null": lambda p, t: put(p, LOCK, b'{"pid": null}'),
+    "not-an-object": lambda p, t: put(p, LOCK, b"[4200002]"),
+    "invalid-json": lambda p, t: put(p, LOCK, b'{"pid": 42000'),
+    "empty-file": lambda p, t: put(p, LOCK, b""),
+    "duplicate-keys": lambda p, t: put(p, LOCK, b'{"pid": 4200002, "pid": 4200002}'),
+    "symlink": _symlink,
+    "directory": _folder,
+    "oversize": lambda p, t: put(p, LOCK, lock_doc() + b" " * 8192),
+}
+
+
+@pytest.mark.parametrize("make", BAD_LOCKS.values(), ids=BAD_LOCKS.keys())
+def test_a_lock_that_is_not_a_plain_dead_process_lock_stays_refused(
+    wc, runner_cls, throwaway_repo, tmp_path, make
+):
+    prepare_locks(throwaway_repo)
+    path = throwaway_repo.add_worktree("badlock")
+    make(path, tmp_path)
+    proc = proc_with(tmp_path, LIVE_PID)
+    state, rule5, _ = judged_proc(wc, runner_cls, throwaway_repo, path, proc)
+    assert state.ignored_unknown and state.ignored_generated == []
+    assert rule5.startswith("ignored local state: .claude/scheduled_tasks.lock")
+
+
+def test_a_lock_owned_by_another_user_stays_refused(
+    wc, runner_cls, throwaway_repo, tmp_path, monkeypatch
+):
+    prepare_locks(throwaway_repo)
+    path = throwaway_repo.add_worktree("otheruser")
+    put(path, LOCK, lock_doc())
+    proc = proc_with(tmp_path)
+    owner = os.stat(path / LOCK).st_uid
+    monkeypatch.setattr(wc.os, "getuid", lambda: owner + 1)
+    state, rule5, _ = judged_proc(wc, runner_cls, throwaway_repo, path, proc)
+    assert state.ignored_unknown == [LOCK] and rule5 == f"ignored local state: {LOCK}"
+
+
+def _no_proc(tmp_path):
+    return str(tmp_path / "no-such-proc")
+
+
+def _proc_without_own_pid(tmp_path):
+    return str(make_fake_proc(tmp_path / "proc-no-self", {LIVE_PID: None}))
+
+
+def _proc_is_a_file(tmp_path):
+    return str(put(tmp_path, "proc-file", b"x"))
+
+
+@pytest.mark.parametrize(
+    "make_proc", [_no_proc, _proc_without_own_pid, _proc_is_a_file],
+    ids=["proc-root-missing", "proc-root-without-own-pid", "proc-root-a-file"],
+)  # fmt: skip
+def test_a_proc_folder_that_is_not_a_real_one_never_proves_a_process_dead(
+    wc, runner_cls, throwaway_repo, tmp_path, make_proc
+):
+    prepare_locks(throwaway_repo)
+    path = throwaway_repo.add_worktree("fakeproc")
+    put(path, LOCK, lock_doc())
+    state, rule5, _ = judged_proc(
+        wc, runner_cls, throwaway_repo, path, make_proc(tmp_path)
+    )
+    assert state.ignored_unknown == [LOCK] and rule5 == f"ignored local state: {LOCK}"
+
+
+def test_only_the_exact_lock_path_counts(wc, runner_cls, throwaway_repo, tmp_path):
+    prepare_locks(throwaway_repo)
+    path = throwaway_repo.add_worktree("otherpaths")
+    put(path, OTHER_LOCK, lock_doc())
+    put(path, NESTED_LOCK, lock_doc())
+    state, _, _ = judged_proc(wc, runner_cls, throwaway_repo, path, proc_with(tmp_path))
+    assert sorted(state.ignored_unknown) == [OTHER_LOCK, NESTED_LOCK]
+    assert state.ignored_generated == []
+
+
+# -- the re-check after the terminals are closed reads the same process folder ----------------
+
+
+@pytest.fixture
+def world(wc, runner_cls, throwaway_repo, evidence_bare, tmp_path):
+    return World(wc, runner_cls, throwaway_repo, evidence_bare, tmp_path)
+
+
+def _still_here(world, capsys, name="claimed"):
+    shown = capsys.readouterr().out
+    assert "changed since the terminals were closed" in shown
+    assert world.paths[name].exists()
+    assert not any(c.argv[:2] == ["xargs", "-0"] for c in world.runner.commands)
+    assert not any(c.argv[1:3] == ["worktree", "rm"] for c in world.runner.commands)
+
+
+def test_a_lock_whose_process_appears_during_the_close_keeps_the_worktree(
+    wc, world, throwaway_repo, tmp_path, capsys
+):
+    prepare_locks(throwaway_repo)
+    path = world.add("claimed", dev=False)
+    put(path, LOCK, lock_doc())
+    proc = Path(proc_with(tmp_path, name="proc-lock"))
+    world.proc = str(proc)
+
+    def process_starts():
+        (proc / str(DEAD_PID)).mkdir()  # the process of the lock is alive after all
+
+    open_terminals(wc, world, "claimed", on_close=process_starts)
+    world.run("retire", "claimed", "--apply")
+    _still_here(world, capsys)
+    assert (path / LOCK).exists()
+
+
+def test_a_settings_file_that_changes_during_the_close_keeps_the_worktree(
+    wc, world, throwaway_repo, tmp_path, capsys
+):
+    prepare(throwaway_repo)
+    path = world.add("claimed", dev=False)
+    put(path, SETTINGS, CLAIM_BYTES)
+    open_terminals(
+        wc, world, "claimed", on_close=lambda: put(path, SETTINGS, variant(theme="x"))
+    )
+    world.run("retire", "claimed", "--apply")
+    _still_here(world, capsys)
+    assert (path / SETTINGS).exists()
+
+
+def test_a_dead_lock_alone_does_not_stop_a_retire(
+    wc, world, throwaway_repo, tmp_path, capsys
+):
+    prepare_locks(throwaway_repo)
+    path = world.add("claimed", dev=False)
+    put(path, LOCK, lock_doc())
+    world.proc = proc_with(tmp_path, name="proc-lock")
+    assert world.run("retire", "claimed", "--apply") == 0
+    assert not path.exists()
diff --git a/tests/worktree_cleanup/test_removal.py b/tests/worktree_cleanup/test_removal.py
index 8e942cb96..929987760 100644
--- a/tests/worktree_cleanup/test_removal.py
+++ b/tests/worktree_cleanup/test_removal.py
@@ -499,8 +499,8 @@ def test_a_head_that_cannot_be_read_after_the_close_is_a_failure(
     inp, pr = setup_orca.inputs()
     real = wc.gather_facts
 
-    def headless(runner, wt, orca=None):
-        return dataclasses.replace(real(runner, wt, orca), head=None)
+    def headless(runner, wt, orca=None, **kw):
+        return dataclasses.replace(real(runner, wt, orca, **kw), head=None)
 
     monkeypatch.setattr(
         wc, "gather_facts", headless
diff --git a/tests/worktree_cleanup/test_verbs.py b/tests/worktree_cleanup/test_verbs.py
index febbe30ff..67711fb33 100644
--- a/tests/worktree_cleanup/test_verbs.py
+++ b/tests/worktree_cleanup/test_verbs.py
@@ -627,8 +627,8 @@ def _break_the_recheck(wc, world, monkeypatch, case):
     seen = []
     real = wc.gather_facts
 
-    def facts(runner, wt, orca=None):
-        got = real(runner, wt, orca)
+    def facts(runner, wt, orca=None, **kw):
+        got = real(runner, wt, orca, **kw)
         if wt.path != plain:
             return got
         seen.append(1)

Codegraph context
index_state: fresh
checked_at: 2026-12-21T21:34:46Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1342
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1342
call codegraph only when index_state: fresh, never to widen scope
Q2b ran on the Grep/Read floor: the dependents of changed symbols were not listed beyond the diff.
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
