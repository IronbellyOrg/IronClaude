ad7735edcf1a2ef9926eea7f1715d6fd816a1e7b
Review one task for spec compliance.

Task brief: ## Task 7: Add the live-holder, unreadable-list and direct helper tests

Depends on: Task 5

Covers: REQ-925002, REQ-925003

Add to `tests/unit/test_ccsession_tag.py`:
- `test_orca_coordinator_refuses_live_holder`: with `_holder("--name", "COORD-Repo")` running, the launch exits 75, standard error holds both refusal lines with the holder's process id (the second names `CCSESSION_NAME` and `--name`, MF8), and no `record.json` is written (Claude never started). Rows: `--name=COORD-Repo` is refused; `--resume <SESSION_ID>` with a seeded label is refused; `COORD-Repo-2`, `COORD-Other` and `--name=COORD-Repo-2` are not refused; a holder that was started and then killed does not block the next launch.
- `test_orca_coordinator_unreadable_process_list_warns_and_starts`: a fake `ps` that exits 1 and one that prints nothing each give exit 0, the warning on standard error and `--name COORD-Repo` in argv.
- `test_name_holder_and_repo_name_direct`: `ccsession --repo-name` prints `Repo` or exits 1 with no output; `ccsession --name-holder` returns 0, 1 and 2 in the cases of Task 2, and finishes in under 2 seconds.

Acceptance criteria:
- A second launch while a process holds `COORD-Repo` is refused with exit status 75 and does not attach a second process to the same conversation; refusal, not an automatic name, is the stated outcome.
- A process list that cannot be read never blocks the launch: the warning appears and Claude starts with the stable name.
- Each holder process created by a test is killed in a `finally`, and `uv run pytest tests/unit/test_ccsession_tag.py -k "coord or name_holder" -v` passes.

AC ids (source order):
T7.AC1: A second launch while a process holds `COORD-Repo` is refused with exit status 75 and does not attach a second process to the same conversation; refusal, not an automatic name, is the stated outcome.
T7.AC2: A process list that cannot be read never blocks the launch: the warning appears and Claude starts with the stable name.
T7.AC3: Each holder process created by a test is killed in a `finally`, and `uv run pytest tests/unit/test_ccsession_tag.py -k "coord or name_holder" -v` passes.
Global constraints: - Owner decision (2026-12-22, chat, quoted in `./source.md` section 1): "925 - yes resume, refuse 2nd copy". Resume the saved conversation; refuse a second live copy; never fall back to an automatic name when a holder is found.
- Edit only `src/superclaude/skills/ccsession-tag/ccsession`, `src/superclaude/skills/ccsession-tag/ccsession-orca`, `src/superclaude/skills/ccsession-tag/README.md` and `tests/unit/test_ccsession_tag.py`. `src/superclaude/` is the source of truth: run `make sync-dev` afterwards and never stage a `.claude/` path.
- No lock, no new state file, no change to ccsession's own resume code (`ccsession` lines 2502-2568), no guard inside `ccsession --name`, and no change to which sessions the ordinary list shows (the session stays agent-named, so `ccsession --here --agents` shows it). The issue words Coder's check as `ccsession --here`, which hides an agent-named session, so this plan checks `ccsession --here --agents` instead; showing Coordinator launches in the ordinary list is the owner's decision, not this plan's (MF5).
- The new wrapper block must never prompt or wait: Orca fails a supervised worker whose Claude is not ready within 60 seconds (`ccsession-orca` header, lines 38-40).
- Explicit names and resume choices keep their behavior: `CCSESSION_NAME`, Claude `--name` / `-n` / `--name=`, resume options, `--session-id`, print mode, `CCSESSION_AUTOSTART=0`, no-session launches and the plain-tab reopen all stay ahead of the new default.
- Run Python through `uv run`; never `python -m` or bare `pip`.
Start sha: ad7735edcf1a2ef9926eea7f1715d6fd816a1e7b
Diff against the start snapshot: diff --git a/tests/unit/test_ccsession_tag.py b/tests/unit/test_ccsession_tag.py
index 8875583ad..2918f9e99 100644
--- a/tests/unit/test_ccsession_tag.py
+++ b/tests/unit/test_ccsession_tag.py
@@ -7723,3 +7723,169 @@ def test_orca_coordinator_tab_reopen_keeps_precedence(tmp_path: Path) -> None:
         ORCA_DEFAULT,
     ]
     assert not [a for a in record["argv"] if "COORD-" in a], record["argv"]
