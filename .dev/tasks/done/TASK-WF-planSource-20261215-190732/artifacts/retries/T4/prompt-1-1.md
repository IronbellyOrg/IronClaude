e9886c3b3d103f59a632bb623910c209a90c13d9
Review one task for spec compliance.

Task brief: ## Task 4: Answer logic when a coordinator terminal is connected

Depends on: Task 3

In `src/superclaude/cli/coord_standing/decide.py` add the answer function for the case where at least one coordinator terminal is connected. Its only file write is the first-seen record (through the store of Task 1); it writes no waiting state (Task 6 does that after the answer) and reads no `worker-list`. One fixed evaluation order for the whole function (the order of this task and Task 5): unreadable input gives `unknown` first and writes nothing; then the connected-terminal rules; saved evidence (a saved conversation or tab record for the Coordinator folder) never overrides a matched, identity-passing connected terminal, because a connected coordinator always has its own saved conversation.

Rules with a record: when a matched terminal's session id equals the record's id the answer is `keep` (reason `standing-connected`) and every other connected terminal is listed in `extras` (handles), nothing is closed. The `session-id-changed` wait applies only when the standing session is not connected, that is when no matched terminal runs the record's id and a matched terminal runs a different id (for example after `/clear` in the standing tab): answer `wait` with reason `session-id-changed`. With a record and only unmatched terminals the answer is `wait` (`unmatched-terminals`).

Rules with no record, in this order (the order is the answer to the overlap question and the tests pin it): first, when any connected terminal is unmatched, the answer is `unknown` (reason `no-match-for-connected-terminal`); second, when more than one matched terminal is connected, `ambiguous`; third, with exactly one matched terminal, a failed identity check gives `ambiguous` (reason `identity-check-failed`) and a passed identity check gives `keep` (reason `first-seen-recorded`) and writes the record. Every `ambiguous` answer carries `candidates` (session id, last-activity time, label), newest first.

Covers: REQ-1399001, REQ-1399002

Acceptance criteria:
- `tests/cli/test_coordinator_standing_decide_connected.py` passes and covers: a matched terminal with the record's id gives `keep`; the standing session connected plus two other terminals gives `keep` with `extras` of two handles and no tab closed; a launched session now connected, matched, identity-passing, with its own saved conversation and tab record present and no record yet gives `keep` and writes the record, and a second run answers `keep` from the record (this test must fail if saved evidence is allowed to override such a terminal).
- A matched terminal with a session id different from the record's, and no matched terminal with the record's id, gives `wait` with reason `session-id-changed` and never `keep`; with the standing session connected and an extra matched tab on another session the answer stays `keep` with that tab in `extras`.
- A connected terminal with no tab record gives `unknown` when no record exists and `wait` (`unmatched-terminals`) when a record exists, never `keep`.
- A first-seen terminal failing the identity check (claim tab, automation session, `COORD-IronClaude-tools`) gives `ambiguous` with reason `identity-check-failed` and a candidates list; two matched connected terminals and no record give `ambiguous`; one matched passing terminal plus one unmatched terminal and no record gives `unknown` (the stated order, pinned by a parametrized test).
- An unparseable terminal list, an unreadable tab-records directory and a corrupt record each give `unknown` and no file is written; the test asserts that the only file the function ever writes is the first-seen record.

AC ids (source order): T4.AC1, T4.AC2, T4.AC3, T4.AC4, T4.AC5
Global constraints: ## Constraints

