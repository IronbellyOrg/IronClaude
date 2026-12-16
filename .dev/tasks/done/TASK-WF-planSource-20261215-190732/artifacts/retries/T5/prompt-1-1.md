2fa00b050a7f1d0ba36c09a1c5f52c2baf2b9e3e
Review one task for spec compliance.

Task brief: ## Task 5: Answer logic when no coordinator terminal is connected

Depends on: Task 4

Continue the same answer function (same evaluation order) for the case where no coordinator terminal is connected or the Coordinator worktree is missing. It writes nothing. In order: a record exists and the worktree is missing gives `wait` (`worktree-missing`), a person decides; a record exists and nothing is connected gives `wait` (`record-no-terminal`); the creation marker is spent and no session has appeared gives `wait` (`marker-spent`), and this comes before any saved-evidence answer; no record, no marker and saved evidence (a saved conversation or a tab record for the Coordinator folder) gives `ambiguous` (`saved-evidence-blocks-create`) with `candidates`, never `create`; with no record, no connected terminal, no marker and no saved evidence the answer is `create` (`no-prior-session`). When the worktree is missing and `--worktree-path` is absent, the saved-evidence check goes by repo name (Task 2); when that pattern cannot be evaluated the answer is `unknown`. The function never launches anything and never reads `worker-list`.

Covers: REQ-1399002, REQ-1399004

Acceptance criteria:
- `tests/cli/test_coordinator_standing_decide_idle.py` passes and covers: the real 2026-12-13 shape (no record, nothing connected, a saved conversation and 30 tab records for the Coordinator folder present, no marker) gives `ambiguous` with candidates and never `create`, and the test fails if the saved-evidence block is removed; the same state with a record gives `wait` (`record-no-terminal`); a new workspace with no evidence and nothing connected gives `create`, and after the marker is spent the next answer is `wait` (`marker-spent`) even when saved evidence has appeared.
- `--worktree-missing` with a record gives `wait` (`worktree-missing`); with no record, no evidence and no marker gives `create`; after the marker is spent gives `wait`; with no worktree path and a planted evidence folder for the repo gives `ambiguous`, not `create`; an unevaluable by-name pattern gives `unknown`.
- Overlapping answers follow the one order stated in Task 4 and this task (unknown, then connected-terminal rules, then worktree-missing, record, marker, evidence, create) and a parametrized test pins that order.
- The function is asserted to perform no file write and no Orca call.

AC ids (source order): T5.AC1, T5.AC2, T5.AC3, T5.AC4
Global constraints: ## Constraints

- All IronClaude fixes for this issue go in this one branch: the verb group with its tests, the ask-net change with its migration, the temporary `/sc:handoff` command with its tests, and the coordinator-rule changes in `src/superclaude/core/WORKER-CONTRACT.md` with its contract test. No task edits the Coder repository or the Coder script `coordinator-ensure`; that edit belongs to the Coder coordinator under Coder 531 and 552.
- Edit `src/superclaude/`, `tests/` and the documents named in Task 14 and Task 17 only. The `.claude/` copies are made by `make sync-dev` and are never staged. Nothing in this plan stages, commits or pushes.
- Use `uv run` for every Python command; tests run with `uv run pytest`.
- The owner decided the restart rule on 2026-12-15: the coordinator restarts agents, as new agents inside its Run through `worker-start`, only for the worktrees it needs to interface with; an inactive worktree, or one it has no reason to interact with, gets no new agent; every respawn gets a handoff document made from the prior work agent's session log (the most relevant log when there were several); a temporary v0 `/sc:handoff` command is part of this branch. The owner then decided (2026-12-15, quoted): "yes the coordinator close a still-running old agent itself, after saving its session log into the handoff document, and then start the new agent inside its Run": for a worktree with a still-running old agent the coordinator generates the handoff document from that agent's session log first, then closes the old agent itself, then starts the new agent inside its Run, and Task 15 widens the closing rule of the worker contract for exactly that case. No task attaches an existing agent or terminal to a Run, no task asks Orca for such a verb, and no task adds an owner decision of its own. The full `/sc:handoff` (v2) is a separate issue and has no task here.
- Owner decisions already given: a failed launch keeps the creation marker spent and a person clears it; the alert bound while waiting is 24 hours by default (`COORD_WAIT_ALERT_SECS=86400`).
- The verb never launches a session, never resumes a session by id and never closes a tab. `decide` never reads `worker-list` and never depends on the ownership report.
- The names `coordinator-standing` (verb group) and `coordinator-standing/1` (output schema) are provisional but frozen for interface version 1. Every task that mentions an exit code uses this table: 0 an answer was printed, 2 usage error or refused argument, 3 internal error or state directory not writable, 4 `begin-create` found the marker already spent, 5 person-run command found the lock busy.
- A primitive that is installed to `~/.claude/` (a command, a skill, an agent, a core document) never names a `src/superclaude/...` path; Task 13, Task 15 and Task 16 text uses installed names only.
Start sha: 2fa00b050a7f1d0ba36c09a1c5f52c2baf2b9e3e
Diff against the start snapshot: --- a/src/superclaude/cli/coord_standing/decide.py
+++ b/src/superclaude/cli/coord_standing/decide.py
@@ -296,3 +296,58 @@
         return Answer("ambiguous", "identity-check-failed", candidates=candidates)
     store.write_record(ev.repo, only.session_id, "first-seen", ev.state_dir, now)
     return Answer("keep", "first-seen-recorded", only.session_id)
