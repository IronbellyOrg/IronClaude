cb5d5d103b9e3d995bc4c2aef55427008ea76956
Review one task for spec compliance.

Task brief: Task 1 of the plan. Its text and acceptance criteria (AC ids T1.AC1, T1.AC2, ... in source order, one per bullet under "Acceptance criteria:") follow.
## Task 1: Add the settled-row test matrix to tests/coord_watch/test_observation.py

In `tests/coord_watch/test_observation.py`, give the `row()` helper an optional `lifecycle` keyword (default None, which leaves the key out of `detail.dimensions`; a given value is written to `detail.dimensions.lifecycle`). Add a small `gone(dispatch)` helper that returns the source `source(f"contract {dispatch}", "worktree removed: contract gone")`, and import `probes` from `superclaude.cli.sweep` for the equality pin. Add the cases below as separate tests, each building payloads with the existing `payload()` and `source()` helpers; the read cases fail on today's code and the unread cases pin behaviour that must not change.

Read cases (the row is not unread and `obs.complete` is True): a settled row with `NOTE_CONTRACT_UNREADABLE` plus a `contract <d>` source reading exactly `worktree removed: contract gone`; a settled row with `NOTE_EXITED_UNREADABLE` only; a settled row with both notes and the gone source; a settled terminal-ask row (rule `terminal_ask`) carrying the exit note, which stays out of the decision set; a live-shaped payload of 11 settled gone rows plus 2 settled exit-note rows plus 3 unscanned `git status <path>` sources (reason `worktree not readable`).

Unread cases (the row is unread and `obs.complete` is False): the same inputs with lifecycle `"running"`, `"unknown"`, absent, `5` and `"Settled"`; a settled row with the gone source plus a second source of the same dispatch reading `outside root`, `kept copy refused: hash mismatch` or `contract not readable` (mixed reasons); a settled row with `NOTE_CONTRACT_UNREADABLE` and no matching source; look-alike source names (`contract d10` for row `d1`, a double space, `Contract d1`, `contract d1 x`) and reason texts that differ by a trailing period, a zero-width space or a Cyrillic letter; a settled row with the exit note plus one of `NOTE_INCONSISTENT`, `NOTE_ORCA_NOT_OBSERVED`, `NOTE_ORIGIN_UNAVAILABLE` or `NOTE_TRANSCRIPT_UNREADABLE`; a settled row whose note is `NOTE_EXITED_UNREADABLE + ": extra"`; a settled row with `NOTE_CONTRACT_UNREADABLE`, the gone source and a cut `orca worker-show <d>` source (reason `SHOW_CAP_REASON`); a settled row with the plain `contract not readable` reason; the outside-root negative witness (a settled row whose only source reads `outside root`).

Keep-incomplete cases: an unscanned `transcript /x/y.jsonl` source, an unscanned `claude project x f.jsonl` source and an unscanned `orca worker-list` source each keep `obs.complete` False; an unscanned `git status /p` source alone keeps it True.

Equality pin: assert that the constant `observation.WORKTREE_GONE_REASON`, which Task 4 adds, equals `probes.WORKTREE_GONE_REASON`.

Acceptance criteria:
- The read cases and the equality pin fail on the unfixed code (complete is False or the attribute is missing) and the unread and keep-incomplete cases already pass, shown by running `uv run pytest tests/coord_watch/test_observation.py` before Task 4.
- Every case names its inputs explicitly in the test, so the transitions the matrix covers (lifecycle values, reason texts, notes, sources) are visible without reading the helper.
- The existing tests of the file, including the unread-note tests near lines 170 to 260 and the `diff_fields` tests near lines 291 to 326, are unchanged and still pass because the new `lifecycle` keyword defaults to absent.

Global constraints: the plan Constraints section follows.
## Constraints

