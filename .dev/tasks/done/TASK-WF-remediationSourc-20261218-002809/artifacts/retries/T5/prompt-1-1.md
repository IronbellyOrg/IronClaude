348d0008f38e4ddcf45b9e00953b12c1c3d83741
Review one task for spec compliance.

Task brief: Task 5 of the plan. Its text and acceptance criteria (AC ids T5.AC1, T5.AC2, ... in source order, one per bullet under "Acceptance criteria:") follow.
## Task 5: Add the cleaned-row tests for the change guard

Depends on: Task 4

In `tests/coord_watch/test_observation.py` add tests that call `diff_fields` and `fold` directly with a hand-built `Row` (the existing `Row(...)` construction at the `diff_fields` tests near lines 291 to 326 shows the keyword form, and `cleaned` is passed by keyword): a baseline record folded from a `finished` row compared with the same row turned into `could not determine / fallback / result unknown` and `cleaned=True` gives `[]`; the same comparison with `cleaned=False` still gives the changed fields; a baseline of class `working` against a cleaned row still reports its change; `Row.fields()` and `FINGERPRINT_FIELDS` are unchanged and a `Row(...)` built without `cleaned` stays valid; through `observe`, a settled row with the gone source gets `cleaned` True, a settled row with the exit note only gets `cleaned` False, and a row with any other blocker (a running lifecycle, an `outside root` reason, a cut worker-show) gets `cleaned` False.

In `tests/coord_watch/test_module.py` add the end to end cases with `scan(..., observed_at=...)`: a first scan seeds a `finished` row, then the same row with lifecycle `settled`, class `could not determine`, rule `fallback`, the exit note absent, the contract note and the gone source is scanned for more than `STUCK_TICKS` scans at least 300 seconds apart, and `out.reason` stays None with `world.calls == []`; the same sequence with the row first seen as `working` still sends its change once after the hysteresis; a cleaned row that then gains `waiting_kind` `a` still sends `new_decision`; a pending candidate on a cleaned `finished` row is dropped (an unread row keeps its candidate), pinned by a case in `test_observation.py` that calls `diff_fields` with and without `cleaned`.

Acceptance criteria:
- The guard cases fail on the code of Task 4 (a `class_changed` is sent or `cleaned` is missing) and the working-baseline and `new_decision` cases pass once Task 6 is done.
- Existing tests that build `Row(...)` in `tests/coord_watch/test_changes.py` and `tests/coord_watch/test_pending.py` are not edited and still pass.

Global constraints: the plan Constraints section follows.
## Constraints

- Edit only the files named in the tasks: `src/superclaude/cli/coord_watch/observation.py`, `tests/coord_watch/test_observation.py`, `tests/coord_watch/test_module.py`, `tests/sweep/test_watch_contract.py` and `tests/sweep/test_classify.py`. Do not edit `src/superclaude/cli/sweep/probes.py`, `classify.py`, `contract.py`, `models.py`, `src/superclaude/cli/coord_watch/changes.py`, `pending.py`, `module.py` or any documentation file in this change; the issue says to stop and ask first if another file is needed.
- Every exemption compares by exact equality: the lifecycle value `"settled"`, the note strings `NOTE_EXITED_UNREADABLE` and `NOTE_CONTRACT_UNREADABLE`, and the reason text `worktree removed: contract gone`. No prefix, substring or regular-expression match on a lifecycle, note or reason text in the new exemption code; exact equality only. Exact membership of a dispatch id in `gone_only`, `cut_shows`, `contract_gaps` or `cleaned`, and the unchanged `startswith(UNREAD_NOTES)` trigger, are allowed (MF-2).
- Do not change the rule for a transcript or `claude project` source, a worker-list source, a cut worker-show, `outside root`, `kept copy refused: ...`, or any other note; do not touch `ASK_SOURCE_PREFIXES`.
- Reading the Git state of a large worktree (the 8 MiB `check-attr` output limit in `probes.py`) is deferred: an unscanned `git status` source already does not block seeding, and the deferral is recorded in the pull request, not fixed here.
- Run Python and tests only through `uv run`. Task-owned evidence goes under `./artifacts/` in this package. The reduced live payload `./artifacts/live-payload-reduced.json`, the replay script `./artifacts/replay_tick.py` and the unfixed-code witness `./artifacts/hc1-negative-witness-unfixed.txt` already exist there.
- The review of the finished change (post-execution reflect and the pull request reviewers) must include every file listed in these tasks.

