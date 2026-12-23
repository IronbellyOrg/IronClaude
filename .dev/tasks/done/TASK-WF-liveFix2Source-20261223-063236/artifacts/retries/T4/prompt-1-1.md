0eea34ccc71e8aadadb83085ca9b9ba7638fa97b
Review one task for spec compliance.

Task brief:
## Task 4: Class a replying session as working

Depends on: Task 2
Depends on: Task 3

Widen `_rule_working` in `classify.py` with a second way to match, keeping the rule name `working` and its place before `finished`, so no rule name changes when Orca's verdict flips and the blocked-contract, exit-proof, fenced, waiting-signal and terminal-ask rules keep priority. The new way matches a readable joined transcript whose `last_reply` is at most `QUIET_AFTER_S` old and not later than the comparison time, whatever the Orca outcome and liveness verdict, except: a settled Orca row needs a known `dispatch_ended` and a reply more than `EXIT_CONTRADICTION_MARGIN` after it, and a row with no Orca row needs `person_started` not True. Its evidence names the reply time and the Orca values it did not use, never an age.

In `classify_all`, a row classed by its replies is not forced to `could not determine` by an unreadable contract source, by a transcript that changed while being read but has a usable tail, or by a kept-copy conflict; the notes stay on the row. A doubtful join, a duplicated Dispatch and an unreadable transcript still force it. `progress_of` gives `advancing` for a `working` row with a fresh reply, settled and transcript rows included, and measures the existing unsettled-row path from `last_reply`.

Acceptance criteria:
- T4.AC1: Settled rows reading `live`, `exited` and `unverifiable` with a fresh reply after the close read `working` and `advancing`; a reply within 60 seconds of the close, a settled row with no close time and a reply stamped after the collection end do not.
- T4.AC2: A replying row with an unreadable contract, a changed-during-read transcript or a kept-copy conflict reads `working` with progress; one with a doubtful join, a duplicated Dispatch or an unreadable transcript reads `could not determine`.
- T4.AC3: A session waiting on a person stays waiting; a person's own session stays `person session (active)`; a finished row with no later reply stays `finished`.
- T4.AC4: `tests/sweep/test_classify.py` (the exited-but-writing case, the progress cases) is updated to these outcomes.
- T4.AC5: The first test of Task 1 passes.