+
+
+def _saved_evidence_candidates(ev: Evidence) -> tuple[dict, ...]:
+    """One candidate per saved session of the Coordinator folder: its conversation, its tab record, or both."""
+    labels: dict[str, set[str]] = {}
+    when: dict[str, datetime | None] = {}
+    for c in ev.conversations or ():
+        labels.setdefault(c.session_id, set()).add("saved conversation")
+        when[c.session_id] = c.last_activity
+    for r in ev.tab_records:
+        labels.setdefault(r.session_id, set()).add("tab record")
+        when.setdefault(r.session_id, None)
+    return sorted_candidates(
+        (sid, when[sid], " + ".join(sorted(kinds))) for sid, kinds in labels.items()
+    )
+
+
+def answer_idle(ev: Evidence) -> Answer:
+    """The answer when no coordinator terminal is connected, or the Coordinator worktree is missing.
+
+    It writes nothing. In order: a record with a missing worktree is ``wait`` (``worktree-missing``); a record
+    with nothing connected is ``wait`` (``record-no-terminal``); a spent marker is ``wait`` (``marker-spent``),
+    before any saved-evidence answer; saved evidence for the Coordinator folder is ``ambiguous``
+    (``saved-evidence-blocks-create``) and never ``create``; otherwise ``create``. A marker or saved
+    conversations that could not be read give ``unknown``, because ``create`` must never rest on a guess.
+    """
+    if ev.record is not None:
+        if ev.worktree_missing:
+            return Answer("wait", "worktree-missing")
+        return Answer("wait", "record-no-terminal")
+    if ev.marker_spent is None:
+        return unknown()
+    if ev.marker_spent:
+        return Answer("wait", "marker-spent")
+    if ev.conversations is None:
+        return unknown()
+    if ev.conversations or ev.tab_records:
+        return Answer(
+            "ambiguous",
+            "saved-evidence-blocks-create",
+            candidates=_saved_evidence_candidates(ev),
+        )
+    return Answer("create", "no-prior-session")
+
+
+def answer(repo: str, *, now: datetime | None = None, **inputs) -> Answer:
+    """The whole answer: ``gather`` the inputs, then the connected or the idle rules.
+
+    ``inputs`` are the keyword arguments of ``gather``. The alert step (``waiting``) is separate and is
+    not called here.
+    """
+    ev = gather(repo, **inputs)
+    if isinstance(ev, Answer):
+        return ev
+    return answer_connected(ev, now) if ev.connected else answer_idle(ev)