+
+
+# A live holder: a process whose command text holds the words `--name <name>` (or
+# `--resume <the saved id>`). Each row is its own test, with its own repository
+# name, saved session id and tmp_path, and its holder is killed in a finally.
+_HOLDER_ROWS = [
+    pytest.param("--name", True, id="--name <name>"),
+    pytest.param("--name=", True, id="--name=<name>"),
+    pytest.param("--resume", True, id="--resume <saved id>"),
+    pytest.param("repo-2", False, id="--name <name>-2"),
+    pytest.param("other", False, id="--name COORD-Other"),
+    pytest.param("=repo-2", False, id="--name=<name>-2"),
+    pytest.param("killed", False, id="holder killed before the launch"),
+]
+
+
+@pytest.mark.parametrize(("kind", "refused"), _HOLDER_ROWS)
+def test_orca_coordinator_refuses_live_holder(
+    tmp_path: Path, kind: str, refused: bool
+) -> None:
+    repo = _repo_name()
+    name = f"COORD-{repo}"
+    folder = _coord_repo(tmp_path, _coord_origin(repo))
+    session = _seed_repo_label(tmp_path, folder, name, str(uuid.uuid4()))
+    words = {
+        "--name": ["--name", name],
+        "--name=": [f"--name={name}"],
+        "--resume": ["--resume", session],
+        "repo-2": ["--name", f"{name}-2"],
+        "other": ["--name", "COORD-Other"],
+        "=repo-2": [f"--name={name}-2"],
+        "killed": ["--name", name],
+    }[kind]
+    holder = _holder(*words)
+    try:
+        if kind == "killed":
+            holder.kill()
+            holder.wait()
+        output, record, status = _orca_no_tty(tmp_path, cwd=folder, check=False)
+        if refused:
+            assert status == 75, output
+            assert record is None, record  # Claude never started
+            assert "Not starting a second copy" in output
+            assert f"is already running (process {holder.pid})" in output
+            second = [line for line in output.splitlines() if "end process" in line]
+            assert len(second) == 1, output
+            assert f"end process {holder.pid}" in second[0]
+            assert "CCSESSION_NAME" in second[0]
+            assert "--name" in second[0]
+        else:
+            assert status == 0, output
+            assert record["topic"] == name
+            assert "second copy" not in output
+    finally:
+        holder.kill()
+        holder.wait()
+
+
+@pytest.mark.parametrize("mode", ["exits-1", "prints-nothing"])
+def test_orca_coordinator_unreadable_process_list_warns_and_starts(
+    tmp_path: Path, mode: str
+) -> None:
+    repo = _repo_name()
+    name = f"COORD-{repo}"
+    folder = _coord_repo(tmp_path, _coord_origin(repo))
+    _fake_ps(tmp_path, mode)
+    output, record, status = _orca_no_tty(tmp_path, cwd=folder, check=False)
+    assert status == 0, output
+    assert (
+        f"cannot check whether '{name}' is already running; starting it anyway"
+        in output
+    )
+    argv = record["argv"]
+    assert argv[argv.index("--name") + 1] == name
+
+
+def _direct(
+    tmp_path: Path, cwd: Path, *args: str
+) -> tuple[subprocess.CompletedProcess, float]:
+    """Run ccsession itself with the given arguments; returns the result and seconds taken."""
+    started = time.monotonic()
+    result = subprocess.run(
+        [str(SKILL_DIR / "ccsession"), *args],
+        cwd=cwd,
+        env=_orca_env(tmp_path),
+        text=True,
+        capture_output=True,
+        timeout=60,
+    )
+    return result, time.monotonic() - started
+
+
+_DIRECT_CASES = [
+    "repo-name prints the name",
+    "repo-name without an origin",
+    "name-holder free",
+    "name-holder --name",
+    "name-holder --name=",
+    "name-holder --resume",
+    "name-holder -r",
+    "name-holder --resume=",
+    "name-holder near misses",
+    "name-holder ps exits 1",
+    "name-holder ps prints nothing",
+    "name-holder ps without its own row",
+    "name-holder empty name",
+]
+
+
+@pytest.mark.parametrize("case", _DIRECT_CASES)
+def test_name_holder_and_repo_name_direct(tmp_path: Path, case: str) -> None:
+    repo = _repo_name()
+    name = f"COORD-{repo}"
+    folder = _coord_repo(
+        tmp_path, None if case == "repo-name without an origin" else _coord_origin(repo)
+    )
+    if case == "repo-name prints the name":
+        result, _ = _direct(tmp_path, folder, "--repo-name")
+        assert (result.returncode, result.stdout, result.stderr) == (0, f"{repo}\n", "")
+        return
+    if case == "repo-name without an origin":
+        result, _ = _direct(tmp_path, folder, "--repo-name")
+        assert (result.returncode, result.stdout, result.stderr) == (1, "", "")
+        return
+    session = _seed_repo_label(tmp_path, folder, name, str(uuid.uuid4()))
+    words = {
+        "name-holder --name": ["--name", name],
+        "name-holder --name=": [f"--name={name}"],
+        "name-holder --resume": ["--resume", session],
+        "name-holder -r": ["-r", session],
+        "name-holder --resume=": [f"--resume={session}"],
+    }.get(case)
+    if case == "name-holder ps exits 1":
+        _fake_ps(tmp_path, "exits-1")
+    elif case == "name-holder ps prints nothing":
+        _fake_ps(tmp_path, "prints-nothing")
+    elif case == "name-holder ps without its own row":
+        _fake_ps(tmp_path, "prints-rows-without-own-pid")
+    near = []
+    holder = None
+    try:
+        if words:
+            holder = _holder(*words)
+        elif case == "name-holder near misses":
+            near = [
+                _holder("--name", f"{name}-2"),
+                _holder("--name", "COORD-Other"),
+                _holder(f"--name={name}-2"),
+            ]
+        if case == "name-holder empty name":
+            result, seconds = _direct(tmp_path, folder, "--name-holder", "")
+        else:
+            result, seconds = _direct(tmp_path, folder, "--name-holder", name)
+    finally:
+        for process in [holder, *near]:
+            if process is not None:
+                process.kill()
+                process.wait()
+    assert seconds < 2, seconds
+    if holder is not None:
+        assert (result.returncode, result.stdout.strip()) == (0, str(holder.pid))
+    elif case in ("name-holder free", "name-holder near misses"):
+        assert (result.returncode, result.stdout) == (1, "")
+    else:
+        # cannot tell: a ps that fails, prints nothing or has no row for the helper, or an empty name
+        assert (result.returncode, result.stdout) == (2, "")

Codegraph context:
index_state: fresh
checked_at: 2026-12-22T03:48:40Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-925
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-925
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents not in the diff: the three new tests (22 cases) are appended at the end of tests/unit/test_ccsession_tag.py and call the helpers `_repo_name`, `_coord_repo`, `_seed_repo_label`, `_holder`, `_fake_ps`, `_orca_no_tty` (with `cwd` and `check=False`) and the new local helper `_direct`; nothing calls the new tests. The wrapper rule, the two `ccsession` fast paths and the refusal text they exercise come from Tasks 1 to 3 and are unchanged in this task. Run results after the change: the 48 tests selected by `-k "coord or name_holder"` pass serially (27 s) and in parallel with 6 xdist workers (9 s); lint and format pass. Each holder process is killed in a finally block.
Delta diff from the previous reviewed tree (empty on the first review): (empty)
Earlier blocking findings of this start (empty on the first review): (empty)
Saved-probe re-check hit locations (may be empty): (empty)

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