Start sha: 348d0008f38e4ddcf45b9e00953b12c1c3d83741

Diff against the start snapshot: output of `git diff 348d0008f38e4ddcf45b9e00953b12c1c3d83741 -- tests/coord_watch/test_observation.py tests/coord_watch/test_module.py` follows, then the full contents of any untracked file in the touched set, then the Codegraph context block.
diff --git a/tests/coord_watch/test_module.py b/tests/coord_watch/test_module.py
index 31b181814..8387801a0 100644
--- a/tests/coord_watch/test_module.py
+++ b/tests/coord_watch/test_module.py
@@ -437,6 +437,56 @@ def test_a_live_shaped_scan_with_one_outside_root_row_is_not_seeded(world):
     assert world.calls == [] and not (world.folder / state.STATE_NAME).exists()
 
 
+def minute(n):
+    """The ``observed_at`` of scan n: the scans are 5 minutes apart, over the 240 s hysteresis."""
+    return f"2026-12-14T10:{n * 5:02d}:00Z"
+
+
+def cleaned_scan(world, n, rows=(("orca:d1", "could not determine", None),)):
+    """The row after its worktree was removed: settled, contract note, the gone source, rule fallback."""
+    return world.scan(
+        list(rows),
+        lifecycle={"orca:d1": "settled"},
+        notes={"orca:d1": [NOTE_CONTRACT_UNREADABLE]},
+        rules={"orca:d1": "fallback"},
+        sources=[src("contract d1", GONE)],
+        observed_at=minute(n),
+    )
+
+
+def test_a_finished_row_cleaned_up_after_seeding_sends_nothing_and_is_never_stuck(
+    world,
+):
+    world.go(world.scan([("orca:d1", "finished", None)], observed_at=minute(0)))
+
+    scans = STUCK_TICKS + 2
+    reasons = [world.go(cleaned_scan(world, n)).reason for n in range(1, scans + 1)]
+
+    assert reasons == [None] * scans
+    assert world.calls == []
+
+
+def test_a_working_row_that_is_cleaned_up_still_sends_its_change_once(world):
+    world.go(world.scan(BASE, observed_at=minute(0)))
+
+    for n in range(1, 6):
+        world.go(cleaned_scan(world, n))
+
+    assert (
+        len(world.calls) == 1
+    )  # the candidate of scan 1 is confirmed by scan 2, then it is the baseline
+
+
+def test_a_cleaned_row_that_gains_a_waiting_kind_still_sends_a_new_decision(world):
+    world.go(world.scan([("orca:d1", "finished", None)], observed_at=minute(0)))
+    world.go(cleaned_scan(world, 1))
+    assert world.calls == []
+
+    world.go(cleaned_scan(world, 2, rows=[("orca:d1", "waiting on a person", "a")]))
+
+    assert len(world.calls) == 1
+
+
 def test_a_scan_that_cannot_be_read_is_input_unusable(world):
     world.go(world.scan(BASE))
 
