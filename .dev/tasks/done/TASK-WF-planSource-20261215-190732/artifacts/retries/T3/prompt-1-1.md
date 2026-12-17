cce416b5d6515f06f27987304a52c17b93b4c483
Review one task for spec compliance.

Task brief: ## Task 3: Add the matching rule and the identity check

Depends on: Task 2

Add `src/superclaude/cli/coord_standing/decide.py` starting with two pure functions. The matching rule: from the connected Claude terminals of the Coordinator worktree (rows with `worktreeId` equal to the worktree id, `agentIdentity == "claude"`, `connected == true`), find for each terminal the tab record whose line 3 equals the terminal handle and whose line 2 equals the Coordinator worktree path; that record's line 1 is the terminal's session id; a terminal with no such record is `unmatched`; an unmatched terminal never yields `keep`. The identity check: the terminal title (or session name; the field that carries the name is fixed here by reading the real reply) must match `COORD-<Repo>` or `COORD-<Repo>-<digits>`, comparing the repo part case-insensitively and anchored at both ends, so `COORD-Ironclaude-2` (the live title) and `COORD-IronClaude` match while `COORD-IronClaude-tools`, `COORD-IronClaudeX`, a claim tab and an automation session do not. Use `re.escape` on the repo name.

Covers: REQ-1399001

Acceptance criteria:
- `tests/cli/test_coordinator_standing_decide_match.py` passes and covers the fixtures `COORD-IronClaude`, `COORD-Ironclaude-2` (match) and `COORD-IronClaude-tools`, `COORD-IronClaudeX`, a claim tab title and an automation session title (no match), plus a full terminal list holding all of them with the expected per-row result.
- A terminal whose handle is in a tab record for a different folder is `unmatched`; a terminal with no handle field is `unmatched` and flagged so the answer layer can return `unknown`.
- The functions are pure (no file writes) and the matching rule never marks an unmatched terminal as the standing session.

AC ids (source order): T3.AC1, T3.AC2, T3.AC3
Global constraints: ## Constraints

