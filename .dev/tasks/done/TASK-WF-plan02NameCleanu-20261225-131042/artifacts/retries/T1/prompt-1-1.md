fea59095011db3542fe3ae73d741ee8c48f79093
Review one task for spec compliance.

Task brief: 
## Task 1: Add the failing tests

In `tests/unit/test_session_keep.py`, using the existing helpers `sid`, `snapshot`, `save`, `mark`, `make`, `orca_dir`, `run`, the fixture `projects` and the constants `REPO`, `NOW`, `DAY`, add these tests. `projects` is the temporary `<home>/.claude/projects` folder; `keep` is the module under test.

- `test_a_conversation_in_a_linked_project_folder_keeps_its_name`: a real folder outside `projects` (under `tmp_path`) holds `<session>.jsonl`; `projects/<some name>` is a link to it; one recent human session made with `make` keeps the store non-empty; a name file saved with `save` for the linked session is aged 10 days with `os.utime`. `run(projects)` gives `scan_incomplete` true and `stale_names == []`; the text `keep.print_prune(result, apply=False)` prints contains "could not be read" and the link's name. After `run(projects, apply=True)` the name file exists and the linked conversation file is byte-identical.
- `test_a_folder_linked_after_the_plan_stops_the_delete`: one old agent session made with `make` (a candidate) and one aged name with no conversation (a stale name), plus one recent human session. Take the plan with `run(projects)` and assert one candidate and one stale name. Then add a link in `projects` to an empty folder under `tmp_path`. Then `keep.apply_plan(result, projects, projects.parent.parent, orca_dir(projects))`. The candidate's transcript and name file and the stale name file all still exist, and `result.deleted == 0` and `result.removed_stale == 0`.
- `test_a_dangling_project_link_makes_the_inventory_incomplete`: a link in `projects` whose target does not exist. `keep.transcripts(projects).complete` is false, `keep.copies_of(projects, sid(1)).complete` is false and `keep.has_conversation(projects, sid(1))` is true.
- `test_the_size_after_apply_counts_only_deleted_sessions`: two old agent sessions made with `make` in two different folders; the transcript of the second is rewritten larger and its modification time set back with `os.utime`, so the two candidates have different sizes. Take the plan with `run(projects)`. Hold the second one back by setting its transcript's modification time to `NOW`, then call `keep.apply_plan`. `result.deleted == 1` and `result.deleted_size` equals the first candidate's `size`; the text of `keep.print_prune(result, apply=True)` and of `keep.print_done(result)` contains `keep.human_size(<first candidate's size>)` and does not contain `keep.human_size(result.total_size)`. Second part, a fresh plan in which every candidate is held back the same way: `result.deleted_size == 0` and both texts contain "Deleted 0 agent sessions (0 B)".
- `test_the_hook_exports_the_session_id`: run `bash src/superclaude/skills/ccsession-tag/hooks/session-start.sh` (path built from the test file's location) with standard input `{"session_id": "<sid(7)>"}`, working folder `tmp_path`, and the environment `PATH`, `HOME=<tmp_path>/home`, `CLAUDE_ENV_FILE=<tmp_path>/env` only, with a 30 second timeout. Then run `bash -c '. "$CLAUDE_ENV_FILE"; python3 -c "import os; print(os.environ.get(\"CLAUDE_SESSION_ID\", \"\"))"'` with the same environment. Its output is the session id.
- `test_the_hook_quotes_the_session_id`: the same two steps with the session id `x$(touch MARK)`. The child program prints that text unchanged, and `list(tmp_path.rglob("MARK")) == []`.
- The existing test `test_lists_finds_every_topics_folder_and_skips_hidden_and_linked` (line 136) is left as it is. Add `test_a_hidden_project_link_changes_nothing` as a guard: a link named `.hidden-link` in `projects` leaves `keep.transcripts(projects).complete` true and `keep.has_conversation(projects, sid(1))` false.

Run the file once on the unfixed code and save the output to `./artifacts/t1-failing-run.log`.

Acceptance criteria:
- `uv run pytest tests/unit/test_session_keep.py -q` on the unfixed code fails exactly the six tests named in the first six bullets and passes `test_a_hidden_project_link_changes_nothing` and every test that existed before.
- `./artifacts/t1-failing-run.log` holds that run. Each failure shown is the finding's own: for the three linked-folder tests an assertion on `scan_incomplete`, `complete`, `has_conversation`, a stale name or a deleted file; for the size test a missing `deleted_size` or a wrong size; for the two hook tests an empty id or a `MARK` file. A failure caused by a broken fixture, an import error or a timeout does not count. If a test named above does not fail on the unfixed code, the log says so plainly and the test is listed as a guard, not as proof.
- No file named `MARK` is left outside pytest's temporary folders (check: none in the repository root or in `tests/`).
- The two hook tests pass an explicit environment dictionary and never copy `os.environ`.

AC ids: the bullets under 'Acceptance criteria:' are T1.AC1, T1.AC2, ... in order.
Package root (so ./artifacts/ paths resolve): /home/coder/workspaces/worktrees/IronClaude/issue-1779/.dev/tasks/to-do/TASK-WF-plan02NameCleanu-20261225-131042

Global constraints: 
## Constraints

- Change only these files: `src/superclaude/skills/ccsession-tag/session_keep.py`, `src/superclaude/skills/ccsession-tag/hooks/session-start.sh`, `src/superclaude/skills/ccsession-tag/README.md`, `tests/unit/test_session_keep.py` and (R1:F1) line 1569 of `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md`. `tests/unit/test_install_ccsession.py` is shared with other work and is not touched.
- Out of scope: following linked folders; detecting a real folder that is empty because its disk is not mounted; the `classify` command and the `lists` function of the same file, which also skip linked lists.
- Every test uses a temporary home folder (under pytest's `tmp_path`) and made-up data. No test and no hand check runs the cleanup, the launcher or the hook against the real home folder or the real saved session names.
- The hook tests give the hook, and the shell that reads its output file, a fixed environment of `PATH`, `HOME` (the temporary home) and `CLAUDE_ENV_FILE` (a temporary file) only, never the inherited one.
- Nothing is installed on this machine: no `superclaude install`, and nothing under `~/.claude/` is edited. `make sync-dev` (copy into the project's `.claude/` folder) is allowed; files under `.claude/` are never staged.
- Links are never followed. For every folder tree in the tests, the set of files deleted after the change is the same as before or smaller: no existing test in `tests/unit/test_session_keep.py` is changed or removed.
- The words "could not be read" stay in the incomplete-inventory message. The word "freed" is not used for the size.
- While building, run only `tests/unit/test_session_keep.py`, plus the `prune` tests of `tests/unit/test_ccsession_tag.py` where a task says so. The full test run happens once, before the commit, and is not part of this plan's tasks.
- The plan package under `.dev/tasks` is staged with the change.

Start sha: fea59095011db3542fe3ae73d741ee8c48f79093
Diff against the start snapshot: 
diff --git a/tests/unit/test_session_keep.py b/tests/unit/test_session_keep.py
index 50e78b43f..fafaa892a 100644
--- a/tests/unit/test_session_keep.py
+++ b/tests/unit/test_session_keep.py
@@ -9,6 +9,7 @@ from __future__ import annotations
 
 import fcntl
 import importlib.util
+import json
 import os
 import shutil
 import subprocess
@@ -1325,3 +1326,156 @@ def test_the_preview_names_every_stale_entry_the_confirmation_covers(
     assert "  tab record: pane-9" in out
     assert "Type 3 to delete them" in out
     assert name.is_file() and tab.is_file()
+
+
+# --- linked project folders (sub-issue 1839) -------------------------------------
+# A linked entry of the projects folder is never followed, so a conversation behind
+# it cannot be told from one that is gone: the inventory is incomplete.
+
+
+def test_a_conversation_in_a_linked_project_folder_keeps_its_name(
+    projects: Path, tmp_path: Path, capsys: pytest.CaptureFixture[str]
+) -> None:
+    elsewhere = tmp_path / "elsewhere"
+    elsewhere.mkdir()
+    conversation = elsewhere / f"{sid(5)}.jsonl"
+    conversation.write_text("a conversation behind a link")
+    (projects / "linked-proj").symlink_to(elsewhere)
+    make(projects, 1, "mine", age_days=1, origin=None)  # the store is not empty
+    name = save(projects, REPO, "linked-name", sid(5))
+    os.utime(name, (NOW - 10 * DAY,) * 2)
+    result = run(projects)
+    assert result.scan_incomplete
+    assert result.stale_names == []
+    keep.print_prune(result, apply=False)
+    out = capsys.readouterr().out
+    assert "could not be read" in out
+    assert "linked-proj" in out
+    before = conversation.read_bytes()
+    run(projects, apply=True)
+    assert name.is_file()
+    assert conversation.read_bytes() == before
+
+
+def test_a_folder_linked_after_the_plan_stops_the_delete(
+    projects: Path, tmp_path: Path
+) -> None:
+    old = make(projects, 1, "agent-old", age_days=40)
+    make(projects, 2, "mine", age_days=1, origin=None)
+    stale = save(projects, REPO, "gone-name", sid(9))
+    os.utime(stale, (NOW - 10 * DAY,) * 2)
+    result = run(projects)
+    assert len(result.candidates) == 1 and len(result.stale_names) == 1
+    empty = tmp_path / "empty-elsewhere"
+    empty.mkdir()
+    (projects / "late-link").symlink_to(empty)
+    keep.apply_plan(result, projects, projects.parent.parent, orca_dir(projects))
+    assert (projects / "-work-a" / f"{old}.jsonl").is_file()
+    assert (projects / REPO / "topics" / "agent-old.txt").is_file()
+    assert stale.is_file()
+    assert result.deleted == 0
+    assert result.removed_stale == 0
+
+
+def test_a_dangling_project_link_makes_the_inventory_incomplete(
+    projects: Path, tmp_path: Path
+) -> None:
+    (projects / "dangling").symlink_to(tmp_path / "nowhere")
+    assert not keep.transcripts(projects).complete
+    assert not keep.copies_of(projects, sid(1)).complete
+    assert keep.has_conversation(projects, sid(1))
+
+
+def test_a_hidden_project_link_changes_nothing(projects: Path, tmp_path: Path) -> None:
+    elsewhere = tmp_path / "elsewhere"
+    elsewhere.mkdir()
+    (projects / ".hidden-link").symlink_to(elsewhere)
+    assert keep.transcripts(projects).complete
+    assert not keep.has_conversation(projects, sid(1))
+
+
+def test_the_size_after_apply_counts_only_deleted_sessions(
+    projects: Path, capsys: pytest.CaptureFixture[str]
+) -> None:
+    home = projects.parent.parent
+    make(projects, 1, "auto-one", folder="-work-a")
+    second = make(projects, 2, "auto-two", folder="-work-b")
+    held = projects / "-work-b" / f"{second}.jsonl"
+    held.write_text("x" * 5000)
+    os.utime(held, (NOW - 40 * DAY,) * 2)
+    result = run(projects)
+    first, other = result.candidates
+    assert first.size != other.size
+    os.utime(held, (NOW, NOW))  # the second one changed after the plan: it stays
+    keep.apply_plan(result, projects, home, orca_dir(projects))
+    assert result.deleted == 1
+    assert result.deleted_size == first.size
+    keep.print_prune(result, apply=True)
+    after_apply = capsys.readouterr().out
+    keep.print_done(result)
+    done = capsys.readouterr().out
+    for text in (after_apply, done):
+        assert keep.human_size(first.size) in text
+        assert keep.human_size(result.total_size) not in text
+    # A fresh plan in which every candidate is held back: nothing deleted, 0 B.
+    os.utime(held, (NOW - 40 * DAY,) * 2)
+    result = run(projects)
+    assert len(result.candidates) == 1
+    os.utime(held, (NOW, NOW))
+    keep.apply_plan(result, projects, home, orca_dir(projects))
+    assert result.deleted == 0 and result.deleted_size == 0
+    keep.print_prune(result, apply=True)
+    after_apply = capsys.readouterr().out
+    keep.print_done(result)
+    done = capsys.readouterr().out
+    for text in (after_apply, done):
+        assert "Deleted 0 agent sessions (0 B)" in text
+
+
+# --- the session start hook writes the session id ---------------------------------
+
+
+def hook_session_id(tmp_path: Path, session: str) -> str:
+    """Run the hook with this session id, then read its env file in a new shell and
+    return what a child program of that shell sees. Fixed environment, never ours."""
+    home = tmp_path / "home"
+    home.mkdir(exist_ok=True)
+    env = {
+        "PATH": os.environ["PATH"],
+        "HOME": str(home),
+        "CLAUDE_ENV_FILE": str(tmp_path / "env"),
+    }
+    subprocess.run(
+        ["bash", str(SKILL_DIR / "hooks" / "session-start.sh")],
+        input=json.dumps({"session_id": session}),
+        text=True,
+        cwd=tmp_path,
+        env=env,
+        timeout=30,
+        check=True,
+    )
+    read = subprocess.run(
+        [
+            "bash",
+            "-c",
+            '. "$CLAUDE_ENV_FILE"; python3 -c '
+            '"import os; print(os.environ.get(\\"CLAUDE_SESSION_ID\\", \\"\\"))"',
+        ],
+        capture_output=True,
+        text=True,
+        cwd=tmp_path,
+        env=env,
+        timeout=30,
+        check=True,
+    )
+    return read.stdout.rstrip("\n")
+
+
+def test_the_hook_exports_the_session_id(tmp_path: Path) -> None:
+    assert hook_session_id(tmp_path, sid(7)) == sid(7)
+
+
+def test_the_hook_quotes_the_session_id(tmp_path: Path) -> None:
+    risky = "x$(touch MARK)"
+    assert hook_session_id(tmp_path, risky) == risky
+    assert list(tmp_path.rglob("MARK")) == []

--- new untracked file .dev/tasks/to-do/TASK-WF-plan02NameCleanu-20261225-131042/artifacts/t1-failing-run.log (full contents) ---
........................................................................ [ 58%]
.............................................FFF.FFF                     [100%]
=================================== FAILURES ===================================
________ test_a_conversation_in_a_linked_project_folder_keeps_its_name _________
tests/unit/test_session_keep.py:1348: in test_a_conversation_in_a_linked_project_folder_keeps_its_name
    assert result.scan_incomplete
E   AssertionError: assert False
E    +  where False = Pruned(days=30, limit=365, now=1798205356.0, candidates=[], recent=0, kept=[], skipped=[], claude_deletes_first=False,...005-0000-0000-0000-000000000000')], stale_markers=[], stale_tabs=[], stale_tab_sessions={}, deleted=0, removed_stale=0).scan_incomplete
_____________ test_a_folder_linked_after_the_plan_stops_the_delete _____________
tests/unit/test_session_keep.py:1373: in test_a_folder_linked_after_the_plan_stops_the_delete
    assert (projects / "-work-a" / f"{old}.jsonl").is_file()
E   AssertionError: assert False
E    +  where False = is_file()
E    +    where is_file = ((PosixPath('/tmp/pytest-of-coder/pytest-1112/test_a_folder_linked_after_the0/home/.claude/projects') / '-work-a') / '00000001-0000-0000-0000-000000000000.jsonl').is_file
_________ test_a_dangling_project_link_makes_the_inventory_incomplete __________
tests/unit/test_session_keep.py:1384: in test_a_dangling_project_link_makes_the_inventory_incomplete
    assert not keep.transcripts(projects).complete
E   AssertionError: assert not True
E    +  where True = {}.complete
E    +    where {} = <function transcripts at 0x71f67e249080>(PosixPath('/tmp/pytest-of-coder/pytest-1112/test_a_dangling_project_link_m0/home/.claude/projects'))
E    +      where <function transcripts at 0x71f67e249080> = keep.transcripts
____________ test_the_size_after_apply_counts_only_deleted_sessions ____________
tests/unit/test_session_keep.py:1412: in test_the_size_after_apply_counts_only_deleted_sessions
    assert result.deleted_size == first.size
           ^^^^^^^^^^^^^^^^^^^
E   AttributeError: 'Pruned' object has no attribute 'deleted_size'
_____________________ test_the_hook_exports_the_session_id _____________________
tests/unit/test_session_keep.py:1475: in test_the_hook_exports_the_session_id
    assert hook_session_id(tmp_path, sid(7)) == sid(7)
E   AssertionError: assert '' == '00000007-000...-000000000000'
E     
E     - 00000007-0000-0000-0000-000000000000
_____________________ test_the_hook_quotes_the_session_id ______________________
tests/unit/test_session_keep.py:1480: in test_the_hook_quotes_the_session_id
    assert hook_session_id(tmp_path, risky) == risky
E   AssertionError: assert '' == 'x$(touch MARK)'
E     
E     - x$(touch MARK)
=============================== warnings summary ===============================
tests/ci_support/lanes.py:134
  /home/coder/workspaces/worktrees/IronClaude/issue-1779/tests/ci_support/lanes.py:134: UserWarning: /home/coder/workspaces/worktrees/IronClaude/issue-1779/tests/ci_support/lanes.yaml: exclusion path 'tests/sprint/test_property_based.py' does not exist under /home/coder/workspaces/worktrees/IronClaude/issue-1779
    return [e["path"] for e in load_lanes(path)["exclusions"] if e["kind"] == kind]

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
=========================== short test summary info ============================
FAILED tests/unit/test_session_keep.py::test_a_conversation_in_a_linked_project_folder_keeps_its_name
FAILED tests/unit/test_session_keep.py::test_a_folder_linked_after_the_plan_stops_the_delete
FAILED tests/unit/test_session_keep.py::test_a_dangling_project_link_makes_the_inventory_incomplete
FAILED tests/unit/test_session_keep.py::test_the_size_after_apply_counts_only_deleted_sessions
FAILED tests/unit/test_session_keep.py::test_the_hook_exports_the_session_id
FAILED tests/unit/test_session_keep.py::test_the_hook_quotes_the_session_id
6 failed, 118 passed, 1 warning in 1.64s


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
