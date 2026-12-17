0052c478864424432633ec0196af7b520a9ec709
Review one task for spec compliance.

Task brief: T4 of the plan .dev/tasks/to-do/TASK-WF-remediationSourc-20261211-015109/TASK-WF-remediationSourc-20261211-015109.md (read from the plan; AC ids T4.AC1, T4.AC2, ... in the order of the 'Acceptance criteria:' bullets). The task text and its acceptance criteria follow verbatim.

## Task 4: Add regression tests for the writer in tests/unit/test_ccsession_tag.py

Depends on: Task 1, Task 2, Task 3

In tests/unit/test_ccsession_tag.py, next to test_orca_tab_record_follows_the_launch_folder_and_worktree (around line 2739), add tests for ccsession --orca-tab-session using the helpers that file already has: a large map (1500 generated tab files and 700 generated project folders) that must finish inside a generous time bound (for example 3 seconds) with the own file present; the own file surviving a run that is killed after the lock (the own entry is written before any scan); a duplicate session id on another pane being removed; a dead entry older than 10 minutes being pruned and a younger one kept; and the stamp throttle (no second prune within 10 minutes). The existing test test_orca_two_tabs_never_reopen_the_same_session (lines 2689 to 2712) changes for the new prune and its 10 minute guard (F1): it ages the dead tab file past 10 minutes with os.utime and removes the stamp file before its last _tab_runs call, and its assertion stays unchanged. Then run the whole ccsession test file and the repo checks for the changed skill.

Acceptance criteria:
- The new tests fail on the previous orca_tab_session (the large-map test exceeds its bound there) and pass on the new one.
- uv run pytest tests/unit/test_ccsession_tag.py passes with no previously passing test failing, including test_orca_two_tabs_never_reopen_the_same_session after the change to it (F1).
- ruff check and ruff format --check report nothing for tests/unit/test_ccsession_tag.py.
- make sync-dev followed by make verify-sync reports that src/superclaude/skills/ccsession-tag and its .claude copy agree, and git status shows nothing under .claude/ staged.


Global constraints (plan section Constraints):

- The only product files that change are src/superclaude/skills/ccsession-tag/ccsession (the function orca_tab_session and one new helper beside it) and tests/unit/test_ccsession_tag.py.
- The tab file format stays three lines: session id, launch folder, terminal handle. The functions session_saved and orca_tab_reopen are not changed.
- The repo copy under src/superclaude/ is the source of truth. The installed copy under the home folder is not edited by hand, and nothing under .claude/ is staged.
- The hooks run orca_tab_session under a 5 second limit, so every scan inside it is one process for all tab files, never one process per file.

