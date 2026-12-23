06658413e98ff8b2029f0da7bea9c5f9bd0bc8a6
Review one task for spec compliance.

Task brief:
## Task 3: Read the last reply time and the helper log times

Add `last_reply_ts` and `helper_ts`, both defaulting to None, to `TranscriptTail` (`src/superclaude/cli/sweep/models.py`). In `probes.py`, `_tail_from_bytes` sets the first from the last record of type `assistant` that has a timestamp and a session id (`src/superclaude/core/WORKER-CONTRACT.md:96`: user, queue and system records do not count). `_transcript` sets the second to the newest modification time of `<project folder>/<session id>/subagents/*.jsonl`, by `stat` only, never following a symlink out of the allowed root and never opening a file. `SessionRow` gets `last_reply`, the later of the two, filled in both row-building branches of `classify_all`. A cut tail (`tail_complete` False) with no such record gives `last_reply` None whatever the helper logs say, so `silent` (Task 5) falls back to the Dispatch start (F-01).

Acceptance criteria:
- T3.AC1: A transcript ending in user, queue or system records keeps the earlier assistant time as `last_reply_ts`; one with no assistant record gives None. A test shows a cut tail with none beside a newer helper log gives `last_reply` None (F-01).
- T3.AC2: A newer helper log makes `last_reply` newer; a missing, unreadable or symlinked helper folder gives None and no failure.
- T3.AC3: `last_activity`, `_exit_contradicted`, the idle and person rules and the ask detection behave as before, and `read_transcript_tail` keeps its signature.

Global constraints:

- Never run the whole test suite locally; CI runs it. Local checks are `uv run pytest tests/sweep tests/coord_watch tests/observe` and `make lint`.
- The classifier (`src/superclaude/cli/sweep/classify.py`) reads no clock and no file: every value arrives in its input.
- The sweep stays read-only: no new Orca verb.
- `quiet` and `live but silent` ask for inspection. They never say stalled.
- `make check-plugin-mirror`, named in the source, does not exist in the Makefile. The pull request says it was not run.
- Never stage anything under `.claude/` or `.dev/issues/`. One pull request into `integration` with `Refs` for issue 1599, not a closing line.

Start sha: 06658413e98ff8b2029f0da7bea9c5f9bd0bc8a6
Diff against the start snapshot:
diff --git a/src/superclaude/cli/sweep/models.py b/src/superclaude/cli/sweep/models.py
index e96b7ac66..f5091acf2 100644
--- a/src/superclaude/cli/sweep/models.py
+++ b/src/superclaude/cli/sweep/models.py
@@ -280,6 +280,10 @@ class TranscriptTail:
     # alone), and ``""`` when a ``cwd`` is present but not a usable absolute path (such a
     # transcript is never kept and its asks are never relayed).
     launch_folder: str | None = None
+    # Issue 1599: time of the last ``assistant`` record read (user, queue and system records are
+    # not the session working) and newest modification time of its helper (subagent) logs.
+    last_reply_ts: datetime | None = None
+    helper_ts: datetime | None = None
 
 
 @dataclass(frozen=True)
@@ -324,6 +328,8 @@ class SessionRow:
     transcript_folder: str | None = None
     # Issue 1599: ``PROGRESS_*``; set by ``classify_all`` for a running Orca row, ``unknown`` elsewhere.
     progress: str = PROGRESS_UNKNOWN
+    # Issue 1599: when the session or one of its helpers last answered; None when not known.
+    last_reply: datetime | None = None
 
 
 @dataclass(frozen=True)