diff --git a/tests/cli/test_coordinator_standing_decide_idle.py b/tests/cli/test_coordinator_standing_decide_idle.py
new file mode 100644
index 000000000..f35003688
--- /dev/null
+++ b/tests/cli/test_coordinator_standing_decide_idle.py
@@ -0,0 +1,301 @@
+"""Task 5 of issue 1399: the answer when no coordinator terminal is connected."""
+
+from __future__ import annotations
+
+import json
+import os
+import subprocess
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
+    def __init__(self, root: Path):
+        self.root = root
+        self.tabs = root / "tabs"
+        self.projects = root / "projects"
+        self.state = root / "state"
+        self.terminals_file = root / "terminals.json"
+        self.worktrees_file = root / "worktrees.json"
+        for p in (self.tabs, self.projects, self.state):
+            p.mkdir()
+        self.terminals_file.write_text(
+            json.dumps({"ok": True, "result": {"terminals": []}})
+        )
+
+    def conversation(self, session, mtime=1_700_000_000, folder=FOLDER):
+        (self.projects / folder).mkdir(exist_ok=True)
+        f = self.projects / folder / f"{session}.jsonl"
+        f.write_text("{}\n")
+        os.utime(f, (mtime, mtime))
+
+    def tab(self, session, handle, folder=COORD):
+        (self.tabs / f"pane-{session}").write_text(f"{session}\n{folder}\n{handle}\n")
+
+    def pile(self):
+        """The real 2026-12-13 shape: one saved conversation and 30 tab records, nothing connected."""
+        self.conversation("sess-live", 1_700_000_500)
+        for i in range(30):
+            self.tab(f"old-{i:02d}", f"term_old{i:02d}")
+
+    def record(self, session="sess-recorded"):
+        store.write_record(REPO, session, "person", self.state, NOW)
+
+    def spend(self):
+        assert store.try_create_marker(REPO, self.state, NOW)
+
+    def snapshot(self):
+        return sorted(
+            (str(p.relative_to(self.root)), p.read_bytes() if p.is_file() else b"")
+            for p in self.root.rglob("*")
+        )
+
+    def ask(self, *, missing=False, path=COORD, **kw):
+        args = dict(
+            worktree_path=path,
+            terminals_json=self.terminals_file,
+            state_dir=self.state,
+            tab_records_dir=self.tabs,
+            projects_dir=self.projects,
+        )
+        if missing:
+            args["worktree_missing"] = True
+            args["terminals_json"] = None
+        else:
+            args["worktree_id"] = WID
+        args.update(kw)
+        return decide.answer(REPO, now=NOW, **args)
+
+
+@pytest.fixture
+def lab(tmp_path):
+    return Lab(tmp_path)
+
+
+def pair(got):
+    return (got.answer, got.reason)
+
+
+def test_the_real_2026_12_13_shape_is_ambiguous_and_never_create(lab):
+    lab.pile()
+    got = lab.ask()
+    assert pair(got) == ("ambiguous", "saved-evidence-blocks-create")
+    assert got.answer != "create"
+    ids = [c["session_id"] for c in got.candidates]
+    assert ids[0] == "sess-live"  # the one with a conversation date is newest
+    assert len(ids) == 31 and len(set(ids)) == 31
+    assert got.candidates[0]["label"] == "saved conversation"
+    assert (
+        got.candidates[1]["label"] == "tab record"
+        and got.candidates[1]["last_activity"] is None
+    )
+
+
+def test_the_same_state_without_the_saved_evidence_is_create(lab):
+    # mutation check: the block is the only thing that stops this answer being create
+    assert pair(lab.ask()) == ("create", "no-prior-session")
+
+
+def test_one_tab_record_alone_blocks_create(lab):
+    lab.tab("sess-x", "term_x")
+    assert pair(lab.ask()) == ("ambiguous", "saved-evidence-blocks-create")
+
+
+def test_one_saved_conversation_alone_blocks_create(lab):
+    lab.conversation("sess-x")
+    assert pair(lab.ask()) == ("ambiguous", "saved-evidence-blocks-create")
+
+
+def test_the_same_state_with_a_record_is_wait_record_no_terminal(lab):
+    lab.pile()
+    lab.record()
+    assert pair(lab.ask()) == ("wait", "record-no-terminal")
+
+
+def test_after_the_marker_is_spent_the_answer_is_wait_even_when_evidence_appears(lab):
+    assert pair(lab.ask()) == ("create", "no-prior-session")
+    lab.spend()
+    assert pair(lab.ask()) == ("wait", "marker-spent")
+    lab.pile()  # a launched session left its evidence behind
+    assert pair(lab.ask()) == ("wait", "marker-spent")
+
+
+def test_worktree_missing_with_a_record_is_wait(lab):
+    lab.record()
+    assert pair(lab.ask(missing=True)) == ("wait", "worktree-missing")
+
+
+def test_worktree_missing_without_anything_is_create_and_then_wait(lab):
+    assert pair(lab.ask(missing=True)) == ("create", "no-prior-session")
+    lab.spend()
+    assert pair(lab.ask(missing=True)) == ("wait", "marker-spent")
+
+
+def test_a_coordinator_row_absent_from_the_worktree_list_counts_as_missing(lab):
+    lab.worktrees_file.write_text(
+        json.dumps(
+            {
+                "ok": True,
+                "result": {"worktrees": [{"id": "a", "path": "/x/IronClaude/issue-1"}]},
+            }
+        )
+    )
+    got = decide.answer(
+        REPO,
+        now=NOW,
+        terminals_json=lab.terminals_file,
+        worktrees_json=lab.worktrees_file,
+        state_dir=lab.state,
+        tab_records_dir=lab.tabs,
+        projects_dir=lab.projects,
+    )
+    assert pair(got) == ("create", "no-prior-session")
+
+
+def test_missing_worktree_and_no_path_checks_saved_evidence_by_repo_name(lab):
+    lab.conversation("sess-x")  # planted under the repo's Coordinator folder name
+    assert pair(lab.ask(missing=True, path=None)) == (
+        "ambiguous",
+        "saved-evidence-blocks-create",
+    )
+    lab.tab(
+        "sess-y", "term_y"
+    )  # by repo name the tab records match by their folder suffix
+    assert len(lab.ask(missing=True, path=None).candidates) == 2
+
+
+def test_evidence_of_a_longer_repo_name_does_not_block_create(lab):
+    lab.conversation(
+        "sess-t", folder="-home-coder-workspaces-worktrees-IronClaudeTools-Coordinator"
+    )
+    lab.tab(
+        "sess-t2",
+        "term_t",
+        folder="/home/coder/workspaces/worktrees/IronClaudeTools/Coordinator",
+    )
+    assert pair(lab.ask(missing=True, path=None)) == ("create", "no-prior-session")
+
+
+def test_an_unevaluable_by_name_pattern_is_unknown(lab):
+    (lab.root / "projects").rmdir()
+    (lab.root / "projects").write_text("a file where the projects folder should be")
+    assert pair(lab.ask(missing=True, path=None)) == ("unknown", "unreadable-input")
+
+
+def test_an_unreadable_marker_is_unknown(lab):
+    store.marker_path(REPO, lab.state).mkdir()  # a marker that is not a plain file
+    assert pair(lab.ask()) == ("unknown", "unreadable-input")
+
+
+def test_a_record_answer_does_not_need_the_saved_evidence_to_be_readable(lab):
+    lab.record()
+    (lab.root / "projects").rmdir()
+    (lab.root / "projects").write_text("not a folder")
+    assert pair(lab.ask()) == ("wait", "record-no-terminal")
+
+
+@pytest.mark.parametrize(
+    "state, expected",
+    [
+        # (record, marker, evidence, missing) -> the stated order: worktree-missing, record, marker, evidence, create
+        (dict(record=1, marker=1, evidence=1, missing=1), ("wait", "worktree-missing")),
+        (
+            dict(record=1, marker=1, evidence=1, missing=0),
+            ("wait", "record-no-terminal"),
+        ),
+        (
+            dict(record=1, marker=0, evidence=0, missing=0),
+            ("wait", "record-no-terminal"),
+        ),
+        (dict(record=0, marker=1, evidence=1, missing=0), ("wait", "marker-spent")),
+        (dict(record=0, marker=1, evidence=1, missing=1), ("wait", "marker-spent")),
+        (
+            dict(record=0, marker=0, evidence=1, missing=0),
+            ("ambiguous", "saved-evidence-blocks-create"),
+        ),
+        (
+            dict(record=0, marker=0, evidence=1, missing=1),
+            ("ambiguous", "saved-evidence-blocks-create"),
+        ),
+        (
+            dict(record=0, marker=0, evidence=0, missing=0),
+            ("create", "no-prior-session"),
+        ),
+        (
+            dict(record=0, marker=0, evidence=0, missing=1),
+            ("create", "no-prior-session"),
+        ),
+    ],
+)
+def test_overlapping_answers_follow_one_order(lab, state, expected):
+    if state["record"]:
+        lab.record()
+    if state["marker"]:
+        lab.spend()
+    if state["evidence"]:
+        lab.pile()
+    assert pair(lab.ask(missing=bool(state["missing"]))) == expected
+
+
+def test_a_connected_terminal_is_decided_by_the_connected_rules_before_the_idle_ones(
+    lab,
+):
+    lab.spend()
+    lab.pile()
+    lab.terminals_file.write_text(
+        json.dumps(
+            {
+                "ok": True,
+                "result": {
+                    "terminals": [
+                        {
+                            "handle": "term_live",
+                            "title": "COORD-IronClaude",
+                            "connected": True,
+                            "agentIdentity": "claude",
+                            "worktreeId": WID,
+                            "worktreePath": COORD,
+                        }
+                    ]
+                },
+            }
+        )
+    )
+    lab.tab("sess-live", "term_live")
+    assert pair(lab.ask()) == ("keep", "first-seen-recorded")  # not wait/marker-spent
+
+
+def test_the_idle_answer_writes_nothing_and_calls_no_orca(lab, monkeypatch):
+    def boom(*_a, **_k):
+        raise AssertionError("an Orca or child process call")
+
+    for name in ("run", "Popen", "check_output", "call", "check_call"):
+        monkeypatch.setattr(subprocess, name, boom)
+    monkeypatch.setattr(os, "system", boom)
+    cases = [lab.ask(), lab.ask(missing=True)]
+    lab.pile()
+    cases += [lab.ask(), lab.ask(missing=True)]
+    lab.record()
+    cases += [lab.ask(), lab.ask(missing=True)]
+    lab.spend()
+    lab_snap = lab.snapshot()
+    cases += [lab.ask(), lab.ask(missing=True)]
+    assert lab.snapshot() == lab_snap
+    assert {c.answer for c in cases} <= {"create", "ambiguous", "wait"}
+
+
+def test_no_idle_answer_creates_files(lab):
+    before = lab.snapshot()
+    lab.ask()
+    lab.ask(missing=True)
+    assert lab.snapshot() == before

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