Start sha: 0052c478864424432633ec0196af7b520a9ec709
Diff against the start snapshot:
```diff
diff --git a/tests/unit/test_ccsession_tag.py b/tests/unit/test_ccsession_tag.py
index de4ba927a..f1b75ca8d 100644
--- a/tests/unit/test_ccsession_tag.py
+++ b/tests/unit/test_ccsession_tag.py
@@ -13,6 +13,7 @@ import re
 import runpy
 import select
 import shutil
+import signal
 import socket
 import stat
 import subprocess
@@ -2536,6 +2537,46 @@ def _tab_runs(
     _hook(env, work, session, event, nested=nested)
 
 
+def _tabs_dir(tmp_path: Path) -> Path:
+    return tmp_path / "home" / ".local" / "state" / "ccsession" / "orca-tabs"
+
+
+def _age(path: Path, minutes: int) -> None:
+    """Make a file look `minutes` old."""
+    then = time.time() - minutes * 60
+    os.utime(path, (then, then))
+
+
+def _seed_tab(tmp_path: Path, name: str, session: str, minutes: int = 0) -> Path:
+    """A tab file another Orca tab left, as ccsession --orca-tab-session writes it."""
+    tabs = _tabs_dir(tmp_path)
+    tabs.mkdir(parents=True, exist_ok=True)
+    file = tabs / name
+    file.write_text(f"{session}\n{tmp_path / 'work'}\nterm_{name}\n")
+    _age(file, minutes)
+    return file
+
+
+def _seed_transcript(tmp_path: Path, project: str, session: str) -> None:
+    saved = tmp_path / "home" / ".claude" / "projects" / project
+    saved.mkdir(parents=True, exist_ok=True)
+    (saved / f"{session}.jsonl").write_text("{}\n")
+
+
+def _tab_session(
+    tmp_path: Path, session: str, pane: str = PANE, handle: str = "term_before"
+) -> None:
+    """ccsession --orca-tab-session, the way the hooks run it."""
+    subprocess.run(
+        [str(SKILL_DIR / "ccsession"), "--orca-tab-session", session],
+        cwd=tmp_path / "work",
+        env=_tab_env(tmp_path, pane=pane, handle=handle),
+        check=True,
+        capture_output=True,
+        timeout=60,
+    )
+
+
 def _tab_records(tmp_path: Path) -> dict[str, list[str]]:
     tabs = tmp_path / "home" / ".local" / "state" / "ccsession" / "orca-tabs"
     if not tabs.is_dir():
@@ -2703,11 +2744,15 @@ def test_orca_two_tabs_never_reopen_the_same_session(tmp_path: Path) -> None:
     env = _tab_env(tmp_path, pane="tab-2:leaf-1")
     _, record = _orca_tty(tmp_path, ORCA_DEFAULT, keys=None, env=env)
     assert record["argv"][-2:] == ["--resume", SESSION_ID]
-    # A tab whose conversation is gone is forgotten at the next record.
+    # A tab whose conversation is gone is forgotten at the next record, once the
+    # tab is older than the 10 minutes the prune leaves every tab alone and the
+    # prune has not run in the last 10 minutes.
     for transcript in (tmp_path / "home" / ".claude" / "projects").glob(
         f"*/{OTHER_SESSION}.jsonl"
     ):
         transcript.unlink()
+    _age(_tabs_dir(tmp_path) / "tab-3+leaf-1", 11)
+    (_tabs_dir(tmp_path) / ".pruned").unlink()
     _tab_runs(tmp_path, SESSION_ID, pane="tab-2:leaf-1", handle="term_three")
     assert sorted(_tab_records(tmp_path)) == ["tab-2+leaf-1"]
 
@@ -2773,6 +2818,120 @@ def test_orca_tab_record_follows_the_launch_folder_and_worktree(
     assert (result.returncode, result.stdout) == (1, "")
 
 
+def test_orca_tab_session_is_fast_on_a_large_tab_map(tmp_path: Path) -> None:
+    # The hooks that run it are killed at 5 seconds. Before the own entry was
+    # written first and the scans were single processes, 1126 tabs took over 6.
+    for number in range(700):
+        _seed_transcript(tmp_path, f"-work-{number}", f"live-{number}")
+    for number in range(1500):
+        _seed_tab(tmp_path, f"pane-{number}+leaf-1", f"gone-{number}", minutes=30)
+    started = time.monotonic()
+    _tab_session(tmp_path, SESSION_ID)
+    assert time.monotonic() - started < 3
+    work = str((tmp_path / "work").resolve())
+    assert _tab_records(tmp_path) == {"tab-1+leaf-1": [SESSION_ID, work, "term_before"]}
+
+
+def test_orca_tab_session_writes_the_own_entry_before_any_scan(tmp_path: Path) -> None:
+    # Every tool a scan uses hangs once the own tab file exists; the run is then
+    # killed the way Claude Code kills a hook that is over its time limit.
+    shims = tmp_path / "shims"
+    shims.mkdir()
+    own = _tabs_dir(tmp_path) / "tab-1+leaf-1"
+    for name in ("grep", "find", "awk", "head", "sed", "sort", "ls", "comm"):
+        real = shutil.which(name)
+        assert real
+        shim = shims / name
+        shim.write_text(
+            f'#!/bin/sh\n[ -e "{own}" ] && exec sleep 60\nexec "{real}" "$@"\n'
+        )
+        shim.chmod(0o700)
+    env = _tab_env(tmp_path, handle="term_before")
+    env["PATH"] = f"{shims}:{env['PATH']}"
+    proc = subprocess.Popen(
+        [str(SKILL_DIR / "ccsession"), "--orca-tab-session", SESSION_ID],
+        cwd=tmp_path / "work",
+        env=env,
+        stdin=subprocess.DEVNULL,
+        stdout=subprocess.DEVNULL,
+        stderr=subprocess.DEVNULL,
+        start_new_session=True,
+    )
+    try:
+        deadline = time.monotonic() + 20
+        while not own.exists() and time.monotonic() < deadline:
+            time.sleep(0.02)
+        time.sleep(0.5)
+        # The entry is there while the run is still in its scans.
+        assert own.exists()
+        assert proc.poll() is None
+    finally:
+        os.killpg(proc.pid, signal.SIGKILL)
+        proc.wait()
+    work = str((tmp_path / "work").resolve())
+    assert _tab_records(tmp_path) == {"tab-1+leaf-1": [SESSION_ID, work, "term_before"]}
+
+
+def test_orca_tab_session_takes_its_session_off_the_other_tabs(tmp_path: Path) -> None:
+    _tab_session(tmp_path, SESSION_ID, pane="tab-1:leaf-1")
+    # A session id that only starts like it is another session.
+    _seed_tab(tmp_path, "near+leaf-1", SESSION_ID[:-1])
+    _tab_session(tmp_path, SESSION_ID, pane="tab-2:leaf-1", handle="term_two")
+    records = _tab_records(tmp_path)
+    assert sorted(records) == ["near+leaf-1", "tab-2+leaf-1"]
+    assert records["tab-2+leaf-1"][0] == SESSION_ID
+
+
+def test_orca_tab_session_forgets_old_tabs_whose_conversation_is_gone(
+    tmp_path: Path,
+) -> None:
+    _seed_transcript(tmp_path, "-work-x", "live-old")
+    _seed_tab(tmp_path, "dead-old+leaf-1", "dead-old", minutes=20)
+    # A new session's transcript may not exist yet when its hook runs.
+    _seed_tab(tmp_path, "dead-young+leaf-1", "dead-young", minutes=2)
+    _seed_tab(tmp_path, "live-old+leaf-1", "live-old", minutes=20)
+    _tab_session(tmp_path, SESSION_ID)
+    assert sorted(_tab_records(tmp_path)) == [
+        "dead-young+leaf-1",
+        "live-old+leaf-1",
+        "tab-1+leaf-1",
+    ]
+
+
+def test_orca_tab_session_forgets_old_tabs_when_no_conversation_is_saved(
+    tmp_path: Path,
+) -> None:
+    # A projects folder that can be read and holds nothing means no conversation
+    # is saved, not that the folder cannot be read.
+    (tmp_path / "home" / ".claude" / "projects").mkdir(parents=True)
+    _seed_tab(tmp_path, "dead-old+leaf-1", "dead-old", minutes=20)
+    _seed_tab(tmp_path, "dead-young+leaf-1", "dead-young", minutes=2)
+    _tab_session(tmp_path, SESSION_ID)
+    assert sorted(_tab_records(tmp_path)) == ["dead-young+leaf-1", "tab-1+leaf-1"]
+
+
+def test_orca_tab_session_keeps_old_tabs_when_the_projects_folder_is_missing(
+    tmp_path: Path,
+) -> None:
+    _seed_tab(tmp_path, "dead-old+leaf-1", "dead-old", minutes=20)
+    _tab_session(tmp_path, SESSION_ID)
+    assert sorted(_tab_records(tmp_path)) == ["dead-old+leaf-1", "tab-1+leaf-1"]
+
+
+def test_orca_tab_session_prunes_at_most_once_in_ten_minutes(tmp_path: Path) -> None:
+    _seed_transcript(tmp_path, "-work-x", "live")
+    _tab_session(tmp_path, SESSION_ID)
+    stamp = _tabs_dir(tmp_path) / ".pruned"
+    assert stamp.is_file()
+    _seed_tab(tmp_path, "dead-late+leaf-1", "dead-late", minutes=20)
+    # A new handle, so the run is not "already so" and goes on to the prune.
+    _tab_session(tmp_path, SESSION_ID, handle="term_two")
+    assert "dead-late+leaf-1" in _tab_records(tmp_path)
+    _age(stamp, 11)
+    _tab_session(tmp_path, SESSION_ID, handle="term_three")
+    assert "dead-late+leaf-1" not in _tab_records(tmp_path)
+
+
 def test_ask_prints_only_the_name_on_stdout(tmp_path: Path) -> None:
     env = _orca_env(tmp_path)
     _seed_label(tmp_path, "demo")
```
Codegraph context: the code graph does not index bash, so call codegraph only when index_state: fresh, never to widen scope, and expect no rows. Dependents of the changed function orca_tab_session, found with Grep on the floor: one caller, the --orca-tab-session dispatch at src/superclaude/skills/ccsession-tag/ccsession (search for `orca_tab_session "`); the hooks src/superclaude/skills/ccsession-tag/hooks/session-name.sh call that flag. session_saved is called at four other places and is not changed.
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