Coordinator addition to this task (authorized without a new plan review; finding F-05 of the plan's re-review): the kept-copy conflict is forced to "could not determine" inside `classify` (the `_kept_conflict` branch of `src/superclaude/cli/sweep/classify.py`), not inside `classify_all`. So the exemption for a row classed by its replies is made in `classify`; the unreadable-contract and changed-during-read exemptions stay in `classify_all`.

Global constraints:

- Never run the whole test suite locally; CI runs it. Local checks are `uv run pytest tests/sweep tests/coord_watch tests/observe` and `make lint`.
- The classifier (`src/superclaude/cli/sweep/classify.py`) reads no clock and no file: every value arrives in its input.
- The sweep stays read-only: no new Orca verb.
- `quiet` and `live but silent` ask for inspection. They never say stalled.
- `make check-plugin-mirror`, named in the source, does not exist in the Makefile. The pull request says it was not run.
- Never stage anything under `.claude/` or `.dev/issues/`. One pull request into `integration` with `Refs` for issue 1599, not a closing line.

Start sha: 0eea34ccc71e8aadadb83085ca9b9ba7638fa97b
Diff against the start snapshot:
diff --git a/src/superclaude/cli/sweep/classify.py b/src/superclaude/cli/sweep/classify.py
index bc8ad9382..f219d257d 100644
--- a/src/superclaude/cli/sweep/classify.py
+++ b/src/superclaude/cli/sweep/classify.py
@@ -101,6 +101,8 @@ NOTE_NO_CONTRACT = "no contract read for this row; finished needs a parsed contr
 # Prefix of the note a parsed contract that fails ``contract_problems`` adds to its row.
 # Must equal ``report.INVALID_CONTRACT``.
 NOTE_INVALID_CONTRACT = "invalid contract:"
+# Forced notes that do not undo a row classed by its replies (issue 1599).
+_REPLY_EXEMPT = frozenset({NOTE_CONTRACT_UNREADABLE, NOTE_INCONSISTENT})
 REASON_WORKTREE_UNREADABLE = "unscanned: worktree not readable"
 REASON_NOT_OBSERVABLE = (
     "report read, open PR and unmerged commits not observable"  # SPEC section 7
@@ -322,6 +324,30 @@ def _exit_contradicted(row: SessionRow, ctx: SweepContext) -> bool:
     )
 
 
+def _replying(row: SessionRow, ctx: SweepContext) -> bool:
+    """A fresh reply shows the session is working, whatever Orca says (issue 1599).
+
+    A settled Dispatch needs a reply past its close, by the same margin as the exit check, and a
+    session with no Orca row that a person started is left to the person rules.
+    """
+    last = row.last_reply
+    if (
+        row.transcript_readable is not True
+        or last is None
+        or not 0 <= (ctx.now - last).total_seconds() <= QUIET_AFTER_S
+    ):
+        return False
+    orca = row.orca
+    if orca is None:
+        return row.person_started is not True
+    if not _settled(orca):
+        return True
+    return (
+        orca.dispatch_ended is not None
+        and last > orca.dispatch_ended + EXIT_CONTRADICTION_MARGIN
+    )
+
+
 def _rule_blocked_contract(row: SessionRow, ctx: SweepContext) -> Classification | None:
     return _blocked_contract(row)[0]
 
@@ -394,6 +420,17 @@ def _rule_working(row: SessionRow, ctx: SweepContext) -> Classification | None:
     # agentWait present with value null. A non-null agentWait never gets here: rule 4
     # takes it first. What a non-null agentWait means is UNVERIFIED (never captured).
     orca = row.orca
+    # Issue 1599: tried first, so the evidence names the reply time when the log proves work.
+    if _replying(row, ctx):
+        assert row.last_reply is not None
+        unused = (
+            "no Orca row"
+            if orca is None
+            else f"Orca outcome {orca.outcome} and liveness_verdict "
+            f"{orca.liveness_verdict} not used"
+        )
+        evidence = f"session replied at {row.last_reply.isoformat()}; {unused}"
+        return _classification(C_WORKING, "working", evidence)
     if (
         orca is not None
         and orca.liveness_verdict == "live"
@@ -570,7 +607,12 @@ def classify(row: SessionRow, ctx: SweepContext) -> Classification:
         notes.append(f"{NOTE_INVALID_CONTRACT} " + "; ".join(problems))
     result = replace(result, notes=_unique(notes))
     if _kept_conflict(row.contract, row.orca):
-        result = _force_unknown(result, (NOTE_KEPT_CONFLICT,))
+        if result.rule == "working" and _replying(row, ctx):  # issue 1599
+            result = replace(
+                result, notes=_unique(result.notes + (NOTE_KEPT_CONFLICT,))
+            )
+        else:
+            result = _force_unknown(result, (NOTE_KEPT_CONFLICT,))
     if row.transcript_readable is False:
         result = _force_unknown(result, (NOTE_TRANSCRIPT_UNREADABLE,))
     return result
@@ -1017,11 +1059,14 @@ def _lifecycle(orca: OrcaObservation | None) -> str:
 def progress_of(row: SessionRow, cls: Classification, ctx: SweepContext) -> str:
     """The progress value of a row (issue 1599): ``quiet`` is a request to inspect, never a stall proof.
 
-    Only a running Orca row that is not waiting on a person (that wake already exists) and has a joined
-    transcript with a usable ``last_activity`` gets ``advancing`` or ``quiet``; anything else is
+    A ``working`` row with a fresh reply is ``advancing``, settled and transcript rows included.
+    Otherwise only a running Orca row that is not waiting on a person (that wake already exists) and
+    has a joined transcript with a ``last_reply`` gets ``advancing`` or ``quiet``; anything else is
     ``unknown``. The class, rule and counts are never changed by this value.
     """
-    last = row.last_activity
+    if cls.class_name == C_WORKING and _replying(row, ctx):
+        return PROGRESS_ADVANCING
+    last = row.last_reply
     if (
         row.orca is None
         or row.lifecycle != "running"
@@ -1205,6 +1250,8 @@ def classify_all(inp: SweepInput, ctx: SweepContext) -> SweepResult:
     classified: list[ClassifiedRow] = []
     for row, info, forced, source in sorted(built, key=lambda b: b[0].row_id):
         cls = classify(row, clock)
+        replied = cls.rule == "working" and _replying(row, clock)
+        doubtful = bool(forced)  # keeps progress ``unknown`` (issue 1599)
         if row.orca is None:
             cls = replace(cls, notes=_unique(info + cls.notes))
         else:
@@ -1217,9 +1264,14 @@ def classify_all(inp: SweepInput, ctx: SweepContext) -> SweepResult:
             # Any other forced note (several rows, moved pane, unobservable window, source
             # flags, a conflict) still ends in could not determine.
             cls = replace(cls, notes=_unique(cls.notes + forced))
+        elif replied and set(forced) <= _REPLY_EXEMPT:
+            # Issue 1599: a reply read from the log stands when only the contract could not be
+            # read or a file changed while being read; the notes stay on the row.
+            cls = replace(cls, notes=_unique(cls.notes + forced))
+            doubtful = False
         elif forced:
             cls = _force_unknown(cls, forced)
-        if not forced:  # a doubtful join of the row to its transcript leaves ``unknown`` (issue 1599)
+        if not doubtful:
             row = replace(row, progress=progress_of(row, cls, clock))
         wt = None
         if row.orca is not None and row.orca.worktree_path is not None:
diff --git a/tests/sweep/test_classify.py b/tests/sweep/test_classify.py
index d1df8f3c2..577bca0b2 100644
--- a/tests/sweep/test_classify.py
+++ b/tests/sweep/test_classify.py
@@ -184,6 +184,7 @@ def tail(
     readable: bool = True,
     mtime: datetime | None = None,
     asks: tuple[AskEvidence, ...] = (),
+    reply: datetime | None = None,
 ) -> TranscriptTail:
     name = sid or "unnamed"
     return TranscriptTail(
@@ -196,6 +197,7 @@ def tail(
         mtime=mtime if mtime is not None else (last or at(12)),
         project_key="key",
         asks=asks,
+        last_reply_ts=reply,
     )
 
 
@@ -989,13 +991,15 @@ def test_classify_all_replay_a_session_that_kept_writing_is_flagged(path_b):
     # The positive replay (pipeline hardening check HC1): this test fails when
     # ``_exit_contradicted`` is reverted to always false, because the note is gone and
     # rule 2 stalls the row again. The control below passes either way.
-    result = b_result([exited_pane_row()], [tail("S", **S_TAIL, first=at(10, 5))])
+    replying = tail("S", **S_TAIL, first=at(10, 5), reply=at(11, 30))
+    result = b_result([exited_pane_row()], [replying])
     c = by_id(result)["orca:D1"]
     assert c.row.transcript_readable is True
     assert c.row.last_activity == at(11, 30)
     assert N_CONTRADICTED in c.classification.notes
-    assert c.classification.rule != "orca_exit_proof"
-    assert c.classification.class_name == UNKNOWN
+    # Issue 1599: the reply 30 minutes ago proves the session is working.
+    assert (c.classification.class_name, c.classification.rule) == (WORKING, "working")
+    assert c.row.progress == "advancing"
 
 
 def test_classify_all_control_a_session_that_stopped_at_the_close_has_no_note(path_b):
@@ -1145,7 +1149,8 @@ def _joined(
     """A path-B sweep at 12:00 whose one Orca row joined a transcript last written ``age_s`` seconds ago."""
     now = at(12)
     d1 = pane_row("D1", at(10), end, status, outcome=outcome)
-    s = tail("S", now - timedelta(seconds=age_s), first=at(10, 5), asks=asks)
+    last = now - timedelta(seconds=age_s)
+    s = tail("S", last, first=at(10, 5), asks=asks, reply=last)
     if sources is None:
         return b_result([d1], [s], now=now)
     inp = sweep_input(
@@ -1210,21 +1215,23 @@ def test_a_doubtful_join_keeps_progress_unknown_so_it_never_reads_quiet(path_b):
     assert forced.row.progress == "unknown"
 
 
-def test_a_quiet_row_differs_from_a_fresh_one_only_in_its_progress(path_b):
-    quiet = _joined(2 * 3600)
-    fresh = _joined(60)
-    q, f = by_id(quiet)["orca:D1"], by_id(fresh)["orca:D1"]
+def test_a_fresh_reply_makes_a_row_working_and_an_old_one_does_not(path_b):
+    q = by_id(_joined(2 * 3600))["orca:D1"]
+    f = by_id(_joined(60))["orca:D1"]
 
     assert (q.row.progress, f.row.progress) == ("quiet", "advancing")
-    assert q.classification == f.classification
-    assert quiet.summary == fresh.summary
+    assert (q.classification.class_name, f.classification.class_name) == (
+        UNKNOWN,
+        WORKING,
+    )
 
 
 def _written_at(offset_s: int):
     """A running row last written ``offset_s`` after ``ctx.now``, in a collection that ends 46 s after it."""
     now = at(12)
     d1 = pane_row("D1", at(10), None, "dispatched", outcome="in_progress")
-    s = tail("S", now + timedelta(seconds=offset_s), first=at(10, 5))
+    last = now + timedelta(seconds=offset_s)
+    s = tail("S", last, first=at(10, 5), reply=last)
     inp = sweep_input(now, orca_rows=[d1], transcripts=[s], tab_map=(entry("S"),))
     return run(replace(inp, collected_end=now + timedelta(seconds=46)), make_ctx(now))
 
@@ -3298,3 +3305,121 @@ def test_the_last_reply_of_a_row_is_the_later_of_reply_and_helper_log(
 
     assert row.row.last_reply == ago(expected)
     assert row.row.last_activity == ago(30)
+
+
+# Issue 1599: a session that replied within 45 minutes is working, whatever Orca says.
+def _replying_row(reply, *, verdict="live", end=at(11), outcome="succeeded", asks=()):
+    """A path-B sweep at 12:00: one Orca row and its session, which last replied at ``reply``."""
+    d1 = pane_row(
+        "D1", at(10), end, "completed", outcome=outcome, liveness_verdict=verdict
+    )
+    s = tail("S", reply, first=at(10, 5), reply=reply, asks=asks)
+    return by_id(b_result([d1], [s]))["orca:D1"]
+
+
+@pytest.mark.parametrize("verdict", ["live", "exited", "unverifiable"])
+def test_a_settled_row_that_replied_after_its_close_is_working(path_b, verdict):
+    c = _replying_row(at(11, 30), verdict=verdict)
+
+    assert (c.classification.class_name, c.classification.rule) == (WORKING, "working")
+    assert c.classification.evidence.startswith(
+        "session replied at 2026-11-08T11:30:00+00:00; Orca outcome succeeded"
+    )
+    assert c.row.last_reply == at(11, 30)
+    assert c.row.progress == "advancing"
+
+
+@pytest.mark.parametrize(
+    ("reply", "end", "working"),
+    [
+        pytest.param(at(11, 31, 1), at(11, 30), True, id="61s-after-the-close"),
+        pytest.param(at(11, 31), at(11, 30), False, id="60s-after-the-close"),
+        pytest.param(at(11, 30), None, False, id="no-close-time"),
+        pytest.param(at(12, 0, 1), at(11), False, id="after-the-collection-end"),
+    ],
+)
+def test_a_settled_row_needs_a_reply_past_a_known_close(path_b, reply, end, working):
+    c = _replying_row(reply, end=end)
+
+    assert (c.classification.rule == "working") is working
+    assert (c.row.progress == "advancing") is working
+
+
+@pytest.mark.parametrize(
+    ("case", "note", "working"),
+    [
+        pytest.param("contract unreadable", N_CONTRACT, True, id="contract"),
+        pytest.param(
+            "changed during read",
+            "conflict: inconsistent observation",
+            True,
+            id="changed",
+        ),
+        pytest.param("kept copy", N_KEPT_CONFLICT, True, id="kept-copy"),
+        pytest.param("doubtful join", N_BEFORE, False, id="doubtful-join"),
+        pytest.param("duplicate dispatch", N_DUPLICATE, False, id="duplicate"),
+        pytest.param("unreadable transcript", N_TRANSCRIPT, False, id="unreadable"),
+    ],
+)
+def test_which_doubts_a_reply_stands_against(path_b, case, note, working):
+    now = at(12)
+    reply = at(11, 30)
+    d1 = pane_row(
+        "D1", at(10), at(11), "completed", outcome="succeeded", liveness_verdict="live"
+    )
+    s = tail("S", reply, first=at(10, 5), reply=reply)
+    rows, tails, entries, contracts = [d1], [s], [entry("S")], []
+    sources = ok_sources("R1")
+    if case == "contract unreadable":
+        sources += (src("contract D1", "contract not readable"),)
+    elif case == "changed during read":
+        sources += (src(f"transcript {s.path}", "conflict: inconsistent observation"),)
+    elif case == "kept copy":
+        contracts = [kept("failed")]
+    elif case == "doubtful join":
+        tails.append(tail("R", reply, first=at(8), reply=reply))
+        entries.append(entry("R"))
+    elif case == "duplicate dispatch":
+        rows.append(replace(d1, outcome="failed"))
+    else:
+        tails = [replace(s, readable=False)]
+        sources += (src(f"transcript {s.path}", "transcript not readable"),)
+    inp = sweep_input(
+        now,
+        orca_rows=rows,
+        transcripts=tails,
+        tab_map=entries,
+        contracts=contracts,
+        sources=sources,
+    )
+
+    c = by_id(run(inp, make_ctx(now)))["orca:D1"]
+
+    assert note in c.classification.notes
+    assert c.classification.class_name == (WORKING if working else UNKNOWN)
+    assert c.row.progress == ("advancing" if working else "unknown")
+
+
+def test_a_reply_does_not_hide_an_ask_a_person_session_or_a_finished_row(path_b):
+    now = at(12)
+    asking = _replying_row(at(11, 30), asks=(marker_ask(at(11, 20)),))
+    person = run(
+        sweep_input(now, transcripts=[tail("P", at(11, 30), reply=at(11, 30))]),
+        make_ctx(now),
+    )
+    d1 = pane_row("D1", at(10), at(11), "completed", outcome="succeeded")
+    s = tail("S", at(10, 59), first=at(10, 5), reply=at(10, 59))
+    done = run(
+        sweep_input(
+            now,
+            orca_rows=[d1],
+            transcripts=[s],
+            tab_map=(entry("S"),),
+            contracts=[kept("succeeded")],
+        ),
+        make_ctx(now),
+    )
+
+    assert asking.classification.class_name == WAITING
+    assert by_id(person)["transcript:P"].classification.class_name == PERSON_ACTIVE
+    assert by_id(done)["orca:D1"].classification.class_name == FINISHED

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
