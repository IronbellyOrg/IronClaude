779f08cc008e19b3df3fc25f28cdfc63c9bee473
Review one task for spec compliance.

Task brief: ## Task 2: Add the evidence readers (tab records, saved conversations, terminal list)

Depends on: Task 1

Add `src/superclaude/cli/coord_standing/evidence.py` with three read-only readers. First, the ccsession tab records under `${XDG_STATE_HOME:-~/.local/state}/ccsession/orca-tabs/` (overridable): each file's line 1 is the session id, line 2 the worktree folder, line 3 the terminal handle (`term_...`); the format is written by `src/superclaude/skills/ccsession-tag/ccsession` (around :791 and :824) and that script is not edited. Second, saved conversations of the Coordinator folder under a projects directory (default `~/.claude/projects`, overridable): the folder name is the worktree path with `/` replaced by `-` (for example `-home-coder-workspaces-worktrees-IronClaude-Coordinator`); when the worktree path is not known, match a project folder against `*-<Repo>-Coordinator*` and tab records whose line 2 ends in `/<Repo>/Coordinator`; return the session id and last-activity time (file modification time) of each. Third, a parser for the Orca terminal-list reply file, whose shape is `{"ok": true, "result": {"terminals": [...]}}` with rows carrying `handle`, `title`, `connected`, `agentIdentity` and `worktreeId` (the `handle` field is read the same way by `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:718`; confirm the field names against one real reply file before relying on them, and when no `handle` field exists the parser reports that so the caller answers `unknown`). The parser also reads the worktree-list reply file to find the Coordinator worktree id when `--worktree-id` is not given. Any unreadable file, directory or malformed reply raises the typed error of Task 1.

Acceptance criteria:
- `tests/cli/test_coordinator_standing_evidence.py` passes and uses fixture files for: a tab-records directory holding 30 records for the Coordinator folder (the real 2026-12-13 shape) plus a record for another folder; a projects directory with one matching and one non-matching folder; a terminal-list file with a connected Claude terminal, a disconnected one and a non-Claude one.
- Planting evidence under a different repo name does not match when searching by repo name (`IronClaude` does not match `IronClaudeTools`).
- An unparseable terminal-list file, an unreadable tab-records directory and a terminal row missing `handle` each produce the typed error or a reported missing-field result, never an exception that escapes.
- The readers write nothing (test asserts the fixture directories are unchanged).

AC ids (source order): T2.AC1, T2.AC2, T2.AC3, T2.AC4
Global constraints: ## Constraints