diff --git a/tests/coord_watch/test_observation.py b/tests/coord_watch/test_observation.py
index 3c2d5b5b5..68f8b165d 100644
--- a/tests/coord_watch/test_observation.py
+++ b/tests/coord_watch/test_observation.py
@@ -15,6 +15,7 @@ from superclaude.cli.coord_watch.observation import (
     INPUT_UNUSABLE,
     RUN_MISMATCH,
     Observation,
+    Row,
     Unusable,
     diff_fields,
     fold,
@@ -648,3 +649,110 @@ def test_the_future_note_is_not_an_unread_note_so_the_quiet_fingerprint_may_drop
 
     assert not any(NOTE_FUTURE.startswith(note) for note in observation.UNREAD_NOTES)
     assert not any(note.startswith(NOTE_FUTURE) for note in observation.UNREAD_NOTES)
+
+
+# --- the cleaned flag (issue 1443) ---------------------------------------------------------------------
+#
+# A worker the watcher tracked as "finished" turns, once its worktree is removed, into "could not determine"
+# (its contract can never be read again). That is the worktree going away, not the worker changing, so
+# ``diff_fields`` reports nothing for such a row; ``changes.detect`` then drops a pending candidate instead
+# of freezing it, as it does for an unread row. A worker that was "working" and is then cleaned up did change.
+
+
+def built(**kw):
+    """A row built by hand, with the keywords of ``Row``."""
+    base = {
+        "row_id": "orca:d1",
+        "class_name": "finished",
+        "waiting_kind": None,
+        "rule": "finished",
+        "policy": None,
+        "person_started": False,
+        "result": "succeeded",
+        "notes": (),
+        "unread": False,
+    }
+    base.update(kw)
+    return Row(**base)
+
+
+AFTER_CLEANUP = {
+    "class_name": "could not determine",
+    "rule": "fallback",
+    "result": "unknown",
+}
+
+
+def test_a_cleaned_row_against_a_finished_baseline_reports_no_change():
+    record = fold(None, built(), T0)
+
+    assert diff_fields(record, built(**AFTER_CLEANUP, cleaned=True)) == []
+
+
+def test_the_same_row_that_is_not_cleaned_still_reports_its_change():
+    record = fold(None, built(), T0)
+
+    assert diff_fields(record, built(**AFTER_CLEANUP, cleaned=False)) == [
+        "class",
+        "rule",
+        "result",
+    ]
+
+
+def test_a_cleaned_row_against_a_working_baseline_still_reports_its_change():
+    record = fold(None, built(class_name="working", rule="working", result=None), T0)
+
+    assert diff_fields(record, built(**AFTER_CLEANUP, cleaned=True)) == [
+        "class",
+        "rule",
+        "result",
+    ]
+
+
+def test_cleaned_is_not_a_fingerprint_field_and_a_row_without_it_is_valid():
+    assert observation.FINGERPRINT_FIELDS == (
+        "class",
+        "waiting_kind",
+        "rule",
+        "policy",
+        "person_started",
+        "result",
+    )
+    assert set(built(cleaned=True).fields()) == set(observation.FINGERPRINT_FIELDS)
+    assert built().cleaned is False  # a Row built without it, as the other tests do
+
+
+@pytest.mark.parametrize(
+    ("case", "cleaned"),
+    [
+        ("gone contract", True),
+        ("exit note only", False),
+        ("running lifecycle", False),
+        ("outside root", False),
+        ("cut worker-show", False),
+    ],
+)
+def test_only_the_removed_worktree_exemption_marks_a_row_cleaned(
+    tmp_path, case, cleaned
+):
+    notes = (
+        [NOTE_EXITED_UNREADABLE]
+        if case == "exit note only"
+        else [NOTE_CONTRACT_UNREADABLE]
+    )
+    sources = {
+        "gone contract": [gone("d1")],
+        "exit note only": [],
+        "running lifecycle": [gone("d1")],
+        "outside root": [source("contract d1", "outside root")],
+        "cut worker-show": [
+            gone("d1"),
+            source("orca worker-show d1", f"{SHOW_CAP_REASON} (3 of 9)"),
+        ],
+    }[case]
+    lifecycle = "running" if case == "running lifecycle" else "settled"
+    rows = [row("orca:d1", notes=notes, lifecycle=lifecycle)]
+
+    obs = observe(payload(tmp_path, rows=rows, sources=sources), tmp_path)
+
+    assert obs.rows["orca:d1"].cleaned is cleaned

Codegraph context
index_state: fresh
checked_at: 2026-12-18T00:33:03Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1443
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1443
call codegraph only when index_state: fresh, never to widen scope
Dependents not in the diff (Q2b):
- This task only adds and extends tests (the diff is two test files). The tests read `Row(cleaned=...)`, `Row.cleaned` and a guard in `diff_fields` that do not exist yet: Task 6 adds them, so the guard cases are meant to fail on the current code (Task 5 acceptance) and the working-baseline and new_decision cases are meant to pass once Task 6 is done. The result of the run before Task 6, 10 failed and 135 passed, is saved at .dev/tasks/to-do/TASK-WF-remediationSourc-20261218-002809/artifacts/t5-test-before-t6.log (not a retry folder; you may read it).
- Changed helper: `scan()` in tests/coord_watch/test_module.py is not changed by this task (Task 2 extended it already); existing callers of `Row(...)` in tests/coord_watch/test_changes.py and tests/coord_watch/test_pending.py are not edited by this task.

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