- All IronClaude fixes for this issue go in this one branch: the verb group with its tests, the ask-net change with its migration, the temporary `/sc:handoff` command with its tests, and the coordinator-rule changes in `src/superclaude/core/WORKER-CONTRACT.md` with its contract test. No task edits the Coder repository or the Coder script `coordinator-ensure`; that edit belongs to the Coder coordinator under Coder 531 and 552.
- Edit `src/superclaude/`, `tests/` and the documents named in Task 14 and Task 17 only. The `.claude/` copies are made by `make sync-dev` and are never staged. Nothing in this plan stages, commits or pushes.
- Use `uv run` for every Python command; tests run with `uv run pytest`.
- The owner decided the restart rule on 2026-12-15: the coordinator restarts agents, as new agents inside its Run through `worker-start`, only for the worktrees it needs to interface with; an inactive worktree, or one it has no reason to interact with, gets no new agent; every respawn gets a handoff document made from the prior work agent's session log (the most relevant log when there were several); a temporary v0 `/sc:handoff` command is part of this branch. The owner then decided (2026-12-15, quoted): "yes the coordinator close a still-running old agent itself, after saving its session log into the handoff document, and then start the new agent inside its Run": for a worktree with a still-running old agent the coordinator generates the handoff document from that agent's session log first, then closes the old agent itself, then starts the new agent inside its Run, and Task 15 widens the closing rule of the worker contract for exactly that case. No task attaches an existing agent or terminal to a Run, no task asks Orca for such a verb, and no task adds an owner decision of its own. The full `/sc:handoff` (v2) is a separate issue and has no task here.
- Owner decisions already given: a failed launch keeps the creation marker spent and a person clears it; the alert bound while waiting is 24 hours by default (`COORD_WAIT_ALERT_SECS=86400`).
- The verb never launches a session, never resumes a session by id and never closes a tab. `decide` never reads `worker-list` and never depends on the ownership report.
- The names `coordinator-standing` (verb group) and `coordinator-standing/1` (output schema) are provisional but frozen for interface version 1. Every task that mentions an exit code uses this table: 0 an answer was printed, 2 usage error or refused argument, 3 internal error or state directory not writable, 4 `begin-create` found the marker already spent, 5 person-run command found the lock busy.
- A primitive that is installed to `~/.claude/` (a command, a skill, an agent, a core document) never names a `src/superclaude/...` path; Task 13, Task 15 and Task 16 text uses installed names only.
Start sha: cce416b5d6515f06f27987304a52c17b93b4c483
Diff against the start snapshot: diff --git a/src/superclaude/cli/coord_standing/decide.py b/src/superclaude/cli/coord_standing/decide.py
new file mode 100644
index 000000000..59b585472
--- /dev/null
+++ b/src/superclaude/cli/coord_standing/decide.py
@@ -0,0 +1,96 @@
+"""The answer of ``superclaude coordinator-standing decide`` (issue 1399).
+
+Task 3 holds the two pure parts: the matching rule (which saved session a connected terminal runs) and the
+identity check (does the terminal title look like the coordinator of this repo). Tasks 4 and 5 add the
+answer function on top of them. Nothing here writes a file or calls Orca.
+"""
+
+from __future__ import annotations
+
+import re
+from collections.abc import Iterable, Sequence
+from dataclasses import dataclass
+
+from .evidence import TabRecord, Terminal
+
+
+def identity_ok(title: str | None, repo: str) -> bool:
+    """True when ``title`` is ``COORD-<Repo>`` or ``COORD-<Repo>-<digits>``.
+
+    The repo part is compared case-insensitively and the whole title is anchored at both ends, so
+    ``COORD-Ironclaude-2`` matches and ``COORD-IronClaude-tools`` and ``COORD-IronClaudeX`` do not.
+    """
+    if not isinstance(title, str):
+        return False
+    return re.fullmatch(rf"COORD-(?i:{re.escape(repo)})(?:-\d+)?", title) is not None
+
+
+def connected_claude_terminals(
+    terminals: Iterable[Terminal], worktree_id: str | None
+) -> list[Terminal]:
+    """Rows of the Coordinator worktree that are connected Claude terminals."""
+    if not worktree_id:
+        return []
+    return [
+        t
+        for t in terminals
+        if t.worktree_id == worktree_id
+        and t.agent_identity == "claude"
+        and t.connected is True
+    ]
+
+
+@dataclass(frozen=True)
+class Classified:
+    terminal: Terminal
+    session_id: str | None  # the matched tab record's line 1; None when unmatched
+    matched: bool
+    no_handle: (
+        bool  # the row has no ``handle`` field: the answer layer returns ``unknown``
+    )
+    identity: bool
+
+
+def match_terminal(
+    terminal: Terminal, records: Sequence[TabRecord], worktree_path: str | None
+) -> tuple[str | None, bool]:
+    """``(session id, no_handle)`` for one terminal.
+
+    The terminal's session is line 1 of the tab record whose line 3 equals its handle and whose line 2
+    equals the Coordinator worktree path (``worktree_path``, else the row's own ``worktreePath``). No such
+    record, several records that name different sessions, or a row with no handle give ``(None, ...)``:
+    the terminal is unmatched and never yields ``keep``.
+    """
+    if terminal.handle is None:
+        return None, True
+    folder = worktree_path or terminal.worktree_path
+    if not folder:
+        return None, False
+    sessions = {
+        r.session_id
+        for r in records
+        if r.handle == terminal.handle and r.folder == folder
+    }
+    return (sessions.pop() if len(sessions) == 1 else None), False
+
+
+def classify(
+    terminals: Iterable[Terminal],
+    records: Sequence[TabRecord],
+    repo: str,
+    worktree_path: str | None,
+) -> list[Classified]:
+    """Matching rule and identity check for each terminal, in the order given."""
+    out: list[Classified] = []
+    for terminal in terminals:
+        session, no_handle = match_terminal(terminal, records, worktree_path)
+        out.append(
+            Classified(
+                terminal=terminal,
+                session_id=session,
+                matched=session is not None,
+                no_handle=no_handle,
+                identity=identity_ok(terminal.title, repo),
+            )
+        )
+    return out