- All IronClaude fixes for this issue go in this one branch: the verb group with its tests, the ask-net change with its migration, the temporary `/sc:handoff` command with its tests, and the coordinator-rule changes in `src/superclaude/core/WORKER-CONTRACT.md` with its contract test. No task edits the Coder repository or the Coder script `coordinator-ensure`; that edit belongs to the Coder coordinator under Coder 531 and 552.
- Edit `src/superclaude/`, `tests/` and the documents named in Task 14 and Task 17 only. The `.claude/` copies are made by `make sync-dev` and are never staged. Nothing in this plan stages, commits or pushes.
- Use `uv run` for every Python command; tests run with `uv run pytest`.
- The owner decided the restart rule on 2026-12-15: the coordinator restarts agents, as new agents inside its Run through `worker-start`, only for the worktrees it needs to interface with; an inactive worktree, or one it has no reason to interact with, gets no new agent; every respawn gets a handoff document made from the prior work agent's session log (the most relevant log when there were several); a temporary v0 `/sc:handoff` command is part of this branch. The owner then decided (2026-12-15, quoted): "yes the coordinator close a still-running old agent itself, after saving its session log into the handoff document, and then start the new agent inside its Run": for a worktree with a still-running old agent the coordinator generates the handoff document from that agent's session log first, then closes the old agent itself, then starts the new agent inside its Run, and Task 15 widens the closing rule of the worker contract for exactly that case. No task attaches an existing agent or terminal to a Run, no task asks Orca for such a verb, and no task adds an owner decision of its own. The full `/sc:handoff` (v2) is a separate issue and has no task here.
- Owner decisions already given: a failed launch keeps the creation marker spent and a person clears it; the alert bound while waiting is 24 hours by default (`COORD_WAIT_ALERT_SECS=86400`).
- The verb never launches a session, never resumes a session by id and never closes a tab. `decide` never reads `worker-list` and never depends on the ownership report.
- The names `coordinator-standing` (verb group) and `coordinator-standing/1` (output schema) are provisional but frozen for interface version 1. Every task that mentions an exit code uses this table: 0 an answer was printed, 2 usage error or refused argument, 3 internal error or state directory not writable, 4 `begin-create` found the marker already spent, 5 person-run command found the lock busy.
- A primitive that is installed to `~/.claude/` (a command, a skill, an agent, a core document) never names a `src/superclaude/...` path; Task 13, Task 15 and Task 16 text uses installed names only.
Start sha: e9886c3b3d103f59a632bb623910c209a90c13d9
Diff against the start snapshot: --- a/src/superclaude/cli/coord_standing/store.py
+++ b/src/superclaude/cli/coord_standing/store.py
@@ -33,6 +33,10 @@
     """A record, marker or state file (or the folder that holds them) is unreadable, corrupt or not writable."""
 
 
+class StandingWriteError(StandingStateError):
+    """A write, create or remove failed: the state folder is not writable. The commands answer exit 3 with no answer."""
+
+
 class StandingUsageError(ValueError):
     """A refused argument, for example a repo name that is not a plain name."""
 
@@ -88,7 +92,7 @@
         with private_umask():
             write_atomic(path, data)
     except OSError as exc:
