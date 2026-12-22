480f2d7f8c1935d73c67dfc130ef54e4282c8f44
Review one task for spec compliance.

Task brief: ## Task 6: Add the resume, no-origin and reopen tests

Depends on: Task 5

Covers: REQ-925002, REQ-925003

Add to `tests/unit/test_ccsession_tag.py`:
- `test_orca_coordinator_resumes_saved_label`: with a saved label `COORD-Repo` (via `_seed_repo_label`) the recorded argv holds `--name COORD-Repo --resume <SESSION_ID>` and standard error holds `Resuming 'COORD-Repo'`; a second row without a transcript starts a new session under the name with no `--resume`.
- `test_orca_coordinator_without_origin_falls_through`: rows for a git repository with no remote, a folder that is not a git repository, a `file://` origin and a 250-character repository segment; each exits 0 with the ordinary behavior and no extra standard-error text from the rule.
- `test_orca_coordinator_tab_reopen_keeps_precedence`: a tab record seeded as in `test_orca_relaunch_reopens_the_tabs_named_session` (line 2595), placed in the Coordinator folder with another session (through the `folder` argument of `_tab_runs`, MF6); the launch reopens that session and argv holds no `COORD-Repo`.

Acceptance criteria:
- A relaunch in the Coordinator folder resumes the saved `COORD-Repo` conversation (argv `--name COORD-Repo --resume <SESSION_ID>`) and starts fresh under the same name when the transcript is gone.
- The four no-origin rows and the reopen test pass with the ordinary behavior, proving the rule never blocks a launch it cannot name.
- `uv run pytest tests/unit/test_ccsession_tag.py -k coord -v` passes.

AC ids (source order):
T6.AC1: A relaunch in the Coordinator folder resumes the saved `COORD-Repo` conversation (argv `--name COORD-Repo --resume <SESSION_ID>`) and starts fresh under the same name when the transcript is gone.
T6.AC2: The four no-origin rows and the reopen test pass with the ordinary behavior, proving the rule never blocks a launch it cannot name.
T6.AC3: `uv run pytest tests/unit/test_ccsession_tag.py -k coord -v` passes.
Global constraints: - Owner decision (2026-12-22, chat, quoted in `./source.md` section 1): "925 - yes resume, refuse 2nd copy". Resume the saved conversation; refuse a second live copy; never fall back to an automatic name when a holder is found.
- Edit only `src/superclaude/skills/ccsession-tag/ccsession`, `src/superclaude/skills/ccsession-tag/ccsession-orca`, `src/superclaude/skills/ccsession-tag/README.md` and `tests/unit/test_ccsession_tag.py`. `src/superclaude/` is the source of truth: run `make sync-dev` afterwards and never stage a `.claude/` path.
- No lock, no new state file, no change to ccsession's own resume code (`ccsession` lines 2502-2568), no guard inside `ccsession --name`, and no change to which sessions the ordinary list shows (the session stays agent-named, so `ccsession --here --agents` shows it). The issue words Coder's check as `ccsession --here`, which hides an agent-named session, so this plan checks `ccsession --here --agents` instead; showing Coordinator launches in the ordinary list is the owner's decision, not this plan's (MF5).
- The new wrapper block must never prompt or wait: Orca fails a supervised worker whose Claude is not ready within 60 seconds (`ccsession-orca` header, lines 38-40).
- Explicit names and resume choices keep their behavior: `CCSESSION_NAME`, Claude `--name` / `-n` / `--name=`, resume options, `--session-id`, print mode, `CCSESSION_AUTOSTART=0`, no-session launches and the plain-tab reopen all stay ahead of the new default.
- Run Python through `uv run`; never `python -m` or bare `pip`.
Start sha: 480f2d7f8c1935d73c67dfc130ef54e4282c8f44
Diff against the start snapshot: diff --git a/tests/unit/test_ccsession_tag.py b/tests/unit/test_ccsession_tag.py
index 867ab9eb9..8875583ad 100644
--- a/tests/unit/test_ccsession_tag.py
+++ b/tests/unit/test_ccsession_tag.py
@@ -7647,3 +7647,79 @@ def test_orca_coordinator_nested_folder_counts(tmp_path: Path) -> None:
     output, record, status = _orca_no_tty(tmp_path, cwd=nested, check=False)
     assert status == 0, output
     assert record["topic"] == f"COORD-{repo}"