- Edit only the files named in the tasks: `src/superclaude/cli/coord_watch/observation.py`, `tests/coord_watch/test_observation.py`, `tests/coord_watch/test_module.py`, `tests/sweep/test_watch_contract.py` and `tests/sweep/test_classify.py`. Do not edit `src/superclaude/cli/sweep/probes.py`, `classify.py`, `contract.py`, `models.py`, `src/superclaude/cli/coord_watch/changes.py`, `pending.py`, `module.py` or any documentation file in this change; the issue says to stop and ask first if another file is needed.
- Every exemption compares by exact equality: the lifecycle value `"settled"`, the note strings `NOTE_EXITED_UNREADABLE` and `NOTE_CONTRACT_UNREADABLE`, and the reason text `worktree removed: contract gone`. No prefix, substring or regular-expression match on a lifecycle, note or reason text in the new exemption code; exact equality only. Exact membership of a dispatch id in `gone_only`, `cut_shows`, `contract_gaps` or `cleaned`, and the unchanged `startswith(UNREAD_NOTES)` trigger, are allowed (MF-2).
- Do not change the rule for a transcript or `claude project` source, a worker-list source, a cut worker-show, `outside root`, `kept copy refused: ...`, or any other note; do not touch `ASK_SOURCE_PREFIXES`.
- Reading the Git state of a large worktree (the 8 MiB `check-attr` output limit in `probes.py`) is deferred: an unscanned `git status` source already does not block seeding, and the deferral is recorded in the pull request, not fixed here.
- Run Python and tests only through `uv run`. Task-owned evidence goes under `./artifacts/` in this package. The reduced live payload `./artifacts/live-payload-reduced.json`, the replay script `./artifacts/replay_tick.py` and the unfixed-code witness `./artifacts/hc1-negative-witness-unfixed.txt` already exist there.
- The review of the finished change (post-execution reflect and the pull request reviewers) must include every file listed in these tasks.

Start sha: cb5d5d103b9e3d995bc4c2aef55427008ea76956

Diff against the start snapshot: output of `git diff cb5d5d103b9e3d995bc4c2aef55427008ea76956 -- tests/coord_watch/test_observation.py` follows, then the full contents of any untracked file in the touched set, then the Codegraph context block.
diff --git a/tests/coord_watch/test_observation.py b/tests/coord_watch/test_observation.py
index 054f4d57a..3c2d5b5b5 100644
--- a/tests/coord_watch/test_observation.py
+++ b/tests/coord_watch/test_observation.py
@@ -20,6 +20,7 @@ from superclaude.cli.coord_watch.observation import (
     fold,
     observe,
 )