diff --git a/tests/cli/test_coordinator_standing_decide_match.py b/tests/cli/test_coordinator_standing_decide_match.py
new file mode 100644
index 000000000..55c443050
--- /dev/null
+++ b/tests/cli/test_coordinator_standing_decide_match.py
@@ -0,0 +1,175 @@
+"""Task 3 of issue 1399: the matching rule and the identity check."""
+
+from __future__ import annotations
+
+from pathlib import Path
+
+import pytest
+
+from superclaude.cli.coord_standing import decide
+from superclaude.cli.coord_standing.evidence import TabRecord, Terminal
+
+COORD = "/home/coder/workspaces/worktrees/IronClaude/Coordinator"
+OTHER_FOLDER = "/home/coder/workspaces/worktrees/IronClaude/issue-12"
+WID = f"repo1::{COORD}"
+
+
+def term(handle="term_a", title="COORD-IronClaude", **kw) -> Terminal:
+    base = dict(
+        handle=handle,
+        title=title,
+        connected=True,
+        agent_identity="claude",
+        worktree_id=WID,
+        worktree_path=COORD,
+    )
+    base.update(kw)
+    return Terminal(**base)
+
+
+def rec(session, handle, folder=COORD) -> TabRecord:
+    return TabRecord(Path("x"), session, folder, handle)
+
+
+@pytest.mark.parametrize(
+    "title",
+    [
+        "COORD-IronClaude",
+        "COORD-Ironclaude-2",
+        "COORD-IRONCLAUDE",
+        "COORD-IronClaude-17",
+    ],
+)
+def test_titles_that_match(title):
+    assert decide.identity_ok(title, "IronClaude") is True
+
+
+@pytest.mark.parametrize(
+    "title",
+    [
+        "COORD-IronClaude-tools",
+        "COORD-IronClaudeX",
+        "COORD-IronClaude-",
+        "COORD-IronClaude-2x",
+        "xCOORD-IronClaude",
+        "coord-IronClaude",
+        "COORD-IronClaude 2",
+        "claim issue-1399",
+        "ironclaude-ask-net automation",
+        "",
+        None,
+    ],
+)
+def test_titles_that_do_not_match(title):
+    assert decide.identity_ok(title, "IronClaude") is False
+
+
+def test_the_repo_name_is_escaped():
+    assert decide.identity_ok("COORD-a.b", "a.b") is True
+    assert decide.identity_ok("COORD-axb", "a.b") is False
+
+
+def test_a_matched_terminal_takes_its_session_from_the_tab_record():
+    records = [rec("sess-1", "term_a"), rec("sess-2", "term_b")]
+    assert decide.match_terminal(term("term_a"), records, COORD) == ("sess-1", False)
+    assert decide.match_terminal(term("term_b"), records, COORD) == ("sess-2", False)
+
+
+def test_a_handle_in_a_record_for_another_folder_is_unmatched():
+    records = [rec("sess-1", "term_a", folder=OTHER_FOLDER)]
+    assert decide.match_terminal(term("term_a"), records, COORD) == (None, False)
+
+
+def test_a_terminal_with_no_record_is_unmatched():
+    assert decide.match_terminal(term("term_z"), [rec("s", "term_a")], COORD) == (
+        None,
+        False,
+    )
+
+
+def test_a_record_with_no_handle_line_matches_nothing():
+    assert decide.match_terminal(term("term_a"), [rec("s", None)], COORD) == (
+        None,
+        False,
+    )
+
+
+def test_a_terminal_with_no_handle_is_unmatched_and_flagged():
+    got = decide.match_terminal(term(handle=None), [rec("s", None)], COORD)
+    assert got == (None, True)
+
+
+def test_two_records_naming_different_sessions_for_one_handle_are_unmatched():
+    records = [rec("s1", "term_a"), rec("s2", "term_a")]
+    assert decide.match_terminal(term("term_a"), records, COORD) == (None, False)
+    same = [rec("s1", "term_a"), rec("s1", "term_a")]
+    assert decide.match_terminal(term("term_a"), same, COORD) == ("s1", False)
+
+
+def test_the_row_worktree_path_is_used_when_no_path_is_given():
+    records = [rec("s1", "term_a")]
+    assert decide.match_terminal(term("term_a"), records, None) == ("s1", False)
+    assert decide.match_terminal(term("term_a", worktree_path=None), records, None) == (
+        None,
+        False,
+    )
+
+
+def test_connected_claude_terminals_of_the_worktree_only():
+    rows = [
+        term("a"),
+        term("b", connected=False),
+        term("c", agent_identity=None),
+        term("d", agent_identity="codex"),
+        term("e", worktree_id="repo1::/other"),
+        term("f"),
+    ]
+    assert [t.handle for t in decide.connected_claude_terminals(rows, WID)] == [
+        "a",
+        "f",
+    ]
+    assert decide.connected_claude_terminals(rows, None) == []
+
+
+def test_full_list_with_every_title_gives_the_expected_row_results():
+    rows = [
+        term("t1", "COORD-IronClaude"),
+        term("t2", "COORD-Ironclaude-2"),
+        term("t3", "COORD-IronClaude-tools"),
+        term("t4", "COORD-IronClaudeX"),
+        term("t5", "claim issue-1399"),
+        term("t6", "ironclaude-ask-net automation"),
+        term(
+            "t7",
+            "COORD-IronClaude",
+        ),
+        term(None, "COORD-IronClaude"),
+    ]
+    records = [rec(f"sess-{i}", f"t{i}") for i in range(1, 7)]  # t7 has no record
+    got = decide.classify(rows, records, "IronClaude", COORD)
+    assert [
+        (c.terminal.handle, c.session_id, c.matched, c.no_handle, c.identity)
+        for c in got
+    ] == [
+        ("t1", "sess-1", True, False, True),
+        ("t2", "sess-2", True, False, True),
+        ("t3", "sess-3", True, False, False),
+        ("t4", "sess-4", True, False, False),
+        ("t5", "sess-5", True, False, False),
+        ("t6", "sess-6", True, False, False),
+        ("t7", None, False, False, True),
+        (None, None, False, True, True),
+    ]
+
+
+def test_an_unmatched_terminal_is_never_the_standing_session():
+    got = decide.classify([term("t9")], [rec("s", "t1")], "IronClaude", COORD)
+    assert [c.matched for c in got] == [False]
+    assert all(c.session_id is None for c in got if not c.matched)
+
+
+def test_the_functions_write_nothing(tmp_path, monkeypatch):
+    monkeypatch.chdir(tmp_path)
+    decide.classify([term("t1")], [rec("s", "t1")], "IronClaude", COORD)
+    decide.identity_ok("COORD-IronClaude", "IronClaude")
+    assert list(tmp_path.iterdir()) == []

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