- All IronClaude fixes for this issue go in this one branch: the verb group with its tests, the ask-net change with its migration, the temporary `/sc:handoff` command with its tests, and the coordinator-rule changes in `src/superclaude/core/WORKER-CONTRACT.md` with its contract test. No task edits the Coder repository or the Coder script `coordinator-ensure`; that edit belongs to the Coder coordinator under Coder 531 and 552.
- Edit `src/superclaude/`, `tests/` and the documents named in Task 14 and Task 17 only. The `.claude/` copies are made by `make sync-dev` and are never staged. Nothing in this plan stages, commits or pushes.
- Use `uv run` for every Python command; tests run with `uv run pytest`.
- The owner decided the restart rule on 2026-12-15: the coordinator restarts agents, as new agents inside its Run through `worker-start`, only for the worktrees it needs to interface with; an inactive worktree, or one it has no reason to interact with, gets no new agent; every respawn gets a handoff document made from the prior work agent's session log (the most relevant log when there were several); a temporary v0 `/sc:handoff` command is part of this branch. The owner then decided (2026-12-15, quoted): "yes the coordinator close a still-running old agent itself, after saving its session log into the handoff document, and then start the new agent inside its Run": for a worktree with a still-running old agent the coordinator generates the handoff document from that agent's session log first, then closes the old agent itself, then starts the new agent inside its Run, and Task 15 widens the closing rule of the worker contract for exactly that case. No task attaches an existing agent or terminal to a Run, no task asks Orca for such a verb, and no task adds an owner decision of its own. The full `/sc:handoff` (v2) is a separate issue and has no task here.
- Owner decisions already given: a failed launch keeps the creation marker spent and a person clears it; the alert bound while waiting is 24 hours by default (`COORD_WAIT_ALERT_SECS=86400`).
- The verb never launches a session, never resumes a session by id and never closes a tab. `decide` never reads `worker-list` and never depends on the ownership report.
- The names `coordinator-standing` (verb group) and `coordinator-standing/1` (output schema) are provisional but frozen for interface version 1. Every task that mentions an exit code uses this table: 0 an answer was printed, 2 usage error or refused argument, 3 internal error or state directory not writable, 4 `begin-create` found the marker already spent, 5 person-run command found the lock busy.
- A primitive that is installed to `~/.claude/` (a command, a skill, an agent, a core document) never names a `src/superclaude/...` path; Task 13, Task 15 and Task 16 text uses installed names only.
Start sha: 779f08cc008e19b3df3fc25f28cdfc63c9bee473
Diff against the start snapshot: diff --git a/src/superclaude/cli/coord_standing/evidence.py b/src/superclaude/cli/coord_standing/evidence.py
new file mode 100644
index 000000000..44d3d3a75
--- /dev/null
+++ b/src/superclaude/cli/coord_standing/evidence.py
@@ -0,0 +1,261 @@
+"""Read-only evidence readers of ``superclaude coordinator-standing`` (issue 1399, Task 2).
+
+Three readers, none of which writes anything:
+
+* the ccsession tab records under ``${XDG_STATE_HOME:-~/.local/state}/ccsession/orca-tabs/``: one file per
+  Orca tab, line 1 the session id, line 2 the worktree folder, line 3 the terminal handle (``term_...``).
+  The format is written by ``src/superclaude/skills/ccsession-tag/ccsession`` (``orca_tab_session``);
+* the saved conversations of the Coordinator folder: ``<projects dir>/<folder name>/<session id>.jsonl``;
+* the reply files of ``orca terminal list --json`` and ``orca worktree list --json``. Field names, as
+  ``skills/sc-issue-protocol/scripts/orca_worktree.py`` (``handle``) and
+  ``docs/designs/peer-coordinator-discovery-check.md`` (``agentIdentity``, ``connected``, ``title``,
+  ``worktreeId``, ``worktreePath``; worktree rows ``repoId``, ``displayName``, ``path``) read them.
+
+An unreadable file or folder and a malformed reply raise ``StandingStateError`` (the answer layer maps it
+to ``unknown``). A terminal row with no ``handle`` field is not an error: its ``handle`` is None and the
+list reports it in ``missing_handle``.
+"""
+
+from __future__ import annotations
+
+import json
+import os
+import re
+from dataclasses import dataclass
+from datetime import datetime, timezone
+from pathlib import Path
+
+from .store import StandingStateError
+
+TABS_SUBPATH = Path("ccsession") / "orca-tabs"
+
+
+# --- tab records -----------------------------------------------------------------------------
+
+
+@dataclass(frozen=True)
+class TabRecord:
+    path: Path
+    session_id: str
+    folder: str
+    handle: str | None
+
+
+def default_tab_records_dir() -> Path:
+    state = os.environ.get("XDG_STATE_HOME") or str(Path.home() / ".local" / "state")
+    return Path(state) / TABS_SUBPATH
+
+
+def read_tab_records(tab_dir: str | os.PathLike | None = None) -> list[TabRecord]:
+    """Every tab record of the folder (dot files skipped). A missing folder gives an empty list.
+
+    A file with fewer than two lines holds no session or folder and is skipped; a missing line 3 gives
+    ``handle=None``. A folder or file that cannot be read raises ``StandingStateError``.
+    """
+    folder = Path(tab_dir) if tab_dir else default_tab_records_dir()
+    try:
+        names = sorted(p for p in folder.iterdir() if not p.name.startswith("."))
+    except FileNotFoundError:
+        return []
+    except OSError as exc:
+        raise StandingStateError(
+            f"tab records folder is unreadable ({type(exc).__name__})"
+        ) from exc
+    records: list[TabRecord] = []
+    for path in names:
+        try:
+            if not path.is_file():
+                continue
+            lines = path.read_text(encoding="utf-8").splitlines()
+        except (OSError, UnicodeDecodeError) as exc:
+            raise StandingStateError(
+                f"tab record {path.name} is unreadable ({type(exc).__name__})"
+            ) from exc
+        if len(lines) < 2 or not lines[0].strip() or not lines[1].strip():
+            continue
+        handle = lines[2].strip() if len(lines) > 2 and lines[2].strip() else None
+        records.append(TabRecord(path, lines[0].strip(), lines[1].strip(), handle))
+    return records
+
+
+def tab_records_for_folder(
+    records: list[TabRecord], repo: str, worktree_path: str | None
+) -> list[TabRecord]:
+    """The records of the Coordinator folder: line 2 equals ``worktree_path``, else ends in ``/<repo>/Coordinator``."""
+    if worktree_path:
+        return [r for r in records if r.folder == worktree_path]
+    suffix = f"/{repo}/Coordinator"
+    return [r for r in records if r.folder.endswith(suffix)]
+
+
+# --- saved conversations ---------------------------------------------------------------------
+
+
+@dataclass(frozen=True)
+class Conversation:
+    session_id: str
+    last_activity: datetime
+    project_folder: str
+
+
+def default_projects_dir() -> Path:
+    return Path.home() / ".claude" / "projects"
+
+
+def project_folder_names(worktree_path: str) -> set[str]:
+    """The folder names a worktree path can have: ``/`` as ``-``, and every other non-alphanumeric character as ``-``."""
+    return {
+        worktree_path.replace("/", "-"),
+        re.sub(r"[^A-Za-z0-9-]", "-", worktree_path),
+    }
+
+
+def read_conversations(
+    projects_dir: str | os.PathLike | None,
+    repo: str,
+    worktree_path: str | None = None,
+) -> list[Conversation]:
+    """Saved conversations of the Coordinator folder, newest first.
+
+    With ``worktree_path`` only the folders named for that path match. Without it a folder matches when its
+    name is ``<anything>-<repo>-Coordinator`` or continues with ``-<more>`` (``IronClaude`` does not match
+    ``IronClaudeTools``). A missing projects folder gives an empty list; an unreadable one raises.
+    """
+    base = Path(projects_dir) if projects_dir else default_projects_dir()
+    try:
+        folders = sorted(p for p in base.iterdir() if p.is_dir())
+    except FileNotFoundError:
+        return []
+    except OSError as exc:
+        raise StandingStateError(
+            f"projects folder is unreadable ({type(exc).__name__})"
+        ) from exc
+    if worktree_path:
+        wanted = project_folder_names(worktree_path)
+        matched = [p for p in folders if p.name in wanted]
+    else:
+        pattern = re.compile(rf"(?:.*-)?{re.escape(repo)}-Coordinator(?:-.*)?")
+        matched = [p for p in folders if pattern.fullmatch(p.name)]
+    found: list[Conversation] = []
+    for folder in matched:
+        try:
+            for item in folder.iterdir():
+                if item.suffix != ".jsonl" or not item.is_file():
+                    continue
+                mtime = datetime.fromtimestamp(item.stat().st_mtime, tz=timezone.utc)
+                found.append(Conversation(item.stem, mtime, folder.name))
+        except OSError as exc:
+            raise StandingStateError(
+                f"conversation folder {folder.name} is unreadable ({type(exc).__name__})"
+            ) from exc
+    found.sort(key=lambda c: c.last_activity, reverse=True)
+    return found
+
+
+# --- Orca reply files ------------------------------------------------------------------------
+
+
+@dataclass(frozen=True)
+class Terminal:
+    handle: str | None
+    title: str | None
+    connected: bool
+    agent_identity: str | None
+    worktree_id: str | None
+    worktree_path: str | None
+
+
+@dataclass(frozen=True)
+class TerminalList:
+    terminals: tuple[Terminal, ...]
+    missing_handle: tuple[int, ...]  # indexes of rows with no ``handle`` field
+
+
+def _load_reply(path: str | os.PathLike, key: str) -> list[dict]:
+    """``result.<key>`` of an ok reply file, as a list of objects; anything else raises."""
+    name = Path(path).name
+    try:
+        text = Path(path).read_text(encoding="utf-8")
+    except (OSError, UnicodeDecodeError) as exc:
+        raise StandingStateError(
+            f"{name} is unreadable ({type(exc).__name__})"
+        ) from exc
+    try:
+        data = json.loads(text)
+    except (ValueError, RecursionError) as exc:
+        raise StandingStateError(f"{name} is not JSON") from exc
+    result = data.get("result") if isinstance(data, dict) else None
+    rows = result.get(key) if isinstance(result, dict) else None
+    if (
+        not isinstance(data, dict)
+        or data.get("ok") is not True
+        or not isinstance(rows, list)
+        or not all(isinstance(r, dict) for r in rows)
+    ):
+        raise StandingStateError(f"{name} is not an ok reply with result.{key}")
+    return rows
+
+
+def _text(row: dict, key: str) -> str | None:
+    value = row.get(key)
+    return value if isinstance(value, str) and value else None
+
+
+def read_terminals(path: str | os.PathLike) -> TerminalList:
+    """The terminals of an ``orca terminal list --json`` reply file."""
+    rows = _load_reply(path, "terminals")
+    terminals: list[Terminal] = []
+    missing: list[int] = []
+    for index, row in enumerate(rows):
+        handle = _text(row, "handle")
+        if handle is None:
+            missing.append(index)
+        terminals.append(
+            Terminal(
+                handle=handle,
+                title=_text(row, "title"),
+                connected=row.get("connected") is True,
+                agent_identity=_text(row, "agentIdentity"),
+                worktree_id=_text(row, "worktreeId"),
+                worktree_path=_text(row, "worktreePath"),
+            )
+        )
+    return TerminalList(tuple(terminals), tuple(missing))
+
+
+@dataclass(frozen=True)
+class WorktreeRef:
+    worktree_id: str
+    path: str
+
+
+def find_coordinator_worktree(
+    path: str | os.PathLike, repo: str, worktree_path: str | None = None
+) -> WorktreeRef | None:
+    """The Coordinator worktree in an ``orca worktree list --json`` reply file, or None when it is not listed.
+
+    With ``worktree_path`` the row whose ``path`` equals it; without, the row whose ``path`` ends in
+    ``/<repo>/Coordinator``. Several matching rows, or a row with neither an ``id`` nor a ``repoId`` to
+    build the ``<repoId>::<path>`` id from, raise ``StandingStateError``.
+    """
+    rows = _load_reply(path, "worktrees")
+    suffix = f"/{repo}/Coordinator"
+    hits = [
+        r
+        for r in rows
+        if isinstance(r.get("path"), str)
+        and (
+            r["path"] == worktree_path if worktree_path else r["path"].endswith(suffix)
+        )
+    ]
+    if not hits:
+        return None
+    if len(hits) > 1:
+        raise StandingStateError("several worktree rows match the Coordinator folder")
+    row = hits[0]
+    wid = _text(row, "id") or _text(row, "worktreeId")
+    if wid is None and _text(row, "repoId"):
+        wid = f"{row['repoId']}::{row['path']}"
+    if wid is None:
+        raise StandingStateError("the Coordinator worktree row has no id")
+    return WorktreeRef(wid, row["path"])