+from superclaude.cli.sweep import probes
 from superclaude.cli.sweep.classify import (
     NOTE_CONTRACT_UNREADABLE,
     NOTE_EXITED_UNREADABLE,
@@ -40,8 +41,19 @@ T0 = "2026-12-14T10:00:00Z"
 
 
 def row(
-    row_id, *, rule="running", cls="working", kind=None, notes=(), result=None, **kw
+    row_id,
+    *,
+    rule="running",
+    cls="working",
+    kind=None,
+    notes=(),
+    result=None,
+    lifecycle=None,
+    **kw,
 ):
+    dims = {"result": result}
+    if lifecycle is not None:  # None leaves the key out: a payload with no lifecycle
+        dims["lifecycle"] = lifecycle
     return {
         "row_id": row_id,
         "class": cls,
@@ -50,7 +62,7 @@ def row(
         "policy": kw.get("policy"),
         "person_started": kw.get("person_started", False),
         "notes": list(notes),
-        "detail": {"dimensions": {"result": result}},
+        "detail": {"dimensions": dims},
     }
 
 
@@ -280,6 +292,300 @@ def test_the_decision_set_leaves_out_terminal_asks(tmp_path):
     assert [r.row_id for r in obs.rows.values() if r.decision] == ["orca:d1"]
 
 
+# --- settled rows whose worktree was removed (issue 1443) -------------------------------------------------
+#
+# The sweep puts the exit note on every exited row (it never fills in ``fenced_evidence``) and keeps the
+# contract gap of a removed worktree for ever, so neither can ever be read again. For a row whose lifecycle
+# is exactly "settled" they must not keep the first scan from seeding; everything else keeps the rule of
+# section 6.3.
+
+GONE = "worktree removed: contract gone"
+
+
+def gone(dispatch):
+    return source(f"contract {dispatch}", GONE)
+
+
+def settled(row_id, *, notes=(), **kw):
+    return row(row_id, notes=notes, lifecycle="settled", **kw)
+
+
+def unread_ids(obs):
+    return sorted(r.row_id for r in obs.rows.values() if r.unread)
+
+
+def test_a_settled_row_with_the_contract_note_and_the_gone_source_is_read(tmp_path):
+    rows = [settled("orca:d1", notes=[NOTE_CONTRACT_UNREADABLE]), row("orca:d2")]
+
+    obs = observe(payload(tmp_path, rows=rows, sources=[gone("d1")]), tmp_path)
+
+    assert unread_ids(obs) == []
+    assert obs.complete is True
+
+
+def test_a_settled_row_with_only_the_exit_note_is_read(tmp_path):
+    rows = [settled("orca:d1", notes=[NOTE_EXITED_UNREADABLE])]
+
+    obs = observe(payload(tmp_path, rows=rows), tmp_path)
+
+    assert unread_ids(obs) == []
+    assert obs.complete is True
+
+
+def test_a_settled_row_with_both_notes_and_the_gone_source_is_read(tmp_path):
+    rows = [
+        settled("orca:d1", notes=[NOTE_EXITED_UNREADABLE, NOTE_CONTRACT_UNREADABLE])
+    ]
+
+    obs = observe(payload(tmp_path, rows=rows, sources=[gone("d1")]), tmp_path)
+
+    assert unread_ids(obs) == []
+    assert obs.complete is True
+
+
+def test_a_settled_terminal_ask_row_with_the_exit_note_is_read_and_is_not_a_decision(
+    tmp_path,
+):
+    rows = [
+        settled(
+            "orca:d1",
+            rule="terminal_ask",
+            cls="waiting on a person",
+            kind="a",
+            notes=[NOTE_EXITED_UNREADABLE],
+        )
+    ]
+
+    obs = observe(payload(tmp_path, rows=rows), tmp_path)
+
+    assert unread_ids(obs) == []
+    assert obs.complete is True
+    assert [r.row_id for r in obs.rows.values() if r.decision] == []
+
+
+def live_shaped(tmp_path):
+    """The shape of the live sweep of 2026-12-17: 13 settled rows nobody can read, 3 large worktrees."""
+    rows = [settled(f"orca:g{n}", notes=[NOTE_CONTRACT_UNREADABLE]) for n in range(11)]
+    rows += [
+        settled("orca:x1", notes=[NOTE_EXITED_UNREADABLE]),
+        settled(
+            "orca:x2",
+            rule="terminal_ask",
+            cls="waiting on a person",
+            kind="a",
+            notes=[NOTE_EXITED_UNREADABLE],
+        ),
+        row("orca:w1", lifecycle="running"),
+    ]
+    sources = [gone(f"g{n}") for n in range(11)]
+    sources += [gone("g1"), gone("g2"), gone("g3")]  # three dispatches name it twice
+    sources += [
+        source(f"git status /wt/large{n}", "worktree not readable") for n in range(3)
+    ]
+    return payload(tmp_path, rows=rows, sources=sources)
+
+
+def test_a_live_shaped_payload_is_complete_with_no_unread_row(tmp_path):
+    obs = observe(live_shaped(tmp_path), tmp_path)
+
+    assert unread_ids(obs) == []
+    assert obs.complete is True
+
+
+# the read inputs of this section, each as (notes, row keywords, whether the gone source is present)
+READ_INPUTS = {
+    "exit note": ([NOTE_EXITED_UNREADABLE], {}, False),
+    "gone contract": ([NOTE_CONTRACT_UNREADABLE], {}, True),
+    "both notes": ([NOTE_EXITED_UNREADABLE, NOTE_CONTRACT_UNREADABLE], {}, True),
+    "terminal ask": (
+        [NOTE_EXITED_UNREADABLE],
+        {"rule": "terminal_ask", "cls": "waiting on a person", "kind": "a"},
+        False,
+    ),
+}
+
+
+@pytest.mark.parametrize("lifecycle", ["running", "unknown", None, 5, "Settled"])
+@pytest.mark.parametrize("case", list(READ_INPUTS))
+def test_a_row_whose_lifecycle_is_not_exactly_settled_stays_unread(
+    tmp_path, lifecycle, case
+):
+    notes, kw, has_gone = READ_INPUTS[case]
+    rows = [row("orca:d1", notes=notes, lifecycle=lifecycle, **kw)]
+    sources = [gone("d1")] if has_gone else []
+
+    obs = observe(payload(tmp_path, rows=rows, sources=sources), tmp_path)
+
+    assert unread_ids(obs) == ["orca:d1"]
+    assert obs.complete is False
+
+
+@pytest.mark.parametrize("lifecycle", ["running", "unknown", "Settled"])
+def test_a_live_shaped_payload_without_a_settled_lifecycle_is_not_complete(
+    tmp_path, lifecycle
+):
+    data = live_shaped(tmp_path)
+    for each in data["rows"]:
+        each["detail"]["dimensions"]["lifecycle"] = lifecycle
+
+    obs = observe(data, tmp_path)
+
+    # the 11 rows with the contract note and the 2 with the exit note: nothing is exempt
+    assert len(unread_ids(obs)) == 13
+    assert obs.complete is False
+
+
+@pytest.mark.parametrize(
+    "reason",
+    [
+        "outside root",
+        "kept copy refused: hash mismatch",
+        "contract not readable",
+    ],
+)
+def test_a_second_reason_for_the_same_dispatch_keeps_the_row_unread(tmp_path, reason):
+    rows = [settled("orca:d1", notes=[NOTE_CONTRACT_UNREADABLE])]
+    sources = [gone("d1"), source("contract d1", reason)]
+
+    obs = observe(payload(tmp_path, rows=rows, sources=sources), tmp_path)
+
+    assert unread_ids(obs) == ["orca:d1"]
+    assert obs.complete is False
+
+
+@pytest.mark.parametrize(
+    "reason",
+    [
+        "outside root",
+        "kept copy refused: hash mismatch",
+        "contract not readable",
+        GONE + ".",
+        GONE + "\u200b",
+        GONE.replace("o", "\u043e", 1),
+    ],
+)
+def test_a_reason_other_than_the_exact_gone_text_keeps_the_row_unread(tmp_path, reason):
+    rows = [settled("orca:d1", notes=[NOTE_CONTRACT_UNREADABLE])]
+
+    obs = observe(
+        payload(tmp_path, rows=rows, sources=[source("contract d1", reason)]), tmp_path
+    )
+
+    assert unread_ids(obs) == ["orca:d1"]
+    assert obs.complete is False
+
+
+def test_the_outside_root_row_is_the_negative_witness_of_the_live_shaped_payload(
+    tmp_path,
+):
+    data = live_shaped(tmp_path)
+    for src in data["sources"]:
+        if src["name"] == "contract g0":
+            src["unscanned"] = "outside root"
+
+    obs = observe(data, tmp_path)
+
+    assert "orca:g0" in unread_ids(
+        obs
+    )  # also true before the fix, which keeps every row unread
+    assert obs.complete is False
+
+
+def test_a_settled_row_with_the_contract_note_and_no_source_stays_unread(tmp_path):
+    rows = [settled("orca:d1", notes=[NOTE_CONTRACT_UNREADABLE])]
+
+    obs = observe(payload(tmp_path, rows=rows), tmp_path)
+
+    assert unread_ids(obs) == ["orca:d1"]
+    assert obs.complete is False
+
+
+@pytest.mark.parametrize(
+    "name",
+    ["contract d10", "contract  d1", "Contract d1", "contract d1 x", "contract"],
+)
+def test_a_source_name_that_only_looks_like_the_dispatchs_does_not_clear_the_row(
+    tmp_path, name
+):
+    rows = [settled("orca:d1", notes=[NOTE_CONTRACT_UNREADABLE])]
+
+    obs = observe(payload(tmp_path, rows=rows, sources=[source(name, GONE)]), tmp_path)
+
+    assert unread_ids(obs) == ["orca:d1"]
+    assert obs.complete is False
+
+
+@pytest.mark.parametrize(
+    "other",
+    [
+        NOTE_INCONSISTENT,
+        NOTE_ORCA_NOT_OBSERVED,
+        NOTE_ORIGIN_UNAVAILABLE,
+        NOTE_TRANSCRIPT_UNREADABLE,
+    ],
+)
+def test_the_exit_note_exemption_never_clears_another_unread_note(tmp_path, other):
+    rows = [settled("orca:d1", notes=[NOTE_EXITED_UNREADABLE, other])]
+
+    obs = observe(payload(tmp_path, rows=rows), tmp_path)
+
+    assert unread_ids(obs) == ["orca:d1"]
+    assert obs.complete is False
+
+
+def test_a_note_that_only_starts_with_the_exit_note_is_not_the_exit_note(tmp_path):
+    rows = [settled("orca:d1", notes=[NOTE_EXITED_UNREADABLE + ": extra"])]
+
+    obs = observe(payload(tmp_path, rows=rows), tmp_path)
+
+    assert unread_ids(obs) == ["orca:d1"]
+    assert obs.complete is False
+
+
+def test_a_cut_worker_show_keeps_a_settled_gone_row_unread(tmp_path):
+    rows = [settled("orca:d1", notes=[NOTE_CONTRACT_UNREADABLE])]
+    sources = [gone("d1"), source("orca worker-show d1", f"{SHOW_CAP_REASON} (3 of 9)")]
+
+    obs = observe(payload(tmp_path, rows=rows, sources=sources), tmp_path)
+
+    assert unread_ids(obs) == ["orca:d1"]
+    assert obs.complete is False
+
+
+@pytest.mark.parametrize(
+    "name",
+    [
+        "transcript /x/y.jsonl",
+        "claude project x f.jsonl",
+        "orca worker-list run_aaaaaaaaaaaa",
+    ],
+)
+def test_an_unscanned_transcript_or_worker_list_source_still_makes_the_scan_incomplete(
+    tmp_path, name
+):
+    rows = [settled("orca:d1", notes=[NOTE_EXITED_UNREADABLE])]
+
+    obs = observe(
+        payload(tmp_path, rows=rows, sources=[source(name, "scan cap")]), tmp_path
+    )
+
+    assert obs.complete is False
+
+
+def test_an_unscanned_git_status_source_alone_leaves_the_scan_complete(tmp_path):
+    sources = [source("git status /p", "worktree not readable")]
+
+    obs = observe(payload(tmp_path, sources=sources), tmp_path)
+
+    assert not any(r.unread for r in obs.rows.values())
+    assert obs.complete is True
+
+
+def test_the_local_gone_reason_equals_the_sweeps_constant():
+    """``observation`` does not import ``probes``; this pin keeps its copy of the text equal."""
+    assert observation.WORKTREE_GONE_REASON == probes.WORKTREE_GONE_REASON == GONE
+
+
 # --- terminal-ask rows (section 6.4) --------------------------------------------------------------------
 
 

Codegraph context
index_state: fresh
checked_at: 2026-12-18T00:33:03Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1443
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1443
call codegraph only when index_state: fresh, never to widen scope
Dependents not in the diff (Q2b): none found; Q2b ran on the Grep/Read floor.

Delta diff from the previous reviewed tree (empty on the first review): diff --git a/tests/coord_watch/test_observation.py b/tests/coord_watch/test_observation.py
index 616486374..3c2d5b5b5 100644
--- a/tests/coord_watch/test_observation.py
+++ b/tests/coord_watch/test_observation.py
@@ -392,17 +392,27 @@ def test_a_live_shaped_payload_is_complete_with_no_unread_row(tmp_path):
     assert obs.complete is True
 
 
+# the read inputs of this section, each as (notes, row keywords, whether the gone source is present)
+READ_INPUTS = {
+    "exit note": ([NOTE_EXITED_UNREADABLE], {}, False),
+    "gone contract": ([NOTE_CONTRACT_UNREADABLE], {}, True),
+    "both notes": ([NOTE_EXITED_UNREADABLE, NOTE_CONTRACT_UNREADABLE], {}, True),
+    "terminal ask": (
+        [NOTE_EXITED_UNREADABLE],
+        {"rule": "terminal_ask", "cls": "waiting on a person", "kind": "a"},
+        False,
+    ),
+}
+
+
 @pytest.mark.parametrize("lifecycle", ["running", "unknown", None, 5, "Settled"])
-@pytest.mark.parametrize("case", ["exit note", "gone contract"])
+@pytest.mark.parametrize("case", list(READ_INPUTS))
 def test_a_row_whose_lifecycle_is_not_exactly_settled_stays_unread(
     tmp_path, lifecycle, case
 ):
-    notes = {
-        "exit note": [NOTE_EXITED_UNREADABLE],
-        "gone contract": [NOTE_CONTRACT_UNREADABLE],
-    }[case]
-    rows = [row("orca:d1", notes=notes, lifecycle=lifecycle)]
-    sources = [gone("d1")] if case == "gone contract" else []
+    notes, kw, has_gone = READ_INPUTS[case]
+    rows = [row("orca:d1", notes=notes, lifecycle=lifecycle, **kw)]
+    sources = [gone("d1")] if has_gone else []
 
     obs = observe(payload(tmp_path, rows=rows, sources=sources), tmp_path)
 
@@ -410,6 +420,21 @@ def test_a_row_whose_lifecycle_is_not_exactly_settled_stays_unread(
     assert obs.complete is False
 
 
+@pytest.mark.parametrize("lifecycle", ["running", "unknown", "Settled"])
+def test_a_live_shaped_payload_without_a_settled_lifecycle_is_not_complete(
+    tmp_path, lifecycle
+):
+    data = live_shaped(tmp_path)
+    for each in data["rows"]:
+        each["detail"]["dimensions"]["lifecycle"] = lifecycle
+
+    obs = observe(data, tmp_path)
+
+    # the 11 rows with the contract note and the 2 with the exit note: nothing is exempt
+    assert len(unread_ids(obs)) == 13
+    assert obs.complete is False
+
+
 @pytest.mark.parametrize(
     "reason",
     [
@@ -460,7 +485,9 @@ def test_the_outside_root_row_is_the_negative_witness_of_the_live_shaped_payload
 
     obs = observe(data, tmp_path)
 
-    assert unread_ids(obs) == ["orca:g0"]
+    assert "orca:g0" in unread_ids(
+        obs
+    )  # also true before the fix, which keeps every row unread
     assert obs.complete is False
 
 

Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B1 ac=T1.AC1 at=tests/coord_watch/test_observation.py:453-465 anchor="the unread and keep-incomplete cases already pass, shown by running `uv run pytest tests/coord_watch/test_observation.py` before Task 4" chk=amiss=y,false=n,harm=n,constraint=n family=negative-witness-fails-unfixed fix=build the witness as the spec says, a settled row with NOTE_CONTRACT_UNREADABLE whose only source is `contract d1` reading `outside root`, asserting unread_ids == ["orca:d1"] and complete is False. That passes on both unfixed and fixed code. Alternatively, drop the `== ["orca:g0"]` equality on the live-shaped payload and keep only `"orca:g0" in unread_ids(obs)` and `complete is False`. first=A1 origin=new: the witness builds on live_shaped() and asserts unread_ids(obs) == ["orca:g0"]. On unfixed code all 13 settled gone and exit-note rows are unread through observation.py:190, so the list holds 13 ids and the test fails. The task lists this witness among the unread cases that must already pass.
F1.2 sev=blocking trigger=B4 ac=scope at=tests/coord_watch/test_observation.py:396-423 anchor="the same inputs with lifecycle `\"running\"`, `\"unknown\"`, absent, `5` and `\"Settled\"`" chk=amiss=n,false=n,harm=n,constraint=y family=lifecycle-matrix-incomplete fix=extend the lifecycle parametrization to the other read inputs: the both-notes-plus-gone-source row, the terminal-ask row with the exit note, and the live-shaped payload (or at least a live-shaped payload with every row's lifecycle replaced). Each should assert the row is unread and `complete` is False. first=A1 origin=new: test_a_row_whose_lifecycle_is_not_exactly_settled_stays_unread covers only two of the five read inputs ("exit note" and "gone contract"). A both-notes row, a terminal-ask exit-note row, or a live-shaped payload with a non-settled lifecycle is never tested.

Saved-probe re-check hit locations (may be empty): tests/coord_watch/test_observation.py:51
tests/coord_watch/test_observation.py:55
tests/coord_watch/test_observation.py:56
tests/coord_watch/test_observation.py:98
tests/coord_watch/test_observation.py:202
tests/coord_watch/test_observation.py:292
tests/coord_watch/test_observation.py:298
tests/coord_watch/test_observation.py:309
tests/coord_watch/test_observation.py:310
tests/coord_watch/test_observation.py:318
tests/coord_watch/test_observation.py:327
tests/coord_watch/test_observation.py:337
tests/coord_watch/test_observation.py:350
tests/coord_watch/test_observation.py:368
tests/coord_watch/test_observation.py:370
tests/coord_watch/test_observation.py:371
tests/coord_watch/test_observation.py:378
tests/coord_watch/test_observation.py:408
tests/coord_watch/test_observation.py:410
tests/coord_watch/test_observation.py:411
tests/coord_watch/test_observation.py:414
tests/coord_watch/test_observation.py:419
tests/coord_watch/test_observation.py:423
tests/coord_watch/test_observation.py:424
tests/coord_watch/test_observation.py:425
tests/coord_watch/test_observation.py:429
tests/coord_watch/test_observation.py:441
tests/coord_watch/test_observation.py:447
tests/coord_watch/test_observation.py:452
tests/coord_watch/test_observation.py:459
tests/coord_watch/test_observation.py:468
tests/coord_watch/test_observation.py:474
tests/coord_watch/test_observation.py:484
tests/coord_watch/test_observation.py:488
tests/coord_watch/test_observation.py:495
tests/coord_watch/test_observation.py:499
tests/coord_watch/test_observation.py:510
tests/coord_watch/test_observation.py:514
tests/coord_watch/test_observation.py:528
tests/coord_watch/test_observation.py:532
tests/coord_watch/test_observation.py:537
tests/coord_watch/test_observation.py:541
tests/coord_watch/test_observation.py:546
tests/coord_watch/test_observation.py:551
tests/coord_watch/test_observation.py:566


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