+
+
+@pytest.mark.parametrize("transcript", [True, False], ids=["saved", "transcript gone"])
+def test_orca_coordinator_resumes_saved_label(tmp_path: Path, transcript: bool) -> None:
+    repo = _repo_name()
+    name = f"COORD-{repo}"
+    folder = _coord_repo(tmp_path, _coord_origin(repo))
+    session = _seed_repo_label(tmp_path, folder, name, str(uuid.uuid4()))
+    if not transcript:
+        for saved in tmp_path.glob(f"home/.claude/projects/*/{session}.jsonl"):
+            saved.unlink()
+    output, record, status = _orca_no_tty(tmp_path, cwd=folder, check=False)
+    assert status == 0, output
+    argv = record["argv"]
+    assert argv.count("--name") == 1, argv
+    assert argv[argv.index("--name") + 1] == name
+    if transcript:
+        # The saved conversation resumes under its name.
+        assert argv[argv.index("--name") + 2 : argv.index("--name") + 4] == [
+            "--resume",
+            session,
+        ]
+        assert f"Resuming '{name}'" in output
+    else:
+        # The transcript is gone: a new session starts under the same name.
+        assert "--resume" not in argv, argv
+        assert "has no saved conversation" in output
+
+
+@pytest.mark.parametrize(
+    "row",
+    ["no remote", "not a git repository", "file origin", "250-character repository"],
+)
+def test_orca_coordinator_without_origin_falls_through(
+    tmp_path: Path, row: str
+) -> None:
+    if row == "no remote":
+        folder = _coord_repo(tmp_path, None)
+    elif row == "not a git repository":
+        folder = tmp_path / "Coordinator"
+        folder.mkdir()
+    elif row == "file origin":
+        folder = _coord_repo(tmp_path, f"file://{tmp_path}/origin.git")
+    else:
+        folder = _coord_repo(tmp_path, _coord_origin("R" * 250))
+    output, record, status = _orca_no_tty(tmp_path, cwd=folder, check=False)
+    assert status == 0, output
+    # The ordinary behavior: the folder's automatic name, and nothing from the rule.
+    # (the 250-character row has no automatic name either: its list cannot be made)
+    assert not (record["topic"] or "").startswith("COORD-"), record["topic"]
+    assert not [a for a in record["argv"] if "COORD-" in a], record["argv"]
+    assert "second copy" not in output
+    assert "cannot check whether" not in output
+
+
+def test_orca_coordinator_tab_reopen_keeps_precedence(tmp_path: Path) -> None:
+    repo = _repo_name()
+    folder = _coord_repo(tmp_path, _coord_origin(repo))
+    # The Coordinator's own conversation is saved, and so is another session
+    # that this Orca tab ran: the reopen wins over the Coordinator default.
+    _seed_repo_label(tmp_path, folder, f"COORD-{repo}", str(uuid.uuid4()))
+    session = _seed_repo_label(tmp_path, folder, "demo", str(uuid.uuid4()))
+    _tab_runs(tmp_path, session, folder=folder)
+    output, record = _orca_tty(
+        tmp_path, ORCA_DEFAULT, keys=None, env=_tab_env(tmp_path), cwd=folder
+    )
+    assert "Reopening this tab's session 'demo'" in output
+    assert record["argv"] == [
+        *ORCA_FLAGS,
+        "--name",
+        "demo",
+        "--resume",
+        session,
+        ORCA_DEFAULT,
+    ]
+    assert not [a for a in record["argv"] if "COORD-" in a], record["argv"]

Codegraph context:
index_state: fresh
checked_at: 2026-12-22T03:48:40Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-925
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-925
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents not in the diff: the three new tests (7 cases) are appended at the end of tests/unit/test_ccsession_tag.py and call the helpers `_repo_name`, `_coord_repo`, `_seed_repo_label`, `_orca_no_tty`, `_orca_tty`, `_tab_env` and `_tab_runs` (with its new `folder` argument, Task 4); nothing calls the new tests. The wrapper rule they exercise is Task 3's and the resume of a saved label is ccsession's existing label code (`ccsession` around lines 2620-2680), both unchanged in this task. Run results after the change: the 26 Coordinator-group tests pass, lint and format pass.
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