diff --git a/src/superclaude/cli/sweep/probes.py b/src/superclaude/cli/sweep/probes.py
index a347f64d4..ac2d9fe8e 100644
--- a/src/superclaude/cli/sweep/probes.py
+++ b/src/superclaude/cli/sweep/probes.py
@@ -1081,6 +1081,7 @@ def _tail_from_bytes(
     parsed: list[object] = []
     session_id: str | None = None
     last_ts: datetime | None = None
+    reply_ts: datetime | None = None
     for line in data.decode("utf-8", "replace").splitlines():
         if not line.strip():
             continue
@@ -1096,6 +1097,8 @@ def _tail_from_bytes(
             session_id = sid  # a complete record: both fields
             last_ts = ts  # only a complete record sets the last time (a trailing
             # record without a timestamp must not blank it)
+            if record.get("type") == "assistant":
+                reply_ts = ts
     readable = session_id is not None
     # Open asks (issue 980): read from the records already parsed above, no extra read.
     asks = detect_asks(parsed, path.stem, parse_time) if readable else ()
@@ -1115,6 +1118,7 @@ def _tail_from_bytes(
         asks=asks,
         ask_coverage_unknown=readable and not complete and not saw_reply,
         start_ts=start_ts if readable and not complete else None,
+        last_reply_ts=reply_ts,
     )
 
 
@@ -1166,6 +1170,29 @@ def _read_backward(
     return b"".join(reversed(wholes)), False
 
 
+def _helper_mtime(path: Path, root: Path | None) -> datetime | None:
+    """Newest modification time of the session's helper logs, or None (issue 1599).
+
+    A session waiting on its helpers writes nothing to its own transcript. The logs are only
+    ``stat``ed, never opened, and no symlink is followed.
+    """
+    session = path.parent / path.stem
+    folder = session / "subagents"
+    try:
+        if session.is_symlink() or folder.is_symlink():
+            return None
+        _check_inside(folder, root)
+        with os.scandir(folder) as scan:
+            times = [
+                e.stat(follow_symlinks=False).st_mtime
+                for e in scan
+                if e.name.endswith(".jsonl") and e.is_file(follow_symlinks=False)
+            ]
+        return datetime.fromtimestamp(max(times), timezone.utc) if times else None
+    except (ReadFailed, OSError, ValueError, OverflowError):
+        return None
+
+
 def _transcript(
     path: Path, root: Path | None, budget: Budget | None = None
 ) -> tuple[TranscriptTail, str | None]:
@@ -1217,7 +1244,8 @@ def _transcript(
     except OSError:
         return unreadable(mtime, "transcript not readable")
     data, complete, start_ts = result  # type: ignore[misc]
-    return _tail_from_bytes(path, data, complete, mtime, start_ts), reason
+    tail = _tail_from_bytes(path, data, complete, mtime, start_ts)
+    return replace(tail, helper_ts=_helper_mtime(path, root)), reason
 
 
 def read_transcript_tail(path: Path, root: Path | None = None) -> TranscriptTail:
diff --git a/src/superclaude/cli/sweep/classify.py b/src/superclaude/cli/sweep/classify.py
index cb00e0066..bc8ad9382 100644
--- a/src/superclaude/cli/sweep/classify.py
+++ b/src/superclaude/cli/sweep/classify.py
@@ -998,6 +998,14 @@ def _last_activity(tail: TranscriptTail) -> tuple[datetime, str]:
     return tail.mtime, "transcript st_mtime"
 
 
+def _last_reply(tail: TranscriptTail) -> datetime | None:
+    """The later of the last assistant record and the newest helper log (issue 1599)."""
+    if tail.last_reply_ts is None and not tail.tail_complete:
+        return None  # the reply may be before the cut: no helper log stands in
+    times = [t for t in (tail.last_reply_ts, tail.helper_ts) if t is not None]
+    return max(times, default=None)
+
+
 def _lifecycle(orca: OrcaObservation | None) -> str:
     # REPORT:1248: source is the Orca outcome; settled -> settled, else running;
     # no outcome observed -> unknown.
@@ -1132,6 +1140,7 @@ def classify_all(inp: SweepInput, ctx: SweepContext) -> SweepResult:
             transcript_path=tail.path if tail is not None else None,
             transcript_readable=tail.readable if tail is not None else None,
             last_activity=last,
+            last_reply=_last_reply(tail) if tail is not None else None,
             gate_policy=_gate_policy(o.task_spec_text),
             row_id=f"orca:{o.dispatch}",
             lifecycle=_lifecycle(o),
@@ -1169,6 +1178,7 @@ def classify_all(inp: SweepInput, ctx: SweepContext) -> SweepResult:
             transcript_path=tail.path,
             transcript_readable=tail.readable,
             last_activity=last,
+            last_reply=_last_reply(tail),
             gate_policy=None,
             row_id=f"transcript:{sid}",
             freshness=("stale" if stale else "fresh") if age_ok else "unknown",
diff --git a/tests/sweep/test_probes_allowlist.py b/tests/sweep/test_probes_allowlist.py
index 1e267ab6c..e1cc3399f 100644
--- a/tests/sweep/test_probes_allowlist.py
+++ b/tests/sweep/test_probes_allowlist.py
@@ -5080,3 +5080,85 @@ def test_cut_worker_page_of_an_unreadable_ledger_run_sets_truncated(
 
     assert inp.truncated is True
     assert RUN1 not in str([(s.name, s.coverage, s.unscanned) for s in inp.sources])
+
+
+# Issue 1599: the last reply of a session and the times of its helper logs.
+def _lines(*records: tuple[str, str]) -> bytes:
+    return "".join(
+        json.dumps({"type": kind, "timestamp": ts, "sessionId": "s1"}) + "\n"
+        for kind, ts in records
+    ).encode("utf-8")
+
+
+def _helper_log(path: Path, when: datetime, name: str = "agent-1.jsonl") -> Path:
+    folder = path.parent / path.stem / "subagents"
+    folder.mkdir(parents=True, exist_ok=True)
+    log = folder / name
+    log.write_text("not json: never opened")
+    os.utime(log, (when.timestamp(), when.timestamp()))
+    return log
+
+
+def test_only_an_assistant_record_sets_the_last_reply_time(sweep_root):
+    path = sweep_root.transcript(
+        raw=_lines(
+            ("assistant", "2026-11-08T07:00:00Z"),
+            ("user", "2026-11-08T08:00:00Z"),
+            ("queue-operation", "2026-11-08T08:00:01Z"),
+            ("system", "2026-11-08T08:00:02Z"),
+        )
+    )
+
+    tail = probes.read_transcript_tail(path)
+
+    assert tail.last_reply_ts == datetime(2026, 11, 8, 7, 0, tzinfo=UTC)
+    assert tail.last_record_ts == datetime(2026, 11, 8, 8, 0, 2, tzinfo=UTC)
+    assert tail.helper_ts is None  # no helper folder
+
+
+def test_a_transcript_with_no_assistant_record_has_no_last_reply_time(sweep_root):
+    path = sweep_root.transcript(raw=_lines(("user", "2026-11-08T08:00:00Z")))
+
+    assert probes.read_transcript_tail(path).last_reply_ts is None
+
+
+def test_the_newest_helper_log_sets_the_helper_time(sweep_root):
+    path = sweep_root.transcript(raw=_lines(("assistant", "2026-11-08T07:00:00Z")))
+    newest = datetime(2026, 11, 8, 9, 0, tzinfo=UTC)
+    _helper_log(path, datetime(2026, 11, 8, 8, 0, tzinfo=UTC))
+    _helper_log(path, newest, "agent-2.jsonl")
+    _helper_log(path, datetime(2026, 11, 8, 10, 0, tzinfo=UTC), "notes.txt")
+
+    assert probes.read_transcript_tail(path).helper_ts == newest
+
+
+@pytest.mark.parametrize("linked", ["session", "subagents", "log"])
+def test_a_symlinked_helper_path_gives_no_helper_time(sweep_root, tmp_path, linked):
+    path = sweep_root.transcript(raw=_lines(("assistant", "2026-11-08T07:00:00Z")))
+    elsewhere = tmp_path / "elsewhere"
+    elsewhere.mkdir()
+    real = _helper_log(elsewhere / path.name, datetime(2026, 11, 8, 9, 0, tzinfo=UTC))
+    session = path.parent / path.stem
+    link, target = {
+        "session": (session, real.parent.parent),
+        "subagents": (session / "subagents", real.parent),
+        "log": (session / "subagents" / real.name, real),
+    }[linked]
+    link.parent.mkdir(parents=True, exist_ok=True)
+    link.symlink_to(target)
+
+    assert probes.read_transcript_tail(path).helper_ts is None
+
+
+def test_an_unreadable_helper_folder_gives_no_helper_time(sweep_root, monkeypatch):
+    path = sweep_root.transcript(raw=_lines(("assistant", "2026-11-08T07:00:00Z")))
+    _helper_log(path, datetime(2026, 11, 8, 9, 0, tzinfo=UTC))
+
+    def refuse(folder):
+        raise PermissionError(folder)
+
+    monkeypatch.setattr(probes.os, "scandir", refuse)
+
+    tail = probes.read_transcript_tail(path)
+
+    assert (tail.readable, tail.helper_ts) == (True, None)
diff --git a/tests/sweep/test_classify.py b/tests/sweep/test_classify.py
index 2a05487b2..d1df8f3c2 100644
--- a/tests/sweep/test_classify.py
+++ b/tests/sweep/test_classify.py
@@ -3263,3 +3263,38 @@ def test_a_row_in_the_sweep_root_keeps_its_own_original_beside_other_copies(now)
     assert only.row.contract is original
     assert only.classification.class_name == FINISHED
     assert "parsed contract" in only.classification.evidence
+
+
+# Issue 1599: ``last_reply`` is the later of the last assistant record and the helper logs.
+# Each case: seconds before the sweep of the reply and of the helper log, whether the tail is
+# complete, and the age of ``last_reply`` the row must hold.
+@pytest.mark.parametrize(
+    ("reply", "helper", "complete", "expected"),
+    [
+        (600, None, True, 600),
+        (600, 60, True, 60),
+        (60, 600, True, 60),
+        (None, 60, True, 60),
+        (None, None, True, None),
+        (600, 60, False, 60),
+        (None, 60, False, None),
+    ],
+)
+def test_the_last_reply_of_a_row_is_the_later_of_reply_and_helper_log(
+    reply, helper, complete, expected
+):
+    now = at(12)
+
+    def ago(seconds):
+        return None if seconds is None else now - timedelta(seconds=seconds)
+
+    transcript = replace(
+        tail("S", ago(30), at(10), complete=complete),
+        last_reply_ts=ago(reply),
+        helper_ts=ago(helper),
+    )
+
+    (row,) = run(sweep_input(now, transcripts=[transcript]), make_ctx(now)).rows
+
+    assert row.row.last_reply == ago(expected)
+    assert row.row.last_activity == ago(30)

Codegraph context
index_state=error access=none checked_at=2026-12-23T06:43:00Z projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-1599 worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-1599
call codegraph only when index_state: fresh, never to widen scope
Q2b ran on the Grep/Read floor.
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
