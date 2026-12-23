77c686446e47e926328a3bc42fd92452e3c66cee
Review one task for spec compliance.

Task brief:
## Task 6: Make the watcher wake on silence and not on its own session

Depends on: Task 5

In `src/superclaude/cli/coord_watch/changes.py` add `live but silent` to `WAKE_NOW_CLASSES` and update its comment. In `observation.py` give `Row` a `settled` flag that is stored in the baseline and snapshot records but is not a compared field, and correct the comment there that a live worker has no settled outcome. A confirmed change is written to the baseline and snapshot without a wake only when the changed fields are within class, rule and progress, and either the class moves between `working` and `could not determine` on a `transcript:` row or on a row that was settled in the stored record and is settled now, or the class moves from `live but silent` back to `working`.

Acceptance criteria:
- T6.AC1: A worker first seen `live but silent` wakes at once; a `working` row that becomes `live but silent` wakes after confirmation.
- T6.AC2: A transcript row going working, could not determine, working produces no change; so does an already-settled row.
- T6.AC3: A running worker that ends with no readable result in one scan wakes, and so does a running row going `working` to `could not determine`; a change that also moves result, policy, waiting kind or person_started wakes.
- T6.AC4: A stored state file written before this change loads, treats its rows as not settled, and produces no change for an unchanged row.
- T6.AC5: `uv run pytest tests/coord_watch` passes with a case for each line above.
- T6.AC6: Start state: none, launch path unchanged: src/superclaude/cli/coord_watch/changes.py:77