diff --git a/tests/cli/test_coordinator_standing_evidence.py b/tests/cli/test_coordinator_standing_evidence.py
new file mode 100644
index 000000000..d415841aa
--- /dev/null
+++ b/tests/cli/test_coordinator_standing_evidence.py
@@ -0,0 +1,306 @@
+"""Task 2 of issue 1399: the read-only evidence readers."""
+
+from __future__ import annotations
+
+import json
+import os
+from datetime import datetime, timezone
+from pathlib import Path
+
+import pytest
+
+from superclaude.cli.coord_standing import evidence
+from superclaude.cli.coord_standing.store import StandingStateError
+
+COORD = "/home/coder/workspaces/worktrees/IronClaude/Coordinator"
+OTHER = "/home/coder/workspaces/worktrees/IronClaude/issue-12"
+TOOLS_COORD = "/home/coder/workspaces/worktrees/IronClaudeTools/Coordinator"
+COORD_FOLDER = "-home-coder-workspaces-worktrees-IronClaude-Coordinator"
+needs_user = pytest.mark.skipif(os.geteuid() == 0, reason="root ignores file modes")
+
+
+def tree_state(root: Path):
+    return sorted(
+        (
+            str(p.relative_to(root)),
+            p.stat().st_mtime_ns,
+            p.read_bytes() if p.is_file() else b"",
+        )
+        for p in root.rglob("*")
+    )
+
+
+@pytest.fixture
+def tabs(tmp_path):
+    folder = tmp_path / "orca-tabs"
+    folder.mkdir()
+    for i in range(
+        30
+    ):  # the real 2026-12-13 shape: 30 records for the Coordinator folder
+        (folder / f"pane{i}+tab{i}").write_text(
+            f"sess-{i:02d}\n{COORD}\nterm_c{i:02d}\n"
+        )
+    (folder / "other+tab").write_text(f"sess-other\n{OTHER}\nterm_other\n")
+    (folder / "tools+tab").write_text(f"sess-tools\n{TOOLS_COORD}\nterm_tools\n")
+    (folder / ".pruned").write_text("")
+    return folder
+
+
+@pytest.fixture
+def projects(tmp_path):
+    base = tmp_path / "projects"
+    for name, files in {
+        COORD_FOLDER: {"old": 1_000_000, "new": 2_000_000},
+        "-home-coder-workspaces-worktrees-IronClaudeTools-Coordinator": {
+            "tools": 1_500_000
+        },
+        "-home-coder-workspaces-worktrees-IronClaude-one-coordinator-per-project": {
+            "x": 1_700_000
+        },
+        "-home-coder-workspaces-worktrees-IronClaude-issue-12": {"y": 1_800_000},
+    }.items():
+        (base / name).mkdir(parents=True)
+        for sid, mtime in files.items():
+            f = base / name / f"{sid}.jsonl"
+            f.write_text("{}\n")
+            os.utime(f, (mtime, mtime))
+        (base / name / "notes.txt").write_text("not a conversation")
+    return base
+
+
+def write_reply(path: Path, payload) -> Path:
+    path.write_text(json.dumps(payload))
+    return path
+
+
+def term(handle="term_a", **kw):
+    row = {
+        "handle": handle,
+        "title": "COORD-IronClaude",
+        "connected": True,
+        "agentIdentity": "claude",
+        "worktreeId": f"repo1::{COORD}",
+        "worktreePath": COORD,
+    }
+    row.update(kw)
+    return {k: v for k, v in row.items() if v is not ...}
+
+
+# --- tab records -------------------------------------------------------------------------------
+
+
+def test_tab_records_read_all_three_lines_and_skip_dot_files(tabs):
+    records = evidence.read_tab_records(tabs)
+    assert len(records) == 32
+    first = next(r for r in records if r.session_id == "sess-00")
+    assert (first.folder, first.handle) == (COORD, "term_c00")
+
+
+def test_tab_records_for_the_folder_by_path_and_by_repo_name(tabs):
+    records = evidence.read_tab_records(tabs)
+    by_path = evidence.tab_records_for_folder(records, "IronClaude", COORD)
+    by_name = evidence.tab_records_for_folder(records, "IronClaude", None)
+    assert len(by_path) == len(by_name) == 30
+    assert {r.session_id for r in by_name} == {f"sess-{i:02d}" for i in range(30)}
+
+
+def test_planting_under_a_longer_repo_name_does_not_match(tabs):
+    records = evidence.read_tab_records(tabs)
+    names = evidence.tab_records_for_folder(records, "IronClaude", None)
+    assert all("Tools" not in r.folder for r in names)
+    tools = evidence.tab_records_for_folder(records, "IronClaudeTools", None)
+    assert [r.session_id for r in tools] == ["sess-tools"]
+
+
+def test_a_missing_tab_folder_is_empty_and_a_short_record_is_skipped(tmp_path):
+    assert evidence.read_tab_records(tmp_path / "nope") == []
+    folder = tmp_path / "t"
+    folder.mkdir()
+    (folder / "a").write_text("only-one-line\n")
+    (folder / "b").write_text(f"s2\n{COORD}\n")
+    got = evidence.read_tab_records(folder)
+    assert [(r.session_id, r.handle) for r in got] == [("s2", None)]
+
+
+@needs_user
+def test_an_unreadable_tab_folder_or_file_raises(tabs):
+    victim = next(p for p in tabs.iterdir() if p.name == "other+tab")
+    victim.chmod(0)
+    try:
+        with pytest.raises(StandingStateError):
+            evidence.read_tab_records(tabs)
+    finally:
+        victim.chmod(0o600)
+    tabs.chmod(0)
+    try:
+        with pytest.raises(StandingStateError):
+            evidence.read_tab_records(tabs)
+    finally:
+        tabs.chmod(0o700)
+
+
+def test_a_binary_tab_record_raises(tmp_path):
+    (tmp_path / "x").write_bytes(b"\xff\xfe\x00")
+    with pytest.raises(StandingStateError):
+        evidence.read_tab_records(tmp_path)
+
+
+# --- saved conversations -----------------------------------------------------------------------
+
+
+def test_conversations_by_path_newest_first(projects):
+    found = evidence.read_conversations(projects, "IronClaude", COORD)
+    assert [c.session_id for c in found] == ["new", "old"]
+    assert found[0].last_activity == datetime.fromtimestamp(2_000_000, tz=timezone.utc)
+    assert {c.project_folder for c in found} == {COORD_FOLDER}
+
+
+def test_conversations_by_repo_name_do_not_match_other_folders(projects):
+    found = evidence.read_conversations(projects, "IronClaude", None)
+    assert [c.session_id for c in found] == [
+        "new",
+        "old",
+    ]  # not tools, not one-coordinator-per-project
+    tools = evidence.read_conversations(projects, "IronClaudeTools", None)
+    assert [c.session_id for c in tools] == ["tools"]
+
+
+def test_a_dotted_worktree_path_matches_the_folder_claude_makes(tmp_path):
+    base = tmp_path / "p"
+    (base / "-home-x--dev-Repo-Coordinator").mkdir(parents=True)
+    (base / "-home-x--dev-Repo-Coordinator" / "s.jsonl").write_text("{}")
+    found = evidence.read_conversations(base, "Repo", "/home/x/.dev/Repo/Coordinator")
+    assert [c.session_id for c in found] == ["s"]
+
+
+def test_missing_projects_folder_is_empty_and_unreadable_one_raises(tmp_path):
+    assert evidence.read_conversations(tmp_path / "nope", "IronClaude") == []
+    if os.geteuid() != 0:
+        base = tmp_path / "p"
+        base.mkdir()
+        base.chmod(0)
+        try:
+            with pytest.raises(StandingStateError):
+                evidence.read_conversations(base, "IronClaude")
+        finally:
+            base.chmod(0o700)
+
+
+# --- Orca reply files --------------------------------------------------------------------------
+
+
+def test_terminal_list_with_connected_disconnected_and_non_claude(tmp_path):
+    reply = write_reply(
+        tmp_path / "t.json",
+        {
+            "ok": True,
+            "result": {
+                "terminals": [
+                    term("term_a"),
+                    term("term_b", connected=False),
+                    term("term_c", agentIdentity=None, title="zsh"),
+                ]
+            },
+        },
+    )
+    got = evidence.read_terminals(reply)
+    assert [t.handle for t in got.terminals] == ["term_a", "term_b", "term_c"]
+    assert [t.connected for t in got.terminals] == [True, False, True]
+    assert [t.agent_identity for t in got.terminals] == ["claude", "claude", None]
+    assert got.terminals[0].worktree_id == f"repo1::{COORD}"
+    assert got.terminals[0].title == "COORD-IronClaude"
+    assert got.missing_handle == ()
+
+
+def test_a_terminal_row_without_handle_is_reported_not_raised(tmp_path):
+    reply = write_reply(
+        tmp_path / "t.json",
+        {"ok": True, "result": {"terminals": [term("term_a"), term(handle=...)]}},
+    )
+    got = evidence.read_terminals(reply)
+    assert got.terminals[1].handle is None
+    assert got.missing_handle == (1,)
+
+
+@pytest.mark.parametrize(
+    "payload",
+    [
+        "not json at all",
+        [],
+        {"ok": False, "result": {"terminals": []}},
+        {"ok": True},
+        {"ok": True, "result": {"terminals": "x"}},
+        {"ok": True, "result": {"terminals": [1]}},
+    ],
+)
+def test_an_unparseable_terminal_list_raises(tmp_path, payload):
+    path = tmp_path / "t.json"
+    path.write_text(payload if isinstance(payload, str) else json.dumps(payload))
+    with pytest.raises(StandingStateError):
+        evidence.read_terminals(path)
+
+
+def test_a_missing_terminal_file_raises(tmp_path):
+    with pytest.raises(StandingStateError):
+        evidence.read_terminals(tmp_path / "absent.json")
+
+
+def worktree_reply(tmp_path, *rows):
+    return write_reply(
+        tmp_path / "w.json", {"ok": True, "result": {"worktrees": list(rows)}}
+    )
+
+
+def test_the_coordinator_worktree_is_found_by_path_or_by_repo_name(tmp_path):
+    reply = worktree_reply(
+        tmp_path,
+        {
+            "id": f"repo1::{OTHER}",
+            "repoId": "repo1",
+            "displayName": "issue-12",
+            "path": OTHER,
+        },
+        {
+            "id": f"repo1::{COORD}",
+            "repoId": "repo1",
+            "displayName": "Coordinator",
+            "path": COORD,
+        },
+        {"repoId": "repo2", "displayName": "Coordinator", "path": TOOLS_COORD},
+    )
+    want = evidence.WorktreeRef(f"repo1::{COORD}", COORD)
+    assert evidence.find_coordinator_worktree(reply, "IronClaude", COORD) == want
+    assert evidence.find_coordinator_worktree(reply, "IronClaude") == want
+    tools = evidence.find_coordinator_worktree(reply, "IronClaudeTools")
+    assert tools == evidence.WorktreeRef(f"repo2::{TOOLS_COORD}", TOOLS_COORD)
+
+
+def test_no_coordinator_row_is_none_and_ambiguity_raises(tmp_path):
+    reply = worktree_reply(tmp_path, {"id": "a", "path": OTHER})
+    assert evidence.find_coordinator_worktree(reply, "IronClaude") is None
+    twice = worktree_reply(
+        tmp_path, {"id": "a", "path": COORD}, {"id": "b", "path": COORD}
+    )
+    with pytest.raises(StandingStateError):
+        evidence.find_coordinator_worktree(twice, "IronClaude", COORD)
+    noid = worktree_reply(tmp_path, {"path": COORD})
+    with pytest.raises(StandingStateError):
+        evidence.find_coordinator_worktree(noid, "IronClaude", COORD)
+
+
+# --- no writes ----------------------------------------------------------------------------------
+
+
+def test_the_readers_write_nothing(tabs, projects, tmp_path):
+    reply = write_reply(
+        tmp_path / "t.json", {"ok": True, "result": {"terminals": [term()]}}
+    )
+    wreply = worktree_reply(tmp_path, {"id": "a", "path": COORD})
+    roots = [tabs, projects, tmp_path]
+    before = [tree_state(r) for r in roots]
+    evidence.read_tab_records(tabs)
+    evidence.read_conversations(projects, "IronClaude", COORD)
+    evidence.read_conversations(projects, "IronClaude")
+    evidence.read_terminals(reply)
+    evidence.find_coordinator_worktree(wreply, "IronClaude", COORD)
+    assert [tree_state(r) for r in roots] == before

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