-        raise StandingStateError(
+        raise StandingWriteError(
             f"{path.name} could not be written ({type(exc).__name__})"
         ) from exc
 
@@ -168,7 +172,7 @@
     except FileExistsError:
         return False
     except OSError as exc:
-        raise StandingStateError(
+        raise StandingWriteError(
             f"{path.name} could not be created ({type(exc).__name__})"
         ) from exc
     try:
@@ -177,7 +181,7 @@
     except (
         OSError
     ) as exc:  # the marker exists (it is spent) even if its time could not be written
-        raise StandingStateError(
+        raise StandingWriteError(
             f"{path.name} could not be written ({type(exc).__name__})"
         ) from exc
     return True
@@ -194,7 +198,7 @@
     except FileNotFoundError:
         return False
     except OSError as exc:
-        raise StandingStateError(
+        raise StandingWriteError(
             f"{path.name} could not be removed ({type(exc).__name__})"
         ) from exc
     return True

--- a/src/superclaude/cli/coord_standing/decide.py
+++ b/src/superclaude/cli/coord_standing/decide.py
@@ -1,17 +1,36 @@
 """The answer of ``superclaude coordinator-standing decide`` (issue 1399).
 
-Task 3 holds the two pure parts: the matching rule (which saved session a connected terminal runs) and the
-identity check (does the terminal title look like the coordinator of this repo). Tasks 4 and 5 add the
-answer function on top of them. Nothing here writes a file or calls Orca.
+Parts: the matching rule (which saved session a connected terminal runs) and the identity check (does the
+terminal title look like the coordinator of this repo); ``gather``, which reads every input once; and the
+answer function for a connected coordinator terminal (``answer_connected``). The answer for a worktree with
+no connected terminal and the waiting state are added next to them. Nothing here calls Orca, and the only
+file the answer functions ever write is the first-seen record.
 """
 
 from __future__ import annotations
 
+import os
 import re
 from collections.abc import Iterable, Sequence
 from dataclasses import dataclass
+from datetime import datetime
 
-from .evidence import TabRecord, Terminal
+from superclaude.cli.engine.clock import iso_utc
+
+from . import store
+from .evidence import (
+    Conversation,
+    TabRecord,
+    Terminal,
+    find_coordinator_worktree,
+    read_conversations,
+    read_tab_records,
+    read_terminals,
+    tab_records_for_folder,
+)
+
+ANSWERS = ("keep", "wait", "ambiguous", "unknown", "create")
+SCHEMA = "coordinator-standing/1"
 
 
 def identity_ok(title: str | None, repo: str) -> bool:
@@ -94,3 +113,186 @@
             )
         )
     return out
+
+
+# --- the answer ----------------------------------------------------------------------------------
+
+
+@dataclass(frozen=True)
+class Answer:
+    answer: str
+    reason: str
+    session: str | None = None
+    extras: tuple[str, ...] = ()
+    candidates: tuple[dict, ...] = ()
+    alert: bool = False
+
+    def as_dict(self, repo: str) -> dict:
+        """The output object of ``decide`` (schema ``coordinator-standing/1``)."""
+        return {
+            "schema": SCHEMA,
+            "repo": repo,
+            "answer": self.answer,
+            "session": self.session,
+            "extras": list(self.extras),
+            "candidates": list(self.candidates),
+            "reason": self.reason,
+            "alert": self.alert,
+        }
+
+
+def unknown(reason: str = "unreadable-input") -> Answer:
+    return Answer("unknown", reason)
+
+
+@dataclass(frozen=True)
+class Evidence:
+    """Everything the answer needs, read once by ``gather``."""
+
+    repo: str
+    worktree_path: str | None
+    worktree_id: str | None
+    worktree_missing: bool
+    state_dir: str | os.PathLike | None
+    connected: tuple[
+        Terminal, ...
+    ]  # connected Claude terminals of the Coordinator worktree
+    tab_records: tuple[TabRecord, ...]  # tab records of the Coordinator folder
+    record: dict | None
+    # None: could not be read. Only the idle answer needs them; a connected coordinator never does.
+    conversations: tuple[Conversation, ...] | None = None
+    marker_spent: bool | None = None
+
+
+def _soft(read):
+    try:
+        return read()
+    except store.StandingStateError:
+        return None
+
+
+def gather(
+    repo: str,
+    *,
+    worktree_path: str | None = None,
+    worktree_id: str | None = None,
+    worktree_missing: bool = False,
+    terminals_json: str | os.PathLike | None = None,
+    worktrees_json: str | os.PathLike | None = None,
+    state_dir: str | os.PathLike | None = None,
+    tab_records_dir: str | os.PathLike | None = None,
+    projects_dir: str | os.PathLike | None = None,
+) -> Evidence | Answer:
+    """Read every input once. An unreadable input gives the answer ``unknown`` and nothing is written.
+
+    The record, the tab records and the terminal list must be readable. The saved conversations and the
+    marker are read softly (None when unreadable): only the answer for a worktree with no connected
+    terminal needs them, and a connected standing session is never made ``unknown`` by them.
+    """
+    try:
+        record = store.read_record(repo, state_dir)
+        all_tabs = read_tab_records(tab_records_dir)
+        path, wid, missing = worktree_path, worktree_id, worktree_missing
+        if not missing and wid is None:
+            if worktrees_json is None:
+                return unknown()
+            ref = find_coordinator_worktree(worktrees_json, repo, worktree_path)
+            if ref is None:
+                missing = True
+            else:
+                wid, path = ref.worktree_id, path or ref.path
+        connected: tuple[Terminal, ...] = ()
+        if not missing:
+            if terminals_json is None:
+                return unknown()
+            connected = tuple(
+                connected_claude_terminals(
+                    read_terminals(terminals_json).terminals, wid
+                )
+            )
+            if any(t.handle is None for t in connected):
+                return unknown()  # a row with no handle field cannot be matched
+    except store.StandingStateError:
+        return unknown()
+    return Evidence(
+        repo=repo,
+        worktree_path=path,
+        worktree_id=wid,
+        worktree_missing=missing,
+        state_dir=state_dir,
+        connected=connected,
+        tab_records=tuple(tab_records_for_folder(all_tabs, repo, path)),
+        record=record,
+        conversations=_soft(
+            lambda: tuple(read_conversations(projects_dir, repo, path))
+        ),
+        marker_spent=_soft(lambda: store.marker_spent(repo, state_dir)),
+    )
+
+
+def _activity(ev: Evidence, session_id: str | None) -> datetime | None:
+    for c in ev.conversations or ():
+        if c.session_id == session_id:
+            return c.last_activity
+    return None
+
+
+def sorted_candidates(
+    rows: Iterable[tuple[str, datetime | None, str]],
+) -> tuple[dict, ...]:
+    """Candidate objects ``{session_id, last_activity, label}``, newest first, unknown times last."""
+    ordered = sorted(
+        rows, key=lambda r: (r[1] is None, -(r[1].timestamp() if r[1] else 0.0))
+    )
+    return tuple(
+        {
+            "session_id": sid,
+            "last_activity": iso_utc(when) if when else None,
+            "label": label,
+        }
+        for sid, when, label in ordered
+    )
+
+
+def answer_connected(ev: Evidence, now: datetime | None = None) -> Answer:
+    """The answer when at least one coordinator terminal is connected.
+
+    Order: a matched terminal that runs the record's session is ``keep``; with a record and no such
+    terminal the answer is ``wait``; with no record, an unmatched connected terminal gives ``unknown``,
+    several matched ones ``ambiguous``, and one matched terminal ``ambiguous`` when its title fails the
+    identity check and ``keep`` (the first-seen record is written) when it passes. Saved evidence is never
+    read here: a connected coordinator always has its own saved conversation.
+    """
+    classified = classify(ev.connected, ev.tab_records, ev.repo, ev.worktree_path)
+    matched = [c for c in classified if c.matched]
+    if ev.record is not None:
+        standing_id = ev.record["session_id"]
+        standing = next((c for c in classified if c.session_id == standing_id), None)
+        if standing is not None:
+            extras = tuple(
+                c.terminal.handle
+                for c in classified
+                if c is not standing  # type: ignore[misc]
+            )
+            return Answer("keep", "standing-connected", standing_id, extras)
+        if matched:
+            return Answer("wait", "session-id-changed")
+        return Answer("wait", "unmatched-terminals")
+    if any(not c.matched for c in classified):
+        return unknown("no-match-for-connected-terminal")
+    candidates = sorted_candidates(
+        (
+            c.session_id,
+            _activity(ev, c.session_id),
+            c.terminal.title or c.terminal.handle or "",
+        )
+        for c in matched
+        if c.session_id
+    )
+    if len(matched) > 1:
+        return Answer("ambiguous", "several-connected-terminals", candidates=candidates)
+    only = matched[0]
+    if not only.identity:
+        return Answer("ambiguous", "identity-check-failed", candidates=candidates)
+    store.write_record(ev.repo, only.session_id, "first-seen", ev.state_dir, now)
+    return Answer("keep", "first-seen-recorded", only.session_id)

diff --git a/tests/cli/test_coordinator_standing_decide_connected.py b/tests/cli/test_coordinator_standing_decide_connected.py
new file mode 100644
index 000000000..766eed14f
--- /dev/null
+++ b/tests/cli/test_coordinator_standing_decide_connected.py
@@ -0,0 +1,385 @@
+"""Task 4 of issue 1399: the answer when a coordinator terminal is connected."""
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
+from superclaude.cli.coord_standing import decide, store
+
+REPO = "IronClaude"
+COORD = "/home/coder/workspaces/worktrees/IronClaude/Coordinator"
+WID = f"repo1::{COORD}"
+FOLDER = "-home-coder-workspaces-worktrees-IronClaude-Coordinator"
+NOW = datetime(2026, 12, 15, 12, 0, 0, tzinfo=timezone.utc)
+
+
+class Lab:
+    """Files for one ``gather`` call: terminal list, tab records, saved conversations, state folder."""
+
+    def __init__(self, root: Path):
+        self.root = root
+        self.tabs = root / "tabs"
+        self.projects = root / "projects"
+        self.state = root / "state"
+        self.terminals_file = root / "terminals.json"
+        for p in (self.tabs, self.projects / FOLDER, self.state):
+            p.mkdir(parents=True)
+        self.rows: list[dict] = []
+        self.write_terminals()
+
+    def terminal(self, handle, title="COORD-IronClaude", **kw):
+        row = {
+            "handle": handle,
+            "title": title,
+            "connected": True,
+            "agentIdentity": "claude",
+            "worktreeId": WID,
+            "worktreePath": COORD,
+        }
+        row.update(kw)
+        self.rows.append({k: v for k, v in row.items() if v is not ...})
+        self.write_terminals()
+        return handle
+
+    def write_terminals(self):
+        self.terminals_file.write_text(
+            json.dumps({"ok": True, "result": {"terminals": self.rows}})
+        )
+
+    def tab(self, session, handle, folder=COORD):
+        (self.tabs / f"pane-{session}").write_text(f"{session}\n{folder}\n{handle}\n")
+
+    def conversation(self, session, mtime=1_700_000_000):
+        f = self.projects / FOLDER / f"{session}.jsonl"
+        f.write_text("{}\n")
+        os.utime(f, (mtime, mtime))
+
+    def record(self, session):
+        return store.write_record(REPO, session, "person", self.state, NOW)
+
+    def snapshot(self):
+        return sorted(
+            (str(p.relative_to(self.root)), p.read_bytes() if p.is_file() else b"")
+            for p in self.root.rglob("*")
+        )
+
+    def run(self, **kw):
+        got = decide.gather(
+            REPO,
+            worktree_path=COORD,
+            worktree_id=WID,
+            terminals_json=self.terminals_file,
+            state_dir=self.state,
+            tab_records_dir=self.tabs,
+            projects_dir=self.projects,
+            **kw,
+        )
+        if isinstance(got, decide.Answer):
+            return got
+        assert got.connected, "these tests are for the connected case"
+        return decide.answer_connected(got, NOW)
+
+
+@pytest.fixture
+def lab(tmp_path):
+    return Lab(tmp_path)
+
+
+def standing(lab, session="sess-standing", handle="term_s"):
+    lab.terminal(handle)
+    lab.tab(session, handle)
+    lab.record(session)
+    return session, handle
+
+
+def test_a_matched_terminal_with_the_records_session_is_keep(lab):
+    session, _ = standing(lab)
+    got = lab.run()
+    assert (got.answer, got.reason, got.session, got.extras) == (
+        "keep",
+        "standing-connected",
+        session,
+        (),
+    )
+
+
+def test_the_standing_session_plus_two_other_terminals_lists_them_as_extras(lab):
+    standing(lab)
+    lab.terminal("term_x", title="claim issue-9")
+    lab.tab("sess-x", "term_x")
+    lab.terminal(
+        "term_y", title="COORD-IronClaude-2"
+    )  # no tab record: still listed, never closed
+    got = lab.run()
+    assert got.answer == "keep" and got.reason == "standing-connected"
+    assert got.extras == ("term_x", "term_y")
+
+
+def test_a_launched_session_is_kept_and_recorded_even_with_saved_evidence(lab):
+    lab.terminal("term_n")
+    lab.tab("sess-new", "term_n")  # its own tab record
+    lab.conversation("sess-new")  # and its own saved conversation
+    first = lab.run()
+    assert (first.answer, first.reason, first.session) == (
+        "keep",
+        "first-seen-recorded",
+        "sess-new",
+    )
+    assert store.read_record(REPO, lab.state)["session_id"] == "sess-new"
+    second = lab.run()
+    assert (second.answer, second.reason, second.session) == (
+        "keep",
+        "standing-connected",
+        "sess-new",
+    )
+
+
+def test_saved_evidence_never_overrides_a_connected_terminal(lab):
+    lab.terminal("term_n")
+    lab.tab("sess-new", "term_n")
+    bare = lab.run()
+    for i in range(30):  # the 2026-12-13 pile: many old tab records and conversations
+        lab.tab(f"old-{i}", f"term_old{i}")
+        lab.conversation(f"old-{i}", 1_600_000_000 + i)
+    (lab.state / f"standing-{REPO}.record.json").unlink()
+    crowded = lab.run()
+    assert (
+        (bare.answer, bare.reason)
+        == (crowded.answer, crowded.reason)
+        == ("keep", "first-seen-recorded")
+    )
+
+
+def test_a_different_session_id_and_no_terminal_with_the_record_id_is_wait(lab):
+    lab.terminal("term_a")
+    lab.tab("sess-after-clear", "term_a")
+    lab.record("sess-recorded")
+    got = lab.run()
+    assert (got.answer, got.reason) == ("wait", "session-id-changed")
+
+
+def test_an_extra_matched_tab_on_another_session_stays_keep(lab):
+    standing(lab)
+    lab.terminal("term_b")
+    lab.tab("sess-b", "term_b")
+    got = lab.run()
+    assert (got.answer, got.reason, got.extras) == (
+        "keep",
+        "standing-connected",
+        ("term_b",),
+    )
+
+
+def test_a_terminal_with_no_tab_record_is_unknown_without_a_record_and_wait_with_one(
+    lab,
+):
+    lab.terminal("term_u")
+    assert (lab.run().answer, lab.run().reason) == (
+        "unknown",
+        "no-match-for-connected-terminal",
+    )
+    lab.record("sess-recorded")
+    got = lab.run()
+    assert (got.answer, got.reason) == ("wait", "unmatched-terminals")
+
+
+@pytest.mark.parametrize(
+    "title",
+    [
+        "claim issue-1399",
+        "ironclaude-ask-net automation",
+        "COORD-IronClaude-tools",
+        "COORD-IronClaudeX",
+    ],
+)
+def test_a_first_seen_terminal_failing_the_identity_check_is_ambiguous(lab, title):
+    lab.terminal("term_a", title=title)
+    lab.tab("sess-a", "term_a")
+    lab.conversation("sess-a", 1_700_000_100)
+    got = lab.run()
+    assert (got.answer, got.reason) == ("ambiguous", "identity-check-failed")
+    assert got.candidates == (
+        {
+            "session_id": "sess-a",
+            "last_activity": "2023-11-14T22:15:00Z",
+            "label": title,
+        },
+    )
+    assert not (lab.state / f"standing-{REPO}.record.json").exists()
+
+
+def test_two_matched_terminals_and_no_record_are_ambiguous_newest_first(lab):
+    for sid, handle, when in (
+        ("old", "term_1", 1_700_000_000),
+        ("new", "term_2", 1_700_009_999),
+    ):
+        lab.terminal(handle)
+        lab.tab(sid, handle)
+        lab.conversation(sid, when)
+    lab.terminal("term_3")
+    lab.tab("nodate", "term_3")  # no saved conversation: time unknown, listed last
+    got = lab.run()
+    assert (got.answer, got.reason) == ("ambiguous", "several-connected-terminals")
+    assert [c["session_id"] for c in got.candidates] == ["new", "old", "nodate"]
+    assert got.candidates[2]["last_activity"] is None
+
+
+@pytest.mark.parametrize(
+    "setup, expected",
+    [
+        # (matched passing, unmatched) -> unknown before anything else
+        (
+            lambda lab: (lab.terminal("t1"), lab.tab("s1", "t1"), lab.terminal("t2")),
+            ("unknown", "no-match-for-connected-terminal"),
+        ),
+        # (matched failing identity, unmatched) -> still unknown
+        (
+            lambda lab: (
+                lab.terminal("t1", title="claim"),
+                lab.tab("s1", "t1"),
+                lab.terminal("t2"),
+            ),
+            ("unknown", "no-match-for-connected-terminal"),
+        ),
+        # two matched, one unmatched -> unknown, not ambiguous
+        (
+            lambda lab: (
+                lab.terminal("t1"),
+                lab.tab("s1", "t1"),
+                lab.terminal("t2"),
+                lab.tab("s2", "t2"),
+                lab.terminal("t3"),
+            ),
+            ("unknown", "no-match-for-connected-terminal"),
+        ),
+        # two matched -> ambiguous
+        (
+            lambda lab: (
+                lab.terminal("t1"),
+                lab.tab("s1", "t1"),
+                lab.terminal("t2"),
+                lab.tab("s2", "t2"),
+            ),
+            ("ambiguous", "several-connected-terminals"),
+        ),
+        # one matched failing identity -> ambiguous
+        (
+            lambda lab: (lab.terminal("t1", title="claim"), lab.tab("s1", "t1")),
+            ("ambiguous", "identity-check-failed"),
+        ),
+        # one matched passing -> keep
+        (
+            lambda lab: (lab.terminal("t1"), lab.tab("s1", "t1")),
+            ("keep", "first-seen-recorded"),
+        ),
+    ],
+)
+def test_the_no_record_order_is_unknown_then_several_then_identity_then_keep(
+    lab, setup, expected
+):
+    setup(lab)
+    got = lab.run()
+    assert (got.answer, got.reason) == expected
+
+
+def test_a_terminal_whose_tab_record_is_for_another_folder_is_unmatched(lab):
+    lab.terminal("term_a")
+    lab.tab(
+        "sess-a", "term_a", folder="/home/coder/workspaces/worktrees/IronClaude/issue-5"
+    )
+    assert lab.run().answer == "unknown"
+
+
+def test_a_terminal_row_with_no_handle_is_unknown(lab):
+    lab.rows.append(
+        {
+            "title": "COORD-IronClaude",
+            "connected": True,
+            "agentIdentity": "claude",
+            "worktreeId": WID,
+        }
+    )
+    lab.write_terminals()
+    got = lab.run()
+    assert (got.answer, got.reason) == ("unknown", "unreadable-input")
+
+
+def _break_terminal_list(lab):
+    lab.terminals_file.write_text("{not json")
+
+
+def _break_record(lab):
+    (lab.state / f"standing-{REPO}.record.json").write_text("corrupt")
+
+
+def _break_tab_folder(lab):
+    for p in lab.tabs.iterdir():
+        p.unlink()
+    lab.tabs.rmdir()
+    lab.tabs.write_text("a file, not a folder")  # the tab folder cannot be listed
+
+
+@pytest.mark.parametrize(
+    "breaker", [_break_terminal_list, _break_record, _break_tab_folder]
+)
+def test_unreadable_inputs_are_unknown_and_nothing_is_written(lab, breaker):
+    standing(lab)
+    lab.conversation("sess-standing")
+    breaker(lab)
+    before = lab.snapshot()
+    got = lab.run()
+    assert (got.answer, got.reason) == ("unknown", "unreadable-input")
+    assert lab.snapshot() == before
+
+
+def test_the_only_file_the_function_writes_is_the_first_seen_record(lab):
+    lab.terminal("term_n")
+    lab.tab("sess-new", "term_n")
+    lab.conversation("sess-new")
+    before = dict(lab.snapshot())
+    got = lab.run()
+    after = dict(lab.snapshot())
+    assert got.answer == "keep"
+    changed = {p for p in after if before.get(p) != after[p]}
+    assert changed == {f"state/standing-{REPO}.record.json"}
+
+
+def test_a_connected_standing_session_is_not_made_unknown_by_unreadable_saved_evidence(
+    lab,
+):
+    standing(lab)
+    (lab.root / "projects").rename(lab.root / "projects-gone")
+    (lab.root / "projects").write_text("not a folder")
+    assert lab.run().answer == "keep"
+
+
+def test_a_state_path_that_is_a_file_reads_as_unknown(lab):
+    lab.terminal("term_n")
+    lab.tab("sess-new", "term_n")
+    lab.state.rmdir()
+    lab.state.write_text("a file where the state folder should be")
+    assert lab.run().answer == "unknown"
+
+
+def test_write_failure_is_a_write_error_not_an_answer(lab, tmp_path):
+    lab.terminal("term_n")
+    lab.tab("sess-new", "term_n")
+    ev = decide.gather(
+        REPO,
+        worktree_path=COORD,
+        worktree_id=WID,
+        terminals_json=lab.terminals_file,
+        state_dir=lab.state,
+        tab_records_dir=lab.tabs,
+        projects_dir=lab.projects,
+    )
+    blocker = tmp_path / "blocker"
+    blocker.write_text("x")
+    broken = decide.Evidence(**{**ev.__dict__, "state_dir": blocker / "sub"})
+    with pytest.raises(store.StandingWriteError):
+        decide.answer_connected(broken, NOW)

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