Coordinator additions to this task (authorized without a new plan review; Medium findings of the plan's re-review):
- F-04: the stored `settled` flag is refreshed on a row where no compared field differs, so it does not go stale and cause an extra wake.
- INV-002: a removed worktree must not wake on progress alone: for a cleaned row against a `finished` baseline, `progress` is ignored too (it joins `CLEANUP_FIELDS` in `observation.py`).
- F-06 (a first seed stores a silent worker without announcing it): the finding's own fix is to state both cases in the pull request limits, which Task 8 does. No code change for it in this task.

Global constraints:

- Never run the whole test suite locally; CI runs it. Local checks are `uv run pytest tests/sweep tests/coord_watch tests/observe` and `make lint`.
- The classifier (`src/superclaude/cli/sweep/classify.py`) reads no clock and no file: every value arrives in its input.
- The sweep stays read-only: no new Orca verb.
- `quiet` and `live but silent` ask for inspection. They never say stalled.
- `make check-plugin-mirror`, named in the source, does not exist in the Makefile. The pull request says it was not run.
- Never stage anything under `.claude/` or `.dev/issues/`. One pull request into `integration` with `Refs` for issue 1599, not a closing line.

Start sha: 77c686446e47e926328a3bc42fd92452e3c66cee
Diff against the start snapshot:
diff --git a/src/superclaude/cli/coord_watch/changes.py b/src/superclaude/cli/coord_watch/changes.py
index ba0f7c130..da2e4d39a 100644
--- a/src/superclaude/cli/coord_watch/changes.py
+++ b/src/superclaude/cli/coord_watch/changes.py
@@ -71,11 +71,16 @@ KIND_ORDER = (
 )
 # The grace hold (issue 1347, stage 2, Task 5): a worker row first seen as "could not determine" waits this
 # long before it wakes the coordinator; one first seen in a class of ``WAKE_NOW_CLASSES`` wakes at once, and
-# one first seen in any other class joins the baseline silently. The names are exact members of
-# ``sweep.models.CLASSES``.
+# one first seen in any other class joins the baseline silently. A worker that is live but silent wakes at
+# once, because a worker sitting idle unnoticed is the case the watch exists for (issue 1599). The names are
+# exact members of ``sweep.models.CLASSES``.
 GRACE_S = 600
-WAKE_NOW_CLASSES = ("waiting on a person", "finished", "stalled (proved)")
+SILENT_CLASS = "live but silent"
+WAKE_NOW_CLASSES = ("waiting on a person", "finished", "stalled (proved)", SILENT_CLASS)
 UNKNOWN_CLASS = "could not determine"
+WORKING_CLASS = "working"
+# The fields a change may move and still be recorded without a wake (``_own_work``).
+_OWN_WORK_FIELDS = frozenset({"class", "rule", "progress"})
 # The kind a new row is announced as, by the source of its id; every other source is ``new_row``.
 NEW_KINDS = {SOURCE_PR: "pr_new", SOURCE_INBOX: "inbox_new"}
 _STAMP = "%Y-%m-%dT%H:%M:%SZ"
@@ -253,6 +258,26 @@ def _seed(
     )
 
 
+def _own_work(diff: list[str], prev: dict[str, Any], row: Row) -> bool:
+    """A confirmed change that is only a session starting or ending a spell of work (issue 1599).
+
+    A session with no Dispatch (the coordinator's own) moves between working and could not determine
+    each time it replies or rests, and a row whose Dispatch was already settled can move the same
+    way; a silent worker that replies again needs nothing. None of these wakes anybody. A settled
+    session that replied again and then rests usually reads live but silent instead, and that does
+    wake: it is the idle worker the watch exists for.
+    """
+    if "class" not in diff or not _OWN_WORK_FIELDS.issuperset(diff):
+        return False
+    old, new = prev.get("class"), row.class_name
+    if old == SILENT_CLASS and new == WORKING_CLASS:
+        return True
+    ended = row.row_id.startswith("transcript:") or bool(
+        prev.get("settled") and row.settled
+    )
+    return ended and {old, new} == {WORKING_CLASS, UNKNOWN_CLASS}
+
+
 def _was_decision(record: dict[str, Any]) -> bool:
     return record.get("waiting_kind") is not None and record.get("rule") != TERMINAL_ASK
 
@@ -394,6 +419,9 @@ def detect(
         diff = diff_fields(prev, row)
         if not diff:
             candidates.pop(diff_key, None)  # a revert before confirmation sends nothing
+            if bool(prev.get("settled")) != row.settled:
+                # not a compared field, so it is kept current here (issue 1599)
+                baseline[row_id] = snapshot[row_id] = {**prev, "settled": row.settled}
             continue
         kind = "result_changed" if diff == ["result"] else "class_changed"
         frm = {f: prev.get(f) for f in diff}
@@ -402,9 +430,12 @@ def detect(
         if cand is None or cand["kind"] != kind or cand["to"] != to:
             candidates[diff_key] = candidate(kind, frm, to)
         elif confirmed(cand):
-            changes.append(_change(kind, row_id, frm, to))
             candidates.pop(diff_key)
             snapshot[row_id] = fold(prev, row, now)
+            if _own_work(diff, prev, row):
+                baseline[row_id] = snapshot[row_id]  # recorded, no wake
+            else:
+                changes.append(_change(kind, row_id, frm, to))
 
     for row_id in sorted(set(state.baseline) - set(obs.rows)):
         prev = state.baseline[row_id]
diff --git a/src/superclaude/cli/coord_watch/observation.py b/src/superclaude/cli/coord_watch/observation.py
index 9b6d521c9..fbd577850 100644
--- a/src/superclaude/cli/coord_watch/observation.py
+++ b/src/superclaude/cli/coord_watch/observation.py
@@ -113,8 +113,9 @@ FINGERPRINT_FIELDS = (
     "progress",
 )
 # The fields that move when a finished worker's worktree is removed (issue 1443): its row becomes
-# "could not determine", so ``diff_fields`` ignores these three for a ``cleaned`` row and no others.
-CLEANUP_FIELDS = ("class", "rule", "result")
+# "could not determine", or live but silent with quiet progress when Orca still calls the worker live
+# (issue 1599), so ``diff_fields`` ignores these four for a ``cleaned`` row and no others.
+CLEANUP_FIELDS = ("class", "rule", "result", "progress")
 
 
 @dataclass(frozen=True)
@@ -140,6 +141,9 @@ class Row:
     # ``detail.dimensions.progress`` of the sweep row (issue 1599). A payload without it reads as
     # ``advancing``, so a sweep that does not publish it never produces a change.
     progress: str = PROGRESS_ADVANCING
+    # ``detail.dimensions.lifecycle`` is ``settled``. Stored in the baseline and snapshot records, but
+    # not in ``fields()`` or the fingerprint: ``changes._own_work`` reads it (issue 1599).
+    settled: bool = False
 
     @property
     def terminal_ask(self) -> bool:
@@ -276,7 +280,8 @@ def _ended(rows: list[dict[str, Any]], sources: list[dict[str, Any]]) -> frozens
     (the sweep sets it from the outcome Orca reports for that worker, ``classify._lifecycle``), and the
     Run-level worker list was read without a gap: at least one ``orca worker-list`` source is present and
     none of them carries an ``unscanned`` reason. A row exists only because that list named its dispatch,
-    and a live worker has no settled outcome, so a settled row in a fully read list is an ended worker.
+    and a settled outcome closes that dispatch, so a settled row in a fully read list is an ended worker.
+    Its session may still be live and replying (issue 1599); the row's class shows that, not this proof.
     Any worker-list gap, or no worker-list source at all, proves nothing.
     """
     lists = [
@@ -470,6 +475,7 @@ def observe(
                 cleaned=r["row_id"] in cleaned,
                 waived=r["row_id"] in waived,
                 progress=r["progress"],
+                settled=r["lifecycle"] == SETTLED,
             )
             for r in rows
         },
@@ -486,8 +492,8 @@ def diff_fields(record: dict[str, Any], row: Row) -> list[str]:
     """The fingerprint fields where ``row`` differs from a stored ``record``.
 
     A ``cleaned`` row (issue 1443) against a baseline of ``finished`` does not differ in ``class``,
-    ``rule`` or ``result``: the worker's worktree was removed, which turns it into "could not determine",
-    and that is not a change of the worker. The other fields (``waiting_kind``, ``policy``,
+    ``rule``, ``result`` or ``progress``: the worker's worktree was removed, which turns it into "could
+    not determine" (or live but silent), and that is not a change of the worker. The other fields (``waiting_kind``, ``policy``,
     ``person_started``) are still compared, so a real change on such a row is still reported. When
     nothing else differs, ``changes.detect`` takes the empty answer as "no difference" and drops a
     pending candidate, where an unread row is skipped and keeps its candidate frozen; ``changes.py`` is
@@ -524,6 +530,7 @@ def fold(previous: dict[str, Any] | None, row: Row, seen_at: str) -> dict[str, A
     if previous is None:
         return {
             **row.fields(),
+            "settled": row.settled,
             "first_seen_at": seen_at,
             "frozen": row.terminal_ask,
             "entered_in_ask": row.terminal_ask,
@@ -532,6 +539,7 @@ def fold(previous: dict[str, Any] | None, row: Row, seen_at: str) -> dict[str, A
         return {**previous, "frozen": True}
     return {
         **row.fields(),
+        "settled": row.settled,
         "first_seen_at": previous["first_seen_at"],
         "frozen": False,
         "entered_in_ask": previous.get("entered_in_ask", False),
diff --git a/tests/coord_watch/test_changes.py b/tests/coord_watch/test_changes.py
index 3ae761715..1f1ac1b5d 100644
--- a/tests/coord_watch/test_changes.py
+++ b/tests/coord_watch/test_changes.py
@@ -50,6 +50,7 @@ def row(
     unread=False,
     result=None,
     progress="advancing",
+    settled=False,
 ):
     return Row(
         row_id=row_id,
@@ -62,6 +63,7 @@ def row(
         notes=(),
         unread=unread,
         progress=progress,
+        settled=settled,
     )
 
 
@@ -957,7 +959,7 @@ def test_an_incomplete_seed_attempt_keeps_the_markers_it_was_given():
 # in the baseline record (``held_at``), written to the baseline and to the snapshot.
 
 UNKNOWN = "could not determine"
-WAKE_NOW = ("waiting on a person", "finished", "stalled (proved)")
+WAKE_NOW = ("waiting on a person", "finished", "stalled (proved)", "live but silent")
 
 
 def unknown(row_id="orca:u"):
@@ -1625,3 +1627,152 @@ def test_a_first_seed_is_not_blocked_by_a_failing_inbox_source(tmp_path):
 def test_a_complete_inbox_source_is_scanned_and_a_failed_one_is_not(tmp_path):
     assert "inbox" in seen_inbox(tmp_path, 0, ["m1"]).scanned_sources
     assert "inbox" not in seen_inbox(tmp_path, 0, [], failing=True).scanned_sources
+
+
+# --- silence and a session's own work (issue 1599) -----------------------------------------------
+
+SILENT = "live but silent"
+
+
+def silent(row_id="orca:d1"):
+    return row(row_id, cls=SILENT, rule="silent", progress="quiet")
+
+
+def resting(row_id, **kw):
+    return row(row_id, cls="could not determine", rule="fallback", **kw)
+
+
+def feed(state, *rows):
+    """One observation per row, ``HYSTERESIS_S`` apart; every change any of them sent."""
+    sent = []
+    for n, current in enumerate(rows, start=1):
+        result = detect(obs(n * HYSTERESIS_S, current), state, at(0))
+        sent += result.changes
+        state = result.state()
+    return sent, state
+
+
+def test_a_worker_first_seen_silent_wakes_at_once():
+    state = seeded(row("orca:d1"))
+
+    result = detect(obs(300, row("orca:d1"), silent("orca:d2")), state, at(300))
+
+    assert kinds(result) == [("new_row", "orca:d2")]
+
+
+def test_a_working_row_that_becomes_silent_wakes_after_confirmation():
+    state = seeded(row("orca:d1"))
+
+    first = detect(obs(300, silent()), state, at(300))
+    woke = detect(obs(300 + HYSTERESIS_S, silent()), first.state(), at(0))
+
+    assert first.quiet
+    assert kinds(woke) == [("class_changed", "orca:d1")]
+
+
+def test_a_silent_row_that_replies_again_is_recorded_without_a_wake():
+    working = row("orca:d1")
+
+    sent, state = feed(seeded(silent()), working, working)
+
+    assert not sent
+    assert state.baseline["orca:d1"]["class"] == "working"
+
+
+@pytest.mark.parametrize(
+    ("row_id", "settled"),
+    [("transcript:s1", False), ("orca:d1", True)],
+    ids=["transcript", "already-settled"],
+)
+def test_a_session_resting_and_resuming_its_work_sends_nothing(row_id, settled):
+    working = row(row_id, settled=settled)
+    rest = resting(row_id, settled=settled)
+
+    sent, state = feed(seeded(working), rest, rest, working, working)
+
+    assert not sent and not state.candidates
+    assert state.baseline[row_id]["class"] == "working"
+
+
+@pytest.mark.parametrize("settled", [True, False], ids=["ends", "keeps-running"])
+def test_a_running_worker_that_stops_with_no_readable_result_wakes(settled):
+    rest = resting("orca:d1", settled=settled)
+
+    sent, _ = feed(seeded(row("orca:d1")), rest, rest)
+
+    assert [c["kind"] for c in sent] == ["class_changed"]
+
+
+@pytest.mark.parametrize(
+    ("before", "after"),
+    [
+        ({}, {"result": "succeeded"}),
+        ({}, {"policy": "frozen"}),
+        # a row that only enters the decision set is muted by design, so the kind is moved out of it
+        ({"waiting_kind": "b"}, {}),
+        ({}, {"person_started": True}),
+    ],
+    ids=["result", "policy", "waiting-kind", "person-started"],
+)
+def test_a_change_that_also_moves_another_field_wakes(before, after):
+    working = replace(row("transcript:s1"), **before)
+    rest = replace(resting("transcript:s1"), **after)
+
+    sent, _ = feed(seeded(working), rest, rest)
+
+    assert [c["kind"] for c in sent] == ["class_changed"]
+
+
+def test_an_old_state_file_reads_its_rows_as_not_settled_and_then_keeps_the_flag():
+    record = fold(None, row("orca:d1"), at(0))
+    del record["settled"]  # a state file written before this change
+    state = DetectorState(
+        baseline={"orca:d1": {**record, "entered_in_ask": False}}, seeded=True
+    )
+    working = row("orca:d1", settled=True)
+
+    sent, state = feed(state, working)
+    assert not sent and not state.candidates
+    assert state.baseline["orca:d1"]["settled"] is True
+
+    rest = resting("orca:d1", settled=True)
+    sent, _ = feed(state, rest, rest)
+    assert not sent
+
+
+def test_a_removed_worktree_sends_nothing_for_the_progress_it_moves():
+    done = row("orca:d1", cls="finished", rule="finished", settled=True)
+    gone = replace(silent(), settled=True, cleaned=True)
+
+    sent, state = feed(seeded(done), gone, gone)
+
+    assert not sent and not state.candidates
+
+
+@pytest.mark.parametrize(
+    ("lifecycle", "settled"), [("settled", True), ("running", False)]
+)
+def test_observe_reads_the_settled_flag_from_the_lifecycle(
+    tmp_path, lifecycle, settled
+):
+    payload = {
+        "schema_version": 1,
+        "observed_at": at(0),
+        "window": "6h",
+        "scope": {"root": str(tmp_path), "runs": [RUN]},
+        "sources": [],
+        "rows": [
+            {
+                "row_id": "orca:d1",
+                "class": "working",
+                "waiting_kind": None,
+                "rule": "working",
+                "policy": None,
+                "person_started": False,
+                "notes": [],
+                "detail": {"dimensions": {"lifecycle": lifecycle, "result": None}},
+            }
+        ],
+    }
+
+    assert observe(payload, tmp_path).rows["orca:d1"].settled is settled

Codegraph context
index_state=error access=none checked_at=2026-12-23T06:43:00Z projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-1599 worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-1599
call codegraph only when index_state: fresh, never to widen scope
Q2b ran on the Grep/Read floor.
Delta diff from the previous reviewed tree (empty on the first review):
diff --git a/src/superclaude/cli/coord_watch/changes.py b/src/superclaude/cli/coord_watch/changes.py
index e7b362640..da2e4d39a 100644
--- a/src/superclaude/cli/coord_watch/changes.py
+++ b/src/superclaude/cli/coord_watch/changes.py
@@ -261,9 +261,11 @@ def _seed(
 def _own_work(diff: list[str], prev: dict[str, Any], row: Row) -> bool:
     """A confirmed change that is only a session starting or ending a spell of work (issue 1599).
 
-    A session with no Dispatch (the coordinator's own), or one whose Dispatch was already settled,
-    moves between working and could not determine each time it replies or rests; a silent worker
-    that replies again needs nothing. None of these wakes anybody.
+    A session with no Dispatch (the coordinator's own) moves between working and could not determine
+    each time it replies or rests, and a row whose Dispatch was already settled can move the same
+    way; a silent worker that replies again needs nothing. None of these wakes anybody. A settled
+    session that replied again and then rests usually reads live but silent instead, and that does
+    wake: it is the idle worker the watch exists for.
     """
     if "class" not in diff or not _OWN_WORK_FIELDS.issuperset(diff):
         return False
Earlier blocking findings of this start (empty on the first review):
F1.1 sev=blocking trigger=B2 ac=scope at=src/superclaude/cli/coord_watch/changes.py:264 anchor=src/superclaude/cli/sweep/classify.py:433 chk=n,y,n,n family=own-work-docstring fix=reword the docstring of `_own_work` so it says that only a session with no Dispatch regularly moves between working and could not determine, and add the limit to the pull request limits first=A1 origin=new: The docstring says a session whose Dispatch was already settled moves between working and could not determine each time it replies or rests. A settled session that replied after its close reads live but silent when it rests, and that change wakes.
Saved-probe re-check hit locations (may be empty):
src/superclaude/cli/coord_watch/changes.py:265
src/superclaude/cli/coord_watch/changes.py:267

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
